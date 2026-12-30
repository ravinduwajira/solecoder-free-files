// Chapter 68: At the whiteboard

function biggest(list) {
  let top = list[0];
  for (const n of list) {
    if (n > top) top = n;
  }
  return top;
}

console.log(biggest([4, 19, 7]));
console.log(biggest([-5, -2]));
