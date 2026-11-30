// Serializable adapter for both Node unit tests and browser init scripts.
// Models the actual two-directory layout. No real student files are accessed.
function syntheticProject(options = {}) {
    const png = new Uint8Array(options.bytes || [137, 80, 78, 71]);
    const files = new Map(), rootFiles = new Map();
    const calls = { picks: 0, requests: 0, moves: 0, pngWrites: 0, deletes: 0, listWrites: 0 };
    const flags = { deny: false, renameFail: false, listFail: false, verifyFail: false, cancel: false, ...options };
    function directory(name, entries) {
        return { kind: 'directory', name,
            async queryPermission() { return 'prompt'; },
            async requestPermission() { calls.requests++; return flags.deny ? 'denied' : 'granted'; },
            async *values() { yield* entries.values(); },
            async *entries() { yield* entries.entries(); },
            async getFileHandle(filename, opts = {}) {
                if (entries.has(filename)) return entries.get(filename);
                if (!opts.create) throw new DOMException('Not found', 'NotFoundError');
                if (/\.png$/i.test(filename)) { calls.pngWrites++; throw Error('PNG creation forbidden'); }
                return make(filename, '', entries);
            },
            async removeEntry() { calls.deletes++; throw Error('Deletion forbidden'); }
        };
    }
    function make(name, content, entries) {
        let data = content;
        const isPng = /\.png$/i.test(name);
        const handle = { kind: 'file', name,
            async getFile() { return new File([data], this.name, { type: isPng ? 'image/png' : 'text/plain' }); },
            async createWritable() {
                if (isPng) { calls.pngWrites++; throw Error('PNG writes forbidden'); }
                if (flags.listFail) throw Error('Synthetic list write failure');
                let next;
                return { async write(value) { next = value; }, async close() { calls.listWrites++; data = flags.verifyFail ? 'corrupted\n' : next; }, async abort() {} };
            }
        };
        if (isPng && !flags.noMove && name !== flags.unsupportedName) handle.move = async function (next) {
            if (flags.renameFail) throw Error('Synthetic move failure');
            if (flags.moveDelay) await new Promise(r => setTimeout(r, flags.moveDelay));
            calls.moves++; entries.delete(this.name); this.name = next; entries.set(next, this);
        };
        entries.set(name, handle); return handle;
    }
    const pictures = directory('grade10Pictures', files), project = directory('selected-project', rootFiles);
    project.getDirectoryHandle = async name => {
        if (name === 'grade10Pictures' && !flags.missingPictures) return pictures;
        throw new DOMException('grade10Pictures not found', 'NotFoundError');
    };
    for (const name of options.names || ['A-Synthetic Learner.png']) make(name, png, files);
    if (!flags.missingList) make('file_names.txt', options.list ?? [...files.keys()].join('\n') + '\n', rootFiles);
    const result = { project, pictures, files, rootFiles, calls, flags,
        add: (name, content = png) => make(name, content, files),
        async pick(opts) {
            calls.picks++; calls.pickerMode = opts?.mode;
            if (flags.cancel) throw new DOMException('Cancelled', 'AbortError');
            if (flags.pickDenied) throw new DOMException('Folder permission denied', 'NotAllowedError');
            return project;
        }
    };
    if (typeof window !== 'undefined') { window.__project = result; window.showDirectoryPicker = result.pick; }
    return result;
}
module.exports = syntheticProject;
