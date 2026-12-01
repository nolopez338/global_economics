const assert = require('node:assert/strict');
const fs = require('node:fs');
const path = require('node:path');
const fixture = require('./synthetic-project.cjs');
module.exports = async function checkManager(browser, base, png, out) {
    const contexts = [], errors = [];
    async function setup(options = {}) {
        const context = await browser.newContext({ viewport: { width: 1440, height: 1000 }, acceptDownloads: true });
        contexts.push(context);
        await context.addInitScript(fixture, { bytes: Array.from(png), ...options });
        const page = await context.newPage();
        page.on('pageerror', error => errors.push(error.message));
        page.on('dialog', dialog => dialog.accept());
        await page.goto(base + 'student-portraits/manager/index.html');
        assert.equal(await page.evaluate(() => __project.calls.requests), 0, 'opening never requests write access');
        await page.locator('#selectFolderBtn').click();
        await page.waitForFunction(() => !state.busy);
        return page;
    }
    const idle = page => page.waitForFunction(() => !state.busy);
    const rename = async (page, next) => {
        await page.locator('.filename-input').first().fill(next);
        await page.getByRole('button', { name: 'Save / Rename', exact: true }).first().click();
        await idle(page);
    };
    try {
        const page = await setup({ list: 'stale.png\n' });
        assert.equal(await page.evaluate(() => __project.calls.requests), 0);
        assert.equal(await page.evaluate(() => __project.calls.pickerMode), 'read');
        assert.equal(await page.locator('#missingTxtCount').textContent(), '1');
        assert.equal(await page.locator('#missingPngCount').textContent(), '1');
        assert(await page.locator('.picture-container img').evaluate(img => img.complete && img.naturalWidth === 1));
        await rename(page, 'A-Synthetic Updated.png');
        assert.match(await page.locator('#statusMessage').textContent(), /synchronized and verified/);
        await page.locator('#gradeAssigningBtn').click();
        // Keyboard-operated native buttons, then drag/drop using the same project and state.
        for (const grade of ['B', 'C', 'D', 'E', 'A']) {
            const button = page.getByRole('button', { name: 'Assign selected student to group ' + grade, exact: true });
            if (grade === 'C') {
                await page.locator('.card').dragTo(button);
            } else {
                await button.focus();
                await page.keyboard.press('Tab'); await page.keyboard.press('Shift+Tab');
                assert.notEqual(await button.evaluate(e => getComputedStyle(e).outlineStyle), 'none');
                await page.keyboard.press('Enter');
            }
            await idle(page);
            assert.match(await page.locator('#statusMessage').textContent(), new RegExp('assigned to group ' + grade));
            assert.equal(await page.locator('.card').count(), 0, 'assigned students hidden for session');
            await page.locator('#closeGradeAssigningBtn').click();
            if (grade !== 'A') await page.locator('#gradeAssigningBtn').click();
        }
        const truth = await page.evaluate(async () => ({ names: [...__project.files.keys()], calls: __project.calls,
            bytes: Array.from(new Uint8Array(await (await __project.files.values().next().value.getFile()).arrayBuffer())),
            list: await (await __project.rootFiles.get('file_names.txt').getFile()).text() }));
        assert.equal(truth.calls.picks, 1); assert.equal(truth.calls.moves, 6);
        assert.equal(truth.calls.pngWrites, 0); assert.equal(truth.calls.deletes, 0);
        assert.deepEqual(truth.bytes, Array.from(png)); assert.equal(truth.list, 'A-Synthetic Updated.png\n');
        // Search, group filter, and sort operate on the renamed collection.
        await page.locator('#searchInput').fill('no match'); assert.equal(await page.locator('.card').count(), 0);
        await page.locator('#searchInput').fill('updated'); assert.equal(await page.locator('.card').count(), 1);
        await page.locator('#groupFilters input[value=B]').check(); assert.equal(await page.locator('.card').count(), 0);
        await page.locator('#groupFilters input[value=B]').uncheck();
        await page.locator('#sortSelect').selectOption('za');
        for (const width of [1440, 390, 320]) {
            await page.setViewportSize({ width, height: 1000 });
            assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'loaded Manager overflow ' + width);
            await page.screenshot({ path: path.join(out, 'manager-loaded-' + width + '.png'), fullPage: true });
            await page.locator('#gradeAssigningBtn').click();
            assert(await page.evaluate(() => document.documentElement.scrollWidth <= innerWidth), 'assignment overflow ' + width);
            await page.screenshot({ path: path.join(out, 'manager-assignment-' + width + '.png'), fullPage: true });
            await page.locator('#closeGradeAssigningBtn').click();
        }
        const partial = await setup({ listFail: true });
        await rename(partial, 'B-Partial.png');
        assert.match(await partial.locator('#statusMessage').textContent(), /successfully renamed.*synchronization failed/);
        assert(await partial.locator('#retrySyncBtn').isVisible());
        assert.equal(await partial.locator('.filename-input').inputValue(), 'B-Partial.png');
        await partial.evaluate(() => { __project.flags.listFail = false; });
        await partial.locator('#retrySyncBtn').click(); await idle(partial);
        assert.match(await partial.locator('#statusMessage').textContent(), /verified/);
        assert(await partial.locator('#retrySyncBtn').isHidden());
        assert.equal(await partial.evaluate(() => __project.calls.moves), 1);
        const failed = await setup({ renameFail: true });
        await rename(failed, 'B-Failed.png'); assert.match(await failed.locator('#statusMessage').textContent(), /Native rename failed/);
        assert.equal(await failed.evaluate(() => __project.calls.listWrites), 0);
        const denied = await setup({ deny: true });
        await rename(denied, 'B-Denied.png'); assert.match(await denied.locator('#statusMessage').textContent(), /permission denied/);
        assert(await denied.locator('[data-rename]').isEnabled());
        assert.equal(await denied.evaluate(() => __project.calls.moves), 0);
        await denied.locator('#downloadBtn').click(); // Download remains available after denied writes.
        const unsupported = await setup({ noMove: true, missingList: true });
        assert(await unsupported.locator('[data-rename]').isDisabled());
        assert(await unsupported.locator('#gradeAssigningBtn').isDisabled());
        assert.match(await unsupported.locator('#capability').textContent(), /0 of 1/);
        assert.match(await unsupported.locator('#comparison').textContent(), /missing/);
        await unsupported.locator('#saveTxtBtn').click(); await idle(unsupported);
        assert.equal(await unsupported.evaluate(() => __project.calls.listWrites), 1);
        const mixed = await setup({ names: ['A-Synthetic Learner.png', 'B-Read Only.png'], unsupportedName: 'B-Read Only.png' });
        assert.equal(await mixed.locator('[data-rename]:disabled').count(), 1);
        await mixed.locator('#sortSelect').selectOption('za');
        assert.equal(await mixed.locator('.filename-input').first().inputValue(), 'A-Synthetic Learner.png');
        await mixed.locator('#sortSelect').selectOption('az');
        assert.equal(await mixed.locator('.filename-input').first().inputValue(), 'B-Read Only.png');
        await mixed.locator('#gradeAssigningBtn').click(); assert.equal(await mixed.locator('#assignmentStudent option').count(), 1);
        const invalid = await setup();
        await rename(invalid, '../bad.png'); assert.match(await invalid.locator('#statusMessage').textContent(), /Invalid PNG/);
        await invalid.evaluate(() => __project.add('b-collision.PNG'));
        await rename(invalid, 'B-Collision.png'); assert.match(await invalid.locator('#statusMessage').textContent(), /collision/);
        assert.equal(await invalid.evaluate(() => __project.calls.moves), 0);
        const cancelled = await setup();
        cancelled.removeAllListeners('dialog'); cancelled.on('dialog', d => d.dismiss());
        await rename(cancelled, 'B-Cancelled.png'); assert.match(await cancelled.locator('#statusMessage').textContent(), /cancelled/);
        await cancelled.locator('#saveTxtBtn').click(); await idle(cancelled);
        assert.match(await cancelled.locator('#statusMessage').textContent(), /cancelled/);
        assert.equal(await cancelled.evaluate(() => __project.calls.requests), 0);
        await cancelled.evaluate(() => { __project.flags.cancel = true; });
        await cancelled.locator('#selectFolderBtn').click(); await idle(cancelled);
        assert.match(await cancelled.locator('#statusMessage').textContent(), /cancelled/);
        assert(await cancelled.locator('#selectFolderBtn').isEnabled());
        assert.equal(await cancelled.locator('.card').count(), 1, 'cancelled picker retains current project');
        const pickDenied = await setup({ pickDenied: true });
        assert.match(await pickDenied.locator('#statusMessage').textContent(), /permission denied/);
        assert(await pickDenied.locator('#selectFolderBtn').isEnabled());
        const missingFolder = await setup({ missingPictures: true });
        assert.match(await missingFolder.locator('#statusMessage').textContent(), /grade10Pictures/);
        // No filesystem API: fallback uses the same rendering/filter/list code.
        const fallbackContext = await browser.newContext({ acceptDownloads: true }); contexts.push(fallbackContext);
        await fallbackContext.addInitScript(() => { window.showDirectoryPicker = undefined; });
        const fallback = await fallbackContext.newPage(); fallback.on('pageerror', e => errors.push(e.message));
        await fallback.goto(base + 'student-portraits/manager/index.html');
        await fallback.locator('#fallbackPngInput').setInputFiles({ name: 'E-Fallback.png', mimeType: 'image/png', buffer: png }); await idle(fallback);
        await fallback.locator('#fallbackTxtInput').setInputFiles({ name: 'file_names.txt', mimeType: 'text/plain', buffer: Buffer.from('stale.png\n') }); await idle(fallback);
        assert.equal(await fallback.locator('#missingPngCount').textContent(), '1');
        assert(await fallback.locator('[data-rename]').isDisabled());
        const download = fallback.waitForEvent('download'); await fallback.locator('#downloadBtn').click();
        const downloaded = await download; assert.equal(downloaded.suggestedFilename(), 'file_names.txt');
        assert.equal(fs.readFileSync(await downloaded.path(), 'utf8'), 'E-Fallback.png\n');
        assert.deepEqual(errors, []);
    } finally { for (const context of contexts) await context.close(); }
};
