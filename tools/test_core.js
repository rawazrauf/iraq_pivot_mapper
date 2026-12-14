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
// ---- v0.4: fit, refit, replace outline ----
const P = body => IPM.parseOSM(`<osm>${body}</osm>`, DOMParser);
let q = xmlCircle(300); let k = IPM.check(c, P(q.nodes + wayXml(1, q.ids, { landuse: 'farmland' })));
console.log('good untagged circle:', k.kind, Math.round(k.fit * 100) + '%');
q = xmlCircle(240, 0, 60, 16); k = IPM.check(c, P(q.nodes + wayXml(2, q.ids, { landuse: 'farmland' })));
console.log('smaller+offset untagged:', k.kind, Math.round(k.fit * 100) + '%', '|', k.why);
q = xmlCircle(230, 0, 0, 16); k = IPM.check(c, P(q.nodes + wayXml(3, q.ids, { landuse: 'farmland', irrigation: 'pivot' })));
console.log('too-small pivot-tagged:', k.kind, Math.round(k.fit * 100) + '%');
q = xmlCircle(298); k = IPM.check(c, P(q.nodes + wayXml(4, q.ids, { landuse: 'farmland', irrigation: 'pivot' })));
console.log('good pivot-tagged:', k.kind);
// replace: clean way
q = xmlCircle(240, 0, 60, 16); let o = P(q.nodes + wayXml(5, q.ids, { landuse: 'farmland' })); k = IPM.check(c, o);
console.log('replaceCheck clean:', IPM.replaceCheck(k.area, o));
const ch2 = IPM.osmChange(99, [], [], [{ c, area: k.area }], o);
new DOMParser({ onError: (l, m) => { throw new Error(m); } }).parseFromString(ch2, 'text/xml');
console.log('replace xml: new nodes', (ch2.match(/<create>.*<\/create>/)[0].match(/<node /g) || []).length,
  '| way nds', (ch2.match(/<way id="5"[^]*?<\/way>/)[0].match(/<nd /g) || []).length,
  '| deleted old', (ch2.match(/<delete if-unused="true">.*<\/delete>/)[0].match(/<node /g) || []).length,
  '| tags', /irrigation" v="pivot"/.test(ch2) && /landuse" v="farmland"/.test(ch2));
// shared node
q = xmlCircle(240, 0, 60, 16); o = P(q.nodes + wayXml(6, q.ids, { landuse: 'farmland' }) + `<way id="7" version="1"><nd ref="${q.ids[0]}"/><nd ref="${q.ids[1]}"/><tag k="highway" v="track"/></way>`);
k = IPM.check(c, o); console.log('shared node:', IPM.replaceCheck(k.area, o));
// tagged node
q = xmlCircle(240, 0, 60, 16); let nodesT = q.nodes.replace(`<node id="${q.ids[3]}" version="1" lat`, `<node id="${q.ids[3]}" version="1" lat`).replace(new RegExp(`(<node id="${q.ids[3]}"[^/]*)/>`), '$1><tag k="man_made" v="water_well"/></node>');
o = P(nodesT + wayXml(8, q.ids, { landuse: 'farmland' })); k = IPM.check(c, o); console.log('tagged node:', IPM.replaceCheck(k.area, o));
