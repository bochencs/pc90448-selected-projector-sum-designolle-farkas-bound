# The selected-sum inequality at arbitrary projection rank

Local research manuscript, 19 December 2026. This answers the question immediately following Theorem 9 in [Designolle and Farkas, §V.A](https://arxiv.org/pdf/2609.20728v1#page=7), as posed in [#3554](https://github.com/OpenRSI-Foundation/physics-commons/issues/3554). The proposers Xinglang Zhang and Zhiqing Cui obtained additional ranges and studied the equality conditions in [their note](https://github.com/DelicateNorman/measurement-selected-sums/blob/b7fdec0e17848dd32624649d7e24a223d0399bd9/submission/proof.md). We use their last-compression observation. The key step is to expand the **sum times its resolvent** by all choices of which setting to remove, before applying a scalar convexity inequality. This gives a closed recursion with no derivatives on the matrix side.

## 1. Statement

For $k,n\ge2$ let $P_{a|i}$ be the outcome projections of $k$ projective measurements with $n$ outcomes each on a nonzero finite-dimensional complex Hilbert space of dimension $d$. Zero and unequal ranks are allowed. Put
$$
 \mu_j(t)=(1-\partial_t/n)^j t^n,\qquad
 g_j(t)=\mu_j'(t)/(n\mu_j(t)),\qquad
 \lambda_j=\max\{t\in\mathbb R:\mu_j(t)=0\}.
$$
Take each label $a_i$ independently and uniformly and write $P_i=P_{a_i|i}$, $S_A=\sum_{i\in A}P_i$, $S=S_{[k]}$. Then
$$
                 \boxed{\quad M=\max_{\mathbf a}\lambda_{\max}(S)\ \ge\ \lambda_k .\quad} \tag{1}
$$
In fact for $x>M$ one has $\mathbb E\,\operatorname{Tr}(xI-S)^{-1}/d\ge g_k(x)$. Equality in (1) occurs precisely for algebraically $k$-fold unbiased measurements, with no assertion that these exist at arbitrary parameters. Section 4 gives a weighted version. The requested universal inequality needs only Section 2.

## 2. Proof of the universal inequality

The recursion $\mu_{j+1}=\mu_j(1-g_j)$ implies that all roots are real and $\lambda_{j+1}>\lambda_j$. Indeed $g_j$ is the average of the inverse distances $1/(t-r)$ to the roots with multiplicities. It decreases from $+\infty$ to $-\infty$ between consecutive distinct roots, and from $+\infty$ to zero to their right. The equation $g_j=1$ provides one simple root in each such interval and one above all roots. Every multiple root loses one order. This proves the claims by induction from $\mu_0=t^n$ and gives $g_j(\lambda_{j+1})=1$.

For $j\ge1$ and $x>\lambda_j$, commuting $t\partial_t$ through $(1-\partial_t/n)^j$ gives
$$
 x\mu_j'(x)=n\mu_j(x)+\frac jn\mu_{j-1}'(x),
 \qquad x g_j(x)=1+\frac jn\,\frac{g_{j-1}(x)}{1-g_{j-1}(x)}.       \tag{2}
$$
For example the commutator of $t\partial_t$ with $1-\partial_t/n$ is $\partial_t/n$. This also follows by comparing coefficients.

Fix $x>M$ and write
$$
 F_A=\frac1d\,\mathbb E\operatorname{Tr}(xI-S_A)^{-1},\qquad h(c)=\frac c{1-c}.
$$
All resolvents exist and are positive since each partial selection can be extended by adding positive operators. For $i\in A$ put $R=(xI-S_{A\setminus\{i\}})^{-1}$. For each outcome $a$ let $V_a$ be an isometry onto its range from a space of dimension $\operatorname{rank} P_{a|i}$ and $C_a=V_a^*RV_a$. Empty ranges contribute no terms. We have
$$
 0\le C_a<I,\qquad
 V_a^*(xI-S_{A\setminus\{i\}}-V_a V_a^*)^{-1}V_a=h(C_a).              \tag{3}
$$
Indeed $R^{-1}-V_aV_a^*>0$ implies $\|R^{1/2}V_a\|<1$ by congruence. For the second identity multiply $(R^{-1}-V_aV_a^*)R V_a=V_a(I-C_a)$ by the two inverses.

Pool the eigenvalues of **all** $C_a$ at this setting, counting multiplicities, and average also over the independent labels of the remaining settings in $A$. For each fixed selection there are exactly $d$ such eigenvalues with sum $\operatorname{Tr}R$, by completeness. Their overall mean is $F_{A\setminus\{i\}}<1$. Thus ordinary Jensen for the strictly convex increasing $h$ on $[0,1)$ gives
$$
 \frac1d\mathbb E\operatorname{Tr}\big[P_i(xI-S_A)^{-1}\big]
   =\frac1{nd}\mathbb E_{\widehat i}\sum_a\operatorname{Tr}h(C_a)
   \ \ge\ \frac1n h(F_{A\setminus\{i\}}).
$$
Summing over $i$ and using $S_A(xI-S_A)^{-1}=x(xI-S_A)^{-1}-I$ gives
$$
            x F_A\ge1+\frac1n\sum_{i\in A}h(F_{A\setminus\{i\}}).       \tag{4}
$$
This is the exact comparison needed for (2). Start with $F_\varnothing=1/x=g_0(x)$. If $M<\lambda_k$, take $x=\lambda_k$ and use (4) up through size $k-1$ to get $F_A\ge g_{|A|}(x)$ there, since $h$ is increasing and the previous comparison values are below one. For any set of size $k-1$ we obtain $F_A\ge g_{k-1}(\lambda_k)=1$, contradicting the strict mean bound in (3) for the omitted setting. This proves (1). Now $x>M$ implies $x>\lambda_k$ and the same induction goes through size $k$, proving the resolvent assertion.

## 3. Equality

For completeness here are details of rigidity, using the interpolation and support-of-words argument from §§3–5 and 13 of the [proposers' note](https://github.com/DelicateNorman/measurement-selected-sums/blob/b7fdec0e17848dd32624649d7e24a223d0399bd9/submission/proof.md). The new step is that (4) permits propagation to **every** smaller selection without restrictions on $k,n$.

Suppose $M=\lambda_k$ and use $x=\lambda_k$. For any proper subset $A$ we have $S_A+(k-|A|)I/n\le xI$ by averaging extensions. Thus (4) holds up to size $k-1$. For the final addition (3) gives $C_a\le I$ by the same congruence, now with non-strict positivity. Each $F_A$ for $|A|=k-1$ equals one by the lower bound in (4) and this upper bound on every eigenvalue entering its mean. Every such final compression is therefore the identity. Recursively, if $F_A=g_{|A|}(x)$ for a nonempty proper set, equality must hold in every term in (4) and in each preceding comparison by strict increase of $h$. Strict convexity and positive probability of each label string imply that all the pooled eigenvalues for each removal agree. The result for all $j=|J|<k$, all outcomes and any fresh anchor $P=VV^*$ is
$$
                V^*(xI-S_J)^{-1}V=g_j(x)I.                            \tag{5}
$$
Take $j=1$ and $S_J=Q$. Expanding the resolvent of the projection $Q$ shows $PQP=P/n$ since $g_1(x)=1/x+1/(nx(x-1))$. Interchanging the settings and tracing gives equal rank $r=d/n$ throughout.

Recall that the algebraic identities for an anchor and $j$ other settings require
$$
  V^*\left(\sum_{\sigma\in\mathfrak S_j}P_{\sigma(1)}\cdots P_{\sigma(j)}\right)V
       =j!n^{-j}I                                                        \tag{6}
$$
for every choice, numbering these $j$ settings locally. The identity at order $k$ implies all smaller orders by summing over outcomes of removed settings and dividing by the number of possible positions.

We show inductively that every $j$-sum has characteristic polynomial $\mu_j^r$ and that (5) at this size holds as a rational identity in the spectral parameter. The determinant assertion at sizes zero and one is immediate. Suppose we have this assertion at size $j$ and all the lower identities. Then there are at most $j+1$ distinct eigenvalues of $S_J$ since $\mu_j$ has a zero of multiplicity at least $n-j$ when $j<n$. The list of distinct eigenvalues is common to all choices.

For $0\le \ell<j$ the matrices $V^*S_J^\ell V$ are known universal scalars. Indeed each word of length $\ell$ uses a proper subset of the settings. The sum of the words with support exactly $D$ is $\sum_{E\subseteq D}(-1)^{|D|-|E|}S_E^\ell$ with $S_E^0=I$. After compression these powers are known by expansion of the preceding rational identities at infinity. To interpolate on the common nodes we have the functions $1,t,\ldots,t^{j-1}$ and $1/(x-t)$ from (5). If there are $j+1$ nodes these are independent, as multiplying a vanishing combination by $x-t$ gives a polynomial of degree at most $j$ vanishing at all nodes, and evaluation at $x$ then eliminates the last coefficient. Fewer nodes need only the powers. Consequently every resolvent at this size compresses to a scalar independent of choices. Summing traces over anchor outcomes identifies this scalar as $g_j(z)$ by the characteristic polynomial. The compressed power of degree $j$ is now universal too. Removing the words of smaller support leaves precisely the permutation sum in (6), with its value fixed by averaging the outcomes independently. Finally
$$
 \det(zI-S_J-P)=\det(zI-S_J)\det(I-V^*(zI-S_J)^{-1}V)=\mu_{j+1}(z)^r,
$$
giving the next determinant assertion. This proves necessity.

Conversely (6) implies the same pair condition and common ranks. In the induction, the degree $j$ power now has universal compression directly by separating the words of smaller support and using (6). The powers through degree $j$ alone suffice for interpolation, so the same proof gives the determinant at size $k$ and hence equality.

## 4. Weighted extension

The inequality also holds with arbitrary positive weights $w_i$ multiplying the selected projections, replacing $\mu_k$ by
$$
                 \mu_{[k]}(t)=\prod_{i=1}^k(1-w_i\partial_t/n)t^n.
$$
It suffices that each independently selected projection has finite support with expectation $I/n$, without any orthogonality requirement on its possible values. The maximum is over joint choices in the support. For each subset take the corresponding product $\mu_A$ and $g_A=\mu'_A/(n\mu_A)$. The same interlacing proof applies at every addition by the positive weight. The commutator now gives
$$
                  xg_A=1+\frac1n\sum_{i\in A}
                       \frac{w_i g_{A\setminus\{i\}}}{1-w_i g_{A\setminus\{i\}}}.
$$
In (3) one has $w_i C_a<I$ and the compressed resolvent is $C_a(I-w_i C_a)^{-1}$. For a law with masses $p_a$ use weight $np_a/d$ on each eigenvalue of $C_a$. These weights sum to one and their conditional mean is $\operatorname{Tr}R/d$, both by the assumption on the expectation. Thus Jensen with $h(w_i c)$ gives (4) with the weighted right side from this display. At the largest root of $\mu_{[k]}$, every omitted setting $i$ has $w_i g_{[k]\setminus\{i\}}=1$, giving the same contradiction.

The selected-sum bound divided by $k$ is an upper bound on an individual tuple's generalized compatibility visibility. A lower bound on that upper bound alone does not yield a universal visibility lower bound. Nor do these arguments decide whether a nonbinary fourfold unbiased tuple exists.
