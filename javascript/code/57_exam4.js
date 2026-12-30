// Chapter 67: What does it print?

console.log("a");
Promise.resolve().then(() => console.log("b"));
setTimeout(() => console.log("c"), 0);
console.log("d");
