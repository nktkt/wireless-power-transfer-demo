# 共振誘導結合によるワイヤレス電力伝送 (WPT) で LED を点灯させる理論

本書は「2 コイル + LED」の古典的なワイヤレス電力伝送デモを **理解し**、かつ **自作する** ための自習用教材である。
読者は学部レベルの物理・電気工学の素養 (Maxwell 方程式、RLC 回路、複素インピーダンス) を持つ前提とする。

---

## 1. 概要

### 1.1 ワイヤレス電力伝送 (Wireless Power Transfer; WPT) とは

WPT は、送電側と受電側の間に **金属的な電気接触を持たずに** 電力を伝達する技術の総称である。
代表的な方式は次のとおり。

| 方式 | 原理 | 距離 | 効率 |
|------|------|------|------|
| 電磁誘導方式 (非共振) | Faraday 誘導 | 数 mm〜cm | 低〜中 |
| **共振誘導結合 (本書の対象)** | LC 共振 + 結合 | 数 cm〜数十 cm | 中〜高 |
| マイクロ波方式 | 電磁波放射 | 〜km | 低 (近距離) |
| レーザー方式 | 光ビーム | 〜km | 中 |

本書で扱うのは **共振誘導結合方式 (Resonant Inductive Coupling)** であり、
2007 年に MIT の Kurs らが提唱した "WiTricity" の原理に基づく。

### 1.2 LED デモ装置の構成

最小構成は以下のとおり。

- **送電側 (Primary)**: 信号発生器 (または自励発振回路) + 1 次コイル $L_1$ + 共振コンデンサ $C_1$
- **受電側 (Secondary)**: 2 次コイル $L_2$ + 共振コンデンサ $C_2$ + LED (+ 整流回路)
- **空間ギャップ**: 数 cm 程度の空気層

1 次側を駆動周波数 $f_0 \approx 1\,\mathrm{MHz}$ で励振し、両 LC タンクを同じ共振周波数に調律すると、
コイル間の相互インダクタンス $M$ を介してエネルギーが効率的に移動し、LED が点灯する。

---

## 2. 物理原理

### 2.1 Faraday の電磁誘導則

Maxwell 方程式のうち、本現象を支配するのは Faraday の法則である。

$$
\oint_{\partial S} \mathbf{E} \cdot d\boldsymbol{\ell} = -\frac{d}{dt} \int_S \mathbf{B} \cdot d\mathbf{S} = -\frac{d\Phi}{dt}
$$

すなわち、閉曲面 $S$ を貫く磁束 $\Phi$ が時間変化すると、その境界線上に起電力 (EMF)

$$
\varepsilon = -\frac{d\Phi}{dt}
$$

が誘起される。1 次コイルに流れる電流 $i_1(t)$ が空間に作る磁場を 2 次コイルが掴むことで、2 次側に電圧が生じる。

### 2.2 自己インダクタンスと相互インダクタンス

$N$ 回巻き・半径 $r$ の円形コイル (短尺ソレノイド) の自己インダクタンスは近似的に

$$
L \approx \mu_0 N^2 r \left[ \ln\!\left( \frac{8 r}{a} \right) - 2 \right]
$$

で与えられる ($a$ は線材の半径)。
2 つのコイル間には **相互インダクタンス** $M$ が定義され、

$$
\Phi_{21} = M\, i_1, \qquad \Phi_{12} = M\, i_2
$$

の関係がある ($M_{12} = M_{21} = M$ は相反定理による)。

### 2.3 結合係数 $k$

$L_1, L_2, M$ から、無次元の **結合係数** が定義される。

$$
k \equiv \frac{M}{\sqrt{L_1 L_2}}, \qquad 0 \le k \le 1
$$

- $k = 1$: 完全結合 (理想変圧器)
- $k \approx 0.1 \sim 0.5$: 本デモの典型値 (疎結合)
- $k \to 0$: 結合なし

同軸に配置された半径 $r$ の 2 つの同一コイルを距離 $d$ だけ離した場合、遠距離極限では

$$
k \propto \frac{r^3}{(r^2 + d^2)^{3/2}}
$$

という双極子的な減衰を示す。したがって $d \gtrsim r$ になると $k$ は急速に小さくなる。

---

## 3. 共振の役割

### 3.1 なぜ共振が必要か

疎結合 ($k \ll 1$) では、単純な変圧器としての電力伝送効率は極めて低い。
なぜなら、2 次側に現れる誘導 EMF は $\omega M i_1$ に比例する一方、
1 次側自身のインダクタンス $L_1$ が作るリアクタンス $\omega L_1$ が電流を制限してしまうからである。

**共振を使うと、1 次・2 次の双方で「リアクタンス成分が打ち消し合い」、
残るのは抵抗成分 (コイルの巻線抵抗 + 負荷抵抗) のみとなる。** これにより小さな駆動電圧でも大きな電流が流せ、
弱い結合でも効率的にエネルギーを授受できる。

### 3.2 LC 共振の基本式

直列 LC 回路の共振周波数は

$$
\omega_0 = \frac{1}{\sqrt{LC}}, \qquad f_0 = \frac{1}{2\pi\sqrt{LC}}
$$

共振条件 $\omega = \omega_0$ では

$$
j\omega L + \frac{1}{j\omega C} = j\!\left( \omega L - \frac{1}{\omega C} \right) = 0
$$

となり、リアクタンスがゼロ・インピーダンスが純抵抗となる。

### 3.3 Q 値 (品質係数)

共振回路の鋭さ (エネルギー蓄積能力) は Q 値で測る。

$$
Q = \frac{\omega_0 L}{R} = \frac{1}{\omega_0 R C} = \frac{1}{R}\sqrt{\frac{L}{C}}
$$

あるいはエネルギー論的定義として

$$
Q = 2\pi \times \frac{\text{1 周期あたりに蓄えられるエネルギー}}{\text{1 周期あたりに散逸するエネルギー}}
$$

$Q$ が高いほど、共振ピークが鋭く、少ない励振エネルギーで大きな循環電流を確立できる。
本デモでは **空芯コイルで $Q \sim 100$〜$500$** を狙う。

### 3.4 帯域幅

共振周波数 $f_0$ 近傍での半値全幅 (FWHM) は

$$
\Delta f = \frac{f_0}{Q}
$$

$Q = 200$, $f_0 = 1\,\mathrm{MHz}$ なら $\Delta f = 5\,\mathrm{kHz}$。
したがって送受で $5\,\mathrm{kHz}$ 以内に共振周波数を合わせ込む必要があり、
**コンデンサの選定・微調整 (トリマ) が実装の成否を決める。**

---

## 4. 等価回路モデル

### 4.1 結合共振回路

1 次・2 次ともに直列 RLC とし、相互インダクタンス $M$ で結合した回路を考える。

- 1 次側: 電源電圧 $v_s(t) = V_s \cos\omega t$, 抵抗 $R_1$, インダクタンス $L_1$, コンデンサ $C_1$
- 2 次側: 抵抗 $R_2$ (巻線) + 負荷抵抗 $R_L$ (LED 実効抵抗), インダクタンス $L_2$, コンデンサ $C_2$

### 4.2 結合方程式 (時間領域)

Kirchhoff の電圧則より、

$$
v_s(t) = R_1 i_1 + L_1 \frac{di_1}{dt} + \frac{1}{C_1}\!\int i_1\, dt + M \frac{di_2}{dt}
$$

$$
0 = (R_2 + R_L) i_2 + L_2 \frac{di_2}{dt} + \frac{1}{C_2}\!\int i_2\, dt + M \frac{di_1}{dt}
$$

### 4.3 周波数領域 (フェーザ表現)

$i_k(t) = \operatorname{Re}[I_k e^{j\omega t}]$ と置くと、

$$
V_s = \left( R_1 + j\omega L_1 + \frac{1}{j\omega C_1} \right) I_1 + j\omega M\, I_2
$$

$$
0 = j\omega M\, I_1 + \left( R_2 + R_L + j\omega L_2 + \frac{1}{j\omega C_2} \right) I_2
$$

行列形式にまとめると

$$
\begin{pmatrix} V_s \\ 0 \end{pmatrix} =
\begin{pmatrix} Z_1 & j\omega M \\ j\omega M & Z_2 \end{pmatrix}
\begin{pmatrix} I_1 \\ I_2 \end{pmatrix}
$$

ここで $Z_k = R_k + j\omega L_k + 1/(j\omega C_k)$ (2 次側では $R_2 \to R_2 + R_L$)。

### 4.4 共振時の単純化

両 LC タンクが同じ $\omega_0 = 1/\sqrt{L_1 C_1} = 1/\sqrt{L_2 C_2}$ に調律されていれば、$\omega = \omega_0$ で $Z_k$ はほぼ純抵抗となり、

$$
V_s = R_1 I_1 + j\omega_0 M\, I_2
$$

$$
0 = j\omega_0 M\, I_1 + (R_2 + R_L) I_2
$$

2 番目の式から $I_2 = -\dfrac{j\omega_0 M}{R_2 + R_L} I_1$ を得る。
これを 1 番目の式へ代入すれば、1 次側から見た **反射インピーダンス** が現れる。

$$
V_s = \left[ R_1 + \frac{(\omega_0 M)^2}{R_2 + R_L} \right] I_1
$$

すなわち 2 次側の負荷が、1 次側には実効抵抗 $R_{\mathrm{refl}} = (\omega_0 M)^2 / (R_2 + R_L)$ として見える。

---

## 5. 効率と $kQ$ 積

### 5.1 伝送効率の導出

負荷で消費される電力は

$$
P_L = |I_2|^2 R_L = \frac{(\omega_0 M)^2}{(R_2 + R_L)^2} |I_1|^2 R_L
$$

電源から見た入力電力は

$$
P_{\mathrm{in}} = |I_1|^2 \left[ R_1 + \frac{(\omega_0 M)^2}{R_2 + R_L} \right]
$$

したがって効率は

$$
\eta = \frac{P_L}{P_{\mathrm{in}}}
     = \frac{(\omega_0 M)^2\, R_L}{(R_2 + R_L)\left[ R_1(R_2 + R_L) + (\omega_0 M)^2 \right]}
$$

### 5.2 $kQ$ 積による表現

$Q_1 = \omega_0 L_1 / R_1$, $Q_2 = \omega_0 L_2 / R_2$ および $M = k\sqrt{L_1 L_2}$ を用いると、
$(\omega_0 M)^2 / (R_1 R_2) = k^2 Q_1 Q_2$ が得られる。
理想負荷整合 ($R_L$ を最適化) の下で効率は

$$
\eta_{\max} = \frac{k^2 Q_1 Q_2}{\left( 1 + \sqrt{1 + k^2 Q_1 Q_2} \right)^2}
$$

に達することが知られている ($Q_1 = Q_2 = Q$ の場合 $U \equiv kQ$ と書いて **figure of merit** と呼ぶ)。
大きな $U$ の極限では

$$
\eta_{\max} \xrightarrow{\,U \gg 1\,} 1 - \frac{2}{U} + \mathcal{O}(U^{-2})
$$

近似として頻繁に用いられる簡易式は

$$
\eta \approx \frac{U^2}{1 + U^2}, \qquad U = k\sqrt{Q_1 Q_2}
$$

### 5.3 設計指針: $kQ \gg 1$

| $kQ$ | $\eta_{\max}$ (簡易式) | 実用性 |
|------|-----------------------|--------|
| 0.3  | 8 %   | ほぼ不可 |
| 1    | 50 %  | ぎりぎり |
| 3    | 90 %  | 良好 |
| 10   | 99 %  | 理想的 |

$k$ は幾何学 (コイル径・距離) でほぼ決まってしまうため、**高効率のためには $Q$ を稼ぐしかない**。
これが WiTricity 方式で太いリッツ線・空芯構造・低損失コンデンサが使われる理由である。

---

## 6. 実装例のパラメータ

### 6.1 目標仕様

- 駆動周波数: $f_0 = 1\,\mathrm{MHz}$
- コイル直径: $D = 10\,\mathrm{cm}$ ($r = 5\,\mathrm{cm}$)
- 巻数: $N = 10$
- 線径: $a = 0.5\,\mathrm{mm}$ (AWG24 相当)
- ギャップ: $d = 5\,\mathrm{cm}$

### 6.2 インダクタンスの概算

短尺ソレノイド近似式より、

$$
L \approx \mu_0 N^2 r \left[ \ln\!\left( \frac{8r}{a} \right) - 2 \right]
$$

$\mu_0 = 4\pi \times 10^{-7}\,\mathrm{H/m}$, $r = 0.05\,\mathrm{m}$, $a = 5\times10^{-4}\,\mathrm{m}$ を代入すると、

$$
\ln\!\left( \frac{8 \times 0.05}{5 \times 10^{-4}} \right) = \ln(800) \approx 6.68
$$

$$
L \approx (4\pi\times10^{-7})(10^2)(0.05)(6.68 - 2) \approx 2.94 \times 10^{-5}\,\mathrm{H} \approx 29\,\mu\mathrm{H}
$$

### 6.3 共振コンデンサ

$\omega_0 = 2\pi f_0 = 2\pi \times 10^6 \approx 6.28 \times 10^6\,\mathrm{rad/s}$ とし、$\omega_0 = 1/\sqrt{LC}$ より

$$
C = \frac{1}{\omega_0^2 L} = \frac{1}{(6.28\times10^6)^2 \times 2.94\times10^{-5}}
   \approx 8.6 \times 10^{-10}\,\mathrm{F} \approx 860\,\mathrm{pF}
$$

実装では **820 pF の C0G (NP0) セラミック + 可変トリマ** で微調整するのが定石。
高周波大電流が流れるため、誘電損失の小さい C0G/マイカ/フィルムを選ぶこと。

### 6.4 $Q$ と $k$ の見積り

- 表皮効果を考慮した $1\,\mathrm{MHz}$ での銅線表皮深さ $\delta = \sqrt{2/(\omega\mu_0\sigma)} \approx 66\,\mu\mathrm{m}$
- 巻線抵抗 (概算): $R \sim 0.5\,\Omega$
- $Q = \omega_0 L / R \approx (6.28\times10^6)(2.94\times10^{-5}) / 0.5 \approx 370$

結合係数は同軸 $d = r$ のとき $k \approx 0.2$ 程度が典型値。
したがって

$$
U = kQ \approx 0.2 \times 370 = 74
$$

$\eta \approx U^2/(1+U^2) \approx 0.9998$ と理論上は極めて高いが、
実装損失 (整流ダイオード・浮遊容量・放射損) を考慮すると 50 〜 80 % 程度に落ち着くのが現実である。

### 6.5 LED の扱い

- 直列整流 (全波ブリッジ + 平滑コンデンサ) → 直流 LED
- あるいは LED を逆並列 2 本にして交流点灯

LED の順方向電流は 10 〜 20 mA、順方向電圧は 2 V 前後。
2 次側の受電電圧が高すぎる場合は電流制限抵抗 (220 Ω 〜 1 kΩ) を入れる。

---

## 7. 回路図

```
                        Air gap (M, k)
                        ~~~~~~~~~~~~~~
  +---[ Sig Gen ]---+      (((L1)))   :   (((L2)))      +---[D1]---+---+
  |     ~ f0        |         |       :       |         |          |   |
  |   (Class-E or   |         |       :       |         |        [LED] |
  |    MOSFET drv)  |        === C1   :      === C2     +---[D2]---+   |
  |                 |         |       :       |                        |
  +-----------------+---------+       :       +---[D3]---+---[D4]------+
        GND                                              |
                                                        GND

  Primary LC tank           |  gap  |           Secondary LC tank
  (series or parallel)                          + bridge rectifier
                                                + LED (w/ opt. current-limit R)
```

### 7.1 Mermaid 表現

```mermaid
flowchart LR
    SG[信号発生器 / ドライバ IC] --> PT[1次LCタンク L1 C1]
    PT -. 相互インダクタンス M .-> ST[2次LCタンク L2 C2]
    ST --> REC[全波整流ブリッジ]
    REC --> SM[平滑コンデンサ]
    SM --> R[電流制限抵抗]
    R --> LED[LED]
    LED --> GND[GND]
```

### 7.2 送電側の駆動回路

- **簡易版**: ファンクションジェネレータ (50 Ω 出力) → インピーダンス整合 → LC タンク
- **実用版**: Class-E アンプ (1 個の MOSFET + チョーク + LC ネットワーク) で ZVS スイッチング、効率 90 % 超
- **自励式**: Royer 発振器 / Mazzilli ZVS 回路 (入手容易、調整ほぼ不要)

### 7.3 受電側のポイント

- 整流ダイオードは **Schottky (SBD)** を選ぶ (順方向降下 0.3 V、高速)
- 平滑 C は 0.1 〜 1 µF 程度 (小さめでよい、LED は電流 AC でも OK)

---

## 8. 安全と注意

### 8.1 発熱

- 大電流 (数 A) がコイルを循環するため、**巻線が発熱** する。連続通電時は温度監視を推奨。
- 共振コンデンサも高周波大電流が流れる。定格電圧・電流 (RMS) に余裕を取る (C0G が望ましい)。
- MOSFET は放熱器必須。

### 8.2 電磁界曝露

$1\,\mathrm{MHz}$ 帯は **ICNIRP 2010** および日本の電波防護指針で規制対象。
一般公衆の磁界基準値 ($B$ 磁束密度) は $0.1\,\mathrm{MHz}$ 〜 $10\,\mathrm{MHz}$ で概ね

$$
B_{\mathrm{limit}} \approx \frac{0.92}{f[\mathrm{MHz}]}\,\mathrm{\mu T}
$$

$1\,\mathrm{MHz}$ では約 $0.92\,\mu\mathrm{T}$。
LED デモ程度 (送電 1 〜 5 W) なら通常これを下回るが、**出力を上げる改造には測定器 (ループアンテナ + スペアナ) が必須**。

### 8.3 電波法 (日本)

- $1\,\mathrm{MHz}$ 帯の電波放射は総務省の **電波法** により規制される。
- 微弱無線局の範囲 (距離 3 m での電界強度が規定値以下) に収める必要がある。
- 実験をシールドルーム内で行うか、出力を 1 W 程度以下に抑えること。

### 8.4 スケールアップに関する警告

- 電力を上げると、$k$ の低下分を補うために 1 次側電流が急増し、**コイル / コンデンサが焼損** しやすい。
- 金属物体 (指輪、時計) が近くにあると渦電流で加熱する (IH コンロと同じ原理)。
- ペースメーカ等の医療機器への影響も考慮する。

### 8.5 感電

- 高 $Q$ 共振時、LC タンクの端子電圧は駆動電圧の $Q$ 倍に達する。$Q = 300$, 入力 $10\,\mathrm{V}$ でも **3 kV** のピーク電圧が現れうる。
- コンデンサの定格電圧に注意し、通電中は端子に触れないこと。

---

## 9. 参考文献

1. **A. Kurs, A. Karalis, R. Moffatt, J. D. Joannopoulos, P. Fisher, M. Soljačić**,
   *"Wireless Power Transfer via Strongly Coupled Magnetic Resonances"*,
   **Science**, Vol. 317, Issue 5834, pp. 83-86 (2007).
   DOI: 10.1126/science.1143254.
   MIT グループによる近接共振 WPT の記念碑的論文。$kQ$ 積の概念を WPT の文脈に確立した。

2. **N. Tesla**, *"Apparatus for Transmitting Electrical Energy"*, US Patent 1,119,732 (1914).
   コロラドスプリングス実験 (1899) およびワーデンクリフ塔計画に連なる、長距離無線送電の先駆的特許。
   本デモで用いる空芯高 $Q$ コイル (Tesla コイル) の原型。

3. **A. Karalis, J. D. Joannopoulos, M. Soljačić**,
   *"Efficient Wireless Non-Radiative Mid-Range Energy Transfer"*,
   **Annals of Physics**, Vol. 323, pp. 34-48 (2008).
   上記 Science 論文の理論的補足。結合モード理論 (CMT) による定式化。

4. **Sample, A. P., Meyer, D. A., Smith, J. R.**,
   *"Analysis, Experimental Results, and Range Adaptation of Magnetically Coupled Resonators for Wireless Power Transfer"*,
   **IEEE Trans. Industrial Electronics**, Vol. 58, No. 2, pp. 544-554 (2011).
   回路理論による WPT の実装的ガイド。自動周波数追従についても言及。

5. **W. C. Brown**, *"The History of Power Transmission by Radio Waves"*,
   **IEEE Trans. Microwave Theory and Techniques**, Vol. 32, No. 9, pp. 1230-1242 (1984).
   WPT の歴史的レビュー (Hertz → Tesla → Brown のレクテナへ)。

6. **Terman, F. E.**, *"Radio Engineers' Handbook"*, McGraw-Hill (1943).
   コイルのインダクタンス・$Q$ 値の実用計算式の古典的参考書。

---

### 付録 A: 主な記号一覧

| 記号 | 意味 | 単位 |
|------|------|------|
| $\omega$ | 角周波数 | rad/s |
| $f_0$ | 共振周波数 | Hz |
| $L_1, L_2$ | 自己インダクタンス | H |
| $M$ | 相互インダクタンス | H |
| $k$ | 結合係数 | — |
| $C_1, C_2$ | 共振コンデンサ | F |
| $R_1, R_2$ | 巻線抵抗 | $\Omega$ |
| $R_L$ | 負荷抵抗 (LED 等価) | $\Omega$ |
| $Q$ | 品質係数 | — |
| $U = kQ$ | figure of merit | — |
| $\eta$ | 電力伝送効率 | — |
| $\Phi$ | 磁束 | Wb |
| $\mu_0$ | 真空の透磁率 | H/m |

### 付録 B: 製作チェックリスト

- [ ] 1 次・2 次コイルの $L$ を LCR メータで実測
- [ ] 共振コンデンサを選定し $f_0$ を計算
- [ ] 両タンクを個別にスペアナ + ディップメータで共振確認
- [ ] 1 次を弱電力で駆動し、2 次の受電電圧をオシロで観測
- [ ] LED (+ 整流回路) を接続し点灯確認
- [ ] コイル間距離を変えながら効率特性を測定
