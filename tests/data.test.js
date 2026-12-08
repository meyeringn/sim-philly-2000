// SimPhilly 2000 data and budget-rule checks. No dependencies: node --test tests/*.test.js
const test = require("node:test");
const assert = require("node:assert/strict");
const { HTML, extract, extractFunctions } = require("./extract.js");

const DEPTS = extract("DEPTS");
const SCENARIOS = extract("SCENARIOS");
const NAMES = extract("NAMES");
const SCORE_KEYS = Object.keys(NAMES);

test("there are four scores: equity, resilience, carbon and health", () => {
  assert.deepEqual(SCORE_KEYS.sort(), ["carbon", "equity", "health", "resilience"]);
});

test("every department has a unique id, a description and an impact on every score", () => {
  const ids = new Set();
  for (const d of DEPTS) {
    assert.ok(!ids.has(d.id), `duplicate department ${d.id}`); ids.add(d.id);
    for (const k of ["name", "desc", "control"]) assert.ok(d[k] && d[k].length > 10, `${d.id}: missing ${k}`);
    for (const s of SCORE_KEYS) assert.equal(typeof d.imp[s], "number", `${d.id}: no ${s} impact`);
    assert.equal(typeof d.access, "number", `${d.id}: no access value`);
  }
});

test("every scenario points at a real department, and any damage hits a real score", () => {
  const ids = new Set(DEPTS.map((d) => d.id));
  const seen = new Set();
  for (const s of SCENARIOS) {
    assert.ok(!seen.has(s.id), `duplicate scenario ${s.id}`); seen.add(s.id);
    assert.ok(ids.has(s.dept), `${s.id}: unknown department ${s.dept}`);
    for (const k of ["title", "place", "text", "good", "bad", "fact"]) assert.ok(s[k], `${s.id}: missing ${k}`);
    for (const [score, v] of Object.entries(s.damage || {})) { // opportunities (a grant, new jobs) have no damage
      assert.ok(SCORE_KEYS.includes(score), `${s.id}: unknown score ${score}`);
      assert.ok(v < 0, `${s.id}: damage to ${score} should be negative`);
    }
    for (const [score, v] of Object.entries(s.bonus || {})) {
      assert.ok(SCORE_KEYS.includes(score), `${s.id}: unknown bonus score ${score}`);
      assert.ok(v > 0, `${s.id}: bonus to ${score} should be positive`);
    }
    assert.ok(s.damage || s.bonus, `${s.id}: needs damage or a bonus`);
  }
});

test("budget rules: difficulty sets the budget, and the reserve is never negative", () => {
  const state = { diff: "normal", alloc: {}, year: 1 };
  const g = extractFunctions(["budget", "spent", "recurringBase", "fixedCosts", "flexibleMillions", "reserve"], { state });
  for (const [diff, b] of [["easy", 14], ["normal", 12], ["hard", 10]]) {
    state.diff = diff;
    assert.equal(g.budget(), b, `${diff} budget`);
    assert.equal(g.flexibleMillions(), b * 25, `${diff} flexible millions`);
  }
  state.diff = "normal";
  state.alloc = { parks: 5, transit: 4 };
  assert.equal(g.spent(), 9);
  assert.equal(g.reserve(), 75);
  state.alloc = { parks: 20 };
  assert.equal(g.reserve(), 0, "overspending never makes the reserve negative");
  state.year = 1; const y1 = g.fixedCosts(); state.year = 4;
  assert.equal(g.fixedCosts() - y1, 6, "fixed costs rise $2M a year");
});

test("sources, related tools and facts are filled in, with https links only", () => {
  for (const [title, url] of extract("SOURCES")) {
    assert.ok(title.length > 5);
    assert.match(url, /^https:\/\//, title);
  }
  for (const [name, desc, url] of extract("TOOLS")) assert.ok(name && desc && /^https:\/\//.test(url), name);
  assert.ok(extract("FACTS").length >= 3);
  assert.match(HTML, /http-equiv="Content-Security-Policy"/);
});
