---
title: Thêm hai kết quả, và bước sang Q2
source: content/Q1-modern-physics/13-schrodinger-equation/07-sch-oscillator-hydrogen.md
source_hash: "a5ae6a32"
translator: agent
reviewed_by: ""
---

Có hai hệ chạy suốt tập sách này. Dao động tử của Planck ở Chương 3 có các bậc năng lượng do ông giả định, và nguyên tử của Bohr ở Chương 8 có các quỹ đạo do ông giả định. Phương trình Schrödinger cho cả hai bộ mức mà không cần thêm quy tắc nào. Mục này kiểm tra bằng tay trạng thái thấp nhất của mỗi hệ và nêu phần còn lại. Q2 sẽ suy ra tất cả.

## Dao động tử

Một hạt khối lượng $m$ gắn vào lò xo có $U = \frac{1}{2}m\omega^2x^2$, trong đó $\omega$ là tần số góc cổ điển. Trong @exr:sch-oscillator-check, hàm Gauss $\psi_0 = e^{-x^2/(2b^2)}$ với $b^2 = \hbar/(m\omega)$ là nghiệm của @eq:sch-tise với năng lượng $\frac{1}{2}\hbar\omega$. Đó là năng lượng điểm không mà Chương 12 tìm ra dưới dạng một cận dưới (@eq:wpk-zero-point), giờ là một mức chính xác. Các nghiệm khác tắt dần ở cả hai phía có năng lượng
$$
E_n = \left(n + \frac{1}{2}\right)\hbar\omega, \qquad n = 0, 1, 2, \ldots
$$ {#eq:sch-oscillator}
Trạng thái $n$ có $n$ nút, như trong hộp, @fig:sch-oscillator.

Các bậc bằng nhau, $\hbar\omega = h\nu$, đúng là các bậc mà Planck giả định năm 1900 (@sec:bbr-planck). Chỉ khác là thang bắt đầu từ $\frac{1}{2}h\nu$ thay vì từ không. Dời mọi mức đi cùng một lượng thì không bước nhảy nào thay đổi, nên ánh sáng mà dao động tử hấp thụ hay phát ra vẫn như cũ. Nó cộng thêm $\frac{1}{2}h\nu$ vào năng lượng trung bình ở mọi nhiệt độ, nên cũng không làm thay đổi nhiệt dung nào. Định luật Planck và mô hình chất rắn của Einstein ở Chương 3 vẫn giữ nguyên.

Các mức của hộp giãn ra theo $n^2$, còn các mức của lò xo cách đều. Chỗ khác nằm ở các bức tường. Tường của lò xo lùi ra xa khi năng lượng tăng, vì hạt có nhiều năng lượng hơn thì leo cao hơn trên parabol. Hộp rộng hơn có các mức thấp hơn, nên các mức của lò xo sát nhau hơn các mức của một hộp có tường cố định. Mỗi sóng cũng lấn ra quá những điểm mà hạt cổ điển quay đầu một chút, như ở tường của giếng hữu hạn.

::: figure fig:sch-oscillator {fig=q1-13-oscillator width=0.8}
Bốn mức thấp nhất của dao động tử, $(n + \frac{1}{2})\hbar\omega$, mỗi mức kèm sóng $\psi_n$ của nó, vẽ theo một tỉ lệ riêng, theo $x$ tính bằng đơn vị $b = \sqrt{\hbar/(m\omega)}$. Parabol xám là $U = \frac{1}{2}m\omega^2x^2$. Các vạch nhỏ đánh dấu nơi hạt cổ điển có năng lượng của mức ấy quay đầu. Mỗi sóng lấn ra quá các vạch đó một chút.
:::

::: example ex:sch-hcl (Dao động của HCl)
Trong @ex:wpk-hcl, liên kết của phân tử H³⁵Cl là một lò xo với số sóng điều hoà $\qty{2990.9}{cm^{-1}}$ [@huber1979]. Tìm bậc $\hbar\omega$ và bước sóng mà phân tử hấp thụ khi nhảy từ $n = 0$ lên $n = 1$. So sánh với dải đo được.

Bậc năng lượng là $\hbar\omega = hc\tilde{\nu} = \qty{1.23984e-4}{eV.cm} \times \qty{2990.9}{cm^{-1}} = \qty{0.3708}{eV}$, và mức thấp nhất bằng một nửa, $\qty{0.1854}{eV}$. Photon của bước nhảy mang đúng một bậc, nên nó có số sóng $\qty{2990.9}{cm^{-1}}$ và bước sóng $\qty{3.343}{\micro m}$, trong vùng hồng ngoại. Các hằng số của Huber và Herzberg đặt dải đo được ở $\qty{2886}{cm^{-1}}$, tức $\qty{3.465}{\micro m}$. Mô hình lò xo lệch 3,5 phần trăm. Một liên kết thật mềm hơn khi bị kéo dãn nhiều, nên các bậc của nó hơi co lại khi $n$ tăng.
:::

## Nguyên tử hiđrô

Trong nguyên tử hiđrô, một electron chuyển động quanh một proton với thế năng $U = -e^2/(4\pi\varepsilon_0r)$. Giờ sóng sống trong ba chiều, và đạo hàm bậc hai của @eq:sch-tise trở thành tổng các đạo hàm bậc hai theo $x$, $y$ và $z$. Với một sóng chỉ phụ thuộc vào khoảng cách $r$ tới proton, tổng này bằng $(1/r)\,\mathrm{d}^2(r\psi)/\mathrm{d}r^2$, @exr:sch-radial. Thử sóng đơn giản nhất giảm dần theo $r$, $\psi = e^{-r/a}$. Lấy đạo hàm hai lần ta được
$$
\frac{1}{r}\frac{\mathrm{d}^2(r\psi)}{\mathrm{d}r^2} = \left(\frac{1}{a^2} - \frac{2}{ar}\right)\psi.
$$ {#eq:sch-h-derivative}
Thay vào phương trình rồi chia cho $\psi$:
$$
-\frac{\hbar^2}{2m_\mathrm{e}}\left(\frac{1}{a^2} - \frac{2}{ar}\right) - \frac{e^2}{4\pi\varepsilon_0r} = E.
$$ {#eq:sch-h-check}
Vế phải là một hằng số, nên hai số hạng chứa $1/r$ ở vế trái phải triệt tiêu nhau. Điều đó cố định chiều dài, $a = 4\pi\varepsilon_0\hbar^2/(m_\mathrm{e}e^2)$. Đó là bán kính Bohr $a_0 = \qty{0.0529}{nm}$ của @eq:bhr-radius. Phần còn lại là năng lượng, $E = -\hbar^2/(2m_\mathrm{e}a_0^2) = \qty{-13.606}{eV}$. Đây là mức thấp nhất của Bohr, mà không cần quỹ đạo và không cần quy tắc $L = n\hbar$. Thay $m_\mathrm{e}$ bằng khối lượng rút gọn của @sec:bhr-reduced-mass, nó thành $\qty{-13.598}{eV}$, đúng năng lượng đo được để giải phóng electron. Với hạt nhân mang điện tích $Ze$, các bước như trên cho $a = a_0/Z$ và $E = -Z^2 \times \qty{13.606}{eV}$, mức thấp nhất của @eq:bhr-ions.

Sóng cho biết electron được tìm thấy ở đâu. Sau khi chuẩn hoá, nó là $\psi = e^{-r/a_0}/\sqrt{\pi a_0^3}$. Một lớp vỏ mỏng giữa $r$ và $r + \mathrm{d}r$ có thể tích $4\pi r^2\,\mathrm{d}r$. Vậy xác suất tìm thấy electron trong lớp ấy là
$$
P(r)\,\mathrm{d}r = \frac{4r^2}{a_0^3}\,e^{-2r/a_0}\,\mathrm{d}r.
$$ {#eq:sch-h-radial}
Thừa số $r^2$ tăng còn hàm mũ giảm, và tích của chúng lớn nhất tại $r = a_0$, @fig:sch-hydrogen (a). Bán kính Bohr vẫn còn, nhưng là khoảng cách hay gặp nhất, không phải một quỹ đạo. Trong 32 phần trăm số lần đo, electron được tìm thấy bên trong $a_0$, và khoảng cách trung bình của nó là $1{,}5\,a_0$. Bản thân mật độ $|\psi|^2$ lớn nhất tại proton.

::: figure fig:sch-hydrogen {fig=q1-13-hydrogen width=1}
Nguyên tử hiđrô theo phương trình Schrödinger. (a) Xác suất trên một đơn vị khoảng cách $P(r)$ của trạng thái thấp nhất, @eq:sch-h-radial. Nó đạt đỉnh tại bán kính Bohr, vạch đứt, và phần diện tích tô đậm, 32 phần trăm, nằm bên trong bán kính ấy. (b) Các mức $-\qty{13.606}{eV}/n^2$ mà phương trình cho, tức các mức của Bohr, kèm số trạng thái có chung mỗi mức khi chưa tính spin.
:::

## Q2 thêm vào những gì

Phương trình cho mọi mức của hiđrô, $E_n = -\qty{13.606}{eV}/n^2$, tức các mức của Bohr ở @eq:bhr-energy. Chỉ mức thấp nhất có sóng chỉ phụ thuộc vào $r$. Các sóng khác còn phụ thuộc vào hai góc, và có $n^2$ sóng khác nhau cùng chung mức $n$, @fig:sch-hydrogen (b). Hình dạng của chúng là các orbital của hoá học. Trạng thái thấp nhất hoàn toàn không có mômen động lượng quỹ đạo, trong khi Bohr gán cho nó $\hbar$. Q2 giải phương trình trong ba chiều và gắn nhãn cho các sóng bằng mômen động lượng và thành phần của nó dọc một trục. Sự lượng tử hoá không gian của Chương 10 khi đó được suy ra.

Q2 cũng biến các quy tắc của chương này thành một lí thuyết. Các đại lượng đo được trở thành toán tử, và các giá trị có thể có của chúng là giá trị riêng, như năng lượng ở đây. Dao động tử được giải bằng đại số thay vì bằng phỏng đoán. Hiệu ứng đường hầm và tán xạ được tính đầy đủ, cả thừa số phía trước của @eq:sch-gamow. Spin đi vào phương trình, và cùng với nó là cấu trúc tinh tế của các vạch. Với nhiều electron, nguyên lí loại trừ của Mục 6 dựng nên bảng tuần hoàn, mà C1 sẽ bàn đến.

::: check chk:sch-oscillator-hydrogen
1. Hai mức kề nhau của dao động tử chênh nhau bao nhiêu, và vì sao mức thấp nhất không bằng không?
2. Khi kiểm tra hiđrô với $\psi = e^{-r/a}$, điều kiện nào cố định $a$, và điều kiện nào cho $E$?
3. Electron của hiđrô được tìm thấy nhiều nhất ở khoảng cách nào tới proton, và mật độ $|\psi|^2$ của nó lớn nhất ở đâu?
:::
