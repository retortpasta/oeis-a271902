# A radial solution of two-dimensional Rule 427

Yusuke Saito · 10 December 2026 · AI-assisted with OpenAI Codex · Unrefereed research note

[OEIS A271902](https://oeis.org/A271902) · [Paper](paper/main.pdf) · [LaTeX source](paper/main.tex) · [Verification program](verify.py) · [Collection](https://github.com/retortpasta/integer-sequence-proofs)

**日本語要約**　2次元セル・オートマトン規則427の全時刻の配置と、活性セル数の最小準周期12を決定。観測範囲内の活性割合は偶数時刻で7/24、奇数時刻で19/24に収束。

## Question and result

[OEIS A271902](https://oeis.org/A271902) gives the counts of active cells in the square $[-n,n]^2$ at time $n$, starting with just the origin active. [A271904](https://oeis.org/A271904) gives their partial sums. We prove both empirical generating functions by describing **every cell** at every time. The square matters because the infinite background alternates.

Number the bits of 427 starting at zero from the right. For a cell with current bit $b$ and $k$ active orthogonal neighbors, the new value is bit $b+2k$. This is the convention in the entries. It gives one if $k=0$, the old bit $b$ if $1\le k\le3$, and $1-b$ if $k=4$.

**Theorem.** Write $r=|i|+|j|$ for the distance of $(i,j)$ from the origin. If $r>n$, its bit is $n\bmod2$. Otherwise start with $W_{r-4n}$, where $W$ has period 12 and $W_0$ through $W_{11}$ read

$$
001111101010.
$$

Flip this bit in exactly the following cases.

- If $n\equiv0\pmod4$, flip the two outermost radii $n-1,n$ that are nonnegative.
- If $n\equiv3\pmod4$, flip radius $n$.

In particular the active fraction of the square tends to $7/24$ at even times and $19/24$ at odd times.

## Why the pattern persists

If values depend only on $r$, all neighbors away from the origin have radius $r-1$ or $r+1$, with both represented. If those two values disagree the rule retains the middle value, regardless of the split between the two radii. Thus the radial update on three consecutive bits is

$$
f(a,b,c)=
\begin{cases}
1 & a=c=0,\\
1-b & a=c=1,\\
b & a\ne c.
\end{cases}
$$

At zero use the radius-one bit on both sides. Beyond the perturbed region a uniform bit becomes its complement. The first four radial words, read from the origin through radius $n$, are $1,10,111,0010$. They agree with the theorem.

For $n\ge3$ and $0\le r\le n-3$, the update uses the unmodified periodic word. At the origin this works since $W_{-1-4n}=W_{1-4n}$ for all three residues of $n$ modulo three. Direct substitution at the twelve residues gives

$$
f(W_{j-1},W_j,W_{j+1})=W_{j-4}.
$$

For the four remaining output radii $n-2$ through $n+1$, the input consists of the six bits from radius $n-3$ through $n+2$. Their indices in $W$ begin at $-3n-3$, so only the residue of $n$ modulo four matters. Applying $f$ to the four successive triples gives exactly the next prescribed boundary.

| $n\bmod4$ | Six input bits | Four output bits |
|---:|:---:|:---:|
| 0 | 011100 | 1010 |
| 1 | 101011 | 1111 |
| 2 | 111100 | 0010 |
| 3 | 001011 | 0111 |

This proves the assertion by induction.

## Counting and minimal period

Let $a_n$ count the active cells. The initial value is one. For $n\ge1$, the origin has weight one, each positive radius up to $n$ has weight $4r$, and $2n(n+1)$ cells of the square lie outside the diamond. The first flip rule adds $8n-4$ cells and the second removes $4n$. With brackets denoting indicator functions,

$$
\begin{aligned}
a_n={}& W_{-4n}+4\sum_{r=1}^n rW_{r-4n}+2n(n+1)(n\bmod 2)\\
&+(8n-4)[4\mid n]-4n[4\mid n+1].
\end{aligned}
$$

Since seven of the twelve bits are one, the sum with factor four is $7n^2/6+O(n)$, giving the two densities. More precisely, on each class of $n$ modulo 12 this sum is a polynomial of degree at most two, by summing the arithmetic progressions in each class of $r$. Thus $(1-x^{12})^3\sum_{n\ge0}a_nx^n$ is a polynomial of degree at most 36, allowing the exceptional initial value.

Define

$$
\begin{aligned}
P(x)&=1+6x+18x^2+44x^3+61x^4+96x^5+88x^6\\
&\quad+68x^7+7x^8+26x^9+6x^{10}-5x^{12},\\
D(x)&=(1-x)^3(1+x)^3(1+x^2)^2(1+x+x^2).
\end{aligned}
$$

The candidate $P/D$ also has this degree bound after multiplication by $(1-x^{12})^3$ since $D$ divides that multiplier and $\deg P=\deg D$. The [integer check](verify.py) multiplies the first 37 counts by $D$ and obtains $P$ modulo $x^{37}$. The bound proves the full identity. Partial sums have generating function $P/((1-x)D)$.

The remainders of $P$ modulo $1-x,1+x,1+x^2,1+x+x^2$ are respectively $416,-64,16x-48,20x+33$. In particular the primitive third- and fourth-root poles cannot cancel. Any eventual quasiperiod must be divisible by three and four because a sequence with polynomial pieces modulo $m$ can have poles only at $m$-th roots of unity. The least quasiperiod is therefore 12.

## Scope and sources

Robert Price introduced the two entries on 20 April 2016. Colin Barker recorded the empirical generating functions on 21 April 2016. Searches on 10 December 2026 by identifiers and Rule 427 growth terminology, including GitHub issues, pull requests and Left to Solve, found no earlier proof of these formulas. Priority remains unverified. The theorem uses the stated seed and counting window.

Run `python3 -I -B verify.py` with assertions enabled to check the finite identities and compare the cell formula against direct two-dimensional evolution through time 40.
