// Chapter 46: What day is it?

const off = new Date(2027, 1, 10);
const today = new Date(2026, 11, 30);

console.log(off.getMonth(), off.getDate());

const ms = off - today;
const days = Math.round(ms / 1000 / 60 / 60 / 24);
console.log(days);
