# 文献・依存関係・新規性の範囲

2026-12-01（JST） / v0.53。完全な書誌は [references.bib](../references.bib)。以下は使用する一次資料の具体的な箇所、現行論文での適用とその限界を示す。外部論文のPDFは収録しない。

## 1. 他研究からの数学的入力

### poisson-del-pezzo

確認した正本はmain commit **4834ea4f3e13bff4d6c5793cec9b169d8f1ad56f**、主原稿v1.4。

[固定した主原稿](https://github.com/uedakazushi/poisson-del-pezzo/blob/4834ea4f3e13bff4d6c5793cec9b169d8f1ad56f/papers/poisson-del-pezzo.tex)

- 定理7.3、label `thm:relative-poisson`：任意基底変更と両立する二重ベクトル束とJacobi錐。次数1はA^n、次数2はGr(2,n+1)のPlücker錐。商で割る前のambient Jacobi/Casimir公式を含む。
- 定理8.8、label `thm:poisson-moduli`：正規形の係数開集合と有効座標変換群による全族の商表示。
- 定理9.2、label `thm:affine-coarse-moduli`：古典del PezzoおよびPoissonモジュライの有限対角・分離的アフィン粗空間。`coarse.tex` を上記固定commitで確認。判別式主開のaffine性、還元群と全有限stabilizer、Luna I §4 p.90が入力。本研究では対称化した中心方程式のshadowに適用し、全非可換Isomの閉埋込みから有限対角を得る。
- 定理9.6、label `thm:coarse-flat-locus`：Poisson粗空間のCohen–Macaulay性と、粗忘却射の平坦locusが古典粗空間のsmooth locusの逆像に等しいこと。上記commitの `papers/sections/coarse.tex` の証明を確認。Luna slice上の有限群不変環と被約ファイバー `C_X/Aut(X)`、fiber内の滑らかな稠密開、正則性の忠実平坦降下を用いる。本研究ではΘ̄のétale局所環が忠実平坦であることを介して移す。
- 補題10.1 `lemma:cone-lci`、定理10.3 `thm:poisson-resolution`、命題10.4 `prop:plucker-terminal`：上記commitの `papers/sections/singularities.tex` を確認。Plücker錐のlci判定、相対零切断blow-upのGrassmann線束表示、Gorenstein terminal性とdiscrepancy n。Θがétaleで零切断の逆像をschemeとして保つことから本研究へ移す。粗空間のterminal性やその解消には適用しない。
- 補題8.7：全ての対象XでH⁰(T_X)=0。注意8.5、label `rem:deck-action`：被覆対合はPoissonパラメータに−1で作用。命題9.4、label `prop:generic-deck-stabilizer`：両次数・全n≥2でAut(X)=μ₂となる稠密開。形式群oidと一般点の粗符号商の入力。命題9.4の非空性・開性の証明を確認した。次数2の普遍接線因子は滑らかな四次係数空間へ全射するため、その一般点にもこの稠密開が適用できる。非零Pは被覆対合に固定されず、因子の一般点のPoisson安定化群は自明となる。これが粗空間の接線判別因子Hで `ord_H Δ=1` を保つための入力である。
- 定理8.13・命題8.14：古典Poissonモジュライの次数ごとの既約性と次数の区別。これは全ncモジュライの成分定理ではない。
- `quantization.tex`：固定Poisson方向の形式量子化と重み付き次数の保存。今回の任意冪零基底でのmonic分裂、同変な圏の降下をこのrepoで進める。

使用仮定は、複素数体、滑らかで射影的、n≥2、−K=(n−1)H、H ample、H^n=1または2。非滑らかな境界に結果を拡張していない。

### nc-cubic-threefold（現行研究の入口。下記は過去に確認した固定入力）

確認した正本はmain commit **6c35d2c84671c2538e61836a6bf3a511392eacce**、主原稿v22。

[固定した研究一式](https://github.com/uedakazushi/nc-cubic-threefold/tree/6c35d2c84671c2538e61836a6bf3a511392eacce)

`abel_marked_moduli.tex` のO-marked全Abel同値、反標準軌道、豊富列の選択を忘れる規約と、`abel_cubic_deformations.tex`・`abel_formal_descent.tex` の全Artin変形を比較した。三次三様体固有の次数一生成、二次包絡、指数2、残余圏の比較は本件の定理として輸入しない。本稿のVeronese復元は指数r=n−1を扱い、中心の一次変数を二つ以上使う一般命題として証明する。

### nc-cubic（残余圏の認識・次数1三様体との実比較）

固定入力は [commit eae13561a7c92c367ba6aa3983e743ea1e2b8cdf](https://github.com/uedakazushi/nc-cubic/tree/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf)、主原稿v95。2026-11-30にmainとこの固定commitを比較し、同一であることを照合した。上の `nc-cubic-threefold` とは別研究である。本研究との直接の接点は、滑らかな次数1 del Pezzo三様体 `Y=V(s²+w³+wB₄(v)+B₆(v))⊂P(1,1,1,2,3)` の通常例外対の残余圏であり、本稿のn=3、d=1に一致する。

| 固定ソースと定理ラベル | 確認した内容 | 本研究への使用範囲・不足する入力 |
|---|---|---|
| [even_sign_sextic.tex](https://github.com/uedakazushi/nc-cubic/blob/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf/papers/sections/even_sign_sextic.tex)、`nft:thm:sign-sextic-kernel` | 指定された滑らかな零係数偶符号被覆の残余圏を、次数1三様体の `⟨O,O(H)⟩^perp` と実Morita双加群で比較する。生成対象間の射代数と厚生成を証明する | 本研究の可換n=3、d=1との対象の対応。任意のnc del Pezzo変形が指定偶符号族に属することは与えない |
| [fivefold_triple_kernel.tex](https://github.com/uedakazushi/nc-cubic/blob/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf/papers/sections/fivefold_triple_kernel.tex)、`nft:thm:triple-kernel` | `ρ=S_Ku⁻¹[3]`、`R_j=Hom(id,ρ^j)`、`V=R₁` とし、`ker(Sym³V→R₃)` が指定三クラスの合併内でdg Morita同値類を決定。三重積の階数35が可換三次五様体側、34が次数1三様体側。二重積では不足 | 三クラスは滑らかな可換三次五様体のKu、滑らかな次数1三様体のKu、指定された滑らかな偶符号被覆の残余圏。未知のsmooth proper圏に対する一般的な可換実現定理ではなく、クラスへの所属または実比較核を別に要する |
| 同ファイル、`nft:thm:deck-formal` | 次数1三様体の被覆対合τ:s↦−sについて、特殊ファイバーを固定した通常Artin変形のhullは35次元、τ固定部分は34次元。`HH²⁺=H¹(T_Y)` は34次元、`HH²⁻=C`。実際の圏変形でτを持ち上げられることと方程式族 `s²+H_R` による実現が同値 | 余分な1次元のnormal方向と幾何的形式因子を識別する。対象は指定したcompactly generated圏の標識付き通常Artin変形。無標識な一般ファイバーの代数化・可換実現や、本研究のPoisson方向のnormal成分の非零性は含まない |
| [cubic_orbit_generator.tex](https://github.com/uedakazushi/nc-cubic/blob/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf/papers/sections/cubic_orbit_generator.tex)、`cog:thm:recognition` | smooth proper冪等完備dg圏に、周期J³≃[2]と高次合成まで整合する二重次数模型、外積型軌道コホモロジー、P・JP・J²Pの厚生成、滑らかな自己三重Massey三次式があることを、可換三次Ku実現の必要十分条件とする。比較を実双加群で構成 | 低次数自然変換環から方程式を復元することと実圏同値を区別する基準。本研究の残余圏に対して必要な対象・周期模型・Massey積をまだ構成していない |
| [veronese_cubic_degeneration.tex](https://github.com/uedakazushi/nc-cubic/blob/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf/papers/sections/veronese_cubic_degeneration.tex)、`vcd:prop:cubic-arc`；[veronese_boundary_mutation.tex](https://github.com/uedakazushi/nc-cubic/blob/eae13561a7c92c367ba6aa3983e743ea1e2b8cdf/papers/sections/veronese_boundary_mutation.tex)、`vbm:thm:semistable-pair`、`vbm:cor:rigid-side` | Yに対応する三次五様体の幾何的退化弧と、半安定中央ファイバーの指定二成分の和への完全忠実な実核。例外側の埋込みを固定し、二成分への完全忠実性を保つ場合、他方の値を変えても四成分全体へ延長できない | 指定条件の下での延長障害であり、全ての比較核の不存在ではない。固定条件を変えた核、平滑化方向の相対核と一般ファイバー比較は未完成。幾何的退化だけを可換Ku実現の証明にしない |

本項では、この未公表稿の指定定理文と対応する証明箇所を読んだ範囲を入力として記録する。そこで引用される全原典を含めた独立再監査を完了したという意味ではなく、本稿自身の証明とも区別する。証明全文は転載せず、比較に必要な仮定と未完成部分を保持する。

本稿の `B_m=Hom(O,S_tot⁻ᵐ[nm]O)` と残余圏の対角自然変換R_jは異なる環である。今回の全nの実Artin復元は、rotation固定障害を実同値双加群で消す本稿の証明による。nc-cubicのformal hullとactual deformationの比較をその前提にしない。n=3,d=1では既知のR³≃τ[1]からdeck-formalの判定と一致する。

同ファイル `fivefold_triple_kernel.tex` の **`nft:cor:reduced-product-divisor`** を追加で確認した。指定偶符号族のR₁・R₃は階数7・35で任意基底変更と両立し、Sym³R₁→R₃の最大小行列式idealは(λ)。古典次数1三様体の族ではこのidealが零であることと本稿の復元を合わせ、非零λのArtin方向とλ=t^kの分岐弧を除外する。相対Morita同値はこのidealを保つため、特殊ファイバーでの対合標識を保存するという追加条件はない。punctured family上だけの同値や指定族外の未知圏の分類は含まない。

**次数1三様体でのshadowの無標識非保存性への適用。** 同じ固定commitの `nft:thm:triple-kernel` のうち、滑らかな古典次数1三様体の通常Kuから重み付き方程式を復元する部分を、[kuznetsov_multicyclic.tex](../papers/sections/kuznetsov_multicyclic.tex) の `cor:ku-threefold-unmarked-shadow-discrepancy` に用いる。本稿はまず全次元の実companionを構成し、多重巡回族でcompanionとshadowの二次類がcと−2c、c≠0であることを証明する。有限Autによってこの差は標識を忘れても消えず、古典Isomの有限unramified性から、étale近傍の非空開の全複素点で両古典三様体が非同型になる。ここへ古典Torelliを適用して、元のnc三様体の通常Kuとshadowの通常KuのMorita非同値を得る。未知の圏の所属認識、任意Artin基底上のTorelli、全次元の古典Torelliを輸入したものではない。引用元は未公表稿の指定定理・証明箇所であり、その全引用文献の独立再監査や本帰結の包括的新規性確認は完了していない。


## 2. 全Abel変形と量子化

| 一次資料 | 確認箇所 | 使用内容と限定 |
|---|---|---|
| Lowen, *Algebroid prestacks and deformations of ringed spaces*, Trans. AMS 360 (2008), 1631–1660, DOI 10.1090/S0002-9947-07-04354-1 | [著者掲載出版版](https://win.uantwerpen.be/~wlowen/pdf%20papers/TAMS-AlgebroidPrestacksRingedSpaces.pdf)、Theorems 3.14, 3.26 | acyclic affine basis・localizationを介する全Abel変形とalgebroid変形の比較 |
| Yekutieli, *Twisted deformation quantization of algebraic varieties*, Adv. Math. 268 (2015), 241–305, DOI 10.1016/j.aim.2014.09.003 | [arXiv:0905.0488v5](https://arxiv.org/abs/0905.0488v5)、Corollaries 7.5, 11.2, Theorem 11.1 | H¹(O)=H²(O)=0によりordinaryな変形同値類へ降ろす。可換積も動くCor.11.2を使い、固定sheaf星積を扱うCor.11.3の追加仮定を省略しない |
| De Deken–Lowen, *Abelian and derived deformations in the presence of Z-generating geometric helices*, JNCG 5 (2011), 477–505, DOI 10.4171/JNCG/83 | [出版版](https://ems.press/content/serial-article-files/30497)、Proposition 4.4 (p.495)、Theorem 4.5、Proposition 4.6 (p.496) | Proposition 4.4は平坦な線型Z-代数変形bからのAbel変形がQmod(b)であることを同定する。Theorem 4.5はm≤nの有向Ext¹,²消滅の下で逆方向との同値を与える。Proposition 4.6は局所有限・有限生成・noetherian性等を冪零変形へ持ち上げる。全ての正負捻りの高次Ext消滅は不要 |
| Lowen–Van den Bergh, *Deformation theory of abelian categories*, Trans. AMS 358 (2006), 5441–5483, DOI 10.1090/S0002-9947-06-03871-2 | [arXiv:math/0405226](https://arxiv.org/pdf/math/0405226)、取得したv1のPropositions 3.4, 3.7 | injective/coflatによる圏の平坦性、Hom-flatな線型圏の加群圏。出版版とは番号が異なる。本文のAbel平坦性はnoetherian基底に限定 |
| 同上の[出版版](https://win.uantwerpen.be/~wlowen/pdf%20papers/TAMS-DeformationTheory.pdf) | Definition 8.2、Theorem 8.17、Appendix BのPropositions B.1, B.3 | 射が自然同型類である群oid擬関手の比較。B.1/B.3は対象集合を固定した代表と自己同値のstrictな代表に使用。B.4の同型類全単射を群oid同値と読み替えない |
| Kontsevich, *Deformation quantization of Poisson manifolds*, LMP 66 (2003), 157–216, DOI 10.1023/B:MATH.0000027508.00421.bf | [著者最終稿](https://www.ihes.fr/~maxim/TEXTS/DefQuant_final.pdf)、§§4.6.2,6,8、§7のP3 | graph formality、twisted mapによる中心元、GL同変性。一般の非線型座標変換への厳密同変性ではない |

これらの比較・量子化原理は既知である。本研究では、次数1・2・一般nの相対錐への適用、monic商の任意基底での分裂、O-markedな圏の同変降下を示す。さらに初commutatorと完備局所環の自己写像を使い、構成した特定の量子化そのものが全Artin同型類に自然な全単射を与えることを証明した。`simultaneous_formal_comparison.tex` では、全方向の有限表示中心商族そのものにもこの比較を行う。可換sliceを選んだ各可換点で、その同じ有限族のArtin基底変更が全framed Abel変形群oidを表す。詳細と有限基底全体のtailsとの区別は§5.8に記す。既知の比較の逆と正確に同じ形式座標を持つことは、この結論に不要である。

接空間と微小自己同値のHochschildによる説明には、Lowen–Van den Bergh, *Hochschild cohomology of abelian categories and ringed spaces*, Adv. Math. 198 (2005), 172–221, DOI 10.1016/j.aim.2004.11.010 の [著者稿](https://cantate.be/site/hochschild_ab.pdf)、Theorems 3.1, 4.1.3, 6.1, 6.6、Corollaries 6.8・7.7.2・7.8.2と、Yekutieli, *The Continuous Hochschild Cochain Complex of a Scheme*, Canad. J. Math. 54 (2002), 1319–1337, DOI 10.4153/CJM-2002-051-8 の [修正版出版論文](https://www.math.bgu.ac.il/~amyekut/publications/diagonal/cjm.pdf)、Corollary 0.6を確認した。injective線型圏・Abel圏・幾何的Hochschild cohomologyの比較を用いる。このAbel比較ではHKRの積や括弧との両立は使わない。通常Kuの幾何KSの検出では、下記のTodd補正付きcap互換を別に用いる。

## 3. 反標準認識と曲面の先行研究

- Rains, *The birational geometry of noncommutative surfaces*, [arXiv:1907.11301v1](https://arxiv.org/abs/1907.11301v1), 2019。2026-11-29に一次本文のTheorem 4.30とRemarks 1–3（印刷頁60–62）、§6を確認した。非可換平面・非可換Hirzebruch曲面の反復blow-upについて、古典曲面X′、反標準曲線E、q∈Pic⁰(E)、Oの右直交の同値κを構成し、貼合せを `RHom_X(M,O)=RHom_X′(κM,q)` で記述する。Remark 2には可換点の対象 `Cone(O→ω[2])[−1]` もある。曲面の古典companionと貼合せの構図を新規の発見とは扱わない。Remark 3の任意形式変形への言及は示唆であり、全Artin普遍性の証明としては使わない。§6の既知族の基底変更と、任意のAbel変形がその族に入るという全称性は区別する。本稿の比較対象は全Abel Artin変形、全nの通常block、指定shadowとの差である。次数1の点の理想層による内在的模型の包括的新規性は未確認。
- Mori–Ueyama, *A categorical characterization of quantum projective spaces*, [arXiv:1708.00167v4](https://arxiv.org/abs/1708.00167v4)。Definitions 2.1(5), 2.5, 3.4、Theorem 2.6(2)、Remark 3.5、§1.2を確認。豊富対からのsection環復元とcanonical bimoduleを使う。AS-GorensteinのパラメータだけではNakayama捻りを消せない。
- [Stacks Project, Tag 0FY3, Lemma 57.3.5](https://stacks.math.columbia.edu/tag/0FY3)：双対構造を持つSerre関手のYoneda一意性。これ自体はAbel同値の全認識を述べる定理ではない。
- Hong–Xu, *Poisson cohomology of del Pezzo surfaces*, J. Algebra 336 (2011), 378–390、[arXiv:1001.1082v2](https://arxiv.org/abs/1001.1082v2)、Theorem 3.9。5≤r≤8点の吹上げでdim H²_π=r+2、高次は消滅。次数1・2の曲面の10・9という接空間次元を新規結果と扱わない。
- Etingof–Ginzburg, *Noncommutative del Pezzo surfaces and Calabi–Yau algebras*, JEMS 12 (2010), 1371–1416、DOI 10.4171/JEMS/235、[出版版](https://ems.press/content/serial-article-files/31746)。三変数potentialと中心商によるfiltered量子化・generic半普遍性は先行結果。**Theorem 3.3.2は、正の生成重み `(a,b,c)`、`d=a+b+c`、斉次CY potential `Φ_d`を仮定すれば、任意のlower potential `Φ_<d`に適用できる。** (i)はCY性とHilbert級数、(ii)はfiltration次数d以下の非定数中心元の存在を与える。Proposition 7.3.1(ii)は同じ固定CY topに対するPBW同型 `gr A(Φ_d+Φ_<d)≅A(Φ_d)` を与える。一方、Definition 3.4.3、Lemma 7.1.5、Theorems 3.4.4–3.4.5のgeneric条件は可算個の開条件を伴い、そのまま一つの有限型開集合の主張に置き換えない。本稿の有限型族では、次数2の三次type-A代数、次数1のStephenson代数の具体的な有限開条件からtopのCY性を先に確認し、上の全lowerの定理、被約な普遍係数環での特殊化、活性次数6以下/9以下の中心方程式を組み合わせる。低次係数に依存しない分母と任意中央係数への基底変更は本稿の証明である。Proposition 8.1.1(i)の形式中心持上げ自体は孤立特異点を仮定しない。
- Rains, *Filtered deformations of elliptic algebras*, [arXiv:2107.13540v2](https://arxiv.org/abs/2107.13540v2)。Introに加え、Propositions 2.2–2.3、Theorems 2.12–2.13、Example 3.1を確認。固定された有限表示graded代数のfiltered変形の代数性と、楕円THCRのfiltered表示を扱う。Theorem 2.13の中心持上げにはtorsion translationの仮定があり、未確認のtop全体や本稿の全方向ambientの中心へ無条件に適用しない。全n・全O-markedモジュライの分類としては使わない。
- Abdelgadir–Okawa–Ueda, *Compact moduli of marked noncommutative cubic surfaces*, [arXiv:2404.00175](https://arxiv.org/abs/2404.00175)。Introとquiver markingを確認。例外集合に対応するquiver関係のGITモジュライであり、本研究のOのみを残す同値関係とは異なる。
- Okawa–Ueda, *AS-regular algebras from acyclic spherical helices*, [arXiv:2007.07620](https://arxiv.org/abs/2007.07620)。球面helixからの構成を比較した。一般次元での表示を検討する基礎であり、本稿で全変形のAS包絡存在を結論する根拠には用いていない。
- Okawa–Ueda, *Marked Artin–Schelter surfaces of del Pezzo types*, [arXiv:2508.04986v1](https://arxiv.org/abs/2508.04986v1) (2025)。Definitions 1.1・6.1、Theorem 6.4とその直前の構成・証明を一次本文で確認。markingはvery strong helixを含み、曲面のquiver potentialのモジュライと、種数1曲線・次数3の二線束・次数1の線束の組のモジュライを双有理に比較する。本稿のOのみを標識する全Abel同値、任意nの中心商族、指定Poisson shadowの次数5・4とS₅・S₄モノドロミーとは定義と射が異なる。helixを忘れる射と幾何的データの対応は未比較であり、この既存双有理性を本稿のδの値へ読み替えない。

Plücker座標環の正規性・Cohen–Macaulay性にはSvanes (1973) とDe Concini–Procesi (1981) の標準単項式理論を用いる。具体的書誌と一次資料URLはBibTeXに保持する。

### 全次元の通常Ku：rotation、幾何KS、実Artin復元

2026-11-29に下記の一次本文を確認した。主証明は `kuznetsov_rotation_deformations.tex`、任意基底のblock降下とétale代数化は `kuznetsov_standard_relative.tex`。下の既知原理と、本稿の全O-marked Abel変形への適用・形式ファイバー・nc-cubic横断方向の排除を区別する。

| 一次資料 | 確認箇所・本稿への使用と限界 |
|---|---|
| Ballard–Favero–Katzarkov, *A category of kernels for equivariant factorizations and its implications for Hodge theory*, Publ. Math. IHÉS 120 (2014), 1–111, DOI 10.1007/s10240-013-0059-9、[出版版](https://www.numdam.org/item/10.1007/s10240-013-0059-9.pdf) | §5.2・Lemma 5.24の誘導対角核、Theorem 5.39の一般Koszul公式と証明（82–84頁）、Theorem 6.13の重み付き窓・逆関手。Theorem 6.5はhomologyの作用であり、cohomologyの指標共役は本稿で証明。Theorem 6.13のshift対応の付加主張は全重み1に限定されるため、重み付きの場合を窓と評価三角で別に証明 |
| Orlov, *Derived categories of coherent sheaves and triangulated categories of singularities*, Progr. Math. 270 (2009), 503–531、[arXiv:math/0503632v3](https://arxiv.org/abs/math/0503632v3) | Theorem 2.5：graded Gorenstein環の窓。index r=n−1、負の例外blockの左直交をSerreで正のblockの右直交へ同定する |
| Căldăraru–Junwu Tu, *Curved A∞ algebras and Landau–Ginzburg models*, NYJM 19 (2013), 305–342、[出版版](https://nyjm.albany.edu/j/2013/19-16p.pdf) | Theorem 1.19・§5：Orlov比較のdg enhancement。curved代数のHochschild形式変形をactual圏変形と同一視するためには使わない |
| Loring Tu, *Macaulay’s theorem and local Torelli for weighted hypersurfaces*, Compositio 60 (1986), 33–44、[一次本文](https://www.numdam.org/article/CM_1986__60_1_33_0.pdf) | Theorem 1.2・(1.3)–(1.5)：weighted residueとprojective KSの積表示。全H¹TYとの一致はEuler・法束で確認。Theorem 2.2のsocle完全対とProposition 2.3を使用し、必要な積の全射性は特殊重みで直接証明。一般のweighted Macaulay全射性を仮定しない |
| Calaque–Rossi–Van den Bergh, *Căldăraru’s conjecture and Tsygan’s formality*, Ann. Math.176 (2012), 865–923, DOI 10.4007/annals.2012.176.2.4、[出版版](https://annals.math.princeton.edu/wp-content/uploads/annals-v176-n2-p04-p.pdf) | Theorem 1.4・(1.8)：sqrt(Todd)補正付きcap互換。幾何KSの補正はH²O=0へ落ちる。sourceのHH homology次数が非零なので例外blockの除去で情報を失わず、targetがHH₀の場合も議論できる |
| Kuznetsov, [0904.4330](https://arxiv.org/abs/0904.4330)、[1211.4693v2](https://arxiv.org/abs/1211.4693v2) | 前者Theorems 8.5・8.8と証明のα_E^iにより、三様体の制限写像の純Poisson核を直接確認。評価の基点を除かず導来M=[V⊗L→L²]を用いる。後者Theorem 3.3・Proposition 3.7・(20)はnormal HHの二項複体の照合。前者Theorem 8.9の次元自体は既知 |
| Jacovskis–Lin–Liu–Zhang, *Infinitesimal categorical Torelli theorems for Fano threefolds*, JPAA227(12) (2023),107418, DOI 10.1016/j.jpaa.2023.107418、[著者稿](https://ajacovskis.github.io/hochschild_only_2.pdf) | 出版版Theorem 1.4、2022-09-25著者稿Theorems 1.2・1.5。次数1–4のdel Pezzo三様体の自然な幾何KS単射性は既知。periodとHochschild制限の関係も既知の枠組み |
| Kuznetsov, *Calabi–Yau and fractional Calabi–Yau categories*, J. reine angew. Math.753 (2019),239–267、[arXiv:1509.07657](https://arxiv.org/abs/1509.07657) | Example 3.2・Proposition 3.4・(3.5)・Corollary 3.18。smooth projective stackを含む設定で、分岐半次数3・Lefschetz長5からd1三様体のR³≃τ[1]を得る |
| Dell–Jacovskis–Rota, *Cyclic covers: Hodge theory and categorical Torelli theorems*, IMRN2025(10),rnaf120, DOI 10.1093/imrn/rnaf120、[著者稿](https://ajacovskis.github.io/HodgeTorelli.pdf)；Petković–Rota, *A note on the Kuznetsov component of the Veronese double cone*, JPAA227 (2023),107214、[著者稿](https://eprints.gla.ac.uk/278204/1/278204.pdf) | 前者Proposition 6.1第一式・Remark 6.6でR³≃τ[1]、後者Lemma 2.6でS⁻¹=R²[−3]を確認。前者の一般Serre式の印刷shiftをそのまま使用せず、本稿の相対Serre計算とも照合 |
| Toën–Vaquié (2007)、Lowen (2008) | 下表の既存入力に加え、実perfect核のExt²障害、Ext¹による既存核の剛性、targetのKSによる障害変化を使う。gPg⁻¹≃Pから障害を固定部分に入れる。HH³消滅・形式hullのprorepresentability・有限群関係のcoherent liftを仮定しない。TV Corollaries 3.21–3.22（436頁）のétale locally BGm-gerbeとLemma 3.25を相対核に適用 |

**原典の表示上の注意。** BFK出版版83頁の孤立特異点の場合の簡略表示に残る奇数項は、84頁のKoszulコホモロジーの次数零集中と整合しない。本稿は82頁の一般式と証明から偶奇を追う。Kuznetsov 0904.4330 Theorem 8.8(i)の和の添字も定義α_E^iと証明に合わせて読む。これらの表示を未検証のまま数値だけ移してはいない。

**近接するTorelli研究。** [Lin–Rennemo–Zhang, arXiv:2408.08266v1](https://arxiv.org/abs/2408.08266v1) のIntroductionとTheorem 1.4 (=4.12)では、Hochschild–Serre代数・IVHSおよびVeronese二重錐の古典Torelliを確認した。これは本稿のambient Abel変形の全Artin復元やKu固定Plücker錐と異なる問題である。

**同値核の変形に関する直接の先行結果。** Xun Lin–Shizhuo Zhang, *Categorical Torelli and Fourier-Mukai partners of hypersurfaces*, [arXiv:2611.05915v1](https://arxiv.org/abs/2611.05915v1), 2026-11-04、[一次PDF](https://arxiv.org/pdf/2611.05915)。2026-11-30に§2（印刷頁7–11）の仮定・主張と持上げ証明を確認した。§2.1は、滑らかな複素基底上のsmooth projective族と、基底変更と両立するperfectな左右射影核を持つ相対admissible成分を仮定する。Theorem 2.2は幾何KSがHH²全体へ全射なら、一方の幾何変形を指定した同値核を任意の小拡大へ持ち上げる。式(2.8)はtargetの幾何liftの変更によるExt²障害の変化を記述し、Remark 2.3はこの片側の問題にはtarget側のKS全射性だけで足りることと、核のliftのExt¹-torsorを明示する。Proposition 2.4はHH<0=0を加えて、両基底へ滑らかに写る代数的な実同値核族を構成する。

本稿IIの `lem:autoequivalence-fixed-formal-reconstruction` における「実核のExt²障害を幾何パラメータで消す」という一般原理は、この先行結果と重なる。本稿ではsourceに実際の非可換smooth proper dg変形を許し、HH¹剛性と持ち上がった自己同値によって障害を固定部分へ入れる。特にn=3では幾何KSは全HH²へ全射せず、rotation固定部分への同型を用いるため、上記定理の直接適用ではない。framed companionの一意性、全ambient Abel変形への適用と形式ファイバーの決定を含めて寄与を区別する。この一次資料の確認は、Lin–Zhangの全結果の独立検証や本稿の包括的新規性の確定を意味しない。

### Kuznetsov成分：曲面の変形、局所幾何化、古典Torelli

以下の一次本文と適用条件を確認した。曲面の基本入力は2026-11-20〜21、AKO・相対周期の再確認、WahlおよびDolgachevの弱del Pezzoの入力は2026-11-29に確認した。主証明はkuznetsov_surface.tex、kuznetsov_relative.tex、kuznetsov_shadow_obstruction.tex、kuznetsov_cyclic_fibres.tex、kuznetsov_intrinsic_period.tex。全次元の多重巡回二次差と次数1のFermat厳密環はkuznetsov_multicyclic.tex、次数2の全次元厳密環はkuznetsov_fermat_plucker.tex。Ku固定の全Artin正規形はkuznetsov_gluing_normal_form.tex、一般一節点での延長判定はkuznetsov_nodal_extension.tex・kuznetsov_degree_one_nodal_extension.tex、実際の多項式延長と全曲面のHessian公式はkuznetsov_shadow_polynomial_extension.texに置く。共変式の分類と零方向の幾何はkuznetsov_hessian_rigidity.tex、kuznetsov_hessian_counterexample.tex、kuznetsov_degree_one_candidate_geometry.tex、有理数上の実orbit較正はkuznetsov_orbit_reduction.texを参照する。有限Poisson群の周期による検出限界はkuznetsov_poisson_symmetry_obstruction.texに記す。

| 一次資料と参照箇所 | この研究で使う内容と限界 |
|---|---|
| Kuznetsov, *Hochschild homology and semiorthogonal decompositions*, [arXiv:0904.4330v1](https://arxiv.org/abs/0904.4330), Proposition 8.1・Theorem 8.5、PDF p.23 | Oの右直交のHHは最高polyvectorを除く。証明のAt(O)=0から制限写像そのものを同定する。未確認の刊行先を付けない。Theorem 8.9の三様体の数値と曲面の計算は分ける |
| Orlov, *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*, Izv. Math. 41 (1993), 133–141, DOI 10.1070/IM1993v041n01ABEH002182、[著者掲載PDF](https://homepage.mi-ras.ru/~orlov/papers/1992_Izv_Math.pdf)、Lemma 4.1, p.138；Theorem 4.3, p.139 | smooth projective複素多様体のsmooth中心のblow-up。導来引戻しの完全忠実性・実随伴比較と、例外成分を加えたSODを2026-11-30に原典で再確認した。点縮約の非点模型にも同じ入力を使う。J_i[−1]とO(−2L),O(−L)のHom・積は本稿で直接計算。ここでLは平面の直線で、基本偏極Hと区別する |
| Goller–Lin, *Rank-one sheaves and stable pairs on surfaces*, Adv. Math. 401 (2022), 108322, DOI [10.1016/j.aim.2022.108322](https://doi.org/10.1016/j.aim.2022.108322)、[著者掲載accepted稿](https://yinbang-lin.github.io/goller-lin-rank-one-accepted.pdf)、§2.1、Lemmas 2.1–2.2（印刷頁4）；`GollerLin2022` | 2026-11-30に一次本文を確認。滑らかな複素射影曲面上の自明determinant・c₂≥0の階数一層を、点ideal、零次元torsionを持つ拡大、一次元torsionと商I_W(−D)を持つ拡大に分ける一般記述は既知であり、Lemma 2.1自身はBertram–Goller–Johnson Lemma 4.11を引用する。純階数一層が点idealとなることもLemma 2.2の既知結果。本稿の `thm:ku-simple-acyclic-rankone-classification` は単純性・非輪状性・反標準豊富性からW=∅、Dが(−1)曲線、torsionがO_D(−1)、非分裂拡大の一意性を導く。これらは同補題自体の結論ではないが、包括的新規性は未確認である |
| Auroux–Katzarkov–Orlov, *Mirror symmetry for Del Pezzo surfaces: Vanishing cycles and coherent sheaves*, Invent. Math. 166(3) (2006), 537–582, DOI 10.1007/s00222-006-0003-4、[arXiv:math/0506166v1](https://arxiv.org/abs/math/0506166v1)・[著者PDF](https://homepage.mi-ras.ru/~orlov/papers/hmsratl.pdf)、Theorem 2.5、§§2.1・2.3、Construction 2.9、Remark 2.10 | 40頁の著者稿のp.7、pp.11–14を確認。Theorem 2.5のfull strong例外列は任意の相異なるk点を許し、三点共線の弱del Pezzoにも適用できる。三頂点の積とrank 2条件を持つtailによる有限代数模型を使う。pp.13–14の反標準heartの存在は条件付きであり、任意の有限代数からの無条件のAbel復元として引用しない |
| Dolgachev, *Classical Algebraic Geometry: a modern view*、[著者オンライン稿 CAG.21.pdf](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/CAG.21.pdf)、§8.3、Lemma 8.3.1・式(8.13)（印刷頁419）、§8.3.2（印刷頁425）、確認日2026-11-29、BibTeX key `DolgachevCAGOnline` | 716頁の確認したオンライン稿を参照する。弱del PezzoのH^{>0}(−mK)=0、反標準次元、(−2)曲線の収縮と次数1・2の標準反標準環を使う。2012年刊行本と同じ頁番号であるとは推定しない。AKO変形のorbit格子の自由性、δ₂の正則性やHessian公式は本稿で証明する |
| Toën–Vaquié, *Moduli of objects in dg-categories*, Ann. Sci. ENS 40 (2007), 387–444, [著者稿](https://www.math.univ-toulouse.fr/~btoen/ttt.pdf), Theorem 3.6、Corollaries 3.15・3.17・3.21–3.24、Lemma 3.25 | smooth proper dg圏のperfect対象のモジュライ、接複体RHom(E,E)[1]、simple対象のGm-gerbeと同型類の代数空間。同値が開条件であることは二圏の単位・余単位coneを使って記述する。全dg圏のモジュライの代数性の定理ではない |
| Lowen, *Obstruction theory for objects in abelian and derived categories*, Comm. Algebra 33 (2005), 3195–3223, [math/0407019v1](https://arxiv.org/abs/math/0407019), Theorem B・Theorem 6.10 | Abel変形での導来対象の持上げ。有限coflat次元の定式化と有限Tor次元の双対を区別し、perfect対象に用いる。自己Ext²の障害とExt¹のtorsor |
| Keller–Lowen, *On Hochschild cohomology and Morita deformations*, IMRN 2009(17), 3221–3235, DOI [10.1093/imrn/rnp050](https://doi.org/10.1093/imrn/rnp050), [著者掲載本文](https://win.uantwerpen.be/~wlowen/pdf%20papers/KellerLowenHochDefo.pdf) | 一般のHH²は非曲率Morita変形だけでは捉えられないという制約。今回はtilting対象を実際に持ち上げ、通常代数へ還元する |
| Perry, *Noncommutative homological projective duality*, Adv. Math. 350 (2019), 877–972, DOI 10.1016/j.aim.2019.04.052, [1804.00132v2](https://arxiv.org/abs/1804.00132), Lemmas 4.10・4.15(4) | 線形圏のsmooth proper性の基底変更と許容半直交成分への保存。全対象の有限Extだけでsmoothnessを結論していない |
| Lin–Rampazzo–Zhang, *Categorical reconstruction of del Pezzo surfaces: Hochschild–Serre algebras and spinor modifications*, [2609.10344v1](https://arxiv.org/abs/2609.10344), 2026-09-09、Theorem 1.2・§2.3・Propositions 3.4–3.5・Proposition 4.1・Theorem 4.2 | 次数≤4の滑らかな複素古典del Pezzo曲面はenhanced O^perpから復元される。古典曲面の一意性の入力であり、非可換族の幾何化の存在は別に証明。可換weighted MFのHS積は一般計算の目標。§4のSerre関手によるGeiser/Bertini認識と同変分岐周期も一次本文で確認。相対化・Artin復元と形式的局所Torelliへの適用は本稿で記述 |
| Keller, *On differential graded categories*, ICM Madrid 2006, Vol. II, 151–190, [刊行本文](https://www.imj-prg.fr/wp-content/uploads/2020/prix/keller2006.pdf), §5.1、Theorem 5.2(a) | mixed complexのMorita不変性・加法性。係数基底Rに対する相対HPに適用し、例外成分の奇数部分を除く。絶対HP(-/C)と混同しない |
| Elagin, *On equivariant triangulated categories*, [arXiv:1403.7027v2](https://arxiv.org/abs/1403.7027v2), Theorem 7.1 | 有限群位数が可逆なときのAbel圏と導来圏の同変化の比較。coherentな作用とdg模型を先に構成する |
| Baranovsky, *Orbifold Cohomology as Periodic Cyclic Homology*, [arXiv:math/0206256v2](https://arxiv.org/abs/math/0206256v2) (2002)、Theorem 1 (p.2)、Proposition 4 (p.5) | 体上の有限群同変mixed complexを固定点成分の直和で計算する既知の公式と引戻し自然性。番号は2002年6月30日のv2に固定し、出版版の番号と混同しない。相対基底方向の接続までこの定理単独から結論しない |
| Tabuada–Van den Bergh, *Additive invariants of orbifolds*, Geom. Topol. 22(5) (2018), 3003–3048, DOI 10.2140/gt.2018.22.3003、[刊行PDF](https://msp.org/gt/2018/22-5/gt-v22-n5-p12-s.pdf)、Theorem 1.1、Corollary 1.5(ii)、Example 1.11、式(1.12)、pp.3005–3007 | 引戻しと指標による固定点比較をmixed complexに適用し、係数変更との両立を確認する。本稿の相対化では同じtrace写像を構成し、特殊ファイバーの同型とperfectなconeへの導来Nakayamaを使う |
| Sheridan, *Formulae in noncommutative Hodge theory*, J. Homotopy Relat. Struct. 15 (2020), 249–299, DOI 10.1007/s40062-019-00251-2, [著者掲載PDF](https://www.pure.ed.ac.uk/ws/portalfiles/portal/144440775/1510.03795.pdf), Theorem 3.32、Corollary 4.13 | cyclic homologyにおけるMorita不変性とGetzler接続の自然性。接続とHodge filtrationの両方を残し、特殊ファイバー恒等という標識を利用する |
| Tu, *A remark on the B-model Comparison of Hodge structures*, [arXiv:2404.13805v1](https://arxiv.org/html/2404.13805v1), Theorem 0.1(3)、Lemma 0.1 | modified Todd類の平方根で補正したHKRによる、幾何Gauss–ManinとGetzler接続の族での比較。曲線のH¹上に非自明なTodd補正は残らない。有限Poisson群の節では滑らかな代数族の解析化に適用してから形式完成し、Artin商単独の水平自明化は使わない |
| Fisher, *On binary quartics and the Cassels–Tate pairing*, Res. Number Theory 8, 74 (2022), [DOI 10.1007/s40993-022-00376-z](https://link.springer.com/article/10.1007/s40993-022-00376-z), §2、(1)–(2) | 四次式の不変量I,JとJacobianのWeierstrass式。marked二次類の同定は不変量だけに依存せず、恒等へ還元するMöbius変換も直接記述する |
| Landesman, *The infinitesimal Torelli problem*, [arXiv:1911.02187v1](https://arxiv.org/abs/1911.02187v1), Theorem4.3, pp.5–6 | 曲線の周期写像の微分がSym²H⁰K→H⁰K²の双対である既知の公式の詳しい証明。本稿は分岐曲線の乗法を直接計算し、全古典点のKu変形の形式的閉埋込みへ適用 |
| Dimca–Sticlaru, *Hessian ideals of a homogeneous polynomial and generalized Tjurina algebras*, Documenta Math.20 (2015),689–705, [本文](https://emis.de/ft/9451), (1.2), Remark3.3(iii), DOI10.4171/DM/502 | Hessian小行列式をJacobian idealに加えたHessian algebra。d2候補の階数計算の既存の枠組み。Kuの二次差との同定を述べた文献ではない |
| Gurevich–Howe, *The Pieri Rule for GLn over Finite Fields*, [arXiv:2105.11520](https://arxiv.org/abs/2105.11520), §3.2 Proposition3.2.1 | 複素GLnの古典Pieri則を一次本文で確認。d2の一意な共通Schur因子とd1の重複度に用いる。有限体の主定理を用いるのではない |
| Poonen–Stoll, *The valuation of the discriminant of a hypersurface*, [arXiv:2510.14434v1](https://arxiv.org/abs/2510.14434v1) (2025)、Theorem 1.1 (p.1)、§2 (p.2)、Propositions 5.1–5.2 (pp.5–6) | 判別式の既約性、一般特異超曲面の一節点性、全空間が正則な一節点平滑化で判別式付値が1となることを使う。本稿の普遍Jacobian加群の反射性やカテゴリー的二次差の延長は同論文の結論ではない。番号はv1に固定する。著者の2026年6月30日版では該当命題が5.2–5.3に移動している |
| Wahl, *Simultaneous resolution of rational singularities*, Compositio Math. 38(1) (1979), 43–54、[一次本文](https://www.numdam.org/item/CM_1979__38_1_43_0.pdf)、p.44、Theorem 1.3 (p.46)、§1.4 (pp.46–47) | A₁同時解消の二重被覆とWeyl反射による基底の比較。`rem:ku-nodal-root-lattice-obstruction` では局所形t=q²を用い、曲面の二次変化がroot座標へ正則に持ち上がる条件を本稿で係数比較する。Ku二次差の極消滅、弱del Pezzoの全変形とAKO模型の相対同定をWahlから結論しない |

基本公式、blow-up、tilting変形、perfect対象のモジュライ、同変化、巡回ホモロジーと接続、古典Torelliは先行研究の結果である。本稿はそれらを全O同値を含む具体的非可換族に適用する。中央巡回被覆の分解はstratifying idealを直接構成し、非可換・weightedの場合へ他論文の定理を無条件に拡張していない。巡回族のHess/8、全次元Fermat全tensor、厳密な同時固定環、一般ファイバーの分離は本稿の具体計算と既存原理の組合せであり、包括的な優先権確認は未了である。

**多重巡回族への全次元移送。** `kuznetsov_multicyclic.tex` は、本稿の `lem:ku-central-cyclic-sod` を中央変数ごとに反復する。指定したcoherentなμ_m^(n−1)作用と特殊ファイバーの標識を出発点とし、比較核の同変化の誤差を1+m_Rの群cohomologyと平均化で消す。SODの埋込みと内部shiftの可換性を確かめ、Kellerの加法性から奇数相対HPをpoint楕円曲線のH¹と巡回群の非自明指標表現のtensor積へ同定する。Sheridanの鎖写像の自然性とTuのTodd補正付き比較を使い、接続・Hodge filtration・特殊ファイバーの恒等標識を保持したまま、既存のpoint曲線計算を全nのcompanionへ移す。体上のHPの次元計算や曲面のtilting模型だけから高次元の結論を出していない。

`thm:ku-fermat-general-quadratic` の全方向式はこの明示値と対角巡回指標から決まる。d1の全nでの正確な同時固定環 `C[[D]]/(D_i²)` は全高次項の指標排除とNakayama、d2三様体の長さ35の環は被覆対合による偶数性・平方零環上のPlücker乗法・Nakayamaによる本稿の直接証明である。既存の少数変数の二次有限決定性を全nへ無条件に延長したものではない。全nの古典companionとshadowの非一致と、無標識の通常Kuの非一致は区別し、後者の高次元での具体的結論は上記nc-cubicの古典次数1三様体Torelliを入力とする。

LRZの低次数HS積は**可換**重み付き多項式環上のgraded matrix factorizationsとdiagonalに依存する。非可換AS環上の積やPBW完全対称化との乗法互換性は同論文に含まれない。本稿の非保存性の証明は、その未確認の乗法互換性を使わず、標識付き同変周期と楕円曲線の局所Torelliで行う。曲面の一般全方向二次公式は下記の境界延長と有理較正によって得た。非可換HS積、高次元の一般係数二次公式、高次復元射の一般式は未解決として研究ノートに保持する。

**Ku固定のArtin正規形とAKOの範囲。** 三頂点とtailの有限代数はAKOの既知の模型である。本稿の [kuznetsov_gluing_normal_form.tex](../papers/sections/kuznetsov_gluing_normal_form.tex) は、可換交代積の近傍でU・Wの基底を変更し、積を `C(v)+Hess(P)(v)` に一意に規格化する。行列式条件は `Ψ(P)(p_i)=0`、`Ψ(P)=P+det Hess(P)/6` であり、Ψの形式逆によって三次形式の線型空間 `L_p=H⁰(X,−K_X)` と同一視される。持ち上げた強例外列・固定corner・Abel変形のHochschild比較・形式逆写像定理を用い、これがKuを固定する**全ての通常Artin Abel変形の標識付き同値類**を表すことを証明した。次元は次数1で2、次数2で3である。

AKOの条件付きheartの議論からこの全称性を引用してはいない。本稿では既に存在するAbel変形の形式ファイバーから積への写像を構成し、その形式同型の逆によって全Artin商上の存在を得る。有限パラメータ全体でのAbel heart、未切断の高次群oid、大域的な粗ファイバー表示はこの結論に含まない。gluing座標から反標準一次部分への移行と全次数の有限tensor複体を構成し、関係次数4・6までの実orbit積は下記の有限体・有理数上の例で実行した。二次差に必要な生成元の移送は古典正規化に限定できることを下記の対称化補題で証明した。Ψの式を実際のshadowやδ₂の式と同一視せず、一般の高次座標変換の閉公式を得たとも主張しない。

**一般一節点での延長判定。** [kuznetsov_nodal_extension.tex](../papers/sections/kuznetsov_nodal_extension.tex) では、普遍四次式の無限小安定化群のJordan型を調べ、Jacobian加群Mの非局所自由locusの余次元が少なくとも6であることを示す。長さ1の自由分解と深さ評価から無捩れ性・S₂を得て、反射的加群の高さ1交叉表示（[Stacks Tag 0AVB](https://stacks.math.columbia.edu/tag/0AVB)）を適用する。その結果、判別式を反転したMの切断の多項式延長は、既約判別式の一般点における一つのDVR格子への所属と同値になる。Poonen–Stollの入力は、その点を一節点として表し、横断平滑化の判別式付値を1と同定する部分である。

本稿の単純極補正 `C(F)^4 I₃(F)[Q]/Δ(F)` は巡回型locusで零となり、一般判別式点では零にならない。その非消滅と普遍加群の反射性は本文の証明および厳密な有限計算による。これは滑らか部分の自然性や巡回較正だけでは公式が決まらないことを示す。実際のδ₂の極消滅は下記の弱del Pezzoのorbit格子から証明し、Gauss–Manin接続の正則特異性から推測していない。

次数1については [kuznetsov_degree_one_nodal_extension.tex](../papers/sections/kuznetsov_degree_one_nodal_extension.tex) の `prop:ku-d1-universal-jacobian-reflexive` がrank-drop locusの余次元を厳密に8と求め、同じ反射的加群の原理から `thm:ku-degree-one-nodal-extension-criterion` を得る。曲面の既約判別式𝒟₁と楕円pencilの二重判別式との関係 `Disc₁₂(4A³+9B²)=c Res(A,B)³𝒟₁`、𝒟₁の重み120、一般一節点のétale横断chartは、本稿でincidenceと局所Weierstrass準備を用いて証明する。GL₂の指標det⁻⁶⁰は作用gF=F∘g⁻¹の規約である。resultant因子は滑らかな曲面のcusp fibreを含み、曲面の特異境界と同一視しない。`cor:ku-d1-nodal-scalar-calibration` の節点評価c₀は、下記の全公式から1/2となる。その節点でorbit積を別に直接計算したという意味ではない。

**弱del Pezzoからの多項式延長と全曲面の公式。** [kuznetsov_shadow_polynomial_extension.tex](../papers/sections/kuznetsov_shadow_polynomial_extension.tex) の `thm:ku-shadow-polynomial-extension` は、相異なる7点・8点のうち三点だけが共線となる配置因子で一般一節点の判別式を支配する。AKO Theorem 2.5を弱特殊ファイバーに適用し、Dolgachevの反標準消滅とperfect Nakayamaから、S=κ[[q]]、R=S[h]/(h³)上の有限逆Serre orbit cornerを自由にする。単元だけを使う古典正規化と二次対称化補題により、F+hf₁+h²f₂をq正則に得る。crepant収縮と残差2形式で全Poisson方向の格子を比較し、一般節点の自由Jacobian商による像の飽和からf₁=vFを正則なvで解く。これが二次類のDVR正則性を与え、付値比較と反射性により全係数へ延長する。支配DVRの分岐指数を厳密に2と求めることは不要である。

genericのKu固定比較には、関係次数までの有限行列・単元minor・必要な有限étale拡大を配置因子の有限型近傍へ広げ、滑らかな複素閉点での既存Artin普遍性と二次テンソルの代数性を使う。弱特殊ファイバーのAbel heartを仮定せず、任意の拡大体上への普遍性も暗黙に輸入しない。多項式共変式の分類と下記の有理較正を合わせた `thm:ku-surface-hessian-formula` は、全ての滑らかなd1・d2曲面に対してδ₂=H₁、δ₂=Q₂/8をそれぞれ与え、d1の係数sは0となる。一般階数は3・6で、`cor:ku-generic-surface-square-zero-intersection` の同時固定環の長さは3・4。`cor:ku-actual-degree-one-null-direction` の短い滑らかな例では実際のδ₂が零となる。高次元の一般係数公式へは拡張していない。

Wahlの局所同時解消を使う `rem:ku-nodal-root-lattice-obstruction` は、t=q²の下で `t_h=q²+h²c(q)` が恒等へ還元する正則なq_hの二乗となる条件をc=2qbと計算する。cが偶ならq²で割り切れる必要があり、c(0)≠0の曲面側の正則二次変化はroot格子へ持ち上がらない。上の延長証明が構成するのは特異反標準模型のshadow族であり、h方向へ同時解消を持ち上げない。従ってこの障害と実際のδ₂の多項式延長は両立する。

**有限Poisson群の奇数周期による検出限界。** [kuznetsov_poisson_symmetry_obstruction.tex](../papers/sections/kuznetsov_poisson_symmetry_obstruction.tex) は、非零Poisson構造の零因子Eが滑らかな楕円曲線である場合に限る。固定した有限群 `G⊂Aut(X,π)` に対し、非単位元の固定曲線はEに含まれ、`K=ker(G→Aut(E))` は中心巡回群、商は `E[d]` の部分群となる。滑らかな代数曲線上の射影族の形式完成について、上記固定点公式を相対trace・導来Nakayama・Sheridan/Tuの接続比較で相対化する。EとG作用を標識付きで固定すれば、Kuの奇数相対周期は `H¹_dR(E)^(⊕(|K|−1))` という定数のfiltered flat moduleになる。

次数1では `R_D=4A D²A−3(DA)²=(ℓ_D²/3) det Hess(A)` に沿う古典族 `F+tR_D=0` が、元の全ての有限Poisson群について同じ幾何作用とEを保つ。この族は各群の奇数同変周期には見えないが、`[R_D]≠0` なら内在的Bertini周期には局所Torelliにより見える。Bertini作用はPoisson方向に−1で作用し、ここで許した群には属さない。この結論は同変圏自体・全ての高次近傍・実際のNC二次差の不変性を述べない。

次数2のHessian共変式の非消滅には、Eisenbud–Ulrich, *Duality and socle generators for residual intersections*, J. Reine Angew. Math. 756 (2019), 183–226, Appendix A, Theorem A.5（[著者稿](https://www.math.purdue.edu/~bulrich/papers/Duality-and-Socle-180119.pdf) Theorem 8.5）のArtin完全交叉のJacobian socle定理を使う。同論文の入力は共変式の性質であり、実際のδ₂=Q₂/8との同定は本稿の `thm:ku-surface-hessian-formula` による。

**反標準乗法の有限複体と一次の規格化。** [Keller, *Deformed Calabi–Yau completions*](https://webusers.imj-prg.fr/~bernhard.keller/publ/KellerDeformedCYCompletionsAuthor.pdf), J. reine angew. Math. 654 (2011), 125–180, DOI 10.1515/CRELLE.2011.031、arXiv:0908.3499の§3.3（inverse dualizing complex）、Lemma 3.4（体上のinverse Serre）、§4.1（tensor dg代数）を確認した。これらは既知の一般原理であり、本稿はAKO型の最小Koszul bimodule解消を明示し、Artin係数上でAᵉ双対・有限R射影性・評価写像を用いて相対版を証明する。deformed Calabi–Yau性は用いず、変形パラメータを任意に選べるという主張もしない。B₁≅T_PZ_pと明示的な二次補正、有限乗法複体は `kuznetsov_orbit_compute.tex` に置く。一般的な反標準環やtensor dg代数の新構成とは主張しない。

`kuznetsov_gluing_poisson_scale.tex` ではAKO Theorem 2.5・§2.3の三頂点を標準Beilinson列へmutationし、右加群積の初commutatorと射影化からμ=C+h Hess(Q)のPoisson方向が6Qであることを証明する。Abel Hochschild比較にはLowen–Van den BerghのTheorem 4.1.3・Theorem 6.1・Corollaries 7.7.2, 7.8.2の自然性を用いる。一次資料の対象箇所を2026-11-29に確認した。1/6の規格化は一次方向のものとして明示し、shadowの高次座標へ拡張しない。

`kuznetsov_shadow_extraction.tex` の核計算は、本稿の既存中心商正規形を入力とする初等的な線型代数である。`lem:symmetrization-identity-lift-second-jet` は、Jordan積のassociatorが二重commutatorであることから、hで恒等へ還元する生成元変更と完全対称化がmod h³で可換することを証明する。従って `prop:ku-shadow-classical-normalization-suffices` により、古典生成元とPoisson方向を正規化すれば任意の非可換liftから二次差を回収できる。高次の非可換生成元を全て正規化する必要はないが、古典還元で非線型な変更を未処理にした場合には適用しない。一般r+2精度補題により、mod h⁵の比較では生成元のmod h³での一致が十分となる。古典還元だけの一致で高次jetまで一致すると仮定してはいけない。PBW検査例は本稿の `thm:explicit-finite-pbw-casimir` の既知中心式の特殊化であり、δ₂=−[f₂−v(f₁)/2]には一次座標変更f₁=vFの補正を含める。

**有理数上の実orbit較正と独立証明書。** `kuznetsov_orbit_reduction.tex` の `prop:ku-orbit-rational-hessian-calibration` は、d1のmoment配置 `p_i=[1:i:i³]`（i=1,…,8）、`Q=v₀²v₂−v₁³`、`μ=C+(h/6)Hess(Q)` について、関係次数6までの実orbit積と22×23の対称化核を有理数上で計算する。f₁=vF、δ₂−H₁=wFの全係数恒等式、Jacobian階数15、δ₂=H₁≠0、[R₁]≠0と、D=∂xを識別する一次交換子を確認した。この一例と多項式分類から `cor:ku-degree-one-extension-forces-hessian` がs=0を強制する。一般公式を有限個の例だけから推測していない。

証明書 [ku_degree_one_shadow_qq.json](../computations/certificates/ku_degree_one_shadow_qq.json) は、[独立checker](../computations/verify_kuznetsov_shadow_certificate.py) の標準ライブラリFractionによる別の行消去で検査した。検査対象は三段の核方程式・古典核の階数・Jacobian恒等式と非消滅であり、orbit全体の独立再生成ではない。Python-FLINTによるd1有理数実行では `--no-chain-check` で巨大な全鎖展開の再検査だけを省略し、単元消去の一般証明と同じmoment配置の有限体上の全鎖検査を使う。d2のseed1729の既存7点・第一三次基底・scale1/6では、m≤4の全鎖検査を有効にした有理数上の21×22核計算も成功した。d2有理数結果に、d1証明書と同じ独立Fraction再監査を済ませたとは記さない。

有限体F_1000003の旧seed1729・先頭7点／8点の各一例は `μ=C+h Hess(Q)`（幾何方向6Q）であり、新しいmoment配置・scale1/6の較正とは区別する。旧有限体計算も全鎖検査と独立行消去でδ₂=Hess/8、d1の[R₁]≠0を確認した計算的観察として保持する。境界checkerはPython 3とSymPy 1.14.0を使用するため、計算資産全体を標準ライブラリのみとは記載しない。

**本稿の範囲と未解決点。** 曲面の二次有限決定性は少数変数の偶写像とArtin完全交叉から証明し、高次元の厳密環には上記の追加指標・Plücker計算を用いる。内在的対合、曲線の周期微分、固定点公式、反射的加群、同時解消の一般原理は上記の既知結果である。多重巡回全nのHess/8とFermat全tensor、両次数・全nのFermat厳密環、固定nc-cubic入力を使う三様体の無標識Ku不一致、両次数の一般節点DVR判定と極消滅、全曲面のHessian公式、d1の判別式因子と根格子障害、古典正規化のみからの二次jet回収は本文で証明する。残る課題は、高次のgluingからshadowへの係数変換、実際の零二次方向での高次障害、高次元の一般係数公式、stack降下と境界全体である。偶Poisson座標の直線p=hπでは四次が次の候補となるが、補正p=hπ+h²π₂+…を許せば混合二次からh³も生じ得る。既存の非可換曲面・周期・変形理論との包括的な優先権調査は未了である。

### 混合核による幾何的開性と比較射の延長障害

一次資料確認日：2026-12-01（JST）。II `kuznetsov_geometric_locus.tex` は任意局所Noether複素基底上の相対smooth proper dg族を扱う。Toën–Vaquié, *Moduli of objects in dg-categories*, Ann. Sci. ENS 40 (2007), 387–444, DOI [10.1016/j.ansens.2007.05.001](https://doi.org/10.1016/j.ansens.2007.05.001) の [刊行PDF](https://www.numdam.org/article/ASENS_2007_4_40_3_387_0.pdf) で、Corollary 2.13（p.408、smooth properからfinite type）、Theorem 3.6、Corollaries 3.15・3.17（p.431、局所有限表示と接複体）、Corollaries 3.21–3.22（p.436、simple対象とétale局所BG_m）、Lemma 3.25（pp.437–438、単位・余単位による可逆核の開性）を確認した。Corollary 3.24の体上の自己同値群だけを任意基底の混合核に読み替えてはいない。

Lowen, *Hochschild cohomology, the characteristic morphism and derived deformations*, Compos. Math. 144 (2008), 1557–1580, DOI [10.1112/S0010437X08003655](https://doi.org/10.1112/S0010437X08003655) の刊行版 Theorem 4.8（p.1574）はcharacteristic morphismと対象持上げ障害を同定する。これはpartial dg deformationを扱うTheorem 4.18とは別の参照である。本文では既存のMorita核の微分の平方の誤差を使い、target変更によるExt²障害の差が古典KSで測られることを明示する。新しい適用は、次数1・2曲面の全KS同型とHH¹=0を合わせ、scalarを除いた混合核空間E_V→Sのétale性と全幾何的locusの開性を得る点にある。

IIIの全許容Abel問題への適用では、相対smooth性を任意M族へ自動転用しない。Iのcompact持上げ、IIIの七軌道還元生成でArtin族の対角を先にcompactとし、IIの定理で実局所核を得る。任意係数体のsmall extensionと有限étale降下、Iのaffine有限表示な混合対角を合わせる。形式判定には Stacks [02HX](https://stacks.math.columbia.edu/tag/02HX)、[02HY](https://stacks.math.columbia.edu/tag/02HY)、係数体には [0321](https://stacks.math.columbia.edu/tag/0321)、monomorphismから開埋込みには [05W5](https://stacks.math.columbia.edu/tag/05W5) を用いる。全Mの代数性は入力にしない。

全幾何化部分の粗空間の非quasi-affine性と、Θの正則延長の不存在には、閉点のresidual gerbe [0H27](https://stacks.math.columbia.edu/tag/0H27)、有限慣性のKeel–Mori [0DUT](https://stacks.math.columbia.edu/tag/0DUT)、有限型性・分離性 [0DUW](https://stacks.math.columbia.edu/tag/0DUW)、properかつquasi-finiteならfinite [0A4X](https://stacks.math.columbia.edu/tag/0A4X)、quasi-affine射の合成 [03WN](https://stacks.math.columbia.edu/tag/03WN) を用いる。固定companionのファイバーから粗空間への有限性を直接証明するので、粗空間と非平坦基底変更の可換性は仮定しない。affineな古典・Poisson粗空間と有限群sliceは、本ノート冒頭の固定 `PoissonDP` 入力（定理9.2、`thm:affine-coarse-moduli`）で確認した。

IVのshadow非延長は、上の完備楕円曲線に既存Fermat二次式を加える。有限群の不変環への非定数形式弧の制限を、軌道積多項式による整性で直接証明する。粗商上で二次係数が非零だとは主張しない。DVR三次軌道のSmith形は既知の線形代数であり、Fitting idealの基底変更は Stacks [07ZA(3)](https://stacks.math.columbia.edu/tag/07ZA) による。本研究の寄与候補はこれらを実軌道と幾何的Abel充填の排除へ接続することである。以上の組合せの包括的新規性は未確認であり、既知一般原理自体の優先権を主張しない。

### 相対Hartogs・アフィン化・極の最大定義域

全幾何的Abel部分の関数の正本はIII [幾何化Abel開](../papers/sections/kuznetsov_gluing_geometric_boundary.tex) の `lem:ku-relative-hartogs-functions` 以降。平坦局所Noether準同型の深さ加法は Stacks [0337](https://stacks.math.columbia.edu/tag/0337)、補集合上の深さ≥2からF→j_*F|_Uの同型は [0E9I](https://stacks.math.columbia.edu/tag/0E9I)。除いた点は滑らかな相対二次元ファイバーの閉点なので深さは少なくとも二となり、非被約・非正規基底でも適用できる。proper・flat・有限表示で幾何学的被約連結ファイバーならf_*O=Oが任意基底変更に両立するという [0E0L](https://stacks.math.columbia.edu/tag/0E0L) と合わせ、companionの普遍的相対アフィン化を得る。粗空間には非平坦基底変更の互換を仮定せず、普遍性から大域関数環と古典粗アフィン化を認識する。

正規Noether環の高さ一局所環による交叉表示は [0AVB](https://stacks.math.columbia.edu/tag/0AVB)。有限生成affine座標の極の台の合併を除くと、粗比較射の最大正則域を得る。生成系に独立なのは被約な極の台であり、重複度の和や固定曲面への非平坦制限の可換性は主張しない。局所cohomologyの完全列 [0A39](https://stacks.math.columbia.edu/tag/0A39) とČech表示 [0952](https://stacks.math.columbia.edu/tag/0952) により固定ファイバーのH¹(O)は無限次元で、次数零の普遍性はcohomological affinenessではない。上記六箇所は一次本文を直接確認した。Hartogs、相対Spec、正規性の原理は既知であり、本研究では幾何的Abel分類と比較射に適用している。組合せの包括的新規性は未確認。

### 平方Grassmann写像と次数2の全次元Fermat固定環

Devriendt–Friedman–Reinke–Sturmfels, *The two lives of the Grassmannian*, Acta Universitatis Sapientiae, Mathematica **17**, article 8 (2025), DOI [10.1007/s44426-025-00007-x](https://link.springer.com/article/10.1007/s44426-025-00007-x), [arXiv:2401.03684](https://arxiv.org/abs/2401.03684)。2026-11-29に刊行版の一次本文を確認した。**刊行版** Definition 3.2 は座標ごとの平方写像の像である squared Grassmannian を定義し、Proposition 3.3 はその次数と、証明中で射影平方写像の一般次数 `2^(N−1)` を与える。Theorem 3.5 は rank 2 の場合の素イデアルを、対称零対角行列 `(q_ij)` の4×4小行列式で記述する。arXiv v2では命題3.2・定理3.4であり、番号を混同しない。

本稿の `C_N=C[p]/I_(2,N)`、`A_N=C_N/(p_ij²)` は、有限なアフィン平方写像 `Spec C_N→Spec C[p_ij²]` の頂点ファイバーである。この像の名称・定義方程式・一般次数は上記の既存研究に帰属する。本稿の `thm:ku-fermat-two-exact-all-dimensions` は、全nの標識付きKu/shadow同時固定環が、高次項を含めてこのA_Nに同型となることを証明する。証明には平方零Plücker環のサイクル・二三角形消滅、全Jacobian指標の不在、既存の自然なPoisson錐比較、Nakayamaを使う。像の既知の定理だけからカテゴリー的同定を推論していない。

`prop:ku-fermat-two-small-hilbert` の n=4,5 の長さ161,716は、全次数の関係行列を有理数で正確に消去した結果である。n≥3の最高非零次数nと冪零指数n+1は一般の証明を持つ。アフィン平方写像の一般次数は尺度の二つの平方根を含め `2^N` となるため、N=4,5,6の頂点長35,161,716はそれぞれ一般次数16,32,64より大きく、これらでは頂点で非平坦となる。これはPoisson比較射の次数4とは異なる。一般Hilbert関数は `kuznetsov_plucker_hilbert.tex` で決定した。環の組合せ論自体とカテゴリー的適用について、包括的な優先権確認は未了である。

全Hilbert公式で使う最高ウェイトの生成は、Bedratyuk, *A note about the Nowicki conjecture on Weitzenböck derivations*, Serdica Math. J. **35** (2009), 311–316、[刊行PDF](https://www.math.bas.bg/serdica/2009/2009-311-316.pdf), **Theorem 3, p.314**にある。標数0で `ker(Σs_i∂_(t_i))=C[s_i,s_it_j−s_jt_i]` とする定理である。同著者の *Weitzenböck derivations and classical invariant theory, II: The symbolic method*, Serdica Math. J. **37** (2011), 87–106、[刊行PDF](https://www.math.bas.bg/serdica/2011/2011-087-106.pdf), **pp.91–93**も、最高ウェイト・不変式と括弧の生成・関係を明記する。両一次資料の該当箇所を2026-11-30に確認した。本稿ではその平方零商をグラフの消滅で計算し、全多重次数式と三角形socleへ結ぶ。N≤7のQQ計算と全Nの証明は別であり、平方零商の包括的新規性は未確定である。

通常のPlücker環の全多重次数Hilbert関数は、Hering–Howard, *The ring of evenly weighted points on the projective line*, Math. Z. **277** (2014), 691–708、DOI [10.1007/s00209-013-1272-4](https://doi.org/10.1007/s00209-013-1272-4)、[著者最終稿](https://www.pure.ed.ac.uk/ws/files/16949586/The_ring_of_evenly_weighted_points_on_the_projective_line.pdf)、**Theorem 1.1、Proposition 3.2、Remark 3.3**にある。2026-11-30に一次本文を確認した。同文献は全座標平方を零とする商を取らない。例えば多重次数(2,2,2,2)は通常環では3次元、本商では0である。通常環のHilbert公式、平方Grassmann写像の像の次数、本稿の頂点Artinファイバーの長さを区別する。今回確認した近接資料では本商の全公式との直接の重複は見つからなかったが、これを新規性の確定とは扱わない。

### 二次零方向の形式分類と四次障害

`kuznetsov_null_higher.tex` の三型正規形は、二次イデアル `(ab,b²)` を持つ偶形式写像の局所可換代数の議論であり、一般の分類としての新規性を主張しない。奇な形式Morse正規化と一変数級数の消去で証明し、既存の特異点分類表へ未確認の帰属をしていない。短い曲面の二次階数2・μ3指標次元(3,2,3)・四次商の汎関数 `Λ=2c_(x²u⁴)−210c_(x⁵u)+21c_(yx²u²)` は本稿の直接計算である。

`kuznetsov_shadow_extraction.tex` の一般r+2精度補題は、Jordan積の結合子が二重交換子となる恒等式から証明する。四次核の回収には生成元を二次まで非可換正規化すれば足り、可換方程式の逐次exp補正を含めて `−Λ(G₄)` を抽出する。同じ二次テンソル・偶性・μ3・滑らかなretractionを持つ長さ5/8/無限長の形式模型があるため、これらの構造だけで実四次値は決まらない。短い例の非消滅は `kuznetsov_short_fourth.tex` の実orbit計算と標数0への持上げによる独立の入力である。

`kuznetsov_null_incidence.tex` の節点は、全係数の二次零条件・線型syzygy・明示群sliceの有理数計算から得る。形式Morse補題と非分裂節点の二次形式による分類は既知であり、[Stacks Tag 0C46](https://stacks.math.columbia.edu/tag/0C46), Lemma 53.19.3とRemark 53.19.8を2026-11-30に一次本文で確認した。本稿の具体的内容は二次形式S²+222T²、分裂体Q(√−222)、残余μ₆作用、二代数分枝の明示式である。相対四次切断は本稿の有限型étale companionと有限jetから構成し、rank 2零incidenceの非零開上で長さ5を族にする。有限型chart上の局所構成を未証明の大域stack降下へ読み替えない。この特定incidence・相対固定環の包括的な新規性調査は未完了である。

### 二次零incidenceの大域整性に用いる既知の原理

係数incidenceの具体的resultant、絶対既約な主曲線、補集合11軌道、trace零の5軌道と一般長さ5への帰結は本稿の `kuznetsov_null_global.tex` に証明を置く。包括的な優先権・既存の曲線分類との同一性は未確認である。syzygyの常微分方程式形を既知の可積分系と同一視する根拠は得ていない。

一般の可換環論は [Stacks Tag 00SC, Lemma 10.135.4](https://stacks.math.columbia.edu/tag/00SC)（余次元個の生成元による局所完全交叉判定）、[00SB, Lemma 10.135.3](https://stacks.math.columbia.edu/tag/00SB)（局所完全交叉⇒Cohen–Macaulay）、[031R, Lemma 10.157.3](https://stacks.math.columbia.edu/tag/031R)（R₀とS₁による被約性）を一次資料で確認した。適用は滑らかな係数開内の有限型QQ代数と、その代数閉体への基底変更である。

有限体の既約性証明書はFrobenius剰余とBézout恒等式からなる。`x^(q^n)−x` の因子次数による判定は本文にも短い証明を置き、[FLINT公式文書のRabin判定](https://flintlib.org/doc/algorithms/polynomials/irreducibility.html)と照合した。これは一般アルゴリズムであり、本稿固有なのは法71の具体的多項式と、互いに素な部分次数17・10を使う絶対既約性への帰結である。

### 実粗零曲線・束の降下・点加群の周期化

- Alper, *Good moduli spaces for Artin stacks*, Ann. Inst. Fourier 63 (2013), no. 6, 2349–2402, DOI [10.5802/aif.2833](https://doi.org/10.5802/aif.2833)。[著者本文](https://maths-people.anu.edu.au/~alperj/papers/gms.pdf)のRemark 4.11・Lemma 4.14は不変idealによる閉部分のgood moduliを、Theorem 10.3は束の降下と閉点stabilizerの自明作用の同値を与える。本研究では全null方向の閉埋込みと古典affinecoarseを組み合わせて実粗曲線を構成し、四次値束の非自明指標を計算する。これらの一般降下原理を新規結果としない。
- Stacks [Tag 0E25](https://stacks.math.columbia.edu/tag/0E25) は閉部分の有限貼合せ、[Tag 0C1H](https://stacks.math.columbia.edu/tag/0C1H) は通常節点と正規化の構造。種数9正規化の二点を同一視し、算術種数10の完備化と導手を得るために使う。弱三次曲面上の別の節点模型と同一視しない。
- Eisenbud–Peeva, *Minimal Free Resolutions over Complete Intersections*, LNM 2152, Springer, 2016, DOI [10.1007/978-3-319-26437-0](https://doi.org/10.1007/978-3-319-26437-0)。[著者本文](https://pi.math.cornell.edu/~irena/papers/ci.pdf) Construction 4.1.3・Proposition 4.1.4、印刷pp.36–37を確認。正則列上の有限自由解消と高次ホモトピーからShamash自由解消を得る既知結果である。本研究では平方零のホモトピーを明示し、実際の生成次数から点MFの内部シフト(2)を決定する。既存Orlov窓の規約、基点での独立確認と区別して示す。

2026-11-30に上記一次本文・出版社書誌を確認。13点境界、安定化群指標、追加四次共変式とMFシフトの具体的な計算の包括的新規性・優先権は未確認である。実NC四次値の追加計算は含まない。

### 内在的coneと三点較正の既知入力

Rains, *The (noncommutative) geometry of difference equations*, [arXiv:2504.16187v1](https://arxiv.org/abs/2504.16187v1), 22 April 2025, DOI 10.48550/arXiv.2504.16187。2026-11-30にTheorem 11.31の仮定・証明、Lemmas 11.29–11.30、Remarks 1–3を一次本文で確認した。非可換平面・Hirzebruch曲面の反復blow-upに対する古典companionと反標準線束による貼合せは既知である。Remark 3の任意形式変形への示唆を、本研究の全Artin比較の証明として引用しない。Hesse行列の余核を−3qとする直接計算はこのqとの比較入力であり、右Kuへの尺度一致は未証明。

Eisenbud–Peeva Remark 4.1.5は、Koszul解消とShamash構成から得る剰余体のTate解消を説明する。これを重み(1,1,2,3)、関係次数6で使い、基点における六対象のHom次元を求める。Serre coneの具体式と六対象への還元は本稿で証明し、113次元のcohomologyをstrict dg模型と同一視しない。

多項式四次候補の分類はGL₂共変性・重みと二つのEuler/Jacobian恒等式から本文で証明する。六次元空間、指定巡回較正の五次元核、三つのμ4点への同時評価の単射性は厳密有理計算を伴う。一般の共変式理論の新規性は主張せず、この具体的較正の包括的優先権調査も未了である。μ4点の有限体blow-downは既存の収縮・交比・Henselの原理を使う具体的入力であり、それ自体は実四次障害の計算ではない。

### 整な種数1曲線のAbel対応と点模型

Altman–Kleiman, *Compactifying the Picard scheme*, Advances in Mathematics **35** (1980), 50–112, DOI [10.1016/0001-8708(80)90043-2](https://doi.org/10.1016/0001-8708(80)90043-2)。**Example 8.9(iii), pp.109–110**を2026-11-30に著者提供の[原論文](https://www.academia.edu/8352692/Compactifying_the_Picard_scheme)で確認した。平坦・有限表示・局所射影的で幾何学的に整な種数1ファイバーを持つ族では、第1 Abel射が次数−1のcompactified Picardと同型となる。滑らかな基点で捩れば次数0となる。このAbel対応の新規性を主張しない。

本稿の `prop:ku-point-gluing-integral-fibres` は、次数1 del Pezzoの全反標準曲線の整性と基点の滑らかさを確認し、上の対応を `N_p=T(I_p)` と結ぶ。個々の層の証明にはχ(q(−p₀))=−1、H⁰=0とcoherent Serre双対を用いる。[Stacks Tag 0BS2](https://stacks.math.columbia.edu/tag/0BS2), Lemma 53.4.1(5)を同日に確認した。非局所自由な階数1捩れなし層にも適用するため、ベクトル束だけのRiemann–Rochを代用しない。特異点を含むp≠p₀の式と、自明層の右射影が共通のN₀になることを証明する。さらに `kuznetsov_gluing_abel_blowdown.tex` で、固定曲面の点族の開埋込みと、相対Abel族の左右射影の線束差、基点blow-upの収縮、開部分のgerbeを同定する。Abel対応とモジュライの一般表現可能性を本稿の新規結果とはしない。全自己同値商・companionの大域降下は含まない。

Toën–Vaquié, *Moduli of objects in dg-categories*, Ann. Sci. ENS **40** (2007), 387–444、[刊行PDF](https://www.numdam.org/article/ASENS_2007_4_40_3_387_0.pdf)は、**§1の規約、p.394**で基礎環kを一般の可換環とする。**Corollary 2.13, p.408**はsmooth proper dg圏が同論文の有限型条件を満たすこと、**Theorem 3.6, p.422**は有限型dg圏の対象stackがlocally geometricかつ局所有限表示であることを与える。Corollaries **3.15, 3.17, 3.21–3.22**, pp.431–432,436は、その通常stack、接複体RHom(E,E)[1]、universally negative-Ext-freeかつscalar Endのsimple locus、その同型類の代数空間へのétale局所G_m-gerbeを記述する。これらの一般基礎環の仮定を2026-11-30に一次本文で再確認した。点族の開埋込みには、本稿でExt²消滅・実KS同型・幾何点の一意性を追加する。普遍族によるgerbeの中立化は、全simple moduliの分離性を意味しない。

同論文 **Corollary 3.24, pp.437–439** は、saturated dg圏Tについて、(i) HH^{<0}(T)=0かつk→HH⁰(T)が同型、または(ii) kが体、の下で、自己同値の同型類のétale層aut(T)が局所有限表示の代数空間となると述べる。体上では群スキームとなる。証明中の **Lemma 3.25, pp.437–438** はsmooth proper dg代数とperfect双加群に対する単位・余単位の二射によって可逆性を判定し、そのconeから自己同値locusの開性を得る。Corollary 3.26, p.439は連結成分の可算性と恒等成分の有限型性を与える。これらの一次本文を2026-11-30に確認した。一般の対象・自己同値モジュライとその剛性は既知入力であり、本研究の新規結果とは扱わない。

固定した複素圏の通常の同型類空間では、上のgerbeを通じて接空間がHH¹となる。[Stacks Tag 0B2G](https://stacks.math.columbia.edu/tag/0B2G), Lemma 33.16.8の接空間によるunramified判定、[Tag 02GU](https://stacks.math.columbia.edu/tag/02GU), Lemma 29.37.15の「局所有限表示・flat・unramifiedならétale」、[Tag 02J6](https://stacks.math.columbia.edu/tag/02J6), Lemma 29.16.10(1)の体上局所有限型スキームのJacobson性を同日に一次本文で確認した。これらを普遍モジュライのétale被覆へ適用し、HH¹=0からaut(T)が離散的étale群であることを導く。任意の係数基底S自体にJacobson性を仮定しない。IIの `thm:surface-ku-hochschild`・`rem:surface-ku-relative-bar` は本件のHH⁰=C、HH¹=0、HH^{<0}=0を供給する。HH²(K)=C⁸は導来接複体の次数1に残るため、導来自己同値stack自体のétale性を結論しない。X自身が動く基底ではflat性は自動でなく、各ファイバーのHH¹消滅だけから同じ相対結論へ進めない。

[相対全自己同値節](../papers/sections/kuznetsov_gluing_relative_autoequivalences.tex) の `lem:ku-autoequivalence-rigidity` はこの既知の一般論の適用である。本件の具体的な群Γ=Aut(X)×Zは `thm:ku-full-autoequivalence-group` から入力し、`lem:ku-standard-kernel-coherence` では実rotation核のAut(X)線型化と正負冪の随伴比較を使う。`thm:ku-relative-full-autoequivalences` のmonoidal stack Γ×BG_mは、代表核の選択だけから合成のcoherenceを推論したものではない。`thm:ku-relative-point-gluing-groupoid` はさらに三角貼合せと相対点開のmonomorphismを使い、O上の実同型を標識した全同値をq=f(p)という離散群oidへ認識する。`cor:ku-fixed-point-gluing-stack` の商は固定Xの局所点模型のstackification [X/Aut(X)] と [U₀/Aut(X)] に限定され、全ncモジュライの被覆・成分性を含まない。一般表現可能性・剛性と、この固定曲面での群・核・点貼合せへの具体化を区別し、包括的新規性は留保する。

### 相対点族・三角gluing・標準heartの認識

古典基底を動かす相対点族では、Toën–Vaquiéの上記Corollaries 3.21–3.22に加え、Corollary 3.29（掲載p.440）のsmooth properスキームの複体モジュライを用いる。基礎環が一般の可換環であることと、Altman–Kleiman Theorem 8.8 / Example 8.9(iii)（pp.108–110）が任意のスキーム基底に適用できることを2026-11-30に一次本文で再確認した。後者の仮定はflat・有限表示・局所射影的・幾何学的に整な種数1ファイバーであり、本稿の相対pencilはこれらを満たす。`kuznetsov_gluing_relative.tex` は `det V≅z*L` と `N^can=N⊗p₂*L⁻¹` を保持し、evaluationから得る随伴射を直接可逆と示す。古典Isomへの自然性と任意非被約基底変更を証明する一方、全nc companionの降下を入力・結論にしない。

| 一次資料と確認箇所 | 本稿での役割と範囲 |
|---|---|
| Orlov, *Smooth and proper noncommutative schemes and gluing of DG categories*, Adv. Math. **302** (2016), 59–105, DOI [10.1016/j.aim.2016.07.014](https://doi.org/10.1016/j.aim.2016.07.014)。[arXiv:1402.7364v5](https://arxiv.org/pdf/1402.7364v5) Proposition 3.8、Theorem 3.25 | 半直交分解からの三角gluingとperfect bimoduleによるsmoothnessは既知の一般論。本稿では相対対角bimoduleの三角形を明示して全X上の族と任意基底変更を構成する。2026-11-30に一次本文と刊行書誌を確認 |
| Bondal–Orlov, *Reconstruction of a variety from the derived category and groups of autoequivalences*, Compos. Math. **125** (2001), 327–344, DOI [10.1023/A:1002470302976](https://doi.org/10.1023/A:1002470302976)。[著者稿](https://homepage.mi-ras.ru/~orlov/papers/rec.pdf) Appendix Definition A.1 / Proposition A.3, pp.14–15 | 豊富列からheartと導来自己同値を認識する先行原理。今回の相対補題はGrothendieck圏の全射的生成系とbrutal切断からaisleを直接回復する。非正則基底上の全coherent対象をperfectとする仮定は置かない。2026-11-30確認 |
| Mattis–Weiß, *The derived ∞-category of Cartier Modules*, [arXiv:2410.17102v2](https://arxiv.org/pdf/2410.17102v2), 17 February 2026、Appendix Proposition A.2, pp.32–33、Remark A.7 | Grothendieck圏からの余極限を保つt-exact導来関手と、heart上の余極限を保つ完全関手の圏の同値。標的t構造のright completeness、left separatedness、filtered-colimit compatibilityを確認して使用。これによりF=D(F^heart)を自然変換・合成・係数作用のcoherenceを含めて認識し、実Abel族とperfect核をČech降下する。著者稿と最新v2の該当本文を2026-11-30確認 |

`kuznetsov_gluing_nc_chart.tex` の具体的な前進は、既存の実companion chartの固定古典ファイバーからS→Xを作り、点族のKS同型でétaleと示して、基点を含むZariski開上の実Abel族へ降ろすことにある。形式同型だけからheartや核の代数化を推論しない。既知のgluing・豊富列・導来普遍性と、この具体的な比較を区別する。最大Abel実現開は、下記の直接証明により全臨界点を避ける。さらに固定した滑らかな複素次数一曲面Xでは、相対section復元により `U_X^Ab=U₀=X\|Z|` と決定する。rotationとshiftによるpoint chartの交差は下記で決定する。固定した複素Xの全自己同値によるchart同一視は例外生成系の認識で得られ、固定圏の相対全自己同値核は上記Toën–Vaquiéの一般論と標準核によりΓ×BG_mへ記述する。X自身も動く次数一曲面族の全核と、実際にétale局所幾何化された残余圏の古典companionの降下は下記の別の証明で扱う。動くXの非臨界点族についても下記の実section復元と許容Abel降下で存在を証明し、比較核の大域化は整数torsor・G_m-gerbeによる必要十分条件を得る。局所幾何化済み許容Abel族では下記の普遍moduliとdeterminantにより両障害が消える。全nc範囲の局所幾何化・被覆、点型認識、包括的新規性の確認は残る。

### 全点の貼合せ変形と点開部分保存同値

Kuznetsov, *Hochschild homology and semiorthogonal decompositions*, [arXiv:0904.4330](https://arxiv.org/abs/0904.4330), Theorem 7.7、Remark 7.8（PDFの印刷p.21）を2026-11-30に一次本文で確認した。二成分の半直交分解に対するHochschild完全列と、貼合せ関手の自己Extによる項の記述が既知入力である。本稿の `prop:ku-point-gluing-hochschild` は具体的な三角対角から複体の完全三角とscalar作用の差を直接導き、全点でのHHと相対束を計算する。`thm:ku-point-gluing-all-artin` の全通常Artin比較は、Toën–Vaquiéの対象持上げ、残余圏の古典復元、相対点開埋込み、比較核のHH¹剛性を追加して証明する。HH³消滅や次元の一致だけを分類の根拠としない。

Bondal–Orlov, *Reconstruction of a variety from the derived category and groups of autoequivalences*, Theorem 3.1（[著者版](https://homepage.mi-ras.ru/~orlov/papers/rec.pdf), pp.11–13）を2026-11-30に一次本文で確認した。canonicalまたはanticanonical束がampleな滑らか射影多様体の自己同値群を扱う体上の先行結果である。本稿の `thm:ku-point-open-equivalence-recognition` は、点開部分と基点対象を用いて残余同値を全導来圏へ延長し、既存の相対heart認識とsection復元から局所Noether基底でIsom×Picを証明する。基底線束・自然自己同型を保持する相対主張を、同文献の一般基底版として引用しない。包括的新規性の確認は未了である。

相対section復元の一次資料として、[Stacks Tag 0C6J, Lemma 29.44.17](https://stacks.math.columbia.edu/tag/0C6J) と [Tag 01QJ, Lemma 28.29.3](https://stacks.math.columbia.edu/tag/01QJ) の本文を2026-11-30に確認した。前者はuniversally closed射と相対ample線束から相対Projによる復元を与え、本稿ではproper射へ適用する。後者はample線束のsection加群からquasi-coherent層を自然に回復し、基底のaffine開ごとに関手Gを古典pushforwardと認識するために使う。スキームの復元と関手の復元を区別する。

### Euler格子とrotationによる点開部分の比較

対象は固定した滑らかな複素次数一del Pezzo曲面X、`K=O_X^perp`、`T=S_K^(-1)[2]`、`N_p=T(I_p)` である。次の既知入力を一次本文で確認した。Kuznetsov–PerryとDolgachevの確認日は2026-11-30、Bertini公式の二文献の再確認日は2026-12-01である。

| 一次資料と参照箇所 | 使用内容と限定 |
|---|---|
| Elagin–Schneider–Shinder, *Atomic decompositions for derived categories of G-surfaces*, [arXiv:2512.05064v1](https://arxiv.org/abs/2512.05064v1)、Lemma 3.17、p.19、`ElaginSchneiderShinder2025` | 2026-12-01に命題と証明の一次本文を再確認。d1の `S_K³≃β*[5]`、d2の `S_K²≃γ*[3]` を直接述べる。Bertini/Geiserの関手恒等式の主引用とする。次数一の証明はsmooth stack P(1,1,2)上の二重被覆を明記している |
| Kuznetsov–Perry, *Serre functors and dimensions of residual categories*, [arXiv:2109.02026v2](https://arxiv.org/abs/2109.02026v2)、§1.6、p.8；§5.1、p.28；Corollary 5.3、pp.29–30、`KuznetsovPerry2021Residual` | 全圏・関手をenhancedとする規約を確認した。weighted-projective stack内の完全交叉のflat二重被覆について、分岐半次数を含む次数和が重みの和以下という仮定の下で残余Serre関手を計算する。d1ではM=P(1,1,2)、分岐半次数3、ind(M)=4、ind(X)=1、残余R_M=0を代入する。固定Xで得るenhanced同型をperfect核として係数拡大する |
| Lin–Rampazzo–Zhang, [arXiv:2609.10344v1](https://arxiv.org/abs/2609.10344v1)、Proposition 4.1と直後のcoherenceの議論、pp.14–15、`LinRampazzoZhang2026` | 2026-12-01に命題と証明の一次本文で同じ恒等式を再確認した。HH⁰=C、HH<0=0の下で、二乗比較のscalar差を平方根で補正して同変同値を得る。線型化の一意性や、Xも動く任意の族での無選択の大域化は述べない |
| Dolgachev, [著者オンライン稿 CAG.21.pdf](https://sites.lsa.umich.edu/idolga/wp-content/uploads/sites/1334/2024/08/CAG.21.pdf)、Corollary 8.1.17とgeometric marking、p.392；§8.2.2・Lemma 8.2.6、pp.398–399；Corollaries 8.2.15–8.2.16、p.403；§8.8.2、p.457、`DolgachevCAGOnline` | Pic(X)=I^(1,8)、反標準直交のE₈格子、O(E₈)=W(E₈)、BertiniのE₈上の作用−1が古典的入力。頁番号はこのオンライン稿に固定する。非対称な残余Euler格子の全等長群を引用だけで結論しない |

[kuznetsov_gluing_numerical_actions.tex](../papers/sections/kuznetsov_gluing_numerical_actions.tex) の `prop:ku-numerical-euler-lattice` と `thm:ku-numerical-euler-isometries` は、整数K₀の階数・第一Chern類・Euler標数による表示とRiemann–Rochから、残余Euler格子を `E₈⊕Z²`、階数二のEuler行列を `H=[[-1,0],[-1,-1]]` と計算する。交代部分のradicalがE₈であるため両因子は内在的に保存され、全整数Euler等長群は `W(E₈)×C₆` となる。`thm:ku-numerical-point-orbit` は実rotationの行列 `M=[[0,-1],[1,1]]` から、全enhanced自己同値による点数値類の軌道が正確に六個であり、rotationによる数値的正規化がmod 6で一意であることを示す。これは古典Picard格子とRRを用いた本稿の直接計算であり、W(E₈)の全ての元の実自己同値による実現や、全自己同値群の分類ではない。

[kuznetsov_gluing_rotation_charts.tex](../papers/sections/kuznetsov_gluing_rotation_charts.tex) の `thm:ku-rotation-point-charts` は、既知の `T³≃β*[1]` と上記の数値作用、点ideal層が非零shiftと同型にならないことから、点開部分とその `T^a[b]` 像の交差を決定する。交差があるのは `a=3r, b=−r` の場合だけで、このときは全点開部分が一致する。普遍点族・係数線・gerbeを保持し、固定Xの任意Noether係数変更と両立させる。従ってrotation・shiftで動く実chartは整数 `a+3b` により区別される。例えば `[2]` は数値類を変えないが点chartを変えるので、六つの数値類から全chartを同一視することはできない。恒等式自体とこの交差判定の基本部分は既知入力の直接の帰結として位置づけ、包括的新規性は別途調査する。

`cor:ku-rotation-standard-subgroup` は幾何学的自己同型、T、shiftが生成する標準部分群をAut(X)×Zと記述する。全自己同値群との一致は、次項のKO分類とtilting代数による独立の証明で得る。点開部分の全安定化群はAut(X)、全自己同値像は整数chart U_mとなる。任意のsimple対象の点認識や、非空交叉だけによる全chartの一致は使わない。

数値節の整数性・RRの符号・交代radical・rank二等長群・実rotation、点chart節のideal層によるshift判定・正規化普遍族・gerbe・パラメータを揃えた三重cocycle・標準部分群の証明は別のAI担当が限定して独立点検した。補助検算ではSymPyの厳密整数演算でPicard基底変更の行列式−1、根Gram行列式1、`MᵗHM=H`、`H^(-1)Hᵗ=M^(-1)`、`M⁶=I` と点類の六軌道を確認し、再現式は [再現手順](../docs/reproduction.md) に置く。有限行列の検算と一般の整数等長群の証明、原稿に記した族の証明、形式証明器による検証は異なる状態であり、形式証明と人間の包括的査読は未実施である。

**全自己同値群と先行研究の留保。** Elagin, *A categorical Torelli theorem for quartic del Pezzo surfaces*, [arXiv:2603.26579v1](https://arxiv.org/abs/2603.26579v1)、Lemmas 2.5・2.18、Proposition 2.12（`Elagin2026Quartic`）では次数四をweighted projective lineの導来圏へ移し、自己同値群とAut(X)からのsplit injectionを扱う。この記述を次数一・二へ転用しない。同稿Introduction p.2では次数一・二を後続研究の対象としている。また、Elaginの[2026-11-12の講演告知](https://www.mathnet.ru/php/seminars.phtml?option_lang=rus&presentid=52682)にはShinderとの共同研究としてsmall-degree del Pezzoの部分圏の自己同値群を計算する旨があるが、具体的次数・群・定理番号や原稿へのリンクはない。[Elaginの著者論文一覧](https://alexeyelagin.github.io/papers/)等の一次著者ページも調べた範囲では、対応する定理本文は未確認であり、告知だけを全自己同値分類の入力にしない。ESS本文の該当箇所と限定全文検索でも今回の `W(E₈)×C₆`・点chart分類は確認できなかったが、未発見を未公表・先行結果の不存在・優先権確定の根拠にはしない。点対象モジュライの一般表現可能性は上記Toën–Vaquiéを用い、同数値類の全simple対象が点族で尽くされるとは主張しない。

### 例外対象分類、全残余自己同値、非点対象

S. A. Kuleshov and D. O. Orlov, *Exceptional sheaves on del Pezzo surfaces*, **Russian Acad. Sci. Izv. Math. 44** (1995), no. 3, 479–513, DOI [10.1070/IM1995v044n03ABEH001609](https://doi.org/10.1070/IM1995v044n03ABEH001609)、[著者PDF](https://homepage.mi-ras.ru/~orlov/papers/1994_Izv_Math.pdf)、BibTeX key `KuleshovOrlov1995`。原ロシア版は1994年58巻3号53–87頁。2026-11-30に英訳の一次本文を確認した。§1.0, p.480の仮定はsmooth projective surface over Cと−K ample。Proposition **2.9**, p.486は例外層が局所自由または(−1)曲線上のO_C(d)であること、Proposition **2.10**, p.487は全例外対象が例外層のshiftであることを示す。Remark **2.5**, p.484で次数1の反標準基点を明示し、Corollary 2.7のrigid層に0次元torsionがない性質を使うため、次数1を除外していない。

[全自己同値節](../papers/sections/kuznetsov_gluing_full_autoequivalences.tex) はこの分類を、既存の整数Euler格子とIIの `prop:surface-ku-tilting` へ適用する。κ正規化後の8個の例外曲線層と2個のrank1対象の像から新しいblow-downを回収し、Ext次数を揃え、評価積の核から平面配置と幾何自己同型を得る。代数作用のinner誤差を除き、ordinary双加群のtruncationでenhanced関手の同型を示す。本稿にこの全証明を置き、固定した複素次数1曲面の全群Aut(X)×Z、数値kernel〈[2]〉、O標識付き点貼合せの古典点軌道分類を帰結する。KOの対象分類、Orlovのblow-up formula、Bertini公式を本稿の新規結果とは扱わない。全群の同じ結論が上記Elagin–Shinderの告知された研究に含まれる可能性は未確認で、優先権・包括的新規性は留保する。

[縮約模型](../papers/sections/kuznetsov_gluing_nonpoint_models.tex) はLπ*の完全忠実性と普遍ideal族から、点idealと同じ数値類・自己Extを持つ非点対象、X開とdegree2曲面Y開の部分交叉、simple moduliの非分離性を証明する。対象stackの局所有限表示・simple gerbe・接複体には上記Toën–Vaquiéを用いる。普遍族の局所二項解消と全剰余体上の単射性からの平坦性には [Stacks Tag 00MK](https://stacks.math.columbia.edu/tag/00MK), Lemma 10.99.7のNoether局所平坦性判定を用い、2026-11-30に一次本文で仮定を確認した。これは数値類・自己Extだけによる点対象の直接認識を妨げる障害として記録し、その例自体の新規性は主張しない。

同じ節の `lem:ku-simple-gluing-second-cone` は、自己ExtがCとW[−1]だけにある一般の貼合せ対象Nに、既存の実Serre coneと単位成分の消去を適用する。`A_N=RHom(S_K N[−2],N)` と二次積から `A_N→W⊗W→B₂(N)` を得て、B₂の次数零集中をA_Nの振幅とH⁰の射の単射性で判定する。縮約対象 `N_E=T Lπ*I_q` では `H⁻¹(N_E)=O_X(−E)`、`H⁰(N_E)=O_X(L−E)`、随伴により `Hom(Lπ*I_q,O_X(−E))=C` となるので、`prop:ku-nonpoint-quadratic-obstruction` は `H⁻²B₂(N_E)=C` を証明する。一次複体は点対象と同じで、最初の負次数は内部次数二である。Iの `def:nc-dp-stack` (2) のexactな反標準自己同値だけで全O標識付き許容Abel実現を排除でき、超曲面表示を仮定しない。さらにKO Proposition 2.10を用い、標識を忘れた圏も滑らかな古典del Pezzo曲面の導来圏ではないと分かる。KOのこの適用箇所も一次確認した。

`cor:ku-contraction-open-abel-locus` が扱うのは、標準点開ν(X)と全ての一本の(−1)曲線の縮約開μ_E(Y_E)の和集合Vである。その中の局所的な許容Abel実現locusは、任意局所Noether基底を含めてν(U₀)に等しい。全simple対象モジュライのAbel locus、一般のheart、弱del Pezzo曲面、別の構造対象を持つnc実現の分類は主張しない。追加本文のconeのshift、切断と最低Hom、モジュライ定義の必要条件、KOの仮定、幾何ファイバー排除から非被約基底の開因子化を独立AI点検した。形式証明・人間の査読・包括的新規性確認とは区別する。

### 振幅の制約・単回mutation・反標準制限・一般有限認識

| 一次資料と確認箇所 | 本稿での役割と限界 |
|---|---|
| Pirozhkov, *Admissible subcategories of del Pezzo surfaces*, [arXiv:2006.07643v1](https://arxiv.org/pdf/2006.07643v1)、Lemma 2.21（pp.8–9）、Lemma 2.25・Corollary 2.26（p.10）；`Pirozhkov2020Admissible` | 2026-11-30に一次本文を確認。曲面の複体を隣接cohomology層間のExt²で記述すること、自己hyperExt spectral sequenceのE₂退化、Σ dim Ext¹(H^iF,H^iF)≤dim Ext¹(F,F)を既知入力として用いる。この不等式自体を本稿の新規結果としない。Ext¹次元二の複体が一つの層であるとの結論は含まない |
| Kuleshov–Orlov, *Exceptional sheaves on del Pezzo surfaces*, Russian Acad. Sci. Izv. Math. 44 (1995), 479–513、DOI [10.1070/IM1995v044n03ABEH001609](https://doi.org/10.1070/IM1995v044n03ABEH001609)、[著者公開PDF](https://homepage.mi-ras.ru/~orlov/papers/1994_Izv_Math.pdf)、Remark 2.5・Corollary 2.6（pp.484–485）、Propositions 2.9–2.10（pp.486–487）；`KuleshovOrlov1995` | 2026-11-30に該当箇所を再確認。零次元torsionを持たない層について反標準切断とSerre双対から得るHom/Ext²比較を使う。次数一の基点を無視せず、その適用条件を全cohomology層へ課す。例外対象の層shift認識と例外層の分類は単回mutationの入力であり、自己Ext(1,2,0)の一般対象へそのまま拡張しない |
| Bottacin, *Poisson structures on moduli spaces of sheaves over Poisson surfaces*, Invent. Math. 121 (1995), 421–436、DOI [10.1007/BF01884307](https://doi.org/10.1007/BF01884307)、[著者公開PDF](https://www.math.unipd.it/~bottacin/papers/poisson.pdf)、§4, 式(4.2)（p.7）、§6, Proposition 6.2（p.13）；`Bottacin1995Poisson` | 2026-11-30に一次本文を確認。反標準切断によるExt¹(E,E⊗ω)→Ext¹(E,E)は既知のPoisson bivectorである。stable sheaves、後半ではstable vector bundlesを扱い、滑らかな反標準曲線への制限によるkernel・rank公式を与える。本稿の任意perfect複体に対するCartier三角と点型認識をこの文献の結論と同一視しない |
| Li–Zhao, *Smoothness and Poisson structures of Bridgeland moduli spaces on Poisson surfaces*, Math. Z. 291 (2019), 437–447、DOI [10.1007/s00209-018-2090-5](https://doi.org/10.1007/s00209-018-2090-5)、[arXiv:1612.02729v2](https://arxiv.org/pdf/1612.02729v2)、§3, Lemma 3.1（p.10）；v2の訂正説明（p.3）；`LiZhao2019Poisson` | 2026-11-30に担当者が一次本文を確認。Lemma 3.1のgraded traceによる交代形式が本稿のΠ_sの構成に対応する。v2（2023-06-02）は刊行版・初版の大域smoothnessとPoisson定理を訂正し、偏極HがK_Xと数値的に平行である場合に限定する。本稿はLemma 3.1の局所的交代性とCartier制限三角だけを使い、Theorem 3.2の大域Poisson構造、Jacobi、Bridgeland安定性を証明入力に加えない |

[振幅とmutation](../papers/sections/kuznetsov_gluing_amplitude.tex) の `prop:ku-amplitude-three-cohomology-bound` は、自己Extの次数0,1,2が(1,2,0)で全cohomology層に零次元部分層がない場合、非零層数nと自己Ext¹総数eについてn+e≤3を示す。単純性から非零次数は連続して振幅は高々二、e=2なら層shiftとなる。この追加仮定やe=2を点数値類から導いたわけではない。`thm:ku-point-single-exceptional-mutation` はχ(A,I_p)=0の例外Aに沿う一回の左mutationが単純なら、I_p自身または既知の縮約層F_Eになることを証明する。任意の単純対象を単回mutationへ帰着する分類ではない。一般のhyperExtと例外分類は既知結果であり、これらの具体的帰結の包括的新規性は未確認である。

[反標準制限](../papers/sections/kuznetsov_gluing_anticanonical.tex) の `thm:ku-simple-anticanonical-restriction` は、F∈K、[F]=[I_p]と、滑らかな反標準C上のEnd(Li*F)=CからF=I_q[2k]を導く。入力は滑らかな曲線のhereditary性、Cartier制限、Serre双対、rank一層とhypercohomologyの基本的性質であり、一般のcoherent層表示を先に仮定しない。自己Ext(1,2,0)の場合、`lem:ku-anticanonical-ext-pencil` は上記の既知の交代写像Π_sとCartier三角を用い、制限の自己ExtをΠ_s≠0なら(1,1)、Π_s=0なら(3,3)と計算する。交代形式そのものを新規成果とは扱わない。`cor:ku-anticanonical-nonzero-point-recognition` は非零pencil部分をq≠p₀の点idealの偶数shiftとして認識する。全Π_s=0の部分は未解決であり、I_(p₀)と縮約層F_Eを共に含む。制限の自己Ext(3,3)による振幅拘束や、曲線への制限から曲面上の振幅を直接回収することは主張しない。零pencil時にdivisorial torsionが残すH²と隣接零次元cohomologyの相殺という障害は [研究ノート](research_notes.md) に保持する。

### 動く次数一曲面族の全核・点付きstack・古典companion

[動く曲面族の同値](../papers/sections/kuznetsov_gluing_moving_equivalences.tex) の `lem:ku-cross-surface-normal-form` は、二つの滑らかな複素次数一曲面X,Yの残余同値を `f_*T_X^m` と認識する。上記KOの例外対象分類を標的Yへ適用し、Picard等長、実際の8曲線の縮約、評価積を持つtilting代数、ordinary双加群のtruncationを使う。固定Xの全自己同値証明と同じ既知入力から二曲面間の実核を回収し、この補題にLRZの古典Torelliを追加の入力として用いない。古典Torelliが既知であること、同値核ごとのnormal formを証明すること、全nc残余圏に古典模型が存在することを区別する。

動く族の相対核空間には、上記TVの一般基礎環上のCorollary 2.13・Theorem 3.6・Corollary 3.22を適用する。有限型普遍基底上で `K_X^op⊗K_Y` のperfect対象を取り、Lemma 3.25と同じunit/counitの二coneで可逆核の開部分を切り出す。IIの相対smooth proper模型とHochschild計算により、scalar Endと負Ext消滅を任意基底変更後も保持する。TVの体上の自己同値群スキームという結論を、そのまま相対cross-equivalence空間へ移したものではない。

有限型の普遍族を選ぶ入力は、[Stacks Tag 0D01](https://stacks.math.columbia.edu/tag/0D01), Proposition 99.9.4のHilbert代数空間の局所有限表示性であり、2026-11-30に一次本文を確認した。射影埋込みを持つ曲面族のclassifying mapを有限型複素スキームのétale chartへ局所的に持ち上げ、二つの普遍族をその積の上で比較できる。この普遍基底と核空間の有限型chartにだけJacobson性を使い、最終的な任意局所Noether複素基底自体には仮定しない。

`thm:ku-moving-full-equivalences` の相対化では、同値による点開の像とrotationされた標準点開が、ともに基底上properな曲面であることを使う。両開の交叉の補集合のproper像を除くと、二つの開がschemeとして等しくなる基底の開部分を得る。この集合論的proper像の判定は任意基底変更と両立し、非被約基底も含む。既存の `thm:ku-point-open-equivalence-recognition` により、各整数mの標準核の像は相対核空間で開となる。有限型複素普遍空間の閉点でcross-X補題を適用して全核を覆い、任意基底へ引き戻す。結論は古典Isom・局所定数整数・基底線束とその全自然同型を保持する。各ファイバーのHH¹消滅だけから相対flat性を仮定したり、形式同型類の比較だけから実核を同定したりしない。相対Bertini恒等式の無選択な大域線型化も、この証明の入力ではない。

`thm:ku-moving-point-gluing-groupoid` は全核のnormal formと三角貼合せを用い、O上の実同型を標識した点模型間の同値を、点を送る古典同型の離散群oidへ認識する。`cor:ku-moving-pointed-gluing-stack` はétale局所でこの模型を持つ問題だけを古典モジュライstack `D_{2,1}` 上の普遍点付き曲面へ同定する。固定Xのresidual gerbe `BAut(X)` への制限は `[X/Aut(X)]`、指定した `Spec C→D_{2,1}` への2-fiberはXである。この点模型stackの同定自体はAbel存在を入力としない。下記の独立したsection復元によって、その全許容Abel実現locusを普遍非臨界開へ同定する。全nc圏の被覆は主張しない。

`thm:ku-degree-one-companion-descent` では、実相対核によるétale局所幾何化から得る遷移核を、その一意な古典Isom成分へ送る。核のcoherenceが実曲面射のcocycleを与え、canonical束の自然性で反標準の偏極も貼り合う。既知の有効降下は [Stacks Tag 0D40](https://stacks.math.columbia.edu/tag/0D40), Lemma 99.14.3の偏極properスキームのfppf stack性を用い、2026-11-30に一次本文を確認した。IIの局所幾何化を入力として次数一の `U^{geom}_{2,1}→D_{2,1}` を得ることはIIIの後続の帰結であり、IIの証明へ逆向きに用いない。整数・線束の遷移データの自明化は結論せず、大域的な比較Morita核の存在と区別する。一般モジュライ理論・降下は既知入力であり、本稿での具体的適用と全核認識の包括的新規性・優先権は未確定である。

**二次軌道からの一般点認識（2026-12-01確認）。** [一般認識](../papers/sections/kuznetsov_gluing_zero_pencil.tex) は、非零Πに対する単純制限定理と、零Πに対するu(η_s)=TΠ_s・中心作用・Koszul分裂を結合する。H⁻¹B₂だけでη_sを零化できるため、数値点型・自己Ext(1,2,0)の複体には層表示・安定性・torsion仮定を課さない。二次Euler数による数値六回転類と三次の非臨界判定を合わせ、一般の有限テストと相対認識を得る。これらの結合による結果の包括的新規性は未確認である。

| 一次資料 | 確認箇所と使用範囲 |
|---|---|
| Dmitri Orlov, *Derived categories of coherent sheaves and triangulated categories of singularities*, 2009, pp.503–531, DOI [10.1007/978-0-8176-4747-6_16](https://doi.org/10.1007/978-0-8176-4747-6_16), [arXiv math/0503632v3](https://arxiv.org/abs/math/0503632v3) | Theorem 2.5(i), Proposition 2.17, Corollary 2.18, Remark 3.12。connected graded Gorenstein環とweighted Proj stackの比較を使用。反標準環のparameterは1。degree一生成・very ampleを要求するTheorem 2.13を適用していない。窓の正確な向きはIIの既存補題を使い、η_sとの対応はIIIで導来切断により直接証明。 |
| Ballard–Favero–Katzarkov, *A category of kernels for equivariant factorizations and its implications for Hodge theory*, Publ. Math. IHÉS 120 (2014),1–111, DOI [10.1007/s10240-013-0059-9](https://doi.org/10.1007/s10240-013-0059-9) | Theorem 6.13とそのproofの窓・逆関手。一般の正重みのG_m作用を許す。Ψ=qRΓ≥1=qRΓ≥0 on O^perp、T↔内部shiftの既存入力。 |
| Gert-Martin Greuel and Horst Knörrer, *Einfache Kurvensingularitäten und torsionsfreie Moduln*, Math. Ann.270 (1985),417–425, DOI [10.1007/BF01473437](https://doi.org/10.1007/BF01473437) | [MPIM preprint 84-11](https://archive.mpim-bonn.mpg.de/id/eprint/2822/1/preprint_1984_11.pdf), Appendix (1.1), printed p.17を実画像確認。局所A₂では環と正規化だけが直既約torsion-free加群となる既知分類。本文のC[t²,t³]は非完備graded環なので、完備化からの降下を仮定せず導手t²C[t]による直接証明を与える。分類そのものを新規としない。 |

全次数のcohomology認識は、小さいEndを持つ楕円束のHN列がSerre双対で分裂すること、Cartier制限からの半安定性、隣接Ext²消滅に基づく。Atiyahの完全な束分類は入力にしない。次数一の一般点認識は、このtorsion条件付きの別定理にも依存しない。

### 比較Morita核の大域化障害

[比較核の障害](../papers/sections/kuznetsov_gluing_kernel_obstruction.tex) の `thm:ku-global-kernel-obstruction` は、既に存在する圏族Aと、降下した古典companion Xの同一視を入力とする。`thm:ku-moving-full-equivalences` の実合成則から、X上で恒等を誘導する自己同値stackはmonoidally `Z×BG_m` となる。局所比較核の遷移 `T_X^(m_ij)⊗H_ij` は整数torsorとG_m-gerbeを与え、その類 `a∈H¹_et(S,Z)` と `b∈H²_et(S,G_m)` がともに零であることが、指定したcompanion同一視を誘導する大域perfect Morita核の存在と同値である。線束H_ijの三重同型と四重交叉の結合則を保持し、固定被覆のスカラーČech二次cochainだけで全H²を表すとは仮定しない。

| 一次資料と確認箇所 | 本稿での役割と限界 |
|---|---|
| Toën, *Derived Azumaya algebras and generators for twisted derived categories*, Invent. Math. 189 (2012), no.3, 581–652；[著者2011年12月稿](https://www.math.univ-toulouse.fr/~btoen/dgazumaya.pdf)、Theorem 2.4（p.20）、Corollary 2.12と証明（p.26）、Proposition 3.6（p.31）、Theorem 3.7・Corollary 3.8（p.32）、Theorem 0.1・§4.1；`ToenDerivedAzumaya2012` | 2026-11-30に本文を一次確認。locally presentable dg圏のfpqc降下、`Z×BG_m` のdelooping、dg代数表示とcompact local generatorの区別を用いる。generatorの局所存在から大域存在を得る定理はqcqs基底を仮定する。本文の判定は既存Aの核の降下であり、全cohomology類のnc del Pezzo族としての実現定理ではない。誌名・巻頁は[著者出版一覧](https://www.math-beb.fr/publications/)でも確認した |
| SGA 4, tome 3, Exposé IX, Proposition 3.6(ii)・Remark 3.7；[再組版本文](https://pi.math.cornell.edu/~dkmiller/bin/sga4-3.pdf)、PDF index26、再組版p.20、原版欄外pp.29–30；`SGA4III` | 2026-11-30に本文と該当頁画像を確認。既約かつgeometrically unibranchな基底のH¹_et(Z)消滅を、normal locally Noetherian基底の各連結成分へ適用する。再組版表紙の巻表示には誤記があるためExposé番号を基準にし、tome 3・LNM 305・1973年・DOIは[出版社](https://link.springer.com/book/10.1007/BFb0070714)で確認した |
| [Stacks Tag 03AJ](https://stacks.math.columbia.edu/tag/03AJ), Lemma 21.4.3 | 2026-11-30に一次本文を確認。任意siteのアーベルsheafに対するH¹とtorsorの分類。H²とbanded gerbeの全分類が同Tagに記載されているとは扱わない |
| Lieblich, *Moduli of complexes on a proper morphism*, J. Algebraic Geom. 15 (2006), no.1, 175–206、DOI [10.1090/S1056-3911-05-00418-2](https://doi.org/10.1090/S1056-3911-05-00418-2)；[arXiv:math/0502198v2](https://arxiv.org/pdf/math/0502198v2)、Theorem 3.1.1（p.10）、Theorem 4.2.1（p.25）、Lemma 4.3.2・Corollary 4.3.3（p.26）；`LieblichComplexes2006` | 2026-11-30に一次本文を確認。proper flat有限表示族のuniversally gluable relatively perfect複体の代数stack、simple開部分とscalar G_m-rigidification、Ext²による変形障害を用いる。曲面のsmoothな普遍基底上でExt²=0の開部分がsmoothとなることを適用する。higher Extが全て消えることやcoherent層表示は要求しない。全圏のモジュライのsmooth性を主張する入力ではない |
| [Stacks Tag 0DLC](https://stacks.math.columbia.edu/tag/0DLC), Lemma 99.16.1；[Tag 0DLG](https://stacks.math.columbia.edu/tag/0DLG), Lemma 99.16.5；[Tag 0DPV](https://stacks.math.columbia.edu/tag/0DPV), §108.12 | 2026-11-30に一次本文を確認。cross negative Extの消滅開と、その上でのHom・Isomの表現可能性・有限表示性を用いる。本稿ではNoetherian test base上の消滅開がquasi-compactであることから、各整数成分のIsomがquasi-compactかつ有限表示であることを使う。rigidification後、固定古典同型上のIsomはmonomorphismなのでseparated。無限個のrotation成分の有限性は、本稿の振幅の評価で別に証明する |
| Brochard, *Foncteur de Picard d’un champ algébrique*, Math. Ann. 343 (2009), 541–602、DOI [10.1007/s00208-008-0282-8](https://doi.org/10.1007/s00208-008-0282-8)；[著者公開の出版PDF](https://imag.umontpellier.fr/~brochard/recherche/pic_published.pdf)、Theorem 4.3.2（pp.570–573）、Conventions（p.544）；`BrochardPicard2009` | 2026-11-30に定理と証明を一次確認。normal locally Noetherian quasi-separated algebraic stack上のZ-torsorは自明である。同論文のquasi-separatedは対角のquasi-compact性とseparated性を含み、証明p.572で使用する。stack全体のquasi-compact性は不要。適用先は任意の元の基底Sではなく、smoothな単純対象moduliをrotationで割った普遍商である |
| Lieblich, *Twisted sheaves and the period-index problem*, Compos. Math. 144 (2008), no.1, 1–31、DOI [10.1112/S0010437X07003144](https://doi.org/10.1112/S0010437X07003144)；[arXiv:math/0511244v4](https://arxiv.org/abs/math/0511244v4)、Lemma 3.1.1.8, p.7；Theorem A.3, pp.28–29；Proposition 3.1.2.1(ii), p.8；`LieblichPeriodIndex2007` | 2026-11-30に指定版の一次本文を確認。G_m-gerbe上のweight-q可逆層とq倍の類の消滅、perfect複体のdeterminant functor、体上のtwisted vector spaceの階数を割る指数を用いる。書誌年は出版版の2008年、定理番号と頁は2007年のarXiv v4による。一般基底で指数と階数を同一視しない |
| Lieblich–Olsson, *Deformation theory of perfect complexes and traces*, [arXiv:2104.12736v2](https://arxiv.org/abs/2104.12736v2)、§4.6, 式(4.6.1), p.14；§5.5, 式(5.5.1), p.16 | 2026-11-30に一次本文を補助確認。perfect複体の同型を含むdeterminantと、ringed site上への降下を記述する。今回の本文ではLieblichのTheorem A.3と実際の線束遷移で十分であり、別の証明入力として重ねない |

`cor:ku-normal-kernel-obstruction` では整数側が消え、gerbeの中立性だけが残る。一方 `ex:ku-integer-obstruction-nodal` は二つの有理曲線が二点で交わる基底上に非自明な整数torsorを直接構成する。この例は障害群が一般には零でないことを示し、その整数類を持つnc del Pezzo族の存在までは主張しない。通常のAzumaya類のtorsion性と、derived Azumaya・compact perfect generatorの存在も区別する。本稿の整数はTの冪であり、shift [1]の整数と無条件に同一視しない。

大域perfect対象Nを持つ場合には、`thm:ku-global-object-gerbe-bound` が追加の制約を与える。局所像N_iのrankと反標準次数を(r,d)とすると、g(N)=gcd(|r|,|d|)はrotationの整数行列で不変である。a=0の自明化後、det Rf_*(N_i⊗L^k)のweightはRRからq(k)=kd+r k(k+1)/2となり、q(1)=d+rとq(2)=2d+3rのgcdはg(N)である。従ってg(N)b=0、g(N)=1なら実determinant線のBézout積で局所核を正規化し、大域核を降下できる。g(N)>0のとき体上ではindex(b)もg(N)を割る。`cor:ku-normal-primitive-gluing-kernel` は正規locally Noetherian基底とg(N)=1の下で両障害を消す。

`thm:ku-global-object-euler-gerbe-bound` は一般の大域perfect対象について、a=0の後にε(N)b=0、従ってgcd(r,d,ε(N))b=0へ制約を強める。基点断面で正規化したdeterminant Dのweight零の降下と、χ(N⊗D)=c₁²+r(c₁²+d)/2、ε(N)=−r²−rd−c₁²を使う。ε(N)=−1の場合はweight一のdeterminant線が具体的な中立化を与える。自己Homそのものはweight零であり、そのdeterminantだけからこの結論を得てはいない。

整数側について、`prop:ku-unobstructed-object-integer-obstruction` は大域perfect対象Nが全幾何ファイバーでsimple、universally gluable、Ext²=0ならa=0を証明する。古典次数一曲面stack上のscalar-rigidified対象moduli MはLieblichの変形理論でsmoothとなる。回転商Q=[M/Z]の対角は、有限な古典Isom空間とT⁶=[2]から得る有限型test chart上の振幅評価により、quasi-compactかつseparatedとなる。Brochardの定理によりM→Qの普遍Z-torsorは自明で、その引戻しがaを消す。Sのnormal性、振幅の局所定数性、相対T⁶同型の大域選択、数値原始性を仮定しない。

実際の許容Abel族では、`lem:ku-admissible-gluing-self-ext` の第一orbit coneから自己Ext(1,2,0)が得られる。よって局所幾何化が既にある場合、`cor:ku-admissible-global-kernel` は全locally Noetherian複素基底でa=b=0と大域比較核を与える。さらに `thm:ku-abel-numerical-point-orbit` は第二orbitからE₈成分を消し、六つの点数値回転類とg(N)=1を証明する。この数値認識は整数消滅と自己Eulerによるgerbe消滅には不要である。二次・三次の有限点認識によって、局所幾何化済みAbel対象の点型認識は解決した。残るのは全Abel族の局所幾何化と非幾何的残余境界の存在である。

`prop:ku-sheaf-normalized-kernel-obstruction` は別の十分条件として残る。局所像が同じ非零(r,d)のflat coherent層の局所定数shift F_i[s_i]なら、m_ij=6n_ijとT⁶=[2]からm_ij=3(s_j−s_i)を得る。この条件はsimple性やExt²消滅を要求せず、縮約対象F_Eの相対平坦族にも適用できる。

`ex:ku-perfect-object-nonzero-integer-obstruction` は、二-gon基底上でToën Theorem 2.4により定数K_Xを[2]=T⁶と恒等の遷移で実際に貼り合わせる。節点近傍のfree複体 `[O→ᵘO→ᵛO]` と点ideal I_xから、全ファイバーが非零、数値類[I_x]、自己Euler−1の大域perfect対象を作るが、a≠0である。節点ではI_x⊕I_x[−1]⊕I_x[−2]となり、simple・universally gluable条件を満たさない。この例は一般のsmooth proper圏の形式であり許容Abel族ではない。Toën Theorem 3.7のqcqs基底上の生成元定理は、必要なら単一dg代数表示を得るための別入力である。一般のbの非torsionの可能性と、局所幾何化済み実Abel族の両障害の消滅を区別する。

標準的なtorsor・gerbe・dg降下・twisted determinant理論、複体moduliの変形理論、BrochardのZ-torsor消滅を新規の一般定理とは扱わない。本稿で追加するのは回転商の対角の有限性、与えられた大域対象への普遍torsorの引戻し、および許容Abel自己Extへの適用である。独立AI点検は、従来のcocycle・determinant・指数の議論に加え、higher Extを許すsmooth性、無限rotation商のquasi-compactかつseparatedな対角、非qc基底の扱い、二-gon上の圏と対象の実降下を対象とした。形式証明器・人間による包括的査読・この適用の優先権確認は未実施である。

### 点貼合せの臨界スキームと三次・第四軌道

[kuznetsov_gluing_boundary.tex](../papers/sections/kuznetsov_gluing_boundary.tex) の `thm:ku-boundary-quadratic-critical-scheme` は、二次積の余核の第一Fitting idealを臨界ideal `I_Z` と同定する本稿の直接証明である。普遍mutationの係数線を保持し、余核を `I_Z⊗L³⊗(det V)⁻¹` と計算することで、節点の長さ一と尖点の長さ二をschemeとして回復する。臨界スキームの長さ12はWeierstrass判別式の次数と局所臨界idealから得る。二次軌道束のChern類 `c₁(B₂)=6L, c₂(B₂)=67` もこの完全列から従う。

[kuznetsov_gluing_cubic.tex](../papers/sections/kuznetsov_gluing_cubic.tex) の `thm:ku-cubic-exact-fibers` は、三次軌道の全cohomologyを決定する。非臨界点では `B₃(p)=C⁷[0]`、臨界点では `h⁻¹=2, h⁰=9`、他の次数は零である。二回転の点層表示とSerre coevaluationから補助三角の境界写像を逆順のYoneda合成へ同定し、その単射性を証明する。これにより二次関係の重なりは負Ext全体と同型になる。相対複体自身は階数七のtorsion-free層であり、臨界ファイバーの負Extはその非平坦性によるTorである。`thm:ku-cubic-first-fitting-critical` は実coneの単元消去により `Fitt₈(B₃)=I_Z`、`Fitt₇(B₃)⊆I_Z²` を証明し、非局所自由スキームの長さは節点で≥3・尖点で≥6、全体で≥36となる。この直接証明はRainsのheartや残余Serre関手の周期性を仮定しない。

全臨界点をAbel問題から排除する `thm:ku-boundary-critical-exclusion` と、(−1)曲線からの最初の貼合せHomが全点で一定である `prop:ku-boundary-exceptional-curve` も本稿で証明している。後者はそのHomの跳びによる境界検出の限界を示す。これらをRainsの既存の境界定理からの引用とは扱わない。複数のAI担当が本文を独立に点検したが、形式証明器による検証・包括的新規性の確認は未了である。

三次Fittingの同定では、境界のreverse Yoneda合成をSerre双対で局所Extへ送り、正規化の導手上の長さ二の値／jetの非scalar作用を使う。補助perfect複体A²の最小化と二つの単元消去で可視ブロックbI−aMを残し、非被約R/I_Z上の実evaluation恒等式によって残りの成分もI_Zに入ることを示す。Betti数から局所行列を推測する論証ではない。相対版 `cor:ku-cubic-relative-first-fitting` では普遍曲面の相対対角Koszul解消を再計算し、H⁰の余核表示と [07ZA(3)](https://stacks.math.columbia.edu/tag/07ZA) のFitting基底変更を使う。従って動くsmooth companionのDVR第一指数も相対臨界idealへの接触次数に一致する。Smith標準形・Fittingの一般原理自体を本研究の新規結果とは扱わない。

**節点の有限候補。** `thm:ku-cubic-node-two-index-normal-form` の二つのcompleted module型と、Bertini同変性による共通指数に加え、`thm:ku-cubic-node-exponent-two-or-three` は `Fitt₇=(st,s^r,t^r)` の **rを2または3へ限定する**。既知のT³公式を使って二回転をBertini graph上の実点層へ同定し、普遍点idealのKoszul微分と実coneの第三行から三次minorを得る。節点の第二Fittingスキームの長さは3または5、第一blow-up上の残余Δは空または二つの被約点となる。T³公式そのものと、この実graph・微分・minorの計算を区別する。rの二候補と二つのmodule型のうち、実際にどれが現れるかは未決定である。

**尖点の臨界Artin代数と五候補。** `lem:ku-cubic-cusp-critical-conductor` は `A=C[ε]/(ε²)` 上の実普遍mutationから `Q=A[z]/(z²−3ε)≃C[z]/(z⁴)` を計算する。実Serre評価がQ上のzの乗法となるため、`prop:ku-cubic-cusp-spectral-parameter` は規格化後に `c≡3x mod(x²,y)` を与え、cは正則パラメータとなる。全形式級数の正準な決定やspectral被覆とBertini被覆の無選択な同定は含まない。`lem:ku-cubic-cusp-actual-three-rows` は実合成により `a=y·unit` と第三行の向きを確認する。`K=(b²−ca²,a²y,aby)` と置くと、`thm:ku-cubic-cusp-five-fitting-ideals` の五候補は、d=0,1,2,3,4の順に `I²`、`K+(ab,b²)`、`K+(b²,cab)`、`K+(cab)`、`K` である。残る二列表示のminorがQのidealをなすことを直接証明する点が、一般のblow-upの縮約からの推測と異なる。Δは第一blow-upのA₁点上で `Spec C[τ]/(τ^d)`、長さは高々4、元の第二Fittingスキームの長さは6+dとなる。さらに `thm:ku-cubic-cusp-twelve-modules` は全完備局所環上の同変三行表示を用い、長さ六の行空間の商を長さ四と二の巡回固有部分へ分ける。追加行はc進部分加群の十二組に限られ、d=min(2r,2s+1,4)、二重双対欠損長4+r+sで区別できる。これは選んだ実a,b,cに関するpresentationの分類であり、実際の候補選択、全候補の実現、異なる曲面を通じた高次係数の除去は含まない。

これらから `cor:ku-cubic-global-length-sixty` は全長を `36+2k+Σ_p d_p≤60` とする。kはr=3の節点数、和は尖点について取る。長さ36の等号と全弧での二指数一致は、J=I_Z²・Δ空という既存のbalanced四条件と同値であり、その実際の成立は未決定である。固定したXでは `cor:ku-cubic-cusp-all-smith-indices` の残余idealへの接触公式と節点公式を合わせ、`cor:ku-cubic-all-critical-smith-bound` により全臨界弧で `a≤b≤2a` を得る。曲面自体も動くDVRへ第二指数の上界を拡張したとは主張しない。

**第四軌道のtorsion伝播。** [付値軌道の節](../papers/sections/kuznetsov_gluing_valuative.tex) の `lem:ku-fourth-two-index-recursion` は既存の実Serre coneを二添字で反復する。既知T³公式と自己Extの単位を用い、境界の実reduced compositionが次数−1ではcoevaluation、次数0では同型であることから、`lem:ku-fourth-rank-three-auxiliary` は補助複体H₁,₂を階数3の束とする。`prop:ku-fourth-amplitude-critical-lower-bound` はB₄の振幅[−1,0]と臨界点でh⁻¹≥6を与える。`cor:ku-fourth-dvr-torsion-propagation` は固定XのDVR弧でB₄の自由階数11、少なくとも六つのtorsion因子、実積による `T₃⊗W_R↪T₄` と `length T₄≥2(a+b)+2` を証明する。これは本稿の実三角・単位・二次関係の核を用いた直接証明であり、周期公式や次元表だけからの引用ではない。本文と主要射の独立AI点検は済んだが、形式証明・人間の査読・包括的新規性確認ではない。最大指数は `c₄≥b` までで、厳密増大・全次数非有界性・任意Abel充填の不存在は未証明である。

### 三次層のNash変換と充填問題の文献上の範囲

2026-12-01に以下の一次本文を確認した。

| 一次資料・参照箇所 | 使用内容と限定 |
|---|---|
| Oneto–Zatini, *Remarks on Nash blowing-up*, Rend. Sem. Mat. Univ. Politec. Torino **49** (1991), no.1, 71–82；[一次PDF](https://seminariomatematico.polito.it/rendiconti/cartaceo/49-1/71.pdf)、Definition 1.1 p.73、Proposition 1.6 p.74、Theorem 3.1 pp.76–77 | coherent moduleのGrassmann graph、Fitting blow-upとの比較、determinant fractional idealによるNash変換。本文では整な双有理Noether変更に限定して普遍性を直接証明する。一般のFitting blow-upとNash変換を無条件に同一視しない。実B₃は長さ一の9×2表示を持つため、その2-minor ideal Jのblow-upがNash変換となる |
| [Stacks 0ESN](https://stacks.math.columbia.edu/tag/0ESN), Lemma 31.36.3；[0806](https://stacks.math.columbia.edu/tag/0806), Lemma 31.33.5；[080E](https://stacks.math.columbia.edu/tag/080E), Lemma 31.34.2 | 階数rの有限表示層のFitt_r blow-up上でstrict transformが局所自由となる一般原理、blow-upの普遍性、strict transformとbase changeの正しい関係。第一blow-up上のΔの有限性・二次固有式、節点で空または二つの被約点となること、尖点でcurvilinearかつ長さ≤4となることは、実可視block・第三行・残るminorから別に証明する。任意非平坦基底変更との単純な可換性やAbel heartの生成は入力に含まれない |
| Behrend–Noohi, *Moduli of non-commutative polarized schemes*, Math. Ann. **371** (2018), 1375–1408, DOI [10.1007/s00208-017-1624-1](https://doi.org/10.1007/s00208-017-1624-1)；[出版本文](https://link.springer.com/article/10.1007/s00208-017-1624-1)、§4.4.1・§4.5.1–4.5.3 | 安定な有限次数graded代数の分離DMモジュライとquasi-projective粗空間。§4.5では次数1生成を仮定し、無限次数の安定locusの開性・有限切断での一様記述は別の課題を含む。本研究のO標識Abel充填にはこの安定性・生成仮定を確認しておらず、proper性・充填存在・一意性の定理として適用しない |

節点の全module分類は、既知のHensel分解、局所自由被覆、二変数Koszul／Hilbert–Burch型表示の具体的な応用である。Bertini作用による共通指数、実graphと第三行によるr∈{2,3}、尖点の五つのFitting ideal・固定実表示に関する十二加群候補と残余長さ、残余接触によるSmith第二指数の記述は本文の直接証明である。その包括的新規性は未確認である。I/𝔪Iの有限一次判定は節点のr=2か3か、尖点のd=0かどうかを判定するための実cone計算を有限方向へ絞る。正確なr・dと加群型の選択、第五以降の実積・torsion指数の決定を次の問題として残す。

`prop:ku-critical-serre-trace-order` は、比較dg関手Fと実Serre可換同型θを仮定する条件付き障害である。相対例外対象のtrace座標とperfect双対からλ idの自由orbit経由の因子化を証明し、v(λ)≥bを得る。これはSerre双対・DVR加群論の一般原理を使う本稿の直接証明であり、任意充填に比較関手が存在するという先行定理を仮定していない。全正次数のtorsion最大指数が非有界ならFを排除できるが、その非有界性は未証明である。

### 非臨界点の全次数消滅・強Noether性と七対象生成

Rains, *The (noncommutative) geometry of difference equations*, [arXiv:2504.16187v1の一次本文](https://arxiv.org/pdf/2504.16187v1)、BibTeX key `Rains2025Difference` の以下の箇所を2026-11-30に確認した。これらは [kuznetsov_gluing_noncritical.tex](../papers/sections/kuznetsov_gluing_noncritical.tex) と [kuznetsov_gluing_generation.tex](../papers/sections/kuznetsov_gluing_generation.tex) の既知入力である。

| 確認箇所（印刷頁） | 本稿での適用と限定 |
|---|---|
| Theorem 11.31、式(11.69)、Remark 1（pp.231–232） | 古典曲面X、反標準曲線E、可逆なq∈Pic⁰(E)とblowdown構造から非可換有理曲面のheartを構成する。非臨界点で `q=O_E(p₀−p)` と `N_p=i_*q` を同定し、Oを保つenhanced gluing同値を得る。非局所自由なcompactified Picard点には適用しない |
| Corollary 11.9、Propositions 11.11・11.19–11.20（pp.218–224）、Lemma 11.17（p.222） | Gorenstein性と反標準divisorがblowupで保存され、`S=θ[2]` のθはheart上完全。反標準自然変換とθの可換性が次数一の中心元を与える |
| Proposition 11.15の後の議論（p.222）、Lemma 11.18（p.223）、Lemma 11.21（p.225） | quasi-ruled模型からのcompact生成、Cartier divisorの左右随伴とunbounded三角、weak line bundle生成のblowupによる保存。Ind圏のg-local部分への帰着に使用 |
| Definition 12.1（p.241） | Oを含むline bundleの類はθの作用で閉じる。`θᵐO` とOに消滅定理を適用する |
| Proposition 13.1、Proposition 13.4・Corollary 13.5、Theorem 13.7（pp.254–258） | 局所NoetherなGrothendieck圏と体上の `Perf=Db(coh)`。Ind同定、像のcoherence、compact対象に対するSerre双対の拡張に使用 |
| Definition 16.1、Proposition 16.1、Theorem 16.2（p.285） | formal (−2)-curveの定義とsimple rootへの帰着、m≥1のruled blowdown表示における有効monoidの生成。整なQとの交点数1・1・0からQ nefを得る |
| Proposition 16.7（p.289） | line bundleの差DがnefでD·Q≥1なら高次Ext消滅。本稿では `L′=θᵐO, L=O, D=mQ` とし、全m>0に適用 |
| §16.4、式(16.27)（p.295） | 反標準環の次数一の中心元による曲線商。本稿では正則性と各次数の完全列を別途確認し、整なQ・次数一の線束によるTHCRを得る |
| Lemma 17.11、Corollary 17.12、Proposition 17.13（pp.303–304） | 階数一torsion-free層の非零写像のChern差の有効性。g-local対象からθOへの像が全θⁿOへ含まれることをQ nefと組み合わせて排除する |

Keeler, *Ample filters of invertible sheaves* の [訂正を含む一次本文](https://arxiv.org/pdf/math/0108068)、BibTeX key `Keeler2003` も同日に確認した。Proposition 7.3（p.30）は曲線のcoherent圏の自己同値を `L⊗τ*` と記述し、Theorems 7.13–7.14（pp.32–33）は可換Noether基底上のσ-amplenessと左右Noether性を与える。整な種数一曲線でdeg L=1、τが次数を保つことから、固定したB(p)の任意の可換Noether係数拡大に適用する。中心拡大の随伴次数環と全次数ごとの有限なg進消去は本文で直接証明する。滑らかなEでのqと点の移動の正確な対応は、下記の行列式補題で別に確定する。

これらを用いた `thm:ku-noncritical-positive-orbits`、`cor:ku-noncritical-all-degrees`、`prop:ku-noncritical-strong-noether` は、全非臨界点の全正次数ACM、`V₃=⋂ₘVₘ=X\|Z|`、各fiber環の左右強Noether性を与える。torsion点や数値的root共鳴点を一律に除く仮定はない。一般入力は既知であり、この点族への適用の包括的新規性は未確認である。

`thm:ku-noncritical-seven-generator` は、七対象 `e,σe,…,σ⁶e` の直和がInd圏のcompact generatorであり、smooth properなC_pのclassicalかつstrong generatorであることを本稿で証明する。残余周期 `S_K⁶=[10]` によるbounded検出だけを引用するのではなく、Cartier局所化、Ind Serre双対、nefによるg-localなheart対象のExt²消滅、完全局所化と有限振幅によるcohomologyへの移送を組み合わせる。unbounded spectral sequenceの収束を追加仮定しない。最後のcompact Moritaと対角のperfect性は既知の一般原理であり、上記七対象が実際に生成する部分が本稿の直接証明である。指定heartのample性はこの定理の結論ではない。

### 一様な有限表示と生成次数の規約

[kuznetsov_gluing_presentation.tex](../papers/sections/kuznetsov_gluing_presentation.tex) の `thm:ku-presentation-relative` は、U₀=X\|Z|上の反標準環族を生成次数三・関係次数八で一様に表示する。次数二のpencil、評価kernelのline bundle filtration、右syzygyの全射積、最初の一文字によるidealへの移送、正則中心拡大を用いる本稿の直接証明である。Riemann–Roch・Serre双対・pencil trick・Nakayamaは既知の入力であり、Rainsの生成・関係次数の主張を引用して上界を得ているわけではない。全ての次数の関係kernelが有限局所自由であることから、表示は任意の非被約・非Noether基底変更と両立する。これを相対Noether性の証明とは扱わない。包括的新規性は未確認である。

`prop:ku-presentation-minimal-generators` は一次生成元二個・二次生成元一個を与え、三次生成元が一個必要である条件を `τ²(P)=P` と定める。Pは次数一の可逆層の切断の零点である。直接に `C₁C₂=H⁰(L₃(−P))`、`C₂C₁=H⁰(L₃(−τ⁻²P))` であり、両者が一致すると三次の一成分が残る。

**Rains Lemma 16.12の留保。** 原典pp.295–296、式(16.28)–(16.30)を2026-11-30に再確認した。そこにはQ nef、Q²=1、q非自明の下で生成次数1・2、関係次数4・5・6という記述がある。一方、上のTHCRの規約では、滑らかなE上の非自明な位数2のtranslation τは `τ²(P)=P` を満たし、次数三の新生成元を必要とする。従って原典のqとτの規約または追加仮定を照合するまで、このlemmaの次数二生成を全q≠Oへ無条件に適用しない。本稿の全次数消滅・強Noether性・生成≤3・関係≤8はこの未確認部分を入力にしない。

### 根対象の構造対象標識と非豊富なheart

[kuznetsov_gluing_root_hearts.tex](../papers/sections/kuznetsov_gluing_root_hearts.tex) で用いる以下の一次箇所も2026-11-30に確認した。

| Rainsの確認箇所 | 既知の入力と本稿で保持する限定 |
|---|---|
| Theorem 11.31の証明、式(11.69)–(11.71)（pp.231–232） | 残余例外生成元の制限をqでtensorして古典companionへ移し、最後のOは置き換える。滑らかな中心のblowupではEとqを同じものとして比較する |
| §11.3、Theorem 11.26直後（p.229） | 同じτ軌道にある二中心を例外線束twistで一致させ、`O_(e₂)(−1)→O_(e₁)(−1)` のcoherent余核としてQ-disjointかつθ固定の球面的対象を構成する。数値共鳴だけからの存在推測ではない |
| Definition 12.1直後（p.241）、Proposition 14.18・式(14.19)–(14.21)（p.268） | 線束twistはcoherent圏のMorita同値で点層を保つが、構造対象を取り替える。階数零のc₁は保たれてもχは一般に変化する |
| Definition 14.5とRemark 2（p.270）、Corollary 14.25（p.271） | 有効性は一次元層のc₁で定義され、同じ類の線束のH⁰とは同値でない。階数零のcoherent層へのOからのExt²は消える |
| §16.3、式(16.15)–(16.20)（pp.293–294） | 有効根を一致した二中心へ移す際、元の切断計算は `Hom(O(ℓe_(i+1)),O(D+ℓe_(i+1)))` へ変わる。O標識を忘れたχ=0の正規化を元の標識へ移してはいけない |
| §16.2冒頭（pp.288–289）、Theorem 16.10（p.291） | nef錐内部は豊富性の十分条件である。nef錐境界での豊富性を一般に分類した定理ではない |

本稿の `lem:ku-root-restriction-determinant` は固定blowdown基底で `det(Li*M)=O_E(c₁M)⊗q^(χ(O,M)−rk M)` を導き、点層のCartier自己交差から `q=O_E(x−τx)` を得る。Q-disjointな根対象には `O_E(α)=q^(−χ)` が必要である。滑らかなdel Pezzo companionの根αの制限が非自明であることをRiemann–Rochから証明するので、元のO標識でχ=0にはならない。

`thm:ku-root-nonample-rains-heart` は、smooth dP1を与える八点の最後の二中心に対して非torsionの `q=O_E(x₇−x₈)` を取る。上記の実球面層を元のheartへ戻すと、`θM=M`、`Li*M=0`、`c₁M=e₇−e₈`、`χ(O,M)=−1` となる。対応するpは類 `−K_X−e₇+e₈` の古典的(−1)曲線上にある。非零拡張を全gⁿで引き戻す自然性から、その指定heartのample pair条件が失敗すると直接証明する。Qがnef錐の境界にあるという事実だけで非豊富性を結論していない。

この例は全正次数ACM・強Noether性・七対象生成と両立し、別のheartでのC_pのAbel非実現を意味しない。一般の数値root共鳴から有効性・全Abel境界を結論せず、root非共鳴案はQ-disjointな根を排除する条件としてのみ使う。次項のsection復元定理は、この例を含む各非臨界複素点に別の豊富なheartを与える。元の球面対象が新しいheartで同じcohomological degreeに属するとは限らず、その具体的な次数も本定理では同定しない。この別heartは、後述する相対section同値と降下により、固定したXの動くU₀全体で任意Noether基底上のAbel族をなす。全nc companionの大域降下は引き続き別問題である。Rainsの根層とtwistは既知の成果であり、本稿の標識付き行列式・具体的pの同定・ample条件への適用の包括的新規性は未確認である。

### 固定複素点における右section環からの導来復元

[kuznetsov_gluing_section_reconstruction.tex](../papers/sections/kuznetsov_gluing_section_reconstruction.tex) の `thm:ku-noncritical-section-reconstruction` は、滑らかな複素次数一del Pezzo曲面Xと固定複素点 `p∈U₀=X\|Z|` に対し、構造対象・次数シフトを保つ `C_p≃D^b(qgr_r R)` を証明する。ここで `R=B(p)^op` であり、右加群の圏を用いる。反対環を省略して右 `qgr B(p)` の同値と記してはいけない。既存の全正次数消滅・中央divisor・左右Noether性・七対象のclassical生成を入力とし、指定Rains heartの反標準豊富性は入力としない。

以下の一次本文の仮定と結論を2026-11-30に確認した。これらは新節の `lem:ku-section-chi` で使う既知の入力であり、次数一生成や有限大域次元をRに追加仮定するものではない。

| 一次資料・確認箇所 | section復元における役割と限定 |
|---|---|
| A. Yekutieli, *Dualizing Complexes over Noncommutative Graded Algebras*, J. Algebra 153 (1992), 41–84、[著者掲載出版版](https://www.math.bgu.ac.il/~amyekut/publications/dual-com/dual-com.pdf)、§6・Proposition 6.13・Theorem 7.3（`Yekutieli1992Balanced`） | 被約連結な正次元projective scheme、代数閉体、両方向のtwisted amplenessという仮定を確認した。整な種数一曲線Q上の次数一の線束は両方向にtwisted ampleなので、商THCR `C=R/(g)` はbalanced dualizing complexを持つ。Qの滑らかさ・環の次数一生成は要求しない。有限大域次元等を仮定する同論文のelliptic algebraの定理をRへ輸入しない |
| A. Yekutieli–J. J. Zhang, *Rings with Auslander Dualizing Complexes*, J. Algebra 213 (1999), 1–51、[著者掲載出版版](https://www.math.bgu.ac.il/~amyekut/publications/aus-gor/journal.pdf)、Theorem 5.1(1)・Theorem 4.5（`YekutieliZhang1999Auslander`） | 左右Noetherな連結次数付き環と正次数normal元について、商環のbalanced dualizing complexを元の環へ持ち上げる。本稿では中央正則元gに適用する。Theorem 4.5によりRの両側のχ条件と有限local cohomological dimensionを得る。任意の相対Noether基底上の定理として使わない |
| A. Yekutieli–J. J. Zhang, *Serre Duality for Noncommutative Projective Schemes*, Proc. AMS 125 (1997), 697–707、DOI 10.1090/S0002-9939-97-03782-9、[著者掲載出版版](https://www.math.bgu.ac.il/~amyekut/publications/nc-serre/paper.pdf)、Theorem 4.2(1),(3)と直前のprojective/local cohomologyの比較（`YZ1997`） | 有限生成加群の局所cohomologyの局所有限性・右有界性、χとprojective cohomological dimensionの有限性を用いる。これにより `Ext^a(O,N(n))` の有限次元性と全a>0で共通の最終的消滅を得る。標的のAS–Gorenstein性や無捩れSerre式を先に仮定せず、Serre式は導来同値の後に移送する |

本文では、正次数dg軌道の切断による実際のsection関手を構成し、曲線商に対する随伴と局所化unitの自然性から `Ext²(e,e(−1))` のtrace写像を同定する。sourceとtargetのExtの次元比較だけで完全忠実性を結論しない。負twistの比較にはsourceのSerre pairingを用い、essential surjectivityにはsourceのsmoothな対角、有限次元total Hom、標的のample pairによるbounded coherent対象の検出を用いる。標的のsmoothnessや有限homological dimensionを先に仮定する循環は避け、後からheartのhomological dimension二を導く。

この新節には証明を記載し、上記一次入力の適用範囲、曲線商のdg作用、局所化unitとtraceの自然性、負twistの比較、essential surjectivityを別のAI担当が限定して独立点検した。Rains模型と既存の七対象生成等の全先行入力を一から再検証したものではなく、形式証明器による検証・人間による包括的監査は未了である。既知のbalanced dualizing complex・χ・Serre対応と、本稿の点貼合せ圏への具体的な適用を区別する。この適用を含む新規性・優先権は別途確認する。

この体上の定理を入力として、固定点の全Noether係数変更と全通常Artin変形の許容Abel実現を別に証明する。固定したXの動くU₀族については、以下の相対中央曲線商・普遍Noether性・相対コホモロジーから、任意Noether基底上のsection同値、heartとperfect核の降下、最大Abel実現開 `U_X^Ab=U₀` へ進む。体上のχ定理や全Artin実現をそのまま正次元基底へ読み替える論証ではない。

### 係数拡大・Artin復元・相対中央曲線商

一次資料の以下の箇所を2026-11-30に確認した。一般理論を本研究の新規成果とは扱わず、非臨界点の実section関手・動く中央曲線商への適用と区別する。

| 一次資料・確認箇所 | 入力と適用範囲 |
|---|---|
| Yekutieli–Zhang (1997), Lemma 4.1；[Stacks Tag 07K7, Lemma 13.32.2](https://stacks.math.columbia.edu/tag/07K7) | tails Extの切断加群からのcolimit表示と、有限cohomological dimension下のunboundedなacyclic複体計算。全twistのcompact性とRωの直和保存を確認する。体上のχ定理を任意係数環へ引用し直さない |
| Lowen–Van den Bergh, *Deformation theory of abelian categories*, Trans. AMS 358 (2006), 5441–5483、DOI 10.1090/S0002-9947-06-03871-2、[著者版](https://cantate.be/site/def_submitted.pdf)、Propositions 3.4, 3.7, Lemma 8.13（pp.11–12,35；`LowenVdBDeformation`） | flat線型圏の加群圏とinjective/coflat判定。exactかつ本質的全射な関手はAbel圏の平坦性を移す。graded加群からtailsへの商に適用する |
| De Deken–Lowen, *Abelian and derived deformations in the presence of Z-generating geometric helices*, J. Noncommut. Geom. 5 (2011), 477–505、[出版本文](https://ems.press/content/serial-article-files/30497)、§4.1, §5.1, Propositions 5.8–5.9（pp.493,497–500；`DDL2011`） | coherent可換環間の有限表示な冪零拡大とflat Grothendieck変形を扱う。compact性の持上げはfield限定ではない。Artin後の任意Noether係数変更T→T/Jに適用する |
| Rains, *The (noncommutative) geometry of difference equations*, [arXiv:2504.16187v1](https://arxiv.org/pdf/2504.16187v1)、Lemma 11.18、Lemma 11.29、Theorem 11.31と式(11.69)–(11.71)、§13.3と式(13.15)（printed pp.223,231–232,258–259；`Rains2025Difference`） | divisor制限・Cartier三角とfull exceptional生成系のforward Homによるcompanion比較。§13.3の相対三角模型は本稿のrの構成を位置付けるが、反標準豊富heartの相対存在はそこから無条件に輸入しない |
| Keeler, *Ample filters of invertible sheaves*, J. Algebra 259 (2003), 243–283、DOI 10.1016/S0021-8693(02)00557-4、[arXiv:math/0108068v5](https://arxiv.org/pdf/math/0108068)、Theorems 7.13–7.14、Theorem 1.5とErratum Theorem E2.5（`Keeler2003`） | 任意可換Noether基底上でσ-amplenessと左右Noether性を扱う。整種数一曲線の相対次数一の線束へ適用し、積にはIの二重切断環補題とFujita消滅を使う |

証明の所在は [固定点の係数拡大](../papers/sections/kuznetsov_gluing_base_change.tex)、[全通常Artin復元](../papers/sections/kuznetsov_gluing_artin_section.tex)、[相対Noether性](../papers/sections/kuznetsov_gluing_relative_noether.tex)。作用付き対象のGabriel商、七軌道の実dgEnd比較、冪零filtrationの実Hom比較、cotwistのHodge線、graph核の認識、積を保つTHCR商と基点でのatlas降下を限定して独立AI点検した。既存Iの積Noether補題やRains構成全体を再証明したという意味ではない。包括的新規性・人間の通読・形式検証は未了である。

### 任意Noether基底の相対コホモロジーと動く点族の復元

対象は固定した滑らかな複素次数一del Pezzo曲面Xと、その非臨界開 `U₀=X\|Z|` である。任意の可換Noether環Aと `Spec A→U₀` に対し、右section環を `R_A=B_A^op` とする。`U₀\{p₀}` 上ではHodge線を局所自明化した中央正則元gにより `D_A=R_A/(g)` を得る。商を記述するE→Spec Aは、幾何学的ファイバーが整なGorenstein種数一曲線である平坦射影族であり、非被約なAについて全空間E自身が整であるとは仮定しない。

2026-11-30に以下の一次本文と適用条件を確認した。

| 一次資料・確認箇所 | 本稿の相対証明で用いる範囲 |
|---|---|
| Keeler, *Ample filters of invertible sheaves*, [arXiv:math/0108068v5](https://arxiv.org/pdf/math/0108068)、§7冒頭、Proposition 7.2、Definition 7.5、Lemma 7.6、Theorems 7.13–7.14（pp.29–33） | §7の基底は可換Noether環Aである。properなE上のcoherent Homの有限性、相対twisted amplenessから `qgr_r D_A≃coh E` を得て、Ind化によりQGrとQCohを比較する。p.31にはAVのTHCRと右section環Γが反対環となる規約が明記される。本稿も `R=B^op` を保つ。Theorem 7.17のχは体上の定理であり、一般Aへは適用しない |
| [Stacks Tag 02O5, Proposition 30.19.1](https://stacks.math.columbia.edu/tag/02O5)；[Tag 0E7D, Lemma 32.19.2](https://stacks.math.columbia.edu/tag/0E7D) | proper射のcoherent高次直像の有限性と、ファイバー次元を超えるquasi-coherent高次直像の消滅を用いる。相対曲線ではcd≤1であり、Aの正則性は要求しない。affine基底上で大域切断の次元評価へ移す |
| [Stacks Tag 0A1J, Lemma 36.30.7](https://stacks.math.columbia.edu/tag/0A1J) | 有限表示の射、perfect対象、基底flatかつproperな支持を持つ有限表示層の有界複体に対する導来RHom直像のperfect性と任意基底変更を用いる。曲線の線束の導来切断へ適用し、Hodge線 `H=R¹h_*O_E` を保持する。一般coherent層の非平坦基底変更を通常tensorで済ませる定理ではない |
| [Stacks Tag 07K7, Lemma 13.32.2](https://stacks.math.columbia.edu/tag/07K7) | 十分なacyclic対象と有限cohomological dimensionを確保した後に、unbounded導来関手の項別計算へ適用する。局所コホモロジーの有限次元性を証明する前にunbounded局所化を仮定しない |

[kuznetsov_gluing_relative_cohomology.tex](../papers/sections/kuznetsov_gluing_relative_cohomology.tex) の `thm:ku-relative-local-cohomology` は、上記の曲線入力と相対中央商から、R_Aの両側χ、torsion関手Γの次元高々三、有限生成加群の局所コホモロジーの次数別有限性と右有界性を直接証明する。まずtorsion加群のinjective hullがtorsionであることから局所化三角を構成する。`Q_n=R_A/(R_A)_{≥n}` の中央商への導来tensorではTor₁が内部次数nにのみ現れ、n+1からnへの遷移が零となる。このpro-Tor比較によってD_A加群の局所コホモロジーを曲線側へ移す。g-localizationとg進filtrationでは、固定した内部次数で有限段階後に安定することを示す。基点付近はIの `thm:simultaneous-relative-tails` と `thm:finite-relative-local-cohomology` を使い、有限忠実平坦被覆で降下する。

`cor:ku-relative-tails-cohomology` はRωの次元高々二、coherent cohomologyの有限性、正twistのSerre消滅、自然section写像の最終的同型、豊富対、unbounded導来圏における全twistのcompact生成を与える。任意Aについてこれらの性質を証明することと、一般coherent対象のコホモロジーが任意の非平坦基底変更と可換することは区別する。Yekutieli–Zhangの体上のnormal元持上げやKeelerの体上のχ定理を、相対χの根拠にしていない。

[kuznetsov_gluing_relative_section.tex](../papers/sections/kuznetsov_gluing_relative_section.tex) の `thm:ku-relative-section-reconstruction` は、七対象の相対生成と実section関手から `Ind(C_A)≃D(QGr_r R_A)` およびcompact部分の同値を構成する。曲線商との随伴単位を比較して負一次軌道のtraceを同定し、sourceのSerre pairingによるsplit injectionから全負軌道の実Hom写像を同型と示す。Cartier三角ではHodge線を保持する。任意Noether基底変更は、軌道RHomのperfect性と基底変更、導来tensorによるtorsion商の比較から証明する。一般Aでcompact圏と `D^b(qgr_r R_A)` を同一視せず、後者の同定は幾何学的体ファイバーに限る。

`cor:ku-relative-admissible-abel` はMの全条件を確認する。既存の反標準aisle認識とMattis–Weiß Proposition A.2によるcoherentな導来延長を用いてheartと実perfect Morita核を降下し、臨界点の負Ext障害と合わせて `thm:ku-maximal-abel-noncritical` の `U_X^Ab=U₀` を得る。全Artin実現の冪零filtrationだけから開族を代数化したものではない。固定した複素Xの全残余自己同値によるpoint chartの同一視は、上記のKO分類とtilting代数の別証明で決定した。固定圏の相対全自己同値groupoidはHH¹剛性と標準核のcoherenceにより記述し、X自身も動く次数一曲面族の全核にはproper点開の一致locusと有限型普遍空間の別証明を用いる。実étale局所幾何化を持つ次数一残余圏の古典companionも降下する。曲面も動く非臨界点族への実section復元は次項の追加証明で得る。全nc範囲の局所模型・被覆は未決定であり、一般の大域比較核には上記の二つの障害の消滅が必要十分である。

相対二節には証明を記載し、局所コホモロジー比較、有限次元性とunbounded局所化の順序、実unitとtrace、負Hom、非平坦基底変更、Mの条件とheart降下の主要論証を複数のAI担当が独立に点検した。新たな数値再実行や形式証明器による検証ではなく、既存入力全体の再証明・人間の通読・包括的新規性の確認も意味しない。中央商・Serre対応・compact生成・Morita理論の一般原理は既知であり、本点族への相対適用と最大Abel開の決定の優先権は別途調査する。

### 曲面も動く非臨界点族のAbel実現

[動く族の幾何](../papers/sections/kuznetsov_gluing_moving_abel_geometry.tex) と [実section復元](../papers/sections/kuznetsov_gluing_moving_abel.tex) は、smooth properな次数一del Pezzo族X/Sと非臨界点断面を任意locally Noetherian複素基底で扱う。IIのsmoothな古典chartと実companion核から、基点断面全体を含む実Abel atlasを作る。基点以外では正規化点族の係数線を保持して実restriction・cotwist・Hodge線・graph核・乗法付きTHCR商を構成する。中央性の等式はsmooth有限型普遍基底で先に証明してから非被約基底へ引き戻し、Keelerの任意Noether基底の定理と有限内部次数の中央元持上げを使う。

全幾何体上の七生成については、任意の代数閉K/C上の新しい曲面に同じ代数的証明を適用する。Orlov, *Derived categories of coherent sheaves and triangulated categories of singularities*, [一次本文](https://math.nyu.edu/~tschinke/.manin/submitted/orlov.pdf) のTheorem 2.5（pp.11–12）、Proposition 2.17・Corollary 2.18（pp.17–18）、§3.1（p.18）、Theorem 3.10（p.22）を2026-11-30に確認した。Gorenstein graded環とMFは任意体上で定義され、MFの `(6)=[2]` とIIの実評価三角から `T⁶=[2]`、`S_K⁶=[10]` が得られる。一つの複素曲面の係数拡大に限定した議論ではなく、全剰余体によるunbounded対象の検出へ使う。

`thm:ku-moving-relative-cohomology` は、既存の一般係数におけるpro-Tor比較、g-localization、内部次数ごとの安定化へ新しい実中央商を入力する。`thm:ku-moving-section-reconstruction` は標的軌道Homのperfect性・導来基底変更を先に示し、作用付きlocalization unitと曲線のderived section unitを同定してtraceを比較する。同じHodge線を両側に保持し、負HomはSerre pairingによるsplit左逆で認識する。有限窓による実Morita核と任意の非平坦な普通基底変更とのcoherenceが得られ、graded section加群自体のperfect性は主張しない。

`cor:ku-moving-admissible-abel` がIの全相対条件とheart・核の降下を確認し、`thm:ku-moving-maximal-abel-stack` はO標識付き局所点模型内の全許容Abel実現を普遍非臨界開へ同定する。臨界排除は第三軌道複体の**導来ファイバー**の負cohomologyを使う。非正則基底ではcompact圏とD^b(coh)を混同せず、aisleの認識を相対Ind圏内で行う。全nc圏が点模型に属するという被覆や、任意の既存Abel heartの開性を主張するものではない。

今回の独立AI点検は、新二ソースの全本文とその既存入力への接続を対象とした。基点chartの実核と線束補正、全幾何体のMF周期、有限cdからunbounded生成への順序、unitとHodge線、負Hom、非平坦導来基底変更、Mの全条件、Abel降下と最大locusを点検した。一般理論の新規性は主張せず、Rainsの指定heartとsection heartを区別する。数値計算の再実行・形式証明器・人間による全証明査読・包括的な優先権確認は今回の点検に含めない。組版・参照検査の実測は[再現手順](../docs/reproduction.md)に分ける。

### heartの開性を使う際に残る仮定

Abramovich–Polishchuk, *Sheaves of t-structures and valuative criteria for stable complexes*, [arXiv:math/0309435v2](https://arxiv.org/pdf/math/0309435)、Theorem 2.6.1とProposition 3.3.2（PDF p.25）を確認した。固定Xのt構造からX×S上のconstant heartを作り、その既存heartへの対象の所属の開性を示す。

Polishchuk, *Constant families of t-structures on derived categories of coherent sheaves*, [arXiv:math/0606013v2](https://arxiv.org/pdf/math/0606013)、Proposition 2.3.7（PDF p.13）は、flatなX→Sと、既にD(X)上にあるNoetherianかつS-localなt構造を仮定する。Theorem 3.3.6（PDF pp.19–20）は固定XからX×Sへのconstant familyを構成する。いずれも、変動するsmooth properな非可換圏の一ファイバーのheartを代数的開近傍へ延長する一般定理としては使えない。Toën–Vaquiéの対象・核モジュライも比較先の圏族を先に要する。全Artin実現からZariski開のAbel族へ進むには、相対sectionの証明または追加の代数化入力が必要である。固定したXの非臨界点族と、曲面自身も動く局所点模型では、上記の実section証明と基点の実Abel atlasによりこの段階を完了した。既存のheart開性定理の仮定を外した一般的な代数化定理を得たとは主張しない。

### 逆被覆の分岐とモノドロミー

- Allcock–Hall, *Monodromy Groups of Hurwitz-type Problems*, [arXiv:0803.0237v1](https://arxiv.org/abs/0803.0237v1) (2008)。IntroductionのPDF pp.1,3を一次本文で確認した。単純分岐の局所モノドロミーは互換であり、連結な単純分岐次数4被覆のGalois閉包はS₄となる。この原理自体は古典的である。同論文の主結果はHurwitz空間自体のモノドロミーであり、本稿の一つの比較被覆の四分枝への作用とは異なる。刊行版の巻頁は今回確認せず、参照したarXiv版を引用する。
- [Stacks Tag 0C1B](https://stacks.math.columbia.edu/tag/0C1B)、Section 53.12の標数0のRiemann–Hurwitz公式を一次本文で確認した。次数2のB=1切断は種数1・次数4なので総分岐次数8であり、八つの単純分岐を検出すると追加の分岐がないと分かる。

本稿固有の計算は、両逆方程式のSylvester判別式、法11・19のBézout証明書、全lowerと全同値商を経たS₄・S₅、次数2のnormalizer符号捩れである。次数1の素数次数と互換による対称群判定、Galois対応、根号可解性の一般原理は既知の体論であり、原稿に必要な短い証明を記載する。これらの具体的比較射についての包括的な新規性調査は未完了。

### 有限族の全同値とVeronese復元

- Aitzhanova–Makar-Limanov–Umirbaev, *Automorphisms of Veronese subalgebras of polynomial algebras and free Poisson algebras*, J. Algebra Appl. **24** (2025), no.3, 2550095, DOI [10.1142/S0219498825500951](https://doi.org/10.1142/S0219498825500951)。[arXiv:2307.07823v1](https://arxiv.org/abs/2307.07823v1) §5、Corollaries 4–5、PDF p.11の本文を確認。二変数以上の多項式環について、全d乗根を取れる体上でVeroneseの全自己同型がd-graded自己同型へ持ち上がり、核がd乗根スカラーとなる。d-gradedは同論文のZ/d次数付けであり、通常のZ次数保存とは区別する。本稿の中央多項式部分の持上げと関連する既知結果である。本稿の `thm:ncdp-veronese-lift` は相対基底上の中央多項式環を内在的に認識し、二つの中央局所化から非可換Bを復元する。既知の多項式環の結論自体を新規としない。
- [Stacks Tag 06PH](https://stacks.math.columbia.edu/tag/06PH)、Lemma 80.11.7を確認。flat locally finite presentation群の自由作用には代数空間としてのfppf商がある。本稿の `lem:graded-isom-affine-quotient` は、次数1の同型行列とその逆から座標環の強Z次数付けを直接作り、商がさらにaffine有限表示であることを証明する。
- [Stacks Tag 02G8](https://stacks.math.columbia.edu/tag/02G8)、Lemma 29.36.12と [Tag 02GF](https://stacks.math.columbia.edu/tag/02GF)、Lemma 29.36.14を確認。有限型の射のunramified性をファイバーまたは余接加群で判定できる。`cor:finite-equivalence-unramified` では単位切断上の余接加群の支持を除き、群の平行移動から全同値スキームへ適用する。有限・flat・étaleな射やsmooth atlasとは同一視しない。

`thm:finite-anticanonical-isom` は既存の相対Serre・反標準豊富性を、構成した有限型Vの全基底変更上で使う。Veronese環の有限斉次表示、具体的なVeronese/tensor関手によるtails同値、有限高切断によるfppf降下は本文で証明する。同型関手とトーラス商の一般原理自体は標準的であり、相対非可換族へのこの適用について包括的優先権は未確認である。

`thm:finite-low-center-open` は既存の `lem:classical-casimir-center` と活性PBW filtrationを用いる。全次数の中心が最小であるというgeneric条件を、一つのZariski開へ読み替えない。固定qの有限行列だけを使う。`thm:low-center-zero-neighborhood` は方向解消上のδ_q/τを使い、全smooth係数・全射影方向の例外因子で単射性を確認する。properな悪条件像を除き、零切断近傍の非零部分全体で中心条件を得る。H→Eの開性と組み合わせた `cor:zero-neighborhood-full-graded-recognition` は、零方向・冪零基底を含めて通常Bからの全同値認識を与える。

### 有限型群oid・粗モジュライ・Artinの条件

以下は一次本文を確認した一般原理であり、それ自体を本研究の新規結果とはしない。

| 一次資料 | 適用箇所と範囲 |
|---|---|
| [Stacks 07VH](https://stacks.math.columbia.edu/tag/07VH)、Lemma 15.39.6；[039M](https://stacks.math.columbia.edu/tag/039M)、Lemma 41.11.3 | Noether有限型射の形式的smoothness、完成局所環によるétale判定。全Artin比較からsource完成を計算して実際のsmoothnessへ移す |
| [Stacks 052A](https://stacks.math.columbia.edu/tag/052A)、Proposition 29.28.1；[01V8](https://stacks.math.columbia.edu/tag/01V8)、Lemma 29.35.3 | generic flatnessとflat・有限表示・smooth fiberの判定。単位のfiberを群oid平行移動で全矢へ移す前に全sourceをflatにする。開集合が零切断を含むとはしない |
| [Stacks 06FI](https://stacks.math.columbia.edu/tag/06FI)、Theorem 97.17.2；[04YW](https://stacks.math.columbia.edu/tag/04YW) | flat有限表示群oidの商の代数性とunramified diagonalによるDM性。本稿はsmoothなfull群oidを先に構成する |
| [Stacks 0DUT](https://stacks.math.columbia.edu/tag/0DUT)、Theorem 106.13.9；[0DUW](https://stacks.math.columbia.edu/tag/0DUW)、Lemma 106.14.1 | finite inertiaによるKeel–Mori粗モジュライ代数空間と有限型性。各幾何安定化群が有限であるだけでは適用せず、inertia射自体の有限性を確認する。零切断近傍では古典Isomへの閉埋込みによる有限対角を使い、同Section 106.14のLemma 106.14.2から分離性を得る |
| [Stacks 06QJ](https://stacks.math.columbia.edu/tag/06QJ)、Proposition 101.28.9 | flat locally finitely presented inertiaの代数stackは代数空間上のgerbe。さらにfinite étale inertiaなら、smooth DM部分問題の粗空間もsmoothと分かる。分離性は別に必要 |
| [Stacks 02HY](https://stacks.math.columbia.edu/tag/02HY)、Lemma 37.12.2；[025G](https://stacks.math.columbia.edu/tag/025G)、Theorem 41.14.1 | Artin持上げ判定とétale monomorphismの開埋込み。HH¹剛性により通常graded矢H→Eに適用する |
| [Stacks 06PL](https://stacks.math.columbia.edu/tag/06PL)、Lemma 97.18.3 | 自明作用のclassifying stackが代数的となるには群がflat lfpであることが必要十分。V=A²、D={x=0,y≠0}、G=V⊔Dの反例に適用し、可換形式近傍だけからの大域化を否定する |
| [Stacks 07T0](https://stacks.math.columbia.edu/tag/07T0)、§98.1；[07XP](https://stacks.math.columbia.edu/tag/07XP)、§98.13、Example 98.13.2 | limit preservation、RS、effective formal objects、openness of versalityを分ける。本稿の構成族のeffectivityと、混合Isomによる可換特殊fiberを持つ任意の既存M族との同値の有効化を区別。全M自体へのArtin代数化基準を確認済みとはしない |

`thm:zero-neighborhood-full-dm` は、同じ有限型nc族の全同値スキームに、低次数のweighted-linear認識とCasimir Jacobianによる全source持上げを加えて上記の商原理を適用する。`thm:generic-full-dm-stack` はその非零開部分、`cor:generic-finite-inertia-coarse` はさらにinertiaをfinite化した開の粗空間である。一般平坦性だけから零切断を残すとはせず、方向解消上の有限中心行列とJΩ|Z=Idを使う。全点のAbel比較と任意の族の混合Isomを加えた `thm:zero-neighborhood-open-full-moduli` により、さらに零切断を保ってUを全M内の開部分と同定する。対称化中心の可換模型と古典対角を使う `thm:zero-neighborhood-finite-diagonal` が有限対角を与える。この具体的組合せの包括的優先権調査は未了である。

[Stacks 02HM](https://stacks.math.columbia.edu/tag/02HM)、Lemma 37.8.10の有限表示かつ形式étaleの判定を、非零矢の(g,source)写像に使用する。[04YK](https://stacks.math.columbia.edu/tag/04YK) §100.9の不変開と商の対応により、対象開のfull restrictionはUの開部分スタックとなる。[04YY](https://stacks.math.columbia.edu/tag/04YY)、Lemma 101.6.2の相対inertia核によるrepresentability判定と、[04XB](https://stacks.math.columbia.edu/tag/04XB) §100.3の表示上の判定は、可換点の実際の有限型étale sliceに用いる。これらも一般原理として引用し、既存の形式商から未確認の大域商を推論しない。


### 全非可換点のAbel比較・開埋込み・有限対角

- Lowen–Van den Bergh (2005) の [arXiv原本](https://arxiv.org/pdf/math/0405227)、Theorem 4.1.3、Theorem 6.1、Corollary 6.8はB∞同値としてのMorita・有界導来・Ind比較を与える。各構成ファイバーのcoherent圏の有限ホモロジー次元とcompact窓を使って適用する。Theorem 3.1とRemark 3.5の全Abel障害理論からHH²-torsorと二次Maurer–Cartan障害を使う。全Abel変形が最初からdg窓を持つと仮定しない。
- Lowen, *Hochschild cohomology, the characteristic morphism and derived deformations*, Compositio Math. **144** (2008), 1557–1580、DOI [10.1112/S0010437X08003655](https://doi.org/10.1112/S0010437X08003655)、[arXiv:0707.2602](https://arxiv.org/abs/0707.2602)。出版版と原本のTheorems 3.22・4.18、Remark 4.20を確認。実際に持ち上がる有限窓上でAbel変形類とdg変形類を合わせ、Hochschild複体の一次Bocksteinを[π,−]と同定する。任意の導来対象の無条件の持上げには使用しない。IIの実核障害の比較に引用するTheorem 4.8は別の結果であり、characteristic morphismによる対象持上げ障害の記述を与える。2026-11-30に出版版印刷頁1574のTheorem 4.8・Corollary 4.9を直接確認した。
- 次数2の二次障害の成分がPlücker関係I₂をちょうど張ることを、任意の `Sym²(V*)/L` を核とする試験拡大で証明する。これにより `rank[π,−]=binom(n−1,2)` を得る。方向解消上で `d²=τA` と書く有限行列とproperな悪条件像の除去が、全係数・全方向の一様性を与える。HH³の一定次元性やHKRの括弧両立は仮定しない。
- Yekutieli Theorem 11.1の体は実数体を含む任意Kを許すことを原文で確認した。[Stacks 0321](https://stacks.math.columbia.edu/tag/0321)、Lemma 10.158.8で係数体K/CをArtin環へ持ち上げ、有限分離拡大による有限étale降下で任意の剰余体を扱う。無限代数閉包をfppf被覆としない。
- 任意M族の反標準環にはDDL §3.3・Corollary 3.16の豊富列復元を使う。NoetherなZ-代数から環のNoether性と有限表示を本文で導く。負の軌道Homは相対Serreと有向ACMから消滅させる。
- [Stacks 04TK](https://stacks.math.columbia.edu/tag/04TK)、[04SZ](https://stacks.math.columbia.edu/tag/04SZ) により混合Isomの滑らかな群oid商が代数空間となる。局所有限表示monomorphismに全Artin持上げを適用し、[02HY](https://stacks.math.columbia.edu/tag/02HY) と代数空間版 [05W5](https://stacks.math.columbia.edu/tag/05W5) で開埋込みを得る。全Mの代数性を前提としない。
- Luna, *Slices étales*, Mémoires SMF **33** (1973), 81–105、DOI [10.24033/msmf.110](https://doi.org/10.24033/msmf.110)、[一次PDF](https://www.numdam.org/article/MSMF_1973__33__81_0.pdf)、I §4 Corollaire p.90を確認。affineスキームへの還元群作用で全stabilizer有限なら作用射有限という結果を、古典モジュライに適用する。非可換の全同値群oidへ直接還元群作用の定理を適用せず、shadowの古典Isomへ閉埋込みする。
- [Stacks 0DUA](https://stacks.math.columbia.edu/tag/0DUA) はproper inertiaの標的に対するstabilizer preserving locusの開性。[0DUS](https://stacks.math.columbia.edu/tag/0DUS) と [0DUE](https://stacks.math.columbia.edu/tag/0DUE) は粗空間のétale降下とwell-nigh affine被覆。可換点の実際の粗étale模型 `T/Aut(X)` と完成環 `R_X^Aut(X)` へ適用する。

これらの一般比較・商定理は既知である。本研究では、全方向の有限中心商について全点のAbel接空間を制御し、全同値を保った開埋込みと有限対角へ結び付ける。優先権は未確認である。


### 実際のPoisson比較とその幾何

- Anne Pichereau, *Poisson (co)homology and isolated singularities*, Journal of Algebra **299** (2006), no. 2, 747–777, DOI [10.1016/j.jalgebra.2005.10.029](https://doi.org/10.1016/j.jalgebra.2005.10.029)、[arXiv:math/0511201v2](https://arxiv.org/pdf/math/0511201v2)、Introductionの式(3)、PDF p.3を確認。三変数のJacobian Poisson括弧とCasimir超曲面への降下は既知である。本稿の新しい証明対象は、同じ中心元と全低次数交換子からの相対式、非被約係数上のPlücker恒等式、全O保存同値と基底変更に関する降下である。Pichereauの孤立特異点を仮定したPoissonコホモロジーの結論は本稿へ輸入しない。
- [Stacks 039M](https://stacks.math.columbia.edu/tag/039M) のNoether局所環と完成によるétale判定、[02GH](https://stacks.math.columbia.edu/tag/02GH) のétale locusの開性・étale射の平坦性と開写像性を、全可換点の形式比較へ適用する。
- [0DUA](https://stacks.math.columbia.edu/tag/0DUA) により零切断を保ってstabilizer preservingへ縮小し、[0DUS](https://stacks.math.columbia.edu/tag/0DUS) と [0DUE](https://stacks.math.columbia.edu/tag/0DUE) によって粗空間のCartesian正方形とétale射を得る。一般のétale射がstabilizer preservingであるとは仮定しない。
- [082J](https://stacks.math.columbia.edu/tag/082J) の代数空間版Zariski Main TheoremでΘ・shの準アフィン性と粗空間のスキーム性を得る。[0805](https://stacks.math.columbia.edu/tag/0805) はblow-upの平坦基底変更。これらは既知の一般定理であり、本稿ではPoisson側の既存幾何を移す。
- 原稿 `sec:poisson-shadow-comparison` のPoisson構成と上の入力を分けて点検した。次数2の全一般次数4は `sec:degree-two-shadow-degree` の中心torsor・exact fullEq・正規形・全lower・同じ群の商による追加の証明である。次数1も全lower・Poisson正規化・中心torsorと同じ群の商によって全一般次数5を得た。全同値降下・étale比較・一般次数・対称群モノドロミーの組合せについて包括的な優先権確認は未了である。

### 有限正規化・零切断の分枝・基底変更

以下の一次資料を2026-11-20に確認し、主原稿 `sec:finite-normalization-boundary` に適用した。

| 一次資料 | 適用箇所と範囲 |
|---|---|
| [Stacks 02LR](https://stacks.math.columbia.edu/tag/02LR) | 分離的準有限射に対するZariski主定理。正規な構成近傍を、その関数体拡大による相対正規化へ開埋込みする。正規性だけから有限性を結論しない |
| [Stacks 03GR](https://stacks.math.columbia.edu/tag/03GR) | Nagata基底上の相対正規化の有限性。本件の有限型複素スキームに適用し、関数体拡大による正規化を有限射とする |
| [Stacks 054F](https://stacks.math.columbia.edu/tag/054F) | 局所Noetherスキームの特殊化をDVRの射で実現する。境界点へ到達するDVRの一般点を正規化の一般点に取る。有限型C上の閉点や余次元1点だけに限定しない |
| [Stacks 034F](https://stacks.math.columbia.edu/tag/034F) | 正規性のsmooth局所性・smooth射による保存。判別式を反転した有限étale五次代数と、有限étale領域でのスタック引戻しの正規性に適用する |
| [Stacks 0ALJ](https://stacks.math.columbia.edu/tag/0ALJ)、[09ZL](https://stacks.math.columbia.edu/tag/09ZL) | 完備化によるHensel対と、その上の有限étale代数の一意な持上げ。零切断上の五枚の分裂を形式完成へ持ち上げる。Zariski開上の分裂は結論しない |

[Stacks 0GMJ](https://stacks.math.columbia.edu/tag/0GMJ) のスタックの正規化と、[081J](https://stacks.math.columbia.edu/tag/081J) のsmooth基底変更との可換性も一次本文を確認した。有限型C上のatlasに適用し、必要なら引戻しの被約化を別に正規化できることを用いる。

正規化は任意の基底変更と可換せず、有限正規化の粗スタックへの引戻しも正規とは限らない。主原稿 `prop:stack-pullback-finite-normalization` の `t=x²=y²` によるatlas `C[x,y]/(x²−y²)` が具体的な障害を与える。smooth基底変更との可換性を、一般にsmoothでない粗射へ適用してはならない。次数2の最高活性商の1+3形式模型も、この制約のため全Poisson粗空間へはまだ移送していない。

Zariski主定理・Nagata有限性・Hensel持上げ・判別式による非分岐判定は既知の原理である。本件で証明するのは、全同値不変な逆係数の正則延長、次数1の全零切断上の五枚と四枚の欠落、次数2のtrace不変量・接線判別因子・符号二次体を用いた各可換点上の欠落分岐点への適用である。この組合せについて包括的な新規性・優先権の確認は未了である。境界点を新しい非可換対象として構成したとは主張しない。

### Binary quarticの正規形と次数比較

- Christian Böhning, *The Rationality Problem in Invariant Theory*, [著者公開稿](https://www.math.uni-hamburg.de/home/boehning/research/invariant_theory_book.pdf)、191頁版、§3.3.1、Proposition 3.3.1.2・Corollary 3.3.1.3、本文pp.98–99（PDF pp.110–111）を確認。一般安定化群H=V₄、normalizer N(H)≅S₄、N(H)/H≅S₃、二係数固定部分によるsectionは既知である。著者稿の公開年は未確認。同名のarXiv:0904.0899v1は78頁と表示されるため、版や命題番号を同一視していない。
- 本稿では作用を f↦(det M)⁻²f(Mx) と固定し、cross-ratio・Lie軌道・二反射を直接計算する。新たに比較する内容は、規格化したSklyanin中心のshadow写像との同変性、二係数の次数4が全5係数へ保存されること、中心torsorと全Abel同値の商への接続である。古典的な正規形・normalizer自体を新規とはしない。

## 4. Compact持上げ、Serre、鎖formality、降下

| 一次資料 | 確認箇所と本稿での役割 |
|---|---|
| De Deken–Lowen (2011)、上記出版版 | Proposition 5.8（p.499）は平坦Abel変形で導来還元がcompactなら元もcompactとする。Proposition 5.9（p.500）はbounded aboveな生成系の持上げ。dg圏の対角に対しては同じcoinduction towerの論法を本文で直接証明し、Abel圏の定理を無説明で適用していない |
| Keller, *Deriving DG categories*, Ann. Sci. ENS 27 (1994), 63–102、DOI 10.24033/asens.1689、[出版版](https://www.numdam.org/article/ASENS_1994_4_27_1_63_0.pdf) | §§4.3, 8.2。compact生成系によるdg加群模型、導来Morita理論。必要なR-K-flat模型を選ぶ |
| Lowen–Van den Bergh, *On compact generation of deformed schemes*, Adv. Math. 244 (2013), 441–464、DOI 10.1016/j.aim.2013.04.024、[著者稿](https://win.uantwerpen.be/~wlowen/pdf%20papers/compactgen.pdf) | Proposition 3.7、Proposition 5.1。後者はample line bundleとH²(O)=0を持つ射影スキームの全Abel infinitesimal deformationのcompact生成。一般的先行結果として比較。本稿の任意基底変更・飽和性・proper性は有限Ore Čechで直接証明 |
| Shoikhet, *A proof of the Tsygan formality conjecture for chains*, Adv. Math. 179 (2003), 7–37、DOI 10.1016/S0001-8708(02)00023-3、[arXiv:math/0010321v2](https://arxiv.org/abs/math/0010321v2) | Theorem 2.2.7、§2.2.8、§§3.2–3.3。Kontsevich写像と対をなす鎖formality、零次項HKR、Poisson twist。本稿では多項式graphに制限して冪零係数上の有限和とし、任意基底変更を証明する |
| Dolgushev, *A formality theorem for Hochschild chains*, Adv. Math. 200 (2006), 51–101、DOI 10.1016/j.aim.2004.10.017、[arXiv:math/0402248v4](https://arxiv.org/abs/math/0402248v4) | Theorem 3。局所鎖formalityの線型座標変換に関する同変性。非線型座標変換の厳密同変性を仮定しない |
| Dolgushev, *The Van den Bergh duality and the modular symmetry of a Poisson variety*, Selecta Math. 14 (2009), 199–228、DOI 10.1007/s00029-008-0062-z、[arXiv:math/0612288v3](https://arxiv.org/abs/math/0612288v3) | Theorem 3、Definition 1、Proposition 1。一変数h進・滑らかなaffine複素多様体・自明なcanonicalという設定で、無捩れVan den Bergh双対化bimoduleと形式Poisson構造のunimodularityを比較する。Proposition 1は先頭項が至る所非零の形式体積の存在を与える。任意Artin係数上のambient CYは有限鎖twistで別に証明する。一方、`relative_center_lift.tex` は中央差Koszulで絶対CYへ移してこの絶対定理を適用し、体積密度の重み零成分から相対発散零を導く |
| Stacks Project、[Tag 0572](https://stacks.math.columbia.edu/tag/0572)、Lemma 37.23.6 | fppf被覆の局所準有限細分。局所Artin C基底では有限忠実平坦な局所Artin被覆に細分でき、全Čech環も局所Artinになる。この帰結から形式関手の等化子降下を証明し、stack化後のArtin完成を同定 |

上記一次資料の該当定理・係数環・射の定義を2026-11-20に確認した。Artin近傍の相対Serre公式はsmooth proper模型とHH¹対角剛性から証明する。分離型の有限パラメータ族では、相対局所コホモロジーと局所化bimoduleの双対から別に証明する。いずれもAS-Gorenstein indexだけから無捩れなSerre公式を結論していない。ambient CYはbimodule同型の主張であり、negative cyclic CY構造や非正則基底上のbalanced dualizing complexの全公理を付加していない。

## 5. 有限パラメータ族、局所双対、smoothness

### 5.1. Potential、負の補助次数、既知の中心式

- Ginzburg, *Calabi–Yau algebras*, [arXiv:math/0612139v3](https://arxiv.org/abs/math/0612139v3)、2007。Proposition 5.1.9と式(5.1.8)のHessian対角複体、Theorem 5.3.1(iii)の完全性とCY、Proposition 8.1.3(ii)のtensor flip対称性を確認。原資料の半単純基底の設定を任意係数環へ無説明で拡張しない。分離型では随伴次数のKoszul完全性、楕円型では三次AS正則代数の極小解消とファイバーごとの完全性を用い、自己双対性と任意基底変更を本文で証明する。
- Etingof–Ginzburgの上記一次定理を2026-11-20に再確認。負の補助次数によるfiltered量子化の一般原理は既知の枠組みと重なる。本稿は両次数・全nへの中央係数の付加、分離型の有限Casimir式、商の普遍自由性と規格化族の非零hでの普遍中心を具体化する。分離型の明示式そのものの新規性は未確定である。
- 同論文の参考文献[R]が指す [RainsのMagma形式中心元](https://math.mit.edu/~etingof/delpezzocenter) は取得を確認。E6/E7/E8の式があり、E7は `xy−q yx=t z+c1` 等の規約でzを消去した式。本稿の証明入力には使っていない。本稿の次数1中心との明示式の比較では、分母、関係式、正規化と中央係数の扱いの照合が残る。

### 5.2. 次数2の一般楕円型topと有限型係数への適用

| 一次資料 | 確認箇所・仮定 | 本稿での使用範囲 |
|---|---|---|
| Belmans–Raedschelders, *Derived categories of noncommutative quadrics and Hilbert squares*, IMRN 2020 (19), 6042–6069、DOI 10.1093/imrn/rny192、[arXiv:1605.02795v2](https://arxiv.org/pdf/1605.02795) | Example 3.11、式(75)–(76)。三次type-A関係式と除外集合 `{a²=b²=c²}∪{[0:0:1],[0:1:0]}` を明記 | `a=1+2βh²/3`, `b=−2+2βh²/3`, `c=αh²` とし、`a(a²−b²)≠0` を有限なAS正則条件として使う。h=0では元の三生成元表示を使い、多項式環に戻す。原論文AS1987の本文は未取得であり、ここで確認した具体的分類の出典はこの一次研究論文である |
| Artin–Tate–Van den Bergh, *Modules over regular algebras of dimension 3*, Invent. Math. 106 (1991), 335–388、[p.336](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0106/00000342?_format=xml)、[p.338](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0106/00000344?_format=xml)、[p.349](https://gdz.sub.uni-goettingen.de/fulltext/PPN356556735_0106/00000355?_format=xml)の一次資料 | §2 p.338は次数一生成の3次元正則代数のNoether性をATV1990 (8.1)として明記。Theorem 3.9 p.349は大域次元とGK次元がともにd≤4の正則Noether代数の整域性。Theorem II p.336は3次元正則代数が中心上有限加群となる条件を対応する自己同型σの有限位数性と同値にする | 三次type-Aの全正則複素ファイバーのNoether性・整域性に使用。滑らかな楕円point curveだけに制限する必要はない。Theorem IIは有限位数で中心が増大し得ることの根拠であり、有限開集合上で中心全体を一つの四次中心元で生成できると仮定しない。族の係数環上のNoether性や強Noether性はこれらの体上の定理から結論しない。GDZの該当三頁を直接取得して確認 |
| De Laet, *On the center of 3-dimensional and 4-dimensional Sklyanin algebras*, J. Algebra 487 (2017), 244–268、DOI 10.1016/j.jalgebra.2017.05.032、[arXiv:1612.06158v1](https://arxiv.org/pdf/1612.06158) | §5.2の四次中心元の式とTheorem 5.3。三次代数がAS正則であれば表示した元は中心的。表示された元が特別なパラメータで零になる可能性は排除していない | 最高次中心元の既知の式として引用する。本稿ではhを逆元にせず多項式係数の除算で可換極限へ延長し、九項の自由代数恒等式と正規化を `verify_cubic_top.py` で検算。自由語でのz²係数と整列基底での係数を区別する |

`papers/sections/elliptic_top.tex` の定理 `thm:elliptic-finite-central-family` は、これらの体上の結果をそのまま相対定理と呼び替えたものではない。最高次代数の各次数の有限局所自由性、全lowerに対する普遍PBW性、22未知数・活性次数6以下の中心方程式、低次係数を戻した際の三角行列、中心商の普遍正則性を証明している。局所化の分母が最高次係数だけに依存するため、lower係数にn−1個の中央一次変数の任意の斉次多項式を代入できる。

Sklyanin代数、四次中心元、固定CY topのfiltered変形の存在は既知である。本稿で区別している内容は、可換楕円型点を含む有限な開近傍、任意中央係数・任意基底変更、全nの重み付き超曲面への適用である。この組合せの包括的な新規性確認は未了。有限hの相対tailsと、滑らかな可換点を含むsmooth properな開近傍には、以下の相対曲線表示・積のNoether性・有限部分対角解消を用いる。中心全体の生成や全O-markedモジュライの有限型atlasを最高次構成だけから結論しない。

### 次数1のWeierstrass型とStephensonの分類

Stephenson, *Algebras associated to elliptic curves*, Trans. AMS 349 (1997), no.6, 2317–2340、[DOI 10.1090/S0002-9947-97-01769-8](https://doi.org/10.1090/S0002-9947-97-01769-8)。一次PDFのp.2318の定義とTheorem 1.1、pp.2336–2338の解消(5.5)・Theorem 5.7を確認した。重み1・2の二生成元代数S(a,b,c)は、明示的な11点を除けばAS正則Noether整域で、重み(1,2,3)の多項式Hilbert級数を持つ。これは有限除外の分類定理であり、genericという語を有限開へ読み替えたものではない。

本稿ではWeierstrass型potentialを階数6の有限忠実平坦被覆でこの標準形へ移し、例外点を避ける十分条件を `(1+αh⁴)(5+αh⁴)≠0` と具体化した。分類と固定CY topの全lower PBW・非スカラー中心元の存在は既知である。普遍係数上の相対CY、23未知数・活性次数9以下の中心行列、lower係数に依存しない分母、任意の非被約基底変更、全nの中央斉次係数への適用は本文で証明する。これらを組み合わせた相対構成の優先権は未確認。

### 5.3. 有限族の相対双対とsmoothnessの入力

| 一次資料 | 確認箇所・本稿での役割と限定 |
|---|---|
| Reyes–Rogalski–Zhang, *Skew Calabi–Yau algebras and homological identities*, Adv. Math. 264 (2014), 308–354、DOI 10.1016/j.aim.2014.07.010、[arXiv:1302.0437v2](https://arxiv.org/pdf/1302.0437) | Lemma 1.2。体上の連結次数付き代数についてskew CYとAS正則性を比較し、対角の双対からaugmentation Extを求めるHom–tensor随伴を証明する。本稿の体ファイバーに適用し、有限GK次元はHilbert級数から別途確認する。非正則係数環上の絶対AS正則性は主張せず、係数についてperfectな加群の相対双対を同じ随伴から本文で直接証明 |
| Yekutieli–Zhang, *Serre duality for noncommutative projective schemes*, Proc. AMS 125 (1997), 697–707、DOI 10.1090/S0002-9939-97-03782-9、[著者掲載出版版](https://www.math.bgu.ac.il/~amyekut/publications/nc-serre/paper.pdf) | Lemma 4.1はQGrの導来Homを切断加群の極限で記述。Theorem 4.2は体上の連結次数付き左右Noether環とbalanced dualizing complexを仮定し、局所双対・projective双対・χ等を与える。Corollary 4.3はAS–Gorensteinの場合のχ、cohomological dimension、dualizing sheaf、classical Cohen–Macaulay性。一般には双対bimoduleのNakayama捻りが残る。本稿の非正則基底上の無捩れ相対Serre式は、この絶対定理の直接適用ではなく、相対CYからの局所コホモロジーと局所化bimoduleの計算による |
| Toën–Vaquié, *Moduli of objects in dg-categories*, Ann. Sci. ENS (4) 40 (2007), 387–444、DOI 10.1016/j.ansens.2007.05.001、[出版版](https://www.numdam.org/article/ASENS_2007_4_40_3_387_0.pdf) | Lemma 2.8(1)はlocally perfectならperfect加群が相対pseudo-perfect、(2)はsmoothなら逆方向、(3)は両条件の下での同値。Theorem 3.6はDefinition 2.4の意味でfinite typeなdg圏の対象モジュライの局所幾何性・局所有限表示性。finite typeはhomotopically finitely presentedなdg代数によるMorita模型を要求し、通常代数の有限表示と異なる。Corollary 2.13はsmooth properからこの有限性を導く。proper性とSerre自己同値だけで対角のperfect性を代用しない。また固定dg圏の対象モジュライの定理を、可変な全O-marked圏のモジュライの代数性と同一視しない |

上記三論文の指定箇所を2026-11-20に一次資料で確認した。飽和性、有向ACM、χ、compact生成、相対proper性、perfect圏のSerre双対は `finite_tails.tex` と `elliptic_relative.tex` に記述する。対角のperfect性としてのsmoothnessは、それらを入力とする `finite_smoothness.tex` の別証明による。滑らかな開近傍の幾何学的ファイバーでは、smooth性によりcoherent対象がcompactとなり、Serre公式によりホモロジー次元がちょうどnであることを得る。Serre公式だけでsmoothnessや全coherent対象のperfect性を推論したものではない。

### 5.4. 相対曲線の切断環と強・積Noether性

- Keeler, *Ample filters of invertible sheaves*, J. Algebra 259 (2003), no.1, 243–283、DOI 10.1016/S0021-8693(02)00557-4；Corrigendum, J. Algebra 507 (2018), 592–598、DOI 10.1016/j.jalgebra.2018.03.024。[訂正を含むarXiv:math/0108068v5](https://arxiv.org/abs/math/0108068v5) のTheorems 1.3, 1.5, 7.13–7.14とErratum Theorem E2.5を2026-11-20に一次本文で確認した。Theorem 1.3の条件(A4)は、任意の固定線束HについてH⊗L_mが最終的に豊富となることからample filterを与える。Theorems 7.13–7.14は、可換noetherian環上のproper schemeについて、数値的quasi-unipotenceとあるL_mの豊富性からσ-amplenessを判定し、左右Noetherなtwisted homogeneous coordinate ringを与える。Theorem 1.5はprojective scheme上のcoherent層について、豊富線束の冪に任意のnef線束をtensorしたときの一様な高次コホモロジー消滅である。Erratum Theorem E2.5はその証明の基底変更による還元を修正し、結論を維持する。これらの定理は基底を体・被約環に限定せず、スキームの滑らかさ・整性も仮定しない。
- Keeler, *Noncommutative ampleness for multiple divisors*, J. Algebra 265 (2003), no.1, 299–311、[出版社ページ](https://www.sciencedirect.com/science/article/pii/S0021869303001261)、DOI 10.1016/S0021-8693(03)00126-1、[arXiv:math/0210417](https://arxiv.org/abs/math/0210417)、BibTeX key `KeelerMultiple2003`。出版社の書誌とabstractを確認した。Chanの多重斉次切断環を背景とし、THCRのtensor積のNoether性を含む先行研究として比較する。**本文の定理番号・完全な仮定・一般係数基底への適用範囲は未確認**であり、本稿の証明の数学的依存には加えない。本稿の相対積Noether性は、上記の確認済みFujita消滅と評価イデアルによって直接証明する。
- 本稿では、点曲線の二重対角線を理想(h,δ)で解消し、σ₀=idの滑らかな相対種数1曲線を構成する。最高次中心商の相対THCR同定を先に証明し、任意noetherian基底変更後に上の定理を適用する。σは基底上で各曲線の次数を保ち、相対数値同値類に恒等に作用する。中心正則拡大とfiltered PBWにより全lower・全nに拡張する。
- 積のNoether性は `lem:elliptic-bisection-noetherian` で別に証明する。二曲線の積上の二重切断環について、右イデアルの評価像を高い象限で安定させ、上の一様消滅で有限生成を得る。残る有限幅の行・列は各因子のNoether性で扱う。評価元の係数加群のflat性やイデアルのsaturationは仮定せず、導来projection formulaと両包含を使う。二つの普遍的に正則な中心元とfiltered PBWを経て、全n・全noetherian基底変更で `A^op⊗A` と `B^op⊗B` のNoether性を得る（`cor:elliptic-product-noetherian`）。片側の強Noether性だけから非可換tensor積のNoether性を推論しない。
- 上記のσ-ampleness/Noether原理や体上のSklyanin表示自体は既知である。本稿の可換極限を含む有限な開近傍、任意基底変更、二重切断環、中央多項式係数、全nの相対tailsへの適用という組合せの優先権は未確認。曲線表示は活性最高次商のものであり、n次元tails全体が曲線のcoherent圏になるとは主張しない。

次数1ではStephensonの §2.1、式(2.1.9)、§3の次数1線束の幾何を使う。本稿では有限被覆上で二重対角線を解消し、無限遠の切断P・QとσQ=Pから `L=O(P)` を構成する。次数1〜4の全射性と次数2線束の評価列から全次数生成、一般点のσ⁶≠idと階数比較から中心商の相対THCR同定を得る。強Noether性は上記Keelerの定理から、積は偶数Veroneseと次数2の二重切断環から得る。悪い閉集合の固有像・有限像による縮小と、有限忠実平坦降下を明記した。Stephensonの体上の幾何を相対定理と読み替えただけではない。

### 5.5. 滑らかな有限開近傍とatlasの接空間障害

`finite_smoothness.tex` の `thm:finite-family-smooth-open` は、次数1・2の分離型族と一般楕円型族の全n≥2を扱う。各構成族の中で全斉次式が滑らかな可換del Pezzo模型を与える任意の点について、smooth properな有限型Zariski開近傍を証明する。楕円型では各古典楕円型topの有限開近傍が前提であり、任意の非零hや任意のlower係数でsmoothであるとは主張しない。

証明は、Noetherな二重次数付き積上の平坦な対角、その有限部分解消、相対Serre双対による逆向きのHom複体のperfect性を用いる。特殊ファイバーの `HH¹(X)=0` と `X×X` の有限ホモロジー次元から得る射を、有限自由複体の消去によって開近傍へ持ち上げ、対角をcompact対象の直和因子にする。properなdg代数一般についてsmoothnessの開性を引用したものではない。反標準列の豊富性の開条件と交わらせると、任意の許されるnoetherian基底変更で非可換del Pezzo条件が成り立つ。幾何学的ファイバーのcoherent圏のホモロジー次元はnで、その有界導来圏はcompact圏と一致する（`cor:finite-family-ncdp-open`）。非正則基底上の全有界coherent導来圏までこの一致を拡張しない。

一方、`prop:one-parameter-atlas-obstruction` は、一つの共通量子化パラメータhを持つ表示族のPoisson成分のKodaira–Spencer階数がh=0で高々1であることを示す。全変形のPoisson接空間次元は次数1でn、次数2でbinom(n+1,2)なので、全n≥2で接写像が不足する。係数や座標枠を動かしても共通因子hのため一次のPoisson方向は増えず、これらの一方向族は可換点で形式的にsmoothではない。全方向の同時中心商はこの不足を解消し、そのArtin完成の完全性を§5.8の方法で証明する。有限型基底全体でのsmooth atlasは引き続き別の問題である。

### 5.6. 全方向を含む同時ambient族

Mori–Ueyama, *The classification of 3-dimensional noetherian cubic Calabi–Yau algebras*, J. Pure Appl. Algebra 223 (2019), no.5, 1946–1965、DOI 10.1016/j.jpaa.2018.08.009。[arXiv:1606.00183v3](https://arxiv.org/abs/1606.00183v3) のTheorem 3.4とCorollary 3.8を一次資料で確認した。前者は、二生成元四次cyclic tensorの二つの一次端点微分が独立で、二階端点微分の四成分の共通零点がP¹×P¹にないことを3-CYの必要十分条件とする。後者は二生成元四次potentialのJacobian代数について3-CY性と整域性の同値を与える。最高次の正則開集合と、同時中心商の普遍正則性を示す際の全複素ファイバーの整域性に使う。曲線の滑らかさやbinary quarticの判別式非零は要求しない。

本稿はこの判定から、四次式の偏極と交代形式Pを縮約する作用素 `T_(U,P)(ab)=Ũ(P♭a,P♭b,−,−)` による明示的十分条件 `g₂=det(1+4T)≠0` を得る。g₂(U,0)=1なので、全四次係数の零切断を含む有限主開である。活性binary quarticでは `g₂=1−16Ih⁴+128Jh⁶` となる。次数1ではStephensonの例外点と分離型Ore拡大によりΔ条件をambientから除き、`(1+A₄(D))(5+A₄(D))≠0` を得る。これらはambientの正則性の十分条件である。§5.9の相対THCR表示は特異・非被約なGorenstein曲線も扱い、楕円判別式の非零性を要求しない。両次数とも全体ファイバーのHilbert関数を固定してから、被約普遍係数環の関係行列で任意基底変更の平坦性を証明する。全方向の中心元と普遍正則な有限中心商は次項、同じ有限族のArtin完成は§5.8で扱う。中心構成と圏論的性質のための追加主開は存在を示したもので、最小の非消滅多項式は未計算である。

### 5.7. 同じambientの規格化中心と全方向の貼合せ

**相対局所中心。** `relative_center_lift.tex` の `lem:relative-formal-center-lift` と `prop:relative-finite-center-lift` は、正次数の中央変数sと内部次数0の係数cを持つ同じpotential表示について、次数4または6、完全対称化座標のz²係数1/2、可換極限Fという規格化を保つ中心元を与える。入力は先に証明したh-flat性と無捩れ相対3-CY性である。中心の存在を使って平坦性を示す循環はない。

- [Etingof–Ginzburg, Proposition 8.1.1(i), pp.1407–1408](https://ems.press/content/serial-article-files/31746) は、先頭potentialがxyz−yxz、正の生成重みの和がd、potentialの重み付き次数がd以下という形式設定で中心持上げを与える。(i)には孤立特異点条件がなく、後続の中心全体やcohomologyに関する主張の仮定と区別する。証明はRees変数を中央とするR=C[u]上の相対微分形式を用いている。本稿は中央変数の任意個数、全内部次数、z²係数の規格化、同じ代数への帰還、sの分母を導入しない有限代数化を明記する。
- [Dolgushev, Theorem 3、Definition 1、Proposition 1](https://arxiv.org/pdf/math/0612288) の適用では、中央係数c,sも座標に含めた滑らかな複素affine空間を使う。中央差のKoszul分解で相対CYから絶対CYへ移し、相対Kontsevich写像を内部次数0の部分に制限して元のambientとgauge同定する。相対二重ベクトル上では絶対グラフ公式と相対公式が一致する。得られた不変体積fωの密度の重み0部分f₀(c,h)は中央単元なので、標準相対体積の発散零が従う。活性多項式Poincaréホモトピーとtwisted H⁰写像から所要の中心を作る。Dolgushevの未確認の相対定理を仮定していない。
- 有限代数化はΩ=Sym(F)+hηという有限線型方程式の余核類を扱う。零切断の各局所環での完備化の忠実平坦性により、その類を消すf≡1 mod hが存在する。形式級数にh=1を代入する操作ではない。中心性と規格化は多項式恒等式なので、非平坦・非被約を含む任意の基底変更で保たれる。退化potentialの中心全体がFで生成されるとは主張しない。

**次数2の全係数・全方向中心。** `simultaneous_degree_two_center.tex` の `thm:simultaneous-degree-two-central-family` は、四次式の全係数と全Plücker方向を含む零切断の有限主開近傍で、規格化した中心元と普遍的に正則な中心商を与える。退化した四次式の個々のファイバーでPoisson中心が増えることと、整な普遍係数chart上の中心の核が `Sym⁴K⊕OF` であることを区別する。パラメータで除した交換子とz²係数を組み合わせた商束上の写像は、generic点で単射である。普遍方向空間が整で商束が局所自由なので、これは層として全体で単射となる。全零切断近傍の局所有限中心を入力にして、規格化中心の差をSym⁴Kとする短完全列を得る。全ファイバーでのkernelの一定性は要求しない。

| 一次資料 | 確認箇所と本稿での役割 |
|---|---|
| Guo–Lu–Sharpe, *Classical sheaf cohomology rings on Grassmannians*, [arXiv:1605.01410v2](https://arxiv.org/pdf/1605.01410), 2017 | Theorem 2.3、PDF pp.5–6。標準商束の双対が本稿のKに対応する。Borel–Weil–Bottの重み `(m,m,4,0,…,0)` から `H¹(Gr(2,E*),Sym⁴K(m))=0` が全m≥0で成立し、`H⁰(Sym⁴K)=0` となる。dim E=3はP²上のO(m−4)として直接処理する |
| Svanes, *Arithmetic Normality for Projective Embeddings of Flag Manifolds*, Math. Scand. 33 (1973), 55–68、[DOI 10.7146/math.scand.a-11471](https://doi.org/10.7146/math.scand.a-11471) | Theorem (3.7)は標準線束の切断乗法の全射、Theorems (4.3), (4.5)は旗多様体の射影埋込みの算術的正規性を与える。Plücker錐の正規性に使う。次数別切断環の同定 `H⁰(G,O_G(m))=C[C]_m` も得られ、研究ノートの形式jetによる別証明の入力となる |
| Stacks Project、[Tag 0AY8, Lemma 37.53.6](https://stacks.math.columbia.edu/tag/0AY8) | proper射、正規整な標的、被約な源、源の既約成分が標的を支配しgeneric fiberのH⁰が標的の関数体であることを仮定して `q_*O_Y=O_X` を与える。本稿の方向解消のproper birational射はこの条件を満たす。A₄の有限局所自由性とprojection formulaにより、方向空間上の有限中心切断を同じambientの切断へ降ろす |
| Mori–Ueyama (2019)、上記一次本文 | Corollary 3.8。最高次CY代数の整域性を全複素ファイバーに適用し、中央多項式拡大とPBW filtrationでambient全体へ移す。z²係数1/2により中心元が各ファイバーで非零であるため、次数別の掛算が局所分裂単射となり、任意基底変更後の正則性と商の平坦性を得る |

BWB消滅で規格化中心のtorsorを自明化する。局所中心が存在しない閉集合のproper像を除き、零切断を含むGL(E)不変主開をReynolds作用素で選ぶ。その逆像上の中心を正規錐へ降ろし、中心自身も同変に選ぶ。主開と中心をP↦−Pでも対称にすれば、中心はJ²を法としてSym(F)に一致する。中心の短完全列は局所分裂するので任意基底変更後も完全だが、その基底変更後の層が除した交換子のkernel全体であるとは主張しない。滑らかな係数の開近傍では、さらに像が部分束となりkernelの基底変更との両立も得られる。上の一次資料の指定箇所と、普遍係数の核・有限中心持上げの適用条件を2026-11-20に確認した。全係数への構成と既知の中心公式との一致・優先権は未確認である。

**次数1の全方向中心。** `simultaneous_degree_one_center.tex` の `lem:degree-one-all-top-finite-center` は、楕円判別式を使わず、`((1+αh⁴)(5+αh⁴))≠0` 上のWeierstrass topと全12個のlower係数に既存の23未知数中心行列を適用する。Etingof–Ginzburg Theorem 3.3.2(ii)の入力は固定した斉次CY topと任意lower potentialであり、genericまたは孤立特異点を仮定しない。この局所中心の分母はtop係数とhだけに依存する。これは共通の相対形式補題とは別の局所証明である。

大域的な主張 `thm:simultaneous-degree-one-central-family` は、全四次・六次係数と全D方向を扱う。GL(E)と両立する方向次数4までの中心jetを全係数の有理数恒等式で検算し、除した交換子についてI⁵を法とする中心jetを得る。方向空間P(E*)の `H¹(Sym⁶K(m))=0 (m≥5)` は偏極微分とその明示的な右逆から証明する。この高次消滅で全形式jetを貼り合わせ、blowup上の切断から同じambientのJ進完成へ降ろし、有限余核とArtin–Rees・Reynoldsにより有限中心元へ代数化する。有限jetの計算だけを厳密な中心性の証明とはしていない。全ファイバーの整域性と次数別局所分裂により、中心商の任意基底変更に対する正則性・平坦性を得る。

### 5.8. 同じ有限中心商族の全Artin比較

`simultaneous_formal_comparison.tex` の `lem:simultaneous-artin-abel-family` は、同時中心商を局所Artin環へ基底変更し、その次数別有限自由性から平坦な切断Z-代数変形を作る。De Deken–Lowen [Proposition 4.4, p.495](https://ems.press/content/serial-article-files/30497)によりQmodが平坦Abel変形を与え、Proposition 4.6と§§3.1、3.3により通常のQGrと一致する。有限型基底全体の強Noether性や相対tailsのsmoothnessを、このArtin比較の前提にはしていない。

`thm:simultaneous-central-all-artin` では、滑らかな可換点で係数の可換sliceを選ぶ。その有限族の完備局所環は、次数1では通常の形式円板、次数2では通常の形式円板とPlücker錐の完備化の積であり、既に求めた全Abel形式環と同じ表示を持つ。可換方向のKodaira–Spencer写像と一次交換子によるPoisson方向の写像がともに同型なので、自然変換に対応する完備局所環の自己写像は同型となる。HH¹によるframed自己同値の剛性と合わせ、同じ有限中心商族のArtin基底変更が全framed変形群oidを表す。次数2の二次Plücker関係を含む全形式環を使っており、接空間の一致だけから高次障害の消滅を結論していない。

以上により、同じ有限代数族の全Artin変形に対する形式的完全性を得る。有限基底上の強・積Noether性、相対tails・Serre式、smooth properな有限開近傍は、次項の独立した証明による。この有限族の全O保存同値の認識は§3に記した有限表示の結果で得た。全可換零切断を含む開部分のatlasは構成した。全モジュライを被覆するatlasは未解決である。既存の比較理論の一般原理は先行研究であり、全方向の有限中心商の構成、有限jetによる貼合せ、同じ族の全Artin比較という組合せの包括的な優先権確認は未了である。

### 5.9. 全topの退化曲線、Noether降下、有限基底上のnc族

**次数2の全二元四次式。** `degree_two_gorenstein_curve.tex` の `lem:degree-two-all-top-gorenstein-curve` と `thm:degree-two-all-top-thcr` は、全binary quartic係数のh=0を含む有限主開上で、解消point curveをP¹の有限平坦二重被覆として構成し、同じ活性最高次ambientの中心商を相対THCRと同定する。trace分裂 `p_*O=O⊕N⁻¹`、`deg N=2` により、節点・尖点・可約曲線とf=0の非被約な二重P¹を含めてGorenstein種数1と双対化層の自明性を得る。非被約ファイバーのnilradicalはO(−2)であり、`lem:degree-two-double-cover-cohomology` は正の成分次数を持つ線束のH¹消滅を、このnilradicalを含めて証明する。成分ごとの次数の保存からKeelerのTheorem 1.3を適用し、相対Fujita消滅から `lem:degree-two-gorenstein-bisection` の積Noether性を得る。全lower項と中央多項式係数への拡張は `cor:degree-two-all-top-strong-product`。行列式・blowup・分母を払ったshift恒等式の全係数検算は `verify_degree_two_gorenstein_curve.py` であり、最後のσ⁴検査だけmod h²と明記する。

**次数1の尖点を含む全Weierstrass top。** `degree_one_integral_curve.tex` は階数2の被覆 `k²=−α` を用い、三次根や `γ=6β−4k³` を可逆化しない表示でpoint curveを構成する。全幾何ファイバーは整なGorenstein種数1曲線で、α=β=0の尖点も含む。相対smooth locusの切断P・Qから次数1のLと大域生成な次数2のL₂を得て、正次数線束のH¹消滅と有限個の低次数の全射性でTHCRを同定する。偶数Veroneseを使う積Noether性と有限忠実平坦降下により、`thm:degree-one-all-top-noether` は全top・全lower・全nの任意Noether基底変更を扱う。Stephensonの体上の分類・幾何とKeelerの一般原理は既知の入力であり、退化を含む相対構成の証明は本文に記す。

**零方向を含むNoether性の降下。** `noether_descent.tex` の `lem:graded-jacobson-noether` は、可換Noether環R、`J⊂Jac(R)`、各次数が有限R加群である非負次数付き代数Cについて、C/JCのNoether性をCへ持ち上げる。J進随伴次数環はC/JC上の有限個の中央変数による商なのでNoetherであり、斉次イデアルの初項を有限生成元で消去した後、各内部次数の有限加群にKrull交叉を適用する。[Stacks Tag 00IQ, Lemma 10.51.5(2)](https://stacks.math.columbia.edu/tag/00IQ) を確認した。平坦性や完備性はこの補題の仮定ではない。

一般のJでは `R→R̂_J×∏R[a_i⁻¹]` を使う（`lem:completion-punctured-flat-cover`、`prop:noether-completion-punctured-gluing`）。完成の平坦性は [Tag 00MB](https://stacks.math.columbia.edu/tag/00MB)、スペクトル全射による忠実性は [Tag 00HQ](https://stacks.math.columbia.edu/tag/00HQ) による。完成の像がV(J)を、有限個の主開がその補集合を覆うため、完成自体を忠実平坦と仮定する必要がない。代わりに全ての1+Jを可逆化するJacobson局所化も使えるが、一つの有限表示局所化への置換は主張しない。方向解消のproper性は悪条件の像を除いて有限主開を選ぶためだけに使い、Noether性をproper射の平坦降下で得てはいない。これにより `thm:simultaneous-strong-product-noether` は、全係数の零切断を含む不変有限主開上の同じ同時ambient・中心商とその積について、任意Noether基底変更後の左右Noether性を与える。

**相対CY、tailsとsmooth proper開近傍。** `simultaneous_relative_geometry.tex` は上のNoether入力を使う。`lem:graded-fiberwise-projective` は有限な次数零Hom複体の行列消去から相対projective性を証明する。非零方向での活性potential複体、中央多項式係数のPBW filtration、中央差Koszulと、零方向の可換Koszul解消から、全ファイバーの無捩れCY同型を得る。相対対角のExtの最低次数は基底上の線束であり、左右作用の差を被約な普遍係数環上で消し、Koszul体積でその線束を有限開上自明化する。恒等式を確立してから任意の非被約基底へ移すのが `thm:simultaneous-relative-cy` である。体上のCY性を直接相対CY性と呼び替えたものではない。

`thm:simultaneous-relative-tails` は同じ有限族についてAbel平坦性、局所コホモロジー、飽和性・有向ACM・χ・豊富性、有限compact窓、相対proper性と無捩れSerre式 `S=(−(n−1))[n]` を与える。ここでは§5.3の既知の双対原理に加え、本稿の有限対角・相対局所双対の証明を使い、非正則基底に体上のbalanced dualizing定理を無条件に適用しない。さらに `thm:simultaneous-smooth-ncdp-open` は積代数上の有限部分対角解消、相対Serre双対、可換点のHH¹消滅を使い、**滑らかな全可換正規形の零切断を含む有限型開集合**で、同じ中心商がsmooth properなnc del Pezzo族となることを証明する。全係数の零切断では古典方程式自体が特異な場合もあるため、そこまでsmoothnessを主張しない。

これらと§5.8を合わせ、全framed Abel Artin変形を実現する同じ有限型nc族を得る。双対・ample filter・THCR・Krull交叉・忠実平坦降下の一般原理は既知である。全topの退化曲線、全独立方向への降下、同じ有限中心商の相対圏論的性質と全Artin比較を組み合わせた範囲の包括的な優先権は未確認である。全同値認識は§3の有限型開上で得た。追加開条件の明示、低次数中心が増える層での基本シフト復元、全モジュライのatlasと成分数は残る。

### 5.10. 同じ開近傍の低次数Hochschild剛性

[Stacks Tag 0BDI](https://stacks.math.columbia.edu/tag/0BDI)、Lemma 36.31.1はpseudo-coherent複体のファイバーコホモロジー次元の上半連続性と基底変更を与える。[Tag 0BCD](https://stacks.math.columbia.edu/tag/0BCD)、Lemma 15.77.7はperfect複体をある点のファイバーBetti数と同じ階数の有限自由模型で表せることを述べる。両本文を確認した。

`prop:simultaneous-hochschild-rigid-open` はsmooth properな有限窓dg模型の対角を使い、Hochschild複体が係数perfectで任意基底変更に可換することを直接証明する。単位のconeのTor振幅下界を2へ開化することで、非平坦基底でもHHの負次数消滅・HH⁰=基底・HH¹消滅を得る。可換点の入力は既存のHKR・Kodaira消滅・PoissonDP補題8.7である。nc点の対角Artin剛性には既存の `lem:diagonal-bimodule-rigidity` を適用する。一般のAbel変形とdg Hochschildの比較を追加仮定なしに結論していない。

## 二次零曲線の計算代数と古典的正規化

Hilbert–Burchは [Eisenbud–Sidman, Lectures on the Geometry of Syzygies, Theorem 2.2, p.126](https://eisenbud.github.io/papers/pdfs/2004-003.pdf) の著者公開稿を確認した。本稿では3×2行列の2次minor idealが高さ2であることを先に証明してから自由分解を適用する。重み付き次数の違いは自由加群のshiftに反映する。

2026-11-30に [Singular 4.4.1のsat_with_exp公式説明](https://www.singular.uni-kl.de/web/cmd/elim/sat-with-exp-04880da7.html) を確認した。返り値は飽和idealと安定する最小指数である。本稿はQQ上で指数7と単位idealを得てC⁷のideal包含を使う。[normal.libのgenus](https://www.singular.uni-kl.de/Manual/latest/sing_1476.htm) は射影閉包の算術種数からδを引く関数で、独立の予備計算にも使ったが、種数9の本証明は六通常二重点の分類と明示的な行列正規化に置く。

三重被覆の種数40には [Stacks, Section 53.12, Tag 0C1B](https://stacks.math.columbia.edu/tag/0C1B) の標数0のRiemann–Hurwitzを使う。正規化の有限性、通常二重点のδ=1、平面曲線の随伴四次式、Hilbert–Burch、弱三次曲面の反標準写像は既知の古典的原理である。本稿の計算対象は実際のKu–shadow二次差が定める特定の係数曲線であり、これらの原理を新規結果としない。係数の恒等式、6節点、種数9/40、全rank2と方向忘却の同定についての包括的優先権は未確認。弱三次曲面という補助模型をnc-cubicの三重積Torelliによる圏同値と扱わない。

## 6. 公表前に残る研究・文献上の課題

通常Kuの全次元復元については上記の近接するTorelli・変形研究との比較を先に行う。その他の優先する比較・調査は次の六点である。

臨界軌道の局所問題では、節点のr=2か3かと加群型、尖点の十二加群候補の選択と対応するd、第四の正確なSmith指数と第五以降の実積が残る。cの非零一次項、有限候補の上界、第四torsionの伝播は本文で証明した。これらを既知のBertini周期公式・Nash変換・DVR加群論と区別して比較し、包括的新規性を確認する。任意Abel充填の存在・不存在、全次数の最大torsion指数の非有界性は未解決である。

1. **動く古典族のAbel実現と先行研究比較。** 固定した複素次数1曲面では、U₀上の任意Noether基底のsection復元と最大Abel開を得た。全残余核の分類は動く次数一曲面族へ進み、古典Isom・局所定数整数・基底線束と全2射を保持する。O標識付き局所点模型は普遍点付き古典曲面stackとなり、実相対核によるétale局所幾何化を持つ次数一残余圏の古典companionは大域降下する。曲面と点が同時に動く非臨界族の実section復元・許容Abel降下・最大locusも証明した。縮約chartを加えた制御された開Vでは二次負Extにより非点対象を排除し、Abel locusをν(U₀)へ同定した。一般の大域perfect対象にはgcd・自己Eulerによるgerbeの制約を得た。局所幾何化済み許容Abel族ではsimple unobstructed対象の普遍rotation商によってaが消え、ε=−1からbも消えるため、全locally Noetherian基底で大域比較核が存在する。一次・二次軌道による点数値型は証明済みで、反標準交代写像が非零の部分では点idealの偶数shiftまで認識した。零pencilは二次評価射とgraded cuspによっても認識し、局所幾何化済みfull Abel部分を普遍非臨界開へ同定した。次は全nc範囲での局所模型の存在と境界・被覆、相対Bertini比較、一般の圏の形式の実障害類を調べる。KO分類、Bertini公式、Toën–Vaquiéの一般基礎環の対象モジュライ、偏極スキームの降下は既知入力である。各ファイバーのHH¹消滅だけで相対flat性やétale性を仮定せず、自己同型群の特殊化を保持する。Elagin–Shinderの告知に対応する全群定理の正確な内容・仮定・証明を取得し、優先権と寄与を確定する。Rainsの指定heartと本稿section heartの違いも保つ。
2. **全方向中心構成の比較と明示化。** 同じambient上の全方向中心と有限中心商、同じ族のArtin完成を既存の形式中心持上げ・filtered楕円代数・全Abel変形理論と比較する。追加の主開条件の明示、中心元の選択の違い、既知の公式との関係を調べる。
3. **全方向有限族と既存理論の比較。** 全topの退化曲線、強・積Noether性の零方向への降下、同じ族の相対tails・Serre・smooth proper開近傍を、既存のTHCR・filtered変形・圏の変形理論と比較する。Keelerのmultiple divisors論文の本文と正確な仮定を確認し、体上・相対基底上の適用範囲を整理する。同じ有限族の全Artin普遍性と、全O同値による有限型atlasを区別する。
4. **滑らかな開集合の明示。** 得られた有限部分対角解消とHom複体から、具体的な係数の非消滅条件を計算する。開近傍の存在証明と、その判別式の明示は異なる状態である。
5. **全O同値と大域モジュライ。** 零切断を含む有限型DM開部分Uの全点Artin普遍性、有限対角、Poissonモジュライへのétale比較、正規CM準アフィン粗空間、shadowの平坦性と粗射の正確な平坦locus、比較射の次数5・4とS₅・S₄モノドロミーを得た。次は比較射の開像と有限正規化の境界、Uの被覆範囲と可換locusに接しない成分、特殊安定化群の不変式を調べる。Toën–Vaquiéの固定dg圏の対象モジュライを、可変な全O-marked圏のモジュライと同一視しない。
6. **退化曲線を含む構成と新規性。** 解消point curve、次数1の尖点と次数2のribbonを含む相対THCR、二重切断環による積Noether性、smoothnessの有限開近傍を、既存の楕円代数・非可換del Pezzo・変形圏の構成と比較する。中心増大層を含む適用範囲と、各主張の優先権を確認する。

一般nでの全Abel形式群oid、nc多様体条件のArtin持上げ、形式粗商、具体量子化の完全性、任意指数Veronese復元、有限型族のCasimir・普遍中心・相対双対、全topの退化曲線を含む相対THCRと積Noether性、全方向の同時中心商・相対tails・smooth proper開近傍・全Artin比較という組合せについて、包括的な優先権調査は未了。変形・compact持上げ・formality・CY potentialの中心存在・Sklyanin中心元・Borel–Weil–Bott・σ-ampleness・THCRのtensor積に関する一般結果は既知の研究として区別する。非可換del Pezzo曲面の各定義、AS Z-代数、marked quiver、非可換吹上げとの比較も継続する。講演概要にある未公表の一般次数の主張は確立済み定理として引用しない。
