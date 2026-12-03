// Shared rendered-color assertions. Expected contexts come from semantic DOM
// hooks, independently of the component's resolved custom properties.
const assert = require('node:assert/strict');
const contexts = {
  slides: [37, 99, 235], outline: [37, 99, 235],
  'classroom-activities': [21, 128, 61], 'practice-activities': [180, 83, 9],
  grade10: [27, 82, 160], grade11: [11, 98, 91], shared: [46, 64, 87]
};
const rgb = values => `rgb(${values.join(', ')})`;
const channels = color => color.match(/[\d.]+/g).slice(0, 3).map(Number);
const mix = (a, b, weight) => rgb(a.map((v, i) => Math.round(v * weight + b[i] * (1 - weight))));
const luminance = color => channels(color).map(v => {
  v /= 255; return v <= .04045 ? v / 12.92 : ((v + .055) / 1.055) ** 2.4;
}).reduce((sum, v, i) => sum + v * [.2126, .7152, .0722][i], 0);
const contrast = (a, b) => {
  const x = luminance(a), y = luminance(b);
  return (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
};
const near = (actual, expected, label) => assert(channels(actual).every((v, i) => Math.abs(v - channels(expected)[i]) <= 1), `${label}: ${actual} / expected ${expected}`);

// Serializable browser callback. Canvas normalizes color-mix's color(srgb …)
// computed values to the same 8-bit sRGB representation as legacy rgb().
function sampleButton(a) {
  const canvas = document.createElement('canvas'); canvas.width = canvas.height = 1;
  const ctx = canvas.getContext('2d', {willReadFrequently: true});
  const color = value => {
    ctx.clearRect(0, 0, 1, 1); ctx.fillStyle = value; ctx.fillRect(0, 0, 1, 1);
    return `rgb(${[...ctx.getImageData(0, 0, 1, 1).data].slice(0, 3).join(', ')})`;
  };
  const c = getComputedStyle(a), before = getComputedStyle(a, '::before'), after = getComputedStyle(a, '::after');
  const role = a.closest('[data-pdf-context]')?.dataset.pdfContext;
  const material = a.closest('.material-category');
  const materialRole = ['slides', 'classroom-activities', 'practice-activities'].find(r => material?.classList.contains('material-' + r));
  const theme = a.closest('[data-link-theme],.theme-grade10,.theme-grade11,.theme-main');
  const palette = theme?.dataset.linkTheme || (theme?.classList.contains('theme-grade10') ? 'grade10' : theme?.classList.contains('theme-grade11') ? 'grade11' : 'shared');
  return {
    href: a.getAttribute('href'), text: a.textContent.trim().slice(0, 100), categories: [...a.classList].filter(x => /^link-button--/.test(x)),
    color: color(c.color), bg: color(c.backgroundColor), border: color(c.borderTopColor), iconColor: color(before.backgroundColor),
    badgeColor: color(after.color), badgeBg: color(after.backgroundColor), badgeBorder: color(after.borderTopColor),
    outline: color(c.outlineColor), outlineWidth: parseFloat(c.outlineWidth), outlineStyle: c.outlineStyle, shadow: c.boxShadow,
    filter: c.filter, focus: a.matches(':focus-visible'), active: a.matches(':active'), transition: c.transitionDuration,
    before: before.content, mask: before.maskImage, after: after.content, display: c.display, visible: !!a.getClientRects().length,
    iconWidth: before.width, shrink: before.flexShrink, legacyIcons: a.querySelectorAll('.youtube-logo,.youtube-play-icon,.coevaluation-excel-download svg').length,
    expectedContext: role || materialRole || palette,
    resolvedContext: color(c.getPropertyValue('--pdf-color').trim() || '#2e4057'),
    dark: document.documentElement.dataset.teacherTheme === 'dark' || document.body.classList.contains('dark-theme')
  };
}

function assertPdf(a, label, state = 'default', expectedContext = a.expectedContext) {
  const base = contexts[expectedContext]; assert(base, `${label}: known context ${expectedContext}`);
  near(a.resolvedContext, rgb(base), `${label}: inherited context`);
  const surface = a.dark ? [15, 23, 42] : [255, 255, 255];
  const tint = (a.dark ? {default: .2, hover: .3, active: .4} : {default: .07, hover: .12, active: .18})[state === 'focus' ? 'default' : state];
  near(a.bg, mix(base, surface, tint), `${label} ${state}: contextual surface`);
  near(a.color, mix(base, a.dark ? [255, 255, 255] : [15, 23, 42], a.dark ? .35 : .78), `${label}: foreground`);
  assert(contrast(a.color, a.bg) >= 4.5, `${label} ${state}: AA text contrast ${contrast(a.color, a.bg).toFixed(2)}`);
  assert.equal(a.iconColor, a.color, `${label}: document inherits foreground`);
  assert(contrast(a.iconColor, a.bg) >= 3, `${label}: visible icon`);
  assert.equal(a.border, a.color, `${label}: contextual border`);
  assert(contrast(a.border, a.bg) >= 3, `${label}: visible border`);
  assert.equal(a.badgeBg, 'rgb(131, 24, 67)', `${label}: burgundy badge only`);
  assert.equal(a.badgeColor, 'rgb(255, 255, 255)');
  assert(contrast(a.badgeColor, a.badgeBg) >= 4.5, `${label}: badge text`);
  assert(contrast(a.dark ? a.badgeBorder : a.badgeBg, a.bg) >= 3, `${label}: badge boundary`);
  assert.equal(a.before, '""'); assert(a.mask.includes('/pdf.svg'), `${label}: one document mask`);
  assert.equal(a.after, '"PDF"'); assert.equal(a.legacyIcons, 0);
  assert.equal(a.filter, 'none', `${label}: do not dim badge or contextual colors`);
  if (state === 'focus') {
    assert(a.focus && a.outlineWidth >= 3 && a.outlineStyle === 'solid', `${label}: visible keyboard focus`);
    assert.equal(a.outline, a.color);
    assert(contrast(a.outline, rgb(surface)) >= 3, `${label}: focus ring against separating surface`);
  }
}
module.exports = {sampleButton, assertPdf, contrast, near};
