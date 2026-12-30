// Chapter 48: Promises, and await

async function showScores() {
  const answer = await fetch("scores.json");
  const scores = await answer.json();

  for (const s of scores) {
    console.log(s.name, s.score);
  }
}

showScores();
console.log("Loading...");
