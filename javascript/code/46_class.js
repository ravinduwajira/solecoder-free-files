// Chapter 54: Classes: a cookie cutter

class Thing {
  constructor(x, speed) {
    this.x = x;
    this.y = 0;
    this.speed = speed;
  }
  fall(dt) {
    this.y += this.speed * dt;
  }
}

class GoldFish extends Thing {
  points = 10;
}

const gold = new GoldFish(200, 300);
gold.fall(0.5);
console.log(gold.y, gold.points);
