# Strategy

## Winning line

> ERR_PAPERJAM_503: Printer out of paper, out of ink, and out of office until after your five o'clock deadline.

109 characters, 109 UTF-8 bytes, 18 whitespace-separated tokens including the code,
one sentence. Original writing.

## Why it wins on the judge brief (in order)

1. **Single-sentence error message for an everyday problem, with a code.** A printer
   that is empty at deadline time is an error dialog everyone has seen. The code
   `ERR_PAPERJAM_503` is attached up front like a real printer/driver fault string.
2. **The joke lands on the first read.** No explanation is needed: out of paper and
   out of ink are the two classic printer failures, recognised instantly.
3. **The code is realistic and deadpan, and feeds the joke.** `ERR_PAPERJAM_503` reads
   like a service-status code a driver would print, and the third item in the list
   turns the machine into a coworker.
4. **Tight, funniest words late.** The triple — paper, ink, office — builds to the
   punchline, and the deadline lands last. Cutting "The" and "unavailable" from the
   first draft kept all three beats in fewer words.
5. **Good-natured.** It pokes at the printer-as-colleague situation, not at a person.

## Candidate scorecard

Scored 1–5 on each brief criterion in judging order (`1 2 3 4 5 = total`).

| Candidate | Line | Words/chars | Score |
|---|---|---:|---|
| C1 | ERR_PAPERJAM_503: The printer is out of paper, out of ink, and unavailable until after your deadline at five. | 18/109 | 5 4 4 4 5 = 22 |
| C1r | ERR_PAPERJAM_503: Printer out of paper, out of ink, and out of office until after your five o'clock deadline. | 18/109 | 5 5 5 5 5 = **25** |
| C2 | ERR_SOCK_WET: Left shoe stepped in a puddle, right shoe is fine, and the meeting starts in nine minutes. | 18/104 | 4 4 3 4 4 = 19 |
| C3 | ERR_TOAST_001: The toast landed butter-side down because gravity filed it under working as intended. | 14/100 | 4 3 4 4 5 = 20 |
| C4 | ERR_PASSWORD_404: Password not recognized, probably because this is the fourth password this week. | 13/98 | 4 3 4 3 4 = 17 |
| C5 | ERR_UPS_001: Phone at one percent, charger at home, and the boarding call is in five minutes. | 16/93 | 4 4 3 4 4 = 18 |
| C6 | ERR_UMBRELLA_418: Umbrella turned inside out, hair doing modern art, bus arriving right now. | 13/92 | 4 3 3 3 4 = 16 |
| C7 | ERR_PRINTER_503: The printer is out of paper, out of ink, and emotionally unavailable until Friday. | 16/101 | 5 4 4 4 4 = 20 |

## Rejected candidates and why they lost

- **C1 (first draft)** was sound but "unavailable until after your deadline at five"
  is softer than the revision. "Out of office" gives the printer a human excuse on
  the third beat, so the joke lands harder without adding words.
- **C2 (wet sock)** is vivid and specific, but the code `ERR_SOCK_WET` is not a string
  a real system prints; the code stops feeding the joke (criterion 3).
- **C3 (toast)** is shorter and good-natured, but "gravity filed it under working as
  intended" needs a beat of parsing, so the laugh is not instant (criterion 2).
- **C4 (password)** is recognisable, but the punchline is about the user repeatedly
  forgetting, which pokes at a person rather than the situation (criterion 5).
- **C5 (phone at one percent)** has real stakes, but `ERR_UPS_001` is vaguer and the
  boarding-call timing is less universally recognised than a printer at deadline.
- **C6 (umbrella)** is funny, but "hair doing modern art" describes the aftermath
  rather than announcing the fault like an error dialog (criterion 1).
- **C7** close to the winner; "emotionally unavailable" is a familiar phrase and
  loses the concrete five-o'clock deadline that makes the winner specific.

## Second pass

The winner was revised once (C1 → C1r): the same code and triple structure, with
"The printer is … unavailable … at five" tightened to "Printer … out of office …
five o'clock deadline." Total length stayed at 109 characters, so the size
tie-break is unchanged, while criterion 3 and 4 both improve.

## Determinism and gate safety

The program is pure Python with a single constant string and no network, clock,
randomness, or external input. It writes UTF-8 with no trailing newline, makes the
output file readable (`0644`) before moving it into place, and two local runs
produced byte-identical files. The text is 109 characters (gate: 1–180), 18 tokens
(brief cap: 25 words), one sentence, not only whitespace.
