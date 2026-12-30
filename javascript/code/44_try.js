// Chapter 51: When things go wrong

function readCat(text) {
  try {
    const cat = JSON.parse(text);
    return cat.name;
  } catch (err) {
    console.log("Oops:", err.name);
    return "Nobody";
  }
}

console.log(readCat('{"name":"Waffles"}'));
console.log(readCat("meow"));
