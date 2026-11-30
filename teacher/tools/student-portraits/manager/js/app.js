/* One project, collection, and mutation service for both workflows. */
'use strict';
const FS = PortraitFilesystem, Names = PortraitFilenames;
const humanize = name => name.replace(/\.png$/i, '').replace(/^[A-E]-/i, '')
    .replace(/_/g, ' ').trim().replace(/\s+/g, ' ');
const $ = id => document.getElementById(id);
const state = { project: null, files: [], entries: [], busy: false, assignment: false,
    assigned: new Set(), groups: new Set(), urls: [], generation: 0, loaded: false };
const status = (message, type = 'info') => {
    $('statusMessage').textContent = message;
    $('statusMessage').className = 'status-message visible ' + type;
};
function adoptProject() {
    if (!state.project) return;
    state.files = state.project.files;
    state.entries = state.project.entries;
}
function releaseUrls() {
    state.generation++;
    state.urls.forEach(url => URL.revokeObjectURL(url));
    state.urls = [];
}
function controls() {
    const project = state.project;
    for (const id of ['selectFolderBtn', 'fallbackPngInput', 'fallbackTxtInput']) $(id).disabled = state.busy;
    for (const id of ['refreshBtn', 'syncBtn', 'saveTxtBtn', 'retrySyncBtn']) $(id).disabled = state.busy || !project;
    $('downloadBtn').disabled = state.busy || !state.loaded;
    $('gradeAssigningBtn').disabled = state.busy || !state.files.some(f => FS.supportsRename(f.handle));
    $('gradeAssigningBtn').setAttribute('aria-pressed', String(state.assignment));
    $('gradeAssigningBtn').textContent = state.assignment ? 'Group assignment active' : 'Group assignment';
    $('retrySyncBtn').hidden = !project?.pendingSync;
    $('gradeAssigningBar').hidden = !state.assignment;
    $('assignmentStudent').disabled = state.busy || !$('assignmentStudent').options.length;
    $('closeGradeAssigningBtn').disabled = state.busy;
    document.querySelectorAll('[data-grade]').forEach(b => b.disabled = state.busy || !$('assignmentStudent').value);
    document.querySelectorAll('[data-rename]').forEach(b => b.disabled = state.busy || b.dataset.supported !== 'true');
    document.querySelectorAll('.filename-input').forEach(input => input.disabled = state.busy || input.dataset.supported !== 'true');
    $('cards').setAttribute('aria-busy', String(state.busy));
}
async function run(action) {
    if (state.busy) return;
    state.busy = true;
    controls();
    try { await action(); }
    catch (error) {
        status(error.name === 'AbortError' ? 'Operation cancelled. Controls are ready to try again.' : error.message, 'warning');
    } finally {
        adoptProject();
        state.busy = false;
        render();
    }
}
function visibleFiles() {
    const term = $('searchInput').value.trim().toLowerCase();
    return state.files.filter(f => (!state.groups.size || state.groups.has(Names.group(f.name))) &&
        (!state.assignment || !state.assigned.has(f.name)) &&
        (f.name.toLowerCase().includes(term) || humanize(f.name).toLowerCase().includes(term)))
        .sort((a, b) => humanize(a.name).localeCompare(humanize(b.name), undefined,
            { sensitivity: 'base' }) * ($('sortSelect').value === 'za' ? -1 : 1));
}
function node(tag, text, className) {
    const el = document.createElement(tag);
    if (text !== undefined) el.textContent = text;
    if (className) el.className = className;
    return el;
}
function render() {
    releaseUrls();
    const generation = state.generation;
    const names = state.files.map(f => f.name), comparison = FS.compare(names, state.entries);
    $('pngCount').textContent = names.length;
    $('txtCount').textContent = state.entries.length;
    $('missingTxtCount').textContent = comparison.missingFromTxt.length;
    $('missingPngCount').textContent = comparison.missingPng.length;
    $('missingTxtCount').parentElement.classList.toggle('problem', comparison.missingFromTxt.length > 0);
    $('missingPngCount').parentElement.classList.toggle('problem', comparison.missingPng.length > 0);
    const notes = [];
    if (state.project?.listMissing) notes.push('file_names.txt is missing. Save or synchronize to create it.');
    if (comparison.missingFromTxt.length) notes.push('Missing from list: ' + comparison.missingFromTxt.join(', '));
    if (comparison.missingPng.length) notes.push('List entries without PNG: ' + comparison.missingPng.join(', '));
    $('comparison').textContent = notes.join(' ');
    const supported = state.files.filter(f => FS.supportsRename(f.handle)).length;
    if (state.loaded) $('capability').textContent = state.project
        ? `${supported} of ${names.length} PNG handles expose native move(). Unsupported PNGs have filename edits and assignment disabled. Write permission is requested only for an explicit change; list saving is independent of PNG rename support.`
        : 'Read-only selection: PNG rename and group assignment are unavailable. Download the current filename list.';
    for (const label of $('groupFilters').querySelectorAll('label')) {
        const input = label.querySelector('input');
        label.querySelector('span').textContent = `${input.value} (${state.files.filter(f => Names.group(f.name) === input.value).length})`;
    }
    const files = visibleFiles(), selected = $('assignmentStudent').value;
    $('visibleCount').textContent = `${files.length} shown · ${state.assigned.size} assigned this session`;
    $('assignmentStudent').replaceChildren();
    for (const file of files.filter(f => FS.supportsRename(f.handle))) {
        const option = node('option', file.name); option.value = file.name;
        $('assignmentStudent').append(option);
    }
    if ([...$('assignmentStudent').options].some(o => o.value === selected)) $('assignmentStudent').value = selected;
    $('cards').replaceChildren();
    if (!files.length) $('cards').append(node('p', state.assignment && state.assigned.size
        ? 'All currently visible students have been assigned. Close group assignment to review them.'
        : 'No matching PNG files found.', 'empty'));
    for (const file of files) {
        const supported = FS.supportsRename(file.handle);
        const card = node('article', undefined, 'card'); card.dataset.filename = file.name;
        card.classList.toggle('problem', comparison.missingFromTxt.includes(file.name));
        const picture = node('div', undefined, 'picture-container');
        const content = node('div', undefined, 'card-content');
        if (comparison.missingFromTxt.includes(file.name)) content.append(node('p', 'NOT IN file_names.txt', 'problem-label'));
        content.append(node('h2', humanize(file.name), 'student-name'), node('p', file.name, 'current-filename'));
        const input = node('input', undefined, 'filename-input'); input.type = 'text'; input.value = file.name;
        input.setAttribute('aria-label', 'Filename for ' + file.name); input.dataset.supported = String(supported);
        const rename = node('button', 'Save / Rename', 'primary'); rename.dataset.rename = ''; rename.dataset.supported = String(supported);
        rename.addEventListener('click', () => renameFile(file.name, input.value));
        content.append(input, rename);
        if (!supported) content.append(node('p', 'Read-only PNG: native move() is unavailable.', 'fallback-note'));
        if (state.assignment && supported) {
            card.draggable = !state.busy;
            card.addEventListener('dragstart', event => {
                if (state.busy) return event.preventDefault();
                event.dataTransfer.setData('text/plain', file.name);
            });
            const select = node('button', 'Select for group assignment', 'secondary');
            select.disabled = state.busy;
            select.addEventListener('click', () => {
                $('assignmentStudent').value = file.name;
                $('groupTargets').querySelector('button').focus();
            });
            content.append(select);
        }
        card.append(picture, content); $('cards').append(card);
        (async () => {
            try {
                const blob = file.file || await file.handle.getFile();
                if (generation !== state.generation) return;
                const url = URL.createObjectURL(blob); state.urls.push(url);
                const img = node('img'); img.alt = humanize(file.name); img.loading = 'lazy'; img.src = url;
                img.addEventListener('error', () => { if (picture.isConnected) picture.replaceChildren(node('p', 'Could not decode PNG preview.')); });
                picture.append(img);
            } catch { if (generation === state.generation) picture.append(node('p', 'Could not load image.')); }
        })();
    }
    controls();
}
async function renameFile(oldName, newName, grade = null) {
    if (!state.project || state.busy) return;
    await run(async () => {
        if (!grade && oldName === newName) {
            status('No filename change was requested.'); return;
        }
        if (!grade && !window.confirm(`Rename "${oldName}" to "${newName}"? The actual PNG filenames will also replace file_names.txt.`)) {
            status('Rename cancelled. No files changed.'); return;
        }
        let result;
        try { result = await state.project.rename(oldName, newName); }
        catch (error) {
            // Refresh independently so a refresh error cannot mask a failed rename.
            try { await state.project.scan(); await state.project.readList(); } catch {}
            feedback(grade, false);
            throw error;
        }
        if (!result.synced) {
            status(`${result.renamed ? `PNG successfully renamed from "${oldName}" to "${newName}"` : 'PNG already has the requested name'}, but file_names.txt synchronization failed: ${result.error.message} Use Retry list synchronization or Download file_names.txt.`, 'warning');
            feedback(grade, false);
            return;
        }
        if (grade) state.assigned.add(newName);
        feedback(grade, true);
        status(grade ? `"${newName}" assigned to group ${grade}; file_names.txt verified.`
            : `Renamed to "${newName}"; file_names.txt synchronized and verified.`, 'success');
    });
}
function feedback(grade, success) {
    const target = document.querySelector(`[data-grade="${grade}"]`);
    if (!target) return;
    target.classList.remove('success-state', 'error-state');
    target.classList.add(success ? 'success-state' : 'error-state');
    setTimeout(() => target.classList.remove('success-state', 'error-state'), 1200);
}
function assign(name, grade) {
    if (!state.assignment || !name || state.busy) return;
    return renameFile(name, PortraitGroups.filename(name, grade), grade);
}
async function saveList() {
    if (!state.project) return;
    await run(async () => {
        if (!window.confirm('Replace file_names.txt with the current actual PNG filenames?')) {
            status('List replacement cancelled. No files changed.'); return;
        }
        await state.project.sync();
        status('file_names.txt synchronized from actual files and verified.', 'success');
    });
}
$('selectFolderBtn').addEventListener('click', () => run(async () => {
    if (typeof window.showDirectoryPicker !== 'function') {
        $('fallbackPanel').open = true;
        status('Folder access is unavailable. Use read-only file selection and list download.', 'warning'); return;
    }
    // Only read access on selection. Mutations request their own permission.
    const handle = await window.showDirectoryPicker({ mode: 'read' });
    const project = await FS.Project.open(handle);
    state.project = project; state.loaded = true; state.assignment = false; state.assigned.clear();
    $('fallbackPngInput').value = ''; $('fallbackTxtInput').value = '';
    $('folderInfo').textContent = `Project: ${handle.name}/grade10Pictures`;
    status('Project loaded. Review capability and list comparison below.');
}));
$('refreshBtn').addEventListener('click', () => run(async () => {
    await state.project.scan(); await state.project.readList(); status('Project refreshed from the filesystem.');
}));
for (const id of ['syncBtn', 'saveTxtBtn', 'retrySyncBtn']) $(id).addEventListener('click', saveList);
$('gradeAssigningBtn').addEventListener('click', () => {
    state.assignment = !state.assignment; state.assigned.clear(); render();
    status(state.assignment ? 'Group assignment active. Use the student selector and A–E buttons, or drag a portrait to a group.' : 'Group assignment closed. Current filenames are shown.');
});
$('closeGradeAssigningBtn').addEventListener('click', () => $('gradeAssigningBtn').click());
$('assignmentStudent').addEventListener('change', controls);
for (const group of ['A', 'B', 'C', 'D', 'E']) {
    const label = node('label'), input = node('input'); input.type = 'checkbox'; input.value = group;
    input.addEventListener('change', () => { input.checked ? state.groups.add(group) : state.groups.delete(group); render(); });
    label.append(input, node('span', group + ' (0)')); $('groupFilters').append(label);
    const target = node('button', group, 'grade-drop-zone'); target.dataset.grade = group;
    target.setAttribute('aria-label', 'Assign selected student to group ' + group);
    target.addEventListener('click', () => assign($('assignmentStudent').value, group));
    target.addEventListener('dragover', event => { if (!state.busy) event.preventDefault(); });
    target.addEventListener('dragenter', () => target.classList.add('drag-over'));
    target.addEventListener('dragleave', () => target.classList.remove('drag-over'));
    target.addEventListener('drop', event => {
        event.preventDefault(); target.classList.remove('drag-over');
        assign(event.dataTransfer.getData('text/plain'), group);
    });
    $('groupTargets').append(target);
}
for (const id of ['searchInput', 'sortSelect']) $(id).addEventListener(id === 'searchInput' ? 'input' : 'change', render);
$('fallbackPngInput').addEventListener('change', () => run(async () => {
    // Switching source replaces the same collection; there is no second app state.
    state.project = null; state.assignment = false; state.assigned.clear();
    state.files = [...$('fallbackPngInput').files].filter(f => /\.png$/i.test(f.name)).map(file => ({ name: file.name, file }));
    state.loaded = true; state.entries = [];
    const list = $('fallbackTxtInput').files[0];
    if (list) state.entries = FS.parseList(await list.text());
    $('folderInfo').textContent = 'Read-only selected files';
    status('Read-only PNG selection loaded. Compare or download the filename list.');
}));
$('fallbackTxtInput').addEventListener('change', () => run(async () => {
    if (state.project) { status('Select read-only PNG files first to replace the selected project.', 'warning'); return; }
    const file = $('fallbackTxtInput').files[0];
    state.entries = file ? FS.parseList(await file.text()) : [];
    status('Read-only filename list loaded for comparison.');
}));
$('downloadBtn').addEventListener('click', () => {
    const url = URL.createObjectURL(new Blob([FS.listText(state.files.map(f => f.name))], { type: 'text/plain;charset=utf-8' }));
    const link = node('a'); link.href = url; link.download = 'file_names.txt'; document.body.append(link); link.click(); link.remove();
    setTimeout(() => URL.revokeObjectURL(url), 1000);
    status('Downloaded file_names.txt from the displayed PNG filenames. No local files were changed.');
});
window.addEventListener('pagehide', releaseUrls);
if (typeof window.showDirectoryPicker !== 'function') {
    $('fallbackPanel').open = true;
    status('Folder access is unavailable. Read-only file selection and list download are available.', 'warning');
}
render();
