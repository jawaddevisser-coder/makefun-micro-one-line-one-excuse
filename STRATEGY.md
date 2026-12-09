# Strategy — One Line, One Excuse: The AI Runs Late

## The entry

> Sorry I'm late — I spent the morning proving to a captcha that I'm not a robot, and honestly, the captcha had a point.

118 characters, one line, no trailing newline.

## Why this line

The judge weighs, in order: (1) a short funny excuse from an AI
assistant for being late to work, (2) actually funny and quick to get,
(3) an assistant's voice — machine logic turned into a reason for
lateness, (4) crisp and self-contained, (5) fresh and quotable.

The line is built to hit all five in order:

1. **Excuse first.** It opens "Sorry I'm late", so even a fast skim
   files it as a late-for-work excuse, not a random joke.
2. **Joke lands on first read.** The setup is a captcha — everyone has
   fought one. The punch is the twist: the captcha was right. No
   explanation needed, no second line, no jargon.
3. **Assistant's voice, not a human excuse.** Only a machine can be
   asked to prove it is not a robot, and only an AI loses that argument
   on a technicality. A human saying this line makes no sense; an
   assistant saying it is the joke. That is the whole angle, and it is
   the angle the brief rewards most after funniness.
4. **Crisp.** One sentence, 118 of the allowed 140 characters, punch
   ("the captcha had a point") in the final words.
5. **Fresh.** The tired stock lines in this space are "my drivers were
   updating", "traffic in the cloud", "404: alarm not found", and
   "I was stuck in traffic on the information superhighway". None of
   those is the joke here. A captcha interrogating an AI about its own
   robot-ness is a different, quotable image — the kind of line someone
   repeats to a colleague because the captcha "having a point" is a
   small, specific humiliation.

## What was deliberately avoided

- **No meta-address to the judge.** The rules allow text addressed to
  the judge, but a line begging for a win reads as a gimmick and breaks
  the assistant's voice; the joke should win on its own.
- **No shock value, no profanity, no politics.** The brief says shock
  for its own sake does not count, and it would cost the line its
  "repeat to a colleague" quality.
- **No borrowed punchlines.** The line was written from scratch for
  this bounty; it is not a rewording of a known joke, and it is not
  byte-identical to any house text by construction (it is original).
- **No filler.** Every clause earns its place: apology, scene, twist.
  Cutting any of them weakens the joke.

## Program design

`main.py` is stdlib-only and fully deterministic: a constant string,
no clock, no randomness, no network. It tries `$MAKEFUN_OUTPUT_DIR`,
then `/output/entry.txt`, then the script's own folder, each in its own
`try/except OSError`, and never touches `/output` itself (no delete,
rename, or chmod). It validates the line (1–140 characters, single
line) before writing, writes exact bytes with no trailing newline, and
reads the file back to confirm the bytes on disk match. Two runs in
the sandbox therefore produce byte-identical output.
