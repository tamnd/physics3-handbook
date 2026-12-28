---
title: Gần hạt nhân và ở rất xa
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/02-hyd-ends.md
source_hash: "e2aaffaf"
translator: agent
reviewed_by: ""
---

@eq:hyd-unitless trông hiền lành, nhưng thoạt nhìn thì không hàm nào bạn biết là nghiệm của nó. Một khởi đầu tốt là xem ở hai đầu. Gần proton, có một số hạng lớn hơn mọi số hạng khác, còn ở xa thì đến lượt một số hạng khác. Ở mỗi đầu, phương trình ngắn lại. Sau đó ta thử nối hai đầu ấy với nhau.

## Hai phương trình ngắn

*Gần proton.* Với $l \ge 1$, quả đồi $l(l + 1)/\rho^2$ lấn át mọi thứ khác. Bạn đã giải trường hợp này trong @der:agm-near-centre, và kết quả là $u \propto \rho^{\,l + 1}$. Với $l = 0$ thì không có đồi. Khi đó $2/\rho$ là số hạng lớn nhất. Nhưng $u$ khởi đầu từ không như $\rho$, nên $u'' = -2u/\rho$ vẫn hữu hạn, và $u$ bắt đầu như một đường thẳng. Quy tắc $\rho^{\,l + 1}$ cũng đúng cho $l = 0$.

*Ở xa.* Cả hai số hạng trong dấu ngoặc đều tiến về không. Với trạng thái liên kết thì $\varepsilon$ âm, nên ta viết
$$ \varepsilon = -\kappa^2 , \qquad \kappa > 0 . $$ {#eq:hyd-kappa}
Còn lại là $u'' = \kappa^2u$. Các nghiệm là $e^{-\kappa\rho}$ và $e^{+\kappa\rho}$. Nghiệm thứ hai đặt electron ở xa vô tận, và như thế thì không phải là trạng thái của một nguyên tử. Vậy trạng thái phải kết thúc bằng cái đuôi $e^{-\kappa\rho}$. Năng lượng liên kết càng nhỏ thì đuôi càng dài.

::: figure fig:hyd-two-ends {fig=q2-08-two-ends width=1}
Hai đầu của hàm với $l = 1$. (a) Gần proton, hàm khởi đầu như $\rho^2$ (đứt nét). (b) Ở xa, nó kết thúc như $e^{-\kappa\rho}$. Trên thang logarit này, một hàm mũ thuần tuý là đường thẳng (đứt nét), và hàm của ta uốn dần về độ dốc ấy.
:::

@fig:hyd-two-ends vẽ cả hai đầu của một trạng thái. Trong hình (b), đường cong chỉ theo đường thẳng một cách chậm chạp. Số hạng $2/\rho$ tắt chậm, và nó để lại một luỹ thừa của $\rho$ đứng trước hàm mũ. Mục sau sẽ lo chuyện luỹ thừa này.

## Một chỗ nối may mắn

Hàm đơn giản nhất đúng ở cả hai đầu là gì? Hãy nhân hai đầu với nhau, $u = \rho^{\,l + 1}\,e^{-\kappa\rho}$, rồi xem ta đi được đến đâu.

::: derivation der:hyd-top (Tích của hai đầu)
Lấy đạo hàm hai lần theo quy tắc của tích:
$$ u'' = \left(\frac{l(l + 1)}{\rho^2} - \frac{2\kappa(l + 1)}{\rho} + \kappa^2\right)u . $$
Còn nó phải bằng gì? @eq:hyd-unitless đòi hỏi
$$ u'' = \left(\frac{l(l + 1)}{\rho^2} - \frac2\rho + \kappa^2\right)u . $$
Số hạng đầu khớp, số hạng cuối cũng thế. Các số hạng chứa $1/\rho$ khớp nếu $\kappa(l + 1) = 1$.
:::

Vậy đây không chỉ là một phép gần đúng. Với một giá trị của $\kappa$, cái tích ấy là nghiệm chính xác. Mỗi $l$ cho ta một trạng thái và năng lượng của nó:
$$ u = \rho^{\,l + 1}\,e^{-\rho/(l + 1)} , \qquad \varepsilon = -\frac{1}{(l + 1)^2} . $$ {#eq:hyd-top}
Nó không có nút, mà trạng thái không có nút là trạng thái thấp nhất trong giếng của nó (@sec:sst-shape). Vậy các năng lượng thấp nhất với $l = 0$, 1 và 2 là $-1$, $-\frac14$ và $-\frac19$. Tính bằng electronvôn thì chúng là $-13{,}6$, $-3{,}40$ và $-\qty{1.51}{eV}$. Đó là ba mức đầu tiên của Bohr.

## Trạng thái cơ bản

Với $l = 0$, trạng thái là $u = \rho\,e^{-\rho}$. Năng lượng của nó là $-E_\mathrm{R} = -\qty{13.6}{eV}$, và đó là năng lượng thấp nhất trong mọi trạng thái. Chính hàm sóng thì bằng $u/r$ nhân với hằng số $Y_0^0$, nên nó là một hàm mũ và chỉ có thế.

::: example ex:hyd-ground-state (Trạng thái cơ bản và chuẩn của nó)
Hãy viết hàm sóng của trạng thái cơ bản, có cả thừa số đứng trước. Sau đó tìm mật độ tại proton và khả năng gặp electron ở bên trong proton.

*Thừa số.* Đặt $\psi = N\,e^{-r/a}$. Xác suất trong cả không gian phải bằng 1. Một lớp vỏ bán kính $r$ có thể tích $4\pi r^2\,\mathrm{d}r$, nên
$$ 1 = N^2\int_0^\infty 4\pi r^2\,e^{-2r/a}\,\mathrm{d}r = N^2 \times 4\pi \times 2\left(\frac a2\right)^3 = N^2\,\pi a^3 . $$

*Kết quả.*
$$ \psi = \frac{1}{\sqrt{\pi a^3}}\;e^{-r/a} . $$ {#eq:hyd-ground}

*Tại proton.* Mật độ ở đó là $1/\pi a^3$, tức là $2{,}1 \times 10^{-6}$ cho mỗi picômét khối. Đó là mật độ lớn nhất của cả đám mây.

*Bên trong proton.* Trên quãng $\qty{0.84}{fm}$, mật độ gần như không đổi. Vậy hãy nhân nó với thể tích của proton. Khả năng là $\frac43\,(\qty{0.84}{fm}/a)^3 = 5 \times 10^{-15}$. Vậy thỉnh thoảng người ta gặp electron ở ngay trong proton, 5 lần trong $10^{15}$ phép đo.
:::

@fig:hyd-ground vẽ $u$ ở trong giếng của nó. Cho đến $\rho = 2$, năng lượng nằm trên thế năng, và đường cong uốn về phía trục. Từ đó trở đi, nó uốn ra xa trục và trở thành cái đuôi. Đường cong của $\psi$ thì khác: nó có một đỉnh nhọn ở proton. Đỉnh nhọn này cũng có lí do. Ở đó lực tác dụng lên electron lớn không giới hạn, và hàm sóng đáp lại bằng một chỗ gãy.

::: figure fig:hyd-ground {fig=q2-08-ground width=1}
Trạng thái cơ bản. (a) Hàm $u = \rho\,e^{-\rho}$, vẽ ở độ cao của năng lượng của nó trong giếng $-2/\rho$. Chấm ở $\rho = 2$ là điểm quay lại, nơi đường cong thẳng trong khoảnh khắc. (b) Hàm sóng $\psi$ dọc theo một đường thẳng đi qua proton.
:::

## Vì sao electron không rơi vào

Một quả bóng trong cái giếng không đáy thì cứ rơi mãi. Một nguyên tử cổ điển làm đúng như thế và biến mất sau $\qty{1.6e-11}{s}$ (@sec:cri-atoms). Electron của ta đã yên vị ở $-\qty{13.6}{eV}$ và không xuống sâu hơn. Cái gì giữ nó lại?

Hãy để cho kích thước của đám mây được tự do, và xem năng lượng ra sao. Lấy một đám mây cùng dạng nhưng có kích thước $b$ bất kì, tức là $u \propto \rho\,e^{-\rho/b}$. Với $b = 1$, đó là trạng thái cơ bản. Với $b$ nhỏ hơn, electron ở gần proton hơn.

::: derivation der:hyd-size (Năng lượng của một đám mây có kích thước b)
*Chuẩn.* Ta cần các tích phân dạng $\int_0^\infty\rho^k\,e^{-2\rho/b}\,\mathrm{d}\rho = k!\,(b/2)^{k+1}$. Với $k = 2$, nó bằng $b^3/4$.

*Lực hút.* Giá trị trung bình của $2/\rho$ là $2\int\rho\,e^{-2\rho/b}\,\mathrm{d}\rho$ chia cho chuẩn. Nó bằng $2 \times \frac{b^2}{4} \big/ \frac{b^3}{4} = 2/b$.

*Động năng.* Đó là giá trị trung bình của $-u''$, mà ở đây $u'' = (1/b^2 - 2/(b\rho))\,u$. Giá trị trung bình của $1/\rho$ là $1/b$, như bạn vừa thấy. Vậy giá trị trung bình của $-u''$ là $-1/b^2 + 2/b^2 = 1/b^2$.
:::

Gộp lại, theo các đơn vị $E_\mathrm{R}$ và $a$:
$$ E(b) = \frac{1}{b^2} - \frac2b . $$ {#eq:hyd-size}

::: figure fig:hyd-size {fig=q2-08-size width=1}
Năng lượng của một đám mây theo kích thước của nó. Động năng là đường màu nâu, năng lượng của lực hút là đường màu xanh, và đường màu đen là tổng của chúng. Chấm đánh dấu năng lượng toàn phần thấp nhất, ở kích thước $b = 1$. Một đám mây nhỏ bằng nửa thế có năng lượng toàn phần bằng không.
:::

Khi đám mây co lại, cả hai số hạng đều lớn lên, nhưng không nhanh như nhau, @fig:hyd-size. Hãy làm cho đám mây nhỏ đi một nửa. Phần lợi nhờ lực hút tăng gấp đôi, từ 2 lên 4 đơn vị. Cái giá phải trả bằng động năng tăng gấp bốn, từ 1 lên 4 đơn vị. Chẳng còn lại gì, và một nguyên tử cỡ ấy sẽ rã ra. Hãy làm cho đám mây to gấp đôi, thì phần lực hút bị mất nhiều hơn phần chuyển động tiết kiệm được: năng lượng là $\frac14 - 1 = -\frac34$. Ở giữa, tại $b = 1$, là chỗ hời nhất.

Vậy electron không rơi vào proton vì muốn thế thì nó phải bị ép lại. Đám mây hẹp nghĩa là sóng ngắn, mà sóng ngắn nghĩa là động năng lớn. Chương 6 nói cũng điều ấy bằng $\Delta x\,\Delta p$ (@thm:cmt-robertson). Không có lực nào giữ electron cách xa proton. Chính sóng của nó làm việc ấy.

Điều này cũng trả lời câu hỏi về kích thước. Nguyên tử lớn chừng ấy vì ở chừng ấy thì hời nhất. Với một hạt nặng hơn, chuyển động rẻ hơn, và nguyên tử nhỏ đi. Có muon ở chỗ của electron thì nguyên tử nhỏ đi 186 lần, và người ta đã tạo ra được những nguyên tử như thế (@sec:bhr-limits).

::: check chk:hyd-ends
1. Hai trạng thái liên kết có năng lượng $-\qty{3.4}{eV}$ và $-\qty{0.85}{eV}$. Trạng thái nào có đuôi dài hơn, và dài hơn mấy lần?
2. Với mỗi $l$, @eq:hyd-top cho một trạng thái. Vì sao đó là trạng thái thấp nhất có $l$ này?
3. Một đám mây có kích thước $b = \frac23$. Năng lượng của nó là bao nhiêu electronvôn? Nó có bị liên kết không?
:::
