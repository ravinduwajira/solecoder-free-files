// Chapter 11: Many roads: switch, and leaving early

function press(key) {
  switch (key) {
    case "p":
      return "pause";
    case "m":
      return "mute";
    case " ":
    case "Enter":
      return "start";
    default:
      return "nothing";
  }
}

console.log(press("m"), press("Enter"));
console.log(press("x"));
