// Chapter 45: Remember me

const cat = { name: "Waffles", best: 42 };

const text = JSON.stringify(cat);
console.log(text);

const back = JSON.parse(text);
console.log(back.name);
