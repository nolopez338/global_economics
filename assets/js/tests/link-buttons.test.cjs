const { test } = require('node:test');
const assert = require('node:assert/strict');
const { classify } = require('../link-buttons.js');
const base = { baseURL: 'http://localhost:8000/global_economics/grade10/src/G10_T2.html', siteBase: 'http://localhost:8000/global_economics/' };
const cases = [
  ['../../index.html', 'internal'], ['/global_economics/grade11/', 'internal'],
  ['https://nolopez338.github.io/global_economics/grade11/', 'internal'],
  ['https://nolopez338.github.io/global_economics', 'internal'],
  ['https://nolopez338.github.io/another-project/', 'external'],
  ['/global_economics-other/page', 'external'], ['/outside/', 'external'],
  ['https://example.org/lesson', 'external'], ['https://example.org/page.php?a=1#part', 'external'],
  ['https://example.org/UPPER.PDF?download=1#page=3', 'pdf'],
  ['../../book/a%20file%2EPdF?x=1#p2', 'pdf'],
  ['//example.org/table.XLSX', 'excel'], ['https://youtube.com/file.pdf', 'pdf'],
  ['https://www.youtube.com/watch?v=abc&t=1422s', 'youtube'],
  ['https://m.youtube.com/shorts/abc', 'youtube'], ['https://youtu.be/abc?t=3', 'youtube'],
  ['https://www.youtube-nocookie.com/embed/abc', 'youtube'],
  ['https://youtube.com/playlist?list=abc', 'youtube'],
  ['https://youtube.com.evil.example/watch?v=a', 'external'],
  ['https://notyoutube.com/watch?v=a', 'external'],
  ['https://youtube.com@evil.example/watch', 'external'],
  ['#part', null], ['  #part', null], ['mailto:teacher@example.org', null],
  ['tel:1234567', null], ['javascript:alert(1)', null], ['data:application/pdf;base64,AA', null],
  ['file.zip', null], ['file.csv', null], ['file.tex', null], ['image.svg', null],
  ['blob:http://localhost:8000/id', null], ['', null],
];
for (const [href, expected] of cases) test(href || '(empty)', () => assert.equal(classify(href, base), expected));
for (const [category, extensions] of Object.entries({excel: ['xls','xlsx','xlsm','xlsb','xlt','xltx','xltm'], word: ['doc','docx','docm','dot','dotx','dotm']})) {
  for (const extension of extensions) test(extension, () => assert.equal(classify('https://example.org/file.' + extension.toUpperCase() + '?x=1#part', base), category));
}
test('verified source metadata and download filenames classify ambiguous endpoints', () => {
  assert.equal(classify('https://files.example/download?id=1', {...base, category: 'word'}), 'word');
  assert.equal(classify('blob:http://localhost:8000/id', {...base, download: 'Report.XLSM'}), 'excel');
  assert.equal(classify('blob:http://localhost:8000/id', {...base, category: 'pdf'}), 'pdf');
  assert.equal(classify('https://files.example/download', {...base, download: ''}), null);
  assert.equal(classify('file.pdf', {...base, category: 'word'}), 'pdf');
  assert.equal(classify('mailto:a@example.org', {...base, category: 'pdf'}), null);
});
test('labels and arbitrary query text never identify a document', () => {
  assert.equal(classify('https://example.org/reference?topic=PDF', {...base, label:'Download Excel PDF'}), 'external');
  assert.equal(classify('blob:http://localhost:8000/fake.pdf', base), null);
  assert.equal(classify('https://example.org/download', {...base, download:'pdf'}), null);
});
