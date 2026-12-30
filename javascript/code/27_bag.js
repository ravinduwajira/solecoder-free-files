// Chapter 20: Look inside an object

const bag = { books: 3, cookies: 12, socks: 7 };

console.log(Object.keys(bag));

for (const [what, n] of Object.entries(bag)) {
  console.log(n, what);
}

const all = Object.values(bag);
console.log(all.reduce((a, b) => a + b, 0));

delete bag.socks;
console.log("socks" in bag);
