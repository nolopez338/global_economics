/* Shared conventions only. Filesystem access belongs to Manager. */
(function (root) {
    'use strict';
    const group = name => name.match(/^([A-E])-/i)?.[1].toUpperCase() || null;
    const api = { group };
    if (typeof module === 'object' && module.exports) module.exports = api;
    else root.PortraitFilenames = api;
})(globalThis);
