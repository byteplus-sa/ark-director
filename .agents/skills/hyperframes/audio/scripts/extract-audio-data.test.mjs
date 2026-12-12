import assert from "node:assert/strict";
import { spawnSync } from "node:child_process";
import {
  linkSync,
  lstatSync,
  mkdtempSync,
  readdirSync,
  readFileSync,
  rmSync,
  symlinkSync,
  writeFileSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import { test } from "node:test";

const scripts = fileURLToPath(new URL(".", import.meta.url));
const python = ["python3", "python"].find(
  (name) => spawnSync(name, ["-c", "import sys; assert sys.version_info >= (3, 8)"]).status === 0,
);

test("audio analysis keeps the last 24 fps sample and handles clips shorter than a frame", { skip: !python }, (t) => {
  const run = `import runpy, sys
try:
    import numpy as np
except ModuleNotFoundError as error:
    if error.name == "numpy":
        sys.exit(77)
    raise
sys.path.insert(0, sys.argv[1])
extract = runpy.run_path(sys.argv[1] + "/extract-audio-data.py")["extract"]
samples = np.zeros(44100, dtype=np.float32)
samples[-1] = 1
extract.__globals__["decode_audio"] = lambda _: samples
result = extract("synthetic", 24, 4)
assert result["totalFrames"] == 24
assert result["frames"][-1]["rms"] == 1
samples = samples[:10]
result = extract("synthetic", 24, 4)
assert result["totalFrames"] == 0 and result["frames"] == []
`;
  const result = spawnSync(python, ["-B", "-c", run, scripts], { encoding: "utf8" });
  if (result.status === 77) return t.skip("audio analysis requires NumPy");
  assert.equal(result.status, 0, result.stderr);
});

// main() as the script runs it, with the analysis stubbed: numpy and ffmpeg are not what is under test.
const RUN = `import runpy, sys, types
sys.modules.setdefault("numpy", types.SimpleNamespace(ndarray=object))
sys.path.insert(0, sys.argv[1])
main = runpy.run_path(sys.argv[1] + "/extract-audio-data.py")["main"]
main.__globals__["extract"] = lambda path, fps, bands: {"totalFrames": 0, "bands": bands, "frames": []}
sys.argv = ["extract-audio-data.py", "in.mp3", "-o", sys.argv[2]]
main()`;

for (const [kind, plant] of [
  ["symbolic link", (target, at) => symlinkSync(target, at)],
  ["hard link", (target, at) => linkSync(target, at)],
]) {
  // fails without the fix: main() wrote with open(path, "w"), which truncates the target of a link at path.
  test(
    `extract-audio-data replaces a ${kind} at audio-data.json, never its target`,
    { skip: !python },
    (t) => {
      const dir = mkdtempSync(join(tmpdir(), "audio-data-link-"));
      t.after(() => rmSync(dir, { recursive: true, force: true }));
      const victim = join(dir, "victim.txt");
      writeFileSync(victim, "victim");
      const out = join(dir, "audio-data.json");
      plant(victim, out);
      const result = spawnSync(python, ["-c", RUN, scripts, out], { encoding: "utf8" });
      assert.equal(result.status, 0, result.stderr);
      assert.equal(readFileSync(victim, "utf8"), "victim");
      assert.deepEqual(JSON.parse(readFileSync(out, "utf8")), {
        totalFrames: 0,
        bands: 16,
        frames: [],
      });
      const entry = lstatSync(out);
      assert.equal(entry.isFile(), true);
      assert.equal(entry.nlink, 1);
      assert.deepEqual(readdirSync(dir).sort(), ["audio-data.json", "victim.txt"]);
    },
  );
}

test("extract-audio-data preserves a colliding temporary file and cleans failed publication", { skip: !python }, (t) => {
  const dir = mkdtempSync(join(tmpdir(), "audio-data-failure-"));
  t.after(() => rmSync(dir, { recursive: true, force: true }));
  const run = `import pathlib, runpy, sys, types
from unittest.mock import patch
sys.modules.setdefault("numpy", types.SimpleNamespace(ndarray=object))
sys.path.insert(0, sys.argv[1])
replace = runpy.run_path(sys.argv[1] + "/extract-audio-data.py")["replace_file"]
out = pathlib.Path(sys.argv[2]) / "out.json"
temp = pathlib.Path(str(out) + ".hffixed.tmp")
out.write_text("original")
temp.write_text("another writer")
with patch("secrets.token_hex", return_value="fixed"):
    try:
        replace(str(out), "new")
        raise AssertionError("collision accepted")
    except FileExistsError:
        pass
    assert temp.read_text() == "another writer"
    temp.unlink()
    with patch("os.replace", side_effect=OSError("publication failed")):
        try:
            replace(str(out), "new")
            raise AssertionError("failure swallowed")
        except OSError:
            pass
    assert not temp.exists()
    assert out.read_text() == "original"
`;
  const result = spawnSync(python, ["-B", "-c", run, scripts, dir], { encoding: "utf8" });
  assert.equal(result.status, 0, result.stderr);
});
