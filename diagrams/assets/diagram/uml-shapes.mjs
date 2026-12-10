// uml-shapes.mjs: node shapes for the UML diagram types, used by make.mjs when a node has a "shape".
// Notation follows UML 2.5.1 (OMG formal/17-12-05). Sizes snap to the 4 px grid.
//
// shape            UML element
// initial          initial node / pseudostate (filled circle)
// final            activity final node / final state (bull's-eye)
// flowfinal        flow final node (circle with a cross)
// decision, merge  diamond (choice pseudostate, decision node, merge node)
// bar              fork or join bar ("dir": "v" for a vertical bar)
// state, action    rounded rectangle; "activities": ["entry / start()", "do / poll()"] for the internal compartment
// class            three compartments: name (with "stereotype", "abstract"), "attrs", "ops"; members are written
//                  "+ name: Type", "- name: Type", "# name(arg: Type): Return"
// component        rectangle with the component icon and a «component» stereotype
// node             three-dimensional box for a deployment node, with "stereotype": "device" | "execution environment"
// artifact         rectangle with a folded corner and an «artifact» stereotype
// actor            stick figure with the name below
// usecase          ellipse

const g4 = v => Math.round(v / 4) * 4;
const up4 = v => Math.ceil(v / 4) * 4;
const esc = s => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
const T = s => String(s ?? '');
const stereo = s => `«${s}»`;

export const SHAPES = ['initial', 'final', 'flowfinal', 'decision', 'merge', 'bar', 'state', 'action', 'class', 'component', 'node', 'artifact', 'actor', 'usecase'];

export function sizeOf(n) {
  const name = T(n.name), w0 = g4(n.w || 0);
  switch (n.shape) {
    case 'initial': return [24, 24];
    case 'final': case 'flowfinal': return [32, 32];
    case 'decision': case 'merge': return [40, 40];
    case 'bar': return n.dir === 'v' ? [8, Math.max(g4(n.h || 96), 32)] : [Math.max(w0, 32) || 96, 8];
    case 'actor': return [Math.max(w0, 64, up4(name.length * 8 + 16)), 96];
    case 'usecase': return [Math.max(w0, 140, up4(name.length * 8.4 + 48)), 64];
    case 'state': case 'action': {
      const acts = n.activities || [];
      const w = Math.max(w0, up4(name.length * 8.8 + 32), up4(Math.max(0, ...acts.map(a => T(a).length)) * 7 + 32), 96);
      return [w, acts.length ? up4(44 + acts.length * 18 + 8) : 56];
    }
    case 'class': {
      const attrs = n.attrs || [], ops = n.ops || [];
      const head = n.stereotype ? 44 : 28;
      const lines = [name.length * 9.2 + 24, T(n.stereotype).length * 7 + 40, ...attrs.map(a => T(a).length * 7.2 + 20), ...ops.map(o => T(o).length * 7.2 + 20)];
      return [Math.max(w0, up4(Math.max(...lines)), 120), up4(head + Math.max(attrs.length, 1) * 18 + 12 + Math.max(ops.length, 1) * 18 + 12)];
    }
    case 'component': return [Math.max(w0, up4(name.length * 8.8 + 64), 160), 72];
    case 'node': return [Math.max(w0, up4(name.length * 8.8 + 64), 180), 92];
    case 'artifact': return [Math.max(w0, up4(name.length * 8.8 + 56), 144), 72];
    default: return null;
  }
}

// draw(n, look): n carries x, y, w, h, cx, cy; look = { f (focal), stroke, sw, fill, nodeR }.
export function draw(n, look) {
  const { x, y, w, h, cx, cy } = n;
  const { f, stroke, sw, fill, nodeR } = look;
  const ink = 'var(--ink)';
  const box = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="none"/>`;
  const lbl = (txt, tx, ty, extra = '') => `<text x="${tx}" y="${ty}" ${extra}>${esc(txt)}</text>`;
  const name = T(n.name);
  switch (n.shape) {
    case 'initial':
      return `${box}<circle cx="${cx}" cy="${cy}" r="10" fill="${ink}"/>`;
    case 'final':
      return `${box}<circle cx="${cx}" cy="${cy}" r="12" fill="none" stroke="${ink}" stroke-width="2"/><circle cx="${cx}" cy="${cy}" r="7" fill="${ink}"/>`;
    case 'flowfinal':
      return `${box}<circle cx="${cx}" cy="${cy}" r="12" fill="none" stroke="${ink}" stroke-width="2"/><path d="M${cx - 6},${cy - 6} L${cx + 6},${cy + 6} M${cx + 6},${cy - 6} L${cx - 6},${cy + 6}" stroke="${ink}" stroke-width="2" fill="none"/>`;
    case 'decision': case 'merge':
      return `${box}<path d="M${cx},${y} L${x + w},${cy} L${cx},${y + h} L${x},${cy} Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>` +
        (name ? lbl(name, x + w + 6, y - 4, 'class="l" font-size="11"') : '');
    case 'bar':
      return `${box}<rect x="${x}" y="${y}" width="${w}" height="${h}" fill="${ink}"/>`;
    case 'state': case 'action': {
      const rx = Math.max(nodeR, n.shape === 'state' ? 12 : 10);  // the notation is a rounded rectangle; a square look does not override it
      const acts = n.activities || [];
      let s = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" rx="${rx}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      if (acts.length) {
        s += lbl(name, cx, y + 26, 'text-anchor="middle" font-size="15" font-weight="650"');
        s += `<line x1="${x}" y1="${y + 36}" x2="${x + w}" y2="${y + 36}" stroke="${stroke}" stroke-width="1"/>`;
        acts.forEach((a, i) => { s += lbl(a, x + 14, y + 36 + 20 + i * 18, 'class="m l" font-size="11"'); });
      } else s += lbl(name, cx, cy + 5, 'text-anchor="middle" font-size="15" font-weight="650"');
      return s;
    }
    case 'class': {
      const attrs = n.attrs || [], ops = n.ops || [];
      const head = n.stereotype ? 44 : 28, aH = Math.max(attrs.length, 1) * 18 + 12;
      let s = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" rx="${Math.min(nodeR, 4)}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      if (n.stereotype) s += lbl(stereo(n.stereotype), cx, y + 15, 'class="l" text-anchor="middle" font-size="11"');
      s += lbl(name, cx, y + head - 9, `text-anchor="middle" font-size="14" font-weight="650"${n.abstract ? ' font-style="italic"' : ''}`);
      s += `<line x1="${x}" y1="${y + head}" x2="${x + w}" y2="${y + head}" stroke="${stroke}" stroke-width="1"/>`;
      attrs.forEach((a, i) => { s += lbl(a, x + 10, y + head + 18 + i * 18, 'class="m" font-size="12"'); });
      s += `<line x1="${x}" y1="${y + head + aH}" x2="${x + w}" y2="${y + head + aH}" stroke="${stroke}" stroke-width="1"/>`;
      ops.forEach((o, i) => { s += lbl(o, x + 10, y + head + aH + 18 + i * 18, 'class="m" font-size="12"'); });
      return s;
    }
    case 'component': {
      const st = n.stereotype === false ? '' : stereo(n.stereotype || 'component');
      let s = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" rx="${Math.min(nodeR, 4)}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      // component icon, top right: a small rectangle with two tabs on its left edge
      const ix = x + w - 30, iy = y + 8;
      s += `<rect x="${ix}" y="${iy}" width="18" height="12" fill="none" stroke="${stroke}" stroke-width="1.25"/><rect x="${ix - 4}" y="${iy + 2}" width="8" height="3" fill="${fill}" stroke="${stroke}" stroke-width="1"/><rect x="${ix - 4}" y="${iy + 7}" width="8" height="3" fill="${fill}" stroke="${stroke}" stroke-width="1"/>`;
      if (st) s += lbl(st, cx - 8, y + 26, 'class="l" text-anchor="middle" font-size="11"');
      s += lbl(name, cx - 8, st ? y + 48 : cy + 5, 'text-anchor="middle" font-size="15" font-weight="650"');
      return s;
    }
    case 'node': {
      const d = 12, st = n.stereotype ? stereo(n.stereotype) : stereo('device');
      let s = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="none"/>`;
      s += `<path d="M${x},${y + d} L${x + d},${y} L${x + w},${y} L${x + w - d},${y + d} Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      s += `<path d="M${x + w - d},${y + d} L${x + w},${y} L${x + w},${y + h - d} L${x + w - d},${y + h} Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      s += `<rect x="${x}" y="${y + d}" width="${w - d}" height="${h - d}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>`;
      s += lbl(st, x + (w - d) / 2, y + d + 24, 'class="l" text-anchor="middle" font-size="11"');
      s += lbl(name, x + (w - d) / 2, y + d + 46, 'text-anchor="middle" font-size="15" font-weight="650"');
      return s;
    }
    case 'artifact': {
      const fold = 14;
      let s = `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="none"/>`;
      s += `<path d="M${x},${y} H${x + w - fold} L${x + w},${y + fold} V${y + h} H${x} Z" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/><path d="M${x + w - fold},${y} V${y + fold} H${x + w}" fill="none" stroke="${stroke}" stroke-width="${sw}"/>`;
      s += lbl(stereo(n.stereotype || 'artifact'), cx, y + 26, 'class="l" text-anchor="middle" font-size="11"');
      s += lbl(name, cx, y + 48, 'text-anchor="middle" font-size="15" font-weight="650" class="m"');
      return s;
    }
    case 'actor': {
      const top = y + 4;
      return `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="none"/>` +
        `<g fill="none" stroke="${ink}" stroke-width="2" stroke-linecap="round"><circle cx="${cx}" cy="${top + 10}" r="9"/><path d="M${cx},${top + 19} V${top + 50} M${cx - 16},${top + 30} H${cx + 16} M${cx},${top + 50} L${cx - 14},${top + 70} M${cx},${top + 50} L${cx + 14},${top + 70}"/></g>` +
        lbl(name, cx, y + h - 4, 'text-anchor="middle" font-size="13" font-weight="650"');
    }
    case 'usecase':
      return `<rect data-box="1" x="${x}" y="${y}" width="${w}" height="${h}" fill="none" stroke="none"/><ellipse cx="${cx}" cy="${cy}" rx="${w / 2}" ry="${h / 2}" fill="${fill}" stroke="${stroke}" stroke-width="${sw}"/>` +
        lbl(name, cx, cy + 5, 'text-anchor="middle" font-size="14" font-weight="650"');
    default: return '';
  }
}
