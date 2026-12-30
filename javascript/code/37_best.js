// Chapter 45: Remember me

localStorage.setItem("best", 42);

const best = localStorage.getItem("best");

console.log(best, typeof best);
console.log(Number(best) + 1);
console.log(localStorage.getItem("cat"));
