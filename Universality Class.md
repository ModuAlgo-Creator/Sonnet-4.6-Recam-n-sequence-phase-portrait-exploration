# Universality Class — what else draws this shape

18 December 2026. Follows `Signal Analysis.md`. The question: Recamán's sequence draws a spike with nested rings. What else does, and does the family have a name?

Method: sixteen candidate sequences were run for 200,000 terms each and put through the same test. Named sequences were checked against their OEIS pages, by definition and by first terms. Script: `study_scripts/study_h.py`.

---

## Short answer

1. **One of the three proposed ingredients is wrong.** A floor at zero is not needed. In Recamán's sequence the floor never causes a break.
2. **The real conditions are two, plus the way of looking:** step sizes that grow slowly and without limit, and moves that alternate except on a sparse set of steps. The local average must be subtracted to see it.
3. **The shape follows a local law that holds for every candidate tested:** reach = ±(30/61) × the local step size, and each ring's size = the sum of two consecutive step sizes.
4. **Seven named OEIS sequences are clean members.** Two more are noisy members. Several that look related are not members.
5. **The family has no formal name.** The nearest is "sequences of Recamán type", the title of a paper listed on OEIS as in preparation since 2006.
6. **It is not a universality class in the physics sense.** The members share geometry, which is nearly forced, but not the same scaling of their breaks.
7. **No physical system was found that draws the pyramid.** Period-2 rhythms draw the spike and rings, but their swing does not grow, so nothing nests.

---

## 1. The ingredients, corrected

| Proposed ingredient | Verdict | Evidence |
|---|---|---|
| Steps of size n | Too narrow | Step sizes n², the n-th prime, and a geometrically growing swing all nest. A constant step gives the spike and rings with no nesting |
| Moves mostly alternate between + and − | Required | Random signs fail. Rules that make moves come in pairs fail |
| A floor at zero that forces breaks | Not required | In Recamán's sequence 5,431 of 5,433 double adds come from a visited number, none from the floor after step 3. The sequence 0, 1, −1, 2, −2, … has no floor and draws a perfect spike. In the no-memory sequences the floor does cause every break. So what causes the breaks is free; only how rare they are matters |
| (missing) The local average is subtracted | Required, but it belongs to the viewing method, not the sequence | Without it the layers do not share a centre |

---

## 2. The local law

Write each step as a(n) = a(n−1) ± d(n), where d(n) is the step size.

| Statement | Status |
|---|---|
| If the moves alternate across the 61-term window and the step sizes rise by a fixed amount each step, the residual is exactly ±(30/61) × the average of d(t) and d(t+1), plus after an add and minus after a subtract | Proved (same argument as in `Signal Analysis.md`) |
| The same holds for other slowly changing step sizes | Measured: 0.4918 to within 0.0001 for n², primes, and geometric growth |
| On a double move the point lifts off the plane by d(t+1) + d(t+2). Otherwise it lifts by d(t+2) − d(t+1) | Exact, by definition |

What each part of the picture needs:

| Part of the picture | Needs |
|---|---|
| The spike | Alternation |
| Layers that nest | Step sizes that keep growing |
| A flat plane | Step sizes that change slowly, so d(t+2) − d(t+1) is small beside d(t) |
| A clean kite rather than a tangle | Double moves rarer than about one per averaging window, and thinning |

**The tighter statement of membership:**

- A. The step sizes grow without limit and consecutive ones are nearly equal.
- B. The share of double moves tends to zero.
- C. The view is lag 1 with the local average removed.

A and B are properties of the sequence. Nothing about memory, a floor, or the integers is needed.

---

## 3. The tested list

200,000 terms each. "Zigzag" is the share of points in the two spike octants for n above 20,000. "Reach" is the clean-run residual divided by the local step size.

### Clean members

| Sequence | OEIS | Moves that alternate | Double moves per 1,000 steps, early → late | Zigzag | Reach |
|---|---|---|---|---|---|
| Recamán (the reference) | A005132 | 99.27% | 14.3 → 6.1 | 93.5% | 0.4918 |
| Recamán's rule started from 2 | not looked up | 99.25% | 19.0 → 5.6 | 93.8% | 0.4918 |
| No memory: subtract n if a(n−1) ≥ n, else add | A008344 | 99.99% | 0.11 → 0.01 | 100% | 0.4918 |
| No memory: subtract n if a(n−1) > n, else add | A046901 | 99.99% | 0.11 → 0.01 | 100% | 0.4918 |
| No memory, step = n-th prime | A022831 | 99.99% | 0.11 → 0.01 | 100% | 0.4918 |
| No memory, step n² | A076042 | 99.99% | 0.22 → 0.02 | 100% | 0.4918 |
| Recamán's rule with step n² | A053461 | 99.99% | 0.39 → 0.02 | 100% | 0.4918 |

### Noisy members

| Sequence | OEIS | Moves that alternate | Double moves per 1,000 steps | Zigzag | Note |
|---|---|---|---|---|---|
| a(n) = \|a(n−1) − n\| if new, else a(n−1) + n | A335299 | 94.04% | 122 → 52 | 70.2% | Breaks are thinning |
| Recamán's rule with step = n-th prime | A064365 | 92.33% | 60 → 78 | 78.8% | Breaks are **not** thinning |

### Edge cases

| Sequence | OEIS | Result |
|---|---|---|
| 0, 1, −1, 2, −2, 3, … | A001057 | Perfect spike, no rings at all. The family's simplest member |
| Constant step, alternating with random double moves | made up | Spike and rings, but every ring the same size. A tube, not a pyramid |
| Swing growing 0.005% per step, random skipped flips | made up | Nested, with layers spaced geometrically |

### Not members

| Sequence | OEIS | Moves that alternate | Why not |
|---|---|---|---|
| Recamán "Variation (2)": if subtracting fails, add n + i for the smallest i that gives a new number | A064387 | 85.86% | 136 double moves per 1,000 steps and only 36.5% in the zigzag octants. Breaks dominate at every scale |
| Add n if a(n−1) is even, otherwise subtract | A309214 | 50% | Moves come in pairs: two adds, two subtracts. The rhythm has period 4 |
| Add n if a(n−1) is odd, otherwise subtract | A309215 | 50% | Same |
| Random signs, step n | made up | 49.95% | No alternation |

### Not tested

A171884 (the injective variant: no number may repeat), A064388 and A064389 (further variations), and the rest of the OEIS index in section 5.

### What each rule stamps on the shape

| Rule | Add runs | Subtract runs | Mark on the figure |
|---|---|---|---|
| Recamán, step n | 3, 4, 5 — never 2 | 2 to 5 | Trapezoids above, mostly triangles below |
| No memory (A008344, A046901, A022831, A076042) | 1 and 2 only | 1 only | Triangles above, nothing below. Every break is the sequence touching the floor |
| Recamán's rule, step n² | 2 (20 times), 5 (once) | 2 (once) | Triangles above, almost nothing below |
| Recamán's rule, primes | 2, 3, 4 | 2 to 5 | Both kinds, both sides |

The "never exactly two adds" rule needs step sizes that rise by a fixed amount. It holds for step n and fails for squares and primes.

In the no-memory sequence A008344, each break comes about three times later than the one before (11 breaks in 200,000 steps). After touching zero at step n, the low branch starts near n and falls by 1 every two steps, so it reaches zero again near step 3n.

---

## 4. What makes Recamán's sequence the unusual member

| Feature | Recamán | The no-memory members |
|---|---|---|
| Kinds of break | Both: climbs and drops | Climbs only |
| What causes a climb | Landing on a visited number | Touching zero |
| How breaks thin out | Irregularly, roughly like the square root of N | Regularly, each gap three times the last |
| Balance of climbs against drops | Close but unproven | Nothing to balance |
| Predictable? | Break times are not | Completely |

The shape is shared across the family. What is special to Recamán's sequence is the timing and balance of its breaks, which is where its open questions sit.

---

## 5. Names and literature

| Source | What it offers | Checked how |
|---|---|---|
| OEIS index entry "Recaman's sequence: sequences related to" | The working catalogue. Groups include "Simplified version" (A008344, A046901), "Transforms based on" (A064365, A022831, A053461), and four groups of "Variations" | Index page fetched |
| Benjamin Chaffin, N. J. A. Sloane and Allan Wilks, "On sequences of Recaman type", paper in preparation, 2006 | The nearest thing to a family name. Listed in the references of A005132. Not published as far as that page shows | Reference line fetched |
| A005132 comments | Record \|a(n) − a(n−1)\| = n as a property. No class is named | Page fetched |
| arXiv:2612.03291 | Its abstract says it reduces the growth question to a game on ±1 walks. That is a study of the sign-choosing engine rather than one sequence | Abstract only |
| arXiv:2510.24568, on random walks with steps ±a(n) | Random signs with growing step sizes. Same skeleton, but random signs do not alternate, so these are not members | Search summary only, paper not read |

**Is there a formal name for the class?** None was found.

**Is "universality class" the right term?** Not on the evidence here. In physics it means different systems sharing the same scaling numbers. These sequences share their local geometry, and section 2 shows that geometry is nearly forced by conditions A and B. Their scaling differs: Recamán's breaks thin irregularly, the no-memory breaks thin by a factor of three each time, and the prime-step breaks do not thin at all.

If a working label is wanted: **alternating walks with growing steps**. That is this study's label, not a term from the literature.

---

## 6. Physical systems

| System | What matches | What does not | Status |
|---|---|---|---|
| Any rhythm that has doubled its period (a "flip" or period-doubling) | A value that alternates every tick: the spike | The swing is bounded, so rings do not nest | Textbook, from memory |
| Cardiac alternans (beat-to-beat alternation of the heartbeat) | Described in the literature as a slowly changing size multiplied by a sign that flips every beat | Bounded. Sudden reversals of the alternation in time were not confirmed by the search | One search |
| A flip instability (each tick reverses and enlarges the swing) | Alternation with growing swing; the made-up geometric case above nests | Growth is geometric and short-lived, not steady | Analogy |
| Phase slips in a locked oscillator | A double move is a skipped flip | No growing swing | Analogy |
| Random walks with growing steps | The ±d(n) skeleton | Signs are random | Not members |
| Quantum systems, other biological rhythms | Nothing identified | — | Not found |

**No physical system was found whose swing grows by a fixed amount every tick.** That growing step is what makes the layers nest, and it is an arithmetic feature. So the pyramid looks like a number-sequence phenomenon, while the spike with rings is shared by any period-2 rhythm with occasional slips.

---

## Limits

- Membership was judged by measurement on 200,000 terms. Only the local law in section 2 is proved.
- "Noisy member" and "not a member" are judgments on those measurements, not definitions from the literature.
- The OEIS index lists dozens of related sequences. Sixteen candidates were tested.
- Two of the literature sources were read only as an abstract or a search summary.
- The physical-systems section rests on general knowledge and two searches.

## Reproduce

```
python study_scripts/study_h.py
```

Add case numbers to run only some, for example `python study_scripts/study_h.py 1 2 6`.
