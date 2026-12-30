// Chapter 68: At the whiteboard

function pair(list, goal) {
  const seen = new Set();
  for (const n of list) {
    if (seen.has(goal - n)) return true;
    seen.add(n);
  }
  return false;
}

console.log(pair([3, 8, 5], 11));
console.log(pair([3, 8, 5], 12));
