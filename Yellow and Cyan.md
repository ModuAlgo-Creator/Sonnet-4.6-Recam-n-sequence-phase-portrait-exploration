# Yellow and Cyan — does the retesting take over?

18 December 2026. The question, in the terms of the Life grid: orange is a subtract, cyan is an add onto a new number, yellow is an add landing on a cell that is already coloured. **Does yellow eventually overwrite the cyan?**

Run: 300,000,000 steps, every cell tracked. Script: `study_scripts/study_l.py`.

---

## Short answer

1. **No. Most cyan stays cyan, permanently.** About a third of cyan cells are overwritten by yellow. The rest can never be.
2. **The reason is a rule that can be proved:** an add at step n always lands on a number of at least n. So once the step counter has passed a cell's number, no add can ever land on that cell again.
3. **This is the "moving too fast to go back" idea, and for adds it is exactly true.** It is false only for subtracts.
4. **So the grid has a freeze line** at cell number = step number. Behind the line, the only thing that can still happen is a black cell turning orange.
5. **Yellow can never fill a black cell.** Only orange can.

---

## 1. The rule

| Statement | Why |
|---|---|
| An add at step n lands on a(n−1) + n, which is at least n | a(n−1) is never negative |
| So cell k can only be painted cyan or yellow at steps n ≤ k | Follows |
| A subtract only ever lands on an uncoloured cell | The rule of the sequence |
| **After step k, cell k can change in only one way: black → orange** | Follows from the three above |

Checked on the run:

| Check | Result |
|---|---|
| Yellow paints that landed below the current step number | 0 of 86,228,729 |
| First visits by an add that came after step k (cells 0 to 500,000) | 0 of 44,368 |
| First visits by a subtract that came after step k | 398,945 of 450,830 |

Every late arrival on the grid is orange. There are no exceptions and there cannot be.

---

## 2. What happens to the cyan

Final colours of cells behind the freeze line, by doubling range of cell number. For these cells the yellow question is closed for good.

| Cell range | Cyan kept | Cyan turned yellow | Share of cyan overwritten | Share of orange overwritten |
|---|---|---|---|---|
| 1,024 – 2,048 | 100 | 57 | 36.3% | 1.2% |
| 4,096 – 8,192 | 468 | 152 | 24.5% | 3.5% |
| 32,768 – 65,536 | 1,672 | 2,387 | 58.8% | 4.8% |
| 131,072 – 262,144 | 7,427 | 3,353 | 31.1% | 3.3% |
| 1,048,576 – 2,097,152 | 94,032 | 45,454 | 32.6% | 5.2% |
| 8,388,608 – 16,777,216 | 434,611 | 167,498 | 27.8% | 2.6% |
| 33,554,432 – 67,108,864 | 1,817,252 | 1,479,390 | 44.9% | 7.6% |
| 134,217,728 – 268,435,456 | 8,321,172 | 2,363,277 | 22.1% | 12.2% |
| All cells from 1,024 to 300,000,000 | 17,206,888 | 6,188,351 | 26.5% | 6.9% |

- The share of cyan overwritten moves between about a fifth and a half. It shows no drift toward 100%.
- Yellow hits cyan far more often than it hits orange, cell for cell.
- Of all coloured cells behind the line: orange 76.9%, cyan 12.8%, yellow 10.3%.
- One number was landed on 57 times.

The ranges above 16 million are still mostly black. Those black cells can only turn orange later, so the yellow share there can only fall.

---

## 3. What this means for the grid

**The freeze line.** Picture a ring on the spiral at cell number = step number, moving outward one cell per step.

| Region | What can still happen there |
|---|---|
| Ahead of the line (cell number above the step number) | Everything: orange, cyan, and yellow over either |
| Behind the line | Black → orange, and nothing else |

**A prediction that can be watched.** On a grid of about 200,000 cells, once the step counter passes 200,000 the whole screen is behind the line. From then on every new dot is orange, and no cell changes colour that already has one.

**Two separate contests.**

| Contest | Where it is decided | Who can win a cell |
|---|---|---|
| Yellow against cyan | At the front, before the freeze line arrives | Settled for each cell by step k, permanently |
| Black gaps getting filled | Behind the line, at any later time | Orange only |

The well-known open question (does every number eventually appear?) is entirely the second contest. The yellow-and-cyan question is entirely the first. Neither decides the other: yellow cannot fill a gap, and a gap being filled never changes a yellow or cyan cell.

---

## 4. Is any of this already out there?

| Topic | Found | Where |
|---|---|---|
| How many times each number appears | Yes, as data | OEIS A064284 |
| Smallest number to appear n times (42, 261, 490, 494, 5447, …) | Yes, as data | OEIS A064369 |
| The first repeated value, 42 | Yes | OEIS A005132 comment, 2014 |
| The freeze rule (a number can only be repeated at steps up to itself) | Not found | Checked A005132 and A064284 comments, and the part of arXiv:2612.03291 that could be read |
| What share of add-first numbers get repeated | Not found | Same |
| Step of first appearance, and the record late arrivals | Yes | OEIS A057167, A064227, A064228 |
| Balance of adds against subtracts, and growth | Yes, actively | arXiv:2612.03291 (December 2026), which works with the same adds-minus-subtracts count |

The freeze rule is a one-line fact, so it is very likely known to the people who compute this sequence, even though it was not found written down.

**Note added later the same day.** The full text of arXiv:2612.03291 has since been read. It does not treat repeats, the freeze rule, or the classification of alternating runs. It contains two figures: the first hundred terms, and the running balance of adds minus subtracts. Ben Chaffin's page on computing the sequence (see the README references) was also read: on repeats it says only that duplicate terms are allowed when adding, and it does not state the freeze rule.

---

## Limits

- 300,000,000 steps. The proportions in section 2 are measurements; only the rule in section 1 is proved.
- "No drift toward 100%" is a statement about the ranges measured, not a proof about the limit.
- The literature check covered the OEIS pages named above, one OEIS search, and part of one paper.

## Reproduce

```
python study_scripts/study_l.py 300000000
```

About 90 seconds and 2 GB of memory.
