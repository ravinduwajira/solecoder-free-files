// Chapter 49: Three, two, one

const wait = (ms) =>
  new Promise((done) => setTimeout(done, ms));

async function countdown() {
  for (let n = 3; n > 0; n--) {
    console.log(n);
    await wait(1000);
  }
  console.log("Go!");
}

countdown();
