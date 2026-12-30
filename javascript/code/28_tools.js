// Chapter 21: map, filter, find, reduce

const sky = [
  { kind: "fish", points: 10 },
  { kind: "boot", points: 0 },
  { kind: "gold", points: 50 },
];

const good = sky.filter((t) => t.points > 0);
const names = good.map((t) => t.kind);
const sum = good.reduce((a, t) => a + t.points, 0);

console.log(names, sum);
