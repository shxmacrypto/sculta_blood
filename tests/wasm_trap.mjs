// A real trap inside the module must reach the caller as a clear error, and the next load must
// work on a fresh instance.
import assert from "node:assert/strict";
import { evalPipe, loadSculta } from "../lib/index.mjs";

const engine = await loadSculta();
const session = engine.createSession();
session.eval("p = box(1,1,1)");

// Asking the module for more memory than 32 bits can address stops it.
assert.throws(
  () => engine._run(() => engine.exports.sculta_alloc(0xfffffff0)),
  (err) => err instanceof WebAssembly.RuntimeError && /SCULTA_WASM_TRAP/.test(err.message),
);

// The old instance is never called again, and freeing its session does nothing.
assert.throws(() => session.inspect(), /SCULTA_WASM_TRAP/);
assert.throws(() => session.eval("q = box(1,1,1)"), /SCULTA_WASM_TRAP/);
session.free();

const fresh = await loadSculta();
assert.notEqual(fresh, engine, "the trapped instance is evicted from the cache");
assert.equal((await evalPipe("p = box(1,2,3)")).parts.p.volume, 6);

console.log("PASS: WASM trap containment and recovery");
