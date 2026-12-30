// Chapter 50: The internet says no

async function getScores(url) {
  try {
    const res = await fetch(url);
    if (!res.ok) {
      throw new Error(`Status ${res.status}`);
    }
    return await res.json();
  } catch (err) {
    console.log("No scores:", err.message);
    return [];
  }
}

const show = async () => {
  console.log(await getScores("nope.json"));
};
show();
