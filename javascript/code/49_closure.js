// Chapter 57: Closures: a backpack

function counter() {
  let n = 0;
  return () => {
    n++;
    return n;
  };
}

const fish = counter();
const boots = counter();

console.log(fish(), fish(), fish());
console.log(boots());
