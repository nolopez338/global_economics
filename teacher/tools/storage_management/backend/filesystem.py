"""Conservative traversal, metadata, and exact-file deletion primitives."""
import hashlib
from contextlib import contextmanager
import os
from pathlib import Path, PurePosixPath
import stat

APP = Path(__file__).resolve().parents[1]
RUNTIME = APP / 'runtime'


def reparse(info):
    return stat.S_ISLNK(info.st_mode) or bool(getattr(info, 'st_file_attributes', 0) & 0x400)


def placeholder(info):
    # Offline / recall-on-open / recall-on-data-access: never open these implicitly.
    cloud_tag = getattr(info, 'st_reparse_tag', 0) & 0xFFFF0FFF == 0x9000001A
    return cloud_tag or bool(getattr(info, 'st_file_attributes', 0) & (0x1000 | 0x40000 | 0x400000))


def identity(info):
    return [info.st_dev, info.st_ino, info.st_size, info.st_mtime_ns, info.st_ctime_ns]


def metadata(path, info=None):
    info = info or path.lstat()
    return dict(size=info.st_size, identity=identity(info), placeholder=placeholder(info),
                allocated=info.st_blocks * 512 if hasattr(info, 'st_blocks') else None,
                hardlink_key=f'{info.st_dev}:{info.st_ino}', links=info.st_nlink,
                mtime_ns=info.st_mtime_ns)


def within(path, parent):
    try:
        path.relative_to(parent)
        return True
    except ValueError:
        return False


def safe_path(root, relative, protect_app=False):
    if not isinstance(relative, str) or '\\' in relative or '\x00' in relative or ':' in relative:
        raise ValueError('Invalid repository-relative path')
    parts = PurePosixPath(relative).parts
    if not parts or relative.startswith('/') or any(x in ('..', '.') or x.lower() == '.git' for x in parts):
        raise ValueError('Traversal, root, and Git paths are protected')
    current = root
    for i, part in enumerate(parts):
        current = current / part
        info = current.lstat()
        if reparse(info):
            raise ValueError('Symlinks, junctions, and reparse points are protected')
        if i < len(parts)-1 and (current / '.git').exists():
            raise ValueError('Nested repository or submodule boundary')
    canonical = current.resolve(strict=True)
    if not within(canonical, root) or canonical == root:
        raise ValueError('Path escapes selected repository')
    if protect_app and within(canonical, APP):
        raise ValueError('Application source and runtime are protected')
    if not stat.S_ISREG(info.st_mode):
        raise ValueError('Only regular files are supported')
    return canonical


def hash_file(path, cancel=None, expected=None):
    before = path.lstat()
    if reparse(before) or placeholder(before) or not stat.S_ISREG(before.st_mode):
        raise ValueError('Hashing unavailable for links, placeholders, or special files')
    if expected and identity(before) != expected:
        raise ValueError('File changed since scan')
    digest = hashlib.sha256()
    with path.open('rb') as stream:
        while True:
            if cancel and cancel.is_set():
                raise InterruptedError('Cancelled')
            chunk = stream.read(1024 * 1024)
            if not chunk:
                break
            digest.update(chunk)
        if identity(os.fstat(stream.fileno())) != identity(before):
            raise ValueError('File changed while hashing')
    if identity(path.lstat()) != identity(before):
        raise ValueError('File replaced while hashing')
    return digest.hexdigest()


@contextmanager
def preserve_copy(path, expected, digest):
    """Keep a verified copy open; Windows denies writers and deleters until done."""
    if os.name == 'nt':
        import ctypes
        import msvcrt
        from ctypes import wintypes
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                      ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        kernel.CreateFileW.restype = wintypes.HANDLE
        handle = kernel.CreateFileW(str(path), 0x80000000, 1, None, 3, 0x00200000, None)
        if handle == wintypes.HANDLE(-1).value:
            raise OSError(ctypes.get_last_error(), 'Cannot lock preserved identical copy')
        fd = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
    else:
        fd = os.open(path, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, 'rb') as stream:
        _verify_stream(stream, expected, digest)
        if reparse(path.lstat()) or identity(path.lstat()) != expected:
            raise ValueError('Preserved copy path changed')
        yield stream


def delete_exact(root, relative, expected, digest):
    """Verify and remove the opened file, without recursive directory operations.

    Windows denies concurrent write/delete sharing and deletes by HANDLE. POSIX
    holds O_NOFOLLOW directory descriptors; inode and hash are checked just before
    unlink. An uncooperative POSIX writer can still race unlink (see README).
    """
    path = safe_path(root, relative, protect_app=True)
    if os.name == 'nt':
        import ctypes
        import msvcrt
        from ctypes import wintypes
        kernel = ctypes.WinDLL('kernel32', use_last_error=True)
        kernel.CreateFileW.argtypes = [wintypes.LPCWSTR, wintypes.DWORD, wintypes.DWORD,
                                      ctypes.c_void_p, wintypes.DWORD, wintypes.DWORD, wintypes.HANDLE]
        kernel.CreateFileW.restype = wintypes.HANDLE
        kernel.GetFinalPathNameByHandleW.argtypes = [wintypes.HANDLE, wintypes.LPWSTR, wintypes.DWORD, wintypes.DWORD]
        kernel.SetFileInformationByHandle.argtypes = [wintypes.HANDLE, ctypes.c_int, ctypes.c_void_p, wintypes.DWORD]
        handle = kernel.CreateFileW(str(path), 0x80010000, 1, None, 3, 0x00200000, None)
        if handle == wintypes.HANDLE(-1).value:
            raise OSError(ctypes.get_last_error(), 'Cannot obtain exclusive mutation handle')
        fd = msvcrt.open_osfhandle(handle, os.O_RDONLY | os.O_BINARY)
        with os.fdopen(fd, 'rb') as stream:
            buf = ctypes.create_unicode_buffer(32768)
            if not kernel.GetFinalPathNameByHandleW(handle, buf, len(buf), 0):
                raise OSError('Cannot verify opened file path')
            final = buf.value
            if final.startswith('\\\\?\\'):
                final = final[4:]
            if os.path.normcase(final) != os.path.normcase(str(path)):
                raise ValueError('Opened file path changed')
            _verify_stream(stream, expected, digest)
            flag = wintypes.BOOL(True)
            if not kernel.SetFileInformationByHandle(handle, 4, ctypes.byref(flag), ctypes.sizeof(flag)):
                raise OSError(ctypes.get_last_error(), 'Permanent deletion failed')
    else:
        descriptors = []
        try:
            parent = os.open(root, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW)
            descriptors.append(parent)
            parts = PurePosixPath(relative).parts
            for part in parts[:-1]:
                parent = os.open(part, os.O_RDONLY | os.O_DIRECTORY | os.O_NOFOLLOW, dir_fd=parent)
                descriptors.append(parent)
            fd = os.open(parts[-1], os.O_RDONLY | os.O_NOFOLLOW, dir_fd=parent)
            with os.fdopen(fd, 'rb') as stream:
                _verify_stream(stream, expected, digest)
                if identity(os.stat(parts[-1], dir_fd=parent, follow_symlinks=False)) != expected:
                    raise ValueError('File changed immediately before deletion')
                safe_path(root, relative, protect_app=True)
                os.unlink(parts[-1], dir_fd=parent)
        finally:
            for fd in reversed(descriptors):
                os.close(fd)


def _verify_stream(stream, expected, digest):
    if identity(os.fstat(stream.fileno())) != expected:
        raise ValueError('File changed since approval')
    h = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024*1024), b''):
        h.update(chunk)
    if h.hexdigest() != digest or identity(os.fstat(stream.fileno())) != expected:
        raise ValueError('Content changed since approval')
