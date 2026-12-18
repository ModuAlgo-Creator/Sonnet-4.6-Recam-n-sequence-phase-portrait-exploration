# Recamán Kite — Phase Portrait Exploration

An exploration of the Recamán sequence (OEIS A005132) through 3D phase portrait visualization. We built tools to look at the sequence from new angles and found something unexpected: seen face-on, the cloud of points it makes in phase space is a flat kite. Drawn as a path in three dimensions, the same data is a spike with nested rings, whose outline reads as a bicone.

---

## Origin

The first question was not about the shape. It was about the 0. The sequence starts at zero, and zero acts as a wall — the sequence can't subtract past it. The question was: what happens if you remove that? I predicted the sequence would drift toward infinity without the floor. It didn't. It made something else entirely — a rounded disc, then concentric rings, depending on how the floor was handled. The familiar kite only appears when the starting value is 0.

Looking at the standard portrait at a few thousand terms, the shape looked like two pyramids pulsing. An hourglass. Something like how genetic strands are written. It was jumping around at low N, trying to find itself, then settling and getting compact around 3,000 terms. At the face-on view, the middle was shaped like an eye, like a diamond, "a symbol for consciousness" — the sequence testing itself, reshaping, looking for the perfect line.

The name came from physics. A kite fights against two forces at once — the wind pushing up, the earth pulling down. It takes the negative force and pushes against it and creates flight. When it breaks its zero, it nosedives, and there's nothing to stop it until it touches the exact zero, the true zero. That's what the floor is: not a wall but the surface it's always trying to stay above. The two-pyramid shape, the alternating rhythm, the memory of which numbers have already been visited — all of it is kite physics.

After naming it, we started measuring it.

---

## The Sequence

```
a(0) = 0
a(n) = a(n-1) − n,  if that result is positive and not already in the sequence
a(n) = a(n-1) + n,  otherwise
```

Two kinds of moves:
- **Subtract** (orange in the visualizations): the sequence goes backward — only available when the result is fresh and positive
- **Add** (cyan): forced forward when subtract is blocked — taken unconditionally

---

## The Tools

Eight self-contained HTML visualizations, no server or dependencies needed — open in any browser.

### `recaman_intro.html`
The starting point. An animated arc drawing of the first 90 terms on a number line, with captions giving the rule and the open question. Arcs above the line are steps forward; arcs below are steps back.

### `recaman_portrait.html`
The main phase portrait. Strips the dominant linear growth trend (61-term centered moving average), then plots the residual as a 3D delay embedding: `(residual[t], residual[t+lag], residual[t+2*lag])`. Buttons switch between Recamán, Ocean Wave, Lorenz, Lightning, and All. Controls for lag, trail length, animation, PCA face-finding (snaps to the direction of maximum variance), and Track Shape (sweeps lag while PCA continuously re-orients the view).

### `recaman_face.html`
Four fixed panels: Face (PCA-locked to the optimal viewing angle), Top, Side, and Free (draggable rotation). Orange for subtract moves, cyan for add moves. Good for studying the shape without chasing the rotation manually.

### `recaman_step.html`
Step-through tool. Arrow keys advance one point at a time through the phase portrait. All four panels update simultaneously. The newest point is highlighted with a bright dot. Includes a **Sweet Spot finder** that sweeps lags 1–28, scores each by how balanced the three PCA eigenvalues are, and draws a bar chart — click any bar to jump to that lag.

### `recaman_negative.html`
Negative-start explorer. Two panels: the sequence values over time, and the lag-1 portrait in two dimensions. Controls: start value, number of terms, lag, averaging half-window, and an "allow negatives" switch.

Started from −100 with the floor in place, the first 14 moves are all adds. The sequence crosses zero at step 14, landing on 5, and from there it alternates like the standard sequence: 98.6% of moves alternate over 20,000 terms, against 98.2% for a start at 0. With "allow negatives" switched on, every move is a subtract, the sequence never comes back, and there is no alternation and no kite. The kite comes from alternation, not from starting at zero.

### `recaman_strobe.html`
Three animated lag-1 portraits side by side: start 0, start −100 with the floor, and start −100 without it. Controls: speed, swing, strobe rate, trail, rotation, zoom pulse, and up to 20,000 terms. The first two panels are alternating sequences and the third is not (see above). A caution when reading it: rotation with a trail draws circles for any set of points, so ring and disc patterns in this tool come from the animation.

### `recaman_life.html`
Coverage on a spiral grid. The integers 0, 1, 2, … are laid out in a spiral from the centre, and each step colours the cell it lands on: orange for a subtract, cyan for an add onto a new number, yellow for an add onto a number already visited. Speed buttons from 1× to 2000×, up to 2,000,000 steps. On a grid of 200,000 cells, 93.2% are filled after 2,000,000 steps.

### `recaman_scrubber.html`
Coverage scrubber built on precomputed data for 300,000,000 steps. A log-scale slider moves from step 0 to step 300,000,000. Each cell shows the colour of the move that first visited it (orange for subtract, cyan for add), or stays dark if it has not been visited. There is no revisit colour here, since a first visit is never a revisit.

---

## What We Found

### The Kite

At lag 1, the phase portrait is a kite. Orange (subtract) and cyan (add) moves land on opposite sides of the center. The two halves are equal in reach — each sits about n/2 from the average, automatically, whenever the moves alternate.

**The same kite does not appear at other lags.** The variance shares differ substantially: 0.70/0.25/0.05 at lag 1, 0.88/0.09/0.03 at lag 2, 0.59/0.28/0.14 at lag 3, 0.37/0.33/0.31 at lag 7. These are genuinely different shapes.

About 90% of the lag-1 cloud lies near one plane (x = z) — the shape is essentially planar, not a full 3D object.

**Note on the line drawing**: the tools now draw lines in time order — each line connects one sequence step to the next. Earlier versions sorted by depth and connected depth-neighbors, which produced triangles, kite arms, and X shapes that were drawing artifacts. The dots were always correct; the shapes made of lines were not.

### The Shape in Three Dimensions

In this README, "kite" means the flat face-on view of the point cloud. Drawn as a path in time order, the lag-1 portrait has two parts:

- **A spike.** While the moves alternate, the residual is exactly ±(30/61)(t + ½), plus after an add and minus after a subtract. The path jumps from one end of a line to the other on every step. This is the kite's plane seen edge-on, and its length is the step number.
- **Nested rings.** Each break lifts the path off the plane x = z by exactly 2t + 3, where t is the step. Later breaks draw larger rings, so the rings nest with the earliest at the centre.

From a tilted angle the outline is wide at the plane x = z and pointed along the spike, which is why it reads as a **bicone**. What the numbers support is the plainer description: nested copies of one outline, with a line through their common centre.

The two sides of the plane are built differently, and this does not even out with more terms:

- **Above the plane (cyan, adds):** every layer is a trapezoid. An add run is never exactly two long, so a climb always puts two points off the plane and the top is flat.
- **Below the plane (orange, subtracts):** 62% of layers are triangles. Two subtracts in a row are allowed, and they put a single point off the plane.

### The Two-Move Structure

After a subtract move, the sequence sits below its moving-average trend (the "low branch"). After an add move, it sits above (the "high branch"). These two positions map to opposite regions of the phase portrait — orange and cyan landing in opposite octants. The kite emerges from this split.

### The Sweet Spot

The PCA balance scorer finds lags where the residual's autocorrelation is near zero at both L and 2L. The top four are **lags 7, 9, 16, and 18**, all within 0.004 of each other — a cluster, not a unique winner. A high score means the cloud is closest to a round ball (least visible structure). The dominant oscillation has a period of roughly 54–60 steps for the first 600 terms, where it matches the spacing of the climbs. It is not a lasting property of the sequence: in later stretches the same hump sits wherever the averaging window puts it (near 25 steps for a 31-term window, near 124 for a 121-term window).

### The Add-Path Loophole

The Recamán rule only guards the **subtract** path against revisits. The add path is taken unconditionally — no check whether that destination has been visited before.

Result: add-path revisits rise with N — 41% at 600 terms, 45% at 10,000, 52% at 100,000, 59% at 10,000,000. First instance at step 24: the sequence is at 18, can't subtract (18−24 is negative), adds to get 42 — but 42 was already visited at step 20. (This revisit behavior was noted in an OEIS comment in 2014.) Those figures are running totals. Measured range by range, the share has moved between 49% and 62% since step 4,000 without a steady climb.

This is not a bug. It is the rule's actual behavior. The exclusion is one-sided.

### The Open Problem

Does every positive integer eventually appear in the sequence?

After computing roughly 10^612 terms (a number with 612 digits — updated February 2026 on OEIS), the smallest missing integer is still 852,655. The sequence has been run to incomprehensible length and still hasn't proven itself complete.

The add-path revisits and the open problem are related but distinct: each revisit is a step that covers no new integer. But whether every integer eventually appears is a separate question from whether integers appear only once.

---

## How the Kite Breaks

The kite — the alternating S, A, S, A pattern — breaks in exactly two ways:

| Break type | Move pattern | Cause | Effect |
|---|---|---|---|
| UP break | 3 or more adds in a row | Trying to subtract from the low branch would land on an already-visited number | Level rises by about +2n |
| DOWN break | 2 or more subtracts in a row | There is room to subtract twice: target is above zero and not visited | Level falls by about −n |

**A run of exactly two adds never happens.** This is provable: if S, A, A occurs starting from q at steps n−1, n, n+1, the next subtract would land on q — which was already visited — forcing a third add. So add runs are always length 1 or 3+.

Zero does not break the kite. Near zero a second subtract is impossible, so alternation is forced. Zero is what keeps the kite intact. The visited-number wall is what breaks it.

In the first 600 terms, 93% of steps are within 30 steps of a break — the tools show mostly the aftermath of breaks. The kite gets cleaner the longer it runs: at 100,000–1,000,000 terms, 97% of points are in the two alternating octants.

**An independent rediscovery.** This two-break structure was found by watching the phase portrait — the goal was to understand the shape, not to map out breaks. After several hours of building tools and studying the portrait, the structure was confirmed numerically, and only then did we look for whether anyone had described it before. Ben Chaffin had. His project page (February 7, 2026) describes the same two endings for the alternating runs — he calls them "ping-pong sections" — and uses them to skip whole sections at once so his computation can reach 10^612 terms. His question was the smallest: which integers are still missing after as many steps as possible? Ours was the largest: what shape does this sequence make in phase space? The two lines of work crossed at the same structural fact from opposite directions.

---

## Coverage at Scale

The sequence was run to 300,000,000 steps, and the step of first visit was recorded for every integer from 0 to 500,000.

| Steps | Integers 0–200,000 visited | Share |
|---|---|---|
| 2,000,000 | 186,349 | 93.2% |
| 10,000,000 | 195,844 | 97.9% |
| 50,000,000 | 198,549 | 99.3% |
| 300,000,000 | 199,051 | 99.5% |

- 950 of those integers are still unvisited at 300,000,000 steps. The smallest are 1355, 1643, 1814, 2405, 2406, 2426, 2520 and 2991.
- All 950 are below 852,655, so by the OEIS record every one of them is visited within 10^15 terms. Two have recorded dates: 1355 at step 325,374,625,245 and 2406 at step 394,178,473,633,984.
- The hardest integer that does fill in during the run is 4,202, first reached at step 58,055,311, which is 13,816 times its own size.
- Across 0–500,000, 450,830 first visits were subtracts and 44,368 were adds.

### The Freeze Line

An add at step n lands on a(n−1) + n, which is at least n. So once the step counter has passed an integer k, no add can ever land on k again. A subtract only ever lands on an unvisited number. Together these give a rule for the coverage grid:

- **After step k, cell k can change in only one way: from unvisited to orange.**
- Every late arrival is a subtract. In the run, 398,945 first visits came after step k and all were subtracts; none of the 44,368 first visits by an add did.
- Yellow (an add landing on a visited number) is settled for each cell by step k. Behind that line, 26% of the cells first reached by an add were later landed on again, between about a fifth and a half depending on the range, with no drift toward 100%. The rest can never be.
- Yellow never fills an unvisited cell. Only a subtract can.

On a grid of 200,000 cells this can be watched directly: once the step counter passes 200,000, every new dot is orange and no coloured cell changes again.

---

## A Family of Sequences

The spike-and-rings shape is not special to Recamán's rule. Two properties of a sequence are enough: its step sizes grow slowly and without limit, and its moves alternate except on a sparse set of steps. Neither a floor at zero nor a memory of visited numbers is needed. Sixteen candidates were tested at lag 1 (other lags were not tested for the other sequences). Seven named ones are clean members: A005132 (Recamán), A008344, A046901, A022831, A076042, A053461, and Recamán's rule started from 2. The signed integers 0, 1, −1, 2, −2, … (A001057) are the simplest member: a spike with no rings. A walk with random signs is not a member, because its moves do not alternate. The family has no formal name in the literature; the nearest is "sequences of Recamán type", the title of a paper listed on OEIS as in preparation since 2006.

What is specific to Recamán's sequence inside the family: when its breaks happen and of which kind (both climbs and drops, irregularly timed), the rule that a climb is never exactly two adds, and its open questions.

---

## The Physics Reading

The sequence has the dynamics of a kite:

- **Subtract** = restoring force (gravity) — always trying to pull back toward what was
- **Add** = escape force (wind) — forced outward when the backward path is blocked
- **a(0) = 0** = the ground, the anchor, the true zero

The kite shape in phase space is the visual record of those two forces fighting over time. The long arm is where the sequence goes when it has to jump far forward. The dense base is where it churns, trying to subtract, bouncing in a small range.

**The difference from physical exclusion**: In quantum mechanics, exclusion pressure can be overcome by sufficient gravity (hence neutron stars collapsing into black holes). In Recamán, the subtract-side exclusion is mathematical and absolute — no threshold, no failure mode on that side. Only the add side has the loophole.

**Growth as consequence**: When you cannot subtract to a visited number, you must add into unvisited space. Growth is the mathematical consequence of one-sided exclusion. The sequence expands because it has no other option.

---

## What's Confirmed vs. What's Observed

**Confirmed by independent computation:**
- The add-path loophole fires starting at step 24, rising from 41% of adds at 600 terms to 59% at 10,000,000
- The period near 54–60 is real for the first 600 terms and is not caused by the moving-average window size
- The lag-1 shape lives mostly in a flat plane (90% of points in four octants sharing x = z)
- The smallest missing integer after 1,000,000 terms is 1,355
- An UP break is never exactly 2 adds — always 3 or more (proved)
- Zero never causes a kite break; the visited-number wall does

**Observed but not formally proven:**
- The kite shape (the dot positions are correct; the line shapes seen in earlier versions were drawing artifacts)
- The long-term behavior of the break count ratio
- The force field / kite physics analogy

**Ruled out in this exploration:**
- The shape being a full 3D star tetrahedron (it is planar at lag 1)
- The same kite appearing at other lags (variance shares differ significantly)
- Lag 7 being uniquely special (lags 7, 9, 16, 18 score within 0.004 of each other)
- The outer chaos "protecting" the inner structure (the first 600 terms are mostly break aftermath — the kite clears with more terms)
- The triangle/pyramid shapes seen in the lines (drawing artifact, now fixed)

---

## References

- [OEIS A005132](https://oeis.org/A005132) — the sequence, computed record, open problem status
- [Three Cousins of Recamán's Sequence](https://arxiv.org/abs/2004.14000) — Alekseyev, Myers, Schroeppel, Shannon, Sloane, Zimmermann (arXiv:2004.14000) — a paper on three loosely related sequences, which its own abstract calls "three distant cousins"; its introduction gives the history of Recamán's sequence, but it proves nothing about the sequence itself
- [Recamán's sequence at high altitude](https://arxiv.org/abs/2612.03291) — Clément Chardine (arXiv:2612.03291, Dec 2, 2026) — the paper most directly connected to this work: it studies the growth of Recamán's sequence itself, and its Theorem 2.2 proves that growth is slower than n² if and only if the share of subtracts tends to 1/2
- [A Handbook of Integer Sequences Fifty Years Later](https://arxiv.org/pdf/2301.03149) — context on the sequence's history and open problems
- [The Recamán Sequence](https://benchaffin.com/recaman/recaman.html) — Ben Chaffin (Feb 7, 2026) — how the sequence was computed to 10^612 terms; describes the alternating "ping-pong" sections and the two ways they end; offers data files of landings and holes

No prior work applying delay embedding or phase portraits to Recamán was found: not in three searches, not in the papers above, and not on Chaffin's page. The picture is new. The two-break structure it reveals was independently reached here through the portrait, and was also reached by Chaffin through computation, from the opposite direction: see "How the Kite Breaks".

---

## Technical Notes

**The phase portrait method** (delay embedding) has a name: Singular Spectrum Analysis (SSA), introduced by Broomhead and King (1986). The balance scorer in `recaman_step.html` is a form of it.

**Takens' theorem** (which formally justifies delay embedding for deterministic systems) does not strictly apply here: the Recamán sequence is not stationary and its state space grows without bound. The delay portrait is still a valid way to visualize the sequence's autocorrelation structure — just not a topological reconstruction in the Takens sense.

**The moving average**: 61-term centered window (30 steps each side). This removes the roughly linear drift in the sequence's growth (a(N)/N ≈ 2 in the first million terms; quadratic is only the proven upper bound), leaving the residual oscillation. The 54–60 step period lives in that residual.

---

## Open Questions

1. Does the add path's loophole ever cause the sequence to trap itself — reaching a state from which some integer can never be visited?
2. ~~Is the kite shape derivable from the rule, or only observable from the portrait?~~ **Answered: derivable.** While the moves alternate, the residual is exactly ±(30/61)(t + ½), and each break lifts the path off the plane by exactly 2t + 3. See "The Shape in Three Dimensions".
3. ~~What are the exact proportions of the two move clusters?~~ **Answered: the ratio is exactly 1.** The two halves of the kite are mirror images. At large N, the orange and cyan pyramids match in reach and point count to 0.999–1.000. At N=600 they look unequal — that is a small-sample effect that disappears by 100,000 terms. The reason: in a zigzag run the high and low branches sit about n apart, so each lands n/2 from their average. The same step size separates them symmetrically.
4. ~~As N grows, does the dominant period stabilize or keep drifting?~~ **Answered: it does not persist.** It is real in the first 600 terms. Later, the hump follows the length of the averaging window.
5. Does every positive integer appear? (The hard one — open since 1991.)

---

## The Conjecture Hidden in the Kite

This section connects the balance of the two colours to an open question about how fast the sequence grows.

A paper published two weeks before this exploration: **"Recamán's sequence at high altitude"** by Clément Chardine (arXiv:2612.03291, December 2, 2026) proves that:

> **Sub-quadratic growth — a(n) = o(n²) — is equivalent to the share of subtractions tending to one half.**

In one million terms: 499,988 subtractions, 500,012 additions. Frequency: 0.49999. Almost exactly 1/2 — but not proven to converge there.

**What this means for the kite — carefully stated:**

There are two different symmetries in the kite:

| Symmetry | What it is | Tied to the conjecture? |
|---|---|---|
| Equal reach: both halves extend n/2 from the center | Automatic whenever moves alternate | No — this is mechanical, not a conjecture |
| Balanced counts: the share of orange points tends to one half | Subtract share tends to 1/2 | Yes — this is the open statement |

The count balance is decided entirely by the breaks (runs of 3+ adds or 2+ subtracts). In 10 million terms: 5,433 double-add breaks against 5,406 double-subtract breaks — close, but not proved to stay balanced.

The connection between subtract frequency and growth rate is arithmetic (a rearrangement of the defining sum), not a deep geometric fact. The visualization makes it visible, which is useful, but the link itself is in the algebra of the rule.

### What the Shape Cannot Tell Us

Adding 1 to every term gives exactly the same portrait with a different set of integers visited. Starting the rule from 1 does precisely this: every move is identical for 1,000,000 steps and every value is one higher. The portrait is built from differences from a local average, so it records the pattern of moves and the times of the breaks, not which integers are covered. Whether 852,655 is ever reached cannot be read from it, at any angle or zoom.

The growth question can be read from it. The total size of the rings above the plane, minus the total below, equals a(N) + a(N−1) to within 1. This held exactly at every checkpoint up to 10,000,000 steps.

---

## How This Was Made

The visualizations were built iteratively — start with the phase portrait, add PCA to find the face, add step-through to watch point by point, add the Sweet Spot scorer to find the optimal lag. The kite shape was noticed by eye first, then confirmed mathematically. The add-path loophole was found by running the sequence to N=100,000 and checking every add move against the visited set.

The exploration used a moving-average trend removal (30-step window) rather than raw sequence values, which was necessary to see the oscillatory structure — the raw sequence grows too fast for the phase portrait to show anything but drift.
