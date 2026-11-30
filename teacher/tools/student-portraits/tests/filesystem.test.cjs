const { test } = require('node:test');
const assert = require('node:assert/strict');
const { Project, validName, compare, listText } = require('../manager/js/filesystem.js');
const { filename } = require('../manager/js/group-assignment.js');
const Names = require('../shared/filenames.js');
const fixture = require('./synthetic-project.cjs');
async function open(options) { const adapter = fixture(options); return { adapter, model: await Project.open(adapter.project) }; }
async function text(adapter) { return (await adapter.rootFiles.get('file_names.txt').getFile()).text(); }
test('shared prefixes and group replacement preserve original conventions', () => {
    assert.equal(Names.group('a-Name.png'), 'A'); assert.equal(Names.group('F-Name.png'), null);
    assert.equal(filename('a-Name.png', 'E'), 'E-Name.png'); assert.equal(filename('Name.png', 'B'), 'B-Name.png');
    assert.throws(() => filename('Name.png', 'F'));
});
test('invalid names and reserved Windows filenames are rejected', () => {
    for (const name of ['', '.png', ' Name.png', 'Name.png ', 'A  B.png', 'A/B.png', 'A\\B.png', 'A\u0000.png', 'CON.png', 'lpt1.png', 'x.jpg']) assert.equal(validName(name), false, name);
    assert.equal(validName('E-José_Name.PNG'), true);
});
test('comparison is case-insensitive; output preserves spelling and sorts', () => {
    assert.deepEqual(compare(['B.png', 'a.png'], ['A.PNG', 'stale.png']), { missingFromTxt: ['B.png'], missingPng: ['stale.png'] });
    assert.equal(listText(['B.png', 'a.png']), 'a.png\nB.png\n'); assert.equal(listText([]), '');
});
test('opening a project is read-only and missing list is supported', async () => {
    const { adapter, model } = await open({ missingList: true });
    assert.equal(adapter.calls.requests, 0); assert.equal(model.listMissing, true);
    await model.sync(); assert.equal(await text(adapter), 'A-Synthetic Learner.png\n'); assert.equal(model.listMissing, false);
});
test('ordinary rename and A–E reassignment share one project and preserve every image byte', async () => {
    const { adapter, model } = await open();
    const initial = new Uint8Array(await (await adapter.files.values().next().value.getFile()).arrayBuffer());
    let name = 'A-Synthetic Learner.png';
    const edited = 'A-Synthetic Updated.png';
    assert.equal((await model.rename(name, edited)).synced, true); name = edited;
    for (const grade of ['B', 'C', 'D', 'E', 'A']) {
        const next = filename(name, grade), outcome = await model.rename(name, next);
        assert.equal(outcome.synced, true); name = next;
        assert.deepEqual(new Uint8Array(await (await adapter.files.get(name).getFile()).arrayBuffer()), initial);
        assert.equal(await text(adapter), name + '\n');
    }
    assert.equal(adapter.calls.moves, 6); assert.equal(adapter.calls.pngWrites, 0); assert.equal(adapter.calls.deletes, 0);
});
test('already assigned group performs only a verified list update', async () => {
    const { adapter, model } = await open(); const result = await model.rename(model.files[0].name, model.files[0].name);
    assert.equal(result.renamed, false); assert.equal(result.synced, true); assert.equal(adapter.calls.moves, 0);
});
test('native rename capability is per handle; list writes remain independent', async () => {
    const { adapter, model } = await open({ noMove: true });
    await assert.rejects(model.rename(model.files[0].name, 'B-New.png'), /move\(\).*unavailable/);
    await model.sync(); assert.equal(adapter.calls.listWrites, 1); assert.equal(adapter.calls.pngWrites, 0);
});
test('denied write permission releases operation lock and allows retry', async () => {
    const { adapter, model } = await open(); adapter.flags.deny = true;
    await assert.rejects(model.rename(model.files[0].name, 'B-New.png'), /permission denied/);
    assert.equal(model.busy, false); assert.equal(adapter.calls.moves, 0);
    adapter.flags.deny = false; assert.equal((await model.rename(model.files[0].name, 'B-New.png')).synced, true);
});
test('invalid filename does not request write permission', async () => {
    const { adapter, model } = await open();
    await assert.rejects(model.rename(model.files[0].name, '../bad.png'), /Invalid/); assert.equal(adapter.calls.requests, 0);
});
test('collision added after initial scan, including directory entries, is rejected', async () => {
    const { adapter, model } = await open(); adapter.files.set('b-NEW.PNG', { kind: 'directory', name: 'b-NEW.PNG' });
    await assert.rejects(model.rename(model.files[0].name, 'B-New.png'), /collision/); assert.equal(adapter.calls.moves, 0);
});
test('case-only rename preserves bytes and exact list casing', async () => {
    const { adapter, model } = await open();
    await model.rename(model.files[0].name, 'a-synthetic learner.PNG'); assert.equal(await text(adapter), 'a-synthetic learner.PNG\n');
});
test('native rename rejection is a rename failure, with no list update', async () => {
    const { adapter, model } = await open({ renameFail: true });
    await assert.rejects(model.rename(model.files[0].name, 'B-New.png'), /Native rename failed/);
    assert.equal(adapter.calls.moves, 0); assert.equal(adapter.calls.listWrites, 0); assert.equal(model.busy, false);
});
for (const flag of ['listFail', 'verifyFail']) test(`completed rename with ${flag} reports partial outcome and supports retry`, async () => {
    const { adapter, model } = await open({ [flag]: true });
    const outcome = await model.rename(model.files[0].name, 'B-New.png');
    assert.equal(outcome.renamed, true); assert.equal(outcome.synced, false); assert.equal(model.pendingSync, true);
    assert.equal(adapter.files.has('B-New.png'), true); assert.equal(adapter.files.has(outcome.oldName), false);
    assert.equal(model.files[0].name, 'B-New.png'); adapter.flags[flag] = false; await model.sync();
    assert.equal(await text(adapter), 'B-New.png\n'); assert.equal(model.pendingSync, false); assert.equal(adapter.calls.moves, 1);
});
test('overlapping mutations are rejected and controls can recover', async () => {
    const { model } = await open({ moveDelay: 30 });
    const first = model.rename(model.files[0].name, 'B-New.png');
    await assert.rejects(model.sync(), /in progress/); await first; assert.equal(model.busy, false);
});
test('list synchronization rescans truth and rejects duplicate case-insensitive names', async () => {
    const { adapter, model } = await open({ list: 'stale.png\n' }); adapter.add('C-New.png');
    await model.sync(); assert.match(await text(adapter), /C-New.png/); assert.doesNotMatch(await text(adapter), /stale/);
    adapter.add('c-new.PNG'); await assert.rejects(model.sync(), /Duplicate/); assert.equal(model.busy, false);
});
test('a disappeared source is not recreated', async () => {
    const { adapter, model } = await open(); adapter.files.clear();
    await assert.rejects(model.rename('A-Synthetic Learner.png', 'B-New.png'), /no longer exists/);
    assert.equal(adapter.calls.pngWrites, 0);
});
test('permission denied for the text list after successful move is a partial outcome', async () => {
    const { adapter, model } = await open();
    adapter.project.requestPermission = async () => 'denied';
    const result = await model.rename(model.files[0].name, 'C-Partial.png');
    assert.equal(result.renamed, true); assert.equal(result.synced, false);
    assert.match(result.error.message, /permission denied/); assert.equal(model.pendingSync, true);
    assert.equal(adapter.files.has('C-Partial.png'), true); assert.equal(adapter.calls.pngWrites, 0);
});
test('failed rescan after move still reports a successful rename and a pending list update', async () => {
    const { model } = await open();
    const scan = model.scan.bind(model); let scans = 0;
    model.scan = async () => { if (++scans === 2) throw Error('Rescan failed'); return scan(); };
    const result = await model.rename(model.files[0].name, 'C-Partial.png');
    assert.equal(result.renamed, true); assert.equal(result.synced, false); assert.match(result.error.message, /Rescan/);
    await model.sync(); assert.equal(model.pendingSync, false);
});
test('cancelled native move releases operation lock without writing the list', async () => {
    const { adapter, model } = await open();
    model.files[0].handle.move = async () => { throw new DOMException('Cancelled', 'AbortError'); };
    await assert.rejects(model.rename(model.files[0].name, 'B-Cancel.png'), /Native rename failed: Cancelled/);
    assert.equal(model.busy, false); assert.equal(adapter.calls.listWrites, 0);
});
