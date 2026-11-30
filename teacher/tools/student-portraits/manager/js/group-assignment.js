(function (root) {
    'use strict';
    function filename(name, group) {
        if (!/^[A-E]$/.test(group)) throw new Error('Choose a group from A–E.');
        return group + '-' + name.replace(/^[A-E]-/i, '');
    }
    const api = { filename };
    if (typeof module === 'object' && module.exports) module.exports = api;
    else root.PortraitGroups = api;
})(globalThis);
