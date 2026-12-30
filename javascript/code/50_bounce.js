// Chapter 58: Not so fast

function debounce(fn, ms) {
  let timer;
  return (...args) => {
    clearTimeout(timer);
    timer = setTimeout(() => fn(...args), ms);
  };
}

const search = debounce((text) => {
  console.log("Searching for", text);
}, 200);

search("w");
search("waf");
search("waffles");
