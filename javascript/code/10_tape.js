// Chapter 8: Playing with text

const line = "  Theo:42 ";

const clean = line.trim();
const [who, points] = clean.split(":");

console.log(who, Number(points) + 1);
console.log(who.slice(0, 2), who.at(-1));
console.log(who.includes("he"));
console.log(who.replace("T", "L"));
console.log(who);
