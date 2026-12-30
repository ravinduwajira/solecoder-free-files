// Chapter 14: The short way to write it

const hello = (name = "stranger") =>
  `Hi, ${name}!`;

console.log(hello("Theo"));
console.log(hello());
