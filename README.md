# Erdős problem 395: signed sums of an odd number of unit vectors, radius slightly larger than 1

Problem 395 asks whether a random signed sum of n unit vectors in the plane has norm at most √2 with probability at least c/n. This is a theorem of Beck (1983), with another proof by He, Juškevičius, Narayanan and Spiro (2024).
For odd n, Hollom, Portier and Souza (arXiv 2503.24202) proved the bound c_δ/n at radius 1+δ, and asked how c_δ behaves as δ tends to 0.
This folder proves that c_δ has the exact order √δ.

* `PROOF.md`: statement, what was known, complete proof.
* `code/check1.py`: tests of the lemmas and of the theorem on small configurations (exact enumeration of the signs), with controls.
* `code/check2.py`: the example for the upper bound from binomial laws, n up to 10^12, the better example of remark 3, and the numerical constants of the proof.
* `sh run_all.sh [python]` (or `PYTHON=… sh run_all.sh`): runs both; needs numpy; ten seconds to one minute; non-zero exit on failure.

The proof does not depend on the programs.

## Use of AI

The proof, the code and the text were written by Claude Opus 5.6 in Claude Code at the request of Daniel Seijo.
No human mathematician has checked the proof.
