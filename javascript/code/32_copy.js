// Chapter 24: One cat, two names

const a = { lives: 3 };
const b = { ...a };

b.lives = 0;
console.log(a.lives);
console.log({} === {});
