# 公表用四稿の分担と証明依存

2026-12-01（JST） / v0.52

本研究は一つのリポジトリで管理し、公表用原稿を中心結果ごとに四稿へ分ける。研究の入口は [研究方針](../00_research_plan.md)、数学的内容の正本は本repoのmainである。各証明を一稿だけに置き、他稿では必要な仮定・結論・出典を明示して使う。本書は現行の分担と依存を記し、作業履歴・主張台帳の複製は置かない。

## 1. 四稿の役割

| 稿 | 本文を持つ主原稿 | 中心となる問い | 入力と残る限界 |
| --- | --- | --- | --- |
| I | [nc-del-pezzo.tex](../papers/nc-del-pezzo.tex) | 全O保存Abel同値による有限型モジュライとPoisson比較 | 形式変形、全方向有限族、Noether性、認識、DM開、次数5・4、モノドロミー、有限正規化。全モジュライの被覆・代数性・成分数は未決定 |
| II | [kuznetsov-components.tex](../papers/kuznetsov-components.tex) | 通常Kuznetsov成分の古典復元と幾何的locus | Iの全Artin表示・有限型族、全KS比較、TVの核moduliを入力。全次元のrotation、実比較核、曲面のtilting復元、選んだ零近傍の局所幾何化に加え、d=1,2の任意相対smooth proper dg族の幾何的locus開性を証明する。次数一のcompanionと大域核の降下はIIIの後続の帰結であり、IIの証明入力ではない |
| III | [surface-gluing.tex](../papers/surface-gluing.tex) | 全幾何化Abel開部分、点認識、全相対核と境界 | 一般二次・三次有限認識、実section復元、Aut(X)×Zと動く全核Isom×Z×BG_m、古典companion・大域比較核の降下を証明。Artin対角のcompact持上げとIの混合対角、IIの幾何的開性から、全A^(O,geom)≃Uを全Mの10次元smooth DM開とする。粗空間非quasi-affine・Wstrict・Θ非延長に加え、普遍的相対アフィン化と粗アフィン化、極による粗射の最大正則域を得る。実三次coneからFitt₈=I_Z・Fitt₇⊆I_Z²を得る。節点のFitt₇=(st,s^r,t^r)と二つの全局所型、第一blow-up上の有限残余Δ、全弧の第二指数の接触公式、Nash局所自由化、balanced四条件同値、比較関手を仮定するSerre traceの付値障害を証明。全nc被覆・成分、非幾何的充填存在、節点のrと型・尖点Δ、相対Bertini比較は未決 |
| IV | [poisson-shadows.tex](../papers/poisson-shadows.tex) | 古典companionとPoisson shadowの差、同時固定変形、正則延長障害 | Iの比較射・被覆、IIのcompanion、IIIの有限行列模型・軌道複体・幾何化開を入力。全曲面二次式、Fermat環、四次障害、二次零曲線を保持。Fermat楕円曲線と有限商の非定数弧から、shと粗shは全幾何化Abel開へ正則延長しない。IIIの最大正則域と全非零二次差から、粗shadowの極因子と稠密開の全固定曲面・全滑らか反標準曲線との交叉を得る。極の具体式・stack値持上げ、一般四次の多項式延長と残る零因子は未決 |

四稿は公表準備中の研究草稿である。分割・参照検査・組版と、数学的証明監査・包括的新規性確認・人間による確認・公表は別の状態として記録する。

## 2. 証明の向きと必要な入力

証明依存は `I → II`、`I・II → III`、`I・II・III → IV` とする。後続稿の応用を紹介する文は、その前の稿の証明入力ではない。Iの分割ソースにはII–IVへの証明参照がない。

| 使用側 | 入力の正本とラベル | 使用する範囲 |
| --- | --- | --- |
| II | I：`thm:abel-formal-ring`、`cor:all-artin-weighted-hypersurface-presentation`、`thm:artin-smooth-proper`、`prop:serre-from-smooth-proper-lift` | 通常Artin基底のO標識付きAbel変形の形式環、表示の存在、compact圏のsmooth proper性とSerre式。表示の一意性や全非可換点の分類を入力としない |
| II | I：`thm:simultaneous-relative-tails`、`thm:zero-neighborhood-full-dm`、`cor:zero-neighborhood-full-graded-recognition` | 指定された可換零切断近傍上の相対圏、全同値による降下、実際の有限型族 |
| II | I：`prop:poisson-shadow-formal-comparison`、`cor:shadow-symmetric-field-consequences`、`prop:normalization-boundary-locus` | 一次比較、一般被覆の二重推移性、有限locus。曲面の一般ファイバーの二者択一に使用し、どちらが起こるかの決定はIVで行う |
| III | II：`thm:surface-ku-hochschild`、`lem:surface-ku-artin-tilting`、`thm:surface-ku-formal` | 曲面の残余圏のHochschild群と全通常Artin変形の古典復元。全点貼合せのMorita変形に使用する |
| III | II：`lem:weighted-window-rotation-general`、`prop:usual-block-full-descent`、`thm:usual-ku-etale-companion` | MFのシフト規約、相対残余圏と実Morita核。曲面のKuはOの右直交であるが、高次元では通常例外blockを用いる |
| III | I：`def:nc-dp-stack`、`thm:finite-anticanonical-isom`、`prop:full-moduli-affine-diagonal`、`lem:arbitrary-anticanonical-finite-presentation` | Abel実現の定義、既に存在する豊富heartの認識と族の降下。任意のsmooth proper三角圏にheartが存在することを与える入力ではない |
| III（内部） | `thm:ku-noncritical-positive-orbits`、`prop:ku-noncritical-central-curve`、`prop:ku-noncritical-strong-noether`、`thm:ku-noncritical-seven-generator` | 全正次数消滅、中央divisor、左右Noether性、七対象のclassical生成を、新節の `thm:ku-noncritical-section-reconstruction` へ入力する。商THCRのbalanced dualizing complexと中心拡大・χの文献入力は [literature.md](literature.md) に記す |
| III（内部） | `prop:ku-relative-central-curve-quotient`、`thm:ku-relative-universal-noether`；I：`thm:simultaneous-relative-tails`、`thm:finite-relative-local-cohomology` | 実相対THCR商と普遍Noether性、基点付近の既存Abel atlasを `thm:ku-relative-local-cohomology` へ入力し、任意Noether基底の両側χ・有限コホモロジー次元を直接証明する。体上のnormal元持上げ定理を一般係数環へ読み替えない |
| III（内部） | `cor:ku-relative-tails-cohomology`、`prop:ku-relative-seven-generator`、`prop:ku-relative-section-trace`、`prop:ku-gluing-morita-heart`、`thm:ku-boundary-critical-exclusion` | 相対消滅とcompact生成、実局所化unitとtraceの比較から `thm:ku-relative-section-reconstruction` を証明する。heartとperfect核の降下が許容Abel族を与え、臨界点の排除と合わせて `thm:ku-maximal-abel-noncritical` の最大開を決定する |
| III | II：`prop:surface-ku-tilting`；DolgachevのPicard・E₈格子；曲面のRiemann–Roch | 整数K₀を自由群として同定し、`prop:ku-numerical-euler-lattice`、`thm:ku-numerical-euler-isometries` の非対称Euler格子と全整数等長群を計算する。`thm:ku-numerical-point-orbit` は既存の実mutation表示から全自己同値の点数値類を六種へ帰着する |
| III（既知入力） | Elagin–Schneider–Shinder Lemma 3.17；Lin–Rampazzo–Zhang Proposition 4.1；Kuznetsov–Perry §1.6・Corollary 5.3 | enhancedなBertini恒等式 `T³≃β*[1]` を `lem:ku-rotation-bertini-parity` へ直接入力する。IVの周期節を経由せず、固定X上で選んだperfect核同型だけを係数拡大する |
| III（内部） | `thm:ku-numerical-point-orbit`、`lem:ku-rotation-bertini-parity`、`thm:ku-relative-point-open`、`thm:ku-point-open-equivalence-recognition` | `thm:ku-rotation-point-charts` の全点chart交差、普遍族・係数線・gerbeの比較を得る。`cor:ku-rotation-standard-subgroup` は標準部分群Aut(X)×Zを計算する。非臨界Abel開への制限だけが `thm:ku-maximal-abel-noncritical` を追加で用いる |
| III（全自己同値） | KO Propositions 2.9–2.10；II：`prop:surface-ku-tilting`；III：`thm:ku-numerical-point-orbit`、`cor:ku-rotation-standard-subgroup` | `thm:ku-full-autoequivalence-group` は例外対象の像、8曲線の縮約、Ext次数同期、評価積の核、inner代数作用と双加群truncationで証明。固定した複素Xの群Γの同定を、次の相対核stackの入力とする |
| III（相対自己同値） | Toën–Vaquié Corollaries 3.17・3.22・3.24、Lemma 3.25；II：`thm:surface-ku-hochschild`・`rem:surface-ku-relative-bar`；III：`thm:ku-full-autoequivalence-group` | `lem:ku-autoequivalence-rigidity` は既知の対象・自己同値モジュライとHH¹消滅から、通常の同型類層の離散性とBG_m-gerbeを得る。`lem:ku-standard-kernel-coherence` の標準核のAut(X)線型化を加え、`thm:ku-relative-full-autoequivalences` で固定X・任意局所Noether複素基底のmonoidal stack Γ×BG_mを記述する。非被約基底と基底線束・2射を保持し、導来自己同値stackのétale性は主張しない |
| III（相対点貼合せ商） | `thm:ku-relative-full-autoequivalences`、`cor:ku-relative-auto-point-charts`、`prop:ku-gluing-global-dg-family`、`thm:ku-relative-point-open`；Abel版は `cor:ku-relative-admissible-abel`・`prop:ku-gluing-morita-heart` | `thm:ku-relative-point-gluing-groupoid` は実O標識付き同値を(Φ,b)へ回収し、m=0、相対monomorphism、係数線の自明化を順に使ってq=f(p)の離散群oidへ同定する。`cor:ku-fixed-point-gluing-stack` は局所点模型のétale/fppf stackificationだけを[X/Aut(X)]・[U₀/Aut(X)]とする。残余圏の大域標識を追加せず、全nc圏の被覆は主張しない |
| III（二曲面間の核） | KO Propositions 2.9–2.10；II：`prop:surface-ku-tilting`；III：整数Euler格子・実rotation・標準部分群の単射性 | `lem:ku-cross-surface-normal-form` は複素次数一曲面X,Y間の全同値を唯一のf_*T_X^mへ認識する。例外対象の像から実縮約と平面配置を回収し、tilting積と双加群まで比較する。LRZの古典Torelliを追加の証明入力にしない |
| III（動く族の全核） | TV §1の一般可換基礎環・Corollary 2.13・Theorem 3.6・Corollary 3.22・Lemma 3.25；II：相対smooth proper模型・HH計算；III：`lem:ku-cross-surface-normal-form`、`thm:ku-point-open-equivalence-recognition` | `thm:ku-moving-full-equivalences` は二つのproperな点開の一致locusを開として構成し、有限型複素普遍核空間の閉点分類で全てを覆う。Hilbert chartへのétale局所持上げから任意局所Noether複素基底へ移す。相対flat性をHH¹消滅だけから仮定せず、全2射・線束・非被約基底変更を保持する |
| III（動く点模型） | `thm:ku-moving-full-equivalences`、`cor:ku-moving-point-charts`；三角gluing・相対点開のmonomorphism | `thm:ku-moving-point-gluing-groupoid` はO標識付き核を点付き古典Isomへ認識する。`cor:ku-moving-pointed-gluing-stack` は局所点模型のstackをD_{2,1}上の普遍曲面Xへ同定する。固定Xのresidual gerbe上の[X/Aut(X)]と、指定した古典点への2-fiber Xを区別する。動くXのAbel存在は入力・結論にしない |
| III（古典companion降下） | `thm:ku-moving-full-equivalences`；II：`thm:relative-structure-orthogonal`、`thm:surface-ku-etale-companion`、`cor:surface-ku-geometric-open`；Stacks Tag 0D40, Lemma 99.14.3 | `thm:ku-degree-one-companion-descent` は遷移核の古典Isom成分と反標準偏極を有効降下し、次数一U^{geom}からD_{2,1}へのstack射を得る。実相対核による局所幾何化を必要とし、整数・線束遷移の自明化や全ncの幾何化を結論しない |
| III（動く族のAbel幾何） | II：`thm:surface-ku-etale-companion`・`thm:usual-ku-etale-companion`；III：相対点開・正規化Abel族・実divisor核；Keeler Theorems 7.13–7.14・訂正E2.5；I：相対tailsと積Noether | `lem:ku-moving-basepoint-abel-chart` は基点断面全体を含む実Abel atlasを作る。`prop:ku-moving-central-curve-quotient`・`thm:ku-moving-universal-noether` はsmooth有限型普遍基底上で射・乗法・中央性を構成し、任意非被約基底へ引き戻す。基点chartは新しいsection復元に依存しない |
| III（動く族のsection復元） | `prop:ku-moving-seven-generator`；`thm:ku-moving-relative-cohomology`；`lem:ku-moving-section-hom`；既存の相対aisle認識と臨界点排除 | `thm:ku-moving-section-reconstruction` はactual πΓ、unit/trace、Hodge線と負Hom比較からInd同値・compact同値・全普通Noether係数変更を得る。`cor:ku-moving-admissible-abel` がMの全条件と降下を示し、`thm:ku-moving-maximal-abel-stack` は局所点模型内の全許容Abel実現を普遍非臨界開へ同定する。全ncの被覆は主張しない |
| III（比較核の障害） | `thm:ku-moving-full-equivalences` の実monoidal合成；Toën Corollary 2.12；Stacks Tag 03AJ；SGA 4 IX Proposition 3.6(ii) | `thm:ku-global-kernel-obstruction` は既存の圏Aとcompanion Xの同定に対し、整数torsor aとG_m-gerbe bを構成し、a=b=0を大域perfect比較核存在の必要十分条件とする。`cor:ku-normal-kernel-obstruction` は正規locally Noetherian基底でa=0を示す。全cohomology類のnc del Pezzo族としての実現や、非qc基底の大域生成元は主張しない |
| III（大域対象と実Abel族の障害消滅） | 既存の二障害定理・基点断面；Lieblich Lemma 3.1.1.8・Theorem A.3；RR；I `def:nc-dp-stack` (4)；一般Serre cone | a=0の下でg(N)b=0に加え、`thm:ku-global-object-euler-gerbe-bound` は基点で正規化したdeterminant Dからgcd(r,d,ε)b=0を与える。`lem:ku-admissible-gluing-self-ext` はB₁のrank二・次数零からε=−1を導く。`prop:ku-unobstructed-object-integer-obstruction` はLieblichの滑らかな対象moduliとBrochard Theorem 4.3.2を用い、負Ext消滅・単純・Ext²=0の大域対象からa=0を得る。`cor:ku-admissible-global-kernel` は既に局所幾何化済みのAbel族の全locally Noetherian基底で大域核を与える。与えられた残余圏の実核による局所幾何化を仮定する。全族の局所幾何化・対象そのものの点型は結論しない。実Abel対象の数値原始性は次の二次軌道の定理で別に得る |
| III（帰結と障害） | 全自己同値定理；点chart交叉；三角gluing；`prop:ku-gluing-morita-heart`；Orlov Lemma 4.1・Theorem 4.3 | `cor:ku-full-point-gluing-orbits` のO標識付き同値類とU₀のsection heart同値。縮約模型 `prop:ku-nonpoint-contraction-model` と実普遍族による非分離性は、同数値類の全simple対象認識を否定する |
| III（実Abel対象の数値認識） | I `def:nc-dp-stack` (4)；`lem:ku-admissible-gluing-self-ext`；Euler格子E₈⊥Z²とT作用；`lem:ku-simple-gluing-second-cone` | `thm:ku-abel-numerical-point-orbit` はχ(T⁻¹N,N)=||α||²とχ(B₂)=4からα=0、自己Euler数−1からr²+rd+d²=1を得る。数値原始性は帰結であり、層表示を使わない。determinantのAbel系から独立した二次軌道の入力を使う |
| III（一般複体の二次・三次認識） | 一般Serre cone・反標準制限；Orlov/BFK窓と中心作用；正則列Koszul；graded cuspの導手；相対点開・moving Abelstack | 自己Ext(1,2,0)、χ(B₂)=4、H⁻¹B₂=0で点回転を認識し、H⁻¹B₃=0で非臨界Abel型。一般perfect族へ導来幾何ファイバーで拡張。局所幾何化済みfull Abel部分は普遍非臨界開。全Mの局所幾何化は別 |
| III（層分類と有限軌道の点認識） | 縮約引戻し・二次Serre cone；曲面RR・rank一反射層；点型の二次集中・三次臨界障害；相対点開とsection復元 | `thm:ku-simple-acyclic-rankone-classification` は単純・非輪状rank一c₁=0層をI_pまたはF_Eに分類する。`cor:ku-rankone-second-orbit-recognition` は次数一でH⁻²B₂=0を点型、さらにH⁻¹B₃=0を非臨界Abel型と同値にする。`cor:ku-rankone-relative-finite-orbit-test` はVを全正規化層locusと同定し、導来幾何ファイバー・開因子化・gerbeで非被約族を認識する。一般のAbel対象の層正規化は別問題 |
| IV | II：`thm:surface-ku-formal`、`prop:surface-ku-parity`、`thm:usual-ku-formal-companion`、`thm:usual-ku-etale-companion` | companion、二次差、偶性、全次元の形式・étale局所復元。一般高次元Torelliは仮定しない |
| IV | III：`thm:ku-gluing-formal-universality`、`prop:ku-gluing-poisson-six`、`prop:ku-orbit-koszul`、`prop:ku-orbit-finite-products` | Ku固定Abel変形の有限行列模型、幾何Poisson方向の係数6、有限perfect軌道複体と積。点貼合せの全非臨界点のAbel実現は二次差の証明に使わない |
| IV | I：`thm:poisson-shadow-etale`、`shadow_top_inverse.tex`、`degree_one_shadow_degree.tex`、`shadow_monodromy.tex` | shadowの比較、最高活性逆式、全lowerと全同値商を経た次数・モノドロミー。標識付き同時固定環の長さと混同しない |

外部研究の固定commit・定理・仮定、および一次文献の確認箇所は [literature.md](literature.md) を正本とする。他repoの本文や証明を複製しない。

[kuznetsov_gluing_section_reconstruction.tex](../papers/sections/kuznetsov_gluing_section_reconstruction.tex) の `thm:ku-noncritical-section-reconstruction` は、滑らかな複素次数一del Pezzo曲面と固定複素点 `p∈U₀=X\|Z|` について、`R=B(p)^op` と右加群の規約を用い、構造対象と次数シフトを保つ `C_p≃D^b(qgr_r R)` を証明する。本文には実際のdg section関手、局所化unitを通じたtraceの同定、完全忠実性・essential surjectivityの証明がある。これらの比較と既知入力の適用範囲について限定した独立AI点検を行った。全先行補題を再証明したことや形式検証を意味しない。得られるheartは体上でNoetherかつ反標準豊富、homological dimension二であり、指定Rains heartの豊富性を仮定しない。

体上の定理を [係数拡大](../papers/sections/kuznetsov_gluing_base_change.tex) の `thm:ku-section-constant-base-change` へ入力し、任意Noether係数拡大のInd/compact同値とM(C)の全条件を得る。[Artin復元](../papers/sections/kuznetsov_gluing_artin_section.tex) の `thm:ku-artin-section-reconstruction` は、その一定族を冪零filtrationの閉基底として用い、全smooth properな通常Artin Morita変形と任意Noether係数変更後の許容Abel実現を証明する。同型類の点付き古典分類だけが `thm:ku-point-gluing-all-artin` に依存し、Artin section同値自体はその分類を先に仮定しない。

[相対Noether性](../papers/sections/kuznetsov_gluing_relative_noether.tex) の `thm:ku-relative-universal-noether` は、点ごとのRains制限、相対HH、相対Abel線束、Iの `lem:integral-genus-one-bisection`・`thm:simultaneous-relative-tails`・`thm:simultaneous-strong-product-noether` を使う。actual restrictionから相対THCR商を作り、基点の既存Abel atlasと合わせる。固定点・Artinの証明と異なり、動く全U₀族の環と積代数を扱う。

[相対コホモロジー](../papers/sections/kuznetsov_gluing_relative_cohomology.tex) の `thm:ku-relative-local-cohomology` は、この相対中央商から任意の可換Noether基底Aに対して両側χ、local cohomological dimension高々三、有限生成加群の局所コホモロジーの次数別有限性と右有界性を直接導く。`cor:ku-relative-tails-cohomology` はRωの次元高々二、coherent cohomologyの有限性、正twistのSerre消滅、自然section写像の最終的同型、豊富対とunbounded導来圏のcompact生成を与える。χや有限次元性を使う前に、injective hullのtorsion安定性と中央商のpro-Tor比較を証明している。

[相対section復元](../papers/sections/kuznetsov_gluing_relative_section.tex) の `thm:ku-relative-section-reconstruction` は、固定した滑らかな複素次数一曲面Xと任意の `Spec A→U₀` について、右環 `R_A=B_A^op` から `Ind(C_A)≃D(QGr_r R_A)` とcompact部分の同値を構成する。全剰余体による検出、Hodge線を保持したCartier三角、実局所化unitのtrace比較、sourceのSerre pairingを用い、任意Noether基底変更と実perfect Morita核を得る。`cor:ku-relative-admissible-abel` と既存のaisle認識・coherentな導来延長によりheartと核を降下し、`thm:ku-maximal-abel-noncritical` で `U_X^Ab=U₀=X\|Z|` を証明する。一般の非正則Aではcompact部分を `D^b(qgr_r R_A)` と同一視せず、その同定は幾何学的体ファイバーで述べる。

相対二節の主要論証は複数のAI担当が独立に点検し、使用する一次資料の適用範囲を確認した。既存入力全体の再証明、形式証明器による検証、新たな数値計算、包括的新規性の確認とは区別する。全Artin実現の有限filtrationだけでは開族の存在を導けないという注意は引き続き有効であり、上の相対証明が固定Xの点族でその不足を補う。この固定Xの証明だけで動く曲面を扱ったことにはせず、下記の実基点chart・相対divisor・全幾何体の生成を追加して曲面も動く族へ拡張する。動く次数一曲面族の全核と、実局所幾何化のある古典companionの降下には、さらに下記の独立した同値認識を用いる。

[数値作用](../papers/sections/kuznetsov_gluing_numerical_actions.tex) は `K_num(K)≃E₈⊕Z²` と非対称Euler形式から全整数等長群 `W(E₈)×C₆` を計算する。全自己同値が点数値類を六種へ送ることと、W(E₈)の全元が実自己同値として存在することを区別する。[回転chart](../papers/sections/kuznetsov_gluing_rotation_charts.tex) は既知のBertini恒等式と点ideal層のcohomological次数を使い、`T^a[b]` による点開部分の交差が `a=3r,b=−r` のときだけ全体一致し、他は空であると証明する。実chartは整数 `a+3b` で区別され、数値類が同じ偶数shiftも保持する。固定Xの任意Noether係数変更、正規化した普遍族とスカラーgerbeの比較を含む。

[全自己同値](../papers/sections/kuznetsov_gluing_full_autoequivalences.tex) は、Kuleshov–Orlovの例外対象分類とIIの実tilting代数を追加して、全Aut=Aut(X)×Zと唯一のnormal formを証明する。対象の像だけで関手を決定せず、積の評価核から曲面同型を回収し、残るinner作用を除いた双加群の同型まで示す。独立AI点検は数値格子、KOの適用、生成系とshift、代数・核の認識、点貼合せへの帰結を対象とした。[相対自己同値](../papers/sections/kuznetsov_gluing_relative_autoequivalences.tex) は、固定したこの複素圏の通常自己同値層をToën–Vaquiéの一般定理で先に構成し、HH¹=0と体上のflat性からétaleと示してΓへ同定する。各標準核がBG_m-gerbeを中立化し、明示的なrotation核の線型化がmonoidal coherenceを与える。従って任意局所Noether基底Sの核は、局所定数な(f,m)と線束Hで記述される。非準コンパクトなSでは大域的に有限個のmへ制限せず、非被約基底でも同じstackに評価する。[非点対象](../papers/sections/kuznetsov_gluing_nonpoint_models.tex) は同数値類・自己Extの一致から点idealを認識できない反例であり、全Aut証明の仮定には用いない。一般二次coneを適用したH⁻²B₂=Cは、この縮約対象のO標識付きAbel実現を排除する。KOの例外対象分類によって未標識の滑らかな古典del Pezzo実現も排除できる。標準点開と縮約開の和V内の局所Abel locusはν(U₀)であるが、全simple対象モジュライの所属認識ではない。新規挿入部のconeのshift・最低Hom・定義(2)・KO・任意局所Noether基底の開因子化を独立AI点検した。一次入力と優先権の留保は [文献](literature.md)、実施確認は [再現手順](../docs/reproduction.md) に置く。

同じ相対節の `thm:ku-relative-point-gluing-groupoid` は、構造対象上の実際の同型を持つ相対同値の全群oidを記述する。局所定数な回転を先に除いた後に相対点開のmonomorphismを用いるため、幾何点だけの一致から非被約な射の一致を推論しない。残る線束とその自明化の群oidはcontractibleとなる。`cor:ku-fixed-point-gluing-stack` は、この局所模型問題をstack化した商である。有限étaleなAut(X)-torsorによるisotrivial twistを含めるが、固定残余圏を持つ全nc圏の分類や全成分の被覆とは同一視しない。相対核とO標識付き点貼合せの本文は独立に点検し、使用するToën–VaquiéとStacksの仮定・参照番号を一次資料で確認した。形式証明・人間の査読・包括的新規性確認とは区別する。

[動く曲面族の全同値](../papers/sections/kuznetsov_gluing_moving_equivalences.tex) は、まず複素二曲面間の核をKOと実tilting模型から認識する。相対化の `lem:ku-proper-point-opens` では、同値による点開の像とrotationされた標準点開の共通部分を取り、両proper曲面内の閉補集合のproper像を基底から除く。これで二つの開がschemeとして一致するlocusを、任意基底変更と両立する開として得る。`lem:ku-moving-finite-type-presentation`・`lem:ku-moving-kernel-space` はTVの一般可換基礎環の対象moduli・simple rigidification・可逆核の開性を有限型複素普遍族へ適用する。この開が全複素閉点を覆うことから `prop:ku-moving-equivalence-rigidification` で全核空間を認識し、Hilbert代数空間の有限型étale chartを経て任意局所Noether基底へ引き戻す。最終基底にJacobson性・被約性・正則性は仮定しない。形式Artin同型類の比較を実核の族分類へ読み替える論証ではない。

同節の点貼合せ群oidは、残余核のnormal formからO標識によって整数と係数線を除き、点付き古典Isomを回収する。対応するstackは古典モジュライD_{2,1}上の普遍曲面である。固定曲面Xのresidual gerbe BAut(X)上の制限は[X/Aut(X)]であり、指定したSpec C→D_{2,1}への2-fiberはXとなる。これはétale局所で点模型を持つO標識付きMorita問題の記述であり、全nc圏の被覆ではない。Abel実現の存在はこの同値分類の入力にせず、別のsection復元からその全許容locusを普遍非臨界開へ同定する。

古典companionの降下は、IIの実相対核によるétale局所幾何化へ上の全核分類を適用する。遷移核の古典Isom成分は実際のcocycleを満たし、canonical束が反標準偏極を与えるので、偏極properスキームの既知のfppf降下を使える。次数一のU^{geom}からD_{2,1}へのstack射は、IIの粗companion射を持ち上げるIIIの帰結である。曲面を降下した後の整数・線束遷移は残り得るため、companionの降下だけから大域比較Morita核の存在は結論しない。既知の一般表現可能性・降下と、本稿の具体的な核認識を区別する。

[比較核の障害](../papers/sections/kuznetsov_gluing_kernel_obstruction.tex) は、古典companionを同定した後の自己同値stackを実rotation核による `Z×BG_m` のmonoidal積へ同定し、与えられたAの比較核stackをそのtorsorとして扱う。整数m_ijと線束H_ij、三重交叉の同型・四重結合則を保持することで、a∈H¹_et(S,Z)とb∈H²_et(S,G_m)が得られ、両方の消滅から実perfect核を降下する。正規基底の整数消滅と非正規二-gonの非自明torsorを区別する。Toënのdg圏降下・dg代数表示・qcqs基底のcompact生成元は既知一般理論であり、任意の抽象類が本稿のnc族に現れるとの主張には使わない。この判定のcocycle・中立化・生成点による消滅証明・例のscopeは独立AI点検を行った。

同じソースの大域対象の小節は、整数障害a=0の下で、gcd(r,d)の制約に加えてD=det N_i⊗f*(det Lz*N_i)⁻¹のweight零降下を用いる。c=c₁N_iに対しχ(N_i⊗D)=c²+r(c²+d)/2、ε=χ(N,N)=−r²−rd−c²だからεb=0となり、gcd(r,d,ε)b=0を得る。実Abel族のB₁は定義上rank二の次数零複体で、一般Serre coneからε=−1となる。さらに単純・非障害的な対象モジュライの回転商はsmoothかつqc・separatedな対角を持つので、Brochardの整数torsor消滅から全locally Noetherian基底でa=0となる。従って局所幾何化済みAbel族には大域核が存在する。非正規基底の層shift条件はm_ij=3(s_j−s_i)を与える。determinantのcoherence、RR、自己Extのshift、定義への適用を独立AI点検した。一般対象の点型・全局所幾何化は結論しない。二-gon上のa≠0の圏族と点数値類の大域perfect対象をToënの降下で実現する反例では、nodeで単純性と負Ext消滅を失う。

動く族の本文は、cross-XのKO適用と実tilting核、proper像と任意基底変更、相対HH単位のcone、一般基礎環上のTV、有限型普遍空間での閉点検出、回転核の合成coherence、O標識による線束消去、偏極降下を複数のAI担当が独立に点検した。一次資料の確認とこの数学的点検を、形式証明・人間の査読・包括的新規性の確定から区別する。今回の主張に新たな数値計算を入力せず、組版と機械的参照検査の実測は [再現手順](../docs/reproduction.md) を参照する。

[曲面も動くAbel幾何](../papers/sections/kuznetsov_gluing_moving_abel_geometry.tex) と [section復元](../papers/sections/kuznetsov_gluing_moving_abel.tex) は、既存の固定Xの相対機構へ三つの入力を補う。第一に、IIの実companion核から基点断面全体を含むétaleなAbel chartを作る。第二に、smooth有限型普遍基底上で正規化されたrestriction・cotwist・曲線graph核・中央THCR商を構成し、実写像として任意非被約基底へ引き戻す。第三に、RainsとOrlovの代数的証明を任意代数閉K/C上の新しい曲面へ適用し、全幾何ファイバーの七生成を確保する。

この入力から、相対Noether性、χと有限cd、標的全軌道Homのperfect性と基底変更、実unit/trace、負Hom、unbounded Morita同値の順に進む。IのMの全相対条件、Ind内のheartの認識と核の降下により、局所点模型内の全許容Abel問題は普遍非臨界開となる。全nc圏の所属認識や相対Bertini核の大域比較は結論しない。新二ソースの全本文と既存入力への接続を独立AI点検した。幾何点での判定は実Hom複体の導来ファイバーを使い、一般基底の閉複素点だけで検査しない。組版・参照検査の実測と数値再実行の有無は[再現手順](../docs/reproduction.md)に分ける。

[振幅と単回mutation](../papers/sections/kuznetsov_gluing_amplitude.tex) は、Pirozhkov Lemma 2.25・Corollary 2.26のhyperExt不等式とKO Remark 2.5・Corollary 2.6から、零次元torsionのないcohomology層のn+e≤3を得る。単回mutationの分類はKO Propositions 2.9–2.10、既存Euler格子、実evaluation三角を使い、単純性からkr≤2、E₈の偶性からrが奇数、従って非自明な場合r=1を導く。一般対象のmutation表示は仮定しない。

[反標準制限](../papers/sections/kuznetsov_gluing_anticanonical.tex) は、滑らかな曲線のhereditary性、Cartier三角、非輪状性のhypercohomology、rank一torsion-free層の二重双対を使う。単純な制限からF=I_q[2k]を得る証明はFの自己Ext形にも上のn+e不等式にも依存しない。自己Ext(1,2,0)ではSerre traceの交代性と同じCartier三角によってΠ非零⇔点ideal even shift、q≠p₀を得る。全Π零には次の二次評価射と中心作用を用いる。

[二次軌道の一般認識](../papers/sections/kuznetsov_gluing_zero_pencil.tex) の依存は、一般Serre cone → u(η_s)=TΠ_s → H⁻¹B₂からη_s=0 → IIのOrlov窓で中心作用零 → 正則列のKoszul分裂 → 非完備graded cuspの導手分類 → IIIの点入力Ψ(I_p₀)=qB[−1] → 単純な直和因子の回転認識、の順である。非零Πの場合は前段の単純反標準制限を使う。次数一の主定理はamplitude節のtorsion仮定付き認識には依存せず、一般対象のheart・安定性も仮定しない。cuspの局所有限表現型はGreuel–Knörrerに既知であり、ここでは必要なgraded版を直接証明する。

相対有限認識は有限型C基底へのspreadと、その基底でのJacobson性により代数閉拡大体へ移す。その後、任意locally Noetherian基底では相対単純対象moduliの整数添字の互いに素な開chartへ因子化し、gerbe中立化から基底線束を回収する。全locally geometric Abel部分の同定はこの結果と既存のmoving点貼合せgroupoid・最大Abelstackを合わせる。この有限認識の定理自体は実相対核によるétale局所幾何化を仮定する。下記の別証明が全許容族における幾何ファイバー判定と開性を与える。既存U^geomという選んだ開とfull部分問題を区別する。

amplitude節の全次数の二つの新認識は、滑らかな反標準制限のEnd≤3、楕円束の小さいEndからの半安定性、曲面の隣接Ext²の消滅を用いる。零次元部分層なしの場合には純一次元層の反標準次数1と既存rank一層分類も使う。一次元torsionが反標準memberに乗る場合のH²・隣接層の相殺は、正階数cohomologyのtorsion-free性を先に得て排除する。

**幾何的locusと全Abel開部分。** II [混合核の節](../papers/sections/kuznetsov_geometric_locus.tex) は、相対smooth proper性→TVによる核空間の局所有限表示性とscalar rigidification→全KS同型でExt²障害を消去→HH¹=0で一意性→任意剰余体への有限étale降下、の順に `E_V→S` をétaleとする。全Mの代数性や一般M族の相対smooth性は使わない。III [幾何化Abel開](../papers/sections/kuznetsov_gluing_geometric_boundary.tex) は、Iのcompact持上げ＋七軌道還元生成からArtin族の対角をcompactとし、IIの定理と既存full A_geom≃Uで全Artin群oidを比較する。Iのmixed diagonalからlfp monoを先に構成し、形式判定で全Mへの開埋込みを得る。IIへの逆向きの証明依存はない。

**二種類の境界。** IIIの全幾何化部分の粗空間非quasi-affine性とΘ非延長は、古典Dの有限対角、Keel–Mori、Iの準アフィン粗空間とétale粗Poisson比較、滑らかな反標準楕円曲線を使う。IV [shadow非延長](../papers/sections/kuznetsov_shadow_global_obstruction.tex) は、その楕円曲線に既存Fermat二次式と有限不変環の整性を加える。従ってIIIはIVのshadow非延長を入力せず、IVだけがIIIの幾何化開を使う。III [付値境界](../papers/sections/kuznetsov_gluing_valuative.tex) は既存の三次fiber計算とperfect性からSmith形を得て、新しい開性と古典Isomの有限性からcritical弧の幾何的Abel充填を排除する。固定曲面上の第二指数は残余Δへの接触で表され、節点では共通rで全弧を記述する。非幾何的充填の存在、rの値と尖点Δは未決である。

**正則関数と極の依存。** IIIの `lem:ku-relative-hartogs-functions` は滑らかな相対二次元族・有限臨界集合とStacks 0337/0E9I/0E0Lを用い、任意局所Noether基底でj_*O=O、rho_*O=Oを証明する。`thm:ku-geometric-relative-affinization` と `cor:ku-geometric-coarse-affinization` は相対Specと粗空間の普遍性、PoissonDPのaffine古典粗空間から従う。`prop:ku-affine-extension-polar-boundary` は正規性の高さ一判定で粗射の最大正則域を極の台の補集合とする。粗Θの全X・全Eへの帰結はIの準有限性を使う。IV `cor:ku-shadow-polar-boundary` は同じIIIの判定に、IV内の全方向二次非消滅と有限群不変環の非定数弧を加える。粗射の正則延長域をstack値射の持上げ・étale域と同一視しない。

**三次Fittingの依存。** III `thm:ku-cubic-first-fitting-critical` は、相対二次Jacobian複体、実補助Serre cone、Serre双対による境界写像の非scalar性、二回の単元消去、非被約R/I_Z上の実evaluation恒等式を用いる。可視ブロックbI−aMがFitt₈⊇I_Zを、R/I_Z上の二変数二次関係の重なりが逆包含を与える。`cor:ku-cubic-relative-first-fitting` は有限型普遍曲面上で実相対対角解消を再計算し、二項複体のH⁰=余核とFitting基底変更から任意局所Noether基底へ降下する。DVRの第一指数は付値節の `cor:ku-cubic-arc-fitting-orders`、固定曲面上の二指数一致の十分条件は `cor:ku-cubic-balanced-smith-criterion`。これらは未知の残余核延長や充填の存在を使わない。


**節点の全局所型と残余退化。** `thm:ku-cubic-node-two-index-normal-form` は実可視blockのHensel対角化と行空間の二つの先頭部分空間から全module型を分類する。`prop:ku-cubic-node-bertini-symmetry` は古典Bertini自然性、導手二点交換、reverse compositionの作用、一次Bockstein微分の同変性からr=qを得る。形式座標の全次数での交換や、実η行列の未計算値を仮定しない。`prop:ku-cubic-second-fitting-linear-criterion` はI/𝔪Iの一次行列とNakayamaによる有限判定である。`thm:ku-cubic-critical-blowup` は尖点のA₁ chart、深さ、共通因子除去を使い、`prop:ku-cubic-residual-flattening` は一関係表示とGrassmann graphを使う。Fitting blow-upとNashの一般論はStacks 0ESNとOneto–Zatiniの既知入力である。付値節の `cor:ku-cubic-residual-arc`、`cor:ku-cubic-node-all-smith-indices`、`prop:ku-cubic-equivalent-balanced-conditions` はこの結果から従い、任意の非平坦基底変更との可換性を主張しない。

**比較関手のtrace障害。** `prop:ku-critical-serre-trace-order` は実F・構造対象の同型α・Serre可換同型θを追加仮定する。perfect双対によりλ idが許容充填の自由な三次orbitを経由することからv(λ)≥bを得る。全忠実性は不要だが、generic同値からFとθが延長するとは仮定しない。`cor:ku-critical-all-orbit-trace-bound` の全正次数に共通するλも同じ因子化による。torsion指数の非有界性、任意Abel充填の不存在は証明入力でも帰結でもない。

## 3. 分割ソースの所属

以下は各主稿のIntroduction・末尾の課題を除いた数学本文ソースで、すべて `papers/sections/` の `.tex` を指す。nested inputを含めて一稿にだけ所属する。新しい結果は主題と証明依存に従って統合し、本文を複製しない。

**I（39ソース）。** `definitions`、`formal_moduli`、`recognition`、`quantization`、`quantization_universality`、`formal_groupoid`、`as_lifting`、`artin_geometry`、`relative_serre`、`generic_center`、`finite_families`、`finite_tails`、`elliptic_top`、`elliptic_relative`、`elliptic_degree_one`、`elliptic_degree_one_center`、`elliptic_degree_one_relative`、`finite_smoothness`、`simultaneous_poisson`、`relative_center_lift`、`simultaneous_degree_two_center`、`simultaneous_degree_one_center`、`degree_two_gorenstein_curve`、`degree_one_integral_curve`、`noether_descent`、`simultaneous_relative_geometry`、`simultaneous_formal_comparison`、`finite_recognition`、`finite_center_recognition`、`finite_moduli`、`noncommutative_abel_versality`、`open_full_moduli`、`separated_coarse_moduli`、`poisson_shadow_comparison`、`shadow_top_inverse`、`degree_two_shadow_degree`、`degree_one_shadow_degree`、`shadow_monodromy`、`finite_normalization_boundary`。

**II（5ソース）。** `kuznetsov_surface`、`kuznetsov_rotation_deformations`、`kuznetsov_relative`、`kuznetsov_standard_relative`、`kuznetsov_geometric_locus`。

**III（36ソース）。** `kuznetsov_gluing_normal_form`、`kuznetsov_gluing_poisson_scale`、`kuznetsov_intrinsic_point_gluing`、`kuznetsov_point_calibration`、`kuznetsov_gluing_abel_blowdown`、`kuznetsov_gluing_relative`、`kuznetsov_gluing_nc_chart`、`kuznetsov_gluing_boundary`、`kuznetsov_gluing_cubic`、`kuznetsov_gluing_noncritical`、`kuznetsov_gluing_presentation`、`kuznetsov_gluing_generation`、`kuznetsov_gluing_root_hearts`、`kuznetsov_gluing_section_reconstruction`、`kuznetsov_gluing_base_change`、`kuznetsov_gluing_deformations`、`kuznetsov_gluing_artin_section`、`kuznetsov_gluing_relative_noether`、`kuznetsov_gluing_relative_cohomology`、`kuznetsov_gluing_relative_section`、`kuznetsov_gluing_moving_abel_geometry`、`kuznetsov_gluing_moving_abel`、`kuznetsov_gluing_point_equivalences`、`kuznetsov_gluing_numerical_actions`、`kuznetsov_gluing_rotation_charts`、`kuznetsov_gluing_full_autoequivalences`、`kuznetsov_gluing_relative_autoequivalences`、`kuznetsov_gluing_moving_equivalences`、`kuznetsov_gluing_kernel_obstruction`、`kuznetsov_gluing_nonpoint_models`、`kuznetsov_gluing_amplitude`、`kuznetsov_gluing_anticanonical`、`kuznetsov_gluing_zero_pencil`、`kuznetsov_gluing_geometric_boundary`、`kuznetsov_gluing_valuative`、`kuznetsov_orbit_compute`。

**IV（24ソース）。** `kuznetsov_shadow_obstruction`、`kuznetsov_shadow_global_obstruction`、`kuznetsov_multicyclic`、`kuznetsov_fermat_plucker`、`kuznetsov_plucker_hilbert`、`kuznetsov_cyclic_fibres`、`kuznetsov_intrinsic_period`、`kuznetsov_hessian_rigidity`、`kuznetsov_nodal_extension`、`kuznetsov_hessian_counterexample`、`kuznetsov_degree_one_candidate_geometry`、`kuznetsov_degree_one_nodal_extension`、`kuznetsov_poisson_symmetry_obstruction`、`kuznetsov_shadow_extraction`、`kuznetsov_orbit_reduction`、`kuznetsov_shadow_polynomial_extension`、`kuznetsov_null_higher`、`kuznetsov_short_blowdown`、`kuznetsov_short_fourth`、`kuznetsov_mu4_blowdown`、`kuznetsov_mu4_fourth`、`kuznetsov_null_incidence`、`kuznetsov_null_global`、`kuznetsov_null_curve`。

## 4. 循環と誤読を避ける箇所

- **IIからIVへの案内。** `kuznetsov_surface` と `kuznetsov_relative` の二次差・一般Poissonファイバーへの参照は、形式復元やétale幾何化の証明には用いない。IVでの非一致・非同値という後続の帰結として引用する。
- **次数一companionのstack降下。** IIIはIIのétale局所幾何化を入力として使い、その後に全核の古典Isom成分を降下する。IIの粗射との一致は後続の帰結であり、IIのTorelli・形式復元・局所幾何化の証明をIIIへ依存させない。
- **IIIからIVへの案内。** `kuznetsov_intrinsic_point_gluing` の短い例の四次非消滅、`kuznetsov_orbit_compute` の反復縮約・較正への参照は後続計算の案内である。点MF、Serre cone、一般軌道複体の証明入力ではない。
- **Bertini恒等式の所在。** IIIのrotation chartは既知のenhanced恒等式を原典から直接使う。IVに同じ恒等式が現れても、IIIからIVへの証明依存を作らない。固定Xの核同型の係数拡大と、X自身が動く族の大域的な線型化は区別する。
- **数値類、実chart、全関手。** Euler格子のC₆は実rotationの位数ではなく、T⁶≃[2]の数値像である。全自己同値群の決定には、標準chartの交叉定理だけでなくKO分類と実tilting代数の積を使う。数値類とselfExtが一致する非点対象は実在する。固定Xの相対核にはToën–Vaquiéの表現可能性、HH¹剛性、BG_m-gerbeと標準核のcoherenceを使う。X自身も動く族ではさらに二つのproperな点開の一致locusと有限型普遍核空間を使い、相対flat性を仮定しない。縮約非点対象の二次負Extは、数値類・自己Extより強い検査である。Vは逆回転がrank一c₁=0層である全範囲と分かったが、全simple複体の層正規化や全nc範囲の局所幾何化へ拡張しない。
- **局所幾何化と大域核。** 古典companionの降下にはétale局所の実相対Morita核を要する。幾何点ごとの古典模型の存在だけでは足りず、古典Isomのcocycleを有効化しても整数・線束の遷移が自動で自明になるわけではない。二つの障害a,bの同時消滅が大域比較核の存在条件である。大域対象のgcd(r,d,χ(N,N))=1はa=0の後にbを消し、許容Abel族ではχ(N,N)=−1が従う。さらに負Ext消滅・単純・Ext²=0の対象から整数障害も消えるため、局所幾何化済み許容Abel族には任意locally Noetherian基底上で大域核がある。この証明はB₂による数値点型の認識にも層表示にも依存しない。非正規基底の層表示条件には同一の非零数値対とflatな層の局所定数shiftを要する。全核分類と、実sectionによるAbel存在・復元、相対Bertini核比較はそれぞれ別の論証であり、後者のBertini比較は未完である。
- **Hessian公式の二つの入力。** 多項式共変式の分類と有理較正は、延長が存在すれば係数が `s=0` になることを示す。一般判別式上の弱del Pezzo格子・Jacobian像の飽和性は別に多項式延長を示す。この二経路を合流させて `thm:ku-surface-hessian-formula` を得る。較正計算へ一般Hessian公式を入力しない。
- **抽出と反復縮約。** `kuznetsov_shadow_extraction` の冒頭にある反復縮約への参照は適用先の案内である。抽出命題は既に与えられた乗法表からの線型代数として証明し、一般の単元消去・反復縮約はIIIの軌道複体から証明する。この二つを有理較正で使うので、ファイル間の相互参照は証明の循環を意味しない。
- **有限計算と普遍定理。** QQの核・Jacobian証明書、有限体の全鎖検査、良い還元からの持上げ、全係数への延長は別の推論である。証明書の独立検算だけを普遍定理の検証と呼ばない。
- **豊富性と生成。** IIIの固定複素点での `qgr_r B(p)^op` による導来復元は、新節で実際のsection関手とそのtraceを比較して証明する。七対象生成とHilbert関数の一致だけからの推論ではない。元のRains heartの非豊富性はこの新しいheartを妨げず、`θM=M` と `χ(e,M)=−1` から全heartでのAbel非実現を結論しない。また、各ファイバーの強Noether性と相対有限表示だけを全パラメータの相対Noether性・基底変更・heart降下へ置き換えない。
- **相対復元の基底と論証順序。** 固定したXの相対二節に、動く曲面族の実基点chart・正規化divisor・全幾何体の生成を追加する。普遍基底が正則であることだけで、非正則・非被約基底のχや復元を済ませない。中央商の局所コホモロジー比較と有限次元性を先に確立し、その後にunbounded局所化・compact性・実section同値を使う。一般coherent対象のコホモロジーが非平坦基底変更と通常tensorで可換すると主張せず、必要な軌道RHomと関手の導来基底変更を別に証明する。

参照の機械検査は、この分担と実際のinput・labelの整合を確認する。参照グラフに辺がないことだけで、証明の正しさや一次文献の仮定充足を保証しない。
