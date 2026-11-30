# 再現手順と検証範囲

2026-12-01（JST） / v0.53

## 組版

リポジトリ直下で実行する。

```bash
make pdf
# 一稿を指定し、参照先の稿も必要な順に組版する場合
python3 scripts/build_papers.py papers/surface-gluing.tex
# 全四稿の所属・ラベル・引用・ローカルリンク
make check-papers
```

四つの主稿は `papers/nc-del-pezzo.tex`、`papers/kuznetsov-components.tex`、`papers/surface-gluing.tex`、`papers/poisson-shadows.tex`。`build/<主稿名>.pdf` と同名のSyncTeXを生成する。証明本文は各稿に一度だけ読み込む。共通preambleは `papers/shared/preamble.tex`、文献はルートの `references.bib`。他稿への定理参照は文献引用と接頭辞付きのxr-hyperラベルを使う。

`latexmk` 単独でも四稿を依存順に組版するよう `.latexmkrc` の既定対象を指定している。参照先のauxがまだない新しいcheckoutから一稿だけ組版する場合は、上のPython入口を使う。これは各主稿の `externaldocument` 宣言から必要な入力稿を先に組版する。aux・PDFは再生成物でありGitには含めない。

必要な環境：Python 3、LuaLaTeX、latexmk、BibTeX、luatexja、luatexja-preset、amsmath/amsfonts/amsthm、mathtools、mathrsfs、geometry、booktabs、longtable、hyperref、xr-hyper、原ノ味明朝・原ノ味角ゴシック（HaranoAji）。TeX Live相当の通常インストールを想定する。原稿は `haranoaji` presetを使い、OS固有のNotoフォントや外部PDFを読み込まない。

VS CodeのLaTeX Workshopは `scripts/build_papers.py` に選択中の主稿を渡す。内部のlatexmkは `.latexmkrc` を一度明示的に読み、LuaLaTeX・BibTeX・SyncTeXを実行する。章ファイルのrootは担当稿を指す。出力先は全稿で `build/`。エディタUIそのものの操作と、レシピ相当CLIの実行は別の確認状態とする。

## 有限計算

Python 3を使う。既存の多くのcheckerと `verify_kuznetsov_multicyclic.py`、`verify_kuznetsov_fermat_plucker.py`、`verify_kuznetsov_null_obstruction.py` は標準ライブラリだけで動く。`verify_degree_one_nodal_extension.py` と `verify_kuznetsov_null_node.py`、`verify_kuznetsov_null_global.py`、`verify_kuznetsov_null_boundary.py` はSymPy 1.14.0を使う。実orbitの有理数計算 `verify_kuznetsov_orbit_shadow.py --rational` はpython-flint 0.9.0を使う。保存証明書の独立checkerは標準ライブラリのみ。Python依存は `computations/requirements.txt` に固定する。二次零曲線・Kummer被覆のcheckerもSymPy 1.14.0を使う。全rank2・粗曲線・開曲線境界のcheckerは加えてSingular 4.4.1（elim.libを含む通常インストール）を要し、`--singular PATH` または環境変数 `SINGULAR` で実行ファイルを指定できる。Singularはpip依存ではない。

```bash
python3 -m pip install -r computations/requirements.txt
```

新しい曲面の計算は `verify_surface_kuznetsov.py`。標準ライブラリの有理数演算で、点配置代数の相対規格化Hochschild複体を直接作る。三点一直線・六点が同一二次曲線上・八点を通り一点で特異な三次曲線がないことも検査する。一般の曲面に対する証明は原稿の射影frameの議論に置く。Jacobian環のHilbert係数は古典公式だけを検査し、非可換HS積の計算とはしない。

```bash
make verify
# 個別には
python3 computations/verify_surface_kuznetsov.py
python3 computations/verify_kuznetsov_quadratic_symmetry.py
python3 computations/verify_kuznetsov_multicyclic.py
python3 computations/verify_kuznetsov_fermat_plucker.py
python3 computations/verify_kuznetsov_plucker_hilbert.py
python3 computations/verify_kuznetsov_null_obstruction.py
python3 computations/verify_kuznetsov_null_node.py
python3 computations/verify_kuznetsov_null_global.py
python3 computations/verify_kuznetsov_null_boundary.py
python3 computations/verify_kuznetsov_null_curve.py
python3 computations/verify_kuznetsov_null_cover.py
python3 computations/verify_kuznetsov_null_rank.py --singular Singular
python3 computations/verify_kuznetsov_null_coarse.py --singular Singular
python3 computations/verify_kuznetsov_null_open_curve.py --singular Singular
python3 computations/verify_kuznetsov_null_symmetry.py
python3 computations/verify_kuznetsov_point_window.py
python3 computations/verify_kuznetsov_fourth_covariants.py
python3 computations/verify_kuznetsov_point_orbit.py
python3 computations/verify_kuznetsov_point_calibration.py
python3 computations/verify_kuznetsov_mu4_blowdown.py
python3 computations/verify_kuznetsov_mu4_fourth.py
python3 computations/verify_degree_one_period_quadratic.py
python3 computations/verify_degree_one_period_fibres.py
python3 computations/verify_degree_two_period.py
python3 computations/verify_degree_two_hessian_rigidity.py
python3 computations/verify_degree_one_hessian_counterexample.py
python3 computations/verify_degree_two_nodal_extension.py
python3 computations/verify_degree_one_nodal_extension.py
python3 computations/verify_degree_one_candidate_geometry.py
python3 computations/verify_kuznetsov_gluing_normal_form.py
python3 computations/verify_degree_one_exceptional_null.py
python3 computations/verify_kuznetsov_gluing_poisson_scale.py
python3 computations/verify_kuznetsov_orbit_compute.py --full
python3 computations/extract_shadow_jet.py --self-check
python3 computations/verify_kuznetsov_shadow_certificate.py
python3 computations/verify_formal_geometry.py
python3 computations/verify_finite_families.py
python3 computations/verify_cubic_top.py
python3 computations/verify_elliptic_curve.py
python3 computations/verify_degree_one_top.py
python3 computations/verify_degree_one_curve.py
python3 computations/verify_degree_one_center_jet.py
python3 computations/verify_degree_two_gorenstein_curve.py
python3 computations/verify_degree_one_integral_curve.py
python3 computations/verify_poisson_shadow.py
python3 computations/verify_degree_one_shadow_top.py
python3 computations/verify_degree_two_shadow_top.py
```

### 残余Euler格子とrotationの小行列

`kuznetsov_gluing_numerical_actions.tex` の補助検算は、次のSymPyの厳密整数演算で再現できる。これはPicard基底変更・根Gram行列と階数二の作用を検査するもので、全整数Euler等長群や任意の自己同値についての一般証明は原稿に置く。

```bash
python3 - <<'PY'
from sympy import Matrix, diag, eye
basis = eye(9)
h, e = basis[:, 0], [basis[:, i] for i in range(1, 9)]
L = 3*h - sum(e, Matrix.zeros(9, 1))
roots = [e[i]-e[i+1] for i in range(7)] + [h-e[0]-e[1]-e[2]]
Q = diag(1, *([-1]*8))
R = Matrix.hstack(*roots)
H, M = Matrix([[-1,0],[-1,-1]]), Matrix([[0,-1],[1,1]])
assert Matrix.hstack(L, *roots).det() == -1
assert (-R.T*Q*R).det() == 1
assert M.T*H*M == H and H.inv()*H.T == M.inv()
assert M**3 == -eye(2) and M**6 == eye(2)
point_orbit = [tuple(M**k*Matrix([0,1])) for k in range(6)]
assert point_orbit == [(0,1),(-1,1),(-1,0),(0,-1),(1,-1),(1,0)]
print('Integral lattice and rank-two rotation checks passed:', point_orbit)
PY
```

### 実粗曲線・境界・四次対称性・MFの窓

`verify_kuznetsov_null_coarse.py` はp=1のJacobian idealにCが含まれること、QQ上の飽和指数1、残るtrace零軌道の非零minor、節点の二原像とμ3指標・同変格子を検査する。quotientの存在と唯一の節点の論理は本文に置く。

`verify_kuznetsov_null_open_curve.py` は `c=f₂(q,v)+θ/14515200`、明示正規化と `(E,G):C^∞` の一致（指数1）、C零因子の次数23と支持15点、残すr=0二点を検査する。全r=1,p=1,C≠0族の曲面の滑らかさは `(E,G,F,F_x,F_y):C^∞=(1)` をQQ上の指数11で確認する。最後の五変数飽和は数分を要する。`--emit-singular PATH` で小さい再生成入力を保存でき、巨大な展開済みBézout係数は追跡しない。13点は実粗曲線の境界であり、四次零因子の点数ではない。

`verify_kuznetsov_null_symmetry.py` はμ4三点をQQ[t]/P₃で同時に扱い、Wの±各4次元、二次像の各1次元、四次障害の3次元と、C₄,C₄ᴵの商像の独立性を単元minorで確認する。C₄ᴵ=4I(A)yℓ_D⁴は全係数・全方向の恒等式を検査する。実NC四次値は計算しない。

`verify_kuznetsov_point_window.py` は既存の8×8点MF入力を読み、有限P解消の生成次数、平方零ホモトピー、augmentation、Hilbert級数、ShamashのG₃/G₄と第8項までの微分をQQで検査する。Orlov窓同値とN_pへのシフト(2)の証明は本文に置く。pairwise Extやこの有限解消だけで実orbit積を計算したとはしない。

### 四次候補・内在的cone・新しいμ4入力

```bash
python3 computations/verify_kuznetsov_fourth_covariants.py
python3 computations/verify_kuznetsov_point_orbit.py
python3 computations/verify_kuznetsov_point_calibration.py
python3 computations/verify_kuznetsov_mu4_blowdown.py
```

前の三checkerはSymPyの厳密有理演算を使う。四次候補では二普遍Jacobian恒等式、6次元性のrank、5次元の巡回核、短例Λ値、三つのμ4点での評価rank5と法17minorを確認する。多項式候補が全てを尽くす証明は本文のGL₂・重みの議論であり、実NC四次の多項式延長は未証明。点orbitは全12係数でTate微分、Hom次元、六対象の全cohomology96＋貼合せ16＋単位1を検査し、実dg積は計算しない。点校正はPoisson chart、Hesse行列式、核・余核のtensor恒等式と楕円対数を検査し、右KuへのKS比較とは分ける。

μ4blowdown checkerは標準ライブラリのみで、`ku_mu4_blowdown_p269_quadratic.json` の有限体k=F₂₆₉[w]/(w²−2)を独立に実装する。36グラフとJacobian、8非交叉・28直線、30交比、一般位置、反標準基底、元の次数18方程式、L₁₂制限、κ=258+155w、Q=Q_u/κの全恒等式を再計算する。原稿にHensel持上げの証明を置くが、checkerがその定理自体を形式検証するという意味ではない。

実orbitコードは `--prime 269 --quadratic-nonresidue 2` を受け付け、スカラーを `[a,b]`（a+bw）で入出力する。`quadratic_finite_field.py` はこの係数演算のみを担い、Koszul・縮約・完全対称化・正規化の数学的手順は共通である。F₂₆₉²の全非零元の逆数を独立実装と照合した。幾何入力証明書と五段jetの出力は別物であり、後者から低次の可換gaugeと二次像の商を経て四次障害を得る。

### μ4三点の実四次非消滅

保存した幾何入力と正規化済み五段核を独立に検査する。

```bash
python3 computations/verify_kuznetsov_mu4_blowdown.py computations/certificates/ku_mu4_blowdown_p269_quadratic.json
python3 computations/verify_kuznetsov_mu4_fourth.py
```

全orbit・全鎖写像・NC生成元の二次正規化を再生成する場合は次を使う。`--no-chain-check` は付けない。既存証明書の生成時には約25分を要した。

```bash
mkdir -p build
python3 computations/verify_kuznetsov_orbit_higher.py \
  --input computations/certificates/ku_mu4_blowdown_p269_quadratic.json \
  --prime 269 --quadratic-nonresidue 2 --precision 5 --normalize-h2 \
  --output build/ku_mu4_degree_one_fourth_p269_quadratic.json
python3 computations/verify_kuznetsov_mu4_fourth.py build/ku_mu4_degree_one_fourth_p269_quadratic.json
```

既存証明書の生成時に、関係次数6までの全鎖写像、構造cornerの次元2,4,7,11,16,22、二段の56×26正規化行列の階数23と六交換子のh³までの一致、重み6の22×23対称化行列の全五段核を再生成した。jetの逆元3465回は全て単元、定数分母の剰余は1,…,6であった。保存する証明書から実行時間だけを除き、数学的な入力・核・検証データを保持する。

`verify_kuznetsov_mu4_fourth.py` は標準ライブラリと幾何checkerの独立有限体クラスだけを使い、orbit producerの演算・消去をimportしない。幾何入力との全係数一致、五段の核、順序付き指数gauge、三次残差、完全二次像の商、単元minorを検算し、`−Λ(G₄)=(166,45,134)≠0 mod269`、拡大minor229、三成分の素体降下を確認する。三次残差c=0、負指標V係数0は整合式−8c²を満たす。保存核の検算は全orbitの再生成と区別する。

`kuznetsov_mu4_fourth.tex` の三次残差を許す抽出補題とJacobian・二次像の飽和性により、有限体での三次消滅を標数0で仮定せずに四次非零を持ち上げる。P₃の既約性とGalois共役から、三つの複素曲面全てで固定環は `C[[a,b]]/(ab,b²,a⁴)`、長さ5となる。この算術的・形式的証明は独立担当が点検した。法269のベクトルを三曲面の標数0の値の閉式や普遍四次公式と読み替えない。

### 二次零incidenceの大域構造

`verify_kuznetsov_null_global.py` は重み付きsliceの12係数式、E,G、resultantのC・P分解、主因子の47項・重み23・部分次数17/10、Q[p] content一、p=1・法71の10次式のFrobenius剰余とBézout恒等式を再生成する。さらにsubresultant次数列と一次係数の次数、有限射の最高係数恒等式、C=0の特異点、trace零の追加有理軌道の滑らかさを検査する。既約性を浮動小数点の根の近似から推測しない。

`verify_kuznetsov_null_boundary.py` はr=0の二つの有理模型と、r≠0・K=0の3+6軌道の全係数式・消去・横断性を検査する。r=0ではQQ上で曲面の滑らかさ、12式のJacobian階数と二次階数2を確認する。c=0の三次式は法31の全三根、六次式は法47の六次体で良い還元を使い、曲面の滑らかさと二次階数2を標数0へ移す。詳細な分母と判別式条件はコードと本文に置く。二つのcheckerは新しいNC四次値を計算せず、既存の四次非零開と大域既約性を組み合わせる証明は本文に置く。

### Fermatの全次元固定環と零二次方向の構造検査

`verify_kuznetsov_null_node.py` は全二次零条件の12本の係数式を再構成し、16変数のJacobian階数11、非零minor−18289152000、群軌道とsliceの行列式6、全次数の多項式消去、E_p=−119、横断二次形式 `(8/85)(536400v²+7080vq+77q²)` を有理数で検査する。Hessian行列式115084800、分裂体Q(√−222)、全次数gauge、μ₆作用、二代数分枝のJacobian `−(112/5)(77k+3540)`、粗節点W²+222U²も検査する。符号付き浮動小数点や有限jetの推測ではない。形式Morse、局所群商、相対四次切断・自由階数5の一般証明は `kuznetsov_null_incidence.tex` に置く。新しいNC四次値を計算するcheckerではない。

`verify_kuznetsov_fermat_plucker.py` は六つの独立な二次元ベクトルについて `2T₁₂₃T₄₅₆=det(p_ij²)` を全係数展開で確認する。平方零環の全単項式と全Plücker関係の倍数を多重次数別に列挙し、Fractionによる有理数上の行消去でN=3,…,6のHilbert級数と長さ8・35・161・716、Jacobian出力指標の消滅を検査する。全nの厳密な固定環と冪零指数の証明は `kuznetsov_fermat_plucker.tex` のグラフ消滅・指標・Nakayamaの議論であり、この有限計算からの外挿ではない。

`verify_kuznetsov_plucker_hilbert.py` は標準ライブラリだけを使い、`kuznetsov_plucker_hilbert.tex` の全多重次数・Hilbert有限和を実装する。上記の既存QQ消去をimportし、N=3,…,7について全関係から求めた各Hilbert係数と一般式を比較する。長さは8,35,161,716,3151である。別経路として二次transvectantの共通核をQQ上で求め、多重次数(2,2,2)、(3,2,2)、(3,3,3)、(2,2,2,2)、(3,3,3,3)の表現分解を比較する。三角形の例外成分と最高次数次元も照合する。N=8の長さ13679などは一般式の評価であり、N≥8の全関係消去は実行していない。全Nの証明、有限範囲の厳密計算、完全socle分類を区別する。

`verify_kuznetsov_null_obstruction.py` は短い次数1の零方向例について、Jacobian階数4、二次tensor階数2、μ₃指標別次元(3,2,3)、混合像を消す汎関数Λと非零小行列式126/5を検査する。さらに導分の可換性を仮定せず、順序付き指数作用による四次gauge補正式を自由な導分語で照合する。Jordan結合子と、r=1,…,4のHeisenberg模型の最初の対称化誤差 `h^(r+2)z²/6` も厳密に確認する。一般精度補題・偶固定環の三型分類・μ₃同変分類は本文の証明であり、有限例だけによる検証ではない。

`verify_kuznetsov_null_curve.py` は共通の `slice_data()` からc-resultantと七次式Rを再生成し、法17のRabin既約性、有理滑らかな点、一次部分終結式による関数体の復元、全Jacobian ideal=(K₂,T₃)、六点の被約性・通常二重点・無限遠の滑らかさ、正規化の三式とHilbert級数、弱三次模型の二交点を有理数上で確認する。Rの展開係数を別ファイルに重複保存しない。`verify_kuznetsov_null_cover.py` は同じ七次式をimportし、hの十単純零点と六極、極位数3,2,2,1,1,1、15分岐点とRiemann–Hurwitzの種数40を確認する。種数9の証明自体は曲線checkerと本文に依存する。

`verify_kuznetsov_null_rank.py` は実際のJacobi関係と混合・横断二次列から12×6行列を再生成し、二つの6次minorのC²による整除を確認する。p=1で四つの多項式をQQ上のSingularへ渡し、飽和が単位ideal、指数が7となることを検査する。`--emit-singular build/null_rank.sing` で数KBの自己完結した入力も再生成できる。追加の有理trace零軌道の階数はQQ上で直接確認する。標本の数値根検査でも形式証明器でもなく、厳密計算を用いる証明である。巨大な展開済みBézout係数・CASログは保存しない。

**短い例の実四次障害は非零である。** 幾何入力、全orbit、二次NC正規化、保存五段核の独立検算、標数0への持上げを区別する。次のコマンドは幾何入力と保存係数証明書を短時間で検査する。

```bash
python3 computations/verify_kuznetsov_short_blowdown.py computations/certificates/ku_short_blowdown_p123001.json
python3 computations/verify_kuznetsov_normal_form.py
python3 computations/verify_kuznetsov_short_fourth.py
python3 computations/verify_kuznetsov_point_input.py
```

幾何と五段核の独立checkerは標準ライブラリのみ、正規化小行列式と点入力MFはSymPyを使う。関係次数6まで全鎖検査を有効にした全orbitの再生成は次の通り。

```bash
python3 computations/verify_kuznetsov_orbit_higher.py --input computations/certificates/ku_short_blowdown_p123001.json --prime 123001 --normalize-h2 --output build/ku_short_degree_one_fourth_p123001.json
python3 computations/verify_kuznetsov_short_fourth.py build/ku_short_degree_one_fourth_p123001.json
```

出力は法123001の厳密な五段jetであり、有理数上の四次係数そのものではない。独立checkerは110本の核恒等式、古典rank22、Jacobian rank15、三回の指数gauge、ΛのJacobian像・混合U上の消滅を別実装で検査し、`Λ(G₄)=92235`、`−Λ(G₄)=30766`を得る。近似正規化と真のshadowの比較、固定Q曲面へのHensel持上げ、三次のp倍補正は本文の証明による。点入力MFの検査はd²=F·I₁₆、内部次数、R[t]への増大写像と共変式C₄を検査し、Orlov窓・点模型からのorbit積は実行しない。

### 実際のKu固定模型の有理数計算

独立に保存証明書だけを点検する場合は、次を実行する。既定の `computations/certificates/ku_degree_one_shadow_qq.json` を読み、全3jet核・古典正方部分の可逆性・一次導分・Jacobian恒等式・δ₂=H₁≠0・R₁≠0をFractionによる別の行消去で検査する。orbit複体の再構築とは別の検査である。

```bash
python3 computations/verify_kuznetsov_shadow_certificate.py
```

反標準orbitの積から再生成する場合は、次を使う。出力先は再生成可能な中間証明書である。

```bash
mkdir -p build/verification
python3 computations/verify_kuznetsov_orbit_shadow.py --r 8 --configuration moment --rational --no-chain-check --output build/verification/ku_d1_qq.json
python3 computations/verify_kuznetsov_shadow_certificate.py build/verification/ku_d1_qq.json
python3 computations/verify_kuznetsov_orbit_shadow.py --r 7 --configuration legacy --rational --output build/verification/ku_d2_qq.json
```

次数1の入力はp_i=[1:i:i³], i=1,…,8、Q=v₀²v₂−v₁³、gluing尺度1/6。次数2のlegacy配置は既存helperのseed1729の先頭7点と評価核の第一基底元である。どちらも `μ=C+(h/6)Hess(Q) mod h³` を用い、幾何的Poisson方向をQへ規格化する。`--no-chain-check` は各段の全鎖写像を巨大なwordへ再展開する検査だけを省く。実際の縮約、乗法の結合性、一次中心性、対称化核とJacobian等式は実行する。指定しなければ全鎖検査も行う。任意の点配置・任意次数・高次h-jetを扱うCLIではない。

同じ次数1入力の有限体での全鎖検査は、`--rational --no-chain-check` を外して `--prime 1000003` としたコマンドで再現できる。有限体検算の成功を有理数結果の代用にはしない。一般の単元消去と積移送の証明は `papers/sections/kuznetsov_orbit_reduction.tex`、二次類の生成元不変性は `kuznetsov_shadow_extraction.tex` に置く。

`verify_formal_geometry.py` はPython 3の標準ライブラリのみを使用する。`n=2,...,8` と両次数について、重み付き単項式の独立な計数、monic中心商の基底、簡約Hilbert級数、反標準部分列の第n差分を照合する。次数2の全四添字に対して `P=εQ+ε²R` の二次Plücker係数を記号的に展開し、具体的な障害方向を確認する。さらに二次標準Plücker単項式を独立に数え、符号粗商の接空間次元の閉公式と照合し、両次数の特異性を確認する。

さらに `verify_finite_families.py` は、有理数係数の多項式環 `Q[h,p1,...,p5,q1,q2,q3]` 上で唯一のPBW overlapと明示的Casimirの三つの交換子を厳密に簡約する。係数やhの数値特殊化、h進有限jetによる検査ではなく、全係数の多項式恒等式を確認する。次数2のp5=0特殊化、両次数の内部斉次性、補助重みによる停止性、中心補正項がmonic二次項を保つことも照合する。定数項p0,q0は中心性に影響しないため計算から省いている。

`verify_cubic_top.py` は有理数係数多項式環上の自由代数で、四次Sklyanin中心元の九項交換子証明書を両生成元について確認する。type-Aパラメータ置換、zの消去関係、C0恒等式、多項式として正規化した中心元のh=0極限も照合する。同時ambient族については、一般binary quarticの3×3行列式 `det(1+4T)=1−16Ih⁴+128Jh⁶` と偶四次式への特殊化も厳密に検算する。SymPyなど追加依存はない。

`verify_elliptic_curve.py` はpoint curveの行列式、blowup後の式、分母を払ったshiftの曲線保存とその正則性を有理係数多項式として確認する。最後のσ⁴の検査だけはmod h²と明示した一次計算で、一般点での非自明性を検出する。

`verify_degree_one_top.py` は `Q[h,k,rho]` 上の自由代数で、Weierstrass型からStephenson型への巡回potentialと二つの関係式の変換、有限被覆でのρの可逆性、明示的AS開条件、重み付きcyclic syzygyを厳密に検算する。数値特殊化や有限jetではない。

`verify_degree_one_curve.py` はStephenson曲線の行列式、有限座標と無限遠のblowup、Weierstrassへの同定、無限遠因子P+Q、shiftと逆写像、二つの関係式、σQ=Pを有理数上の多項式恒等式として検算する。σ⁶の非自明性だけは明示したmod h²の計算である。

`verify_degree_one_center_jet.py` は `Q[h,a0,...,a4,b0,...,b6]/(h⁶)` 上の語簡約により、次数1の普遍4次中心jetの全3交換子を厳密に検証する。係数の数値特殊化は行わず、内部次数6と完全対称化座標のz²係数1/2も確認する。各簡約は交換子補正でh次数を増やすため有限回で止まる。これは有限jetの証明書であり、厳密な有限中心元の公式ではない。全中心元の存在には、論文の局所中心・高次H¹消滅・有限線型方程式による代数化を使う。

`verify_degree_two_gorenstein_curve.py` は独立な全四次係数上で、point行列の行列式、二重対角線のblowup、古典二重被覆、分母を払ったshiftと正則持上げを有理係数多項式として検証する。四次式が零の非被約ribbonも含む。σ⁴の非自明性のみmod h²の一次検査である。

`verify_degree_one_integral_curve.py` は `Q[k,gamma,h]` 上で、三次根の尺度変更を除いたpoint行列、有限・無限遠chart、Weierstrassとの同定と尖点、shift・逆写像・関係式、切断P,QとCartier因子を厳密に検証する。楕円判別式を可逆化せず、σ⁶の非自明性だけmod h²で確認する。既存の多項式演算をimportして使うため、関連計算ファイルを同じ `computations/` に保つ。

`verify_poisson_shadow.py` はn=2,...,6で、Fの独立な1・2階jetと方向係数を整数係数多項式として扱い、両次数の全生成元のJacobiatorとCasimir条件を照合する。次数2ではPlücker関係で先に零とせず、Jacobiatorが原稿に書いたPlücker多項式倍の和に厳密に一致することを検証する。係数の数値特殊化や非零方向だけの検査ではない。一般nの証明と全同値降下は原稿の議論である。

`verify_degree_one_shadow_top.py` はh=1の斉次活性二係数族について、分母を払った中心元の交換子を12項・22項の自由語関係証明書で確認する。完全対称化の全7次元空間と特殊化での厳密な階数からgeneric中心の一意性を確認し、Poisson側のy二次項を消去した後の有理係数写像の次数5を支える恒等式・分子分母の互いに素性を検算する。探索で用いた外部CASへの依存はなく、固定証明書だけを標準ライブラリで検証できる。

`verify_degree_two_shadow_top.py` はh=1の最高活性対称binary quarticについて、De Laet中心式の完全対称化、逆関係、次数4の有理式、互いに素性と平方拡大の奇数位数を厳密に検証する。さらにnormalizerの二反射によるS₃作用、shadow写像の全係数同変性、正規形とLie軌道の行列式 α(4β²−α²)/2 を有理数・多項式演算で確認する。既存 `verify_cubic_top.py` の演算と中心元の九項証明書も再利用・実行する。全Θの次数4には、原稿の中心torsor・全lower・共通開・全同値の商の証明を別に使う。有限計算だけでモジュライの主張を証明したとは扱わない。

両shadow証明書はSylvester行列式を除算なしのsubset展開で厳密計算する。次数1は9×9行列から一般判別式のJ次数6・定数最高係数・I=0特殊化を検証し、法19のBézout恒等式で平方因子がないことを確かめる。全depressionとh尺度変更の係数恒等式も検算する。次数2は7×7行列による全二係数判別式、短いS₃不変式表示、B=1の八次分岐多項式と法11のBézout恒等式、smoothな分岐点の証人、符号二次体の反不変式を検算する。数値根や算術的Galois群の特殊化を幾何学的群の証明に代用しない。

次数1の追加計算では、零切断上の因子分解 `f(T;0,0)=Tq(T)`、`D₁(0,0)=7812256185000000000` と、形式逆の二次項を有理係数で検証する。次数2では全5係数のbinary quarticに対する `u=2 tr(T²)`、`v=(4/3) tr(T³)`、`det(q+2T)=q³−uq+2v`、ΔのPoisson次数12を検証する。一般四次式の `Disc(f)=256(I³−27J²)` もSylvester resultantで全係数を検証する。接線の横断族 `x²(x−y)(x−2y)+εy⁴` の判別式はresultantで全ε係数を検証し、ε一次項−32を確認する。二係数商の原点で四つの逆関係Jacobianが36,−162,−81,−81となることも検算する。有限正規化、全商上の消滅位数、全零切断への特殊化は原稿の幾何学的証明に依存する。

最初のスクリプトは有限範囲の数式確認、分離型とSklyanin中心の二つは指定した有限な関係式と中心公式の厳密な恒等式検証である。全Abel変形比較、一般nでの証明、モジュライの代数性、グラフ量子化の全高次積を機械的に証明するものではない。

## 検証の状態

### 本版で実施した確認

III `kuznetsov_gluing_cubic.tex` に、実二回転のBertini graph表示と三次coneの第三行を統合した。節点は `r∈{2,3}` と四つの加群候補、尖点は第二Fitting idealの五候補 `J_d`、`0≤d≤4` に限られる。さらに尖点の完成加群を、固定した実a,b,cに関する十二presentationへ分類した。全R上の同変三行表示からIR²/P₃の長さ四・二の巡回固有部分を得て、その安定部分加群をc^rU⊕c^sVへ認識する。d=min(2r,2s+1,4)、二重双対欠損長4+r+sであり、この二つの不変量は十二候補を区別する。尖点の残余ΔはA₁特異点に支持する `C[τ]/(τ^d)`、元のidealのcolengthは6+d。全非自由スキームの長さは `36+2k+Σd_p`、従って36以上60以下となる。各候補の実現や、実際のη係数による候補の選択は未計算である。

`kuznetsov_gluing_valuative.tex` には、固定Xの尖点の全弧公式、全臨界弧の `a≤b≤2a`、実Serre三角の二添字再帰を収めた。第四軌道は臨界ファイバーで振幅[−1,0]、h⁻¹≥6。固定XのDVR上では自由階数11で、実積が `T₃⊗W↪T₄` を与え、`length T₄≥2(a+b)+2` となる。最大torsion指数の厳密増大・非有界性や、任意の許容Abel充填の不存在は証明していない。

**独立の証明点検。** 執筆者以外のAI担当とrootが、二回転の実核比較、第三行が二回の単位消去後も残ること、一次BocksteinのBertini同変性、節点の両軸での位数二を点検した。尖点では非被約臨界環上の `Q=C[z]/(z⁴)`、s₀による勾配成分の順序、実Serre合成による第三行の向き、長さ10のminor ideal K、`I²/K≃Q_max`、追加minorの像がQ_maxのidealになることを照合した。さらに、同変最小化・d₂=yℓの全R上での固有性、bのa²高次項を保持した長さ六の商加群の直接逆写像、十二部分加群の完全性、同じ行空間からの自由表示の同型、Fitting長と二重双対欠損長による非同型性を独立点検した。第四軌道では再帰のshift、reduced compositionのcurry、臨界の二つの独立核元、DVRの核のtorsion-free性、最小生成元数による長さ下界を独立点検した。これは限定したAI点検であり、上流全証明の再監査、人間の査読、形式証明ではない。

**一次資料。** Elagin–Schneider–Shinder, arXiv:2512.05064v1, Lemma 3.17 と Lin–Rampazzo–Zhang, arXiv:2609.10344v1, Proposition 4.1 を一次本文で再確認した。三回転とBertiniの公式は既知の入力であり、実局所行列・非被約導手商・第四torsionへの適用と区別する。Fitting blow-up・Nashの一般論、安定graded代数のmoduliの仮定についての確認範囲は [文献ノート](../research/literature.md) に保持する。包括的新規性は未確定である。

**有限計算。** `python3 computations/verify_gluing_critical_normal_forms.py` を実行し、SymPyのQQ上のGröbner計算で、節点の四つの抽象模型の全minor idealと初期行空間の次元、尖点の五模型の全minor idealとcolength6,7,8,9,10、非被約導手商と最大残余商の長さ4を確認した。十二加群候補は標準b=c²と高次摂動b=c²(1+c)+a²(1+c)の双方で検算した。計24例の行加群余核を二次minorとは独立なQQ線型代数で計算し、m⁵・m⁶商の長さがともに4+r+sで安定することを確認した。Nakayamaにより全局所長を認識できる。標準形では全minorのGroebner basis、高次摂動では両idealの局所切断の部分空間と合併行列の階数も比較し、期待J_dとの一致を確かめた。(d,欠損長)の十二組は全て異なる。このコードは一般証明の正規形の代数的検算であり、曲面から実ηを生成したorbit計算ではない。再生成可能な出力は保存しない。大規模QQ消去と既存数学checker一式は今回再実行していない。

**原稿検査。** make check-papersは四稿・112節ソース・1,694ラベル・250ローカルMarkdownリンクを検査し、所有・参照・引用・リンクの検査に成功した。git diff --checkも成功した。組版・PDF表示の範囲は以下に記す。生成と証明点検、有限計算、組版、GitHub mainへの保存は別々に扱う。

### 既存結果に対する点検の保持範囲

**有限点認識と全次数cohomology認識。** 零反標準pencilの評価射・中心作用・Koszul分裂・非完備graded cuspの導手分類、一般二次認識と相対開因子化は、本文証明と独立AI点検を保持する。全次数のtorsion-free cohomology認識、非輪状かつ零次元部分層なしの場合の点ideal／縮約層認識も保持する。Orlov・Greuel–Knörrer・Pirozhkov・Kuleshov–Orlovの適用範囲を確認した内容は文献ノートに置く。これら既存全証明を今回再監査したとは扱わない。

動く非臨界族の証明では、相対幾何、有限型普遍基底、正規化Abel線束、Hodge線付きcotwist、graph核、積付き中央商、基点近傍chart、任意代数閉拡大体での七生成、実trace・unbounded同値・非平坦導来基底変更・heartのstack降下を独立点検した状態を保持する。二障害定理ではmonoidal splitting、a≠0でも定まるb、三重・四重coherence、a=b=0からの実核降下、正規基底のH¹消滅と非正規二-gon例を点検した。これらを本版で全て再監査した意味ではない。

第III稿の `kuznetsov_gluing_moving_equivalences.tex` に、曲面自体も動く次数一族の全相対perfect Morita核、O標識付き点貼合せ群oidと普遍点付きstack、幾何化された残余圏の古典companionの大域降下の証明を記載した。任意の局所Noetherな複素基底を扱い、非被約・非有限型・非準コンパクトな場合も許す。perfect性は基底局所であり、通常基底に沿う導来tensorと導来基底上の全モジュライの分類を区別する。

**動く全核の既存点検。** KO＋tilting評価積による二曲面間の複素点分類、proper点開部分の一致開と任意基底変更、有限型Hilbert普遍族、HH単位coneの振幅、混合可逆核の代数性、Isomからrigidificationへの開同型、普遍空間だけでのJacobson検出、実標準核による線束回収・合成coherenceを別担当AIが全文点検し、rootも照合した。相対Isomのflatnessを仮定せず、IIのArtin同型類比較を全群oidの比較とみなしていない。O標識付き点群oid・stackの証明と古典companion降下の証明も執筆者とは別の担当が全文点検した。点付き同型の実等式、residual gerbeと特定対象の2-fiberの区別、古典曲面と比較核の降下の違いを確認した。人間の査読・形式証明器による検証ではない。

**全核認識の一次資料。** Toën–Vaquiéの一般可換基礎環の規約（刊行p.394）、smooth properのfinite type性（Corollary 2.13, p.408）、対象moduliの代数性（Theorem 3.6, p.422）、simple rigidificationとG_m-gerbe（Corollary 3.22, p.436）を一次本文で確認した。Stacks Tags 0D01（Hilbert関手）、0D2S（相対ample性の開性）、0D1F（Isom）、02J6（Jacobson性）、0D40（偏極proper族のfppf降下）の該当本文も確認した。KO例外対象分類と既存格子・tilting・点開認識は保持した証明入力であり、本版で原典・上流証明を全て再検証したとは扱わない。Elagin–Shinderの正確な全群定理・証明、包括的新規性・優先権は未確認である。

**固定曲面の全相対核の点検。** 二随伴射のperfect coneによる可逆開、smooth対角による自己Homの基底変更、HH¹=0と体C上のflatnessによる通常rigidificationのétale性、全複素点の分類、gerbeの中立化を点検済みである。canonical束とevaluationから標準核のAut(X)-equivarianceを得て、随伴unit/counitで整数冪のcoherenceを確認した。O標識付き点群oid・商stack・許容Abel部分の証明も複数担当が独立点検した。TV Corollaries 3.17,3.22,3.24・Lemma 3.25とStacks Tags 0B2G,02GUの一次確認を保持する。相対基底へのflatnessの外挿には用いない。

**全自己同値の証明点検。** KO原典のPropositions 2.9–2.10を次数1の仮定込みで確認し、複数のAI担当が、κ正規化後のPicard等長写像、例外曲線層・rank1直線束の分類、8曲線の収縮とExt次数による共通shift、tilting代数の評価核からの平面配置復元、残る代数作用のinner性、ordinary双加群のtruncationを独立に点検した。既存の整数K₀同定、Eulerの非対称項、交代radicalと両直交補、rank二C₆、実T行列の独立点検も保持する。Aut(X)のE₈作用の忠実性、数値kernel〈[2]〉、点貼合せとsection heartのO保存同値類への帰結を確認した。新たな数値計算をこの証明の代用としてはいない。

**非点対象と既存のchart比較。** 縮約点のidealの局所二項解消、核O_E(−1)の遷移、非分裂拡大、導来引戻しの完全忠実性、普遍Y族の平坦性と実KS、Yの開埋込み、X開とのscheme交叉、DVRの二つの特殊化を独立に点検した。点idealと同じ数値類・自己Extだけでは対象の同型を導けない。既存のT³≃β*[1]からの整数chart交叉、普遍族・線束・gerbe・cocycleの比較はその本文証明と既存点検を保持する。固定Xの任意係数拡大と、全相対自己同値の認識、Xも動く族のparity核の比較は区別する。

第III稿の `kuznetsov_gluing_relative_cohomology.tex` と `kuznetsov_gluing_relative_section.tex` の相対復元について、次の独立点検を保持する。対象は固定した滑らかな次数1曲面Xの点貼合せ族と、その任意のNoether基底変更である。以下を本版で全て再監査したという意味ではない。

**任意Noether基底上の相対cohomology。** `kuznetsov_gluing_relative_cohomology.tex` では、Noetherな次数付きtorsion理論のinjective hullによる安定性、χを前提にしないlocalization三角、中央次数一正則商の二項解消を確認した。`Tor₁^R(R/R_{≥n},D)` が内部次数nだけに支持され、逆系の遷移で零になることから、商のlocal cohomologyとのcanonicalな比較を得る。曲線の相対Serre対応・二つのaffineによるcohomological dimensionの上界、`M[g⁻¹]/M` の正twist filtrationと各内部次数での有限段階の安定、有限生成syzygyとhyperExtによるχを点検した。有限cohomological dimensionを先に確立してからunbounded圏の直和・filtered colimitとの可換性と全twistのcompact生成へ進んでおり、これらを互いの仮定にする循環はない。

**実際のsection同値と任意の導来基底変更。** `kuznetsov_gluing_relative_section.tex` では、全代数閉拡大体上の七生成、全素idealの剰余体によるunbounded複体の検出、perfectな第一変数のHom基底変更を確認した。複素閉点だけの検査や、基底の有限Krull次元は仮定しない。Cartier三角の両側で同じHodge線を保持し、曲線のderived sectionと随伴unitの自然性から、関手が実際に誘導するtrace比較を同定した。負twistのHom比較には、正twistの比較とsourceのSerre pairingから作る左逆、および全素idealでの同階数性を用いる。非平坦な係数変更では導来tensorがtorsion導来部分圏を保つことと反復基底変更のcoherenceを点検し、有限窓のactual dg代数写像からperfect Morita核を得る。graded section複体そのもののR-perfect性は仮定していない。

**モジュライの全条件と最大Abel開。** `cor:ku-relative-admissible-abel` を第I稿の `def:ample-model`・`def:nc-dp-stack` の全条件と照合した。Flatなheartと構造対象、許容豊富列、相対proper性・Serre周期・有向ACM、compact部分とRHomの全基底変更を確認した。幾何学的ファイバーでは有限次元total Homとsmoothな対角から `Dᵇ(qgr)=D(QGr)ᶜ` を得て、Serre関手と非零traceからhomological dimensionがちょうど二となる。一般の非正則基底でこの等式を仮定しない。Tailsの忠実平坦降下、実際のperfect核のcoherentな降下、相対Ind圏内のample aisleによるheartの内在性を点検した。既存の臨界点の負Ext障害と合わせ、固定Xについて `U_X^Ab=U₀=X\|Z|` とU₀全体のAbel族を得る。固定した複素Xの全残余自己同値とchartの同一視は上記の独立した生成系の証明で決定した。固定Xの相対全自己同値groupoidと点模型の商stackは別節で決定した。局所幾何化済み族の古典companionは降下し、比較核の存在は本版の二障害定理で判定する。全nc族の局所幾何化と実障害類の範囲は未解決である。

**相対復元の一次資料。** Keeler (2003) Proposition 7.2・Lemma 7.6の一般Noether基底での豊富列・section復元の仮定を一次本文で確認した。Yekutieli–Zhangのbalanced dualizing complexによるχ・有限次元性は体上の入力であり、一般Noether係数へそのまま移していない。Artin–Zhang Theorem 8.8の正確な一般基底の適用条件は未確認で、相対証明の依存には含めない。Rainsの使用箇所と体の範囲も一次本文に照合したが、その構成全体や第I稿の全上流証明を再検証したものではない。形式証明器、人間の通読・査読、包括的な新規性・優先権の確定は未実施である。

**非臨界複素点のsection復元。** 第III稿の `kuznetsov_gluing_section_reconstruction.tex` に、右section環 `R=B(p)^op` と実際の関手 `C_p → D^b(qgr_r R)` を記載した。既存の全正次数消滅、中央曲線商、左右強Noether性、七対象生成を入力とし、両側χ・有限cohomology、非負dg orbitのrectification、Cartier三角とsectionのunitによる実traceの非消滅、Serre pairingによる完全忠実性、smoothなsourceと豊富性による本質的全射性を別担当が独立に点検した。新定理の証明は本文にあり、この点検は上流の全証明の再検証や形式証明器による検証ではない。一次入力はYekutieli (1992) Proposition 6.13・Theorem 7.3、Yekutieli–Zhang (1999) Theorems 5.1(1)・4.5、同 (1997) Theorem 4.2。詳細は [文献と依存](../research/literature.md) に置く。

**固定点の全Noether係数拡大。** `kuznetsov_gluing_base_change.tex` のtails Ext表示と有限cohomological dimension、exactな忘却随伴、有限Noether syzygyからのcohomology・Serre消滅、七軌道の実dgEnd比較を別担当が点検した。非平坦な基底変更の導来tensorとAbel基底変更を区別し、Ind/compact同値からM(C)の全条件を確認した。Stacks Tag 07K7とYZ1997 Lemma 4.1を一次確認した。

**全通常Artin Morita変形。** `kuznetsov_gluing_artin_section.tex` はperfect orbitの次数別自由性、任意Noether係数変更後の有限冪零filtration、閉基底のunbounded随伴を使う。sourceの七生成、F_T j_*≃j_*F₀のunitを保つ比較、任意係数層からTへの実Hom比較の持上げを独立点検した。DDL2011 Proposition 5.8のcoherent基底・有限表示・冪零核条件とflat対象のtype-II還元、Lowen–Van den Bergh Lemma 8.13のGabriel商への適用も一次確認した。許容Abel変形の同型類と全Morita変形の同型類の一致は、既存のheart認識と点付き古典分類を組み合わせる。

**動く非臨界族の普遍Noether性。** `kuznetsov_gluing_relative_noether.tex` の実restriction、Rainsのdirected生成系のforward RHom比較、cotwistの係数線H=R¹h_*O、曲線側のgraph核認識、中央線のunit-cone写像と垂直接線の同定を独立点検した。被約U*上で既存の束の射の等式を検査した後、局所分裂する商列で非被約基底も含む任意基底変更を得る。Keelerの相対THCR定理、Iの整種数一曲線の二重切断環補題、二中心元の持上げ、p₀近傍の実atlasからの降下を適用する。Iの全証明やRains構成全体を一から再検証したものではない。

これらの既存入力の証明と限定したAI点検を保持し、上記の相対cohomology・section復元へ接続する。固定点・Artin基底での結果と、任意の動くNoether基底に対する新しい証明を区別する。

**二次積による臨界スキームの復元。** `kuznetsov_gluing_boundary.tex` の局所Ext・Poisson pairingに加え、普遍mutationの係数線、二次積の相対関係写像、Jacobian行列との同定を複数のAI担当が独立に点検した。余核 `I_Z⊗L³⊗(det V)⁻¹` と `Fitt₁(coker μ₁₁^sym)=I_Z` により、節点・尖点の局所長一・二を含む臨界スキームそのものを復元する。二次軌道束の `c₁=6L, c₂=67`、判別式によるlength Z=12、(-1)曲線からのHomの全域的な非跳躍も確認した。

**三次軌道の全cohomologyと相対層。** `kuznetsov_gluing_cubic.tex` の二回転の点層表示、Serre coevaluation、全シフト、逆順の実Yoneda合成、補助三角の境界写像の単射性を複数のAI担当が独立に導出・点検した。pとBertini像が異なる場合の点idealの境界、像が同じ場合のSerre双対と非零Poisson切断による同型を照合し、滑らかな二捩れ点も含めて検証した。非臨界点では `B₃(p)=C⁷[0]`、臨界点では `h⁻¹=2, h⁰=9`、他の次数は零と確定した。相対複体自体は階数七のtorsion-free層で、臨界点での最小解消 `0→R²→R⁹→B₃,p→0`、ファイバーの負ExtがTor₁であること、`Fitt₇(B₃)⊆m_p²⊊I_Z` も独立に点検した。反標準heartや残余Serre周期をこの三次計算の入力にしていない。

**全非臨界点の全次数消滅と各ファイバーの強Noether性。** `kuznetsov_gluing_noncritical.tex` では `N_p=i_*O_E(p₀−p)` とRainsの貼合せを構造対象付きで比較し、Noetherなbounded heartとσの完全性を得る。整な反標準類Qのnef性、`Ext^{>0}(θᵐO,O)=0` への適用、全次数の階数 `1+m(m+1)/2`、任意導来基底変更と両立するベクトル束を複数のAI担当が独立に点検した。三次計算と合わせて `V₃=⋂ₘVₘ=X\|Z|` を確認した。中心正則元とTHCR商、Keelerの一般Noether係数基底への適用、全次数ごとに有限であるg進初期項消去により、各B(p)の左右強Noether性を証明した。Rains Theorem 11.31/Remark 1、Corollary 11.9、Propositions 11.11・11.19–11.20、Definition 12.1、Proposition 13.1・13.4/Corollary 13.5/Theorem 13.7、Theorem 16.2/Proposition 16.7/§16.4と、Keeler Proposition 7.3/Theorems 7.13–7.14の一次本文・仮定を確認した。詳しい頁と適用範囲は [文献と依存](../research/literature.md) を参照する。

**七対象によるcompact・classical・strong生成。** `kuznetsov_gluing_generation.tex` で、窓の周期 `S_K⁶=[10]` をInd圏へ拡張し、七対象への直交を全整数軌道への直交へ移す。曲線への制限を消して中心元gを可逆化し、rank一の像のChern類とnef性からg局所化heartのExt²を消す。完全なtelescope局所化と有限振幅評価により、unbounded複体の各cohomologyも直交することを証明する。最後に残余Serre周期との矛盾で零と判定し、dg Moritaとsmooth diagonalでstrong生成を得る。三担当が独立に論理を点検し、Rains Lemmas 11.18・11.21・17.11、Corollary 17.12、Proposition 17.13の一次本文と適用を確認した。bounded圏上の検出だけからclassical生成を推論していない。

**生成次数3・関係次数8の一様表示。** `kuznetsov_gluing_presentation.tex` の曲線pencil列、評価核のfiltration、`M_n C₂=M_(n+2)`（n≥7）、最初の一文字による自由代数kernelの完全列、正則中心元の持上げ、各次数の局所分裂とNakayamaを独立に再導出した。任意基底変更での関係束の同定と三次の最小生成元条件τ²P=Pも確認した。大きな関係行列を計算して上界を推測した結果ではない。

**根対象と指定heartの非豊富性。** `kuznetsov_gluing_root_hearts.tex` ではRains Theorem 11.31の生成元比較から `det Li* M=O_E(c₁M) q^(χ−rk)` を導き、点の移動の符号とrootのEuler条件を確認した。Rainsの同一軌道上の二点blowupによる球面層、coherent heart間の線束Morita、rank零のChern類不変性を一次本文で確認した。元の構造対象に戻したχ=−1、全gⁿ引戻しで非零な拡張類、古典(-1)曲線上の点の同定を複数担当が独立に点検した。別heartのAbel実現の不存在は主張していない。

以上の構造的証明と一次資料への適用の点検を保持する。全次数集中、相対有限表示、七対象生成、中央曲線商と普遍Noether性を、動く非臨界族の相対復元の入力とする。相対χ・section同値・Abel降下は上記の二節で固定XのU₀全体について証明し、その任意Noether基底変更も扱う。Rainsの指定heartの非豊富性は、別のsection heartの存在と両立する。全chartの同一視と全nc族への降下は、この固定Xの実現からは結論しない。

**全点の変形・点開部分保存同値の点検。** `kuznetsov_gluing_deformations.tex` と `kuznetsov_gluing_point_equivalences.tex` の証明を執筆し、別担当が独立に点検した。三角対角からのHH完全三角、全点でのHH⁰/HH²、例外対象の持上げ、残余比較核の剛性、全通常Artin変形の実復元を確認した。相対点開からの古典同型、基点のcross-Homによる線束回収、全導来圏への拡張、relative Projの向き、相対HH⁰による充満忠実性も点検した。Kuznetsov Theorem 7.7/Remark 7.8、Bondal–Orlov Theorem 3.1、Stacks Tags 0C6J・01QJのrelative Projとsection復元を一次本文で確認した。形式証明器・人間の通読・包括的新規性確認は未実施である。既存の大規模orbit計算は再実行していない。

**相対点族とAbel降下の既存確認範囲。** `kuznetsov_gluing_relative.tex` と `kuznetsov_gluing_nc_chart.tex` の証明を執筆し、別担当が独立に点検した。相対基点のdet V=z*L、N^canの正規化、任意平方零idealに対する点開埋込み、非被約基底上のAbel右射影の随伴射、古典Isomに関する自然性を確認した。三角dg族の対角解消、実companion chartからの共通étale近傍、反標準軌道による標準aisleの認識、heart制限と導来延長のcoherence、Abel族とperfect核の有効降下、内在的反標準環の有限表示も独立に点検した。Toën–Vaquié、Altman–Kleiman、Orlov、Bondal–Orlov、Mattis–Weißの一次本文で使用箇所と仮定を確認した。形式証明器、人間の通読、原稿全体の再監査、包括的新規性確認は未実施である。今回、既存の大規模orbit計算とQQ関係行列消去は再実行していない。

**保持する厳密計算と既存の点検。** `verify_kuznetsov_plucker_hilbert.py` を実行し、N=3,…,7の全関係QQ消去との一致と、五種の二次transvectant共通核の比較が全てPASS。平方零括弧商の表現分解、全多重次数の有限和、三角形socleと非level性の証明を別担当が独立に点検した。固定曲面の点gluingについて、単純対象モジュライへの開埋込み、相対Abel族の左右射影、例外断面上の線束次数とgerbe中立化を独立に点検した。Toën–Vaquié、Altman–Kleiman、Bedratyuk、Hering–Howardの使用箇所と適用範囲を一次資料で確認した。μ4では関係次数6の全orbit・全鎖検査・NC二次正規化を実行し、保存した五段核の独立checkerも複数担当がPASSを確認した。三次残差を許す抽出補題、単元minorによる持上げとGalois共役の証明を独立に点検した。実値と再現手順は「μ4三点の実四次非消滅」を参照する。形式証明器、人間の通読、原稿全体の再監査、包括的新規性確認は未実施。

種数9/40・全二次rank2の既存三checkerの成功結果を保持する。行列正規化の高さ2・CM性・錐の正規性、導手、弱三次曲面模型、方向忘却の閉埋込み、有限例外の証明を保持し、その全再実行・原稿全体の再監査は行っていない。

相対長さ5には、現行原稿の四次切断と短い例の非零証明書を入力として使う。μ4三点でも同じ長さ5を証明し、全orbit再生成と独立gaugeを確認した。上流全構成の一括再検証、形式証明器、人間の通読、外部査読、包括的新規性調査は未実施である。以下は現行の再現資産が保持する入力と既存の確認範囲であり、全てを今回再実行したという意味ではない。

### 保持する入力と既存の確認範囲

短い例の幾何入力証明書は9,813 bytes、SHA-256 `be2980a59ef6c5a277f475447c371817fd64a0e3fe5dd5c58aaaefc6b2794b0d`。現行の五段核証明書は56,993 bytes、SHA-256 `e7a43670a258e63ca93ee5f31d5a956636fb1e1ef1216d51c5000d274c301f7a`。生成時の経過秒数は保存データから除いたため、数学的係数の比較は実行時間に依存しない。正規化・JacobianのQQ小行列式、三次補正を含む標数0移送、長さ5への帰結は複数のAI担当で独立に点検した。形式証明器・人間の通読・外部査読による確認ではない。


次数2 Fermatの全nの厳密な同時固定環、サイクルの交代化、三角形の積の恒等式、Jacobian指標の消滅、sourceの自然なPoisson錐同定、targetの同変形式座標、Nakayamaによる全高次項の決定を独立AI監査した。N≥4の冪零指数NとN=3の例外指数4、非零となり得るグラフ型による張り方と基底の独立性の区別も点検した。零二次方向では偶固定環の三型、長さ・socle・非定数形式曲線の判定、μ₃同変な枝、四次・六次障害の座標補正を独立AI監査した。四次shadowのr+2精度補題、逐次gauge補正、v₃の不寄与、Ku固定arcからの商障害、Ψ逆のh³係数も点検した。これは形式証明器や外部査読による検証ではない。

保存証明書の生成時には、構造checkerに加え、幾何入力・五段核・正規化小行列式・点入力MFのcheckerがcanonicalファイル上で成功した。実orbitの全鎖検査を有効にした入力からの再生成と、独立checkerによる同じ四次非零値の確認も行っている。今回の再実行範囲は本節冒頭に記す。

曲面の全係数Hessian公式について、一般一節点を支配する3点共線配置、AKOの任意distinct点に対する強例外列、弱del Pezzoの反標準消滅、相対有向bar解消とperfect cornerの自由性、古典unit正規化、Poisson格子の同定、Jacobian像の飽和性とDVR付値の降下を独立AI点検した。任意の拡大体に既存普遍性を暗黙に適用せず、関係次数までの有限個の操作を有限型近傍へ広げ、滑らかな複素閉点での比較と二次差の代数性を使う。弱特殊ファイバーのAbel heartやshadowの同時解消は仮定しない。AKO Theorem 2.5（著者版p.7）とDolgachevオンライン稿 CAG.21.pdf §8.3、Lemma 8.3.1・(8.13)・反標準模型（本文p.419,425）を一次本文で確認した。

次数1の較正は、実際の8点模型の関係次数6までの積をQ[h]/h³上で再構成して行った。canonical CLIでも再実行し、Jacobian階数15、δ₂=H₁≠0、R₁≠0、s=0を確認した。保存証明書は120,295 bytes、SHA-256 `44861332e2d32678eeeeaf7c4c55bbfe8278daa7a3a6317b361797de72d8eca9`。全3jetの核、古典minor階数22、f₁=vFとδ₂−H₁=wFの全係数恒等式・非消滅を、元のreducerを再利用しないstdlib checkerでも独立に検査して成功した。QQの巨大な全鎖写像の再展開は省き、一般縮約証明と同じ入力の有限体全鎖検査を用いた。次数2のlegacy7点模型はQQの全鎖検査を有効にし、関係次数4、21×22核、Jacobian階数16、δ₂=Hess/8≠0を確認した。後者の大きな出力は再生成可能なので収録しない。

一般多項式延長とこの有理較正から、次数1の全係数式δ₂=H₁が従う。次数2は延長と既存の一意性から決まる。一般階数3・6とNakayamaによる同時固定環の長さ3・4、短い次数1の例の実際の二次消滅も依存を照合した。これらの一般証明と一例の計算、独立AI点検、形式証明器による検証は別の状態である。

多重巡回SODと有限群同変companion、相対filtered HPからの全nのHessian二次差、Fermatの全二次式・d1全nの厳密な同時固定環、d1三様体の一般閉点での無標識Ku不一致の独立AI点検結果を保持する。d2の同時固定環は上記の全次元定理に統合した。無標識不一致ではnc-cubic固定v95の `nft:thm:triple-kernel` の本文と古典Torelliへの適用範囲を再確認した。d1普遍Jacobian加群の反射性、実曲面判別式の既約性とresultant因子の指数3、一般節点DVRへの延長判定も独立に点検した。Wahl (1979) pp.44–47のA₁同時解消を一次資料で確認し、根格子と曲面格子の差は本文に直接証明した。

`verify_kuznetsov_multicyclic.py` はn=2,…,9の二次指標、全係数の活性Hessian/Jacobian恒等式、平方零環のPlücker乗法の有理数階数とHilbert関数(1,6,14,14)を検算し、全項目が成功した。`verify_degree_one_nodal_extension.py` はPython 3.12.14・SymPy 1.14.0で、rank小行列式256、節点とcuspにおける判別式消滅位数1・3、12パラメータchartのJacobian、節点値H₁=1/2・R₁=−8、根格子の係数比較を厳密に検算した。有限例の計算を全nのカテゴリー的周期比較や一般の反射性の機械証明とは扱わない。

恒等に還元する生成元変更での対称化共変性をmod h³で証明し、`extract_shadow_jet.py --self-check` で両次数の実際のh依存生成元変更後の核を再計算した。可換な逆座標置換との一致、標的基底変更への不変性、Heisenberg模型の三次異常h³z²/6と古典変更での二次異常h²z²/6を厳密に確認した。これによって二次類には古典正規化だけで足りることを点検し、全高次の正規化不要とは主張しない。

全nの通常Kuについて、sector算定・rotationのcohomological共役作用・weighted residueと完全対による幾何KS・実同値双加群のArtin持上げ・full block降下・étale局所復元の証明を原稿へ統合し、独立AI点検を行った。三様体ではnormal複体から制限写像の純Poisson核を別に確認した。BFK、Tu (1986)、Orlov、Căldăraru–Tu、Calaque–Rossi–Van den Bergh、Kuznetsov、Dell–Jacovskis–Rotaの指定一次箇所を確認した。nc-cubic固定main `eae13561a7c92c367ba6aa3983e743ea1e2b8cdf`（v95）の三重積の最大小行列式ideal (λ)を使う非実現系を追加した。これは上流研究の全証明・全原典の独立再監査ではない。

曲面の現行結果として、反標準一次部分B₁≅T_PZ_p・全次数の有限乗法複体、幾何学的Poisson方向の係数6、生成元の二次補正、正規形生成元からのshadow回収と二次座標補正、d1共変式の補助族s=−7/8の滑らかな零方向を本文へ統合している。実際の二次差はs=0であり、補助族と混同しない。これらの証明は内部で独立に点検した。相対解消と体上の絶対大域次元、Aᵉ双対とR双対、右加群積とword順序の違いを確認した。AKOの三頂点・tail、Lowen–Van den Berghの自然比較、Kellerの逆双対化・逆Serre・tensor構成は一次資料で照合した。

以下の既存曲面計算とrotation checkerの成功確認を保持する。本版では既存の数学checkerは再実行していない。保持する確認範囲は上の段落に示す。下表の既存checkerはPython 3標準ライブラリだけを使用する。

| 計算 | 実行・確認した内容 |
|---|---|
| `verify_rotation_deformations.py` | 両次数の三様体の全sector次元とHH²=35・20、幾何34・19、bivector3・6、normal余核1。d2の6変数Plücker二次式のHessian det=−1。n=2,…,12で低次sector・固定HH²=b_(n,d)・余分方向がn3だけ・residueの整数条件。標準ライブラリの厳密整数／有理数演算で成功 |
| `verify_degree_one_exceptional_null.py` | Q(r), 50000r²+500r+1=0上の二つのsyzygy、無限遠判別式、法11Bézout、GL₂微分の小行列式、R₁非零性。両複素埋め込みの滑らかさは本文のresultantの議論を用いる |
| `verify_kuznetsov_gluing_poisson_scale.py` | 三次形式10基底×3mutation関係、3chart×10基底のLaurent恒等式、方向Q/6、核・余核の係数6。有理数上の一次恒等式 |
| `verify_kuznetsov_orbit_compute.py --full` | Q[h]/h³上のB₁全cocycle・全d²と、d2の9個・d1の4個の全順序積の閉性。F_1000003[h]/h³上のC₂全d²、特殊ファイバーのH⁰次元7・4、他cohomology消滅、古典乗法階数6・3、一次交換子階数1・0と選択方向の一次中心性 |
| `extract_shadow_jet.py --self-check` | 既知PBW中心商二例の22×23／21×22の対称化行列から中心記号のh²までを厳密回収。h依存の標的基底・生成元変更、対称化異常の正確な次数も照合 |
| `verify_degree_one_candidate_geometry.py` | 既存二族の普遍syzygy、平滑性除外値、補完3例、一般階数3の小行列式8100。全s定理は新しい二次体の例と組み合わせる |
| `verify_finite_families.py` | 回収ベンチマークの依存となる全係数PBW overlapとCasimir中心式、両重み・停止性を有理係数多項式環で再検算 |

orbitの有限体計算を標数零の二次乗法係数の出力へ読み替えない。曲面の全係数公式・多項式延長・d1のs=0は上記の一般証明と有理較正によって決定した。短い零方向の四次非消滅は別の実計算と持上げで証明した。二次の零方向だけから高次の同時固定変形の存在は結論しない。高次元の一般係数公式は未決定である。

orbit checkerは `verify_kuznetsov_gluing_normal_form.py`、点配置の `verify_surface_kuznetsov.py` などの既存helpersをimportする。配置の一般位置、普遍行列式・slice階数・tail jetの関連証明書もこの実行で再検算される。shadow抽出CLIは、三つのN×(N+1)行列をキー `matrices`、z²列の0始まり番号を `z2_column` とするJSONを受け取り、z²係数1/2の核の三つの係数列を返す。一般の入力行列を自動で生成する機能とは区別する。

**組版の確認状態：** v0.53（2026-12-01）の現行四稿のLuaLaTeX・latexmk組版は成功した。I・II・III・IVはそれぞれ231・44・258・145頁（計678頁）で、各PDFと同名のSyncTeXを生成した。四稿とも最終ログで未解決参照・未解決引用、重複ラベル、Overfull、欠落文字、fatal errorはない。非致命的なフォント・LuaTeX-ja等の通知は下記に区別する。PDFと組版中間物はGitで追跡しない。

変更箇所とその周辺の計62頁をPNGへ描画し、rootと担当AIが各画像を実際に表示して目視した。対象はIの1・229–231頁、IIの1・42–44頁、IIIの1–2・6–10・15–19・69–85・236–245・248–258頁、IVの1・143–145頁である。概要・導入、節点四候補、尖点の非被約導手・五つのFitting ideal・同変三行・十二の加群表示、残余blow-upと全長、全臨界弧のSmith上界、第四軌道のtorsion、課題・文献について、欠字・はみ出し・数式や表の破綻・読解を妨げる分断は見つからなかった。新しい表・証明の主要頁は個別PNGでも読んだ。これは全678頁の画像通読ではない。

VS Code UI・SyncTeXクリック・形式証明器・人間の通読・外部査読・包括的新規性調査は今回実施していない。

既存の同変古典復元、周期・Torelli、Fermat全tensor、一般全枝分離、一般節点延長判定の証明と計算資産は保持する。上流の全構成を今回再検証したとは扱わない。

既存の証明点検の対象は `finite_normalization_boundary.tex` であり、一般有限正規化・最大有限locus・粗零切断の逆像、次数1の正則不変量とmonic五次模型・零切断上の五枚・形式分裂、次数2のtrace不変量・接線素因子・符号二次体からの欠落分岐点を内部で独立に点検した。接線因子から古典係数空間への優勢性と、余接加群の支持の有限像によって全零切断へ結論を延ばす段階も確認した。正規化と粗射の基底変更を無条件に交換できない反例を含める。最高活性二係数商の形式模型1+3は研究ノートで証明し、全モジュライへの移送は未証明と区別した。Stacksの正規化・Zariski主定理・DVR特殊化・Hensel持上げの一次本文と、固定PoissonDPの全商表示・一般自己同型群を照合した。

既存の一般次数5・4、中心torsor・全lower・全同値商、一般S₅・S₄と符号二次体、Poisson shadow・粗空間・解消の点検結果は保持する。上流の全PBW・AS分類・Noether降下・全Abel比較を今回すべて再検証したとは扱わない。

計算資産12本は2026-11-20に成功した結果を保持する。既存の両shadow計算の実行記録では、既存の一般判別式・有限体Bézout証明書・符号二次体に加え、次数1の零係数での五次式分解・非零判別式・二次Hensel jet、次数2の全binary quartic trace不変量・活性三次特性多項式・接線判別式の横断例・四つの逆関係Jacobianの厳密検算に成功した。importされる既存 `verify_cubic_top.py` も同時に成功した。既存の計算コードは変更していない。既存の周期計算4本の直近の成功確認時にはimportにより `verify_degree_one_curve.py` と `verify_degree_one_integral_curve.py` の検算も再実行され成功した。他の既存計算については直近の成功確認を保持し、今回の全再実行は行っていない。形式証明器による検証は行っていない。


- 原稿の主要証明を直接点検した。全Artin比較は引用する一次定理の仮定・射・係数環に照合した。
- 量子化のmonic分裂、QGr係数変更、Abel平坦性、次数スカラーの整合性、初commutatorと形式自己写像による全Artin普遍性を独立に点検した。相対augmentation Ext、形式一般ファイバーの中心、Veroneseの全持上げ、Serre周期からの次数分離の依存関係も点検した。
- HH¹による全自己同値剛性、framed群oid比較、Aut(X)の同変slice、形式粗商とArtin graded認識を点検した。stack化のArtin比較は有限忠実平坦細分と全Čech環がArtinであることを確認した。
- 固定元のOre局所化・重なり・有限Čech、飽和性・正周期豊富性、RHomの有限自由模型、対角dg加群のcompact持上げを点検した。Artin族のsmoothnessはdg加群の冪零持上げから証明する。Serre存在・HH¹対角剛性、有限鎖formalityによるambient CY同型を独立に点検した。
- 有限型族について、補助次数によるグラフ式の停止、任意係数上のPBW・monic分裂、滑らかな古典点、全非零hでの中心と小行列式による任意基底変更を点検した。明示的potentialの有限自由対角複体・Hessian自己双対性と、中心差のKoszul解消による絶対bimodule CYへの移行も独立に点検した。
- 分離型有限族の相対加群双対、torsion導来関手の比較、非有界局所化、χ・Serre消滅、compact生成・proper性・基底変更を独立に点検した。有限windowには全変数を正の補助重みとするKoszul持上げを用いる。相対Serreは左右共通の局所化bimoduleの双対から合成まで両立する形で証明した。正周期の有限開条件と任意基底変更後の豊富性も点検した。
- 次数2の一般楕円型topについて、有限AS正則開条件、相対potential複体、全lower係数のPBW、次数6以下の有限中心行列、topだけに依存する分母、中心元の普遍正則性と任意基底変更を点検した。全体の中心を一定とはしていないことも確認した。強Noether性は次の相対曲線構成で別に証明する。
- Artinのcompact持上げと相対Serre対角剛性を独立に再点検し、既存の仮定下で成立することを確認した。後者には導来結合律と、既に存在する対象の間の射をHH¹で持ち上げるという区別を明記した。
- 楕円型のpoint curve解消、σの正則延長、degree1・2からの生成、中心元の零像、相対THCR同定、任意noetherian基底変更後のNoether性、全nのCY・相対tails・有限窓を独立に点検した。Keelerの訂正を含む一次資料の適用条件も確認した。
- 楕円曲線の二重切断環のNoether性を、右イデアルの評価像の安定、Keeler Theorem 1.5とErratum Theorem E2.5による一様消滅、有限幅の行・列の有限生成から証明し、独立に点検した。評価元の係数加群のflat性やsaturationを仮定しないこと、任意の非被約noetherian基底にも適用できることを確認した。二つの中心正則拡大とfiltered PBWによる `B^op⊗B` の普遍的なNoether性も点検した。
- 両次数の分離型族と一般楕円型族について、全n≥2で、各構成族内の任意の滑らかな可換点の有限型開近傍にsmooth proper性を証明した。二重tailsのMorita模型と対角、平坦syzygyを持つ有限部分解消、相対Serre双対による逆向きHomのperfect性、HH¹消滅による右逆の持上げと有限支持の除去を点検した。反標準豊富性の開条件との共通部分ではnc del Pezzo条件が成り立ち、幾何学的coherent圏のホモロジー次元はnである。任意の有限hでsmoothであるという主張ではない。
- 一つのhを持つ中心商族のPoisson Kodaira–Spencer階数がh=0で高々1となる命題を点検した。全Poisson接空間の次元nまたはbinom(n+1,2)との比較により、これらの族自体は可換点のsmooth atlasではない。これは有限族の存在・smooth proper性と両立する。
- 基礎的なPython計算資産について2026-11-20の成功確認を保持する。分離型族の計算では167種類の単語簡約を使用した。Sklyanin中心元は全係数の自由代数恒等式、次数1の中心jetは明示したmod h⁶の全係数恒等式として検証した。全top曲線の二つの計算では、尖点・非被約ribbonを含む普遍恒等式を確認し、shiftの非自明性を検出する項目だけ有限jetと区別した。
- 次数1の有限開・相対CY・普遍PBW・23未知数の中心構成を独立に点検し、変数変換の全係数恒等式の計算を実行した。相対曲線の両chart、次数1線束、有限被覆の全逆像での縮小、全次数生成、中心の零像、忠実平坦降下、偶数Veroneseによる積Noether性、全nのtailsと有限窓も独立に点検した。
- 両次数の同時ambient表示を独立に点検した。次数1のΔを除くAS開と明示的主開、次数2のMori–Ueyama条件と明示行列式g₂、全体ファイバーの一定Hilbert関数からの普遍平坦性、全一次中心商を確認した。行列式のtensor縮約・Hessian係数・活性3×3行列への帰着も照合した。続く同時中心の構成では、両次数の全可換係数・全方向について有限中心元と普遍正則性を証明した。有限基底上の相対tailsには、以下の独立したNoether性・相対対角の証明を用いる。
- 本版の組版にはTinyTeX v2026.11のLuaHBTeX 1.24.0・latexmk 4.88、LuaTeX-jaと原ノ味フォントを用いた。必要なパッケージと和文フォントを備える環境で再生成できる。和文倍率・addjfontfeature・分数記法・旧式フォント命令・数式フォントのサイズ代替に関する非致命的通知に加え、最新arrayに対するLuaTeX-jaの追加patchで `lltjp-array: patch FAILED (\@tabular 2)` が表示される。先行する必須patchと組版は成功し、欠落文字や確認頁の組版の破綻はない。VS Code設定の検査とrecipe相当CLIは確認済みだが、VS Code UIのビルド操作とSyncTeXのクリック動作は実行していない。
- 相対中心持上げの同じambientへのgauge同定、中央差Koszulによる絶対CY、Dolgushevの絶対定理と体積の重み射影、有限余核の局所化を独立に点検した。次数2は普遍係数上の層の単射性・中心部分束・方向空間上のH¹消滅とproper降下を点検した。次数1は23未知数局所中心・普遍jet・高次H¹消滅・Artin–Reesによる有限代数化を点検した。普遍係数上の中心の計算と、特殊ファイバーの中心が増えることを区別している。
- 同じ有限中心商族からの全Artin比較は、DDL Proposition 4.4の仮定、flatな構造対象、初交換子、同じ全形式環の自己写像という順で点検した。有限基底上のtailsのsmooth proper性は、このArtin比較に仮定していない。
- 全top曲線の二つの節を独立に点検した。次数2の有限平坦二重被覆・trace分解・ribbonのO(−2)・任意基底変更、次数1の階数2被覆・尖点を含む曲線・無限遠Cartier因子と次数1線束を確認した。全次数生成と中心の零像、Keelerのample filter・訂正込みFujita消滅から、全top・全lower・全nの強・積Noether性へ移る論理を点検した。
- 次数別Krull交叉によるJacobson根基からのNoether持上げ、完成＋頂点外の有限積の忠実平坦性、方向解消のproperな悪条件像の除去を独立に点検した。環全体の完成と次数付きの係数変更を区別し、方向解消そのものを平坦と仮定していない。
- 次数零の有限三項Hom複体によるファイバー別projective性、全方向ambientの有限対角解消、被約な普遍基底上の最低次数線束・左右作用と任意非被約基底変更を独立に点検した。零方向のKoszul最小解消への有限スカラー消去、有限compact窓、相対tails・Serre、二重対角とHH¹を使うsmooth properな有限開近傍まで、依存関係と循環がないことを点検した。
- 有限型V上でVeroneseの有限斉次表示、具体的なVeronese/tensor関手によるtails復元、compact軌道上だけのSerre比較、有限高切断でのfppf降下、Isomと逆写像の有限方程式、重み±1の行列成分による強Z次数付けとアフィン商を点検した。n≥3の元のBへの持上げとは区別している。
- 非零方向上で完全対称化の活性filtrationブロック、最高記号の非零性、中央P上のファイバー自由性、被約普遍基底でのC_mの一定階数とP-加群分裂を点検した。固定qの交換子行列とδ_q/hの古典還元から、全smooth f・全非零rayについて低次数中心開の非空性を証明した。全中心最小性や具体的な最大小行列式の一括計算は行っていない。
- smooth properなdg模型のHochschild複体のperfect性・基底変更、単位coneのTor振幅下界、非被約係数へのHH¹消滅を点検した。安定化群の単位余接加群、群の平行移動、ファイバーによるunramified判定から全同値スキームのquasi-finite unramified性を点検した。この段階のunramified性だけからsourceのflatnessやatlasを推論していない。零切断全体を保つ近傍上のsmooth atlasには、後述のCasimir Jacobianによる別証明を使う。
- Stacks Tags 06PH・0BDI・0BCD・02G8・02GF、およびAMU2025のarXiv原本Corollaries 4–5を一次資料で確認した。AMU2025の体上の多項式Veronese持上げを新規結果とはしていない。
- 全係数基底の横断sliceについて、実際のclassifying mapの余接空間が可逆であることと形式自己写像の逆写像補題を照合した。全Artin射の一意性から可換矢の完成を計算し、source・targetのsmoothnessを独立に点検した。可換零切断の幾何学的saturationと方向イデアルの一致は別々に証明した。
- 非空稠密開のfull群oidについて、一般平坦性を全sourceに適用してから幾何学的ファイバーの単位を平行移動する順序を点検した。DM性、次元、慣性の有限化・平坦化、gerbe判定と粗空間のsmoothnessを独立に点検した。零切断を残すatlasや全モジュライ内の開性はここから結論しない。
- 通常graded同型からの射の単射性、基本シフトの持上げに使うperfect bimoduleとHH¹剛性、HH⁰による既定の還元への調整を点検した。fppf有限データの降下による極限保存、可換特殊ファイバーの全framed変形の完備局所有効性、構成モデル間の射の有効性を区別した。任意の許容族の混合同値層を得た後は、可換特殊ファイバーを持つ任意の既存M(R)族との同値も有効化する。全Mに無条件のformal GAGAを主張するものではない。
- 形式的普遍性と単位でのsmoothnessだけでは対象側のfull atlasを得られない群スキームの反例を点検した。非平坦な追加安定化群が可換点へ特殊化せず集積することを、有限型行列条件と区別した。
- Stacks Tags 07VH・039M・0529・052A・01V8・04TK・06FI・04YW・06N3・0DUT・0DUW・06QJ・06QH・02HY・025G・06PL・07T0・07XPの該当主張を一次資料で確認した。新しいモジュライの構成には一般平坦性、群oid商、Keel–Moriを既知結果として使う。
- 方向解消上で中央部分の商が全体で束になること、除した交換子の線束の捩れ、全smooth係数・全方向の古典Poisson中心、悪い閉集合のproper像の除去を独立に点検した。これとH→Eの開性から零切断近傍全体の通常B認識、未商化のμ_r-torsorを導く証明も点検した。
- 非零方向のweighted-linear認識を低次数完全対称化の部分束と商で点検した。d1の二重交換子補正を含む反交換子公式、d2の次数3・d1の次数5の多項式比較、共通ambientと規格化中心の等式を独立に確認した。
- ambientの除した交換子とz²係数による分裂核、Casimir係数に沿う微分JΩ、例外因子上の恒等、proper押下、平方零中心差が厳密にI·P_eへ入ることを独立に点検した。実targetでの一意補正から(g,source)のétale性、全零切断近傍のsource・target smoothness、fullな有限型DM商を点検した。d2・n≥3の可換部分の特異性を保持している。
- 可換点の有限型étale sliceについて、classifying mapと実横断面に適合する完成環、étale locusの有限群不変affine縮小、任意基底の相対安定化群への単射、残余gerbe同型を独立に点検した。Stacks 039M・04YY・04XBの一次本文を確認した。
- `verify_formal_geometry.py` と一般点の次元式の n=2,3,4,5 の計算は同日の成功確認を保持する。モジュライの代数性や全一般次数の証明を有限例の計算実験で確認したとは扱わない。
- 全非可換ファイバーで、coherent/Ind圏・標準有界導来dg圏・有限窓のB∞比較を一次資料の仮定に照合した。滑らかなfull部分問題の接空間のHH²への単射、半連続性、HH²-torsor補正を点検した。次数2の二次Plücker障害からI₂*→HH³の単射を得る試験環の議論、実際に持ち上がる有限窓の第一Bockstein、方向解消上のd²=τAとproperな悪条件像の除去を独立に点検した。HH³消滅・一定次元性や任意dg対象の持上げを仮定していない。
- 任意M族の反標準環のNoether性・有限表示を周期Z-代数から導き、DDL Corollary 3.16のtails-projectivityを確認した。負のHomには相対Serreと有向ACMを使う。混合同値層、U→Mの表現可能な局所有限表示monomorphism、全Artin比較からの開埋込みを独立に点検した。任意剰余体K/Cには係数体切断と有限分離拡大による有限étale降下を使い、無限代数閉包をfppf被覆にしていない。
- 普遍全同値スキームの被約性から重み付き線型性を延長する議論、対称化中心のmonic可換模型とsmoothな開条件、古典Isomへの有限閉条件による埋込みを独立に点検した。古典有限対角の入力はPoissonDP固定commitの定理9.2とLuna I §4 p.90で確認した。Keel–Mori、stabilizer preserving locus、粗空間のétale降下の適用条件を点検し、一般慣性の自明性・有限だが零切断では非平坦な慣性・実際の粗完備局所環を区別した。
- Lowen–Van den Bergh (2005) Theorems 3.1・4.1.3・6.1、Corollary 6.8、Lowen (2008) characteristic morphismのTheorems 3.22・4.18とRemark 4.20、Yekutieli Theorem 11.1の係数体条件を一次資料で確認した。Stacks 0321・04SZ・05W5・0DUA・0DUS・0DUEと、既存の02HY・04TK・0DUT・0DUWの適用範囲を確認した。
- 次数1の全lower復元、h=1での中心分母・線型ブロックの非消滅、depressed Poisson正規形と全同値商、両次数のS₅・S₄、次数2の符号二次体の捩れを内部で独立に点検した。次数1のαが全商の原始元であること、一般中間体・deck変換の不存在、分枝選択の最小拡大次数、次数1の根号復元の不存在も点検した。その有限計算証明書を保持し、今回の実行範囲は本節冒頭に記す。
- 形式証明器は使っていない。追加の中心分母・Noether開・smoothな開集合の最小非消滅条件の明示、構成族外の全O同値・低次数中心の増大層での基本シフト認識、全Mの代数性・全対象の被覆・成分数、および包括的な優先権調査は未完了。Keelerのmultiple divisors論文は書誌とabstractのみ確認済みで、本文定理の仮定・番号を推測していない。

## 保存と外部依存

GitHub mainが正本。PDF、ZIP、組版中間物、キャッシュは追跡しない。通常コミット・mainへのpushとhub更新にはGitHubの対象repoへの書込み権限が必要だが、組版・有限計算には認証不要。入力となる他研究の具体的commitと定理は [文献と依存](../research/literature.md) に記載する。
