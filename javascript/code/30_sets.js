// Chapter 23: Set and Map

const caught = ["fish", "boot", "fish", "gold"];

const kinds = new Set(caught);
console.log(kinds.size, kinds.has("gold"));
console.log([...kinds]);

const count = new Map();
for (const c of caught) {
  count.set(c, (count.get(c) ?? 0) + 1);
}
console.log(count.get("fish"));
