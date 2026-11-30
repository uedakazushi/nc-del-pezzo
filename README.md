# 次数1・2の非可換del Pezzo n-fold

**大川新之介・植田一石の共同研究。** 研究プロジェクトの共同性を示すもので、論文の著者確定とは区別する。共有用の入口は [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa)。

**2026-12-01（JST） / v0.53 — 現行研究一式**

最初に [研究方針](00_research_plan.md) を読む。対象は一般の `n ≥ 2`、次数 `d=1,2`。構造対象 **Oだけを標識**し、射には全てのO保存完全Abel同値を採用する。GitHub mainが正本である。

**最優先目標は研究全体の価値の最大化。** 古典companion・例外blockとの貼合せ・Poisson shadowの関係を、族とモジュライの射として説明することを主軸とする。四次障害の実計算と全次元Fermat環の構造は、この問いを具体化する並行課題である。証明の点検範囲と先行研究との差を明示し、公表可能な成果へまとめる。

## 公表用四稿と研究の入口

研究は一つのリポジトリで管理し、公表用原稿を四稿に分ける。各証明は担当する一稿だけに置き、共通の研究方針・ノート・文献・計算資産を用いる。各稿は本文・証明・概要・Introduction・文献を持つ。分割は公表・投稿や著者の確定を意味しない。

| 稿 | 主原稿 | 中心結果 |
| --- | --- | --- |
| I：モジュライ | [nc-del-pezzo.tex](papers/nc-del-pezzo.tex) | 全O保存Abel変形、有限型DM開、Poisson比較の次数5・4とモノドロミー、正規化境界 |
| II：残余圏 | [kuznetsov-components.tex](papers/kuznetsov-components.tex) | 通常Kuznetsov成分の全Artin古典復元、実核を持つétale局所幾何化、次数1・2曲面の相対smooth proper dg族での幾何的locusの開性 |
| III：貼合せ | [surface-gluing.tex](papers/surface-gluing.tex) | 次数1の一般点認識、動く非臨界族のAbel実現と全核、full幾何的Abel開の分類、companionの相対アフィン化と極境界、三次層の節点四型・尖点十二表示と二指数、第四軌道torsion、Serre traceの条件付き充填障害 |
| IV：高次比較 | [poisson-shadows.tex](papers/poisson-shadows.tex) | companionとshadowの二次差、同時固定環、四次障害、二次零粗曲線、full幾何的Abel開へのshadowの非延長と粗shadowの極境界 |

主要な証明依存は **I → II、I・II → III、I・II・III → IV**。後続の応用案内は証明入力と区別する。必要な定理・仮定とソースの所属は [四稿の依存表](research/paper_dependencies.md) を参照する。I・IIの公表準備は、IIIの非幾何的残余境界・臨界弧のAbel充填やIVの四次零因子の問題と並行して進める。

`make pdf` で四稿を依存順に組版する。一稿だけなら `python3 scripts/build_papers.py papers/surface-gluing.tex` のように指定でき、入力となる稿も先に組版する。出力は `build/<主原稿名>.pdf` と同名のSyncTeX。`make check-papers` は証明の単一所属、参照・引用、ローカルリンクを検査する。詳しくは [再現手順](docs/reproduction.md) を参照。

## 中心となる到達点

**次数1曲面では、幾何的残余圏を持つ全許容Abel対象を分類し、全モジュライ内の滑らかな10次元DM開部分を得た。** このfull部分 `A^(O,geom)≃𝓤` は古典曲面stack上の普遍非臨界開であり、任意の局所Noetherな許容族で幾何ファイバーから所属を判定できる。この開に属する任意の局所Noetherスキーム上の族には、古典companionと大域比較核が存在する。companionは普遍的な相対アフィン化であり、全𝓤上のaffine値不変量は可換零切断上の値だけで決まる。一方、既存のPoisson比較を持つ選んだ開 `W=𝔘^geom_(2,1)` は真部分であり、Θもshadowも全𝓤へ正則に延長しない。その粗射の最大正則域を非零の極因子の補集合として認識した。実三次層について相対Fitt₈=I_Zと第一Smith指数を決定した。固定曲面では実Bertini graphから節点のFitt₇=(st,s^r,t^r)の指数をr∈{2,3}へ絞り、completed moduleは四候補となる。尖点のcompleted moduleは選んだ実係数に関する十二表示に限られ、第二Fitting idealは五候補J_d、d∈{0,1,2,3,4}で、局所長は6+d、全非局所自由スキームの長さは36以上60以下である。全臨界DVR弧で二指数はa≤b≤2aを満たし、第一blow-up後の有限残余スキームΔがb−aを測る。第四軌道では三次torsionの二つのコピーが実際の積で単射に移り、長さは少なくとも2(a+b)+2となる。比較dg関手と実Serre可換同型を仮定するとtrace倍率にv(λ)≥bが必要で、generic traceを保存する比較は延長できない。節点四候補・尖点十二候補からの実際の選択、第四以降の最大torsion指数の厳密増大、任意の許容Abel充填の存在・不存在は未解決である。

**両次数・全n≥2で、滑らかな可換模型を全て含む全モジュライMの整な有限型DM開部分Uを構成し、そのPoisson比較Θの一般次数を次数1で5、次数2で4と決定した。一般モノドロミーはそれぞれS₅、S₄で、Galois閉包の次数は120、24である。** 全O保存完全Abel同値で割っても一般の五つ・四つの逆像は異なる。Θは開埋込みでなく、有理切断・非自明なdeck変換を持たない。次数1の一般逆像は根号でも選べない。Uは有限対角を持ち、粗空間M^ncは正規Cohen–Macaulayな準アフィンスキームである。全幾何学的点のframed Abel Artin変形は同じ有限中心商族が実現する。可換モジュライDへのshadow射は平坦全射で、相対次元は次数1でn、次数2で2n−1。構成近傍の外の全対象の被覆と全成分数は未決定である。

ここで全次元の構成開UはIの `𝔘`、次数1曲面のfull幾何的部分𝓤はIIIの普遍非臨界開を表す。粗空間M^ncの準アフィン性は、full部分の粗空間M_geomの非準アフィン性と両立する。

- **次数1：** 方向空間は `E* ≅ A^n`。ambientの明示的開条件は `g₁=(1+A₄(D))(5+A₄(D))≠0`。4次までの座標不変な中心jetを全係数の厳密計算で与え、`P(E*)` 上の `H¹(Sym⁶K(m))=0 (m≥5)` により全高次へ持ち上げ、有限線型方程式で代数化する。
- **次数2：** 方向空間は `Gr(2,n+1)` のPlückerアフィン錐。ambientの明示的開条件は `g₂=det(1+4T)≠0`。中央多項式係数上の形式中心と `H¹(Sym⁴K(m))=0 (m≥0)` から、錐の頂点を含めて中心元を構成する。全四次係数を許すが、退化ファイバーの中心全体が一定階数とは主張しない。
- **全点でのArtin普遍性：** 可換点ではDDLの比較、初交換子と全完備局所環を使う。非可換点ではAbel Hochschildと有限窓dg模型を比較し、HH²の上半連続性と全同値からの接空間単射を使う。次数2・n≥3では、二次Plücker障害の微分をHochschildの第一Bocksteinに同定し、方向解消とproperな悪条件像の除去により全点のversalityを一様に得る。任意の剰余体も扱う。

中心元のためには、ambientの明示条件に加えて零切断上で1となる有限な追加分母を選ぶ。その存在を証明した段階であり、最小行列式や中心元の全方向に共通する閉じた公式は未計算である。次数1の4次jetを有限パラメータでの厳密な中心公式とは扱わない。

## 全次元の通常Kuznetsov成分と古典復元

**両次数・全n≥2で、構造対象付きの全Abel Artin変形の通常残余圏は、古典del Pezzo多様体の変形の残余圏として復元できる。** ここで通常Kuは `⟨O,O(1),…,O(n−2)⟩^perp` である。特殊ファイバーを固定した古典変形の同型類は一意で、Abel変形から古典変形への自然な形式retractionを得た。

| 次数 | 古典変形を固定した形式ファイバー | 次元と接空間 |
|---|---|---|
| 1 | n次元形式円板 | 次元・接空間次元ともn |
| 2 | `Gr(2,n+1)` のPlückerアフィン錐の頂点完備化 | 次元2n−1、接空間次元n(n+1)/2。n=2のみ滑らか、n=3は5次元二次錐 |

証明は、重み付きmatrix factorizationのsector計算、rotationのHochschild共役作用、weighted residueの完全対を用いた幾何KSの単射性、実際の同値双加群の持上げを組み合わせる。`HH¹(Ku)=0` であり、rotation固定のHH²はちょうど幾何変形である。余分なHH²はn=3のときだけ1次元存在する。n≠3では、compact generatorを持つsmooth properな通常Artin Morita変形は全て古典的であり、rotationの持上げも仮定しない。

可換零切断を含むfullな有限型DM開近傍では、通常次数付き表示の全O同値認識から例外blockと射影核を降下させる。同値核のモジュライにより、復元をétale局所的な古典族と相対Morita同値へ代数化できる。古典基底への局所射は平坦で、相対次元はn・2n−1。次数1および次数2曲面では滑らかである。次数1曲面の幾何化開では、IIIの全核認識により古典companionをstackへの大域射へ降下させた。全nでの同じ大域化と、一つの比較Morita核の貼合せは別問題である。

**nc-cubicとの接続は、余分な方向を排除する結果になった。** 三様体では両次数で `ker[HH²(Y)→HH²(Ku(Y))]=H⁰(Λ²T_Y)`、従って以前の課題κ_Yは恒等的に零である。次数1では `R³≃τ[1]` により被覆対合も全Abel Artin変形上で持ち上がる。nc-cubic v95の三重積の最大小行列式ideal `(λ)` と合わせ、その偶符号族のλ≠0方向は、このnc del Pezzo変形の通常Kuでは実現しない。λ=t^kの分岐弧も含み、比較同値に対合標識の保存を要求しない。

主証明は `kuznetsov_rotation_deformations.tex`・`kuznetsov_standard_relative.tex`。原稿の証明と独立AI点検まで行い、包括的新規性・人間による通読・形式証明器による検証は未了である。三様体の幾何KSの単射性自体は既知であり、新発見とは扱わない。

## 全次元の明示的な二次差とFermatの局所環

**両次数・全n≥2の多重巡回族で、通常Kuが復元する古典companionとshadowの差を具体的に計算した。** 活性三変数の式に独立な中央変数のm乗を加える族（m=6・4）では、`G=μ_m^(n−1)` の同変残余圏の奇数周期は `H¹(E)⊗I_m^(⊗(n−1))` となる。ここでEは活性AS正則代数の楕円point curve、I_mは正則表現から自明表現を除いた表現である。相対Hodge filtration・Gauss–Manin接続・特殊ファイバー標識を保って比較することで、`δ₂(π,π)=[det Hess_(x,y) f]/8≠0` を全次元で得る。

Fermat模型での全二次式は、次数1で `(15/2)ΣD_i²[x_i⁴y]`、次数2で `18Σp_ij²[x_i²x_j²]`。後者はPlücker錐上の式である。二次差の代数性と方向の射影化の固有性から、各n・両次数でFermat点を含む稠密開上の**全ての非零な可積分Poisson方向において二次差が非零**となる。

Kuとshadowを同時に固定するFermat点の標識付き形式変形について、次の環を高次項まで含めて決定した。

| 対象 | 厳密な局所環 | 長さ・Hilbert級数 |
|---|---|---|
| 次数1、全n≥2 | `C[[D₁,…,D_n]]/(D₁²,…,D_n²)` | 長さ `2^n`、`(1+t)^n` |
| 次数2、全n≥2 | `C[[p_ij]]/(I_(2,n+1), 各p_ij²)`。`I_(2,n+1)` はPlückerイデアル | 任意nのHilbert級数と長さを有限和で決定。n=2,3,4,5,6の長さは8,35,161,716,3151。n≥3の冪零指数はn+1 |

次数2では、平方を零にしたPlücker環のグラフ単項式について、長さ4以上のサイクル、三角形に接続する辺、二つの三角形の積を消す。これと有限対角群の指標から全高次項が平方イデアルに入り、二次成分とNakayamaの補題により厳密な環を得る。n≥3の最高非零通常次数はn、n=2の冪零指数は4である。さらに最高ウェイトを括弧のグラフで表し、葉を飾った道と三角形の消滅を使って、**任意nの全多重次数のHilbert関数と長さの有限和を証明した。** N=n+1≥6では最高次数N−1の次元は `N(N²−4N+5)/2`。三角形が生成するイデアルは次数 `3+floor((N−3)/2)` に非零socleを持つので、n≥5の固定環はlevelでない。N=3,…,7の全関係行列を有理数で消去し、一般式と一致することも確認した。N=7ではHilbert級数は `1+21t+175t²+735t³+1386t⁴+742t⁵+91t⁶`、長さ3151。一般式からのN=8の長さ13679は、独立消去を行った値とは区別する。これらの長さをPoisson比較の一般次数5・4や粗ファイバー長と混同しない。

**nc-cubicの古典Torelliは、次数1三様体の無標識Kuの不一致にも使える。** 明示族 `z²/2+y³/3+x⁴y+x⁶+u⁶+v⁶=0` では `δ₂=−65[x⁶]/4≠0` となる。companionとshadowの二次類はcと−2cで、有限自己同型群では同一視されない。相対companionの代数化と古典Isomの有限性により一般複素ファイバーで古典三様体が非同型となり、nc-cubic v95の三重積核による古典Torelliから、通常の無標識Kuも非同値となる。全nの大域TorelliやArtin基底上のTorelliを仮定した主張ではない。

証明は [多重巡回周期・全次元二次差](papers/sections/kuznetsov_multicyclic.tex) と [次数2のFermat全次元固定環](papers/sections/kuznetsov_fermat_plucker.tex)。本文の一般証明と独立AI点検、指標・Hessian恒等式・低次元Hilbert級数の有理数計算を区別する。全Hilbert関数と三角形socleの証明は [平方零Plücker環の一般公式](papers/sections/kuznetsov_plucker_hilbert.tex)、対応する厳密検算は [verify_kuznetsov_plucker_hilbert.py](computations/verify_kuznetsov_plucker_hilbert.py)。新checkerは既存の全関係消去を再利用し、二次transvectantによる独立な表現分解の検査も行う。

## 曲面のKuznetsov成分

**次数1・2曲面の相対smooth proper dg族では、残余圏が幾何的となるファイバーの集合は開であり、その上で実際のperfect核によるétale局所幾何化が存在する。** 任意の局所Noetherな複素基底を許し、相対対角のcompact性と相対proper性を仮定する。全KS同型で同値核のExt²障害を消し、HH¹=0で持上げの一意性を得る。[幾何的dg locus](papers/sections/kuznetsov_geometric_locus.tex) の `thm:ku-geometric-fibre-open` が正本である。ファイバーごとのsmooth proper性だけから相対仮定を省く主張ではない。

可換零切断全体を含む既存の非可換開近傍ではこの仮定を満たし、`Ku(Q)=O^perp` を古典曲面の残余圏として実現する。局所的な古典モジュライへの射は、次数1で相対次元2、次数2で相対次元3の滑らかな射となる。次数1の任意の許容Abel族への適用は、下記のArtin比較と全モジュライ内の開性によって別に証明する。

- `HH²(X)→HH²(Ku(X))` の核は `H⁰(−K_X)`、終域は `H¹(T_X)`（次元8・6）。これはKuznetsovの既知の定理の適用である。
- `P²` の8・7点でのblow-upを用いたtilting代数は、3本の共通の矢と各点での評価関係を持つ。通常Artin変形も点配置に戻るため、特殊ファイバー付き同値類関手 `Def_X≅Def_Ku^Mor` を得る。スカラー2自己同型まで消えたという主張ではない。
- 同値bimoduleのモジュライから、形式結果を実際のétale近傍の相対Morita同値へ代数化した。Lin–Rampazzo–Zhangの古典Torelliを入力として、対応曲面の同型類は一意であり、標準的な粗射 `rho_Ku:Mnc_geom→Mcl` が得られる。
- 一般の同じPoisson構造に属する5・4個の残余圏は、**全て相互に非同値**である。巡回対称族の内在的な楕円固定曲線、そのj不変量の非降下を示す厳密計算、S₅・S₄の二重推移性を組み合わせる。

`rho_Ku` と対称化中心からの `sh` は可換零切断と一次微分で一致するが、**一般には異なり、shadowはKuznetsov成分を保存しない。** 両次数の巡回対称族 `z²/2+f(x,y)+u^m=0`、`[x,y]=hz` で、二次差は `δ₂(π,π)=[det Hess_(x,y)(f)]/8≠0` となる。次数2のFermat模型では `18[x²y²]`、次数1の `z²/2+y³/3+x⁶+u⁶=0` では `(15/2)[x⁴y]` である。群同変化した残余圏の奇数周期から、point curveと復元曲面の楕円固定曲線の標識付き変形を同定する。

Fermatでは自己同型群の指標から全二次テンソルを決定した。さらに二次差の代数性とPoisson方向の射影束の固有性により、Fermat点を含む稠密開の古典曲面上で、**全ての非零Poisson方向について二次差が非零**となる。

この開集合では、**Kuとshadowを同時に固定する標識付き形式変形の局所環は、二次差の成分が生成する二次イデアルだけで完全に決まる。** 偶性とPoisson変数の個数が2・3であることを用い、四次以上の項がこのイデアルを変えないことを証明した。Fermat点では `C[p₁,…,p_(d+1)]/(p₁²,…,p_(d+1)²)` となり、長さは次数1で4、次数2で8。一般には二次差の階数に応じ、次数1の長さは3・4、次数2は4・5・6・8のいずれかである。これらは標識付き交わりの長さであり、Poisson比較の一般次数5・4や粗ファイバー長とは異なる。

全ての滑らかな古典点では、内在的対合 `S_Ku²[−3]`（次数2）・`S_Ku³[−5]`（次数1）の同変周期が残余圏の通常Artin変形を検出する。分岐曲線の種数は3・4であり、形式周期写像は次数2で6次元同士の同型、次数1で8次元から10次元への閉埋込みとなる。Lin–Rampazzo–Zhangの内在的対合とLandesmanの既知の周期微分公式に、相対HPと本稿の形式復元を組み合わせた帰結である。

**曲面では全係数・全Poisson方向のHessian公式を証明した。** 次数1の正規形 `F=z²/2+y³/3+Ay+B` では

`δ₂(D,D)=[2yD²B−2A D²A−(DA)²]/8 = H₁(D)`、

次数2の正規形 `F=z²/2+f(x₀,x₁,x₂)` では、`q=(p₁₂,−p₀₂,p₀₁)` として

`δ₂(P,P)=[qᵗ adj(Hess f)q]/8`。

いずれも関係次数のJacobian商における等式である。次数1の共変式の分類に現れる定数sは0と決まった。**一般曲面の同時固定環は `C[[ξ₁,…,ξ_(d+1)]]/(ξ₁,…,ξ_(d+1))²` で、長さは次数1で3、次数2で4。** Fermat曲面の長さ4・8とは異なる。

| 証明の段階 | 内容と確認範囲 |
|---|---|
| 境界への帰着 | 両次数の普遍Jacobian加群は反射的で、多項式延長を実曲面判別式の一般節点DVRに帰着。次数1のrank-drop余次元は8で、`Disc(4A³+9B²)=c Res(A,B)³ D₁` により楕円pencilの余分な境界を分離 |
| 極消滅 | 三点共線の相異なる7・8点のblow-upが一般節点を支配する。AKOの強例外列、弱del Pezzoの反標準消滅、有限perfectな逆Serre軌道から関係式を正則な格子上で回収。Jacobian像の飽和性により一次座標補正も正則となる |
| 次数1の係数の決定 | `p_i=[1:i:i³] (i=1,…,8)`、`Q=v₀²v₂−v₁³`、`μ=C+(h/6)Hess(Q)` の実際のKu固定代数で、関係次数6まで有理数上の積を計算。`δ₂=H₁≠0` かつ `R₁≠0` からs=0。22×23行列・核・Jacobian恒等式の証明書と独立stdlib checkerを保持 |

この延長証明は、弱特殊ファイバーのAbel heartやshadowの同時解消を仮定しない。根座標 `t=q²` の上でshadowをさらに解消するには別の障害があり、曲面変形の正則性とは区別する。全係数への一般証明と、一例で定数を決める有理数計算を組み合わせている。

次数1の `A=x³u−21u⁴, B=x⁶/60−7x³u³+42u⁶, D=∂x` は、**実際の二次差が非零方向で消える滑らかな例**となる。方向を `a∂x+b∂u` とすると、二次差は `ab U+b²V`、U,Vは独立であり、二次イデアルは `(ab,b²)` と正確に分かる。三次巡回対称性 `x↦ζx` により、補正を許した四次障害は一次元に入る。targetの代表元 `c₁x²u⁴+c₂x⁵u+c₃yx²u²` に対する汎関数 `Λ=2c₁−210c₂+21c₃` で四次残差を測れる。

**この例の四次障害は非零であり、厳密な同時固定環は `C[[a,b]]/(ab,b²,a⁴)`、長さ5と決定した。** Hilbert関数は(1,2,1,1)、socleは2次元で、非定数の形式固定曲線は存在しない。法123001で正確にD=∂xに対応する8点・三次式を構成し、実際の反標準orbitをh⁵まで計算した。二次までの非可換生成元正規化と低次gaugeの後、`−Λ(G₄)=30766≠0`を得た。固定した有理曲面へのHensel持上げと、三次類を消すp倍の横方向補正により、標数0の非消滅を証明した。有理数上の四次係数の閉式を決めたという意味ではない。

主結果は [四次障害と長さ5](papers/sections/kuznetsov_short_fourth.tex)。[入力と算術的持上げ](papers/sections/kuznetsov_short_blowdown.tex)、[一般の高次固定環](papers/sections/kuznetsov_null_higher.tex) を分けて記述した。独立checkerは [幾何入力](computations/verify_kuznetsov_short_blowdown.py) と [五段の核・四次gauge](computations/verify_kuznetsov_short_fourth.py)。全orbitの再生成とこれらの保存証明書の検算は別々に実行した。

**この一点を通る二次零方向のモジュライは横断節点であり、両分枝上の曲面族で長さ5が保たれる。** 方向をD=∂xに固定すると、二次零条件は一意な線型ベクトル場Vについて `V(A)=2B_xx, V(B)=−2AA_xx−A_x²` という12本の係数方程式になる。短い例の接空間は5次元、座標軌道は3次元で、横断sliceの完備局所環は `Q[[S,T]]/(S²+222T²)`。複素数上では二つの分枝が横断し、両分枝を `Q(√−222)` 上の実際の代数曲線族として構成した。実数上には座標変換を除いた非定数形式弧はないが、Artin接方向は存在する。μ₃対称性を保つ滑らかな零方向例は全て同じ座標軌道に入り、二つの新しい分枝はその対称性を破る。

rank 2の二次零incidence上では、四次商障害を有限型の標識付きétale chart上の正則な切断として構成できる。その二次像全体による商への像が非零となる開集合で、相対同時固定環は `R[[a,b]]/(ab,b²,a⁴)`、基底R上自由階数5となる。短い例の非零値により、この開集合は節点と両代数分枝の原点近傍を含む。従って横断節点上の相対環は `C[[ξ,υ,a,b]]/(ξυ,ab,b²,a⁴)`。古典曲面と零方向の族が動く結果であり、各曲面を固定した非定数NC同時固定曲線の存在ではない。残余μ₆の有効μ₃作用を忘れた粗零incidenceも節点となるが、この階数5を粗NCファイバー長へ読み替えない。[零incidenceと相対四次障害](papers/sections/kuznetsov_null_incidence.tex) に証明、[有理数checker](computations/verify_kuznetsov_null_node.py) に厳密な消去式を置く。

**滑らかな次数1曲面の二次零incidence全体は、一つの幾何的成分である。** 係数模型Nは幾何的に整な4次元局所完全交叉で、方向保存群Hによる商stackは1次元となる。重み(1,2,2,3)のsliceを消去すると、resultantは曲面が特異になる因子C=(c+4pv)²+1600v³と、重み23・47項の主因子Pに分かれる。c=1でのPの部分次数は17と10で、法71の10次既約性証明書から絶対既約性を証明した。sliceはC≠0上でP=0へ有限双有理となる。座標sliceの補集合rK=0は、全て滑らかで二次階数2を持つ11個のH軌道に尽き、別の大域成分はない。従って短い例の二分枝は同じ大域成分上の節点の枝であり、**標識付き相対長さ5は全二次零incidenceの稠密開で成立する。** 正規化と種数は次の模型で決定した。四次障害の零点は未決定である。この大域整性とは別に、方向忘却と古典の還元群商から実際の粗曲線も構成した。全NCモジュライの成分数は未決定である。[大域曲線と補集合の証明](papers/sections/kuznetsov_null_global.tex)、[主因子の厳密checker](computations/verify_kuznetsov_null_global.py)、[補集合の厳密checker](computations/verify_kuznetsov_null_boundary.py) を参照。

**二次零曲線の正規化は種数9であり、零方向は曲面から一意に復元できる。** 全零incidenceで実二次差の階数は2となり、射影零方向を忘れる写像はスキームとして閉埋込みである。像は12次元Weierstrass係数空間内の幾何的に整な5次元局所完全交叉（余次元7）。商関数体は六つの通常二重点を持つ平面7次曲線で表され、重み付き射影空間P(1,1,1,2)内に三式で正規化を明示した。導手、9個の正則微分の基底、弱三次曲面上の一節点を持つ(3,3)完全交叉模型も得た。従来のc=1切片は15点で分岐する巡回3重被覆で、その種数は40である。長さ5を外れ得る曲面は有限個の幾何学的同型類に限られ、残る核心は四次障害の二次像全体による商への像の零点である。実際の粗モジュライは古典アフィン粗空間内の閉な整曲線で、特異点は短い例の通常節点一つだけである。その正規化は種数9曲線から明示した13点を除いた開集合となる。節点の二原像を貼り合わせた射影完備化の算術種数は10。r=1表示のC=0因子は次数23・支持15点を持つが、r=0の滑らかな二軌道に対応する2点は実モジュライに含める。[内在性・実粗曲線・境界](papers/sections/kuznetsov_null_curve.tex)に証明を置く。

**残る四次問題は、粗曲線上の有限有効Cartier因子として定式化できる。** 値を取る階数6の束自体は安定化群の非自明な表現を持つため、同変格子を保って計算する。μ4三点では四次障害空間は3次元で、非零なら長さ5、長さ6はなく、偶数長は8,12,…に限られる。係数に多項式的な四次候補は八代表元・二Jacobian関係から六次元となる。指定した巡回族とその活性方向での値を固定すると、残る五次元空間は三つのμ4点での同時評価により単射に検出される。一方、短い例の実四次値を加えても、各μ4点の三成分を任意に変える四次候補が残る。実四次差の全係数への多項式延長は未証明であり、この条件付き較正と実NC計算を区別する。[多項式候補と三点較正](papers/sections/kuznetsov_null_higher.tex)を参照。零因子の支持・位数は未決定。

**μ4対称性を持つ三つの曲面すべてで、実四次障害は非零、厳密固定環の長さは5である。** `P₃(t)=3t³+944t²+143600t+4400000` の根 `t≡220 mod269` に対し、F₂₆₉[w]/(w²−2)上で八本の非交叉例外曲線と28本の直線曲線、八点blow-down、反標準生成元、Poisson尺度 `Q=Q_u/(258+155w)` を固定した。関係次数6までの全orbitと全鎖写像、生成元のh²正規化、22×23の五段対称化核を実計算し、独立な可換gaugeで四次商障害の三成分 `−Λ(G₄)=(166,45,134)≠0 mod269` を得た。Jacobian商・二次像の飽和性を単元minorで確かめ、三次残差を許す抽出補題により標数0へ移す。P₃の既約性とGalois共役から三点全ての固定環は `C[[a,b]]/(ab,b²,a⁴)` となり、四次零因子はこれらを含まない。この剰余ベクトルを三点の標数0での値の閉式とは扱わない。[幾何入力](papers/sections/kuznetsov_mu4_blowdown.tex)、[四次非消滅の証明](papers/sections/kuznetsov_mu4_fourth.tex)、[独立checker](computations/verify_kuznetsov_mu4_fourth.py)を参照。

**有限の幾何学的Poisson対称性による奇数周期には、明確な検出限界がある。** 滑らかな反標準零因子Eを持つ有限Poisson群Gは、中心巡回群KとE[d]の部分群Hによる拡大となる。EとG作用を固定する族では、残余圏の奇数同変周期はH¹(E)の |K|−1 個のコピーで一定である。次数1の古典変形 `F+tR₁(D)=0` はこの周期では検出できず、非零の変形類なら内在的Bertini周期は検出する。群の取り方を増やすだけでは残存係数sは決まらない。

**次数1曲面のKu固定形式ファイバーは、反標準基点p₀における曲面X自身の完成としても表示できる。** `N_p=S_Ku⁻¹(I_p)[2]` と標準8×8 MFの内部シフト(2)を同定した。貼合せ圏のSerre関手をevaluation coneで記述し、関係次数6までの実orbitを六対象 `N,S_Ku N,…,S_Ku⁵N` のdg Hom・合成とSerre作用へ還元した。基点でこの六対象と例外対象の全Hom cohomologyは計113次元だが、113次元のstrict dg模型を構成したという意味ではない。単純な内部shiftのorbitはHilbert関数が一致せず、貼合せconeを省略できない。点chartのPoisson一次項、楕円対数とHesse行列の余核線束を明示したが、右Ku貼合せの尺度比較と実MF乗法は未完成である。[内在的貼合せ模型](papers/sections/kuznetsov_intrinsic_point_gluing.tex)を参照。

曲面の古典companionと反標準曲線上の線束による貼合せは、Rainsの [Theorem 4.30](https://arxiv.org/abs/1907.11301v1)、統合原稿の [Theorem 11.31](https://arxiv.org/abs/2504.16187v1) の既知の構図である。本稿では全Artin比較、全nの通常block、指定shadowとの二次・四次差を区別して扱う。具体的な点模型・有限cone・較正の包括的新規性は未確認である。

点模型は特異な反標準曲線にも延びる。全ての反標準曲線Eは整なGorenstein種数1曲線で、p₀はその滑らかな点であり、p≠p₀では `N_p=i_*(I_(p/E)⊗O_E(p₀))` となる。各Eの次数0・階数1・捩れなし層はこの形に一意に書け、自明層は射影後に共通のN_(p₀)となる。Abel対応自体はAltman–Kleiman (1980), Example 8.9(iii)の既知結果である。**固定した曲面の相対compactified Picardについては、右射影を基点blow-upの収縮へ同定した。** `p↦N_p` は固定Kuの単純対象モジュライへの開埋込みで、その開gerbeは `X×B G_m` となる。`S=Bl_(p₀)X`、例外断面E₀、相対Abel層Aについて、左右射影は `j!i_*A ≅ j*i_*A⊗O_S(−E₀)` で結ばれる。右射影族は `N⊗pr₂*L⁻¹` のSへの引戻しであり、任意の非被約基底変更にも両立する。[開モジュライと相対Abel縮約](papers/sections/kuznetsov_gluing_abel_blowdown.tex) に証明を置く。曲面全域でのAbel実現は下記の三次障害により否定される。固定Xの点模型の全自己同値商は下記で構成する。次数1で実核によるétale局所幾何化がある残余圏の古典companionは、下記の全核認識により大域降下する。全nc族の局所幾何化は別問題である。

**古典曲面も動かす相対版では、任意の非被約基底に対して普遍族とAbel右射影を構成した。** `f:X→T`、`L=ω_(X/T)⁻¹`、`V=f_*L`、反標準pencilの基点断面zに対し、自然な同型 `det V≅z*L` がある。未正規化の点族は基点で `N_z≅j!O⊗f*(det V)` となるため、パラメータ側で `N^can=N⊗pr₂*L⁻¹` と正規化する。この族は相対単純対象モジュライの開gerbeを中立化し、相対blow-up `b:S=Bl_zX→X` 上のAbel族Aについて `j!i_*A≅b*N^can` が任意の基底変更と両立する。随伴射そのものの同型性を証明しているので、幾何点での一致だけを非被約基底へ延ばしてはいない。古典族の全同型に関する自然性から、古典モジュライstack上へ降下する。[動く古典族・正規化・相対Abel縮約](papers/sections/kuznetsov_gluing_relative.tex) に証明を置く。この自然性と下記の動く全核認識を組み合わせ、実核で局所幾何化された次数1残余圏の古典companionも大域降下する。

**点gluingは、基点を含むZariski開集合上の実際の非可換del Pezzo族となる。** 点族Nから全X上にsmooth properな三角dg族C_Xを構成し、既存のétale古典companionの実ファイバーから全射étale比較S→U⊂Xと実Morita核を得た。O保存Morita同値は反標準軌道が生成する標準aisleを保つため、Abel同値に制限される。heart制限からの導来延長のcoherentな一意性を用いると、Abel族とperfect核がUへ降下し、KuはK_Uに相対的に同定される。基点の完成は既知のKu固定形式ファイバーに一致する。[代数的貼合せ族と実Abel実現](papers/sections/kuznetsov_gluing_nc_chart.tex) に完全な証明を置く。

実現が存在する全Zariski開の合併 `U_X^Ab` では、heartは相対Ind圏と例外対象eから一意に決まる。**全ての滑らかな複素次数1曲面で `U_X^Ab=U₀=X\|Z|` と決定した。** 反標準pencilの臨界スキームZは長さ12で、節点数と尖点数は `n_node+2n_cusp=12` を満たす。支持は6〜12点であり、各p∈Zでは三次軌道のH⁻¹が正確に2次元、H⁰が9次元となる。非臨界点の三次軌道はH⁰の7次元だけである。この負Extが臨界点を排除し、下記の相対section復元が残る開全体を実現する。

**二次積は、臨界スキームの重複度まで復元する。** 全XでB₁=T_X、B₂は階数4の束であり、対称二次積について `0→Sym²T_X→B₂→I_Z⊗L³⊗(det H⁰(L))⁻¹→0` がある。その3×3小行列式はI_Zを生成する。節点の長さ1と尖点の長さ2を区別でき、B₂のChern数はc₁=6L、c₂=67となる。[二次積と臨界スキーム](papers/sections/kuznetsov_gluing_boundary.tex) に証明を置く。

**固定した滑らかな複素曲面X上では、三次複体自身は階数7のtorsion-free層であり、Fitt₈(B₃)=I_Z、Fitt₇(B₃)⊆I_Z²である。** 臨界局所環Rでは `0→R²→R⁹→B₃→0` という最小自由解消を持ち、負Extは導来ファイバーのTor₁として現れる。相対層のH⁻¹は零である。実Serre coneの単位消去後に残るbI−aMと、非被約臨界スキーム上の二次重なりを用いる。[三次軌道の完全計算](papers/sections/kuznetsov_gluing_cubic.tex) の `cor:ku-cubic-relative-first-fitting` は任意locally Noetherian複素基底の曲面族でもH⁰三次軌道のFitting等式・包含を与え、断面と任意の通常基底変更に両立する。一般基底の負cohomology消滅は含めない。

**節点の実三次層は四つの局所型に限られる。** 完備局所環R=C[[s,t]]の適切な座標で `J=Fitt₇(B₃)=(st,s^r,t^r)`、**r∈{2,3}** となる。可視blockの異なる固有値とBertini対合による同変性に加え、実際の回転核T³≃β*[1]から得る第三行を使い、`(st,s³,t³)⊆J` を証明した。completed moduleは各rについて `R⁶⊕J` または `R⁵⊕(s,t^(r−1))⊕(s^(r−1),t)` の二型で、合計四候補である。二重双対との差の長さはそれぞれ2r−1、2r−2、第二Fittingスキームの局所長は3または5となる。実際のrと二型の選択は未決定であり、抽象的に許される四模型の全てが実点貼合せで現れるとは主張しない。正本は `thm:ku-cubic-node-exponent-two-or-three` と `cor:ku-cubic-node-four-types`。

**尖点の第二Fitting idealは五つの候補に限られる。** 局所座標でI=(x²,y)、β(x,y)=(x,−y)とする。非被約臨界スキーム上の実導手計算から、可視blockの係数cはc≡κx mod I（κ≠0）を満たす。実表示の生成元a₀,b₀はa₀/yが単元、(a₀,b₀)=Iとなり、`K=(b₀²−ca₀²,a₀²y,a₀b₀y)` に対してJは `I²`、`K+(a₀b₀,b₀²)`、`K+(b₀²,ca₀b₀)`、`K+(ca₀b₀)`、`K` のいずれかである。これらを順にJ_d（d=0,…,4）と書くと、局所長は6+d、第一blow-up上の残余Δは `Spec C[τ]/(τ^d)` となる。実際のdは、次の十二表示からどれが選ばれるかに依存する。`thm:ku-cubic-cusp-five-fitting-ideals` に証明を置く。

**尖点のcompleted moduleは、選んだ実係数に関して十二の表示候補を持つ。** R=C[[a,c]]、β(a)=−a、β(c)=c、b=c²u(c)+a²v(c,a²)（uは単元）とする。共通三行の行空間を `P₃=R(b,−a)+R(−ac,b)+R(−a²,0)` とすると、`M=IR²/P₃` はU=ae₁とV=be₁=ae₂で生成される長さ6の加群である。Uは反不変、Vは不変なので、残る実行空間は `P/P₃=c^r C[[c]]U⊕c^s C[[c]]V`、`0≤r≤4, 0≤s≤2, r≤s+2` の十二組に限られる。三行に(c^r a,0)、(c^s b,0)を加えた5×2行列をD_(r,s)とすると、`B₃≃R⁴⊕coker D_(r,s)`。Fittingの添字は `d=min{2r,2s+1,4}`、二重双対の欠損長は4+r+sで、この二つの長さの組が全十二候補を区別する。実η成分の二つのc進最小位数r,sの計算が残る。これは固定した実表示a,b,cに関する分類であり、異なる実係数の高次項の普遍的除去や、全候補の幾何学的実現は主張しない。正本は `thm:ku-cubic-cusp-twelve-modules` と `eq:ku-cubic-cusp-twelve-presentations`。

**全三次非局所自由スキームの長さは36以上60以下である。** r=3の節点数をk、各尖点の上の整数をd_pとすれば、正確に `length(O_X/J)=36+2k+Σ_p d_p≤60` となる。節点数+2×尖点数=12を使う帰結であり、端点や各候補の実現を証明したものではない。正本は `cor:ku-cubic-global-length-sixty`。

**臨界idealのblow-up後には、二指数の差を測る有限残余スキームΔが現れる。** I=I_Z、Y=Bl_I X、I O_Y=O_Y(−E)とすると、三次層のstrict transformのFitt₇は `𝔡=J O_Y⊗O_Y(2E)` であり、Δ=V(𝔡)が残る非局所自由部分を表す。節点ではΔは空または二つの被約点となり、尖点では唯一のA₁特異点に支持する長さd≤4のcurvilinearスキームとなる。Δをさらにblow-upすると層は局所自由になり、Grassmann graphの閉包はBl_J Xという普遍的な局所自由化を与える。これは三次cohomology層についての操作で、graded積・Morita同値・許容Abel充填を与えるものではない。

固定Xでは **`J=I² ⇔ Δ=∅ ⇔ 全臨界DVR弧でa=b ⇔ length(O_X/J)=36`** が成立する。四条件のいずれかが実際に成り立つことはまだ証明していない。`prop:ku-cubic-second-fitting-linear-criterion` により、I/mIの実一次行列を節点の二方向・尖点の一方向で検査すればJ=I²を判定できる。証明はIII `thm:ku-cubic-critical-blowup`、`prop:ku-cubic-residual-flattening`、`prop:ku-cubic-equivalent-balanced-conditions` に置く。

**非臨界点では、全ての正次数のACM消滅と、各ファイバー環の左右強Noether性が成立する。** 可逆なq=O_E(p₀−p)に対するRainsの非可換有理曲面heartを、eを構造対象に保つ同値で本稿のC_pへ移す。整反標準曲線のnef性から全次数のExt消滅を得るので、この点貼合せ族の全次数集中locusは `⋂_(m≥0)V_m=V₃=X\Z` と決定できる。中央な次数1の正則元による商は曲線のTHCRとなり、各B(p)は任意の可換Noether係数拡大後も左右Noetherである。[非臨界点のheart・消滅・反標準環](papers/sections/kuznetsov_gluing_noncritical.tex) を参照。

**全非臨界開で、生成次数3以下・関係次数8以下の相対有限表示がある。** 生成束をB₁⊕B₂⊕B₃とすると、自由代数からBへのkernelは次数8以下の関係束で生成される。各関係束は有限局所自由で、この表示は非Noether・非被約基底を含む任意の基底変更と両立する。証明は曲線の次数2のpencil列、評価核の消滅、右syzygyから両側関係への帰納による。[一様な有限表示](papers/sections/kuznetsov_gluing_presentation.tex) を参照。関係次数8は十分上界であり、最小値とは主張しない。相対Noether性は別問題である。

**七つの軌道対象 `e,σe,…,σ⁶e` はcompactかつstrongな生成系である。** 反標準divisorによる完全局所化とInd上のSerre双対を使い、unbounded対象まで検出する。その後、smooth proper性によりcompact圏のstrong生成を得る。[七対象による生成](papers/sections/kuznetsov_gluing_generation.tex) に証明を置く。

**各非臨界複素点では、右section環から構造対象付きの導来圏と豊富なheartを復元した。** 固定した `p∈U₀(C)` に対し `R=B(p)^op` と置くと、実際のsection関手が `C_p≃Dᵇ(qgr_r R)` を与え、eは構造対象O、σは次数シフト(1)に対応する。`qgr_r R` は右R加群のtails圏であり、Noetherなheart、豊富対 `(O,(1))`、大域的homological dimension 2を持つ。Bの積は従来の規約を保ち、右section環には反対環を使う。[右section環からの導来復元](papers/sections/kuznetsov_gluing_section_reconstruction.tex) の `thm:ku-noncritical-section-reconstruction` に証明を置く。全正次数ACM・中央THCR商・強Noether性・七対象生成を入力とし、商曲線の随伴単位による実Ext²比較とsmooth対角による本質的全射を含め、主要論証を別担当のAIが点検した。既存入力全体の再検証、形式証明器による検証、包括的新規性の確定ではなく、この結果のための新たな数値計算は行っていない。

**指定したRains heartの反標準豊富性には、実際の反例がある。** 滑らかな平面三次曲線上の八点からXを作り、非torsionな `q=O_E(x₇−x₈)` を選ぶと、対応する非臨界点pでθ固定な球面層Mが存在し、元の構造対象についてχ(e,M)=−1となる。非零の拡張類が全ての反標準移動後も残るため、そのheartのample条件は失敗する。pは古典的な(-1)曲線の上にある。[根対象・制限行列式・heartの限界](papers/sections/kuznetsov_gluing_root_hearts.tex) を参照。同じ標識付き導来圏には上のsection復元による別の豊富なheartがあり、根対象が二つのheartで同じcohomological次数にあるとは限らないため、両結果は両立する。既知のRains・Keelerの入力と本稿の比較を区別する。

**固定点の係数拡大・全通常Artin変形・動く環族のNoether性を証明した。** [固定点の任意Noether係数拡大](papers/sections/kuznetsov_gluing_base_change.tex) は `Ind(C_p)⊗D(A)≃D(QGr_r(R_p⊗A))` を与え、各非臨界複素点がモジュライMの全条件を満たすことを確認する。[全通常Artin変形のsection復元](papers/sections/kuznetsov_gluing_artin_section.tex) は、任意のsmooth properなO-marked Morita変形を許容Abel族として実現し、その後の任意Noether係数変更にも両立する。従って許容Abel変形・全Morita変形・点付き古典変形の通常Artin同型類は一致し、形式空間は滑らかな十次元である。任意のflat Grothendieck圏変形全体との分類とは区別する。

[相対中央曲線商と普遍Noether性](papers/sections/kuznetsov_gluing_relative_noether.tex) では、実際の相対制限関手、Hodge線を持つCartier変換、graph核からの曲線自己同型を構成する。これにより、任意Noether基底 `Spec A→U₀` で動く軌道環 `B_A` と `B_A^op⊗_A B_A` は左右Noetherとなる。固定環の係数拡大だけの主張ではない。

**動く非臨界開で、任意Noether基底の相対χと有限コホモロジーを証明した。** `Spec A→U₀` と右section環 `R_A=B_A^op` に対し、torsion関手とsection関手の導来次元はそれぞれ `cd Γ≤3`、`cd ω≤2` である。有限生成graded加群の局所コホモロジーは各内部次数で有限A加群、全cohomological次数に共通の内部次数上界を持つ。これから左右の相対χ、coherent tailsの有限コホモロジーとSerre消滅、相対豊富対、全twistによるunbounded compact生成を導く。[相対局所コホモロジーと豊富性](papers/sections/kuznetsov_gluing_relative_cohomology.tex) は中央曲線商と局所化を使う直接証明であり、体上のdualizing定理を一般基底へ流用していない。

**実際のsection関手は全U₀上で相対導来同値を与え、最大Abel実現開はU₀に一致する。** 任意の可換Noether環Aと `Spec A→U₀` について、`F_A=π_AΓ_A` が `Ind(C_A)≃D(QGr_r R_A)` とcompact部分の同値を誘導し、構造対象・反標準シフトを保つ。有限窓の実際のdg代数比較からperfect Morita核を得て、任意の非平坦な導来基底変更とcoherenceにも両立する。tails heartと核を降下すると、全U₀上にモジュライMの条件を満たすAbel族が得られる。[相対section復元と最大Abel実現開](papers/sections/kuznetsov_gluing_relative_section.tex) の `thm:ku-relative-section-reconstruction`、`cor:ku-relative-admissible-abel`、`thm:ku-maximal-abel-noncritical` に証明を置く。一般の非正則Aでcompact部分と有界coherent導来圏を同一視せず、この一致とhomological dimension 2は幾何学的ファイバーで証明する。この節では固定した滑らかな複素曲面X上の動く点族を扱い、Xも動く一般基底への拡張は下記の相対定理で与える。古典companionそのものの降下は、実核による局所幾何化を仮定して下記で証明する。

**点貼合せ圏の全通常Morita変形は、任意の点pで点付き古典曲面(X,p)の変形に一致する。** 例外対象eは一意な同型類で持ち上がり、残余圏の全Artin古典復元と相対点開埋込みから全変形を回収する。形式空間は10次元で滑らかであり、`0→T_pX→HH²(C_p)→H¹(T_X)→0`、`HH⁰=C`、他次数は零となる。Abel実現開への所属を仮定しない。未切断の高次群oidではなく、特殊ファイバーを標識した通常Artin同型類関手の定理である。[全点の変形](papers/sections/kuznetsov_gluing_deformations.tex) に証明を置く。

**点開部分を保つMorita同値を、古典曲面族の同型と基底線束で認識した。** 局所Noether基底Tでは `Eq_T^pt(K_X,K_Y)≃Isom_T(X,Y)×Pic(T)`（Picは線束群oid）であり、基点対象j!Oの同型を標識すると線束因子が消える。体上の点開部分の安定化群はAut(X)で、最大Abel実現開はBertini対合を含む古典自己同型で保たれる。任意のMorita同値が点開部分を保つとは仮定しない。[同値の認識](papers/sections/kuznetsov_gluing_point_equivalences.tex) に証明を置く。

**残余Euler格子の全整数等長群は `W(E₈)×C₆` であり、任意の自己同値が点数値類を送る先は六類である。** `K₀(K)=K_num(K)≅E₈⊥Z²` と分解し、後半のEuler行列は `[[-1,0],[-1,-1]]` となる。rotation `T=S_K⁻¹[2]` はE₈上で恒等、Z²上で `[[0,-1],[1,1]]` として作用する。従って任意のenhanced自己同値Φには、一意なk mod 6で `[T⁻ᵏΦ(N_p)]=[N_p]` となる正規化がある。全自己同値の分類から得る実際の数値像はAut(X)|E₈×C₆であり、格子の全等長群と区別する。[整数Euler格子と数値作用](papers/sections/kuznetsov_gluing_numerical_actions.tex) に直接証明を置く。

**全残余自己同値は一意に `f_*T^m` と書け、群は `Aut(X)×Z` である。** 固定した滑らかな複素次数1曲面を扱う。C₆による数値正規化後にKuleshov–Orlovの例外対象分類を適用し、8本の例外曲線と2本の直線束の像を決定する。Ext次数がshiftを揃え、29次元tilting代数の評価積が平面の8点配置を復元する。残る代数自己同型はinnerとなり、実際のenhanced関手同型を得る。数値作用のkernelは `〈[2]〉`。O標識付き点貼合せ `(C_p,e_p)` と `(C_q,e_q)` は、`q=f(p)` を満たす古典自己同型がある場合に限り同値である。p,q∈U₀ではsection heartのO保存Abel同値にも同じ分類が成立する。[全自己同値と点貼合せの分類](papers/sections/kuznetsov_gluing_full_autoequivalences.tex)。

回転chart `U_m=T^mU` は互いに素で、`T^a[b]U=U_(a+3b)`、shiftの軌道は三種類となる。任意の自己同値によるUの像は正確にこの整数族である。[回転chart](papers/sections/kuznetsov_gluing_rotation_charts.tex) の普遍族・gerbe・cocycle比較と、下記の全相対核の認識により、非被約基底上でもchartの作用は整数mの平行移動として記述される。

**全相対自己同値を、基底線束と2射を保持して認識した。** 固定Xの全相対perfect Morita自己同値は、任意の局所NoetherなC基底S上で、局所定数な(f,m)∈Aut(X)×Zと基底線束Hから `f_*T^m(-)⊗H` と一意に認識される。Pic(S)は線束と同型の群oidであり、群stackは `underline(Aut(X)×Z)×B G_m` となる。通常のスカラー剛性化をC上で先に同定するため、Sの被約性・正則性・有限型性は不要である。O標識付き点貼合せの相対同値群oidはq=fpを満たすfの離散群oidとなり、これらの局所模型をstack化すると `[X/Aut(X)]`、許容Abel部分は `[U₀/Aut(X)]` となる。 [全相対自己同値と点貼合せの商](papers/sections/kuznetsov_gluing_relative_autoequivalences.tex) に証明を置く。一般の剛性原理はToën–Vaquiéの既知の代数性定理への適用であり、明示的な離散群とcoherentな標準核を組み合わせる。導来自己同値stackのétale性や、全NCモジュライの被覆は主張しない。

**曲面自体も動く非臨界族の、実際のAbel実現を構成した。** 任意のNoether C-代数A上の滑らかな次数1族X/Aと非臨界断面pに対し、正規化した点貼合せの右section環から `πΓ:Ind(C_(X,p))≃D(QGr_r R)` を得る。compact部分のperfect Morita核、構造対象・反標準shift、任意の非平坦な通常Noether基底変更との導来比較を保つ。基点近傍はIIの実Abel atlasから作り、残りは正規化Abel線束による実restrictionとHodge線付き中央曲線商を用いる。中央性は滑らかな有限型普遍基底で証明してから一般基底へ引き戻す。局所Noether基底へのheart降下と臨界点の負Ext障害を合わせると、許容Abelな局所点模型のstackは、古典モジュライ上の普遍非臨界開に等しい。[相対幾何と普遍Noether性](papers/sections/kuznetsov_gluing_moving_abel_geometry.tex)、[section復元と最大Abel部分](papers/sections/kuznetsov_gluing_moving_abel.tex) に証明を置く。全非可換圏が点模型であるとは主張しない。

**曲面自体も動く族の全Morita同値を認識した。** 任意の局所NoetherなC基底Sとsmooth properな次数1族X/S,Y/Sに対し、全同値核のstackは `Isom_S(X,Y)×underline Z×B G_m` であり、実際のS同型f、局所定数な整数m、基底線束Hによる `f_*T_X^m⊗H` が全ての核と自然同型を与える。動く族ではfを局所定数とは扱わない。非qc Sも許し、perfect性は基底上局所的な意味とする。Isom空間や核空間のS上の平坦性を仮定せず、任意の非平坦な通常の基底変更と核の合成に両立する。[動く曲面族の全核・点付きstack・companion](papers/sections/kuznetsov_gluing_moving_equivalences.tex) の `thm:ku-moving-full-equivalences` が証明の正本である。

証明では、相対単純対象モジュライ内の二つのproperな点開部分の一致条件を、閉補集合のproper像を除く開部分として構成する。この開は任意の基底変更と両立する。各整数mについて古典Isomを核のrigidificationの開部分へ同定し、有限型Hilbert普遍族上の複素点の分類とJacobson性で全体を覆った後、任意のSへ引き戻す。S自身の閉C点での検出や、HH¹消滅からの平坦性を仮定していない。一般の核モジュライはToën–Vaquiéの既知理論を使い、複素点の二曲面間の認識はKOの例外対象分類と実際の配置代数による。

**局所的なO標識付き点貼合せのstackは、古典モジュライ上の普遍点付き曲面そのものである。** `thm:ku-moving-point-gluing-groupoid` は相対同値群oidを `q=f∘p` を満たす古典同型fの離散群oidへ同定する。整数mは零、線束Hは標識によって自明化される。`cor:ku-moving-pointed-gluing-stack` はétale・fppf局所点模型のstackを普遍曲面 `𝓧→𝓓_(2,1)` と認識する。固定X₀のresidual gerbe `B Aut(X₀)` 上の引戻しは `[X₀/Aut(X₀)]` であり、特定の曲面との同定も保持する `Spec C→𝓓_(2,1)` の2-fiberはX₀自身である。

**次数1の幾何化開では、古典companionがstackへの大域射として降下する。** `thm:ku-degree-one-companion-descent` は、残余圏がétale局所で実際の相対perfect核によりK_Xへ同定されることを仮定する。重なりの全核から一意な古典同型を取り出すと実際のcocycleが得られ、反標準束を伴う有効降下により `ρ_Ku:𝔘^geom_(2,1)→𝓓_(2,1)` が定まる。可換零切断では恒等で、既存の粗射に一致する。一方、大域比較核には遷移 `T^{m_ij}⊗H_ij` と線束の三重交叉上のcoherenceが残り、その自明化条件は次の障害定理で判定する。全nc族の局所幾何化・被覆・成分数はこの定理に含まれない。

**大域比較核の存在は、二つの障害の消滅で判定できる。** 古典companion X/Sを同定した、既に存在する局所幾何的な残余圏Aに対し、`a(A/X)∈H¹_et(S,Z)` と `b(A/X)∈H²_et(S,G_m)` を構成した。大域perfect Morita核 `A≃K_X` の存在はa=b=0と必要十分である。aは整数回転のtorsor、bは三重交叉の結合則を含む線束gerbeである。正規な局所Noether基底ではa=0となるが、非正規二-gonには非自明な整数torsorがある。大域核が存在するとき、その選択全体は一つの核を基準に `H⁰(S,Z)×Pic(S)`、自然自己同型は `Γ(S,O_S^×)` で記述できる。[比較核の障害](papers/sections/kuznetsov_gluing_kernel_obstruction.tex)。任意の抽象的障害対を許容Abel族が実現するという主張や、H²のtorsion性は含まない。

**大域貼合せ対象の自己Euler数もgerbe障害を零化する。** 大域perfect対象Nの局所比較像の階数r・反標準次数dと自己Euler数εに対し、整数障害a=0なら `gcd(r,d,ε)b=0` である。基点断面zに沿う `det Lz*N_i` で `det N_i` を正規化してX上の線束Dを降下し、`det Rf_*(N_i⊗D)` の重みをRiemann–Rochで計算する。ε=−1ならweight一の線を明示でき、数値対の原始性を要しない。許容Abel族では一次軌道が階数二・次数零なので、一般Serre coneからN=j^!eの自己Ext次元は(1,2,0)、ε=−1となる。さらに、単純で負自己Extと二次自己Extが消える対象の滑らかなモジュライを回転で割り、その準分離性を有限振幅から確認すると、Brochardの整数torsor消滅によってa=0となる。従って、**既に実核で局所幾何化された許容Abel族の残余圏には、任意locally Noetherian基底上で大域perfect比較核が存在する。** `thm:ku-global-object-euler-gerbe-bound`、`prop:ku-unobstructed-object-integer-obstruction`、`cor:ku-admissible-global-kernel` に証明を置く。一般対象に共通非零数値型のflat層shift表示があればa=0である。一方、点数値類と自己Euler−1だけを持つperfect対象では、二-gon上にa≠0の実圏族を構成した。その対象はnodeで非単純かつ負自己Extを持つので許容Abel族ではない。全Mがこの幾何的開で覆われるかは未証明であり、一般の圏のbをtorsionに制限する主張ではない。

**点idealと同じ数値類・自己Extを持つ非点対象も存在する。** (−1)曲線Eの縮約π:X→Yと縮約点qから、`F_E=Lπ*I_q` を得る。非零torsion O_E(−1)を持つため点idealではないが、単純性とExt次元(1,2,0)は一致する。XとYの普遍点族から部分的に重なる開chartと異なるDVR特殊化を構成し、単純対象モジュライの非分離性を示す。[縮約模型と非分離性](papers/sections/kuznetsov_gluing_nonpoint_models.tex)。この現象は、自己同値による点chartの軌道分類と両立する。

**許容Abel条件は、貼合せ対象の数値類を点の六回転類へ限定する。** `thm:ku-abel-numerical-point-orbit` は層表示を仮定しない。Euler格子で[N]=(α,r,d)∈E₈⊥Z²とすると、一次軌道から自己Euler数−1、二次Serre coneから `χ(B₂)=4−||α||²` を得る。Abel条件のχ(B₂)=4によりα=0となり、`r²+rd+d²=1` が従う。六つの整数解は点数値類のT軌道であり、gcd(r,d)=1も得る。この数値判定に下記のH⁻¹B₂消滅を合わせると、一般複体の点型まで認識できる。

**階数一の層では候補を完全に分類し、二次・三次軌道で点型とAbel実現を判定できる。** 単純で非輪状なcoherent層Fでrank F=1、c₁(F)=0のものは、I_pまたはF_Eに限られる。自己Extの形は仮定せず、分類から従う。分類自体は任意次数のsmooth complex del Pezzo曲面で成立する。次数一でN=T Fと置くと、`H⁻²B₂(N)=0` はF=I_pと同値で、さらに `H⁻¹B₃(N)=0` を加えるとp∈U₀、従ってO標識付き許容Abel実現と同値となる。点chartと全縮約chartの和Vは、この逆回転後の階数一層条件を満たす範囲全体に等しい。相対的には導来幾何ファイバーで検査し、開埋込みとgerbeの中立化から、非被約基底も含めて点族を基底線束の捻りまで回収する。証明は [層分類と有限軌道認識](papers/sections/kuznetsov_gluing_nonpoint_models.tex) の `thm:ku-simple-acyclic-rankone-classification`、`cor:ku-rankone-second-orbit-recognition`、`cor:ku-rankone-relative-finite-orbit-test`。幾何的残余圏を持つ一般の許容Abel対象への層正規化は、下記の二次認識から従う。

**単回mutationと全次数のcohomology認識。** 例外A∈K、χ(A,I_p)=0についてL_A I_pが単純ならI_pまたは縮約層F_Eである。一般のn+e≤3に加え、任意次数のsmooth complex del Pezzoで、数値点型・自己Ext(1,2,0)・全cohoがtorsion-freeならI_q[2k]を得た。非輪状性を加えると零次元部分層がないという条件だけでI_q[2k]またはF_E[2k]を認識する。[層認識とmutation分類](papers/sections/kuznetsov_gluing_amplitude.tex) に完全な証明を置く。一般対象の単回mutation表示は主張しない。

**層仮定なしに、二次・三次の有限軌道で点型とAbel実現を認識する。** N∈Kの自己Extが(1,2,0)なら、χ(B₂)=4とH⁻¹B₂=0だけでN=T^mN_qとなる。さらにH⁻¹B₃=0⇔q∈U₀⇔構造対象を保つ許容Abel実現である。数値正規化後のFについて、Πが非零なら単純な反標準制限を使う。全Π零ならu(η_s)=TΠ_sと二次の単射性から中心作用が零となり、Orlov窓・Koszul分裂・graded cusp C[t²,t³]の導手分類により基点idealを認識する。coherent層表示・安定性・torsion消滅は不要である。縮約層には既知のH⁻²B₂=Cに加えdim H⁻¹B₂≥2が現れる。[反標準制限](papers/sections/kuznetsov_gluing_anticanonical.tex) と [一般の有限認識](papers/sections/kuznetsov_gluing_zero_pencil.tex) が正本である。

**full幾何的Abel部分は普遍非臨界開に等しく、全M内で開である。** `thm:ku-general-relative-finite-recognition` は任意locally Noetherian基底のperfect族を全導来幾何ファイバーの二次・三次条件で判定し、局所定数な整数回転、実点断面、基底線束を回収する。`cor:ku-locally-geometric-abel-stack-recognition` は、実相対核でétale局所幾何化される全許容Abel族を `A^(O,geom)≃𝓤` へ同定する。さらに `thm:ku-geometric-abel-open` により、これは全M内の開部分であり、有限対角を持つ滑らかで既約な10次元有限型DMスタックとなる。任意の局所NoetherなM族では、幾何的残余ファイバーを持つ点がちょうどこの開の逆像であり、その上で実核・古典点付き族を回収する。局所基底で閉ファイバーが幾何的なら全族が属する。証明はArtin基底上の七軌道の還元生成と冪零対角持上げ、全剰余体での全Artin比較、Iの混合同値層を使い、任意のM族に相対smoothnessを仮定しない。[全幾何的Abel開と境界](papers/sections/kuznetsov_gluing_geometric_boundary.tex) が正本である。

**full部分の粗空間は準アフィンではなく、そのアフィン化は古典粗空間である。** 固定companion Xの非臨界開からfull粗空間への射は有限であり、この非臨界開にはp₀を通る滑らかな反標準楕円曲線Eが全体として入る。従ってfull粗空間M_geomは非準アフィンとなる。さらに任意locally Noetherian基底変更で `ρ_*O=O` を証明し、affine・quasi-affine値射がcompanionへ一意に因子化することを得た。粗companion `M_geom→M_cl` はアフィン化だがproperでもaffineでもなく、固定XのH¹(U_X,O)は無限次元である。基底が非被約でも、相対次元二の深さとHartogsを用いる。[全幾何的Abel開と境界](papers/sections/kuznetsov_gluing_geometric_boundary.tex) の `thm:ku-geometric-relative-affinization`、`cor:ku-geometric-coarse-affinization` が正本である。

**粗Poisson比較と粗shadowの最大正則域は、非零の極因子の補集合である。** `W=𝔘^geom_(2,1)` の粗空間はIの準アフィン粗空間の開であり、Θとその粗射、shadowと粗shadowは全𝓤へ延長できない。affine値射の極の台の合併は座標生成系によらず、その補集合が最大の正則延長域となる。粗Θでは各固定Xの極が全ての滑らかな反標準member Eと交わり、粗shadowでもFermatを含む稠密開S₁°に属する全X・全Eで同じ結論となる。これらの極は非臨界な幾何的Abel点に現れ、未知の非幾何的残余境界とは異なる。支持・位数の具体式、粗射の最大定義域でのstack値射の持上げとétale性は未決定である。III `prop:ku-affine-extension-polar-boundary` とIV [shadowの大域延長障害](papers/sections/kuznetsov_shadow_global_obstruction.tex) の `cor:ku-shadow-polar-boundary` に証明を置く。

**臨界特殊化の三次軌道には二つの正のDVR指数があり、動く曲面族でも第一指数は相対臨界idealへの接触次数に等しい。** 良い古典還元を持つDVR上の点族で、一般点が非臨界、特殊点が臨界なら、`B₃≃R⁷⊕R/(π^a)⊕R/(π^b)`、`1≤a≤b` となる。`v(Fitt₈)=a`、`v(Fitt₇)=a+b`、分岐指数eの基底変更で指数はea,ebへ移る。動く曲面族でも `c=v(p*I_Z(X_R/R))` に対しa=c、a+b≥2cである。固定Xではblow-upへの持上げに対し `b−a=v(𝔡)` となり、**全ての臨界弧でa≤b≤2a** を得た。節点の上の座標でm=v(s)、n=v(t)とすれば `a=min{m,n}`、`a+b=min{m+n,rm,rn}`、r∈{2,3}。尖点の第一指数はmin{2v(x),v(y)}で、第二指数はa₀-chartの残余ideal `(y,τ²−c,τ^d)` への接触から計算する。上界b≤2aを曲面自体が動く族へは拡張していない。[DVR指数と充填条件](papers/sections/kuznetsov_gluing_valuative.tex) の `cor:ku-cubic-node-all-smith-indices`、`cor:ku-cubic-cusp-all-smith-indices`、`cor:ku-cubic-all-critical-smith-bound` を参照する。

**第四軌道では、三次torsionが実際の積で伝播する。** 全点で第四複体のcohomologyは次数−1,0に限られ、臨界点ではh⁻¹≥6、h⁰=11+h⁻¹≥17となる。固定Xの臨界DVR弧では `B₄≃R¹¹⊕T₄`、T₄の最小生成元数は少なくとも6であり、実積が `T₃⊗W_R↪T₄` を与える。従って `length T₄≥2(a+b)+2`、最大torsion指数についてc₄≥c₃=bである。c₄>bという厳密な増大や、高次数での指数の非有界性は証明していない。`prop:ku-fourth-amplitude-critical-lower-bound` と `cor:ku-fourth-dvr-torsion-propagation` が正本であり、許容Abel充填の存在を仮定しない。

**任意充填の存在問題と、Serre比較の延長障害を区別する。** generic O同値を指定した幾何的Abel充填は、特殊点の非臨界性と同値で、存在すれば一意である。臨界弧の許容充填が存在するなら特殊残余圏は非幾何的だが、その存在・不存在は未解決である。さらに `prop:ku-critical-serre-trace-order` は、実点模型から仮想充填へgeneric O同値を延長するR-linear exact dg関手Fと実自然同型F S_C≃S_D Fを仮定し、trace倍率にv(λ)≥bを与える。FのMorita同値性は不要であり、generic traceを保存する標準Serre比較は延長できない。同じλは全正次数軌道のtorsionを消すが、その指数の非有界性は未証明である。追加構造FとSerre比較の存在を任意充填から仮定してはいけない。

**Kuを固定する全ての標識付き通常Artin変形には、3×3行列による形式正規形を与えた。** 固定blow-down点p_iと三次形式Pについて `μ_P(v)=C(v)+Hess(P)(v)`、`Ψ(P)=P+det Hess(P)/6` とすると、Ku固定ファイバーは `Ψ(P)(p_i)=0` の原点での完成であり、Ψによってp_iを通る三次形式の形式空間と同型になる。Auroux–Katzarkov–Orlovの既知の有限代数模型を非被約Artin基底へ移し、テンソルsliceとAbel Hochschild比較から全称性を証明した。反標準heartを任意の有限代数に仮定していない。この代数の四項Koszul解消から、全次数の反標準乗法を計算する有限複体を構成した。一次部分は `B₁≅T_P Z_p=(dΨ_P)⁻¹L_p` であり、生成元の二次補正を明示する。通常のPoisson方向Qに対応する行列入力は `μ=C+(h/6)Hess(Q) mod h³` である。次数2への全順序積の閉性を有理数上で検算し、次数2複体の階数・一次交換子は明記した有限体上で確認した。

**shadowの二次類の回収には、生成元の古典還元を正規化すれば足りる。** その後の任意のliftから、次数1の22×23行列・次数2の21×22行列の核を三段の線型方程式で回収できる。恒等に還元する生成元置換に対し完全対称化がmod h³で可換な座標置換と両立することを証明した。h・h²の非可換正規化は二次Jacobian類には不要である。一方、古典的な非線型置換には二次の異常があり、任意liftのまま三次以降へ延ばせない。四次計算では、真の非可換正規形とmod h³で一致する生成元まで揃えれば、h³・h⁴のliftの選択はmod h⁵の可換変形類を変えない。短い例では必要な二次正規化を56×26系で実行し、その十分性を正規形を保つ三次元座標群の核から証明した。既知PBW二例について、実際のh依存生成元変更後の核と座標置換を厳密に照合した。

実際の関係次数までの積は、射影複体の単元消去を反復して計算する。[有理較正と縮約の証明](papers/sections/kuznetsov_orbit_reduction.tex) と [全係数への延長・一般公式](papers/sections/kuznetsov_shadow_polynomial_extension.tex) を参照する。有理数上の次数1較正では巨大な全鎖写像の再展開を省き、一般の縮約証明と有限体の全鎖検査、実際の積・核・Jacobian等式の有理数検算を組み合わせた。

有限計算の基礎は [Poisson方向の規格化](papers/sections/kuznetsov_gluing_poisson_scale.tex)、[反標準生成元と有限乗法複体](papers/sections/kuznetsov_orbit_compute.tex)、[shadowの回収](papers/sections/kuznetsov_shadow_extraction.tex) に置く。

曲面の一般Hessian二次公式、両次数全nのFermat同時固定環、次数2の全Hilbert関数、短い零方向とμ4三点の実四次非消滅・厳密長さ5、実粗曲線の唯一の節点と13点境界を保持する。IIIではfull幾何的Abel開とその相対アフィン化を基礎に、相対Fitt₈、節点のr∈{2,3}と四つのmodule候補、尖点の五つのFitting idealと十二のmodule表示候補、総長36以上60以下、固定Xの全臨界弧のa≤b≤2a、第四軌道のtorsion伝播を得た。blow-up後の残余Δ、balanced四条件、追加構造を仮定するSerre trace障害も保持する。次は実η係数とc進最小位数から節点四候補・尖点十二候補を選び、第四以降の最大torsion指数、任意Abel充填と粗比較の極の具体式を調べる。四次零Cartier因子、moving parity核、高次元一般係数の二次公式は並行課題である。full幾何的部分が全Mを覆うか、全成分数、包括的新規性は未解決である。

証明は [曲面の形式復元](papers/sections/kuznetsov_surface.tex)、[相対構成・étale局所幾何化](papers/sections/kuznetsov_relative.tex)、[二次差・同時固定交わり](papers/sections/kuznetsov_shadow_obstruction.tex)、[一般Poissonファイバーの分離](papers/sections/kuznetsov_cyclic_fibres.tex)、[内在的周期](papers/sections/kuznetsov_intrinsic_period.tex)、[次数2の条件付き剛性](papers/sections/kuznetsov_hessian_rigidity.tex)、[次数1の分類・反例](papers/sections/kuznetsov_hessian_counterexample.tex)、[次数2の節点延長判定](papers/sections/kuznetsov_nodal_extension.tex)、[次数1の節点延長判定](papers/sections/kuznetsov_degree_one_nodal_extension.tex)、[次数1候補の幾何](papers/sections/kuznetsov_degree_one_candidate_geometry.tex)、[有限Poisson対称性の限界](papers/sections/kuznetsov_poisson_symmetry_obstruction.tex)、[Ku固定ファイバーの有限行列正規形](papers/sections/kuznetsov_gluing_normal_form.tex)。各主張の既知入力と追加仮定を本文で明示する。一次資料・論理の独立点検と有理数・多項式の厳密計算を実施した。形式証明器による検証と包括的な新規性確認はしていない。

## 形式モジュライと圏論的結果

**比較入力。** [nc-cubic v95](https://github.com/uedakazushi/nc-cubic/tree/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf) は、次数1三様体の幾何的因子と三重積による横断方向の判別に用いる。全nの形式復元の証明は本稿で実双加群から与え、外部の形式hullとactual deformationの比較を仮定しない。指定クラス内の三重積核による分類と、未知圏の所属認識・生成対象・実比較核の構成は引き続き区別する。具体的な出典は [文献・依存](research/literature.md) を参照する。

framed形式環は、次数1では `b(n,1)+n` 変数の冪級数環、次数2では `b(n,2)` 次元の形式円板とPlücker錐の頂点完備化の積である。各可換点の形式分枝は一つ。次数2・`n≥3` は特異で、二次障害は `Q∧Q`。通常の多様体の変形方向では相殺できない。

HH¹(X)=0によってframed自己同値は消え、枠を忘れた形式群oidは `[Spf R_X/Aut(X)]` となる。一般点での被覆対合の符号粗商は両次数とも特異であり、正規Cohen–Macaulay整域である。粗商のArtin点と変形同型類は区別する。

全Abel Artin変形について、通常の重み付き中心超曲面表示、飽和性・有向ACM・全正周期の豊富性・compact生成・smooth proper性と、perfect圏のSerre公式 `S=(−(n−1))[n]` を証明した。Artin近傍の全O保存同値は、通常のgraded環同型を次数スカラーで割ったものとして認識できる。別に、条件を明示した反標準section復元と、中心一次変数による任意指数Veronese持上げを保持する。

## 全方向族の有限基底上の相対幾何

活性最高次曲線の退化を含めて相対THCRを構成した。次数1は三次根による尺度変更を取り除いた階数2被覆で、節点・尖点を含む整なGorenstein種数1曲線を使う。次数2は有限平坦二重被覆 `E→P¹` を使い、可約曲線と非被約な二重P¹も扱う。後者のnilradical `O(−2)` を含めて正次数コホモロジーの消滅を確認する。

方向イデアルを `J=(a₁,…,aₛ)` とすると、任意Noether基底Rに対する `R→R̂_J×∏R[aᵢ⁻¹]` は忠実平坦である。完成側のNoether性は次数別有限性とKrull交叉から、頂点外では相対THCRから得る。これにより、同じ全方向ambient A、中心商B、および `Aᵒᵖ⊗A`・`Bᵒᵖ⊗B` は任意Noether基底変更後も左右Noetherとなる。方向解消を平坦と仮定しない。

有限な次数零Hom複体から相対projective対角解消を構成し、ambientの無捩れな相対CY同型を得た。中心商のtailsは飽和性・有向ACM・χ・全シフトの豊富性とSerre公式 `S=(−(n−1))[n]` を持つ。compact生成窓は次数1で `⊕_{j=0}^{n+4}O(j)`、次数2で `⊕_{j=0}^{n+2}O(j)`。対角の有限部分解消とHH¹(X)=0を使い、滑らかな可換零切断の有限開近傍でsmooth proper性と反標準豊富性を得る。非正則な基底上の全Db(coh)をcompact圏と同一視しない。

分離型の明示的中心公式・普遍中心、一般楕円型の具体的な曲線と有限中心行列も、有効な再現資産として保持する。一方向族のPoisson Kodaira–Spencer像は高々1次元なので、それだけでは全変形を被覆しない。全方向族はこの不足を解消している。

## 有限型族の全O保存同値

反標準環 `R=B^(n−1)` に対し、全同値層は `Eq^O(QGr B₁,QGr B₂) ≅ Isom_gr(R₁,R₂)/G_m` となる。これは構成したsmooth proper開集合Vの `V×V` 上でアフィンかつ有限表示で、任意の許された基底変更・合成と両立する。反標準軌道上の相対Serre比較と豊富列復元を用いるので、基本シフトを保つ同値だけに射を制限していない。

Veronese環の有限表示は右Noether性とaugmentationの有限syzygyから得る。次数1の同型行列と逆行列がスカラー作用について重み±1を持ち、行列積の恒等式が座標環の強Z次数付けを与えるため、スカラー商もアフィンとなる。全同型方程式の最小の生成・関係次数は未計算である。

零切断を保った開近傍では、同値スキームはquasi-finiteかつunramifiedであり、相対Hochschild複体について任意の非平坦affine係数変更後にも `HH^{<0}=0, HH⁰=R, HH¹=0` が成立する。さらに全同値の重み付き線型性を零切断へ延長し、対称化した中心方程式の古典Isomへの閉埋込みを構成すると、同値スキームの `W×W` への射は有限となる。

非零方向上では、中央一次Casimir束Kに対してBがSym K上普遍的に平坦である。`n≥3` では `q=n−1` の一つの交換子行列に最大階数条件を課すと、普遍的に `Z(B)_q=Sym^q K` となる非空稠密開U_lowを得る。任意の滑らかな可換係数fと非零方向ξから出る直線 `(f,hξ)` はU_lowと非空な非零部分で交わる。U_low上ではVeronese同型の持上げがμ_(n−1)-torsorであり、`Eq^O ≅ Isom_gr(B₁,B₂)/G_m` となる。`n=2` は反標準環がBなので、V全体でこの認識が成立する。

さらに方向を射影化したproperな解消上で交換子を方向パラメータで割り、その階数が落ちる閉集合の像を除く。これにより零切断Z全体を含む一つの開近傍V°で、V°\Zが低次数中心開U_lowに入る。基本シフトを保つ矢の全同値層への開埋込みH→Eと、可換零切断の保存を合わせると、**V°全体で通常Bによる全同値認識**が成立する。冪零方向を持つ基底や零方向への特殊化も含む。

## 可換零切断を含む全同値の有限型モジュライ

全係数表示の座標自由度を `g₁=n²`, `g₂=(n+1)²` とする。可換零切断の任意の矢α:x→yで、完成局所環は `R_X[[u₁,…,u_g,v₁,…,v_g]]`、sourceの完成は `R_X[[u₁,…,u_g]]` の包含である。全Artin比較によりsource・targetは相対次元gで滑らかになる。可換零切断は全同値でschemeとして保存される。

非零方向のgraded同型は、低次数の完全対称化と交換子関係から重み付き線型になる。座標変換を取り除くと、残るパラメータ差は次数1でSym⁶K、次数2でSym⁴Kの中央係数だけである。この係数方向における中心元Ωの微分JΩは、方向解消の例外因子上で恒等となる。properな悪条件像を除いてJΩを可逆にし、小Artin拡大の中心差Δを `ξ=JΩ⁻¹Δ` で補正する。中央係数写像の大域的単射性は要求しない。

従って零切断Z全体を含む開Wで、**全ての矢を保った**群oidE_W⇒Wのsource・targetが相対次元gで滑らかになる。`U=[W/E_W]` は有限型で整なDMスタックで、全可換模型とその全Artin変形を含む。次数2・n≥3での非smooth locusは、点集合および被約閉部分として可換locusに一致し、Jacobianイデアルによる構造の一致は主張しない。

### 全モジュライ内の開性

局所Noether C-schemeのfppf site上で、**任意のM族の反標準軌道環が有限表示となり、任意の二つのM族の全O同値層がアフィン有限表示となる。** Serre周期を使って許容Z代数のNoether性を軌道環へ移し、相対Serre双対・有向ACMと豊富列から圏を復元する。構成族と任意M族との混合同値層に適用すると、U→Mは代数空間で表現可能な局所有限表示monomorphismとなる。上の全点Artin比較が形式的étale性を与え、**U→Mは開埋込み**となる。全Mの代数性は仮定しない。

任意M族の可換ファイバーの周囲には、このUに入る基底のZariski開近傍がある。完備Noether局所基底上の任意M対象も、閉ファイバーが可換なら、対応する構成族の実際の模型と同値になる。形式同値をアフィン有限表示の混合同値スキームで代数化する。形式的普遍性やlimit preservationだけから開性・effectivityを推論していない。

### 有限対角、粗モジュライ、可換模型

中心元Ωを完全対称化の逆で可換多項式へ移した `F^sh=Sym⁻¹Ω` は、零切断を保った縮小上で滑らかな可換del Pezzo族を定める。全O同値はこの可換模型の同型を誘導し、そのIsomへの閉埋込みを与える。古典モジュライの有限対角から、**Uの対角も有限**となる。従って分離的で整な有限型粗空間 `M^nc` が存在する。選んだ中心元と完全対称化に付随する可換模型は、全同値に対して関手的で、零切断では元の可換模型を返す。

各可換点Xでは、Γ=Aut(X)不変な実際の有限型affine slice Tを取り、`[T/Γ]→U` をrepresentable étaleかつstabilizer preservingにできる。粗空間の射 `T/Γ→M^nc` もétaleで、粗射との正方形はCartesianである。従って可換点の実際の粗空間の完備局所環は `R_X^Γ` となり、その点で粗空間は正規、Cohen–Macaulay、解析的に一分枝である。一般の可換XではΓ=μ₂がPoisson方向に符号で作用し、局所模型は古典係数空間と方向錐の2次Veronese商の積の開部分となる。この粗空間は可換点で特異である。

**Uの一般安定化群は自明**で、非零方向には稠密な滑らかな代数空間の開部分がある。可換点には被覆対合があるため、慣性の平坦性を零切断まで要求しない。次元は `dim U=dim M^nc=b(n,1)+n` または `b(n,2)+2n−1`。n=2,3,4でそれぞれ次数1は10,37,107、次数2は9,24,52である。全Uを一つの有限群商とは主張しない。

## Poisson shadowと相対幾何

`F^sh` はzについて偶であり、次数1では `ι_(dF^sh)(D∧∂y∧∂z)`、次数2では `ι_(dF^sh)(P∧∂z)` がその超曲面上のPoisson構造を与える。Jacobi恒等式と全graded同型に対する厳密な変換則を、冪零元を含む任意の可換基底で証明した。従ってshadowは **`Θ:U→P`** に持ち上がる。可換点の全framed完成でΘは同型となり、全零切断を保つ開縮小により、表現可能・分離的・有限表示・étaleかつ全点でstabilizer preservingとなる。Poisson零切断のscheme論的な逆像も可換零切断そのものである。

`sh:U→D` はschemeで表現可能なquasi-affine射で、平坦全射かつ有限表示である。幾何学的ファイバーは次数1でA^n、次数2でPlücker錐 `Cone Gr(2,n+1)` へのétale射を持ち、純次元はnまたは2n−1となる。全ファイバーは正規・Cohen–Macaulay・Gorensteinである。全ファイバーの既約性や、錐全体との同型は主張しない。次数1と次数2のn=2ではshは滑らか。次数2・n≥3では相対非smooth locusの台が可換零切断に一致し、n=3では5次元通常二重点、n≥4では局所完全交叉でない錐が現れる。

粗射 `M^nc→N` も分離的étaleで、スタックのΘと粗射の正方形はCartesianとなる。Poisson粗空間Nがaffineであることから、**M^ncは正規Cohen–Macaulayなquasi-affine scheme**となる。粗shadow `M^nc→M^cl` の平坦点は、**古典粗空間M^clの滑らかな点の逆像とちょうど一致する**。これはスタックshadowの全域的な平坦性とは異なる現象である。

次数2では可換零切断のblow-upがPoisson側のblow-upのétale基底変更となる。n≥3では滑らかなDMスタックによる解消で、例外因子はD上の相対 `Gr(2,n+1)`、その法束はtautological `O(−1)` である。Uはsmooth atlasの意味でGorensteinかつterminalで、discrepancyはnとなる。粗空間のGorenstein性・terminal性はここからは結論しない。

## 有限正規化と零切断上の分枝

両次数で、Poisson粗空間Nを関数体拡大K(M^nc)/K(N)で正規化した有限射ν:Z→Nがあり、M^ncはZの稠密開部分となる。境界をB=(Z\M^nc)_redとすると、**比較射が有限となる最大の基底開はN\ν(B)** であり、その上では次数5・4の有限étale被覆となる。全粗零切断Sの逆像はSそのもので、S⊂ν(B)。従って零切断のどの点の周囲でも、元の比較射を有限・properにはできない。

- **次数1：** I=I₄(D)、J=J₆(D)は全Poisson粗空間で正則、α=A₄(D)は全構成粗空間で正則である。逆五次式fの判別式はD₁(0,0)=7812256185000000000≠0なので、S全体を含む開V₁=D(D₁)で正規化を `Spec O_V₁[T]/(f/112)` と表示できる。これは次数5の有限étale被覆で、S上では五枚に分裂する。実際のM^ncはT=0の一枚だけを含み、他の四枚は境界にある。Sに沿う正規化の形式完備化も五つの形式近傍に分裂するが、どの非空Zariski開上にも切断を持たない。境界自身の形式完備化の構造は別問題である。
- **次数2：** 四次超曲面への接線で定まる素因子Hでは、Δ=u³−27v²の消滅位数が1である。符号二次体√(ΔD₂)の分岐と有限射の閉性から、**全零切断の各点上に、M^ncに属さずΩ¹_{Z/N}の茎が非零となる点がある。** したがって次数1と異なり、全零切断を含む開で正規化全体をétaleにすることはできない。全ファイバーの長さ、欠落点の個数、局所模型、正規化の平坦性は未決定である。

証明は [有限正規化と零切断上の欠落分枝](papers/sections/finite_normalization_boundary.tex) の `prop:finite-normalization-open`、`prop:normalization-boundary-locus`、`thm:degree-one-finite-normalization-zero`、`cor:degree-one-five-sheets-zero`、`cor:degree-one-formal-five-splitting`、`prop:degree-two-normalization-zero-boundary`。正規化に追加された点を、構成近傍の外に実在する非可換対象とはまだ解釈していない。

## 残る核心と確実性

貼合せ稿IIIでは、実三次coneの残るη係数から有限候補を選ぶことを次の具体的課題とする。節点はr∈{2,3}と二つのmodule型、尖点は選んだ実係数に関する十二表示に絞れている。I/mIの二方向・一方向の階数検査で最小厚みを判定し、尖点では実行空間をM=IR²/P₃へ移し、そのBertini固有部分のc進最小位数r,sを求める。これがmodule表示とd=min{2r,2s+1,4}を同時に決める。第四軌道のtorsion伝播を出発点に、最大torsion指数が厳密に増えるか、全次数で非有界かを調べる。任意の許容Abel充填の存在・不存在は並行する核心であり、別latticeを許して検討する。比較関手と実Serre同型を持つ場合のtrace障害は得たが、その追加構造の存在は保証されない。次数別torsion除去のflatな環候補についてもNoether性・Serre条件・許容tailsは未証明である。blow-upによる三次層の局所自由化や、Wから欠落する幾何的Abel点を、非幾何的充填の構成と扱わない。粗Θ・粗shadowの極の具体的な支持・位数も調べる。着手順序は [研究方針](00_research_plan.md)、証明と未解決範囲は [研究ノート](research/research_notes.md) と第III稿を参照する。

最高活性部分の逆係数写像は、h=1の二係数族で次数1が5、次数2が4であり、両次数で全lowerを各top分枝に三角的に一意復元できる。規格化中心そのもののtorsor Tを用い、全方向族W→TのCasimir Jacobianからétale性を得る。全同値群oidの商は像の座標群飽和の商となり、元の中心パラメータの余分な多価性は消える。次数2はbinary quarticのV₄安定化群とnormalizer商S₃、次数1は源のy²-free ambientと終域のdepressed Weierstrass形を比較し、同じ全座標群のCartesian商図式から全モジュライの次数4・5を得た。次数1ではα=A₄(D)が内在的な原始元となり、既存の五次式が全関数体拡大を与える。証明は主原稿の最高活性計算、両次数の一般次数、一般モノドロミーの三節群に置く。

一般モノドロミーS₅・S₄は、逆方程式の厳密な判別式と単純分岐から証明した。一般拡大は真の中間体を持たず、一分枝を選ぶ最小拡大次数は5・4、全分枝を個別に定義する最小次数は120・24となる。次数1の符号二次体は逆五次式の判別式D₁(I,J)の平方根で得る。次数2では対称係数切断のD₂(u,v)にnormalizerの符号捩れが加わり、全商の符号二次体は√((u³−27v²)D₂(u,v))である。これらの関数体の式を全境界のスキーム構造とは同一視しない。

**Kuznetsov成分の高次復元式・零二次方向の障害と並行して、具体的な開像と境界B全体、次数2の零切断上の全ファイバーの長さ・局所模型、開部分Uの外の対象・成分を調べる。** 有限正規化と最大有限locusは得たので、中心分母・smooth proper開・Casimir Jacobianの条件を正規化上で比較する。次数2の最高活性部分で現れる1+3型を着手点とし、全lower係数と全座標商を加えたときの整閉包を調べる。1+3型が全モジュライで成立することは未証明である。一般論の障害を示すμ₂同変な t↦t+t³ の反例も保持している。

全Mの被覆、可換locusに接しない成分、中心増大層での追加同値も調べる。特殊な可換模型について `R_X^Aut(X)` を計算し、粗空間の特異層を記述する。中心元・smoothness・Casimir Jacobian・Hochschild階数の追加開条件の最小明示式、全有限パラメータの境界分類、全成分数は残る。形式的普遍性だけでは有限型表示へ移れない一般群oidの反例も、追加の持上げ・有限表示条件が必要な理由として保持する。

原稿に証明を記述し、主要論点を独立したAI担当が点検した研究稿である。節点の四つの局所型、尖点の非被約導手計算・五つのFitting ideal・同変行空間による十二表示、全長の上界、固定曲面の二指数上界、第四軌道のtorsion伝播、blow-upとbalanced同値、条件付きtrace障害も、この独立AI監査の対象とした。有限計算の実行、組版、GitHub反映は証明点検と別に確認し、実施状態は [再現手順](docs/reproduction.md) に記す。人間による全証明確認、形式証明器による検証、包括的な新規性・優先権調査は未了である。各定理の仮定・依存と確認範囲は方針・文献・再現手順を参照する。

## 読む順序

| 資料 | 役割 |
|---|---|
| [研究方針](00_research_plan.md) | 一般原則と保存許可、現目標、到達点、次の着手方法 |
| [研究ノート](research/research_notes.md) | 有効な補題、計算、反例・障害、残問 |
| [文献と依存](research/literature.md) | 一次資料の参照箇所、他repoの固定commit、既知結果との比較 |
| [四稿の分担と依存](research/paper_dependencies.md) | Iの主原稿と三つの独立論文、それぞれの中心結果・証明の正本 |
| [再現手順](docs/reproduction.md) | 組版、計算、依存関係、検証の実施範囲 |

`make pdf` または `latexmk` で四稿のPDFとSyncTeXを `build/` に生成する。参照と所属は `make check-papers`、有限計算は `make verify`。PDF・ZIP・組版中間物はGitで追跡しない。

## 研究間の関係

`nc-cubic-threefold` は全O保存Abel変形の枠組み、`nc-cubic` は可換Ku実現の障害・内在的認識・次数1三様体との比較の入力である。二つのrepoを同じ研究・同じ定理と扱わない。反標準軌道環の積と、残余圏のSerre自然変換環の積も区別する。

[poisson-del-pezzo](https://github.com/uedakazushi/poisson-del-pezzo) の相対Jacobi錐・Poisson商スタックを入力とし、[nc-cubic-threefold](https://github.com/uedakazushi/nc-cubic-threefold) のO-marked Abel圏の枠組みを重み付きの次数1・2へ展開する。本共同研究の入口は [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa)。
