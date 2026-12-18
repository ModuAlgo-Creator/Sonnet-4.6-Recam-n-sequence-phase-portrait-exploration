# Table Study Results — where the kite breaks

18 December 2026. An independent recomputation of everything in this folder: the sequence, the residual, the three tools' own settings, and every claim in the README. Nothing in the README or the tools was changed by this study. The scripts are in `study_scripts/` and run on plain Python with no libraries.

**Note added later the same day.** The break structure in sections 2 and 3 was found by watching the phase portrait — the goal was to understand the shape, not to map out breaks. After several hours of exploration and numerical confirmation, we searched for prior work. Ben Chaffin's page (February 7, 2026; see README references) describes the same two endings for the alternating runs, which he calls "ping-pong sections", and uses them to jump whole sections computationally to reach 10^612 terms. His question was the smallest: which integers are still missing? Ours was the largest: what shape does the sequence make? The two lines of work crossed at the same structural fact from opposite directions. Whether the proof that a climb is never exactly two adds is already known was not checked.

Words used here:
- **S** = a subtract move (orange). **A** = an add move (cyan).
- **Alternation** = the moves going S, A, S, A…
- **UP break** = adds in a row. **DOWN break** = subtracts in a row.
- **N steps** = the terms a(0) to a(N).

---

## Short answer

1. **The kite is the alternation.** While the moves go S, A, S, A, every point sits in one flat plane and the two colours sit on opposite sides of the centre.
2. **The kite breaks in exactly two ways:** adds in a row (UP) or subtracts in a row (DOWN). Nothing else takes a point off the plane.
3. **An UP break is never two adds. It is always three or more.** This is provable in three lines and holds in ten million steps.
4. **UP breaks are caused by the "can't revisit" rule, never by zero.** DOWN breaks need room above zero. Zero itself does not break the kite; it causes 57% of all the ordinary adds, at every scale tested.
5. **The open growth question lives entirely in the breaks.** Adds minus subtracts equals (double adds) minus (double subtracts), to within 1. Alternation contributes nothing to the imbalance.
6. **The lines in all three tools are not the path of the sequence.** The dots are right. The lines join dots in depth order, and fewer than 6% of them join two consecutive terms.
7. **At the tools' settings (first 600 terms) the picture is mostly breaks, not kite.** 93% of those steps are within 30 steps of a break. The clean kite only dominates later.

---

## 1. Fix first: the lines in the tools are not the path

All three tools sort the points by depth (so near points draw over far ones) and then draw each line from one point to the next **in that sorted order**, not in time order.

- `recaman_step.html` lines 189 and 201–202
- `recaman_face.html` lines 179 and 185–186
- `recaman_portrait.html` lines 231 and 240–241

How many drawn lines join two consecutive terms of the sequence (first 600 terms):

| Lag | Face view | Top view | Side view | Free view |
|---|---|---|---|---|
| 1 | 33 of 597 (5.5%) | 1 of 597 | 1 of 597 | 1 of 597 |
| 2 | 11 of 595 | 29 of 595 (4.9%) | 0 of 595 | 2 of 595 |
| 7 | 4 of 585 | 1 of 585 | 2 of 585 | 0 of 585 |

What this changes:

| Thing seen in the tools | Real or drawing effect |
|---|---|
| Where each dot is | Real |
| Orange / cyan / yellow colour of the newest dot in the step tool | Real |
| Triangles, nested rectangles, X shapes, "pyramids" made of lines | Drawing effect. The lines connect depth neighbours |
| The shape changing as the free view is rotated | Drawing effect. Rotating changes the depth order, so the lines rewire |
| "A line is taken away and moved" when stepping one point | Drawing effect. A new dot is inserted into the depth order, so one line is replaced by two |
| The bright "head" dot in the portrait and face tools | Not the newest point. It is the nearest point (portrait) or the last in depth order (face) |

Two smaller differences between the tools: the portrait tool uses 500 terms and the other two use 600; the portrait and face tools skip the first 60 points and the step tool does not.

---

## 2. What the kite is made of

| Part | What makes it | Evidence |
|---|---|---|
| The flat plane (x = z) | Alternation. Two steps later the sequence is back on the same branch, 1 higher or 1 lower | Mean distance from the plane, scaled by n: **0.004** for points with no double move in their 3 steps, **1.27** for points with one (n from 100,000 to 1,000,000) |
| The long axis, close to direction (1, −1, 1) | The zigzag itself: high branch, low branch, high branch | 91.5% of the variance lies on one axis for n from 100,000 to 1,000,000. In the first 600 terms the long axis is instead the after-effect of breaks, direction (0.64, 0.43, 0.64), with 70% |
| The two colours on opposite sides | After a subtract you are on the low branch, after an add on the high branch | Cyan side: 436,232 adds and 122 subtracts. Orange side: 2 adds and 436,630 subtracts |
| Equal reach of the two halves | Both branches sit half a gap from their own average, and the gap is about n | Residual ÷ n averages −0.495 after a subtract and +0.506 after an add (first 600 terms) |
| The width of the kite | The breaks. After a break the 61-term average takes 30 steps to catch up, which pushes points sideways in the plane | Width shrinks as breaks get rarer (section 3d) |
| Points off the plane | The breaks themselves | Section 3 |

So the spine is the rule working normally and the width is the rule failing to alternate. With no breaks the portrait would be a straight line, not a kite.

---

## 3. Where the kite breaks

### 3a. The two breaks

| | UP break | DOWN break |
|---|---|---|
| Move pattern | A, A, A (three or more adds) | S, S (two or more subtracts) |
| Cause | The low branch, stepping down by 1, lands on a number already visited. The subtract is refused | From the low branch there is room for a second subtract: the target is above zero and not visited |
| Effect on the level | Rises by about 2n (measured mean +2.01n) | Falls by about n per extra subtract (measured mean −1.19n) |
| Example | Steps 100–102: 164 → 265 → 367 | Steps 234–235: 723 → 489 → 254 |
| Events in 10,000,000 steps | 2,338 | 3,702 |

Level changes were measured 3 steps either side of each event to 1,000,000 steps; where events sit close together that measure is approximate.

### 3b. Rules that hold

| Rule | Status |
|---|---|
| A run of adds is never exactly 2 long | **Proved** (below) and no exception in 10,000,000 steps. Run lengths seen: 1, 3, 4, 5, 6 |
| The second add of a double add is caused by a visited number, not by zero | 5,431 of 5,433 in 10,000,000 steps. The other 2 are steps 2 and 3, at the very start |
| A second subtract needs a(n−1) > n | True by the rule. Lowest ratio seen: 1.000 |
| An add straight after "add, subtract, subtract" always lands on a visited number | **Proved** (below). Example: 723 → 489 → 254 → 490, and 490 was a(232) |
| Off-plane means break | Section 2, first row |

Why never exactly two adds: say the moves are S, A, A at steps n−1, n, n+1, starting from q. Then the values are q−(n−1), then q+1, then q+n+2. The next subtract would land on q+n+2−(n+2) = q, which was visited. So a third add is forced.

Why the revisit after a double subtract: say the moves are A, S, S at steps n, n+1, n+2, and the add lands on h. The two subtracts take it to h−2n−3. An add at step n+3 then lands on h−n, which is where the sequence stood before step n.

### 3c. The zero wall and the visited wall

Every add happens because a subtract was refused. The refusal has two possible reasons.

| Steps | Adds refused by zero (target ≤ 0) | Adds refused by a visited number | Adds that land on a visited number |
|---|---|---|---|
| 600 | 61.3% | 38.7% | 124 (40.7% of adds) |
| 10,000 | 57.4% | 42.6% | 2,260 (45.1%) |
| 100,000 | 55.4% | 44.6% | 25,748 (51.5%) |
| 1,000,000 | 57.3% | 42.7% | 263,252 (52.6%) |
| 10,000,000 | 57.6% | 42.4% | 2,971,110 (59.4%) |

Reading: zero does most of the ordinary bouncing, steadily, at every scale. The climbs (UP breaks) come only from the visited wall.

### 3d. The breaks thin out, and the kite narrows

Lag 1, residual = a(n) minus the centered 61-term average, signs taken about zero.

| Range of n | UP events | DOWN events | Median steps between events | Steps within 30 of a break | Points in the two zigzag octants | Same-sign octants | Other four octants | Variance on the three axes |
|---|---|---|---|---|---|---|---|---|
| 1 – 600 | 16 | 17 | 13 | 93.2% | 34.9% | 55.9% | 9.2% | 0.71 / 0.22 / 0.07 |
| 600 – 10,000 | 44 | 69 | 35 | 43.2% | 80.2% | 17.0% | 2.8% | 0.66 / 0.31 / 0.03 |
| 10,000 – 100,000 | 170 | 269 | 66 | 20.6% | 91.2% | 7.6% | 1.2% | 0.79 / 0.20 / 0.02 |
| 100,000 – 1,000,000 | 529 | 829 | 159 | 7.3% | 97.0% | 2.6% | 0.4% | 0.915 / 0.079 / 0.007 |

Reading: in the first 600 terms the breaks are closer together than the averaging window, so the tools show mostly the after-effect of breaks. From there on the kite gets cleaner and thinner. Double-move counts grow roughly like the square root of N in this range (126, 514, 1,724, 5,433 double adds at 10⁴, 10⁵, 10⁶, 10⁷).

### 3e. The balance

| Steps | Subtracts | Adds | Double adds | Double subtracts | Adds − subtracts | Double adds − double subtracts | Subtract share | Step-weighted subtract share | a(N) ÷ N |
|---|---|---|---|---|---|---|---|---|---|
| 600 | 295 | 305 | 33 | 23 | 10 | 10 | 0.491667 | 0.4991015 | 0.540 |
| 10,000 | 4,992 | 5,008 | 126 | 111 | 16 | 15 | 0.499200 | 0.4998134 | 1.866 |
| 100,000 | 49,990 | 50,010 | 514 | 495 | 20 | 19 | 0.499900 | 0.4999801 | 1.995 |
| 1,000,000 | 499,988 | 500,012 | 1,724 | 1,701 | 24 | 23 | 0.499988 | 0.4999979 | 2.057 |
| 10,000,000 | 4,999,986 | 5,000,014 | 5,433 | 5,406 | 28 | 27 | 0.4999986 | 0.4999998 | 2.044 |

Largest a(n) ÷ n in ten million steps: 7.382, at n = 24,399. Smallest positive integer not yet visited: 19 after 600 and 10,000 steps, 61 after 100,000, 1,355 after 1,000,000 and 10,000,000.

---

## 4. What this means for the open growth question

Two facts that are plain arithmetic, checked exactly at all five checkpoints:

- a(N) = (sum of the step sizes of all adds) − (sum of the step sizes of all subtracts).
- Step-weighted subtract share = 1/2 − a(N) ÷ (N(N+1)).

So "a(n) grows slower than n²" and "the step-weighted subtract share tends to 1/2" are the same statement. The README presents this as a deep link between the kite and the conjecture. It is a rearrangement. The paper cited there (arXiv:2612.03291) says in its abstract that its conjecture "is equivalent to subtractions having frequency 1/2"; the abstract does not define frequency, and the paper itself was not read for this study.

Two different things were being called "the kite is symmetric":

| Symmetry | What it is | Tied to the conjecture? |
|---|---|---|
| Equal reach: both halves extend n/2 from the centre | Automatic whenever the moves alternate | No |
| Equal counts: as many orange points as cyan | Subtract share = 1/2 | Yes, and it is decided entirely by the breaks |

The useful form: growth stays slow as long as UP breaks (+2n each) and DOWN breaks (about −n each) keep cancelling. In ten million steps they do: 5,433 double adds against 5,406 double subtracts. Nothing here proves they must.

---

## 5. What was seen by eye, checked against the sequence

Trail number k in the step tool shows step k − 1.

| Seen by eye | What the sequence does there | Match |
|---|---|---|
| Lag 1: calm, then activity at trails 101–102, busy to 106 | Steps 100, 101, 102 are the triple add 164 → 265 → 367, an UP break, after an unbroken alternating run from step 78 to step 100 | Yes |
| Lag 2: "big jump" at each of trails 69–74 | Steps 65–67 are a triple add (91 → 157 → 224). Steps 68–73 then alternate 156, 225, 155, 226, 154, 227. At an even lag every coordinate flips sign together, so each step crosses the whole cloud | Yes |
| Lag 1: trails 88, 89, 90 "interact" | Steps 87–89 are steady alternation (70, 158, 69). No break. The only change nearby: steps 84 and 86 land on visited numbers (156, 157) and step 88 does not (158) | No event found in the dot positions. Line rewiring (section 1) is the likely cause |
| "A line is taken away, then moved" | See section 1 | Drawing effect |
| First yellow dot "at trail 24" | The first add onto a visited number is step 24 (value 42), which is trail **25** | Off by one |

---

## 6. Claim-by-claim check

| # | Claim (README or exploration notes) | Verdict | What the numbers say |
|---|---|---|---|
| 1 | The portrait at lag 1 is a kite lying in one plane | Holds | The plane is x = z. 90.8% of the first 600 points are in the four octants that contain it (README says 89%, which came from a narrower window) |
| 2 | Orange and cyan land on opposite sides | Holds | Section 2 |
| 3 | The kite is asymmetric: orange clusters tight at the base, cyan forms the long arm | Does not hold | The README also says the ratio is exactly 1. In the tools the cloud looks lopsided because the scaling maps the smallest residual to −1 and the largest to +1, which moves the centre off zero |
| 4 | The two halves are equal, ratio 1 | Holds for reach | −0.495 and +0.506 already in the first 600 terms once scaled by n |
| 5 | The same kite appears rotated at lag 2, 3, 7 | Does not hold | A rotation keeps the variance shares. They are 0.70/0.25/0.05 at lag 1, 0.88/0.09/0.03 at lag 2, 0.59/0.28/0.14 at lag 3, 0.37/0.33/0.31 at lag 7 |
| 6 | The shape is a star tetrahedron / two pyramids | Does not hold | Already withdrawn in the README. The pyramid outlines were lines drawn in depth order |
| 7 | The shape collapses at lag 29 because 29 is half the period | Partly | Autocorrelation is −0.46 at lag 29 and +0.36 at lag 58, which supports a half-period. But lag 29 is not collapsed (0.62/0.21/0.17). The most collapsed lag is 2 |
| 8 | Sweet spot at lag 7; a broad plateau 7–14 | Holds with correction | Section 7. Top lags are 7, 16, 18, 9, all within 0.004. It is not one plateau |
| 9 | Dominant period 58–60 in the first 600 terms | Holds | Strongest periods 54.5 (19.5% of power) and 60 (9.9%). It is the spacing of UP breaks: 63, 52, 66, 47, 58 steps between n = 224 and 510. Period 2 carries about 22% |
| 10 | The add path lands on visited numbers; first at step 24 | Holds | a(20) = a(24) = 42. This is on the OEIS page (comment dated 2014), so it is known, not new |
| 11 | "About 40–50% of adds" are revisits | Holds with correction | It rises: 40.7% → 45.1% → 51.5% → 52.6% → 59.4% |
| 12 | 25,747 revisits in 100,000 terms (one count) vs 25,748 (the cross-check) | Both right | Step 100,000 is itself a revisit. One count stopped at step 99,999. There was no bug |
| 13 | Smallest missing integer after 10^230 terms is 852,655 | Out of date | The OEIS page now says 10^612 terms (comment dated February 2026), 852,655 still missing |
| 14 | Smallest missing after a million terms is 1,355 | Holds | Section 3e |
| 15 | Sub-quadratic growth is equivalent to subtract frequency 1/2 | Holds, but it is arithmetic | Section 4 |
| 16 | "The kite being symmetric is the conjecture" | Needs splitting | Section 4. Reach symmetry is automatic; count balance is the conjecture |
| 17 | The tool "strips the quadratic growth trend" | Does not hold | a(N) ÷ N is 0.54, 1.87, 2.00, 2.06, 2.04 at the five checkpoints. Growth is close to linear here. Quadratic is only the proven ceiling |
| 18 | "30-step centered window" | Correction | The code averages 30 either side: 61 terms |
| 19 | Outer chaos protects the inner structure | Does not hold | Already withdrawn. The inner part is the early small terms |
| 20 | The subtract side never revisits | Holds | By the rule |
| 21 | Growth is the consequence of the exclusion rule | Partly | The climbs are: every UP break is a visited-number refusal. The ordinary adds are mostly not: 57% are refused by zero |
| 22 | Zero is where the kite breaks / nosedives | Does not hold | Zero never causes a break. Near zero a second subtract is impossible, so alternation is forced |
| 23 | Delay embedding with PCA is singular spectrum analysis (Broomhead and King, 1986) | Holds | From memory, not looked up again |
| 24 | No earlier delay-embedding study of this sequence exists | Not checked | The searches were not repeated |
| 25 | Open since 1991 | Holds | OEIS lists a 1991 letter and a 1991 conjecture that every number appears, with a 2017 note "Today I'm not so sure" |
| 26 | The cited papers exist | Holds | arXiv:2612.03291 (2 Dec 2026, one author, 13 pages) and arXiv:2004.14000 (six authors) both load. Abstracts only |
| 27 | Black holes, force fields, the universe growing | Not testable | Nothing computed here bears on them |

---

## 7. The sweet spot

The balance score is highest where the three delay coordinates are least related to each other, which is where the residual's autocorrelation is near zero at both L and 2L.

| Lag | Autocorrelation at L | at 2L | Balance score |
|---|---|---|---|
| 5 | +0.14 | +0.32 | 0.955 |
| 7 | +0.03 | +0.07 | 0.998 |
| 9 | −0.08 | −0.08 | 0.994 |
| 14 | +0.07 | −0.14 | 0.990 |
| 16 | −0.01 | −0.08 | 0.997 |
| 18 | −0.08 | +0.01 | 0.994 |

The only lags with both values under 0.10 are 7, 9, 16 and 18, and those are the scorer's top four. So the sweet spot is real at these settings and it is the standard "first zero of the autocorrelation" choice. A high score means the cloud is closest to a round ball, which is the view with the least visible structure, not the most. It will move if N or the window changes.

---

## 8. Limits

- Everything measured stops at 10,000,000 steps. The octant and spacing tables stop at 1,000,000.
- The two short proofs in 3b are the only proofs here. Everything else is a count.
- The level change per break (+2.01n, −1.19n) is approximate where breaks sit close together.
- The arXiv and OEIS pages were read through a fetch tool, abstracts and comments only.
- The literature search and the lightning, ocean and Lorenz modes were not examined.

---

## 9. Suggested fixes (not applied)

| File | Fix |
|---|---|
| All three tools | Draw the lines in time order. Keep the depth sort only for the dots, or drop it |
| `recaman_portrait.html`, `recaman_face.html` | Put the highlight on the newest point |
| All three tools | Centre the residual on zero before scaling, so the middle of the kite is the middle of the screen |
| All three tools | Mark breaks: one colour for the points of an UP break, one for a DOWN break |
| `README.md` | Rows 3, 5, 13, 15, 16, 17, 18 of section 6 |

---

## Reproduce

```
python study_scripts/study_a.py
python study_scripts/study_c.py
python study_scripts/study_b.py 1e6
python study_scripts/study_b.py 1e7 counts-only
```

`study_a.py` and `study_c.py` use the tools' own settings (600 terms, 61-term centered average). `study_b.py` runs the break study; the ten-million run takes a few minutes and about 1 GB of memory.
