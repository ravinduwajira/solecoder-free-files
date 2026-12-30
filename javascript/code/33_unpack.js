// Chapter 24: One cat, two names

const cat = { name: "Waffles", lives: 3 };
const { name, lives } = cat;

const [first, ...rest] = [7, 8, 9];

console.log(name, lives);
console.log(first, rest);
