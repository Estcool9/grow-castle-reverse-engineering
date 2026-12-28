// All game content. Add a hero, enemy, skill or building here; rules live in core.js.
(function (root) {
"use strict";
root.CONTENT = {
  // ground: cannot hit flyers. dmg per hit, every = seconds between hits, fx: splash radius | slow factor | poison share per second
  heroes: {
    mira:  {name: "Mira l'archère",   cost: 0,     dmg: 8,  every: 0.8, color: "#e8c15a"},
    borin: {name: "Borin le bombard", cost: 300,   dmg: 18, every: 2.0, color: "#e07a3f", splash: 70, ground: true},
    ysel:  {name: "Ysel du givre",    cost: 900,   dmg: 7,  every: 1.0, color: "#6fc3e8", slow: 0.5},
    nox:   {name: "Nox l'empoisonneur", cost: 2500, dmg: 10, every: 1.2, color: "#8fd46a", poison: 0.6},
    kael:  {name: "Kael la foudre",   cost: 8000,  dmg: 45, every: 1.1, color: "#c58cff"},
    orla:  {name: "Orla la baliste",  cost: 25000, dmg: 160, every: 2.4, color: "#ff6b81", splash: 45},
  },
  enemies: {
    goblin: {hp: 20,  speed: 38, dmg: 4,  gold: 6,   size: 9,  color: "#69b45a", from: 1},
    wolf:   {hp: 14,  speed: 75, dmg: 3,  gold: 6,   size: 8,  color: "#a8a29a", from: 4},
    ogre:   {hp: 90,  speed: 24, dmg: 12, gold: 20,  size: 15, color: "#b5773f", from: 8},
    bat:    {hp: 16,  speed: 55, dmg: 3,  gold: 9,   size: 7,  color: "#8a7fd6", from: 11, flies: true},
    shaman: {hp: 45,  speed: 30, dmg: 3,  gold: 18,  size: 10, color: "#d06ad0", from: 14, heal: 0.05},
    boss:   {hp: 500, speed: 18, dmg: 40, gold: 150, size: 30, color: "#d9484f", from: Infinity},
  },
  buildings: {
    wall:    {name: "Rempart",      cost: 80,  info: "+120 PV"},
    mine:    {name: "Mine",         cost: 150, info: "+15 or par vague"},
    library: {name: "Bibliothèque", cost: 200, info: "+1 mana/s"},
    forge:   {name: "Forge",        cost: 400, info: "+5 % aux objets"},
  },
  skills: {
    meteor: {name: "Météore", mana: 40, cooldown: 12, info: "dégâts à tous"},
    frost:  {name: "Gel",     mana: 30, cooldown: 15, info: "fige 3 s"},
    rally:  {name: "Ardeur",  mana: 35, cooldown: 20, info: "vitesse x2 6 s"},
    repair: {name: "Réparer", mana: 50, cooldown: 25, info: "+35 % PV"},
  },
  // bonus = base * forge; a hero holds one item per slot
  items: {
    bow:   {name: "Arc",    slot: "weapon", stat: "dmg",   base: 0.25},
    blade: {name: "Lame",   slot: "weapon", stat: "dmg",   base: 0.35},
    ring:  {name: "Anneau", slot: "charm",  stat: "speed", base: 0.15},
    boots: {name: "Bottes", slot: "charm",  stat: "speed", base: 0.20},
  },
  rarities: [{name: "commun", mult: 1}, {name: "rare", mult: 2}, {name: "épique", mult: 4}],
};
})(typeof module === "object" ? module.exports : window);
