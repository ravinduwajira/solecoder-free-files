// Chapter 63: A test that never gets tired

function check(name, got, want) {
  const ok = got === want;
  console.log(ok ? "ok  " : "FAIL", name);
}

const level = (score) => 1 + score / 20;

check("start speed", level(0), 1);
check("twice as fast", level(20), 2);
check("no hearts", 3 - 3 > 0, false);
