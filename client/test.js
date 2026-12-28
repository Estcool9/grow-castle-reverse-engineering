// node client/test.js
const assert = require("assert"), crypto = require("crypto");
const {GC} = require("./core.js");
for (const t of ["", "1", "a", "12345", "x".repeat(70)])
  assert.equal(GC.md5(t), crypto.createHash("md5").update(t).digest("hex"));
assert.equal(GC.monsters(1), 15);
assert.equal(GC.groups(102), 37);
assert.equal(GC.price.archer(2), 50);
assert.equal(GC.price.hero(200), 600000);
assert(Math.abs(GC.multipliers(30).hp - 4.1) < 1e-9);
const s = GC.fresh();
assert(!GC.upgrade(s, "archer"));
s.gold = 25;
assert(GC.upgrade(s, "archer") && s.gold === 0 && s.archer === 2);
assert.deepEqual(GC.load(JSON.stringify(s)), s);
for (const bad of ['{"wave":-1}', "null", "nope", JSON.stringify({...s, gold: 1e99})])
  assert.throws(() => GC.load(bad));
console.log("ok");
