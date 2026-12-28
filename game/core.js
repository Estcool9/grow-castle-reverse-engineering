// Game rules. No DOM, no clock, randomness is passed in: runs the same in the browser and in node.
(function (root) {
"use strict";
const C = root.CONTENT || require("./content.js").CONTENT;
const FIELD = {castle: 110, spawn: 660, width: 640};
const MAX_ITEMS = 60;

const fresh = () => ({v: 1, t: 0, wave: 1, best: 1, gold: 0,
  heroes: {mira: {level: 1, weapon: null, charm: null}},
  buildings: {wall: 1, mine: 0, library: 0, forge: 0}, items: []});

const heroCost = (id, level) => Math.floor((C.heroes[id].cost || 120) * 0.25 * Math.pow(1.12, level - 1)) + 10 * level;
const buildingCost = (id, level) => Math.floor(C.buildings[id].cost * Math.pow(1.35, level));
const castleHp = s => 200 + 120 * s.buildings.wall;
const maxMana = s => 100 + 10 * s.buildings.library;
const scale = wave => Math.pow(1.12, wave - 1);
const itemBonus = (s, it) => C.items[it.kind].base * C.rarities[it.rarity].mult * (1 + 0.05 * s.buildings.forge);

function heroStats(s, id) {
  const h = s.heroes[id], base = C.heroes[id];
  const bonus = {dmg: 0, speed: 0};
  for (const slot of ["weapon", "charm"]) {
    const it = s.items.find(i => i.id === h[slot]);
    if (it) bonus[C.items[it.kind].stat] += itemBonus(s, it);
  }
  return {dmg: base.dmg * Math.pow(1.12, h.level - 1) * (1 + bonus.dmg),
    every: base.every / (1 + bonus.speed)};
}

function upgradeHero(s, id) {
  const h = s.heroes[id], cost = h ? heroCost(id, h.level) : C.heroes[id].cost;
  if (s.gold < cost) return false;
  s.gold -= cost;
  if (h) h.level++; else s.heroes[id] = {level: 1, weapon: null, charm: null};
  return true;
}

function build(s, id) {
  const cost = buildingCost(id, s.buildings[id]);
  if (s.gold < cost) return false;
  s.gold -= cost;
  s.buildings[id]++;
  return true;
}

function equip(s, itemId, heroId) {
  const it = s.items.find(i => i.id === itemId);
  if (!it || !s.heroes[heroId]) return false;
  const slot = C.items[it.kind].slot;
  for (const h of Object.values(s.heroes)) if (h[slot] === itemId) h[slot] = null;
  s.heroes[heroId][slot] = itemId;
  return true;
}

function spawnList(wave, random) {
  const kinds = Object.keys(C.enemies).filter(k => C.enemies[k].from <= wave);
  const list = [], n = Math.min(40, 5 + Math.floor(wave * 0.8));
  for (let i = 0; i < n; i++) list.push(enemy(kinds[Math.floor(random() * kinds.length)], wave, FIELD.spawn + i * 28, random));
  if (wave % 10 === 0) list.push(enemy("boss", wave, FIELD.spawn + n * 28, random));
  return list;
}
function enemy(kind, wave, x, random) {
  const e = C.enemies[kind], hp = e.hp * scale(wave);
  return {kind, x, y: e.flies ? 40 + random() * 50 : 110 + random() * 160, hp, max: hp, frozen: 0, slow: 0, poison: 0};
}

function startWave(s, random = Math.random) {
  return {enemies: spawnList(s.wave, random), hp: castleHp(s), mana: maxMana(s) / 2,
    timers: {}, cooldowns: {}, rally: 0, shots: [], result: null, random};
}

function cast(s, w, id) {
  const k = C.skills[id];
  if (w.result || w.mana < k.mana || (w.cooldowns[id] || 0) > 0) return false;
  w.mana -= k.mana;
  w.cooldowns[id] = k.cooldown;
  if (id === "meteor") for (const e of w.enemies) { if (e.x < FIELD.width) e.hp -= 30 * scale(s.wave); }
  if (id === "frost") for (const e of w.enemies) e.frozen = e.kind === "boss" ? 1 : 3;
  if (id === "rally") w.rally = 6;
  if (id === "repair") w.hp = Math.min(castleHp(s), w.hp + 0.35 * castleHp(s));
  return true;
}

function reward(s, w) {
  s.gold += Math.floor(15 * s.buildings.mine * Math.pow(1.09, s.wave - 1));
  if (s.wave % 5 === 0 && s.items.length < MAX_ITEMS) {
    const kinds = Object.keys(C.items), r = w.random();
    const id = s.items.reduce((m, i) => Math.max(m, i.id), 0) + 1;
    s.items.push({id, kind: kinds[Math.floor(w.random() * kinds.length)], rarity: r < 0.7 ? 0 : r < 0.95 ? 1 : 2});
  }
  s.wave++;
  s.best = Math.max(s.best, s.wave);
}

function step(s, w, dt) {
  if (w.result) return;
  w.mana = Math.min(maxMana(s), w.mana + (3 + s.buildings.library) * dt);
  w.rally = Math.max(0, w.rally - dt);
  for (const id in w.cooldowns) w.cooldowns[id] -= dt;
  w.shots = w.shots.filter(p => (p.life -= dt) > 0);
  const scaleNow = scale(s.wave);
  for (const e of w.enemies) {
    const def = C.enemies[e.kind];
    e.hp -= e.poison * dt;
    if (e.frozen > 0) { e.frozen -= dt; continue; }
    e.slow = Math.max(0, e.slow - dt);
    if (e.x > FIELD.castle) e.x -= def.speed * (e.slow > 0 ? 0.5 : 1) * dt;
    else w.hp -= def.dmg * scaleNow * dt;
    if (def.heal) for (const o of w.enemies)
      if (o !== e && o.hp > 0 && Math.abs(o.x - e.x) < 60) o.hp = Math.min(o.max, o.hp + o.max * def.heal * dt);
  }
  Object.keys(s.heroes).forEach((id, slot) => {
    w.timers[id] = (w.timers[id] || 0) - dt * (w.rally > 0 ? 2 : 1);
    if (w.timers[id] > 0) return;
    let target = null;
    const def = C.heroes[id], reach = e => !(def.ground && C.enemies[e.kind].flies);
    for (const e of w.enemies) if (reach(e) && e.hp > 0 && e.x < FIELD.width && (!target || e.x < target.x)) target = e;
    if (!target) return;
    const st = heroStats(s, id);
    w.timers[id] = st.every;
    const hit = def.splash ? w.enemies.filter(e => reach(e) && Math.abs(e.x - target.x) <= def.splash) : [target];
    for (const e of hit) {
      e.hp -= st.dmg;
      if (def.slow) e.slow = 2;
      if (def.poison) e.poison = st.dmg * def.poison;
    }
    w.shots.push({from: slot, x: target.x, y: target.y, color: def.color, splash: def.splash || 0, life: 0.15});
  });
  w.enemies = w.enemies.filter(e => {
    if (e.hp > 0) return true;
    s.gold += Math.floor(C.enemies[e.kind].gold * Math.pow(1.09, s.wave - 1));
    return false;
  });
  if (w.hp <= 0) w.result = "lost";
  else if (!w.enemies.length) { w.result = "won"; reward(s, w); }
}

// Saves come from storage, a pasted code or the network: rebuild from known fields only.
function load(text) {
  const raw = JSON.parse(text), s = fresh();
  const num = (v, min, max) => {
    if (!Number.isFinite(v) || v < min || v > max) throw new Error("bad save");
    return v;
  };
  s.t = num(raw.t, 0, 1e14);
  s.wave = Math.floor(num(raw.wave, 1, 1e5));
  s.best = Math.floor(num(raw.best, 1, 1e5));
  s.gold = num(raw.gold, 0, 1e300);
  if (!Array.isArray(raw.items) || raw.items.length > MAX_ITEMS) throw new Error("bad save");
  s.items = raw.items.map(i => {
    if (!Object.hasOwn(C.items, i.kind)) throw new Error("bad save");
    return {id: Math.floor(num(i.id, 1, 1e9)), kind: i.kind, rarity: Math.floor(num(i.rarity, 0, C.rarities.length - 1))};
  });
  s.heroes = {};
  for (const id of Object.keys(C.heroes)) {
    const h = raw.heroes[id];
    if (!h) continue;
    const slot = v => s.items.some(i => i.id === v) ? v : null;
    s.heroes[id] = {level: Math.floor(num(h.level, 1, 1e4)), weapon: slot(h.weapon), charm: slot(h.charm)};
  }
  if (!s.heroes.mira) throw new Error("bad save");
  for (const id of Object.keys(C.buildings)) s.buildings[id] = Math.floor(num(raw.buildings[id], 0, 1e3));
  return s;
}

root.GAME = {FIELD, fresh, load, heroCost, buildingCost, castleHp, maxMana, heroStats, itemBonus,
  upgradeHero, build, equip, startWave, step, cast};
})(typeof module === "object" ? module.exports : window);
