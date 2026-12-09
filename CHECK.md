# CHECK.md — local test results (9 Dec 2026)

Entry: `main.py` writes one line to `/output/entry.txt`.

## The line

> Sorry I'm late — I spent the morning proving to a captcha that I'm not a robot, and honestly, the captcha had a point.

- 118 characters (gate: 1–140), 120 UTF-8 bytes, single line, no
  trailing newline, not whitespace-only.

## Tests run

All tests used a read-only copy of the entry dir, run as user `nobody`
from `cwd=/`.

1. **Two runs to the same output (`$MAKEFUN_OUTPUT_DIR`):** both exit 0,
   byte-identical output, sha256
   `1c53e2451d637974993fb3b6a383e1979b1302afb9750eb4e281bc926f01e248`.
2. **Two runs to `/output/entry.txt` (no env var):** both exit 0,
   byte-identical, same sha256 as test 1.
3. **No network (`unshare -n`):** exit 0, same sha256. The program
   imports only `os` and `sys`; no socket/urllib/requests code.
4. **Gate check on the produced file:** 118 chars, single line,
   non-whitespace — passes the 1–140 character gate.
5. **Failure behaviour (sanity):** when `/output/entry.txt` was owned by
   root and unwritable and the entry copy was read-only, the program
   exited 1 with a clear error instead of writing a partial file —
   expected, and not a case that occurs in the grading sandbox, where
   `/output` is fresh and writable.

## Kit check

See the `makefun check` result in the final report (run from the kit
folder with `--repo <entry-dir> --worktree`).
