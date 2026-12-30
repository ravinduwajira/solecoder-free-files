// Chapter 19: Objects: everything about one fish

const cat = {
  name: "Waffles",
  lives: 3,
  ouch() {
    this.lives--;
    return `${this.name}: ${this.lives}`;
  },
};

console.log(cat.ouch());
console.log(cat.ouch());
