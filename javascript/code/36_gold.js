// Chapter 43: Gold!

const kinds = {
  fish: { points: 1, speed: 200 },
  boot: { points: 0, speed: 220 },
  gold: { points: 10, speed: 420 },
};

function pick(r) {
  if (r < 0.05) return "gold";
  if (r < 0.35) return "boot";
  return "fish";
}

const kind = pick(0.03);
const thing = { kind, ...kinds[kind], y: -60 };
console.log(thing);
