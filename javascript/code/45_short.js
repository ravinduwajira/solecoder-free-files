// Chapter 52: Shortcuts you'll see everywhere

const player = { name: "Theo", pet: null };

console.log(player.pet?.name);
console.log(player.pet?.name ?? "no pet");

player.lives ??= 3;
console.log(player.lives);

const name = "Nora", score = 31;
console.log({ name, score });

const big = { ...player, name: "THEO" };
console.log(big.name, 1_000_000);
