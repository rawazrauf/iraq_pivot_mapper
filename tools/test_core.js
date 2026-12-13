const IPM = require('./core.js') /* extract the CORE block of index.html to tools/core.js */; const { DOMParser } = require('@xmldom/xmldom'); const assert = require('assert');
const K = require('../candidates/Karbala.json');
const cands = K.rows.map(([id, lon, lat, r, score]) => ({ id, lon, lat, r, score }));
const B = IPM.batches(cands);
const n = B.map(b => b.list.length), km = B.map(b => [(b.bbox[2]-b.bbox[0])*111*Math.cos(32.6*Math.PI/180), (b.bbox[3]-b.bbox[1])*111]);
console.log('batches', B.length, 'max per batch', Math.max(...n), 'median', n.sort((a,b)=>a-b)[n.length>>1], 'max extent km', Math.max(...km.map(k=>k[0])).toFixed(1), Math.max(...km.map(k=>k[1])).toFixed(1));
assert(B.reduce((s,b)=>s+b.list.length,0) === cands.length); assert(Math.max(...n) <= 100);
assert.strictEqual(IPM.circle(44, 32.6, 300).length, 32);
// synthetic OSM
const c = { lon: 44.0, lat: 32.6, r: 300 };
let nid = 1; const xmlCircle = (r, tags, dx = 0, nn = 24) => { const f = IPM.frame(c.lon, c.lat); let s = '', ids = [];
  for (let i = 0; i < nn; i++) { const a = 2*Math.PI*i/nn; const [lo, la] = f.from([dx + r*Math.sin(a), r*Math.cos(a)]); s += `<node id="${nid}" version="1" lat="${la}" lon="${lo}"/>`; ids.push(nid++); }
  return { nodes: s, ids }; };
const wayXml = (id, ids, tags) => `<way id="${id}" version="3">${[...ids, ids[0]].map(i => `<nd ref="${i}"/>`).join('')}${Object.entries(tags).map(([k,v])=>`<tag k="${k}" v="${v}"/>`).join('')}</way>`;
const run = (body) => IPM.check(c, IPM.parseOSM(`<osm>${body}</osm>`, DOMParser));
let a = xmlCircle(300); console.log('pivot same', run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland', irrigation: 'pivot' })).kind);
a = xmlCircle(345); console.log('pivot 15% larger', run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland', irrigation: 'pivot' })).kind);
a = xmlCircle(260); console.log('pivot 13% smaller', run(a.nodes + wayXml(1, a.ids, { irrigation: 'pivot' })).kind);
a = xmlCircle(300); const tg = run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland' })); console.log('round farmland no tag', tg.kind);
a = xmlCircle(1500, 0, 0, 4); console.log('big block', run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland' })).kind, run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland' })).why);
a = xmlCircle(300, 0, 400); console.log('partial overlap', run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland' })).why);
a = xmlCircle(300, 0, 700); console.log('neighbour touching', run(a.nodes + wayXml(1, a.ids, { landuse: 'farmland', irrigation: 'pivot' })).kind);
console.log('pivot node', run(`<node id="9" version="1" lat="${c.lat}" lon="${c.lon}"><tag k="irrigation" v="pivot"/></node>`).kind);
console.log('empty', run('').kind);
// multipolygon made of two halves
a = xmlCircle(300); const h = a.ids.length / 2;
const w1 = `<way id="11" version="1">${a.ids.slice(0, h + 1).map(i=>`<nd ref="${i}"/>`).join('')}</way>`, w2 = `<way id="12" version="1">${[...a.ids.slice(h), a.ids[0]].map(i=>`<nd ref="${i}"/>`).join('')}</way>`;
console.log('multipolygon pivot', run(a.nodes + w1 + w2 + `<relation id="5" version="2"><member type="way" ref="12" role="outer"/><member type="way" ref="11" role="outer"/><tag k="type" v="multipolygon"/><tag k="landuse" v="farmland"/><tag k="irrigation" v="pivot"/></relation>`).kind);
console.log('incomplete farmland relation', run(`<relation id="6" version="1"><member type="way" ref="99" role="outer"/><tag k="type" v="multipolygon"/><tag k="landuse" v="farmland"/></relation>`).kind);
// osmChange
const ch = IPM.osmChange(123, [c], [{ area: tg.area }]);
new DOMParser({ onError: (l, m) => { throw new Error(m); } }).parseFromString(ch, 'text/xml');
console.log('osmChange nodes', (ch.match(/<node /g)||[]).length, 'ways', (ch.match(/<way /g)||[]).length, ch.includes('<modify><way id="1" version="3"'), ch.length);
