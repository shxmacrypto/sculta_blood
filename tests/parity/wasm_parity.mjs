// Runs the script corpus through two WebAssembly modules and reports every difference, by the
// rules of src/dev/parity/compare.blood.
//
//   node tests/parity/wasm_parity.mjs <reference.wasm> [tested.wasm] [name filter]
//
// Each script gets a fresh instance in a worker that is killed when it takes too long. The list
// goes to out/wasm-parity.txt. Exit 0: no difference. 1: differences.

import { existsSync, mkdirSync, readFileSync, readdirSync, statSync, writeFileSync } from "node:fs";
import { dirname, join, resolve } from "node:path";
import { fileURLToPath } from "node:url";
import { Worker, isMainThread, parentPort, workerData } from "node:worker_threads";
import { loadSculta } from "../../lib/index.mjs";

const here = dirname(fileURLToPath(import.meta.url));
const corpus = join(here, "scripts");
const LIMIT_MS = 20000;
const TOL = 1e-6;

/** The flags of the first line, as the CLI of the harness reads them. */
function caseOf(source) {
  const first = source.split("\n", 1)[0].trim();
  const words = (text) => text.split(/\s+/).filter(Boolean);
  const flags = first.startsWith("#cmd ") ? words(first.slice(5)) : first.startsWith("#! ") ? words(first.slice(3)) : [];
  const value = (name) => (flags.includes(name) ? flags[flags.indexOf(name) + 1] : undefined);
  return {
    spec: first.startsWith("#cmd "),
    strict: !flags.includes("--no-strict"),
    unit: value("--unit") ?? value("-u"),
    dialect: value("--dialect") ?? "pipe",
    topic: value("--topic"),
    gbnf: flags.includes("--gbnf"),
    critique: flags.includes("--critique"),
    profile: value("--profile") ?? "general",
  };
}

/** `load("file")` and `include("file")` of the corpus become in-memory assets, as `bin/sculta.mjs` does. */
function attach(session, source, depth = 0) {
  for (const found of source.matchAll(/\b(load|import|load_scene|load_solid|include)\s*\(\s*(?:(?:path|file)\s*=\s*)?["']([^"'\r\n]+)["']/g)) {
    const file = join(corpus, found[2]);
    if (depth > 8 || !existsSync(file) || !statSync(file).isFile()) continue;
    const bytes = readFileSync(file);
    session.insertAsset(found[2], bytes);
    if (found[1] === "include") attach(session, bytes.toString("utf8"), depth + 1);
  }
}

/** What one module answers to one script. */
async function answer(module, source) {
  const how = caseOf(source);
  const answers = {};
  const attempt = (key, read) => {
    try {
      answers[key] = { value: read() };
    } catch (error) {
      answers[key] = { error: error.message, trap: error instanceof WebAssembly.RuntimeError || error instanceof RangeError };
    }
  };
  const engine = await loadSculta(module, { fresh: true });
  if (how.spec) {
    attempt("eval", () => (how.topic ? engine.specTopic(how.topic) : engine.spec(how)));
    return answers;
  }
  const session = engine.createSession();
  attempt("eval", () => {
    attach(session, source);
    return session.eval(source, { strict: how.strict, unit: how.unit, dialect: how.dialect });
  });
  if (answers.eval.value) {
    attempt("lint", () => session.lint({ profile: how.profile }));
    attempt("inspect", () => session.inspect());
    attempt("sync", () => session.syncStatus());
    if (Object.keys(answers.eval.value.parts).length > 0) attempt("features", () => session.features().features);
    attempt("glb", () => session.exportSceneBytes("glb").length);
  }
  return answers;
}

if (!isMainThread) {
  const modules = await Promise.all(workerData.map((path) => WebAssembly.compile(readFileSync(path))));
  parentPort.on("message", async ({ name, side }) => {
    const source = readFileSync(join(corpus, `${name}.sculta`), "utf8");
    parentPort.postMessage(await answer(modules[side], source));
  });
}

function close(a, b, scale = 0) {
  if (a === b) return true;
  if (typeof a !== "number" || typeof b !== "number") return false;
  return Math.abs(a - b) <= TOL * Math.max(Math.abs(a), Math.abs(b), scale) + 1e-30;
}

/** Equal text, except that numbers only need to agree within the tolerance. */
function sameText(a, b) {
  if (a === b) return true;
  const number = /(-?\d+(?:\.\d+)?(?:[eE][-+]?\d+)?)/;
  const x = String(a).split(number);
  const y = String(b).split(number);
  return x.length === y.length && x.every((piece, i) => (i % 2 ? close(Number(piece), Number(y[i]), 0.001) : piece === y[i]));
}

function flatten(value, path, out) {
  if (value !== null && typeof value === "object") {
    for (const [key, item] of Object.entries(value)) flatten(item, Array.isArray(value) ? `${path}[${key}]` : `${path}.${key}`, out);
  } else {
    out.push(`${path}=${value}`);
  }
  return out;
}

const clip = (text) => {
  const line = String(text).replaceAll("\n", "\\n");
  return line.length <= 300 ? line : `${line.slice(0, 300)}...`;
};

function checkLines(diffs, what, a, b) {
  let shown = 0;
  for (let i = 0; i < Math.max(a.length, b.length) && shown < 3; i++) {
    const x = a[i] ?? "(none)";
    const y = b[i] ?? "(none)";
    if (sameText(x, y)) continue;
    diffs.push(`${what}: ref \`${clip(x)}\` new \`${clip(y)}\``);
    shown++;
  }
}

const notes = (text) =>
  String(text ?? "").split("\n").filter((line) => line && !/^(OK |ERR |- |  tags:|diff:)/.test(line));

function compareParts(diffs, info, a, b) {
  for (const name of Object.keys(b)) if (!(name in a)) diffs.push(`part ${name}: only in new`);
  for (const [name, p] of Object.entries(a)) {
    const q = b[name];
    if (!q) {
      diffs.push(`part ${name}: missing in new`);
      continue;
    }
    for (const key of ["watertight", "consistent_winding", "non_manifold_edges", "non_manifold_verts", "boundary_edges", "nan_verts", "genus", "components"]) {
      if (p[key] !== q[key]) diffs.push(`${name} ${key}: ref ${p[key]} new ${q[key]}`);
    }
    for (const key of ["volume", "surface_area"]) if (!close(p[key], q[key])) diffs.push(`${name} ${key}: ref ${p[key]} new ${q[key]}`);
    const scale = Math.max(0, ...p.size, ...q.size);
    for (const key of ["bbox_min", "bbox_max"]) {
      p[key].forEach((v, i) => {
        if (!close(v, q[key][i], scale)) diffs.push(`${name} ${key}[${i}]: ref ${v} new ${q[key][i]}`);
      });
    }
    const tags = [p, q].map((part) => Object.keys(part.tags).sort().join(","));
    if (tags[0] !== tags[1]) diffs.push(`${name} tags: ref [${tags[0]}] new [${tags[1]}]`);
    if (p.verts !== q.verts || p.faces !== q.faces) info.push(`${name} V/F: ref ${p.verts}/${p.faces} new ${q.verts}/${q.faces}`);
  }
}

/** The differences of the `eval` answers, which decide the result. */
function compareEval(a, b) {
  const diffs = [];
  const info = [];
  if (a.error !== b.error && !sameText(a.error ?? "(ok)", b.error ?? "(ok)")) {
    diffs.push(`error: ref \`${clip(a.error ?? "(ok)")}\` new \`${clip(b.error ?? "(ok)")}\``);
  }
  if (a.value === undefined || b.value === undefined) return { diffs, info };
  if (typeof a.value === "string") {
    if (a.value !== b.value) diffs.push("spec text differs");
    return { diffs, info };
  }
  const { parts: pa, warnings: wa, text: ta, ok: _o, elapsed_ms: _e, diff: _d, ...ea } = a.value;
  const { parts: pb, warnings: wb, text: tb, ok: _p, elapsed_ms: _f, diff: _g, ...eb } = b.value;
  compareParts(diffs, info, pa, pb);
  checkLines(diffs, "warning", wa, wb);
  checkLines(diffs, "field", flatten(ea, "", []).sort(), flatten(eb, "", []).sort());
  checkLines(diffs, "text", notes(ta), notes(tb));
  return { diffs, info };
}

/** The other questions, counted apart: they are not part of what `src/dev/parity` compares. */
function compareMore(a, b) {
  const diffs = [];
  for (const key of ["lint", "inspect", "sync", "features", "glb"]) {
    const x = a[key];
    const y = b[key];
    if (!x || !y) continue;
    if (x.error !== y.error) {
      diffs.push(`${key} error: ref \`${clip(x.error ?? "(ok)")}\` new \`${clip(y.error ?? "(ok)")}\``);
    } else if (key === "glb") {
      continue;
    } else if (key === "inspect") {
      checkLines(diffs, key, notes(x.value?.text), notes(y.value?.text));
    } else if (x.value !== undefined) {
      checkLines(diffs, key, flatten(x.value, "", []).sort(), flatten(y.value, "", []).sort());
    }
  }
  return diffs;
}

async function main() {
  const [reference, tested = join(here, "..", "..", "wasm", "sculta.wasm"), filter = ""] = process.argv.slice(2);
  if (!reference) {
    console.error("usage: node tests/parity/wasm_parity.mjs <reference.wasm> [tested.wasm] [name filter]");
    process.exit(2);
  }
  const paths = [resolve(reference), resolve(tested)];
  const names = readdirSync(corpus).filter((f) => f.endsWith(".sculta") && f.includes(filter)).map((f) => f.slice(0, -7)).sort();
  const sides = [null, null];
  const ask = (side, name) =>
    new Promise((done) => {
      sides[side] ??= new Worker(new URL(import.meta.url), { workerData: paths, stdout: true, stderr: true });
      const worker = sides[side];
      const finish = (result) => {
        clearTimeout(timer);
        worker.removeAllListeners("message");
        worker.removeAllListeners("error");
        done(result);
      };
      const give_up = (why) => {
        sides[side] = null;
        worker.terminate();
        finish({ eval: { error: why, trap: true } });
      };
      const timer = setTimeout(() => give_up("timeout"), LIMIT_MS);
      worker.on("message", finish);
      worker.on("error", (error) => give_up(`worker: ${error.message}`));
      worker.postMessage({ name, side });
    });

  const lines = [];
  const more = [];
  const informational = [];
  const areas = new Map();
  let differ = 0;
  let moreDiffer = 0;
  const traps = [[], []];
  for (const name of names) {
    const [a, b] = await Promise.all([ask(0, name), ask(1, name)]);
    [a, b].forEach((answers, side) => {
      if (Object.values(answers).some((x) => x.trap)) traps[side].push(name);
    });
    const { diffs, info } = compareEval(a.eval, b.eval);
    const extra = compareMore(a, b);
    const area = name.split("_")[0];
    const count = areas.get(area) ?? [0, 0];
    count[0]++;
    if (diffs.length) {
      count[1]++;
      differ++;
    }
    areas.set(area, count);
    if (extra.length) moreDiffer++;
    for (const d of diffs) lines.push(`${area} ${name}: ${d}`);
    for (const d of extra) more.push(`more ${name}: ${d}`);
    for (const d of info) informational.push(`info ${name}: ${d}`);
  }
  for (const worker of sides) worker?.terminate();

  const summary = [
    ...[...areas].sort().map(([area, [count, bad]]) => `  ${area}: ${count} scripts, ${bad} differ`),
    `eval: ${names.length} scripts, ${differ} differ, ${lines.length} differences, ${new Set(informational.map((l) => l.split(":")[0])).size} with informational notes`,
    `lint, inspect, sync, features, scene glb: ${moreDiffer} scripts differ`,
    `traps or timeouts: reference ${traps[0].length} [${traps[0].join(" ")}], new ${traps[1].length} [${traps[1].join(" ")}]`,
  ];
  mkdirSync("out", { recursive: true });
  writeFileSync("out/wasm-parity.txt", [...lines, ...summary, ...more, ...informational].join("\n") + "\n");
  console.log(summary.join("\n"));
  process.exit(differ ? 1 : 0);
}

if (isMainThread) await main();
