---
title: Dây đàn được gảy
source: content/F4-mathematical-methods-for-physics-ii/07-separation/04-sep-string.md
source_hash: "ff553223"
translator: agent
reviewed_by: ""
---

Gảy dây đàn guitar sát ngựa đàn thì tiếng nghe sáng và mỏng. Gảy ở giữa dây thì tiếng tròn và rỗng. Dây, lực căng và cao độ vẫn thế, chỉ có hình dạng lúc đầu thay đổi. Phép tách biến giải thích sự khác biệt này. Các mode của dây ngân lên thay vì tắt dần, và chỗ gảy quyết định mỗi mode ngân mạnh đến đâu.

## Những mode ngân lên

Dây của Chương 6 tuân theo phương trình sóng @eq:pde-wave, $\partial^2 u/\partial t^2 = c^2\,\partial^2 u/\partial x^2$, với hai đầu cố định. Phỏng đoán dạng tích $u = X(x)\,G(t)$ tách nó như trước:
$$ \frac{G''(t)}{c^2\,G(t)} = \frac{X''(x)}{X(x)} = -k^2 . $$
Hai đầu cho cùng các hình dạng như trên thanh lạnh, $X_n = \sin(n\pi x/L)$. Phương trình theo thời gian giờ là $G'' = -c^2k^2 G$, có đạo hàm bậc hai, nên nó mô tả một dao động tử chứ không phải sự tắt dần. Mỗi mode dao động với tần số góc riêng:
$$ u_n(x, t) = \sin\frac{n\pi x}{L}\,\bigl(A_n\cos\omega_n t + B_n\sin\omega_n t\bigr) , \qquad \omega_n = \frac{n\pi c}{L} , \qquad f_n = \frac{nc}{2L} . $$ {#eq:sep-string-modes}
Các tần số là bội nguyên của $f_1 = c/(2L)$, tức các hoạ âm của M2, Chương 8. Trên thanh, tốc độ tăng theo $n^2$, còn ở đây tần số tăng theo $n$. Trên thanh, một đạo hàm theo thời gian cân bằng với hai đạo hàm theo không gian, còn trên dây là hai với hai. Dây trên cùng của đàn guitar, với $c = \qty{427.20}{m/s}$ trên \qty{0.648}{m} (@ex:pde-guitar), ngân ở \qty{329.63}{Hz}, \qty{659.26}{Hz}, \qty{988.89}{Hz} và cứ thế tiếp.

## Cú gảy dưới dạng chuỗi sin

Cú gảy kéo dây lệch ra tại một điểm rồi thả cho nó đi từ trạng thái nghỉ. Hình dạng lúc đầu là một tam giác cao $h$ với đỉnh tại $x = d$, và vận tốc bằng không, nên mọi $B_n$ đều triệt tiêu. Các $A_n$ là trọng số sin của tam giác, tính bằng @eq:sep-coefficients. Hình lều của @ex:sep-tent là trường hợp $d = L/2$, và cũng phép tích phân từng phần ấy, làm ở mỗi bên của đỉnh, cho với $d$ bất kì,
$$ A_n = \frac{2hL^2}{n^2\pi^2\,d(L - d)}\,\sin\frac{n\pi d}{L} . $$ {#eq:sep-pluck}
Sau đó dây chuyển động theo $u(x, t) = \sum A_n \sin(n\pi x/L)\cos\omega_n t$. Mode nào có nút tại chỗ gảy thì có $\sin(n\pi d/L) = 0$, nên vắng mặt. Gảy ở giữa thì không có mode chẵn nào, còn gảy ở một phần năm chiều dài thì không có mode thứ năm, thứ mười hay thứ mười lăm.

::: example ex:sep-fifth (Gảy ở một phần năm dây)
Dây trên cùng của đàn guitar, dài \qty{0.648}{m}, được gảy cách ngựa đàn \qty{12.96}{cm}, tức tại $d = L/5$, với độ cao $h = \qty{2.0}{mm}$. Tìm trọng số của mode thứ nhất và thứ ba, cùng tỉ số của chúng.

*Ước lượng.* Gảy gần một đầu thì đỉnh lệch khỏi chính giữa, nên mode đầu mang ít phần hình dạng hơn so với hình lều. Các trọng số giảm chừng theo $1/n^2$, nên mode thứ ba vào khoảng một phần mười đến một phần năm mode đầu.

*Lời giải.* Với $d = L/5$ thì $d(L - d) = 4L^2/25$, và @eq:sep-pluck thành $A_n = (25h/(2n^2\pi^2))\sin(n\pi/5)$. Vậy
$$ A_1 = \frac{25 \times \qty{2.0}{mm}}{2\pi^2}\,\sin 36^\circ = \qty{1.4889}{mm} , \qquad A_3 = \frac{25 \times \qty{2.0}{mm}}{18\pi^2}\,\sin 108^\circ = \qty{0.26767}{mm} . $$
Tỉ số của chúng là $A_3/A_1 = 0{,}17978$.

*Kiểm tra.* Các trọng số có đơn vị của $h$. Tỉ số bằng $\sin 108^\circ/(9\sin 36^\circ)$, không phụ thuộc $h$ hay $L$. Với cú gảy ở giữa, trọng số thứ ba bằng $-1/9$ trọng số đầu, nhỏ hơn ở đây, và các trọng số chẵn triệt tiêu.
:::

@fig:sep-string vẽ các mode đầu với những trọng số này và tổng của chúng trên tam giác. Hình cũng theo dõi dây trong nửa chu kì. Đỉnh tách thành hai đỉnh chạy xa nhau với tốc độ $c$, đúng như nghiệm d'Alembert ở Chương 6. Giữa hai đỉnh dây vẫn thẳng. Sau nửa chu kì nó là tam giác lật ngược, với đỉnh nằm cách đầu kia một phần năm chiều dài. Chuỗi sin và d'Alembert mô tả cùng một chuyển động.

::: figure fig:sep-string {fig=f4-07-string width=1}
Dây đàn guitar được gảy ở một phần năm chiều dài, cao \qty{2.0}{mm}. (a) Các mode 1 (màu nhấn), 2, 3 và 4 với trọng số của @eq:sep-pluck, \qty{1.49}{mm}, \qty{0.602}{mm}, \qty{0.268}{mm} và \qty{0.0931}{mm}. Tam giác của cú gảy vẽ nét đứt. (b) Hình dạng tại $t = 0$ (nét đứt) và tại $1/8$, $1/4$ (màu nhấn) và $1/2$ chu kì $1/f_1 = \qty{3.0337}{ms}$, tính từ 400 số hạng của chuỗi. Các đỉnh chạy dọc theo dây.
:::

## Năng lượng trong từng mode

Vì sao gảy sát ngựa đàn thì tiếng sáng hơn? Cái ta nghe được là phần của mỗi hoạ âm trong âm thanh. Các mode trực giao với nhau, nên năng lượng của dây bằng tổng năng lượng các mode, không có số hạng chéo. Mode $n$ dao động với biên độ $A_n$, và lúc nhanh nhất toàn bộ năng lượng là động năng, $\tfrac{1}{2}\mu\int (\omega_n A_n \sin(n\pi x/L))^2\,\mathrm{d}x$. Nhờ @eq:sep-orthogonality, đại lượng này bằng
$$ E_n = \tfrac{1}{4}\,\mu L\,\omega_n^2 A_n^2 . $$ {#eq:sep-mode-energy}
Công của cú gảy là lực căng nhân với độ giãn của dây, $F_\mathrm{T} h^2 L/(2d(L - d))$. Năng lượng của mọi mode cộng lại đúng bằng nó.

Với dây đàn của @ex:sep-fifth, cú gảy tích \qty{1.4003}{mJ}. Theo @eq:sep-mode-energy và @eq:sep-pluck, $E_n$ tỉ lệ với $\sin^2(n\pi d/L)/n^2$, vì $\omega_n^2$ tăng theo $n^2$ còn $A_n^2$ giảm theo $1/n^4$. Bốn mode đầu nhận \qty{43.76}{\%}, \qty{28.64}{\%}, \qty{12.73}{\%} và \qty{2.73}{\%}, còn mode thứ năm không nhận gì (@fig:sep-energy). Vậy hai mode đầu giữ chưa tới ba phần tư, và phần còn lại trải trên các hoạ âm cao hơn, làm tiếng đàn sáng. Gảy ở giữa thì mode đầu nhận $8/\pi^2 = \qty{81.06}{\%}$ và các mode chẵn không nhận gì, nên tiếng nghe tròn. Dây thật còn mất các mode cao cho không khí và thân đàn nhanh hơn. Vì thế tiếng đàn tròn dần khi nó lặng đi.

::: figure fig:sep-energy {fig=f4-07-energy width=1 interactive=sep-pluck}
Phần năng lượng trong từng mode của dây được gảy. (a) Hình dạng cú gảy tại $d = L/5$. (b) Phần của các mode 1 đến 12. Với $d = L/5$ (cột màu nhấn), mode đầu có \qty{43.8}{\%}, còn mode thứ năm và thứ mười không có gì. Với $d = L/2$ (chấm), mode đầu có \qty{81.1}{\%}, và các mode chẵn không có gì. Trong hình động, thanh trượt đặt chỗ gảy từ $0{,}02L$ đến $0{,}5L$. Một mode biến mất khi nút của nó nằm tại chỗ gảy.
:::

::: check chk:sep-string
1. Một dây dài \qty{0.65}{m} có $c = \qty{420}{m/s}$. Tìm $f_1$ và tần số của mode thứ tư.
2. Phải gảy dây ở đâu để mode thứ ba vắng mặt? Nêu hai chỗ.
3. Một mode có biên độ gấp đôi mode kia và tần số bằng một nửa. So sánh năng lượng của chúng.
:::
