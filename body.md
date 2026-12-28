**Statement.** Let v_1, …, v_n be unit vectors in the plane, σ = ε_1v_1+…+ε_nv_n with independent uniform signs, and F_r(n) the infimum of P(|σ| ≤ r) over all choices of the vectors. Problem 395 asks for F_{√2}(n) ≥ c/n. This was proved by Beck (1983), and again by He, Juškevičius, Narayanan and Spiro (arXiv 2408.11034). We do not solve that problem again. We answer, up to a constant factor, a question about odd n that Hollom, Portier and Souza left open (arXiv version 1, section 7).

**Known.** Hollom, Portier and Souza (arXiv 2503.24202, Theorem 1.4) proved F_{1+δ}(n) ≥ c(δ)/n for odd n and every δ > 0; at radius 1 this is false. For c_δ = lim inf n·F_{1+δ}(n) (n odd) they obtain c_δ = Ω(δ² e^{−1/δ²}) and write in section 7: "A natural open question is to understand how c_δ varies as δ > 0 approaches 0." Kostomlatsky (23 December 2026, DOI 10.83249/18yj-v049) finds the limit for radii in an interval around 4/3 and just below √2, and says that the argument "does not apply just above one". Li (repository liml0324/ReverseLittlewoodOffordLean) has the exact minimum 2^{−(n+3)/2} at radius 1 for odd n ≥ 5.

**Result.** There is an absolute constant c > 0 such that for all odd n, all δ in (0,1] and all unit vectors in the plane

P(|σ| ≤ 1+δ) ≥ c√δ/n.

Conversely c_δ ≤ (8/π)√(2δ+δ²) for 0 < δ < √2−1. So c_δ has the exact order √δ.

**Method.** Order the lines of the vectors by angle, leave one vector q out and pair the others consecutively; q is chosen so that the sum A of the squared angles in the pairs is minimal.

1. A pair with equal signs contributes a long vector. The sum S_c of these contributions has the characteristic function Π cos² ≥ 0, so P(S_c ∈ [−X,X]×[−Y,Y]) ≥ XY/(36n) for X, Y ≤ 2, whatever the vectors are.
2. A pair with different signs contributes a chord of the unit circle. For every set Λ of pairs, q plus the chords of Λ has norm at most 1−A_Λ/(8π), where A_Λ is the sum of the squared angles in Λ. This sharpens the bound 1 of Swanepoel's balancing theorem and uses the choice of q.
3. Let S_d be the sum of the chords with random signs. If the chords present carry at least A/8 (this keeps a fixed part of the bound in step 1), then |q+S_d|² ≤ 1−A/320 with probability bounded below (hypercontractivity for a quadratic polynomial in the signs, or step 2 for the few long chords).
4. If A is at most a constant times δ, a box with X = 1/2 and Y of order √δ gives the bound; if A is larger, step 3 leaves room for a box with Y of order √A.

For the upper bound, take about n/2 vectors e_2, about n/2 vectors e_1, and tilt 2n^{3/4} of the latter by a small angle. The law of σ then approaches a uniform measure on the lines x odd, and only short chords of these lines lie in the disc.

**How to check.** `PROOF.md` has the complete proof (about five pages). `sh run_all.sh` (numpy, ten seconds to one minute) tests Lemmas 1 and 2 on random configurations with n ≤ 13, Lemma 3 with n ≤ 21 and the theorem by enumeration of all signs for n ≤ 13, with controls that must fail, and computes the example for n up to 10^12 in floating point, also a better one, found in the review of this text, which gives lim sup c_δ/√δ ≤ 8/π. The proof does not use the programs.

**What is not ours.** The question and the definition of c_δ (Hollom, Portier, Souza); pairing neighbouring lines (He, Juškevičius, Narayanan, Spiro; Hollom, Portier, Souza); choosing the left-out vector by a minimal cost (Li, at radius 1, with another cost); Swanepoel's theorem; the hypercontractive inequality.

**Status.** Complete proof by hand, not checked by a human mathematician. The constant c is extremely small, and the limit of c_δ/√δ is not determined. Proof, code and text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo.
