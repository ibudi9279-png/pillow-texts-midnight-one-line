# Build log — Your Pillow Texts You at Midnight ($2)

Gate: `/output/entry.txt` UTF-8, 1–140 characters, not only whitespace;
judge brief wants one funny midnight text from your own pillow, ending
with a period. Lessons applied: draft ~10 and discard the first idea;
pillow accuses/protects YOU directly (not a third person); one mundane,
exact detail; refusal / small-win close instead of a flat complaint;
avoid well-worn sleep jokes (cold side, drool, snoring).

## Candidates drafted (first discarded)

1. DISCARDED (first idea, stock): "You drool on me every night and still blame the mattress."
2. "You flipped me for the cold side at 2:14, then parked your phone on my corner. Tonight the warm half is mine." — refusal close, but cold-side is well-worn.
3. "You cried into me on Tuesday, then told everyone you're fine. I kept your secret. Now wash my case." — protective, tender; close is a chore, softer laugh.
4. "You practiced 'we need to talk' into me six times. Say it to him, not my seam. I'll be here either way." — seed of the winner; close too soft.
5. "You hid your phone under me at 3 a.m. and read her texts twice. Delete the thread, then sleep." — accusatory, but phone-under-pillow is common in this field.
6. "You keep punching me into shape before bed. One more fluff and I testify about the 2 a.m. fridge cheese." — funny threat, two jokes competing.
7. "You whispered your password into me in your sleep. Relax, I forget everything except your snoring." — snoring is stock.
8. "You used me to muffle a laugh at his funeral story. I covered for you. We're even, now breathe." — fresh, but the laugh needs a beat to parse.
9. "You turned me over four times hunting the cold side. It was under your cheek the whole time. Take the win." — small-win close, cold-side again.
10. WINNER: "You rehearsed 'we need to talk' into my seam six times at 1:07 a.m. Sleep first; I'm not delivering it for you."

Why #10: only a pillow could send it (rehearsing into its seam), it
accuses and protects you in one breath, the detail is mundane and exact
(six times, 1:07 a.m. — revised from a round "1 a.m." after the first
test so the timestamp reads like a real text), and it closes on a
refusal — the pillow acts instead of merely complaining.

## Tests

- Two local runs to separate temp dirs, byte-identical output.
- Gate check: length, single line, ends with period, no trailing newline.
- Negative test: guard rejects overlong / blank / multi-line / no-period lines.
