---
title: Lưỡng cực điện
source: content/E1-electricity-and-magnetism/02-electric-field/03-efl-dipole.md
source_hash: "44d8878b"
translator: agent:e1ch02
reviewed_by: ""
---

Một [phân tử nước]{.idx} không có điện tích tổng, nhưng các electron của nó nằm gần nguyên tử oxy hơn các nguyên tử hiđrô. Một đầu của phân tử mang điện âm và đầu kia mang điện dương. Nhiều phân tử có tính chất này, và một nguyên tử bị kéo giãn trong điện trường cũng vậy. Mô hình đơn giản nhất cho tất cả các trường hợp đó là một cặp điện tích trái dấu.

::: definition def:efl-dipole (Lưỡng cực điện và mômen lưỡng cực điện)
Một **lưỡng cực điện** là một cặp điện tích $+q$ và $-q$ đặt cách nhau một khoảng cố định $d$. **Mômen lưỡng cực điện** của nó là vectơ
$$ \mathbf{p} = q\,\mathbf{d} , $$ {#eq:efl-dipole-moment}
trong đó $\mathbf{d}$ là vectơ đi từ $-q$ đến $+q$. Độ lớn của $\mathbf{p}$ là $p = qd$, và đơn vị SI của nó là culông mét, C m.
:::

Điện tích tổng của một lưỡng cực bằng không. Ở xa, điện trường của $+q$ và $-q$ gần như triệt tiêu nhau, nhưng không hoàn toàn, vì một điện tích ở gần hơn điện tích kia một chút. Ta tính phần còn lại, trước hết trên trục của lưỡng cực, sau đó trên [đường trung trực]{.idx key="lưỡng cực điện!điện trường trên đường trung trực"} của nó.

## Điện trường trên trục

Đặt lưỡng cực trên trục $z$, với $+q$ tại $z = d/2$ và $-q$ tại $z = -d/2$, để $\mathbf{p}$ hướng theo chiều $+z$. Lấy một điểm P trên trục tại $z > d/2$ (@fig:efl-dipole-geometry, a).

::: figure fig:efl-dipole-geometry {fig=e1-02-dipole-geometry width=0.8}
Một lưỡng cực với $+q$ ở trên $-q$ và $\mathbf{p}$ hướng lên. (a) Tại P trên trục, điện trường $\mathbf{E}_+$ của điện tích gần hơn lớn hơn $\mathbf{E}_-$, và tổng của chúng hướng theo $\mathbf{p}$. (b) Tại P trên đường trung trực, $\mathbf{E}_+$ và $\mathbf{E}_-$ có cùng độ lớn; các phần dọc theo đường trung trực của chúng triệt tiêu nhau, và tổng hướng ngược $\mathbf{p}$.
:::

::: derivation der:efl-dipole-axis (Điện trường trên trục của lưỡng cực)
Tại P, điện tích $+q$ ở khoảng cách $z - d/2$, và điện trường của nó hướng lên, theo chiều $+z$. Điện tích $-q$ ở khoảng cách $z + d/2$, và điện trường của nó hướng xuống, về phía nó. Theo nguyên lí chồng chất (@eq:efl-superposition), điện trường nằm dọc theo trục, với thành phần
$$ E_z = \frac{kq}{(z - d/2)^2} - \frac{kq}{(z + d/2)^2} . $$
Quy đồng mẫu số hai phân số. Tử số là $(z + d/2)^2 - (z - d/2)^2 = 2zd$, và mẫu số là $(z - d/2)^2 (z + d/2)^2 = (z^2 - d^2/4)^2$. Do đó
$$ E_z = \frac{2kqzd}{(z^2 - d^2/4)^2} . $$ {#eq:efl-dipole-axis-exact}
Kết quả này là chính xác. Ở xa lưỡng cực, tại $z \gg d$, số hạng $d^2/4$ nhỏ so với $z^2$, và mẫu số gần bằng $z^4$. Với $p = qd$,
$$ E_z \approx \frac{2kp}{z^3} . $$ {#eq:efl-dipole-axis}
:::

::: lean der:efl-dipole-axis
Lean kiểm tra phép suy ra này với $z \ne 0$, $z - d/2 \ne 0$ và $z + d/2 \ne 0$. Nó chỉ ra rằng hai điện trường cho @eq:efl-dipole-axis-exact. Nó cũng chỉ ra rằng @eq:efl-dipole-axis-exact bằng $2kp/z^3$ nhân với $(z^2/(z^2 - d^2/4))^2$, với $p = qd$, và thừa số này tiến tới $1$ khi $z$ tiến tới vô cùng. Lean cũng kiểm tra @der:efl-dipole-bisector với $y \ne 0$, với $r = \sqrt{y^2 + d^2/4}$. Nó chỉ ra bước đầu của @eq:efl-dipole-bisector-exact, $2(kq/r^2)((d/2)/r) = kp/r^3$. Nó cũng chỉ ra rằng $kp/r^3$ bằng $kp/y^3$ nhân với $(y/r)^3$, và thừa số này tiến tới $1$ khi $y$ tiến tới vô cùng. Hướng của các điện trường là giả thiết trong Lean.
:::

[Điện trường ở xa]{.idx key="lưỡng cực điện!điện trường ở xa"} chỉ phụ thuộc vào $q$ và $d$ qua tích $p$ của chúng. Một lưỡng cực có điện tích gấp đôi và khoảng cách bằng một nửa có cùng điện trường ở xa. Vì thế $p$, chứ không phải $q$ hay $d$, mô tả một lưỡng cực: trong một phân tử, bạn thậm chí không thể nói các điện tích nằm ở đâu, nhưng bạn đo được $p$.

Có một cách thứ hai để thấy lũy thừa $1/z^3$. Riêng điện trường của $+q$ là $kq/z^2$ tại khoảng cách $z$. Điện trường lưỡng cực là hiệu của hàm này tại hai điểm cách nhau một khoảng $d$, là $z - d/2$ và $z + d/2$. Với $d$ nhỏ, hiệu của một hàm tại hai điểm gần nhau bằng $d$ nhân với đạo hàm của nó:
$$ E_z \approx -d\,\frac{\mathrm{d}}{\mathrm{d}z}\left(\frac{kq}{z^2}\right) = \frac{2kqd}{z^3} . $$
Mỗi lần lấy đạo hàm của $1/z^2$ thêm một lũy thừa của $1/z$. Điện tích tổng của lưỡng cực bằng không, nên số hạng $1/z^2$ mất đi, và số hạng đầu tiên còn lại là $1/z^3$.

## Điện trường trên đường trung trực

Bây giờ lấy P trên đường trung trực, tức là đường thẳng đi qua tâm của lưỡng cực và vuông góc với trục của nó, ở khoảng cách $y$ tới tâm (@fig:efl-dipole-geometry, b).

::: derivation der:efl-dipole-bisector (Điện trường trên đường trung trực của lưỡng cực)
Cả hai điện tích đều ở khoảng cách $r = \sqrt{y^2 + d^2/4}$ tới P, nên cả hai điện trường đều có độ lớn $kq/r^2$. Điện trường của $+q$ hướng ra xa $+q$, và điện trường của $-q$ hướng về phía $-q$. Các phần dọc theo đường trung trực của chúng bằng nhau và ngược chiều, nên chúng triệt tiêu nhau. Các phần dọc theo trục của chúng đều hướng xuống, ngược $\mathbf{p}$. Mỗi phần này bằng độ lớn của điện trường nhân với $(d/2)/r$, côsin của góc giữa điện trường và trục. Vậy điện trường có độ lớn
$$ E = 2\,\frac{kq}{r^2}\,\frac{d/2}{r} = \frac{kqd}{r^3} = \frac{kp}{(y^2 + d^2/4)^{3/2}} , $$ {#eq:efl-dipole-bisector-exact}
và hướng ngược $\mathbf{p}$. Ở xa, tại $y \gg d$,
$$ \mathbf{E} \approx -\frac{k\mathbf{p}}{y^3} . $$ {#eq:efl-dipole-bisector}
:::

Điện trường ở xa trên đường trung trực cũng giảm theo $1/r^3$, và tại cùng khoảng cách nó chỉ mạnh bằng một nửa so với trên trục. Điều này trả lời phần thứ hai của câu hỏi Dự đoán: tại P trong @fig:efl-predict, điện trường song song với đường thẳng từ $+q$ đến $-q$, hướng về phía $-q$.

Tại một điểm bất kì ở xa lưỡng cực, ở khoảng cách $r$ theo hướng của vectơ đơn vị $\hat{\mathbf{r}}$, điện trường là
$$ \mathbf{E} = \frac{k}{r^3}\left[3(\mathbf{p}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{p}\right] . $$ {#eq:efl-dipole-far}
Trên trục, $\hat{\mathbf{r}}$ hướng theo $\mathbf{p}$, và biểu thức trong ngoặc là $3\mathbf{p} - \mathbf{p} = 2\mathbf{p}$, như trong @eq:efl-dipole-axis. Trên đường trung trực, $\mathbf{p}\cdot\hat{\mathbf{r}} = 0$, và biểu thức trong ngoặc là $-\mathbf{p}$, như trong @eq:efl-dipole-bisector. Ở đây ta nêu @eq:efl-dipole-far mà không chứng minh. Nó suy ra từ điện thế của Chương 4 bằng một phép lấy đạo hàm, và @exr:pot-dipole-field làm điều này trên trục và trên đường trung trực. @fig:efl-dipole-arrows cho thấy hướng của nó trên một lưới điểm.

::: figure fig:efl-dipole-arrows {fig=e1-02-dipole-arrows width=0.8}
Hướng của điện trường của một lưỡng cực với $\mathbf{p}$ hướng lên, vẽ bằng các mũi tên cùng độ dài, cùng với sáu đường sức điện màu xám. Trên trục, điện trường hướng theo $\mathbf{p}$; trên đường trung trực, nó hướng ngược $\mathbf{p}$.
:::

## Điện trường giảm nhanh đến mức nào?

@fig:efl-dipole-loglog vẽ điện trường trên trục theo khoảng cách trên [hệ trục log-log]{.idx key="đồ thị log-log"}. Một quy luật lũy thừa $E = Cz^n$ là một đường thẳng có hệ số góc $n$ trên hệ trục như vậy, vì $\log E = \log C + n\log z$. Điện trường của một điện tích có hệ số góc $-2$. Điện trường lưỡng cực uốn dần về một đường thẳng có hệ số góc $-3$ khi $z$ lớn gấp vài lần $d$.

::: figure fig:efl-dipole-loglog {fig=e1-02-dipole-loglog width=0.8 interactive=dipole-far-field}
Điện trường trên trục của một lưỡng cực (đường liền) theo $z/d$, trên hệ trục log-log, tính theo đơn vị $kq/d^2$. Ở xa, nó theo điện trường xa $2kp/z^3$ (nét đứt, hệ số góc $-3$). Điện trường $kq/z^2$ của một điện tích (màu xám, hệ số góc $-2$) giảm chậm hơn.
:::

::: example ex:efl-dipole-error (Điện trường xa chính xác đến đâu tại r = 5d?)
Sai số của @eq:efl-dipole-axis tại $z = 5d$ lớn bao nhiêu?

Chia điện trường chính xác @eq:efl-dipole-axis-exact cho điện trường xa @eq:efl-dipole-axis:
$$ \frac{E_\text{exact}}{E_\text{far}} = \frac{z^4}{(z^2 - d^2/4)^2} = \left(1 - \frac{d^2}{4z^2}\right)^{-2} . $$
Tại $z = 5d$, $d^2/(4z^2) = 1/100$, và tỉ số là $0{,}99^{-2} = 1{,}020$. Điện trường xa nhỏ hơn giá trị đúng 2,0 %. Trên đường trung trực, tỉ số là $(1 + d^2/4y^2)^{-3/2} = 1{,}01^{-3/2} = 0{,}985$ tại $y = 5d$, nên ở đó điện trường xa lớn hơn giá trị đúng 1,5 %. Với $x$ nhỏ, $(1 - x)^{-2} \approx 1 + 2x$: sai số giảm theo $d^2/z^2$, tức là giảm 4 lần mỗi khi khoảng cách tăng gấp đôi (@fig:efl-dipole-error). Chương trình `sims/E1/fieldlines` tính cùng các tỉ số đó từ các điện trường chính xác: 1,0203 trên trục và 0,9852 trên đường trung trực.
:::

::: figure fig:efl-dipole-error {fig=e1-02-dipole-error width=0.8}
Điện trường chính xác của một lưỡng cực chia cho điện trường xa, trên trục và trên đường trung trực, theo khoảng cách tính bằng đơn vị $d$. Tại $r = 5d$, các tỉ số là 1,020 và 0,985.
:::

## Phân tử là lưỡng cực

Trong một phân tử nước, nguyên tử oxy kéo các electron dùng chung về phía nó. Đầu oxy mang một điện tích âm nhỏ, kí hiệu $\delta^-$, còn các đầu hiđrô mang các điện tích dương nhỏ $\delta^+$ (@fig:efl-water). Mômen lưỡng cực của nước, đo từ độ dịch chuyển của các vạch phổ của nó trong một điện trường đặt vào, là $p = 1{,}855$ [debye]{.idx} [@clough1973]. Một debye bằng $\qty{3.336e-30}{C m}$, nên $p = \qty{6.19e-30}{C m}$. Mômen hướng từ oxy tới điểm giữa hai nguyên tử hiđrô. Nếu phân tử chỉ gồm các điện tích $+e$ và $-e$, chúng sẽ chỉ cách nhau $p/e = \qty{0.039}{nm}$, chưa bằng một nửa độ dài của liên kết O-H. Các điện tích của một phân tử thật phân bố trải ra, và mô hình hai điện tích điểm chỉ cho điện trường ở xa.

::: figure fig:efl-water {fig=e1-02-water width=0.8}
Phân tử nước vẽ theo tỉ lệ: các liên kết O-H dài 95,8 pm hợp với nhau một góc $104{,}5^\circ$ [@hoy1979]. Đầu oxy mang điện âm và các đầu hiđrô mang điện dương. Mômen lưỡng cực $\mathbf{p}$ hướng từ oxy tới điểm giữa hai nguyên tử hiđrô.
:::

::: example ex:efl-water-field (Điện trường của một phân tử nước)
Tìm điện trường của một phân tử nước tại điểm cách nó \qty{1.0}{nm} trên trục của nó, và so sánh với điện trường của một điện tích electron ở cùng khoảng cách.

Khoảng cách này lớn gấp khoảng 25 lần $p/e$, nên ta dùng được điện trường xa @eq:efl-dipole-axis:
$$ E = \frac{2kp}{z^3} = \frac{2 \times 8.99 \times 10^9 \times 6.19 \times 10^{-30}}{(1.0 \times 10^{-9})^3}\ \mathrm{N/C} = \qty{1.1e8}{N/C} . $$
Một điện tích electron cách \qty{1.0}{nm} cho $ke/z^2 = \qty{1.4e9}{N/C}$, lớn gấp mười ba lần. Phân tử trung hòa vẫn tạo ra một điện trường mạnh ở gần nó: điện trường này lớn hơn ba mươi lần điện trường làm không khí bị đánh thủng. Điện trường này liên kết các phân tử nước với nhau và với các ion, và đây là một lý do khiến muối tan trong nước.
:::

::: check chk:efl-dipole
1. Hai điện tích $\pm \qty{2.0}{nC}$ cách nhau \qty{3.0}{mm}. Mômen lưỡng cực của chúng bằng bao nhiêu?
2. Tại điểm cách lưỡng cực này \qty{10}{cm}, trên trục của nó, điện trường bằng bao nhiêu? Còn trên đường trung trực thì sao?
3. Bạn đi từ $r$ đến $3r$ dọc theo trục của một lưỡng cực, ở xa nó. Điện trường giảm bao nhiêu lần?
4. Một lưỡng cực nằm dọc theo trục $x$ với $\mathbf{p}$ hướng theo $+x$. Tại một điểm ở xa trên trục $y$, điện trường của nó hướng theo chiều nào?
:::
