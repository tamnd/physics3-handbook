---
title: Bài tập
source: content/A1-astronomy/10-milky-way/exercises.md
source_hash: 4c8a2e9e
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

## Vật chất tối

::: exercise exr:mwy-disk-halo (Đĩa cần một quầng) {level=2 kind=data}
@fig:mwy-exr-halo cho thấy tốc độ mà riêng các ngôi sao của đĩa sẽ tạo ra, với một đĩa mẫu khối lượng $5 \times 10^{10}\,M_\odot$ và độ dài thang $\qty{2.6}{kpc}$, bên cạnh đường cong đo được. (a) Đọc tốc độ lớn nhất của riêng đĩa, và bán kính ở đó nó đạt cực đại. (b) Ở $\qty{20}{kpc}$, đọc tốc độ của đĩa và tốc độ đo được. (c) Tốc độ do các khối lượng riêng rẽ tạo ra cộng theo bình phương, như ở @fig:mwy-ngc3198. Tìm tốc độ mà một quầng phải thêm vào ở $\qty{20}{kpc}$. (d) Tìm khối lượng của quầng bên trong $\qty{20}{kpc}$ theo @eq:mwy-mass, và so nó với khối lượng của đĩa.
:::

::: figure fig:mwy-exr-halo {fig=a1-10-exr-halo width=0.8}
Đường cong quay đo được của Ngân Hà (các chấm) [@eilers2019], và tốc độ mà riêng một đĩa sao $5 \times 10^{10}\,M_\odot$ với độ dài thang $\qty{2.6}{kpc}$ sẽ tạo ra (đường cong). Dùng cho @exr:mwy-disk-halo.
:::

::: exercise exr:mwy-mass-radii (Khối lượng theo từng lớp vỏ) {level=1 kind=computation}
Đường cong quay của Gaia và APOGEE cho $\qty{217}{km/s}$ ở $\qty{15.2}{kpc}$ và $\qty{200}{km/s}$ ở $\qty{20.3}{kpc}$ [@eilers2019]. (a) Tìm khối lượng bên trong mỗi bán kính theo @eq:mwy-mass. (b) Với đáp số của @ex:mwy-mass-sun, tìm khối lượng trong lớp vỏ từ 8,2 tới $\qty{15.2}{kpc}$ và trong lớp vỏ từ 15,2 tới $\qty{20.3}{kpc}$. (c) Rất ít ngôi sao nằm ngoài $\qty{15}{kpc}$. Khối lượng của lớp vỏ ngoài cho bạn biết điều gì?
:::

::: exercise exr:mwy-ddo154 (Một thiên hà nhỏ) {level=2 kind=data}
@fig:mwy-exr-ddo154 cho thấy đường cong quay của thiên hà nhỏ DDO 154, cùng với tốc độ mà riêng khí và các ngôi sao của nó sẽ tạo ra [@lelli2016]. (a) Đọc cả hai tốc độ ở điểm cuối, cách tâm $\qty{5.9}{kpc}$. (b) Tìm khối lượng bên trong bán kính đó từ mỗi tốc độ, theo @eq:mwy-mass. (c) Vật chất thường chiếm phần nào trong khối lượng? So với NGC 3198. (d) Trong DDO 154, khí hay các ngôi sao cho phần lớn hơn của tốc độ?
:::

::: figure fig:mwy-exr-ddo154 {fig=a1-10-exr-ddo154 width=0.8}
Đường cong quay của thiên hà nhỏ DDO 154 (các chấm) và tốc độ mà khí cùng các ngôi sao của nó cộng lại tạo ra (đường cong) [@lelli2016]. Lưới giúp đọc các tốc độ. Dùng cho @exr:mwy-ddo154.
:::

::: exercise exr:mwy-halo-edge (Quầng kết thúc ở đâu?) {level=2 kind=estimation}
Giả sử đường cong quay vẫn phẳng ở $\qty{200}{km/s}$ ra tới bán kính $r_\mathrm{h}$, nơi quầng kết thúc. (a) Tìm khối lượng bên trong $r_\mathrm{h}$ với $r_\mathrm{h} = \qty{200}{kpc}$. (b) Toàn bộ thiên hà có khoảng $1.3 \times 10^{12}\,M_\odot$ [@blandhawthorn2016]. Đường cong phẳng phải trải xa tới đâu để chứa khối lượng đó? (c) Ra ngoài quầng, tốc độ sẽ giảm theo bán kính như thế nào?
:::

::: exercise exr:mwy-density-curve (Từ khối lượng riêng tới đường cong) {level=3 kind=derivation}
Một quầng hình cầu có khối lượng riêng $\rho(r) = \rho_0 (r_0/r)^n$, với $\rho_0$ và $r_0$ là hằng số. (a) Tìm khối lượng $M(r)$ bên trong bán kính $r$, với $n < 3$. (b) Tìm tốc độ tròn theo @eq:circular-speed, và chứng tỏ rằng $v \propto r^{1-n/2}$. (c) Giá trị $n$ nào cho một đường cong phẳng, và giá trị nào cho tốc độ của một bánh xe cứng? (d) $n = 3$ làm gì với khối lượng, và vì sao một quầng không thể giữ khối lượng riêng đó ở mọi bán kính?
:::

## Tâm thiên hà

::: exercise exr:mwy-s38 (Một ngôi sao thứ hai cân Sgr A*) {level=2 kind=data}
@fig:mwy-exr-s38 cho thấy quỹ đạo của ngôi sao S38 trên bầu trời, cùng chu kì và bán trục lớn của nó [@gillessen2017]. (a) Đổi bán trục lớn ra đơn vị thiên văn ở $\qty{8.3}{kpc}$. (b) Tìm khối lượng của Sgr A* theo @eq:mwy-kepler-solar. (c) So nó với khối lượng tìm từ S2 ở @ex:mwy-sgr-mass. Vì sao sự phù hợp này quan trọng?
:::

::: figure fig:mwy-exr-s38 {fig=a1-10-exr-s38 width=0.8}
Quỹ đạo của ngôi sao S38 trên bầu trời, phía bắc ở trên và phía đông ở bên trái, theo các yếu tố quỹ đạo khớp được [@gillessen2017]. Quỹ đạo chỉ nghiêng 9 độ so với lúc nhìn thẳng, nên Sgr A* nằm gần đúng tiêu điểm của elip. Các chấm đánh dấu vị trí ngôi sao vào đầu mỗi năm chẵn, từ 2004. Dùng cho @exr:mwy-s38.
:::

::: exercise exr:mwy-s2-speed (Tốc độ của S2) {level=2 kind=data}
@fig:mwy-exr-s2-speed cho thấy tốc độ của S2 trong một vòng quỹ đạo, tính từ các yếu tố quỹ đạo của nó. Lấy $a = \qty{1040}{au}$, $e = 0.884$ và $M = 4.36 \times 10^6\,M_\odot$. (a) Tìm khoảng cách từ S2 tới Sgr A* ở cận điểm, $a(1-e)$, và ở viễn điểm, $a(1+e)$. (b) Mômen động lượng không đổi, nên ở hai đầu quỹ đạo $v_\mathrm{p} r_\mathrm{p} = v_\mathrm{a} r_\mathrm{a}$. Tìm tỉ số của hai tốc độ. (c) Tìm tốc độ ở cận điểm từ $v^2 = GM(2/r - 1/a)$, và so với hình. (d) Nó bằng bao nhiêu phần tốc độ ánh sáng?
:::

::: figure fig:mwy-exr-s2-speed {fig=a1-10-exr-s2-speed width=0.8}
Tốc độ của S2 trong một vòng quỹ đạo, từ viễn điểm năm 2010 tới viễn điểm năm 2026, với $a = \qty{1040}{au}$, $e = 0.884$ và chu kì 16,0 năm. Tốc độ lớn nhất ở cận điểm năm 2018, và chỉ vượt $\qty{3000}{km/s}$ trong 1,5 năm của 16 năm. Dùng cho @exr:mwy-s2-speed.
:::

::: exercise exr:mwy-redshift (Dịch chuyển đỏ do hấp dẫn) {level=2 kind=computation}
Lấy cận điểm ở @exr:mwy-s2-speed: S2 cách một khối lượng $4.36 \times 10^6\,M_\odot$ là $\qty{121}{au}$, và chuyển động với tốc độ $\qty{7770}{km/s}$. (a) Ánh sáng leo ra khỏi lực hút của một khối lượng bị dịch về phía đỏ một lượng ứng với tốc độ $GM/(rc)$. Tìm nó. (b) Một đồng hồ đang chuyển động thì chạy chậm, thêm vào độ dịch $v^2/(2c)$. Tìm nó. (c) So tổng với $\qty{200}{km/s}$ mà nhóm GRAVITY đo được [@gravity2018]. (d) Các hiệu ứng này có xuất hiện trên quỹ đạo của Trái Đất quanh Mặt Trời không?
:::

::: exercise exr:mwy-ring (Vòng sáng của Sgr A*) {level=1 kind=computation}
Vòng sáng của Sgr A* có bề ngang $51.8$ phần triệu giây cung [@eht2022], và khoảng cách tới nó là $\qty{8.28}{kpc}$ [@gravity2021]. (a) Đổi góc này ra kích thước tính bằng đơn vị thiên văn. (b) Bề ngang của vòng bằng 5,2 lần bán kính Schwarzschild. Tìm $R_\mathrm{S}$ và, theo @eq:die-schwarzschild-radius, khối lượng. (c) So nó với khối lượng tìm từ quỹ đạo các ngôi sao, $4.30 \times 10^6\,M_\odot$ [@gravity2022].
:::
