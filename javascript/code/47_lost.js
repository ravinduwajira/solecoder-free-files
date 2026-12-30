// Chapter 55: The word that gets lost

const cat = {
  name: "Waffles",
  meow() {
    console.log(`${this.name} says meow`);
  },
};

cat.meow();
setTimeout(cat.meow, 0);
setTimeout(() => cat.meow(), 0);
