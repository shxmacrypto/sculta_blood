import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { ScultaEngine, loadSculta, evalPipe, exportMesh } from "../lib/index.mjs";

const marker = /SCULTA_BOOLEAN_APPROXIMATE/;
const shifted = "p=box(2,2,2)|add(box(1,1,1)|rot(0,0,0.0000001),at=(1.499999,1,1.5))";
const exact = "p=box(2,2,2)|add(box(2,2,2),at=(1,0,0))";
const bytes = await readFile(new URL("../wasm/sculta.wasm", import.meta.url));
const wasm = await WebAssembly.compile(bytes);
const engine = await loadSculta(wasm, { fresh: true });
assert.equal(engine.exports.sculta_boolean_nudge_policy_version(), 2);
for (const exports of [{}, { sculta_boolean_nudge_policy_version: () => 1 }]) {
  assert.throws(() => new ScultaEngine({ exports }), /SCULTA_WASM_POLICY_MISMATCH/);
}

// Known, accepted difference from the former Rust module: it could only solve this grazing
// Boolean by shifting the tool, so it refused it in strict mode and reported
// SCULTA_BOOLEAN_APPROXIMATE otherwise. The Blood engine solves it exactly, so nothing is shifted,
// refused or reported, in either mode, and the bytes can be exported.
const session = engine.createSession();
try {
  for (const strict of [true, false]) {
    const solved = session.eval(shifted, { strict });
    assert.equal(solved.ok, true);
    assert.equal(solved.boolean_approximate, false);
    assert.ok(!solved.warnings.some(w => marker.test(w)));
    assert.equal(solved.parts.p.watertight, true);
    assert.equal(solved.parts.p.non_manifold_edges, 0);
    assert.equal(solved.parts.p.components, 1);
  }
  assert.ok(session.exportBytes("stl").length > 84);
  assert.ok(session.exportSceneBytes("glb").length > 20);
  session.tx("undo");
  assert.equal(session.eval(exact).boolean_approximate, false);
} finally {
  session.free();
}

const obs = await evalPipe(exact, { wasm });
assert.equal(obs.boolean_approximate, false);
assert.equal(obs.parts.p.volume, 12);
assert.ok((await exportMesh(shifted, "stl", { wasm })).length > 84);
assert.ok((await exportMesh(shifted, "glb", { wasm, scene: true })).length > 20);
assert.ok((await exportMesh(exact, "stl", { wasm })).length > 84);
console.log("PASS: WASM Boolean policy, rollback and byte exports");
