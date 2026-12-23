---
title: Bài tập
source: content/A1-astronomy/10-milky-way/exercises.md
source_hash: 5e5da894
translator: agent:m1ch08
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa bằng số chữ số có nghĩa của dữ liệu. Nếu bài không cho giá trị khác, với Mặt Trời lấy $R_0 = \qty{8.2}{kpc}$ và $v_0 = \qty{230}{km/s}$, cùng $R_V = 3.1$, $M_V = +0.6$ cho các sao RR Lyrae, $\qty{1}{pc} = \qty{3.086e16}{m} = \qty{206265}{au}$, $\qty{1}{au} = \const{au}$, $M_\odot = \qty{1.988e30}{kg}$ và $\qty{1}{yr} = \qty{3.156e7}{s}$. Ở khoảng cách $d$ parsec, góc 1 giây cung trải ra $d$ đơn vị thiên văn.

## Dải sáng

::: exercise exr:mwy-gauge-depth (Herschel nhìn xa đến đâu) {level=1 kind=computation}
Thị trường của kính phản xạ của Herschel là một hình tròn rộng 15 phút cung. Lấy một mô hình trong đó các ngôi sao mà ông thấy được lấp đầy không gian đều đặn, với $n = 0.1$ sao trong mỗi parsec khối. (a) Tìm góc khối của thị trường bằng steradian. (b) Theo @eq:mwy-star-count, lớp sao trải xa đến đâu trong một thị trường có 1 sao, có 8 sao và có 588 sao? (c) Qua lớp bụi của mặt phẳng, ta nhìn được khoảng $\qty{1}{kpc}$ trong ánh sáng nhìn thấy. So khoảng cách này với đáp số của bạn cho thị trường nhiều sao nhất.
:::

::: exercise exr:mwy-kapteyn-scale (Các thang độ dài của đĩa Kapteyn) {level=2 kind=computation}
Trong mô hình của Kapteyn, mật độ sao giảm còn một phần trăm mật độ gần Mặt Trời ở $\qty{8.5}{kpc}$ dọc theo mặt phẳng và ở $\qty{1.7}{kpc}$ về phía các cực [@kapteyn1922]. (a) Giả sử mật độ giảm theo $e^{-r/h}$ theo mỗi hướng. Tìm độ dài $h$ dọc theo mặt phẳng và về phía các cực. (b) So chúng với đĩa ngày nay, có các ngôi sao thưa đi $e$ lần sau mỗi $\qty{2.6}{kpc}$ dọc theo mặt phẳng và phần lớn nằm trong khoảng $\qty{300}{pc}$ quanh nó. (c) Về phía các cực, bụi lấy đi ít ánh sáng. Bạn chờ đợi độ dài nào trong hai độ dài của Kapteyn gần với sự thật hơn, và vì sao?
:::

## Bụi

::: exercise exr:mwy-b68 (Một đám mây che các ngôi sao) {level=2 kind=estimation}
Đám mây tối Barnard 68 có bán kính khoảng $\qty{12500}{au}$. Nó cách ta $\qty{125}{pc}$ và chứa khoảng 2 khối lượng Mặt Trời [@eso2001b68]. (a) Trên bầu trời nó trông lớn bao nhiêu, tính bằng giây cung và phút cung? So với @fig:mwy-barnard68. (b) Coi nó là một quả cầu đồng nhất. Tìm khối lượng riêng trung bình của nó bằng $\mathrm{kg/m^3}$. (c) Phần lớn khối lượng là hiđrô phân tử, với $\qty{3.35e-27}{kg}$ mỗi phân tử. Mỗi mét khối chứa bao nhiêu phân tử? So với không khí ở mặt đất, khoảng $\qty{2.5e25}{m^{-3}}$. (d) Không khí đặc hơn thế rất nhiều vẫn để ánh sáng sao đi qua. Thứ gì trong đám mây che các ngôi sao, và vì sao kích thước của nó quan trọng?
:::

::: exercise exr:mwy-extinction-inverse (Loại bỏ bụi) {level=2 kind=computation}
Một ngôi sao trong mặt phẳng Ngân Hà có vẻ nằm ở $d' = \qty{4.0}{kpc}$, khi khoảng cách của nó được tìm từ @eq:mwy-modulus-extinction mà bỏ qua số hạng bụi. Bụi lấy đi $1.0\ \mathrm{mag/kpc}$ dọc theo đường ngắm này. (a) Chứng tỏ khoảng cách thật $d$ tính bằng kiloparsec thỏa mãn $d \times 10^{d/5} = 4.0$. (b) Tìm $d$ bằng cách thử các giá trị. (c) Bụi lấy đi bao nhiêu cấp?
:::

::: exercise exr:mwy-reddening (Một sao B bị đỏ hóa) {level=2 kind=computation}
Phổ của một ngôi sao trong mặt phẳng cho thấy một loại có $M_V = -4.0$ và $(B-V)_0 = -0.30$. Ta thấy $V = 12.0$ và $B - V = +0.70$. (a) Tìm $E(B-V)$ và $A_V$ theo @eq:mwy-colour-excess và @eq:mwy-rv. (b) Tìm khoảng cách khi tính đến bụi, và khoảng cách mà bạn sẽ tìm được nếu không tính đến nó. (c) Trong dải $K$, bụi lấy đi khoảng một phần chín của $A_V$. Khoảng cách trong dải $K$ sẽ sai bao nhiêu lần nếu bạn bỏ qua bụi ở đó?
:::

::: exercise exr:mwy-trumpler-sizes (Phép thử của Trumpler) {level=2 kind=data}
@fig:mwy-exr-trumpler cho thấy 40 cụm mô hình, cụm nào cũng rộng khoảng $\qty{4}{pc}$. Với mỗi cụm, khoảng cách $d'$ tìm từ môđun khoảng cách mà bỏ qua bụi, và đường kính $D' = \theta d'$ tìm từ khoảng cách đó và góc $\theta$. (a) Đọc $D'$ gần $d' = \qty{4}{kpc}$. (b) Góc không thay đổi vì bụi. Chứng tỏ $d'/d = D'/D$, và tìm khoảng cách thật $d$ của một cụm có $d' = \qty{4}{kpc}$. (c) Tìm $A_V$ cho cụm đó, và độ tắt sáng tính bằng cấp mỗi kiloparsec. (d) Trumpler thấy cùng sự tăng đó trong các cụm của ông. Vì sao nó không thể là một tính chất thật của các cụm?
:::

::: figure fig:mwy-exr-trumpler {fig=a1-10-exr-trumpler width=0.8}
Phép thử của Trumpler với 40 cụm mô hình, mỗi cụm rộng khoảng $\qty{4}{pc}$, nằm sau một lớp bụi đồng đều. Đường kính $D'$ tìm từ góc và khoảng cách $d'$ tính được khi bỏ qua bụi (@exr:mwy-trumpler-sizes).
:::

## Tâm ở đâu?

::: exercise exr:mwy-rr-lyrae (Một cụm sau lớp bụi) {level=2 kind=computation}
Một cụm sao cầu nằm theo hướng tâm Ngân Hà, cách mặt phẳng $5°$. Các sao RR Lyrae của nó có cấp sao trung bình $V = 17.1$, và độ dư màu của nó là $E(B-V) = 0.50$. (a) Tìm $A_V$ và khoảng cách của cụm. (b) Tìm khoảng cách mà Shapley sẽ tìm được nếu không có số hạng bụi. (c) Cụm nằm gần Mặt Trời hơn hay gần tâm hơn?
:::

## Thiên hà quay

::: exercise exr:mwy-hi-edges (Ba điểm của đường cong quay) {level=2 kind=data}
@fig:mwy-exr-hi cho thấy các phổ mô hình của vạch 21 cm theo ba kinh độ thiên hà trong góc phần tư thứ nhất. (a) Đọc vận tốc cao nhất $v_\mathrm{t}$ của mỗi phổ, nơi vạch giảm còn một nửa đỉnh cuối cùng của nó. (b) Tìm bán kính của mỗi điểm tiếp tuyến. (c) Tìm $v_\mathrm{c}$ ở mỗi bán kính theo @eq:mwy-tangent. Giữa các bán kính đó, đường cong tăng, giảm hay giữ phẳng?
:::

::: figure fig:mwy-exr-hi {fig=a1-10-exr-hi width=0.8}
Các phổ mô hình của vạch 21 cm theo các hướng $l = \qty{20}{°}$, $\qty{45}{°}$ và $\qty{60}{°}$, từ khí lấp đầy đĩa đều đặn và quay theo một đường cong quay mô hình. Cường độ tính theo đơn vị tùy ý (@exr:mwy-hi-edges).
:::

::: exercise exr:mwy-sgr-motion (Sự trôi của Sgr A*) {level=2 kind=data}
@fig:mwy-exr-sgr-motion cho thấy các vị trí mô phỏng của Sgr A* so với các chuẩn tinh ở xa trong 18 năm, dọc theo mặt phẳng Ngân Hà ($\Delta l$) và cắt ngang nó ($\Delta b$). (a) Tìm độ dốc của mỗi tập điểm bằng mili giây cung mỗi năm. (b) Ở $\qty{8.15}{kpc}$, đổi mỗi độ dốc thành một tốc độ theo @eq:dst-tangential. (c) Mặt Trời chuyển động ra khỏi mặt phẳng với tốc độ khoảng $\qty{7.3}{km/s}$ [@schoenrich2010]. Đáp số của bạn ở câu (b) cho biết gì về chuyển động của chính Sgr A* theo hướng cắt ngang mặt phẳng?
:::

::: figure fig:mwy-exr-sgr-motion {fig=a1-10-exr-sgr-motion width=0.8}
Các vị trí mô phỏng của Sgr A* so với các chuẩn tinh ở xa, tạo ra với sự trôi mà Reid và Brunthaler đã đo [@reid2020], với sai số cỡ sai số của các phép đo thật. Trên: dọc theo mặt phẳng. Dưới: cắt ngang nó, trên một thang chia mịn hơn 20 lần (@exr:mwy-sgr-motion).
:::

::: exercise exr:mwy-solid-wheel (Một thiên hà quay như bánh xe) {level=3 kind=derivation}
Giả sử đĩa quay như một bánh xe rắn, với $v_\mathrm{c}(R) = \Omega R$ cho một tốc độ góc $\Omega$ duy nhất. (a) Từ @eq:mwy-radial-velocity, chứng tỏ khí có $v_\mathrm{r} = 0$ dọc theo mọi đường ngắm. (b) Giải thích điều này mà không dùng công thức: trong một bánh xe, khoảng cách giữa các đám mây thay đổi thế nào? (c) Phổ 21 cm theo một kinh độ bất kì sẽ trông như thế nào? @eq:mwy-tangent sẽ cho gì, và vạch này không còn cho ta biết được điều gì nữa?
:::
