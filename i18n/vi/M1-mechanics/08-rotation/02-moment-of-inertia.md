---
title: Mômen quán tính
source: content/M1-mechanics/08-rotation/02-moment-of-inertia.md
source_hash: "b7615ea5"
translator: agent:m1ch08
reviewed_by: ""
---

Tắt quạt đi, cánh quạt vẫn còn quay thêm vài giây. Trong suốt thời gian đó, ma sát và không khí lấy dần năng lượng của quạt. Vậy quạt phải có sẵn năng lượng, dù khối tâm của nó đứng yên. Năng lượng ấy nằm ở từng phần của quạt. Mỗi phần chuyển động trên đường tròn của mình, và có động năng $\tfrac12 mv^2$ theo @def:kinetic-energy. Trong mục này ta cộng các động năng đó lại. Tổng cho ta một đại lượng mới, mômen quán tính, cho biết làm thay đổi chuyển động quay của một vật khó đến mức nào.

## Động năng của một vật quay

Chia một vật rắn thành các phần nhỏ có khối lượng $m_1$, $m_2$, $m_3$, v.v., như trong @fig:i-sum-of-masses. Phần thứ $i$ ở khoảng cách $r_i$ đến trục. Mọi phần quay với cùng vận tốc góc $\omega$, nên @eq:v-omega-r cho tốc độ $v_i = r_i\omega$ của mỗi phần. Các phần ở xa trục chuyển động nhanh, còn các phần ở gần trục chuyển động chậm.

::: figure fig:i-sum-of-masses {fig=m1-08-i-sum-of-masses width=0.7}
Một vật rắn nhìn dọc theo trục O, được chia thành các phần nhỏ. Phần $m_i$ chuyển động trên đường tròn bán kính $r_i$ với tốc độ $v_i = r_i\omega$.
:::

Động năng của vật là tổng động năng của các phần của nó:
$$ K = \sum_i \tfrac12 m_i v_i^2 = \sum_i \tfrac12 m_i r_i^2\omega^2 = \tfrac12\Big(\sum_i m_i r_i^2\Big)\omega^2 . $$
Vận tốc góc như nhau cho mọi phần, nên nó được đưa ra ngoài tổng. Tổng còn lại chỉ phụ thuộc vào các khối lượng và khoảng cách của chúng đến trục.

::: definition def:moment-of-inertia (Mômen quán tính)
**Mômen quán tính** của một vật đối với một trục là tổng của khối lượng mỗi phần nhân với bình phương khoảng cách từ phần đó đến trục:
$$ I = \sum_i m_i r_i^2 . $$ {#eq:moment-of-inertia}
Đơn vị của nó là $\mathrm{kg\,m^2}$.
:::

Với @def:moment-of-inertia, động năng của một vật quay quanh một trục cố định là
$$ K = \tfrac12 I\omega^2 . $$ {#eq:rotational-kinetic-energy}
Ta gọi nó là **động năng quay**. Đây không phải là một dạng năng lượng mới. Nó là tổng các động năng $\tfrac12 mv^2$ của các phần, được viết bằng vận tốc góc thay cho các tốc độ. So sánh @eq:rotational-kinetic-energy với $K = \tfrac12 mv^2$. Vận tốc góc $\omega$ thay cho $v$, và $I$ thay cho $m$. Khối lượng cho biết vật có bao nhiêu năng lượng khi chuyển động với một tốc độ cho trước. Mômen quán tính cho biết vật có bao nhiêu năng lượng khi quay với một tốc độ góc cho trước.

Chỉ biết khối lượng thì chưa tìm được mômen quán tính: bạn còn phải biết khối lượng nằm ở đâu. Một phần ở xa trục gấp đôi thì chuyển động nhanh gấp đôi. Vì thế động năng của nó lớn gấp bốn, và nó đóng góp vào $I$ gấp bốn lần. @fig:ring-vs-disc-energy so sánh một vành mỏng và một đĩa phẳng có cùng khối lượng và cùng bán kính. Ở vành, toàn bộ khối lượng nằm trên chu vi, nên $I = MR^2$. Ở đĩa, phần lớn khối lượng ở gần trục, và dưới đây ta tìm được $I = \tfrac12 MR^2$. Với cùng $\omega$, vành có động năng gấp đôi đĩa.

::: figure fig:ring-vs-disc-energy {fig=m1-08-ring-vs-disc-energy width=0.85}
Một vành mỏng và một đĩa có cùng khối lượng $M$ và bán kính $R$ quay với cùng vận tốc góc. Mọi điểm của vành chuyển động với tốc độ $\omega R$; các điểm của đĩa chuyển động chậm dần khi càng gần tâm. Các cột so sánh động năng quay của chúng.
:::

::: example ex:bicycle-rim (Năng lượng của một bánh xe đạp)
Một chiếc xe đạp được dựng ngược, và bánh trước của nó quay tự do. Vành và lốp có khối lượng $M = \qty{0.90}{kg}$ ở bán kính $R = \qty{0.33}{m}$. Moay ơ và nan hoa nhẹ, nên ta bỏ qua chúng. Một điểm của lốp chuyển động với tốc độ $v = \qty{10}{m/s}$. Tìm động năng quay của bánh xe.

*Lời giải.* Coi vành và lốp là một vành mỏng: toàn bộ khối lượng ở khoảng cách $R = \qty{0.33}{m}$ đến trục.

Mômen quán tính là $I = MR^2 = \qty{0.90}{kg} \times (\qty{0.33}{m})^2 = \qty{0.098}{kg m^2}$. Vận tốc góc là $\omega = v/R = \qty{10}{m/s}/\qty{0.33}{m} = \qty{30.3}{rad/s}$, khoảng 290 vòng mỗi phút. Khi đó
$$ K = \tfrac12 I\omega^2 = \tfrac12 \times \qty{0.098}{kg m^2} \times (\qty{30.3}{rad/s})^2 = \qty{45}{J} . $$

*Kiểm tra.* Với một vành mỏng, $\tfrac12 I\omega^2 = \tfrac12 MR^2\omega^2 = \tfrac12 Mv^2$, vì mọi phần chuyển động với cùng tốc độ $v$. Vậy $K = \tfrac12 \times \qty{0.90}{kg} \times (\qty{10}{m/s})^2 = \qty{45}{J}$, cùng kết quả. Các nan hoa nhẹ làm $I$ tăng thêm một chút, nhưng ít hơn cùng khối lượng đó đặt trên vành, vì khối lượng của nan hoa trải đều từ trục ra đến vành.
:::

## Từ tổng đến tích phân

Một vật thật không phải là một tập hợp điểm: khối lượng của nó phân bố trong cả thể tích. Chia vật thành các phần có khối lượng $\mathrm{d}m$, mỗi phần ở khoảng cách $r$ đến trục, và cho các phần nhỏ dần. Tổng trong @eq:moment-of-inertia trở thành một tích phân trên toàn vật:
$$ I = \int r^2\,\mathrm{d}m . $$ {#eq:moment-of-inertia-integral}
Để tính tích phân, ta chọn các phần mà toàn bộ khối lượng của chúng ở cùng một khoảng cách đến trục, hoặc gần như vậy. Với một vật đồng chất, khối lượng của một phần bằng khối lượng riêng nhân với độ dài, diện tích hoặc thể tích của nó. Tính đối xứng của vật cho ta biết cách chia vật.

**Thanh mảnh đối với trục qua tâm.** Một [thanh đồng chất]{.idx key="mômen quán tính!của thanh mảnh"} có khối lượng $M$ và chiều dài $L$, và trục đi qua tâm của thanh, vuông góc với thanh. Đặt trục $x$ dọc theo thanh, với $x = 0$ ở tâm, như trong @fig:i-rod-strips. Một đoạn dài $\mathrm{d}x$ có khối lượng $\mathrm{d}m = (M/L)\,\mathrm{d}x$, và nó ở khoảng cách $|x|$ đến trục. Vậy
$$ I = \int_{-L/2}^{L/2} x^2\,\frac{M}{L}\,\mathrm{d}x = \frac{M}{L}\left[\frac{x^3}{3}\right]_{-L/2}^{L/2} = \frac{1}{12}ML^2 . $$ {#eq:i-rod-centre}

::: figure fig:i-rod-strips {fig=m1-08-i-rod-strips width=0.8}
Một thanh mảnh dài $L$ với trục đi qua tâm. Đoạn dài $\mathrm{d}x$ ở khoảng cách $x$ đến trục có khối lượng $(M/L)\,\mathrm{d}x$.
:::

**Vành mỏng đối với trục của nó.** Toàn bộ khối lượng của một [vành mỏng]{.idx key="mômen quán tính!của vành mỏng"} bán kính $R$ ở khoảng cách $R$ đến trục của vành. Vậy $I = \int R^2\,\mathrm{d}m = R^2\int\mathrm{d}m = MR^2$. Điều này cũng đúng cho một ống mỏng đối với trục của nó: chiều dài dọc theo trục không làm thay đổi các khoảng cách.

::: example ex:disc-inertia (Mômen quán tính của một đĩa)
Tìm mômen quán tính của một [đĩa đồng chất]{.idx key="mômen quán tính!của đĩa"} khối lượng $M$ và bán kính $R$ đối với trục đi qua tâm và vuông góc với đĩa.

*Lời giải.* Chia đĩa thành các vành mỏng, như trong @fig:i-disc-rings. Toàn bộ khối lượng của vành bán kính $r$ và bề rộng $\mathrm{d}r$ ở khoảng cách $r$ đến trục.

Khối lượng trên một đơn vị diện tích là $\sigma = M/(\pi R^2)$. Vành có diện tích $2\pi r\,\mathrm{d}r$, nên khối lượng của nó là $\mathrm{d}m = \sigma\,2\pi r\,\mathrm{d}r$. Khi đó
$$ I = \int_0^R r^2\,\sigma\,2\pi r\,\mathrm{d}r = 2\pi\sigma\,\frac{R^4}{4} = \frac{M}{\pi R^2}\,\frac{\pi R^4}{2} = \frac12 MR^2 . $$ {#eq:i-disc}

*Kiểm tra.* Kết quả nhỏ hơn $MR^2$, giá trị của một vành có cùng khối lượng và bán kính, vì phần lớn khối lượng của đĩa ở gần trục hơn $R$. Một hình trụ đặc là một chồng đĩa, nên nó có cùng $I = \tfrac12 MR^2$ đối với trục của nó, với mọi chiều dài.
:::

::: figure fig:i-disc-rings {fig=m1-08-i-disc-rings width=0.55}
Một đĩa bán kính $R$ được chia thành các vành mỏng. Toàn bộ khối lượng của vành bán kính $r$ và bề rộng $\mathrm{d}r$ ở khoảng cách $r$ đến trục.
:::

**Vỏ cầu mỏng đối với một đường kính.** Một [vỏ cầu mỏng]{.idx key="mômen quán tính!của vỏ cầu"} khối lượng $M$ và bán kính $R$ có tâm ở gốc tọa độ, như trong @fig:i-sphere-shells (a). Một phần $\mathrm{d}m$ tại điểm $(x, y, z)$ ở khoảng cách $\sqrt{x^2 + y^2}$ đến trục $z$, nên $I_z = \int(x^2 + y^2)\,\mathrm{d}m$. Tương tự, $I_x = \int(y^2 + z^2)\,\mathrm{d}m$ và $I_y = \int(x^2 + z^2)\,\mathrm{d}m$. Vỏ cầu trông như nhau đối với mỗi trục, nên ba giá trị này bằng nhau. Cộng chúng lại:
$$ 3I = \int 2(x^2 + y^2 + z^2)\,\mathrm{d}m = 2R^2\int\mathrm{d}m = 2MR^2 , $$
vì mỗi phần của vỏ cầu ở khoảng cách $R$ đến tâm. Vậy $I = \tfrac23 MR^2$ cho một vỏ cầu mỏng đối với một đường kính bất kì.

::: figure fig:i-sphere-shells {fig=m1-08-i-sphere-shells width=0.85}
(a) Một vỏ cầu mỏng bán kính $R$. Một phần của vỏ cầu ở khoảng cách $\rho = \sqrt{x^2 + y^2}$ đến trục $z$. (b) Một quả cầu đặc được chia thành các vỏ cầu mỏng; vỏ cầu bán kính $r$ có bề dày $\mathrm{d}r$.
:::

::: derivation der:ball-inertia (Mômen quán tính của một quả cầu đặc)
Một [quả cầu đồng chất]{.idx key="mômen quán tính!của quả cầu đặc"} có khối lượng $M$, bán kính $R$ và khối lượng riêng $\rho_m = M/(\tfrac43\pi R^3)$. Chia nó thành các vỏ cầu mỏng, như trong @fig:i-sphere-shells (b). Vỏ cầu bán kính $r$ và bề dày $\mathrm{d}r$ có khối lượng $\mathrm{d}m = \rho_m\,4\pi r^2\,\mathrm{d}r$. Theo kết quả cho vỏ cầu mỏng, nó đóng góp $\tfrac23 r^2\,\mathrm{d}m$ vào mômen quán tính đối với một đường kính. Vậy
$$ I = \int_0^R \tfrac23 r^2\,\rho_m\,4\pi r^2\,\mathrm{d}r = \frac{8\pi\rho_m}{3}\,\frac{R^5}{5} . $$
Thay $\rho_m$ vào:
$$ I = \frac{8\pi}{15}\,\frac{3M}{4\pi R^3}\,R^5 = \frac25 MR^2 . $$ {#eq:i-ball}
:::

::: lean der:ball-inertia
Lean kiểm tra kết quả này bằng một tích phân trên quả cầu trong ba chiều, không dùng các lớp vỏ. Quả cầu là tập các điểm cách tâm không quá $R$, và khối lượng riêng của nó là $M/V$, trong đó $V$ là thể tích của nó. Với $R > 0$, Lean chứng minh rằng $(M/V)\int (x^2 + y^2)\,\mathrm{d}V = \tfrac25MR^2$ đối với trục $z$. Chứng minh dùng tính đối xứng của quả cầu: các tích phân của $x^2$, $y^2$ và $z^2$ bằng nhau, và tổng của chúng là tích phân của $r^2$, bằng $\tfrac35R^2V$. Lean tính tích phân cuối này bằng một định lí của Mathlib về tích phân của một hàm của khoảng cách tới tâm.
:::

Quả cầu đặc có $I$ nhỏ hơn vỏ cầu cùng khối lượng và bán kính, vì phần lớn khối lượng của nó ở gần tâm. @fig:i-table-shapes tập hợp các kết quả của mục này, cùng một số kết quả của mục sau và của các bài tập. Trong mỗi trường hợp, $I$ bằng khối lượng nhân với bình phương một độ dài nhân với một hệ số thuần túy. Hệ số này cho biết khối lượng phân bố quanh trục như thế nào.

::: figure fig:i-table-shapes {fig=m1-08-i-table-shapes width=1.0}
Mômen quán tính của mười vật đồng chất khối lượng $M$ đối với các trục được vẽ.
:::

## Bán kính quán tính

Đôi khi ta muốn có một độ dài cho biết khối lượng của vật ở cách trục bao xa. Hãy tưởng tượng dồn toàn bộ khối lượng vào một vành mỏng, và chọn bán kính của vành sao cho $I$ không đổi.

::: definition def:radius-of-gyration (Bán kính quán tính)
**Bán kính quán tính** $k$ của một vật khối lượng $M$ đối với một trục là bán kính của một vành mỏng có cùng khối lượng và cùng mômen quán tính:
$$ I = Mk^2 , \qquad k = \sqrt{I/M} . $$ {#eq:radius-of-gyration}
:::

Với một đĩa, $k = \sqrt{1/2}\,R = 0{,}71R$: một vành bán kính $0{,}71R$ có khối lượng bằng khối lượng của đĩa thì có cùng $I$ với đĩa, như @fig:radius-of-gyration (a) cho thấy. Với một quả cầu đặc, $k = \sqrt{2/5}\,R = 0{,}63R$. Tỉ số $k/R$ giúp ta so sánh các vật có kích thước khác nhau: tỉ số càng nhỏ, khối lượng càng gần trục.

::: figure fig:radius-of-gyration {fig=m1-08-radius-of-gyration width=0.9}
(a) Một đĩa bán kính $R$ và một vành mỏng bán kính $k = 0{,}71R$ có cùng khối lượng và cùng mômen quán tính. (b) Tỉ số $k/R$ của năm vật. Trái Đất có giá trị thấp nhất, vì khối lượng của nó tập trung về phía tâm.
:::

[Trái Đất]{.idx key="mômen quán tính!của Trái Đất"} là một phép thử tốt. Nếu Trái Đất có cùng khối lượng riêng ở mọi nơi, mômen quán tính đối với trục của nó sẽ là $0{,}4MR^2$. Nhưng lõi sắt đặc hơn nhiều so với đá của lớp phủ. Mô hình PREM về cấu trúc bên trong Trái Đất [@dziewonski1981] cho khối lượng riêng ở mỗi độ sâu. Tích phân của @der:ball-inertia với khối lượng riêng này cho $I = 0{,}331MR^2$, tức $k = 0{,}575R$. Các nhà thiên văn tìm được giá trị gần như vậy từ độ dẹt của Trái Đất và sự tuế sai chậm của trục quay, một chủ đề của Chương 9. Vậy mômen quán tính cho ta biết về phần bên trong Trái Đất, nơi không ai có thể đến.

::: check chk:moment-of-inertia
1. Hai quả cầu nhỏ, mỗi quả $\qty{0.50}{kg}$, gắn ở hai đầu một thanh nhẹ dài $\qty{0.60}{m}$. Tìm $I$ đối với trục đi qua tâm của thanh và vuông góc với thanh.
2. Một đĩa $\qty{2.0}{kg}$ bán kính $\qty{0.10}{m}$ quay với vận tốc góc $\qty{100}{rad/s}$. Động năng quay của nó là bao nhiêu?
3. Một vành và một đĩa có cùng khối lượng và bán kính, và quay với cùng vận tốc góc. Vật nào có động năng lớn hơn, và lớn hơn bao nhiêu lần?
4. Tìm $I$ và bán kính quán tính của một quả cầu đồng chất $\qty{5.0}{kg}$ bán kính $\qty{0.10}{m}$ đối với một đường kính.
5. Một quả cầu rỗng và một quả cầu đặc có cùng khối lượng và cùng bán kính. Quả nào có mômen quán tính đối với một đường kính lớn hơn, và vì sao?
:::
