# Signed sums of an odd number of unit vectors: radius slightly larger than 1

## 0. Statement and what was known

For unit vectors v_1, …, v_n in the plane and independent uniform signs ε_i let σ = Σε_iv_i, and let F_r(n) be the infimum of P(|σ| ≤ r) over all choices of n unit vectors. Problem 395 asks for the bound F_{√2}(n) ≥ c/n (corrected form of a conjecture of Erdős from 1945). This is a theorem of Beck (1983, quoted from [HPS]); He, Juškevičius, Narayanan and Spiro [HJNS] (arXiv 2408.11034) gave another proof.

For **odd** n, Hollom, Portier and Souza [HPS] (arXiv 2503.24202) proved that F_{1+δ}(n) ≥ c(δ)/n for every δ > 0 and that this fails at radius 1. With

    c_δ = lim inf_{n→∞, n odd} n·F_{1+δ}(n)

they obtain c_δ = Ω(δ² e^{−1/δ²}), and they write (section 7):

> A natural open question is to understand how c_δ varies as δ > 0 approaches 0.

(Quoted from arXiv version 1; the journal version, J. London Math. Soc. 113 (2026), DOI 10.1112/jlms.70539, was not opened.)

For radii that are not close to 1 more is known: Kostomlatsky [K] ("Minimum signing counts and dimension bounds in the reverse Littlewood–Offord problem", 23 December 2026, DOI 10.83249/18yj-v049) determines the limit of n·F_R(n) along odd n for R slightly below √2 and for (1+√17)/4 < R < r_+, r_+ = 1.335…, and writes: "Our argument leaves a gap between the intervals and does not apply just above one." At radius exactly 1 the minimum is 2^{−(n+3)/2} for odd n ≥ 5 (Li [L], "The exact planar reverse Littlewood–Offord probability at radius one", manuscript in the repository liml0324/ReverseLittlewoodOffordLean).

**Theorem.** *There is an absolute constant c > 0 such that for every odd n, every δ ∈ (0,1] and all unit vectors v_1, …, v_n in the plane*

    P(|ε_1v_1+…+ε_nv_n| ≤ 1+δ) ≥ c√δ/n.        (1)

*On the other hand, c_δ ≤ (8/π)√(2δ+δ²) for 0 < δ < √2−1.*

*So c_δ has the exact order √δ as δ → 0.*

The proof of (1) is self-contained, apart from the hypercontractive inequality for Rademacher polynomials. The constant c is explicit in principle, but extremely small; no attempt is made to improve it. The limit of c_δ/√δ, if it exists, is not determined.

*Idea.* Order the lines Rv_i by angle, leave out one of them, and pair the others consecutively. If the two signs of a pair are equal, the pair contributes a long vector; the sum S_c of these contributions has a **nonnegative** characteristic function, and this gives a lower bound for the probability of S_c in small boxes, whatever the vectors are. If the signs are different, the pair contributes a chord of the unit circle. The left-out vector plus a sum of such chords has norm at most 1 if all chords go in one direction (these are alternating signs, a known way to prove Swanepoel's theorem in the Euclidean plane, due to Bárány, Ginzburg and Grinberg, arXiv 1303.2877, as presented in [HPS, section 4]; see also [K, section 13]); a quantitative form of this fact, which holds if the left-out vector is chosen well, gives the room that is needed for S_c.

*What is taken from others.* Pairing neighbouring lines is the technique of [HJNS] and [HPS]. That an odd number of unit vectors in the plane has a signed sum of norm ≤ 1 is Swanepoel's theorem (Balancing unit vectors, 2000; quoted from [HPS, Theorem 1.5]). Choosing the left-out vector by a minimal cost is also the first step of Li's proof at radius 1 [L, section 3]; the cost there is the total length of the paired arcs, here it is the sum of the squares, and Lemma 2 needs the squares. Lemma 1 for all vectors, Lemma 2, Lemma 3 and the combination in section 5 were not found in these papers.

## 1. Pairs, arcs and the choice of the left-out vector

Let n = 2m+1, m ≥ 1 (for n = 1, |σ| = 1). Changing v_i to −v_i does not change the law of σ, so only the lines Rv_i matter. Number them 0, 1, …, 2m in cyclic order of their angles mod π (equal lines in any order), indices mod n. Let g_k ≥ 0 be the angle from line k−1 to line k, g_0 = g_{2m+1} the angle from line 2m to line 0; the sum of all g_k is π. Put

    A_i = Σ_{j=1}^m g_{i+2j}²,   i mod n.

This is the sum of the squared angles in the pairs (i+1,i+2), (i+3,i+4), …, (i+2m−1,i+2m), if line i is left out. We have A_{i+2}−A_i = g_{i+1}²−g_{i+2}².

**Choose the numbering so that A_0 is the smallest of the A_i**, and put A = A_0. Rotate so that line 0 is spanned by q = (1,0), and change signs so that line k contains the unit vector with the angle α_k = g_1+…+g_k ∈ [0,π]. Let the pair j (1 ≤ j ≤ m) consist of the vectors with the angles α_{2j−1} ≤ α_{2j}, and

    ℓ_j = α_{2j}−α_{2j−1} = g_{2j},   d_j = v_{2j}−v_{2j−1},   p_j = v_{2j}+v_{2j−1},   |d_j| ≤ ℓ_j,  A = Σℓ_j².

From A_{2r} ≥ A_0 and A_{−2r} ≥ A_0 (1 ≤ r ≤ m) we get for every j

    (2)  Σ_{i≤j}g_{2i−1}² ≥ Σ_{i≤j}ℓ_i²   and   Σ_{i≥j}g_{2i+1}² ≥ Σ_{i≥j}ℓ_i².

The first sum is over the arcs between pairs that lie before the pair j, the second over those that lie after it.

By symmetry we may condition on the sign +1 for q. Let E be the set of the pairs with different signs. The pairs are in E independently with probability 1/2, and

    σ = q+S_d+S_c,   S_d = Σ_{j∈E}s_jd_j,   S_c = Σ_{j∉E}s_jp_j,

where the s_j are independent uniform signs, independent of E. Given E, the vectors S_d and S_c are independent and each of them has a symmetric law. Put A_E = Σ_{j∈E}ℓ_j².

## 2. A lower bound for S_c

**Lemma 1.** *Let 0 < X, Y ≤ 2, f(x,y) = (1−|x|/X)_+(1−|y|/Y)_+ and F = E f(S_c). Then F ≥ XY/(36n). If A > 0, then E[f(S_c); A_E ≥ A/8] ≥ (3/8)F.*

Proof. f(z) = ∫γ(ξ)e^{iξ·z}dξ with γ(ξ) = (XY/4π²)·sinc²(Xξ_1/2)sinc²(Yξ_2/2) ≥ 0. A pair contributes 0 to S_c with probability 1/2 and ±p_j with probability 1/4 each, so

    E e^{iξ·S_c} = Π_j(1+cos ξ·p_j)/2 = Π_jcos²(ξ·p_j/2) =: φ(ξ) ≥ 0.

As |p_j| ≤ 2 and cos²u ≥ 1−u², φ(ξ) ≥ 1−m|ξ|² ≥ 1/2 for |ξ|² ≤ 1/(2m). There |Xξ_1/2|, |Yξ_2/2| ≤ 2^{−1/2}, and the product of the two factors sinc² is ≥ 0.71. So F = ∫γφ ≥ (XY/4π²)·0.71·(1/2)·π/(2m) ≥ XY/(71m) ≥ XY/(36n).
Let F_j be the expectation of f for the sum S_c without the pair j. Its characteristic function is φ without one factor cos² ≤ 1, so F_j ≥ F, because γ ≥ 0. Hence E[f(S_c); j ∈ E] = F_j/2 ≥ F/2 and E[f(S_c)A_E] ≥ AF/2. The part of this expectation with A_E < A/8 is at most AF/8, and A_E ≤ A. So E[f(S_c); A_E ≥ A/8] ≥ (1/2−1/8)F. ∎

## 3. A quantitative form of Swanepoel's bound

**Lemma 2.** *For every set Λ of pairs, |q+Σ_{j∈Λ}d_j| ≤ 1−A_Λ/(8π), where A_Λ = Σ_{j∈Λ}ℓ_j².*

Proof. Let Λ also denote the union of the arcs [α_{2j−1},α_{2j}] ⊂ [0,π], j ∈ Λ, and let P = q+Σ_{Λ}d_j. For the unit vector u with the angle ψ put h(α) = cos(α−ψ). Then P·u = h(0)+∫_Λh'(α)dα.
If ψ ∈ [0,π], h increases on [0,ψ] from h(0) to 1 and decreases on [ψ,π]. Therefore

    (3)  1−P·u = ∫_{[0,ψ]∖Λ}sin(ψ−α)dα+∫_{[ψ,π]∩Λ}sin(α−ψ)dα.

If ψ = π+ψ' with ψ' ∈ [0,π], h decreases on [0,ψ'] to −1 and increases on [ψ',π] to −h(0), and in the same way

    (4)  1−P·u = ∫_{[ψ',π]∖Λ}sin(α−ψ')dα+∫_{[0,ψ']∩Λ}sin(ψ'−α)dα.

(4) is the mirror image of (3) under α → π−α, and (2) is symmetric under this reflection. So we consider (3). The point ψ divides at most one arc of Λ, and (a+b)² ≤ 2a²+2b². So, if B_1 and B_2 are the sums of the squares of the lengths of the parts of the arcs of Λ in [0,ψ] and in [ψ,π], then max(B_1,B_2) ≥ A_Λ/4. We use sin t ≥ (2/π)min(t,π−t) on [0,π].
*Case B_2 ≥ A_Λ/4.* Let [x,x+p] be the part of the arc j in [ψ,π]. For α in it, α−ψ ≥ α−x, and by (2) π−(α−ψ) ≥ π−α_{2j} ≥ Σ_{i≥j}g_{2i+1} ≥ (Σ_{i≥j}g_{2i+1}²)^{1/2} ≥ ℓ_j ≥ α−x. So the integral over this part is ≥ (2/π)∫_0^pt dt = p²/π, and (3) is ≥ B_2/π ≥ A_Λ/(4π).
*Case B_1 ≥ A_Λ/4.* Let j be the last pair of Λ with α_{2j−1} < ψ. The arcs [α_{2i−2},α_{2i−1}], i ≤ j (α_0 = 0), of the lengths g_{2i−1} lie in [0,ψ]∖Λ up to end points. On such an arc [x,x+g] we have ψ−α ≥ x+g−α and π−(ψ−α) ≥ α ≥ α−x, so the integral over it is ≥ (2/π)∫_0^gmin(t,g−t)dt = g²/(2π). By (2), (3) is ≥ (1/2π)Σ_{i≤j}g_{2i−1}² ≥ (1/2π)Σ_{i≤j}ℓ_i² ≥ B_1/(2π) ≥ A_Λ/(8π).
As u is arbitrary, the lemma follows. ∎

(Without the choice of the left-out vector the lemma is false: if d_1 is the only nonzero chord and α_1 = 0, then |q+d_1| = 1.)

## 4. Random signs of the chords

**Lemma 3.** *There are absolute constants p_0 > 0 and L ≥ 1 such that for every set E of pairs with A_E > 0, given E,*

    P(|q+S_d|² ≤ 1−A_E/40 and |S_d| ≤ L√A_E) ≥ p_0/2.

Proof. Since E|S_d|² = Σ_E|d_j|² ≤ A_E, P(|S_d| > L√A_E) ≤ L^{−2} ≤ p_0/2 for L² = 2/p_0. So it is enough to prove P(H ≥ A_E/40) ≥ p_0 for H = 1−|q+S_d|². Write a = A_E. With w_j = −2q·d_j = 2(cos α_{2j−1}−cos α_{2j}) ≥ 0 we have

    H = Σ_Es_jw_j−|S_d|² = M−Σ_E|d_j|²,   M = Σ_Es_jw_j−2Σ_{i<j}s_is_jd_i·d_j.

*First case: W := (Σ_Ew_j²)^{1/2} ≥ 72a.* M is a polynomial of degree ≤ 2 in the signs, with mean 0, and V² := E M² ≥ W². By hypercontractivity (Bonami), (E M⁴)^{1/4} ≤ 3V. By Hölder's inequality E|M| ≥ V³/(E M⁴)^{1/2} ≥ V/9, so E M_+ ≥ V/18. As E M_+ ≤ V/36+V·P(M ≥ V/36)^{1/2}, P(M ≥ V/36) ≥ 1/1296. Then M ≥ 2a and H ≥ 2a−a = a.
*Second case: W < 72a.* Let β_j = (α_{2j−1}+α_{2j})/2 and m_j = min(β_j,π−β_j). Then w_j = 4 sin β_j sin(ℓ_j/2) ≥ (8/π²)m_jℓ_j, so Σ_Em_j²ℓ_j² ≤ 1.53W² ≤ 1.53·72²a². With C = 2600 the pairs with m_j > C√a have together Σℓ_j² ≤ a/800. The other pairs of E are of two kinds. For those with β_j ≤ C√a, let J be the last one. The arcs of the pairs before J lie in [0,α_{2J−1}], and ℓ_J ≤ 2β_J, so the sum of their lengths ℓ_j is ≤ 3C√a. The same holds for those with π−β_j ≤ C√a. So, for a small absolute λ > 0, those among them with ℓ_j² < λa have together Σℓ_j² ≤ √(λa)·6C√a ≤ a/800.
Let Λ = {j ∈ E : ℓ_j² ≥ λa}. Then |Λ| ≤ 1/λ and a' := a−A_Λ ≤ a/400. With probability ≥ 2^{−1/λ} all s_j, j ∈ Λ, are +1. Then q+S_d = P+R with |P| ≤ 1−A_Λ/(8π) by Lemma 2 and R = Σ_{E∖Λ}s_jd_j. R has a symmetric law and E|R|² ≤ a'. So P·R ≤ 0 and |R|² ≤ 4a' hold together with probability ≥ 3/8, and then

    |q+S_d|² ≤ |P|²+|R|² ≤ 1−A_Λ/(8π)+4a' ≤ 1−a(0.0396−0.01) ≤ 1−a/40.

The lemma holds with p_0 = min(1/1296, (3/8)2^{−1/λ}). ∎

## 5. Proof of (1)

Write S_c = (x,y). Then

    (5)  |σ|² = |q+S_d|²+2x+x²+y²+2S_d·S_c.

Given E, S_c is symmetric and independent of S_d. So P(x ≤ 0, S_c ∈ box | E) ≥ (1/2)E[f(S_c) | E], where the box is [−X,X]×[−Y,Y]. Let 0 < τ ≤ 1/9.

*Case A ≤ τ.* Take X = 1/2, Y = √τ. Given E, with probability ≥ 3/8 we have q·S_d ≤ 0 and |S_d|² ≤ 4A, so |q+S_d|² ≤ 1+4τ. If x ≤ 0 and S_c is in the box, (5) gives

    |σ|² ≤ 1+4τ−2|x|+|x|/2+τ+4√τ(|x|+√τ) ≤ 1+9τ+|x|(4√τ−3/2) ≤ 1+9τ,

so |σ| ≤ 1+4.5τ. By Lemma 1 the probability is at least (3/8)(1/2)·√τ/(72n) = √τ/(384n).

*Case A > τ.* Let κ = 1/(1000L). By Lemma 3, given E with A_E ≥ A/8, with probability ≥ p_0/2 we have |q+S_d|² ≤ 1−A/320 and |S_d| ≤ L√A.
(i) If L√A ≤ 1/2, take X = 1/2, Y = κ√A. For x ≤ 0 and S_c in the box, (5) gives |σ|² ≤ 1−A/320+(κ²+2κL)A+|x|(−2+1/2+2L√A) ≤ 1, because κ²+2κL < 1/320.
(ii) If L√A > 1/2, take X = Y = κ√A (this is ≤ 2, because A ≤ π²). Then |σ|² ≤ 1−A/320+2κ²A+2√2·κLA ≤ 1, because 2κ²+2√2·κL < 1/320.
By Lemma 1 the probability is at least (p_0/2)(1/2)(3/8)·XY/(36n), and XY ≥ min(κ√A/2, κ²A) ≥ c'√A ≥ c'√τ, because in (ii) √A ≥ 1/(2L).

So in all cases P(|σ| ≤ 1+4.5τ) ≥ c''√τ/n for 0 < τ ≤ 1/9. With τ = 2δ/9 this is (1) for δ ≤ 1/2, and then also for δ ≤ 1 with a smaller constant. ∎

## 6. The upper bound

Let 0 < δ < √2−1, h = √(2δ+δ²) < 1. For odd n let k = ⌊n^{3/4}⌋, θ = (log n/k)^{1/2}. Take N_2 vectors (0,1), N_2 even, 2k vectors (cos θ, sin θ), and N_1 = n−N_2−2k vectors (1,0), so N_1 is odd; let N_1, N_2 ~ n/2. Then

    σ = (X+T cos θ, Y+T sin θ),

where X, Y, T are independent sums of N_1, N_2 and 2k signs. The probabilities P(X = ·) and P(Y = ·) are at most (1+o(1))·2/√(πn). Let ω_n = n^{−1/4}. As T has the variance 2k and √k·θ² = k^{−1/2}log n = O(n^{−3/8}log n) = o(ω_n), P(|T|θ² > ω_n) → 0 by Chebyshev's inequality. For fixed T there are O(1) pairs (X,Y) with |σ| ≤ 1+δ, so the values with |T|θ² > ω_n contribute o(1/n) to P(|σ| ≤ 1+δ).
Let |T|θ² ≤ ω_n. Then z = X+T is odd and |σ_1−z| ≤ ω_n. For large n, |σ_1| ≤ 1+δ < 3−ω_n implies z = ±1, and |σ_1| ≥ 1−ω_n, so |Y+T sin θ| ≤ h_n := √((1+δ)²−(1−ω_n)²) → h < 1. Y is even. So for given T and z at most one value of Y is possible, and only if the distance of T sin θ from 2Z is ≤ h_n. Hence

    P(|σ| ≤ 1+δ) ≤ 2·(1+o(1))·(4/(πn))·P(dist(T sin θ, 2Z) ≤ h_n)+o(1/n).

For every integer r ≠ 0, E exp(iπrT sin θ) = cos^{2k}(πr sin θ) → 0, because kθ² = log n → ∞ and θ → 0. By Weyl's criterion T sin θ mod 2 tends in law to the uniform distribution, and the last probability tends to h. So lim sup n·P(|σ| ≤ 1+δ) ≤ 8h/π, and c_δ ≤ (8/π)√(2δ+δ²). ∎

## 7. Remarks

1. (1) holds for all odd n, not only in the limit. It contains the lower bound c(δ)/n of [HPS, Theorem 1.4] with a different proof and with the dependence √δ instead of δ²e^{−1/δ²}.
2. The proof shows more: P(|σ| ≤ 1) ≥ c√A/n, where A is the smallest sum of squared angles in section 1. So the probability at radius 1 can be much smaller than 1/n only if all vectors except one can be paired so that the angles between the lines of each pair are very small.
3. The value of lim c_δ/√δ is open here. Section 6 gives lim sup c_δ/√δ ≤ 8√2/π = 3.60…, which is not optimal: lim sup c_δ/√δ ≤ 8/π = 2.54…. The following example was found by a referee of the same model (another AI agent of this campaign); I checked it by hand. Let q ≥ 2 be an integer with 2δ+δ² < 2/q², and sin(θ/2) = 1/(2q). Take N_0 vectors u_0 = (1,0), N_0 odd, N_1 vectors u_1 = (cos θ, sin θ), N_1 even, and N_2 unit vectors u_2 orthogonal to u_0+u_1, N_2 even, with N_0, N_2 ~ n/2, N_1 → ∞, N_1 = o(n). Let T_0, T_1, T_2 be the sums of the signs. In the coordinates along u_0+u_1 and u_2 (oriented so that u_1 has a positive second coordinate) σ is ((T_0+T_1)cos(θ/2), (T_1−T_0)/(2q)+T_2). As T_0+T_1 is odd, |σ| ≤ 1+δ implies T_0+T_1 = z = ±1. The second coordinate is then j/(2q) with j = 2T_1−z+2qT_2 ≡ −z mod 4, and |σ|² = 1+(j²−1)/(4q²). For j = −z this is σ = zu_0; every other j has |j| ≥ 3 and |σ|² ≥ 1+2/q² > (1+δ)². So |σ| ≤ 1+δ holds exactly for σ = ±u_0. Now σ = u_0 means T_1 = −qT_2 and T_0 = 1+qT_2. The point probabilities of T_0 and of T_2 are at most (1+o(1))·2/√(πn), and Σ_{t even}P(T_1 = −qt) = P(T_1/2 ≡ 0 mod q) → 1/q. So P(σ = u_0) ≤ (1+o(1))·4/(πqn), and c_δ ≤ 8/(πq). If q is the largest admissible integer, q√δ → 1 as δ → 0.
4. The programs only test the statements; nothing in the proof depends on them.
