// Fish Rain, by Nora and Theo

// ---------- the page ----------
const canvas = document.querySelector("canvas");
const ctx = canvas.getContext("2d");
const title = document.querySelector("h1");
const list = document.querySelector("ol");
const form = document.querySelector("form");
const error = document.querySelector("#error");

function picture(file) {
  const img = new Image();
  img.src = file;
  return img;
}

// ---------- all the numbers of the game ----------
// Want something new in the rain? Add a line here, and a range in pick().
const kinds = {
  fish: { points: 1, speed: 200, img: picture("fish.png") },
  boot: { points: 0, speed: 220, img: picture("boot.png"), bad: true },
  gold: { points: 10, speed: 420, img: picture("gold.png") },
};
const cat = { x: 350, y: 480, size: 100, img: picture("cat.png") };

let state = "start"; // start, play, pause or over
let things = [];
let sparks = [];
let score = 0;
let lives = 3;
let last = 0;
let scores = JSON.parse(localStorage.getItem("fish-rain") ?? "[]");

// ---------- start and pause ----------
function start() {
  things = [];
  sparks = [];
  score = 0;
  lives = 3;
  state = "play";
  form.hidden = true;
  title.textContent = "Score: 0";
}

const keys = {};

addEventListener("keydown", (e) => {
  if (e.target.name === "player") return; // somebody is typing a name
  keys[e.key] = true;
  if (e.key === " " && (state === "start" || state === "over")) {
    e.preventDefault();
    start();
  }
  if (e.key === "p" && state === "play") state = "pause";
  else if (e.key === "p" && state === "pause") state = "play";
});
addEventListener("keyup", (e) => {
  keys[e.key] = false;
});

canvas.addEventListener("pointerdown", () => {
  if (state === "pause") state = "play";
  else if (state !== "play") start();
});
canvas.addEventListener("pointermove", (e) => {
  const box = canvas.getBoundingClientRect();
  const scale = 800 / box.width;
  cat.x = (e.clientX - box.left) * scale - 50;
});

document.addEventListener("visibilitychange", () => {
  if (document.hidden && state === "play") state = "pause";
});

// ---------- the rain ----------
function pick(r) {
  if (r < 0.05) return "gold";
  if (r < 0.35) return "boot";
  return "fish";
}

function addThing() {
  if (state !== "play") return;
  const kind = kinds[pick(Math.random())];
  things.push({ ...kind, x: Math.random() * 740, y: -60, size: 60 });
}
setInterval(addThing, 700);

// ---------- update: change the numbers, draw nothing ----------
function moveCat(dt) {
  if (keys.ArrowLeft) cat.x -= 500 * dt;
  if (keys.ArrowRight) cat.x += 500 * dt;
  cat.x = Math.max(0, Math.min(700, cat.x)); // Theo's bug
}

function moveThings(dt) {
  const faster = 1 + score / 20;
  for (const t of things) t.y += t.speed * faster * dt;
  things = things.filter((t) => t.y < 600);
}

function touch(a, b) {
  return (
    a.x < b.x + b.size &&
    a.x + a.size > b.x &&
    a.y < b.y + b.size &&
    a.y + a.size > b.y
  );
}

function checkCat() {
  for (const t of things) {
    if (!touch(cat, t)) continue;
    t.gone = true;
    if (t.bad) {
      lives--;
      shake();
      sparks.push({ x: t.x, y: t.y, text: "Ouch!", life: 1 });
    } else {
      score += t.points;
      playDing();
      sparks.push({ x: t.x, y: t.y, text: `${t.points > 0 ? "+" : ""}${t.points}`, life: 1 });
    }
  }
  things = things.filter((t) => !t.gone);
  title.textContent = `Score: ${score}`;
}

function update(dt) {
  if (state !== "play") return;
  moveCat(dt);
  moveThings(dt);
  checkCat();
  for (const s of sparks) {
    s.life -= dt;
    s.y -= 80 * dt;
  }
  sparks = sparks.filter((s) => s.life > 0);
  if (lives <= 0) {
    state = "over";
    form.hidden = score === 0;
  }
}

// ---------- draw: paint the picture, change nothing ----------
function draw() {
  ctx.fillStyle = "#8fd3ff";
  ctx.fillRect(0, 0, 800, 600);
  ctx.fillStyle = "#2b6cb0";
  ctx.fillRect(0, 560, 800, 40);

  for (const t of things) ctx.drawImage(t.img, t.x, t.y, t.size, t.size);
  ctx.drawImage(cat.img, cat.x, cat.y, 100, 100);

  ctx.textAlign = "left";
  ctx.fillStyle = "white";
  ctx.font = "bold 36px sans-serif";
  for (const s of sparks) {
    ctx.globalAlpha = Math.max(0, s.life);
    ctx.fillText(s.text, s.x, s.y);
  }
  ctx.globalAlpha = 1;
  ctx.font = "28px sans-serif";
  ctx.fillText("❤️".repeat(Math.max(0, lives)), 20, 40);

  if (state === "start") message("Fish Rain", "press space, or tap");
  if (state === "pause") message("Pause", "press P, or tap");
  if (state === "over") message("Game over", `${score} points. Space, or tap`);
}

function message(big, small) {
  ctx.fillStyle = "rgba(33, 30, 68, 0.7)";
  ctx.fillRect(0, 0, 800, 600);
  ctx.fillStyle = "white";
  ctx.textAlign = "center";
  ctx.font = "bold 84px sans-serif";
  ctx.fillText(big, 400, 280);
  ctx.font = "34px sans-serif";
  ctx.fillText(small, 400, 350);
}

// ---------- sound and shaking ----------
const ding = new Audio("ding.mp3");

function playDing() {
  ding.currentTime = 0;
  ding.play().catch(() => {}); // no sound is no reason to stop the game
}

function shake() {
  canvas.classList.add("shake");
  setTimeout(() => canvas.classList.remove("shake"), 300);
}

// ---------- the list of the best ----------
function show() {
  list.replaceChildren();
  for (const s of scores) {
    const li = document.createElement("li");
    li.textContent = `${s.name}: ${s.score}`;
    list.append(li);
  }
}

form.addEventListener("submit", (e) => {
  e.preventDefault();
  const name = form.elements.player.value.trim();
  if (name.length < 2) {
    error.textContent = "Two letters, please";
    return;
  }
  error.textContent = "";
  scores = [...scores, { name, score }]
    .sort((a, b) => b.score - a.score)
    .slice(0, 5);
  localStorage.setItem("fish-rain", JSON.stringify(scores));
  form.hidden = true;
  show();
});

// ---------- the loop, about 60 times a second ----------
function loop(now) {
  const dt = Math.min((now - last) / 1000, 0.05);
  last = now;
  update(dt);
  draw();
  requestAnimationFrame(loop);
}

show();
requestAnimationFrame(loop);
