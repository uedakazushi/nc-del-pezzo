# 研究ノート：次数1・2のnc del Pezzo n-fold

2026-12-01（JST） / v0.53。証明本文は [四稿の依存表](paper_dependencies.md) が指定する担当原稿、一次資料の位置は [文献と依存](literature.md)。この文書は現在有効な知識と障害を整理する。以下の定理ラベルは維持し、モジュライをI、通常KuをII、貼合せをIII、shadowの高次比較をIVの正本で参照する。

## 1. 形式局所環と数値

`n≥2`, `r=n−1` とする。通常のdel Pezzoモジュライの次元は

\[
b_{n,1}=\binom{n+3}{4}+\binom{n+5}{6}-n^2,
\qquad b_{n,2}=\binom{n+4}{4}-(n+1)^2.
\]

全Abel Artin変形の同型類関手は、次数1で `C[[t,D]]`、次数2で `C[[t,p]]/(Plücker)`。主原稿 `thm:abel-formal-ring` に証明があり、量子化比較の適用条件とArtin試験環への自然性を点検した。形式証明器による検証ではない。

| n | 次数1の形式次元＝接空間次元 | 次数2の形式次元 | 次数2の接空間次元 |
|---:|---:|---:|---:|
| 2 | 10 | 9 | 9 |
| 3 | 37 | 24 | 25 |
| 4 | 107 | 52 | 55 |
| 5 | 260 | 99 | 105 |

次数2の差は `(n−1)(n−2)/2`。`n=3` は一つのPlücker二次式で定まる24次元の形式超曲面、接空間25次元。一般には正規・Cohen–Macaulay整域であり、可換点で形式分枝は一つ。

具体的な障害方向は `Q=e_0∧e_1+e_2∧e_3`（`n≥3`）。`q_{0123}(Q)=1` であり、二次への延長が存在しない。`P=εQ+ε²R` のPlücker式の `ε²` 係数は `q(Q)` なので、二次補正も通常の変形も救済しない。

## 2. 全Abel変形と表示の区別

`Ext^q(O(aH),O(bH))=0` は `a≤b`, `q>0` に対してKodaira消滅から従う。DDL Theorem 4.5が必要とするのはこの有向側の消滅であり、曲面の負の捻りの `H²` は消えない。

各線対象は一意な同型類として持ち上がるため、全変形は平坦なsection Z-代数で表せる。DDLのこの定理だけでは、通常の一つの次数シフトによる周期化や重み付きAS包絡は出ない。一方、本稿の具体量子化の全Artin普遍性を加えると、全ての変形について通常の非負次数付き中心超曲面表示が存在する（`cor:all-artin-weighted-hypersurface-presentation`）。さらに第17項の有限型同時中心商は、可換点の通常変形slice上で同じ全framed Artin変形を分類する（`thm:simultaneous-central-all-artin`）。表示自体を追加標識にはしない。全同値のgraded持上げには、第4項のHH¹剛性と飽和性を用いる。

構造対象の標識忘却は、自然同型類で切断したframed 1群oidでは同値になる。全Abel同値はOの一意な持上げを保ち、標識同型の差はスカラー自然同型で吸収できる。標識を忘れた未切断2群oidにはスカラー自然変換が残る。一方、O標識を保つ自然自己同型は恒等だけである。

全形式環は、compact生成・相対smooth proper性・Serre公式・反標準豊富性・飽和性を持ち上げた `thm:all-artin-are-nc-dp` によって、定義したMと重み付き超曲面部分問題のArtin完成に同定される。さらに第4項の全点Abel変形比較と混合同値層により、全可換locusを含むMの開部分Uが同じ有限型中心商族で表される。Mの全対象がこの表示を持つという大域的主張はしていない。

## 3. 任意基底上の量子化で確定したこと

Poissonパラメータのイデアル `J` が冪零なら、固定したKontsevichグラフ公式は有限和となる。中心元 `Ω=U_π(F)` を取り、`F` がzに関してmonic二次であることから、各次数で

\[
S_{R,\ell}=(\Omega\star S_{R,\ell-m})\oplus W_{R,\ell},
\quad W_R=\langle z\text{の指数が0または1の単項式}\rangle_R
\]

を得る。証明は除法の商写像と `1+K` の有限幾何級数による。`R`の被約性・整域性・平坦な基底変更を仮定しない。

中心的な一次Casimirは両次数とも `n−1` 個。活性な三変数の重みは次数1で `(1,2,3)`、次数2で `(1,1,2)`。次数2の中心変数を `n−2` 個と数えてはならない。

正規形の変換群はambient変数に線型に作用する。KontsevichのGL同変性により中心商も同変。中央の次数スカラー `αλ(a)=λ^{deg a}a` は、右加群上の

\[
M\otimes_{B,\alpha_\lambda}B\longrightarrow M,
\qquad m\otimes a\longmapsto\lambda^{\deg m}ma
\]

で整合的に恒等化される。この同型はOの標識を保ち、群の乗法と両立するので、`~G`-torsorが大域的に存在しなくても `G=~G/Gm` 商へ圏の形式族を降下できる。次数付き代数そのものを同じように降下したとは主張しない。

`QGr(B)` の任意係数変更は、R′作用付き対象とGabriel商の両立から確認した。Abel平坦性はinjective/coflat判定による。可換還元で重み付き商が通常のスキームと一致することには、超曲面がambientの安定化群非自明な部分を避ける補題を使う。

平方零係数では `U₂(F,π)=0`：π頂点の二本の辺を受けられるのがF頂点だけであり、多重辺は禁止される。従って `Ω=F`、積の一次補正は `π/2`、純Poisson方向に余分な一次可換変形は混入しない。

この具体的量子化Qは全framed Abel Artin変形の同型類を自然に分類する（`thm:concrete-quantization-all-artin`）。証明の要点は、一次commutatorの完全列 `0→H¹(T_X)→T Def^O_X→H⁰(∧²T_X)→0` 上で接写像が同型になることと、既知の自然な比較を合成すると同じ完備Noether局所環の自己写像になることである。余接空間で同型の自己写像は随伴次数環・各Artin商・完備環の順に同型になるため、Plücker錐の特異点でも使える。異なる二つの形式空間の接空間だけを比較する議論ではない。

従って通常の次数付き中心超曲面表示が全Artin同型類について存在し、相対augmentation Ext条件も付随する。Qが既知の比較の逆そのものと一致する必要はなく、両者は形式座標の自己同型だけ異なり得る。full groupoidへの強化はHH¹剛性、相対Serre性は第8項の議論による。第11項の特別な族では補助次数による有限性を証明してから特殊化し、第13項では次数2の一般楕円型topを有限開集合上で別に構成する。第17項の全方向族は、同じ有限表示ambientの形式中心を有限線型方程式によって代数化し、その中心商の全Artin普遍性も証明する。固定したグラフ量子化とpotential表示の全高次項を同じ座標で同一視することや、一般の形式級数への値1の代入は行わない。

## 4. 全O同値と反標準環

Artin近傍では、`HH¹_Ab(QCoh X)=H⁰(T_X)⊕H¹(O_X)=0` により、特殊ファイバーで恒等に自然同型な全Abel自己同値は恒等に自然同型である。Oを保たない自己同値にも適用できる。Lowen–Van den Berghのinjective線型圏比較を使い、小拡大上の差を内部導分にする証明が `lem:abel-infinitesimal-aut-rigidity` にある。

全O同値Fと二つの次数シフトs,s′について、`(s′)^{-1}FsF^{-1}` は特殊ファイバーで恒等となるから `Fs≅s′F`。intertwinerの選択差はR×、次数mでλ^mとなる。豊富性と飽和性から `Eq^O(QGr B,QGr B′)=Isom_gr(B,B′)/R×` を得る（`prop:artin-full-graded-recognition`）。graph量子化表示には第8項が全仮定を供給する。この認識は普遍中心条件やSerre公式を使わない。

Serre関手から `H=S^{-1}[n]` を復元する。`(O,H)` の豊富性、section復元、`End(O)=C`、隣接Hom非零の条件下で、O保存全同値は反標準軌道環の次数付き同型を次数スカラーで割ったものになる。相対版ではHom・Serre・perfect性・基底変更・降下を仮定する。

AS-Gorenstein index `r=n−1` だけでは `S=(−r)[n]` を結論しない。Nakayama捻りが残り得る。相対的に `S=(−r)⊗L[n]` なら反標準環の第m成分は `B_{rm}⊗L^{-m}`。通常のVeroneseとの同一視にはこの捻りを追跡する。

重み付き環の全シフト列の豊富性から、r倍シフト列の豊富性を無条件には推論しない。例えば重み付き射影空間の残留安定化群はその推論を妨げる。本件のArtin族では自由な可換模型と有限Ore被覆を用いて別途証明する。有限型族では有限次数による生成検査とSerre消滅により、滑らかな可換点の有限開近傍で証明する。この議論は第18項の全独立方向族にも適用できる。

### 有限基底での全同値スキーム

第18項のsmooth proper開Vでは、反標準列の全Hom・飽和性・相対Serre・豊富性・基底変更が揃う。完全Abel同値は標準dg導来圏のcompact対象を保つので、Serre比較は `O(−ri)` の軌道上だけで行えばよい。全coherent対象をcompactと仮定する必要はない。整合的な反復から通常の `B^(r)` のgraded同型を得て、intertwinerの差は次数スカラーとなる（`thm:finite-anticanonical-isom`）。

右Noether環BのVeronese Rも右Noetherである。右ideal Iに対し剰余次数への射影を使うと `(IB)∩R=I`。R_+の有限右生成元は代数生成元になり、augmentationの有限syzygyから斉次関係式も有限個にできる（`lem:veronese-finite-presentation`）。生成元と逆向き生成元の像、関係式と逆写像条件を有限方程式として課すとIsom_grを表す。

Isomの座標環Aにおいて、次数1の同型行列と逆行列の成分は重み±1で、`1=Σu_ij v_ji`。これが強Z次数付けを与え、`Spec A→Spec A₀` はG_m-torsorになる。A₀は有限型であり、次数零部分の形成は任意基底変更に可換する。このため全同値層はV×V上アフィン有限表示である（`lem:graded-isom-affine-quotient`）。coherent tailsの降下は、有限個の射とcocycleを共通の高次数でstrictにしてgraded加群の忠実平坦降下に帰着する。

安定化群Gの単位切断eに沿う `e*Ω_(G/V)` は有限加群であり、可換点では既存のArtin剛性により零となる。その支持を除き、幾何ファイバー上の群平行移動を使うと、全同値スキームはquasi-finite unramifiedになる（`cor:finite-equivalence-unramified`）。幾何学的自己同値群は有限だが、基底上の射自体の有限性・flatness・étalenessは別である。例えばS=Spec k[t]上の群S⊔D(t)は、D(t)だけでZ/2の非自明元を加えるとaffine有限表示quasi-finite étaleだが有限でない。

### 全同値群oidの完成と可換零切断近傍のDM表示

全係数表示では `g₁=n²`, `g₂=(n+1)²` 個の座標自由度がある。可換点xで、全Artin classifying mapに沿って `Ĉ_V,x≅R_X[[u₁,…,u_g]]` となる。係数空間の横断sliceへの制限はR_X上同型であるため、環だけの積表示を三角な自己準同型で修正し、`lem:formal-endomorphism-inverse` を使う。次数2のPlücker特異性を接空間だけで無視していない。

固定した可換矢α:x→yの持上げは、同じframed変形を与える二つのパラメータと一意なframed矢である。従って完成は `R_X[[u_g,v_g]]`、sourceとtargetは各部分変数環の包含で、相対次元gのsmooth射になる（`thm:equivalence-source-formal-smooth`）。有限Aut(X)の別の元は固定αの完成へ混ざらない。座標作用群oidからの射もこの点でétaleである。

可換零切断Zは全同値でschemeとして保存される。幾何学的には、非零方向の中央一次非零因子uと `B^(r)` の可換性から `u^(i+j)[a,b]=0` を得てB自体を可換にし、`[x_i,y]=D_i z` または `[x_i,x_j]=p_ij z` と矛盾させる。非被約基底についてはArtin graded認識とzの自由直和因子で方向イデアルを検出し、完成環のKrull交叉から `s*J_Z=t*J_Z` へ戻す。一般のZhang twistについての可換tails判定ではなく、この族の中央regular元と低次数表示を使う。

非零方向では、低次数の完全対称化を同型とする有限開を取る。d2のgraded同型はx→Mx′, z→cz′、d1はx→Mx′, y→βy′, z→γz′、γ²=β³となる（`lem:nonzero-graded-isom-weighted-linear`）。d1の非線型加算q2を排除する式は `yq+qy=2Sym(qy)−(D²q/6)(y²+A4)` であり、Sym²E·y成分が2βq2となる。zが積に入る非零方向でも、単元係数はindecomposablesでなく対称化部分束の商から確認できる。

座標変換gを除くと、ambientが同一となり、残る係数差はd1でSym⁶K、d2でSym⁴Kだけである。この係数方向ではambientの関係式が厳密に変わらない。方向解消上のambient次数eに対し、除した交換子とz²係数λの組は、Sym^e Kによる商上で例外因子の全点で単射である。古典中心商のPoisson中心=Pから、ambient中央元はp+cFとなり、λがF方向を検出するためである。properな悪条件像を除くと、この核と分裂は任意基底変更に保たれる。

中心元ΩをCasimir係数に沿って微分すると、`JΩ:Sym^e K→Sym^e K` を得る。例外因子ではΩ=FなのでJΩ=Id。再びproperな悪条件像を除きJΩを可逆にする（`prop:casimir-jacobian-zero-neighborhood`）。小拡大R′→Rの核Iについて、実際のtargetの中心差Δは、部分束の分裂により `P_e∩IA_e=IP_e` に入る。従って `ξ=JΩ⁻¹Δ` の一意な平方零補正で中心元を一致させられる。

これにより非零方向の全矢上で `(g,source):E→G_d×W` はétaleとなる。可換矢の完成計算と合わせ、**零切断Z全体を含む一つの開Wで全source・targetがsmooth**、相対次元gとなる（`thm:full-source-smooth-zero-neighborhood`）。中央係数に関する離散的な別の分枝は許し、座標作用G×W→Eの全射性は仮定しない。

商 `U=[W/E_W]` は整な有限型DMスタックで、全可換模型と全framed Artin変形を含む（`thm:zero-neighborhood-full-dm`）。d1とd2・n=2ではsmooth、d2・n≥3では可換locusが非smooth点の集合およびその被約閉構造となる。任意の対象開のfull restriction商は、source・targetが開射であることからUの開部分スタックである。特に非零方向のNはsmoothで、次元はb(n,1)+nまたはb(n,2)+2n−1となる。

一般の有限型群oidについては、単位smooth開とgeneric flatnessを用いれば非空稠密開で同じ結論に達する（`lem:generic-flat-full-groupoid`）。全sourceをflatにしてから幾何fiberの単位を平行移動する順序が必要であり、この一般論だけではZを残せない。本族のZ近傍全体の構成には上のCasimir補正を用いる。

可換点XではΓ=Aut(X)不変な軌道接空間の補空間Nを選ぶ。実slice `T⊂(f+N)×C_(n,d)` の完成はR_Xであり、矢の完成R_X[[u,v]]にsourceのu=0を入れるとtargetのR_X[[v]]となる。従ってT→Uは可換点でétale。Γ不変なaffine開へ縮小し、次数スカラーの核とΓ↪G_dの有効性により `[T/Γ]→U` はrepresentable étaleとなる（`cor:finite-etale-slice-near-classical`）。可換点の残余gerbe上で同型、その形式完備化は既存の[Spf R_X/Γ]である。以下の全点変形比較でUのM内での開性を、有限対角でsliceのstabilizer preserving性と粗空間上のétale性を得る。

### 非可換点の全Abel Artin変形

主原稿 `sec:noncommutative-abel-versality`。各幾何学的ファイバーで `Q=Ind(coh Q)`、`D^b(coh Q)=Perf(C)` を用い、Lowen–Van den BerghのAbel Hochschild比較とMorita不変性から `C_Ab(Q)≃C(C)` をB∞代数として得る（`prop:noncommutative-abel-hochschild`）。従って全Abel変形の接空間はHH²(C)、障害空間はHH³(C)であり、相対剛性開上ではHH¹=0である。有向ACMと豊富列により構造対象Oは一意に持ち上がり、標識の差はスカラー自然同型で調整できる。任意のAbel変形自体に有限窓dg模型の持上げが存在すると仮定していない。

Uが全同値に関してfullであることから `T_u U→HH²_Ab(Q_u)` は単射である。滑らかな部分ではその次元は `D₁=b(n,1)+n`、`D₂=b(n,2)+2n−1` なので、HH²の下界はD_dとなる（`lem:full-substack-hochschild-lower-bound`）。d1とd2・n=2では古典点のHH²が既にD_dであり、perfect HH複体の上半連続性によって零切断全体を含む開上で等号となる（`prop:smooth-types-abel-versal`）。

d2・n≥3では古典点の `m=dim HH²=b(n,2)+binom(n+1,2)` はD₂より大きい。全古典変形環の二次関係を全小拡大で調べると、普遍一次障害の成分の張る空間はPlücker二次式の空間に一致する。その双対のHH³への単射を通じて、非零可分解πにおける `[π,−]:HH²→HH³` の階数は `c=binom(n−1,2)=m−D₂` となる（`lem:quadratic-relations-hochschild-rank`）。これは一次元変形族の実際のHH複体の第一Bocksteinであり、Lowenのcharacteristic morphismと変形した導来圏の比較を使う（`lem:hochschild-first-bockstein`）。

この階数を全方向で一様化するにはproperな方向解消を使う。被約な例外因子τ=0の近くで単位coneを次数2以上の有限自由複体に取り、可逆ブロックを消去して次数2の階数をmにする。例外因子上でHH²=mなので次の微分は `d²=τA` と書け、Aの階数cの小行列式は例外因子の各点近くで非零となる。頂点外のHH²>D₂という悪条件の閉包は例外因子を避けるため、そのproper像を除いて、**全零切断を保つ一つの開**で非零方向のHH²=D₂を得る（`prop:degree-two-uniform-minimal-hochschild`）。HH³の次元一定性は要らない。

滑らかなsourceとKodaira–Spencer写像の全射性があれば、小拡大上の任意のAbel持上げと構成族の持上げとの差はHH²⊗Iのtorsorで測られ、パラメータの一次補正で消せる（`lem:smooth-source-abel-versal`）。HH³の消滅を要求しない。非零点のこの議論と、特異な可換点も含む既存の全Artin比較を合わせて、同じ零切断近傍の**全ての点**でUのframed Artin変形群oidと全O標識Abel変形群oidが同値となる（`thm:all-points-abel-artin-versality`）。

この比較は任意の剰余体拡大K/Cに対しても成立する（`lem:abel-versality-arbitrary-residue-field`）。変形比較とformalityをK上で直接適用し、有限型HH複体・階数条件・proper方向解消は基底変更する。無限個の変形データを有限生成体へ降下させる議論は使わない。局所Artin C環の小拡大には、K/Cの形式的滑らかさから整合的な係数体を取れる（Stacks Lemma 10.158.8, Tag 0321）。atlasの点は有限分離剰余体拡大後に取り、全忠実性とfppf降下で元の小拡大へ戻す。

### 全モジュライの対角と開埋込み

主原稿 `sec:open-full-moduli`。任意の許容されるNoether基底T上のMの対象について、Serre反周期から復元した反標準環Rは右Noetherかつ斉次有限表示である（`lem:arbitrary-anticanonical-finite-presentation`）。有限表示は選んだ豊富Z代数の周期性と増大列条件から得る。Rの有限生成元・有限関係式と逆写像の条件により、構成族同士に限らない全O同値を `Isom_gr(R,R′)/G_m` として表す。従って**全Mの対角はaffine有限表示**である（`prop:full-moduli-affine-diagonal`）。M全体にatlasが存在することをこの時点で仮定しない。

混合同値層を用いると、fullな射 `U→M` は表現可能な局所有限表示monomorphismとなる（`prop:constructed-substack-representable-lfp`）。任意T→Mとの積は、構成族WとTの間の同値スキームをsmoothな群oidで割った代数空間である。全剰余体でのArtin比較によりこの積の射は形式的étale、局所有限表示性からétaleとなり、monomorphismなので開埋込みである（`prop:all-point-formal-comparison-open`）。よってUは全滑らかな可換模型を含むMの開部分スタックである。

任意の既存のM族が一つの可換ファイバーを持てば、その点のZariski開近傍でUに入る。局所基底で閉ファイバーが可換なら基底全体でUに入る（`cor:familywise-classical-neighborhood`）。これは全Mの被覆、全成分数、可換locusに接しない対象の分類を結論しない。

### 有限対角・分離粗空間・一般安定化群

主原稿 `sec:separated-coarse-moduli`。全sourceがsmoothでWが被約であることから全同値スキームも被約であり、非零方向で成り立つ重み付き線型化の係数恒等式が零方向まで延長される（`lem:all-graded-isom-weighted-linear`）。従って `F^sh=Sym⁻¹(Ω)` による可換超曲面は全同値に関して自然である。全零切断を保って滑らかな可換族へ縮め、可換模型への射 `sh:U→D_(n,d)` を得る（`lem:commutative-central-shadow`, `prop:representable-commutative-shadow`）。この射は代数空間で表現可能で、零切断上では元の可換模型を返す。次項のPoisson構造とétale比較は、低次数交換子による追加の構成である。

全同値スキームEは、二つの可換模型間の同型スキームJの閉部分スキームである。閉条件は、生成元の非線型加算の消滅と、正逆変換が有限個の非可換関係式を保つ条件である。入力 `poisson-del-pezzo` v1.4・定理9.2の可換モジュライの有限対角からJは有限であり、Eも有限となる（`thm:zero-neighborhood-finite-diagonal`）。従って**全可換locusを含むUは有限対角を持つ分離的な有限型DMスタック**であり、Keel–Moriにより分離的・整・同次元の有限型粗代数空間 `M^nc_(n,d)` を持つ（`cor:zero-neighborhood-separated-coarse`）。慣性の平坦性を零切断まで要求していない。

有限慣性によって、可換点のétale slice `[T/Γ_X]→U` は縮小後に全点でstabilizer preservingとなる。一般の可換模型のΓ_X=μ₂は係数方向に自明、Poisson方向に符号で作用するので、非零方向のstabilizerは自明となる。よってUの一般安定化群は自明であり、非零部分に滑らかな代数空間の稠密開が存在する（`cor:stabilizer-preserving-slice-generic-trivial`）。一般論としては、affine quasi-finite慣性のgeneric有限性をmonic関係の分母払いで有限化し、generic flatnessからfinite étale慣性と滑らかな粗空間を得る方法も有効である（`cor:generic-finite-inertia-coarse`）。本族では上の有限対角と符号作用によって、零切断近傍と一般安定化群まで確定する。

粗空間上でも `T/Γ_X→M^nc_(n,d)` はétaleで、スタックと粗空間の正方形はCartesianとなる。従って実際の粗空間の可換点での完備局所環は `R_X^(Γ_X)` であり、その局所環は正規・Cohen–Macaulay・解析的に一分枝である（`cor:algebraic-coarse-local-model`）。Γ_X=μ₂ならétale局所模型は `A^b×Spec(C[C_(n,d)]^(2))` の原点近傍で、既存の符号商の接空間次元と特異性は実際の粗空間にも適用できる。特殊なΓ_Xの不変式と非可換点の安定化群増大の具体的分類は残る。

### 実際のPoisson shadowとétale比較

証明は主原稿 `sec:poisson-shadow-comparison`。低次数交換子をd1では `[x_i,y]=D_i z`、d2では `[x_i,x_j]=p_ij z` と書く。対称化中心Fに対し `Π=ι_dF(D∧∂y∧∂z)` または `ι_dF(P∧∂z)` と置くと、FはCasimirとなり、Jacobi恒等式はd1で可換な三導分、d2でPlücker関係の多項式恒等式から従う（`lem:shadow-jacobian-poisson`）。d2では非被約環上でPを局所的に分解可能と仮定しない。`verify_poisson_shadow.py` は独立な1・2階jet上で全JacobiatorとそのPlücker倍表示を厳密に照合する。

ambientの反自己同型 `ρ(x)=x, ρ(y)=y, ρ(z)=−z` と、中心の規格化・中央多項式部分から `ρΩ=Ω` を得る（`lem:shadow-even-z`）。従ってFはzについて偶で、z²係数1/2の規格化により `F=z²/2+f`。これで低次数Poisson括弧は元の交換子に正確に一致する。重み付き線型な全同値では、中心式の尺度と3-vectorの逆尺度が相殺し、Poissonテンソルそのものを保存する。任意基底変更と合成にも両立するため、表現可能な `Θ:U→P_(n,d)` を得る（`prop:poisson-shadow-morphism`）。中心元の単元倍は規格化で消える。中央Casimir多項式の加算はambientのPoissonテンソルを変えないが超曲面を変えるため、異なる中心構成の無条件な同一視はしない。

Projのx₀-chartでzのmonic二次式の基底を使うと、Poissonテンソルが零である条件は方向係数が全て零である条件と一致する。この議論はn=2と非被約係数を含み、零Poisson構造の逆像が可換零切断Dであることをschemeとして与える。方向イデアルJについて `F^sh≡F mod J²`、Poissonテンソルの差はJ³に入り、古典・Poisson両接写像は恒等になる。同じ形式環R_Xの自己写像とHH¹剛性を用いて可換点の群oid完成が同型となる（`prop:poisson-shadow-formal-comparison`）。高次で形式写像自体が恒等とは主張しない。

有限表示の完成判定とétale locusの開性により、全可換零切断を含む一つの開へ縮めてΘを分離的étaleにできる。標的の有限慣性を使ってさらにstabilizer preservingにする（`thm:poisson-shadow-etale`）。開像は零切断を含む。Θはquasi-finite separatedなので準アフィンである。

### Shadowの平坦性・粗空間・零切断の解消

PoissonDP v1.4の相対Jacobi錐を通じて、`sh=pΘ` は準アフィン・有限表示・平坦・全射、相対次元d1でn、d2で2n−1となる（`cor:shadow-flat-cone-fibers`）。固定古典模型X上のファイバーはJacobi錐C_Xへのétale射を持つスキームで、像は頂点を含む開、頂点の逆像は一点。正規CM Gorensteinで純次元だが、ファイバー全体の連結性・既約性は未証明である。d1とd2・n=2でshはsmooth、d2・n≥3の非smooth locusの台はD。n=3は5次元quadric錐、n≥4はnon-lciである。

粗空間の正方形はCartesianで、`Θ̄:M^nc→N` は分離的étale。Poisson粗空間Nのaffine性と正規CM性、Zariski Main TheoremによりM^ncは正規CMな整な準アフィンスキームとなる。PoissonDP定理9.6と忠実平坦降下から `Flat(sh̄)=sh̄⁻¹((M^cl)_sm)`（`thm:coarse-shadow-etale-flat-locus`）。したがって古典粗空間の特異点上では全点で非flatである。粗ファイバーは非被約になり得るため、被約化の `C_X/Aut(X)` へのétale比較と区別する。

d2では平坦基底変更により `Bl_D U=U×_P Bl_D P`。PoissonDP定理10.3・命題10.4から、これはD上滑らかなDMスタックで、射は表現可能projective、零切断外で同型、例外因子は相対Gr(2,n+1)、法束O(−1)となる。`K_tildeU=ρ*K_U+nE` で、Uはatlas上Gorenstein terminal（`cor:nc-shadow-zero-blowup-resolution`）。n=2では元から滑らかな相対A³の零切断blow-up、n≥3では特異点解消である。粗空間のGorenstein性・terminal性・解消を主張しない。

### 形式同型から大域的一意性を導けない障害

`δ=[K(M^nc):K(N)]` は正整数で、δ=1、Θ̄が開埋込み、Θが開埋込みは同値（`prop:poisson-shadow-degree-one-criterion`）。非空開へ縮めてもδは変わらない。反例 `V=Spec C[t,(1+t²)⁻¹,(1+3t²)⁻¹]` に符号作用を入れた `h:[V/μ₂]→[A¹/μ₂], h(t)=t+t³` は、表現可能分離的étaleかつstabilizer preserving、零gerbeで恒等、零の逆像一つ、形式近傍同型である。それでも粗射 `b=a(1+a)²` は次数3である（`ex:etale-shadow-not-open-immersion`）。非対角の同値関係のsource像が零を避けつつ零へ集積するため、単純な悪条件像の除去では単射化できない。

### 最高活性部分の逆係数写像

最高活性部分の逆係数写像は主原稿 `sec:shadow-top-inverse` に整理した。h=1・中央変数なしのd1二係数族 `A₄=αx⁴, A₆=βx⁶` では、規格化中心のshadowは `z²/2+y³/3−2αx²y²+c x⁴y+d x⁶` である。c,dの厳密有理式と12項・22項の自由語中心証明書を `prop:degree-one-shadow-top-center` に記載した。同じ座標ならαはx²y²係数から、βはcから復元できる。一方、Poisson側で `y=Y+2αx²` と正規化した `I=c−4α², J=d+2αc−16α³/3` の係数写像は一般次数5（`prop:degree-one-shadow-top-degree-five`）。C(α,β)=C(α,I)と、Jのαに関する互いに素な次数5/2の有理式を用いる。

d2のh=1・対称binary quartic `U=α(x⁴+y⁴)/4+βx²y²` では、同じ座標のshadow `z²/2+A(x⁴+y⁴)/4+Bx²y²` への係数写像が一般次数4（`prop:binary-shadow-generic-degree-four`）。De Laet中心式の完全対称化変換と、b=−2+2β/3,c=αについてのc²=R(b,B), A=cL(b,B)から体の塔を計算する。両次数とも自由語恒等式・有理関係式・互いに素性を標準ライブラリだけの新規証明書で検証した。これらの最高活性計算だけでは、下位係数への各分枝の延長、構成開への所属、全同値での非同一視までは証明したことにならない。次数2の下位係数は次の三角復元で別に扱う。この二つの数値だけから全Θの次数を結論せず、次数2では以下の中心torsorと座標商の比較を加える。次数1も後述の全lower・中心torsor・Poisson正規化の比較によって全次数5へ移す。

次数2ではさらに、既存の22変数中心方程式のうち「整列基底の定数項=U₀、z²係数=1/2」という規格化を固定し、Sym座標で再規格化すると、全lower写像が `V_j=L_j(U₄,h)U_j+Q_j(U₃,...,U_(j+1))` という三角形になる（`cor:binary-shadow-lower-triangular`）。分母がtopだけに依存し、各lower係数の重みが4−jであることが入力。h=0でL_j=1という事実に加え、`z′=hz, U′=h²U` と中心の一意性から `L_j(h²U₄,1)=L_j(U₄,h)` を得るので、h=1でも各L_jの行列式は非零有理関数である。したがってこの選択した係数族では全lowerが各top分枝に一意に持ち上がり、固定座標の全係数写像も次数4。中央一次変数Kを加えた斉次族でも、線型ブロックは `L_j⊗id_(Sym^(4−j)K)` となる。次数2の全方向中心・共通nc開・全座標群と全同値への接続は次項で扱う。次数1の全lower復元は次項の正の中央重みによるブロックで扱う。

### 次数2の全Poisson比較の一般次数4

主原稿 `sec:degree-two-shadow-degree`、定理 `thm:degree-two-shadow-degree-four`。全n≥2で δ_(n,2)=4 を証明した。中心の選択と共通開への所属は、実際のデータ T=(P,U mod Sym⁴K,Ω) を使って処理する。Tは規格化中心のaffine torsorであり、全方向族Wからの写像はCasimir Jacobianによりétale。全同値群oidはTのG₂作用群oidの引戻しと厳密に一致するので、Uの非零部分は像のG₂飽和の商 [O^sat/G₂] となる。同じ中心関係式を与える元のCasimir座標の複数分枝は、生成元恒等の同型で消える。元のCasimir写像の有理可逆性は不要である。

最高活性部分ではPGL₂が作用し、対称二係数平面Sは一般安定化群H=V₄の固定部分となる。一般target v∈Sの逆像uについて G_u⊂G_v=H、両者の位数4からuもSに入る。従って全5係数の写像も次数4。normalizer商S₃の6倍はsource・targetで同じであり、余分な因子はない。中央一次変数Kを加えた全lowerは既存の三角式で各top分枝へ一意に復元できる。最後のU₀は Ωctrl(a,U₀)=Ωctrl(a,0)+κ⁻¹U₀ というtorsorの線型座標である。固定Pの全群は活性変数への中央一次式の加算も含み、選んだ整列中心切断自体の同変性を仮定しない。

同じ座標群による商図式はCartesianで、Poisson側の一般安定化群は自明なので、全O保存Abel同値で割っても次数4が残る。四つの一般逆像は全て共通のnc開に属し、互いに非同値である。非空Zariski開への縮小でも開埋込みにならず、有理切断もない。一般target上では整な次数4有限étale被覆となる一方、可換点のファイバー長は1なので、可換点を含むZariski開近傍で有限・properにすることはできない。完成局所環の同型とこの大域的多価性は両立する。一般モノドロミーは後述の分岐計算でS₄と決定した。開像、零切断への境界、各固定古典模型のファイバーの既約性は残る。

### 基本シフトの開条件と形式対象

通常のgraded同型をスカラーで割った `H→E` はmonomorphismである。全シフト上の自然同型の成分λ_iと忠実な隣接Homから `λ_(i+1)/λ_i=c` が一定となり、核が次数スカラーに一致する。HH¹=0開上では、EのArtin矢Fに対する `s₂⁻¹Fs₁F⁻¹` をperfect可逆bimoduleで表し、対角剛性で恒等化する。指定した還元比較との差はHH⁰=Rの単元なので持ち上げて調整できる。従って `H→E` はétale monomorphism、すなわち開埋込みである（`thm:ordinary-graded-arrows-open`）。この矢の開性だけでは、一つの対象開W上の全矢がHに入るとは言えない。

抽象商 `[V/E]` は有限fppf被覆上のV点・E矢と有限cocycleで記述でき、limit preservingでaffine有限表示対角を持つ。これはsourceのflatnessなしで成立する。可換特殊ファイバーを持つ完備Noether局所R上の形式対象は、一意なslice写像の両立系 `C_X→R/m^a` を逆極限して同じ有限族B_Rで実現できる。構成族の二模型間の形式同値もaffine同型スキームにより一意に実現される。さらに全Mのaffine対角により、**任意の既存のM(R)対象で特殊ファイバーが可換なら**、その形式比較は構成族との実際の同値へ一意に実現される（`cor:arbitrary-classical-family-effective`）。可換特殊ファイバーを仮定しない全Mのformal GAGAを主張するものではない。

### 形式普遍性だけからの大域化を阻む一般反例

一般の有限型群oidでは、sourceの非smooth locus N⊂EがZに接しなくても、s(N)の閉包がZと交わる可能性がある。sourceはproperとは分からないため、像を閉集合として除くことはできない。generic flatnessで取ったWがZを含むことも保証されない。

この不足を示す一般反例は `V=A²_(x,y)`, `D={x=0,y≠0}`, `G=V⊔D`。D上だけZ/2の非自明元を加え、Vに自明に作用させる。G→Vはaffine有限表示quasi-finite unramifiedで単位上étale。原点を特殊点とする全Artin基底ではDが空となり、変形はVの形式環で完全に表される。しかし原点の任意の開近傍はDと交わり、Gはそこでは非flatで、`[V/G]` は代数スタックにならない（Stacks 06PL）。従って有限表示対角・全Artin普遍性・単位smoothnessだけでは零切断近傍のatlasを導けない。詳細な群構造と証明は `ex:formal-versality-not-open`。

本族でこの障害を避ける追加の入力は、Casimir Jacobianによる全sourceのsmooth性、非可換点を含む全点でのAbel Artin比較、および任意M族との混合同値層の有限表示性である。可換点だけの形式普遍性から開性を推論する一般原理を使ったわけではない。

### 次数1の全比較次数5と内在的逆方程式

主原稿 sec:degree-one-shadow-degree。源は U=y³/3+A₄y+A₆ とし、y²のlowerを持たせない。対称化中心 F=z²/2+y³/3+B₂y²+C₄y+D₆ を y=Y−B₂ で正規化すると I₄=C₄−B₂²、J₆=D₆−B₂C₄+2B₂³/3 となる。中央重みr=1,…,4の入力は(a_(4−r),b_(6−r))、r=5,6はbだけであり、出力は L_r u_r+Q_r(u_<r) と三角になる。h=0でL_r=1、x=h x′の厳密同型と選択行・列の対角尺度変更からh=1でもdet L_rは非零。線型ブロックは中央変数を戻してもL_r⊗idである。

規格化した次数6中心のtorsorは(D,A₄,A₆ mod Sym⁶K)上にあり、制御中心のb₀はκ⁻¹b₀という可逆な座標。全方向族の像との共通稠密開を得る。fixed Dの全nc同値とdepressed Poisson同型はともに s→Bs、x→tx+ℓ(s)、y→t²y、z→t³z を次数スカラーで割った群である。中心切断の素朴なb₀座標での同変性は不要で、中心元自体に群を作用させる。同じ群のCartesian商から全nでδ_(n,1)=5となる。

α=A₄(D)、β=A₆(D)は全同値不変、I=I₄(D)、J=J₆(D)は全Poisson同型不変である。全比較の関数体拡大は F(α)/F で、αは主原稿の N(T,I)−75J(T+1)(2T+5) の根である。全対象の被覆・全成分数はこの一般次数からは従わない。

### 両次数の対称群モノドロミーと符号二次体

主原稿 sec:shadow-monodromy。次数2はB=1で w²=b(3b+4)(3b²+16b+18) という種数1曲線からP¹_Aへの次数4射を取る。判別式の真の分岐部分は八次H(A)で、mod11のBézout証明書から八つの単純分岐値を得る。連結被覆の互換グラフからS₄となる。消去判別式のA²因子は、異なる二点が同じb座標を持つための衝突であり分岐でない。B=1が既存nc開に入ることは仮定せず、先に二係数体上のS₄を決めてから一般切断と全lowerを通して全比較へ移す。

次数1の逆五次式の判別式D₁(I,J)はJに関して次数6、最高係数は非零定数である。I=0のD₀(J)に対するmod19のBézout証明書が一般Iでの平方因子の不存在を保証する。連結な素数次数5の被覆が互換を持つのでS₅となる。全lowerの追加は純超越、全商への移行はCartesianな基底変更と群包含で扱う。従って全nでGalois閉包の群はS₅・S₄、次数は120・24である。

符号二次体は次数1でF(√D₁(I,J))。次数2ではu=(3A²+4B²)/12、v=B(9A²−4B²)/108、Δ=u³−27v²を用い、F(√(ΔD₂(u,v)))である。D₂の短い式は主原稿の判別式表示を参照。切断上の√D₂はnormalizer S₃の符号指標で変換し、同じ反不変式p=A(A²−4B²)、p²=64Δを掛けることで全商へ降下する。Δを省いた全商の式は誤りとなる。

両次数で真の中間体と非自明deck変換はなく、一分枝を選ぶ最小有限拡大次数は5・4、全分枝を個別に定義する最小次数は120・24。次数1はS₅の非可解性により根号で一般逆像を選べない。これらは構成近傍の一般関数体についての結果であり、係数判別式だけで全境界・開像を同定しない。

### 有限正規化と零切断上の欠落分枝

主証明は `papers/sections/finite_normalization_boundary.tex` の `sec:finite-normalization-boundary`。以下の正規化は構成した開モジュライの関数体拡大を延長するものであり、境界点を新しい非可換対象として構成したわけではない。

**一般の有限延長。** `X=M^nc_(n,d)`、`Y=N_(n,d)`、`L=K(X)` とする。YのLにおける有限正規化 `ν:Z→Y` に対して、比較射は一意な稠密開埋込み `j:X↪Z` を通る（`prop:finite-normalization-open`）。`B=(Z\j(X))_red`、`C=ν(B)` と置くと、`V_fin=Y\C` が比較射を有限にする最大の基底開であり、その上では次数5または4の有限étale被覆となる。νの非étale locusはBに含まれる（`prop:normalization-boundary-locus`）。Cは少なくとも一枝が欠ける場所であり、比較射の開像の補集合ではない。

粗零切断Sの逆像はschemeとしてSである。一般次数が1より大きいため `S⊂C` となり、零切断のどの点を含む基底開でも実際の比較射は有限にならない（`lem:coarse-zero-preimage`、`prop:boundary-over-zero`）。一般仮定からの境界余次元は `1≤codim_Z B≤codim_Y S` に留まり、純余次元1は従わない。任意の境界点は、一般点がXに入るDVR上の特殊化で到達でき、そのXへの延長は存在しない（`prop:boundary-valuative-specialization`）。

**次数1：正則な五次模型と四枚の欠落。** `I=I₄(D)`、`J=J₆(D)` はN全体の正則不変関数で零切断上で消え、`α=A₄(D)` も実際の構成近傍上で正則に延長する（`lem:degree-one-regular-invariants-zero`）。逆五次式は
\[
f(T;0,0)=T(112T^4+340T^3+900T^2+475T+75),
\qquad D_1(0,0)=7812256185000000000\ne0.
\]
従って `V₁=D(D₁(I,J))` は全零切断を含み、`O_(V₁)[T]/(f/112)` はLにおける正規化そのもので、次数5の有限étale代数である。構成近傍からの開埋込みは `T↦α` で与えられる（`thm:degree-one-finite-normalization-zero`）。S上では五つのSのコピーに分かれ、実際の構成近傍に残るのは `T=0` の一枚だけである。残り四枚は全S上で境界に入る（`cor:degree-one-five-sheets-zero`）。

有限正規化のSに沿う形式完成は五つの基底形式完成に分裂する。可換枝のHensel根は
\[
\tau_0(I,J)=I+5J-\frac{212}{15}I^2-\frac{304}{3}IJ-\frac{370}{3}J^2+O((I,J)^3).
\]
一方、有限被覆は整で、どの非空Zariski開にも切断を持たない（`cor:degree-one-formal-five-splitting`）。形式分裂をZariski分裂と混同しない。また四枚のSが欠落することから、境界そのものの形式完成が四つの基底形式完成になるとは結論しない。

**次数2：接線判別因子から零切断への分岐。** 既存の四次作用素 `T=T_(U,P)` によって
\[
u=2\operatorname{tr}(T^2),\qquad v=\frac43\operatorname{tr}(T^3),\qquad
\Delta=u^3-27v^2
\]
は全Poisson粗空間の正則不変関数となる。それぞれP次数4,6,12であり、活性二項四次式fと `P(x,y)=h` に対して `Δ=h¹² Disc(f)/4` である（`prop:degree-two-regular-trace-invariants`）。活性直線が分岐四次超曲面に接する普遍因子の粗像の閉包Hは素因子で、一般点では `ord_H Δ=1`、`D₂(u,v)` は単元である。固定Poisson原稿の命題9.4は、接線因子が滑らかな四次係数空間へ全射することと組み合わせて、その一般点のPoisson安定化群が自明であることに使う。

符号二次体 `F(√(ΔD₂))` の分岐により、有限正規化の相対微分の支持RはHの一般点の上で非空となる。有限像 `ν(R)` は閉で、Pの尺度を零へ送るとHは全零切断を含む。従ってSの**各**幾何点の上に、実際の構成近傍から欠落し、`Ω¹_(Z/N)` の茎が非零となる点が存在する（`prop:degree-two-normalization-zero-boundary`）。次数1と異なり、零切断の一点でも含む基底開上で有限正規化全体をétaleにすることはできない。高余次元での分岐指数、境界ファイバーの長さ・点数、有限正規化の平坦性は未決定である。

**スタックへの移送の限界。** 粗正規化の引戻し `Z×_Y P` は有限かつstabilizer preservingで、既存の開スタックを含む。しかし全体の正規性は自動でない（`prop:stack-pullback-finite-normalization`）。例えば `P=[A¹_x/μ₂]→A¹_t`、`t=x²` に `t=y²` を引き戻したatlasは `C[x,y]/(x²−y²)` であり、原点で非正規である。追加の正規化は境界の安定化群を減らし得る。次数1の有限étale開上では正規性が保たれ、追加の正規化は不要である。

### 次数2の最高活性商での1+3局所模型

この項は最高活性の二係数写像とそのnormalizer `W≃S₃` 商の有限正規化についての証明である。**全Poisson粗空間への移送は未証明**であり、全モジュライの零切断の局所模型としては使用しない。

`L_top=C(b,c)^W`、`F_top=C(A,B)^W=C(u,v)` とし、`A²_(u,v)` のL_topにおける正規化をZ_topとする。原点上の半局所完成有限代数は
\[
\widehat{\mathcal O}_{Z_{\mathrm{top}},\nu^{-1}(0)}
\simeq\mathbb C[[u,v]]\times
\mathbb C[[u,v]][q]/(q^3-uq+2v).
\]
第二因子は `v=(uq−q³)/2` によって `C[[u,q]]` と同型である。従ってこの最高活性商には原点上で二つの幾何学的点があり、ファイバー長はそれぞれ1と3である。

まず係数切断の原点では逆四次式が
\[
F_{0,0}(b)=-108(b+2)(b+3)(2b+3)^2
\]
となる。逆関係の分母を払って
\[
G_1=c^2(3b+B+3)-b(3b^2+bB+15b+18),
\qquad
G_2=3Ab(b+3)-2c(bB+6b+3B+9)
\]
と書く。`G₁=G₂=0` のうち、対応する四点は
\[
(-2,0),\quad(-3,0),\quad(-3/2,3/2),\quad(-3/2,-3/2).
\]
これらでの(b,c)に関するJacobian行列式は順に `36,−162,−81,−81` である。形式的陰関数定理により各点に `R=C[[A,B]]` 上の一意な分枝がある。四点ともbは単元なので、分母を払う操作で混入する `(b,c)=(0,0)` は除かれる。一般点では逆四次式とcの有理復元に一致し、既知の一般次数4を尽くす。従って係数切断の正規化の完成は `R⁴` である。bの二重根だけを見て分岐とみなしてはならない。

normalizerの生成元は
\[
T:(b,c)\mapsto(b,-c),\qquad
R_0:(b,c)\mapsto
\left(\frac{c-b-6}{2},\frac{c+3b+6}{2}\right).
\]
W固定枝 `(-2,0)` はWに固定され、他の三点は推移的な軌道をなし、`(-3,0)` の安定化群はTが生成する位数2群である。有限正規化と有限群商、および標数0での完備化と不変部分の整合性から
\[
(R^4)^W\simeq R^W\times R^{\langle T\rangle},\qquad
R^W=\mathbb C[[u,v]],\quad R^{\langle T\rangle}=\mathbb C[[B,A^2]].
\]
`A²=4u−4B²/3` を消去すると `4B³−9uB+27v=0` となり、`q=2B/3` により表示した三次式を得る。この三次式の判別式は `4Δ` で、`−2T_(U,P)` の活性三次特性多項式とも一致する。Jacobian・三次式・trace・判別式の恒等式は `verify_degree_two_shadow_top.py` の厳密証明書で検証する。

この1+3記述を全Nへ移すには、全Poisson係数空間への引戻し後に三次代数が正規か、またはその正規化が何かを確認する必要がある。正規化は一般の基底変更と可換しないため、最高活性商の結果だけで全N上の残り三分枝が一点に集まると断定しない。また上記の他の三点は既存ambient開の分母が退化する点であり、有限中心表示に属する実際の対象として解釈しない。

### 曲面のKuznetsov成分と古典曲面の復元

主証明は [曲面の形式復元](../papers/sections/kuznetsov_surface.tex)、[相対構成とétale局所幾何化](../papers/sections/kuznetsov_relative.tex)、[周期による二次差](../papers/sections/kuznetsov_shadow_obstruction.tex)。一般5・4枝の比較は主原稿 `sec:kuznetsov-cyclic-fibres`。一般原理・古典公式と、本研究の非可換族への適用を区別する。

**相対構成と既知の計算。** 全nでOの右直交を相対smooth proper dg圏として作り、導来基底変更と全O保存Abel同値に関して降下できる。n=2でこれをKuと呼ぶ。n≥3では通常の長い例外blockの右直交と区別する。Kuznetsov (2009) Theorem 8.5とその証明により、曲面のHH制限は最高polyvector因子を除く射影。d1で (dim HH²(X), dim HH²(Ku), dim核)=(10,8,2)、d2で (9,6,3)。核はPoisson因子H⁰(−K_X)全体であり、一次では残余圏に見えない。HH⁰=C、HH²以外の正次数は零。HHホモロジーは次数0に集中し、その次元は11−d。この公式自体の新規性は主張しない。

**tilting点配置代数と形式復元。** r=9−d点での平面のblow-upを選び、Lを平面の直線の引戻しとすると
\[
G=\bigoplus_i O_{E_i}(-1)[-1]\oplus O_X(-2L)\oplus O_X(-L)
\]
はKuのtilting生成対象。quiverの各i→aは一本、a→bは三本で、長さ2の積は点p_iでの評価。End代数Bの次元は3r+5、大域次元は2以下。通常Artin変形でも各因子の持上げの存在・一意性と同じcorner階数を使い、積の全データをr個の全射R³→Rへ戻せる。よって点配置とblow-up曲面を復元し、特殊ファイバー付き同値類関手Def_X≅Def_Ku^Morを得る。未切断の高次群oidの同一視ではなく、中心Rのスカラー2自己同型は残る。一般のMorita変形をHH²だけで自動的に分類せず、tilting対象を実際に持ち上げる。

相対規格化bar複体の次元は (r+2,2r+9,3r) で以後零。評価を行ベクトルp_iとすると
\[
d^1(\lambda_i,\nu_i,M)_i=(\lambda_i-\nu_i)p_i+p_iM.
\]
四点の射影frameにより、核のMはスカラーとなり、rank d⁰=r+1、rank d¹=r+8。これもHH²の8・6次元を与える。独立な有理数計算は computations/verify_surface_kuznetsov.py。計算例の一般位置も検査するが、全曲面の証明は原稿のframeによる議論に置く。

**実際のétale近傍と粗射。** nc chart Wと古典étale chart Vの間の同値bimoduleを使う。Toën–VaquiéによりGmを除いた単純核の同型類層Eは局所有限表示の代数空間。古典KS同型H¹T≅Ext²(K,K)が同値核の持上げ障害を一意に相殺し、Ext¹=0が一意性を与えるため、E→Wは恒等核の近傍でétale。全可換零切断を含む開Ugeom上でétale局所的な古典族・相対Morita同値を得る。局所射は滑らか相対次元2・3。全dg圏のモジュライの代数性は仮定しない。

Lin–Rampazzo–Zhang (2026) Theorem 1.2の古典Torelliを入力として、対応する古典曲面の同型類は一意。被約なétale重なり上での複素閉点の一致と古典粗空間の分離性から、標準的な粗射ρ_Ku:Mnc_geom→Mclが降下する。次数1では、IIIの `thm:ku-degree-one-companion-descent` により実核で局所幾何化された曲面族は大域降下し、幾何化開から古典stackへの射を得る。次数2での同じ大域化、一つの比較bimoduleの大域化、粗射の全点での平坦性は別問題である。

**shadowとの二次差と巡回周期。** 自然な形式射ρと既存shは零切断と一次で一致する。被覆対合は古典変形を固定しPoisson方向に−1で作用する。shに適合する相対座標を平均化するとsh(t,p)=t、σ(t,p)=(t,−p)とでき、ρの差はpの偶数次数だけを持つ。最初の比較テンソルは
\[
\delta_{2,X}\in H^1(T_X)\otimes\operatorname{Sym}^2H^0(-K_X)^*
\]
で、候補空間はd1で24次元、d2で36次元。ρ*−sh* mod I³:Ω_S→I²/I³として座標によらず定義できる。

中央巡回族 `C_h=A_h[u]/(Ω_h+u^m)`（d2でm=4、d1でm=6）をμ_mで同変化すると、奇数周期はpoint曲線EのH¹_dRのm−1コピーとなる。特殊ファイバーで恒等のMorita同値を有限群同変化する際のcoherence誤差は1+m_Rに入り、logと平均化で消せる。接続・Hodge filtrationを共に保つ標識付き周期比較と楕円曲線の局所Torelliから、復元曲面の固定楕円曲線の二次類をpoint曲線の二次類へ同定する。単にHHやHPの次元を比較する議論ではない。

この方法により、`F=z²/2+f(x,y)+u^m=0`、`[x,y]=hz` の規格化で、次の巡回族における**実際の二次差**を得た：

\[
\begin{array}{c|c|c}
d&f(x,y)&\delta_{2,X}(\pi,\pi)=\tfrac18[\det\operatorname{Hess}_{x,y}(f)]\\ \hline
2&\tfrac\alpha4(x^4+y^4)+\beta x^2y^2&\tfrac98(\alpha^2-4\beta^2)[x^2y^2]\\
1&y^3/3+\alpha x^4y+\beta x^6&[(15/2)\beta x^4y-5\alpha^2x^6]
\end{array}
\]

d2では `α(α²−4β²)≠0`、d1では `4α³+9β²≠0` を仮定する。d1の方向が尺度方向(4α,6β)に入らないことは行列式 `5(4α³+9β²)` で分かる。d2もJacobian商の二つの関係から表示した非零類を得る。従ってρ_Ku≠shであり、古典Torelliを入力として、稠密開で既存Poisson shadowは残余圏を保存しない。曲面の一般全係数・全方向のHessian公式には、この二つの特殊族に加えて、後述の弱del Pezzo上の境界正則性と有理数上のorbit較正を用いる。

**Fermat点の全テンソル。** 主原稿 `prop:ku-fermat-full-quadratic-tensor` は、規格化した

\[
X_2:z^2/2+x_0^4+x_1^4+x_2^4=0,\qquad
X_1:z^2/2+y^3/3+x_0^6+x_1^6=0
\]

で、全方向の式

\[
\delta_{2,X_2}(P,P)=18\sum_{i<j}p_{ij}^2[x_i^2x_j^2],\qquad
\delta_{2,X_1}(D,D)=\frac{15}{2}\sum_{i=0}^1D_i^2[x_i^4y]
\]

を与える。混合項は零で、Sym²Pからの線型写像の階数は3・2。主原稿に置いた指標証明の要点は以下の通り。

- d2：全Autは `((μ₄³×μ₂)/μ₄)⋊S₃`、位数192。自然Poisson作用は `P↦b⁻¹(Λ²A)P` であり、表示上のO(1)の作用と同一視しない。Jacobian基底は指数(2,2,0)、(2,1,1)の六単項式。対角指標の一致条件 `α_i+β_i≡0 mod4` は `p_ij²↦[x_i²x_j²]` だけを許し、S₃が三係数を等しくする。不変テンソル空間は一次元。
- d1：全Autは `((μ₆²×μ₃×μ₂)/μ₆)⋊S₂`、位数72。自然作用は `D↦(c/b)AD`、`b²=c³`。Jacobian基底は `y Sym⁴(x₀,x₁)` の五個と三つのsextic。μ₃指標が後者を除き、残る指標一致は `D₀²↦[x₀⁴y]`、`D₁²↦[x₁⁴y]` のみ。交換が二係数を等しくするので不変空間は一次元。

全Autの計算には反標準環の生成重みと、Fermat形のHessian因子 `1728x₀²x₁²x₂²`、`900x₀⁴x₁⁴` によるmonomial性を使う。分類表に依存しない直接証明が主原稿にある。Dolgachev–Iskovskikh, *Finite subgroups of the plane Cremona group*, Progress in Mathematics269 (2009),443–548、[出版版PDF](https://math.nyu.edu/~tschinke/.manin/final/dolgachev/dolgachev.pdf) §6.6 Table6 TypeII、§6.7 Table8 TypeIIとも照合した。

巡回族の値一つをこの不変直線に入れると、d2で18、d1で15/2が決まる。独立なJacobian単項式の二乗係数なので、両Fermat点の**全ての非零Poisson方向**でδ₂(π,π)≠0である。`lem:ku-quadratic-algebraic-tensor` によりδ₂は古典零切断上の代数的束射Sym²P→Tとして降下する。局所幾何化のjetを用い、恒等へ還元する古典同型の一意性と被約étale重なり上の閉点比較で貼り合わせる。P(P)上の零集合のproper像を除くと、Fermat点を含む稠密Zariski開上の全非零方向で同じ非消滅を得る（`cor:ku-generic-all-directions-quadratic`）。古典stackへの復元射全体の大域的持上げは必要ない。

**同時固定交わりの二次有限決定性。** 全非零方向でδ₂が非零となる開集合では、標識付きのKu固定ファイバーとshadow固定ファイバーの交わりは

\[
Z_X=\operatorname{Spec}\mathbb C[[p_1,\ldots,p_r]]/(\operatorname{im}\delta_{2,X}^*),\qquad r=d+1\le3
\]

で完全に決まる（主原稿 `thm:ku-fixed-shadow-intersection`）。偶形式写像η=ρ(0,p)の二次成分から一般のr個の二次式q_iを選ぶと正則列になり、Hilbert級数は(1+t)^r。従ってm⁴⊂(q_i)、四次以上はm²係数の行列倍として吸収される。Fermatでは局所環は各p_i²=0の環で、長さは4・8。一般の階数kに応じ、d1はk=2,3で長さ4,3、d2はk=3,4,5,6で長さ8,6,5,4となる。全ての階数の実現は未証明。粗商やPoisson一般次数5・4とは異なる。

**全古典点の内在的周期。** `kuznetsov_intrinsic_period.tex` は、LRZ Proposition4.1の ε₂=S²[−3]、ε₁=S³[−5] の同変化から、種数3・4の分岐曲線のH¹を相対HPとして復元する。周期微分はSym²H⁰K_C→H⁰K_C²の双対。d2は6次元同士の同型、d1は重み2の四生成元の積が重み4の九単項式を張るため全射。曲面から曲線への微分は、d2の標準平面表示、d1の唯一の標準二次錐とGL₂→GO₃のLie代数同型により単射である。結果としてKuの標識付き通常Morita変形の周期写像はd2で形式6→6同型、d1で形式8→10閉埋込みとなる。非可換中心商からこの周期の二次変化を求める計算は未実行である。

**任意の反標準楕円切断を使う方法の障害。** 固定した滑らかなd2 Fermat曲面 z²/2+x⁴+y⁴+u⁴=0 の切断u=0とu=2x+yではjが1728と46656/25で異なる。後者のbinary quarticは17x⁴+32x³y+24x²y²+8xy³+2y⁴、(I,J)=(216,1728)。d1の固定曲面 z²/2+y³/3+x₀⁴y+x₀⁶+x₁⁶=0 の切断x₀=0とx₁=0ではjが0と6912/13で異なる。同じX・Ku上で楕円切断は変わるため、一般中央Casimir divisorの楕円周期はKu単独の不変量ではない。巡回族では保持された群作用の固定曲線であることが本質だった。一般の復元には上の内在的分岐曲線周期を用いる。

**次数1の計算上の規格化。** h=1の中心式から戻す置換は `y′=h²y,z′=h³z,α′=αh⁴,β′=βh⁶` であり、中心元をh⁶で割る。その後のdepression `y=Y+2αh²x²` がJの二次項を変える。

\[
(\alpha_E,\beta_E)=(\alpha+(5/2)\beta h^2,\beta-(5/3)\alpha^2h^2)+O(h^4),\qquad
(\alpha_{\rm sh},\beta_{\rm sh})=(\alpha-5\beta h^2,\beta+(10/3)\alpha^2h^2)+O(h^4).
\]

判別式四次式は `R(t)=−disc_q(H)/(12h²)`。`t=v/(1+h²v/24)` により四次項を消し、単元 `1−kh²/12` 倍、`v=Y−k+(11/12)k²h²` によるdepression、`η=1+kh²/24` のWeierstrass尺度調整で、特殊ファイバーの恒等へ還元する直接変換を得る。従って粗いjの分岐を無視してα_Eを選んでいない。古典jは `1728·4α³/(4α³+9β²)`。Fermat α=0では二次jが消えるが、`j_E=12000βh⁶+O(h⁸)`、`j_sh=−96000βh⁶+O(h⁸)` となる。

**一般5・4枝の分離の論理。** S₅・S₄の二重推移性から、Poisson基底の正規性とΘのétale性を用いた非対角ファイバー積Wは整となる。二つのρ_Kuの値の等化子は閉である。巡回部分族でρ_Kuの値が異なる一組をW内に得れば、等化子は真の閉集合である。有限étale領域へ制限してその有限像を除くと、一般ファイバーの全五枝・四枝のρ_Ku値が相異なり、古典Torelliにより残余圏は全て相互に非同値となる。

この接続には、巡回古典模型の正の種数の曲線を点ごとに固定する位数mの部分群の一意性を使う。d2では `c=4β/α∉{0,±2,±6}` のHessianの唯一の二重直線がu=0を認識し、d1では `αβ(4α³+9β²)≠0` のgraded環の自己同型比較を使う。得られるjは巡回復元locus上の内在的不変量であり、全古典moduli上の有理関数とは主張しない。形式G作用のétale局所代数化、巡回locusへのρ制限、hによる尺度変更後の全枝がUgeomへ入ることを含む接続の証明は `sec:kuznetsov-cyclic-fibres` に集約する。これらの幾何学的接続を独立に点検し、一般5・4枝の非標識Kuの全相異を得た。係数体計算だけでこの結論を出しているのではない。

**五枝の厳密な係数体証人。** h=1でpoint四次式から得る不変式を𝓘,𝓙とし、Ī=9𝓘,J̄=27𝓙とすると、これらは `k²=−α,γ=6β−4k³` の代入後にkの偶多項式となる。`j_E=6912 Ī³/(4Ī³−J̄²)` はC(α,β)の元である。shadow値I_sh=J_sh=−5には源(α₀,β₀)=(0,1)があり、逆五次式は

\[
F(T)=T(112T^4+340T^3+120T^2-1025T-1125),\qquad
\beta(T)=\frac{-12T^3-35T^2+30T+75}{30T+75}.
\]

Fは平方因子を持たず、全j分母・楕円判別式・中心式の分母が全五点で単元。T=0で𝓘=−11,𝓙=151、`j_E=1022208/3125` となる。`gcd(F,num(j_E(T)−1022208/3125))=T` を有理数上で確認した。読みやすい補助証明書はmod101で、F/Tは `11T⁴+37T³+19T²+86T+87`、equal-j剰余/Tは単元倍を除き `T³+31T²+46T+18`。Euclid剰余列は `49T²+35T+4,82T+17,53` である。従ってj_Eはshadow係数体に属さず、拡大次数5が素数なのでj_Eが全拡大を生成する。**最高活性の一般五枝のpoint-jは全て相異なる。** d2の四枝については `sec:kuznetsov-cyclic-fibres` の対応する証明書を使う。

計算資産は `verify_kuznetsov_quadratic_symmetry.py`、`verify_degree_one_period_quadratic.py`、`verify_degree_one_period_fibres.py`。いずれも標準ライブラリの整数・有理数演算で実行済み。これはカテゴリー的period定理や内在的部分群の証明とは別の検証である。binary quartic不変式の一次資料はFisher, *On binary quartics and the Cassels–Tate pairing*, Research in Number Theory8,74(2022)、[§2 equations(1)–(2)](https://link.springer.com/article/10.1007/s40993-022-00376-z)。二次のmarked比較自体には上の直接座標変換も用いる。

**Kuを固定する有限gluing模型。** 以下は反標準乗法の計算に使える二つの有限代数模型である。全称的なArtin正規形は後述のAKO型で得た。中央超曲面presentationへの一般の全高次係数変換は未計算だが、二次shadow類は有限orbit計算と境界延長によって確定した。$r=9-d$、$X=\operatorname{Bl}_{p_1,\ldots,p_r}\mathbf P^2$ とし、上の残余tilting対象Gの代数Bを固定する。全体のtilting対象はG⊕Oであり、一頂点拡大の加群M=RHom(G,O)は各例外点で階数1、O(−2L),O(−L)で階数6,3を持つ。全代数の階数は4r+15、すなわち47・43である。V=Hom(G_a,G_b)、U=M_b、W=M_aを取ると、積のデータは
\[
q:U\otimes V\to W,\quad e_i:W\to L_i,\quad\lambda_i:U\to L_i,
\qquad e_i(q(u,v))=\lambda_i(u)p_i(v)
\]
となる。可換点ではqは対称積、e_iとλ_iは点評価である。この有限な加群変形が、残余代数を固定したまま全体を変形するための計算模型を与える。

**全Artin変形を与えるAKO正規形。** 主原稿 `thm:ku-gluing-formal-universality` は、別のtilting列 `(O,T_(P²)(−1),O(1),O_E₁,…,O_Er)` を用いて、Ku固定ファイバー全体を分類する。こちらの全代数の階数は5r+12（52・47）であり、直前の4r+15の模型と混同しない。固定p_iについて

\[
\mu_P(v)=C(v)+\operatorname{Hess}(P)(v),\qquad
\Psi(P)=P+\tfrac16\det\operatorname{Hess}(P),\qquad
Z_p=\{\Psi(P)(p_i)=0\}.
\]

Ku固定の標識付き通常Artin Abel変形は原点での完成 \(\widehat Z_p\) と同型になり、Ψでp_iを通る三次形式の形式空間へ移る。証明は、27次元tensorに対する17次元基底変更軌道と10次元Hessian補空間、定数tailのtrivialization、自然なAbel Hochschild比較から接写像を同型にする議論である。AKO §2.3の有限代数模型と、その反標準heartの条件付き議論は区別し、全Artin存在は実際のAbel変形空間から得る。完全な証明と先行研究比較は本文へ集約した。

任意のQ(p_i)=0に対し、P_h=Ψ⁻¹(hQ)とすればdet μ_(P_h)=6hQが全形式次数で成立する。h=0の行列式スキームは平面全体なので、point cubicという表現にはhで割る操作が必要。このQはgluing座標であり、幾何学的Poisson方向は6Qである。通常の方向qに合わせるにはP_h=Ψ⁻¹(hq/6)、mod h³ではμ=C+(h/6)Hess(q)とする。mutationにより初交換子が2h∂Qとなり、射影化のEuler公式でさらに3倍となる。証明は `prop:ku-gluing-poisson-six`。

**tailを計算する二次jet。** 各p=p_iについてH=Hess(Q)(p)、nᵗp=1、a=n×Hp、b=n×Haとすれば

\[
\ker\mu_h(p)=R(p+ha+h^2b)\pmod{h^3},\qquad
\ell^{\mathsf T}=p^{\mathsf T}-ha^{\mathsf T}+h^2b^{\mathsf T}
\]

が左右の核・余核座標となる。tailの積はℓᵗ(C(v)+h Hess(Q)(v))uで計算できる。pᵗHp=6Q(p)=0とpᵗHa=(Hp)ᵗ(n×Hp)=0からC(p)a=−Hp、C(p)b=−Haが従う。`verify_kuznetsov_gluing_normal_form.py` は普遍行列式、sliceの階数、三次Eulerに加え、有理一般配置で三次形式の基底と二つの和を用いたpolarizationにより、このjetを検算する。

**反標準一次部分の接空間表示。** 矢U,V,z_i、関係ℛ=ker μとz_i p_i、syzygy z_i p_i K_iから長さ3の相対Koszul bimodule解消を得る。Θ=RHom_(Aᵉ)(A,Aᵉ)、𝒯=Θ[2]とするとB_m=H⁰(e₀𝒯^⊗m e₀)であり、全mの有限複体と積が確定する。B₁の複体は階数1,9,18,r、次数−2,−1,0,1で、R→End(U)→Hom(ℛ,W)→⊕Hom(K_i,D_i)。そのH⁰はT_PZ_p=(dΨ_P)⁻¹L_pとなる。通常の方向qのrayにおける古典切断Q_jのcocycleは

\[
f_j=\frac16\operatorname{Hess}\left(Q_j-\frac{h^2}{216}D\mathcal H_q[Q_j]\right)\big|_{\ker\mu_h}.
\]

外側の1/6と内側の1/216は異なる規格化に由来する。体上の大域次元は3だが、非正則Artin係数での絶対大域次元を3とはしない。𝒯をH⁰(𝒯)だけへ置き換えると必要な導来情報を失う。`kuznetsov_orbit_compute.tex` に解消・微分・積の全式を置く。checkerはQQ[h]/h³上でB₁全生成元とB₁×B₁の全順序積の閉性を確認し、F_1000003上では次数2の全複体・cohomology・一次交換子も検算する。右加群の積abは、進行順wordではbの後にaを置く。

**shadowの二次差は古典正規化から回収できる。** 古典還元を中心商正規形に合わせた生成元を選べば、次数1では重み6の23単項式→B₆の22次元、次数2では重み4の22単項式→B₄の21次元の対称化行列を作ればよい。z²列を除いた古典行列A₀は可逆であり、z²係数1/2の核ベクトルをh⁰,h¹,h²の三回に分けて解く。F_h=F+hf₁+h²f₂でf₁=vFなら、δ₂=−[f₂−v(f₁)/2]。証明とvの選択独立性は `kuznetsov_shadow_extraction.tex` の `prop:ku-shadow-jet-discrepancy`、回収コードは `extract_shadow_jet.py`。

`lem:symmetrization-identity-lift-second-jet` と `prop:ku-shadow-classical-normalization-suffices` により、**古典正規化の後は任意の非可換liftで二次差を回収できる**。hで恒等へ還元する生成元変更に対し、Jordan積のassociatorは二重commutatorなのでh²に入り、完全対称化との不一致はh³から始まる。従って二次差のために高次の非可換正規化を全て解く必要はない。一方、古典還元で非線型な生成元変更を未処理にするとh²で差が出るので、古典方程式・幾何Poisson方向・z²係数の規格化は必要である。Heisenberg例 `[x,y]=hz`、中心z、`Y_z=z+hx²` の不一致は厳密にh³z²/6であり、二次までという範囲は鋭い。

**四次回収に必要な精度。** `lem:ku-symmetrization-precision-shift` では、真の非可換正規形とmod h^rで一致する生成元の完全対称化は、可換座標比較の後mod h^(r+2)まで同じ変形類を与える。従って四次計算にはh・h²の生成元正規化まで解けばよく、h³・h⁴のliftは任意でよい。これは古典還元だけで四次が不変という主張ではない。`lem:ku-higher-shadow-jet-trivialization` に従い、回収したF_hの低次jetを重み零の座標変更と方程式の単元倍で自明化した後に四次残差を取る。未補正のf₄はそのまま四次障害ではない。`verify_kuznetsov_orbit_higher.py` は五段jetに対応し、特定の零方向では実四次計算と全鎖検査を実行した。

**有理数上の実orbit較正。** 既知のPBW式からの抽出検査とは独立に、`kuznetsov_orbit_reduction.tex` の `prop:ku-orbit-rational-hessian-calibration` はAKO有限代数から実際の反標準積を計算する。主証人はd1の8点 `p_i=[1:i:i³]`（i=1,…,8）、`Q=v₀²v₂−v₁³`、`μ=C+(h/6)Hess(Q)`。`verify_kuznetsov_orbit_shadow.py` はm≤6の積と22×23行列の全三段jet核を有理数上で求め、f₁=vF、δ₂−H₁=wFの全係数恒等式、Jacobian行列の階数15、δ₂=H₁≠0、[R₁]≠0を確認する。一次交換子 `[u,x]/h=[u,y]/h=0` も確認し、z=[x,y]/hと合わせてD=∂xを識別する。

保存した証明書は [ku_degree_one_shadow_qq.json](../computations/certificates/ku_degree_one_shadow_qq.json)。[独立checker](../computations/verify_kuznetsov_shadow_certificate.py) は標準ライブラリのFractionによる別の行消去で、三段の核方程式とJacobian恒等式・非消滅を再検証する。orbit生成はPython-FLINTを使い、d1有理数実行では `--no-chain-check` により巨大な全鎖展開の再検査を省略した。これは単元消去の一般証明と同じmoment配置の有限体上の全鎖検査を入力とする範囲であり、独立checkerがorbit全体を再生成するという意味ではない。d2ではseed1729の既存7点配置・三次評価核の第一基底・scale1/6について、m≤4の全鎖検査を有効にした有理数上の21×22核計算も成功した。有限体の旧7点・8点例はscale1（幾何方向6Q）であり、今回のscale1/6の較正とは区別する。

この一例だけから一般式を補間するのではなく、下記の普遍Jacobian加群への延長と多項式共変式の分類を併用する。gluingの三次座標は補助的blow-downに依存し、高次まで既存Poisson shadow座標に一致するとは主張しない。有限パラメータ全体のheart存在・大域的な粗ファイバー表示も別問題。

**未完了の内在的乗法計算。** 確定した一般曲面の二次公式の内在的な別証明と高次計算に向けて、点配置代数の積μ_iを非可換中心商から復元する方法と、内在的Hochschild–Serre積を計算する方法が残る。後者にはLRZ Propositions 3.4–3.5の次の古典公式が目標となる。

- d2：V=HS^{2,−1}は3次元。Sym³V→HS^{6,−3}の像は7次元、核は3次元のspan(∂f₄)。終域はtwisted sectorを含め9次元であり、像と終域を区別する。
- d1：V=HS^{2,−1}は2次元、W₂=HS^{4,−2}は4次元、W₂/Sym²Vが重み2生成元。重み4の多項式空間は9次元で関係1個、重み5は12次元で関係4個、うち新しい関係2個。これが∂_yG₆と∂_{x_i}G₆を検出する。

これは可換weighted MFにおける公式である。非可換AS環のdiagonalと積は未計算であり、PBW対称化という線形同型をHS積の同型と扱わない。Ext¹(id,τ)（両次数で1次元）やd1のExt¹(id,τ²)（2次元）があるため、単純な隣接消滅からH⁰の平坦性を主張しない。

**一般曲面の共変式と対称性だけによる消滅の限界。** 次の自然な二次テンソルのうち、Q₂/8は下記の一般式によって実際のδ₂に同定される。Q₁は不変テンソルの存在を示す補助式であり、d1のδ₂そのものではない：

\[
Q_{2,f}(P)=[q^t\operatorname{adj}(\operatorname{Hess}f)q],\quad
q=(p_{12},-p_{02},p_{01})^t;
\qquad
Q_{1,(A,B)}(D)=[yD^2B].
\]

d2で `q′=(det A/b)A^{-t}q`、`H′=b²A^{-t}H(A⁻¹x′)A⁻¹` だから、`adj H′=b⁴(det A)⁻² A(adj H)(A⁻¹x′)A^t` となり、Q₂は古典係数と同じ `b²·(−)∘A⁻¹` で変換する。d1でも `D′=(c/b)AD`、`B′=b²B∘A⁻¹`、`b²=c³` によりyD²Bの変換則が一致する。Fermat点ではQ₂=144倍、Q₁=30倍の上記不変生成元となる。

これらは**全ての滑らかな曲面上でテンソル全体として非零**である。各非零方向で値が非零という意味ではない。d2ではJac(f)は三つの三次式による長さ27のArtin完全交叉であり、det Hess(f)は非零socle生成元。もしQ₂=0ならchar0と対称性からadj Hの全成分がJac(f)で零となり、`H adj H=(det H)I` に矛盾する。socleの入力はEisenbud–Ulrich, *Duality and socle generators for residual intersections*, Crelle756(2019),183–226、[Appendix A, Theorem A.5](https://www.degruyterbrill.com/document/doi/10.1515/crelle-2017-0045/html)（[著者PDF](https://www.math.purdue.edu/~bulrich/papers/Duality-and-Socle-180119.pdf)ではTheorem8.5）で、本文と証明を確認した。

d1で `F=z²/2+y³/3+A(x)y+B(x)` とする。z=0,y²=−Aを消去したJacobianの重み6部分は

\[
H^1(T_X)=\bigl(\Sym^6\C^2{}^*\oplus y\Sym^4\C^2{}^*\bigr)
/\{v(B)+yv(A):v\in\mathfrak{gl}_2\}.
\]

Q₁=0なら `span(B₀₀,B₀₁,B₁₁)⊂{v(A):v(B)=0}` となる。B=0はAの根上のy=z=0でXを特異にするので除かれる。Bに三つ以上の異なる射影根があれば、その全てを固定するP¹のベクトル場は零であり、v(B)=0ならv=0となって矛盾。二根ならB=x₀^k x₁^{6−k}とでき、v(B)=0の空間は一次元だが、二階微分のspanは少なくとも二次元で矛盾。一根ならB=x₀⁶、v=(a x₀+b x₁)∂x₁なので、x₀⁴がspan(x₀A_x₁,x₁A_x₁)に入る必要がある。従ってA_x₁=λx₀³、A=λx₀³x₁+μx₀⁴となり、[0:1:0:0]が特異点となる。

従って全滑らか点で `Hom_Aut(X)(Sym²H⁰(−K),H¹T)` は少なくとも一次元である。一般のδ₂の公式を対称性だけで決定したり、自己同型不変部分が零になる点を探して消滅を証明したりする方法は使えない。d1の補助式Q₁の性質と実際のH₁の性質を区別する。共変式・非消滅の議論とカテゴリー的二次差との同定を組み合わせた範囲の包括的新規性は未確認である。

**曲面の全係数・全方向Hessian公式。** d1では

\[
\mathcal H_1(D)=\tfrac18[2yD^2B-2A D^2A-(DA)^2],\qquad
\mathcal R_1(D)=[4A D^2A-3(DA)^2]
\]

と置く。[kuznetsov_shadow_polynomial_extension.tex](../papers/sections/kuznetsov_shadow_polynomial_extension.tex) の `thm:ku-surface-hessian-formula` により、**全ての滑らかな次数1・2の曲面と全Poisson方向について、d1はδ₂=H₁、d2はδ₂=Q₂/8** である。d1の残存係数sは0と確定した。この結論はn=2の全係数公式であり、全nの一般係数公式への外挿はしない。

証明は三つの独立した入力を合わせる。まず `thm:ku-shadow-polynomial-extension` が普遍Jacobian加群への多項式延長を証明する。次に `kuznetsov_hessian_rigidity.tex` の多項式共変式の分類により、d2はQ₂/8、d1はH₁+sR₁に限る。d2の一意性は共通Schur因子S_(6,2)の重複度1、d1の分類は尺度重みと巡回較正による。最後に上の有理数証明書のδ₂=H₁かつ[R₁]≠0がs=0を強制する（`cor:ku-degree-one-extension-forces-hessian`）。原稿の一般証明、厳密計算による一例の較正、独立checkerの確認範囲を区別する。

**境界正則性の機構。** 一般一節点の判別式は、相異なる点のうち三点だけが共線となる配置因子によって支配される。唯一の(−2)曲線の存在は滑らかな平面三次曲線上の点と有限root格子で確かめ、支配は最小解消の一意性と有限個の(−1)曲線によるblow-downの有限性から得る（`lem:ku-distinct-nodal-configurations`）。AKO Theorem2.5は任意のdistinct点に対するfull strong例外列なので、この弱del Pezzoでも適用できる。一般点の支配DVR S=κ[[q]]上で、R=S[h]/(h³)と上のμを用いる。

弱del Pezzoの全m≥0のH^{>0}(−mK)=0と反標準環の標準生成は、Dolgachevの確認したオンライン稿のLemma8.3.1・式(8.13)・§8.3.2による。有限perfectな逆Serre orbit cornerは特殊弱fiberで次数0に集中するため、R上で所定階数の自由加群となる（`lem:ku-weak-orbit-lattice`）。古典生成元の平方完成・depression・尺度調整は単元だけで行え、対称化核F+hf₁+h²f₂はq正則である。crepant収縮によるL_p=H⁰(−K_resolution)=H⁰(O_Y(1))と、d1のD↦uD_x−xD_u・d2のP↦x₀p₁₂−x₁p₀₂+x₂p₀₁は、全方向の格子を非単元の尺度なしで同定する。

genericでのKu固定比較は、関係次数までの有限行列・単元minor・有限étaleな根の選択を有限型配置近傍へ広げ、滑らかな複素閉点での既存普遍性とδ₂の代数性から得る。任意の拡大体版の復元定理を暗黙に仮定しない。一般節点でJacobian加群が自由なのでJacobian像は飽和し、genericのf₁=vFをq正則なvで解ける。従って−[f₂−v(f₁)/2]は正則であり、polarizationと支配DVRでの付値比較、普遍加群の反射性から全係数へ延長する。弱特殊fiberのAbel heartや、shadow自身の同時解消は要求しない。

滑らかな係数部分の正則性だけから多項式延長は従わない。d2ではmiddle catalecticant行列式C(F)と判別式Δ(F)に対してh=C⁹/Δ²が尺度・GL₃不変、巡回型で零、滑らか部分で正則かつ非定数である。(1+λh)Q₂/8は全巡回計算を保つ異なるテンソルであり、上の境界証明が必要である理由を示す。`prop:ku-hessian-klein-rank` によりKlein四次式でQ₂の階数は6、Fermatでは3。一般式の同定後は実際のδ₂の一般階数も6となり、`cor:ku-generic-surface-square-zero-intersection` からd2の一般同時固定環はC[p₀,p₁,p₂]/(p₀,p₁,p₂)²、長さ4である。

**次数2の一般節点判定。** 普遍四次Jacobian加群Mは、9×15表示行列のrank-drop locusの余次元が6以上であることから反射的となる。従ってΔを四次判別式とすると、M[Δ⁻¹]の元の多項式延長はR_(Δ)の普遍格子に属することだけで判定できる（`thm:ku-degree-two-nodal-extension-criterion`）。他の高さ1点では既に正則で、より高い余次元の境界条件を追加する必要はない。

次数3の相対不変式I₃を用いる `h₁=C⁴I₃/Δ` は、先のC⁹/Δ²をさらに単純極へ強める障害である。`(1+λh₁)Q₂/8` は巡回族の値を保つが、λ≠0なら一般判別式点で極が残る。証人は `F_N=x₀⁴+x₁⁴+x₀²x₁²+x₀²x₂²+x₁²x₂²` で、唯一の節点[0:0:1]においてC=−40960、I₃=7/6、Q(e₀∧e₁)=4、Jacobian小行列式1024。これは単純極まで許すだけでは公式が強制されないことを示す。実際のδ₂では上の境界正則性がこの有理補正を除く。

一般節点を検査する横断族は `F_t=t x₂⁴+x₂²q₂+x₂q₃+q₄`。q₂,q₃,q₄の独立な12係数、t、二つの節点位置を合わせると一般節点でétaleな15パラメータとなる。非退化q₂の下でord_tΔ=1。本文 `eq:ku-generic-nodal-transverse-family` の格子への実際のδ₂の所属は、上の弱del Pezzoの有限orbitにより証明された。

**次数1の曲面判別式と一般節点DVR。** `kuznetsov_degree_one_nodal_extension.tex` の `prop:ku-d1-universal-jacobian-reflexive` では、普遍係数空間W=Sym⁴C²*⊕Sym⁶C²*上の表示 `0→O_W⁴→O_W¹²→J₆→0` を用いる。無限小GL₂安定化群のJordan型によるincidenceの次元は4で、rank-drop locusの余次元は厳密に8。従ってJ₆は階数8の反射的加群である。曲面自身の既約判別式を𝒟₁とすると、`thm:ku-degree-one-nodal-extension-criterion` は実際のδ₂の多項式延長をR_(𝒟₁)の普遍格子への所属、すなわち一般一節点での極消滅に帰着する。この帰着を上の弱del Pezzo有限orbitの正則性と組み合わせ、両次数の極消滅が確定した。

曲面判別式と反標準楕円pencilの二重判別式は異なる。`prop:ku-d1-surface-discriminant-factor` は

\[
\operatorname{Disc}_{12}(4A^3+9B^2)
 =c\,\operatorname{Res}(A,B)^3\mathscr D_1,\qquad c\ne0
\]

を証明する。resultantの一般点は曲面が滑らかなまま楕円pencilにcusp fibreを持つ因子であり、曲面の境界に含めない。𝒟₁の一般点は唯一のordinary double pointで、横断平滑化に沿う付値は1。A,Bの尺度重み4,6について𝒟₁の重みは120、`g·(A,B)=(A∘g⁻¹,B∘g⁻¹)` のGL₂指標はdet⁻⁶⁰である。12パラメータの横断chart `eq:ku-d1-generic-nodal-transverse` は、節点Hessian `H=4c(ca₂+b₂)−a₁²` が非零なら係数写像のJacobianが−Hとなり、étaleである。

局所平滑化成分を読む証人は `A=x⁴+x²u²−u⁴, B=x⁶+(2/3+t)u⁶`。t=0の唯一の節点p=[0:1:1:0]でH₁(∂x)(p)=1/2、R₁(∂x)(p)=−8なので、延長の節点評価c₀と係数sは `s=(1/2−c₀)/8` で結ばれる（`cor:ku-d1-nodal-scalar-calibration`）。上の一般式からc₀=1/2と分かるが、この節点のorbit積を直接計算したという意味ではない。gcd、resultant、付値、chartと節点評価は `verify_degree_one_nodal_extension.py` の有理数上の厳密計算で再現できる。この資産はPython 3とSymPyを使い、普遍性の証明そのものは本文のincidence・深さ・局所議論に置く。

**同時解消の根格子とshadow格子の区別。** 局所A₁の同時解消の座標t=q²について、曲面側の正則な二次変化 `t_h=q²+h²c(q)` が恒等へ還元する正則な `q_h=q+ha+h²b` の二乗になるには、a=0、c=2qbが必要十分である。cが偶ならq²での可除性が必要になる。従って曲面格子での正則性はroot座標での正則性を意味しない。`A=−u⁴,B=x⁶+x²u⁴+2u⁶/3` の唯一の節点では全sについて(H₁+sR₁)(∂x)=1/2であり、実際のδ₂でもこの障害が残る。一般延長の証明は弱del Pezzo上の有限代数からshadowの反標準模型だけを回収し、そのshadowをh方向に同時解消することを要求しないため、この障害と両立する。Wahlの同時解消と本稿の係数比較を用いる範囲は `rem:ku-nodal-root-lattice-obstruction`。shadowの極と解消の持上げ障害を混同しない。

d1ではR₁はA=αℓ⁴で恒等的に零となる一方、一般には非零である。さらにℓ_D=d_xu−d_uxとすると、多項式として R₁=ℓ_D² det Hess_(x,u)(A)/3。このため中央一次divisorへの方程式の制限だけではsを検出できない。高い近傍や周期全体まで一致するという主張ではない。

**次数1の実際の一般階数と零方向。** 滑らかな証人 `A=0, B=x⁶+x³u³+u⁶` ではR₁=0であり、三つの二階微分がJacobian商で独立（小行列式8100）となる。`prop:ku-d1-candidate-generic-rank` は補助pencil T_s=H₁+sR₁の全sについて一般階数3を証明する。実際のδ₂=H₁にも適用でき、`cor:ku-generic-surface-square-zero-intersection` より一般の同時固定環は `C[p₀,p₁]/(p₀,p₁)²`、長さ3である。

補助pencil全体の零方向族はt=8s+7として

\[
A_t=x^3u-3tu^4,\qquad
B_t=x^6/60-tx^3u^3+6t(15-2t)u^6.
\]

V=x∂uのJacobian syzygyによりT_s(∂x)=0であり、曲面が滑らかな条件は厳密に `t∉{0,8,25/3,27/4}`。この範囲ではR₁(∂x)≠0でもある。**実際のs=0には、短い滑らかな例 `A=x³u−21u⁴, B=x⁶/60−7x³u³+42u⁶, D=∂x` があり、δ₂(D,D)=0となる**（`cor:ku-actual-degree-one-null-direction`）。これは候補だけの零方向ではない。既存の長い有理係数例（`eq:ku-d1-hessian-null-example`）はV=x∂x−5u∂uを用いる別の普遍族のt=7に一致し、その族のt=8,25/3,27/4は法11Bézout証明書で滑らかと判定できる。さらに補助pencilのs=−7/8にはQ(√5)上の滑らかな例があり、全sの候補幾何も現在有効な結果として保持する。全式・平滑性証明・証明書は `kuznetsov_degree_one_candidate_geometry.tex` にあり、巨大な係数式は重複しない。

s=−7/8の補完例は50000r²+500r+1=0を使い、V=u∂x+x∂uについて2B_xx=V(A)、−30AA_xx+20A_x²=V(B)を満たす。rを1へ送る法11のBézout恒等式と無限遠の非消滅が両複素埋め込みの滑らかさを保証する。GL₂→Sym⁴の微分が単射となる小行列式も非零なので、この例でもR₁(∂x)≠0。全式は `prop:ku-d1-exceptional-smooth-null`、証明書は `verify_degree_one_exceptional_null.py`。

実際のδ₂に滑らかな零方向があることは、Fermatを含む稠密開での全方向非消滅と矛盾しない。s≠0の補助例を、そのまま実際のδ₂の零方向とは扱わない。短いs=0の例については、[高次固定環の節](../papers/sections/kuznetsov_null_higher.tex) に二次階数・指標・形式正規形をまとめた。

**短い例の二次イデアルと一スカラー障害。** `prop:ku-short-null-quadratic-rank` は、方向を `a∂x+b∂u` とすると実際の二次差が `ab U+b²V`、U,V独立となることを示す。十二行四列のJacobian関係は階数4、U,Vを加えると階数6。a²係数はxF_u/8で零である。`x↦ζx` に対するsource作用は `(a,b)↦(ζa,b)`、targetの指標1,ζ,ζ²の次元は3,2,3となる。指標ζの代表元 `c₁x²u⁴+c₂x⁵u+c₃yx²u²` について `Λ=2c₁−210c₂+21c₃` はJacobian関係とUを消し、W_ζ/CUの座標を与える。[verify_kuznetsov_null_obstruction.py](../computations/verify_kuznetsov_null_obstruction.py) はこの二次計算とΛを厳密に検査するもので、実際の四次係数を計算するものではない。

**高次固定環の三型。** 二次イデアルが(ab,b²)である任意の偶形式写像では、奇Morse正規化により固定環を `(ab,b²+A(a),C_j(a))`、A,C_j∈a⁴C[[a²]]へ移せる。その完全な正規形は次の三型である（`thm:ku-null-even-normal-forms`）。

| 正規形 | 長さ・意味 |
|---|---|
| `C[[a,b]]/(ab,b²,a^(2s))`, s≥2 | 長さ2s+1、socle次元2 |
| `C[[a,b]]/(ab,b²+a^(2r))`, r≥2 | 長さ2r+2、完全交叉・socle次元1 |
| `C[[a,b]]/(ab,b²)` | 唯一の滑らかな被約形式枝と、原点の長さ1の冪零成分。非定数形式固定曲線の存在と同値 |

補正を許した四次障害は `[η₄|L]∈Hom(Sym⁴L,W/CU)` であり、偶性に適合する座標変更に自然である。短い例のμ3対称性ではfの指標ζ成分をaで割って混合成分を正規化でき、候補枝は `b=a³ψ(a⁶)`。枝上の残りは一つのa⁴v(a⁶)、三つのa⁶w_j(a⁶)、三つのa⁸z_j(a⁶)になる。従って四次障害のスカラー値が非零なら厳密環は `(ab,b²,a⁴)`・長さ5、偶数長の型は6k+2に限られ、長さ6は起こらない。四次が消え、η₄(1,0)=cUなら、六次の枝上残差は `T₆−c T₃₁+c²V`。W₁/CVへの像が非零なら長さ7、CVの非零元なら長さ8、全て零なら長さ9以上の有限長または無限長型である。

**この例の全幾何自己同型群。** 上の実際の二次イデアルから零直線はL=C∂xだけであり、二次差の自然性により全Aut(X)がLを保存する。反標準環の次数付きliftは `(x',u')=M(x,u), y'=βy+q₂, z'=γz+ℓ₁y+q₃` と書ける。F∘g=κFのz一次項・y²項を比較するとℓ₁=q₃=q₂=0である。`kuznetsov_hessian_counterexample.tex` の変換則 `D'=(β/γ)MD` から、Mは上三角となる。M=(α b;0 δ)と書けば、Ayのx²u²y係数からb=0、残りからα³=δ³、κ=βδ⁴=δ⁶、β=δ²、γ=±δ³を得る。重み付きEuler尺度δを除くと

\[
\operatorname{Aut}(X)=\{(x,u,y,z)\mapsto(\zeta x,u,y,\varepsilon z):\zeta^3=1,\ \varepsilon^2=1\}
\simeq\mu_3\times\mu_2.
\]

この短い証明は二次階数の確定を用い、独立AI点検も行った。四次障害の空間 `Hom(Sym⁴L,W_ζ/CU)` 上の全群の作用は自明（μ3ではζ/ζ⁴=1、Bertiniでは1/(−1)⁴=1）なので、追加の幾何自己同型の指標によって四次スカラーを強制消滅させる余地はない。実値の非零を示したものではなく、内在的な圏自己同値群全体の分類でもない。

**実四次非消滅と長さ5。** この短曲面について `thm:ku-short-null-length-five` は標識付き同時固定環を `C[[a,b]]/(ab,b²,a⁴)` と決定する。Hilbert関数(1,2,1,1)、socleはspan(a³,b)、非定数形式固定曲線はない。法123001で36本の例外曲線の最小証明書からblow-down8点・反標準生成元・Poisson方向Qの尺度を固定し、実orbitを関係次数6までh⁵上で再構成した。56×26線型系で生成元をh²まで正規化し、22×23行列の五段核と低次gaugeから `Λ(G₄)=92235`、`−Λ(G₄)=30766≠0` を得た。別実装の指数gaugeでも同値を確認した。詳細証明は [入力と持上げ](../papers/sections/kuznetsov_short_blowdown.tex) と [正規化・四次障害](../papers/sections/kuznetsov_short_fourth.tex) に置く。

**有限体から標数0へ移す際の要点。** 固定したQ曲面上の例外曲線係数系の7×7Jacobianは全て単元なのでHensel持上げができる。正規化の核3方向は実際の三次元座標群へ積分し、23次minorは5760、Jacobian像の15次minorは−1/100である。有限体のg₃=0をそのまま標数0へ持ち上げない。偶性から標数0の三次類はCUに入り、Uの原始性から係数はZ_p、その還元が零なのでp倍である。この係数の横方向h²補正で三次類を消しても還元入力は変わらず、四次非零値を保つ。選んだ非零pivotは全て単元として持ち上がる。有限体で零だった係数がp倍として現れた場合も保持して同じ有限演算を行う。

**四次の一般公式が二次だけから決まらない理由。** `C₄=yD²(4AD²A−3(DA)²)` はDに四次、係数に多項式的で同じ共変則を持ち、A=αℓ⁴の巡回族で零、ℓ_D²で割れる。短い例ではC₄=−36yx²u²、Λ(C₄)=−756となる。従って二次Hessian公式・巡回族・固定反標準曲線の有限Poisson周期だけでは実四次を決められない。これは候補共変式の曖昧さであり、任意の係数が実companionに現れるという主張ではない。`prop:ku-fourth-polynomial-ambiguity` に証明を置く。

さらに `C₄ᴵ=y(2AD⁴A−2(DA)(D³A)+(D²A)²)=4I(A)yℓ_D⁴` は純四乗Aの全巡回族と短い例で消える。一般の多項式候補は `P₀=yAD⁴A,P₁=yDA·D³A,P₂=y(D²A)²,R_i=D^iA·D^(4−i)B` の八個で尽き、普遍Jacobian関係 `P₁+R₃=0,4P₀+6R₄=0` により六次元となる。指定巡回族・活性方向の較正の核は五次元で、基底はC₄,C₄ᴵ,4R₀−3R₁,R₀−R₂,2R₀−5R₃。短い例のΛ値は(−756,0,−1512,−378,−1134)。三つのμ4複素点で同時評価すると、この五次元空間の写像は単射である。QQ[t]/P₃で計算した9×5行列に、法17で行列式1のminorを持つ。一方、Λも零となる四次元核は各μ4点の三次元障害空間へ全射。これは複素係数の候補の主張であり、一つのK値を有理係数で任意に指定できるという意味ではない。実四次差の多項式延長は未証明である。証明と範囲は `subsec:ku-fourth-polynomial-calibration`、再現は `verify_kuznetsov_fourth_covariants.py`。

**有限の幾何学的Poisson対称性の検出限界。** 主原稿 `thm:ku-poisson-period-blindness` により、E=Z(π_D)が滑らかなとき、古典変形F+tR_Dは任意の有限G⊂Aut(X,π_D)の同じ作用を保ち、全ての奇数同変filtered flat周期が定数となる。有限Poisson群は中心巡回群KとE[d]の部分群の拡大であり、奇数周期はH¹(E)の|K|−1コピーだけである。R_Dはℓ_D²で割り切れるのでEは方程式・作用・標識を含めて固定される。内在的Bertini周期は[R_D]≠0なら非零の微分を持つため、これは残余圏の不変性ではなく、指定した周期による不検出である。証人 `A=x⁴+u⁴,B=x⁶+u⁶,D=∂x` ではEの判別式13、[R_D]=48[x²u⁴]≠0で、非自明なu↦−uもPoisson対称性となる。

有限Poisson群を増やして固定楕円曲線を調べる方法だけではR₁方向を検出できないという限界は、s=0をorbit計算で確定した後も有効である。BertiniはPoisson方向の符号を変えるので、量子化の非零方向上に同じ底線型の幾何学的作用を持つわけではない。高次周期を求める別案として、h↦−hを伴う半線型対合と残余圏の内在的対合を比較し、q=h²へ降下する方法を保持する。ただし分岐点h=0での降下とHodge filtrationの積分格子を扱う必要があり、通常の有限群平均化だけではこの比較は済まない。現段階では着想であり、一般Hessian公式の証明の入力にはしない。

### 二次零incidenceの節点と相対長さ5

短い例Pを通る全二次零条件は、一意な線型ベクトル場 `V=(px+qu)∂x+(rx+su)∂u` を用いた `V(A)=2B_xx, V(B)=−2AA_xx−A_x²` で表せる。Jacobian商の関係像が階数4の部分束であることから、点集合だけでなくschemeとしての同一視である。12式・16変数のJacobianはPで階数11、非零minorは−18289152000。方向保存上三角群の軌道は3次元となる。

`K=ra₃−4sa₄`、rK≠0上で `α⁶=K⁻¹, γ=α³r, β=−α³s` と置くと、全次数で `r=1,s=0,a₃=1` のsliceへ移る。残る係数はv=a₄、q、pで多項式的に消去でき、二式E=G=0となる。`E_p(P)=−119` によりpを消した二次項は `(8/85)(536400v²+7080vq+77q²)`、Hessian行列式は115084800。S=77q+3540v、T=360vにより `S²+222T²` となる。完全な消去式と証明は [零incidenceの節](../papers/sections/kuznetsov_null_incidence.tex)、再生成は [厳密checker](../computations/verify_kuznetsov_null_node.py) に置く。

分裂体はQ(√−222)。実数・有理数上にはsliceの非定数形式弧がないが、接空間は2次元であり、非被約Artin変形まで消えるわけではない。Q(√−222)上でq=kv、p=ℓv²を代入し、EとGをv²で割った二式を使うと、`k(0)=(−3540±360√−222)/77` を持つ二つの滑らかな代数曲線chartを得る。Jacobianは `−(112/5)(77k+3540)` で非零。syzygy行列の判別式は `p²+4q=v(4k+ℓ²v³)` なので、原点の冪零型から一般点の正則半単純型へ移り、固有直線二重被覆は原点で分岐する。この二つの形式枝は同じ大域幾何成分に属することが、次項の絶対既約性から分かる。固有直線二重被覆は正規化を研究する補助として保持する。

残余μ₆は(v,q,p)へ(α⁴v,α⁴q,α²p)で作用する。Bertiniに対応するμ₂は基底に自明で、有効μ₃は二つの接座標に同じ指標で作用する。同変形式Morse変換後の不変環は `Q[[U,W]]/(W²+222U²)`、U=T³、W=ST²であり、分裂後の各分枝で粗射は3次分岐する。μ₃対称形 `A=αx³u+βu⁴, B=γx⁶+δx³u³+εu⁶` の滑らかな零解は全て短い例の対角座標軌道となる。従って新しい二分枝は対称性を破る。

rank 2の零incidence上でLを零方向、W₂を二次像、Mを混合像とすると、四次障害は `(L∨)^4⊗(W/M)` の正則な切断となる。W/W₂への像が非零となる開集合では、標識付きétale chartの任意の基底環Rに対して厳密固定環は `R[[a,b]]/(ab,b²,a⁴)` で、自由基底は1,a,a²,a³,bである。rank条件は非被約基底上でも3次minorの消滅と2次minorの可逆性で課す。有限型companionの古典零切断を先にétale基底変更してsectionを揃え、Bertiniをétale groupoidに一意に持ち上げる。古典stackへの大域降下は不要。詳細は `prop:ku-quartic-algebraic-section` と `cor:ku-short-length-five-open`。

既存の短い例の実四次非零により、この開集合はPと二代数分枝の原点近傍を含む。複素横断節点上の相対環は `C[[ξ,υ,a,b]]/(ξυ,ab,b²,a⁴)`。曲面・方向を動かす古典基底と、各曲面のNC同時固定変形を区別する。未知領域で四次切断が消えるかは残る課題であり、既知の原点近傍で六次計算を繰り返す必要はない。

### 二次零incidenceの大域整性と特殊軌道

全滑らかな係数上のNは幾何的に整な4次元局所完全交叉である。証明と全係数式は [大域曲線の節](../papers/sections/kuznetsov_null_global.tex)、再生成は `verify_kuznetsov_null_global.py` と `verify_kuznetsov_null_boundary.py` に置く。r=1,s=0のままa₃=cを変数として残すと(p,q,v,c)の重みは(1,2,2,3)、E,Gの重みは7,10。`Res_q(E,G)=−(7/60750) C P`、C=(c+4pv)²+1600v³、Pは47項・重み23である。C=0ではu=0の三次式の重根でF_uも零となるので、全て特異曲面である。C≠0上の射影の有限性は最高q係数の恒等式 `9C=(3c+2pv)(3c+22pv)+100v²(p²+144v)` による。滑らかな曲面の開条件を課す前に有限性を証明する必要がある。

P(p,v,1)の部分次数は17,10。Q[p]上のcontent一と、p=1・法71での10次式のFrobenius/Bézout証明書によりQ既約となり、幾何因子のGalois推移性とgcd(17,10)=1から絶対既約となる。一次subresultant Lq+Mでqを回収する。Res∈(E,G)とC可逆からP∈(E,G)を使うため、主因子への射はscheme論的であり、一般ファイバーに冪零は残らない。完全交叉とCohen–Macaulay性により埋込み成分もない。

補集合rK=0の滑らかな部分は11個のH軌道に尽きる。r=0はV=x∂x−5u∂uとV=x∂x−9u∂uの二型、r≠0・K=0はc=0の重み付きsliceでp=0の三次式による3軌道とp=1の六次式による6軌道である。全て二次階数2であり、r=0またはc=0を横断する。補集合の次元は高々3なので、12式・16変数の全incidenceの別成分にはなれない。商stack [N/H] は幾何的に整な1次元stackである。実際の粗空間は、方向忘却の閉埋込みによって同じstackを還元群GL₂の閉係数locusの商として表し、古典アフィン粗空間への閉埋込みから構成する。

trace(V)=0の全幾何軌道は5個である。c≠0では短い例Pと `q=−188v, 23c²+29760v³=0` の半単純型の二つ、c=0では上の三つとなる。追加の半単純型はt=23/29760により `(p,q,v,c)=(0,188t,−t,t)` という有理代表を持ち、Δ=4A³+9B²の次数12・平方因子なしをQ上で検査した。短い例の四次非零値を他の四軌道へ転用してはいけない。これらは新たな四次計算の有限な候補となる。

既存の相対四次切断と大域整性を合わせると、Nの稠密開で標識付き固定環は自由階数5となる。商関数体の正規化は種数9、c=1切片の正規化は種数40と決定した。全二次零対でrank2であり、二次階数低下点はない。四次商障害の零点は未決定。P(p,v,1)の種数40をμ₃商の種数9と同一視しない。証明・計算・独立AI点検は行ったが、形式証明器と包括的な優先権調査は未実施である。

### 二次零曲線の内在性・正規化と残る四次問題

証明は [種数9の明示的正規化](../papers/sections/kuznetsov_null_curve.tex)。実二次差のrankは全零対で2であり、方向忘却は閉埋込み。例外曲面の係数locusは5次元の整なlci（12次元係数空間で余次元7）。p≠0ではp=1とし、cを消去した主因子R(1,q,v)を使う。Rは斉次7次、36項で、6節点は滑らかな二次式K₂と三次式T₃の横断交点となる。補助式α₃,β₂,γ₁による `α₃K₂²+β₂K₂T₃+γ₁T₃²=−2¹⁹3⁸R` と重み2の新元θが正規化を与える。係数は論文とcheckerに置き、ここへ重複しない。 実粗曲線の特異点は短い例の通常節点一つだけであり、r=1,p=1のJacobian idealにはC自身が含まれる（飽和指数1）。残る有限軌道のJacobianは最大階数となる。

正規化環のHilbert級数は `(1+t+2t²+2t³+t⁴)/(1−t)²`、Hilbert多項式7n−8、種数9。導手は(K₂,T₃)、正則微分はK₂×二次単項式6個とT₃×一次単項式3個を使う。6点の吹上げは弱三次曲面であり、曲線の反標準像は一節点を持つ(3,3)完全交叉。これは係数曲線の補助幾何で、nc-cubicの圏同値による実現とは主張しない。

実粗曲線の正規化は種数9の射影曲線から13点を除いた開集合である。a=1では `c=f₂(q,v)+θ/14515200` が正則座標となり、`(E,G):C^∞` と明示正規化のイデアルが一致する。C=0の因子は次数23、支持15点。そこからr=0の滑らかな二軌道 `(5/16,0,0)` と `(9/64,−1/6400,9/12800)` を残した13点が真の境界となる。完全な表は `prop:ku-null-thirteen-punctures` に置く。r=1表示の特異化と、同型類自体の特異化を混同しない。無限遠6点は全て滑らかな曲面に対応する。唯一の節点の二原像は `[0:(−3540±360√−222)/77:1]` で、この二点を貼る射影完備化は算術種数10となる。

Kummer関数h=c/p³は十単純零点、極位数(3,2,2,1,1,1)を持つ。c=1切片はhの逆数の三乗根による連結三重被覆で、15分岐点から種数40。四つの有理零点(5/16,0),(3/4,0),(2,0),(0,−1/100)は因子計算に含める。これらを一括して滑らかな曲面moduli外とはしない。r=1という表示の境界と全方向対のmoduliの境界は異なる。

rank証明では12×6の実tensor行列の二つの6次minorから共通因子C²を除き、p=1で `(E,G,D₁,D₂):C^∞=(1)`、指数7をQQ上で確認する。展開済みの巨大なBézout係数は再生成可能なので保持せず、小さい入力生成コードを用いる。残るtrace零の追加有理点はQQ上の階数4,5,6、他の有限軌道は現行のboundary証明に依存する。

長さ5を外れ得る同型類は有限である。四次切断o₄自身の非零性では足りず、二次像全体による商への像を調べる。主sliceの整曲線上の真の閉集合は有限、slice外も11軌道だけであることから従い、大域coarse空間の存在は使わない。零点数・所在・位数と、零点での高次環はまだ分からない。 種数9から、二次零条件を保ち同型類が変化する曲面族の射影基底Bは、商曲線への次数dについてg(B)−1≥8dを満たす。有理基底上の族は一般同型類が一定となる。下限9は鋭く、正規化上でp=r=1,s=0,c=hを係数再帰へ代入し、滑らかな非空開へ縮めると次数1の非定数族が得られる。四次零部分は粗曲線上の有限有効Cartier因子となる。ただし値束 `(L∨)^4⊗(W/imQ)` は短い点とμ4三点で降下しない。短い点ではPoisson指標χに対してfiberは 自明指標1コピー・χ指標3コピー・χ²指標2コピー、枝tはχ²なので、同変成分はf₀(t³), t²f₁..₃(t³), tf₄..₅(t³)となる。split nodeの粗押下げはA⊕B^5、BはAの正規化で、節点fiber次元は11である。μ4三点の有効μ2では正負各3次元。切断の零idealが(t^m)、粗座標u=t^eなら粗零idealは(u^ceil(m/e))。この格子を保って内在的点模型または実orbitを計算する。

### μ4三点の実四次非消滅とblow-down入力

`P₃(t)=3t³+944t²+143600t+4400000`、p=269、t=220、k=F₂₆₉[w]/(w²−2)を用いる。A=x⁴+105x²u²+123u⁴、B=229x⁵u+125x³u³+132xu⁵。八本の非交叉例外曲線と28本の直線曲線を36個の二次・三次グラフとして保持し、30交比、全一般位置条件、反標準次元2,4,7、重み6の階数22、元の次数18関係式を独立checkerで検証した。L₁₂制限は元のx,u,yとz符号を固定する。全Poisson恒等式のκ=258+155wからQ=Q_u/κとする。P₃′(220)=67、36個の7×7Jacobian、κのノルム222はいずれも単元で、固定した標数0のμ4曲面への非分岐持上げが可能である。詳細証明は `kuznetsov_mu4_blowdown.tex`、完全入力は `ku_mu4_blowdown_p269_quadratic.json`、再計算は `verify_kuznetsov_mu4_blowdown.py`。この入力だけで実四次値や標数0の三次消滅を主張しない。

実orbitは関係次数6・h⁵精度まで全鎖検査を伴って再生成し、NC生成元をh²まで正規化した。`ku_mu4_degree_one_fourth_p269_quadratic.json` の五段核を独立な可換gaugeで検算すると、正指標の三汎関数で `Λ(G₄)=(103,224,135)`、したがって四次障害は `−Λ(G₄)=(166,45,134)≠0 mod269` となる。Jacobianの15次minor224、全二次像を加えた17次minor249、正・負指標の3次minor266,153、四次列を加えた4次minor229を保持する。三次残差c=0と負指標のV係数0、三成分の素体降下も確認した。全orbit・全鎖検査はproducer、核・gauge・商とminorは `verify_kuznetsov_mu4_fourth.py` が担当し、後者を別担当と主担当でも実行した。

算術持上げの核心は `lem:ku-fourth-before-cubic-trivialization` である。偶比較座標で `p(h)=hD+h²E+h³H+…`、shadow座標t=O(h³)なら、`[G₄]=−r₄(D)−2q(D,H)−q(E,E)`。従って完全二次像を割れば三次類を消さずに真の四次商障害を得る。μ4で三次残差がcUなら負指標は−8c²Vとなる。この補題と単元minorを使うため、剰余体での三次消滅を標数0の未補正弧へ移す必要はない。P₃は法17で根を持たず既約であり、数体の埋込みを通じた共役で三つの複素曲面全てに非零性が移る。`thm:ku-mu-four-length-five` により各固定環は `C[[a,b]]/(ab,b²,a⁴)`、長さ5、Hilbert関数(1,2,1,1)、socle次元2で、非定数の形式固定曲線はない。

四次零因子の探索からμ4三点を除くことはできたが、三点の標数0での四次ベクトルの閉式、普遍四次公式、残る零点と消滅位数は未決定である。完全二次像で割る抽出補題は一般の偶比較に使える。一方、混合像CUだけで割る従来の短い例へ適用するときは、汎関数がVも消すこと、または指標による分離を別に確認する。

### 次数1の内在的貼合せと有限点入力

`kuznetsov_intrinsic_point_gluing.tex` では、反標準基点p₀と `T=L_O(−⊗ω⁻¹)=S_Ku⁻¹[2]` に対し `N_p=T(I_p)` を構成する。p₀のKoszul列に全導来evaluationを施すと `N_(p₀)=j!O=Cone(O→ω[2])[−1]` となる。基点ではH⁰(I_pL)だけでなくH¹(I_pL)=Cも残るので、通常のevaluationのcokernelで代用しない。Tの自己同値性、Ext²(I_p,I_p)=0、Ext¹=T_pXから、標識付き対象変形の通常同型類はX̂_(p₀)となる。スカラー自己同型1+m_Rを持つ群oidは別に保持する。

短例では `p(a,b)=[a:b:−6:c]`, `c²=144+12A(a,b)−2B(a,b)`、c≡12という有理数形式chartが使える。Bertiniは(a,b)↦(−a,−b)、μ3は(a,b)↦(ζa,b)。規格化Poisson座標との接尺度・高次移送は未照合である。点層の切断加群はQ[[a,b]][t]であり、次数1のtを保持する。これを表す8×8行列因子化は `verify_kuznetsov_point_input.py` でQQ上の全成分恒等式・内部次数・増大写像を検算した。`prop:ku-point-mf-window` は標準MFの内部シフト(2)をN_pへ同定する。有限P解消の項はV, V(−1)^2⊕V(−3), V(−2)⊕V(−4)^2, V(−5)。ShamashのG₃=W(−5), G₄=W(−8)から `q coker(d₁₀)=qM_p(−1)[−1]`、窓とrotationから `Ψ(N_p)=q coker(d₁₀)(2)` を得る。基点でもqM₀=qk(−1), ΨN₀=qk[−1]が一致する。窓・mutation・rotationの規約と有限coneによるorbit構成は解決したが、実MF合成と右KuへのPoisson接尺度比較は未実装。任意Artin環上の絶対特異圏全体のOrlov同値を仮定せず、固定dg窓の係数拡大を使う。

貼合せ圏C=⟨K,e⟩、C₀=Cone(jN→e)に対し、S_Ce=C₀、S_CjX=Cone(C₀⊗RHom_K(X,N)^∨[−1]→jS_KX)。evaluationとSerre pairingを保って反復すると、m≤6の反標準orbit積は六対象S_K^rN（0≤r≤5）のdg合成とS_Kの写像作用から得られる。基点のTate解消による全Hom cohomology次元は六対象間96、eへの貼合せ16、End(e)1で計113。これはstrict dg模型の次元ではない。内部shiftのみの次数0..6の列(1,1,2,2,1,1,0)は実orbitの(1,2,4,7,11,16,22)と異なる。

点chartのPoisson式は `(c/12)(d_xb−d_ua)∂a∧∂b`。点rayの楕円対数は `t−A(D)t⁵/120+B(D)t⁷/1008+…` で三次補正がない。Hesse行列の余核線束は−3q、行列式振幅hは `3log(q)=h+κ(κ³+8)h⁵/80+…` を満たす。幾何的な一次同型を右Ku貼合せのKS尺度と同一視する比較は未完了。固定反標準曲線と右直交へのSerre移送を先に照合する必要がある。本文の `kuznetsov_point_calibration.tex`、checkerは `verify_kuznetsov_point_calibration.py`。

この構図の先行研究はRains 1907.11301v1 Theorem 4.30とRemarks 1–3、および統合原稿2504.16187v1 Theorem 11.31である。古典companion、反標準曲線上のqによる貼合せ、可換点のCone(tr)[−1]は既知であり、全Artin普遍性はRemark 3の示唆だけから引用しない。内在的点模型と今回の四次計算の包括的新規性は未確認。

特異反標準曲線についても `prop:ku-point-gluing-integral-fibres` が適用できる。L·E=1から全Eは整で、Cartier・adjunctionによりGorenstein種数1、pencilの基点schemeの長さ1からp₀は各Eの滑らかな点となる。p≠p₀では `N_p=i_*(I_(p/E)(p₀))`。次数0の階数1捩れなし層qに対しχ(q(−p₀))=−1とH⁰=0を用い、coherent Serre双対からHom(q,O_E(p₀))を1次元とする。非零射の長さ1のcokernelが一意なpを定める。q=O_Eはp=p₀に対応し、右射影後は全Eについて共通のN₀となる。非局所自由層へベクトル束Riemann–Rochを適用しない。Abel対応はAltman–Kleiman Example 8.9(iii)に既知である。相対族の比較は `kuznetsov_gluing_abel_blowdown.tex` に完全な証明を置く。`p↦N_p` は固定Kの単純対象のrigidificationへ開埋込みで、普遍族Nがその開gerbeを `X×B G_m` へ中立化する。`S=Bl_(p₀)X`、`f:S→P(H⁰L)`、tautological商Qについて `b*L=O(E₀)⊗f*Q`。相対Abel族Aの射影は `j*i_*A=N_S⊗f*Q⁻¹`、`j!i_*A=N_S⊗b*L⁻¹` なので、右射影は `N⊗pr₂*L⁻¹` の引戻しとなる。相対Picardの零断面はN₀へ縮約され、適切な中立化でgerbeの射は `b×id_(B G_m)` となる。左射影のE₀上の線束次数−1を忘れて同じ普遍族とは扱わない。点開部分は縮約先のY開と部分的に重なるため、全simple moduliでは閉でなく、全成分でもない（`prop:ku-nonpoint-contraction-open`）。固定Xの点模型の全相対自己同値商は下記の核モジュライにより構成する。一方、曲面全域のNC Abel heartは、後述の臨界点での三次軌道障害により存在しない。

### 古典族が動く場合の正規化とAbel右射影

完全な証明は `kuznetsov_gluing_relative.tex`。任意のC-scheme T上の滑らかな次数1族f:X→Tに対し、L=ω⁻¹、V=f_*Lとする。evaluationの零点は基点断面zとなる。そこでの微分 `V⊗(z*L)⁻¹≅z*Ω¹_(X/T)` の行列式から `det V≅z*L`、Koszul列と左mutationから `N_z≅N₀⊗f*(det V)` を得る。固定曲面で省略できたこの線束は動く族では保持する。パラメータ側のL⁻¹をtensorしたN^canは基点で自然にN₀となる。

自己Homの単位のconeは階数2ベクトル束Eの[−1]シフトである。任意の平方零ideal Jについて障害Ext²は零、持上げ差はE⊗Jであり、点族のKSはベクトル束の同型となる。スカラー自己同型の持上げとgerbeのétale局所中立化を用いて形式的étale性を得る。幾何点での単射性と合わせて、相対点族はrigidified単純対象モジュライへ開埋込みとなる。N^canはその開gerbeを中立化する。

非被約基底上の右射影は、対象の幾何点での一致から推論しない。S=Bl_zX、例外因子E₀、W=b*L、Q=W(−E₀)とし、A'=i_*A⊗Qと置く。グラフidealの完全列から `Rq_*A'=[Q→W]=k_*W_E[−1]`、射影三角から `j!A'→N_S→k_*(N₀,E⊗W_E)` を得る。最後の射の随伴をE₀へ制限すると、各幾何点で回転の逆を施した三角形のH⁰がI_pの非零スカラー自己同型を強制する。perfect coneと導来Nakayamaにより随伴射は任意の非被約E₀上で同型であり、Cartier制限三角から `j!A'=N_S(−E₀)`、従って `j!i_*A=b*N^can` となる。

相対blow-upの任意基底変更との可換性は一般論として仮定せず、基点近傍がA²_Tのétale chartを持つことから証明する。Altman–Kleimanの相対Abel同型と上の右射影により、相対compactified Picardの零断面はzへ縮約され、gerbeの射は適切な中立化でb×idとなる。構成は古典族の全Isomに自然なので、古典モジュライstackへ降下する。Morita自己同値は一般には標準点開部分を保たず、下記のrotationが互いに異なるchartを与える。固定した複素Xの全自己同値による像chartはU_mへ分類した。さらに下記の動く全核認識により、任意の局所Noether基底で同値の像chartと局所定数な整数を認識し、実核による局所幾何化を持つ次数1残余圏の古典companionも大域降下する。比較核の大域化の必要十分条件は下記の二障害で判定する。全nc族の局所幾何化と一般の圏の形式に現れる障害類の範囲は残る。局所幾何化済み許容Abel族の両障害は、下記の単純対象モジュライとdeterminantにより消滅する。

### 点gluingの代数族と反標準heartの存在範囲

完全な証明は `kuznetsov_gluing_nc_chart.tex`。Kの生成元GとB=REnd(G)、M=RHom(G,N)から相対三角dg代数 `A=[[B,0],[M,O_X]]` を作る。二つの対角冪等元による対角bimoduleの三角形がsmoothnessを与え、全X上にC_X=Perf(A)と例外対象eを得る。残余圏はK_X、基点ではe↦O_Xの標識付き同値がある。このdg族の全域的な存在は、反標準heartの全域的存在を含まない。

実Abel族の存在には既存の実companion chart T→V を使い、古典点v=[X]の実ファイバーS₀=T_vを取る。実残余同値でj!OをKへ移し、単純対象の開埋込みにより `N_(S₀)≅a*N⊗H` を得る。Ku固定接比較によりaは基点でétale。Hを自明化した近傍SとU=a(S)に対し、全射étale S→Uとe↦Oの実Morita同値が得られる。Hを残したままではe↦O⊗H⁻¹なので、構造対象の標識を省略しない。形式同型から実Abel族を代数化しているのではない。

heart認識の核心は、Grothendieck圏を全射的に生成する反標準軌道P_m=H^(-m)Oから標準aisleを回収する補題である。heart対象をP_mの直和で順次覆い、次数≤0の左無限解消の有限brutal下切断とfiltered homotopy colimitを使う。一般のD≤0対象も実際の次数≤0複体を選んで同じ操作で回収する。反標準軌道を保つMorita同値とその逆はInd圏のaisleを保ち、従ってt-exactとなる。非正則基底の全coherent対象をperfectと見なす必要はない。標準cohomology切断の逆向きの射をcolimitに使わない。

Čech積上のMorita同値をheartへ制限し、Mattis–Weiß Proposition A.2の導来普遍性でその標準導来延長と元の同値を自然変換・全coherence込みで同定する。これによりAbel族とperfect核がUへ有効降下する。U上でKuはK_Uへ同定され、基点完成はframed Ku固定Abel変形の同型類を表す。定義したAbel実現のInd圏のheartは `σ=S_C^(-1)[2]` とeから一意なので、全てのAbel実現開を貼り合わせた最大開U_X^Abが定まる。実Abel族を得た後に既存の反標準有限表示補題を適用すると、`R^can=⊕H⁰RHom(e,σ^m e)` は次数別局所自由・アフィン局所で右Noetherかつ有限表示となり、QGrからAbel族を復元する。最大開は反標準pencilの全臨界点を避ける。その逆の包含は下記の相対section復元で証明し、固定Xについて `U_X^Ab=U₀` を得た（`thm:ku-maximal-abel-noncritical`）。指定Rains heartの反標準豊富性は一般には失敗するが、この別heartの存在とは両立する。非臨界開上の任意Noether基底射に対して実πΓ同値・perfect核とAbel降下があり、固定点・Artin・相対族の入力と証明は下記で区別する。

### 全点の通常Morita変形と点開部分の同値

`kuznetsov_gluing_deformations.tex` では、全pで `Def_(X,p)≃Def_(C_p,e)^Mor≃Def_Cp^Mor` を通常Artin同型類関手として証明する。三角対角から `HH(C_p)→HH(K)⊕C→RHom(N_p,N_p)` を得て、中央の次数零写像はscalar作用の差である。従ってHH⁰=C、HH²は `0→T_pX→HH²(C_p)→H¹(T_X)→0`、他次数は零。全X上でもこれらはO_Xと階数10の束となる。全変形の復元にはeの一意な持上げ、残余圏の全Artin古典復元、単純対象の開埋込み、比較核のHH¹剛性を使う。局所Artin線束は自明化できるが、選択の1+m_Rとscalar 2自己同型は残す。

`kuznetsov_gluing_point_equivalences.tex` は局所Noether基底の相対点開部分を保存する同値を `Isom_T(X,Y)×Pic(T)` と同定する。点開から得られる古典同型は反標準基点を保つ。基点対象のcross-Homの次数零は基底線束Hを回収し、Hを除けば全導来圏のO保存同値へ延ばせる。反標準aisleとsection環から古典pushforwardと認識し、HH⁰=O_Tによって自然同型も線束同型そのものと分かる。自己HomだけではHを検出できない。体上の点開部分の安定化群はAut(X)であり、U_X^AbはBertini対合でも保たれる。点開部分の保存は追加仮定である。固定した複素Xでは次項の全自己同値定理により像chartをU_mへ認識する。固定Xの任意局所Noether基底では、次項の相対全群stack Γ_X×BG_mにより、標準点開全体の保存条件は局所定数の指数mが恒等的に零となることと同値である。X自身も動く族では `thm:ku-moving-full-equivalences` が全核を認識し、同じ保存条件を与える。古典同型fは実際のS射であり、局所定数なのは整数mである。

### 残余数値格子、全自己同値群と非点対象

証明の正本は [数値作用](../papers/sections/kuznetsov_gluing_numerical_actions.tex) と [rotation chart](../papers/sections/kuznetsov_gluing_rotation_charts.tex)。固定した滑らかな複素次数一曲面Xを扱い、全p∈Xに適用する。非臨界条件は数値格子と点対象の交叉判定には不要である。

`K₀(X)→Z⊕Pic(X)⊕Z, v↦(rk,c₁,χ)` は整数上の同型で、K=O^perpのK₀はχ=0のkernelとなる。L=−K_X、L²=1よりc₁=α+dLは整直和、α∈L^perp、d=c₁·Lである。従って `K₀(K)=Knum(K)≅E₈⊕Z²`、Euler形式は `χ((α;r,d),(β;r′,d′))=−α·β−rr′−r′d−dd′` となる。交代部分のradicalがE₈、その両Euler直交補がrank二の因子なので、混合項を持つ等長写像はない。全Euler等長群は `W(E₈)×C₆` である（`thm:ku-numerical-euler-isometries`）。Picard markingとO(E₈)=W(E₈)はDolgachevの既知結果であり、全W(E₈)の実自己同値による実現は結論しない。

実rotation `T=S_K⁻¹[2]` はE₈上恒等で、`(r,d)↦(−d,r+d)` と作用する。`[N_p]=(0;0,1)` の六軌道の(r,d)は `(0,1),(−1,1),(−1,0),(0,−1),(1,−1),(1,0)`。任意exact enhanced自己同値Φについて、点数値類を標準類へ戻す指数κ(Φ)∈Z/6が一意に定まる（`thm:ku-numerical-point-orbit`）。Tの実関手としての周期はT⁶≃[2]なので、整数代表の変更はeven shiftを残す。κ([1])=3であり、`[T^aN_p[b]]=[N_q]` が数値的に要求するのはa+3b≡0 mod 6だけである。

実Bertini公式 `S_K³≃β*[5]`、従って `T³≃β*[1]` は既知である。主引用はElagin–Schneider–Shinder, [arXiv:2512.05064v1](https://arxiv.org/abs/2512.05064v1), Lemma 3.17、一般入力はKuznetsov–Perry, [arXiv:2109.02026v2](https://arxiv.org/abs/2109.02026v2), §5.1・Corollary 5.3。同じ式とscalar比較はLin–Rampazzo–Zhang, [arXiv:2609.10344v1](https://arxiv.org/abs/2609.10344v1), Proposition 4.1を参照する。固定Xでparity核の同型を一つ選び、N^canの対角Bertini線型化と組み合わせる。任意のNoether係数基底変更には同じ核を引き戻す。

標準点開部分をU、`T^a[b]` による像をU_(a,b)とすると、`U_(a,b)∩U≠∅` の必要十分条件は `a=3r,b=−r`。数値類のrank零からa=3rを得た後、Tを戻した `I_(β^r p)[r+b]≃I_q` のcohomological次数がr+b=0を強制する。普遍族の実同型により交叉はschemeとしてβ^rのグラフとなる（`thm:ku-rotation-point-charts`）。gerbeの比較は `(p,H)↦(β^r p,H)` で、線束の射とscalar自己同型を保持する。共通表示N_(m,0)への実同型を介して比較を定めるため、三重交叉のcocycleも満たす。幾何点の集合だけから非被約基底上の射の一致を推論しない。

| 区別する対象 | 現在得られた記述 |
|---|---|
| 全自己同値による点の数値類 | C₆の六軌道。`thm:ku-numerical-point-orbit` |
| rotationとshiftによる実際の開部分 | m=a+3b∈Zで添字付ける互いに素なU_m。`cor:ku-rotation-chart-orbits` |
| 上の開部分のshift軌道 | [1]がm↦m+3と作用するので三種。全モジュライの商stackや成分数の主張ではない |
| 全enhanced自己同値群 | AutMor(K)=Γ_X≅Aut(X)×Z、T=(id,1)、[1]=(β,3)。`thm:ku-full-autoequivalence-group` |
| 数値作用のkernelと像 | kernel=〈[2]〉、image=Aut(X)のE₈上の像×C₆。`cor:ku-full-numerical-kernel` |
| 全相対自己同値群stack | underline(Γ_X)×B G_m。locNoether基底・基底変更・合成・線束の同型を保持。`thm:ku-relative-full-autoequivalences` |
| 固定XのO標識付き点模型のstack | [X/Aut(X)]、許容Abel部分は[U₀/Aut(X)]。étale局所的な点模型のstack化。`cor:ku-fixed-point-gluing-stack` |
| 動く曲面族の全Morita核 | Isom_S(X,Y)×underline Z×B G_m。実際のS同型f・局所定数m・線束Hと全自然同型を認識。`thm:ku-moving-full-equivalences` |
| 動く局所点貼合せstack | 古典stack上の普遍点付き曲面𝓧。O標識後の同値群oidは点を保つ古典Isom。`cor:ku-moving-pointed-gluing-stack` |
| 次数1の古典companion | 実核によるétale局所幾何化を仮定して曲面を大域降下、𝔘^geom_(2,1)→𝓓_(2,1)。比較核の大域化は含まない。`thm:ku-degree-one-companion-descent` |

Γ_Xの記述は自然同型類の群についてである。Γ_X内のUの安定化群はAut(X)で、標準点族の二対象の同一視は古典自己同型によるものに限る。scalar 2自己同型は消していない。Bertiniは臨界スキームZを保つので、全ての比較はAbel実現開 `U₀=U_X^Ab` へ制限できる（`cor:ku-rotation-abel-chart-orbits`）。

**全自己同値の認識。** [証明の正本](../papers/sections/kuznetsov_gluing_full_autoequivalences.tex) は `thm:ku-full-autoequivalence-group`。κ(Φ)を除くとrankと反標準次数が保たれ、E₈作用はLを固定するPicard等長写像wへ延びる。Kuleshov–Orlov Propositions 2.9–2.10から、Φ(J_i)は新しい(−1)曲線上のO(−1)の偶数shift、Φ(O(−h)),Φ(O(−2h))はO(−h′),O(−2h′)の偶数shiftとなる。8曲線の交点数零から新しい平面blow-downを得て、Extの唯一の非零次数が全shiftを同期させる。IIのtilting代数の評価核はordered 8点を回収し、幾何自己同型fを得る。残る矢のscalarは頂点の共役なのでinner、ordinary双加群のtruncationで関手全体を同定する。従ってΦ=f_*T^mが一意に得られ、O標識付き(C_p,e_p)と(C_q,e_q)はq=f(p)の場合に限り同値である。U₀では復元したsection heartのO保存Abel同値にも適用する。証明は論文に置き、ここでは再開に必要な構造だけを保持する。

**全相対自己同値の認識。** [相対核の証明](../papers/sections/kuznetsov_gluing_relative_autoequivalences.tex) の `thm:ku-relative-full-autoequivalences` を参照する。固定Xの全相対perfect Morita自己同値は、任意の局所NoetherなC基底S上で、局所定数な(f,m)∈Aut(X)×Zと基底線束Hから `f_*T^m(-)⊗H` と一意に認識される。Pic(S)は線束と同型の群oidであり、群stackは `underline(Aut(X)×Z)×B G_m` となる。通常のスカラー剛性化をC上で先に同定するため、Sの被約性・正則性・有限型性は不要である。O標識付き点貼合せの相対同値群oidはq=fpを満たすfの離散群oidとなり、これらの局所模型をstack化すると `[X/Aut(X)]`、許容Abel部分は `[U₀/Aut(X)]` となる。 可逆核はΛ-bimoduleの対象stack内の開であり、二つの随伴射のperfect coneの消滅が開性を判定する。自己ExtはHH(Λ)なのでTV Corollaries 3.22,3.24から得る通常の剛性化は接空間零のC上lfp空間となり、étale・離散となる。Γの実核を選ぶだけでなく、canonical束とmutationのevaluationが与えるAut(X)-equivarianceにより積のpentagonも満たす。基底変更は最初にC上で同定したstackへ評価するため、Sの閉C点による検出を仮定しない。非qc Sではmの像に全体有界性を要求せず、perfect性はS局所の意味である。

**固定曲面の点模型商と高次構造。** `thm:ku-relative-point-gluing-groupoid` では同値Fと比較Fe_p≃e_qを標識し、その比較を保つ自然同型を射とする。三角模型から得るΦN_p≃N_qがm=0・q=fpとHの自明化を強制するため、線束群oidだけでなく残余スカラーも消える。商stackはこの局所型の族についての主張で、固定Kの大域標識付き問題や全NCモジュライとは異なる。HH²(K)=C⁸は非零であり、導来自己同値stackのétale性は従わない。動く基底でも相対HH¹=0だけではflatnessやétale性は出ないため、下記の全核認識は比較射自体をproper点開部分によって同型とする。

**動く曲面族の全核認識。** 正本は [動く曲面族の全Morita同値](../papers/sections/kuznetsov_gluing_moving_equivalences.tex) の `thm:ku-moving-full-equivalences`。任意の局所NoetherなCスキームSとsmooth properな次数1族X/S,Y/Sについて、全相対perfect核は `f_*T_X^m⊗H` であり、fは実際のS同型、mは局所定数な整数、Hは基底線束である。同じ(f,m)の自然同型は線束同型そのもので、核の合成と任意の通常の基底変更に両立する。非qc Sではmの全体有界性を要求せず、perfect性は基底上局所的とする。導来tensorによる基底変更は使うが、導来基底上の分類を主張してはいない。

**proper開部分と有限型普遍族を使う理由。** `lem:ku-proper-point-opens` は、同じ相対単純対象モジュライに入る二つのproperな開部分について、交叉の両補集合のproper像を除くことで最大の一致開を与える。集合像と体拡大後の非空性だけを使うので、この開は任意の非平坦な基底変更で引き戻され、非被約構造も保つ。これと相対点開部分保存同値の認識から、各 `j_m:Isom→E` を開埋込みとする。有限型Hilbert普遍pair上のEで複素点の二曲面間の分類を用い、Jacobson性によって開部分の全被覆と非交叉を示してから一般Sへ引き戻す（`prop:ku-moving-equivalence-rigidification`）。S自身の閉C点検出やIsom/EのS上のflatnessは不要である。複素点の分類はKOと配置代数の積で曲面と核を同時に回収し、形式Artin同値類を未切断群oidへ読み替えない。mixed kernelの代数性はTVの一般基礎環に対する既知定理を使う。

**動く点付きstack。** `thm:ku-moving-point-gluing-groupoid` は全O標識付き同値群oidを `q=f∘p` を満たす古典同型fの離散群oidへ同定する。三角貼合せの評価homotopy fiberからm=0が出て、相対点開埋込みのmonomorphism性が非被約基底上でもq=fpを与え、構造対象標識がHを自明化する。`cor:ku-moving-pointed-gluing-stack` により、étale・fppf局所点模型のstackは古典普遍曲面𝓧→𝓓_(2,1)となる。固定X₀のresidual gerbe B Aut(X₀)への制限は[X₀/Aut(X₀)]、特定の曲面との同定を保持するSpec C→𝓓_(2,1)の2-fiberはX₀であり、この二つを区別する。任意のnc族の被覆を示すものではない。

**古典companionの降下と比較核の障害。** `thm:ku-degree-one-companion-descent` は、S-linear smooth proper圏がétale局所で実際の相対perfect核P_iによりK_(X_i)へ同定されることを仮定する。重なりの `P_jP_i⁻¹` から取り出した古典同型f_ijは実射としてcocycleを満たし、相対反標準束の自然性と偏極proper族の有効降下により曲面X_Aを得る。これをIIの幾何化開へ適用して `ρ_Ku:𝔘^geom_(2,1)→𝓓_(2,1)` を構成し、可換零切断では恒等、既存の粗射にも一致する。この降下定理自体は実相対核を仮定する。下記の幾何的locusの開性は，相対smooth proper族と許容Abel族について，幾何ファイバーの条件からその核を得る別の論証である。古典降下後も遷移核 `T^{m_ij}⊗H_ij`、整数のČech cocycle、線束の三重交叉上のtensor比較とcoherenceが残る。古典companionの存在と大域的なMorita比較核の存在は別であり、後者の存在条件は下記の二障害で判定する。

**比較核の二障害。** [比較核の障害](../papers/sections/kuznetsov_gluing_kernel_obstruction.tex) の `thm:ku-global-kernel-obstruction` が正本。古典companionをX/Sへ同定すると、比較核stackはmonoidal自己同値 `underline Z×BG_m` のtorsorとなる。遷移 `T^{m_ij}⊗H_ij` は整数cocycleと、`H_jk⊗H_ij≃H_ik` および四重交叉の結合則に分離する。これが `a∈H¹_et(S,Z)` と `b∈H²_et(S,G_m)` を定め、大域perfect比較核の存在はa=b=0と同値である。固定被覆の全H_ijが自明であることや、H²全体がその被覆のČech cohomologyで計算できることは仮定しない。通常の基底変更と両立し、既に与えられた圏の核だけを降下する。

**整数側が消える範囲と反例。** 正規locally Noetherian Sでは `H¹_et(S,Z)=0`（SGA 4, IX, Prop.3.6(ii)）。各連結成分の生成点jに対してZ=j_*Zで、H¹が生成点のH¹へ単射となり、profinite Galois群からZへの連続準同型が零である。非正規な平面三次曲線 `z(xy−z²)=0` では二成分が二節点で交わる。一方の節点を除くUと他方を除くVは連結だが、交叉は二成分である。交叉上の平行移動量を0と1にすると大域切断を持たないZ-torsorが得られる。この例は群の非消滅を示し、指定類を持つAbel曲面族の存在までは示さない。

**gerbeと生成元の区別。** bをH²(G_m)のtorsion部分へ制限しない。Toënのderived Azumaya理論では非torsion類もあり、一般の圏の効果的降下と、単一dg代数で表す大域compact生成元は異なる。後者の既知定理にはqcqs仮定がある。本件の整数因子はrotation Tであり、derived Azumayaのshift整数と同一視しない。与えられたAへの障害判定から、任意の(a,b)の許容Abel実現は結論しない。

**大域対象のdeterminantによる制約。** `thm:ku-global-object-gerbe-bound` はa=0後にgcd(r,d)b=0を与える。`thm:ku-global-object-euler-gerbe-bound` は、基点断面zで正規化した `D_i=det N_i⊗f*(det Lz*N_i)⁻¹` がweight零となりX上の線束Dへ降下することを用いる。c=c₁(N_i)、ε=χ(N,N)と置くと、χ(N_i⊗D)=c²+r(c²+d)/2、ε=−r²−rd−c²。既存rb=db=0と合わせてεb=0、従ってgcd(r,d,ε)b=0を得る。ε=−1ならweight一の線を明示できる。実Abel族ではB₁が階数二・次数零で、一般Serre coneから自己Ext(1,2,0)とε=−1が従う（`lem:ku-admissible-gluing-self-ext`）。このdeterminantの議論は一般の大域perfect対象にも適用でき、次の整数消滅とは独立である。

**変形障害のない単純対象と全基底での整数消滅。** `prop:ku-unobstructed-object-integer-obstruction` は、大域perfect対象Nの全幾何ファイバーがsimpleかつuniversally gluableでExt²=0なら、任意locally Noetherian複素基底上でa=0を与える。smoothな古典曲面stack上のscalar-rigidified対象moduliをMとし、回転商Q=[M/Z]を取る。LieblichのTheorems 3.1.1, 4.2.1とCorollary 4.3.3によりMはsmooth。有限型test chartではE,T^rF（0≤r<6）の振幅が一様有界なので、T⁶=[2]を使うとIsom(E,T^mF)が非空となるmは有限個である。個別Isomの有限表示性とrigidification後のmonomorphism性からQの対角はquasi-compactかつseparatedとなる。normal locally Noetherian quasi-separated stackに対するBrochard Theorem 4.3.2により普遍整数torsor M→Qが自明で、Nの局所像から作るS→Qへの引戻しがaを消す。元のSのnormal性、cohomology振幅の局所定数性、全基底共通の有限振幅、相対T⁶同型の大域選択を用いない。higher Extの消滅も仮定せず、small extensionのExt²障害だけでsmooth性を得る。一次資料の版・頁・適用条件は [文献ノート](literature.md#比較morita核の大域化障害) に整理した。

**局所幾何化済みAbel族の大域核。** `cor:ku-admissible-global-kernel` は、実相対perfect核によるétale局所幾何化を持つ次数一許容Abel族について、全locally Noetherian複素基底でa=b=0を与える。大域対象N=j!eの自己Ext(1,2,0)が上の整数消滅の仮定を満たし、ε=−1のdeterminant線が残るスカラーgerbeを中立化する。この結論は二次軌道による数値原始性にもcoherent層表示にも依存しない。全Abel族の局所幾何化は未解決である。既に局所幾何化されたAbel族の点開への所属は下記の二次認識で得る。

**perfect性と数値条件だけでは整数障害は消えない。** `ex:ku-perfect-object-nonzero-integer-obstruction` は上の二-gon曲線上で実際の圏族と大域対象を構成する。U=Spec C[u,v]/(uv)、U∩V=D(u)⊔D(v)とし、定数K_Xの遷移をD(u)上で[2]=T⁶、D(v)上で恒等とする。Toën Theorem 2.4で圏を降下させ、U上の次数0,1,2の複体P=[O→ᵘO→ᵛO]とV上のOを使う。PはD(u)上でO[−2]、D(v)上でOなので、I_x⊗PとI_xは大域perfect対象Nへ貼り合う。全ファイバーは非零で、局所K₀類は[I_x]、自己Eulerは−1だがaは交叉二成分上で6と0の非自明な整数cocycleである。節点ではN=I_x⊕I_x[−1]⊕I_x[−2]となり、simple条件とnegative Ext消滅を満たさない。これは許容Abel族の反例ではない。bounded perfect familyの振幅jumpが非正規基底の整数monodromyを吸収するという、単純な振幅正規化の本質的な限界を記録する。qcqs基底での単一生成元はToën Theorem 3.7の別入力であり、対象の降下にその選択は不要である。

**層shiftによる別の十分条件と、自己Eulerの数値的限界。** `prop:ku-sheaf-normalized-kernel-obstruction` は共通非零数値型の局所像が非零flat層F_iの局所定数shift s_iである場合を扱う。数値作用でm_ij=6n_ij、幾何ファイバーのT⁶=[2]でs_j−s_i=2n_ij、従ってm_ij=3(s_j−s_i)はcoboundaryである。この判定はsimple条件やExt²消滅を要求せず、上の普遍moduliによる判定とは異なる十分条件である。またRHom(N,N)自身はscalar weight零なので、そのdeterminantから直接weight一の線は得られないが、基点正規化determinant Dを介すれば自己Euler数をgerbe消滅に使える。自己Euler−1だけから原始性への短絡は誤りであり、norm2のE₈ root α₀について(α,r,d)=(2α₀,3,0)はχ(v,v)=8−9=−1だがg=3である。このclassのsimple対象や実Abel実現の存在は主張しない。実Abel条件は後述の二次軌道によりこの数値例を排除する。

**直接の点対象認識を妨げる縮約模型。** [非点対象の節](../papers/sections/kuznetsov_gluing_nonpoint_models.tex) の `prop:ku-nonpoint-contraction-model` を参照する。(−1)曲線Eをπ:X→Yでqへ縮約し、F_E=Lπ*I_qと置くと、これはKの層であり、非分裂列 `0→O_E(−1)→F_E→O_X(−E)→0` を持つ。class(F_E)=class(I_p)、selfExt次元(1,2,0)だが、非零torsionがあるためI_pではない。普遍Y族Lπ*I_Δから対象moduliのY開を得て、X開との交叉はX\E≅Y\{q}。横断DVRの二つの特殊化により、剛性化したsimple対象moduliは非分離である（`cor:ku-point-moduli-nonseparated`）。Tを施してNの点数値類にも同じ障害を移せる。全自己同値は例外生成系全体と積を保つため、この非点対象の存在は全群分類と矛盾しない。

**縮約対象の二次Abel障害。** 同節の `lem:ku-simple-gluing-second-cone` は、自己ExtがCとW[-1]だけの一般Nに `A_N→W⊗W→B₂(N)` を与える。A_N=RHom(S_K N[−2],N)であり、第二射は実軌道積である。二次集中はA_Nの次数0,1への集中とH⁰u_Nの単射性に同値。N_E=T F_EではG=O_X(−E)、M=L(−E)に対しRΓM=0、評価coneからH⁻¹N_E=G、H⁰N_E=Mとなる。従って `H⁻¹A_E=Hom(F_E,G)=Hom(I_q,I_q)=C`、`H⁻²B₂(N_E)=C`。B₀,B₁は次数零なので最小内部次数は二である。A_Eの全次元やH⁰u_Eの階数を決める必要はない。

**一次・二次軌道による数値認識。** `thm:ku-abel-numerical-point-orbit` を参照する。Nの自己Ext形(1,2,0)は実Abel一次軌道から従う。Euler格子で[N]=(α,r,d)、F=T⁻¹N=(α,r+d,−r)とすると、Z²部分の `(r+d,−r)Q(r,d)^t=0` によりχ(F,N)=||α||²。一般二次coneはχ(B₂)=4−||α||²を与え、Abelのχ(B₂)=4からα=0となる。自己Euler数−1を合わせてr²+rd+d²=1、従って六つの点数値回転類と原始性を得る。この結論にcoherent層表示は使わない。先のg=3・自己Euler−1の数値例はχ(B₂)=−4なのでAbel二次条件を満たせない。下記の二次認識は、この数値正規化後の対象を実際の点idealの偶数shiftへ移す。

**階数一の全層locusの認識。** `thm:ku-simple-acyclic-rankone-classification` により、単純・非輪状・rank1・c₁=0のcoherent層FはI_pまたはF_Eに尽きる。非零torsion Tを持つ場合、非輪状性で商の点状欠損が消えてO(−D)となる。単純性でHom(O(−D),T)=0、非分裂性とRRで1≤L·D≤1、従ってDは(−1)曲線、T=O_E(−1)となる。これは全次数のsmooth del Pezzoで成立する。次数一では `cor:ku-rankone-second-orbit-recognition` がH⁻²B₂=0を点型の必要十分条件にし、H⁻¹B₃=0を加えて非臨界Abel型を得る。Vは逆回転がこの層条件を満たす全開部分であり、任意locally Noetherian基底の導来幾何ファイバーで検査できる。開因子化とgerbe中立化による普遍族・基底線束の回収は `cor:ku-rankone-relative-finite-orbit-test` に置く。二次条件を持つ一般対象の層正規化は下記で扱う。別標識のnc実現をこの層分類だけから判定することはしない。

**HyperExtによる振幅上界と単回mutation。** 正本は [振幅とmutation](../papers/sections/kuznetsov_gluing_amplitude.tex)。曲面では `Σ_i dim Ext¹(H^iF,H^iF)≤dim Ext¹(F,F)` である（`lem:ku-amplitude-hyperext-bound`；既知入力はPirozhkov Lemma 2.25, Corollary 2.26）。自己Extの次数0,1,2が(1,2,0)で、全cohomology層に零次元部分層がなければ、非零層の個数nと上の和eはn+e≤3を満たす。単純性によって非零次数は連続し、振幅は高々二、e=2なら一つの層のshiftとなる（`prop:ku-amplitude-three-cohomology-bound`）。Kuleshov–Orlov Remark 2.5とCorollary 2.6の適用に零次元torsionの消滅が必要であり、この仮定やe=2を点数値類から導いたわけではない。また例外A∈K、χ(A,I_p)=0についてL_A I_pが単純なら、I_p自身または既知の縮約層F_Eだけとなる（`thm:ku-point-single-exceptional-mutation`）。Euler格子の偶性からrank Aは奇数、実Hom列の単純性からrank A·dim Hom(A,I_p)≤2となるため、非自明な場合はA=O(−E)[t]まで絞れる。複数回のmutationや一般の単純対象をこの構成へ帰着したとは主張しない。

**単純な反標準制限による点認識。** 正本は [反標準制限](../papers/sections/kuznetsov_gluing_anticanonical.tex)。F∈Kが[I_p]の数値類を持ち、ある滑らかな反標準曲線CでEnd_C(Li*F)=Cなら、F≅I_q[2k]、q∉Cとなる（`thm:ku-simple-anticanonical-restriction`）。曲線上のhereditary性と単純性から制限は次数零線束の偶数shiftである。shiftを戻すと他次数のcohomologyはCを避ける零次元層となり、主cohomology Gもdivisorial torsionを持たない。rank1、c₁=0からH²(G)=0となり、非輪状性のhypercohomologyが他次数を消す。F自身のcoherent層表示や自己Extの仮定を用いない点が要点である。

自己Ext(1,2,0)を持つFについて、反標準切断sはSerre双対を通じて交代写像 `Π_(F,s):Ext¹(F,F)^∨→Ext¹(F,F)` を与える（`lem:ku-anticanonical-ext-pencil`）。二次元なので階数は0か2で、制限の自己Ext次元はそれぞれ(3,3)か(1,1)となる。Πがsについて線型なので、どれか一つが非零なら滑らかなmemberでも非零となる。従って非零pencil部分はちょうどq≠p₀の点idealの偶数shiftである（`cor:ku-anticanonical-nonzero-point-recognition`）。実Abel族では数値正規化後にこの判定を用い、T⁶=[2]で偶数shiftを除き、三次軌道で非臨界性を判定できる。全Πが零の部分にはI_(p₀)とF_Eが共に含まれるため、零pencilそのものは点・非点を区別しない。

**制限の自己Ext次元だけでは振幅を認識できない。** 滑らかな楕円曲線上の互いに異なる次数零線束L₁,L₂,L₃は相互RHomが零であり、L₁⊕L₂[2a]⊕L₃[2b+1]はrank1・degree0・自己Ext(3,3)を保ちながら任意の振幅を持つ。この制限がX上へ持ち上がるとは主張しない。また主cohomologyに反標準divisor上のtorsionが残れば、商I_W(−L)のH²と隣接零次元cohomologyのH⁰がhypercohomologyのd₂で相殺され得る。従って制限と元の対象の振幅を同一視してはいけない。現在の一般認識は下記の中心作用とKoszul分裂を使ってこの障害を回避する。

**二次評価射から基点の回転軌道へ。** 正本は [一般の有限認識](../papers/sections/kuznetsov_gluing_zero_pencil.tex)。β:F L→TFとη_s=βsについて、βの前合成同型と切断の自然性からu(η_s)=TΠ_sを得る。自己Ext(1,2,0)の下ではH⁻¹B₂=ker H⁰uなので、全Π零とH⁻¹B₂=0は全η_s零を強制する。Ψ=qRΓ≥0の窓ではη_sは実際のs∈R₁の乗法である。RΓF=0が内部shiftのcutoff差を消し、mutationのO項はR-perfectなので消える。Rの二つの次数一元x,uは正則列で、商A=C[t²,t³]の正規化B=C[t]を使う。全x,u零の対象MはKoszul対象q_*Lq*Mの直和因子である。導手t²Bによってgraded torsion-free A加群をA(a)とB(b)へ分解し、0→B(−3)→A⊕A(−1)→B→0で[1]を内部shift(3)へ移す。Ψ(I_p₀)=q_*B[−1]からMは基点の回転の有限直和因子となり、単純性で一因子、数値点型で六の倍数の回転へ限られる。完備化からの降下や零ホモトピーの可換性は仮定しない。

**一般の有限判定と族。** `thm:ku-quadratic-point-recognition` は[F]=[I_p]・自己Ext(1,2,0)でH⁻¹B₂=0⇔F=I_q[2k]を示し、B₂の全次数集中は帰結となる。未正規化Nにはχ(B₂)=4を加え、H⁻¹B₃=0を加えると非臨界Abel型である。縮約層F_EはH⁻²B₂=Cに加えdim H⁻¹B₂≥2を持つ。`thm:ku-general-relative-finite-recognition` は任意locally Noetherian基底のperfect族を全導来幾何ファイバーで検査し、局所定数の整数m、点断面p、基底線束Hを回収する。代数閉拡大体への移送でJacobson性を使うのは有限型のspread先だけで、元の一般基底には使わない。全fiberが開chartに入ることから非被約基底自体の開因子化を得る。実étale局所幾何化済みAbel族のfull部分A^(O,geom)は普遍非臨界開Uに等しい。既存U^geomは選んだ零切断近傍の開であり、全Mの局所幾何化・被覆は未証明である。

**全次数での独立なcohomology認識。** `thm:ku-torsionfree-cohomology-point-recognition` は、全次数del Pezzoで数値点型・自己Ext(1,2,0)・全coho torsion-freeならI_q[2k]を得る。RΓF=0は不要。反標準制限のEnd≤3から層数≤3となり、二層以上なら制限のtorsionがEnd≥4を起こすため全て束となる。End≤2の楕円束はHN列とSerre双対で半安定、数値rank差とEndの予算から傾き差<1となり、隣接Ext²が消えて複体が分裂する。`prop:ku-no-zero-dimensional-torsion-recognition` はF∈O^perpを加え、零次元部分層なしへ仮定を弱めてI_q[2k]またはF_E[2k]を得る。追加の二層はrank一層と純一次元層だけで、台の反標準次数1、(-1)曲線または次数一の反標準memberへの帰着、非輪状性と次数比較で同じExt²を消す。全文証明はamplitude節に置き、ここへ重複させない。

**先行研究と族の射程。** KO原典のsmooth complex del Pezzoという仮定、次数1の基点の扱い、Propositions 2.9–2.10を確認した。Bertini公式と例外対象分類は既知入力であり、今回の全群分類の新規性は確定しない。Elaginの[2026-11-12講演告知](https://www.mathnet.ru/php/seminars.phtml?option_lang=rus&presentid=52682)にはShinderとの共同研究によるsmall-degree部分圏の自己同値群計算があるが、正確な次数・群・定理・証明は未確認である。固定Xの複素関手の自然同型類と、任意Noether基底の全関手・線束・2射のgroupoidを区別する。固定Xの後者に加え、Xも動く族の全核比較と、実核で局所幾何化された次数1の古典companionの降下も上記で得た。動く族のparity核の大域比較・基底線束とμ₂のcoherence、全nc族の局所幾何化とその境界は残る。局所幾何化済み許容Abel族の比較核は、基底のnormal性によらず大域化できる。本文の主要論証と入力格子を独立AIが点検したが、形式証明器・人間の包括的査読・優先権確認とは区別する。

### 幾何的locusの開性と比較近傍の不足

正本は II [幾何的locus](../papers/sections/kuznetsov_geometric_locus.tex)、III [幾何化Abel開部分](../papers/sections/kuznetsov_gluing_geometric_boundary.tex)、IV [shadow非延長](../papers/sections/kuznetsov_shadow_global_obstruction.tex)。相対smooth properなdg族A/Sについて、d=1,2の古典残余圏となる幾何ファイバーのlocusは開で、実perfect核によるétale局所幾何化と同値である。古典atlas Vとの混合核のscalar rigidification E_V→Sを構成し、任意のsource変形のExt²障害を古典KS同型で消し、HH¹=0で持上げの一意性を得る。Jacobson性を使うのは有限型古典atlasだけであり、Sは非被約・非qcな局所Noether基底でよい。HH¹消滅だけでétale性を結論しない。

全許容Abel問題の任意基底族では、相対対角のcompact性を定義から無条件に仮定しない。Artin基底ではcompact Homの基底変更、七軌道の還元生成、包絡dg圏の対角への冪零compact持上げで相対smooth性を得る（`lem:ku-admissible-artin-morita`）。IIの実核定理と既存のfull部分問題の認識を合わせると、任意代数閉K/Cの全framed Abel Artin群oidが点付き古典変形へ同定される。Iのaffine有限表示な混合対角により、この比較は `A^(O,geom)≃U→M^(O)_(2,1)` の開埋込みへ移る。全M自身の代数性は使わない。Uは有限対角を持つ滑らかで既約な十次元DMスタックで、companion射は相対次元二のsmooth射である。

任意の許容Abel族の幾何的残余ファイバーlocusはこの開の引戻しであり、その上で実核・一意な点付きcompanion・既存の大域比較核が得られる（`cor:ku-fibrewise-geometric-abel`）。局所基底の閉点が幾何的なら全基底が幾何化される。これは全Abel対象が幾何的だという被覆定理ではない。一般dg族のIIの定理と、Artin比較から全M族へ移すIIIの議論の仮定を混同しない。

**全幾何化部分の粗空間。** 固定曲面Xの点は古典stackの閉residual gerbe BAut(X)を経由するのでSpec C→Dはfinite。従って任意の開V⊂Uに対しV_X→Vはfiniteであり、properな粗射との合成V_X→M_Vもproperかつquasi-finite、従ってfiniteとなる。粗空間と非平坦な固定曲面基底変更の可換性は使わない。滑らかな反標準楕円曲線Eは全て非臨界開U_Xに含まれるので、M_geomはEの有限非定数像を含みquasi-affineではない。

**選んだPoisson比較近傍。** W=U^geom_(2,1)の粗空間はIのquasi-affine M_ncの開であり、W_Xもquasi-affineとなる。従って任意の滑らかなE⊂Xで、E∩W_Xは基点p₀を含む非空の真開で、その補集合は非空有限集合である。欠落点も非臨界Abel点であり、真の非幾何的境界とは異なる。Θ:W→Pと粗Poisson空間への合成は全Uへ正則に延長しない。延長があればproper E→affine Nは定数となるが、E∩W_X上の既存の射はfinite・open・étaleの合成でquasi-finiteだからである。

**Poisson構造を忘れても残る障害。** Fermat曲面 z²/2+y³/3+x₀⁶+x₁⁶=0 のE={x₁=0}上で、固定companion点族の接方向は非零Poisson方向Dへ移る。標識付きshadowの二次係数は −(15/2)(D₀²[x₀⁴y]+D₁²[x₁⁴y])≠0。有限群Gの商では、各aについて∏_{g∈G}(T−g(a))を用いると非定数C[[t]]弧の不変環への制限も非定数と分かる。従って粗shadowも非定数で、proper Eからaffineな古典粗空間への定数性と矛盾する。`thm:ku-shadow-no-global-geometric-extension` はshと粗shの全Uへの正則延長を排除する。粗空間上で二次係数自体が非零とは主張しない。ρ_Ku:U→Dは全体に存在し、延長不可能な射shと区別する。

**相対アフィン化と正則不変量。** III `lem:ku-relative-hartogs-functions` は、任意の局所Noether基底S上のsmooth properな次数一族X/Sと非臨界開j:U_S→Xについて、O_X=j_*O_(U_S)、O_S=ρ_*O_(U_S)を任意の非平坦基底変更も含めて証明する。臨界点の相対ファイバー局所環の深さ二とflat局所準同型の深さ公式を使い、基底の正規性・被約性やZの平坦性は仮定しない。`thm:ku-geometric-relative-affinization` により、任意のaffineまたはquasi-affineなSスキームYに対しHom_S(U_S,Y)=Hom_S(S,Y)となる。従って全U上のaffine値射Fは普遍基点断面zでの制限からF=(Fz)ρと一意に定まる。古典粗空間M_clは全幾何的粗空間M_geomのアフィン化であり、両者の大域関数環は等しい（`cor:ku-geometric-coarse-affinization`）。この射は全射で断面を持つが、properでもaffineでもない。固定XではH¹(U_X,O)=H²_|Z|(X,O)が無限次元であるため、次数零の普遍性をcohomologically affine性やgood moduli spaceの完全性と同一視しない。

**極因子と最大正則定義域。** III `prop:ku-affine-extension-polar-boundary` は、零切断を含む開W上のaffine有限型値射gが全Uへ延びることと、gが零切断上の値をcompanionで引き戻した射に等しいことを同値にする。正規性により、座標環の有限生成系の引戻しの極の台を合わせた被約因子D_gは生成系によらず、最大正則定義域はU\|D_g|である。粗Poisson比較ではD_g≠0であり、各固定X上の制限から得た極因子D_(g,X)は全ての滑らかな反標準memberと交わる。IV `cor:ku-shadow-polar-boundary` も粗shadowに非零因子D_shを与え、全非零Poisson方向でδ₂が非零となるFermatを含む稠密古典開では、各固定X・全滑らかmemberで同じ交叉を得る。固定Xの因子は制限した有理関数から定義し、因子形成と非平坦基底変更の可換性は仮定しない。極因子の点はなお非臨界の幾何的Abel点である。その具体的な支持・位数、粗射の最大定義域上のstack値持上げとétale性の最大範囲は未決定である。

### 臨界スキームの二次復元と三次軌道

証明は `kuznetsov_gluing_boundary.tex`。`π:X\{p₀}→P¹` の臨界零スキームをZとすると、`lem:ku-boundary-critical-length` によりZは有限で長さ12を持つ。各反標準曲線は整なので、特異点は節点または尖点であり、Zの局所長はそれぞれ1、2である。通常のWeierstrass表示の判別式 `4A₄³+27B₆²` の次数12と全空間の滑らかさから `n_node+2n_cusp=12` を得る。従って全ての滑らかな次数1曲面でZは空でない。このZは二次零方向のincidenceやPoisson比較の有限正規化とは別のスキームである。

`B_m=H⁰𝐁_m`、`𝐁_m=RHom_C(e,σ^m e)` とする。`prop:ku-boundary-first-orbit` と `thm:ku-boundary-quadratic-product` は、全X上で `𝐁₁≅T_X[0]`、`𝐁₂≅B₂[0]`、rank B₂=4を与える。一次積 `B₁⊗B₁→B₂` は可換で、階数はX\Zで3、Zで2である。さらに `L=ω_X⁻¹`、`V=H⁰(X,L)` に対し、`thm:ku-boundary-quadratic-critical-scheme` は全X上の完全列

`0→Sym²T_X→B₂→I_Z⊗L³⊗(det V)⁻¹→0`

を与える。従って対称積の余核の `Fitt₁` はI_Zそのものであり、4×3の積行列の3×3小行列式が臨界スキームをschemeとして復元する。これは支持の一致に留まらず、尖点の長さ2も保持する。普遍mutationではpencilの係数線 `K=(det V)⊗L⁻¹` を残し、対角上の局所微分を `(f_u,f_v)` と計算する。基点近傍でのcohomologyの局所自由性とHartogs延長を使って全Xへ移す際にも、det Vの線を保持し、全体の分裂を仮定しない。この完全列から `c₁(B₂)=6L, c₂(B₂)=67` も従う（`cor:ku-boundary-second-chern`）。

臨界点でW=T_pX、二次関係R₂を置くと、基底u,vを選んで

| E_pの特異点 | R₂⊂W⊗W | 三次の重なりの基底 |
|---|---|---|
| 節点 | `⟨u⊗v, v⊗u⟩` | `u⊗v⊗u, v⊗u⊗v` |
| 尖点 | `⟨u⊗v−v⊗u, u⊗u⟩` | `u⊗u⊗u, u⊗u⊗v−u⊗v⊗u+v⊗u⊗u` |

を得る。局所入力は、正規化ν:P¹→E_pに対する `N_p=i_*ν_*O_P¹(−1)` と、Ext¹層の点捩れ部分である。節点では二枝間のcross ExtがC⊕C、尖点では `C[s]/(s²)` となる。`Hom(I_p,N_p)=H⁰(P¹,O(1))` は二枝の値または一次jetを通じてこれに作用する。pで非零な反標準切断による非退化交代pairingと合わせると、二次関係写像は単射である。可換性が強制する交代関係に、対称関係がもう一つ加わることは矛盾しない。

三次計算の入口は `lem:ku-boundary-cubic-overlap` の単射

`(W⊗R₂)∩(R₂⊗W) ↪ H⁻¹𝐁₃(p)`

である。仮定は `𝐁₂(p)∈D⁰` と `H⁻¹RHom_K(I_p,T²I_p)=0`。これは二つのSerre coneの三角と、右加群の実際の積 `μ₁₁(b,c)=b[2]∘S(c)` を比較して証明しており、二次代数の形式性や高次積の消滅を仮定しない。臨界点では評価 `O_X→i_*ν_*O_P¹` のkernelがω_X、cokernelがk_pなので `RHom_K(I_p,T²I_p)≅RHom_X(I_p,k_p)` となり、仮定を満たす。上表の重なりはともに2次元である。

完全計算は [三次軌道の節](../papers/sections/kuznetsov_gluing_cubic.tex) の `thm:ku-cubic-exact-fibers` に置く。p≠p₀では `q=β(p)`、`A=RHom(I_p,TI_p)`、`A₂=RHom(I_p,T²I_p)` とすると、二回転の評価三角から `A₂≅RHom(I_p,k_q)` を得る。補助三角の境界写像 `H⁰A₂→W⊗H¹A` を実際のSerre coevaluationから逆順のYoneda合成へ同定し、その単射性を証明する。q≠pでは点のKodaira–Spencer写像、q=pではpで非零な反標準切断によるSerre双対写像を使い、p₀は古典的計算で扱う。これにより上の重なりは負Ext全体と同型になり、

| パラメータ | h⁻¹𝐁₃(p) | h⁰𝐁₃(p) | その他の次数 |
|---|---:|---:|---|
| p∉Z | 0 | 7 | 0 |
| p∈Z | 2 | 9 | 0 |

となる。この直接証明はRainsのheartや残余Serre関手の周期性を使わない。`thm:ku-boundary-critical-exclusion` は `U_X^Ab⊆X\|Z|` を与え、下記の相対section復元を合わせると `p₀∈U_X^Ab=U₀⊊X` となる。定義したnc del Pezzo Abel実現ではσがheartの完全自己同値なので、eとσ³eの負Extは零でなければならない。従って臨界点は全Abel問題から排除され、特定の重み付き超曲面表示だけの障害ではない。

相対複体自身は `𝐁₃≅B₃[0]` であり、B₃は階数7のtorsion-free層、非局所自由locusの台はちょうど|Z|である（`prop:ku-cubic-torsion-free`）。臨界点の正則局所環Rでは最小自由解消が `0→R²→R⁹→(B₃)_p→0` となる。従って相対層 `H⁻¹𝐁₃` は零だが、導来ファイバーには `Tor₁^R((B₃)_p,k(p))=k(p)²` が現れる。この区別は障害の相対化に不可欠である。

**三次行列の全成分idealは決定した。** `thm:ku-cubic-first-fitting-critical` によりFitt₈(B₃)=I_Z、Fitt₇(B₃)⊆I_Z²となる。実関係複体Aの微分を(0,(a,b))、(a,b)=I_Zと書き、補助境界δの単位blockを消去すると、最小9×2行列にbI−aMという二行が残る。臨界点のMは正規化上の二枝の値または長さ二jetの作用であり非scalarなので、このblockの全成分は(a,b)を生成する。逆包含では非被約なR/(a,b)へ基底変更し、全A⁰が閉じた元となることと、実Serre評価の重なり恒等式を使う。二変数のprimitiveな二次関係の重なりの像は交代関係の二列だけで張られるため、単位消去後の全成分が(a,b)で零になる。点wiseのBetti数だけから行列を推測した結果ではない。

`cor:ku-cubic-relative-first-fitting` は、smooth有限型古典atlasの普遍曲面上で同じ相対対角Koszul行列を使い、任意の局所Noether基底上の点族へ移す。引戻したB₃複体に負cohomologyが出ても、そのH⁰は二項表示のcokernelの通常引戻しなので、Fitting idealは任意基底変更と両立する。特に三次の非局所自由スキームはV(I_Z²)を含み、局所長は節点で少なくとも3、尖点で少なくとも6、全長は少なくとも36となる（`cor:ku-cubic-critical-fitting-length`）。実二回転のgraphと第三行の計算により、節点の長さは3または5、尖点は6〜10に限られ、全長は36〜60となる（下記の局所分類）。各点でどの候補が現れるか、および全長36の達成は未決定である。局所Ext・実cone・導手代数・単位消去と局所型分類は本文証明と独立AI点検による結果であり、残るη成分を数値的に計算した結果や形式証明器による検証ではない。包括的新規性は未確認である。

### DVR特殊化と三次torsionの付値

正本は [付値境界](../papers/sections/kuznetsov_gluing_valuative.tex)。滑らかな次数一族X_R/Rと断面pで、genericが非臨界、specialが臨界なら、perfectな三次軌道は最小二項表示[R²→R⁹]を持つ。generic単射性とSmith標準形により B₃,R≃(R⁷⊕R/(π^a)⊕R/(π^b))[0]、1≤a≤bとなる。a=v(Fitt₈)、a+b=v(Fitt₇)、torsion長=a+b、分岐指数eの基底変更で(a,b)は(ea,eb)へ移る。特殊ファイバーのH⁻¹=k²は相対H⁻¹ではなく、この二つのtorsion因子のTor₁である。実臨界idealへの接触r=v(p*I_Z)に対し、上の相対Fitting定理から正確にa=r、a+b≥2rを得た（`cor:ku-cubic-arc-fitting-orders`）。固定Xの節点ではr=v_γ(m_z)、尖点の座標I_Z=(x²,y)ではr=min{2v_γ(x),v_γ(y)}である。

残るblockb₀I−a₀Mについて、I_Z=(a₀,b₀)の先頭係数を(α,β)=(π^(−r)a₀,π^(−r)b₀) modπとする。det(βI−αM_special)≠0なら二次minorの付値が2rとなり、両Smith指数がrに一致する（`cor:ku-cubic-balanced-smith-criterion`）。この十分条件から外れる射影係数方向は節点で二つ、尖点で一つである。除外方向での不一致という逆や、尖点の通常の接方向との同一視は主張しない。

固定Xの節点では、下記の形式座標s,tと整数r∈{2,3}に対してFitt₇=(st,s^r,t^r)となる。u=v_γ(s)、v=v_γ(t)と置けば、全ての一般非臨界弧で `a_γ=min(u,v)`、`a_γ+b_γ=min(u+v,ru,rv)` である（`cor:ku-cubic-node-all-smith-indices`）。u<vならb_γ=min(v,(r−1)u)、v<uならb_γ=min(u,(r−1)v)、u=vならa_γ=b_γ=uとなる。座標軸上では指数の比は1:(r−1)である。恒等的に零となる座標の付値は∞とし、形式座標はDVRの完備化で評価する。この公式はrの二候補のどちらが現れるかを決めたものではない。

固定Xの尖点では、実表示の生成元a₀,b₀をa₀/yが単元、I_Z=(a₀,b₀)=(x²,y)となるように取り、c≡κx mod I_Z、κ≠0とする。五候補の番号をd∈{0,1,2,3,4}、A=v(a₀)、B=v(b₀)とすると、B≤Aならa_γ=b_γ=B。A<Bならτ=b₀/a₀をDVR上で取り、`a_γ=A`、`b_γ−a_γ=min{A,v(τ²−c),v(τ^d)}` となる（`cor:ku-cubic-cusp-all-smith-indices`）。τ⁰=1、v(0)=∞とする。尖点のa₀³∈Fitt₇と節点のr≤3から、固定Xの全臨界DVR弧で `a_γ≤b_γ≤2a_γ` を得る（`cor:ku-cubic-all-critical-smith-bound`）。この上界と第二指数の具体式は、曲面自体が動く族には主張しない。

**残余退化との正確な対応。** Y=Bl_(I_Z)X上で三次層のstrict transformの非自由スキームをΔ=V(𝔡)とする。固定Xの弧はYへ一意に持ち上がり、接触次数c=v_γ(I_Z)に対して `a_γ=c`、`b_γ=c+v_γ̃(𝔡)` となる（`cor:ku-cubic-residual-arc`）。従って二指数一致は持上げの特殊点がΔの外にあることと同値である。固定Xについて、Fitt₇=I_Z²、Δが空、全臨界DVR弧の二指数一致、三次非自由スキームの全長36は互いに同値となる（`prop:ku-cubic-equivalent-balanced-conditions`）。いずれかが実際に成立するとはまだ証明していない。blow-upとtorsion除去の任意の非平坦基底変更との可換性は、この固定X上の主張に含めない。

`thm:ku-valuative-critical-geometric-exclusion` は、smooth companion X_Rが既にある場合、p_specialの非臨界性、generic点模型の局所幾何化済みAbel延長の存在、幾何的特殊残余圏を持つ許容Abel充填の存在を同値にする。閉点が幾何的なら上の開性によりR全体が幾何化され、点模型(Y_R,q_R)となる。generic点付き同型は古典Isomの有限性によりRへ延びるので、criticalなp_specialをnoncriticalなq_specialへ移すことはできない。従ってcritical弧の一般対象に許容Abel充填があるなら、その特殊残余圏は非幾何的で、generic残余核も延長しない。充填の存在・不存在は未決である。非臨界時の一意性は指定generic同値を保つO標識付きAbel問題のものであり、残余核単独の線束自明化に残るK*/R*と区別する。

### torsion除去による充填候補と、その限界

良い古典還元を持つ臨界弧の実軌道複体を𝐁_m=RHom(e,σ^m e)とし、B⁺=⊕_(m≥0) H⁰𝐁_mと置く。各次数のR-torsion部分T_mの和Tは斉次両側idealなので、B^tf=B⁺/Tは自然な次数付きR代数である。各次数は有限torsion-free加群として自由であり、generic非臨界fiberのACM計算からrank B^tf_m=1+m(m+1)/2となる。従って次数ごとのflat性と所定のHilbert級数は満たすが、有限生成・左右Noether性・強Noether性・相対Serre条件・tailsのsmoothness・反標準section環としての飽和性は未証明である。右section環には最後に反対環を取る。

三次ではM=H⁰𝐁₃、T₃=M_tors、Q=M/T₃として、自然な商から完全三角𝐁₃→Q[0]→T₃[1]を得る。Qは自由階数七で、特殊化のH⁰はk⁹→k⁷、そのkernelはT₃⊗k=k²となる。元の導来特殊fiberはH⁻¹=k²も持ち、比較coneの導来特殊化ではH⁻²=H⁻¹=k²が残る。したがってtorsionを除く操作は、Morita同値を保って負Extだけを消す操作ではなく、次数零の二類も失わせる。

次数一・二は既に局所自由なのでtorsion除去で変わらない。幾何学的特殊fiberには、節点なら次数一の非零u,vに対するuv=vu=0、尖点なら非零uに対するu²=0が残る。従ってこの候補の特殊環はdomainではなく、尖点では非零冪零元を持つ。ただし全許容Abel対象のsection環のdomain性は未証明なので、これだけで候補を全Abel問題から排除できない。

未知の許容Abel充填があればその正次数軌道は所定階数の自由格子になるが、generic同値だけからB^tfの格子との一致は従わず、次数一・二の格子も変わり得る。従って上の零因子を任意の充填へ外挿しない。全Mのaffine有限表示対角はgeneric同値のproperな延長を与えず、既知の残余対象moduliには非分離な極限もある。torsion除去と非平坦基底変更の可換性も主張しない。着手点は、この具体的なflat候補の有限表示・飽和性・Serre条件の検査、または任意充填の低次軌道格子を拘束する内在的な条件である。

### 比較関手のSerre traceと充填への条件付き障害

正本は [付値境界](../papers/sections/kuznetsov_gluing_valuative.tex) の `prop:ku-critical-serre-trace-order` と `cor:ku-critical-all-orbit-trace-bound`。臨界点へ向かう実点貼合せ族(C,e)から仮想的な許容Abel充填(D,f)へ、generic同値を延ばすR線型完全dg関手F、F(e)≅f、および実自然同型θ:F S_C≅S_D Fがあると仮定する。Fの全忠実性は仮定しない。e上のSerre traceで測った比較の倍率λ∈Rは非零で、三次Smith指数a≤bに対してv_R(λ)≥bとなる。

証明の核心は、実三次複体P≃R⁷⊕R/(π^a)⊕R/(π^b)と充填の自由なQ≃R⁷の間にFとθが与えるφ:P→Q、ψ:P^∨→Q^∨について、Serre pairingを転置して `ψ^∨φ=λ id_P` を得ることである。自由Qを経由するためλはPのtorsionを消す。通常のR線型双対でtorsionを捨てず、perfect双対を用いる。標識F(e)≅fの変更はλを変えず、θの変更は単元倍だけなので、付値は選択に依存しない。genericのtraceを保つ標準Serre比較を延長できるならλ=1となり矛盾する。従ってこの正規化された比較関手は延長しない。

同じλは全m≥1についてH⁰𝐁_mのtorsionとi≠0のH^i𝐁_mを消す。これらの最大消去指数c_mが非有界なら、任意のSerre可換比較関手Fの存在も排除されるが、この非有界性は未証明である。抽象加群だけならtorsion除去P→R⁷と自由因子へのπ^b倍の包含を合成してπ^b id_Pを得られるため、三次の下界だけで任意θを排除できない。また、充填の存在からFやθの存在は従わない。非幾何的特殊残余圏を持つ許容充填の存在・不存在は未決である。

次の検査は、下記の第四次数の伝播をさらに第五次数へ延ばし、最大消去指数の増大を判定すること、またはgeneric比較を有限窓の双加群で表してSerre比較の極を測ることである。genericの例外対象を単にcoherent格子へ延長しても、特殊化の例外性・半直交性・fullnessは保証されない。Langton型の方法には候補heart上の安定性、Quotのproper性、boundedness、Ext²消滅が別に必要となる。[Behrend–Noohi, *Moduli of non-commutative polarized schemes*](https://doi.org/10.1007/s00208-017-1624-1), §4.4.1の有限切断モジュライは追加のGIT安定性、§4.5では次数一生成を仮定し、§4.5.3では無限次数問題との同一視・有限性の課題が残る。重み付き反標準環の任意充填へその分離性を直接適用しない。

### 第四軌道の伝播と高次障害の候補

**証明・独立AI点検済みの第四次数。** 正本は [付値境界](../papers/sections/kuznetsov_gluing_valuative.tex) の `lem:ku-fourth-two-index-recursion`、`lem:ku-fourth-rank-three-auxiliary`、`prop:ku-fourth-amplitude-critical-lower-bound`、`cor:ku-fourth-dvr-torsion-propagation`。`A_r=RHom_K(N,T^rN)`、`H_(m,r)=RHom_C(S^m jS_K^rN,e)[2(m+r)]` と置くと、実Serre coneは

\[
H_{m,r}\longrightarrow H_{m-1,r+1}\longrightarrow\mathbf B_m\otimes^{\mathbf L}A_r[1],
\qquad
H_{m-1,1}\longrightarrow\mathbf B_m\otimes W\xrightarrow{\mu_{m,1}}\mathbf B_{m+1}
\]

を与え、第二の中間射は実際の軌道積である。H_(1,2)は階数3の束で、𝐁₄の全ファイバーの振幅は[−1,0]となる。臨界点ではh⁻¹𝐁₄≥6、h⁰𝐁₄=11+h⁻¹𝐁₄≥17である。固定XのDVR臨界弧では𝐁₄=M₄[0]、free rankは11。T_i=(M_i)_torsとすると、実積はT₃⊗W_R↪T₄を与え、T₄のSmith因子数は少なくとも6、`length T₄≥2(a+b)+2`、`c₄≥c₃=b` となる。核となるH⁰H_(2,1)のtorsion-free性と、二次関係が与える追加の二つの核元を使う。最大指数の厳密増大c₄>bは結論しない。

**第五次数の候補：独立監査前、本文未採用。** 臨界点ではS_K³N≃N[5]である。Q=σ²eの右射影三角 `jj!Q→Q→Se⊗𝐁₂` にperiodとSerre双対を施すと、`H_(2,2)≃Cone(W→𝐁₂⊗W∨)` という表示が候補となる。最後の射が実μ₁₁のcurryであることを、射影評価とtraceの自然性で確認する必要がある。節点・尖点の二次積には次数一のannihilatorがないため、この確認後にはH_(2,2)が次数零の6次元空間となる見込みである。再帰が与えるH⁻¹H_(3,1)=H⁻¹𝐁₃⊗R₂からH⁻¹𝐁₄⊗Wへの射を、実μ_(3,1)とR₂↪W²の合成として同定する点も未監査である。これらが通れば、𝐁₅の振幅[−1,0]と `h⁻¹𝐁₅≥2h⁻¹𝐁₄−2≥10`、h⁰𝐁₅≥26を得る。追加核元の候補は節点でv³⊗uvとu³⊗vu、尖点でuv²⊗u²とuv²⊗(uv−vu)+v³⊗u²である。第五の積のintegral extensionと最大消去指数は未計算であり、この候補を確定要約に使わない。

**tensor反復だけでは最大指数は増えない。** DVR上でC_a=[R→^(π^a)R]を次数[−1,0]に置く。C_a^(⊗ᴸm)は列(π^a,…,π^a)のKoszul複体であり、可逆な基底変換で列を(π^a,0,…,0)へ移せる。従って `H^(−j)(C_a^(⊗ᴸm))=(R/(π^a))^(binom(m−1,j))`、0≤j≤m−1である。torsion因子数・総長・振幅は増えても最大指数は常にaである。三次torsionを反復tensorするだけではc_mの非有界性は得られない。非臨界開上の中央Cartier列を臨界弧へ無条件に延長したり、T³=β*[1]を高次積の形式性と扱ったりしてはならない。

**随伴による追加条件の候補：traceとの同定は要照合。** 実比較F、Fe≃f、FS_C≃S_DFに加え右随伴Gを仮定すると、そのmateからS_CG≃GS_Dを得る。RHom_C(Gf,e)≃Rとなり、unit η_e:e→Gfによる前合成RHom(Gf,e)→RHom(e,e)のSerre双対が、既存のtrace倍率λを定義する射に一致することが期待される。この同定を確認できれば、η_eが分裂するという追加条件からλが単元となり、臨界torsionと矛盾する。両随伴の存在だけでunitの分裂を結論せず、未知の充填にFやSerre比較が存在するとも仮定しない。

### 三次層の局所型と未計算の成分

正本は [三次軌道の節](../papers/sections/kuznetsov_gluing_cubic.tex)。臨界点でI=I_(Z,p)とすると、局所型 `R⁶⊕I²` と `R⁵⊕I⊕I` はともに階数7、最小生成元9個・関係2個を持ち、両模型の `Fitt₇=I², Fitt₈=I` は一致する。一方、Iは完全交叉idealであり、ℓ=length(R/I)と置くと、二重双対との商の長さは前者で3ℓ、後者で2ℓである。従って両Fitting idealからは局所型が決まらない。節点では、これらを含む次の完全な二型分類を得た。尖点では選んだ実三行表示に関する十二候補を下記で得るが、実際の候補の選択は未決定である。

**節点の全局所型とBertini対称性。** `thm:ku-cubic-node-two-index-normal-form` と `prop:ku-cubic-node-bertini-symmetry` により、完成局所環R=C[[s,t]]に正則座標を選ぶと、ある整数r∈{2,3}について

\[
 \operatorname{Fitt}_7(B_3)R=(st,s^r,t^r),\qquad
 \operatorname{length}R/\operatorname{Fitt}_7(B_3)=2r-1
\]

であり、実B₃の完成は次の二種のいずれかに限られる。

| 完成局所加群 | 二重双対との商の長さ |
|---|---:|
| R⁶⊕(st,s^r,t^r) | 2r−1 |
| R⁵⊕(s,t^(r−1))⊕(s^(r−1),t) | 2r−2 |

可視blockの異なる固有値を形式的に持ち上げてdiag(s,t)とし、残る行を(u_i(t),v_i(s))へ簡約すると、全minorは(st,s^r,t^q)となる。行空間を二つの可視行で割った部分加群は両枝へ全射し、その最初の係数空間V⊂C²の次元が一か二かで上の二型へ分かれる。Bertini対合は導手二点を交換し、実Yoneda作用のM_pに対してBM_p=−M_pBとなるため二つの初期係数方向も交換する。Fitting idealの自然性を合わせてr=qを得る。正確な形式固有軸と反標準曲線の枝を全次数で同一視する必要はない。r=2はFitt₇=m²と同値で、このとき上の二型はR⁶⊕m²とR⁵⊕m⊕mになる。実二回転の相対graph表示 `lem:ku-cubic-second-relative-bertini-graph` はA₂≃RHom(I_p,k_βp)⊗ω|_βp、Bertini固定曲線y=0の近傍でd₂=yℓを与える。δの単位消去後には可視二行に加えて第三行−ayℓが残る。ℓの初期値はBertini固有で、交換されるMの二固有線上の両方で非零なので、各固有軸に三次のminorが現れる。従って `(st,s³,t³)⊆Fitt₇`、r∈{2,3}となる（`thm:ku-cubic-node-exponent-two-or-three`）。実際のrと二型の選択はなお未計算であり、四候補の全ての実現を主張しない。

**第一blow-upと残余退化。** `thm:ku-cubic-critical-blowup` により、固定X上でY=Bl_I X、I O_Y=O_Y(−E)と置くと、三次層のstrict transformF^♯は階数七のtorsion-free層で

\[
 \operatorname{Fitt}_8(F^\sharp)=\mathcal O_Y,\qquad
 \mathfrak d=\operatorname{Fitt}_7(F^\sharp)
     =\operatorname{Fitt}_7(B_3)\mathcal O_Y\otimes\mathcal O_Y(2E)
\]

となる。Yは正規Cohen–Macaulayで、節点上は滑らか、尖点上は高々一つのA₁特異点を持つ。Δ=V(𝔡)は有限スキームであり、被約例外fiberC_p≃P¹との交叉はdet(tI−sM_p)の零スキームに含まれ、長さ高々二となる。尖点のCartier因子Eは被約fiberと異なる。この交叉長の評価をΔ全体の長さの上界と取り違えない。

節点のs-chart t=sτでは𝔡=(τ,s^(r−2))、t-chart s=tσでは𝔡=(σ,t^(r−2))となる（`prop:ku-cubic-node-two-chains`）。従って残余退化は各長さr−2の二つのcurvilinearスキームで、総長2r−4は元の非自由スキームの長さ2r−1から最小値三を引いたものに等しい。r∈{2,3}なので、残余は空または二つの被約点の和である。r=3なら各枝上でさらに一回の点blow-upを施せば可逆化できる。一般にはBl_𝔡 Yでstrict transformが局所自由となり、三次層のNash transformはBl_(Fitt₇(B₃))Xである（`prop:ku-cubic-residual-flattening`）。これらは次数三の層の局所自由化であり、graded積の延長・Morita同値・許容Abel充填は与えない。

**第二Fitting等式の有限一次判定。** `prop:ku-cubic-second-fitting-linear-criterion` は、実行列DのI/mIにおける一次係数だけでFitt₇=I²を判定する。可視blockのdetが消える射影係数方向でD_linの階数が二になることが必要十分であり、節点は二方向、尖点は一方向だけを検査すればよい。これは尖点の通常の接方向の検査とは異なる。I²/mI²はa²,ab,b²の三次元空間なので、minorがその全体を張ることとNakayamaで同値となる。節点では追加行の(β_i t,γ_i s)の両係数群が非零であること、尖点で可視blockを[[b,a],[0,b]]としたときは追加行の第一成分のa係数が一つでも非零であることが判定になる。

**尖点の実導手代数とcyclic係数。** `lem:ku-cubic-cusp-critical-conductor` と `prop:ku-cubic-cusp-spectral-parameter` を用いる。Bertini同変座標でf=y²−x³、I=(x²,y)、Rbar=R/I=C[ε]/ε²とする。Rbar上の普遍memberは差座標u,vでg=v²−u²(u+3ε)。実mutation層NωはuS、`S=Rbar[[u]][z]/(z²−u−3ε)`、v=uzに同定され、そのendomorphism代数はSとなる。対角での係数代数は

\[
Q=S/uS=\overline R[z]/(z^2-3\epsilon)\simeq\mathbf C[z]/(z^4).
\]

これは非被約基底の「正規化」を仮定したものではない。大域Homの導手への評価とExt¹の局所化がRbar上でも同型であり、実Yoneda作用はQの乗法となる。したがってM₀=M−tr(M)I/2についてM₀²=cI、`c=tr(M)²/4−det(M)≡3x mod I` と規格化できる。cは正則パラメータである。chain homotopyはM mod Iを変えず、生成元変更はc mod Iを単元平方倍だけ変える。全R上のcの級数やspectral二重被覆を正準に決定したわけではない。

**実三行の向きと尖点の五候補。** `lem:ku-cubic-cusp-actual-three-rows` は、s₀=a_tと関係複体の双対を固定曲線へ制限することで、可視blockのaがy側であることを証明する。Tj!F≃j*(F⊗L)による実合成から、d₂の行とδの単位成分の接座標を合わせると、ℓはker M_pで非零となる。cyclicな双対基底ℓ,ℓM₀によって三行を

\[
\begin{pmatrix}b&-a\\-ac&b\\-ay&0\end{pmatrix},\qquad
 a/y\in R^\times,\quad (a,b)=I,\quad c\equiv\kappa x\pmod I,\quad\kappa\ne0
\]

と取れる。β同変基底ではaは反不変、bは不変でb∈m²となる。aとbを入れ替えて可視式をy²−x⁵と扱ってはならない。正しい重み初期形は定数係数を除いてx⁴−xy²である。

`thm:ku-cubic-cusp-five-fitting-ideals` で `K=(b²−ca²,a²y,aby)⊂J=Fitt₇⊂I²` と置く。C[[x]]上の三生成表示の行列式がb(x,0)^5となるためlength R/K=10。第一blow-upのa-chart b=aτで、Kの残余商は `Qmax=O_Y/(y,τ²−c)≃C[τ]/τ⁴` となる。引戻してa²で割る写像φ:I²/K→Qmaxは長さ4の同型である。追加行(u_i,v_i)からの実minor F_i=au_i+bv_i、G_i=bu_i+acv_iはφ(G_i)=τφ(F_i)を満たし、追加行同士のminorもこのQmax ideal内に入る。従ってφ(J/K)は単なるR部分加群ではなくQmax idealであり、blow-upから失われ得る長さを実二列表示によって回収できる。

| d | J=Fitt₇(B₃) | 局所長 |
|---:|---|---:|
| 0 | I² | 6 |
| 1 | K+(ab,b²) | 7 |
| 2 | K+(b²,cab) | 8 |
| 3 | K+(cab) | 9 |
| 4 | K | 10 |

残余Δは唯一のA₁特異点に支持し、`𝔡=(y,τ²−c,τ^d)`、Δ≃Spec C[τ]/τ^d、length R/J=6+dである。d=0は空。尖点の完成三次層は下記の十二候補に限られ、実際の候補とdの選択は未決定である。節点のr=3の個数をkとすれば、`cor:ku-cubic-global-length-sixty` は全長 `36+2k+Σ_cusp d_p≤60` を与える。これはnode/cuspの非平坦特殊化による推論ではない。

**尖点の完成加群の十二候補。** 正本は `lem:ku-cubic-cusp-equivariant-three-rows` と `thm:ku-cubic-cusp-twelve-modules`。実複体の最小化と単位消去をBertini同変に行い、d₂=yℓからℓそのものの固有性を得る。閉点だけでなく全R上でℓ,ℓM₀を固有双対基底にできるので、R=C[[a,c]]、β(a)=−a、β(c)=c、b=c²u(c)+a²v(c,a²)、uは単元となる。第三行を単元倍して、行空間P₃を(b,−a)、(−ac,b)、(−a²,0)で生成する。

可視行を除いたM=IR²/P₃は、C[[c]]上で `(C[[c]]/(c⁴))U ⊕ (C[[c]]/(c²))V` となり、U=ae₁は反不変、V=be₁=ae₂は不変、aU=0、aV=c²u(c)Uである。a²M=0となってからbの高次項を評価するため、全R上でb=c²と置く必要はない。実追加行の像N=P/P₃は `c^rU⊕c^sV`、`0≤r≤4, 0≤s≤2, r≤s+2` の十二通りである。実完成加群はP₃の三行に `(c^r a,0)`、`(c^s b,0)` と四つの零行を加えた表示の余核となる。

第二Fittingの番号は `d=min(2r,2s+1,4)`、二重双対欠損長は `4+r+s` である。Fitting長6+dと欠損長の組は十二候補を区別する。

| d | (r,s) の候補 | 二重双対欠損長 |
|---:|---|---|
| 0 | (0,0), (0,1), (0,2) | 4, 5, 6 |
| 1 | (1,0), (2,0) | 5, 6 |
| 2 | (1,1), (1,2) | 6, 7 |
| 3 | (2,1), (3,1) | 7, 8 |
| 4 | (2,2), (3,2), (4,2) | 8, 9, 10 |

この分類は選んだ実a,b,cに関する十二presentationである。全曲面を通じて高次係数を除去した絶対分類、実際の(r,s)、各候補の幾何学的実現は未主張。残るη成分をMへ移して二つの固有部分の最小c進位数を計算すれば、加群型とdを同時に決定できる。

**二列一次行列に使える一般補題。** C[s,t]の一次斉次式からなるn×2行列A(s,t)がP¹の全点で階数二なら、その二次minorはSym²C²の三次元空間全体を張る。実際、minorの張る空間Vはbasepoint-freeで、dim V=1は二次式の零点により不可能である。dim V=2ならPlücker像はGrassmannian内の射影直線全体となる。その二点のdecomposableな二ベクトルw₀,w₁は全てのw₀+λw₁がdecomposableなのでw₀∧w₁=0となり、対応する二平面は固定直線を共有する。直線上の全平面もこれを含むため、列空間の部分束O_P¹(−1)²には非零の定数切断O_P¹→O_P¹(−1)²が入り、H⁰=0に矛盾する。従ってdim V=3である。この補題とNakayamaは、二生成完全交叉Iに属する任意の二列行列について、Bl_I上で共通因子を除いた行列が例外P¹の全点で階数二ならI₂(D)=I²とする一般的な判定にも使える。

**第一Fitting idealと可視二行だけでは第二は決まらない。** 以下の模型は実二回転が与える第三行の条件を課していない。実B₃のr≤3、尖点長≤10、全長≤60とは区別する。以下の3×2行列に六つの零行を加えたcokernelは、階数七、最小九生成二関係、特殊cohomology次元(2,9)を持つ。二次minorが高さ二のidealを生成するため、Hilbert–Burch列により階数一のtorsion-free idealとR⁶の和となる。いずれも実B₃を計算したものではない。

- 節点型R=C[[x,y]]、I=(x,y)では

  \[
  D_{\mathrm n}=\begin{pmatrix}x&0\\0&y\\y^2&x^2\end{pmatrix},\qquad
  \operatorname{Fitt}_8=I,\quad
  \operatorname{Fitt}_7=(xy,x^3,y^3).
  \]

  第二idealのcolengthは5で、基底は1,x,x²,y,y²である。最初の二行は非scalarな対角blockを持つが、I²のcolength3にはならない。さらに第三行を(y^N,x^N)、N≥2とすれば第二idealは(xy,x^(N+1),y^(N+1))、残余Δの長さは2N−2となる。節点の対称性まで満たすこの抽象模型は、既知の可視blockだけからr=2や一様な厚み上界を結論できないことを示す。

- 尖点型R=C[[x,y]]、I=(x,y²)では

  \[
  D_{\mathrm c}=\begin{pmatrix}y^2&x\\0&y^2\\x^2&0\end{pmatrix},\qquad
  \operatorname{Fitt}_8=I,\quad
  \operatorname{Fitt}_7=(y^4,x^2y^2,x^3).
  \]

  第二idealのcolengthは10で、基底はy^j,xy^j (0≤j≤3)とx²,x²yである。最初の二行は非零Jordan作用からのblockであるが、I²のcolength6にはならない。

これらの小行列式と単項式基底は有理数上の厳密な記号計算でも照合した。実B₃の残りの行やSerre積を計算した検査とは区別する。

**Betti数だけの判定への一般的な障害。** A=C[[x,y]]、1≤r≤sに対し

\[
 D_{r,s}=\begin{pmatrix}-y^r&0\\x^r&-y^s\\0&x^s\end{pmatrix}
\]

のcokernelはideal (x^(r+s),x^s y^r,y^(r+s))であり、A⁶を加えると同じBetti数を持つ。一般直線弧x=π,y=cπ (c≠0)のSmith指数は(r,s)である。この族はBetti数だけでは二指数を制御できないという障害として残す。任意のr,sで新たに証明した実B₃のFitt₈=I_Zや非scalarな可視blockの条件まで満たすとは主張しない。

**実第三行を保つ抽象候補でも選択は残る。** 節点でa=(t−s)/2、b=(s+t)/2、M=diag(1,−1)、β(s,t)=(t,s)とし、可視diag(s,t)にh=(t−s)²(1,1)を加える。追加行を順に無し、(t²,−s²)、(t,s)、(t,0)と(0,s)とすれば、r=3の第一型・第二型、r=2の第一型・第二型を得る。全てBertini同変にできるので、既知の三行と対合だけでは四候補を区別できない。

尖点でも抽象代表a=y,b=x²,c=xと上の実三行の形を置き、追加行を順に(a,0)、(b,0)、(0,b)、(cb,0)、無しとすれば、d=0,1,2,3,4の各idealを持つ抽象表示を得る。九行まで零行で埋める。これらのminorと商の長さ6,7,8,9,10は有理数上のGroebner計算でも照合した。十二の加群候補についても、標準b=c²とb=c²(1+c)+a²(1+c)の二つの抽象代表で、minor idealと行加群余核長4+r+sを独立に検算した。局所m⁵・m⁶商の長さの安定とNakayamaを用い、高次摂動のglobal supportは数えない。これは実ηの計算や各候補の幾何的実現を示すものではない。

未計算の核心は、Serre三角から得る実鎖写像E′→B₂⊗Wのうち、(A₂)⁰→(B₂⊗W)⁰の成分である。節点ではI_Z/mI_Z上の一方の固有方向の有限一次判定によりr=2か3かを決め、行空間の初期値から二型を区別する。尖点では追加行を長さ六のMへ送り、二つの固有部分の最小c進位数r,sを計算すれば、十二候補の選択とdを同時に決定できる。Fittingだけを調べるなら追加minorをQmax=C[τ]/τ⁴へ送り、生成ideal(τ^d)を求めればよい。全形式級数や任意次数のjetを求める必要はない。点wiseのBetti数と可視blockのみから全最小9×2行列を指定しない。

### (−1)曲線と最初の貼合せHomによる検出の限界

`prop:ku-boundary-exceptional-curve` では、任意の(−1)曲線Rに対し `F_R=O_R(R)∈K` が例外対象であり、`T⁻¹F_R=O_X(R−L)` と証明する。両線束O_X(±(L−R))のacyclic性から、全パラメータで

`RHom_(K_X)(F_R,N)=O_X(L−R)[−1]`

となる。N^canでは右辺はO_X(−R)[−1]である。このHomはp∈Rでも臨界点でも跳ばず、境界判定の条件にはならない。H_Rをこの係数線束とした評価cone `Cone(F_R⊗H_R[−1]→e)` は相対例外対象で、正規化族の基点ではO_X(R)となる。これは一つずつの例外延長を与えるが、その全配置から反標準heartや豊富性が従うとは主張しない。

基点p₀はRに属さず、Rと各反標準曲線の交点は滑らかな横断点である。どちらもL·R=1と全反標準曲線の整性から従う。特に臨界点は全ての(−1)曲線を避けるので、例外曲線の合併をAbel境界そのものとみなすこともできない。

### 三次で決まる全次数集中

`U₀=X\|Z|` と置く。`thm:ku-noncritical-positive-orbits` は全p∈U₀とm≥0について、`𝐁_m(p)` が次数0に集中し、その次元が `1+m(m+1)/2` となることを与える。従って `𝐁_m|U₀` はこの階数のベクトル束であり、任意の導来基底変更と可換する。pのtorsion条件やroot非共鳴条件は不要である。Serre双対により負の軌道も `RHom(e,σ^(−m)e)≃𝐁_(m−1)^∨[−2]`（m≥1）で制御される。

幾何ファイバーが次数0に集中する開部分をV_mとすると、`cor:ku-noncritical-all-degrees` により `V₀=V₁=V₂=X`、`V₃=⋂_(m≥0)V_m=U₀` である。全正次数ACMの集中条件は、この点貼合せ族では三次だけで検査できる。これはRainsのheart上のnef消滅と三次の完全計算を合わせた結論であり、Noether性による減少開列の自動的な安定化ではない。また開部分の等式からZの非被約構造は復元されず、それには上の二次Fitting idealを用いる。`U_X^Ab=U₀` の逆向きの包含には、全次数集中に加えて下記の相対χ・実section同値・heart降下を使う。

### 七反標準軌道対象のcompact・classical・strong生成

[kuznetsov_gluing_generation.tex](../papers/sections/kuznetsov_gluing_generation.tex) の `thm:ku-noncritical-seven-generator` は、全p∈U₀について `G_p=⊕_(r=0)^6 σ_p^r e_p` がInd(C_p)のcompact generatorであり、C_pのclassicalかつstrong generatorであることを証明する。窓の周期 `(6)=[2]` とrotationから `S_K⁶=[10]` を得る。G_pに直交するunbounded対象Mについて六段のSerre軌道をK内へ入れると `σ⁶M≅M[2]` となり、全整数軌道への直交性が従う。ここでunbounded対象の周期性だけからM=0とは結論しない。

Cartier三角のconeは反標準曲線Q上の可逆層のpushforwardである。そのtwisted orbitはQ上の準連接導来圏をcompact生成するので、Mは中心元gが可逆な部分圏D_gへ入る。g-localなheart対象Hからθeへの写像の像Iはcoherentな階数1層であり、gの自然性から全nで `I⊂θ^(n+1)e` となる。Q nef、Q²=1とChern差の有効性がこれを禁止するため、Ind Serre双対により `Ext²(e,H)=0` を得る。g-local heartへの完全局所化とbrutal下切断のhocolimからRHom(e,−)の振幅を[0,1]へ抑え、有限truncation三角によってMの各cohomologyもeに直交すると示す。各cohomologyに残余周期を適用すれば零となる。この証明はunbounded spectral sequenceの収束を無説明に仮定しない。最後にcompact Moritaとsmooth properな対角の有限解消からclassical生成・strong生成へ進む。

従って `prop:ku-noncritical-finite-spanning` のboundedな共同conservativityを越えて、実際の生成元が得られた。ただし、固定したheartにおける反標準列のample性は別であり、後述の実例では成り立たない。

### 反標準環族の一様有限表示と三次生成元

[kuznetsov_gluing_presentation.tex](../papers/sections/kuznetsov_gluing_presentation.tex) の `thm:ku-presentation-relative` は、U₀上で `V=B₁⊕B₂⊕B₃`、`J_n=ker(T(V)_n→B_n)` と置くと、全J_nが有限局所自由で、`B=T(V)/⟨⊕_(d≤8)J_d⟩` となることを証明する。生成次数は高々三、関係次数は高々八であり、これは反標準の重み付き次数であって語長ではない。関係列は次数ごとに局所分裂するため、全ての非被約・非Noether基底変更で同じ生成束・関係束による表示を得る。中心元をU₀上で一斉に選ぶ必要はない。

体上の入力は、整Gorenstein種数1曲線の次数1のTHCRに対する直接計算である。次数2のpencilが次数三以下の生成を与え、評価kernelの次数−4・−1・−3のline bundleによるfiltrationから右syzygyの積 `M_n⊗C₂→M_(n+2)` がn≥7で全射となる。これを最初の一文字で分ける完全列で両側idealへ移し、関係次数八を得る。次数1の正則中心拡大へは次数帰納で持ち上げ、fiberの結果を関係束の局所分裂とNakayamaで相対化する。有限表示は相対Noether性そのものではない。

`prop:ku-presentation-minimal-generators` はより細かく、一次生成元二個・二次生成元一個に加え、三次生成元が一個必要となる条件を `τ²(P)=P` と決定する。ここでPは曲線商の次数1の可逆層の非零切断の零点である。それ以外では三次生成元は不要で、次数四以上の分解不能生成元はない。滑らかなE上の非自明な位数2のtranslationはこの三次生成元を必要とする。Rains Lemma 16.12のdegree≤2という記述を全q≠Oに無条件適用せず、qとτの規約・追加仮定の照合事項として残す。

既存のproper性の障害は別の限定を持つ。全Xの実現が構成済み準アフィン粗空間M^ncを持つ開𝔘へ入るなら、proper Xからの粗射は定数になる。基点の有限群Gの形式商 `C[[t_1,…,t_10]]^G` が定数となると、軌道多項式の係数から形式2円板への全正次数像は冪零、従って被約性から零となり、Ku固定形式2円板に矛盾する。この議論は「全Xが同じ構成開𝔘へ入る」ことへの障害に留まり、全Mの粗空間・被覆や全域Abel実現の可否を単独では決めない。全域実現そのものの否定は上の三次負Extで証明済みである。一様な有限表示も、それだけで外部の点のAbel実現を有限次数で判定する定理ではない。

### Rains heart・強Noether性と反標準豊富性の限界

証明は [非臨界点の全軌道の節](../papers/sections/kuznetsov_gluing_noncritical.tex)、一次資料の位置は [文献整理](literature.md)。`lem:ku-noncritical-rains-heart` により全p∈U₀でNoetherなbounded heart A_pを構成し、`C_p≅Dᵇ(A_p)`、e_p∈A_p、σ_p(A_p)=A_pを得た。p≠p₀では整反標準曲線E_p上の可逆な `q_p=O_E(p₀−p)` とblowdown構造を用いる。Rains Theorem 11.31・式(11.69)の貼合せ加群は `N_p=i_*q_p` であり、実enhanced同値はe_pをOへ送る指定同型を持つ。E_pは節点・尖点を持ってよいが、pとp₀は滑らかな点である。p₀は通常のcoherent heartで扱う。compactified Picardの非局所自由点へこの構成を延長していない。

このheartでは反標準曲線Qは整、Q²=1であり、有効monoidの生成元との交点数がQに対して1、formal (−1)-curveに対して1、formal (−2)-curveに対して0となるため、Qはnefである。Rains Proposition 16.7をmQに適用すると全m>0の高次Extが消え、同じheartに属することから負Extも消える。従って全正次数ACMにはformal (−2)-curveの不存在を要しない。

`prop:ku-noncritical-central-curve` は各 `B(p)=⊕H⁰𝐁_m(p)` に次数1の正則中心元gを与え、`B(p)/(g)` を整種数1曲線Q上の次数1の可逆層と自己同型τによるTHCRへ同定する。Keelerの相対σ-amplenessと、`gr_g B(p)≅(B(p)/(g))[t]` による全次数ごとの有限消去から、任意の可換Noether C-代数Aに対し `B(p)⊗_C A` は左右Noetherとなる。Aの被約性・C上有限型性は不要だが、これは一つのfiber環の係数拡大についての結果であり、pが動くU₀上の相対Noether性とは異なる。

[kuznetsov_gluing_root_hearts.tex](../papers/sections/kuznetsov_gluing_root_hearts.tex) は、滑らかなEと固定blowdown構造に対する正確な制限行列式を `det(Li*M)=O_E(c₁M)⊗q^(χ(O,M)−rk M)` と計算する（`lem:ku-root-restriction-determinant`）。qの向きは貼合せ `RHom_Y(A,O_Y)=RHom_X(κA,i_*q)` で固定する。θが点に誘導するτについて `q=O_E(x−τx)` であり、Q-disjointな階数0の根対象では `O_E(α)=q^(−χ)` となる。滑らかなdel Pezzo曲面の根αは `O_E(α)≠O_E` なので、そのような対象の元のO標識でのχは零になれない。

`thm:ku-root-nonample-rains-heart` は実際の非豊富なheartを与える。滑らかな平面三次曲線E上の八点からsmooth dP1を取り、最後の二中心に対し `α=e₇−e₈`、`q=O_E(x₇−x₈)` を非torsionに選ぶ。二中心は同じτ軌道にあり、Rains §11.3のcoherentな球面層を線束twistで移送すると、`Li*M=0`、`θM=M`、`c₁M=α`、元の標識で `χ(O,M)=−1` となる。Qはnef錐の境界にある。非零な拡張 `0→M→F→O→0` を全ての `gⁿ:θⁿO→O` で引き戻しても非零なので、ample pairのeventual Hom-surjectivityが失敗する。対応する点pは、類 `−K_X−α` の古典的(−1)曲線とEの交点である。

二中心を一致させたtwist後の標識では根層M₀のχは零だが、そのMorita同値は元のOを保たない。σ周期性だけを七対象生成と組み合わせて根を排除する議論は成り立たず、このMにはRHom(O,M)の非零な次数1成分がある。また、この指定heartの非豊富性は、下記で構成する同じC_pの豊富なsection heartと両立する。根対象Mが新heartでも元のheartと同じcohomological次数にあるとは限らない。(−1)曲線からの最初の貼合せHomが一定である先の補題とも両立する。

root非共鳴条件 `O_E(α)∉⟨q⟩` は、上の行列式公式によりQ-disjointな根対象を排除する。全formal (−2)-curveをこの条件へ帰着させる一般の有効性・restrictionの議論は、具体例と区別して確認する必要がある。滑らかなEでは有限個のroot periodのうちtorsionなものの位数を全て超える素数ℓを選ぶと、位数ℓの非自明qはこの非共鳴条件を満たす。この観察はqの非torsion性とは異なる。U_X^Abへの所属は指定Rains heartの非共鳴条件ではなく、別の相対section heartにより全非臨界点で得られる。可算個の共鳴条件を一つのZariski閉境界へ読み替えない。

### 右section復元：固定点・Artin変形・動く非臨界族

[右section環からの導来復元](../papers/sections/kuznetsov_gluing_section_reconstruction.tex)、`thm:ku-noncritical-section-reconstruction` は、各固定複素点 `p∈U₀(C)` に対して `C_p≃Dᵇ(qgr_r R)` を実際のenhanced section関手で与える。ここで `R=B(p)^op`、`qgr_r` は右加群のtails圏である。従来のBの積 `ab=σ^m(b)∘a` に対し、右section積は `a⋆b=σ^n(a)∘b`（deg a=m、deg b=n）なので、反対環を省略しない。eはO、σは(1)へ移る。`qgr_r R` はNoetherなheart、豊富対 `(O,(1))`、homological dimension 2を持つ。この定理自体は複素点上の主張であり、係数拡大とArtin変形は以下の別証明で扱う。

入力は全正次数ACM、中央な正則元gとTHCR商、各fiber環の強Noether性、七対象のclassical生成である。商曲線は整Gorenstein種数1で節点・尖点を許す。Yekutieli (1992), Proposition 6.13・Theorem 7.3の両向きσ-amplenessとbalanced dualizing complex、Yekutieli–Zhang (1999), Theorems 5.1(1)・4.5の正規元による持上げ・χ条件、同 (1997), Theorem 4.2の局所有限性・有限cohomological dimensionから、qgrでの高次消滅を得る。次数一生成や滑らかな曲線を仮定しない。有限global dimension・gの次数3または4を要するYekutieli (1992), Theorem 7.18はこの議論の入力ではない。書誌・一次資料の位置は [文献整理](literature.md) を参照する。

証明上の要点は負軌道のExt²に作用する写像そのものの確認である。正のdg軌道を切断して右環Rへ移し、`Γ(M)_n=RHom(e,σⁿM)`、`F=πΓ` を構成する。商曲線への導来制限・随伴から `Rω_R j_*P≃Res Rω_(R/(g))P` を随伴単位と両立して同定し、Cartier三角で `Ext²(e,σ⁻¹e)` のtraceが零にならないことを示す。Serre双対と七対象生成により充満忠実となる。本質的全射は、像の生成元から各対象へのRHomが有限次元であり、元の圏のsmooth対角によりperfect加群となることから得る。対象側の有限global dimensionを先に仮定する循環を避けている。証明全文は論文に置き、ここでは依存と注意点だけを保持する。

原稿の主要論証と一次資料の適用条件を別担当のAIが点検した。既存入力全体を今回全面的に再検証したという意味ではなく、形式証明器による検証・包括的新規性の確定も行っていない。この復元のための新たな数値計算や既存数値検算の再実行は行っていない。指定Rains heartの非豊富性はこの別heartを排除せず、根対象の元のcohomological次数を新heartへそのまま移さない。

**固定点の任意Noether係数拡大。** [係数拡大の節](../papers/sections/kuznetsov_gluing_base_change.tex)、`thm:ku-section-constant-base-change` は任意の可換Noether C-代数Aについて `Ind(C_p)⊗D(A)≃D(QGr_r(R_p⊗A))` を証明する。体上のtails Ext表示と有限cohomological dimensionで全twistのcompact性を示す。作用付き対象の圏のexactな忘却随伴によりcohomological dimensionを保ち、有限Noether syzygyで有限cohomologyと相対Serre消滅を得る。七軌道の実dgEndをtensorすることでMorita同値を構成する。全体拡大、相対Serre構造、非平坦なものも含む任意Noether係数変更を扱い、`cor:ku-section-geometric-moduli-point` はM(C)の全条件を確認する。

**全通常Artin Morita変形。** [Artin復元の節](../papers/sections/kuznetsov_gluing_artin_section.tex)、`thm:ku-artin-section-reconstruction` は、非臨界pを特殊ファイバーとする任意のsmooth properなO-marked変形D_Aに適用できる。正軌道のperfect複体は特殊ファイバーのACM集中により次数別自由になる。任意Noether A-代数Tで、J=m_ATは冪零、R_T/J=R_p⊗(T/J)はNoetherなので、有限filtrationからR_Tの左右Noether性が従う。閉基底の導来随伴、flat heart、compact性の持上げを確保し、実section関手のHom比較をJの各層からTへ持ち上げる。sourceの七対象生成も同じ冪零conservativityで保たれる。許容Abel変形と全Morita変形の同型類は点付き古典変形に一致し、形式空間は滑らかな十次元である。任意flat Grothendieck変形全体をこの許容変形へ無条件に同定しない。

**動く族の中央曲線商と普遍Noether性。** [相対Noether性の節](../papers/sections/kuznetsov_gluing_relative_noether.tex) はU*=U₀\{p₀}の普遍反標準曲線h:E→U*と実Abel線束qからrestriction rを作る。Rainsの比較をfull exceptional生成系の全forward RHomへ適用し、rのファイバーを実divisor制限に同定する。cotwistは `S[-2]⊗H`、係数線は `H=R¹h_*O_E` である。曲線側twistの核をflatなgraph-lineへ認識して、自己同型と可逆層を相対的に構成する。中央線の像は垂直接線であり、各次数の局所分裂する商列から任意基底変更と両立するTHCR商を得る。Keelerの相対σ-amplenessとIの整種数一曲線の二重切断環補題、二つの中央元の持上げ、基点近傍の既存atlasからの降下により、任意Noether `Spec T→U₀` で `B_T` と `B_T^op⊗_T B_T` は左右Noetherとなる。従ってflatな局所Noether tails圏とそのAbel基底変更も構成できる（`cor:ku-relative-flat-tails`）。導来比較と許容条件は次の二段階で確認する。

**動く族の相対χと有限cohomological dimension。** [相対cohomologyの節](../papers/sections/kuznetsov_gluing_relative_cohomology.tex)、`thm:ku-relative-local-cohomology` と `cor:ku-relative-tails-cohomology` は、固定Xへの任意Noether射 `Spec A→U₀` で両側の相対χ、`cd Γ_R≤3`、`cd ω_R≤2` を与える。中央商D=R/(g)とのtorsion比較では、切断R/R≥nのTor₁が内部次数nだけにあり、十分離れた切断への遷移が零となることを使う。g局所化のfiltrationは各内部次数で有限段階に安定し、曲線の有限cohomologyをRへ移す。coherent cohomologyの有限性、Serre消滅、sectionの最終飽和、相対ample pairと全twistのunbounded compact生成が従う。体上のbalanced-dualizing持上げを一般Noether係数へ適用してはいない。一般coherent対象のcohomologyが非flat base changeと通常のtensorで可換するという主張も含まない。

**全Noether基底の実section復元。** [相対sectionの節](../papers/sections/kuznetsov_gluing_relative_section.tex)、`thm:ku-relative-section-reconstruction` は `F_A=π_AΓ_A` による `Ind(C_A)≃D(QGr_r R_A)` とcompact部分の同値を構成する。任意の非平坦なNoether係数変更と両立し、有限七軌道のdgEnd比較が実際のperfect Morita核を与える。source生成にはRainsの代数閉拡大体上の同じ議論と、全素idealの剰余体によるunbounded複体の検出を用いる。複素閉点だけではgeneric supportを排除できない。targetではHodge線Hを保持したCartier列から軌道Homのperfect性と任意基底変更を先に証明し、curve sectionの実unitでtraceを同定する。sourceのSerre pairingから負Hom比較は有限射影加群のsplit injectionとなり、同階数から同型を得る。点ごとの次元一致だけから写像の同型を推論してはいない。

**最大Abel実現開。** `cor:ku-relative-admissible-abel` は任意の上記AでMの全相対条件を確認する。同じgraded環束のtails・unit・有限窓核をcoherence込みで有効降下し、`thm:ku-maximal-abel-noncritical` は `U_X^Ab=U₀` を与える。heartは相対Ind圏内で三角族とeから内在的に決まり、幾何学的ファイバーのcoherent圏のhomological dimensionは2である。この二節には本文証明があり、pro-Torと局所化、全素idealでの生成、Hodge線を保つtrace、実核と非flat base change、M条件と降下の主要論点を独立AIが点検した。人間による全証明確認・形式証明器・包括的新規性確認とは区別し、新たな数値計算による検証とは扱わない。

**曲面も動く族への拡張。** [相対幾何](../papers/sections/kuznetsov_gluing_moving_abel_geometry.tex) と [moving section復元](../papers/sections/kuznetsov_gluing_moving_abel.tex) が正本。IIのsmoothな古典atlas V上で、実Abel atlas T→Vを固定fiberへ制限せず使い、残余のj!Oを相対点開へ入れるとT→X_Vと係数線Hが得られる。基点での相対接写像は同型なので、T→X_Vは局所étaleとなる。Hを局所自明化し、構造対象を保つ実核を得る。基点を除く領域では `qcan=O_E(−δ)⊗i*L⊗h*p*L⁻¹` が実restrictionを定め、Hodge線 `R¹h_*O` を持つcotwistとgraph核から乗法付き中央THCR商を構成する。係数線を途中で除かない。

中央性の閉点検査はsmooth有限型普遍基底でのみ行い、局所分裂する次数別完全列を任意基底へ引き戻す。Keelerの相対定理・中央元持上げ、pro-Tor比較と内部次数別有限安定化、任意代数閉拡大体での七生成と全素剰余体検出、先行するtarget Hom perfect性と実trace比較が、一般係数の `πΓ:Ind(C)≃D(QGr_r R)` を与える。`thm:ku-moving-section-reconstruction` はcompact部分のperfect核と非平坦導来係数変更を含み、`thm:ku-moving-maximal-abel-stack` は全許容Abelな局所点模型のstackを普遍非臨界開へ同定する。臨界閉スキームの相対有限平坦性・厚みの公式や、全nc族の被覆をこの証明の前提にしない。

**非正則基底での対象の区別。** 上記の相対同値は大きい導来圏とそのcompact部分について述べる。例えばA=C[ε]/ε²ではQGr A[t]≃Mod Aだが、A/(ε)はcoherentであってもperfectではない。従って一般基底でPerf=Db cohとはしない。またgraded section複体Γ(M)は有限生成cohomologyを持ってもR上perfectとは限らない。必要なのはπΓ(M)のcompact性と実Morita核のperfect性である。

**方法上の障害と残る範囲。** 全Artin実現は有限な冪零filtrationを使うため、それだけで代数的開近傍を供給しない。Abramovich–PolishchukとPolishchukのopen-heart/constant-family定理も、既存t構造または固定圏を仮定するので、変動する圏族にheartを構成する定理としては使えない。本件の固定X・動くXの点模型は上の実相対sectionで扱うが、この障害は任意の圏族へ拡張するときに残る。具体的な文献の仮定は [文献ノート](literature.md) を参照する。固定した複素Xの全自己同値は前項でf_*T^mへ認識した。固定XだけでなくXも動く任意局所Noether基底で全同値groupoidと点模型stackを認識し、次数1の幾何化開の古典companionも降下した。さらに動く非臨界族の相対section復元と比較核の二障害判定も得た。局所幾何化済み許容Abel族の比較核は全locally Noetherian基底で大域化できる。局所幾何化済みAbel族の点模型への所属は二次・三次の有限認識で得た。未解決なのは、parity核の大域比較、全nc族の局所幾何化とその境界、全Mの被覆・成分数である。

### 全次元の通常Ku・rotation・古典companion

主証明は `kuznetsov_rotation_deformations.tex` と `kuznetsov_standard_relative.tex`。ここでは再開に必要な構造と注意点だけを記す。通常Kuは `⟨O,…,O(n−2)⟩^perp` であり、n≥3ではO^perpと異なる。

**低次Hochschild群と自然なKS。** 全n≥2でHH<0=HH¹=0、HH⁰=C。rotation R=L_O(1) の固定HH²はJac(F)_hで、その次元はb_(n,d)。nonidentity sectorのHH²はn=3、g=−1の1次元だけである。全奇数HHの消滅は偽で、d1・n4の位数3 sector、d2・n5の位数4 sectorはHH³に寄与する。実比較核の方法はHH³を使わない。

重み付き窓と評価三角によりRをgraded MFのshift (1)へ移す。character twistのHH cohomology作用は誘導対角核のg成分上のχ(g)（規約を反転すれば逆数）であり、homologyに関するBFK Theorem 6.5だけから推論しない。BFK Theorem 5.39は一般Koszul公式から用い、孤立特異点の表示に残る奇数項をそのまま採らない。

幾何KS単射性はn≥3でweighted residueから証明する。重みの総和W=n+5／n+3、関係次数h=6／4に対し、p=ceil(W/h)−1、a=(p+1)h−Wとするとn−2p>0。socle次数M=4n+2／2n+2であり、J_a J_(M−h−a)=J_(M−h)。d1ではH_w=3w²+B₄によってw次数≤1に簡約し、重みaをv単項式から切り出す。d2では通常次数の単項式分割でよい。完全対よりJ_hのJ_aへの作用が忠実となる。例外blockはHH_0にしか寄与せず、cap互換からKuへのKSも単射。Todd補正は省略せず、H¹Tに対する補正がH²O=0へ落ちることを使う。n=2は既存曲面定理である。

**実Artin復元。** Artin変形上でO(j)を持ち上げ、T=(1)を一つ選ぶとR=L_O Tは通常Kuを保ち、R^(n−1)=S_Ku^−1[n]。自己同値gを両側へ持ち上げた比較核Pの障害o(P)はHH²に入り、HH¹=0によるP≃gPg⁻¹から固定部分に入る。古典KSで障害を一意に消し、単位・余単位へのNakayamaから実Morita同値を得る。有限群作用のcoherenceや形式hullのalgebraizationは不要。同型類の一意性であり、スカラー2自己同型は残る。

古典companionへのretractionは、古典座標tだけをρ*(t)へ取り替えると、形式環S[[D₁,…,D_n]]またはS[[p_ij]]/(Plücker)の射影になる。従ってKu固定ファイバーはn次元形式円板／Gr(2,n+1)錐の頂点完備化。d2はn2でAhat³、n3で非退化二次式1本の5次元錐、n≥4では頂点は非LCI。形式ringの積表示は非標準で、companionと既存shadowの一致を主張しない。

**三様体の制限写像。** `thm:threefold-poisson-restriction-zero` はKuznetsov Theorem 8.8のnormal複体M=[V⊗L→L²]⊗ℓ^∨（次数0,1）から、ker r_Y=H⁰Λ²T_Yを示す。α¹はv_i dv_j−v_j dv_i、α²は被覆対合の符号から零。d1の評価の基点を除かず導来複体を使い、tensor LによるHKR混合も対合で制御する。余核W⊗ℓ^∨は1次元。d1では対合で−、d2では＋であるため、d2の形式復元にはdeckだけでなくrotationを使う。κ_Yは両次数で零である。

**有限型への移行。** `cor:zero-neighborhood-full-graded-recognition` の任意基底上の全同値認識が、通常blockのfull O同値への降下を与える。O(j)の基底線束捻りは評価核で相殺される。simpleな同値双加群のGm-gerbeを局所的に中立化し、固定障害のArtin持上げを用いてétale近傍上の古典族と実比較核を得る。古典基底への局所射は平坦、d1またはd2曲面なら滑らか。次数1曲面ではIIIの全核認識から幾何化開の大域古典stack射を得るが、全nで同じ射や一つの大域比較核があるとは主張しない。

### 全次元の多重巡回二次差とFermatの厳密な同時固定環

主証明は [kuznetsov_multicyclic.tex](../papers/sections/kuznetsov_multicyclic.tex)。通常Kuの全次元復元を用い、曲面のtilting模型を高次元に流用せず、全n≥2の具体的な非零二次差を証明した。

**多重巡回周期による移送。** k=n−1、m=6（d1）または4（d2）として `B_{k,h}=A_h[u₁,…,u_k]/(Ω_h+Σu_i^m)` を取る。指定したcoherentなG=μ_m^k作用とその特殊ファイバーの標識を保つ同変companionを構成する（`lem:ku-general-finite-equivariant-companion`）。実比較核のcoherence誤差は1+m_Rの群cohomologyに入り、logと有限群平均化で消える。個々の自己同値の持上げだけから有限群作用のcoherenceを仮定しない。

反復する中央巡回SODと内部shiftの可換性から、G同変化した通常Kuの奇数相対周期は

\[
HP_{\rm odd}(\operatorname{Ku}(B_{k,h})^G/R)
 \simeq H^1_{\rm dR}(E_h/R)((u))\otimes I_m^{\otimes k},
\quad I_m=\mathbb C[t]/(1+t+\cdots+t^{m-1})
\]

となる（`prop:ku-multicyclic-elliptic-sector`）。相対HP、Hodge filtration、Gauss–Manin接続、特殊ファイバーの恒等標識を共に保つ。G不変な古典接空間は活性楕円曲線の一次元変形空間と同定されるので、point曲線の二次類がcompanionの二次類を決める。従って上記曲面の二つの活性式f(x,y)に中央項Σu_i^mを加えた全nの族でも、`[x,y]=hz` の規格化で `δ₂=[det Hess_(x,y)(f)]/8≠0` となる（`thm:ku-multicyclic-quadratic-discrepancy`）。n=3,d1のα=β=1では具体的に `δ₂=−65[x⁶]/4`。これは明示族の定理であり、一般全係数のHessian公式ではない。

**Fermat全方向と稠密開。** `thm:ku-fermat-general-quadratic` は

\[
Y_{n,1}:z^2/2+y^3/3+\sum_{i=1}^{n}x_i^6=0,
\qquad
Y_{n,2}:z^2/2+\sum_{i=0}^{n}x_i^4=0
\]

で、それぞれ

\[
\delta_2(D,D)=\frac{15}{2}\sum_iD_i^2[x_i^4y],
\qquad
\delta_2(P,P)=18\sum_{i<j}p_{ij}^2[x_i^2x_j^2]
\]

を与える。d2ではPlücker錐上の二次関数として読む。独立な対角巡回指標により混合項はなく、全非零積分可能方向で非零である。`lem:ku-general-quadratic-algebraicity` はこの二次差を古典零切断上の代数的束の切断へ降下させる。Poisson錐の射影化はP^(n−1)またはGr(2,n+1)なので、零集合のproper像を除くと、全nでFermat点を含む稠密開上の全非零積分可能方向の非消滅が従う（`cor:ku-general-all-directions-quadratic`）。d2の非積分可能な二重ベクトルを形式方向に含めない。

**標識付き同時固定環の高次項を含む決定。** 特殊ファイバーを固定し、shadowと通常Kuの両方を自明な古典変形に保つ形式ファイバーについて、次の厳密な局所環を得た。

| Fermat模型 | 完備局所環 | 長さ・Hilbert級数 | 証明ラベル |
|---|---|---|---|
| d1、全n≥2 | C[[D₁,…,D_n]]/(D₁²,…,D_n²) | 2^n、(1+t)^n | `thm:ku-fermat-one-exact-intersection` |
| d2、全n≥2 | C[[p_ij]]/(I_(2,n+1),p_ij²) | n≥3の冪零指数n+1、最高非零次数n。全多重次数とHilbert有限和を決定 | `thm:ku-fermat-two-exact-all-dimensions` |

d1では平方を含まない非定数単項式の指標に対応するJacobian出力成分が存在せず、全高次項が平方イデアルJに入る。二次主成分はJ/mJを張るのでNakayamaから定義イデアルが厳密にJとなる。

d2の全次元証明は [kuznetsov_fermat_plucker.tex](../papers/sections/kuznetsov_fermat_plucker.tex) にある。N=n+1として、平方を零にしたPlücker環A_Nでは、長さ4以上の単純サイクルは各頂点のSym²C²の交代化で零となる。三角形に接続する辺もPlücker関係で零、二つの孤立三角形の積は3×3 Gram行列式が各p_ij²に入ることから零となる。従って非零になり得る単項式は森、または孤立三角形一つと森だけである。全頂点の正次数が2以上なら孤立三角形だけとなる。

sourceの指標はp_ij↦ζ_iζ_jp_ij、targetのJacobian標準単項式x^αの係数は∏ζ_i^(−α_i)、0≤α_i≤2、Σα_i=4である。この指標を持つグラフは次数1の頂点を持てず、三角形ではΣα_i=6となるため、A_Nの該当成分は全て零である。したがって全高次がJへ入り、二次成分18p_ij²とNakayamaから定義イデアルは厳密にJとなる。自然なPoisson錐の同定を使い、特異な錐を接空間だけから線型化しない。

森と孤立三角形の辺数からN≥4ではm^N=0、星状単項式の非消滅からm^(N−1)≠0。N=3は三変数平方零環で冪零指数4となる。低次元のHilbert級数は次の通りである。

| n | Hilbert級数 | 長さ |
|---:|---|---:|
| 2 | 1+3t+3t²+t³ | 8 |
| 3 | 1+6t+14t²+14t³ | 35 |
| 4 | 1+10t+40t²+75t³+35t⁴ | 161 |
| 5 | 1+15t+90t²+265t³+294t⁴+51t⁵ | 716 |
| 6 | 1+21t+175t²+735t³+1386t⁴+742t⁵+91t⁶ | 3151 |

**全多重次数の公式。** 多重次数aに対し、a_i≥2の頂点数をr、その次数の総和をD、a_i=1の頂点数をmとする。`β(m,j)=binom(m,(m−j)/2)−binom(m,(m−j)/2−1)` を0≤j≤mかつ偶奇一致のときに定義し、それ以外を零とする。r=0の次元はβ(m,0)、r≥1では `β(m,D)+(r−1)β(m,D−2)+1_(r=3,D=6)β(m,0)`。通常次数は(D+m)/2である。支持集合とd_i≥2の組成を合計した有限和は `eq:ku-plucker-all-hilbert` を参照する。

構造的な理由は、全d_i≥2の括弧平方商がSL₂表現として `Sym^D V ⊕ (Sym^(D−2)V)^(r−1)` となり、例外がr=3,d=(2,2,2)の三角形による自明表現一個だけであること。葉を飾った道の消滅と、三角形Tの消滅式 `T(s_j²,s_jt_j,t_j²)=0` が核心である。完全な証明は新節に置き、ここに重複しない。N≥6の最高次数の次元はN(N²−4N+5)/2。三角形イデアルとsocleの共通部分は次数3+q、q=floor((N−3)/2)に集中し、次元は `binom(N,3)binom(N−3,2q)Catalan(q)`。これによりN≥6は非levelである。全socleの分類は未決定。

N=5,6の値は全関係行列の有理数上の行消去で求め、[verify_kuznetsov_fermat_plucker.py](../computations/verify_kuznetsov_fermat_plucker.py) で再現する。[verify_kuznetsov_plucker_hilbert.py](../computations/verify_kuznetsov_plucker_hilbert.py) は同じ消去器を使ってN=3,…,7の全Hilbert係数を一般式と比較し、さらに五種の多重次数で二次transvectantの共通核を独立に検算する。両経路は全て一致した。N=8の長さ13679は公式評価であり、全関係消去はしていない。全次元の環とHilbert公式の証明はこれらの有限計算からの外挿ではない。n=3については、六変数平方零環でPlücker式qの乗法A₂→A₄が同型となることと偶性による別の二次有限決定性の証明も有効である。そのm⁴評価を一般nへ延ばしてはいない。全nの多重次数別Hilbert関数と長さは `thm:ku-plucker-multigraded-hilbert`・`cor:ku-plucker-all-hilbert` で決定した。Fermat以外の一般高次元での二次有限決定性は未決定である。これらは標識付き形式ファイバーであり、粗商の長さやPoisson比較の一般次数5・4ではない。

**無標識として主張できる範囲。** 上の多重巡回一変数族ではcompanionとshadowの二次類はcと−2c、c≠0である。有限なAut(Y)は−2を固有値に持てないので、C[h]/(h³)上の古典族としては特殊ファイバーの標識を忘れても非同型となる（`prop:ku-multicyclic-unmarked-classical-discrepancy`）。通常Ku自体の無標識非同値には対応する古典Torelliを別に要する。全nのTorelliを推論せず、次項では固定したnc-cubicの次数1三様体の定理を使う。

### nc-cubicとの具体的な関係

固定入力は [nc-cubic v95](https://github.com/uedakazushi/nc-cubic/tree/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf)。n=3,d=1では既知のR³≃τ[1]により、全ambient Abel変形のKuでτが持ち上がる。本稿の実核証明は `nft:thm:deck-formal` の幾何的因子と整合するが、その形式hull比較を前提としない。`nft:cor:reduced-product-divisor` の偶符号族の三重積の最大小行列式idealは(λ)、古典次数1三様体の族では零。従ってλ≠0のArtin族およびλ=t^kの分岐弧は、ambient nc del Pezzo変形の通常Kuとして実現しない。idealは相対Morita不変なので、同値に対合標識の保存を要求しない。

`nft:thm:triple-kernel` の完全不変量は可換三次五様体・次数1三様体・指定偶符号残余圏の合併内のもの。未知圏の所属認識は `cog:thm:recognition` の周期整合・外積型軌道コホモロジー・厚生成・Massey三次式を要する。`vbm:thm:semistable-pair` の実核は指定二成分の和に対するもので、全四成分への延長・一般ファイバー比較は未完成である。反標準軌道B_m=Hom(O,S_tot^−m[nm]O)と残余圏の対角自然変換R_j=Hom(id,(S_Ku^−1[3])^j)を混同しない。

**三重積核の古典Torelliを使う新しい帰結。** d1、n=3の多重巡回族では、étale近傍上の実古典companionとshadowの相対Isomは有限unramifiedである。上の無標識二次不一致から、このIsom空間の閉像は基底曲線全体ではない。従って非空開の全複素点で両古典三様体は非同型となり、固定commitの `nft:thm:triple-kernel` が与える古典次数1三様体の復元を適用すると、元のnc三様体の通常Kuとshadowの通常Kuは無標識でもMorita非同値となる（本稿 `cor:ku-threefold-unmarked-shadow-discrepancy`）。同値に巡回群・特殊ファイバー・例外blockとの貼合せの保存を要求しない。ここでは両辺が実比較核によって古典Kuに同定された後に複素閉点上のTorelliを使い、未知圏の所属認識や任意Artin基底上のTorelliを仮定しない。

曲面の一般全係数二次差・両次数の極消滅・s=0と、両次数全nのFermat厳密環は確定した。短いd1零方向は四次で阻害され、長さ5は二次零incidenceの節点と両代数分枝の原点近傍へ相対化できた。基点近傍の実Ku固定Abel族、動く古典族の相対点開部分・Abel縮約の降下、全点の通常Morita変形、点開部分保存同値の認識を得た。点貼合せ族の二次積は長さ12の臨界スキームZを復元し、三次は臨界点で正確にh⁻¹=2・h⁰=9となる。相対三次層はtorsion-freeで、その非局所自由スキームはZより真に厚い。非臨界点では全正次数ACM、三次による全次数集中判定、各fiber環の左右強Noether性、七対象のcompact・classical・strong生成、生成≤3・関係≤8の任意基底変更に両立する有限表示を得た。指定Rains heartが非豊富となる実例と両立して、固定複素点p∈U₀(C)では `C_p≃Dᵇ(qgr_r(B(p)^op))` と別のNoetherな豊富heart・homological dimension 2を得た。固定点の全Noether係数拡大と全通常Artin変形のAbel実現に加え、固定Xの任意Noether基底 `Spec A→U₀` で普遍Noether性、相対χ・有限cd、実πΓ同値とperfect核・非平坦導来基底変更・Abel降下を証明し、`U_X^Ab=U₀` を得た。残余Euler等長群W(E₈)×C₆と全自己同値の点数値軌道六種を求め、rotation・shiftの実chart交叉、係数線とcocycle、全自己同値群Aut(X)×Zと点貼合せのO保存同値類まで記述した。さらに動く曲面族の全核をIsom×underline Z×B G_mへ認識し、局所点模型のstackを古典普遍曲面に同定した。実核で局所幾何化された次数1の古典companionは大域降下する。動く非臨界族の相対section復元と、大域比較核の二障害判定も得た。単純非輪状rank一層を点idealと縮約型に分類し、Vがその全層locusであることと二次・三次の有限判定を得た。単純対象の滑らかな回転商による整数torsorの消滅と自己Euler数によるgerbe消滅を合わせ、局所幾何化済み許容Abel族の大域比較核を全locally Noetherian基底で構成した。一次・二次軌道で数値点型を決定し、反標準制限が単純な部分ではcoherent層表示を仮定せず点idealの偶数shiftを認識した。二次評価射・中心作用・graded cuspによって全Π零の二次条件付き認識も得た。零次元torsionを持たないcohomology層への振幅上界と単回例外mutationの完全な候補分類も得た。全局所幾何化済みAbel部分の普遍非臨界開による分類を踏まえ、次は局所幾何化の境界を調べ、Elagin–Shinderの正確な本文とも比較する。種数9正規化上の四次零因子と三次Fitting厚みの正確な局所型は並行課題である。parity核の大域比較、全nc族の局所幾何化と全モジュライの被覆・成分数、高次元一般係数の二次公式・全次元Torelliは未解決である。

## 5. Veronese持上げの有効範囲

`P=Sym E⊂Z(B)`、`rank E≥2`、`B`がP平坦、かつ普遍的に `Z(B)_r=P_r` なら、`Isom_gr(B,B′)→Isom_gr(B^(r),B′^(r))` は `μ_r`-torsor。証明は次数1中心による `P^(r)` の認識、射影空間束の偏極付き復元、中心変数u,vでの局所化と

\[
B=B[u^{-1}]\cap B[v^{-1}]
\]

による貼合せを使う。次数1生成は要求しない。`n≥3`では `rank E=r=n−1≥2`、`n=2`ではr=1なので持上げ問題自体がない。

**適用できない領域。** 可換点では中心がB全体であるため普遍中心条件は成立しない。Artin量子化でも、`h²=0`なら多くの `h b` が中心になり、形式generic fiberでの中心計算を零切断近傍へ移せない。全方向有限族では、以下の証明により固定低次数中心条件を零切断近傍の非零部分全体で確保した。第11項の規格化族では全非零hで中心を直接証明し、次数ごとの最大小行列式から任意基底変更を得た。

### 全方向有限族の稠密開への適用

非零方向上でK=ker Dまたはker Pを取り、P=Sym Kとする。活性filtrationの最高次中心元は非零である。完全対称化写像の活性次数別ブロックが可逆で、Ωのz²係数が1/2だからである。最高次AS整域から `gr B=P⊗(A_top/(ω_top))` を得る。全閉ファイバーで `C=B/(K)B` のHilbert級数が一定となり、被約普遍係数上の有限行列の階数判定から各C_mが局所自由になる。次数別の分裂を選ぶと `B≅P⊗C` がP-加群同型となる（`lem:simultaneous-central-flatness`）。この同型そのものを移すので非被約基底でもP-flatである。

固定qに対し、生成元との交換子 `δ_q:B_q/P_q→⊕_w Hom(V_w,B_(q+w))` の最大階数開U_qは普遍的に `Z(B)_q=P_q` を満たす。任意の滑らかな可換係数fと非零方向ξで `(f,hξ)` をC[[h]]へ引戻すと、δ_q/hの還元は古典Poisson交換子であり、`lem:classical-casimir-center` から商上単射。従って有限型行列のある最大小行列式はこの直線上の非零正則関数となり、U_qは全てのこのようなrayと非空開で交わる（`thm:finite-low-center-open`）。形式級数へ有限hを代入する議論ではない。

n≥3では一つのq=r=n−1を固定するだけで、二中心変数によるVeronese持上げと第4項の認識を組み合わせられる。したがって稠密開U_r上で `Eq^O=Isom_gr(B,B′)/G_m`（`cor:finite-full-graded-recognition`）。n=2はr=1なのでV全体で成立する。全中心の最小性を示す無限個の開条件の交叉は不要である。重み付きgraded同型には高重み変数への同次数多項式の加算も含め、線型変数変換だけに狭めない。

### 零切断全体を保つ一様化

方向解消ν:Y→Vを、d1ではO_(P(E*))(−1)、d2ではO_(Gr(2,E*))(−1)の全空間から作る。νはproperで零外同型であり、例外因子は全smooth係数×全射影方向である。KはY上の束となり、Sym^q K→ν*B_qは例外因子上ではmonic z除法、零外では中央P分裂により全ファイバーで単射となる。従って商Q_qは全Yで束である。交換子をtautological sectionτで割った写像Q_q→M_q⊗O(1)は、例外因子の全点で古典Poisson中心=Pにより単射となる。悪い階数locusのproper像を除けばZ⊂V°かつV°\Z⊂U_qを得る（`thm:low-center-zero-neighborhood`）。νを平坦とは仮定しない。

q=n−1に取り、第4項のH→Eの開性と可換零切断の幾何学的saturationを使う。V°上の全閉矢は両端が可換か両端がU_qに入るためHに属す。従って開埋込みH→Eは全射、すなわち同型である（`cor:zero-neighborhood-full-graded-recognition`）。これにより冪零方向と零への特殊化を含む任意基底上の全同値が通常Bから復元され、未商化のVeronese制限もμ_(n−1)-torsorとなる。sourceの平坦性には第4項のCasimir Jacobian補正による別の証明を用いる。


## 6. 次数の内在性

Hilbert級数は次数1で `(1−t+t²)/(1−t)^(n+1)`、次数2で `(1+t²)/(1−t)^(n+1)`。反標準軌道のHomが `B_{rm}` に一致し高次Extが消えるなら、`χ(O,H^mO)` の第n差分は `d r^n`。相対RHomperfectかつ基底変更両立ならdは局所定数。主原稿で定義したMにはSerre周期n−1と有向ACM条件を課しているので、この仮定が満たされる。従ってMのd=1,2は開閉に分かれるが、各次数の既約成分数は依然不明。広い豊富列型Aについては同じ結論を主張しない。

## 7. 相対augmentation Extと形式一般ファイバーの中心

任意の可換Rと冪零Jについて、Aの各次数がR自由で、A/JAが重み付き多項式環なら、augmentationと対角のKoszul分解が同じシフトと階数で持ち上がる。各syzygyはR射影であり、全短完全列はR分裂する。双対分解の最上位にaugmentationを付け、冪零誤差を持つ縮約を逆転させると、左右で `Ext_A^i(R,A)=0 (i≠N)`、頂点で `R(W)` が従う。主原稿 `prop:nilpotent-weighted-as`。

中心商BがR平坦ならchange of ringsにより `Ext_B^{n+1}(R,B)=R(n−1)`、他の次数は零。本件のmonic分裂は商の平坦性を任意基底変更込みで保証する。このExt計算単独では通常の絶対global/injective dimension、Calabi–Yau性、Nakayama消去を結論しない。ambientの相対CY同型は第10項の別証明による。

中心正則性だけでは普遍的正則性は出ない。`R=k[t], A=R[x], Ω=tx` は正則だが、t=0ではΩ=0となる。商のR平坦性という仮定を落としてはならない。

固定した複素点 `(X,π≠0)` の適合Casimir環 `P=C[s_1,…,s_{n−1}]` については、古典Poisson中心を正確に計算できる。`K=Frac(P)` 上の活性三変数超曲面は幾何学的整である。次数1はyの三次項が平方にならないこと、次数2はf4が平方なら全体の分岐四次式に重複因子が生じるか活性P¹が特異点になることを使う。一般rank2と幾何学的整性から分数体中心はK、monic P自由基底から切断環の中心はP。

従って `hπ` の量子化を内部次数ごとに完備化した環の中心は次数別に `P_ℓ[[h]]`、`C((h))` 上の形式一般ファイバーでは `C((h))[s]` となる。中心の最低h係数を順に引く証明であり、任意のC((h))-代数への基底変更でも有限交換子行列の核が保たれる。P上の自由性と合わせ、**全ての固定した非零Poisson方向の形式一般ファイバー**でVeronese持上げの代数的仮定を実現する。

これは条件付き復元定理の代数的仮定を実際に与える。C((h))上のtailsの相対Serre条件や、有限複素hへの特殊化を同時に証明したことにはならない。第8項のSerre公式は局所Artin基底とその基底変更についてのものであり、C((h))への無条件の移行ではない。Artin商の追加中心とは両立する、異なる基底上の主張である。

## 8. Artin族の相対幾何とSerre公式

局所Artin R上で交換子がmBに入るため、固定斉次元fのad_fは冪零。B₀上で非零な固定fの冪は左右正則Ore集合となる。一般の係数変更T上で任意の非零元を取る主張ではない。例えばT=C[t]/t²のtxは零因子である。

次数2ではx_i、次数1ではx_iとy⋆zで被覆する。後者ではy,zがともに可逆となり、z⋆y^{-1}が次数1の単元になる。`B_f⊗_B B_g≅B_fg` は平坦性・可換還元・有限filtrationから従う。有限Čechは任意の加群に対する導来sectionを計算し、q≥0でKodaira消滅を持ち上げて `B_q≅RHom(O,O(q))` を得る。非平坦な加群のČech項自体が基底上平坦とは限らない。

全整数qのČech複体は有界R自由で、還元コホモロジーは有限次元。有限な冪零摂動によって有界有限自由模型へ縮約できる。これがRHomの相対perfect性と任意基底変更を与える。任意の正周期rの豊富性はcoherent対象の有限m-filtrationと相対Serre消滅・生成から証明する。

smooth性は `lem:dg-compact-nilpotent-lift` を対角dg加群へ適用する。補題はDDL Proposition 5.8の論法の直接証明であり、特殊ファイバーでcompactなdg加群はArtin基底上でcompactとなる。各対象のcoinduction towerを**先に作ってから直和**することが重要で、coinduction自体の直和可換性を仮定しない。重み付き二重tailsの平坦な対角 `Δ_{p,q}=B_{p+q}` も構成するが、主証明はその積Morita同定を必要としない。

smooth proper模型Aに対してA*=RHom_R(A,R)が相対Serre関手を表す。`S_R(1)^{n−1}[−n]` の核Pは対角に還元され、HH¹(X)=0からP≅A。写像の持上げ障害がHH¹であることを使っており、まだ存在しない対象の持上げに必要なHH²を省略した議論ではない。これにより `S_R≅(−(n−1))[n]`。

相対Serreの対象はPerf。R=C[ε]/ε²の自明族でもO_X⊗Cはcoherentだがcompactではなく、全Db(coh)を同じ圏としない。

fppf stack化のArtin完成は `lem:artin-stackification-comparison` により変わらない。局所Artin C基底のfppf被覆は有限忠実平坦な局所Artin被覆で細分でき、その全Čech重なりも同じ試験環内にある。枠付き形式関手h_RXの等化子降下を用いるので、正次元基底上の未証明の全比較は不要。

## 9. 有限自己同型群と形式粗商

HH¹剛性によりframed群oidは離散なh_RXに同値。枠を忘れると `[Spf R_X/Γ_X]`、Γ_X=Aut(X)となる。有限Γ_Xに不変な軌道接空間の補空間Nを係数表現内に取り、G×(f+N)→Uの形式逆を使えば、`R_X≅completed O_(H¹T_X×C_n,d),0` をΓ_X同変に選べる。特異錐の任意作用の線型化を仮定していない。

不変式環は正規Cohen–Macaulay整域で同じ次元を持つ。poisson-del-pezzo命題9.4の稠密開ではΓ_X=μ₂で、通常の変形方向には恒等、Poisson方向には符号反転として作用する。従って粗形式商は形式円板とPoisson錐の第二Veroneseの完備化の積。粗商の接空間次元はd1で `b(n,1)+binom(n+1,2)`、d2で `b(n,2)+n(n+1)^2(n+2)/12`。

| n | d1の次元／粗接空間次元 | d2の次元／粗接空間次元 |
|---:|---:|---:|
| 2 | 10 / 11 | 9 / 12 |
| 3 | 37 / 40 | 24 / 39 |
| 4 | 107 / 113 | 52 / 95 |
| 5 | 260 / 270 | 99 / 195 |

全n≥2で両次数とも粗商は特異。粗商のArtin点を変形同型類と取り違えない：εQ≠0と零は異なる軌道だが、符号不変式は偶数次なのでC[ε]/ε²上で同じ粗点へ写る。

## 10. 体積形式とambient CY

標準体積形式に関してambient括弧の発散は恒等的に零。d1は混合偏微分の可換性、d2は `Σ p_ij f_ij=0` による。d2のArtin係数Pを二つのベクトルの外積へ持ち上げる必要はない。

Kontsevich–Shoikhetの対を固定すると鎖formalityは有限な冪零twistで定義でき、各随伴次数のHKRにより擬同型。体積形式に対応する `HH_N(A/R)_W` の類を、有限自由対角分解の双対性で `A^!→A(W)[−N]` へ移す。還元がKoszul同型なのでconeは冪零完全性補題で消える。このbimodule CY同型は任意基底変更と両立する。

N=n+2、W=n+5またはn+3。これはDolgushevの既知のunimodularity原理の相対・重み付き適用であり、negative cyclic CY構造まで主張していない。中心商の随伴複体の計算単独をbalanced dualizing complexやtails Serre双対の証明としない。

## 11. 有限パラメータ族・中心公式・補助次数の障害

主証明は原稿 `sec:finite-auxiliary-quantization`。ここでは再開に必要な選択と適用範囲を整理する。

### 二つの構成

負の補助次数を持つJacobian括弧では、r次グラフ項が補助次数を少なくともrだけ下げる。各入力に対する積とCasimir持上げが有限多項式となり、全有限h・任意中央係数で量子化できる。中心元の最高補助項がz²/2+V_topなので、filtered monic除法により商はx^a y^b z^ε（ε≤1）を基底に持つ。グラフ係数の具体値を計算することなく有限表示の存在まで証明できる。

別に分離型potentialでは `[x,y]=h z`, `[y,z]=h P'(x)`, `[z,x]=h Q'(y)`。P≤5、Q≤3とし、d2はp5=0とする。中心元は

Ω = z²/2 + P + Q − h² Sym(P''Q'')/12 + (2/3)h⁴p5(3q1q3−q2²)x − (3/2)h⁶p5q3²P'。

これは全係数の厳密公式で、h-adic打切りではない。唯一のoverlap zyx、三つの中心交換子、両方の内部次数と補助次数を `computations/verify_finite_families.py` で有理数係数のまま検証する。グラフ量子化とこのpotential量子化を同じ座標で同一視していない。

| 次数 | 内部重み x,y,z | 補助重み x,y,z | 内部関係次数 | 分離型の係数次数 |
|---|---|---|---|---|
| 1 | 1,2,3 | 6,10,15 | 6 | deg p_i=6−i, deg q_j=6−2j |
| 2 | 1,1,2 | 3,4,6 | 4 | deg p_i=4−i（p5=0）, deg q_j=4−j |

中央変数sは両次数ともn−1個、内部次数1・補助次数0。グラフ族ではd2のx⁴と全active三次以下、d1のx次数≤3のA4(x,s)yとx次数≤5のA6(x,s)を許す。分離型potentialは計算可能な部分族であり、混合項を含むグラフ族とは区別する。

### 非空性と普遍中心

滑らかな可換点はd2の `z²/2+x⁴+s1 y³+Σs_i⁴`、d1の `z²/2+y³+s1 x⁵+Σs_i⁶`。全偏微分の共通零は原点だけで、重み付きambientの非自由点も避ける。従って全n≥2で非空な滑らかな可換開集合を含む有限型族が得られる。

最高補助式を `z²/2+x⁴+s1 y³` または `z²/2+y³+s1 x⁵` に固定し、低い補助次数の係数を全て動かす。h≠0で中心は正確にC[s]。最高記号の曲面はFrac C[s]上幾何学的整で、Jacobian括弧のrankが2だからPoisson中心は基礎体だけ。量子中心の正の補助次数をこれで排除する。係数空間×Gmの各内部次数の交換子行列から既知の直和因子C[s]_mを除くと全閉点で単射となり、最大小行列式によって任意基底変更も成立する。全次数に共通の新たな分母は不要。

従ってn≥3ではVeronese持上げの二つ以上の中心一次変数・中心上平坦性・普遍中心の仮定を有限hで実現する。これは環同型についての結果であり、全O保存Abel同値の認識とは区別する。分離型では第12項により相対Serre・section飽和性が全hで成立し、反標準豊富性も滑らかな可換点の開近傍で成立する。そのsmooth proper開では第4項の反標準認識と降下の証明を適用できる。

分離型ambientではpotentialのHessian対角複体の随伴次数がKoszul複体となり、巡回自己双対性から相対3CYを得る。中央変数の左右差の正則列で絶対化すると `A^!_Λ=A(n+5)[−n−2]`（d1）、`A(n+3)[−n−2]`（d2）。任意有限h・任意係数変更で成立する。商のtailsのsmooth性には別の対角の議論が必要であり、第15項で滑らかな可換点の有限開近傍について証明する。

### 負の補助次数という方法の障害

d2でx⁴,y⁴,z²が全て現れると、D=max(4a,4b,2c)に対してa+b+c≤D。d1のx⁶,y³,z²でもD=max(6a,3b,2c)に対してa+b+c≤D。従って正の補助重みによる厳密な次数低下は不可能であり、この方法だけでは一般Poisson方向を被覆できない。

分離型を任意の低補助次数cyclic V(x,y)に替えても、三規則の唯一のoverlapは巡回恒等式 `[x,∂x V]+[y,∂y V]=0` で解消する。このPBW拡張はEG Corollary 7.4.1(ii)とも一致する。ただし明示した中心公式は分離型だけに適用する。混合potentialとグラフ量子化の同定・中心元の具体式は別の課題。

固定したhomogeneous CY topへの全lower potentialの普遍係数拡大には、基底がfiltration帰納法で張ることと、全複素特殊化で独立であること（EG Proposition 7.3.1(ii)）を使える。有限な多項式係数の関係は全複素点で消えるので恒等的に消える。varying elliptic topの有限開条件とは別の段階である。次数2では第13項の具体的AS正則領域を使い、この両段階を完成した。

EGのgenericはDefinition 3.4.3により可算個の閉集合の補集合。RainsのE7/E8中心元の原計算は [EG付属計算](https://math.mit.edu/~etingof/delpezzocenter) にMagma形式である。現在の定理はこの未検証の一般公式に依存しない。一般topを扱う際に、関係式の規約と分母・h=0での正規化を確認する。

## 12. 分離型有限族の相対tails

証明は原稿 `sec:finite-tails`。Λはnoetherianな可換C代数で、非正則・非被約でもよい。N=n+2、d=n+1、(l,D)=(n+3,4)または(n+5,6)、r=l−D=n−1とする。

ambientの相対CYから、Λ-perfectなA加群Mに対して `RHom_A(M,A)=D_ΛM(l)[−N]` を直接導く。中央正則元のchange of ringsはB加群について `RHom_B(M,B)=D_ΛM(r)[−d]` を与えるが、MがB-perfectであるとはいわない。切断加群B/B≥qに適用してcolimitを取ると `RΓ_B(B)=B^∨(r)[−d]`。

一般Mに対するsmashing表示は、ambientの切断加群がA-perfectであることと、A・Bのtorsion導来関手の比較から得る。後者のTor₁は内部次数q,…,q+D−1に支持され、q′≥q+Dからの遷移が零になる。これにより局所化を非有界導来圏でも扱え、全シフトのcompact性が従う。構造対象のRHomは

\[
R\operatorname{Hom}(O,O(t))=
\begin{cases}
B_t&t\ge0,\\
B_{-t-r}^{\vee}[-n]&t\le-r,\\
0&-r<t<0
\end{cases}
\]

となり、飽和性、有向ACM、proper性、任意の許される基底変更を得る。coherent加群の有限型自由解消とsmashing表示から相対Serre消滅・χを証明する。相対Serre公式はHom次元の比較だけではなく、局所化bimoduleLの双対 `D_ΛL≅L(−r)[n]` を構成して合成との両立を保証する。原稿 `thm:finite-tails-relative-serre`。

有限compact生成元は `E=⊕_{j=0}^{l−1}O(j)`。中央変数にも補助重み1を与え、活性重みをd2で(6,8,12)、d1で(12,20,30)にすると、ambient全体の随伴次数が可換多項式環となる。そのaugmentation Koszul分解をfilteredに持ち上げると、両端のshiftが0,lで中間は厳密にその間にある。BとのtensorのTorは二つともtorsionなので、tailsで有限な完全複体を得て、連続するl個のtwistから全twistが生成される。C=REnd(E)はΛ-perfectで基底変更に両立する。Cの対角のC^e-perfect性は、第15項の有限部分対角解消とHH¹消滅により、滑らかな可換点の有限開近傍で成立する。全有限パラメータでのsmooth性は主張しない。

正周期の生成を有限化する補題も得た。j=0,…,r−1に対してr倍twistの有限和からO(−j)への全射を可換点で選び、次数付き余核Q_jを作る。生成元の最大重みをwとすると、連続するw個の高次数部分が零になる有限開条件だけで、その先の全次数が零になる。j=0の全射を反復して添字を任意に大きくできる。全基底変更後のSerre消滅と合わせ、滑らかな可換点のZariski開近傍で反標準列が相対的に豊富となる。原稿 `prop:finite-periodic-generation`、`cor:finite-periodic-ampleness`。

## 13. 次数2の一般楕円型topの有限構成

証明は原稿 `sec:elliptic-degree-two-finite`。巡回potentialの最高項を

\[
U_4=\frac\alpha4(x^4+y^4)
+\beta\left(\frac23x^2y^2+\frac13xyxy\right)
\]

とし、全lower項Σc_ij Sym(x^iy^j)、i+j≤3、を自由に加える。h≠0でzを消去すると三次type-A代数となり、a=1+2βh²/3、b=−2+2βh²/3、c=αh²。具体的な十分正則条件は `Δ_AS=a(a²−b²)≠0` で、h=0の全点を含む。h=0でzを消去することはなく、三変数多項式環を使う。

EGの固定CY topへのPBW定理を、被約な普遍係数環での生成・全閉点での独立性によって拡張する。各有限filtration段階は局所自由となり、その分裂により任意の非被約基底変更も扱える。相対ambient CYはpotential対角複体の全ファイバーでの完全性と次数ごとの局所分裂で証明する。

中心元の有限構成には活性次数6以下だけを使う。`F_4A` の階数は22で、交換子をhで割った写像Dのh=0での核はC⊕CF。20本の独立な中心方程式と、定数項c00・整列基底のz²係数1/2の規格化を合わせて22次の正則行列を選ぶ。低次係数を戻しても重みによる三角性から行列式はtop係数α,β,hだけに依存する。EG Theorem 3.3.2(ii)は全CY top・全lower項について次数4以下の非定数中心元の存在を保証するため、選んだ解は残りの全中心方程式も満たす。これは可算generic条件を有限開条件に読み替える議論ではない。

中心元Ωの最高項は全閉点で非零で、AS整域性から普遍的に正則となる。商は普遍的に次数別平坦。分母がtop係数だけに依存するため、c_ijを中心一次変数s_1,…,s_(n−1)の次数4−i−jの任意斉次多項式で置き換えられる。これが全nへの展開を可能にする。異なる四根を持つ二変数四次式はGL₂変換で上の形となるので、稠密開の古典Poisson対をh=0と第一交換子で実現できる。

De Laetの最高次中心元Cについて、自由代数の九項恒等式で[C,x]と[C,y]が関係イデアルに属することを `verify_cubic_top.py` で厳密検証する。`(C−C0)/h²` は係数の多項式除算であってhの可逆化ではない。正規化した中心元のh=0極限はz²/2+u4。自由語でz²係数1/2と見えても、x,y語の整列でz²項が増えるため、有限行列による規格化との比較は**整列基底での係数**を用いる。

全複素ファイバーのNoether性と普遍係数族の強Noether性は異なる。後者は次項の相対曲線表示で別に証明する。高次の中心も有限位数の楕円パラメータで増え得る。従って分離型の普遍中心定理を一般楕円型へ転用しない。半古典方向の稠密被覆は、全ncモジュライのatlasや全O保存同値の認識を意味しない。

## 14. 一般楕円型族の相対曲線表示と強Noether性

完全な証明は主原稿 `sec:elliptic-relative`。適用範囲は各古典楕円型top `α(4β²−α²)≠0, h=0` の有限開近傍であり、AS正則領域全体への主張ではない。縮小の条件はtop係数だけに依存するので、lower係数には任意の中央斉次多項式を代入できる。

三次関係式のpoint curveはP¹×P¹上の(2,2)式H=0である。h=0でH=2δ²、δ=uV−vUとなり、単にその特殊ファイバーを取ると楕円曲線が失われる。理想(h,δ)で周囲をblow upし、strict transformを取る。h-chartのw=δ/hにより、特殊ファイバーは正しい重み付き楕円曲線 `z²/2+α(x⁴+y⁴)/4+βx²y²=0` となる。point shiftも正則な自己同型σに延長され、σ₀=id。重み2の生成元は大域切断z=δ/hとして回復する。

L=p₁*O(1)、L_m=L⊗σ*L⊗…⊗(σ^(m−1))*Lとすると、最高次中心商は `D=⊕H⁰(E,L_m)` に同型であり、任意基底変更に両立する。証明順序は、ambientからDへの写像、次数1・2の有限開での全射、正次数線束のH¹消滅による全次数の全射、Ωの零像、Hilbert階数比較である。Ωの像は全射性を示してからDの中心元として扱う。一般点でσ⁴≠idは `t∘σ⁴=t+4hw mod h²` で分かり、非零の次数4中心切断を排除する。これは有限位数の特殊点を全て除く主張ではない。

任意noetherian基底上でLは相対的に豊富、σは相対数値同値類に恒等に作用する。訂正を含むKeelerのTheorems 7.13–7.14からDは左右Noetherとなる。正の次数の中心正則元による拡大とfiltered PBW持上げにより、全lower係数・全nのambientと中心商が強Noetherとなる。

### 積代数のNoether性

可換係数に関する強Noether性だけでは `B^op⊗_ΛB` のNoether性は出ない。本件では、二つの相対THCRの積を楕円曲線の積上の二重次数付き切断環として扱い、別に証明した（`lem:elliptic-bisection-noetherian`、`cor:elliptic-product-noetherian`）。二重斉次右イデアルの評価像J_mnは、右側の線束の大域生成によって増加する。noetherianな積曲面上でこの有向和は有限段階に安定する。Keelerの相対Fujita消滅（Theorem 1.5と訂正E2.5）から、高象限では一つの有限成分の積が安定したイデアル層の全切断を生成する。残る有限幅の行・列は、それぞれ一方のTHCR上のNoether加群となる。

評価に用いるイデアル成分は基底上flatとは限らない。この点は、曲線の積の基底上flat性と、正次数の外積線束の導来大域切断が有限射影で次数0に集中することにより、projection formulaで処理する。中央正則元を二度持ち上げ、さらにfiltered PBWを用いることで、全lower項・全nについて `A^op⊗_ΛA` と `B^op⊗_ΛB` は任意noetherian基底変更後も左右Noetherとなる。この積の性質が第15項の対角構成を支える。

### 相対tails

相対CY、中心元の普遍正則性、有限射影な次数部分を用い、第12項の局所双対・smashing・Serreの議論を適用する。有限生成元は `⊕_{j=0}^{n+2}O(j)`。中央変数に補助重み1、活性変数に(M,M,2M), M>1を与えると、随伴次数は中央多項式環と最高次代数のtensor積である。最高次potentialのaugmentation分解と中央Koszul分解をfilteredに持ち上げ、長さn+3の窓を得る。滑らかな可換点の有限開近傍で反標準周期も豊富になる。

`verify_elliptic_curve.py` はHの行列式、blowup式、正則shift、分母を払った曲線保存を全係数の多項式として確認する。σ⁴の部分のみmod h²の計算であり、全次数の恒等式と区別する。THCR同定・強Noether性・tailsは本文の証明であり、この計算だけから結論しない。

## 15. 有限型の分離型・楕円型族のsmoothな開近傍

証明は主原稿 `sec:finite-smoothness`。対象は次数1・2の分離型族と一般楕円型族である。全斉次式が滑らかな可換del Pezzo多様体Xを与える係数点のまわりで、対角がperfectとなる有限型Zariski開近傍を得た（`thm:finite-family-smooth-open`）。反標準周期の豊富性の開集合と交わらせると、定義した重み付き超曲面部分問題の族となる（`cor:finite-family-ncdp-open`）。各幾何学的ファイバーでは `D^b(coh)=Perf`、coherent圏のホモロジー次元はちょうどnである。非正則基底上の全 `D^b(coh)` を相対perfect圏と同一視する主張ではない。

証明の有限性は次の三点にある。

- **coherentな対角。** 二重次数付き環 `B^op⊗_S B` のNoether性を、分離型では可換随伴次数環、楕円型では第14項の積THCRから得る。第一象限の対角加群 `Δ_{a,b}=B_{a+b}` は有限生成かつS-flatである。各方向のtorsionを順に割ると、有限外積twistのMorita模型は `D=C^op⊗^L_SC`、対角の像Mは標準のC-bimoduleになる。証明は `lem:finite-family-product-diagonal`。
- **射の持上げを有限複体へ帰着。** Δの自由解消を長さq>2nで切ったcompact複体P_qを取る。特殊ファイバーX×Xの有限ホモロジー次元とHH¹(X)=0により、写像P_q→対角の右逆が存在し、そのExt¹障害は零になる。既存の相対Serre bimoduleとcoinductionの随伴により `RHom_D(M,P_q)` はS-perfectで、基底変更にも両立する。MのD-perfect性を先に仮定する循環はない（`lem:serre-pseudoperfect-to-perfect`）。
- **有限開集合でのretraction。** 上のHom複体の有限自由模型から単元微分を消去すると、特殊点の近傍で次数1の項が消え、射を実際に持ち上げられる。対角上の合成のconeもS-perfectなので、その支持を除く有限開条件で合成が同型になる。従ってMはP_qの直和因子であり、smooth性が従う。

この証明は、proper性・Serre公式・全Artin近傍のsmooth性だけから一般的な開性を推論していない。対角の有限部分解消と、射の持上げ・coneの消滅を支える有限複体を用いる。得られる開集合は存在を証明したもので、実際の生成行列や判別式の明示公式は未計算である。元の係数空間の全点や全有限hでsmooth性が成り立つとはいわない。原稿の論理点検と、楕円曲線・shiftの補助恒等式の厳密計算は実施したが、smoothness自体の形式証明器による検証ではない。

### 一つのhによるatlasの障害

上で構成した一方向の中心商族は、全交換子が共通の因子hを持つ。可換点で `h=εa`、他の係数を `λ=λ₀+εv` と動かしても、一次交換子は `εa J(λ₀)` だけであり、vの変化は一次Poisson成分へ寄与しない。従ってKodaira–Spencer像を通常の可換変形で割ると、像は高々1次元の `Cπ₀` に含まれる。

一方、全Abel変形のPoisson接空間の次元は次数1でn、次数2で `binom(n+1,2)` で、n≥2ではいずれも1より大きい。HH¹(X)=0のため、この不足を微小自己同値で吸収することもできない。従って現在の共通h表示族から全O-markedモジュライへの射は、固定した可換原像で形式的にsmoothではない（`prop:one-parameter-atlas-obstruction`）。係数・座標枠を動かした同種の族を並べるだけでは、可換点を含むsmooth atlasにならない。

これは、個々の有限族が非可換del Pezzo条件を満たすこと、異なるπ₀を選んで半古典方向を稠密に被覆できることと両立する。第17項の独立Poisson座標による有限型中心商族はこの一次方向の不足を解消し、全framed Artin変形まで実現する。さらに第18項では同じ族の強・積Noether性、相対tailsと、滑らかな全可換零切断を含むsmooth properな有限開近傍を得る。第4・5項でこの有限族の全O同値を認識したが、全モジュライの被覆と有限型atlasの結論はなお得ていない。次数2の基底にはPlücker二次関係があり、全接方向が自由に二次へ延長されるとは限らない。

## 16. 次数1の一般楕円型topの有限構成

証明は主原稿 `sec:elliptic-degree-one-finite`。最高次式を `F6=z²/2+y³/3+αx⁴y+βx⁶` とし、`Δ=4α³+9β²` を反転する。階数6の有限忠実平坦被覆 `k²=−α, ρ³=6β−4k³` 上でρは可逆であり、`y=ρY+kx²` によりh≠0の二生成元表示をStephensonの `S(a,b,c)` へ移す。`a=1+kh², b=ρh², c=−2` に対し11例外点を避ける十分条件は `(1+αh⁴)(5+αh⁴)≠0` となる。kを反転しないためα=0も含む。h=0ではzを消さず、三生成元表示で通常の多項式環に戻る。

potential解消から相対3-CY、Etingof–Ginzburgの固定CY topに対する定理から全12 lower係数のPBW性を得た。普遍係数環の被約性と次数別の有限行列を使い、任意の非被約基底変更まで移す。中心構成には `F6A` の23未知数と出力次数7,8,9の行列だけを用いる。古典核は `C·1⊕C·F`、次数1,…,6の核を除いた階数は1,2,3,4,5,6。定数項とz²係数を規格化した行列の行列式は、lower項を戻しても三角性によってtopだけに依存する。

従って全n≥2で中央一次変数n−1個の斉次係数を自由に代入でき、普遍的に平坦で正則な中心超曲面族を得る。ambientの明示的AS開と、中心構成の追加の有限行列の開条件は異なる。全次数の一様な整列基底、有限開全体での中心の生成、全O同値のatlasは結論していない。相対曲線・強Noether性・積Noether性は次の別の構成から得る。

### 次数1の線束と相対tails

`thm:degree-one-relative-thcr` は、上の階数6被覆でStephenson曲線の二重対角線を `(h,δ)` のblowupによって解消する。有限chart `q=t+hw` の特殊曲線は `3w²+6kt²+2ρt³+ρ=0` であり、`y=ρt+k, z=ρw` によってWeierstrass曲線と同定される。無限遠の切断PとQはσQ=Pを満たし、`L=O(P)` は次数1、`L⊗σ*L=p₁*O(1)` は次数2となる。PとQの合流をCartier因子として扱い、全特殊ファイバーのchartとshiftの正則性を確認した。

THCRにはx,y,zを重み1,2,3で写す。zは普遍基底で先に `[x,y]/h` として正則に定義し、その後に基底変更する。次数1〜4の有限な生成条件と `D_mD₂=D_(m+2)`（m≥3）を使う。degree4を初期条件に入れることは必要であり、可換ファイバーで `D₂D₂→D₄` は全射ではない。全射を得た後、一般点でσ⁶≠idであることから最高次中心元の像を零とし、Hilbert階数比較で同型を得る。

曲線のbad locusの固有像を取り、さらに有限被覆の像を除いて基底を縮める。元の基底の全逆像で構成するため、有限忠実平坦性が保たれる。強Noether性はKeelerの定理から、積のNoether性は次数2の偶数Veroneseと既存の二重切断環の補題から得て、忠実平坦に降下する。全lower・全nへの移行は普遍PBW filtrationを使う。相対CYのshiftはn+5、中心元は次数6、Serreは `(-(n−1))[n]`、compact窓は `⊕_{j=0}^{n+4}O(j)`。これで第15項の有限対角分裂を次数1の一般楕円型にも適用できる。

## 17. 独立Poisson方向の同時中心商と全Artin普遍性

主原稿 `sec:simultaneous-poisson` は、両次数で全方向を有限関係式へ直接入れる。次数1はn個のD_i、次数2はPlücker錐のp_ijを係数とし、可換係数の零切断全体を含む明示的な有限主開でambientの次数別有限局所自由性を証明した。`sec:relative-center-lift`、`sec:simultaneous-degree-one-center`、`sec:simultaneous-degree-two-center` は同じambient内に中心元を構成し、追加の有限主開上で普遍的に正則かつ次数別平坦な中心商を与える。任意の非被約基底変更を許す。両次数ともn≥2全体を扱う。

### 全係数を含む明示的なambient開集合

次数1の明示的開条件は `(1+A₄(D))(5+A₄(D))≠0`。その根拠となるWeierstrass topのAS正則性には楕円判別式Δ≠0は不要である。αβ≠(0,0)では平方根kの一方でρ≠0を選んでStephensonへ移せ、αβ=(0,0)は `C[y,z][x;δ]`、δ(y)=hz, δ(z)=−hy²という分離型Ore拡大となる。第16項の滑らかな相対曲線にはΔ≠0が必要だが、第18項の整なGorenstein種数1曲線は節点・尖点も扱い、強・積Noether性のための判別式条件を除く。

次数2の開条件も明示的に与えられる。`Ũ(ξ,ξ,ξ,ξ)=U(ξ)` と規格化した四重線型化と `P♭(a)=P(a,−)` を用い、`T_(U,P)(ab)=Ũ(P♭a,P♭b,−,−)` により `Sym²E` の線型作用素を定める。十分条件は `g₂(U,P)=det(1+4T_(U,P))≠0` であり、P=0ではg₂=1となる。非零Pの核Kに対してTはK·Eを殺すので、全空間の行列式は活性商 `Sym²(E/K)` 上の3×3行列式に一致する。

証明は `lem:simultaneous-explicit-as-determinant`。Mori–Ueyama Theorem 3.4の行列Mについて、4Mの非対角成分の差は `3(u₁v₂−v₁u₂)` なので、共通零点は対角上に限られる。そこで `p=(r,s), a=su−rv` と置けば `P♭a=hp` かつ `4M(p,p)=(1+4T)(a²)` となり、g₂≠0が共通零点を排除する。端点微分が従属なら巡回tensorは基底変換後に純四乗となるが、commutator-squareの非対称成分がこれを妨げる。四次式の重根の有無を問わず適用できる。全複素ファイバーの一定Hilbert関数と被約普遍基底から、任意基底変更の平坦性を得る。

活性binary quarticを `f=a u⁴+4b u³v+6c u²v²+4d uv³+e v⁴` と書くと、`I=ae−4bd+3c²`、`J=ace+2bcd−ad²−b²e−c³` に対し `g₂=1−16Ih⁴+128Jh⁶` である。偶四次式 `f=α(u⁴+v⁴)/4+βu²v²` では `(1−4βh²/3)((1+2βh²/3)²−α²h⁴)` となる。`computations/verify_cubic_top.py` は一般3×3行列式とこの特殊化の恒等式を有理数係数多項式環で検算し、既存の中心元証明書とともに実行済みである。g₂の非零性はAS正則性の十分条件であり、必要条件ではない。

両次数とも零切断の一次厚化では、古典方程式の完全対称化が中心元であり、monic二次項から普遍正則性と商の次数別局所自由性を得る（`prop:simultaneous-first-order-center`）。以下の有限中心元はこの一次中心商と一致する。次数1では四次までの中心jetを保持し、次数2では反対代数と方向の符号反転の対称性を使って一致を保証する。

### 同じambient内の相対形式中心と有限局所化

証明は `lem:relative-formal-center-lift` と `prop:relative-finite-center-lift`。内部次数0の係数環を `R₀=C[c,ρ(c)⁻¹]`、正次数の中央変数をs、活性三変数をx,y,zとする。仮定は同じpotential表示のh進完備化がh-flatで、還元が `R₀[s,x,y,z]`、相対potential対角がperfectかつ無捩れ3-CYであることである。既存の同時ambientの次数別平坦性を先に使い、potential複体をh=0のKoszul複体から持ち上げる。最高次式の楕円判別式や可換超曲面の滑らかさは仮定しない。

完全対称化で同じambientの乗法を移し、活性三変数だけを微分する相対Kontsevich写像により形式Poisson構造π_hと元の代数への同型を取る。全Hochschild cochainの内部次数0部分への制限には、次数を保つbar–Koszul比較とホモトピーを使う。従って単に別の星積の中心を作る議論にはならない。

絶対包絡代数から中央係数に相対的な包絡代数への商は、左右のc,sの差による中央正則列である。そのKoszul分解と相対CY同型から、複素数上の絶対CY同型を得る。π_hにはc,s方向のベクトル成分がないので、全変数のKontsevichグラフは相対グラフと一致する。この同じ絶対量子化へDolgushevのTheorem 3を適用し、`L_(π_h)(fω)=0` を満たす可逆な形式密度fを得る。fの内部次数0成分 `f₀(c,h)` は中央単元であり、体積形式の重みの成分を取ると `f₀ L_(π_h)ω=0`。従って標準の相対体積形式に関しても発散が零となる。

相対多項式Poincaréホモトピーで活性三変数のCasimirを積分し、twistしたformalityのH⁰と上の同型で同じambientの形式中心へ戻す。積分の分母は正整数だけであり、sを有理関数へ拡大しない。全内部次数は4または6に保たれる。z²係数はR₀[[h]]の元なので、その中央単元で割って1/2に規格化できる。

有限局所化は `Ω=Sym(F)+hη` の中心性・規格化を、内部次数dとd+w_x,d+w_y,d+w_zの有限線型方程式にする。右辺の余核類はh進形式解によって消える。各素イデアルp⊃(h)で局所環のh進完備化が忠実平坦なので、余核類の消滅イデアルは(h)と和を取ると全環になる。従って一つの `f≡1 mod h` を反転すれば、同じ有限表示代数の中で厳密な中心元が得られる。係数空間全体の完備化を無条件に忠実平坦と見なしていない。これは形式級数へh=1を代入する手順でもない。

この証明は [Etingof–Ginzburg, Proposition 8.1.1(i), §§8.1–8.2](https://ems.press/content/serial-article-files/31746) の中心持上げと [Dolgushev, Theorem 3・Proposition 1](https://arxiv.org/abs/math/0612288) の絶対unimodularityを用いる。中央係数の多項式性、内部次数、同じambientへの同定を本稿で追跡した。原稿の論理と一次資料の適用範囲は点検したが、形式証明器による検証ではない。

### 次数2：全四次係数の中心層とPlücker錐への降下

主定理は `thm:simultaneous-degree-two-central-family`。滑らかな四次式だけでなく、全係数空間 `𝔉=Sym⁴E` と全Plücker錐の積上で、零切断全体を含むGL(E)不変な有限主開を取れる。その上の同じambientに内部次数4の中心Ωがあり、完全対称化によるz²係数は1/2、零切断ではFに等しい。方向を反転した反対代数との平均により `Ω≡z²/2+Sym(U) mod J²` とできる。追加の主開の存在は証明したが、その最小多項式や全中心元の閉公式は未計算である。

方向空間は `G=Gr(2,E*)`、標準完全列は `0→K→E⊗O_G→Q→0`、`L=det(Q*)=O_G(−1)` である。`q:Y=𝔉×Tot(L)→𝔉×C(Gr)` は閉incidence部分の射影なのでproperで、頂点の外では同型になる。局所的にP=hP₀とする。

古典側の内部次数4の核は、普遍係数の層として `Sym⁴K⊕O F` である。中心候補を `w=f₄+zf₂+cz²` とし、u,vとの括弧のz係数を比較すると `f₂U_u=f₂U_v=0`、`∂_u f₄=2cU_u`、`∂_v f₄=2cU_v` を得る。普遍係数とGrassmann chartの環は整域であり、U_uは零多項式ではないため、普遍環上ではf₂=0となる。滑らかな四次式の各方向でも同じ計算が成立する。一方、特殊化したUが活性u,vを全く含まなければ、ファイバーには `z Sym²K` も中心として現れる。普遍核の計算と特殊ファイバーの核の計算は異なる。

有限な完全対称化座標を取り、z²係数をλとする。hで除した交換子は、フレーム変換を含めると `D:A₄→(E*⊗A₅⊕A₆)⊗L*` であり、標的のL*を落としてはならない。`C₄=A₄/Sym⁴K` 上の `j=(D̄,λ̄)` は、滑らかな一つの零方向点でファイバー上単射である。Yが整でC₄が局所自由なので、jは普遍係数上の層として単射となる。この段階で全ファイバー上の単射性やjの分裂は要求しない。

相対有限持上げによって、Yの全零切断の近傍に規格化中心がある。coker(j)の(0,1/2)の類が生成する巡回部分層の支持を除けば、その類は茎で零になる。ファイバーだけで零になる条件ではない。そこでj(e)=(0,1/2)を満たす商束の切断eが一意に存在し、λ̄(e)=1/2からOeは直和因子となる。中心層Z₄はOeの逆像であり、`0→Sym⁴K→Z₄→O→0` は局所分裂し、Z₄自体もA₄の部分束になる。この列は任意基底変更後も完全だが、基底変更後の中心全体との一致は一般には主張しない。滑らかな係数の零切断近傍では、jの最大階数条件からDの像も部分束となり、除した交換子のkernelは基底変更と可換する。

Borel–Weil–Bottによる `Sym⁴K⊗O_G(m)` の重みは `(m,m,4,0,…,0)`。m=0,1は長さ2の置換、m=2,3は重複、m≥4は優越重みなので、全m≥0でH¹=0、m=0でH⁰=0となる。n=2ではG=P²、K=O(−1)を直接使う。Y→Gのaffine性と `p_*O_Y=⊕_(m≥0)O_G(m)` によりY上でもH¹が消え、affine係数との積と錐側の主開への局所化でも保たれる。この消滅が中心torsorを自明化し、H⁰消滅が零切断でΩ=Fを与える。

良い開集合の閉補集合のproper像を除けば、錐側に全零切断を含む開集合ができる。その補集合のイデアルとJの和は全環なので、`g≡1 mod J` の主開を選べる。Reynolds作用素でgと中心切断を不変に取れる。座標環と同変準連接層の大域切断はrationalかつ局所有限な表現であり、形式完成全体を無条件に平均していない。Plücker錐の正規性とqのproper birational性から `q_*O_Y=O_X`、有限局所自由なA₄とのprojection formulaで中心が錐へ降下する。

BWBの規約は [Guo–Lu–Sharpe, Theorem 2.3](https://arxiv.org/pdf/1605.01410)、proper降下は [Stacks Project, Tag 0AY8](https://stacks.math.columbia.edu/tag/0AY8)、活性最高次代数の整域性は [Mori–Ueyama, Corollary 3.8](https://arxiv.org/pdf/1606.00183) で確認した。Bottの原論文や未提示の一般中心公式に依存するという意味ではない。

**形式jetによる別の証明法。** 普遍係数上の古典核を使えば、局所形式中心との差の最低h係数を中央なSym⁴Kから引く操作により、規格化中心jetの持上げの差は `Sym⁴K(r)` となる。H¹は全r≥0で消えるため、F mod hから全高次のjetを貼り合わせられる。Plücker埋込みのprojective normalityにより `H⁰(G,O(m))=C[C(Gr)]_m`、従って `Γ(O_Y/I^r)=O_X/J^r` であり、完全対称化を使って同じambientのJ進完成へ降下できる。有限中心方程式の余核は局所完備化の忠実平坦性、またはArtin–Reesと行列式の議論で消せる。主原稿はより短い有限torsor法を採用するが、この形式法は局所入力が形式段階に限られる場合にも使える。

### 次数1：明示中心jetと高次障害の消滅

主定理は `thm:simultaneous-degree-one-central-family`。全四次・六次係数と全方向Dに対し、ambient開集合の中の一つのGL(E)不変主開 `g≡1 mod J` 上で、内部次数6の規格化中心Ωを得る。古典超曲面の滑らかさもWeierstrass判別式の非零性も、中心の存在には不要である。

方向空間G=P(E*)では `Sym⁶K` のH¹は低次数で非零になり得る。n=2ではK=O_(P¹)(−1)なので、H¹(O(−6))≠0である。一方、`H¹(G,Sym⁶K(m))=0` は全n≥2、m≥5で成立する。証明は商が線束である完全列 `0→Sym⁶K(m)→Sym⁶E⊗O(m)→Sym⁵E⊗O(m+1)→0` と、二組の変数の作用素δ=Σt_i∂_(u_i)、ε=Σu_i∂_(t_i)による明示的な右逆である。重みw=m−4≥1が必要な分母を正にする。

低次数を越えるため、`eq:degree-one-fourth-center-jet` のGL(E)自然なΩ_≤4を使う。A=A₄、B=A₆、A^(j)=D^jA、B^(j)=D^jBとし、二次補正は `−Sym(A^(2)y²+B^(2)y)/6+(A^(1))²/12`、四次補正は同式の有限な導分式である。全係数の厳密計算証明書 `computations/verify_degree_one_center_jet.py` は `[Ω_≤4,a]∈J⁶A₁` を全生成元について検証する。方向をD=h∂uとしたときのh次数0から5の恒等式であり、Ω_≤4自身が全次数で中心であるという意味ではない。

このjetはhで除した交換子についてI⁵まで解く。相対形式中心との差の古典核は `Sym⁶K⊕O F` で、`(y²+A₄)g₁=0` のmonic性から全係数環で計算できる。中央なSym⁶Kを引く帰納により、次のjetへの局所持上げは常に可能で、その差はSym⁶K(r)となる。r≥5のH¹消滅で全高次を貼り合わせる。方向のblowup上の `Γ(O_Y/I^r)=C[E*]/J^r` と完全対称化により、同じambientの完成へ降下する。

有限方程式の未知数を `J⁵ker λ⊂(A₁)₆` に取ると、中心性の標的は次数7,8,9の有限加群である。形式解が余核のJ進交叉に入ることから、Artin–Reesと行列式の議論で `1−a, a∈J` を消滅元に取れる。Reynoldsで不変な分母と解を選び、`Ω−Ω_≤4∈J⁵(A₁)₆` を保つ厳密な有限中心へ移す。全係数環のJ進完備化の忠実平坦性を仮定しない。

### 両次数の普遍正則性と商の平坦性

各複素ファイバーで、零方向のambientは多項式環、非零方向では中央多項式環と活性AS整域のfiltered PBW代数である。完全対称化座標でz²係数が1/2なので、Ωは全ファイバーで非零となる。従って各内部次数の乗法 `A_(m−d)→A_m`（中心次数d=4または6）は全閉点で単射であり、有限局所自由加群の最大階数判定により局所分裂する。その余核も有限局所自由である。

この議論は既に選んだ同じ基底上で各次数について成立するため、無限個の開集合の共通部分を取らない。任意の非平坦・非被約基底変更後もΩは左右正則で、B=A/(Ω)は次数別平坦である。各ファイバーのNoether性だけから強Noether性・積Noether性は推論せず、第18項で別に証明する。追加の有限開条件は存在を示したもので、ambientの明示的g₁,g₂だけで全中心構成が完成したという主張ではない。

### 同じ有限中心商の全framed Artin普遍性

証明は `thm:simultaneous-central-all-artin`。滑らかな可換点Xを固定し、通常の係数空間で座標軌道に横断するaffine slice Tを選ぶ。全方向中心商をTと方向錐の積へ引き戻した有限型族B_Vについて、可換零方向点の完成は次数1でC[[t,D]]、次数2でC[[t,p]]/(Plücker)となる。追加の中心構成の分母は零方向で単元なので、この完成を変えない。

任意のArtin点aに対し、`b_ij=(B_a)_(j−i)` は可換section Z-代数の平坦線型変形である。DDL Proposition 4.4から `Qmod(b)=QGr(B_a)` は平坦Abel変形となり、Proposition 4.6からNoether性も持ち上がる。πB_aは次数別平坦なB_aに完全な商関手を適用した対象なので平坦である。ここには有限型基底全体での強Noether性やsmooth tailsを入力しない。

一次交換子は全Poisson方向を与え、零方向ではΩ=Fなので、接写像は `0→H¹(T_X)→T Def^O_X→H⁰(∧²T_X)→0` の核と商の双方で同型となる。一次Ore局所化によってこの交換子がtailsの初括弧に等しいことを確認する。既知の全形式環R_Xと同じ表示の完備環の間の自然変換を自己準同型に直し、`lem:formal-endomorphism-inverse` を適用すれば、全Artin環上の全単射を得る。HH¹剛性により自然同型類を射とする全framed群oidにも強化できる。

従って、一つの固定した有限表示中心商族のArtin基底変更が、Xの全framed Abel変形を実現する。グラフ量子化Qと全高次の座標が文字通り一致する必要はなく、中心元とsliceの選択は形式パラメータの自己同型を変え得る。次数2では全Plücker環を比較しているため、二次障害を接空間だけの計算で消していない。有限型基底上のtailsとsmooth proper性は次項で別に証明する。追加の開条件は零切断で単元なので、同じ族のArtin完成とこの普遍性を変えない。

## 18. 全方向族のNoether性と有限基底上の相対幾何

`thm:simultaneous-strong-product-noether` と `thm:simultaneous-smooth-ncdp-open` により、両次数・全n≥2の同じ有限中心商族は、滑らかな全可換模型の零切断を含む有限型開近傍で実際の非可換del Pezzo族となる。全可換係数を含む段階で強・積Noether性、無捩れな相対CY、相対tails・Serreと有限生成窓を得て、smooth proper性と反標準周期の豊富性は滑らかな可換零切断の近傍へさらに制限して得る。方向を一つに固定したり、楕円判別式を可逆化したりする必要はない。

### 特異な活性最高次式への曲線表示

**次数1。** `sec:degree-one-integral-curve` は階数2の被覆 `k²=−α` のみを使い、`γ=6β−4k³` の三次根を取らない。尺度変更を除いたpoint曲線を二重対角線でblow upすると、特殊方程式は `−3w²−6kt²−2t³−γ=0` である。無限遠のu微分は常に−2なので、`α=β=0` の尖点でも切断P,Qは相対smooth locusに残る。曲線を幾何学的被約に保ち、次数1の `L=O(P)` の相対豊富性を保つと、各成分の正整数次数の和が1であることから全ファイバーは整となる。従ってsmoothnessを仮定しないGorenstein種数1曲線で十分である。

`L⊗σ*L=p₁*O(1)` は大域生成される。正次数線束のH¹消滅、次数1〜4の有限な生成検査、`D_mD₂=D_(m+2)`（m≥3）により同じ最高次中心商をTHCRと同定する（`thm:degree-one-all-top-thcr`）。偶数Veroneseの二重切断環、正次数の中央拡大、PBW filtration、有限忠実平坦降下から、全top・全lower・全nでstrong／product Noether性を得る（`thm:degree-one-all-top-noether`）。`verify_degree_one_integral_curve.py` は全係数の行列式・blowup・shift・因子分解を厳密検証し、σ⁶の非自明性だけをmod h²で検証する。

**次数2。** `sec:degree-two-gorenstein-curve` は全binary quartic fを扱う。解消point曲線の第一射影を有限平坦な二重被覆として保ち、そのtrace分裂を `p₁*O_E=O_(P¹)⊕N⁻¹`、`deg N=2` と書く。ファイバーには節点・尖点・可約曲線に加え、f=0の非被約な二重P¹も入る。後者のnilradicalはO_(P¹)(−2)である。双対化層は全ファイバーで自明で、Lの成分ごとの正次数とnilradicalの完全列から正次数線束のH¹消滅を得る。非被約ファイバーで被約曲線の次数だけを見て消滅を推論していない。

次数1・2の生成検査と高次数の評価列により、同じ最高次中心商を相対THCRに同定する（`thm:degree-two-all-top-thcr`）。二重切断環の評価イデアルの安定と相対Fujita消滅はこのGorenstein族にも適用でき、全lower項・全nのstrong／product Noether性へ移る（`cor:degree-two-all-top-strong-product`）。`verify_degree_two_gorenstein_curve.py` は普遍係数上の補助恒等式を検証する。曲線表示やNoether性そのものは本文の幾何学的証明による。

### properな方向解消だけでは降下できない理由

方向解消 `q:Y→X` はproperで頂点外では同型だが、頂点上で平坦ではない。これはNoether性の忠実平坦降下にそのまま使えない。具体的に `R=C[x,y]`、`q=Bl₀ A²→A²`、`M=R/(x²,y²)` とする。Mの非零元xyは、x-chart `y=xt` では `x²t=0`、y-chart `x=sy` では `sy²=0` となり、qへの引戻しで零になる。従って `q_*O_Y=O_X` でも、一般の有限加群やその間の写像を忠実に検出できるとは限らない。この例は中心切断のprojection formulaによる降下と、イデアル上昇列の降下を混同しないために保持する。

代わりに `lem:graded-jacobson-noether` を使う。RがNoether、`J⊂Jac(R)`、非負次数付き中央R代数Cの各C_dがR有限で、C/JCがNoetherならCもNoetherである。核心は、gr_J CがC/JC上の有限変数中央多項式環の商であることと、斉次イデアルの初項を有限個持ち上げたHに対して有限R加群C_d/H_dへKrull交叉を適用できることである。Rの完備性もC_dの平坦性も不要であり、無限級数をCの元として扱わない。

一般の `J=(a₁,…,a_s)` には `R→R̂_J×∏R[a_i⁻¹]` という忠実平坦被覆を使う（`lem:completion-punctured-flat-cover`）。完成側ではJがJacobson根基に入り、零方向商は有限型可換環なので上の補題が使える。頂点外では方向解消が同型であり、全topの曲線表示を任意Noether基底へ変更できる。方向空間上の悪い集合のproper像を除き、`g≡1 mod J` の不変主開を選んだ後、この二つを貼り合わせる。積代数にも総内部次数を使って同じ議論が適用される。これが `thm:simultaneous-strong-product-noether` の入力と降下の役割分担である。

### 相対projective解消と無捩れCY

`lem:graded-fiberwise-projective` は、次数別有限射影なNoether次数付き代数T上の有限生成・係数平坦な加群Mに対し、全幾何ファイバーのprojective dimensionが一様にa以下なら、相対的な有限projective解消を構成する。有限自由部分解消のsyzygyは係数平坦であり、次数零のHomの有限三項複体を単元小行列式で消去することで、ファイバー上の分裂を実際の分裂へ持ち上げる。この局所有限性を確認せず、ファイバーのExt消滅だけからHomの基底変更を推論しない。

これをNoetherな `A^e_S` 上の対角へ適用する。全ファイバーではpotentialの相対3-CYと中央差のKoszul解消により、長さN=n+2、内部shift l=n+5（d1）またはn+3（d2）の無捩れCY同型がある。相対双対の唯一のコホモロジーHの最低内部次数部分Lを線束として取り出し、`H≅A(l)⊗_S L` とする。左右の作用の差は全複素ファイバーで零であり、普遍係数環の被約性と各次数の射影性から恒等的に零となる。零切断の体積形式を持ち上げてLを有限開で自明化すると、`A^!_S≅A(l)[−n−2]` を得る（`thm:simultaneous-relative-cy`）。確認後の同型は非被約基底にも変更できる。

### 有限生成窓とsmooth properな開近傍

augmentationの有限projective解消を係数基底で自由化し、零方向点での非零scalar成分を有限回消去する。その成分は同じ内部shift間の係数環の元なので、有限個の単元小行列式を反転して同じ消去を有限開近傍で実行できる。残るshiftは可換weighted Koszul解消と一致し、両端はAとA(−l)、他は1,…,l−1である。中心商とtensorしたTorは係数環とその中心次数分のshiftだけで、tailsでは消える。従って `⊕_(j=0)^(l−1) O(j)` がcompact生成窓になる（`lem:simultaneous-finite-window`）。

強Noether性、次数別有限射影性、普遍正則な中心、上のCY同型により、既存の相対局所双対とtorsion比較を同じ全方向族に適用できる。相対tailsは平坦Abel族であり、飽和性、有向ACM、χ、全シフト豊富性、proper性、Serre公式 `S_R≅(−(n−1))[n]` を持つ（`thm:simultaneous-relative-tails`）。相対の対象はcompact圏であり、非正則基底上の全Db(coh)ではない。

積Noether性により二重次数付き対角は有限部分解消を持つ。滑らかな可換点Xで長さq>2nまで取ると、X×Xのホモロジー次元とHH¹(X)=0により右逆とそのExt¹消滅が得られる。相対Serreにより対応するHom複体は係数perfectなので、この右逆を有限開へ持ち上げ、合成のconeの支持を除く。対角は有限perfect複体の直和因子となる。正周期n−1の豊富性の有限開条件を加えて、全滑らかな可換零切断の近傍に `𝔐_(n,d)^(O,hyp)` の族を得る（`thm:simultaneous-smooth-ncdp-open`）。幾何学的ファイバーではDb(coh)がcompact圏に一致し、ホモロジー次元はnである。

これらの証明は原稿に記述し、曲線、降下、相対解消、有限窓と対角持上げの入力を独立に点検した。補助計算の実行は幾何学的証明や形式証明器による検証とは区別する。有限型開近傍の存在と全Artin普遍性だけでは全O同値によるatlasを結論しないが、第4項の全群oidのsmooth性と全点比較を加えると、全可換locusを含むMの開部分Uのatlasを得る。全Mの被覆と全成分数は未解決である。

### 有限開近傍の相対Hochschild剛性

smooth properな有限窓dg代数Cでは、`HH=RHom_(C^e)(C,C)` が係数perfectで任意基底変更に可換する。単位cone `F=Cone(O→HH)` は全滑らかな可換零方向点で次数2未満のコホモロジーが消える。有限自由複体の消去でこの条件を開化し、局所的にFを次数2以上だけの複体へ取れる。任意の非平坦基底変更でも同じ下界を保つため、相対コホモロジー層で `HH^{<0}=0, HH⁰=O, HH¹=0` となる（`prop:simultaneous-hochschild-rigid-open`）。非affine基底の大域HH群とは区別する。

その開内のnc点では、既存の対角bimoduleのArtin剛性を適用できる（`cor:noncommutative-diagonal-artin-rigidity`）。これは既に存在するperfect持上げ同士の同型を持ち上げる主張であり、あらゆるAbel変形のdg模型や全モジュライのatlasをこの消滅だけから結論しない。全Abel変形との比較には第4項のB∞比較・HH²の上下界・小拡大torsorを用いる。

## 19. 優先する未解決点

0. **臨界弧・三次の有限候補・比較射の極。** 三次のFitt₈=I_Z、第一Smith指数、節点のr∈{2,3}と四つの加群候補、尖点の導手代数Q=C[z]/z⁴・cの一次性・五つのFitt₇ idealを得た。第一blow-up後のΔは節点で空または二被約点、尖点で長さd≤4のcurvilinear schemeとなり、全非自由長は36〜60、固定Xの全臨界弧ではa≤b≤2aである。次は実Serre coneの(A₂)⁰→B₂⊗W成分を有限範囲で計算し、節点のrと型、尖点でQmax上に生成するideal(τ^d)を選別する。第四軌道では三次torsionの二コピーの実積による単射と追加二因子を得たが、最大指数の厳密増大は未証明である。第五次数の候補の射の同定を独立監査し、tensor反復では得られない指数増大を調べる。良い古典還元を持つcritical弧の任意Abel充填は未解決で、比較関手・Serre可換性を追加したtrace障害と区別する。全幾何化Abel開での極因子D_g・D_shの支持・位数も具体化する。極因子上の幾何的Abel点、三次負Extで排除される臨界点、未知の非幾何的残余境界を区別し、全Mの被覆・代数性・成分数は未解決とする。

1. **種数9曲線上の四次零集合。** 大域整性・明示的正規化・種数9/40・二次階数低下の不存在は解決した。次に13点境界を除いた正規化上で同変格子を保ち、四次障害の二次像全体による商への像を計算する。長さ5を外れ得る同型類は有限だが、その個数と所在は未決定。trace零の5軌道とr=0の2軌道は実計算の着手点である。点模型の8×8 MFは内部シフト(2)でN_pと同定済み。残るのはPoisson尺度と実dg合成・orbit積の照合である。全点四次非消滅や零点での高次固定曲線の不存在は未証明。

2. **全Mの被覆と大域成分。** 全可換locusを含む整な有限型開Uと、全Mのaffine有限表示対角は得た。Uの閉包と補集合、可換locusに接しない対象・成分の有無を調べ、全Mの代数性と全成分数へ進む。Uの開性と一分枝性から全Mの既約性を推論しない。
3. **Poisson比較の開像・境界。** 有限正規化への開埋込み、最大有限基底開、次数1の全零切断上の五枚と四枚の欠落・形式分裂、次数2の全零切断上の欠落分岐点まで得た。次は中心分母・smooth proper開・Casimir Jacobianと照合して境界全体を具体化する。次数2は最高活性商の1+3模型を全係数空間へ引き戻した代数の正規性から調べ、全粗空間のファイバー長・平坦性を判定する。粗正規化のスタック引戻しの正規性と、特殊自己同型群Γ_Xによる境界安定化群も別途確認する。
4. **低次数中心が増える境界と明示条件。** 得た零切断近傍の外側でも反標準環による同値認識は有効である。基本シフトの根と追加の同値を調べ、交換子行列・中心元の追加分母・smoothness・Casimir Jacobian・HH²階数・可換模型の判別式による有限開条件を具体化する。全次数の中心最小性を一つの有限条件で保証したとはみなさない。
5. **公表と文献比較。** 全可換locusを含む有限型開DMモジュライ、全点Abel Artin比較、実際のPoisson比較とその相対幾何を主軸に成果をまとめる。一般変形理論・Jacobian Poisson構造・既存Poisson幾何・THCR・Keel–Mori等の入力と本稿の適用を区別する。AMU2025の多項式Veronese結果、Keelerのmultiple divisors論文の本文と適用範囲、および組合せの包括的優先権の確認は継続する。
