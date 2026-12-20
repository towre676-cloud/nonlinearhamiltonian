# Optimal actuator sets for the totient graph

*EAR26. A companion to Arithmetic_kernel.md, 20 December 2026.*

Let $V$ be any finite set of distinct positive integer labels. Use the May 24, 2025 weights of Y25-05-018,
$$
 R_{ij}=\mathbf1_{(i,j)>1}\frac{\varphi((i,j))}{\max(i,j)},\qquad
 L=\operatorname{diag}(R\mathbf1)-R .
$$
Choose an orthogonal projection $P$ either onto the global mean-zero subspace or onto the subspace of vectors of mean zero on each component. For a panel $S\subseteq V$ give each selected vertex its own independent scalar control,
$$
 \dot x=-Lx+\sum_{i\in S}u_i(t)Pe_i,\qquad x\in\operatorname{ran}P .
$$
The question is exact controllability in any positive time. No bound on the required input energy is assumed. The Kalman criterion for this real symmetric generator says precisely that no nonzero eigenvector in the retained space vanishes on the entire panel. Indeed polynomial interpolation gives the spectral projections, so the Krylov span is the direct sum of the spans of the projected inputs in each eigenspace.

## 1. The exact component cost for consecutive labels

**Theorem 1.** For every $N\ge4$ let
$$
 s=1+\pi(N)-\pi(\lfloor N/2\rfloor).
$$
On $V=\{1,\ldots,N\}$ there are $s$ isolates, namely $1$ and all primes in $(N/2,N]$, and a single remaining component $C$ with at least two vertices. Let $k(C)$ be the minimum number of coordinate inputs on $C$ that controls all its nonconstant modes. The optimal panel sizes for componentwise and global mean removal, respectively, are
$$
 k(C),\qquad k(C)+s-1 .
$$
For **every $4\le N\le320$** the value is $k(C)=1$ and the vertex $2$ suffices on $C$. Thus the optimal global panel consists of vertex $2$ and any $s-1$ isolates.

**Proof of the general identity.** Every composite $j\le N$ has a prime divisor $p\le N/2$. Every such prime is joined to $2p$, which in turn is joined to $2$ or equals an already visited vertex. These paths and the direct connections from multiples to their divisors prove the component classification. The missing labels have no edges.

All positive eigenmodes are supported on $C$. With componentwise mean removal there is nothing further to control. With global mean removal the retained zero eigenspace consists of component constants with weighted sum zero. Its evaluation on selected vertices is injective precisely when at most one component is missed. Indeed two missed components support a nonzero balanced pair, and on just one missed component the mean condition forces zero. A panel controlling positive modes meets $C$, so exactly $s-1$ additional isolates suffice and are necessary. This proves the identity. For $N=1,2,3$ all components are singletons and the two costs are $0$ and $N-1$.

**Exact finite certificate.** The script `verify_controls.py` verifies separately for each $N$ in the theorem that the unprojected core vector $e_2$ is cyclic over the rationals. Since all denominators are at most $N$, a full-rank witness modulo the prime $p=1\,000\,003$ proves full rank over the rationals. Let $A$ denote the reduction of the core Laplacian and put $v_{-1}=0$, $v_0=e_2$. At each step let $d_j=v_j^\top v_j$. The recursion is
$$
 v_{j+1}=A v_j-
 \frac{v_j^\top A v_j}{d_j}v_j-
 \frac{d_j}{d_{j-1}}v_{j-1},
$$
with the last term zero for $j=0$. Symmetry implies mutual orthogonality by induction. In fact the inner product of $A v_j$ with $v_i$ vanishes for $i<j-1$ by the earlier recurrence, and its inner product with $v_{j-1}$ is $d_j$. Each $v_j$ is monic in $A$ of degree $j$ applied to $e_2$. Hence nonvanishing of all $|C|$ pivots gives a full Krylov basis. The script checks the prime by trial division, forms modular entries directly and verifies these pivots in all **317** instances. Signed 64-bit arithmetic is safe since the largest possible matrix dot product is at most $320 p^2$, and coefficients involving modular inverses are computed as Python integers. The componentwise projection removes the single constant direction, preserving cyclicity on the remaining subspace. Since the latter is nonzero, one input is optimal.

Run `python3 verify_controls.py` with assertions enabled and NumPy installed. The bound 320 is the verified extent of this calculation. An all-$N$ cyclicity theorem for vertex 2 remains a separate problem. A failed modular pivot would not in itself prove failure over the rationals.

## 2. An infinite arithmetic family with an explicit optimum

**Theorem 2.** Choose at least two pairwise coprime integers $d_1,\ldots,d_m>1$ and an integer $M$ divisible by all of them. Use the labels $V=\{M,d_1,\ldots,d_m\}$. If $r_a$ is the multiplicity of a distinct value $a$ among $\varphi(d_1),\ldots,\varphi(d_m)$, the optimal cost for either projection is
$$
 \max\left\{1,\sum_a(r_a-1)\right\}.
$$
If every value is distinct, the hub $M$ suffices. Otherwise select all but one leaf from every repeated value.

**Proof.** The graph is a star with leaf edge weights $w_i=\varphi(d_i)/M$. For an eigenvector with hub coordinate $c$, the leaf equations are $(w_i-\lambda)x_i=w_i c$. At an eigenvalue equal to a leaf weight, $c=0$, only that group can be nonzero, and the hub equation forces its coordinates to sum to zero. The corresponding eigenspace has dimension $r_a-1$. Omitting two leaves from any one such group misses a difference mode. Selecting all but one in each repeated group detects all these modes. For any other eigenvalue a nonzero vector has $c\ne0$, is determined by $c$, and has every leaf coordinate nonzero. Thus any single selected vertex detects each remaining nonconstant mode. The formula follows.

Distinct prime leaves give one optimal actuator at arbitrary size. Leaves $3,4,5,7,11,13,\ldots$ force selection of at least one of $3,4$ since their totients coincide. This shows why the arithmetic labels affect the optimal **location** even when the cost stays one. These statements concern rank, independently of the condition number of the controllability Gramian.
