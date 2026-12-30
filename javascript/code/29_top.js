// Chapter 22: Who's the best?

const scores = [
  { name: "Nora", score: 31 },
  { name: "Theo", score: 42 },
  { name: "Dad", score: 7 },
  { name: "Max", score: 38 },
];

const top = [...scores]
  .sort((a, b) => b.score - a.score)
  .slice(0, 3)
  .map((s, i) => `${i + 1}. ${s.name}`);

console.log(top);
