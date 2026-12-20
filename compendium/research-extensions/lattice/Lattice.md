# Square-lattice dispersion through degree ten

**Research register LT01 · 20 December 2026 · Proof draft for independent review**

The degree-ten optimum has three limiting orbits. A fourth contact in a second dual certificate determines the next asymptotic term. The correction has a limiting distribution over integer radii. A separate argument proves existence of a normalized large-order limit and tightens the general upper bound. Its exact value remains open.

## 1. The problem and the answer

For a nonnegative stencil of integer Euclidean reach R on the square lattice, use the symbol

    2 h⁻² Σ_z w_z (1 − cos(h k·z)),       Σ_z w_z zzᵀ = I,

where h>0 is the mesh, k∈ℝ² is the wavevector, and z ranges over nonzero integer vectors of length at most R. Require all Taylor terms in k through degree 2m to be radial. Write C_m(R) for the minimum of Σ w_z x⁴ with z=(x,y). The units, normalization and source question are those of *Further Results*, “The price of isotropy on a square lattice,” and its stencil.tex, originating from Y25-08-026.

The leading coefficient c_m is the limit of R²(C_m(R)−1) as R→∞ through integer radii, for each fixed m≥3. For m=5 let a be the unique root in (0,1) of

    16(1−a)³ = 243 a²,          b = (2+a)/3.

**Theorem 1.** The leading coefficient is

    c₅ = (2/3)(1+2/a) = 7.76574159772… .

The limiting positive measure, in squared radial coordinate t and angular coordinate u=cos(4 arg z), is unique. Its atoms and masses are

| (t,u) | Mass |
|---|---|
| (a,1) | Mₐ = 4b/[3a(b−a)(1−a)] |
| (b,−1/2) | Mᵦ = 8a/[3b(b−a)(1−b)] |
| (1,1) | M₁ = 4ab/[3(1−a)(1−b)] |

**Theorem 2.** With the constant K and continuous periodic function H defined in §§4–5, and e=(√3/2,1/2),

    R⁴(C₅(R)−1−c₅/R²)
      = K + [16 Mₐ(1−a)/a · dist(R√a,ℤ)² + Mᵦ H(R√b e)]/8 + o(1).

Here K=13.7109375761… is the exact lower limit. The limiting law of the correction is absolutely continuous. Replace the arguments of dist and H by three independent uniform coordinates in [0,1) to obtain it. In particular this fluctuation occurs at order R⁻⁴ throughout the sequence.

## 2. Exact moment equations

Averaging over signs and permutations preserves feasibility and the objective by fourth-order isotropy. Write X=x²+y², t=X/R² and Tⱼ(cos θ)=cos(jθ). The angular expansion of cos²ᵖ has every even frequency up to 2p with nonzero coefficient. Square symmetry leaves only frequencies divisible by four. The constraints therefore reduce to Σ w_z X=2 and Σ w_z Xᵖ Tⱼ(u)=0 for 2≤p≤m and 1≤j≤⌊p/2⌋.

Use A,B for the total short weights at X=1,2. Put mass R²X² w_z at (t,u) for X≥4 to define ν. In integrals over ν use X=R²t, suppressing the differential dν where it is unambiguous. Let U=∫u and V=∫1/X. Then

    A+2B = 2−V/R²,               A−4B = −U/R²,
    8R²(C−1) = ∫(3+u−4/X).

The cost identity follows by averaging x⁴−x² on each orbit. Since 3+u−4/X≥1, bounded scaled cost bounds the mass. Define

    Q(u) = T₂(u)−u = (2u+1)(u−1),
    Iⱼ = ∫ tʲu,                 Jⱼ = ∫ tʲ Q(u).

The remaining five equations for m=5 are

    I₁ = 4/3 + (5U−2V)/(3R²),     I₂ = (16B−A)/R²,     I₃ = (32B−A)/R⁴,
    J₂ = −32B/R²,                  J₃ = −64B/R⁴.                         (1)

The limiting problem minimizes ∫(3+u)/8 over positive measures on the rectangle [0,1]×[−1,1] with I₁=4/3 and the other four moments zero. For general d=m−2 the moment functions are tᵏTⱼ(u) for 1≤k≤d and 1≤j≤⌊(k+2)/2⌋, with the same sole nonzero prescribed value at (k,j)=(1,1).

Here is why the limiting problem gives c_m. Collect these functions in a vector F. Before passing to the limit their exact integrals equal −R^(2−2k)(A+2^(k+2)(−1)ʲB). Bounded mass implies A→4/3 and B→1/3. On any weakly convergent subsequence, cut off the cost near t=0 before taking limits. On t bounded away from zero the term 4/X tends uniformly to zero, and the original cost density is nonnegative everywhere. Removing any limiting atom at t=0 preserves the equations and proves the lower bound.

Conversely, every nonzero linear combination of entries of F takes both signs on t>0. Its angular mean is zero at each positive t, and polynomial independence excludes identical vanishing. By compactness of the unit sphere, finitely many values of F on t>0 thus have convex hull containing a ball about zero. This gives feasibility. Mass compactness gives an optimum, and applying Carathéodory to the joint moment and cost vector gives a finite optimum without a zero-radius atom. Round each coordinate of the corresponding lattice displacements R√t(cos θ,sin θ), cos(4θ)=u, toward zero. Do the same for the finite ball construction. Upon eliminating A,B the columns differ from F by O(1/R) on these fixed points, and the right sides differ from their limits by O(1/R²). The ball persists with half its radius, so adding O(1/R) nonnegative mass on the auxiliary columns cancels the residual exactly. The short weights stay positive. This proves the limiting assertion, and the following sections sharpen the rate at m=5.

## 3. An elementary certificate for c₅

Set

    f(t)=4(1−t)(1−t/a)²,       g(t)=2(t/b)²(3−2t/b),
    D₀(t,u)=3+(f(t)−3)u+g(t)Q(u).

One has f(b)=9, g(b)=2, f′(b)=g′(b)=0. Since 0.96<g(1)<0.98, both cubics

    6+3g/2−f,                 f−9(g−1)

are positive at 0 and 1 and vanish to at least second order at b. After removing (t−b)² the remaining linear factors are strictly positive throughout. As f,g are nonnegative, the curve (f,g) lies in the convex quadrilateral with vertices

    (0,0), (0,1), (9,2), (6,0).

At these vertices D₀ is respectively 3(1−u), 2(1−u)², (2u+1)² and 3(1+u). Affinity in (f,g) proves nonnegativity. Away from t=0,b,a,1 the curve lies in the interior. At t=0 the slack is 3+u. At a and 1 the only angular zero is 1. At b it is −1/2.

Integrating gives the lower bound −f′(0)/6 for the limiting cost. The three displayed masses solve the three equations in Iⱼ by ordinary Vandermonde interpolation, and Q vanishes at their angles. Thus the bound is attained. The three independent columns also force uniqueness.

## 4. A fourth contact and the correction constant

Define the polynomials and parameter

    N = 6−f+2g,               L = 2t²(t−b),
    τ ∈ (0.86759293497105547975453, 0.86759293497105547975454),
    (N′L−NL′)(τ)=0,           λ = N(τ)/L(τ) = 12.36998624597… .

Use h(t) hereafter for a polynomial unrelated to the mesh size. Set h(t)=g(t)−λt²(t−b), D=3+(f−3)u+hQ(u), and E=t²(t−b)Q(u). Thus D=D₀−λE. The important new zero is (τ,−1). Indeed D(t,−1)=N−λL is a cubic with a double root at τ and positive endpoint values. Its remaining linear factor is positive. This also shows that the indicated critical point is unique, since any other qualifying point would furnish the same global minimum of N/L on b<t≤1 and a second double root. The bracket and signs below are certified by rational intervals in verify_lattice.py.

Here is a subdivision proof of D≥0. The endpoints in u give f and N−λL. For h≤0 concavity suffices. For h>0 use the following tests.

| t interval | Certificate |
|---|---|
| [0,.03] | 2<f<4.01 and 0≤h<.02, so D>0 by absolute values |
| [.03,.24] | f−3+3h<0, so the minimum is at u=1 |
| [.24,.84] | 8h(3−h)−(f−3−h)² is (t−b)² times a strictly positive quartic |
| [.84,1] | f−3−5h>0, so the minimum is at u=−1 |

In the third interval h>0. The numerator there is eight times h times the unconstrained quadratic minimum. The factor (t−b)² follows from f(b)=9, f′(b)=0, h(b)=2 by substitution and differentiation. To verify any strict polynomial sign in the table, substitute t=l+(r−l)x on its interval. For resulting power coefficients pⱼ of degree n, the Bernstein coefficients Σ_{j≤k} pⱼ binom(k,j)/binom(n,j) are all of the required sign. The verifier includes the coefficient calculations with outward rational enclosures. In the first interval use |Q|≤2.

Write fⱼ,hⱼ for ordinary power coefficients and define

    U₀ = Mₐ−Mᵦ/2+M₁,           V₀ = Mₐ/a+Mᵦ/b+M₁,
    8K = −5f₁U₀/3 −4f₂ +32h₂/3 −4V₀.                                (2)

For any sequence with ν converging to the stated three atoms and V→0, the exact identity from (1) is

    8R⁴(C−1−c₅/R²)
       = ∫(R²D−4/t) − f₁(5U−2V)/3 − f₂(16B−A) + 32h₂ B + O(R⁻²).     (3)

For this expansion bounded mass is understood. The same identity holds with D₀,g replacing D,h. Near zero one must retain the combined integrand before passing to a lower bound.

## 5. A two-dimensional rounding problem

Let e⊥=(−1/2,√3/2). For v in the plane write r=e·v and s=e⊥·v. Put

    A₀=8b(1−a)/a²,      B₀=48/b,       G=12√3 b²,
    P(v)=A₀r²+B₀s²−λG rs.

For v=z−R√b e bounded, Taylor expansion gives

    R²D=P(v)+O(R⁻¹),     R²E=G rs+O(R⁻¹),     R t² Q(u)=6√3 b^(3/2)s+O(R⁻¹).

Indeed t−b=2√b r/R+O(R⁻²) and u+1/2=−2√3 s/(√b R)+O(R⁻²). The slack D₀ has quadratic part 2(1−a)(t−b)²/a²+4(u+1/2)² there. At the inner axial point, with x−R√a and y bounded,

    R²D = 16(1−a)(x−R√a)²/a + 24(1−h(a))y²/a + O(R⁻¹).

Here h(a)<1 by the second row of the table. The outer axial point (R,0) has zero slack exactly.

For any shift w define H(w) as the least expected value of P(v) over finite probability distributions on ℤ²−w with mean s=0. It is enough to inspect single vertices and edges of a fixed triangulation. Split each unit square along the diagonal of slope +1, and interpolate P affinely from its vertex values on each triangle. Call the interpolant P_w. Then

    H(w)=min_{r∈ℝ} P_w(r e).                                         (4)

To see this, write P=X₀v₁²+2Z₀v₁v₂+Y₀v₂². Direct substitution gives

    176<X₀<177,          23<Y₀<24,         −5<Z₀<−4.

The form is positive definite. Across a diagonal, a vertical edge and a horizontal edge the sums of the two opposite vertex heights minus the sums at the two endpoints are respectively −2Z₀, 2(X₀+Z₀), 2(Y₀+Z₀). They are positive. Hence slopes are nondecreasing on each line across edges, giving convexity by continuity. Jensen gives one inequality in (4). The other follows by barycentric interpolation. The radial line has irrational slope, so a minimizing point can be taken on an edge or at a vertex. The interpolation error P_w(v)−P(v) equals the periodic function P_0(v+w)−P(v+w), since translating a quadratic changes it by an affine function. This error is continuous, bounded and nonnegative. Coercivity therefore restricts (4) to a uniform compact interval and H is continuous and periodic.

For such a minimizing edge distribution, the expected rs is p(1−p)ΔrΔs, where p is one endpoint probability and Δ is the edge displacement. The three possible values of ΔrΔs are −√3/4, √3/4 and 1/2. The single-vertex case has rs=0. In particular

    Mᵦ G E_prob[rs] ≤ Mᵦ G/8 < 6.48 < 7.77 < 32b/3.                  (5)

The strict margin is what makes the fourth contact usable with a positive mass.

## 6. Matching the exact finite equations

**Upper bound.** Choose the nearest axial lattice point to R√a and the point (R,0). Use the minimizing edge distribution of §5 with w=R√b e for the middle orbit. Its offsets v are uniformly bounded. Finally use a diagonal point (j,j) with j the nearest integer to R√(τ/2). All four groups are in the disk for large R. Work with orbit masses in ν.

To enforce (1) exactly, first split the middle group into two nearby distributions. Mix a small fixed fraction ε>0 of a point with s>1 into the first, and of a point with s<−1 into the second. Such points have bounded offsets uniformly in w, by rounding w±3e⊥. Each group thus has mean s of its indicated sign, of magnitude at least ε. Keep all offsets bounded independently of ε. Use as five unknowns the two axial masses, the two middle masses and d, where the diagonal mass is d/R².

Eliminate A,B by the first two equations of §2. Use the three I rows, the row R J₂ and the row R²(J₃−bJ₂). Up to entrywise O(R⁻¹), this linear system has the following form.

1. The three I rows determine the two axial masses and the sum of the two middle masses via the same nonsingular Vandermonde system as in §3.
2. The R J₂ row sets the mass-weighted sum of the two mean s values to zero, by the nonzero coefficient in §5. Both middle masses are positive and bounded away from zero because the two means are ε times quantities bounded above and bounded away from zero in magnitude.
3. The last row reads

       Σ_middle mass · G E_prob[rs] + 2τ²(τ−b)d = 32b/3.

   The right side comes from (1). By (5) the residual is uniformly positive for small enough ε, so d is positive.

This leading system depends on the shifts but has inverse bounded uniformly in R for each fixed ε. The O(R⁻¹) error includes the short-weight substitution, since A=4/3+O(R⁻²), B=1/3+O(R⁻²) for bounded unknowns and the coefficients of their dependence on the unknowns are O(R⁻²). Perturbation gives an exact positive solution for all sufficiently large R. Dividing each long orbit mass by R²X² gives its total stencil weight.

At the diagonal point D(t,−1)=O(R⁻²) by double contact, so its contribution to ∫R²D tends to zero. The middle distributions change their average P by O(ε). All groups stay away from t=0. In (3) the inverse-t contribution tends to −4V₀. This proves the upper bound with an additional O(ε)+o(1), and then ε may decrease to zero.

**Lower bound.** For optimizing measures the upper construction bounds the scaled mass. Apply (3) in its algebraic form with D₀,g. It requires only bounded mass before taking limits. At small enough t, D₀≥3/2, while 4/X≤1. Elsewhere 4/X=O(R⁻²). Thus ∫R²D₀=O(1). Every weak limit is concentrated on the three zeros in §3 and must have the stated masses by (1). This also gives V→0, since mass near zero is O(R⁻²).

Choose fixed small disjoint neighborhoods of the three contacts of D₀. Outside these neighborhoods the mass is O(R⁻²). Near zero the combined integrand R²D−4/t is nonnegative for large R. Away from zero and outside the neighborhoods the negative contribution is o(1). Inside, the −4/t terms tend in total to −4V₀. It remains to bound the integral of R²D from below.

Use the representative x≥y≥0 of each orbit. Near the inner axis, D₀ bounds a positive constant times ((x−R√a)²+y²)/R². Near the middle point it bounds a positive constant times |v|²/R². Both follow from §5 with λ=0. At the outer axis Q(u)=O(D₀), since g(1)<1 and f has a simple zero at 1. The same comparison holds at the inner axis. Hence by (1) and the expansion of t²Q at the middle point,

    ∫_middle s dν = O(R⁻¹).

Indeed the Taylor remainder after scaling by R is O(|v|²/R), which is integrable with that order. The two axial regions and the complement all contribute O(R⁻¹) to R J₂.

Pass along any subsequence on which the three phase coordinates modulo one converge. In the inner and middle neighborhoods the offset measures have bounded second moments. They are tight, their first moments pass to any weak limit, and their supports tend to the corresponding shifted lattices. The middle limiting measure has mass Mᵦ and mean s=0. Nonnegativity of D allows us to restrict first to bounded offsets, use the expansions of §5 there, and then increase the cutoff. At the inner axis this gives at least the limiting nearest-integer cost. In the middle, Jensen for the convex interpolant gives at least Mᵦ times the limiting H, even for an infinite-support limit. At the outer axis the lower bound zero suffices. By continuity and compactness of the phase torus the lower estimate holds along the full sequence. Equation (3) proves Theorem 2's asymptotic formula.

## 7. Distribution over integer radii

The polynomial 16x³+195x²+48x−16 of a has no root modulo 7 and is irreducible over ℚ. The three real embeddings of ℚ(a) place a in (−20,−2), (−1,0) and (0,1). Consequently a, b and 3b each have a negative conjugate, and a/b and a/(3b) have a negative conjugate too. The ratio 3 is not a square in a cubic field. Thus 1,a,b,3b represent distinct square classes. Their square roots are linearly independent over the field, since they transform by distinct characters of the extension generated by these square roots. Equivalently, average a putative relation against each sign character to isolate its coefficient.

It follows by the geometric-sum criterion for torus equidistribution that the phases

    (R√a, R√(3b)/2, R√b/2) mod 1

are jointly uniform in the limit. Theorem 2 therefore gives the asserted law by continuity. Its minimum is K because H is nonnegative and H(0)=0. Every neighborhood of zero phase has positive frequency. The squared distance of the first uniform coordinate from the nearest integer has an integrable density and is independent of the other two coordinates. Convolution proves absolute continuity.

## 8. Large orders

**Theorem 3.** In the limiting moment program of *Further Results*, put d=m−2≥1 and θ=arccos(1/6). Then

    c_{d+2} ≤ d(1+cos(θ/d)) sin θ / sin(θ/d),
    lim_{d→∞} c_{d+2}/d² = sup_{d≥1} c_{d+2}/d² ∈ [c₅/9, 2 sin θ/θ].

For clarity, that program uses the same cost ∫(3+u)/8, prescribes ∫tu=4/3 and sets every other ∫tᵏTⱼ(u) to zero for 1≤k≤d and 1≤j≤⌊(k+2)/2⌋. Section 2 gives the passage to the lattice coefficient for each fixed m.

For integer n≥1 put φ(t)=(1−T_n(1−2t))/2. It takes [0,1] into itself, vanishes at zero and has derivative n² there. Push a feasible measure of order nd+2 through (t,u)↦(φ(t),u) and divide its mass by n². Every power in φᵏ has degree from k to nk, so the angular constraints still apply and the new measure is feasible at order d+2. Thus c_{nd+2}≥n²c_{d+2}. Monotonicity in the order and n=⌊D/d⌋ give liminf_{D→∞} c_{D+2}/D² ≥ c_{d+2}/d² for every d.

For the upper bound put σ=cos(θ/d) and use interpolation nodes 0 and

    tⱼ = (σ−cos(jπ/d))/(1+σ),      1≤j≤d.

Let lⱼ be the cardinal polynomials of these d+1 nodes. The signs of lⱼ′(0) alternate, starting positive at j=1, by the product formula. At each positive node let mⱼ=(4/3)lⱼ′(0). Assign total mass 2|mⱼ| and take u=cos s with angular density (1+sign(mⱼ) cos s)/(2π) over a full circle. Its weighted first angular moment is mⱼ and all higher ones vanish. Differentiating the interpolation identity proves feasibility. The cost is Σ_{j≥1}(6|lⱼ′(0)|+lⱼ′(0))/6. The polynomial

    1−6 T_d(σ−(1+σ)t)

vanishes at zero and takes value 1−6(−1)ʲ at the other nodes. Its derivative at zero divided by six is exactly this cost and evaluates to the stated bound. Taking the limit proves Theorem 3. This establishes existence, leaving the numerical value of the supremum unresolved.

## 9. An exact finite witness

At R=1,000,000 take the square-symmetry orbits of

    (1,0), (1,1), (433380,0), (739564,426987), (739564,426988),
    (1000000,0), (658632,658632).

For each orbit set H₄=X²−8x²y² and H₈=2H₄²−X⁴. Form its seven-entry column

    (X, H₄, XH₄, X²H₄, H₈, X³H₄, XH₈).

The exact solution for right side (2,0,0,0,0,0,0) has all seven orbit weights strictly positive. The cost C=(3/8)Σw_z X² gives the feasible correction 40.6840646581… . Formula (4) uses the indicated vertical middle edge at this phase. Its interpolant has negative radial slope immediately to the left, positive to the right. Theorem 2's leading prediction is 40.6840779407… . The absolute discrepancy is less than 1/50,000. This witness is an upper construction for the finite optimization.

## Verification scope

Run `python3 verify_lattice.py` using the Python standard library. The file certifies the algebraic brackets, Bernstein coefficient signs, quadratic-form inequalities, strict residual margin, displayed constants and exact finite witness. It does not invoke a floating-point optimizer. The limiting and compactness arguments are mathematical proofs in this note. No historical priority or finite-radius optimality of a particular rounded construction is asserted.
