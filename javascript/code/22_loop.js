// Chapter 17: Loops: do it again

const sky = ["fish", "boot", "fish"];

for (const thing of sky) {
  if (thing === "boot") continue;
  console.log("Catch the", thing);
}
