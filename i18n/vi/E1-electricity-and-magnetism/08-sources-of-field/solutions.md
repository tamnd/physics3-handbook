---
title: Lời giải
source: content/E1-electricity-and-magnetism/08-sources-of-field/solutions.md
source_hash: "88dd7e47"
translator: agent:e1ch08
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bsv-ready
1. $\mathbf{a}\times\mathbf{b} = (0, 1, 0)$. Với $x$ hướng về phía đông, $y$ hướng về phía bắc và $z$ hướng lên, nó chỉ về phía bắc.
2. $F = ILB = \qty{0.50}{m} \times \qty{3.0}{A} \times \qty{0.20}{T} = \qty{0.30}{N}$.
3. $\oint(-y\,\mathrm{d}x + x\,\mathrm{d}y)$ bằng hai lần diện tích hình tròn: $2 \times \pi \times 2^2 = 8\pi \approx 25{,}1$.
4. Với $y = x\tan\theta$, tích phân trở thành $\frac{1}{x^2}\int_{-\pi/2}^{\pi/2}\cos\theta\,\mathrm{d}\theta = \frac{2}{x^2}$.
:::

::: answer chk:bsv-biot-savart
1. Theo chiều $+z$, vì $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$. Trên trục $+x$ từ trường bằng không, vì $\mathrm{d}\boldsymbol{\ell}$ và $\hat{\mathbf{r}}$ song song.
2. $r = \mu_0 I/(2\pi B) = \qty{0.20}{m}$.
3. Vòng dây, lớn hơn $\pi$ lần: $\mu_0 I/(2R)$ so với $\mu_0 I/(2\pi R)$.
4. Ở tâm, từ trường giảm còn một nửa, vì $B_0 \propto 1/R$. Ở xa trên trục, nó tăng 4 lần, vì $B \propto m \propto R^2$.
:::

::: answer chk:bsv-parallel-wires
1. $F/L = \mu_0 I^2/(2\pi d) = \qty{2.0e-3}{N/m}$. Chúng hút nhau.
2. Cả hai lực đều tăng gấp đôi. Chúng là một cặp lực theo định luật thứ ba của Newton, nên chúng luôn bằng nhau và ngược chiều.
3. Hướng về phía dây. Cạnh gần, ở khoảng cách $a$, có dòng điện cùng chiều với dây và bị hút với lực $\mu_0 I^2 a/(2\pi a)$. Cạnh xa, ở $2a$, có dòng điện ngược chiều và bị đẩy ra với lực bằng một nửa lực đó. Các lực lên hai cạnh còn lại triệt tiêu nhau. Lực hút tổng là $\mu_0 I^2/(4\pi)$.
4. Không. Nó là một số đo được, bằng $1{,}00000000055$ lần giá trị đó, với độ bất định cỡ một phần $10^{10}$. Điện tích nguyên tố $e$ là chính xác.
:::

::: answer chk:bsv-ampere
1. $\pm\mu_0 \times \qty{3.0}{A}$, tức là $\pm\qty{3.8e-6}{T m}$, với dấu cộng khi đường cong đi ngược chiều kim đồng hồ khi nhìn từ trên xuống.
2. Không phải luôn luôn. Trong một từ trường đều, hoặc quanh một đường cong không bao quanh dây nào, lưu số bằng không nhưng từ trường thì không.
3. Không thay đổi gì. Từ trường của một ống dây dài là $\mu_0 n I$ với mọi bán kính.
4. Ở bề mặt. Nó tăng tuyến tính ở bên trong và giảm theo $1/r$ ở bên ngoài.
:::

::: answer chk:bsv-differential
1. $\nabla\times\mathbf{F} = (0, 0, -1)$. Bánh xe quay theo chiều kim đồng hồ, khi nhìn từ phía $+z$.
2. Không. Đive của nó là $2B_0/L$, không bằng không.
3. Có. Lưu số quanh mỗi đường tròn khác không, nên theo định lý Stokes rôta khác không ở đâu đó bên trong mỗi đường tròn. Nó có thể chỉ khác không trên trục, như với một dây dài.
4. Các đường sức không thể kết thúc. Mỗi đường đi ra khỏi đầu bắc của ống dây phải quay trở lại, và bên ngoài ống dây là đường duy nhất để trở về đầu nam.
:::

::: answer chk:bsv-helmholtz
1. Một cặp Helmholtz có $d = R$, nên hai cuộn dây cách nhau \qty{20}{cm}.
2. Từ trường vẫn là $B_0$. Tại tâm $B_0 = (4/5)^{3/2}\mu_0 N I/R$, và thừa số 2 của $I$ triệt tiêu thừa số 2 của $R$.
3. Bằng không: tại trung điểm hai từ trường có cùng độ lớn và ngược chiều nhau. Gần trung điểm từ trường tăng tỉ lệ với khoảng cách tới trung điểm, và có chiều ngược nhau ở hai phía. Một cặp như vậy cho một gradient đều của từ trường, chứ không cho một từ trường đều.
:::

::: answer chk:bsv-coil-lab
1. Từ trường của cuộn dây đổi dấu theo dòng điện. Từ trường của Trái Đất và độ lệch của điện thoại thì không. Hiệu của hai số đọc bằng hai lần từ trường của cuộn dây, và phần còn lại triệt tiêu.
2. Không. Hệ số góc là \qty{417.6}{\mu T}, thấp hơn giá trị dự đoán \qty{419}{\mu T} là \qty{1.4}{\mu T}, và sai số chuẩn của nó là \qty{2.2}{\mu T}. Một hiệu nhỏ hơn một sai số chuẩn là điều mà các sai số ngẫu nhiên của các số đọc tạo ra.
3. Khe hở là sai số lớn nhất, và sai số của khe hở vẫn khoảng \qty{0.3}{mm}. Vì $F$ tỉ lệ nghịch với $d$, sai số này là 3 phần trăm của $\mu_0$ ở \qty{10}{mm} và 15 phần trăm ở \qty{2}{mm}. Ngoài ra, dải các vòng dây dày \qty{2}{mm}, nên ở khe hở \qty{2}{mm} các vòng dây không còn gần một đường tròn và mô hình hai đường tròn mảnh không còn đúng.
:::

## Bài tập

::: answer exr:bsv-wire-distance
\qty{6.0}{cm}; một phần trăm từ trường đó ở \qty{6.0}{m}.
:::

::: solution exr:bsv-wire-distance
Từ @eq:bsv-wire, $r = \mu_0 I/(2\pi B) = \const{mu_0} \times \qty{15}{A}/(2\pi \times \qty{5.0e-5}{T}) = \qty{0.060}{m}$. Từ trường giảm theo $1/r$, nên một phần trăm của nó ở khoảng cách lớn gấp 100 lần, \qty{6.0}{m}.
:::

::: answer exr:bsv-solenoid-design
Khoảng \qty{1.99}{A}, và khoảng \qty{151}{m} dây.
:::

::: solution exr:bsv-solenoid-design
Số vòng trên mỗi mét là $n = 1200/\qty{0.30}{m} = \qty{4000}{1/m}$. Từ @eq:bsv-solenoid, $I = B/(\mu_0 n) = \qty{0.010}{T}/(\const{mu_0} \times \qty{4000}{1/m}) = \qty{1.99}{A}$. Mỗi vòng dài $\pi \times \qty{0.040}{m} = \qty{0.126}{m}$, nên dây dài $1200 \times \qty{0.126}{m} = \qty{151}{m}$. Ống dài gấp 15 lần bán kính của nó, và từ trường ở giữa ống nhỏ hơn $\mu_0 n I$ khoảng một phần trăm, @fig:bsv-solenoid-axis.
:::

::: answer exr:bsv-toroid
\qty{2.0}{mT} ở mép trong và \qty{1.67}{mT} ở mép ngoài, thay đổi 17 phần trăm.
:::

::: solution exr:bsv-toroid
Từ @eq:bsv-toroid tại $r = \qty{0.10}{m}$, $B = \const{mu_0} \times 500 \times \qty{2.0}{A}/(2\pi \times \qty{0.10}{m}) = \qty{2.0e-3}{T}$. Tại $r = \qty{0.12}{m}$ từ trường nhỏ hơn theo hệ số $10/12$: \qty{1.67e-3}{T}. Độ thay đổi, $1 - 10/12 = 0{,}17$, là bề rộng tương đối của vành.
:::

::: answer exr:bsv-curl-check
$\mathbf{J} = (c/\mu_0)\,\hat{\mathbf{z}} = \qty{7.96e5}{A/m^2}$ theo chiều $+z$. Đive bằng không.
:::

::: solution exr:bsv-curl-check
Theo @eq:bsv-curl, thành phần duy nhất là $(\nabla\times\mathbf{B})_z = \partial B_y/\partial x = c$. Vậy $\mathbf{J} = (c/\mu_0)\,\hat{\mathbf{z}}$, và $c/\mu_0 = \qty{1.0}{T/m}/\const{mu_0} = \qty{7.96e5}{A/m^2}$. Đive là $\partial(cx)/\partial y = 0$, nên trường này được phép. Đó là từ trường bên trong một lớp dòng điện rộng chạy theo $z$.
:::

::: answer exr:bsv-not-a-field
(a) Có, với $\mathbf{J} = 0$. (b) Không. (c) Có, với $\mathbf{J} = (2c/\mu_0)\,\hat{\mathbf{z}}$. (d) Không.
:::

::: solution exr:bsv-not-a-field
Một từ trường cần có đive bằng không. (a) $\nabla\cdot\mathbf{B} = c - c = 0$, và $\nabla\times\mathbf{B} = 0$, nên nó là một từ trường trong một miền không có dòng điện, như gần điểm giữa của bốn dây. (b) $\nabla\cdot\mathbf{B} = 2c$, nên nó không phải là một từ trường. Nó có dạng của điện trường của một đường điện tích đều gần trục của nó. (c) $\nabla\cdot\mathbf{B} = 0$ và $(\nabla\times\mathbf{B})_z = 2c$, nên nó là từ trường bên trong một dây có mật độ dòng điện đều $2c/\mu_0$, như trong @ex:bsv-curl-thick-wire. (d) $\nabla\cdot\mathbf{B} = c$, nên nó không phải là một từ trường.
:::

::: answer exr:bsv-hairpin
(b) \qty{129}{\mu T}, vuông góc với mặt phẳng của kẹp tóc.
:::

::: solution exr:bsv-hairpin
(a) Mỗi đoạn thẳng là một nửa của một dây dài, kết thúc tại chân đường vuông góc hạ từ C. Theo @eq:bsv-finite-wire với $\beta_1 = 0$ và $\beta_2 = 90^\circ$, nó cho $\mu_0 I/(4\pi R)$. Nửa đường tròn cho một nửa của @eq:bsv-loop-centre, $\mu_0 I/(4R)$. Tại C cả ba từ trường cùng hướng, vuông góc với mặt phẳng: dòng điện đi quanh C theo cùng một chiều dọc cả kẹp tóc. Tổng là $\frac{\mu_0 I}{2\pi R} + \frac{\mu_0 I}{4R} = \frac{\mu_0 I}{4R}\left(1 + \frac{2}{\pi}\right)$. (b) $\const{mu_0} \times \qty{5.0}{A}/(4 \times \qty{0.020}{m}) = \qty{7.85e-5}{T}$, và hệ số $1 + 2/\pi = 1{,}64$ cho \qty{1.29e-4}{T}.
:::

::: answer exr:bsv-square-loop
\qty{11.3}{\mu T}. Đường tròn nội tiếp cho \qty{12.6}{\mu T}, và đường tròn ngoại tiếp cho \qty{8.9}{\mu T}.
:::

::: solution exr:bsv-square-loop
Mỗi cạnh cách tâm $a/2$ và được nhìn dưới các góc $\beta = \pm 45^\circ$. Theo @eq:bsv-finite-wire, nó cho $\frac{\mu_0 I}{4\pi(a/2)} \times 2\sin 45^\circ = \frac{\sqrt{2}\mu_0 I}{2\pi a}$. Bốn cạnh cộng lại: $B = \frac{2\sqrt{2}\mu_0 I}{\pi a} = \qty{1.13e-5}{T}$. Đường tròn bán kính $a/2$ cho $\mu_0 I/a = \qty{1.26e-5}{T}$, và đường tròn bán kính $a/\sqrt{2}$ cho $\mu_0 I/(\sqrt{2}a) = \qty{8.9e-6}{T}$. Hình vuông nằm giữa hai đường tròn của nó, gần đường tròn nội tiếp hơn, vì các cạnh của nó gần tâm hơn các đỉnh.
:::

::: answer exr:bsv-two-wires
\qty{80}{\mu T} tại M và \qty{20}{\mu T} tại P. Cả hai từ trường đều vuông góc với đường nối hai dây và cùng hướng.
:::

::: solution exr:bsv-two-wires
Tại M mỗi dây cách \qty{5.0}{cm} và cho $\mu_0 I/(2\pi r) = \qty{40}{\mu T}$. Với các dòng điện ngược chiều, hai từ trường cùng hướng ở giữa hai dây, vuông góc với đường nối chúng, nên $B = \qty{80}{\mu T}$. Tại P mỗi dây cách \qty{10}{cm} và cho \qty{20}{\mu T}, vuông góc với đường nối dây đó với P. Hai đường này hợp với đường MP các góc $\pm 30^\circ$, nên hai từ trường hợp với đường nối hai dây các góc $\pm 60^\circ$. Các thành phần dọc theo đường nối hai dây triệt tiêu nhau, và các thành phần dọc theo MP cộng lại: $2 \times \qty{20}{\mu T} \times \cos 60^\circ = \qty{20}{\mu T}$, dọc theo MP.
:::

::: answer exr:bsv-ampere-balance
Khoảng \qty{7.1}{A}. Đáp số hơi quá nhỏ, khoảng một phần trăm.
:::

::: solution exr:bsv-ampere-balance
Từ @eq:bsv-parallel-force với $I_1 = I_2 = I$, $I^2 = 2\pi d F/(\mu_0 L) = 2\pi \times \qty{0.010}{m} \times \qty{5.0e-4}{N}/(\const{mu_0} \times \qty{0.50}{m}) = \qty{50}{A^2}$, nên $I = \qty{7.1}{A}$. Một dây ngắn tạo ra từ trường yếu hơn một dây dài, chủ yếu gần hai đầu của nó, nên các dây thật hút nhau với lực nhỏ hơn lực mà @eq:bsv-parallel-force cho với cùng dòng điện. Để có \qty{0.50}{mN}, dòng điện thật phải lớn hơn một chút. Với các dây dài gấp 50 lần khoảng cách giữa chúng, lực nhỏ hơn hai phần trăm, và dòng điện lớn hơn một phần trăm.
:::

::: answer exr:bsv-coax
$B = \mu_0 I r/(2\pi a^2)$ với $r < a$, $\mu_0 I/(2\pi r)$ với $a < r < b$, và 0 với $r > b$. Tại \qty{2.0}{mm}, \qty{200}{\mu T}. Tại \qty{5.0}{mm}, bằng không.
:::

::: solution exr:bsv-coax
Do đối xứng, các đường sức là những đường tròn quanh trục, nên lấy các đường tròn bán kính $r$ làm vòng Ampère. Bên trong dây trong, vòng bao quanh $I r^2/a^2$, như trong @der:bsv-thick-wire. Giữa dây và ống, nó bao quanh $I$. Bên ngoài ống, nó bao quanh $I - I = 0$, nên $B = 0$. Tại $r = \qty{2.0}{mm}$, $B = \const{mu_0} \times \qty{2.0}{A}/(2\pi \times \qty{2.0e-3}{m}) = \qty{2.0e-4}{T}$. Một cáp đồng trục giữ từ trường của nó ở bên trong, giữa dây và ống.
:::

::: answer exr:bsv-sheet
(a) $\mu_0 K/2$. (b) $\mu_0 K$ giữa hai tấm, bằng không bên ngoài. (c) Nó là một ống dây bị cắt dọc theo chiều dài và trải phẳng ra, với $K = nI$.
:::

::: solution exr:bsv-sheet
(a) Từ trường của mỗi dải của tấm, một dây dài theo $x$, vuông góc với $x$. Các dải ở hai bên một điểm cộng lại thành một từ trường song song với tấm, theo chiều $-y$ ở trên tấm và theo chiều $+y$ ở dưới tấm, với cùng độ lớn ở cùng khoảng cách. Lấy một hình chữ nhật trong mặt phẳng $yz$ có hai cạnh dài $w$ song song với tấm, một ở trên và một ở dưới. Các cạnh vuông góc với tấm không đóng góp gì, nên $2Bw = \mu_0 K w$ và $B = \mu_0 K/2$. Độ lớn không phụ thuộc vào khoảng cách đến tấm. (b) Giữa hai tấm, hai từ trường cùng hướng và cộng lại thành $\mu_0 K$. Bên ngoài, chúng ngược hướng và triệt tiêu nhau. (c) Một ống dây có dòng điện $nI$ trên mỗi mét chiều dài, đi vòng quanh. Nhìn trong một mặt cắt dọc theo trục, hai thành của nó là hai tấm có dòng điện ngược chiều. Từ trường là $\mu_0 n I$ bên trong và bằng không bên ngoài, như trong @eq:bsv-solenoid.
:::

::: answer exr:bsv-earth-dipole
Khoảng \qty{7.8e22}{A m^2}, và một dòng điện khoảng \qty{2e9}{A}.
:::

::: solution exr:bsv-earth-dipole
Trên trục của một lưỡng cực, @eq:bsv-dipole-axis cho $B = \mu_0 m/(2\pi R^3)$, nên $m = 2\pi R^3 B/\mu_0 = 2\pi \times (\const[3]{R_E_mean})^3 \times \qty{6.0e-5}{T}/\const{mu_0} = \qty{7.8e22}{A m^2}$. Một vòng bán kính $a = \qty{3.5e6}{m}$ cần $I = m/(\pi a^2) = \qty{2.0e9}{A}$. Từ trường của Trái Đất đúng là do các dòng điện trong sắt lỏng của lõi ngoài tạo ra, nhưng chúng phân bố trong cả thể tích của lõi.
:::

::: answer exr:bsv-cable
Khoảng \qty{4}{\mu T}, bằng một phần mười từ trường của một dây đơn, \qty{40}{\mu T}.
:::

::: solution exr:bsv-cable
Hai dây ở cách điểm đó $r - d/2$ và $r + d/2$, với các dòng điện ngược chiều, nên các từ trường trừ nhau: $B = \frac{\mu_0 I}{2\pi}\left(\frac{1}{r - d/2} - \frac{1}{r + d/2}\right) \approx \frac{\mu_0 I d}{2\pi r^2}$. Với $d = \qty{5}{mm}$ và $r = \qty{5}{cm}$, giá trị này là $\qty{40}{\mu T} \times d/r = \qty{4}{\mu T}$. Từ trường của cặp dây giảm theo $1/r^2$, không phải $1/r$, nên nó nhỏ ở cách đó một khoảng ngắn. Dây điện mang dòng đi và dòng về cạnh nhau để giữ từ trường của chúng nhỏ, để chúng không làm nhiễu la bàn, cảm biến và các mạch điện khác.
:::

::: answer exr:bsv-loop-axis-max
(a) Tại $z = \pm R/2$. (c) Trong khoảng $0{,}3R$ quanh trung điểm.
:::

::: hint exr:bsv-loop-axis-max
(a) Với $u = z/R$, $B_z \propto (1 + u^2)^{-3/2}$. Lấy đạo hàm hai lần và cho đạo hàm cấp hai bằng không: bạn được $1 - 4u^2 = 0$. (b) Gần trung điểm, từ trường của mỗi vòng ở gần điểm có đạo hàm cấp hai bằng không của nó, và các đạo hàm cấp một của hai vòng triệt tiêu nhau do đối xứng. Vậy các đạo hàm cấp một, cấp hai và cấp ba của tổng bằng không tại trung điểm. (c) Số hạng bậc $z^4$ là $-\frac{144}{125}(z/R)^4$ lần giá trị tại trung điểm. Cho nó bằng $0{,}01$: $z \approx 0{,}305R$. Từ trường chính xác sai khác không quá một phần trăm đến $0{,}314R$ (@fig:bsv-helmholtz-spacing).
:::
