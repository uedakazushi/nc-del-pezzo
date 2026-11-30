# 研究作業指示 — 次数1・2の非可換del Pezzo多様体

2026-11-30（JST） / v0.45

## 入口と対象

本共同研究の入口は [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa)。該当項目を確認し、本repoでは最初に `00_research_plan.md`、続いて `research/research_notes.md` と主原稿 `papers/nc-del-pezzo.tex`、`docs/reproduction.md` を読む。GitHub `uedakazushi/nc-del-pezzo` のmainを正本とする。

中心目標は、次数1・2の非可換del Pezzo n-foldを一般の n≥2 で扱い、構造対象Oだけを標識したモジュライ、Poissonモジュライとの比較、既約成分の構造を研究することである。基本偏極・豊富列・通常の次数付き表示は存在条件と選択データを区別し、射には全てのO保存完全Abel同値を入れる。

最優先目標は研究全体の価値の最大化である。数学的重要性、新規性、理解の深化、応用可能性、正確性、実現可能性に基づき、個別課題の順序を柔軟に選ぶ。古典companion・貼合せ・Poisson shadowを結ぶ構造定理を優先し、個別計算は一般構造の判別や未確認仮定の検証に結び付ける。次数1の点貼合せでは全点のMorita変形、臨界点のAbel非実現、非臨界点の全正次数ACM、各ファイバー環の強Noether性、生成次数3・関係次数8の相対表示、七軌道対象のstrong生成を得た。各固定複素点p∈U₀(C)では右section環R=B(p)^opからC_p≃Dᵇ(qgr_r R)とNoetherな豊富heartを復元した。Rainsの指定heartの非豊富性とこの別heartは両立する。固定点の任意Noether係数拡大と全通常Artin Morita変形の許容Abel実現、動くU₀族の普遍左右・積Noether性も得た。固定Xの動くU₀全体では、任意Noether基底の相対χ、有限コホモロジー次元、実section同値、heartとperfect核の降下を証明し、最大Abel実現開U_X^Ab=U₀を決定した。残余Euler格子の等長群W(E₈)×C₆、任意自己同値の点数値類の六軌道、回転とshiftによるchartの交叉とgerbe比較、標準部分群Γ_X≅Aut(X)×Zを証明した。Kuleshov–Orlovの例外対象分類とtilting代数の評価積により、固定した複素次数1曲面の全enhanced残余自己同値を一意なf_*T^mへ認識した。数値作用のkernelは偶数shift、O標識付き点貼合せの同値類はAut(X)の点軌道となる。任意の局所Noether基底上の全自己同値核も、TVの代数性とHH¹剛性により局所定数な(f,m)と基底線束Hへ認識した。群stackはunderline(Aut(X)×Z)×B G_m、O標識付き点模型のstackは[X/Aut(X)]、Abel部分は[U₀/Aut(X)]。曲面自体も動くsmooth properな次数一族の全核は、古典Isom・相対回転の局所定数な整数冪・基底線束と全自然同型に認識した。O標識付き局所点模型のstackは普遍点付き曲面stackとなり、実際の相対核で局所幾何化された残余圏の古典companionも大域降下する。特に次数一の幾何化済み開から古典stackへの射 `U^geom_{2,1}→D_{2,1}` を得た。動く非臨界族の相対section復元と最大Abel部分の決定、companion降下後の比較核の二障害による存在判定も得た。次は実際のnc族の点模型への所属認識と、許容Abel族に現れる障害類を調べる。全自己同値群に関するElagin–Shinderの最近の講演告知に対応する一次定理の確認も優先する。原稿の量や計算例の数を進展の基準にせず、証明の独立点検と一次文献の確認を公表可能性の条件とする。

`poisson-del-pezzo` の相対Jacobi錐と `nc-cubic-threefold` のO-marked Abel圏の枠組みを具体的な入力とする。輸入する結果は定理番号・ラベル・仮定・確認したcommitを記載する。関連repoの本文をここへ重複して移さず、必要な結果・証明・障害を本研究の論理に統合する。

## 数学的な区別

1. 全Abel Artin変形の同型類、framed 1群oid、未切断2群oid、大域的なfppf stack化、有限型代数スタックを区別する。形式環の既約性だけで全NCモジュライの成分数を決めない。
2. 固定Poisson構造の形式量子化、同変な相対量子化、有限パラメータでの代数化、全NC変形の被覆は別の主張である。形式級数にパラメータ1を代入しない。
3. 次数1の生成重みは (1^n,2,3)、関係次数6。次数2は (1^(n+1),2)、関係次数4。次数一生成を仮定しない。非零rank2構造の中心的な一次Casimirは両次数とも n−1 個である。
4. AS-Gorenstein index n−1 だけから、無捩れなSerre式や通常の反標準Veroneseを結論しない。Nakayama自己同型、相対基底線束、反標準列自体の豊富性とsection復元を確認する。
5. 定理の仮定・依存・証明箇所を明記し、証明済み・追加仮定付き・未証明・計算的観察を分ける。原稿の証明、今回の点検、実行した計算、形式証明、新規性確認は別の状態である。誤りは依存する主張・要約・方針・hubにも反映する。
6. 主張の優先権を推測しない。公表用原稿では一次資料の適用条件を確認し、既知の変形・量子化・復元定理と本研究固有の帰結を区別する。
7. 強Noether性、非可換積のNoether性、相対CY、tailsのSerre双対、smooth proper性を別の入力として確認する。方向解消のproper性を平坦降下と混同せず、ファイバーのNoether性だけから全基底の性質を推論しない。全方向族の有限開上の結果と、全パラメータ・全モジュライの被覆を区別する。
8. 全同値層のaffine有限表示・quasi-finite unramified性、幾何学的自己同値群の有限性、群oidのsourceの滑らかさ、有限型atlasを区別する。n≥3でも通常Bの全同値認識は零切断全体を含む一つの開近傍で成立する。その証明では固定低次数中心条件を非零部分だけに課し、零切断にはHH¹による矢の開性を使う。全中心最小性を仮定しない。
9. 全可換零切断を含むfullな有限型DM部分問題Uの構成、全モジュライM内の開性、全対象の被覆を区別する。Uの構成にはweighted-linear認識とCasimir Jacobianによるsource持上げを使う。開性には全非可換点のAbel Hochschild比較・二次Plücker障害のBockstein階数・方向解消による一様化、および任意M族間のaffine有限表示同値層を使う。全Mの代数性は仮定しない。d2・n≥3の可換部分にはPlücker特異性が残る。
10. 零切断近傍の有限対角には対称化中心の可換模型と古典Isomへの閉埋込みを使う。実際のPoisson構造は全同値に降下し、零切断を保つ縮小後にstabilizer preservingな表現可能étale射Θを与える。中心torsor・exact fullEq・全lower・同じ群の商により、全n≥2でδ_(n,1)=5、δ_(n,2)=4を証明した。一般モノドロミーはS₅・S₄である。次数1の源のy²-free形と終域のdepressionを区別し、元のCasimirパラメータの余分な分枝を数えない。次数2の全商の符号二次体にはnormalizerによるΔ因子が必要である。shの平坦性と粗射の平坦locus、atlas上のGorenstein・terminal性と粗空間の特異性は区別する。全Mの被覆・成分分類と包括的新規性は未解決である。
11. 有限正規化ZへのM^ncの開埋込みと、B=(Z\M^nc)_redによる最大有限locus N\ν(B)を区別する。次数1では全零切断上の五枚と実際の一枚・欠落四枚、正規化の形式五分裂を証明したが、境界自身の完成を四つの形式近傍とは扱わない。次数2では接線因子Hのord_H(Δ)=1と符号二次体の分岐から、全零切断の各点上にΩ¹_{Z/N}の茎が非零の欠落点を得た。最高活性部分の1+3型を全係数・全粗商の局所模型と同一視しない。具体的な開像・B全体、次数2の全ファイバーの長さ・局所模型は未解決である。粗零切断への基底変更をスタック零切断と同一視せず、有限正規化のスタックへの引戻しの正規性を無条件に仮定しない。証明は `papers/sections/finite_normalization_boundary.tex`。

12. 曲面のKuznetsov成分は `Ku=O^perp`。既知のHochschild公式、通常Artin同値類関手の古典的復元、étale局所幾何化、Torelli入力による粗射を区別する。巡回族で非零二次差Hess/8を証明し、`rho_Ku≠sh` と一般5・4点の残余圏の全相異を得た。Kuとshadowの同時固定交わりの二次有限決定性は標識付き形式変形についての主張で、Fermatの長さ4・8を粗ファイバー長や一般次数と混同しない。内在的対合の同変周期は全古典点で変形を検出するが、一般NC表示からの周期の二次計算は未了。曲面では一般節点での極消滅と多項式延長を証明し、全係数・全方向でd2はHess/8、d1はH₁である。有理数上の実AKO模型でδ₂=H₁かつR₁≠0を確認し、s=0を決定した。d1の短い滑らかな零方向は実際のδ₂の零方向であり、四次障害の非消滅により同時固定曲線へ延びない。同変周期は係数基底に対するrelative HP、Hodge filtration、Gauss–Manin接続と特殊ファイバーの標識を全て保持する。単なるj計算や任意の反標準楕円切断をKu不変量の証明に代えない。スカラー2自己同型、古典stackへの大域的持上げ、Morita同値の大域的貼合せを自動的に除かない。全nの通常blockの復元はrotation・weighted residue・実双加群の別証明による。曲面固有のtilting模型・大域Torelli・shadow二次式を高次元へ自動的に移さない。

13. Ku固定ファイバーのAKO行列正規形は、選択したblow-down・体積形式と標識の下で全通常Artin Abel変形を分類する。μ=C+h Hess(Q)の幾何学的Poisson接方向は6Qであり、通常の方向Qにはμ=C+(h/6)Hess(Q) mod h³を用いる。一次の規格化を高次Poisson shadow座標との一致に拡張しない。反標準一次部分B₁≅T_PZ_p、生成元のh²補正、全次数の有限tensor複体と積を証明した。相対解消と体上の大域次元3を区別し、逆双対化はAの包絡環に関する双対を使う。右加群のorbit積と進行順wordの連結は逆順になる。次数2cocycleの検算に加え、関係次数4・6まで実積と対称化核を有理数上で計算した。d1主較正のQQ検算は全鎖写像の巨大word再展開を省き、一般の単元消去証明、有限体の全鎖検査と、実積・核・Jacobian証明書のQQ検査を組み合わせる。これらと形式証明器の検証を区別する。

14. 古典正規化した生成元の任意liftの乗法表から、shadow二次類を22×23／21×22行列の核と三段のjet方程式で回収できる。恒等に還元する生成元変更での完全対称化共変性はmod h³で証明済み。古典的な非線型変更では積を再計算する。三次以上にも同じ不変性を仮定しない。実際のKu固定族の具体例の計算と、全係数・全方向の公式を区別する。両次数の多項式延長は実曲面判別式の一般節点DVRでの正則性と同値であり、相異なる3点共線配置の弱del Pezzo模型、有限perfectな軌道格子とJacobian像の飽和性で極消滅を証明した。weak特殊ファイバーのAbelheartやshadowの同時解消を仮定していない。d1の楕円pencil判別式の余分なresultant因子と曲面判別式を区別し、同時解消の根格子での正則持上げを必要な格子の正則性と同一視しない。d1候補H₁+sR₁の全sの幾何は保持するが、実際の係数はs=0である。二次の消滅を高次の同時固定変形の存在と扱わない。有限Poisson群の奇数周期によるR₁方向の不検出と、内在的Bertini周期の検出を区別する。

15. 全nの多重巡回族でのHessian二次差は、G=μ_m^(n−1)同変残余圏の相対filtered flat周期H¹(E)⊗I_m^(⊗(n−1))による別証明を持つ。全係数のHessian公式へ自動的に延ばさない。Fermatの同時固定環はd1全nで各D_i²を零とする長さ2^nの環、d2全nで `C[[p_ij]]/(I_(2,n+1),p_ij²)` と高次項まで決定した。d2のn=2,3,4,5の長さは8,35,161,716、n≥3の冪零指数はn+1、n=2は4である。全次元の環の表示に加え、`kuznetsov_plucker_hilbert.tex` で全多重次数のHilbert関数と長さの有限和を証明した。N=n+1≥6の最高次数次元はN(N²−4N+5)/2で、三角形イデアルの低次数socleにより非levelとなる。N=3,…,7の全関係QQ消去、五種の多重次数でのtransvectant検査、一般定理を区別する。完全socle分類・包括的新規性は未確認。これらは標識付き形式交わりの長さである。d1三様体での無標識Ku非同値には、nc-cubic固定v95の古典三重積Torelliと古典Isomの有限性を使い、一般複素ファイバーで結論する。全nのTorelliや相対Artin Torelliは主張しない。

16. d1の短い零方向例は二次イデアル `(ab,b²)` を持つが、実四次商障害は非零で、厳密固定環は `C[[a,b]]/(ab,b²,a⁴)`・長さ5である。法123001の実8点・尺度を固定したQ・全orbit mod h⁵・二次までの非可換正規化・指数gaugeから `−Λ(G₄)=30766≠0` を得た。良い還元で固定Q曲面へ持ち上げ、三次類のCU包含と原始性からp倍の横方向補正を加えて標数0へ移す。有限体で零となった三次項を無条件に標数0へ移さない。正規形の56×26接行列の核は実三次元群、23次minor5760、Jacobianの15次minorは−1/100。証明は `kuznetsov_short_blowdown.tex` と `kuznetsov_short_fourth.tex`。一例の非消滅から全零locusを分類せず、有理数上の四次閉式とも区別する。次数1のKu固定ファイバーの内在模型 `N_p=S_Ku⁻¹(I_p)[2]` と基点完成は `kuznetsov_intrinsic_point_gluing.tex` に置く。点層の8×8 MFの恒等式と、有限自由解消・Shamash周期化の次数を検算済み。標準MFの内部シフト(2)がN_pであると同定し、窓・mutation・rotationの規約は解決した。貼合せSerre coneと六対象へのorbit還元を証明した。113は全Hom cohomologyの次元であり、strict dg模型の大きさではない。点chartとHesse余核の対数比較を得たが、実MF合成と右KuへのPoisson尺度比較は未実装。Rains Theorem 4.30の既知のcompanion・貼合せと、本稿の全Artin比較・高次差を区別する。

17. 短い零方向を通る二次零incidenceの横断sliceは `Q[[S,T]]/(S²+222T²)`、Q(√−222)上に二つの代数分枝を持つ。この二つの形式枝は、大域的には一つの幾何的既約成分に属する。残余μ₆のμ₂核と有効μ₃作用を保持し、実数上の非定数形式弧の不存在をArtin変形の不存在と取り違えない。rank 2をscheme論的に課したincidence上の四次切断により、節点を含む開集合で標識付き相対固定環は `R[[a,b]]/(ab,b²,a⁴)`、自由階数5となる。古典基底を動かす二分枝と各固定曲面のNC同時固定曲線は別であり、粗NCファイバー長は主張しない。`verify_kuznetsov_null_node.py` は有理数での係数・群作用・節点検算で、新しい実NC四次計算ではない。点模型の特異反標準曲線への拡張ではcoherent Serre双対を使い、非局所自由層にベクトル束のRiemann–Rochを直接適用しない。Abel対応はAltman–Kleiman (1980)の既知結果である。固定Xの点族の開埋込みと相対Abelの右射影は `kuznetsov_gluing_abel_blowdown.tex` で記述した。左右射影の族はO(−E₀)だけ異なり、右射影はN⊗pr₂*L⁻¹のblow-upへの引戻しとなる。開gerbeはX×B G_mである。`kuznetsov_gluing_relative.tex` は任意の非被約古典基底を扱う。V=f_*Lに対しdet V=z*L、N_z=N₀⊗det Vであり、N^can=N⊗pr₂*L⁻¹と正規化する。相対Abel右射影はb*N^canで、随伴射自体をperfect coneと導来Nakayamaで比較した。古典族の全Isomへの自然性によるstack降下と、全nc companionの大域降下を区別する。`kuznetsov_gluing_nc_chart.tex` では全X上のsmooth proper三角族と、基点を含むZariski開上の実Ku固定Abel族・実Morita核を構成する。O保存Morita同値は、反標準軌道が生成するInd圏内の標準aisleを保つ。Mattis–Weiß Proposition A.2によりheart制限の導来延長とcoherenceを認識し、Abel族と核を降下する。最大Abel実現開U_X^Abのheartは一意である。反標準pencilの臨界スキームZについて臨界点の非実現を証明し、第22項の相対section復元と合わせ、全smooth complex d1で `U_X^Ab=U₀=X\|Z|` を得た。heartは相対Ind圏内で認識し、一般の非正則基底のcompact部分へ標準t構造が制限するとは主張しない。固定した複素Xの全自己同値によるpoint chartの同一視は第23項で決定する。固定Xの全相対自己同値と点模型の商は第23項で認識する。動く曲面の全核・点付きstackと、局所幾何化済み次数一残余圏のcompanion降下は第24項による。比較Morita核の大域化は第26項の二障害で判定する。全nc族の局所幾何化と実際に現れる障害類の範囲は残る。

18. 滑らかな次数1曲面の全二次零incidence N は幾何的に整な4次元局所完全交叉で、方向保存群Hによる商stackは1次元である。rK≠0のsliceはC≠0上で絶対既約なP(p,v,1)=0へ有限双有理、rK=0の滑らかな補集合は2+3+6の11個のH軌道に尽きる。Nの稠密開で標識付き相対固定環の長さは5となる。全NCモジュライの既約性は主張しない。二次零古典曲面については、方向忘却の閉埋込みと還元群商を別に用いて実粗空間を構成する。全二次零対で階数2を証明し、方向忘却は閉埋込みとなる。商関数体の平面7次模型は6節点を持ち、正規化の種数9、c=1切片の種数40と決定した。明示的正規化と導手は `kuznetsov_null_curve.tex`、厳密検算は `verify_kuznetsov_null_curve.py`・`verify_kuznetsov_null_cover.py`・`verify_kuznetsov_null_rank.py`。rank checkerはSingular 4.4.1を要する。実二次零粗モジュライは閉アフィン整曲線で、短い例の唯一の通常節点を持ち、正規化は種数9曲線から明示13点を除く開集合。C=0の15点のうちr=0の2点は実モジュライに残す。四次値束は安定化群により粗空間へ無条件には降下しないが、零部分は節点を避ける有限有効Cartier因子となる。μ4三点の四次障害空間は3次元、長さ6はなく偶数長は8,12,…。全巡回族と短い例で消える追加共変式C₄ᴵがあり、多項式四次候補は八代表元・二Jacobian関係で六次元、指定巡回族較正後の五次元は三つのμ4点で同時に検出できる。ただし実四次差の多項式延長は未証明で、一例の較正だけから一般四次を決めない。μ4点t≡220 mod269の二次有限体blow-downとPoisson尺度を証明書に固定し、関係次数6までの全鎖検査・h²正規化・五段核・独立gaugeを実行して障害(166,45,134)≠0を得た。三次残差を許す完全二次像による抽出、Jacobian・二次像の単元minor、既約P₃のGalois共役により三点全ての四次非消滅と長さ5を証明した。剰余体の三次消滅を標数0で仮定しない。有限体の三成分を三つの複素曲面の値の閉式と取り違えない。証明は `kuznetsov_mu4_fourth.tex`、独立検算は `verify_kuznetsov_mu4_fourth.py`。長さ5を外れる零因子の支持・位数と高次固定環は未決定。証明は `kuznetsov_null_global.tex`、厳密検算は `verify_kuznetsov_null_global.py` と `verify_kuznetsov_null_boundary.py`。

19. 点貼合せ圏C_pの全通常Artin Morita変形は、任意のpで点付き古典曲面(X,p)の変形に一致する。HHは次数0と2のみで、HH²はT_pXとH¹(T_X)の拡張。例外対象の持上げ、残余圏の古典復元、点開部分と比較核剛性による実復元を使い、HH³=0だけから全分類を結論しない。これは特殊ファイバーの枠を持つ同型類関手であり、スカラー2自己同型・未切断群oidを消さない。点開部分保存Morita同値の相対groupoidはIsom×Pic、基点対象の同型標識後はIsomである。局所Noether基底、perfect核、点開部分保存という仮定を保持する。体上の安定化群Aut(X)の認識と全自己同値群の分類は別である。証明は `kuznetsov_gluing_deformations.tex` と `kuznetsov_gluing_point_equivalences.tex`。

20. 点貼合せ族では全X上で𝐁₁=T_X、𝐁₂は階数4の束であり、対称二次積の余核はI_Z L³(det V)⁻¹、そのFitt₁は臨界スキームのideal I_Zとなる。Zは長さ12、節点・尖点の局所長1・2、支持6〜12点である。三次は非臨界点でH⁰=7のみ、臨界点でH⁻¹=2・H⁰=9と完全計算した。相対𝐁₃自身は階数7のtorsion-free層で、臨界局所表示は0→R²→R⁹→B₃→0、負Extはderived fiberのTor₁である。Fitt₇(B₃)⊆m²⊊I_Zであり、二次積のscheme復元と三次の非局所自由スキームを混同しない。非臨界点ではRainsのNoether heartとO標識付き同値を構成し、Q nefから全正次数ACM、中央な次数一の正則元とTHCRから各B(p)の左右強Noether性を得た。従ってこの族では全次数集中locusが三次のlocusと一致しX\Zとなる。これを一般のdg族の有限判定原理へ拡張せず、固定ファイバー環の強Noether性を全パラメータ族の相対Noether性と同一視しない。固定点の全係数拡大・全通常Artin変形のsection復元と動く環族の普遍Noether性は第22項で扱う。相対χ・section同値・全U₀上のAbel族の降下と最大開U_X^Ab=U₀は第22項で証明する。証明は `kuznetsov_gluing_boundary.tex`、`kuznetsov_gluing_cubic.tex`、`kuznetsov_gluing_noncritical.tex`。本文・独立AI点検・一次資料の確認と、形式証明・包括的新規性確認を区別する。

21. 非臨界反標準代数は全U₀上で生成次数3・関係次数8以下の相対有限表示を持ち、任意の基底変更に両立する。七対象e,…,σ⁶eはInd圏のcompact generator、compact圏のstrong generatorである。証明は `kuznetsov_gluing_presentation.tex` と `kuznetsov_gluing_generation.tex`。Rainsのheartにθ固定な球面層が実在して元の構造対象でχ=-1となる例を `kuznetsov_gluing_root_hearts.tex` に置く。線束Morita後のacyclicityを元の構造対象に戻してはいけない。指定heartの非豊富性は、別の豊富なsection heartの存在と両立する。根対象が異なるheartで同じcohomological次数にあると仮定しない。

22. 固定複素点p∈U₀(C)について、右section環R=B(p)^opから構造対象付き同値C_p≃Dᵇ(qgr_r R)とNoetherな豊富heart・homological dimension 2を得た。Bの進行順積と右section積を区別する。`kuznetsov_gluing_base_change.tex` は任意Noether係数拡大後のInd/compact同値とM(C)の全条件を証明する。`kuznetsov_gluing_artin_section.tex` は全通常Artin Morita変形とその任意Noether係数変更について許容Abel族を実現し、その同型類を点付き古典変形へ同定する。任意flat Grothendieck変形全体との分類ではない。`kuznetsov_gluing_relative_noether.tex` はactual restriction・Hodge線・graph核・相対THCR商から、動くU₀上の環と積代数の普遍左右Noether性を証明する。`kuznetsov_gluing_relative_cohomology.tex` は中央商のpro-zero Tor比較と局所化から、任意Noether A→U₀で相対χ・cd Γ≤3・cd ω≤2・coherent有限性・Serre消滅・全twistのunbounded compact生成を証明する。`kuznetsov_gluing_relative_section.tex` は全素点の剰余体による検出、相対Cartier列の実unitによるtrace比較、負Homのsplit比較から、実際のπΓによるInd/compact同値、perfect Morita核、任意の非平坦な導来基底変更とcoherenceを証明する。許容Abel族と核を降下し、固定smooth complex d1曲面の最大実現開U_X^Ab=U₀を決定した。非正則基底のPerfとDb coh、graded section複体とtails内のcompact像を区別する。Db(qgr)=compactとhomological dimension 2は幾何学的ファイバー上で証明する。固定X上で点が動く族を本項で扱い、X自体も動く族の全section復元は第25項へ拡張する。動くXの全核比較と局所幾何化済みcompanionの降下は第24項、大域比較核の存在判定は第26項で扱う。全nc族の局所幾何化は含まない。本文証明・限定した独立AI点検・一次確認を、形式証明や包括的新規性確認と区別する。


23. 固定したsmooth complex d1曲面について、`kuznetsov_gluing_numerical_actions.tex` は整数K₀=数値群、Euler格子E₈⊥Z²、全整数等長群W(E₈)×C₆と実T作用を証明する。`kuznetsov_gluing_rotation_charts.tex` は既知のBertini公式T³≃β*[1]から、整数添字の互いに素な点chart、shift軌道三種、普遍族・gerbe・cocycleを記述する。`kuznetsov_gluing_full_autoequivalences.tex` はKuleshov–Orlov Propositions 2.9–2.10とIIのtilting代数を使い、全AutMor(K)=Aut(X)×Z、唯一のf_*T^m、数値kernel=〈[2]〉、数値像Aut(X)|E₈×C₆、O標識付き点貼合せのAut(X)軌道分類を証明する。対象の像だけでなく、評価積とinner誤差を揃えた実双加群の同型を使う。`kuznetsov_gluing_nonpoint_models.tex` は縮約の導来引戻しから同じ数値類・自己Extの非点対象と非分離な曲面chartを与えるため、全simple対象の点認識を仮定しない。`kuznetsov_gluing_relative_autoequivalences.tex` はTV Corollaries 3.22,3.24・Lemma 3.25とHH¹=0から固定Xの全相対核を認識し、群stack underline(Aut(X)×Z)×B G_mを証明する。perfectは基底局所の意味で、非qc基底上の整数mに全体有界性は要求しない。O標識付き点模型のstackは[X/Aut(X)]、Abel部分は[U₀/Aut(X)]で、残余Kの大域同定を標識した問題ではない。HH²≠0の導来stackはこの分類に含めない。Xも動く族の全核と局所幾何化済みcompanionの降下は第24項で扱い、moving parity核比較と全nc局所幾何化・被覆は別の問題とする。相対HH¹=0だけから基底上のflatness・étale性を推論しない。原稿証明・独立AI点検・原典確認と、人間の査読・形式証明・新規性確認を区別する。Elagin–Shinderの関連講演の定理本文は未確認で、優先権を主張しない。

24. `kuznetsov_gluing_moving_equivalences.tex` は、任意の局所NoetherなC基底Sと、smooth properな次数一曲面族X,Yに対して、全相対perfect Morita核のstackを `Isom_S(X,Y)×underline(Z)_S×B_S G_m` と認識する。perfectは基底局所の意味で、非qc基底と局所定数な非有界の整数指数を許す。Isomの平坦性は仮定しない。複素点上の二曲面間のKO・tilting認識、proper点開部分の一致開、有限型普遍基底上の局所有限型核空間のJacobson性を使う。任意の係数基底自身をJacobsonとせず、HH¹消滅だけから相対étale性を結論しない。構造対象を実際の同型で標識した点貼合せの群oidは点付き古典Isomの離散群oidであり、残余圏の大域標識を加えない局所点模型のstackは普遍点付き曲面stackに等しい。固定Xのresidual gerbeへの制限は `[X/Aut(X)]`、特定の `Spec C→D` 上の2-fiberはXである。実際の相対核によるétale局所幾何化がある次数一残余圏族では古典companionが有効降下し、`U^geom_{2,1}→D_{2,1}` は可換零切断上の恒等となる。一方、降下後の比較核 `T^{m_ij}⊗H_ij` と三重交叉上のcoherenceは残り、大域Morita比較は自動ではない。動く非臨界族のAbel section復元と大域比較核の障害判定は次項の別証明を用いる。parity核比較、全nc族の局所幾何化・点模型認識・被覆・成分数は未解決である。主張の正本は `thm:ku-moving-full-equivalences`、`thm:ku-moving-point-gluing-groupoid`、`cor:ku-moving-pointed-gluing-stack`、`thm:ku-degree-one-companion-descent`。原稿の証明と主要論点の独立AI点検を、形式証明・人間の査読・包括的新規性確認と区別する。

25. `kuznetsov_gluing_moving_abel_geometry.tex` と `kuznetsov_gluing_moving_abel.tex` は、曲面も動く非臨界族の任意局所Noether基底での実section復元・perfect核・heart降下を扱う。正規化Abel線束とHodge係数線を保持し、中央性はsmooth有限型普遍基底で証明してから一般非被約基底へ引き戻す。基点近傍はIIの実Abel atlasを使い、全Artin実現だけからheartの開性を推論しない。臨界点の負Extは第三軌道複体の導来ファイバーのH⁻¹であり、相対cohomology層と区別する。最大Abel部分は局所点模型内の普遍非臨界開であり、全ncの被覆を含まない。

26. `kuznetsov_gluing_kernel_obstruction.tex` は、既に存在する局所幾何的残余圏の大域比較核を、a∈H¹_et(S,Z)とb∈H²_et(S,G_m)の消滅で判定する。全2射・三重交叉の線束同型・四重coherenceを保持する。正規locally Noetherian基底ではa=0だが一般基底ではそうでない。任意の障害対のAbel実現、bのtorsion性、非qc基底上の単一大域生成元は結論しない。局所点模型への所属認識と、実際の許容Abel族に現れる障害類を次の課題とする。

## 共同研究の運用

通常残余圏を再開するときは、全n≥2の `kuznetsov_rotation_deformations.tex` と `kuznetsov_standard_relative.tex` を読む。Kuは通常block `⟨O,…,O(n−2)⟩^perp` であり、n≥3では一対象のO^perpと異なる。全Abel Artin変形の古典companion、Ku固定形式円板／Plücker錐、零近傍のétale局所復元は本文で証明した。n=3の余分なHH²の1方向はrotationで動き、ambient Poisson制限は零である。HH³の消滅を全nで仮定しない。nc-cubic v95の三重積ideal (λ)を使う非実現系と、任意の未知圏の所属認識・実比較核・大域降下を区別する。

大川新之介・植田一石の共同研究として、READMEの冒頭に共同研究者と共有hubへの参照を保つ。これは個々の論文の著者確定とは別であり、著者欄は合意まで空欄にする。共有範囲・権限・著者・謝辞・公表・投稿・外部配布をAIが決定しない。通常の計画改善・証明検討・保存は委任範囲で進める。共同研究者は各自のアカウントと認証を使う。

共同研究者間の共有が認められた資料を用い、未共有の会話・個人情報・個人評価を取り込まない。共同研究の未公表情報を個人hub・個人Library・外部公開先へ自動転記しない。共有用の概要の正本は共同研究hub、数学的内容は本repoのmainである。個人hubの更新を共同研究者への作業義務にしない。開始時・保存直前に最新mainと並行変更を確認し、同じ箇所の競合や大きな再編はbranch/PRで調整する。

## 現行研究一式と保存許可

研究方針・研究ノート・公表用論文を中心とし、有効な知識と再現に必要な最小限のソース・入力・コード・書誌を保持する。日誌・過去の会話・旧原稿・旧bundle・バックアップ・作業ログ・大量の外部PDFを蓄積しない。価値ある証明を軽量化のために削除しない。主要文書は日付と版を付け、現在の内容へ置き換える。

研究repoは分割せず、公表用論文を四稿で管理する。主原稿 `papers/nc-del-pezzo.tex` はモジュライ稿の本文を持つ。独立稿は `papers/kuznetsov-components.tex`、`papers/surface-gluing.tex`、`papers/poisson-shadows.tex`。各稿を日本語LuaLaTeXで書き、著者欄は空欄にする。分割節は `papers/sections/`、共通の組版と記法は `papers/shared/preamble.tex`。証明は一稿にだけ置き、参照の正本と仮定を `research/paper_dependencies.md` に記す。各節のroot指定は所有する主稿に合わせる。原稿の分割をrepoの分割や公表の許可と読み替えない。

通常コミットとmainへのpushは承諾を求めず実行する。15〜30分を目安に区切りのよいところで保存し、remote SHAと内容を照合する。他の作業者の変更を保持する。force push、履歴改変、GitHub Actionsの追加・起動は行わない。PDF・ZIP・中間物・キャッシュはGitで追跡しない。GitHub保存後はLibraryへの定常的二重保存を行わず、pushできない場合の緊急保存は両者が認めた非公開保存先に限り、利用できない場合は未保存範囲を報告する。既存Libraryファイルを無断で削除しない。

## 組版と検証

research-hub-okawaとresearch-hubの `papers/paper-template.tex`、`papers/README.md`、`.latexmkrc`、`.vscode/settings.json`、`.vscode/extensions.json` を参考にする。ルートの `make pdf` または `latexmk` は四稿を依存順に組版する。単独稿は `python3 scripts/build_papers.py papers/<主稿>.tex` で必要な前稿も先に組版する。PDFとSyncTeXは `build/` に置き、xr-hyperによる他稿の参照は接頭辞と文献引用で区別する。`make check-papers` で節の単一所属・root指定・参照・引用・リンクを確認する。主稿改名時はinput・文献・root指定・README・方針・設定を揃える。

保存前に必要ファイル・ローカル参照・TeXの参照と引用・必要範囲の計算・組版を確認する。VS Code UI操作とCLIのレシピ相当実行は区別する。未実施・失敗・依存環境の制約を `docs/reproduction.md` に正確に記す。

## research-hub-okawaの更新義務

研究の区切りには、まず本repoの原稿・ノート・方針・READMEを整理して保存し、その結果に基づいて [research-hub-okawa](https://github.com/uedakazushi/research-hub-okawa) の該当項目を更新する。主要到達点、確実性、未解決の核心、次の一手、依存関係、正本・再開先、実際の資料確認日を反映する。詳細todo・証明・履歴はhubに重複させない。実質的変更がなければ日付だけを更新しない。

保存直前にhubの最新内容を読み、他研究と並行変更を保持して通常コミットでmainへ反映する。本repoの保存とhub更新の成否を別々に確認する。hubを更新できなくても研究成果を保存し、未反映項目と理由を報告する。
