// Chapter 37: Did they touch?

function touch(a, b) {
  return (
    a.x < b.x + b.size &&
    a.x + a.size > b.x &&
    a.y < b.y + b.size &&
    a.y + a.size > b.y
  );
}

const cat = { x: 350, y: 480, size: 100 };
const fish = { x: 400, y: 450, size: 60 };
const boot = { x: 40, y: 450, size: 60 };

console.log(touch(cat, fish));
console.log(touch(cat, boot));
