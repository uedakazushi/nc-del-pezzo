# 研究方針：次数1・2の非可換del Pezzo n-fold

**2026-12-01（JST） / v0.53。再開時に最初に読む。**

正本は [uedakazushi/nc-del-pezzo](https://github.com/uedakazushi/nc-del-pezzo) のmain。本共同研究の入口は [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa)。続いて [研究ノート](research/research_notes.md)、[主原稿](papers/nc-del-pezzo.tex)、[再現手順](docs/reproduction.md) を読む。

## A. 研究一般の原則と保存許可

1. **最優先目標。** 研究全体の価値の最大化を、個々の計算・当初の課題・原稿の規模より上位に置く。数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性を総合して目標と方針を選ぶ。重要な変更では現在の理由と元の目標の解決済み・未解決部分を簡潔に整理し、有効な方針として書き換える。変更履歴を積み上げない。
2. **主張の確実性。** 証明済み、追加仮定付き、証明未完成、予想、計算的観察を区別する。仮定、依存、証明所在、未解決箇所を明記する。原稿の証明、今回の点検、実行した計算を別の状態とする。誤りは依存結果と関係する要約・方針にも反映し、有用な反例や障害はノートへ整理する。既知結果と本研究の成果、新規性未確認を区別する。
3. **先行研究。** 主要な主張の一次資料を読み、既存結果の仮定・範囲と本研究の貢献を Introduction で比較する。未確認の内容・書誌情報を推測しない。必要な識別子・参照箇所を保持するが、外部PDFや検索結果を大量収録しない。
4. **公表用論文。** 原則として日本語 LuaLaTeX を用い、十分な証明と明確な仮定を備える。現在の結果を理解しやすい順に統合し、数学的価値に応じて分割・統合する。有効で公表価値のある成果・証明を軽量化のために削らない。未完成原稿を完成と扱わない。
5. **研究ノート。** 現在有効な着想、補題、例、計算、反例、本質的な障害、文献比較を整理する。日誌・実況・全試行履歴・重複説明は収録しない。再取得が難しい情報は保持する。論文にある完全な証明は再掲せず参照する。
6. **研究再開。** 現行の一式から目標・到達点・核心・次の着手方法を理解できるようにする。必要な知識を会話だけに残さず、記法・ファイル名・参照・主張の状態を整合させる。
7. **現行一式の軽量化。** 方針・ノート・論文と必要なソース、文献、コード、入力、証明書、再現手順だけを保持する。旧版ZIP、旧稿、バックアップ、ログ、編集記録、入れ子ZIP、キャッシュ、中間生成物は追跡しない。数学的内容と検証可能性は維持する。Library段階のbundleには組版済みPDFも含める。
8. **保存許可と管理段階。** GitHub管理前は区切りごとに自己完結した現行bundleを承諾不要でLibraryへ保存する。ユーザーが本repoを指定した現段階では `main` が正本であり、通常コミットとmainへのpushを承諾不要で行う。15〜30分を目安に区切り、並行変更を保持する。force pushとGitHub Actionsの追加・起動は行わない。Libraryへの定常的な二重保存・ZIP作成は不要で、push失敗時の緊急保存か明示的依頼に限る。既存Libraryファイルは明示的指示なしに削除しない。
9. **原稿配置と再現可能性。** 主原稿は `papers/nc-del-pezzo.tex`。research-hub-okawaの `papers/paper-template.tex`、`papers/README.md` とlatexmk・VS Code設定を参考にし、LuaLaTeX・latexmk・LaTeX WorkshopでPDFとSyncTeXを `build/` に生成する。改名時はinput・文献・root指定と全案内を更新する。日付・版、生成、証明点検、計算、組版、GitHub反映、緊急Library保存は別々の確認状態とする。
10. **hub更新義務。** 区切りには本repoの原稿・ノート・方針・READMEを先に保存し、続いてresearch-hub-okawaの該当項目へ到達点、確実性、障害、次の一手、依存、正本・再開先、実際の資料確認日を反映する。最新hubと並行変更を確認し、詳細todo・証明・履歴を重複させない。実質的変化なしの日付更新は不要。成果保存とhub更新の成否を別々に確認し、失敗時は未反映項目と理由を報告する。

### A.1. 共同研究での適用

本研究は大川新之介・植田一石の共同研究として運用する。共有用の概要はresearch-hub-okawa、数学的内容は本repoのmainを正本とする。個人の研究・会話・私的評価を共有資料へ移さず、共同研究の未公表情報を個人hubや個人Library、外部公開先へ自動転記しない。GitHub以前またはpush失敗時の保存先も両者が認めた共有範囲内に限る。通常の研究・保存は進めるが、大幅な目標変更、公開範囲・権限、著者・謝辞・公表・投稿は両者の合意を要する。論文著者欄は未確定のまま空欄とし、AI点検・人間による確認・外部査読を分ける。個人hubの更新を共同研究者への義務にせず、適用される共有用AGENTS.mdに従って対象repo→共同研究hubの順に保存する。

## B. この研究の目標と定義

### 公表用原稿の分担

研究と計算資産は本repoに保ち、論文を四稿へ分ける。I [nc-del-pezzo.tex](papers/nc-del-pezzo.tex) は全O保存モジュライとPoisson比較、II [kuznetsov-components.tex](papers/kuznetsov-components.tex) は通常残余圏の古典復元、III [surface-gluing.tex](papers/surface-gluing.tex) は曲面の貼合せとAbel実現、IV [poisson-shadows.tex](papers/poisson-shadows.tex) は二つの古典模型の高次の差と同時固定変形を担う。主原稿の指定パスにはIの実際の本文を置き、索引にはしない。

四稿を分ける理由は、問い・中心定理・必要な前提・未解決部分がそれぞれ異なるためである。共有する定義・計算資産・訂正の伝播は一repoで管理する。元の全モジュライの成分分類は未解決のまま保持するが、その解決をI・IIの公表準備の条件にはしない。各証明の正本を一稿に定め、他稿は仮定・結論・定理参照を明記する。主たる証明依存はI→II、I・II→III、I・II・III→IVである。詳細は [四稿の依存表](research/paper_dependencies.md) に置く。

研究はIIIの、非臨界点族の相対section復元、一般の有限点認識、全Morita核と古典companionを基礎とする。full幾何的Abel部分 `A^(O,geom)≃𝓤` は全M内の開であり、有限対角を持つ滑らかで既約な10次元有限型DMスタックとなる。𝓤は古典次数1曲面stack上の普遍非臨界開で、任意の局所NoetherなM族において幾何的残余ファイバーから所属を判定できる。𝓤に属する任意の局所Noetherスキーム上の族には古典companionと大域比較核が存在する。companionは普遍的な相対アフィン化であり、全𝓤上のaffine値不変量は可換零切断上の値で決まる。一方、既存の選んだ `W=𝔘^geom_(2,1)` は真部分であり、Θとshadowは全𝓤へ正則延長しない。その粗射の最大正則域は非零の極因子の補集合である。実B₃では相対Fitt₈=I_Zと第一DVR指数に加え、固定曲面の節点でFitt₇=(st,s^r,t^r)、r∈{2,3}とcompleted moduleの四候補を得た。尖点のcompleted moduleは選んだ実係数に関する十二表示、第二Fitting idealはJ_d、d∈{0,…,4}の五候補で、局所長6+d、全非局所自由スキームの長さは36以上60以下となる。第一blow-up後の有限残余Δが二指数の差を測り、固定Xの全臨界弧でa≤b≤2aを得た。第四軌道では実積T₃⊗W↪T₄とlength T₄≥2(a+b)+2を証明した。比較dg関手と実Serre可換同型を追加仮定するとtrace倍率にv(λ)≥bという障害がある。次は実η係数とc進最小位数から節点四候補・尖点十二候補を選び、第四以降の最大torsion指数、任意の許容Abel充填と極の具体式を調べる。Wの欠落と非幾何的対象の存在を区別し、全モジュライの被覆・成分分類と包括的新規性は未解決として保持する。

有限点認識は層表示・安定性・torsion消滅を仮定しない。自己Ext(1,2,0)の対象Nについて、χ(B₂)=4とH⁻¹B₂=0だけで実回転を除いて点模型を認識し、H⁻¹B₃=0を加えると非臨界Abel型となる。零反標準pencilでは二次評価射から中心作用を零化し、Koszul分裂とgraded cuspの分類を使う。全幾何ファイバーからの相対認識、任意locally Noetherian基底での大域比較核も既存の入力として保持する。

### 中心目標と現在の数学的範囲

**研究固有の選択基準。** 中心となる問いは、構造対象付き非可換del Pezzo圏から何が内在的に復元され、非可換方向がどこに記録されるかである。古典companion・例外blockとの貼合せ・Poisson shadowの関係を、実際の族と射の定理で説明することを優先する。新たな個別計算は、この構造を判別する、一般公式の自由度を減らす、または未確認の仮定を検証する場合に進める。既存の主張の証明点検と一次文献の比較を公表可能性の条件とし、計算例・ファイル数・原稿の頁数の増加を達成基準にしない。

**幾何化の開性と適用範囲。** II [幾何的dg locus](papers/sections/kuznetsov_geometric_locus.tex) は、任意の局所Noetherな複素基底上の相対smooth proper dg族について、次数1・2曲面のKuと同値な幾何ファイバーの集合が開であり、その上に実perfect核によるétale局所比較が存在することを証明する。相対対角のcompact性は仮定であり、ファイバーごとのsmooth proper性で代用しない。III [全幾何的Abel開と境界](papers/sections/kuznetsov_gluing_geometric_boundary.tex) は、Artin基底上の七軌道の還元生成と対角の冪零持上げで全MのAbel変形をsmooth proper Morita変形へ移し、全係数体のArtin群oid比較とIの混合同値層から𝓤→Mを開埋込みとする。全Mの代数性や一般基底の任意M族の相対smoothnessを先に仮定しない。全𝓤の形式変形は点付き古典曲面の変形群oidに等しく、companion射は滑らかで相対次元2である。

**二つの開部分とアフィン化・極境界。** Iの構成開𝔘と、IIIのfull幾何的部分𝓤を区別する。𝓤の粗空間M_geomは非準アフィンだが、Wの粗空間はIの準アフィンM^ncの開である。固定companion Xの非臨界開は粗空間へ有限に写り、p₀を通る滑らかな反標準楕円曲線Eを全体として含む。III `thm:ku-geometric-relative-affinization` は任意locally Noetherian基底変更でρ_*O=Oを証明し、affine・quasi-affine値射のcompanionへの因子化を与える。粗companion M_geom→M_clはアフィン化であるがproperでもaffineでもない。固定XのH¹(U_X,O)は無限次元であり、cohomologically affine性は含まない。Θとその粗射の非延長はIII、shadowと粗shadowの非延長はIV [大域shadow障害](papers/sections/kuznetsov_shadow_global_obstruction.tex) に置く。粗射の最大正則域は、座標生成元の極の台の合併で定まる被約因子の補集合であり、生成系に依存しない。粗Θの極は各Xの全ての滑らかな反標準Eと交わり、粗shadowでもFermatを含む稠密開S₁°の各X・全Eで同じ結論となる。極の支持・位数の具体式、最大粗正則域でのstack値射の持上げとétale性は未決定である。粗商で二次係数自体が非零であることや、極因子の任意基底変更互換は主張しない。

**臨界弧の付値。** [DVR指数と充填](papers/sections/kuznetsov_gluing_valuative.tex) は、良い古典還元を持つ点族で一般点が非臨界、特殊点が臨界なら、`B₃≃R⁷⊕R/(π^a)⊕R/(π^b)`、`1≤a≤b` と証明する。Fitt₈とFitt₇の付値はaとa+bで、分岐指数eによりea,ebへ移る。[実三次cone](papers/sections/kuznetsov_gluing_cubic.tex) の `cor:ku-cubic-relative-first-fitting` は任意locally Noetherian基底の動く曲面族にFitt₈=I_Z、Fitt₇⊆I_Z²を与えるので、DVR上で `c=v(p*I_Z(X_R/R))` とすればa=c、a+b≥2cとなる。一般基底上の負cohomologyの消滅は含めない。定数曲面族の節点ではc=v(m_z)、尖点ではc=min{2v(x),v(y)}である。さらに固定Xの全臨界弧ではa≤b≤2aとなる（`cor:ku-cubic-all-critical-smith-bound`）。この上界を曲面自体が動くDVR族へは拡張していない。

**節点の三次層の四候補と二指数の局所式。** 固定した滑らかな複素曲面Xの節点では、完備局所環R=C[[s,t]]の適切な座標で `J=Fitt₇(B₃)=(st,s^r,t^r)`、r∈{2,3}となる。可視blockの異なる固有値、Bertini対合による二つの初期方向の交換に加え、実回転核T³≃β*[1]によるA^(2)のgraph表示から残る第三行を使い、`(st,s³,t³)⊆J` を得る。completed moduleは各rについて `R⁶⊕J` または `R⁵⊕(s,t^(r−1))⊕(s^(r−1),t)` の二型、合計四候補となる。二重双対との差の長さは2r−1または2r−2、第二Fittingスキームの局所長は3または5である。節点へ向かう全弧でm=v(s)、n=v(t)と置けば、a=min{m,n}、a+b=min{m+n,rm,rn}。実際のrと二型の選択は未決定であり、抽象模型を実点貼合せの計算とは扱わない。正本は `thm:ku-cubic-node-exponent-two-or-three`、`cor:ku-cubic-node-four-types`、`cor:ku-cubic-node-all-smith-indices`。

**尖点の五つの第二Fitting ideal。** β同変局所座標でI=(x²,y)、β(x,y)=(x,−y)とする。非被約Z上の導手係数代数は `Q=(R/I)[z]/(z²−3x)≃C[z]/(z⁴)`。実δからc≡κx mod I（κ≠0）と、a₀/yが単元、(a₀,b₀)=Iとなる実表示を得る。`K=(b₀²−ca₀²,a₀²y,a₀b₀y)` と置くとK⊆J⊆I²、length(R/K)=10であり、実minorの関係からI²/K≃C[τ]/(τ⁴)におけるJ/Kはidealとなる。従ってJは順に `I²`、`K+(a₀b₀,b₀²)`、`K+(b₀²,ca₀b₀)`、`K+(ca₀b₀)`、`K` の五候補J_d（d=0,…,4）に限られる。局所長は6+d、Δ≃Spec C[τ]/(τ^d)であり、実際のdは、下記の十二表示からどれが選ばれるかに依存する。正本は `lem:ku-cubic-cusp-critical-conductor`、`thm:ku-cubic-cusp-five-fitting-ideals`。r=3の節点数をkとすると、全長は正確に `36+2k+Σ_p d_p≤60` となる（`cor:ku-cubic-global-length-sixty`）。上限・下限や各候補の実現はまだ主張しない。

**尖点のcompleted moduleの十二表示。** 全局所環上で同変に最小化し、実d₂=yℓの成分ideal(y)とyの反不変性からℓを固有共変ベクトルに取る。ℓ,ℓM₀は逆指標の双対基底となり、R=C[[a,c]]、β(a)=−a、β(c)=c、b=c²u(c)+a²v(c,a²)（uは単元）の表示を得る。共通三行の行空間P₃=R(b,−a)+R(−ac,b)+R(−a²,0)を除くと、M=IR²/P₃は長さ6で、`M=(C[[c]]/(c⁴))U⊕(C[[c]]/(c²))V`、aU=0、aV=c²u(c)Uとなる。Bertini固有部分に分けると追加行空間は `c^r C[[c]]U⊕c^s C[[c]]V`、0≤r≤4、0≤s≤2、r≤s+2の十二組に限られる。P₃に(c^r a,0)、(c^s b,0)を加えた行列D_(r,s)に対し `B₃≃R⁴⊕coker D_(r,s)`、`d=min{2r,2s+1,4}`、二重双対欠損長は4+r+sである。二つの長さの組が十二表示を区別する。正本は `thm:ku-cubic-cusp-twelve-modules`、`eq:ku-cubic-cusp-twelve-presentations`。固定した実係数a,b,cについての分類であり、実際のr,s、全候補の幾何学的実現、異なる係数の高次項を普遍的に除去することは未主張である。

**臨界idealのblow-upと最小の厚み。** 固定XでI=I_Z、Y=Bl_I X、I O_Y=O_Y(−E)とすると、三次層のstrict transformはFitt₈=O_Y、Fitt₇=𝔡=J O_Y⊗O_Y(2E)を持つ。有限残余スキームΔ=V(𝔡)との接触が、持ち上げたDVR弧で `b−a=v(𝔡)` を与える。節点ではΔは空または二つの被約点、尖点では唯一のA₁特異点に支持する長さd≤4のcurvilinearスキームである。尖点のa₀-chartでは残余idealは正確に `(y,τ²−c,τ^d)` で、`cor:ku-cubic-cusp-all-smith-indices` はこれによる全弧の二指数公式を与える。`J=I² ⇔ Δ=∅ ⇔ 全臨界弧でa=b ⇔ length(O_X/J)=36` を証明したが、これらが実際に成立するかは未決定である。`prop:ku-cubic-second-fitting-linear-criterion` はI/mIの実一次行列について、節点の二方向・尖点の一方向の階数二を調べればJ=I²を判定できるとする。blow-upによる局所自由化は三次cohomology層の操作であり、graded積・Morita同値・許容Abel充填を与えるものではない。

**充填とSerre trace。** 幾何的Abel充填の存在は特殊点の非臨界性と同値で、指定generic O同値を保つ充填は一意である。臨界弧の許容充填が存在すれば特殊残余圏は非幾何的だが、その存在・不存在は未決定である。`prop:ku-critical-serre-trace-order` は、実点模型から仮想充填へgeneric O同値を延長するdg関手Fと、実際の自然同型F S_C≃S_D Fを追加仮定し、trace倍率にv(λ)≥bを与える。F自体のMorita同値性は不要であり、generic traceを保存する標準Serre比較は延長できない。同じλは全正次数軌道のtorsionを消すが、その指数の非有界性は未証明。これを任意充填の不存在へ読み替えない。

**第四軌道のtorsion伝播。** 実Serre coneの二添字再帰から、補助複体H₁,₂が全点で階数3の束となることを証明した。第四軌道の振幅は[-1,0]、臨界点でh⁻¹≥6、h⁰=11+h⁻¹≥17である。固定Xの臨界DVR弧ではB₄≃R¹¹⊕T₄となり、T₄の最小生成元数は少なくとも6、実積はT₃⊗W_R↪T₄を与える。従ってlength T₄≥2(a+b)+2、最大torsion指数はc₄≥c₃=bとなる。c₄>bや全次数での非有界性は未証明であり、長さの増大と区別する。正本は `lem:ku-fourth-rank-three-auxiliary`、`prop:ku-fourth-amplitude-critical-lower-bound`、`cor:ku-fourth-dvr-torsion-propagation`。許容充填の存在は仮定しない。

固定した次数1曲面の点gluingから、全X上のsmooth properな三角dg族と、最大の非可換del Pezzo Abel実現開 `U_X^Ab=U₀=X\|Z|` を得た。反標準pencilの臨界スキームZは長さ12で、全ての臨界点に三次の負Extが正確に2次元現れる。非臨界開の相対section復元と合わせて `p₀∈U_X^Ab=U₀⊊X` となる。対称二次積の余核は `I_Z⊗L³⊗(det H⁰(L))⁻¹` であり、その3×3小行列式からZのscheme構造を復元した。三次複体自身は全X上の階数7のtorsion-free層で、臨界点では最小自由解消 `0→R²→R⁹→B₃→0` を持つ。非臨界点ではRainsの指定heartと貼合せを比較し、全正次数のACM消滅と各ファイバーの反標準環の左右強Noether性を証明した。全非負次数の集中locusも正確にU₀であり、この族では三次の検査で全次数を判定できる。

全p∈U₀で七対象 `e,σe,…,σ⁶e` の直和がInd圏のcompact generatorとなり、元のsmooth proper圏のclassicalかつstrong generatorとなることまで証明した。反標準環族BはU₀上で次数三以下の生成束と次数八以下の関係束を持ち、この有限表示は任意の非被約・非Noether基底変更と両立する。一方、滑らかなdel Pezzo companionにも、Rainsの選んだheartでは反標準類がnef錐の境界となりample pair条件が失敗する実例がある。元のO標識でEuler標数−1を持つθ固定球面層を、古典的(−1)曲線上の具体的な点で構成した。同じC_pには右section環から別の豊富なheartを復元でき、根対象が両heartで同じcohomological次数にあるとは限らないため、指定heartの反例と両立する。

各固定複素点 `p∈U₀(C)` について、右section環 `R=B(p)^op` から構造対象付き同値 `C_p≃Dᵇ(qgr_r R)` を構成した。eはO、σは(1)へ移り、`qgr_r R` はNoetherな豊富heart、homological dimension 2を持つ。証明はIIIの [右section環からの導来復元](papers/sections/kuznetsov_gluing_section_reconstruction.tex)、`thm:ku-noncritical-section-reconstruction` に置く。既存の全正次数ACM・中央THCR商・強Noether性・七対象生成を入力とし、実section関手、商曲線の随伴単位によるExt²比較、smooth対角による本質的全射の主要論証を別担当のAIが点検した。既存入力の全再検証・形式証明器・包括的新規性確認とは区別し、新たな数値計算による確認とは扱わない。

固定点の復元は任意のNoether C-代数Aへ拡張し、`Ind(C_p)⊗D(A)≃D(QGr_r(R_p⊗A))` とcompact部分の同値を得た。従って各 `p∈U₀(C)` はMの全基底変更条件を満たす。さらに、任意のsmooth properなO-marked通常Artin Morita変形は、実section環から許容Abel族として復元される。この構成も任意Noether係数変更と両立し、許容Abel変形の同型類は点付き古典変形と一致する。証明はIIIの [係数拡大](papers/sections/kuznetsov_gluing_base_change.tex) と [Artin復元](papers/sections/kuznetsov_gluing_artin_section.tex)。非正則基底のperfect部分と有界coherent部分を区別し、任意flat Abel変形全体との同定は主張しない。

動くU₀上の軌道環族と積代数は、任意Noether基底変更後に左右Noetherである。証明は [相対中央曲線商](papers/sections/kuznetsov_gluing_relative_noether.tex)。U₀から基点を除いた部分で実restrictionとHodge線付きcotwist、graph核の認識から相対THCRを構成し、基点の既存Abel chartと合わせる。さらに [相対cohomology](papers/sections/kuznetsov_gluing_relative_cohomology.tex) は、中央元の局所化と内部次数ごとの有限な安定化から両側の相対χ、`cd Γ≤3`、`cd ω≤2`、coherent cohomologyの有限性・Serre消滅と相対豊富性を証明する。体上のdualizing定理を一般係数へそのまま引用してはいない。

[相対section復元](papers/sections/kuznetsov_gluing_relative_section.tex) は、固定したXの任意のNoether基底 `a:Spec A→U₀` に対して、実際の `F_A=π_AΓ_A` による `Ind(C_A)≃D(QGr_r R_A)`、compact部分の同値とperfect Morita核を構成する。任意の非平坦なNoether係数変更とも両立し、flatな許容Abel族とheartの有効降下から `U_X^Ab=U₀` を得る（`thm:ku-relative-section-reconstruction`、`cor:ku-relative-admissible-abel`、`thm:ku-maximal-abel-noncritical`）。全幾何点・全剰余体でのsource生成、標的軌道Homの先行するperfect性、Hodge線付きの実trace比較を使い、fiberの次元一致だけには依拠しない。本文証明と主要論点の独立AI点検を行った段階であり、人間による全証明確認・形式証明器による検証・包括的新規性確認は未完である。今回の相対復元に新たな数値計算は使っていない。

[曲面も動く非臨界族](papers/sections/kuznetsov_gluing_moving_abel.tex) の `thm:ku-moving-section-reconstruction` は、任意Noether C-代数A上のsmooth properな次数一族X/Aと非臨界断面pに、実 `πΓ:Ind(C_(X,p))≃D(QGr_r R)`、compact部分のperfect Morita核、任意の非平坦な通常基底変更との導来比較を与える。[相対幾何の入力](papers/sections/kuznetsov_gluing_moving_abel_geometry.tex) は、IIの実companionからの基点近傍chart、正規化Abel線束、Hodge線付きcotwist、graph核と積付き中央THCR商を構成する。中央性は滑らかな有限型普遍基底で先に証明して引き戻す。相対χ・cd上界・全剰余体での七生成と実traceがsection復元を支える。局所Noether基底へのheart降下から、`thm:ku-moving-maximal-abel-stack` は許容Abelな局所点模型のstackを普遍非臨界開Uへ同定する。非正則基底ではcompact部分と有界coherent導来圏を区別する。

[残余数値格子](papers/sections/kuznetsov_gluing_numerical_actions.tex) は `K₀(K)=Knum(K)≅E₈⊕Z²` と全Euler等長群 `W(E₈)×C₆` を証明する。`T=S_K⁻¹[2]` はE₈上恒等、階数・反標準次数に `(r,d)↦(−d,r+d)` と作用し、`[N_p]=(0;0,1)` の全exact enhanced自己同値による数値軌道は正確に六種である。従って各自己同値の点数値類を標準類へ戻すTの指数はmod 6で一意に定まる。全W(E₈)の実自己同値による実現や、同じ数値類の対象の同一視は結論しない。

[rotation chart](papers/sections/kuznetsov_gluing_rotation_charts.tex) は、既知のBertini公式 `T³≃β*[1]` から `T^a[b]U∩U≠∅` の条件を `a=3r,b=−r` と決定し、普遍族・gerbe・cocycleを保持する。[全自己同値](papers/sections/kuznetsov_gluing_full_autoequivalences.tex) は、Kuleshov–Orlovの例外対象分類、Ext次数、29次元tilting代数の評価積により、任意のenhanced自己同値を一意な `f_*T^m` に認識する。従って `AutMor(K)=Aut(X)×Z`、数値作用のkernelは `〈[2]〉`、像は `Aut(X)|E₈×C₆` である。O標識付き点貼合せの同値類はAut(X)の点軌道であり、U₀上では復元したsection heartのO保存Abel同値類も同じである。固定Xの全相対perfect Morita自己同値は、任意の局所NoetherなC基底S上で、局所定数な(f,m)∈Aut(X)×Zと基底線束Hから `f_*T^m(-)⊗H` と一意に認識される。Pic(S)は線束と同型の群oidであり、群stackは `underline(Aut(X)×Z)×B G_m` となる。通常のスカラー剛性化をC上で先に同定するため、Sの被約性・正則性・有限型性は不要である。O標識付き点貼合せの相対同値群oidはq=fpを満たすfの離散群oidとなり、これらの局所模型をstack化すると `[X/Aut(X)]`、許容Abel部分は `[U₀/Aut(X)]` となる。 証明は `kuznetsov_gluing_relative_autoequivalences.tex` に置く。

[動く次数一曲面族の全同値](papers/sections/kuznetsov_gluing_moving_equivalences.tex) は、任意の局所NoetherなC基底Sとsmooth properな次数一曲面族X,Yについて、全相対perfect Morita核のstackを `Isom_S(X,Y)×underline(Z)_S×B_S G_m` と認識する（`thm:ku-moving-full-equivalences`）。基底は非被約・非正則・非qcでもよく、perfect性は局所的な意味、整数指数は局所定数で全体有界性を要求しない。Isom空間の基底上の平坦性も仮定しない。複素点上の二曲面間のKO・tilting認識、proper点開部分の一致開、有限型普遍基底上の局所有限型核空間のJacobson性を使い、任意の係数基底自身をJacobsonとは扱わない。核の合成・基底変更・全自然同型とpentagonを保持する。

同節の `thm:ku-moving-point-gluing-groupoid` と `cor:ku-moving-pointed-gluing-stack` により、O標識付き点貼合せの全同値群oidは点付き古典Isomの離散群oidとなり、étaleまたはfppf局所的な点模型のstackは普遍点付き曲面stackに等しい。残余圏の大域標識を加えず、torsorによる捻りを含める。固定Xのresidual gerbe上の制限は `[X/Aut(X)]` だが、指定した `Spec C→D` の2-fiberはXである。さらに `thm:ku-degree-one-companion-descent` は、実際のperfect核によるétale局所幾何化がある残余圏族の古典曲面を有効降下し、`U^geom_{2,1}→D_{2,1}` を構成する。可換零切断上で恒等となり、既存の粗companion射を持ち上げる。比較Morita核の遷移 `T^{m_ij}⊗H_ij` とそのcoherenceは残るため、大域核の存在とは区別する。本文の証明と主要論点の複数担当による独立AI点検を行った。新たな数値計算は使っておらず、人間の全証明確認・形式証明・包括的新規性確認は未完である。

[大域比較核の障害](papers/sections/kuznetsov_gluing_kernel_obstruction.tex) は、与えられた局所幾何的残余圏Aと固定したcompanion同定から、a(A/X)∈H¹_et(S,Z)とb(A/X)∈H²_et(S,G_m)を構成する。`thm:ku-global-kernel-obstruction` は、指定した同定を誘導する大域perfect Morita核が存在することとa=b=0の同値を証明する。Tの実際の整数冪によるmonoidal分裂と線束の三重比較・四重coherenceを使い、対象の同型類だけで判定しない。正規locally Noetherian基底ではa=0であり、非正規二-gonの整数torsorは一般基底での障害を示す。任意のcohomology類の許容Abel実現は未主張である。

**大域対象による障害の制約。** `thm:ku-global-object-gerbe-bound` のg(N)b=0を、`thm:ku-global-object-euler-gerbe-bound` で `δ(N)b=0`、δ(N)=gcd(r,d,χ(N,N))へ強めた。基点で正規化したdeterminant DをX上へ降下し、χ(N_i⊗D)とχ(N_i,N_i)のRiemann–Rochを比較する。δは比較核に依存せず、a=0後に適用でき、体上のindexもδを割る。自己Euler数−1ならweight一の線を明示できる。`lem:ku-admissible-gluing-self-ext` により実際の許容Abel族のN=j^!eはこの自己Euler数を持つ。さらに `prop:ku-unobstructed-object-integer-obstruction` は、負自己Extが消える単純・Ext²=0の大域対象からa=0を導く。滑らかな対象モジュライの回転商を作り、ファイバーのT⁶=[2]と振幅の有限性で対角のqc・分離性を証明してBrochardの整数torsor消滅を適用する。従って、既に実核で局所幾何化された許容Abel族の大域比較核は全locally Noetherian基底上で存在する（`cor:ku-admissible-global-kernel`）。一般対象について共通非零数値型のflat層shift表示もaを消す。一方、二-gon上には点数値類・自己Euler−1の大域perfect対象を持つa≠0の一般圏族があり、nodeで単純性と負Ext消滅を失う（`ex:ku-perfect-object-nonzero-integer-obstruction`）。全Mがこの幾何的開で覆われるかは未証明であり、一般Aについてbをtorsionに制限しない。

**許容Abel条件は、貼合せ対象の数値類を点の六回転類へ限定する。** `thm:ku-abel-numerical-point-orbit` は層表示を仮定しない。Euler格子で[N]=(α,r,d)∈E₈⊥Z²とすると、一次軌道から自己Euler数−1、二次Serre coneから `χ(B₂)=4−||α||²` を得る。Abel条件のχ(B₂)=4によりα=0となり、`r²+rd+d²=1` が従う。六つの整数解は点数値類のT軌道であり、gcd(r,d)=1も得る。この数値判定にH⁻¹B₂=0を加えると、下記の一般点認識によって対象自体を点idealの偶数shiftへ移せる。

**全次数での層認識と単回mutation。** [振幅とmutation](papers/sections/kuznetsov_gluing_amplitude.tex) は一般のn+e≤3と単回例外mutationの分類を保持する。さらに全次数のsmooth complex del Pezzoで、[F]=[I_p]・自己Ext(1,2,0)・全cohomology torsion-freeならF=I_q[2k]（非輪状性不要）を証明した。F∈O^perpを加えると、零次元部分層がないという条件だけでI_q[2k]またはF_E[2k]へ認識する。楕円制限のEnd≤3、小さいEndを持つ束の半安定性、隣接Ext²の消滅による別証明であり、次数一の中心作用による一般認識には依存しない。

**層仮定を外した二次・三次の有限認識。** [反標準制限](papers/sections/kuznetsov_gluing_anticanonical.tex) はΠ非零を基点以外の点ideal even shiftへ認識する。[二次軌道による一般認識](papers/sections/kuznetsov_gluing_zero_pencil.tex) の `lem:ku-anticanonical-central-evaluation` はu(η_s)=TΠ_sを示し、全Π零かつH⁻¹B₂=0から二つの次数一中心元の零作用を得る。Orlov窓、正則列のKoszul分裂、C[t²,t³]の導手分類、Ψ(I_p₀)=C[t][−1]から基点の回転軌道を認識する。`thm:ku-quadratic-point-recognition` により、数値点型・自己Ext(1,2,0)ではH⁻¹B₂=0⇔B₂の次数零集中⇔F=I_q[2k]。`cor:ku-geometric-gluing-finite-recognition` はχ(B₂)=4で数値正規化も含め、H⁻¹B₃=0で非臨界Abel型を判定する。

**階数一層の完全分類と有限軌道認識。** [層分類と縮約模型](papers/sections/kuznetsov_gluing_nonpoint_models.tex) の `thm:ku-simple-acyclic-rankone-classification` は、End F=C、RΓF=0、rank F=1、c₁(F)=0のcoherent層をI_pまたはF_Eに分類する。torsion商の点状欠損の消滅、単純性、RR、非分裂性がL·D=1、D²=−1を強制する。分類自体は任意次数のsmooth complex del Pezzoに成立する。次数一では `cor:ku-rankone-second-orbit-recognition` によりH⁻²B₂=0で点型、さらにH⁻¹B₃=0で非臨界Abel型を認識する。`cor:ku-rankone-relative-finite-orbit-test` はVをこの正規化層条件の全開部分と同定し、導来幾何ファイバーの検査を非被約基底上の開因子化・普遍族と基底線束へ移す。二次条件を持つ一般simple複体の層正規化は、下記の中心作用による認識で得る。

当面の達成基準は、(i) 実三次coneの残るη係数と尖点の二つのc進最小位数r,sを計算し、節点四候補・尖点十二表示から実際のmoduleを選ぶこと、(ii) 候補の実現例または排除条件を求め、局所型と臨界弧の二指数を具体化すること、(iii) 第四軌道のtorsion伝播を基礎に最大消去指数の厳密増大・非有界性を調べ、良い古典還元を持つ具体的な臨界弧で別latticeを許す許容Abel充填の存在または非存在を証明すること、(iv) 粗Θ・粗shadowの極の支持と位数を具体化し、先行研究比較と四次障害の有限零因子を並行して調べることである。一般点認識、full幾何的Abel部分の開性と相対アフィン化、相対Fitt₈、節点r∈{2,3}の四候補と尖点の十二表示・d∈{0,…,4}による有限候補、全長36以上60以下、固定Xの二指数上界、第四軌道のtorsion伝播、blow-upとbalanced四条件、追加構造の下でのSerre trace障害は本文に証明を置いた。節点四候補・尖点十二表示からの実際の選択、第四以降の最大指数、非幾何的残余圏を持つ実Abel対象と任意充填、全Mの被覆・成分分類、moving parity核比較は未解決である。

一般のn≥2に対して、次数1・2の非可換del Pezzo多様体を構造対象Oだけを標識したAbel圏として扱い、全O保存同値によるモジュライと既約成分を研究する。偏極・豊富列・AS包絡は存在条件と選択データを区別する。

主原稿 `def:ample-model` はHilbert関数を持つ豊富列型の問題A、`def:nc-dp-stack` は標準compact圏の相対Serre・反標準豊富性・Serre周期n−1・有向ACM条件を備えたnc多様体の問題Mを定義する。重み付きAS超曲面の表示を持つ部分問題は別に記号化する。fppf stack化によるモジュライ問題の定義と、代数スタック・有限型atlasの構成は別である。

元の成分数決定という目標のうち、可換点における全Abel変形群oid、有限自己同型群による形式商、全Artin変形の中心超曲面表示とnc多様体条件、形式一分枝性は解決した。両次数の全独立Poisson方向を直接含む有限型ambient族を、次数1では `(1+A₄(D))(5+A₄(D))≠0`、次数2では四次式の偏極と交代形式の縮約による `g₂=det(1+4T)≠0` 上で構成した。同じambientに全方向中心を貼り合わせ、全可換係数の零切断を含む有限主開で、普遍正則・次数別有限局所自由な中心商を得た。次数2はGrassmann上のH¹消滅、次数1は普遍4次中心jetと5次以後のH¹消滅を使う。この同じ有限族のArtin基底変更が全framed Abel変形を実現する。

有限基底上の圏論的性質も全方向族について得た。次数1の尖点を含む整なGorenstein曲線、次数2の可約・非被約曲線を含む有限平坦二重被覆から、全topの相対THCRとその積のNoether性を証明した。方向の頂点では、次数別有限性とKrull交叉、および完成と頂点外を合わせた忠実平坦被覆を使う。これにより任意Noether基底変更後の強・積Noether性が成立する。有限な次数零Hom複体から同じambientの相対projective対角と無捩れCY同型を構成し、全方向中心商の相対tails・Serre公式・有限compact窓を得た。さらに滑らかな全可換模型の零切断を含む有限型開近傍では、同じ族は実際のsmooth properなnc del Pezzo族となる。

一方向族のPoisson Kodaira–Spencer像が高々1次元という障害は、全方向族と全Artin比較により解消した。分離型の明示的中心式・普遍中心と一般楕円型の具体的表示も保持する。全O保存同値を反標準Veroneseから認識し、方向のproper解消と基本シフトを保つ矢の開性によって、通常Bによる全同値認識を可換零切断全体の一つの開近傍へ広げた。weighted-linear認識とCasimir Jacobianによる持上げで全source・targetの滑らかさを証明し、全滑らかな可換模型を含む整な有限型DMスタックUを得た。その次元はb(n,1)+n、b(n,2)+2n−1である。次数1と次数2のn=2では滑らか、次数2のn≥3では可換部分にPlücker特異性が残る。

Uの全幾何学的点で全Abel Artin変形を同じ族が実現する。Abel Hochschildと有限窓dg模型を比較し、次数2・n≥3では二次Plücker障害の微分に一致する第一Bocksteinの階数を方向解消上で一様化する。任意のM族に対してもSerre周期・Noether性から有限表示反標準環とsection復元を得るため、全Mの対角は局所Noether site上でアフィン有限表示となる。混合同値層によりU→Mを表現可能な局所有限表示monomorphismとし、任意の剰余体を含む全点Artin比較から開埋込みを証明した。全Mの代数性を仮定せず、形式的普遍性だけから開性を結論しない。

さらに中心方程式の完全対称化から可換模型を構成し、全同値層をその古典Isomへ閉埋込みする。零切断を保った一つの縮小上でUは有限対角を持ち、分離的で整な有限型粗空間M^ncを得る。stabilizer preservingなétale sliceから、実際の粗空間のétale局所模型T/Aut(X)と完備局所環R_X^Aut(X)を得る。一般安定化群は自明であり、非零方向には稠密な滑らかな代数空間の開部分がある。

可換模型F^shにJacobian Poisson構造を付けることで、全O同値と任意の非被約基底変更に両立する射Θ:U→Pを構成した。全可換点でのframed完成は同型であり、全零切断を保つ開縮小後にΘは表現可能・分離的・étaleかつstabilizer preservingとなる。Poisson零切断のscheme論的な逆像も可換零切断に一致する。shadow射sh:U→Dはschemeで表現可能なquasi-affine平坦全射で、純相対次元はnまたは2n−1である。幾何学的ファイバーはJacobi錐へのétale射を持ち、正規・Cohen–Macaulay・Gorensteinとなる。全ファイバーの既約性は主張しない。

粗比較射M^nc→NもCartesianなétale射であり、M^ncは正規Cohen–Macaulayなquasi-affine schemeとなる。粗shadowの平坦点集合は古典粗空間M^clのsmooth locusの逆像にちょうど一致する。次数2・n≥3では可換零切断のblow-upが滑らかなDMスタックによる解消で、例外因子はD上の相対Gr(2,n+1)、法束はO(−1)、discrepancyはnである。Uはsmooth atlasの意味でGorensteinかつterminalとなる。粗空間のGorenstein性・terminal性は別問題である。

両次数で全n≥2のPoisson比較の一般次数を決定し、δ_(n,1)=5、δ_(n,2)=4を得た。規格化中心torsorと全同値群oidに、次数2のbinary quartic正規形、次数1のy二次平行移動による正規化、両次数の全lower復元を組み合わせる。一般モノドロミーはS₅・S₄、Galois閉包の次数は120・24である。次数1では内在的α=A₄(D)が原始元となり一般逆像は根号で選べず、両次数で中間体と非自明なdeck変換はない。符号二次体も明示した。有限正規化への開埋込みと、境界Bの像を除いた最大有限locus N\ν(B)を得た。次数1では逆係数を全零切断近傍へ正則に降下し、全零切断上の五枚の有限étale正規化と実際の一枚・欠落四枚、形式五分裂を証明した。次数2では接線因子Hのord_H(Δ)=1から符号二次体の分岐を得て、全零切断の各点上にΩ¹_{Z/N}の茎が非零となる欠落点が存在することを証明した。Poisson比較について残る課題は、具体的な開像・境界B全体、次数2の全ファイバーの長さ・局所模型、構成近傍外の成分である。全Mの被覆・代数性・成分数は未解決である。

曲面の研究軸はKuznetsov成分 `Ku=O^perp` からの古典復元である。既知のHochschild公式により `HH²(Ku)=H¹(T_X)`、制限の核は全Poisson方向となる。点配置tilting代数から通常Artin変形の同値類関手 `Def_X≅Def_Ku^Mor` を得て、同値bimoduleのモジュライからétale局所的な古典曲面族・相対Morita同値を構成した。局所射は滑らかで相対次元2・3、Lin–Rampazzo–Zhangの古典Torelliを入力とする粗射が `rho_Ku` である。

両次数の巡回対称族では、有限群同変化した残余圏の楕円Hodge周期を使い、`δ₂(π,π)=[det Hess_(x,y)(f)]/8≠0` を得た。従って `rho_Ku≠sh` であり、shadowによるKuznetsov成分の一般保存性は否定される。さらに、復元曲面の楕円固定巡回部分群の一意性とpoint-curve jの非降下の有理数証明書を使い、一般のPoissonファイバーの5・4個の残余圏は全て相互に非同値と判定した。一次でPoisson方向が消えることは、高次の残余圏の一定性を意味しない。

保存性と一般ファイバーの比較は上記の範囲で解決した。さらに、全方向で二次差が非零となる古典開集合では、Kuとshadowを同時に固定する標識付き形式変形の交わりは二次イデアルだけで完全に決まる。Fermat点の局所環は二変数・三変数の各二乗を零とする環で、長さは4・8。二次差の階数による全ての可能なHilbert関数も決定した。全滑らかな古典点で、Serre関手から認識する対合の同変周期は通常Morita変形を検出し、次数2で6次元形式円板の同型、次数1で8次元から10次元への閉埋込みを与える。

曲面の全係数・全Poisson方向の二次差は決定した。次数1ではδ₂=H₁=[2yD²B−2A D²A−(DA)²]/8、次数2ではδ₂=[qᵗ adj(Hess f)q]/8である。三点共線の相異なる点配置が一般節点判別式を支配し、弱del Pezzo上でもAKOの強例外列と反標準消滅が成立する。有限perfectな逆Serre軌道から関係次数までの格子を自由化し、古典正規化した任意liftの対称化核を正則に回収する。一般節点でのJacobian商の自由性により一次座標補正も正則に選べるため、極消滅と全係数への多項式延長が従う。弱特殊ファイバーのAbel heartやshadowの同時解消を仮定しない。

両次数の普遍Jacobian加群は反射的であり、多項式延長の判定を実曲面判別式の一般節点に絞る。次数1のrank-drop余次元は正確に8で、Disc(4A³+9B²)=c Res(A,B)³ D₁により楕円pencilの余分な境界を分離する。次数1の共変式の分類H₁+sR₁の定数は、有理点p_i=[1:i:i³], i=1,…,8、Q=v₀²v₂−v₁³の実際のKu固定代数をQ[h]/h³上で計算してs=0と確定した。関係次数6までの積、22×23の対称化核、一次補正、δ₂−H₁のJacobian証明書とR₁非零を確認し、別実装の有理行消去でも検査した。巨大な全鎖写像のQQ再展開は行っていない。

一般曲面の二次差の階数は次数1で3、次数2で6となり、標識付き同時固定環はC[[ξ₁,…,ξ_(d+1)]]/m²、長さ3・4と決定した。Fermat曲面では長さ4・8となる。次数1の短い例 `A=x³u−21u⁴, B=x⁶/60−7x³u³+42u⁶, D=∂x` では、二次イデアルは(ab,b²)であるが、実際の四次障害は非零で、固定環は `C[[a,b]]/(ab,b²,a⁴)`、長さ5となる。法123001の規格化済み実orbitから `−Λ(G₄)=30766≠0` を得て、良い還元と三次の方向補正により標数0へ移した。非定数の形式固定曲線は存在しない。一般の偶固定環の三型と、巡回族では見えない四次共変式 `yD²(4AD²A−3(DA)²)` は一般問題のために保持する。曲面のcompanion・貼合せという構図はRains Theorem 4.30の先行結果であり、本稿の全Artin比較と指定shadowとの差とは区別する。次数1の内在的点模型 `N_p=S_Ku⁻¹(I_p)[2]` と有理数上の行列因子化も得た。

全次元の通常残余圏について、全Abel Artin変形から古典del Pezzo変形への自然な形式retractionを得た。通常Kuは `⟨O,…,O(n−2)⟩^perp` である。rotation固定HH²は幾何KSの像と一致し、HH²の余分な1次元はn=3だけに現れる。既に存在する同値双加群のHH¹剛性を使って持上げ障害を固定部分に入れ、幾何パラメータで消す。Ku固定形式ファイバーはd1でAhat^n、d2でPlücker錐Gr(2,n+1)の頂点完備化となる。n≠3ではcompact generator付きsmooth properな通常Artin圏変形は全て古典的である。

通常次数付き表示の全O同値認識によりfull DM零近傍で例外blockと射影を降下し、全nでétale局所的な古典族と相対Morita同値を得る。古典基底への局所射は平坦で相対次元n・2n−1、d1およびd2曲面では滑らかである。古典stackへの大域降下は、次数一曲面の局所幾何化済み開では上記の定理で解決した。次数一曲面の大域比較核は上記の二障害で判定する。次数一では任意locally Noetherian基底上の局所幾何化済み許容Abel族の比較核存在まで上記で得た。他の次数・次元の同じ降下と、条件外の実障害類は残る。三様体ではPoisson制限そのものが零であり、κ_Yは零。d1のR³≃τ[1]とnc-cubic v95の三重積ideal (λ)から、偶符号族の非零λ方向・分岐弧はnc del Pezzoからの通常Kuで実現しない。新規性は未確定であり、三様体のinfinitesimal categorical Torelli等の既知結果と区別する。

多重巡回族では、G=μ_m^(n−1)同変残余圏の奇数filtered flat周期をH¹(E)⊗I_m^(⊗(n−1))と計算し、両次数・全nでδ₂=活性Hessian/8≠0を得た。Fermatの全二次式はd1で(15/2)ΣD_i²[x_i⁴y]、d2で18Σp_ij²[x_i²x_j²]であり、全非零可積分方向の非消滅は各nで稠密開へ広がる。Fermatの同時固定環はd1の全nで各D_i²を零とする長さ2^nの環、d2の全nで `C[[p_ij]]/(I_(2,n+1),p_ij²)` と厳密に決定した。d2はグラフ単項式の消滅と有限群指標から全高次を制御する。n=2,3,4,5の長さは8,35,161,716、n≥3の冪零指数はn+1、n=2は4である。一般nの全多重次数のHilbert関数と長さは、最高ウェイトのグラフ表示から二項係数の有限和で決定した。N=n+1≥6では最高次数の次元はN(N²−4N+5)/2で、三角形からの低次数socleにより非levelとなる。N=3,…,7の全関係QQ消去と一般式が一致し、N=7の長さは3151。完全socle分類と包括的新規性は未確認である。d1三様体の明示族ではδ₂=−65[x⁶]/4となり、有限自己同型群による二次類の比較とnc-cubic v95の古典三重積Torelliにより、一般複素ファイバーでshadowの通常Kuとの無標識非同値も得た。

短い零方向を通る全二次零incidenceは、一意な線型syzygyを含む12式・16変数の係数模型で解析した。座標軌道の3方向を除く横断sliceは `Q[[S,T]]/(S²+222T²)`、複素数上の節点となる。二分枝はQ(√−222)上の実際の代数曲線族であり、μ₃対称部分は一つの座標軌道に尽きる。残余μ₆のμ₂核と有効μ₃作用、粗節点、各分枝上の3次分岐も求めた。四次商障害を標識付きétale chart上で相対化し、二次像の商で非零となる開集合上の厳密固定環を `R[[a,b]]/(ab,b²,a⁴)` とした。短い例から両分枝の原点近傍に自由階数5の族が広がる。これは古典基底を動かす主張であり、各固定曲面のNC固定曲線ではない。この全二次零incidence N は幾何的に整な4次元局所完全交叉である。重み(1,2,2,3)の二式のresultantは、特異曲面境界Cと重み23の主因子Pに分かれる。c=1のPは法71の既約性証明書と互いに素な部分次数17・10から絶対既約であり、sliceからの射影はC≠0上で有限双有理となる。slice外の滑らかな部分は11個のH軌道に尽き、別成分はない。従って局所節点の二枝は同じ大域成分にあり、標識付き相対長さ5はN全体の稠密開で成立する。商stack [N/H] は1次元であり、方向忘却と古典還元群商を用いて実粗曲線を構成した。全二次零対で階数2、方向忘却の閉埋込み、余次元7の例外曲面locusを証明した。商関数体の平面7次模型は6節点を持ち、種数9の正規化をP(1,1,1,2)内に三式で明示した。導手と正則微分9基底、弱三次曲面上の(3,3)模型も得た。c=1切片は15点分岐の巡回3重被覆で種数40である。長さ5を外れ得る曲面は有限個の同型類に限られる。四次障害の二次像全体による商への像の零集合は未解決だが、実計算と算術的持上げでμ4三点すべてをその零集合から除いた。内在的点模型は特異な整反標準曲線の階数1捩れなし層まで含む。固定した曲面全体の点族を単純対象モジュライへ開埋込みし、相対compactified Picardからの右射影を基点blow-upの収縮と同定した。普遍族の左右射影は例外断面の線束O(−E₀)だけ異なり、スカラーgerbeと非被約基底変更も保持する。Abel対応そのものは既知であり、この縮約の議論を全NCモジュライの被覆へ拡張したとは扱わない。局所幾何化済み次数一companionの大域降下は、上記の全核比較による別の定理である。

点貼合せの相対化では、任意の古典曲面族f:X→Tの基点断面zと `det(f_*L)≅z*L` を自然に構成した。`N^can=N⊗p₂*L⁻¹` により基点でj!Oへ正規化し、相対点モジュライへの開埋込みとAbel右射影を任意非被約基底・全古典Isomへ拡張した。右射影の直接証明はevaluationの二項複体とCartier三角を使う。これは古典stack上の普遍点族・Abel縮約の降下であり、全nc族から選ぶcompanionの降下とは区別する。固定Xでは全X上の三角dg族を構成し、その非臨界開U₀全体で相対sectionによる実Abel族とperfect比較核を得た。全X上で一次軌道はT_X、二次軌道は階数4のベクトル束だが、臨界点では二次積の階数が3から2へ落ち、その関係の重なりが三次軌道の二次元のH⁻¹と同定される。従って全XでのAbel実現は否定され、最大開はちょうどU₀となる。境界と全正次数の証明は `kuznetsov_gluing_boundary.tex`、`kuznetsov_gluing_cubic.tex`、`kuznetsov_gluing_noncritical.tex`、相対復元は `kuznetsov_gluing_relative_cohomology.tex` と `kuznetsov_gluing_relative_section.tex` に置く。固定した複素Xの全自己同値によるchartの同一視は上記で決定した。固定Xの全相対自己同値と、X自体も動く一般基底での全核比較は上記の核モジュライと点開部分から認識した。動く非臨界族の相対Abel復元は `kuznetsov_gluing_moving_abel_geometry.tex` と `kuznetsov_gluing_moving_abel.tex` で行う。

任意の点pで全通常Morita変形は点付き古典曲面(X,p)の変形に一致し、形式空間は10次元で滑らかである。全X上の相対HHは次数零と二だけを持ち、次数二は `0→T_X→𝓗_X→H¹(X,T_X)⊗O_X→0` という階数10のベクトル束の拡張となる。相対点開部分を保つ同値は局所Noether基底上でIsom×Picと認識でき、基点対象を標識すればPic因子が消える。従って最大Abel実現開はAut(X)で保たれる。これらの証明はそれぞれ `kuznetsov_gluing_deformations.tex`、`kuznetsov_gluing_point_equivalences.tex` に置く。smooth properな全Morita変形の滑らかさとAbelheartの非実現が同じ族の中で両立することが、臨界点の負Extによって示される。

## C. 主要到達点と確実性

開性・全Abel部分の分類・普遍相対アフィン化・極による最大粗正則域・相対Fitt₈に加え、節点のr∈{2,3}と四つの局所型、尖点の五つのFitting idealと十二のmodule表示、全長の上界、固定Xの二指数上界、第四軌道のtorsion伝播、blow-up後の有限残余退化、balanced四条件、追加構造を仮定するSerre trace障害は原稿に証明を置き、主要論点を独立したAI担当が点検した。一次資料の適用範囲も文献ノートに記す。構造証明・独立AI監査と、有限計算の実行・人間による全証明確認・形式証明器による検証を区別し、包括的新規性確認は未完とする。組版・計算・GitHub反映の実施状態は [再現手順](docs/reproduction.md) の確認済み範囲を参照し、この方針更新だけで完了とは扱わない。

**通常Kuの全次元復元。** `thm:rotation-hochschild-general`、`thm:geometric-ks-rotation-fixed`、`thm:usual-ku-formal-companion`、`cor:usual-ku-formal-fibres`、`thm:usual-ku-etale-companion`。全n≥2、d=1,2、通常Artin基底・smooth proper圏・特殊ファイバー標識の下で本文に証明を置き、独立AI点検を行った。三様体の通常Hochschild制限は `thm:threefold-poisson-restriction-zero`。実双加群の構成とその同型類の一意性を扱い、スカラー2自己同型を消した群oid同値とは扱わない。計算の確認範囲は `verify_rotation_deformations.py` と再現手順を参照する。

| 主張 | 状態・仮定 | 証明の所在 |
|---|---|---|
| d1・d2曲面の幾何的dg locusは開で、実核によるétale局所比較を持つ | 任意局所Noether複素基底、相対smooth proper dg族。相対対角compact性を仮定。有限型普遍KS・核障害・HH¹剛性と任意剰余体への降下を使用 | II `thm:ku-geometric-fibre-open`、`prop:ku-geometric-locus-kernel-etale` |
| full A^(O,geom)≃𝓤は全M内の開、滑らかで既約な10次元有限型DM、有限対角 | Artin上の七軌道還元生成・冪零対角持上げ、全係数体Artin群oid比較、Iの混合affine対角。全Mの代数性や任意族の相対smoothnessは未仮定 | III `lem:ku-admissible-artin-morita`、`thm:ku-geometric-abel-all-artin`、`thm:ku-geometric-abel-open` |
| 任意の許容Abel族で幾何的残余ファイバーから所属を判定 | 幾何的ファイバーの集合は開で、その上で実相対核と点付き古典族を回収。局所基底の閉ファイバーが幾何的なら全体。その任意の局所Noetherスキーム上の族には大域companion・比較核が存在 | III `cor:ku-fibrewise-geometric-abel`、`cor:ku-geometric-abel-formal` |
| full粗空間は非準アフィン、選んだWは真の開 | 固定companionのファイバーから粗空間への有限射とproper楕円曲線。粗空間の任意基底変更互換を仮定しない。各XにWから欠落する非臨界Abel点 | III `prop:ku-geometric-coarse-nonquasiaffine`、`thm:ku-selected-geometric-open-strict` |
| Θ・shadowとそれぞれの粗射は全𝓤へ正則延長しない | Θは楕円曲線と準有限性、shadowはFermat二次差と有限群商における非定数弧を使用。全𝓤上のcompanionとは区別 | III `cor:ku-poisson-comparison-no-global-extension`、IV `thm:ku-shadow-no-global-geometric-extension` |
| companionは普遍的な相対アフィン化、全粗空間のアフィン化は古典粗空間 | 任意locally Noetherian基底変更でρ_*O=O。affine・quasi-affine値射はcompanionへ一意に因子化。粗射はproperでもaffineでもなく、高次直像消滅は含まない | III `thm:ku-geometric-relative-affinization`、`cor:ku-geometric-coarse-affinization` |
| 粗Θ・粗shadowの最大正則域は非零の極因子の補集合 | 座標生成系の選択に依存しない。粗Θの固定X上の極は全smooth反標準Eと交わる。粗shadowはFermatを含む稠密開S₁°の全X・全Eで同じ結論。支持・位数の具体式とstack値持上げは未決 | III `prop:ku-affine-extension-polar-boundary`、IV `cor:ku-shadow-polar-boundary` |
| 臨界特殊化のB₃は二つの正のDVR指数a≤bを持ち、aは相対臨界idealへの接触次数 | 良い古典還元、一般点は非臨界。B₃=R⁷⊕R/(π^a)⊕R/(π^b)、Fitt₈/₇付値はa/a+b。動く曲面族でもc=v(p*I_Z(X_R/R))、a=c、a+b≥2c。固定Xではb−aはblow-up後のΔへの接触次数。分岐で指数をe倍 | III `prop:ku-cubic-dvr-smith`、`cor:ku-cubic-relative-first-fitting`、`cor:ku-cubic-arc-fitting-orders`、`cor:ku-cubic-residual-arc` |
| 臨界弧の許容Abel充填は、存在すれば特殊残余圏が非幾何的 | 良い古典還元を仮定。幾何的充填は特殊点の非臨界性と同値で、指定generic O同値を保って一意。有限DVR拡大後も排除。任意の許容充填の存在・不存在は未決 | III `thm:ku-valuative-critical-geometric-exclusion`、`cor:ku-valuative-critical-kernel-obstruction` |
| 比較関手のSerre trace倍率は第二指数以上の付値を持つ | generic O同値を延長するR-linear exact dg関手Fと実自然同型F S_C≃S_D Fを追加仮定。v(λ)≥b。generic標準trace比較は延長不能。全正次数torsionの共通消去も成立するが、その指数の非有界性は未証明。任意充填不存在ではない | III `prop:ku-critical-serre-trace-order`、`cor:ku-critical-all-orbit-trace-bound` |
| 全nの多重巡回族でδ₂=活性Hessian/8≠0 | 有限群同変companion、反復巡回SOD、相対filtered HPとmarked楕円周期から証明。全係数の公式とは区別 | `prop:ku-multicyclic-elliptic-sector`、`thm:ku-multicyclic-quadratic-discrepancy` |
| 全nのFermat二次式と稠密開の全非零可積分方向の非消滅 | 有限対角群の指標と射影Poisson錐の固有性。d2はPlücker関係を課した二次式 | `thm:ku-fermat-general-quadratic`、`cor:ku-general-all-directions-quadratic` |
| Fermatの厳密な同時固定環は両次数全nで決定 | d1は各D_i²、d2はPlücker式と各p_ij²で割る。グラフ消滅、有限群指標、Nakayamaで全高次を含め証明。全Hilbert関数は次項の別証明 | `thm:ku-fermat-one-exact-intersection`、`thm:ku-fermat-two-exact-all-dimensions` |
| d2 Fermatの全多重次数・Hilbert級数・長さと非level性 | 最高ウェイトのグラフ表示、道の消滅、三角形のannihilatorから全Nを証明。n≥3の冪零指数はn+1、n=2は4。n=2,…,6の長さ8,35,161,716,3151。N=3,…,7の全関係QQ消去と五種のtransvectant検査は一般証明と区別。n≥5で非level、全socleは未分類 | `thm:ku-plucker-multigraded-hilbert`、`cor:ku-plucker-all-hilbert`、`prop:ku-plucker-triangle-socle` |
| d1三様体の明示族の一般複素点でshadowとの通常Kuは無標識でも非同値 | 有限自己同型群の固有値、古典Isomの有限性、nc-cubic固定v95の古典Torelliを入力。全nのTorelliは未主張 | `prop:ku-multicyclic-unmarked-classical-discrepancy`、`cor:ku-threefold-unmarked-shadow-discrepancy` |
| 曲面の実際のδ₂は全係数へ多項式延長 | 一般判別式を支配するdistinct点配置、弱del Pezzoの反標準消滅、有限perfect軌道、Jacobian飽和、格子の付値で証明。独立AI点検済み | `thm:ku-shadow-polynomial-extension` |
| 両次数の曲面で全係数・全方向Hessian公式 | d2の一意性、d1の有理較正によるs=0を合わせる。d1の有限計算証明書を別実装で検査。高次元一般係数へは未拡張 | `thm:ku-surface-hessian-formula` |
| 一般曲面の厳密同時固定環は平方零、長さ3・4 | actual二次差の全階数とNakayama。Fermat曲面の長さ4・8とは異なる | `cor:ku-generic-surface-square-zero-intersection` |
| 二次イデアル(ab,b²)を持つ偶固定環の完全な三型正規形 | 有限長は2s+1または2r+2、無限長型は滑らかな被約枝と原点の長さ1の冪零成分。非定数形式曲線の存在判定を含む | `thm:ku-null-even-normal-forms` |
| 短いd1零方向の実四次障害は非零、厳密固定環の長さは5 | 実8点・規格化Q、全orbit mod h⁵、NC二次正規化、五段の核・指数gauge、法123001で30766≠0。固定Q曲面へのHensel持上げと三次横方向補正で標数0へ。標識付き形式交わり | `thm:ku-short-null-length-five`、`lem:ku-short-unit-fourth-specialization` |
| 短い例の全二次零incidenceは座標軌道×横断節点 | 12式・16変数、Jacobian階数11、横断二次形式はS²+222T²。Q(√−222)上の二つの代数分枝、残余μ₆と粗節点を証明。有理数checkerと独立AI監査 | `thm:ku-null-incidence-node`、`cor:ku-null-incidence-algebraic-branches`、`cor:ku-null-incidence-quotient-node` |
| rank 2零incidenceの開集合に自由階数5の相対固定環 | 代数的4jet・scheme論的rank条件・相対偶正規形。短い例を含み両分枝へ広がる。特異・非被約基底も扱うが、標識付きchart上の主張で粗ファイバー長ではない | `prop:ku-quartic-algebraic-section`、`cor:ku-short-length-five-open`、`cor:ku-null-node-relative-fixed-ring` |
| 全滑らかなd1二次零incidenceは幾何的に整な4次元局所完全交叉 | 絶対既約なresultant主因子への有限双有理射、補集合の有限軌道分類、12式の次元下界とCM性。本文証明・厳密計算・独立AI監査 | `thm:ku-null-slice-geometrically-integral`、`thm:ku-null-global-integral` |
| rK=0の滑らかな補集合は11個のH軌道 | r=0で2、r≠0・K=0で3+6。全て滑らか、二次階数2。QQと良い有限体還元の証明書で検査 | `prop:ku-null-boundary-orbits` |
| 全二次零incidenceの稠密開で標識付き相対固定環は長さ5 | 大域既約性と既存の四次非零開を組み合わせる。全点非消滅や粗NCファイバー長とは別 | `cor:ku-null-global-generic-five` |
| 全二次零対でrank2、方向忘却は閉埋込み | 実tensorの二つのminorとQQ上の飽和指数7、残る有限軌道。像は整な5次元lci、余次元7。任意基底上の核直線とVeroneseで証明 | `thm:ku-null-global-rank-two`、`cor:ku-null-direction-closed-immersion` |
| 商関数体の明示的正規化は種数9 | 絶対既約な平面7次式、6通常二重点、P(1,1,1,2)の3式・導手・微分9基底。QQ恒等式・全Jacobian ideal・独立AI点検 | `lem:ku-null-septic-field`、`prop:null-explicit-normalization` |
| 実二次零粗モジュライは唯一の節点を持つ閉アフィン整曲線 | 古典還元群商、QQ上のJacobian飽和指数1、有限軌道の検査。正規化の2点貼合せで算術種数10 | `thm:ku-null-coarse-nodal-curve`、`cor:ku-null-coarse-compactification` |
| 実粗曲線の正規化は種数9曲線から明示13点を除く開集合 | θ↔cの正則同定、C零因子degree23・支持15点、r=0の2点を保持。曲面特異点idealのQQ飽和指数11 | `prop:ku-null-thirteen-punctures` |
| 四次束は粗へ降下しないが零部分は有限有効Cartier因子 | μ3・μ2の指標と同変格子、節点で非零。零因子の支持・位数は未決定 | `prop:ku-null-quartic-descent-weights` |
| μ4三点すべてで四次障害が非零、厳密固定環の長さ5 | 法269の全orbit・全鎖検査・h²正規化・五段核と独立可換gaugeから障害の三成分(166,45,134)≠0。単元minorと三次残差を許す抽出補題で標数0へ移し、P₃の既約性と共役で三点へ適用。標数0の三成分の閉式・普遍四次公式は未決定 | `thm:ku-mu-four-length-five`、`lem:ku-fourth-before-cubic-trivialization` |
| 弱三次曲面上の(3,3)模型、c=1切片の種数40 | 反標準縮約の一節点、Kummer関数の10単純零点・6極・15分岐点。古典原理の適用でありnc-cubic圏同値の構成ではない | `prop:ku-null-cubic-intersection`、`prop:null-kummer-genus` |
| 二次零条件を保ち同型類が変化する族の基底は種数9以上 | 明示商曲線への有限射の次数dについてg(B)−1≥8d。Riemann–Hurwitzの帰結。有理基底上では一般同型類が一定、種数9の下限は明示族で達成 | `cor:ku-null-base-genus` |
| 長さ5を外れ得る曲面は有限個の幾何学的同型類 | 四次障害の二次像全体による商への像の非零開、整曲線sliceと補集合11軌道。個数・所在・零点での高次環は未決定 | `cor:ku-null-finitely-many-exceptions` |
| μ₃対称の滑らかな二次零族は一つの座標軌道 | 全係数比較とGm²への対角軌道、核μ₆。対称性内の新しい曲面モジュライはない | `prop:ku-cyclic-null-single-orbit` |
| d1点族は相対単純対象モジュライの開部分で、正規化したAbel右射影は基点blow-upの収縮となる | 固定Xの結果を、det V≅z*LとN^canの正規化、随伴射そのものの可逆性によって任意非被約古典基底へ拡張。全古典Isomに自然で古典stackへ降下。原稿の証明と独立AI点検。局所幾何化済み残余圏のcompanion降下は下記の別定理 | `thm:ku-relative-point-open`、`thm:ku-relative-abel-right`、`cor:ku-relative-picard-descent` |
| d1点gluingは全X上にsmooth proper dg族を持ち、基点のZariski開上で実Ku固定Abel族となる | 実companion fibreから共通étale chartを構成。O保存Morita同値のaisle認識とcoherentな導来延長によりAbel族・perfect核を降下。最大開の内在的heartを定義する入力。U₀全体への拡張は下記の相対section定理 | `thm:ku-gluing-open-nc-family`、`prop:ku-gluing-morita-heart`、`cor:ku-gluing-maximal-abel-open` |
| 全smooth d1で臨界点はAbel非実現、最大開はXの真の開部分 | Zは長さ12、節点数+2×尖点数=12、支持6〜12点。臨界点の三次の負Extは正確に2次元。重み付き表示に限らない全Abel定義への排除。包括的新規性未確認 | `thm:ku-boundary-critical-exclusion`、`thm:ku-cubic-exact-fibers` |
| 二次積の3×3小行列式は臨界スキームを厳密に復元 | 0→Sym²T_X→B₂→I_Z L³(det V)⁻¹→0、Fitt₁(coker μ)=I_Z。普遍mutationと対角Koszul計算による直接証明。c₁(B₂)=6L、c₂(B₂)=67 | `thm:ku-boundary-quadratic-critical-scheme`、`cor:ku-boundary-second-chern` |
| 固定複素曲面上の三次複体は階数7のtorsion-free層でFitt₈(B₃)=I_Z、Fitt₇(B₃)⊆I_Z² | 非臨界fiberはH⁰=7のみ、臨界fiberはH⁻¹=2・H⁰=9。最小解消R²→R⁹の全成分は実Serre coneからI_Zを生成。負ExtはTor₁。非局所自由スキームの長さは下記の有限候補から節点3または5、尖点6〜10、総長36〜60 | III `thm:ku-cubic-exact-fibers`、`prop:ku-cubic-torsion-free`、`thm:ku-cubic-first-fitting-critical`、`cor:ku-cubic-global-length-sixty` |
| 節点の第二Fitting idealは(st,s^r,t^r)、r∈{2,3}、completed moduleは四候補 | 固定smooth complex X、完備局所環。二枝の行空間・Bertini同変性と実graphからの第三行を使用。局所長3または5、二重双対欠損長は各rで2r−1または2r−2。実際の候補選択は未決 | III `thm:ku-cubic-node-exponent-two-or-three`、`cor:ku-cubic-node-four-types` |
| 尖点の第二Fitting idealは五候補J_d、全非局所自由スキームの長さは36+2k+Σd_p≤60 | 非被約Z上の導手係数代数C[z]/z⁴と実minorからJ/Kをidealへ認識。d=0,…,4、局所長6+d。kはr=3の節点数。実際のdは下記の十二表示の選択に依存 | III `thm:ku-cubic-cusp-five-fitting-ideals`、`cor:ku-cubic-global-length-sixty` |
| 尖点completed moduleは固定した実係数に関して十二表示 | 共通三行を除いた長さ6の加群のBertini固有部分はc^rUとc^sV、0≤r≤4、0≤s≤2、r≤s+2。d=min{2r,2s+1,4}、二重双対欠損長4+r+s。実際の選択・全候補実現・高次係数の普遍除去は未主張 | III `thm:ku-cubic-cusp-twelve-modules`、`eq:ku-cubic-cusp-twelve-presentations` |
| 第一blow-upの有限残余Δがb−aを測り、最小の厚みは四条件で判定できる | 固定X。Y=Bl_I X、𝔡=J O_Y⊗O_Y(2E)。節点は空または二つの被約点、尖点はSpec C[τ]/τ^d、d≤4。J=I²、Δ空、全臨界弧でa=b、総長36が同値。二方向／一方向のI/mI検査で最小厚みを判定。層の局所自由化はAbel充填を与えない | III `thm:ku-cubic-critical-blowup`、`cor:ku-cubic-residual-arc`、`prop:ku-cubic-equivalent-balanced-conditions`、`prop:ku-cubic-second-fitting-linear-criterion` |
| 固定Xの全臨界DVR弧でa≤b≤2a、第四軌道の実積T₃⊗W_R↪T₄ | B₄≃R¹¹⊕T₄、torsion因子数≥6、length T₄≥2(a+b)+2、c₄≥c₃=b。曲面が動く族の同じ上界、c₄>b、高次数の非有界性は未証明 | III `cor:ku-cubic-all-critical-smith-bound`、`prop:ku-fourth-amplitude-critical-lower-bound`、`cor:ku-fourth-dvr-torsion-propagation` |
| 動く曲面族のH⁰三次軌道でも相対Fitt₈=I_Z、Fitt₇⊆I_Z² | 任意locally Noetherian複素基底。普遍相対Jacobian行列と単元消去で証明し、H⁰=cokerの通常基底変更互換から断面も含めて引き戻す。一般基底上の負cohomology消滅は含めない | III `cor:ku-cubic-relative-first-fitting` |
| 非臨界点で全正次数ACM、全次数集中は三次で判定 | RainsのNoether heartとのO標識付き比較とQ nefによるExt消滅。⋂V_m=V₃=X\Z、各次数は任意基底変更に両立する所定階数の束 | `thm:ku-noncritical-positive-orbits`、`cor:ku-noncritical-all-degrees` |
| 各非臨界ファイバーの反標準環は左右強Noether | 中央な次数一の正則元による商が整種数1曲線のTHCR。Keelerの定理と次数ごとの有限なg進初期項持上げ。動く環族のNoether性・相対section復元は下記の別定理 | `prop:ku-noncritical-central-curve`、`prop:ku-noncritical-strong-noether` |
| 七反標準軌道対象は全非臨界点でcompact・classical・strong生成 | Cartier局所化、Ind上のSerre双対、nefによるg-local対象のExt²消滅、残余周期S_K⁶=[10]を使用。bounded検出だけからの推論ではない。heartの豊富性は含まない | `thm:ku-noncritical-seven-generator` |
| 非臨界反標準環族は生成次数≤3・関係次数≤8の相対有限表示を持つ | 曲線THCRのpencilと右syzygy、一次中心拡大、関係束の局所分裂による直接証明。任意の非被約・非Noether基底変更と可換。相対Noether性は別 | `thm:ku-presentation-relative`、`prop:ku-presentation-minimal-generators` |
| 滑らかな古典companionでも指定Rains heartは反標準非豊富となり得る | 最後の二爆発点が同じq軌道となる実球面層を構成。制限行列式から元のO標識でχ=−1を確定し、ample pairの全射条件を直接否定。右section復元による別の豊富なheartと両立 | `lem:ku-root-restriction-determinant`、`thm:ku-root-nonample-rains-heart` |
| 固定複素点p∈U₀(C)で構造対象付きC_p≃Dᵇ(qgr_r(B(p)^op)) | 全正次数ACM・中央THCR商・強Noether性・七対象生成を入力。実Ext²比較とsmooth対角による本質的全射を点検。Noetherな豊富heart・homological dimension 2 | `thm:ku-noncritical-section-reconstruction` |
| 固定点の任意Noether係数拡大とM(C)の全条件 | exactな忘却随伴、有限cdとNoether syzygy、七軌道dgEndの比較。Ind/compact同値と任意非平坦基底変更。非正則基底ではDb cohとPerfを区別 | `thm:ku-section-constant-base-change`、`cor:ku-section-geometric-moduli-point` |
| 全通常Artin Morita変形の許容Abel実現 | 特殊ファイバーが非臨界点。有限冪零filtrationで実Hom比較を持上げ、section同値・flat heartを構成。逆方向は七軌道の還元生成と冪零対角持上げで保証。許容Abel同型類は点付き古典変形と一致し、全群oid・任意係数体は上記の開性入力で扱う | `thm:ku-artin-section-reconstruction`、`cor:ku-noncritical-all-artin-abel`、`lem:ku-admissible-artin-morita` |
| 動く非臨界族の普遍左右・積Noether性 | 実相対restriction、Hodge線付きcotwist、graph核からの自己同型、乗法付きTHCR商、基点近傍の忠実平坦降下。任意Noether基底を許す | `prop:ku-relative-central-curve-quotient`、`thm:ku-relative-universal-noether` |
| 動く非臨界族の両側相対χ、cd Γ≤3・cd ω≤2 | 任意Noether A→U₀。中央商のpro-Tor比較とg局所化、内部次数ごとの有限な安定化。coherent有限cohomology・Serre消滅・相対豊富性・全twistのcompact生成。本文証明と独立AI点検 | `thm:ku-relative-local-cohomology`、`cor:ku-relative-tails-cohomology` |
| 固定Xの任意Noether A→U₀で実πΓ復元とperfect Morita核 | 全幾何点と全剰余体による七生成、Cartier列で先に得る標的Homのperfect性、Hodge線を保つ実trace、Serre pairingのsplit injection。非平坦な導来基底変更にも両立。非正則基底のcompactとDb cohは区別 | `prop:ku-relative-seven-generator`、`thm:ku-relative-section-reconstruction` |
| 最大Abel実現開は正確にU₀ | 任意Noether基底でMの全条件を満たすflatなtails族とperfect核を有効降下。Ind圏のheartは内在的。臨界点の負Extと合わせて等式。固定Xの定理であり、Xも動く版は次項の別証明。companion降下は下記の別定理 | `cor:ku-relative-admissible-abel`、`thm:ku-maximal-abel-noncritical` |
| 曲面も動く非臨界族のsection復元・最大Abel部分 | 任意局所Noether複素基底。IIの実基点chartと正規化divisorから相対中央商・Noether性・χ・七生成・実traceを検証し、実πΓ同値・perfect核・非平坦導来係数変更・heart降下を得る。局所点模型のAbel部分は普遍非臨界開 | `thm:ku-moving-section-reconstruction`、`thm:ku-moving-maximal-abel-stack` |
| d1点貼合せ圏の全通常Morita変形は全pで点付き古典曲面の変形 | 特殊ファイバーの枠を持つ同型類関手。例外対象・比較核の持上げと相対点開を用いて証明。形式空間10次元、HH²には完全列0→T_pX→HH²(C_p)→H¹(T_X)→0がある。Abelheartの存在は仮定しない。独立AI点検済み | `thm:ku-point-gluing-all-artin`、`prop:ku-point-gluing-hochschild` |
| 点開部分を保つ残余同値はIsom×Pic、体上の安定化群はAut(X) | 局所Noether基底、相対perfect核。基点対象の中立化・三角gluing・heartとsection復元で証明。Picは群oidで標識後に消える。任意の自己同値が点開を保つとは主張しない。独立AI点検済み | `thm:ku-point-open-equivalence-recognition`、`cor:ku-point-open-stabilizer` |
| 残余Euler格子はE₈⊕Z²、全Euler等長群はW(E₈)×C₆ | K₀の整数同定、RR、交代形式のradicalと両直交補、rank二の整数等長計算。実Tの点数値軌道は六種、全自己同値をmod 6で数値的に正規化できる。実自己同値の数値像は下記のAut(X)のE₈上の像×C₆ | `prop:ku-numerical-euler-lattice`、`thm:ku-numerical-euler-isometries`、`thm:ku-numerical-point-orbit` |
| rotationとshiftのpoint chart交叉はa=3r,b=−rの場合だけ | 既知Bertini公式、ideal層のcohomological次数、正規化普遍族の実同型。schemeグラフ・gerbe・cocycle・固定Xの任意Noether係数拡大。chartはZ、shift軌道は三種 | `thm:ku-rotation-point-charts`、`cor:ku-rotation-chart-orbits`、`cor:ku-rotation-abel-chart-orbits` |
| 全残余自己同値群はAut(X)×Z、O標識付き点貼合せは古典点軌道で分類 | 固定した滑らかな複素次数1曲面、enhanced exact関手の自然同型類。KO例外対象分類、Ext次数同期、実tilting代数の評価核、inner誤差と双加群truncationで証明。数値kernelは〈[2]〉。全相対groupoidは次行の別証明。新規性は未確認 | `thm:ku-full-autoequivalence-group`、`cor:ku-full-numerical-kernel`、`cor:ku-full-point-gluing-orbits` |
| 全相対残余自己同値と点貼合せ商 | 本文証明。固定smooth complex d1 X、任意局所Noether C基底。群stackはunderline(Aut(X)×Z)×B G_m、O標識付き点模型のstackは[X/Aut(X)]、Abel部分は[U₀/Aut(X)]。TVの既知の代数性・HH¹=0・coherent標準核を使用。HH²を持つ導来stackは別。動くXの全同値は下記で扱う | `thm:ku-relative-full-autoequivalences`、`thm:ku-relative-point-gluing-groupoid`、`cor:ku-fixed-point-gluing-stack` |
| 異なる滑らかな複素次数一曲面の全残余同値は一意なf_*T^m | KO・整数Euler格子・八曲線の縮約・tilting代数の評価積から曲面同型と実核を同時に回収。先行するTorelliを仮定しない。本文証明と独立AI点検 | `lem:ku-cross-surface-normal-form` |
| 動く次数一曲面族の全相対核はIsom×underline(Z)×B G_m | 任意局所Noether C基底、smooth proper族、非qc・局所perfectを許す。proper点開部分の一致開と有限型普遍基底上の局所有限型空間のJacobson性から認識。Isomの平坦性を仮定せず、全自然同型・任意基底変更・合成のcoherenceを保持。本文証明と独立AI点検 | `lem:ku-proper-point-opens`、`prop:ku-moving-equivalence-rigidification`、`thm:ku-moving-full-equivalences` |
| 動くO標識付き局所点模型のstackは普遍点付き曲面stack | 全同値群oidは点付き古典Isomの離散群oid。相対点開monoで非被約基底上の点を同定し、線束とその自明化がスカラーを消す。torsor降下・Ncanの係数線を保持。moving Abel存在は別 | `thm:ku-moving-point-gluing-groupoid`、`cor:ku-moving-pointed-gluing-stack` |
| 次数一の局所幾何化済み残余圏の古典companionは大域降下 | 実際の相対perfect核によるétale局所幾何化を仮定。全核の古典成分とcoherenceから古典cocycleを有効化し、U^geom_{2,1}→D_{2,1}を構成。零切断上で恒等、既存粗射を持ち上げる。比較核の二障害の消滅判定は次項の別証明 | `thm:ku-degree-one-companion-descent`、`rem:ku-companion-kernel-obstruction` |
| 与えられた残余圏の大域比較核の存在判定 | companion同定後のmonoidal自己同値Z×BG_mから、a∈H¹_et(S,Z)とb∈H²_et(S,G_m)を構成。大域核存在はa=b=0と同値。正規基底でa=0、非正規二-gonでH¹Z≠0。任意類のAbel実現は未主張 | `thm:ku-global-kernel-obstruction`、`cor:ku-normal-kernel-obstruction` |
| 数値類と自己Extが点idealと同じ非点対象、単純対象モジュライの非分離性 | (−1)曲線の縮約πからF_E=Lπ*I_qを構成。普遍族・DVRで異なる特殊化を証明。全自己同値像の追加chartとは主張しない | `prop:ku-nonpoint-contraction-model`、`cor:ku-point-moduli-nonseparated` |
| 縮約非点対象の二次負Extと非実現 | H⁻²B₂=C、最小内部次数2。全O標識許容Abel実現と未標識smooth classical del Pezzo曲面を排除。点chartと全縮約chartの和VのAbel locus=ν(U₀)。本文証明・独立AI点検 | `prop:ku-nonpoint-quadratic-obstruction`、`cor:ku-nonpoint-no-classical-model`、`cor:ku-contraction-open-abel-locus` |
| 大域perfect対象の数値・自己Euler数によるgerbe制約とAbel族への適用 | a=0ならgcd(r,d,ε)b=0、体上indexも割り切る。許容Abel族のε=−1は一次Serre coneから従う。負Ext消滅・単純・Ext²=0の対象モジュライの回転商からa=0、従って局所幾何化済みAbel族は任意locally Noetherian基底で大域核を持つ。層shift表示もaを消す。本文証明・独立AI点検、全Mの被覆は未証明 | `thm:ku-global-object-euler-gerbe-bound`、`prop:ku-unobstructed-object-integer-obstruction`、`cor:ku-admissible-global-kernel` |
| 許容Abel対象の数値類は点の六回転類 | 局所幾何化を仮定し、層表示は不要。一次軌道でχ(N,N)=−1、二次coneでχ(B₂)=4−||α||²、Hilbert条件でα=0、r²+rd+d²=1を得る。gcd(r,d)=1も帰結。二次のH⁻¹消滅による対象認識は下記の別定理 | `thm:ku-abel-numerical-point-orbit` |
| 単純非輪状rank一層の完全分類と点型の有限軌道認識 | End F=C、RΓF=0、rank1、c₁=0ならI_pまたはF_E。次数一ではH⁻²B₂=0で点型、さらにH⁻¹B₃=0で非臨界Abel型。逆回転層locus=Vと非被約相対因子化。本文証明・独立AI点検、新規性未確認 | `thm:ku-simple-acyclic-rankone-classification`、`cor:ku-rankone-second-orbit-recognition`、`cor:ku-rankone-relative-finite-orbit-test` |
| 層の振幅制限と数値点型の単回例外mutation | 全cohomology層が零次元torsionを持たない場合にn+e≤3。χ(A,I_p)=0の単回mutationが単純ならI_pまたはF_E。一般の単回mutation表示は仮定しない。本文証明・独立AI点検、新規性未確認 | `prop:ku-amplitude-three-cohomology-bound`、`thm:ku-point-single-exceptional-mutation` |
| 単純な反標準制限と非零pencil部分の点認識 | [F]=[I_p]、RΓF=0、滑らかな反標準制限が単純ならI_q[2k]。自己Ext(1,2,0)ではΠ非零⇔q≠p₀の点ideal even shift。零部分は次行の別証明で扱う | `thm:ku-simple-anticanonical-restriction`、`cor:ku-anticanonical-nonzero-point-recognition` |
| 一般複体の二次・三次有限認識 | 自己Ext(1,2,0)、χ(B₂)=4、H⁻¹B₂=0なら回転を除いて点模型。さらにH⁻¹B₃=0⇔非臨界Abel型。二次評価射・中心作用・Koszul・graded cuspによる本文証明と独立AI点検、新規性未確認 | `thm:ku-quadratic-point-recognition`、`cor:ku-geometric-gluing-finite-recognition` |
| 全locally geometric Abel部分と相対認識 | 任意locally Noetherian基底のperfect族を全導来幾何ファイバーで判定。整数chart・断面・基底線束を回収。実étale局所幾何化を持つfull Abel部分は普遍非臨界開。全M内の開性・幾何ファイバーによる検出は上記の別証明。全Mの被覆は未証明 | `thm:ku-general-relative-finite-recognition`、`cor:ku-locally-geometric-abel-stack-recognition` |
| 全次数のcohomology層からの認識 | 数値点型・自己Ext(1,2,0)で全cohoがtorsion-freeならI_q[2k]。非輪状性を加え零次元部分層なしならI_q[2k]またはF_E[2k]。本文証明・独立AI点検、新規性未確認 | `thm:ku-torsionfree-cohomology-point-recognition`、`prop:ku-no-zero-dimensional-torsion-recognition` |
| d1点入力のMFとSerre coneによる有限化 | 8×8 MFとShamash次数をQQで検算し、MF(2)=N_pを同定。六対象の全Hom cohomology次元113を得た。実dg合成・Poisson尺度比較は未完成 | `prop:ku-point-mf-window`、`cor:ku-point-six-object-orbit` |
| 特異反標準曲線上でもN_p=i_*(I_(p/E)(p₀)) | 全反標準曲線の整性・Gorenstein性とcoherent Serre双対を使用。Abel対応はAltman–Kleimanの既知結果。相対Picardの大域縮約は含まない | `prop:ku-point-gluing-integral-fibres` |
| 構成済み有限型nc開上で、全nの構造対象の相対右直交はsmooth properで全O同値に降下 | 相対exceptional性、有限窓・基底変更で証明。任意のM族に相対対角のcompact性を結論するものではない。n≥3の通常の長い例外blockとは区別 | `thm:relative-structure-orthogonal` |
| 曲面のHH²制限はPoisson方向を全て消し、終域は8・6次元 | Kuznetsov Theorem 8.5の既知結果の適用。射影核で制限写像を点検、点配置代数でも独立に計算 | `thm:surface-ku-hochschild`、`rem:surface-ku-relative-bar` |
| 曲面の残余圏の全通常Artin Morita変形は古典曲面で一意に復元 | 特殊ファイバー付き同値類関手。tilting因子の持上げ、corner階数、点配置の復元で証明。スカラー2自己同型を残す | `thm:surface-ku-formal` |
| 既存shadowとの形式的な差はPoisson変数の偶数次数だけを持つ | 被覆対合と同変形式座標で証明。二次差の候補空間は24・36次元。巡回族の値は下記で計算 | `prop:surface-ku-parity` |
| 全古典零切断の開近傍でétale局所的な古典曲面族と相対残余圏同値 | Toën–Vaquiéの対象・同値bimodule空間と全小拡大の持上げで証明。局所射は滑らか相対次元2・3 | `thm:surface-ku-etale-companion` |
| 残余圏から定まる古典粗モジュライへの標準射 | Lin–Rampazzo–Zhang 2609.10344v1 Theorem 1.2を入力。被約な重なりでの下降を証明。次数一のstackへの持上げは上記のcompanion降下で得た。次数二の同じ持上げは別 | `cor:surface-ku-coarse-companion` |
| 巡回対称族でδ₂=活性Hessian行列式のJacobian類/8≠0 | 相対THCR・同変復元・相対周期/GM比較による直接証明。曲面の全係数公式は別の一般節点延長定理と有理較正で証明 | `thm:ku-degree-two-quadratic-obstruction`, `thm:ku-degree-one-quadratic-obstruction` |
| Fermat点の全tensorと一般曲面の全非零方向でδ₂(π,π)≠0 | 自然Poisson線型化と有限群指標で係数18・15/2を決定。二次jetの代数性と方向射影束の固有性からFermatを含む稠密開へ拡張 | `prop:ku-fermat-full-quadratic-tensor`, `cor:ku-generic-all-directions-quadratic` |
| Kuとshadowの同時固定交わりは二次差だけで完全に決まる | 上記開上の標識付き形式変形。偶性・変数数≤3・二次完全交叉。Fermat局所環は各p_i²=0、長さ4・8。階数別Hilbert関数も決定 | `lem:ku-even-quadratic-determinacy`, `thm:ku-fixed-shadow-intersection`, `cor:ku-fermat-intersection-algebra` |
| 内在的対合の同変周期は全古典点で形式的局所Torelliを満たす | LRZ Proposition4.1・Theorem4.2、相対HP/GM、Landesman Theorem4.3と分岐曲線への微分単射性。d2は6→6同型、d1は8→10閉埋込み | `thm:ku-intrinsic-formal-torelli` |
| d2は多項式延長の下で全二次差がHessian/8に限る | 分類命題は延長を仮定するが、その仮定は別の一般節点延長定理で充足した。Schur分解による一意性と、滑らか部分の自然性だけの不足を示すcatalecticant補正を保持 | `prop:ku-degree-two-polynomial-rigidity`, `cor:ku-degree-two-hessian-conditional`, `prop:ku-catalecticant-ambiguity` |
| d1共変式の分類はH₁+sR₁、実際の係数はs=0 | 分類・巡回較正に、一般節点での延長と実AKO模型の有理較正を加えて決定 | `prop:ku-d1-polynomial-classification`、`prop:ku-orbit-rational-hessian-calibration`、`thm:ku-surface-hessian-formula` |
| d1の実際の二次差に滑らかな零方向、d2は一般階数6 | 全Hessian公式と既存のsyzygy・平滑性・Klein階数を組み合わせる。短い例は四次で阻害される。全滑らかな零incidenceの既約性は大域定理で決定し、正規化は種数9の明示模型で決定し、四次零点は未決定 | `prop:ku-d1-hessian-null-direction`, `prop:ku-hessian-klein-rank` |
| d2の多項式延長は一般節点での正則性と同値 | 普遍Jacobian加群のrank-drop余次元≥6と反射性を証明。一般の節点への帰着と単純極の曖昧さを証明。極消滅は後掲の弱del Pezzoによる定理で解決 | `thm:ku-degree-two-nodal-extension-criterion`、`prop:ku-simple-pole-ambiguity` |
| d1の多項式延長も実曲面判別式の一般節点DVRで判定 | rank-drop余次元8、反射性、既約判別式とresultantの指数3、横断chartを証明。極消滅は後掲の弱del Pezzoによる定理で解決 | `prop:ku-d1-universal-jacobian-reflexive`、`prop:ku-d1-surface-discriminant-factor`、`thm:ku-degree-one-nodal-extension-criterion` |
| d1候補H₁+sR₁は全sで一般階数3 | 係数に共通のA=0の証人で証明。実際の一般長さ3は全Hessian公式と結合して無条件に得る | `prop:ku-d1-candidate-generic-rank`、`cor:ku-d1-conditional-generic-intersection` |
| d1候補には全sで滑らかな零方向がある | 二つの普遍族とs=−7/8のQ(√5)上の例。syzygy・法11Bézout・R₁非消滅を厳密に証明。s=0の短い例は実際のδ₂の零方向。全高次の存在は別 | `thm:ku-d1-candidate-smooth-null`、`prop:ku-d1-exceptional-smooth-null` |
| 有限の幾何学的Poisson群の奇数周期はR₁方向を検出しない | Poisson零因子が滑らか。代数曲線上の滑らかな射影族の形式完成について相対固定点比較を証明。内在的Bertini周期とは区別 | `prop:ku-finite-poisson-group`、`thm:ku-poisson-period-blindness` |
| Ku固定の全通常Artin Abel変形は3×3行列の形式正規形を持つ | blow-down・体積形式・特殊ファイバー標識を選ぶ。AKO模型、tensor slice、自然なHH²比較による形式同型。shadowの高次座標との一致は未主張 | `thm:ku-gluing-formal-universality` |
| gluing三次形式Qは幾何学的Poisson方向6Qを表す | 右加群積・体積形式を固定し、mutationの関係と射影chartの初commutatorから証明。方向Qにはμ=C+(h/6)Hess(Q) | `prop:ku-gluing-poisson-six` |
| 反標準一次部分はB₁≅T_PZ_p、全次数の積は有限tensor複体で計算できる | 相対Koszul解消と逆Serreの証明。生成元のh²補正を明示。全一般係数の乗法表の出力とは区別 | `thm:ku-orbit-degree-one-tangent`、`cor:ku-orbit-generator-second-jet`、`prop:ku-orbit-finite-products` |
| 古典正規化した任意liftの有限乗法表からshadowの二次類を回収 | d1は22×23、d2は21×22。恒等に還元する置換での対称化共変性をmod h³で証明。三次以上・古典非線型置換には異常例がある | `prop:ku-shadow-single-kernel`、`prop:ku-shadow-jet-discrepancy`、`prop:ku-shadow-classical-normalization-suffices` |
| 四次shadow計算に必要な非可換正規化の精度 | 真の正規形とmod h³一致ならh³・h⁴の任意liftはmod h⁵の可換変形類を変えない。低次座標自明化後の四次残差を使う。実四次値の計算とは別 | `lem:ku-symmetrization-precision-shift`、`lem:ku-higher-shadow-jet-trivialization` |
| 既存shadowはKuznetsov成分を一般には保存しない | 非零二次差から粗射の不一致、等化子の閉性と古典Torelliを使用 | `cor:ku-shadow-nonpreservation` |
| 一般Poissonファイバーの5・4個の残余圏は全て相互に非同値 | 楕円固定曲線の内在性・j非降下の厳密証明書・全非対角積の整性とS₅・S₄の二重推移性 | `thm:ku-generic-poisson-fibres-separated` |
| framed全Abel Artin形式環は、d1で滑らかな形式円板、d2で通常の形式円板×Plücker錐の完備化 | 証明を記述し、一次比較定理の適用条件を点検。通常の局所Artin環全体 | `thm:abel-formal-ring` |
| 各可換点は一形式分枝、d2・n≥3で特異、二次障害Q∧Q | 上の形式環から証明。全ncスタックの成分定理ではない | `cor:abel-quadratic-obstruction` |
| 任意の冪零係数上の中心商は次数ごとに自由、任意基底変更と両立 | monic分裂で証明、DVRのtorsion-free判定を一般化していない | `thm:nilpotent-universal-quantization` |
| Poisson零切断の形式完備化にO-marked tailsの族が降下 | 固定formality、正規形の線型群、次数スカラーのcoherent trivializationで証明 | `thm:quantization-descent` |
| 構成した量子化自体が全framed Abel Artin変形群oidを分類する | 同型類の自然な全単射を、HH¹消滅による自己同値剛性で群oid同値に強化 | `thm:concrete-quantization-all-artin`, `thm:quantization-framed-groupoid` |
| 全Abel Artin変形は通常の次数付き中心超曲面表示を持つ | 表示の存在を証明。相対augmentation Ext条件付き。表示の一意性・絶対AS正則性は主張しない | `cor:all-artin-weighted-hypersurface-presentation` |
| 枠を忘れた形式群oidは `[Spf R_X/Aut(X)]`、粗商は正規CM整域 | 有限群不変sliceと既存Poisson商から証明。一般点のμ₂粗商は両次数で特異 | `thm:unframed-formal-quotient`, `cor:generic-nc-formal-sign-quotient` |
| 全Artin中心商の飽和性・有向ACM・正周期豊富性・compact生成・smooth proper性 | 固定被覆元のOre局所化、有限Čechと対角dg加群のcompact持上げで証明。後者はDDL Proposition 5.8の論法を直接記述。任意基底変更に両立 | `thm:artin-saturation-acm`, `lem:dg-compact-nilpotent-lift`, `thm:artin-smooth-proper` |
| 相対Serre公式 `S_R≅(−(n−1))[n]` と、M・超曲面部分問題・全Abel変形のArtin完成の一致 | smooth properなperfect圏の対角bimoduleをHH¹=0で比較。全Db(coh)への主張ではない | `prop:serre-from-smooth-proper-lift`, `thm:all-artin-are-nc-dp` |
| Artin近傍の全O同値は通常のgraded同型を次数スカラーで割ったもの | 基本シフトをHH¹剛性で認識し、飽和性で復元。普遍中心条件不要 | `prop:artin-full-graded-recognition`, `thm:all-artin-are-nc-dp` |
| 全O同値は反標準軌道環から認識可能 | 相対perfect/Serre、反標準豊富性、section復元等の追加仮定付き | `prop:ncdp-relative-anticanonical-hom` |
| 同じ有限型nc族の全O同値は反標準VeroneseのIsom/G_m | smooth proper開V全体。compactなSerre軌道と豊富列の復元、tailsのfppf降下を証明。V×V上アフィン有限表示、任意基底変更と両立 | `thm:finite-anticanonical-isom`, `lem:veronese-finite-presentation`, `lem:graded-isom-affine-quotient` |
| 全同値スキームは零切断を保った開近傍でquasi-finiteかつunramified | 安定化群の単位余接加群の支持を除く。各幾何学的自己同値群は有限。さらに下記の古典Isomへの閉埋込みによりanchorの有限性を証明。flatnessは要求しない | `lem:finite-type-equivalence-unramified-open`, `cor:finite-equivalence-unramified`, `thm:zero-neighborhood-finite-diagonal` |
| 同じ開近傍の相対HHは負次数零・HH⁰=基底・HH¹=0 | smooth properな有限dg模型のHochschild複体と単位coneのTor振幅。任意非平坦affine基底変更。nc点の存在するperfect対角持上げにも剛性 | `prop:simultaneous-hochschild-rigid-open`, `cor:noncommutative-diagonal-artin-rigidity` |
| 非零方向でBは中央Sym K上普遍平坦、固定q中心条件の非空稠密開が存在 | 被約普遍基底で活性filtrationと一定Hilbert関数からP-加群分裂を構成し任意基底へ移す。δ_q/hの古典Poisson中心で全smooth f・全非零rayとの交叉を証明 | `lem:simultaneous-central-flatness`, `thm:finite-low-center-open` |
| 非零方向の稠密開で全O同値は通常BのIsom/G_m | n≥3でq=n−1の普遍中心条件と相対Veronese持上げを適用。n=2はV全体で成立。全中心最小性は不要 | `cor:finite-full-graded-recognition` |
| 零切断全体を含む一つの開近傍で通常Bから全同値を認識 | 固定qの除した交換子を方向解消上の有限束で扱い、properな悪条件像を除く。q=n−1とH→Eの開性・零切断の同値不変性を併用。任意非被約基底を含む | `thm:low-center-zero-neighborhood`, `cor:zero-neighborhood-full-graded-recognition` |
| 可換矢の完成はR_X[[u_g,v_g]]、sourceとtargetは相対次元gでsmooth | full coefficient基底。g=n²または(n+1)²。classifying mapに沿う形式積と全framed射の一意性を使用。Plücker特異性は残る | `lem:full-coefficient-formal-slice`, `thm:equivalence-source-formal-smooth` |
| 可換零切断は全同値でschemeとして保存 | 非零方向の中央一次非零因子から幾何学的saturation、Artin graded認識とzの自由直和因子から方向イデアルの一致 | `lem:commutative-zero-equivalence-saturated`, `cor:zero-section-scheme-saturated` |
| 零切断を保った一つの開で全source・targetが相対次元gでsmooth | 低次数Sym同型からweighted-linear化、中央係数差の同定、ambient中心の分裂核とCasimir Jacobianのproper一様化、小拡大補正。全矢を保持 | `lem:normalized-ambient-center-near-zero`, `prop:casimir-jacobian-zero-neighborhood`, `thm:full-source-smooth-zero-neighborhood` |
| 全可換模型と全Artin変形を含む整な有限型DMスタックU | 次元b(n,1)+nまたはb(n,2)+2n−1。d1とd2・n=2はsmooth。d2・n≥3は可換locusが非smooth locusの被約構造。全M内での開性は下記の全点比較と混合同値層で証明 | `thm:zero-neighborhood-full-dm`, `thm:zero-neighborhood-open-full-moduli` |
| 可換点の実際の有限型étale slice [T/Aut(X)]→U | Aut(X)不変横断補空間とaffine縮小。representable étaleで残余gerbe上同型。有限慣性のproper性により全点でstabilizer preservingとなる縮小を取れる | `cor:finite-etale-slice-near-classical`, `cor:stabilizer-preserving-slice-generic-trivial` |
| 非零方向の非空稠密開のfull部分問題にsmooth irreducible有限型DM表示 | 零切断近傍のDM表示から非零対象開へ制限。Uおよび全Mの開部分スタック。さらに一般安定化群は自明で、稠密開は滑らかな代数空間 | `thm:generic-full-dm-stack`, `thm:zero-neighborhood-open-full-moduli`, `cor:stabilizer-preserving-slice-generic-trivial` |
| genericにfinite étale inertiaとsmooth irreducibleな粗代数空間 | 全Uの有限慣性・分離粗空間へ強化。一般安定化群は自明。次元b(n,1)+nまたはb(n,2)+2n−1 | `cor:generic-finite-inertia-coarse`, `cor:zero-neighborhood-separated-coarse`, `cor:stabilizer-preserving-slice-generic-trivial` |
| 基本シフトを保つ矢は全同値スキームの開部分群oid | H=Isom_gr(B)/G_m→Eはmonomorphismで、HH¹剛性とHH⁰による比較調整でformally étale。方向解消を加えることで、上記の零切断近傍全体のH=Eへ強める | `thm:ordinary-graded-arrows-open` |
| 有限型群oid商はlimit preserving、可換特殊fiberの形式対象はeffective | 全scheme上の商stackとNoether site上の圏論的解釈を区別。さらに任意の完備Noether局所基底上のM族も、可換閉fiberを持てば構成模型と実際に同値。混合同値層のaffine有限表示を使用 | `lem:finite-groupoid-limit-preserving`, `prop:commutative-formal-family-effective`, `cor:arbitrary-classical-family-effective` |
| Uの全幾何学的点で全framed Abel Artin変形を同じ有限族が実現 | Abel Hochschild・有限窓dg比較、HH²の下限と上半連続性。d2・n≥3はPlücker二次障害の微分と第一Bockstein、方向解消による階数の一様化。任意剰余体を扱う | `thm:all-points-abel-artin-versality`, `lem:abel-versality-arbitrary-residue-field` |
| 任意M族の反標準環は有限表示で圏を復元、全Mの対角はaffine有限表示 | 局所Noether C-schemeのfppf site。Serre周期による軌道環のNoether性、augmentationの有限syzygy、相対導来Serreと有向ACM、豊富列復元 | `lem:arbitrary-anticanonical-finite-presentation`, `prop:full-moduli-affine-diagonal` |
| U→Mは全可換模型を含む開埋込み | 混合同値層からrepresentable lfp mono、全点Artin比較から形式的étale。全Mの代数性を仮定しない。任意M族の可換fiberの周囲にもZariski近傍を得る | `prop:constructed-substack-representable-lfp`, `thm:zero-neighborhood-open-full-moduli`, `cor:familywise-classical-neighborhood` |
| 零切断近傍のUは有限対角を持つ分離的有限型DMスタック | 全graded同型のweighted-linear性を被約な全同値スキームへ延長。対称化した中心方程式の滑らかな古典Isomへ閉埋込み。古典対角の有限性を使用 | `lem:all-graded-isom-weighted-linear`, `lem:commutative-central-shadow`, `thm:zero-neighborhood-finite-diagonal` |
| 可換モジュライDへのshadow射U→Dは表現可能 | 選んだ中心元と完全対称化に付随し、零切断では元の可換模型。全安定化群の単射から表現可能。下記のPoisson比較によりschemeで表現可能なquasi-affine射へ強化 | `prop:representable-commutative-shadow`, `cor:shadow-flat-cone-fibers` |
| Uは分離的で整な有限型粗空間M^ncを持ち、一般安定化群は自明 | 有限慣性とKeel–Mori。一般可換点のμ₂が方向に符号作用し、stabilizer preserving slice上の非零方向では自由。零切断での慣性の平坦性は要求しない | `cor:zero-neighborhood-separated-coarse`, `cor:stabilizer-preserving-slice-generic-trivial` |
| 可換点の実際の粗空間はT/Aut(X)をétale局所模型に持ち、完備局所環はR_X^Aut(X) | 粗射との正方形はCartesian。可換点で正規CMかつ解析的一分枝。一般μ₂点は係数方向とPoisson錐の2次Veronese商の積の開部分 | `cor:algebraic-coarse-local-model` |
| 中心方程式のshadowは全同値に関手的なPoisson構造を持つ | 全基底でJacobian括弧のJacobi恒等式とweighted-linear同型の厳密な変換則を証明。ρ反自己同型でz偶性を得る。Poisson零切断の逆像はschemeとして可換零切断 | `lem:shadow-jacobian-poisson`, `lem:shadow-even-z`, `prop:poisson-shadow-morphism` |
| 全零切断を保った縮小でΘ:U→Pは表現可能・分離的・有限表示・étaleかつstabilizer preserving | 全可換点のframed完成同型とétale locusの開性、Poisson側の有限慣性から証明。像は全Poisson零切断を含む開部分。下記の一般次数5・4により開埋込みではない | `prop:poisson-shadow-formal-comparison`, `thm:poisson-shadow-etale` |
| sh:U→Dはquasi-affine平坦全射、純相対次元nまたは2n−1 | 幾何学的ファイバーはA^nまたはPlücker錐へのétale射を持ち、正規CMかつGorenstein。d1およびd2・n=2はsmooth、d2・n≥3の相対非smooth locusの台は零切断。全ファイバーの既約性は未証明 | `cor:shadow-flat-cone-fibers` |
| M^ncは正規CMなquasi-affine schemeで、粗shadowの平坦点はM^clのsmooth locusの逆像に一致 | 粗比較射M^nc→Nは分離的étaleかつ粗射との正方形はCartesian。PoissonDP定理9.2・9.6とZariski主定理、平坦性の忠実平坦降下を使用。粗ファイバーの被約性は主張しない | `thm:coarse-shadow-etale-flat-locus` |
| d2の零切断blow-upはn≥3で滑らかなDM解消、UはGorenstein terminal | Θの平坦基底変更でPoissonDP定理10.3・命題10.4を移す。例外因子は相対Gr(2,n+1)、法束O(−1)、discrepancy n。d2・n=2は既にsmooth。粗空間のterminal性は未判定 | `cor:nc-shadow-zero-blowup-resolution` |
| 有限一般次数δが1であることとΘの開埋込み性は同値 | 整正規な粗schemeとZariski主定理を使用。両次数でδ=5・4と決定したため開埋込みではない。μ₂同変なt↦t+t³は局所条件だけでは次数を決められない一般反例 | `prop:poisson-shadow-degree-one-criterion`, `ex:etale-shadow-not-open-immersion` |
| 指定した最高活性二係数写像の一般次数は、d1で5、d2で4 | h=1、中央変数とlowerなし。d1はPoisson側のy二次項を除く正規化後、d2は対称binary quarticの同座標shadow。自由語証明書・体の塔・互いに素性を証明し厳密計算を実行。全Θへの移行は下記の別証明を使う | `prop:degree-one-shadow-top-center`, `prop:degree-one-shadow-top-degree-five`, `prop:binary-shadow-generic-degree-four` |
| 次数2の選択した中心族では全lowerが三角的に有理復元され、固定座標の全係数写像も一般次数4 | 整列定数項・z²係数の一意な規格化、topだけの分母、lowerの重み、hの尺度変更を使用。中央一次変数への斉次代入を含む | `cor:binary-shadow-lower-triangular` |
| 次数2の全Poisson比較の一般次数は全n≥2で4 | 規格化中心torsorへのétale写像とexact fullEq、共通nc開、V₄安定化群による全binary quarticへの移行、全lower、同じ群のCartesian商を使用。一般4対象は全O保存Abel同値で非同値。開埋込み・有理切断はなく、可換点を含むZariski近傍で有限・properにはならない | `thm:degree-two-shadow-degree-four`, `cor:degree-two-four-sheet-consequences` |
| 次数1のPoisson比較の一般次数は全n≥2で5 | 全lowerの重み三角復元、h尺度変更、depressed Poisson形と同じ全座標群、中心torsorと共通開を使用。内在的α=A₄(D)が逆五次式の原始元。一般5対象は全O保存Abel同値で非同値 | `thm:degree-one-shadow-degree-five`, `prop:degree-one-intrinsic-inverse-quintic` |
| 一般モノドロミーは次数1でS₅、次数2でS₄ | Sylvester判別式、有限体Bézout、単純分岐、全lowerと全同値商を用いて証明。Galois閉包120・24、中間体なし、deck変換自明。両符号二次体を明示。次数1は根号による一般復元不可 | `sec:shadow-monodromy`, `cor:shadow-symmetric-field-consequences` |
| 有限正規化ν:Z→NへのM^ncの稠密開埋込みと最大有限locus N\ν(B) | B=(Z\M^nc)_red。正規性・Nagata有限性・Zariski主定理を使用。零切断S⊂ν(B)、各境界点はDVRによる特殊化として実現。Bの具体的な全体は未決定 | `prop:finite-normalization-open`, `prop:normalization-boundary-locus`, `prop:boundary-over-zero`, `prop:boundary-valuative-specialization` |
| 次数1の全零切断を含む開で正規化は逆五次式による次数5の有限étale被覆 | I,Jは全Nで、αは全M^ncで正則。D₁(0,0)=7812256185000000000≠0を厳密計算。V₁=D(D₁)、Z₁=Spec O_V₁[T]/(f/112) | `lem:degree-one-regular-invariants-zero`, `thm:degree-one-finite-normalization-zero` |
| 次数1の全零切断上の五枚、実際の一枚と欠落四枚、形式五分裂 | 五つの根は相異なる定数。実際の粗零切断はT=0成分。Hensel持上げで正規化の完成が五分裂するが、非空Zariski開上の切断はない。境界自体の完成は未決定 | `lem:coarse-zero-preimage`, `cor:degree-one-five-sheets-zero`, `cor:degree-one-formal-five-splitting` |
| 次数2の全零切断各点上にΩ¹_{Z/N}の茎が非零の欠落点が存在 | 全粗空間上の正則u,v、接線素因子Hでord_H(Δ)=1、符号二次体の分岐、有限射の閉性を使用。全ファイバーの長さ・局所模型・平坦性は未決定 | `prop:degree-two-regular-trace-invariants`, `prop:degree-two-normalization-zero-boundary` |
| 有限正規化のPoissonスタックへの引戻しは有限で安定化群を保つ | 構成Uを開部分に含む。引戻し全体の正規性は一般には成立せず、追加の正規化で安定化群が変わり得る。次数1の有限étale領域では追加正規化不要 | `prop:stack-pullback-finite-normalization` |
| 任意指数rのVeronese同型の持上げはμr-torsor | 二つ以上の中心一次変数、中心多項式環上平坦、普遍的低次中心条件の下で証明 | `thm:ncdp-veronese-lift` |
| dは反標準Euler多項式から内在的に復元でき、族で局所定数 | 一般には反標準ACM・相対perfect条件付き。定義したMでは条件を満たし次数1・2が開閉分解 | `prop:ncdp-intrinsic-degree`, `cor:defined-moduli-degree-separation` |
| 冪零段階の中心商は左右で唯一のaugmentation Ext `R(n−1)` を次数n+1に持つ | R分裂Koszul持上げと平坦中心商のchange of ringsで証明。通常の絶対AS正則性やSerre公式ではない | `prop:nilpotent-weighted-as`, `prop:flat-central-hypersurface-ext` |
| ambient量子化は無捩れな重み付き相対CY同型を持つ | Kontsevich–Shoikhetの対と体積形式を固定。発散零・有限鎖twist・有限自由対角分解による証明。任意冪零係数・任意基底変更 | `thm:nilpotent-ambient-cy`, `cor:dp-ambient-cy` |
| 固定した全ての非零Poisson方向の形式一般ファイバーはCasimir多項式環を普遍中心に持つ | 古典generic active fiberの幾何学的整性とh係数帰納で証明。Artin商・有限複素hへの特殊化には適用しない | `thm:formal-generic-center`, `cor:formal-generic-veronese` |
| 負の補助次数を持つJacobian括弧の有限パラメータ量子化 | 任意中央係数、任意基底変更、全有限hで有限表示・自由基底。グラフの補助次数評価とmonic商で証明 | `thm:negative-auxiliary-algebraization` |
| 両次数の分離型potentialの明示的中心元と普遍PBW基底 | P≤5、Q≤3。d2はp5=0。唯一のoverlapと全係数多項式恒等式で証明し、厳密計算を実行 | `thm:explicit-finite-pbw-casimir` |
| 全n≥2で滑らかな可換点を含む有限型平坦Abel族 | 明示的な偏微分検査と基底・Gabriel商で証明。有限hでMの全条件を満たす主張ではない | `prop:finite-family-smooth-points`, `prop:finite-pbw-abel-family` |
| 規格化した有限型族の全非零hで中心はCasimir多項式環 | 最高記号のPoisson中心と次数別小行列式で任意基底変更まで証明。n≥3でVeronese持上げの代数的仮定が成立 | `thm:finite-parameter-universal-center`, `cor:finite-parameter-veronese-input` |
| 分離型ambientは全有限hで相対bimodule CY | potential対角複体のfiltered Koszul完全性・自己双対性、中心差の正則列で証明。tails Serreとは区別 | `prop:finite-separated-relative-cy`, `prop:finite-separated-absolute-cy` |
| 分離型中心商の相対局所コホモロジー、飽和性、ACM、χ、全シフト豊富性 | 全有限h・任意の許されるnoetherian基底変更で証明。非正則基底にも相対双対を直接適用 | `thm:finite-relative-local-cohomology`, `thm:finite-tails-cohomology`, `prop:finite-full-shift-ample` |
| 分離型tailsのcompact生成、相対proper性、Serre公式S=(−r)[n] | smooth性を仮定せず、局所化bimoduleの双対を計算。有限個のtwistからなるcompact生成元も構成 | `prop:finite-window-proper`, `thm:finite-tails-relative-serre` |
| 正周期rの相対豊富性は滑らかな可換点の有限型開近傍で成立 | 有限個の次数の余核の消滅と相対Serre消滅で証明。任意の許される基底変更 | `prop:finite-periodic-generation`, `cor:finite-periodic-ampleness` |
| 次数2の一般楕円型topと任意lower項を持つ普遍PBW・ambient CY・中心商族 | 各古典楕円型点の有限型開近傍。中心元の分母はtop係数だけに依存。任意非被約基底変更でも平坦・中心元正則 | `lem:elliptic-universal-lower-pbw`, `thm:elliptic-finite-central-family` |
| 上記次数2族は全nで稠密開の古典Poisson対を半古典極限に持つ | lower係数へn−1個の中央変数の斉次多項式を代入。全nc点のatlasではない | `cor:elliptic-general-dimension`, `prop:elliptic-semiclassical-coverage` |
| 次数2の一般楕円型族の強Noether性、相対tails、有限compact生成元 | 各古典楕円型topの有限開近傍。二重対角線の解消・相対THCR・Keelerの定理・中心/filtered持上げにより任意noetherian基底変更で証明 | `thm:elliptic-relative-thcr`, `cor:elliptic-strong-noetherian`, `thm:elliptic-relative-tails` |
| 次数2一般楕円型族の積代数 `Bᵒᵖ⊗B` の左右Noether性 | 二重切断環の評価イデアルと相対Fujita消滅、二つの中央正則元、filtered持上げから証明。任意noetherian基底変更 | `lem:elliptic-bisection-noetherian`, `cor:elliptic-product-noetherian` |
| 両次数の分離型族と一般楕円型族は、滑らかな可換点の有限開近傍でsmooth proper | 全n≥2。有限部分対角解消・相対Serre双対・HH¹(X)=0を使う。全有限hへの主張ではなく、具体的な開条件の計算も未了 | `lem:serre-pseudoperfect-to-perfect`, `thm:finite-family-smooth-open` |
| 上記開近傍を縮めれば実際の重み付き超曲面型nc del Pezzo族、幾何学的coherent次元はn | 反標準豊富性の開集合と交わらせる。任意の許されるnoetherian基底変更。非正則基底上の全Db(coh)と相対perfect圏の同一視はしない | `cor:finite-family-ncdp-open` |
| 次数1の一般楕円型top・任意lower係数の普遍PBW・ambient CY・正則中心商 | Stephensonの分類から `Δ(1+αh⁴)(5+αh⁴)≠0` の有限AS開を具体化。中心は次数9以下・23未知数、追加分母はtopだけに依存。任意基底変更・全nの中央係数代入を許す | `lem:degree-one-elliptic-top-as-open`, `thm:degree-one-finite-central-family`, `cor:degree-one-elliptic-general-dimension` |
| 次数1一般楕円型の相対THCR、強・積Noether性、相対tails・Serre・有限窓 | 次数1線束の曲線表示は階数6の有限忠実平坦被覆上。Noether性は元の最高次開集合へ降下。全lower・全n・任意noetherian係数変更 | `thm:degree-one-relative-thcr`, `cor:degree-one-product-noetherian`, `thm:degree-one-relative-tails` |
| 両次数の全独立Poisson方向を含む有限型ambient族 | 全可換係数の零切断を含む明示的な有限主開で普遍的に次数別平坦。d1は `(1+A₄(D))(5+A₄(D))≠0`、d2は `g₂=det(1+4T)≠0`。活性binary quarticでは `g₂=1−16Ih⁴+128Jh⁶`。特異な最高次式も許す | `thm:simultaneous-degree-one-ambient`, `thm:simultaneous-poisson-ambient` |
| 上の同時ambient族の一次厚化における全Poisson方向の中心商 | 古典方程式の対称化が中心かつ普遍正則。全有限基底への持上げとは区別 | `prop:simultaneous-first-order-center` |
| 同じambient族の内部次数4・6の中心元と普遍正則な有限中心商 | 全可換係数・全方向の零切断を含むGL不変な有限主開。追加分母は存在証明。任意非被約基底変更後も正則・次数別有限局所自由 | `thm:simultaneous-degree-two-central-family`, `thm:simultaneous-degree-one-central-family` |
| 次数1の普遍4次中心jetと全高次の貼合せ | 全係数有理式の3交換子をmod h⁶で厳密検証。H¹(Sym⁶K(m))=0 (m≥5)と局所中心から全高次を構成。jetだけを全中心公式としない | `lem:degree-one-fourth-center-jet`, `lem:degree-one-center-high-cohomology` |
| 同じ有限中心商族が全framed Abel Artin変形を実現 | 滑らかな可換点の横断sliceに制限。DDL Proposition 4.4、初交換子、全形式環の自己同型を比較。全方向族の有限基底上のtailsとは別 | `thm:simultaneous-central-all-artin` |
| 全topの相対THCRと強・積Noether性 | d1は階数2被覆で節点・尖点を含む整なGorenstein曲線。d2は可約・非被約曲線を含む有限平坦二重被覆。全topの零切断を含む有限開、全lower・中央多項式係数を許す | `thm:degree-one-all-top-thcr`, `thm:degree-one-all-top-noether`, `thm:degree-two-all-top-thcr`, `cor:degree-two-all-top-strong-product` |
| 全方向族の強・積Noether性 | 全可換係数の零切断を含む不変有限主開。任意Noether基底変更。次数別Krull交叉と完成＋頂点外の忠実平坦被覆を使い、方向解消を平坦と仮定しない | `lem:graded-jacobson-noether`, `prop:noether-completion-punctured-gluing`, `thm:simultaneous-strong-product-noether` |
| 同じ全方向ambientの相対CY | Noether包絡上の有限対角解消、次数零Homの基底変更、最低次数線束と左右作用の比較。零切断を含む有限主開で無捩れ、任意非被約基底変更 | `lem:graded-fiberwise-projective`, `thm:simultaneous-relative-cy` |
| 全方向中心商の相対tails・Serre・有限compact窓 | 飽和性・ACM・χ・全シフト豊富性・proper性。Serreは `(−(n−1))[n]`、窓の長さはd1でn+5、d2でn+3。任意Noether基底変更 | `lem:simultaneous-finite-window`, `thm:simultaneous-relative-tails` |
| 全方向族は滑らかな全可換零切断の有限開近傍で実際のnc del Pezzo族 | 全n≥2。積の対角の有限部分解消とSerre、HH¹(X)=0、反標準豊富性。任意Noether基底変更後にsmooth proper、幾何学的coherent次元n | `thm:simultaneous-smooth-ncdp-open` |
| 一つのhを持つ中心商族は可換点でsmooth atlasにならない | Poisson Kodaira–Spencer像は高々1次元、全変形の通常の可換変形による接空間商はnまたはbinom(n+1,2)次元 | `prop:one-parameter-atlas-obstruction` |

一般原理のLowen–Van den Bergh・Lowen・De Deken–Lowen・Yekutieli・Kontsevichと、入力となるPoisson構造定理は既知・既存の入力である。曲面の接空間次元10・9も先行研究で既知。一般nの適用・復元・降下の新規性について包括的な優先権確認は未了。

### 二次零曲面の実モジュライと四次計算の現在位置

`thm:ku-null-coarse-nodal-curve` により、二次零方向を持つ曲面の実粗モジュライは古典アフィン粗空間内の閉な整曲線で、特異点は短い例の節点一つだけである。正規化は種数9の射影曲線から `prop:ku-null-thirteen-punctures` の13点を除く開集合。節点の二原像は `[0:(−3540±360√−222)/77:1]`、二点を貼り合わせた完備化は算術種数10となる。C=0の次数23・15点支持と、実モジュライで残すr=0二点を区別する。

四次値束は短い点の有効μ3と三つの有効μ2点で非自明な指標を持ち、粗空間へそのまま降下しない。一方、四次零部分の粗スキームは節点を避ける有限有効Cartier因子である。短い点のsplit nodeでは粗押下げ加群はA⊕B^5（BはAの正規化）となる。新しいNC四次値・零因子の支持と位数は未決定。MF窓の同定と、実軌道積の計算を分けて進める。

## D. 未解決の核心と次の一手

**価値を最大化するための優先軸：真の非幾何的残余境界と臨界弧のAbel充填。** 一般点認識、full幾何的Abel部分の分類と全M内の開性、任意許容族での幾何ファイバー判定を得た。さらにW⊊𝓤とΘ・shadowの非延長が分かったため、選んだ比較開の境界と、残余圏そのものが非幾何的となる境界を分けて研究する。cohomologyの振幅を個別に分類する旧主線はKoszul・cuspによる認識で解決し、全次数の層認識を補助定理として保持する。次に解くべきことは、非幾何的残余圏を持つ実Abel対象の存在と特殊化の仕組みである。IVの四次零集合と先行研究比較を並行する。

**最初の具体的課題：実η係数による有限候補の選択。** `kuznetsov_gluing_cubic.tex` の実Serre cone・Yoneda積、`thm:ku-cubic-node-exponent-two-or-three`、`thm:ku-cubic-cusp-twelve-modules` から再開する。最小9×2行列の残るη成分、とくに(A^(2))⁰→B₂⊗Wを求める。I/mI上の節点の二方向・尖点の一方向の階数二を検査すればJ=I²を判定できる。節点ではr=2または3の選択を与え、行空間の二つの初期係数からmoduleの二型を選ぶ。尖点では追加実行をM=IR²/P₃へ移し、Bertini固有部分U,Vのc進最小位数r,sを求める。r≤4、s≤2なので有限個の係数で足り、この二整数が十二表示とd=min{2r,2s+1,4}を同時に決める。Fitting idealだけではmoduleの選択は決まらない。I/mI方向を通常の接方向と混同せず、fiber次元や抽象許容模型から実行列を推測しない。

**臨界弧の充填とSerre比較。** `kuznetsov_gluing_valuative.tex` から再開し、固定Xの節点または尖点へ向かう具体的な弧の一般Abel対象について、別のlatticeを許した許容充填を構成するか、その不存在を証明する。点貼合せのsmooth proper dg充填は存在するが、三次負ExtによりそのO標識付きAbel実現は不可能である。別充填があれば特殊残余圏は非幾何的となる。追加の比較dg関手Fと実Serre可換同型を持つ場合にはv(λ)≥bであり、generic traceを保存するSerre比較は延長できない。第四軌道の実積T₃⊗W↪T₄とlength T₄≥2(a+b)+2を出発点に、残る評価射を計算して最大torsion指数c₄がbを超えるか、第五以降で消去指数が非有界となるかを調べる。torsionの長さ・因子数の増大だけから最大指数の増大を推論しない。ただしFやSerre比較の存在、torsion除去格子との一致、全Mの対角のproper性は仮定しない。blow-upによるB₃の局所自由化や、既存Wから欠落する幾何的Abel点を、非幾何的充填の構成と扱わない。

**比較射の極境界。** `prop:ku-affine-extension-polar-boundary` とIV `cor:ku-shadow-polar-boundary` から再開する。最大のaffine値正則域は極因子の台の補集合と分かったので、固定Xの点chartの有理粗座標を求め、極の支持・位数を計算する。粗Θでは全X・全smooth反標準member、粗shadowでは稠密開S₁°の全X・全memberとの交叉が制約になる。全体の極因子を非平坦に引き戻して固定Xの極と同定せず、各制限の有理関数から定義する。粗射の最大定義域をstack値比較やétale性の最大領域とは扱わない。

**大域核の到達点と次の境界。** `cor:ku-admissible-global-kernel` は、局所幾何化済み許容Abel族に対し基底のnormal性を要求せず大域核を与える。整数障害は `prop:ku-unobstructed-object-integer-obstruction`、スカラー障害は自己Euler−1の正規化determinantで消える。この結論は層認識や数値原始性に依存しない。`cor:ku-fibrewise-geometric-abel` により、任意の許容族で全幾何ファイバーが幾何的ならこの結果を適用できる。一般のsmooth proper圏族では `ex:ku-perfect-object-nonzero-integer-obstruction` の実例がa≠0を示すため、perfect性や数値条件だけへの一般化はできない。残る構造課題は非幾何的残余境界での比較核の延長障害、moving parity核・基底線束・μ₂のcoherenceである。

**先行研究との優先比較。** Bertiniの実公式 `S_K³≃β*[5]` はElagin–Schneider–Shinder, Lemma 3.17に既知であり、Kuznetsov–Perryの残余Serre公式とLin–Rampazzo–Zhang, Proposition 4.1を適用範囲込みで参照する。Elaginの2026-11-12の講演告知にはShinderとの共同研究によるsmall-degree del Pezzo部分圏の自己同値群計算がある。正確な次数、群、定理文と証明を確認することを優先し、全自己同値群・相対全核・点付きstackの包括的新規性は確定しない。Lin–Zhang arXiv:2611.05915v1のTheorem 2.2・Remark 2.3・Proposition 2.4の本文を確認した。幾何KSが全HH²へ全射する既知の核持上げ原理を明示し、IIのrotation固定部分・非可換source・framed一意性の主張を区別する。一次資料と未確認範囲は [文献ノート](research/literature.md) を正本とする。

動く族のsection復元の正本は `kuznetsov_gluing_moving_abel_geometry.tex` と `kuznetsov_gluing_moving_abel.tex` である。固定Xの相対証明のうち一般係数だけを使う論証に対し、曲面が動く場合の入力を検証した。基点近傍はIIの実Abel atlasから作り、全Artin実現やheartの開性から代数化を推論しない。一般基底でのperfect性はtails内の像とMorita核に関するもので、graded section加群自体や全coherent対象には要求しない。

`kuznetsov_gluing_root_hearts.tex` の実例は、Q nefからその指定heartの反標準豊富性を導く方針を阻む。`det(Li*M)=O_E(c₁M)⊗q^(χ−rk)` から、非torsionのq=O_E(e₇−e₈)で根層のχは−1となり、σ周期性と七対象生成は矛盾しない。新しいsection heartに移した際のcohomological次数を追う必要があり、元のheartにおけるχ=-1から豊富なheartの不存在は導かれない。数値的root共鳴から一般の有効性やAbel非実現を推論せず、線束twistによる構造対象の変更を追う。固定ファイバーの強Noether性・U₀上の有限表示・相対Noether性は別の状態である。三次層のFitt₇はZの真の厚みを与えるため、二次積が復元するZそのものとも区別する。

**全体への拡張で残る範囲。** 動く次数一曲面族の全相対核、full幾何的Abel開の分類と開性・ファイバー判定、全体でのcompanionと任意の局所Noetherスキーム上の族の大域核、選んだWの真の包含を得た。未解決なのは、𝓤が全Mを覆うか、非幾何的残余圏を持つ許容対象や臨界弧の充填が存在するか、全モジュライの代数性・成分数である。一般の局所幾何的dg族に現れる障害対の範囲とmoving parity核比較も残る。全核分類の合成coherenceはTの整数冪とcanonical束の自然性から得ており、T³とBertiniの相対比較を仮定しない。

全滑らかな次数1の二次零incidenceが一つの幾何的成分であり、その稠密開で標識付き同時固定環の長さが5であることまで決定した。局所分枝の大域的なつながり、種数9の明示的正規化、種数40の三重被覆、二次階数低下の不存在まで解決した。実粗曲線は唯一の節点を持つ閉アフィン曲線で、正規化は種数9曲線から13点を除く開集合と決定した。四次障害に関する課題は、安定化群の同変格子を保って四次商障害を評価し、粗曲線上の有限有効Cartier零因子と、その点での高次固定環を決定することである。対称性を保つ族は一軌道なので、その族だけを増やしても新しいモジュライは得られない。全nのFermat厳密環、曲面の全係数二次式、d1三様体のnc-cubic Torelliによる非同値は既存の入力として保持する。高次元一般係数、大域降下は別の未解決課題である。

両次数の一般次数5・4と一般モノドロミーS₅・S₄は、全lower、規格化中心torsor、全同値商を経た結果である。有限族のCasimir係数に余分な分枝があっても全同値群oidで同一視される。次数1のy正規化と全座標商の比較も完了し、係数次数だけからの推測ではない。自由語中心証明書、逆式、S₃同変性、Sylvester判別式と有限体Bézout証明書を再現資産として保持する。

0. **並行する分類課題：種数9曲線上の四次商障害。** `kuznetsov_null_curve.tex` の実粗曲線・13点境界と `kuznetsov_null_higher.tex` の同変四次障害から再開する。全零方向対の階数は2なので、二次階数低下の探索は完了した。正規化の三式、導手(K₂,T₃)、正則微分9基底を使い、二次像全体による商への四次切断の係数を求める。c=1切片は種数40の被覆であり、商の種数9と混同しない。最初の比較点はtrace零の5軌道（短い冪零型、追加の有理半単純型、c=0の3軌道）とr=0の2軌道である。既知の非零開以外の同型類は有限だが、零点数・消滅位数・全点非消滅は未決定。四次像が零なら六次以降と非定数形式固定曲線の有無を調べる。弱三次曲面上の(3,3)模型はこの係数曲線の古典幾何であり、nc-cubicの圏同値を自動的に与えない。

   **内在的な有限入力。** `prop:ku-point-serre-cone` と `cor:ku-point-six-object-orbit` は、貼合せ圏のSerre関手をevaluation coneで構成し、関係次数6までを六対象 `S_Ku^r N_p`（0≤r≤5）のdg Hom・合成とSerre作用へ還元する。基点での全Hom cohomologyは例外対象も含め113次元であり、単純な内部shiftのorbitのHilbert関数は実反標準環と異なる。次はこの有限入力の合成と高次演算を実装する。点chartの幾何Poisson一次項と楕円対数には三次補正がなく、Hesse余核線束は−3qとなるが、AKOの左直交から右Kuへの標識・尺度比較は未完成。cohomology次元だけを実dg模型や積へ読み替えない。

   **四次公式を得るための条件。** `prop:ku-fourth-polynomial-space` により多項式候補は八代表元・二Jacobian関係で六次元、指定した巡回族 `A=αx⁴,B=βx⁶+γu⁶,D=∂x` の較正後は五次元となる。`thm:ku-fourth-three-point-calibration` により三つのμ4点の実値を合わせればこの五次元を一意に決定できる。短い例の較正を加えた四次元核から各μ4点の三成分への評価は全射で、一例の実値から一般式を推測する方法は不十分である。実四次差の全係数への多項式延長は未証明。この点を解決してから三点較正を普遍公式へ移す。法269の一つの実値と共役三点の非消滅は得たが、三点の標数0での三成分の閉式は未決定である。

   **確定したμ4三点と再現入力。** `ku_mu4_blowdown_p269_quadratic.json` はt=220、k=F₂₆₉[w]/(w²−2)で36例外曲線・八点・生成元・Qを固定する。`verify_kuznetsov_orbit_higher.py` により全鎖検査とh²正規化を伴う関係次数6の五段jetを再生成した。`ku_mu4_degree_one_fourth_p269_quadratic.json` の核を `verify_kuznetsov_mu4_fourth.py` が独立に検査し、障害の三成分(166,45,134)、正指標の拡大minor229を得る。三次類を消す前でも完全二次像の商で真の四次障害が求まるため、有限体での三次消滅を標数0へ仮定せずに持ち上げられる。既約P₃の共役により三点すべて長さ5であり、これらは四次零因子の探索対象から除く。全orbit再生成・保存核の独立検算・算術的証明を別状態として扱う。

   **検算の入口。** 四次障害と点模型には、`verify_kuznetsov_null_coarse.py`（唯一の節点）、`verify_kuznetsov_null_open_curve.py`（正規化・13点境界・C≠0の滑らかさ）、`verify_kuznetsov_null_symmetry.py`（μ4制約と追加共変式）、`verify_kuznetsov_point_window.py`（MF(2)と点窓）を用いる。既存の幾何入力では、`verify_kuznetsov_null_curve.py` が七次式・絶対既約性・六節点・正規化・導手・三次曲面模型を、`verify_kuznetsov_null_cover.py` がKummer関数の十単純零点と六極・15分岐点・種数40を、`verify_kuznetsov_null_rank.py` がQQ上の飽和指数7と追加有理軌道の階数を検査する。 `verify_kuznetsov_null_global.py` がresultant・有限性恒等式・法71証明書・subresultant・trace零の追加有理例を、`verify_kuznetsov_null_boundary.py` が補集合11軌道・滑らかさ・横断性・二次階数を検査する。`verify_kuznetsov_null_node.py` が全12式、全次数のgaugeと消去、節点二次形式、μ₆商、代数分枝のJacobianを有理数で再生成する。四次非零の入力は `verify_kuznetsov_short_fourth.py`、幾何入力は `verify_kuznetsov_short_blowdown.py`、全orbitは `verify_kuznetsov_orbit_higher.py --normalize-h2`。多項式候補・点校正checkerは実NC四次値を計算せず、μ4実orbitと別に扱う。三次の有限体での零を未補正rayの標数0での零としない。短い例には既存のp倍横方向補正を含む証明を保持し、完全二次像で割るμ4の判定には三次残差を許す新補題を使う。

   **研究間の関係。** nc-cubic v95の三重積・古典Torelliはd1三様体の無標識非同値の入力として保持する。今回の曲面の四次非消滅は独立のAKO計算であり、三様体Torelliから導いていない。大域stack降下と全nのTorelliは別に解決する。

1. **具体的な開像と境界全体。** 有限正規化Zと最大有限locus N\ν(B)、次数1の全零切断上の欠落四枚、次数2の各零点上の欠落分岐点は得た。次は正規化上で中心分母・smooth proper開・Casimir Jacobianの消滅条件を比較し、選んだ構成近傍M^ncの像とB全体を同定する。次数1の明示的monic五次式と正則I,J,αを具体的な着手点とする。境界自身の形式完備化を四つの形式近傍と同一視せず、係数判別式だけで全境界を決めない。
2. **次数2の零切断上の局所模型。** 接線因子Hに沿う符号分岐は証明済みだが、高余次元の零切断上の分岐指数、全ファイバーの長さ、欠落点の個数、正規化の平坦性は未決定である。最高活性逆写像の1+3型を出発点に、全lower係数の復元行列と全座標商を含む整閉包・付値を計算する。最高活性部分の模型を全モジュライの局所模型とするには追加の証明が必要である。
3. **全域被覆と残る成分。** Iの構成開𝔘と次数1曲面のfull幾何的部分𝓤はともに全M内の開である。W⊊𝓤は証明したが、𝓤の外のM対象の存在は未証明である。反標準環・許容豊富列・臨界特殊化を使い、その存在と全域被覆を調べる。全可換locusが構成開に入ることと、可換locusに接しない成分の不存在は別である。中心超曲面表示の存在条件、他のHilbert一定な族、全Mの代数性・成分数を段階的に判定する。
4. **特殊自己同型と粗空間の特異層。** IのM^ncの正規CM性・quasi-affine性、粗shadowの厳密な平坦点集合、可換点の局所模型T/Aut(X)は得た。IIIのfull粗空間M_geomは非quasi-affineであり、同じ空間とは扱わない。次は特殊可換模型のAut(X)作用とR_X^Aut(X)を計算する。粗空間のGorenstein性・terminal性、非被約になり得る粗ファイバー、定義された範囲でのshadowの幾何学的ファイバーの既約性は、それぞれ追加の問題である。
5. **境界と明示条件。** 零切断を含む開近傍ではH=Eである。その外側の中心増大層で追加同値があるか、smooth proper性や全点Artin比較がどこまで延長するかを調べる。中心行列・分母・Noether開・CY線束・smoothness・Casimir Jacobian・Hochschild階数の非消滅条件を具体化する。全次数の中心条件を一つの有限開条件へ置き換えない。
6. **公表範囲と先行研究。** 点gluingの実Abel開・全点のMorita変形・動く全核と点付きstackの認識・companion降下・臨界点の負Ext障害を、全方向有限型nc族とPoisson比較との関係が分かる構造定理として整理する。一般の変形比較・Hochschild完全列・三角貼合せ・THCR・Fujita消滅・Noether降下・同型関手・トーラス商・Keel–Mori・slice・Zariski主定理は既知の原理である。Rainsのcompanion・貼合せ、Bondal–Orlovの体上の認識、種数一pencilの判別式と、本稿の相対・全Artin・低次軌道の結論を一次資料で比較し、包括的新規性は確認が完了するまで未確認とする。平坦点集合・Plücker解消・terminal性は固定commitのPoisson側の結果を移送している。多項式Veroneseの持上げにはAMU2025の先行結果を明示し、相対非可換復元との差を説明する。Keelerのmultiple divisors論文の本文と一般基底への仮定は引き続き確認が必要。

## E. 依存・再開・検証

- 幾何的dg locusの開性：II `kuznetsov_geometric_locus.tex`。d=1,2の相対smooth proper族を対象とし、有限型古典atlas上の全KS同型を全係数体へ移す。TVの混合perfect核空間、Ext²障害・HH¹剛性、scalar rigidificationのétale性、有限分離拡大への降下を使う。Jacobson性は有限型普遍基底でだけ用いる。一般M族の相対対角compact性をこの定理の帰結に含めない。
- 全幾何的Abel部分の開性・全Artin群oid・ファイバー判定：III `kuznetsov_gluing_geometric_boundary.tex`。`lem:ku-admissible-artin-morita` はIのHom基底変更と七軌道還元生成から特殊ファイバーをMorita同定し、`lem:dg-compact-nilpotent-lift` を対角へ適用する。全係数体Artin比較とIのaffine有限表示な混合同値層から `thm:ku-geometric-abel-open` を得る。`cor:ku-fibrewise-geometric-abel` が任意M族での実相対核の存在を保証する。先に全Mを代数スタックとは仮定しない。
- 全粗空間・アフィン化・極境界：III `kuznetsov_gluing_geometric_boundary.tex`。固定Xから粗空間へのfinite射とproper楕円曲線が非準アフィン性とWの真の包含を与える。`thm:ku-geometric-relative-affinization` はStacks Tags 0337・0E9I・0E0Lの深さ公式・Hartogs・普遍的なf_*Oを用い、任意locally Noetherian基底でρ_*O=Oを証明する。`cor:ku-geometric-coarse-affinization` は古典粗空間をアフィン化と認識し、`prop:ku-affine-extension-polar-boundary` は正規性と有限生成系から粗射の最大正則域・各固定Xの全smooth反標準Eとの極の交叉を得る。IV `kuznetsov_shadow_global_obstruction.tex` は全方向非零二次差と有限群商の非定数弧を使い、Fermatを含む稠密開S₁°の全X・全Eへ粗shadowの極境界を拡張する。粗商での先頭次数の増加、粗空間や極因子の非平坦基底変更、高次直像は別に扱う。
- 三次層・局所型・blow-up・trace障害：III `kuznetsov_gluing_cubic.tex` は実δの非scalar性、bI−aMと非被約R/I_Z上の重なりから相対Fitt₈=I_Z・Fitt₇⊆I_Z²を与える。節点の二枝とBertini同変性、実回転核から残る第三行によってr∈{2,3}と四つのcompleted module候補を得る。尖点では非被約導手代数C[z]/z⁴、実δと補助第三行、実minorの関係から五つのJ_d、長さ6+dを得る。さらに全R上の同変最小化からM=IR²/P₃の固有部分加群をc^rU⊕c^sVと分類し、選んだ実係数に関する十二表示と二重双対欠損長4+r+sを得る。全長は36+2k+Σd_p≤60。第一blow-up後の有限Δ、二指数差、balanced四条件とNash transformは三次層の局所自由化として扱う。`kuznetsov_gluing_valuative.tex` は動く曲面族の第一指数a=v(p*I_Z(X_R/R))を保持し、固定Xでは全弧のa≤b≤2aを証明する。第四軌道では二添字の実再帰、rank 3のH₁,₂、実積のkernelを使いh⁻¹≥6、DVR上のT₃⊗W↪T₄、length T₄≥2(a+b)+2を得る。`prop:ku-critical-serre-trace-order` は比較dg関手と実Serre可換同型を仮定し、perfect pairingからv(λ)≥bを証明する。任意充填の存在・不存在、第四以降の最大指数の厳密増大・非有界性は未解決。一般基底のH⁻¹消滅、非平坦基底変更とblow-up・torsion除去の可換性、Morita同値は無条件に主張しない。次は実η係数と尖点のc進最小位数r,sにより実際の候補を選ぶ。
- 通常Kuの全次元復元：BFK Theorem 5.39の一般sector公式とそのKoszul証明、Orlov Theorem 2.5とCăldăraru–Tuのdg比較、Tu (1986)のweighted residue・socle完全対、Calaque–Rossi–Van den Bergh Theorem 1.4のcap互換を使用。固定部分・幾何KS・実比較核の証明は `kuznetsov_rotation_deformations.tex`、full block降下・étale代数化は `kuznetsov_standard_relative.tex`。n=3以外でもHH³が消えるとは仮定しない。
- 曲面の全係数二次公式：AKO Theorem 2.5の任意の相異なる点での強例外列と、Dolgachevの確認したオンライン稿Lemma 8.3.1・式(8.13)の反標準消滅を使う。三点共線配置による一般判別式の支配、有限perfectな軌道格子、有限型spreadによる比較、Jacobian像の飽和性は `kuznetsov_shadow_polynomial_extension.tex` に証明を置く。
- 次数1の係数較正：`kuznetsov_orbit_reduction.tex` の単元消去と有理較正。`verify_kuznetsov_orbit_shadow.py` が実積から関係を再生成し、`verify_kuznetsov_shadow_certificate.py` が保存証明書を独立な有理行消去で検査する。QQの全鎖word再展開を省いた範囲と有限体全鎖検査との区別は `docs/reproduction.md` に記す。
- 次数2Fermatの全次元固定環：`kuznetsov_fermat_plucker.tex` のサイクル・三角形消滅、有限群指標、Nakayamaを使う。全Hilbert関数は `kuznetsov_plucker_hilbert.tex`。最高ウェイト生成はBedratyuk (2009), Theorem 3と(2011), pp.91–93の既知入力。`verify_kuznetsov_plucker_hilbert.py` は既存の全関係消去を使いN=3,…,7をQQで照合し、二次transvectantでも五種の表現分解を確認する。全Nの証明・有限計算・包括的新規性確認を区別する。
- 全点の通常Morita変形：`kuznetsov_gluing_deformations.tex`。三角対角からのHH完全三角、例外対象のExt¹/Ext²消滅、残余恒等核のHH¹剛性、全Artin古典復元、点開部分を順に用いる。通常の同型類関手とスカラー2自己同型を区別する。
- 点開部分保存同値：`kuznetsov_gluing_point_equivalences.tex`。基点でのcross-Homから基底線束を回収し、全導来圏へ同値を延ばす。相対反標準section復元とHH⁰=O_Tによって本質的全射・充満忠実を証明する。Bondal–Orlov Theorem 3.1は体上の先行結果であり、一般基底の主張をその引用だけで代用しない。
- 残余Euler格子と点数値類：`kuznetsov_gluing_numerical_actions.tex`。IIのfull exceptional列とPicard markingから整数K₀を同定し、Riemann–Rochと交代radicalで全Euler等長群W(E₈)×C₆を求める。DolgachevのCorollary 8.1.17、Lemma 8.2.6、Corollary 8.2.16が既知入力。変換行列のdet、E₈ Gram、2×2のT・Serre行列と六軌道を厳密整数で補助照合したが、一般証明・独立AI点検・形式証明器を区別する。
- rotation chartと全自己同値：`kuznetsov_gluing_rotation_charts.tex` と `kuznetsov_gluing_full_autoequivalences.tex`。Bertini公式はESS Lemma 3.17、KP Corollary 5.3、LRZ Proposition 4.1の既知入力。全群分類にはKO Propositions 2.9–2.10とIIの `prop:surface-ku-tilting` を追加し、8本の曲線・2本の直線束の像と代数作用を認識する。固定Xの複素関手の自然同型類を扱う。全相対groupoidは `kuznetsov_gluing_relative_autoequivalences.tex` でTVの代数性・HH¹剛性と実標準核から認識する。全nc降下は含めない。非点対象と非分離性は `kuznetsov_gluing_nonpoint_models.tex` に証明する。
- 動く曲面の全核・点付きstack：`kuznetsov_gluing_moving_equivalences.tex`。`lem:ku-cross-surface-normal-form` の二曲面間KO・tilting認識、`lem:ku-proper-point-opens` のproper開の一致locus、TVの混合核モジュライ、`prop:ku-moving-equivalence-rigidification` の有限型普遍基底上の局所有限型核空間の全C閉点被覆を順に読む。一般Sは有限型表示と任意基底変更で扱い、S自身のJacobson性やIsomの平坦性を仮定しない。全核の線束・2射・pentagonは `thm:ku-moving-full-equivalences`、O標識による消去と普遍点付きstackは `thm:ku-moving-point-gluing-groupoid` と `cor:ku-moving-pointed-gluing-stack`。非qc基底でperfectは局所的な意味である。
- 局所幾何化済み次数一companionの降下：同節の `thm:ku-degree-one-companion-descent`。IIの `thm:surface-ku-etale-companion` が与える実際の局所核の重なりから古典Isomを取り出し、Stacks Tag 0D40の偏極proper族の降下を使う。U^geom_{2,1}→D_{2,1}と零切断上の恒等性を証明した。比較核の存在は `thm:ku-global-kernel-obstruction` のa=b=0で判定し、大域対象による消滅条件は `thm:ku-global-object-gerbe-bound` に置く。自己Euler数による強化は `thm:ku-global-object-euler-gerbe-bound`、対象モジュライによる整数消滅は `prop:ku-unobstructed-object-integer-obstruction`、全locally Noetherian基底の実Abel族の核存在は `cor:ku-admissible-global-kernel` に置く。二次・三次有限認識とfull幾何的Abel部分の分類は `kuznetsov_gluing_zero_pencil.tex`、全M内の開性・ファイバー判定・既存Wとの関係は `kuznetsov_gluing_geometric_boundary.tex` に置く。次は非幾何的残余境界と臨界弧の許容充填へ進む。原稿証明・主要論点の独立AI点検・一次確認を、新たな計算・形式証明・包括的新規性確認と区別する。
- 動く古典曲面の相対点族：`kuznetsov_gluing_relative.tex`。任意スキーム基底のToën–Vaquié対象モジュライ、Altman–Kleiman相対Abel同型を使う。det V≅z*L、正規化N^can、evaluation・随伴・Cartier三角による右射影、全古典Isomへの自然性を保持する。
- 点gluingと実Abel族：`kuznetsov_gluing_abel_blowdown.tex` の開埋込み・相対Abel縮約から、`kuznetsov_gluing_nc_chart.tex` の全X上の三角族・共通étale chart・基点近傍の実Abel降下へ進む。一般gluingはOrlov Proposition 3.8・Theorem 3.25、heart制限からのcoherentな導来延長はMattis–Weiß Proposition A.2が既知入力である。反標準生成系からのaisle認識は本文で直接証明する。非臨界開全体への復元は下記の相対section定理による。点模型の商と動く点付きstackは上記で認識した。局所幾何化済み次数一companionの降下と大域比較核の存在判定を、未解決の全nc局所幾何化・実障害類の範囲と区別する。非正則基底上で全coherent対象をcompactとしない。
- Abel実現の臨界境界と全次数判定：`kuznetsov_gluing_boundary.tex` は二次積のscheme構造、`kuznetsov_gluing_cubic.tex` は三次の実Serre cone・Yoneda積と全cohomology、`kuznetsov_gluing_noncritical.tex` はRains heartとの比較・全正次数ACM・各ファイバー環の左右強Noether性を扱う。Fittingの一般原理はStacks Tags 07Z8・07ZA、nef消滅と中央曲線商はRains (2025)の指定箇所、THCRの任意Noether係数での定理はKeeler (2003), Theorems 7.13–7.14を用いる。本文の証明と独立AI点検、一次本文の確認を行った。形式証明器・包括的新規性は未確認。三次の導来fiberと相対cohomology層、全次数集中と反標準豊富性を区別する。
- 非臨界点の有限生成データ：`kuznetsov_gluing_generation.tex` はg-local heartへの完全局所化と有限振幅の議論で七対象のInd compact生成・classical生成・strong生成を証明する。`kuznetsov_gluing_presentation.tex` は曲線評価kernel・右syzygy・正則中心拡大から生成≤3・関係≤8を得て、関係束の局所分裂によって任意基底変更へ移す。原稿の直接証明を独立AI点検した。有限表示だけから相対Noether性を結論しない。
- 非臨界点のsection復元：`kuznetsov_gluing_section_reconstruction.tex`、`kuznetsov_gluing_base_change.tex`、`kuznetsov_gluing_artin_section.tex`。右環はR=B(p)^op。体上のbalanced dualizing/χ入力、exact忘却随伴、有限冪零filtrationによる実Hom比較を分けて点検する。相対環のNoether性は `kuznetsov_gluing_relative_noether.tex` のactual restrictionと曲線商を使う。これらの体・一定族・Artinの証明を一般係数へ無条件に外挿しない。
- 動く非臨界族の相対復元：`kuznetsov_gluing_relative_cohomology.tex` はpro-Torとg局所化によるχ・cd上界・Serre消滅を証明する。`kuznetsov_gluing_relative_section.tex` は全幾何点とNoether剰余体検出による七生成、Hodge線付きCartier列での先行するtarget Hom perfect性、実unitによるtrace、finite-window Morita核と非平坦導来基底変更を証明し、許容Abel降下から `U_X^Ab=U₀` を得る。Keeler Proposition 7.2・Lemma 7.6・Theorems 7.13–7.14、Stacks Tags 0A1J・0E7D・07K7の仮定を確認した。固定Xの証明を入力にし、曲面も動く版では `kuznetsov_gluing_moving_abel_geometry.tex` と `kuznetsov_gluing_moving_abel.tex` が必要な実射・普遍基底・基点chartを検証する。古典companion降下と、大域比較核の二障害の判定は前掲の別定理である。
- 層認識と大域対象：`kuznetsov_gluing_nonpoint_models.tex` の単純非輪状rank一層分類・有限軌道判定・Vの全層locus認識と、`kuznetsov_gluing_kernel_obstruction.tex` の基点正規化determinant・自己Euler数・実Abel自己Ext・大域核の系を読む。Orlov・KO・Lieblichの既知入力と、今回追加したRR・torsion・実cocycleの論証を分ける。主要新証明は執筆者以外のAIとrootが点検した。形式証明・人間の通読・包括的新規性確認ではない。
- 指定heartの豊富性の障害：`kuznetsov_gluing_root_hearts.tex`。Rains Theorem 11.31の制限比較、§11.3 p.229の実根層、§12.2 p.241の線束twist、Proposition 14.18の数値変換を使う。O標識を保った行列式公式でχ符号を確定し、同一軌道の二中心から非豊富なheartを構成する。一般の数値共鳴・有効性・全Abel非実現を同一視しない。Rains Lemma 16.12の生成次数二は2-torsion translationの場合の本稿の直接計算と照合が残るため、入力から外す。
- 短い零方向の高次障害：`kuznetsov_null_higher.tex` の一般正規形・Λ、`kuznetsov_short_blowdown.tex` の入力・良い還元、`kuznetsov_short_fourth.tex` の正規化・実四次非消滅・長さ5。元の二次checkerと新しい実四次checkerの役割は別である。内在的な次の入力は `kuznetsov_intrinsic_point_gluing.tex`。
- 零曲線の正規化と内在性：`kuznetsov_null_curve.tex`。Singular 4.4.1の `sat_with_exp` による有理数体上の飽和計算をrank証明に使う。六節点と行列正規化はSymPyの厳密恒等式・Groebner計算、種数40はStacks Tag 0C1BのRiemann–Hurwitzによる。通常の正規化・随伴曲線・Hilbert–Burchは既知の原理であり、この具体的係数曲線の包括的新規性は未確認。
- 零incidenceの大域性：`kuznetsov_null_global.tex` のresultantと絶対既約性、補集合11軌道、局所完全交叉・被約性の証明を使う。一般の可換環論はStacks Tags 00SC・00SB・031R、有限体の既約性判定は本文にも証明を置く。包括的新規性は未確認。
- 零incidenceと相対化：`kuznetsov_null_incidence.tex` の明示的群slice・節点・二代数分枝・相対四次切断。有限型étale companionは局所chartで使い、古典stackへの大域降下を仮定しない。特異反標準曲線の点模型は `prop:ku-point-gluing-integral-fibres`、既知Abel対応はAltman–Kleiman Example 8.9(iii)。nc-cubicのmainは2026-11-30に固定入力v95と同一commitであることを照合した。
