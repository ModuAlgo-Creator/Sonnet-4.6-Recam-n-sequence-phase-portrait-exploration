# Signal Analysis — what the corrected picture shows

18 December 2026. Follows `Table Study Results.md`. The step tool now draws its lines in time order, and the picture is a tight spike standing in a stack of nested rings. This file works out what each part is, what can be proved, and what the shape can and cannot tell us. Counts run to 10,000,000 steps. Scripts: `study_scripts/study_d.py` and `study_e.py`.

Setup used throughout: lag 1, so the point for step t is (x, y, z) = (r(t), r(t+1), r(t+2)), where r is the term minus the centered 61-term average. S = subtract, A = add. UP break = adds in a row, DOWN break = subtracts in a row.

---

## Short answer

1. **The spike is the kite seen edge-on.** Inside an alternating run the residual has an exact formula: r(t) = +(30/61)(t + ½) after an add and −(30/61)(t + ½) after a subtract. Its length is the step number. The spike is a clock.
2. **The rings are the breaks.** Each ring's height off the plane is 2t + 3, where t is the step. A ring is a timestamp, not a frequency band. Rings above the plane are UP breaks, rings below are DOWN breaks.
3. **The mirror placement of orange and cyan is provable** away from breaks. It follows from the same formula.
4. **As a signal it is one perfectly sharp tone (period 2) plus irregular jumps.** The ~58-step period is real only in the first 600 terms. Later, that hump sits wherever the averaging window puts it.
5. **A revisit rate of 100% would not mean new integers stop being covered.** Every subtract lands on a new number, always. One assumption in the question was wrong.
6. **The shape knows the time, every break, and the current height of the sequence. It cannot know which integers were skipped.** Adding 1 to every term gives the identical picture.
7. **Neuroscience: nothing found, and the resemblance is generic.**
8. **The pyramid is not specific to the "can't revisit" rule.** Made-up sequences with the same step sizes and no memory draw the identical layers. The rule leaves one permanent mark: every layer above the plane is a trapezoid, and most layers below are triangles.
9. **The two halves reaching equally far is not the conjecture.** A made-up sequence that grows like n² has equally long halves too.

---

## 1. The nested rings

| Question | Answer | Status |
|---|---|---|
| What is a ring? | One break. The off-plane coordinate of the point for step t is z − x = [a(t+2) − a(t)] − [2-step change of the average] | Derived |
| How big? | a(t+2) − a(t) is exactly +(2t+3) on a double add, −(2t+3) on a double subtract, and ±1 otherwise | Proved (it is two consecutive step sizes added). 0 violations in 1,000,000 points |
| Why nested? | Ring size is 2t + 3, so each later break makes a bigger ring | Follows |
| Why half above, half below? | UP breaks have z − x positive, DOWN breaks negative. In the tool the upper halves are cyan and the lower halves orange | Follows |
| Why hexagons? | An UP break is three adds, which puts two consecutive points off the plane: the path goes out, across, and back, three segments. A triple subtract does the same below. A double subtract puts one point off the plane, two segments | Follows from the run lengths. The outlines are measured in section 8a |
| Is it the normalization? | No. The tool's scaling is one uniform stretch and shift | — |
| Does it appear with the raw sequence? | The ring sizes do, exactly, since a(t+2) − a(t) uses no average. The rings would not be concentric: without the average removed, the whole figure slides as the level changes | Derived |
| Is a ring a frequency band? | No. A ring is one moment. Its size gives the step: t = (size − 3) ÷ 2 | — |

In the first 600 terms there are 33 off-plane points above (16 UP events) and 23 below (17 DOWN events). In the tool's units one raw unit is 0.00127, and the largest rings are at 0.92 to 0.95, from the breaks at steps 508 to 526.

---

## 2. The spike

**Exact formula.** If the moves alternate on every step within 31 steps of t, then

- r(t) = +(30/61)(t + ½) when step t was an add
- r(t) = −(30/61)(t + ½) when step t was a subtract

Why: the 61 terms centered on t hold 31 terms on t's own branch, which average exactly a(t), and 30 on the other branch, which average a(t) ∓ (t + ½). Checked on 906,588 such points up to step 1,000,000: no exceptions, largest error 5 × 10⁻¹⁰ (rounding).

| Question | Answer |
|---|---|
| What is the spike? | The plane x = z seen edge-on. Every alternating point lies in it, along a line close to direction (1, −1, 1) |
| Is it the period-2 alternation? | Yes. Consecutive points are ±(30/61)(t+½, −(t+3/2), t+5/2), jumping from one end to the other each step |
| What sets its height? | The step number. Consecutive points are about 1.70 × t apart. This comes straight from the rule: consecutive terms always differ by exactly n |
| Is it related to break frequency? | No. Breaks set the rings and the kite's width, not the spike's height |
| Is it the dominant feature? | Late on, yes: 96% of the signal's power for n between 262,144 and 524,288. In the first 600 terms, no: period 2 carries about 22% there, because 93% of those steps are within 30 steps of a break |

The fraction 30/61 belongs to the 61-term window. A window of 2w + 1 terms gives w ÷ (2w + 1).

---

## 3. The mirror

**Provable, with one condition.** Under the same condition as the formula above (no double move within 31 steps):

- a point after an add lies in the octant (+, −, +)
- a point after a subtract lies in the octant (−, +, −)
- each point is the mirror image of the one before it through the centre, plus one step of growth: P(t+1) = −P(t) ∓ (30/61)(1, −1, 1)

So the two sides are opposite, and they are not perfectly equal: each new point reaches 30/61 of a unit further than the last.

Within 31 steps of a break the statement can fail, and does. That is where the same-sign octants in the earlier tables come from.

---

## 4. What kind of signal it is

### The spectrum

Residual ÷ n, steps 262,144 to 524,288:

| Part | Share of power |
|---|---|
| Period 2 (the alternation) | 95.9% |
| Everything else | 4.1%, of which 61% sits at periods 32 to 128 |
| Strongest single line outside period 2 | Period 58, at 0.2% of the remainder |

### The ~58-step period follows the averaging window

Strongest period outside period 2, for different window lengths:

| Window | First 600 terms | Steps 262,144 to 327,680 |
|---|---|---|
| 21 terms | 22 | — |
| 31 terms | — | 25 |
| 41 terms | 54.5 | — |
| 61 terms (the tools) | 54.5 | 55 |
| 91 terms | 54.5 | — |
| 121 terms | 54.5 | 124 |
| 241 terms | — | 269 |

Reading: in the first 600 terms the 54.5-step period is real for any window of 41 terms or more. It is the spacing of UP breaks there (63, 52, 66, 47, 58 steps). Later it is not a property of the sequence: the hump moves with the window. A sudden jump passed through an averaging window always leaves a hump near the window's length. This refines row 9 of the claim table in `Table Study Results.md`.

### With the averaging removed

Level ÷ n (the midpoint of the two branches), same range of steps:

| Periods | Slope of power against frequency |
|---|---|
| 4 to 1,000 steps | about −2 (−1.8 to −2.4) |
| 1,000 to 30,000 steps | about −1 (−0.8 to −1.5) |
| Sharp lines | None. The strongest single line holds 5% |

A slope of −2 is what any signal made of sudden jumps gives. It is not a sign of anything special.

### The timing of the breaks (10,000,000 steps, 6,040 events)

| Measure | Value |
|---|---|
| After an UP break, the next break is DOWN | 2,281 of 2,338 (97.6%) |
| After a DOWN break, the next is UP / DOWN | 2,280 (61.6%) / 1,421 (38.4%) |
| DOWN events per UP event | 1.58 |
| Gap between events ÷ √n: median, mean | 0.23, 1.05 |
| 99th percentile, maximum | 12.8, 78.6 |
| Link between one gap and the next | +0.33 |

The pattern is up, then down once or twice. That fits the sizes: an UP break raises the level by about 2n and a DOWN break lowers it by about n. The gaps are bursty: mostly short, with rare very long ones.

### Sensitivity to the starting value

| Start | Result |
|---|---|
| 1 | Exactly the usual sequence plus 1. Every move identical for 1,000,000 steps |
| 2 | Moves differ from step 1. Breaks shared with the usual sequence (within 2 steps): 13 of 1,358 between steps 100,000 and 1,000,000. a(n) ÷ n at one million: 1.241 against 2.057 |
| 3 | Same story: 5 of 1,358 shared. a(n) ÷ n at one million: 0.604 |

The break counts stay similar (1,358, 1,348, 1,300). The break times do not.

### What signal analysis would call it

| Label | Fits? |
|---|---|
| Deterministic | Yes. It is a rule with no randomness |
| Periodic | No |
| Quasi-periodic (several sharp tones) | No. There is one sharp tone and no others |
| White noise | No |
| 1/f noise | Partly, at long periods only, in the level signal |
| Chaotic | Not established. It is sensitive to its starting value, but the usual tests assume a bounded system and this one grows forever |

Closest plain description: a square wave whose loudness is the step counter, interrupted by irregular jumps. The square wave carries no information beyond the count. Everything that is not predictable is in when the breaks happen and which kind they are.

---

## 5. The revisit rate

**The assumption to correct:** "if every add lands on visited ground, no new integers are ever covered." Subtracts land on new numbers every time, by the rule. So new integers keep arriving on at least every other step no matter what the adds do.

Exact bookkeeping, checked: distinct values after N steps = N + 1 − revisits.

| Steps | Distinct values | New numbers from subtracts | New numbers from adds |
|---|---|---|---|
| 1,000,000 | 736,749 | 499,988 (67.9%) | 236,760 |
| 10,000,000 | 7,028,891 | 4,999,986 (71.1%) | 2,028,904 |

### The rate wobbles; it is not climbing steadily

Share of adds that land on a visited number, by doubling range of n:

| Range starts at | 64 | 128 | 256 | 512 | 1,024 | 2,048 | 4,096 | 8,192 | 16,384 |
|---|---|---|---|---|---|---|---|---|---|
| Share | 27.3% | 40.6% | 47.7% | 29.3% | 34.6% | 35.5% | 57.6% | 55.5% | 50.6% |

| Range starts at | 32,768 | 65,536 | 131,072 | 262,144 | 524,288 | 1,048,576 | 2,097,152 | 4,194,304 |
|---|---|---|---|---|---|---|---|---|
| Share | 59.0% | 52.9% | 59.3% | 54.4% | 48.9% | 57.4% | 58.6% | 62.0% |

It has moved between 49% and 62% since about step 4,000. The running totals quoted earlier (41% rising to 59%) made it look like a steady climb.

### It already hits 100% for long stretches, and recovers

Longest unbroken streak of adds that all land on visited numbers: **108,640 adds in a row**, ending at step 7,853,445. That is about 217,000 steps at a 100% revisit rate.

### How much is covered

| Integers from 1 up to | After 1,000,000 steps | After 10,000,000 steps |
|---|---|---|
| N ÷ 10 | 97.01% | 93.35% |
| N ÷ 2 | 70.57% | 70.80% |
| N | 46.62% | 46.75% |
| 2N | 31.78% | 30.79% |
| 4N | 18.37% | 17.44% |

Lowest value the sequence touches in each doubling range, from 65,536 on: 19, 61, 879, 3,378, 5,329, 9,462, 32,102. After picking up 19, 61 and 879, it has not come below 3,000 since step 524,288.

### Answers

| Question | Answer |
|---|---|
| Is "revisit rate → 100%" the same as "the conjecture is false"? | No. Neither implies the other by anything shown here or known to me |
| Does the conjecture need the rate to stay under 100%? | No bound was found or derived. Subtracts alone supply a new number every other step |
| Can it reach 100% and recover? | Yes. It did, for 108,640 adds |
| What does a high rate mean? | The high branch is passing through numbers already taken. That is the opposite of leaving gaps there |

---

## 6. What the shape encodes

| Information | Where it is in the picture | Exact? |
|---|---|---|
| The step number | Length of the spike; size of each ring (2t + 3) | Yes |
| Which move was made | Which side of the centre the point is on | Yes, away from breaks |
| Every break, and its kind | A ring; above the plane for UP, below for DOWN | Yes |
| The current height of the sequence | Total size of the upper rings minus total size of the lower rings | Yes, to within 1 |
| Which integers have been visited | Nowhere | Cannot be read |

### The ring sum

a(N) + a(N−1) equals the sum of (2t + 3) over the UP rings, minus the same sum over the DOWN rings, to within 1. Exact at every checkpoint:

| Steps | Upper rings total | Lower rings total | Difference | a(N) + a(N−1) | Upper total ÷ N² |
|---|---|---|---|---|---|
| 600 | 12,429 | 11,181 | 1,248 | 1,248 | 0.0345 |
| 10,000 | 825,254 | 797,939 | 27,315 | 27,316 | 0.00825 |
| 100,000 | 41,153,666 | 40,854,651 | 299,015 | 299,016 | 0.00412 |
| 1,000,000 | 1,265,513,674 | 1,262,399,347 | 3,114,327 | 3,114,328 | 0.00127 |
| 10,000,000 | 38,855,785,053 | 38,824,907,634 | 30,877,419 | 30,877,420 | 0.00039 |

**A measurable property tied to the growth question:** for the sequence to grow like n², the upper rings would have to outweigh the lower rings by a fixed share of N², forever. The last column is the most the upper rings could contribute, and it falls by a factor of 2 to 3 for every tenfold increase in N. The two totals differ by 0.7% at 100,000 steps and by 0.08% at 10,000,000. This is evidence, not proof.

### What it cannot know

The picture is built from differences from a local average. Adding a constant to every term changes nothing in it: same residuals, same colours, same rings. The run started from 1 is a concrete case: it is the usual sequence plus 1, the picture is identical, and the set of visited integers is different. So the question "does every positive integer appear?" cannot be answered from this portrait. That question depends on exactly which numbers are hit, and the portrait discards that.

### The transmitter reading

As a metaphor it has a fair technical counterpart: a carrier (the period-2 alternation, whose loudness is the step count) and a message riding on it (the times and kinds of the breaks). The carrier is fully predictable. The message is where the open growth question sits. Nothing computed here supports reading more into the shape than that.

---

## 7. Neuroscience

| Question | Answer |
|---|---|
| Are delay embeddings used on brain signals? | Yes, it is a standard method (from memory, not looked up here) |
| Is there published work linking this sequence to neural dynamics? | None found in two searches. Not found does not mean none exists |
| Does the portrait resemble neural embeddings in a meaningful way? | Not shown. Any signal with a strong two-step alternation embeds as a line, and any signal with sudden jumps makes loops off it |
| Is a revisit like memory consolidation? | No support. An add lands on an old number by arithmetic, and nothing is strengthened by it. The rule's only memory is avoidance, and only on the subtract side |
| Closer relatives | Self-avoiding and self-interacting walks in probability, where the past also constrains the next step (from memory) |
| Worth pursuing? | Not as a claim. There is no result here that a neuroscientist could test |

---

## 8. The pyramid and two-cone views

Added after the corrected tool was rotated further and the shape was described as a pyramid of nested layers, and then as two cones either side of a flat disc. Scripts: `study_f.py` and `study_g.py`.

### 8a. Every break draws the same figure, scaled by the step number

Any point can be split into three parts: its **swing** along the spike direction (1, −1, 1), its **offset** along (1, 1, 1), which is how far the pair of branches sits from the local average, and its **lift** off the plane x = z. Divided by the step number, each kind of break traces one fixed outline in (offset, lift):

| Break | Outline, in units of the step number | Shape | Isolated events measured |
|---|---|---|---|
| Triple add | (−0.95, 0) → (−0.48, +1.37) → (+0.48, +1.37) → (+0.95, 0) | Trapezoid above the plane | 335 |
| Double subtract | (+0.48, 0) → (0, −1.39) → (−0.48, 0) | Triangle below the plane | 265 |
| Triple subtract | (+0.95, 0) → (+0.48, −1.37) → (−0.48, −1.37) → (−0.95, 0) | Trapezoid below, the exact mirror of a triple add through the centre | 234 |

The outlines agree across events to 0.0002. So each layer of the pyramid is the same outline drawn at the size of its step number. That is why the layers nest, why the earliest are at the centre and the latest at the edge, and why the closed-form outline left open in section 1 is now filled in.

### 8b. Is the shape specific to this sequence?

Test: two made-up sequences with the same step sizes (±n) and the same floor at zero, but **no memory of visited numbers**. Their moves alternate, with triple adds and double or triple subtracts forced at random moments.

| | Real sequence | Rule-free, seed 1 | Rule-free, seed 2 |
|---|---|---|---|
| Spike formula ±(30/61)(t + ½) | 0 exceptions in 906,548 | 0 in 928,848 | 0 in 927,656 |
| Triple-add outline | as above | identical to 3 decimals | identical to 3 decimals |
| Double-subtract outline | as above | identical | identical |
| a(N) ÷ N at one million | 2.06 | 138 | 173 |

**The shape is not specific to the "can't revisit" rule.** Three ingredients produce it:

1. Each step has size n, so the swing grows with the step number.
2. The moves mostly alternate, with occasional double moves.
3. A local average is subtracted, which centres every layer on the same point.

"Near-linear growth" is not one of the ingredients; the average removes the growth. A period-2 oscillation of constant size would give a tube, not a pyramid.

What the rule does decide: **when** the breaks happen, **which kind**, and one visible feature of the shape, next.

### 8c. Above and below are built differently, and stay that way

An add run is never exactly two long (proved in `Table Study Results.md`). A subtract run can be.

| Run length, in 10,000,000 steps | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| Add runs | 0 | 1,655 | 610 | 72 | 1 |
| Subtract runs | 2,287 | 1,146 | 249 | 20 | 0 |

So above the plane every layer is a trapezoid, wide with a flat top. Below it, 62% of layers are triangles, narrow and pointed. That is the "wide open bowl above, narrow cone below". It is not an early imbalance that evens out: it is the one mark the "can't revisit" rule leaves on the shape, and it is permanent.

### 8d. Do the add side and the subtract side reach equally far?

Residual ÷ step number, for points after an add and after a subtract:

| Range of n | Mean, add | Mean, subtract | Median, add | Median, subtract |
|---|---|---|---|---|
| 61 – 570 | +0.5055 | −0.4948 | +0.142 | −0.871 |
| 600 – 10,000 | +0.4933 | −0.4940 | +0.4918 | −0.4918 |
| 10,000 – 100,000 | +0.4925 | −0.4926 | +0.4918 | −0.4918 |
| 100,000 – 1,000,000 | +0.4921 | −0.4921 | +0.4918 | −0.4918 |

- The limit is **±30/61 = 0.4918**, not ±0.5. It is the clean-run formula.
- In the first 600 terms the two sides really are lopsided: the typical add point sits near the centre and the typical subtract point far out. That matches what was seen in the tool. It is gone by step 10,000.

**Equal reach does not decide the growth question.** A third made-up sequence, the "climber", has a triple add about every 300 steps and no double subtracts. It grows like n² (a(N) ÷ N² = 0.0033), the analogue of the conjecture being false:

| Range of n | Mean, add | Mean, subtract | Median, add | Median, subtract | Farthest 1%, add | Farthest 1%, subtract |
|---|---|---|---|---|---|---|
| 100,000 – 1,000,000 | +0.4885 | −0.4951 | +0.4918 | −0.4918 | +1.377 | −1.377 |

Its medians and its far reach are perfectly equal. Only the means differ, and their ratio (0.9867) equals the ratio of subtract count to add count (447,022 ÷ 452,978 = 0.9869), because the residuals add up to about zero. So:

- "The two halves reach equally far" is true of the real sequence and of a sequence that grows like n². It cannot be the conjecture.
- The mean-reach ratio does carry the count balance, but it is the same count statement as before, and even quadratic growth moves it by only 1.3%. No eye could see it.
- The growth question is still best read from the rings (section 6), not from the lengths of the two halves.

### 8e. What the tool itself adds to the lopsided look

| Effect | Size |
|---|---|
| The true centre (residual zero) is drawn at −0.286 on each axis, not at the middle | The scaling maps the smallest residual (−560, step 528) to −1 and the largest (+1,010, step 525) to +1 |
| Perspective in the free view | At its starting angle the nearest point is drawn 3.5 times larger than the farthest |
| Ends of the data | The first 30 and last 30 terms have their average cut short |

### 8f. Specific observations, checked

| Observation | Check | Result |
|---|---|---|
| Each layer is a moment in time, earliest at the centre | Layer size is proportional to the step number | Holds |
| Orange and cyan each make half the surface | UP layers are above the plane, DOWN layers below | Holds |
| The equator is a flat plane | The plane x = z, which holds every alternating point | Holds |
| The spike passes exactly through the centre | Clean points lie on two lines that miss the centre by a fixed 0.70 raw units, while the picture grows with n. Every layer is centred on the same point by its own local average, so breaks do not accumulate into drift | Holds, to a fixed small offset |
| The spike pierces the flat plane | The spike lies **in** the plane x = z. The layers' corners lie in a second flat plane, at right angles to the first, and the spike crosses that one at 70.5°, which is 19.5° off perpendicular | The disc being pierced is the second plane |
| The newest point sits at the apex | By distance from the centre the last point ranks 190th of 598 | Depends on the viewing angle, not on the structure |
| The mirror points into a(0) = 0 | The centre is where the sequence equals its own local average. The point for step 0 is 37 raw units from it, out of 1,510, only because early terms are small | The centre is not zero |
| The two halves are interlocking spirals | The angle of each break around the spike is fixed: 120° for every UP, −90° for every DOWN, early and late | Nothing winds. Not a spiral |

### 8g. Names and symmetry

| Name | Meaning | Fits? |
|---|---|---|
| Double helix | Two spirals on one axis | No. Nothing winds around the axis |
| Double cone (two nappes) | Two cones meeting at their tips | Fits the swing: both ends of the spike grow outward from the centre |
| Bicone, bipyramid | Two cones or pyramids joined at their bases | Fits the outline loosely: wide in the middle, pointed at the spike's ends |
| Plain description | Nested copies of one outline in a flat plane, with a line through their common centre | This is what the numbers support |

Symmetry: each break's figure is unchanged by one half-turn about the line at right angles to the plane x = z. A triple subtract is the mirror of a triple add through the centre. A double subtract has no partner above. So the whole object has, at most, that single half-turn symmetry. It does not approach a bipyramid symmetry group, which would need a repeating turn about the spike and a mirror across the middle.

The pyramidion and "as above, so below" readings are not things these computations can test. The one exact mirror in the data is the triple subtract and the triple add.

---

## Limits

- The formula in section 2 and the size rule in section 1 are proved. The octant statement in section 3 follows from the formula. Everything else is a count.
- Spectra were taken on one range of steps (262,144 to 524,288). Other ranges were not compared.
- Break-timing figures are descriptive. No model of the gaps was fitted.
- "Sensitive to the starting value" was tested with starts 1, 2 and 3 only.
- The literature check was two web searches.

## Reproduce

```
python study_scripts/study_d.py 1e7
python study_scripts/study_e.py
python study_scripts/study_f.py
python study_scripts/study_g.py
```

The first takes several minutes and about 1 GB of memory. The made-up sequences in the last two use fixed random seeds, so they give the same numbers each run.
