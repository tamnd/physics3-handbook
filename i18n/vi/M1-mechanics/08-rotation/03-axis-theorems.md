---
title: Các định lí về trục quay
source: content/M1-mechanics/08-rotation/03-axis-theorems.md
source_hash: "d3a826ff"
translator: agent:m1ch08
reviewed_by: ""
---

Cầm một cây thước dài ở chính giữa và xoay nhanh qua lại. Sau đó cầm ở một đầu và làm lại như thế. Vẫn là cây thước ấy, nhưng lần thứ hai khó xoay hơn nhiều. Mômen quán tính của một vật đối với mỗi trục một khác. Mà nhiều vật lại không quay quanh tâm của chúng: con lắc quay quanh điểm treo ở một đầu. May là ta không phải tính lại tích phân cho từng trục. Có hai định lí cho ta mômen quán tính đối với một trục mới từ những giá trị đã biết.

## Định lí trục song song

::: theorem thm:parallel-axis (Định lí trục song song)
Gọi $I_\mathrm{cm}$ là mômen quán tính của một vật khối lượng $M$ đối với một trục đi qua khối tâm của nó. Đối với một trục song song ở khoảng cách $d$, mômen quán tính là
$$ I = I_\mathrm{cm} + Md^2 . $$ {#eq:parallel-axis}
:::

Ta gọi @thm:parallel-axis là **định lí trục song song**. Chứng minh dùng một tính chất của khối tâm, từ @def:centre-of-mass: trung bình có trọng số khối lượng của các vị trí tính từ khối tâm bằng không.

::: derivation der:parallel-axis (Chứng minh định lí trục song song)
Cho cả hai trục vuông góc với trang giấy, như trong @fig:parallel-axis-proof (a). Trục qua khối tâm đi qua C, và trục thứ hai đi qua A. Chỉ các vị trí trong mặt phẳng trang giấy là quan trọng, vì khoảng cách đến một trục không phụ thuộc vào vị trí dọc theo trục. Gọi $\mathbf{r}'$ là vectơ từ C đến một phần $\mathrm{d}m$, và $\mathbf{d}$ là vectơ từ C đến A. Vectơ từ A đến phần đó là $\mathbf{r} = \mathbf{r}' - \mathbf{d}$, nên
$$ r^2 = \mathbf{r}\cdot\mathbf{r} = r'^2 - 2\,\mathbf{d}\cdot\mathbf{r}' + d^2 . $$
Lấy tích phân trên toàn vật. Vectơ $\mathbf{d}$ như nhau cho mọi phần, nên nó được đưa ra ngoài tích phân:
$$ I = \int r^2\,\mathrm{d}m = \int r'^2\,\mathrm{d}m - 2\,\mathbf{d}\cdot\int\mathbf{r}'\,\mathrm{d}m + d^2\int\mathrm{d}m . $$
Tích phân thứ nhất là $I_\mathrm{cm}$, và tích phân cuối là $M$. Tích phân ở giữa bằng $M$ nhân với vị trí của khối tâm tính từ C, và vị trí này bằng không. Vậy $I = I_\mathrm{cm} + Md^2$.
:::

::: lean der:parallel-axis
Lean kiểm tra phép suy luận này cho một tập hữu hạn các chất điểm $m_i$ tại các vị trí $\mathbf{r}_i$, với tổng khối lượng $M \neq 0$. Một ánh xạ tuyến tính $P$ đưa mỗi độ dịch chuyển về phần vuông góc với trục của nó. Vậy khoảng cách từ chất điểm $i$ tới trục đi qua điểm $\mathbf{a}$ là $\lVert P(\mathbf{r}_i - \mathbf{a})\rVert$, và $I = \sum_i m_i \lVert P(\mathbf{r}_i - \mathbf{a})\rVert^2$. Lean chứng minh rằng $I = I_\mathrm{cm} + Md^2$, trong đó $d = \lVert P(\mathbf{R} - \mathbf{a})\rVert$ và $\mathbf{R}$ là khối tâm của @def:centre-of-mass. Số hạng ở giữa bằng không vì cùng lí do như ở trên: $\sum_i m_i(\mathbf{r}_i - \mathbf{R}) = \mathbf{0}$. Lean cũng đưa ra định lí cho tenxơ quán tính của một vật rắn của Physlib, từ một định lí của Physlib.
:::

::: figure fig:parallel-axis-proof {fig=m1-08-parallel-axis-proof width=0.95 interactive=parallel-axis-proof}
(a) Một vật có khối tâm C và một trục thứ hai A ở khoảng cách $d$. Một phần $\mathrm{d}m$ ở vị trí $\mathbf{r}'$ tính từ C và $\mathbf{r}$ tính từ A. (b) Mômen quán tính của một thanh mảnh theo khoảng cách $d$ từ trục đến tâm thanh: đường parabol $I = \tfrac1{12}ML^2 + Md^2$.
:::

Số hạng $Md^2$ là mômen quán tính của một chất điểm khối lượng $M$ đặt tại khối tâm. Vậy mômen quán tính đối với một trục bất kì có hai phần. Một phần ứng với chuyển động của khối tâm quanh trục, phần kia ứng với chuyển động quay quanh khối tâm. Phần thứ hai là $I_\mathrm{cm}$, và phần thứ nhất không bao giờ âm. Trong tất cả các trục song song với nhau, trục đi qua khối tâm cho mômen quán tính nhỏ nhất.

::: pitfall
Định lí nối một trục đi qua khối tâm với một trục song song. Nó không nối hai trục cùng không đi qua khối tâm. Để đi từ một trục như vậy sang trục kia, hãy đi qua khối tâm: trước hết trừ $Md_1^2$, rồi cộng $Md_2^2$.
:::

::: example ex:rod-end (Thanh đối với trục qua một đầu)
Một thanh đồng chất khối lượng $M = \qty{0.60}{kg}$ và chiều dài $L = \qty{1.20}{m}$ quay quanh một trục đi qua một đầu, vuông góc với thanh. Tìm mômen quán tính của nó.

*Lời giải.* @eq:i-rod-centre cho $I_\mathrm{cm} = \tfrac1{12}ML^2$ đối với tâm C. Trục đi qua đầu A song song với trục này, ở khoảng cách $d = L/2$, như @fig:rod-end-axis cho thấy.

Theo @eq:parallel-axis,
$$ I_A = \frac1{12}ML^2 + M\left(\frac{L}{2}\right)^2 = \frac1{12}ML^2 + \frac14ML^2 = \frac13ML^2 . $$
Với các số liệu, $I_A = \tfrac13 \times \qty{0.60}{kg} \times (\qty{1.20}{m})^2 = \qty{0.288}{kg m^2}$.

*Kiểm tra.* Tích phân từ đầu thanh cho cùng kết quả: $\int_0^L x^2\,(M/L)\,\mathrm{d}x = \tfrac13ML^2$. Giá trị này gấp bốn lần giá trị đối với tâm, vì đầu xa của thanh bây giờ ở xa trục gấp đôi.
:::

::: figure fig:rod-end-axis {fig=m1-08-rod-end-axis width=0.75}
Một thanh mảnh với một trục đi qua tâm C và một trục song song đi qua đầu A, ở khoảng cách $L/2$.
:::

## Định lí trục vuông góc

Định lí thứ hai chỉ đúng cho một vật phẳng, tức là một tấm có bề dày nhỏ so với kích thước của nó.

::: theorem thm:perpendicular-axis (Định lí trục vuông góc)
Cho một vật phẳng nằm trong mặt phẳng $x$-$y$. Mômen quán tính đối với trục $z$, vuông góc với vật, bằng tổng các mômen quán tính đối với các trục $x$ và $y$ nằm trong mặt phẳng của vật:
$$ I_z = I_x + I_y . $$ {#eq:perpendicular-axis}
:::

Ta gọi @thm:perpendicular-axis là **định lí trục vuông góc**. Ba trục phải đi qua cùng một điểm của mặt phẳng, nhưng điểm đó không nhất thiết là khối tâm.

::: proof
Một phần $\mathrm{d}m$ của vật ở điểm $(x, y, 0)$, như trong @fig:perpendicular-axis-plate. Khoảng cách từ nó đến trục $x$ là $|y|$, và khoảng cách đến trục $y$ là $|x|$, vì $z = 0$. Khoảng cách đến trục $z$ là $\rho = \sqrt{x^2 + y^2}$. Vậy
$$ I_z = \int(x^2 + y^2)\,\mathrm{d}m = \int y^2\,\mathrm{d}m + \int x^2\,\mathrm{d}m = I_x + I_y . $$
Với một vật dày, khoảng cách đến các trục $x$ và $y$ còn chứa cả $z^2$, và chứng minh không còn đúng.
:::

::: figure fig:perpendicular-axis-plate {fig=m1-08-perpendicular-axis-plate width=0.7}
Một tấm phẳng trong mặt phẳng $x$-$y$. Một phần $\mathrm{d}m$ tại $(x, y)$ ở khoảng cách $|y|$ đến trục $x$, $|x|$ đến trục $y$ và $\rho = \sqrt{x^2 + y^2}$ đến trục $z$.
:::

Định lí cho mômen quán tính đối với một đường kính mà không cần tích phân mới. Với một đĩa, các trục $x$ và $y$ là hai đường kính, và tính đối xứng của đĩa cho $I_x = I_y$. Vậy $I_z = 2I_x$, và với @eq:i-disc,
$$ I_\text{diameter} = \tfrac12 I_z = \tfrac14 MR^2 . $$
Với một vành mỏng, các bước tương tự cho $I_\text{diameter} = \tfrac12 MR^2$. Với một tấm hình chữ nhật có cạnh $a$ dọc theo $x$ và cạnh $b$ dọc theo $y$, trục $y$ nhìn tấm như một thanh dài $a$, nên $I_y = \tfrac1{12}Ma^2$. Tương tự, $I_x = \tfrac1{12}Mb^2$, và $I_z = \tfrac1{12}M(a^2 + b^2)$.

Dùng cả hai định lí, ta tìm được mômen quán tính đối với nhiều trục chỉ từ một tích phân. @fig:i-depends-on-axis cho thấy một đĩa đối với bốn trục. Mômen quán tính thay đổi tới sáu lần giữa các trục này. Vậy nói đến mômen quán tính là phải nói rõ cả vật lẫn trục.

::: figure fig:i-depends-on-axis {fig=m1-08-i-depends-on-axis width=0.95}
Một đĩa khối lượng $M$ và bán kính $R$ đối với bốn trục, với $I$ tính theo đơn vị $MR^2$. Qua tâm và vuông góc với đĩa: $\tfrac12$. Dọc theo một đường kính: $\tfrac14$, theo @thm:perpendicular-axis. Qua vành và vuông góc với đĩa: $\tfrac12 + 1 = \tfrac32$, theo @thm:parallel-axis. Dọc theo một tiếp tuyến trong mặt phẳng của đĩa: $\tfrac14 + 1 = \tfrac54$.
:::

::: check chk:axis-theorems
1. Một đĩa $\qty{2.0}{kg}$ bán kính $\qty{0.20}{m}$ quay quanh một trục vuông góc với đĩa và đi qua một điểm trên vành. Tìm $I$.
2. Mômen quán tính của một vật đối với trục A là $\qty{0.50}{kg m^2}$. Khối lượng của nó là $\qty{2.0}{kg}$, và khối tâm cách A $\qty{0.30}{m}$. Tìm $I_\mathrm{cm}$ đối với trục song song.
3. Mômen quán tính đối với một trục có thể nhỏ hơn $I_\mathrm{cm}$ đối với trục song song đi qua khối tâm không? Vì sao?
4. Có thể dùng định lí trục vuông góc cho một khối lập phương không? Vì sao?
5. Một tấm vuông có cạnh $a$ và khối lượng $M$. Tìm mômen quán tính của nó đối với trục vuông góc với tấm và đi qua tâm.
:::
