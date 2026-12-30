// Chapter 19: Objects: everything about one fish

const fish = {
  x: 300,
  y: 0,
  speed: 200,
  bad: false,
};

fish.y += 50;
fish.color = "blue";
console.log(fish.y, fish["speed"]);
console.log(fish);
