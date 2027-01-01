# Replacing GRH by a zero-free half-plane (DRAFT for review, 1 January 2027)

**Hypothesis Z(theta0)** (claimed, with a Lean formalisation listed, in OpenAI's manuscript "The Quasi-Riemann Hypothesis: a zero-free
half-plane Re s > 7/8", openai/math family 003, September 2026; not independently examined as far as we know): every Dirichlet
L-function L(s, chi), for every modulus and character, has no zero with Re s > theta0, where theta0 = 7/8.

**Lemma A (pointwise).** Assume Z(theta0). For 2 <= q <= x and every primitive or imprimitive non-principal chi mod q,
psi(x, chi) := sum_{n<=x} Lambda(n) chi(n) << x^theta0 log^2 x. Hence pi(x; q, a) = li(x)/phi(q) + O(x^theta0 log^2 x) for (a,q) = 1.
*Proof sketch.* Truncated explicit formula psi(x,chi*) = - sum_{|gamma|<=T} x^rho/rho + O(x log^2(qx)/T + log^2 (qx)) for the inducing
primitive chi* (Davenport ch. 19), with T = x; all zeros have Re rho <= theta0, and sum_{|gamma|<=T} 1/|rho| << log^2(qT)
(zeros with |rho| small: the functional equation puts zeros in Re >= 1 - theta0 = 1/8, so 1/|rho| <= 8). The difference between chi and
chi* is << omega(q) log x. Partial summation.

**Lemma B (level 1/2 with an extra smooth modulus).** Assume Z(theta0) with theta0 < 1. Let W <= x^(o(1)) be any integer and
Q <= x^(1/2 - eps). Then
   sum_{m <= Q} max_{(a, Wm)=1} | pi(x; Wm, a) - li(x)/phi(Wm) |  <<  x^(1 - delta + o(1)) / phi(W)
for some delta = delta(theta0, eps) > 0 (for theta0 = 7/8 one can take delta = min(eps, 1/25)).
*Proof sketch.* For q = Wm: |E(x;q,a)| <= (1/phi(q)) sum_{chi != chi0 mod q} |psi(x,chi)| + O(sqrt x). Group characters by their
conductor r | q. Fix delta0 = 1/24. (i) Conductors r <= x^delta0: at most x^(2 delta0) primitive characters in all, each
contributes, by Lemma A, x^theta0 log^2 x times sum_{m<=Q, r | Wm} 1/phi(Wm) << log x / phi(W): total
x^(theta0 + 2 delta0 + o(1))/phi(W) = x^(23/24 + o(1))/phi(W). (ii) Conductors R < r <= 2R with R >= x^delta0: write g = (r, W);
the number-weight sum_{m <= Q, r | Wm} 1/phi(Wm) << (g/r) log x/phi(W) <= (W/R) log x / phi(W), and the large sieve inequality for
primes (Vaughan; Davenport ch. 28; Iwaniec–Kowalski Thm 17.4) gives sum_{r<=2R} (r/phi(r)) sum*_{chi mod r} max_{y<=x}|psi(y,chi)|
<< (x + x^(5/6) R + x^(1/2) R^2) log^4 x. So this range contributes << W (x/R + x^(5/6) + x^(1/2) R) log^5 x / phi(W) with
x^delta0 <= R <= WQ, i.e. x^(1 - delta0 + o(1)) + x^(5/6+o(1)) + x^(1 - eps + o(1)), all divided by phi(W).

**Use.** In the proofs conditional on GRH in this repository (round 14: eps = 1/3; rounds 5–10), GRH enters only through
remainder sums of the shape sum over moduli q = W·m, m <= X^0.499·X^(o(1)), each modulus taken with at most X^(o(1)) residue
classes, of |pi(X; q, a) - li/phi|. Lemma B bounds each such sum by X^(1-delta+o(1))/phi(W) = o(main term), because the main term is
X^(1-o(1)). CLAIM TO BE CHECKED: therefore Theorem "eps = 1/3" of round14/proof14.md holds assuming only Z(7/8) in place of GRH.
For rounds 5–10 the switched product sequence needs the analogous statement for products of three primes; not checked here.
