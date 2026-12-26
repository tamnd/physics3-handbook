---
title: Electron đi qua lá kim loại
source: content/Q1-modern-physics/11-matter-waves/03-dbw-thomson.md
source_hash: "3a568da2"
translator: agent
reviewed_by: ""
---

Davisson và Germer dùng electron chậm bật ngược ra khỏi mặt một tinh thể. Ở Aberdeen, George Paget Thomson và sinh viên của ông là Alexander Reid cho electron nhanh đi xuyên qua các màng mỏng [@thomson1927]. Trong bài báo năm 1928 của Thomson, electron có năng lượng từ 17 đến $\qty{61}{keV}$, và bước sóng của chúng ngắn hơn khoảng cách giữa các nguyên tử chừng năm mươi lần. Ảnh họ thu được là những vòng tròn, trông giống ảnh tia X của bột tinh thể. Mục này giải thích các vòng ấy và khớp các số đo của Thomson.

## Buồng chụp của Thomson

Buồng chụp năm 1928 là một ống dài có chân không thấp, @fig:dbw-thomson-camera [@thomson1928]. Một cuộn cảm ứng duy trì sự phóng điện trong ống A, tạo ra tia âm cực, tức là electron. Chúng đi qua một ống nhỏ B, rộng $\qty{0.23}{mm}$ và dài $\qty{6}{cm}$, rồi đập vào một màng mỏng ở C. Một tấm kính ảnh D đặt xa hơn $L = \qty{32.5}{cm}$ ghi lại chỗ chúng rơi xuống. Một màn willemit ở E phát sáng ở chỗ electron chạm vào, nhờ đó có thể kiểm tra chùm trước mỗi lần chụp.

::: figure fig:dbw-thomson-camera {fig=q1-11-thomson-camera width=0.9}
Buồng chụp của Thomson, vẽ lại và không theo tỉ lệ [@thomson1928]. Electron từ sự phóng điện trong A đi qua ống nhỏ B và màng C. Tấm kính D ghi lại các vòng ở cách màng $L = \qty{32.5}{cm}$; màn E cho thấy chùm trước khi chụp.
:::

Thomson đo hiệu điện thế bằng một khe phóng điện giữa hai quả cầu nhôm đường kính $\qty{4}{cm}$. Khe dài nhất còn phát tia lửa cho hiệu điện thế cực đại. Một nam châm đưa lại gần đường đi làm vết trên tấm kính dịch chuyển cả khối, nên các electron trong chùm có gần như cùng một tốc độ.

Các màng phải mỏng đến mức mỗi electron chỉ bị tán xạ một lần. Nếu không, theo Thomson, hình ảnh nhoè thành một vùng đen đều. Thomson ăn mòn lá nhôm trong dung dịch kali hiđrôxit cho đến khi nó trong suốt, và ông làm mỏng lá vàng trong nước cường toan. Kim loại trong những màng như vậy gồm rất nhiều tinh thể nhỏ.

## Các vòng từ nhiều tinh thể nhỏ

Xét một tinh thể nhỏ có một họ mặt mạng cách nhau $d$. Nó chỉ phản xạ chùm khi các mặt hợp với chùm góc Bragg $\theta_\mathrm{B}$, với $2d\sin\theta_\mathrm{B} = \lambda$ (@eq:xry-bragg). Chùm phản xạ quay đi một góc $2\theta_\mathrm{B}$. Trong một màng, các tinh thể hướng theo mọi phía. Trong số đó có những tinh thể đặt các mặt của chúng đúng góc, và các chùm của chúng lấp đầy một hình nón có nửa góc ở đỉnh $2\theta_\mathrm{B}$ quanh trục. Hình nón cắt tấm kính theo một vòng tròn, @fig:dbw-rings-powder.

Với electron nhanh, $\lambda \ll d$, nên các góc nhỏ. Khi đó $\sin\theta_\mathrm{B} \approx \theta_\mathrm{B} = \lambda/(2d)$, và bán kính vòng trên tấm kính là $L\tan 2\theta_\mathrm{B} \approx 2L\theta_\mathrm{B}$.

::: theorem thm:dbw-ring (Đường kính của một vòng nhiễu xạ) {lean="none: the small-angle form of Bragg's law is a target of the Lean list of Q1 that is not written yet"}
Một chùm có bước sóng $\lambda$ đi qua một màng gồm nhiều tinh thể nhỏ hướng ngẫu nhiên, và một tấm kính đặt cách sau màng một khoảng $L$. Các mặt mạng có khoảng cách $d \gg \lambda$ cho một vòng có đường kính
$$
D = \frac{2L\lambda}{d}.
$$ {#eq:dbw-ring}
:::

Với electron được tăng tốc qua hiệu điện thế $V$, $\lambda \propto 1/\sqrt{V}$, nên mỗi vòng co lại theo $D \propto 1/\sqrt{V}$. Một tinh thể có nhiều họ mặt mạng, và mỗi họ cho một vòng. Trong tinh thể lập phương có cạnh $a$, các khoảng cách là $d = a/\sqrt{h^2 + k^2 + l^2}$, với $h$, $k$ và $l$ là các số nguyên. Với các kim loại có nguyên tử ở các đỉnh và tâm các mặt của hình lập phương, như nhôm và vàng, chỉ những mặt có $h$, $k$, $l$ cùng lẻ hoặc cùng chẵn mới phản xạ. Vì vậy các vòng đầu tiên đến từ (111), (200), (220) và (311), với đường kính theo tỉ lệ $\sqrt{3} : \sqrt{4} : \sqrt{8} : \sqrt{11}$.

::: figure fig:dbw-rings-powder {fig=q1-11-rings-powder width=1}
Hình vòng mô phỏng của một màng vàng, tính từ định luật Bragg chứ không phải ảnh chụp. (a) Electron $\qty{40}{kV}$ trên một tấm kính đặt cách sau màng $\qty{0.30}{m}$. Các góc nhỏ hơn $\ang{3}$, nên các bán kính giữ đúng tỉ lệ $\sqrt{3} : \sqrt{4} : \sqrt{8} : \sqrt{11}$ của @eq:dbw-ring. (b) Tia X của molipđen, $\qty{0.0709}{nm}$, trên một tấm kính đặt cách sau màng $\qty{15}{mm}$. Ở đây $2\theta_\mathrm{B}$ đi từ $\ang{17}$ đến $\ang{34}$, phép gần đúng góc nhỏ không còn đúng, và các vòng ngoài nằm xa hơn so với các tỉ lệ ấy. Mỗi hình có thang đo riêng.
:::

::: example ex:dbw-gold-ring (Một vòng của vàng ở 40 kV)
Electron được tăng tốc qua $\qty{40}{kV}$ đi qua một màng vàng, và tấm kính đặt sau màng $L = \qty{0.30}{m}$. Tia X cho $a = \qty{0.4065}{nm}$ đối với vàng [@thomson1928]. Vòng (111) lớn bao nhiêu?

Ở $\qty{40}{kV}$, hiệu chỉnh tương đối tính có ý nghĩa ở mức 2 phần trăm. Theo @eq:dbw-relativistic, biểu thức trong ngoặc là $1 + 40/1022 = 1{,}0391$, nên $\lambda = \qty{6.1321}{pm}/\sqrt{1{,}0391} = \qty{6.0155}{pm}$. Khoảng cách giữa các mặt là $d = a/\sqrt{3} = \qty{0.23469}{nm}$. Khi đó
$$
D = \frac{2L\lambda}{d} = \frac{2 \times \qty{300}{mm} \times \qty{6.0155e-3}{nm}}{\qty{0.23469}{nm}} = \qty{15.4}{mm}.
$$
Góc $2\theta_\mathrm{B}$ chỉ bằng $\ang{1.5}$, nên dạng gần đúng góc nhỏ đúng tới hơn 1 phần $10^3$.
:::

Ống nhiễu xạ trong phòng thí nghiệm của sinh viên hoạt động theo cùng cách. Electron có năng lượng từ 2 đến $\qty{5}{kV}$ đi qua một màng graphit và làm sáng màn ở phía bên kia của bóng thuỷ tinh. Hai vòng hiện ra, từ các mặt của graphit cách nhau $\qty{0.213}{nm}$ và $\qty{0.123}{nm}$. Khi tăng hiệu điện thế, các vòng co lại, đúng như @eq:dbw-ring dự đoán.

## Bài thực hành với số liệu: các vòng của Thomson

Thomson đo vòng trong cùng ở nhiều hiệu điện thế, với nhôm và với vàng [@thomson1928]. @tbl:dbw-thomson cho các giá trị của ông; bộ số liệu `thomson1927` chứa chúng. Với nhôm, $D$ là vòng trong cùng. Với vàng, $D$ là trung bình của hai vòng trong cùng, (111) và (200), vốn nhoè vào nhau ở các hiệu điện thế thấp.

| $P$ (V) | $D$, Al (cm) | $D$, Au (cm) |
| --- | --- | --- |
| 17 500 | 3,10 | |
| 24 600 | | 2,50 |
| 30 500 | 2,45 | |
| 31 800 | 2,32 | 2,15 |
| 39 400 | | 2,00 |
| 40 000 | 2,12 | |
| 44 000 | 2,08 | |
| 45 600 | | 1,86 |
| 48 600 | 1,90 và 1,98 | |
| 54 300 | | 1,63 |
| 56 500 | 1,83 và 1,80 | |
| 61 200 | | 1,61 |

: Đường kính $D$ của vòng trong cùng theo hiệu điện thế $P$ đo bằng khe phóng điện, với các màng nhôm (chín tấm kính) và vàng (sáu tấm kính), theo Thomson (1928). Ở hai mức hiệu điện thế của nhôm, mỗi mức có hai tấm kính. {#tbl:dbw-thomson}

*Phân tích.* Theo @eq:dbw-ring và @eq:dbw-relativistic, tích
$$
k = D\sqrt{P\left(1 + \frac{eP}{2m_\mathrm{e}c^2}\right)}
$$ {#eq:dbw-thomson-k}
phải như nhau cho mọi tấm kính của cùng một màng. Với chín tấm kính của nhôm, $k$ đi từ 414 đến $\qty{447}{cm.V^{1/2}}$. Giá trị trung bình là $434{,}2$ với sai số chuẩn 4,0, và Thomson tìm được 434. Với sáu tấm kính của vàng, giá trị trung bình là $399{,}4 \pm 3{,}6$, và Thomson tìm được 399. Độ tản mạn, từ 2 đến 3 phần trăm cho một tấm kính, chủ yếu đến từ khe phóng điện. @fig:dbw-thomson-fit vẽ $D$ theo $1/\sqrt{P(1 + eP/2m_\mathrm{e}c^2)}$, và các điểm nằm trên những đường thẳng qua gốc toạ độ.

::: figure fig:dbw-thomson-fit {fig=q1-11-thomson-fit width=0.9}
Đường kính các vòng của Thomson ở @tbl:dbw-thomson theo $1/\sqrt{P(1 + eP/2m_\mathrm{e}c^2)}$. (a) Các đường thẳng qua gốc toạ độ có hệ số góc $k = 434{,}2$ (nhôm) và 399,4 (vàng), tính theo $\mathrm{cm\,V^{1/2}}$. (b) Các độ lệch nằm trong khoảng $\qty{0.8}{mm}$, trừ tấm kính nhôm ở $\qty{17500}{V}$, thấp hơn đường của nó $\qty{1.5}{mm}$.
:::

Các vòng tuân theo $D \propto 1/\sqrt{V}$ trên một khoảng hiệu điện thế rộng gấp 3,5 lần. Một sóng có bước sóng $h/p$ cho định luật này, còn bức tranh cổ điển về một hạt mang điện thì không cho được gì như vậy.

Hệ số góc cũng cho kích thước của hình lập phương. Lá nhôm của Thomson đã được cán, nên các tinh thể của nó nằm với một mặt lập phương dọc theo màng. Khi đó các mặt (111) không thể phản xạ, và vòng trong cùng là (200), với $d = a/2$. Vậy $a = 4\lambda L/D = 4L(\qty{1.2264}{nm})/k$, tức $\qty{0.367}{nm}$ với $L = \qty{32.5}{cm}$. Tia X cho $\qty{0.4046}{nm}$, lớn hơn 10 phần trăm. Với vàng, các tinh thể hướng theo mọi phía, và trung bình của các vòng (111) và (200) cho $a = (\sqrt{3} + 2)L(\qty{1.2264}{nm})/k = \qty{0.372}{nm}$, so với 0,4065 từ tia X. Cả hai kim loại đều cho giá trị thấp gần như theo cùng một thừa số. Chính Thomson tìm thấy chênh lệch 6 phần trăm và cho rằng do khe phóng điện, vốn đọc giá trị cực đại của một hiệu điện thế biến đổi nhanh. Bước sóng thay đổi theo $1/\sqrt{V}$, nên các hiệu điện thế phải cao hơn thực tế khoảng 20 phần trăm.

::: check chk:dbw-thomson
1. Hiệu điện thế của một ống electron tăng gấp đôi. Đường kính mỗi vòng thay đổi bao nhiêu lần, nếu bỏ qua thuyết tương đối?
2. Vì sao một màng gồm nhiều tinh thể nhỏ cho các vòng, còn một tinh thể lớn duy nhất cho các vết?
3. Tỉ số đường kính của vòng (200) và vòng (111) của vàng là bao nhiêu?
:::
