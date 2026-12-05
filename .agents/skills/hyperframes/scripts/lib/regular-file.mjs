import { closeSync, constants, fstatSync, lstatSync, openSync, readFileSync } from "node:fs";

export function readRegularFile(path, noFollow = constants.O_NOFOLLOW ?? 0) {
  let fd;
  try {
    fd = openSync(path, constants.O_RDONLY | noFollow | (constants.O_NONBLOCK ?? 0));
  } catch {
    return undefined;
  }
  try {
    const opened = fstatSync(fd, { bigint: true });
    const atPath = lstatSync(path, { bigint: true, throwIfNoEntry: false });
    const same =
      opened.isFile() && atPath?.isFile() && opened.dev === atPath.dev && opened.ino === atPath.ino;
    return same ? readFileSync(fd) : undefined;
  } finally {
    closeSync(fd);
  }
}
