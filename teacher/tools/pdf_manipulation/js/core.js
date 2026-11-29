export const LIMITS = {file: 50 * 1024 ** 2, total: 150 * 1024 ** 2, pages: 500, pixels: 24_000_000, images: 100};
export function ranges(text, count) {
  if (!text.trim()) throw Error('Enter pages, for example 1-3, 5, 8-10.');
  const seen = new Set();
  return text.split(',').map(part => {
    const m = part.trim().match(/^(\d+)(?:\s*-\s*(\d+))?$/);
    if (!m) throw Error('Use page numbers and ranges separated by commas.');
    const a = +m[1], b = +(m[2] || m[1]);
    if (a > b) throw Error('Range starts must be at or before their ends.');
    if (a < 1 || b > count) throw Error(`Choose pages from 1 to ${count}.`);
    const group = [];
    for (let n = a; n <= b; n++) {
      if (seen.has(n)) throw Error(`Page ${n} is repeated. Remove overlapping ranges.`);
      seen.add(n); group.push(n - 1);
    }
    return group;
  });
}
export function groupsFor(mode, count, text, every, separate) {
  if (mode === 'each') return Array.from({length: count}, (_, i) => [i]);
  if (mode === 'every') {
    if (!Number.isInteger(every) || every < 1 || every > count) throw Error(`Enter a whole number from 1 to ${count}.`);
    return Array.from({length: Math.ceil(count / every)}, (_, i) => Array.from({length: Math.min(every, count - i * every)}, (_, j) => i * every + j));
  }
  const groups = ranges(text, count);
  return separate && mode === 'ranges' ? groups : [groups.flat()];
}
export function placement(iw, ih, size, orientation, margin, fit) {
  let [w, h] = size === 'image' ? [iw * .75, ih * .75] : size === 'letter' ? [612, 792] : [595.276, 841.89];
  if (size !== 'image' && orientation === 'landscape') [w,h] = [h,w];
  const m = size === 'image' ? 0 : margin * 72 / 25.4;
  const s = (fit === 'fill' ? Math.max : Math.min)((w - 2*m)/iw, (h - 2*m)/ih);
  return {w,h,m,x:(w-iw*s)/2,y:(h-ih*s)/2,iw:iw*s,ih:ih*s};
}
export function sniff(b) {
  if (new TextDecoder().decode(b.slice(0, 5)) === '%PDF-') return 'pdf';
  if (b[0] === 255 && b[1] === 216 && b[2] === 255) return 'jpeg';
  if ([137,80,78,71,13,10,26,10].every((v,i)=>b[i]===v)) return 'png';
  return 'unknown';
}
export function safeName(s, fallback = 'classroom') {return (s.replace(/\.[^.]+$/, '').replace(/[^\w .-]/g, '_').trim().slice(0,80) || fallback);}
