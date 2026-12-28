---
title: Sóng dừng trên quỹ đạo
source: content/Q1-modern-physics/11-matter-waves/06-dbw-standing-waves.md
source_hash: "34088d75"
translator: agent
reviewed_by: ""
---

Mô hình Bohr năm 1913 cho các mức năng lượng của hiđrô từ một quy tắc không có lí do đi kèm, đó là điều kiện $L = n\hbar$ của @eq:bhr-quant. Trong luận án của mình, de Broglie tìm ra lí do cho quy tắc ấy ở sóng của electron [@debroglie1925]. Mục này đi theo lập luận của ông, rồi chỉ ra bức tranh sóng trên vòng tròn sai ở đâu.

## Sóng vừa khít quỹ đạo

Một sóng chạy quanh vòng tròn sẽ gặp lại chính nó sau một vòng. Nếu chu vi chứa một số nguyên bước sóng, mỗi đỉnh rơi đúng vào một đỉnh, và sóng giữ nguyên hình dạng qua từng vòng. Nếu không, các đỉnh của vòng sau rơi vào giữa các đỉnh của vòng trước, và sau nhiều vòng sóng tự triệt tiêu. Vì thế de Broglie đòi hỏi quỹ đạo bán kính $r$ phải chứa một số nguyên bước sóng:
$$
n\lambda = 2\pi r, \qquad n = 1, 2, 3, \ldots
$$ {#eq:dbw-orbit-fit}

::: derivation der:dbw-orbit (Điều kiện Bohr suy ra từ sóng)
Thay bước sóng của electron, $\lambda = h/(m_\mathrm{e}v)$ theo @eq:dbw-de-broglie, vào @eq:dbw-orbit-fit:
$$
\frac{nh}{m_\mathrm{e}v} = 2\pi r .
$$
Nhân cả hai vế với $m_\mathrm{e}v/(2\pi)$. Mômen động lượng của electron trên vòng tròn là $L = m_\mathrm{e}vr$, nên
$$
L = m_\mathrm{e}vr = n\,\frac{h}{2\pi} = n\hbar ,
$$
đó chính là điều kiện Bohr, @eq:bhr-quant. Kéo theo nó là các bán kính $r_n = n^2a_0$ và các tốc độ $v_n = v_1/n$ của @eq:bhr-radius và @eq:bhr-speed.
:::

Trên quỹ đạo $n$, bước sóng là $\lambda_n = 2\pi r_n/n = 2\pi n a_0$. Trên quỹ đạo nhỏ nhất, $\lambda_1 = 2\pi a_0 = \qty{0.332}{nm}$, bằng bước sóng của electron có tốc độ $v_1 = \qty{2.188e6}{m/s}$. Quỹ đạo $n = 2$ chứa vừa hai bước sóng, quỹ đạo $n = 3$ chứa ba, và cứ thế, @fig:dbw-orbit-waves.

Giữa các bán kính được phép thì sao? Trên quỹ đạo tròn, lực Coulomb quyết định tốc độ, $v = v_1\sqrt{a_0/r}$ theo @eq:bhr-force. Bước sóng tăng theo $\sqrt{r}$, và số bước sóng trên vòng tròn là
$$
N = \frac{2\pi r}{\lambda} = \sqrt{\frac{r}{a_0}} .
$$ {#eq:dbw-orbit-count}
$N$ chỉ là số nguyên khi $r = n^2a_0$. Với $r = 6{,}25\,a_0$, vòng tròn chứa hai bước sóng rưỡi, và sóng gặp lại chính nó nhưng lệch pha.

::: figure fig:dbw-orbit-waves {fig=q1-11-orbit-waves width=1 interactive=orbit-wave}
Sóng de Broglie trên các quỹ đạo của hiđrô, mỗi ô vẽ theo tỉ lệ riêng. Trên các quỹ đạo $n = 1$ đến 4, một số nguyên bước sóng vừa khít, và sóng khép kín. Với $r = 6{,}25\,a_0$, vòng tròn chứa $N = 2{,}5$ bước sóng và sóng gặp lại chính nó nhưng lệch pha. Bản động cho phép bạn thay đổi bán kính và thấy sóng khép kín tại $r = n^2a_0$.
:::

::: example ex:dbw-orbit-100 (Một quỹ đạo lớn)
Tìm bán kính, tốc độ và bước sóng của electron trên quỹ đạo $n = 100$.

Bán kính là $r = 100^2a_0 = 10^4 \times \qty{5.292e-11}{m} = \qty{0.529}{\micro m}$, cỡ nửa micrômét. Tốc độ là $v_1/100 = \qty{21.9}{km/s}$. Bước sóng là $\lambda = 2\pi \times 100 \times a_0 = \qty{33.2}{nm}$. Nó bằng một phần trăm chu vi, nên sóng chỉ là một gợn ngắn trên một vòng tròn lớn.
:::

Trên các quỹ đạo lớn, sóng ngắn so với quỹ đạo, và electron chuyển động gần giống một viên bi nhỏ trên một đường đi. Đây là giới hạn trong đó các tần số của Bohr tiến tới các tần số của vật lí cổ điển (@sec:bhr-bohr-model).

## Bức tranh sai ở đâu

Sóng trên vòng tròn cho đúng các mức năng lượng, nhưng electron không thực sự như vậy. Có bốn sự kiện chống lại bức tranh này.

Thứ nhất, trạng thái cơ bản của hiđrô không có mômen động lượng quỹ đạo, $L = 0$, chứ không phải $\hbar$. Ở Chương 10, một chùm nguyên tử hiđrô ở trạng thái cơ bản bị tách làm hai trong một từ trường không đều, chỉ do spin chứ không do gì khác [@phipps1927]. Một quỹ đạo với $L = \hbar$ sẽ tách chùm làm ba, kể cả khi không có spin (@sec:stg-spin).

Thứ hai, cơ học lượng tử cho độ lớn của mômen động lượng là $\sqrt{l(l+1)}\,\hbar$, với $l = 0, 1, \ldots, n - 1$, chứ không phải $n\hbar$. Q2 sẽ suy ra kết quả này.

Thứ ba, electron không có quỹ đạo. Sóng của nó lấp đầy một thể tích quanh hạt nhân, và quy tắc Born cho xác suất tìm thấy nó ở mỗi chỗ (@eq:dbw-born). @fig:dbw-radial vẽ xác suất tìm thấy electron ở khoảng cách $r$, cho các trạng thái có $l = n - 1$. Mỗi đường cong đạt cực đại tại $r = n^2a_0$, đúng bán kính quỹ đạo Bohr, nhưng trải ra trên một khoảng bán kính rộng.

::: figure fig:dbw-radial {fig=q1-11-radial width=1}
Mật độ xác suất theo $r$ của các trạng thái 1s, 2p và 3d của hiđrô, với $\mathrm{d}P/\mathrm{d}r \propto r^{2n}e^{-2r/(na_0)}$. Mỗi đường đạt cực đại tại bán kính $n^2a_0$ của quỹ đạo Bohr (nét đứt), nhưng electron được tìm thấy trên một khoảng cách rất rộng.
:::

Thứ tư, sóng ấy không phải là một sóng trên dây bị uốn thành vòng tròn. Nó là một sóng dừng ba chiều, theo khoảng cách tới hạt nhân và theo hai góc. Chương 13 kiểm tra sóng đơn giản nhất trong số đó bằng phương trình Schrödinger, còn Q2 tìm ra tất cả.

Một phần ý tưởng của de Broglie vẫn đứng vững. Quanh trục của nguyên tử, sóng phải trở về chính nó sau một vòng. Điều đó làm cho thành phần mômen động lượng dọc theo trục bằng một số nguyên lần $\hbar$, tức $L_z = m_l\hbar$ của Chương 10. Điều kiện vừa khít một số nguyên sóng áp dụng cho góc, chứ không cho quỹ đạo.

::: check chk:dbw-standing-waves
1. Quỹ đạo $n = 3$ chứa bao nhiêu bước sóng, và mỗi bước sóng dài bao nhiêu?
2. Tại sao sóng không khép kín trên vòng tròn bán kính $2a_0$?
3. Phần nào trong bức tranh của de Broglie còn đứng vững trong cơ học lượng tử, và phần nào sai?
:::
