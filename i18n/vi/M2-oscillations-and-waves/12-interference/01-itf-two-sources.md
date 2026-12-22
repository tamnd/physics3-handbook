---
title: Hai nguồn
source: content/M2-oscillations-and-waves/12-interference/01-itf-two-sources.md
source_hash: "9b23e6d6"
translator: agent:m1ch13
reviewed_by: ""
---

Cho hai loa phát cùng một âm đều, rồi đi ngang qua trước chúng theo một đường thẳng. Âm to lên, nhỏ đi gần như tắt hẳn, rồi lại to lên, dù không ai đụng tới nút âm lượng. Mục này tìm xem các chỗ âm to và các chỗ âm nhỏ nằm ở đâu. Cả hai sóng đều tới mỗi điểm, và [nguyên lí chồng chất]{.idx key="chồng chất, nguyên lí"} (@sec:weq-linearity) cho phép ta cộng chúng lại. Tổng của chúng phụ thuộc vào quãng đường mà mỗi sóng đã đi. Kết quả là một hình ảnh cố định gồm các đường âm to và các đường âm nhỏ, cùng với một công thức cho cường độ tại mỗi điểm. Phần cuối cho thấy năng lượng không mất đi ở các chỗ âm nhỏ.

## Hiệu đường đi {#sec:itf-path-difference}

Lấy hai nguồn nhỏ $S_1$ và $S_2$ cách nhau một khoảng $d$, như trên @fig:itf-two-paths. Chúng phát ra các sóng cùng tần số $f$, nên cùng bước sóng $\lambda = v/f$. Chúng cùng pha: hai nguồn đạt đỉnh sóng tại cùng một thời điểm. Môi trường đứng yên, và các biên độ nhỏ, nên các sóng tuân theo phương trình sóng và cộng với nhau mà không làm thay đổi nhau. Một điểm $P$ cách $S_1$ một khoảng $r_1$ và cách $S_2$ một khoảng $r_2$. Ta coi hai biên độ tại $P$ bằng nhau, bằng $A$. Điều này đúng khi $r_1$ và $r_2$ chỉ khác nhau một phần nhỏ, vì biên độ của một sóng cầu chỉ giảm theo $1/r$ (@eq:wsp-spherical-wave). Khi đó hai sóng tại $P$ là

$$ \psi_1 = A\cos(\omega t - k r_1), \qquad \psi_2 = A\cos(\omega t - k r_2), $$ {#eq:itf-two-waves}

và sóng tại $P$ là tổng của chúng, $\psi = \psi_1 + \psi_2$. Sự cộng của hai hay nhiều sóng, cùng với hình ảnh các biên độ lớn và nhỏ mà nó tạo ra, là **giao thoa**.

Hai sóng của @eq:itf-two-waves chỉ khác nhau về pha. Sóng thứ hai đi xa hơn một đoạn

$$ \Delta = r_2 - r_1, \qquad \phi = k\Delta = 2\pi\,\frac{\Delta}{\lambda}. $$ {#eq:itf-path-difference}

Độ dài $\Delta$ là **hiệu đường đi**, và $\phi$ là độ lệch pha của hai sóng tại $P$. Độ lệch pha $\phi$ không phải là pha ban đầu $\varphi$ của @sec:sho-solution. Một điểm ở phía $S_1$ có $\Delta > 0$. Một điểm trên đường thẳng vuông góc với $S_1 S_2$ tại trung điểm $O$ của nó (đường trung trực) có $\Delta = 0$.

::: figure fig:itf-two-paths {fig=m2-12-two-paths width=0.62}
Hai đường đi từ các nguồn tới một điểm $P$. Cung tròn tâm $P$ đi qua $S_1$ đánh dấu trên $r_2$ phần đường dài thêm mà sóng thứ hai phải đi: hiệu đường đi $\Delta$ (màu đỏ).
:::

Nếu $\Delta$ bằng một số nguyên lần bước sóng, một đỉnh sóng của sóng này tới cùng lúc với một đỉnh sóng của sóng kia. Hai sóng cộng lại thành biên độ $2A$. Đó là **giao thoa tăng cường**. Nếu $\Delta$ bằng một số nguyên lần bước sóng cộng thêm một nửa, một đỉnh sóng tới cùng lúc với một hõm sóng. Hai sóng triệt tiêu nhau, và tại $P$ âm nhỏ. Đó là **giao thoa triệt tiêu**. Với hai nguồn cùng pha, các chỗ âm to có giá trị thứ nhất của $\Delta$ dưới đây, và các chỗ âm nhỏ có giá trị thứ hai:

$$ \Delta = n\lambda, \qquad \Delta = \left(n + \frac{1}{2}\right)\lambda, \qquad n = 0, \pm 1, \pm 2, \ldots $$ {#eq:itf-loud-quiet}

Một chỗ âm nhỏ chỉ im lặng hẳn khi hai biên độ bằng nhau. Phần cuối của mục này xét trường hợp hai biên độ khác nhau.

## Các đường âm to và các đường âm nhỏ {#sec:itf-hyperbolas}

Mọi điểm có cùng một giá trị $\Delta$ nằm trên một đường cong. Trên đường đó, hiệu các khoảng cách tới hai điểm cố định không đổi. Đây chính là định nghĩa của một [hypebol]{.idx key="hypebol!của các điểm âm nhỏ"} nhận hai nguồn làm hai tiêu điểm. Trong không gian, mặt ứng với một giá trị $\Delta$ là mặt mà hypebol này tạo ra khi quay quanh đường thẳng $S_1 S_2$. Trong mỗi mặt phẳng đi qua hai nguồn, nó là một hypebol. Giá trị $\Delta = 0$ cho một đường thẳng, đường trung trực. Đặt $O$ ở gốc tọa độ, trục $x$ dọc theo đường trung trực và $S_1$ tại $(0, d/2)$; khi đó nhánh ở phía $S_1$ là

$$ \frac{y^2}{(\Delta/2)^2} - \frac{x^2}{d^2/4 - \Delta^2/4} = 1, \qquad y > 0. $$ {#eq:itf-hyperbola}

Độ lớn của $\Delta$ không bao giờ vượt quá $d$, vì một cạnh của tam giác $S_1 S_2 P$ không bao giờ dài hơn tổng hai cạnh kia. Vậy số đường âm to và đường âm nhỏ là hữu hạn. Một đường âm to có $|n| \le d/\lambda$. Hai nguồn cách nhau chưa tới nửa bước sóng thì không có đường âm nhỏ nào.

@fig:itf-two-sources cho thấy hình ảnh giao thoa của hai loa trong @ex:itf-two-speakers. Hình bên trái là tổng của hai sóng tại một thời điểm. Một [khay sóng nước]{.idx} cho thấy cùng hình ảnh đó trên mặt nước: hai cần rung gõ nhẹ vào mặt nước cùng pha, và một ngọn đèn phía trên khay chiếu các đỉnh sóng thành những vạch sáng lên một màn bên dưới. Các vòng sóng của hai cần rung cắt nhau. Dọc theo một số đường cong, một đỉnh sóng của hệ này luôn gặp một hõm sóng của hệ kia, và nước ở đó không dao động. Đó là các đường âm nhỏ, và chúng tỏa ra từ khoảng giữa hai cần rung. Hình bên phải cho thấy cường độ trung bình, đại lượng mà micro hay tai đo được.

::: figure fig:itf-two-sources {fig=m2-12-two-sources width=1 interactive=itf-two-sources}
Hai nguồn cùng pha, nhìn từ trên xuống. (a) Hãy tìm các đường cong ở đó đỉnh sóng (màu đỏ) của sóng này gặp hõm sóng (màu xám) của sóng kia, và mặt nước giữ phẳng. (b) Hãy đi theo một đường âm nhỏ đứt nét hay một đường âm to liền nét ra xa các nguồn: mỗi đường là một hypebol, và ở xa mỗi đường trở thành một đường thẳng. Trong hình động, hãy thay đổi khoảng cách giữa hai nguồn hay tần số, và quan sát các đường dịch chuyển.
:::

## Ở xa các nguồn {#sec:itf-far-away}

Ở xa hai nguồn, mỗi hypebol tiến sát tới một đường thẳng qua $O$. Vậy ở xa, một đường âm nhỏ là một hướng, và một góc mô tả được nó. Gọi $\theta$ là góc giữa hướng tới $P$ và đường trung trực, đo tại $O$, dương về phía $S_1$.

::: derivation der:itf-far-delta (Hiệu đường đi ở xa)
Đặt $P$ cách $O$ một khoảng $r$ theo hướng $\theta$, tại điểm $(r\cos\theta, r\sin\theta)$. Với $S_1 = (0, d/2)$ và $S_2 = (0, -d/2)$,
$$ r_1^2 = r^2 - rd\sin\theta + \frac{d^2}{4}, \qquad r_2^2 = r^2 + rd\sin\theta + \frac{d^2}{4}. $$
Trừ hai đẳng thức cho nhau, và dùng $r_2^2 - r_1^2 = (r_2 - r_1)(r_2 + r_1)$:
$$ \Delta = r_2 - r_1 = \frac{2rd\sin\theta}{r_1 + r_2}. $$
Đẳng thức này đúng tại mọi điểm. Ở xa các nguồn, $r \gg d$, cả hai khoảng cách đều gần bằng $r$, và $r_1 + r_2 \approx 2r$. Khi đó
$$ \Delta = d\sin\theta \qquad (r \gg d). $$ {#eq:itf-far-delta}
Tính kĩ hơn tới bậc tiếp theo theo $d/r$, ta được $r_1 + r_2 = 2r\,[1 + d^2\cos^2\theta/(8r^2)]$. Vậy sai số của @eq:itf-far-delta bằng một phần $d^2\cos^2\theta/(8r^2)$ của $\Delta$, nhiều nhất là $1/72$, tức \qty{1.4}{%}, tại $r = 3d$.
:::

@fig:itf-far-geometry cho thấy cùng kết quả đó bằng hình vẽ. Ở xa, hai đường đi tới $P$ gần như song song. Hạ một đường vuông góc từ $S_1$ xuống đường đi từ $S_2$. Sau đường vuông góc này, hai đường đi tới $P$ dài bằng nhau. Trước nó, đường đi từ $S_2$ có thêm một cạnh của một tam giác vuông, dài $d\sin\theta$.

::: figure fig:itf-far-geometry {fig=m2-12-far-geometry width=0.75}
Ở xa, hai đường đi song song. Hãy tìm góc vuông: cạnh ngắn màu đỏ của tam giác là hiệu đường đi, và góc tại $S_1$ bằng $\theta$.
:::

Với @eq:itf-far-delta, @eq:itf-loud-quiet cho các hướng ở xa hai nguồn cùng pha. Các hướng âm to có giá trị thứ nhất của $\sin\theta$ dưới đây, và các hướng âm nhỏ có giá trị thứ hai:

$$ \sin\theta = n\,\frac{\lambda}{d}, \qquad \sin\theta = \left(n + \frac{1}{2}\right)\frac{\lambda}{d}. $$ {#eq:itf-far-angles}

::: example ex:itf-two-speakers (Các đường âm nhỏ của hai loa)
Hai loa nhỏ đặt cách nhau $\qty{1.00}{m}$ trên một bãi đất trống. Chúng phát cùng một âm $\qty{680}{Hz}$, cùng pha. Lấy $v = \qty{343}{m/s}$ [@cramer1993]. Ở xa hai loa, theo những hướng nào thì âm nhỏ, và theo những hướng nào thì âm to?

*Lời giải.* Bước sóng là $\lambda = v/f = (\qty{343}{m/s})/(\qty{680}{Hz}) = \qty{0.5044}{m}$, nên $\lambda/d = 0{,}5044$. Theo @eq:itf-far-angles, các hướng âm nhỏ có

$$ n = 0:\ \sin\theta = 0.2522,\ \theta = \qty{14.6}{°}; \qquad n = 1:\ \sin\theta = 0.7566,\ \theta = \qty{49.2}{°}. $$

Với $n = 2$, $\sin\theta = 1{,}261$, không góc nào có giá trị sin như vậy. Các giá trị âm của $n$ cho cùng các góc đó ở phía bên kia. Vậy có bốn đường âm nhỏ, hai đường ở mỗi bên đường trung trực. Các hướng âm to là $\theta = 0$ và $\sin\theta = \pm 0{,}5044$, $\theta = \pm\qty{30.3}{°}$. Với $n = 2$, $\sin\theta = 1{,}009$, cũng không góc nào có giá trị sin như vậy.

*Kiểm tra.* Số đường phù hợp với $|\Delta| \le d$: các bội bán nguyên của $\lambda$ nhỏ hơn $d = 1{,}98\lambda$ là $\lambda/2$ và $3\lambda/2$, ở mỗi bên. @fig:itf-far-intensity cho thấy cường độ theo góc, tính từ @eq:itf-two-intensity ở dưới. Các cực tiểu của nó rơi đúng vào bốn góc âm nhỏ. Ngoài trời, mặt đất phản xạ một phần âm, nên các chỗ âm nhỏ không hoàn toàn im lặng.
:::

::: figure fig:itf-far-intensity {fig=m2-12-far-intensity width=1}
Cường độ ở xa hai loa theo góc. Hãy so sánh đường cong với đường nét đứt: ở một số góc đường cong vượt lên trên tổng cường độ của hai nguồn, và ở các góc khác nó xuống dưới tổng đó.
:::

Góc ở xa cũng là hướng của đường tiệm cận của mỗi hypebol. Khi $x$ lớn, @eq:itf-hyperbola cho $y \approx x\,\Delta/\sqrt{d^2 - \Delta^2}$, một đường thẳng qua $O$ với góc $\tan\theta = \Delta/\sqrt{d^2 - \Delta^2}$. Khi đó $\sin\theta = \Delta/d$, giống như @eq:itf-far-delta.

::: example ex:itf-quiet-near (Một đường âm nhỏ ở gần hai loa)
Bạn đi dọc theo một đường thẳng ở trước hai loa của @ex:itf-two-speakers một khoảng $\qty{3.00}{m}$, song song với $S_1 S_2$, ở phía $S_1$. Điểm âm nhỏ thứ nhất trên đường này ở đâu? Hãy so sánh kết quả chính xác với quy tắc ở xa.

*Lời giải.* Với $d = \qty{1.00}{m}$ và $\lambda = \qty{0.5044}{m}$, đường âm nhỏ thứ nhất có $\Delta = \lambda/2 = \qty{0.2522}{m}$. Trong @eq:itf-hyperbola, $\Delta/2 = \qty{0.1261}{m}$ và $d^2/4 - \Delta^2/4 = \qty{0.25}{m^2} - \qty{0.0159}{m^2} = \qty{0.2341}{m^2}$. Tại $x = \qty{3.00}{m}$,

$$ y = \frac{\Delta}{2}\sqrt{1 + \frac{x^2}{d^2/4 - \Delta^2/4}} = (\qty{0.1261}{m})\sqrt{1 + 38.45} = \qty{0.792}{m}. $$

Quy tắc ở xa cho hướng $\sin\theta = 0{,}2522$, nên $\tan\theta = 0{,}2522/\sqrt{1 - 0{,}2522^2} = 0{,}2606$, và $y = x\tan\theta = \qty{3.00}{m} \times 0{,}2606 = \qty{0.782}{m}$. Hai kết quả khác nhau $\qty{1.0}{cm}$. Với đường âm nhỏ thứ hai, $\Delta = 3\lambda/2$, các bước tương tự cho $\qty{3.492}{m}$ và $\qty{3.471}{m}$, cách nhau $\qty{2.1}{cm}$.

*Kiểm tra.* Tại $\qty{3.00}{m}$, người đi cách hai loa ba lần $d$, và quy tắc ở xa đúng tới khoảng một phần trăm, như phép dẫn đã cho biết. @fig:itf-asymptotes cho thấy hai hypebol và các đường tiệm cận của chúng.
:::

::: figure fig:itf-asymptotes {fig=m2-12-asymptotes width=0.66}
Hai đường âm nhỏ đầu tiên ở phía $S_1$, cùng các đường tiệm cận của chúng. Hãy nhìn đường thẳng $x = \qty{3}{m}$: mỗi chấm (điểm âm nhỏ chính xác) nằm gần vòng tròn nhỏ của nó (quy tắc ở xa).
:::

## Cường độ của hai sóng {#sec:itf-two-intensity}

Ở khoảng giữa một chỗ âm to và một chỗ âm nhỏ, âm to tới mức nào? Micro hay tai phản ứng với giá trị trung bình của $\psi^2$ trong một chu kì. Với một sóng chạy, cường độ của Chương 7 tỉ lệ với giá trị trung bình này. Ở xa hai nguồn, hai sóng truyền theo gần như cùng một hướng, và điều đó cũng đúng cho tổng của chúng. Gọi $I_1$ là cường độ mà một nguồn tạo ra tại $P$ khi nguồn kia tắt. Số phức cho cường độ của tổng chỉ trong vài dòng.

::: derivation der:itf-phasor-two (Tổng của hai sóng cùng tần số)
Như ở Chương 1 (@eq:sho-complex), viết mỗi sóng là phần thực của một sóng phức: $\psi_j = \mathrm{Re}\,[A e^{i(\omega t - kr_j)}]$. Đặt $\alpha = -kr_1$ và $\beta = -kr_2$. Khi đó tổng là $\psi = \mathrm{Re}\,[A(e^{i\alpha} + e^{i\beta})\,e^{i\omega t}]$, một sóng cùng tần số với biên độ phức $A(e^{i\alpha} + e^{i\beta})$. Bình phương độ lớn của nó bằng $A^2$ nhân với
$$ |e^{i\alpha} + e^{i\beta}|^2 = (e^{i\alpha} + e^{i\beta})(e^{-i\alpha} + e^{-i\beta}) = 2 + e^{i(\alpha - \beta)} + e^{-i(\alpha - \beta)} = 2 + 2\cos(\alpha - \beta). $$ {#eq:itf-phasor-two}
Với một sóng $\psi = \mathrm{Re}\,[\tilde{A} e^{i\omega t}]$, giá trị trung bình của $\psi^2$ trong một chu kì là $|\tilde{A}|^2/2$. Vậy cường độ tỉ lệ với bình phương độ lớn của biên độ phức, và một sóng cho $I_1$ ứng với độ lớn $A$. Với $\alpha - \beta = k(r_2 - r_1) = \phi$,
$$ \frac{I}{I_1} = 2 + 2\cos\phi = 4\cos^2\frac{\phi}{2}. $$
:::

Vậy cường độ tại một điểm ở đó hai sóng có độ lệch pha $\phi$ là

$$ I = 4I_1\cos^2\frac{\phi}{2} = 4I_1\cos^2\frac{\pi\Delta}{\lambda}. $$ {#eq:itf-two-intensity}

Công thức này đúng cho hai sóng cùng tần số có cùng biên độ tại điểm đang xét. Nó bằng $4I_1$ trên một đường âm to và bằng không trên một đường âm nhỏ. Ở xa, $\Delta = d\sin\theta$ cho đường cong của @fig:itf-far-intensity. @fig:itf-phasor-two trình bày phép dẫn này bằng các mũi tên, giống cách @fig:sho-complex-sum cộng hai mũi tên quay. Mỗi mũi tên có độ dài 1. Mũi tên thứ hai quay một góc $\phi$ so với mũi tên thứ nhất, và tổng của chúng dài $2\cos(\phi/2)$.

::: figure fig:itf-phasor-two {fig=m2-12-phasor-two width=1}
Các biên độ phức của hai sóng biểu diễn bằng các mũi tên nối đầu với đuôi, và tổng của chúng (màu đỏ), với ba độ lệch pha. Hãy quan sát tổng co lại về không khi mũi tên thứ hai quay ngược lại.
:::

Khi các biên độ $A_1$ và $A_2$ tại điểm đó khác nhau, các bước tương tự cho $|A_1e^{i\alpha} + A_2e^{i\beta}|^2 = A_1^2 + A_2^2 + 2A_1A_2\cos\phi$, nên

$$ I = I_1 + I_2 + 2\sqrt{I_1 I_2}\,\cos\phi, $$ {#eq:itf-two-general}

trong đó $I_2$ là cường độ mà nguồn thứ hai tạo ra tại điểm đó khi nguồn thứ nhất tắt. Số hạng cuối là số hạng giao thoa. Cường độ biến thiên từ $(\sqrt{I_1} - \sqrt{I_2})^2$ trên một đường âm nhỏ tới $(\sqrt{I_1} + \sqrt{I_2})^2$ trên một đường âm to.

## Năng lượng không mất đi {#sec:itf-energy}

Trên một đường âm nhỏ, cường độ bằng không. Trên một đường âm to, cường độ bằng $4I_1$, gấp đôi tổng $I_1 + I_2 = 2I_1$ của hai nguồn. Năng lượng không bị mất trên các đường âm nhỏ. Hai sóng mang nó đi dọc theo các đường âm to thay vì các đường âm nhỏ. Giá trị trung bình của $\cos^2$ trong một chu kì trọn vẹn là $1/2$, nên giá trị trung bình của @eq:itf-two-intensity trong một chu kì trọn vẹn của $\phi$ là $2I_1$. Trong một vùng mà ở đó $\phi$ chạy qua nhiều chu kì, cường độ trung bình bằng tổng của hai cường độ. Điều này cũng đúng cho giá trị trung bình theo mọi hướng ở xa, khi hai nguồn cách nhau nhiều bước sóng. Với hai loa của @ex:itf-two-speakers, $kd = 12{,}5$, và giá trị trung bình theo mọi hướng khác $2I_1$ chưa tới \qty{1}{%}. Khi $d$ nhỏ hơn khoảng một bước sóng, giá trị trung bình theo mọi hướng không bằng $2I_1$: khi đó mỗi nguồn đẩy ngược lại áp suất của nguồn kia, và công suất của các nguồn thay đổi [@pierce2019]. Một bài tập ở cuối chương tính trường hợp này.

Ở gần các nguồn, một chỗ âm nhỏ chỉ có âm rất yếu chứ không im lặng. Hai khoảng cách khác nhau, nên hai biên độ khác nhau, và @eq:itf-two-general cho cường độ nhỏ nhất $(\sqrt{I_1} - \sqrt{I_2})^2$, khác không. Tại điểm âm nhỏ của @ex:itf-quiet-near, $r_1 = \qty{3.014}{m}$ và $r_2 = r_1 + \Delta = \qty{3.266}{m}$. Các biên độ giảm theo $1/r$, nên $A_2/A_1 = r_1/r_2 = 0{,}923$, và $I/I_1 = (1 - 0{,}923)^2 = 0{,}006$. Mức này thấp hơn mức của một loa khoảng 22 dB. Trong một căn phòng, tiếng vọng từ các bức tường còn làm các chỗ âm nhỏ to lên nhiều hơn thế rất nhiều.

::: check chk:itf-two-sources
1. Hai nguồn cùng pha phát các sóng có $\lambda = \qty{0.50}{m}$. Một điểm cách một nguồn $\qty{3.20}{m}$ và cách nguồn kia $\qty{3.95}{m}$. Tại điểm đó âm to hay nhỏ?
2. Hai loa cùng pha phát một âm, và bạn nghe ở xa. Âm đó cao lên một quãng tám. Các hướng âm nhỏ thay đổi thế nào?
3. Tại một điểm, hai sóng có cùng biên độ và độ lệch pha $\phi = \pi/3$. Tìm $I/I_1$.
4. Hai loa phát cùng pha trên một bãi đất trống. Vì sao một chỗ âm nhỏ ở gần chúng không bao giờ im lặng hoàn toàn?
:::
