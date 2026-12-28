// Game rules of the sandbox client. Formulas from docs/findings (Grow Castle 1.51.12, static analysis).
// Values in PLACEHOLDER are our own inventions, not the game's balance.
(function (root) {
"use strict";

const PLACEHOLDER = {monsterHp: 6, monsterDamage: 2, monsterGold: 10, bossHp: 60, castleHp: 100,
  heroDamage: 15, heroInterval: 0.75};
const SHAPE_SIZES = [5, 5, 5, 5, 5, 8, 8, 9, 9, 9, 9, 10];
const HP = [[0,.1],[20,.01],[50,.02],[80,.025],[150,.03],[200,.03],[300,.03],[400,.03],[500,.03],[600,.03],
  [700,.03],[800,.031],[900,.033],[1000,.042],[1250,.04],[1500,.04],[2000,.04],[4000,.04],[8000,.04],
  [20000,.04],[40000,.04],[60000,.04],[100000,.04],[200000,.04]];
const BOSS_HP = [[0,.115],[50,.05],[80,.1],[120,.1],[200,.1],[300,.1],[400,.1],[500,.1],[1000,.1],[2000,.1],
  [3000,.1],[5000,.1],[7500,.1],[1000,.1],[15000,.1]];

// MD5: the game derives each wave's formations from md5(wave).
function md5(text) {
  const bytes = [...new TextEncoder().encode(text)], len = bytes.length;
  bytes.push(128);
  while (bytes.length % 64 !== 56) bytes.push(0);
  for (let i = 0; i < 8; i++) bytes.push(Math.floor(len * 8 / 2 ** (8 * i)) & 255);
  const s = [7,12,17,22,5,9,14,20,4,11,16,23,6,10,15,21];
  let h = [0x67452301, 0xefcdab89, 0x98badcfe, 0x10325476];
  for (let o = 0; o < bytes.length; o += 64) {
    let [a, b, c, d] = h;
    for (let i = 0; i < 64; i++) {
      const r = i >> 4;
      const f = r === 0 ? (b & c) | (~b & d) : r === 1 ? (d & b) | (~d & c) : r === 2 ? b ^ c ^ d : c ^ (b | ~d);
      const g = r === 0 ? i : r === 1 ? (5 * i + 1) % 16 : r === 2 ? (3 * i + 5) % 16 : (7 * i) % 16;
      const w = bytes[o+4*g] | bytes[o+4*g+1] << 8 | bytes[o+4*g+2] << 16 | bytes[o+4*g+3] << 24;
      const x = (a + f + Math.floor(Math.abs(Math.sin(i + 1)) * 2 ** 32) + w) | 0;
      const n = s[r * 4 + i % 4];
      a = d; d = c; c = b; b = (b + (x << n | x >>> (32 - n))) | 0;
    }
    h = [a, b, c, d].map((v, i) => (h[i] + v) | 0);
  }
  return h.map(v => [0, 8, 16, 24].map(n => (v >>> n & 255).toString(16).padStart(2, "0")).join("")).join("");
}

const groups = w => Math.max(3, Math.min(18, Math.ceil(w / 2) + 2)) + Math.max(0, Math.min(19, Math.floor((w - 26) / 4)));
function monsters(w) {
  const n = groups(w);
  let seq = md5(String(w)), i = 0;
  while (seq.length < 3 * n - 1) seq += md5(seq[i++]);
  let total = 0;
  for (let k = 0; k < n; k++) total += SHAPE_SIZES[seq.charCodeAt(3 * k) % SHAPE_SIZES.length];
  return total;
}
function ramp(table, w) {
  let total = 0;
  for (const [start, slope] of table) {
    if (start >= w) break;
    total += slope * (w - start);
  }
  return total;
}
const isBoss = w => w % 5 === 0;
const multipliers = w => ({hp: 1 + ramp(HP, w), damage: 1 + .0115 * w, gold: 1 + .0275 * w, bossHp: 1 + ramp(BOSS_HP, w)});

const price = {
  castle: l => 100 * l * Math.min(25, Math.floor(l / 9) + 1),
  archer: l => l * Math.min(1000, 25 * (Math.floor(l / 15) + 1)),
  hero: l => l <= 199 ? 250 * l * (Math.floor(l / 20) + 1) : l <= 5000 ? 3000 * l : l < 10000 ? 4000 * l : 5000 * l,
};
const archerHit = l => 3 + 0.1275 * l;
const heroHit = l => PLACEHOLDER.heroDamage * (1 + 0.1 * (l - 1));
const castleHp = l => PLACEHOLDER.castleHp * l;
const ARCHER_INTERVAL = 0.75;
const dps = s => s.archers * archerHit(s.archer) / ARCHER_INTERVAL + heroHit(s.hero) / PLACEHOLDER.heroInterval;

const fresh = () => ({wave: 1, gold: 0, castle: 1, archer: 1, hero: 1, archers: 3});

// Save codes move between devices by copy and paste, so they are untrusted input.
function load(code) {
  const raw = JSON.parse(code), s = fresh();
  for (const k of Object.keys(s)) {
    const v = raw[k];
    if (!Number.isFinite(v) || v < (k === "gold" ? 0 : 1) || v > 1e15) throw new Error("bad save: " + k);
    s[k] = k === "gold" ? v : Math.floor(v);
  }
  if (s.wave > 1e6 || s.archers > 20) throw new Error("bad save: out of range");
  return s;
}

function upgrade(s, kind) {
  const cost = price[kind](s[kind]);
  if (s.gold < cost) return false;
  s.gold -= cost;
  s[kind]++;
  return true;
}

root.GC = {PLACEHOLDER, ARCHER_INTERVAL, md5, groups, monsters, multipliers, isBoss, price, archerHit, heroHit,
  castleHp, dps, fresh, load, upgrade};
})(typeof module === "object" ? module.exports : window);
