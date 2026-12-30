// Chapter 25: A function that calls itself

function count(doll) {
  if (!doll.inside) return 1;
  return 1 + count(doll.inside);
}

const small = {};
const middle = { inside: small };
const big = { inside: middle };

console.log(count(big));
