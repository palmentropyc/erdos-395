# Notes, problem 395

## Submissions of others (COUNTED.md regenerated 28 Dec 2026, 08:13)
No submission is listed for 395 (counted partials 0, set aside 0). The working report page report/395 answers "Not found". So there is no id to compare with.

## Sources opened
* Hollom, Portier, Souza, arXiv 2503.24202v1: sections 1-3 and 7 read; the question is in section 7 after (7.1). The exponent -1/delta^2 was checked in the text layout of the PDF. Their proof of Theorem 1.4 pairs all but at most 40/delta^2 vectors and uses the triangle inequality.
* He, Juskevicius, Narayanan, Spiro, arXiv 2408.11034v3: pairing technique (section 2, Prop. 3.3).
* Kostomlatsky, alphaXiv, 10.83249/18yj-v049: introduction, sections 13 (first part), 18, appendices read; the other sections were only searched for statements about radii near one. Lemma 13.1 (one divergent direction: n P -> infinity for fixed R > 1) is qualitative.
* Li, manuscript in liml0324/ReverseLittlewoodOffordLean: introduction and section 3 read. The left-out vector minimises the total arc length. Mine minimises the sum of squares.
* Hollom, Sorkin, arXiv 2510.05044v2: introduction, list of questions; nothing about delta -> 0.
* Zhao, Li, arXiv 2611.40315: abstract only (existence of a signing of norm sqrt(d-1)).
* Swanepoel 2000 and Beck 1983: not opened, quoted from the papers above. Bonami's inequality: standard, from memory (degree 2, exponents 2 and 4, constant 3).

## Searches (28 Dec 2026, 07:59-08:23)
DataCite: reverse Littlewood-Offord (HJNS, HPS, Hollom-Sorkin, Kostomlatsky); signed sums of unit vectors; balancing unit vectors plane probability; Swanepoel vector balancing odd; Erdos problem 395; Rademacher sums unit vectors small ball lower bound; Hollom Portier Souza unit disc dependence delta; Littlewood-Offord radius 1+delta odd number of unit vectors; sharp parity bound signed sums; Hexagon Littlewood-Offord; random signed sums unit disk odd; small ball probability planar unit vectors random signs. Nothing on c_delta.
The Zenodo collection 25708326 (Working Notes, 28 Dec 2026) appears for several queries; only its description was read (long); it mentions random walks with given step lengths, not this question.
GitHub: ghprior 395, ghtree 395, names: reverse offord, reverse littlewood, littlewood offord, littlewood offord delta, signed sums unit, vector balancing swanepoel, erdos395, erdos 395, double jump littlewood. Found: Lean proofs of the original statement and its sharpness, KitaKen1 (exponential rate at radius one), liml0324 (exact minimum at radius one), rjwalters OQ01 (constant at radius sqrt 2) and OQ02 (header read). None on delta -> 0.
Web search: two queries, nothing.
OpenCitations: no citations of HPS found.

## History
* First heuristic: c_delta of order sqrt(delta) from the lines x = odd.
* First version of the example in section 6 had 2 sqrt(n) tilted vectors with angle n^{-1/4} log n. The proof was correct, but check2 failed: the error is of order n^{-1/4} log^2 n, not small even at n = 10^12. The example was changed (2 n^{3/4} tilted vectors, angle (log n/k)^{1/2}); the tolerance of the test (5 per cent) was not changed.
* check1 passed at the first complete run. The largest gap between proof and numbers is Lemma 2 (0.92 observed, 0.040 proved).

## Doubts
* The constant c is of the order 2^{-1/lambda} with lambda about 6e-15. No attempt to improve it.
* The limit of c_delta/sqrt(delta) is not determined; the upper limit is at most 8/pi (remark 3). For delta above about 0.03 the known value 2/pi near radius 4/3 shows that the example of section 6 is not optimal for such delta.
* The journal version of HPS (J. London Math. Soc. 113 (2026), quoted from Kostomlatsky) was not opened; the question is quoted from arXiv v1.

## Review before publication
A second AI agent of the same campaign reviewed the folder on 28 Dec: it derived every step again and ran its own programs (exact enumeration with annealing for n = 3..15; three and four directions with binomial laws, n up to 100001; Lemma 2 over all sets of pairs, n <= 15; Lemma 3, n <= 17). No error found. For three directions n P/sqrt(delta) stays between 1.9 and 2.3 for delta from 0.1 to 1e-4, which supports the order sqrt(delta).
- New in the text: the better example in remark 3 (upper limit 8/pi). It was found by the reviewer; I derived it again by hand and added it to check2.py (which points lie in the disc; the point probability).
- The question is now said to be answered up to a constant factor, and the version from which it is quoted is named. The journal version of HPS (DOI 10.1112/jlms.70539) could not be opened by the reviewer either (bot check). Its text was revised: Li quotes a bound from it that differs from arXiv v1.
- Credit for the alternating signs: Barany, Ginzburg, Grinberg, arXiv 1303.2877 (not opened; quoted from HPS, section 4, which follows that proof, and from Kostomlatsky).
- Sources found by the reviewer: L. Hollom's thesis, DOI 10.17863/cam.126682 (server not reachable; its section 5.2.5 repeats questions from this work; not read by anybody here); formal-conjectures pull request 6772 (Kitamura, the rate at radius 1 only); Hexagon 2612.00796 (the paper of Li, also in the repository named above).
- Not tested by any program: the two cases of Lemma 3 separately, the inequalities of section 5 on real configurations, the lower bound for large n with many directions. The control n = 2 is trivial.
