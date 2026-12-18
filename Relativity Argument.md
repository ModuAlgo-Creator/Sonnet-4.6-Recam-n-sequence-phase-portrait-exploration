# Relativity Argument — has the sequence outrun its small numbers?

18 December 2026. The argument under test: the steps have grown so large that the sequence can no longer land on a small number, so every number k has a deadline near step k, and anything missed by then is missed for good.

**Note added later the same day.** The sweeps in section 5 were found by watching the phase portrait, without looking for them. After several hours of exploration, we searched for prior work. Ben Chaffin's page (February 7, 2026; see README references) describes the same mechanism — a stretch ending when the lower range "passes over a hole farther down" — and publishes a file of every "landing", his name for the dives to low values. His goal was computation (reaching 10^612 terms); the sweeps were found here through the portrait.

Tested on 33,554,432 steps, and against the record data on OEIS. Scripts: `study_scripts/study_j.py` and `study_k.py`.

---

## Short answer

1. **The argument as stated is false.** Most small numbers were first visited after their "deadline", some of them enormously later.
2. **One of its starting facts is wrong.** 852,655 is not a count of missing numbers. It is the smallest missing number. Every number below it has been visited.
3. **Two steps in the reasoning fail.** "a(n) is about 2n" is an average, not a floor. And reaching a small number takes one subtract, or two in a row, not a chain of n subtracts.
4. **What is provable is small:** after step k, the number k can only be reached by a subtract from exactly n + k.
5. **The sequence does not lose resolution.** At step ten million it aimed, one after another, at every third number from 14,311 down to 1.
6. **A real mechanism sits under the intuition.** Each pass aimed at small numbers stops at the first unvisited number it meets, so a missing number shields the smaller ones behind it. Passes that start low enough to get past the shields are rare and getting rarer.
7. **Whether a given missing number is ever reached is not provable from any of this.** It is the open conjecture.

---

## 1. The facts the argument starts from

| Statement in the argument | What the record says | Source |
|---|---|---|
| 852,655 integers are left unvisited | 852,655 is the **smallest** missing number. After 10^15 terms "all the numbers below 852655 had appeared" | OEIS A005132, extensions (2001) |
| The gaps are small numbers left behind in the first few thousand terms | The 13 smallest missing numbers are 852655, 930058, 930557, 964420, 966052, 966727, 969194, 971330, 971626, 971866, 972275, 972827, 976367 | OEIS A005132, comment (2018) |
| A gap at 847 can no longer be hit | 847 was visited. So was every number under 852,655 | Same |
| The count still stands at 10^612 terms | Confirmed: "Even after 10^612 terms, the smallest missing number is still 852655" | OEIS A005132, extensions (Feb 2026) |

---

## 2. The deadline test

For each number k, the step at which it was first visited, compared with k itself:

| Numbers | Visited by step k | Between k and 10k | 10k to 100k | 100k to 1,000k | Later than 1,000k | Still unvisited at 33.5 million steps |
|---|---|---|---|---|---|---|
| 1 to 1,000 | 323 | 580 | 88 | 5 | 4 | 0 |
| 1 to 5,000 | 1,156 | 3,611 | 210 | 10 | 4 | 9 |
| 1 to 20,000 | 5,173 | 12,816 | 1,813 | 171 | 7 | 20 |

**About two thirds of the numbers up to 1,000 were first visited after their deadline.** All of them were visited in the end.

The latest arrivals:

| Number | First visited at step | Step ÷ number | Source |
|---|---|---|---|
| 19 | 99,734 | 5,249 | computed here; OEIS A064227 |
| 61 | 181,653 | 2,978 | computed here; OEIS |
| 879 | 328,002 | 373 | computed here; OEIS |
| 1,355 | 325,374,625,245 | 240 million | OEIS A064227, A064228 |
| 2,406 | 394,178,473,633,984 | 164 billion | OEIS A064227, A064228 |

A deadline at step k cannot survive 2,406 being reached 164 billion deadlines late.

---

## 3. Where the reasoning goes wrong

| Step in the argument | Problem | Evidence |
|---|---|---|
| "a(n) ≈ 2n, so landing on k needs n ≈ k" | 2n is the average height. The low branch drops below the step size again and again | 57% of all adds happen because the subtract target is at or below zero |
| "Getting from 2n down to k needs about n subtracts in a row" | One subtract has size n. From n + k it lands on k in one move. From about 2n it takes two in a row | 19, 61 and 879 were each reached by the second of two subtracts in a row |
| "The steps are too coarse to hit a small target" | The step is large but the aim is exact. Inside a run the two branches move by exactly 1 every two steps, at any scale | The formula in `Signal Analysis.md`, section 2 |
| "At this speed the small integers are in another frame" | A picture, not a mechanism. Integer arithmetic has no speed limit and no loss of precision | — |

Two subtracts in a row from the typical height is the "nosedive" described early in this exploration. It is how the record-late small numbers were reached.

---

## 4. What can be proved

| Statement | Status |
|---|---|
| After step k, an add can never land on k, because an add lands on at least n | Proved |
| So after step k, the number k can only be reached by a subtract from exactly a(n−1) = n + k | Proved |
| Each step aims at exactly one number, a(n−1) − n | By the rule |
| Permanent loss after the deadline | **Not proved, and contradicted by section 2** |

So the deadline is real in one narrow sense: after step k the number has only one way in. It still has that way in.

---

## 5. How the sequence aims at small numbers

At each low point the sequence tries a second subtract. In a steady run the target of that attempt falls by exactly 3 each time, because the low branch falls by 1 while the step grows by 2. Call a run of such attempts a **sweep**.

How often it still aims low, by doubling range of n:

| Range of n | Aims at 1–1,000 | New numbers landed on | Aims at 1–10,000 | New numbers landed on | Lowest value touched |
|---|---|---|---|---|---|
| 65,536 – 131,072 | 70 | 3 | 2,308 | 294 | 19 |
| 131,072 – 262,144 | 330 | 4 | 3,316 | 65 | 61 |
| 262,144 – 524,288 | 42 | 1 | 1,365 | 3 | 879 |
| 524,288 – 1,048,576 | 334 | 0 | 4,292 | 6 | 3,378 |
| 1,048,576 – 2,097,152 | 0 | 0 | 1,559 | 1 | 5,329 |
| 2,097,152 – 4,194,304 | 334 | 0 | 2,880 | 1 | 9,462 |
| 4,194,304 – 8,388,608 | 0 | 0 | 0 | 0 | 32,102 |
| 8,388,608 – 16,777,216 | 334 | 0 | 3,334 | 0 | 18,954 |
| 16,777,216 – 33,554,432 | 0 | 0 | 0 | 0 | 16,114 |

It keeps aiming at numbers under 1,000 as late as step 16 million: 334 of them in one pass, which is every third number. It lands on none because all of them are already taken. That is the opposite of having lost the ability to aim there.

What the sweeps do, for the 8,274 sweeps that start after step 1,048,576:

| Measure | Value |
|---|---|
| End by landing on the first unvisited number they meet | 7,702 (93%) |
| End because the run breaks | 570 (7%) |
| Run all the way down to the floor | 2 |
| Height where a sweep starts, as a share of n | 10% of sweeps below 0.12, median 1.17, 90% below 2.41 |
| Sweeps that start below n ÷ 100 | 0.7% |
| Numbers tried before landing | median 90, longest 94,066 |

The sweeps that reached the floor, in the whole run: twelve, at steps 9, 236, 776, 1,429, 2,658, 9,086, 30,848, 56,833, 181,659, 1,034,086, 3,220,522 and 10,202,670. The last three started from 1,129, 8,095 and 14,311.

---

## 6. The part of the intuition that holds

**Shielding.** A sweep stops at the first unvisited number in its path. So an unvisited number protects every smaller number in the same third of the integers from that sweep. This follows from the rule: the second subtract succeeds, the alternation breaks, and the chain of falling targets ends.

Consequences:

| Fact | Effect |
|---|---|
| Most sweeps start high, around the size of n | They are stopped by a gap near where they start, far above the small numbers |
| To reach a low gap k, a sweep must start in the band between k and the next gap above it in the same third | That band has a fixed width. Where sweeps start is spread over a range that grows with n |
| Sweeps that start low are rare | 0.7% start below n ÷ 100, and two in 8,274 reached the floor |
| For 852,655, the band runs up to 930,058 | A width of 77,403, to be hit by a sweep starting at a height of order 10^612 |

So the corrected picture is this. The sequence has not lost the precision to land on a small number. What has changed is where its passes begin: ever higher, with more unvisited numbers standing between the start and the bottom. A small gap is reached only by a pass that begins just above it, and such starts become rarer as n grows.

That supports the direction of the intuition: a number missed for long enough is increasingly unlikely to be reached. It does not make it impossible, and it puts no deadline at step k.

### Why no probability is given

A simple estimate was tried: sweeps so far number about 1.8 × √N, and the share starting inside a fixed band of width w is about 0.7 × w ÷ n. Together these say the expected number of future sweeps into a fixed band shrinks like w ÷ √N.

That estimate cannot be trusted. At 33.5 million steps there are 272 unvisited numbers up to 100,000, and the estimate says most would never be reached. OEIS records that all of them were. One reason: sweeps are not the only way in. The low branch also walks down through runs of consecutive unvisited numbers, for example 18,957, 18,956, 18,955, 18,954 at steps 10,201,334 to 10,201,340. Of the first 400 late first visits recorded (numbers up to 20,000 reached at a step at least 20 times their size), 369 came that way and 31 came from two or more subtracts in a row.

---

## 7. Is it provable?

| Question | Answer |
|---|---|
| Does the argument prove that small numbers can only be visited early? | No. It is false: see section 2 |
| Is a gap that survives past step k permanent? | No. 19, 61, 879, 1,355 and 2,406 all survived far past and were filled |
| Is there a loophole in the argument? | Three: the sequence returns to low heights; one or two subtracts are enough; and the aim is exact at every scale |
| Is 852,655 permanently missing? | Unknown. Not hit in 10^612 steps. Nothing here proves it never will be |
| Does anything here bear on that? | The shielding mechanism explains why late hits on low gaps are rare and getting rarer. That makes the doubt reasonable. It is not a proof |

The standing of the question in the literature: a 1991 conjecture that every number eventually appears, and a 2017 note by the same author, "Today I'm not so sure that every number appears."

---

## One observation, not a finding

Of the 13 smallest missing numbers, none is divisible by 3. By chance that would happen about once in 200 tries. Since sweeps work through one third of the integers at a time, a late sweep that cleared the multiples of 3 would explain it. This was not tested and may be coincidence.

---

## Limits

- Computed to 33,554,432 steps. The behaviour at 10^15 and beyond is known here only from the OEIS record lines.
- Section 4 is proved. The shielding statement in section 6 follows from the rule. Everything else is a count.
- No reliable estimate of the chance of a future hit was obtained.
- The relativity picture itself is a metaphor and cannot be tested.

## Reproduce

```
python study_scripts/study_j.py 25
python study_scripts/study_k.py 25
```

The argument is the power of two for the number of steps. Each takes a few minutes and up to about 300 MB of memory.
