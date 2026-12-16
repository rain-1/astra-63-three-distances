#set document(title: "An infinite hierarchy of distance reconstruction", date: none)
#let ink = rgb("#122937")
#let teal = rgb("#006854")
#let clay = rgb("#a44323")
#let pale = rgb("#eaf4f0")
#let linegray = rgb("#b9cbd0")
#let sans = "Noto Sans"
#let small(body) = text(font:sans, size:8.8pt, fill:rgb("#405c68"), body)
#let tag(body) = text(font:sans, size:8.4pt, weight:700, fill:teal, body)
#let call(body) = block(width:100%, inset:10pt, fill:pale,radius:3pt,body)
#let title(body) = block(above:0pt,below:12pt,text(size:21pt,weight:700,body))
#let sub(body) = block(above:14pt,below:7pt,text(fill:teal,font:sans,size:11pt,weight:700,body))
#let thin = 0.55pt+linegray
#set page(paper:"a4", margin:(x:19mm,top:23mm,bottom:22mm),
  header:[#tag[CODING THEORY    /    DISTANCE GRAPHS] #h(1fr) #small[Research draft  ·  16 December 2026] #v(-1pt) #line(length:100%,stroke:thin)],
  footer:[#line(length:100%,stroke:thin) #v(-1pt) #small[An infinite hierarchy of distance reconstruction]#h(1fr)#tag[#context counter(page).display("01 / 01",both:true)]])
#set text(font:"Libertinus Serif",size:11.8pt,fill:ink,lang:"en")
#set par(justify:false,leading:0.64em,spacing:0.91em)
#show math.equation.where(block:true): set block(above:7pt,below:7pt)
#show table.cell.where(y:0):set text(fill:white,weight:700)
#show table: set text(font:sans,size:9.2pt)
#set table(inset:6pt,fill:(_,y)=>if y==0 {ink} else if calc.odd(y) {pale},stroke:none,align:center+horizon)
#let FF=math.bb("F")
#let NN=math.cal("N")
#let inv = math.op("inv")
#let grids(b,neighbors) = grid(columns:(11pt,)*8,rows:(11pt,)*8,gutter:1.6pt,
  ..range(64).map(i=>{
    let x=calc.rem(i,8)
    let y=calc.quo(i,8)
    let v=(x,y)
    let name=if v==(0,0) {"O"} else if v==(0,1) {"U"} else if v==(b,0) {"V"} else {""}
    let tone=if name!="" {ink} else if neighbors.contains(v) {clay} else {rgb("#cbddd9")}
    rect(width:11pt,height:11pt,radius:2pt,fill:tone,inset:0pt,align(center+horizon,text(font:sans,size:7pt,fill:white,weight:700,name)))
  }))
#text(size:24pt,weight:700)[An infinite hierarchy of\ distance reconstruction]
#v(4pt)
How many of the shortest distances between codewords must we know to recover the whole metric? There is no universal cutoff, even for optimal two-dimensional linear codes with identical weight distributions and connected minimum-distance graphs.

#sub[Start with two codes that need three levels]
Both codes have parameters $[19,2,16]_8$. A message $(x,y)$ gives the linear combination of the two rows below. The only change is in the last column. In $FF_8$ use $w^3=w+1$. The bits of a digit are coefficients of $1,w,w^2$ from least significant to most significant.
#call[#grid(columns:(1fr,1fr),gutter:10pt,
  [#tag[CODE A] #v(3pt) #text(font:"DejaVu Sans Mono",size:11pt)[110011333555666777#text(fill:clay,weight:700)[2]\ 0011111111111111111]],
  [#tag[CODE B] #v(3pt) #text(font:"DejaVu Sans Mono",size:11pt)[110011333555666777#text(fill:clay,weight:700)[4]\ 0011111111111111111]])]
From any word the counts at distances $16,17,18,19$ are respectively $28,21,7,7$. Under identical message labels the sets of pairs at distances 16 and 17 agree exactly. The last two distances exchange roles on 448 unordered pairs.

#sub[An invariant that defeats every relabeling]
Choose $O,U,V$ with $O U=O V=17$ and $U V=18$, using juxtaposition for distance. Count how many words are at distance 16 from all three. *The answer is always four in A and always six in B.* In each code translation reduces this check to 21 unordered pairs $U,V$ with $O=(0,0)$. Page 3 gives a second proof independent of computation.
#block(width:100%,fill:pale,radius:4pt,inset:10pt)[
#grid(columns:(1fr,1fr),gutter:15pt,
  grid(columns:(103pt,1fr),gutter:6pt,align:horizon,
    grids(5,((1,7),(2,6),(3,4),(6,2))),
    [#tag[CODE A] \ #small[$V=(5,0)$] \ #text(fill:clay,size:22pt,weight:700)[4] \ #small[common neighbors]]),
  grid(columns:(103pt,1fr),gutter:6pt,align:horizon,
    grids(7,((2,6),(2,7),(3,5),(5,6),(5,7),(6,3))),
    [#tag[CODE B] \ #small[$V=(7,0)$] \ #text(fill:clay,size:22pt,weight:700)[6] \ #small[common neighbors]]))]
#small[Each square represents one message. The column is $x$ and the row is $y$, numbered 0 to 7 from the upper left. Both pictures use $U=(0,1)$. Orange squares mark the common neighbors.]
An isometry would preserve this count, so none exists. Once the pairs at distance 18 are marked as well, every remaining distinct pair must be at distance 19. This is the third level.
#pagebreak()
#title[The hierarchy theorem]
For fixed length, alphabet and size, call a code *optimal* if its minimum Hamming distance is as large as possible. A level specifies the set of all unordered pairs at a given distance. The first $r$ levels record the $r$ smallest positive distances that occur, each with its own label. We also supply the weight distribution. For the main construction these distances are consecutive integers starting at $d$. An isometry is any bijection of words preserving all distances.

#call[*Theorem 1.* For each $r>=1$ there are two linear codes over the same field, of the same length and dimension two, optimal even among nonlinear codes of their size. They have identical weight distributions, connected minimum-distance graphs and identical first $r$ levels under a common labeling. They admit no isometry. All $r+2$ distances from $d$ to $n$ occur, so the first $r+1$ levels suffice.

Among such pairs of optimal dimension-two linear codes with the same weight distribution, the least alphabet size is $q_r$, and the least length is $r(q_r+1)+1$. Here $q_1=7$, $q_2=8$, and for $r>=3$, $q_r$ is the least prime power at least $(r+1)(r+2)/2$.]

#table(columns:(1.4fr,1fr,1fr,1fr,1fr,1fr,1fr),
 [Levels needed],[2],[3],[4],[5],[6],[7],
 [Alphabet],[7],[8],[11],[16],[23],[29],
 [Length],[9],[19],[37],[69],[121],[181],
 [Distance],[7],[16],[33],[64],[115],[174])

#sub[Why a line direction is a distance label]
Use the $q^2$ points $(x,y)$ of the affine plane as messages. For each finite slope $t$ pick $m_t$ copies of the coordinate $y-t x$. Pick $m_infinity$ copies of $x$. A nonzero difference is killed by precisely the form indexed by its slope. Thus its weight is $n-m_t$, with $n=sum_t m_t$. Repeated coordinates are deliberate. The resulting codes are nonprojective.

Put $h=max_t m_t$, $d=n-h$ and $delta_t=h-m_t$. The weight on slope $t$ is $d+delta_t$, attained by $q-1$ differences from each vertex. We specify the deficits $delta_t$, taking unspecified deficits to be zero. Two zero-deficit directions already make the minimum graph connected because their lines span the message plane.

#sub[The optimality certificate]
In one coordinate of any $q^2$-word code, the fraction of distinct ordered pairs that agree is at least $1/(q+1)$ by balancing the $q$ symbol counts. Thus the minimum distance is at most the floor of the average bound $n q/(q+1)$, or $n-ceil(n/(q+1))$. Whenever $sum_t delta_t<=q$ we have $n=h(q+1)-sum_t delta_t$ and attain the bound. This is the elementary Plotkin averaging argument.
#pagebreak()
#title[The construction at every depth]
Use $q=q_r$, $h=r+1$ and total deficit $q$. Then $n=r(q+1)+1$ and $d=r q$. In every case the deficits run from 0 through $r+1$, with at least two directions at zero. Only the assignments of $r$ and $r+1$ change. Thus the first $r$ levels agree, and after revealing level $r+1$ the only remaining distance is $n$.

#sub[A useful fact about three directions]
If one distance marks exactly three directions, its largest cliques are the lines in those directions for $q>4$. Indeed, a point off a line can join at most two points of it. A clique containing no three collinear points has size at most four by looking from one point. Disjoint lines recover the parallel classes.

For directions $infinity,0,1$, permutations of the three classes can be undone by invertible linear maps on messages inducing $t mapsto 1/t$ and $t mapsto 1-t$. Once the classes are fixed, translate to fix zero. The map now has form $(x,y) mapsto (f(x),g(y))$ because it preserves the horizontal and vertical partitions. The diagonal gives $f=g$ and all its parallels give $f(x+b)=f(x)+f(b)$. Over a prime field this is just common scaling.

#sub[The first three cases]
*$r=1$.* Over $FF_7$, give $infinity,0,1$ deficit zero. Give two more directions deficit 2 and all others deficit 1. Use $2,4$ in A and $2,3$ in B. The slope transformations above give two orbits ${2,4,6}$ and ${3,5}$ on the remaining directions. The two choices cannot be related since the first lies in one orbit and the second meets both.

*$r=2$.* On page 1 the slopes $infinity,0,1$ have deficit 1. Directions $w,w^2$ have deficits 2 and 3, interchanged in B. An isometry would send $w$ to $w^2$ and vice versa. Normalize the three classes as above by a slope transformation $T$ over $FF_2$ on the target. Then $f(w x)=T(w^2)f(x)$. Applying this twice gives $f(w^2 x)=T(w^4)f(x)$ since $T$ commutes with squaring. But the second slope requires $T(w)f(x)$. This is impossible.

*$r=3$.* Over $FF_11$, give $infinity,0$ deficit 1 and $1$ deficit 2. Swap deficits 3 and 4 on $2,3$. The union of the deficit-1 and deficit-2 relations marks the three directions $infinity,0,1$. Its permissible slope maps fix 1 and preserve the unordered pair $0,infinity$, so are the identity or inversion. Neither swaps 2 and 3.

#sub[All $r>=4$]
Give slopes $0,infinity$ deficits 2 and 3. Put the last two deficits $r,r+1$ on slopes $1,g$ in opposite orders, where $g$ generates the multiplicative field group. Use each deficit $4,dots,r-1$ once, then deficit 1 on $1+q-(r+1)(r+2)/2$ further directions.

A putative isometry fixing zero preserves both axes separately. It must have form $(f(x),b(y))$. Slope $1$ going to $g$ gives $b(y+c)-b(y)=g(f(x+c)-f(x))$ for every $x,y,c$. Thus $b=g f$ and $f$ is additive. Slope $g$ going to 1 forces $f(g x)=g^(-1) f(x)$. The map $f/f(1)$ then applies $g mapsto g^(-1)$ to polynomials in $g$ over the prime field. It is a field automorphism. For $q=p^a$ this would give $p^i equiv -1 mod (q-1)$ for $0<=i<a$, impossible since $p^(a-1)+1<q-1$.
#pagebreak()
#title[Why no shorter pair can work]
#sub[The number of available deficits]
Suppose two distance-optimal linear codes of dimension two over the same field have the same length and weight distribution, agree on the first $r$ levels and are nonisometric. There must be at least two distinct weights beyond those levels. Otherwise the remaining pairs all have the same known distance. Thus at least $r+2$ distinct positive weights must occur, even if there are gaps between them.

The distance optimum at length $n>=2$ is $n-ceil(n/(q+1))$. The averaging argument on page 2 gives the upper bound. Distributing the $n$ copies as evenly as possible among the $q+1$ directions attains it. At least two distinct forms occur, giving dimension two.

Any nonzero column of a dimension-two generator matrix is a scalar multiple of one of our forms. Allow $z$ all-zero columns. Then $h=max_t m_t$ and $d=n-z-h$. Optimality gives
$ z+h = ceil(n/(q+1)), quad sum_t delta_t = (q+1)ceil(n/(q+1))-n-q z. $
The right side is at most $q-q z$. Even one zero column would force all deficits to vanish. Thus $z=0$, and the two codes have the same multiset of deficits because each direction accounts for $q-1$ words of its weight.
#call[The deficits include zero and at least $r+1$ distinct positive integers. Their sum is at least the sum of the first $r+1$ positive integers. Also $h>=r+1$, so
$ q >= sum_(j=1)^(r+1) j = (r+1)(r+2)/2, quad n>= r(q+1)+1. $]

#sub[The shortest two depths]
Invertible linear transformations act transitively on ordered triples of distinct directions. Indeed a choice of two axes and the diagonal fixes a projective frame. On any four directions we can interchange two disjoint pairs at once. Put one pair at zero and infinity and the other at $a,b$. Use $t mapsto a b/t$.

For $r=1$, if $q<=5$, at most three positive-deficit directions give no ambiguity by triple transitivity. Four such directions require $q=5$ and deficits $1,1,1,2$. Any two four-sets here can be matched by mapping their complementary pairs. Double transpositions then place the distinguished direction as desired.

For $r=2$, with $q<=7$ at most three exceptional directions are again harmless. The only remaining case is $q=7$ with $1,1,2,3$. The level of deficit 1 and the union of the two hidden levels each give two directions. Their parallel classes are determined by the cliques as on page 3. An isomorphism either respects the hidden labels or interchanges them. In the latter case a double transposition on the target corrects that exchange and swaps the two deficit-1 directions. Either gives a full isometry, a contradiction.

Since field sizes are prime powers, this leaves exactly the lower bounds $q_r$ on page 2. Page 3 attains both minima simultaneously. #h(1fr) $square$
#pagebreak()
#title[Many completions of one observation]
The ambiguity is much larger than a single pair. Even if every automorphism of the observed relations preserves every true distance, there can still be different completions. The question of automorphisms concerns symmetries of a fixed metric. Reconstruction also requires uniqueness among different metrics.

#call[*Theorem 2.* Fix $r>=2$. Let $p>=11$ be prime, $c=2+r(r-1)/2$, and $b=floor((p-c)/(2r+1))>=1$. There are at least $binom(2b,b)$ pairwise nonisometric optimal codes with just one common set of first $r$ levels and the same weight distribution. Their common observation and every full metric have precisely the same automorphisms.]

#sub[Fixing a frame]
Set $h=r+1$. Mark slopes $infinity,0,1$ with deficit 1. The six possible slope maps preserving this triple come from $t mapsto 1/t$ and $t mapsto 1-t$ as on page 3. The orbit of 3 is
$ {3,1/3,-2,-1/2,3/2,2/3}. $
These six elements are distinct for every prime $p>=11$. Reserve a set $T$ of $2b$ slopes containing 3 and no other element of that orbit. Its other members must avoid the marked triple. This is possible since $2b-1<=p-8$. On unused directions assign each deficit $2,dots,r-1$ once.

#sub[Making the choices]
Give any $b$ elements of $T$ deficit $r$, and its remaining elements deficit $r+1$. Leave all other deficits zero. The total is $s=c+(2r+1)b<=p$, so the codes are optimal of length $(r+1)(p+1)-s$. There are $p-r-2b>=2$ zero-deficit directions. Every choice yields the same first $r$ levels. The graph of minimum distances is connected.

Any isomorphism of the observations preserves the marked triple because the deficit-1 level is visible. By page 3 it acts on directions by one of the six maps. It must preserve $T$, the set of unobserved directions, hence it fixes 3. Only the identity slope map does. This leaves exactly translations and common scalar multiplication, of order $p^2(p-1)$. All preserve every direction. Two different assignments of the final labels are consequently nonisometric. #h(1fr) $square$

#table(columns:(1fr,1fr,1fr,1fr,1.8fr),
 [Levels seen],[Alphabet],[Length],[Distance],[Completions],
 [2],[11],[28],[25],[2],
 [2],[31],[68],[65],[252],
 [2],[101],[208],[205],[35,345,263,800])
#small[The numbers count this construction. The last is a binomial coefficient, without enumeration. At fixed depth the bound grows exponentially in the alphabet size, since the central binomial coefficient is at least $4^b/(2b+1)$.]
#pagebreak()
#title[A fixed binary alphabet]
#call[*Theorem 3.* For every $r>=2$ there is a pair of binary linear codes, optimal among binary linear codes of the same length and dimension, with identical first $r$ attained distance levels, equal weight distributions and connected minimum-distance graphs. The next attained level suffices and the two metrics are nonisometric. These distances have gaps.]

#sub[Start over a field of characteristic two]
Let $h=r+1$ and $S=r_0+h(h+1)/2$, with $r_0=2$ for $r=2$ and zero otherwise. Take $q=2^m>S$, with $m>=3$. Choose $m$ sufficiently large as specified below. For $r=2$ use the deficit-1 triple from page 3. Swap deficits 2 and 3 on $g,g^2$ for a generator $g$ of $FF_q^*$. The same argument works since $g^4!=g$. For $r>=3$ assign deficits 1 and 2 to $0,infinity$. Swap $r,r+1$ on $1,g$ and use each deficit $3,dots,r-1$ once. The final argument on page 3 applies. Unspecified deficits are zero. At least two directions have deficit zero.

#sub[Replace a symbol by a binary block]
Map one field symbol to the list of all $q-1$ nonzero binary linear functionals evaluated on it. Distinct symbols differ on exactly $q/2$ bits. Thus all distances are multiplied by the same factor and the message bijection preserves the entire comparison. The binary parameters are
$ N=(q-1)(h(q+1)-S), quad K=2m, quad D=(q/2)(h q-S). $

#sub[A linear optimality proof]
The binary Griesmer bound is $G(K,D)=sum_(i=0)^(K-1) ceil(D/2^i)$. To see it, take a word of minimum weight $D$, delete its support and project the code. Two representatives differing by this word have complementary bits on the support. Any nonzero coset has at least $ceil(D/2)$ ones outside it. The kernel has dimension one and induction proves the bound.

Write $s_2(S)$ for the number of ones in the binary expansion and $nu_2(S)$ for the exponent of 2 dividing $S$. Since $D=h 2^(2m-1)-S 2^(m-1)$, summing floors of the subtracted part gives
$ N-G(K,D)=S-s_2(S), quad G(K,D+1)-G(K,D)=m+nu_2(S). $
Indeed the floors sum to $S q-s_2(S)$ by adding the contributions of individual bits. The increment counts the powers of two dividing $D$, including 1. Thus $m+nu_2(S)>S-s_2(S)$ excludes even a one-bit improvement. Choosing $m>=S$ always suffices.

#small[For $r=2$ take $m=5$. The binary codes have parameters $[2821,10,1408]_2$ and distances 1408, 1424, 1440 and 1456. The first two attained levels agree and the third separates the pair. For $r=3$, $m=8$ gives $[259590,16,129792]_2$.]
#pagebreak()
#title[When a partial symmetry also fails]
In the length-19 example both full metrics have 1,344 automorphisms. So does the common structure given by the first two levels. These counts, checked independently with nauty, mean every symmetry of that partial structure already preserves every distance in each code. Nevertheless, two different metrics fit those same observations.

#call[*Proposition 4.* At every depth $r>=2$ we can also arrange for a permutation that preserves the first $r$ labels of a single optimal code while changing some longer distances. That observation also admits a second, nonisometric optimal code with the same weight distribution.]

#sub[A 121-word example]
Use $p=11$ and $h=3$ in the direction construction. Give $0,1,infinity$ deficit 1, and use the following deficits elsewhere. The marked triple is visible at distance 23.
#table(columns:(1.6fr,1fr,1fr,1fr,1.4fr),
 [Slope],[3],[4],[10],[Remaining],
 [A deficit],[2],[3],[3],[0],
 [B deficit],[3],[3],[2],[0])
The total deficit is 11, hence these codes are optimal with parameters $[25,2,22]_(11)$. Exchanging message coordinates in A sends slope $t$ to $1/t$. It preserves distances 22 and 23, but the word at $(1,3)$, of weight 24, goes to $(3,1)$ of weight 25.

No isometry from A to B exists. To map the distance-24 relation it would have to send slope 3 to 10 while preserving the marked triple. But $10=-1$ has an orbit of size three, and 3 has an orbit of size six.

#sub[The general construction]
Take a prime $p>=(r+1)^2+2$ and $h=r+1$. Mark $0,1,infinity$ with deficit 1. On $3,1/3,-1$, assign deficits $r,r+1,r+1$ in A and $r+1,r+1,r$ in B. For every $j=2,dots,r-1$ use one additional unused inverse pair $t,1/t$ with deficit $j$. All other deficits are zero. There are enough pairs because the only fixed directions of inversion are $1,-1$, and the six named directions are closed under inversion.

The sum of deficits is $3+r+2(r+1)+2 sum_(j=2)^(r-1) j=(r+1)^2+2<=p$. The codes are optimal, with at least two minimum directions. The marked triple again forces an isometry to act on slopes by one of the six transformations from page 3. The orbit of $-1$ is $-1,2,1/2$, excluding 3. Inversion still preserves every observed relation and changes the weight on slope 3 in A. #h(1fr) $square$
#pagebreak()
#title[Checks, scope and sources]
#set par(leading:0.56em,spacing:0.75em)
#sub[What is being minimized?]
Theorem 1 minimizes the alphabet size and length for pairs of optimal linear codes of dimension two over the same field, with equal length and weight distribution. We compare *word metrics*, allowing arbitrary bijections.

For the examples over $FF_q$, optimal distance is proved against all codes with that length, alphabet and number of words. For the binary concatenations, the comparison is with linear codes. The construction uses repeated generator directions. A hierarchy for projective codes, where no two nonzero columns may be proportional, remains a separate question here.

#sub[Small checks independent of the general proof]
#table(columns:(1.45fr,1fr,1fr,1fr),
 [Parameters],[Words],[Agreed levels],[First split],
 [$[9,2,7]_7$],[49],[1],[2],
 [$[19,2,16]_8$],[64],[2],[3],
 [$[37,2,33]_(11)$],[121],[3],[4],
 [$[69,2,64]_(16)$],[256],[4],[5])
In #raw("aut.py") each distance has its own colored copy of the word set. Edges link pairs at that distance, and corresponding words across copies. This forces one common permutation. The table reports the first level at which nauty rejects isomorphism.

#raw("tiny.py") reads only the page 1 coefficients, enumerates all 2,016 pairs and checks the triangle test at all 64 centers. The two codes each have 896 pairs at distance 16 and 672 at distance 17. There are 224 pairs in each of the other two classes.

*A hand check.* Translate $O$ to zero. The two sides of length 17 use distinct directions from $infinity,0,1$. After ordering these directions as listed and scaling $U$ to its first nonzero coordinate 1, the slope of $U V$ fixes $V$ uniquely. These are all the cases. Each entry below gives $(U,V)$ followed by the number of common neighbors at distance 16.
#table(columns:(1fr,1.6fr,1.6fr),
 [Directions], [Code A], [Code B],
 [$infinity,0$], [$((0,1),(5,0))$ · 4], [$((0,1),(7,0))$ · 6],
 [$infinity,1$], [$((0,1),(6,6))$ · 4], [$((0,1),(2,2))$ · 6],
 [$0,1$], [$((1,0),(7,7))$ · 4], [$((1,0),(3,3))$ · 6])

#sub[Reproducibility]
Run #raw("bash replay.sh") for the standard-library checks or #raw("bash replay.sh --nauty") to include the graph computations. Use #raw("python3 make.py 3") to generate the opening matrices. The uniform proofs are independent of these computations.

#sub[Related work]
#small[Previous research established reconstruction results for certain perfect codes. This note investigates arbitrary depth and the costs of hiding distances. The basic counting and residual bounds are classical. This draft has not been externally reviewed and makes no claim of priority.]
#let ref(url,body)=block(above:6pt,below:3pt,link(url,text(font:sans,size:9.2pt,fill:teal,body)))
#ref("https://arxiv.org/abs/0810.5633")[1   Mogilnykh, Östergård, Pottonen & Solov’eva · Reconstruction of extended perfect binary codes]
#ref("https://arxiv.org/abs/1502.07379")[2   Bellini, Guerrini, Meneghetti & Sala · On the Griesmer bound for nonlinear codes]
#ref("https://cse.buffalo.edu/faculty/atri/courses/coding-theory/book/prev-ver/web-coding-book-Jul-27-2018.pdf")[3   Guruswami, Rudra & Sudan · Essential Coding Theory, Theorem 4.4.1, Plotkin bound]
#ref("https://github.com/rain-1/astra-63-three-distances/tree/019add2ab43f879dd1d5e7d9cb5bb964d8378247/hidden-symmetry")[4   Hidden symmetry in optimal codes over GF(8) · Earlier examples and computations]
