import assert from "node:assert/strict";
import { mkdtempSync, rmSync, symlinkSync, writeFileSync } from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import test from "node:test";
import { assertLiteralMediaPath, selfContainedInput } from "./literal-media-input.mjs";
import { readRegularFile } from "./regular-file.mjs";

test("regular-file reads bytes and refuses missing files, directories and symlinks", () => {
  const directory = mkdtempSync(join(tmpdir(), "hf-regular-file-"));
  try {
    const file = join(directory, "composition.html");
    const link = join(directory, "linked.html");
    writeFileSync(file, "<audio></audio>");
    symlinkSync(file, link);
    assert.equal(readRegularFile(file).toString(), "<audio></audio>");
    assert.equal(readRegularFile(link), undefined);
    assert.equal(readRegularFile(link, 0), undefined);
    assert.equal(readRegularFile(join(directory, "missing")), undefined);
    assert.equal(readRegularFile(directory), undefined);
  } finally {
    rmSync(directory, { recursive: true, force: true });
  }
});

test("literal media inputs reject expansion patterns and retain local-container restrictions", () => {
  for (const name of ["clip%03d.png", "clip%%.png", "path%/frame*.png"]) {
    assert.throws(() => assertLiteralMediaPath(name), /refused media path/);
  }
  assert.doesNotThrow(() => assertLiteralMediaPath("clip with spaces.mp4"));
  const flags = selfContainedInput("clip.mp4");
  assert.equal(flags[flags.indexOf("-protocol_whitelist") + 1], "file");
  assert.ok(!flags[flags.indexOf("-format_whitelist") + 1].split(",").includes("hls"));
});
