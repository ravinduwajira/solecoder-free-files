// Chapter 10: And, or, not

const lives = 2;
const paused = false;

console.log(lives > 0 && !paused);
console.log(lives > 5 || paused);

const text = lives > 0 ? "Play" : "Over";
console.log(text);
