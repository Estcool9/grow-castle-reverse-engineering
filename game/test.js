// node game/test.js : rules self-check plus a bot that plays, to catch broken balance.
const assert = require("assert");
const {GAME: G} = require("./core.js");
const {CONTENT: C} = require("./content.js");
let seed = 1;
const random = () => (seed = (seed * 16807) % 2147483647) / 2147483647;

function spend(s) {
  for (;;) {
    const offers = [];
    for (const id in C.heroes) offers.push({cost: s.heroes[id] ? G.heroCost(id, s.heroes[id].level) : C.heroes[id].cost, buy: () => G.upgradeHero(s, id)});
    for (const id in C.buildings) offers.push({cost: G.buildingCost(id, s.buildings[id]) * 1.5, buy: () => G.build(s, id)});
    offers.sort((a, b) => a.cost - b.cost);
    if (!offers[0].buy()) return;
  }
}
function play(s, waves) {
  let lost = 0, seconds = 0;
  while (s.wave <= waves && lost < 200) {
    spend(s);
    const w = G.startWave(s, random);
    for (let i = 0; !w.result; i++) {
      for (const id in C.skills) if (id !== "repair" || w.hp < G.castleHp(s) / 2) G.cast(s, w, id);
      G.step(s, w, 0.05);
      seconds += 0.05;
      assert(i < 20000, "wave never ends");
    }
    if (w.result === "lost") lost++;
    for (const it of s.items) for (const id in s.heroes) {
      if (!s.heroes[id][C.items[it.kind].slot] && !Object.values(s.heroes).some(h => h.weapon === it.id || h.charm === it.id)) G.equip(s, it.id, id);
    }
  }
  return {lost, seconds};
}

// a ground-only hero never touches a flyer
const g = G.fresh();
g.heroes = {borin: {level: 1, weapon: null, charm: null}};
const gw = G.startWave(g, random);
gw.enemies = [{kind: "bat", x: 300, y: 50, hp: 5, max: 5, frozen: 0, slow: 0, poison: 0}];
G.step(g, gw, 0.05);
assert.equal(gw.enemies[0].hp, 5);

const s = G.fresh();
const r = play(s, 150);
console.log(`bot: wave ${s.wave}, ${r.lost} defeats, ${(r.seconds / 60).toFixed(1)} min of game time, ${Object.keys(s.heroes).length} heroes`);
assert(s.wave > 40, "balance: the bot is stuck");
assert.deepEqual(G.load(JSON.stringify(s)), s);
for (const bad of ["null", "x", '{"t":0}', JSON.stringify({...s, gold: -1}), JSON.stringify({...s, items: [{id: 1, kind: "__proto__", rarity: 0}]})])
  assert.throws(() => G.load(bad));
console.log("ok");
