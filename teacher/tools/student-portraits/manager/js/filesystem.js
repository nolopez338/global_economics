/* Native PNG renames and verified text writes. No PNG write/delete fallback. */
(function (root) {
    'use strict';
    const parseList = text => text.split(/\r?\n/).map(s => s.trim()).filter(Boolean);
    const sorted = names => [...names].sort((a, b) => a.localeCompare(b, undefined, { sensitivity: 'base' }));
    const listText = names => names.length ? sorted(names).join('\n') + '\n' : '';
    const supportsRename = handle => typeof handle?.move === 'function';
    function validName(name) {
        return typeof name === 'string' && name === name.trim() && name.length <= 255 &&
            /.+\.png$/i.test(name) && !/[<>:"/\\|?*\x00-\x1f]/.test(name) &&
            !/\s{2,}/.test(name) && !/^(con|prn|aux|nul|com[1-9]|lpt[1-9])(?:\.|$)/i.test(name);
    }
    function compare(names, entries) {
        const png = new Set(names.map(n => n.toLowerCase()));
        const txt = new Set(entries.map(n => n.toLowerCase()));
        return { missingFromTxt: names.filter(n => !txt.has(n.toLowerCase())),
            missingPng: entries.filter(n => !png.has(n.toLowerCase())) };
    }
    async function permission(handle) {
        if (!handle.queryPermission || !handle.requestPermission) throw new Error('Write permission cannot be requested for this handle.');
        if (await handle.queryPermission({ mode: 'readwrite' }) !== 'granted' &&
            await handle.requestPermission({ mode: 'readwrite' }) !== 'granted') {
            throw new Error('Write permission denied. Read-only previews and list download remain available.');
        }
    }
    class Project {
        constructor(project, pictures) {
            this.project = project;
            this.pictures = pictures;
            this.files = [];
            this.entries = [];
            this.listMissing = false;
            this.busy = false;
            this.pendingSync = false;
        }
        static async open(handle) {
            let pictures;
            try { pictures = await handle.getDirectoryHandle('grade10Pictures'); }
            catch (error) {
                if (error.name === 'NotFoundError') throw new Error('The selected project does not contain grade10Pictures/. Select its parent project folder.');
                throw error;
            }
            const project = new Project(handle, pictures);
            await project.scan();
            await project.readList();
            return project;
        }
        async scan() {
            const files = [];
            for await (const [name, handle] of this.pictures.entries()) {
                if (handle.kind === 'file' && /\.png$/i.test(name)) files.push({ name, handle });
            }
            this.files = files.sort((a, b) => a.name.localeCompare(b.name, undefined, { sensitivity: 'base' }));
            return this.files;
        }
        async readList() {
            try {
                const handle = await this.project.getFileHandle('file_names.txt');
                this.entries = parseList(await (await handle.getFile()).text());
                this.listMissing = false;
            } catch (error) {
                if (error.name !== 'NotFoundError') throw error;
                this.entries = [];
                this.listMissing = true;
            }
        }
        async exclusive(action) {
            if (this.busy) throw new Error('Another filesystem operation is in progress.');
            this.busy = true;
            try { return await action(); } finally { this.busy = false; }
        }
        // Caller holds the operation lock. List writes remain available without PNG move().
        async writeList() {
            await permission(this.project);
            await this.scan();
            const names = this.files.map(f => f.name);
            if (new Set(names.map(n => n.toLowerCase())).size !== names.length) {
                throw new Error('Duplicate case-insensitive PNG filenames prevent list synchronization.');
            }
            const content = listText(names);
            const handle = await this.project.getFileHandle('file_names.txt', { create: true });
            const writable = await handle.createWritable();
            try { await writable.write(content); await writable.close(); }
            catch (error) { try { await writable.abort?.(); } catch {} throw error; }
            if (await (await handle.getFile()).text() !== content) throw new Error('file_names.txt verification failed after writing.');
            this.entries = parseList(content);
            this.listMissing = false;
            this.pendingSync = false;
        }
        sync() {
            return this.exclusive(async () => {
                try { await this.writeList(); }
                catch (error) { this.pendingSync = true; throw error; }
            });
        }
        rename(oldName, newName) {
            return this.exclusive(async () => {
                if (!validName(newName)) throw new Error('Invalid PNG filename. Use a nonempty .png name without forbidden characters, repeated spaces, or reserved device names.');
                await this.scan();
                const file = this.files.find(f => f.name === oldName);
                if (!file) throw new Error('The source PNG no longer exists. Refresh the project.');
                if (!supportsRename(file.handle)) throw new Error('Native FileSystemFileHandle.move() is unavailable for this PNG. Filename edits and group assignment are disabled; list saving and download remain available.');
                await permission(this.pictures);
                // Read current directory contents immediately before move, including non-file entries.
                for await (const [name] of this.pictures.entries()) {
                    if (name !== oldName && name.toLowerCase() === newName.toLowerCase()) {
                        throw new Error(`Cannot rename: "${name}" already exists (case-insensitive collision).`);
                    }
                }
                const renamed = oldName !== newName;
                if (renamed) {
                    try { await file.handle.move(newName); }
                    catch (error) { throw new Error(`Native rename failed: ${error.message}`); }
                }
                // A rename that has completed must never be reported as a failed rename.
                this.pendingSync = true;
                try {
                    await this.scan();
                    await this.writeList();
                    return { renamed, synced: true, oldName, newName };
                } catch (error) {
                    return { renamed, synced: false, oldName, newName, error };
                }
            });
        }
    }
    const api = { Project, parseList, listText, validName, compare, supportsRename };
    if (typeof module === 'object' && module.exports) module.exports = api;
    else root.PortraitFilesystem = api;
})(globalThis);
