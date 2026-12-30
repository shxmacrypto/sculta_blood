// Builds wasm/sculta.wasm from src/wasm with Blood, on Windows, macOS and Linux.
//
// Needs `blood` on PATH (or $BLOOD), Clang 16+ ($BLOOD_CC) and wasm-ld ($BLOOD_WASM_LD, or in
// $BLOOD_LLVM_BIN). `wasm-opt` from Binaryen is used when it is installed; without it the module is
// only larger.

import { spawnSync } from "node:child_process";
import { mkdirSync, readFileSync, statSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
import { brotliCompressSync, gzipSync } from "node:zlib";

const root = join(dirname(fileURLToPath(import.meta.url)), "..");
const output = join("wasm", "sculta.wasm");

function run(program, args) {
  const result = spawnSync(program, args, { cwd: root, stdio: "inherit" });
  if (result.error) throw result.error;
  if (result.status !== 0) process.exit(result.status ?? 1);
}

mkdirSync(join(root, "wasm"), { recursive: true });
// `z` and full LTO give the smallest module.
run(process.env.BLOOD || "blood", [
  "build", "sculta.wasm.main",
  "--target", "wasm32-unknown-unknown",
  "--emit", "cdylib",
  "--opt", "z",
  "--lto", "full",
  "-o", output,
]);

const found = spawnSync("wasm-opt", ["--version"], { stdio: "ignore" });
if (!found.error && found.status === 0) {
  run("wasm-opt", [
    "-Oz", "--enable-simd", "--enable-bulk-memory", "--enable-sign-ext",
    "--enable-mutable-globals", "--enable-nontrapping-float-to-int",
    output, "-o", output,
  ]);
}

const module = readFileSync(join(root, output));
if (WebAssembly.Module.imports(new WebAssembly.Module(module)).length !== 0) {
  console.error("sculta.wasm must not import anything: the JavaScript loaders pass no imports");
  process.exit(1);
}
const kb = (bytes) => `${(bytes / 1024).toFixed(0)} KiB`;
console.log(
  `${output}: ${kb(statSync(join(root, output)).size)}, gzip ${kb(gzipSync(module, { level: 9 }).length)}, ` +
    `brotli ${kb(brotliCompressSync(module).length)}`,
);
