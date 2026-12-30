// Chapter 56: Where do the tricks come from?

const list = [3, 1];

console.log(Object.hasOwn(list, "length"));
console.log(Object.hasOwn(list, "push"));
console.log(list instanceof Array);
console.log(list instanceof Object);
console.log(list.fly);
