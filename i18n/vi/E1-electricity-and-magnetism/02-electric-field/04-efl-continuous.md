---
title: Điện tích phân bố liên tục
source: content/E1-electricity-and-magnetism/02-electric-field/04-efl-continuous.md
source_hash: "73d65b19"
translator: agent:e1ch02
reviewed_by: ""
---

Một thanh nhựa mang điện tích $-\qty{10}{nC}$ có thêm $6 \times 10^{10}$ electron. Bạn không thể cộng điện trường của chúng từng cái một. Nhìn từ một khoảng cách lớn hơn nhiều so với khoảng cách giữa các electron, điện tích trông như phân bố trơn, và bạn mô tả nó bằng lượng điện tích mà mỗi phần của vật mang.

## Mật độ điện tích

::: definition def:efl-charge-density (Mật độ điện tích)
**Mật độ điện tích** cho biết điện tích trên một đơn vị kích thước của vật. Trên một thanh mảnh hay một dây dẫn, [mật độ dài]{.idx key="mật độ điện tích!dài"} $\lambda$ là điện tích trên một đơn vị chiều dài, tính bằng C/m. Trên một tấm mỏng, [mật độ mặt]{.idx key="mật độ điện tích!mặt"} $\sigma$ là điện tích trên một đơn vị diện tích, tính bằng C/m². Trong một thể tích, mật độ khối $\rho$ là điện tích trên một đơn vị thể tích, tính bằng C/m³. Một phần nhỏ của vật mang điện tích
$$ \mathrm{d}q = \lambda\,\mathrm{d}l , \qquad \mathrm{d}q = \sigma\,\mathrm{d}A , \qquad \mathrm{d}q = \rho\,\mathrm{d}V . $$ {#eq:efl-charge-element}
:::

Khi điện tích phân bố đều, mật độ bằng điện tích tổng chia cho kích thước: $\lambda = Q/L$ trên một thanh dài $L$, $\sigma = Q/A$ trên một tấm có diện tích $A$. Mỗi phần $\mathrm{d}q$ nhỏ đến mức nó tác dụng như một điện tích điểm, và nó gây ra tại P điện trường $\mathrm{d}\mathbf{E} = k\,\mathrm{d}q\,\hat{\mathbf{r}}/r^2$. Nguyên lí chồng chất trở thành một tích phân trên toàn vật:
$$ \mathbf{E} = \int \frac{k\,\mathrm{d}q}{r^2}\,\hat{\mathbf{r}} , $$ {#eq:efl-continuous}
trong đó $r$ là khoảng cách từ phần đó đến P và $\hat{\mathbf{r}}$ là vectơ đơn vị hướng từ phần đó về phía P. Cả hai thay đổi từ phần này sang phần khác. Tích phân của một vectơ là tích phân của từng thành phần của nó.

Phương pháp có năm bước, và phần còn lại của mục này dùng chúng cho bốn hình dạng.

1. Chia vật thành các phần $\mathrm{d}q$, và viết $\mathrm{d}q$ theo @eq:efl-charge-element.
2. Vẽ điện trường $\mathrm{d}\mathbf{E}$ của một phần tại P, và viết các thành phần của nó.
3. Dùng tính đối xứng của vật: tìm các thành phần triệt tiêu nhau giữa từng cặp phần, và bỏ chúng đi.
4. Lấy tích phân các thành phần còn lại.
5. Kiểm tra kết quả ở các giới hạn: gần vật và xa vật, nơi bạn đã biết câu trả lời.

## Thanh tích điện

Một thanh mảnh dài $L$ mang điện tích $Q$ phân bố đều, nên $\lambda = Q/L$. Ta cần tìm điện trường tại P, cách trung điểm của thanh một khoảng $x$, trên đường trung trực của thanh. Đặt thanh trên trục $y$ từ $-L/2$ đến $L/2$ và P tại $(x, 0)$ (@fig:efl-rod-element).

::: figure fig:efl-rod-element {fig=e1-02-rod-element width=0.8}
(a) Phần $\mathrm{d}q = \lambda\,\mathrm{d}y$ ở độ cao $y$ gây ra tại P điện trường $\mathrm{d}\mathbf{E}$, với các thành phần $\mathrm{d}E_x$ và $\mathrm{d}E_y$. (b) Phần ở $-y$ cho cùng $\mathrm{d}E_x$ và $\mathrm{d}E_y$ ngược chiều, nên các thành phần dọc theo thanh triệt tiêu nhau từng cặp.
:::

::: derivation der:efl-rod (Điện trường của thanh trên đường trung trực)
Phần ở độ cao $y$ có điện tích $\mathrm{d}q = \lambda\,\mathrm{d}y$, và nó cách P một khoảng $r = \sqrt{x^2 + y^2}$. Điện trường của nó có độ lớn $k\lambda\,\mathrm{d}y/r^2$. Thành phần theo $x$ bằng độ lớn này nhân với $x/r$, và thành phần theo $y$ bằng độ lớn nhân với $-y/r$. Phần ở $-y$ cho cùng thành phần $x$ và thành phần $y$ ngược chiều, nên $E_y = 0$. Để tìm $E_x$, cộng các thành phần $x$ của mọi phần:
$$ E_x = \int_{-L/2}^{L/2} \frac{k\lambda x\,\mathrm{d}y}{(x^2 + y^2)^{3/2}} . $$
Phép đổi biến $y = x\tan\theta$ (math3:N1, Chương 12) cho $\int \mathrm{d}y/(x^2 + y^2)^{3/2} = y/(x^2\sqrt{x^2 + y^2})$; bạn có thể kiểm tra bằng cách lấy đạo hàm. Do đó
$$ E_x = k\lambda x \left[\frac{y}{x^2\sqrt{x^2 + y^2}}\right]_{-L/2}^{L/2} = \frac{k\lambda L}{x\sqrt{x^2 + L^2/4}} = \frac{kQ}{x\sqrt{x^2 + L^2/4}} . $$ {#eq:efl-rod}
:::

::: lean der:efl-rod
Lean kiểm tra phép suy ra này với $x > 0$ và mọi $k$, $\lambda$ và $L$. Với tích phân của Mathlib, nó chỉ ra rằng tích phân của $k\lambda x/(x^2 + y^2)^{3/2}$ từ $-L/2$ tới $L/2$ bằng $k\lambda L/(x\sqrt{x^2 + L^2/4})$, như trong @eq:efl-rod. Nó dùng đạo hàm của $y/(x^2\sqrt{x^2 + y^2})$. Lean cũng kiểm tra @der:efl-ring với $R \ne 0$, với điện tích $Q/(2\pi)$ trên một đơn vị góc. Trên vòng, nó chỉ ra rằng tích phân của các thành phần vuông góc với trục, tỉ lệ với $\cos\theta$ và $\sin\theta$, bằng $0$, và các thành phần dọc theo trục cộng lại thành $kQz/(z^2 + R^2)^{3/2}$, như trong @eq:efl-ring. Nó kiểm tra @der:efl-disc với $z > 0$: tích phân của các vòng từ $0$ tới $R$ bằng $2\pi k\sigma(1 - z/\sqrt{z^2 + R^2})$, và $2\pi k = 1/(2\varepsilon_0)$ với $k = 1/(4\pi\varepsilon_0)$ và $\varepsilon_0 \ne 0$. Điện trường của các phần là giả thiết trong Lean.
:::

Bước 5 kiểm tra kết quả. Ở xa thanh, khi $x \gg L$, căn bậc hai gần bằng $x$, và $E \approx kQ/x^2$: thanh trông như một điện tích điểm, đúng như ta mong đợi. Ở gần thanh, khi $x \ll L$, căn bậc hai gần bằng $L/2$, và
$$ E \approx \frac{2k\lambda}{x} . $$ {#eq:efl-line}
Đây là điện trường của một [đường thẳng tích điện dài vô hạn]{.idx key="đường thẳng tích điện!dài vô hạn"}. Nó chỉ giảm theo $1/x$: khi bạn ra xa, điện trường của mỗi phần giảm, nhưng có thêm nhiều phần của đường thẳng nằm ở góc nhỏ so với đường trung trực và góp vào điện trường. Ở rất gần một thanh dài, hai đầu xa hầu như không ảnh hưởng, và thanh tác dụng như thể nó không có đầu.

::: example ex:efl-rod (Một thanh tích điện)
Một thanh nhựa dài \qty{20}{cm} mang \qty{10}{nC}, phân bố đều. Tìm điện trường cách trung điểm của thanh \qty{5.0}{cm}, trên đường trung trực, và so sánh với hai giới hạn.

Theo @eq:efl-rod với $Q = \qty{1.0e-8}{C}$, $x = \qty{0.050}{m}$ và $L/2 = \qty{0.10}{m}$,
$$ E = \frac{8.99 \times 10^9 \times 1.0 \times 10^{-8}}{0.050 \times \sqrt{0.050^2 + 0.10^2}}\ \mathrm{N/C} = \qty{1.61e4}{N/C} . $$
Đường thẳng dài vô hạn, với $\lambda = \qty{5.0e-8}{C/m}$, cho $2k\lambda/x = \qty{1.80e4}{N/C}$, lớn hơn giá trị đúng 12 %. Một điện tích điểm cho $kQ/x^2 = \qty{3.6e4}{N/C}$, lớn gấp hơn hai lần giá trị đúng. Ở khoảng cách này, bằng một phần tư chiều dài thanh, thanh giống một đường thẳng dài vô hạn hơn là một điểm. @fig:efl-rod-field so sánh ba công thức ở mọi khoảng cách.
:::

::: figure fig:efl-rod-field {fig=e1-02-rod-field width=0.8}
Điện trường của một thanh trên đường trung trực, theo đơn vị $kQ/L^2$, theo $x/L$ trên trục log-log. Gần thanh nó theo điện trường của một đường thẳng dài vô hạn (nét đứt, hệ số góc $-1$); ở xa, theo điện trường của một điện tích điểm (nét chấm, hệ số góc $-2$). Điểm đánh dấu @ex:efl-rod.
:::

## Vòng tròn tích điện

Một [vòng mảnh]{.idx key="vòng tích điện"} bán kính $R$ mang điện tích $Q$ phân bố đều. Ta cần tìm điện trường tại P trên trục của vòng, cách tâm một khoảng $z$ (@fig:efl-ring-axis).

::: figure fig:efl-ring-axis {fig=e1-02-ring-axis width=0.8}
Một vòng bán kính $R$ nhìn nghiêng, và điểm P trên trục của nó. Các phần của vòng ở trên cùng và ở dưới cùng gây ra các điện trường $\mathrm{d}\mathbf{E}$ hợp cùng một góc $\alpha$ với trục. Các thành phần vuông góc với trục của chúng triệt tiêu nhau, và các thành phần dọc theo trục cộng lại.
:::

::: derivation der:efl-ring (Điện trường trên trục của vòng)
Mỗi phần $\mathrm{d}q$ của vòng cách P cùng một khoảng $r = \sqrt{z^2 + R^2}$, và điện trường $\mathrm{d}\mathbf{E}$ của nó hợp cùng một góc $\alpha$ với trục, với $\cos\alpha = z/r$. Phần ở phía đối diện của vòng gây ra điện trường có thành phần vuông góc với trục ngược chiều, nên các thành phần vuông góc với trục triệt tiêu nhau từng cặp. Các thành phần dọc theo trục đều bằng $k\,\mathrm{d}q\cos\alpha/r^2$, và chúng cộng lại. Vì $r$ và $\alpha$ như nhau với mọi phần, tích phân trên vòng là tổng các điện tích, $\int \mathrm{d}q = Q$:
$$ E_z = \frac{k\cos\alpha}{r^2}\int \mathrm{d}q = \frac{kQz}{(z^2 + R^2)^{3/2}} . $$ {#eq:efl-ring}
:::

Tại tâm, $z = 0$, điện trường bằng không: mỗi phần của vòng có một phần đối xứng ở phía bên kia, và điện trường của chúng triệt tiêu nhau. Ở xa, khi $z \gg R$, $(z^2 + R^2)^{3/2} \approx z^3$, và $E_z \approx kQ/z^2$, điện trường của một điện tích điểm. Giữa hai giới hạn này điện trường có một giá trị lớn nhất. @exr:efl-ring-max chứng tỏ rằng nó ở $z = R/\sqrt2$, tại đó $E_z = 2kQ/(3\sqrt3 R^2) = 0{,}385\,kQ/R^2$ (@fig:efl-ring-field).

::: figure fig:efl-ring-field {fig=e1-02-ring-field width=0.8 interactive=ring-disc-axis}
Điện trường trên trục của một vòng, theo đơn vị $kQ/R^2$, theo $z/R$. Nó bằng không tại tâm, lớn nhất tại $z = R/\sqrt2$, và ở xa thì gần bằng điện trường $kQ/z^2$ của một điện tích điểm (nét đứt). Điểm đen đánh dấu @ex:efl-ring.
:::

::: example ex:efl-ring (Điện trường của một vòng)
Một vòng bán kính \qty{5.0}{cm} mang \qty{10}{nC}. Tìm điện trường trên trục của vòng, cách tâm \qty{10}{cm}, và so sánh với điện trường của một điện tích điểm \qty{10}{nC} đặt tại tâm.

Theo @eq:efl-ring với $z = \qty{0.10}{m}$ và $R = \qty{0.050}{m}$,
$$ E_z = \frac{8.99 \times 10^9 \times 1.0 \times 10^{-8} \times 0.10}{(0.10^2 + 0.050^2)^{3/2}}\ \mathrm{N/C} = \qty{6.43e3}{N/C} . $$
Điện tích điểm cho $kQ/z^2 = \qty{8.99e3}{N/C}$. Tại $z = 2R$ vòng cho 0,72 lần điện trường của điện tích điểm: điện tích của nó trải ra trên một vòng, và điện trường của các phần không hướng thẳng dọc theo trục.
:::

## Đĩa và mặt phẳng

Một [đĩa mỏng]{.idx key="đĩa tích điện"} bán kính $R$ mang điện tích phân bố đều với mật độ mặt $\sigma$. Chia đĩa thành các vòng mảnh, như trên @fig:efl-disc-rings, và cộng điện trường của các vòng theo @eq:efl-ring.

::: figure fig:efl-disc-rings {fig=e1-02-disc-rings width=0.8}
Một đĩa được chia thành các vòng mảnh. Vòng bán kính $s$ và bề rộng $\mathrm{d}s$ mang $\mathrm{d}q = \sigma\,2\pi s\,\mathrm{d}s$, và nó gây ra điện trường $\mathrm{d}E_z$ của một vòng tại P trên trục.
:::

::: derivation der:efl-disc (Điện trường trên trục của đĩa)
Vòng bán kính $s$ và bề rộng $\mathrm{d}s$ có diện tích $2\pi s\,\mathrm{d}s$ và điện tích $\mathrm{d}q = 2\pi\sigma s\,\mathrm{d}s$. Theo @eq:efl-ring nó gây ra điện trường $\mathrm{d}E_z = kz\,\mathrm{d}q/(z^2 + s^2)^{3/2}$ dọc theo trục. Mọi vòng đều gây ra điện trường dọc theo trục, nên các điện trường cộng lại như các số. Với phép đổi biến $u = z^2 + s^2$, $\mathrm{d}u = 2s\,\mathrm{d}s$,
$$ E_z = \int_0^R \frac{2\pi k\sigma z s\,\mathrm{d}s}{(z^2 + s^2)^{3/2}} = 2\pi k\sigma z\left[-\frac{1}{\sqrt{z^2 + s^2}}\right]_0^R = 2\pi k\sigma\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$
Với $k = 1/(4\pi\varepsilon_0)$, $2\pi k = 1/(2\varepsilon_0)$, và với $z > 0$
$$ E_z = \frac{\sigma}{2\varepsilon_0}\left(1 - \frac{z}{\sqrt{z^2 + R^2}}\right) . $$ {#eq:efl-disc}
:::

Kiểm tra các giới hạn. Ở xa, khi $z \gg R$, viết $z/\sqrt{z^2 + R^2} = (1 + R^2/z^2)^{-1/2} \approx 1 - R^2/(2z^2)$. Khi đó $E_z \approx \sigma R^2/(4\varepsilon_0 z^2) = k\,\sigma\pi R^2/z^2 = kQ/z^2$, điện trường của một điện tích điểm $Q = \sigma\pi R^2$. Ở gần đĩa, hoặc với một đĩa lớn đến mức $R \gg z$, tỉ số $z/\sqrt{z^2 + R^2}$ tiến tới không, và
$$ E = \frac{\sigma}{2\varepsilon_0} . $$ {#eq:efl-plane}
Đây là điện trường của một [mặt phẳng tích điện rộng vô hạn]{.idx key="mặt phẳng tích điện!rộng vô hạn"}. Nó hoàn toàn không phụ thuộc vào khoảng cách đến mặt phẳng (@fig:efl-disc-field). Khi bạn ra xa mặt phẳng, điện trường của mỗi phần giảm, nhưng một phần lớn hơn của mặt phẳng nằm ở góc nhỏ so với trục và đẩy dọc theo trục. Với mặt phẳng, hai hiệu ứng này bù trừ nhau.

::: figure fig:efl-disc-field {fig=e1-02-disc-field width=0.8}
Điện trường trên trục của một đĩa, theo đơn vị $\sigma/2\varepsilon_0$, theo $z/R$. Gần đĩa nó gần bằng điện trường của một mặt phẳng rộng vô hạn (nét đứt); ở xa, gần bằng điện trường $kQ/z^2$ của một điện tích điểm (nét chấm). Tại $z = R/10$ nó bằng 0,900 giá trị của mặt phẳng.
:::

::: example ex:efl-disc (Một đĩa và giới hạn mặt phẳng)
Một đĩa nhựa bán kính \qty{10}{cm} mang \qty{10}{nC}, phân bố đều trên một mặt. Tìm điện trường trên trục của đĩa, cách tâm \qty{1.0}{cm}, và sai số của công thức mặt phẳng tại đó.

Mật độ mặt là $\sigma = Q/(\pi R^2) = 1{,}0 \times 10^{-8}/(\pi \times 0{,}10^2)\ \mathrm{C/m^2} = \qty{3.18e-7}{C/m^2}$, và
$$ \frac{\sigma}{2\varepsilon_0} = \frac{3.18 \times 10^{-7}}{2 \times 8.85 \times 10^{-12}}\ \mathrm{N/C} = \qty{1.80e4}{N/C} . $$
Tại $z = \qty{1.0}{cm} = R/10$, biểu thức trong ngoặc của @eq:efl-disc bằng $1 - 0{,}1/\sqrt{1{,}01} = 0{,}900$, nên $E_z = \qty{1.62e4}{N/C}$. Công thức mặt phẳng cho giá trị lớn hơn giá trị đúng 11 %. Ngay cả ở một phần mười bán kính, mép đĩa vẫn có ảnh hưởng: phần mặt phẳng nằm ngoài mép đĩa sẽ cho một phần mười điện trường của mặt phẳng.
:::

Đặt một mặt phẳng thứ hai có mật độ $-\sigma$ song song với mặt thứ nhất (@fig:efl-plane, b). Giữa hai mặt phẳng, hai điện trường cùng chiều, từ mặt dương sang mặt âm, và chúng cộng lại thành $\sigma/\varepsilon_0$. Bên ngoài, chúng ngược chiều và triệt tiêu nhau. Hai bản phẳng rộng song song mang điện tích trái dấu tạo ra giữa chúng một điện trường mạnh, như nhau tại mọi điểm, và hầu như không có điện trường bên ngoài. Đây là [tụ điện]{.idx} của Chương 5, và là các bản làm lệch của [ống tia âm cực]{.idx} ở phần sau của chương này.

::: figure fig:efl-plane {fig=e1-02-plane width=0.8}
(a) Một mặt phẳng rộng vô hạn với mật độ $\sigma$, nhìn từ cạnh. Các đường sức điện rời nó vuông góc ở cả hai phía, cách đều nhau ở mọi khoảng cách: $E = \sigma/2\varepsilon_0$ ở mỗi phía. (b) Hai mặt phẳng với $+\sigma$ và $-\sigma$: điện trường bằng $\sigma/\varepsilon_0$ giữa chúng và bằng không bên ngoài. Các đường sức giữa hai mặt gần nhau gấp đôi so với hình (a), vì điện trường mạnh gấp đôi.
:::

::: check chk:efl-continuous
1. Một dây dẫn dài \qty{2.0}{m} mang $-\qty{4.0}{nC}$, phân bố đều. $\lambda$ bằng bao nhiêu?
2. Dùng @eq:efl-line để tìm điện trường cách một dây dẫn thẳng dài \qty{2.0}{cm}, với $\lambda = \qty{1.0}{nC/m}$.
3. Điện trường tại tâm của một vòng tích điện bằng bao nhiêu? Giải thích mà không dùng công thức.
4. Bạn đi từ vị trí cách tâm của một tấm tích điện rộng \qty{1}{cm} ra vị trí cách \qty{2}{cm}. Điện trường thay đổi bao nhiêu lần? Với một dây dẫn dài tích điện thì sao? Và với một điện tích điểm?
:::
