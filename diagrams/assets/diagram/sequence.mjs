// sequence.mjs: UML 2.5.1 sequence diagrams for make.mjs (spec.type === "sequence").
//
// {
//   "type": "sequence", "title": "...", "desc": "...", "theme": {...},
//   "participants": [{"id": "u", "name": "Customer", "kind": "actor"}, {"id": "api", "name": "OrderApi"}],
//   "messages": [
//     {"from": "u", "to": "api", "label": "place(order)"},                       // kind: sync (default) | async | return | create | destroy | self
//     {"from": "api", "to": "u", "label": "receipt", "kind": "return"},
//     {"op": "alt", "guard": "paid", "rows": [ ...messages ], "else": [{"guard": "else", "rows": [ ...messages ]}]}   // combined fragment
//   ]
// }
// Sync messages open an activation bar on the receiver that the next return from that receiver closes.

const g4 = v => Math.round(v / 4) * 4;
const up4 = v => Math.ceil(v / 4) * 4, up8 = v => Math.ceil(v / 8) * 8;

export function buildSequence(spec, { themeCss, esc }) {
  const id = spec.id || 'dg';
  const P = spec.participants || [];
  if (!P.length) throw new Error('sequence: participants is empty');
  const idx = new Map(P.map((p, i) => [p.id, i]));
  if (idx.size !== P.length) throw new Error('sequence: duplicate participant id');
  const TH = spec.theme || {};
  const rad = TH.radius != null && Number.isFinite(+TH.radius) ? Math.max(0, +TH.radius) : null;
  const bw = TH.border != null && Number.isFinite(+TH.border) ? Math.max(0, +TH.border) : null;
  const inkLine = TH.borderColor === 'ink', mono = TH.labels === 'mono';
  const KINDS = ['sync', 'async', 'return', 'create', 'destroy', 'self'];

  // ---- layout: columns, then rows top to bottom (fragments nest)
  const colW = Math.max(176, ...P.map(p => up8(String(p.name).length * 8.2 + 48)));
  const X0 = 40 + colW / 2, px = i => X0 + i * colW;
  const HEAD_Y = 132, HEAD_H = 44, ACTOR_H = 76;
  const created = new Map();         // participant index -> y of its creation message
  let y = HEAD_Y + ACTOR_H + 32;
  const items = [];                  // {type:'msg'|'frag'|'else'|'end', ...}
  const open = new Map();            // participant index -> stack of activation start y
  const bars = [];
  const destroyed = new Map();
  const ROW = 48;

  function walk(rows, depth) {
    let lo = Infinity, hi = -Infinity;
    for (const r of rows) {
      if (r.op) {
        const top = y; y += 36;
        const inner = walk(r.rows || [], depth + 1);
        const seg = [{ guard: r.guard, top, lo: inner.lo, hi: inner.hi }];
        const mids = [];
        for (const el of r.else || []) {
          mids.push({ y, guard: el.guard });
          y += 28;
          const w = walk(el.rows || [], depth + 1);
          inner.lo = Math.min(inner.lo, w.lo); inner.hi = Math.max(inner.hi, w.hi);
        }
        y += 12;
        items.push({ type: 'frag', op: r.op, guard: r.guard, top, bottom: y, lo: inner.lo, hi: inner.hi, depth, mids });
        lo = Math.min(lo, inner.lo); hi = Math.max(hi, inner.hi);
        y += 20;
        continue;
      }
      const kind = r.kind || (r.from === r.to ? 'self' : 'sync');
      if (!KINDS.includes(kind)) throw new Error(`sequence: unknown message kind "${kind}"; known: ${KINDS.join(', ')}`);
      const a = idx.get(r.from), b = idx.get(r.to);
      if (a == null || b == null) throw new Error(`sequence: message ${r.from}>${r.to}: unknown participant`);
      if (kind === 'self') { items.push({ type: 'msg', kind, a, b: a, y: y + 12, label: r.label }); lo = Math.min(lo, a); hi = Math.max(hi, a + 0.6); y += ROW + 16; continue; }
      if (a === b) throw new Error(`sequence: message ${r.from}>${r.to} goes to itself; use kind "self"`);
      if (kind === 'create') created.set(b, y + 12);
      if (kind === 'destroy') destroyed.set(b, y + 12);
      const m = { type: 'msg', kind, a, b, y: y + 12, label: r.label };
      items.push(m);
      if (kind === 'sync' || kind === 'create') { if (!open.has(b)) open.set(b, []); open.get(b).push(m.y); }
      if (kind === 'return' && open.get(a)?.length) bars.push({ p: a, y1: open.get(a).pop(), y2: m.y });
      lo = Math.min(lo, a, b); hi = Math.max(hi, a, b);
      y += ROW;
    }
    return { lo: Number.isFinite(lo) ? lo : 0, hi: Number.isFinite(hi) ? hi : 0 };
  }
  walk(spec.messages || [], 0);
  const endY = y + 8;
  for (const [p, st] of open) for (const y1 of st) bars.push({ p, y1, y2: endY - 8 });
  const W = up4(Math.max(80 + P.length * colW, 80 + 15 * (spec.title || '').length));
  const H = up4(endY + 40);

  // ---- svg
  const out = [];
  const add = s => out.push(s);
  add(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${H}" width="${W}" height="${H}" role="img" aria-labelledby="${id}-title ${id}-desc" data-diagram="1" data-uml="sequence">`);
  add(`<title id="${id}-title">${esc(spec.title)}</title>`);
  add(`<desc id="${id}-desc">${esc(spec.desc || spec.subtitle || spec.title)}</desc>`);
  add(`<style>${themeCss(spec.theme)}</style>`);
  add(`<marker id="${id}-sf" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M1,1 L11,6 L1,11 Z" fill="var(--line)" stroke="var(--line)" stroke-width="1" stroke-linejoin="round"/></marker>`);
  add(`<marker id="${id}-so" viewBox="0 0 12 12" refX="11" refY="6" markerWidth="13" markerHeight="13" markerUnits="userSpaceOnUse" orient="auto"><path d="M1.5,1.5 L10.5,6 L1.5,10.5" fill="none" stroke="var(--line)" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/></marker>`);
  add(`<rect width="${W}" height="${H}" fill="var(--surface)"/>`);
  add(`<text x="40" y="64" font-size="28" font-weight="650" letter-spacing="-0.4">${esc(spec.title)}</text>`);
  if (spec.subtitle) add(`<text class="l" x="40" y="92" font-size="15">${esc(spec.subtitle)}</text>`);

  const sk = inkLine ? 'var(--ink)' : 'var(--line)';
  const nodeR = rad ?? 8;

  // fragments first so lines draw over them
  for (const f of items.filter(i => i.type === 'frag')) {
    const x1 = g4(px(f.lo) - colW / 2 + 12 + f.depth * 8), x2 = g4(px(f.hi) + colW / 2 - 12 - f.depth * 8);
    const tag = String(f.op), tw = up4(tag.length * 8 + 20);
    add(`<g data-fragment="${esc(tag)}"><rect x="${x1}" y="${f.top}" width="${x2 - x1}" height="${f.bottom - f.top}" rx="0" fill="none" stroke="${sk}" stroke-width="${bw ?? 1.25}"/>` +
      `<path d="M${x1},${f.top} H${x1 + tw} V${f.top + 14} L${x1 + tw - 10},${f.top + 24} H${x1} Z" fill="var(--zone)" stroke="${sk}" stroke-width="${bw ?? 1.25}"/>` +
      `<text class="${mono ? 'm' : ''}" x="${x1 + 8}" y="${f.top + 17}" font-size="12" font-weight="650">${esc(tag)}</text>` +
      (f.guard ? `<text class="l" x="${x1 + tw + 10}" y="${f.top + 18}" font-size="12" paint-order="stroke" stroke="var(--surface)" stroke-width="4">[${esc(f.guard)}]</text>` : '') +
      f.mids.map(m => `<line x1="${x1}" y1="${m.y}" x2="${x2}" y2="${m.y}" stroke="${sk}" stroke-width="1.25" stroke-dasharray="6 5"/>${m.guard ? `<text class="l" x="${x1 + 10}" y="${m.y + 17}" font-size="12" paint-order="stroke" stroke="var(--surface)" stroke-width="4">[${esc(m.guard)}]</text>` : ''}`).join('') + '</g>');
  }

  // lifelines, activations, participant heads
  P.forEach((p, i) => {
    const cx = px(i), actor = p.kind === 'actor';
    const top = created.has(i) ? created.get(i) - HEAD_H / 2 : HEAD_Y;
    const hh = actor ? ACTOR_H : HEAD_H;
    const w = w0(p);
    const lifeStart = top + hh, lifeEnd = destroyed.has(i) ? destroyed.get(i) : endY;
    add(`<line data-lifeline="${esc(p.id)}" x1="${cx}" y1="${lifeStart}" x2="${cx}" y2="${lifeEnd}" stroke="${sk}" stroke-width="1.25" stroke-dasharray="7 6"/>`);
    for (const b of bars.filter(b => b.p === i)) add(`<rect data-activation="${esc(p.id)}" x="${cx - 6}" y="${b.y1 - 6}" width="12" height="${Math.max(12, b.y2 - b.y1 + 12)}" fill="var(--surface)" stroke="${sk}" stroke-width="1.25"/>`);
    if (destroyed.has(i)) add(`<path d="M${cx - 9},${lifeEnd - 9} L${cx + 9},${lifeEnd + 9} M${cx + 9},${lifeEnd - 9} L${cx - 9},${lifeEnd + 9}" stroke="var(--ink)" stroke-width="2.25" stroke-linecap="round"/>`);
    if (actor) {
      const hy = top + 4;
      add(`<g data-node="${esc(p.id)}" data-shape="actor"><rect data-box="1" x="${cx - w / 2}" y="${top}" width="${w}" height="${hh}" fill="none" stroke="none"/>` +
        `<circle cx="${cx}" cy="${hy + 8}" r="8" fill="none" stroke="var(--ink)" stroke-width="2"/><path d="M${cx},${hy + 16} V${hy + 38} M${cx - 14},${hy + 24} H${cx + 14} M${cx},${hy + 38} L${cx - 11},${hy + 52} M${cx},${hy + 38} L${cx + 11},${hy + 52}" stroke="var(--ink)" stroke-width="2" fill="none" stroke-linecap="round" stroke-linejoin="round"/>` +
        `<text x="${cx}" y="${top + hh + 16}" font-size="14" font-weight="650" text-anchor="middle">${esc(p.name)}</text></g>`);
    } else {
      add(`<g data-node="${esc(p.id)}" data-shape="participant"><rect data-box="1" x="${cx - w / 2}" y="${top}" width="${w}" height="${hh}" rx="${nodeR}" fill="var(--node)" stroke="${inkLine ? 'var(--ink)' : 'var(--hair)'}" stroke-width="${bw ?? 1.5}"/>` +
        `<text class="${mono ? 'm' : ''}" x="${cx}" y="${top + hh / 2 + 5}" font-size="14" font-weight="650" text-anchor="middle">${esc(p.name)}</text></g>`);
    }
  });

  // messages
  for (const m of items.filter(i => i.type === 'msg')) {
    const ax = px(m.a), bx = px(m.b), dir = Math.sign(bx - ax) || 1;
    const dashed = m.kind === 'return' || m.kind === 'create';
    const head = (m.kind === 'sync' || m.kind === 'destroy') ? 'sf' : 'so';
    const lx = Math.abs(bx - ax) / 2 + Math.min(ax, bx);
    if (m.kind === 'self') {
      add(`<g data-msg="${esc(P[m.a].id)}>${esc(P[m.a].id)}" data-uml="self"><path d="M${ax + 6},${m.y} H${ax + 44} V${m.y + 20} H${ax + 6}" fill="none" stroke="${sk}" stroke-width="1.75" stroke-linejoin="round" marker-end="url(#${id}-sf)"/>` +
        `<text x="${ax + 52}" y="${m.y + 14}" font-size="13">${esc(m.label || '')}</text></g>`);
      continue;
    }
    const x1 = ax + dir * (bars.some(b => b.p === m.a && b.y1 - 6 <= m.y && b.y2 + 6 >= m.y) ? 6 : 0), x2 = bx - dir * (m.kind === 'create' ? w0(P[m.b]) / 2 + 2 : (bars.some(b => b.p === m.b && b.y1 - 6 <= m.y && b.y2 + 6 >= m.y) ? 6 : 0)) ;
    add(`<g data-msg="${esc(P[m.a].id)}>${esc(P[m.b].id)}" data-uml="${m.kind}"><path d="M${x1},${m.y} H${x2}" fill="none" stroke="${sk}" stroke-width="1.75"${dashed ? ' stroke-dasharray="7 5"' : ''} marker-end="url(#${id}-${head})"/>` +
      `<text x="${lx}" y="${m.y - 8}" font-size="13" text-anchor="middle">${esc(m.kind === 'create' && m.label ? `«create» ${m.label}` : m.label || '')}</text></g>`);
  }
  add('</svg>');
  return out.join('\n') + '\n';

  function w0(p) { return up8(Math.max(96, String(p.name).length * 8.2 + 32)); }
}
