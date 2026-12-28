---
title: Thấu kính tính ra cái gì
source: content/E3-optics/11-fourier-optics/02-fop-lens.md
source_hash: "b298c430"
translator: agent
reviewed_by: ""
---

Trường xa của một mặt nạ cần nhiều chỗ. Theo @eq:dif-fresnel-number, mặt nạ có nửa độ rộng $b$ chỉ đạt tới trường xa ở rất xa sau khoảng cách $b^2/\lambda$. Với một phim dương bản rộng \qty{10}{mm} trong ánh sáng đỏ, khoảng cách này là \qty{38}{m}. Vậy mà thấu kính cho thấy ảnh nhiễu xạ ở xa ngay trong mặt phẳng tiêu, cách vài xentimét. Chương 10 đã tìm ra điều này bằng tia. Các tia song song rời mặt nạ theo góc $\theta$ gặp nhau trong mặt phẳng tiêu tại $X = f\theta$ (@sec:dif-huygens-fresnel). Mục này tìm lại cùng kết quả bằng sóng, và cho thấy thấu kính làm gì với pha của ánh sáng.

## Pha của thấu kính mỏng

Thấu kính là một miếng thủy tinh, ở giữa dày hơn ở mép. Ánh sáng đi qua thấu kính ở khoảng cách $\rho$ tới trục thì xuyên qua bề dày thủy tinh $\Delta(\rho)$. Ánh sáng đi chậm hơn trong thủy tinh chiết suất $n$, nên thủy tinh thêm quang trình $(n - 1)\Delta$ so với không khí. Ở khoảng cách $\rho$ tới trục, một mặt cong bán kính $R$ lệch khỏi mặt phẳng một lượng $\rho^2/(2R)$, khi $\rho \ll R$. Xét một thấu kính có các bán kính $R_1$ và $R_2$, theo quy ước dấu của Chương 3. Bề dày của thấu kính khi đó là $\Delta(\rho) = \Delta_0 - (\rho^2/2)(1/R_1 - 1/R_2)$, với $\Delta_0$ là bề dày trên trục. Theo công thức người làm thấu kính (@eq:lns-lensmaker), $(n - 1)(1/R_1 - 1/R_2) = 1/f$. Nên thấu kính thêm quang trình
$$ (n - 1)\Delta(\rho) = (n - 1)\Delta_0 - \frac{\rho^2}{2f} . $$
Một quang trình thêm $\ell$ nhân sóng với $e^{-ik\ell}$, theo quy ước dấu của Chương 10. Số hạng đầu như nhau với mọi $\rho$, nên nó chỉ thêm một pha không đổi. Bỏ số hạng đó đi, thì thấu kính nhân trường với
$$ t_\mathrm{L}(\rho) = e^{ik\rho^2/(2f)} . $$ {#eq:fop-lens-phase}

Vì sao lại là pha này? Một sóng hội tụ về tiêu điểm, cách thấu kính một khoảng $f$ ở phía sau, phải tới tiêu điểm cùng pha từ mọi điểm của thấu kính. Đường đi từ điểm $\rho$ của thấu kính tới tiêu điểm là $\sqrt{f^2 + \rho^2} \approx f + \rho^2/(2f)$. Đường này dài hơn ở mép, thêm $\rho^2/(2f)$. Thấu kính làm quang trình qua thủy tinh ở mép ngắn đi đúng lượng đó (@fig:fop-lens-phase). Nên mọi sóng con tới tiêu điểm với cùng một pha, và hội tụ chính là như vậy.

::: figure fig:fop-lens-phase {fig=e3-11-lens-phase width=1}
(a) Một thấu kính mỏng, dày trên trục hơn ở mép. Một sóng phẳng đi tới từ bên trái, và một sóng hội tụ về tiêu điểm đi ra. (b) Với thấu kính có $f = \qty{200}{mm}$, hai quang trình theo khoảng cách $\rho$ tới trục, mỗi quang trình tính từ giá trị trên trục. Quang trình qua thủy tinh giảm $\rho^2/(2f)$, và quang trình từ thấu kính tới tiêu điểm tăng $\rho^2/(2f)$. Tổng của chúng như nhau với mọi $\rho$. Tại $\rho = \qty{10}{mm}$, mỗi quang trình đã đổi \qty{0.25}{mm}.
:::

## Biến đổi Fourier trong mặt phẳng tiêu

Giờ đặt một mặt nạ có hệ số truyền qua $t(x')$ áp sát thấu kính, và chiếu nó bằng một sóng phẳng. Xét bài toán một chiều, vì $y'$ thêm vào cùng các thừa số. Ngay sau thấu kính, trường là $t(x')e^{ikx'^2/(2f)}$. Màn đặt trong mặt phẳng tiêu, ở khoảng cách $f$. Với các góc nhỏ, đường đi từ $x'$ tới điểm $X$ của màn là đường đi của @sec:dif-huygens-fresnel, với $f$ thay cho $L$:
$$ r \approx f + \frac{(X - x')^2}{2f} = f + \frac{X^2}{2f} - \frac{Xx'}{f} + \frac{x'^2}{2f} . $$
Mỗi sóng con mang thừa số $e^{-ikr}$. Số hạng cuối của $r$ cho $e^{-ikx'^2/(2f)}$, thừa số này triệt tiêu pha của thấu kính. Các số hạng $f$ và $X^2/(2f)$ không phụ thuộc vào $x'$, nên chúng ra ngoài tích phân. Phần còn lại là
$$ E(X) = C\,e^{-ikX^2/(2f)}\int t(x')\,e^{ikXx'/f}\,\mathrm{d}x' . $$
Số mũ $kXx'/f$ bằng $2\pi x'X/(\lambda f)$. Nên tích phân là biến đổi Fourier của @eq:fop-transform, và
$$ E(X) = C\,e^{-ikX^2/(2f)}\,T\!\left(\frac{X}{\lambda f}\right) , \qquad f_x = \frac{X}{\lambda f} . $$ {#eq:fop-lens-transform}
Độ rọi năng lượng trong mặt phẳng tiêu tỉ lệ với $|T(X/\lambda f)|^2$. Đó là ảnh nhiễu xạ ở xa của mặt nạ, với tiêu cự thay cho khoảng cách $L$. Đây là **phép biến đổi Fourier bằng thấu kính**.

Thừa số $e^{-ikX^2/(2f)}$ là một pha cong dần ngang qua mặt phẳng tiêu. Thừa số này không làm đổi độ rọi năng lượng. Pha cong biến mất khi mặt nạ đặt cách thấu kính một khoảng $f$ ở phía trước, tức là trong mặt phẳng tiêu trước [@goodman2017]. Khi đó mặt phẳng tiêu chứa đúng biến đổi Fourier, cả về pha lẫn về độ lớn. Mặt nạ ở mọi khoảng cách khác phía trước thấu kính cho cùng độ rọi năng lượng $|T(X/\lambda f)|^2$, với một pha cong khác. Điều này đúng miễn là thấu kính đủ rộng để hứng được ánh sáng.

Sóng cũng cho một bức tranh về kết quả này (@fig:fop-lens-focus). Mỗi tần số không gian của mặt nạ là một sóng phẳng, đi ra theo góc có $\sin\theta = \lambda f_x$. Thấu kính bẻ mọi tia của một sóng phẳng về một điểm của mặt phẳng tiêu, tại $X = f\tan\theta$, gần bằng $f\theta$ (@sec:lns-images). Nên mỗi điểm của mặt phẳng tiêu thu một tần số không gian của mặt nạ, tại $X = \lambda f f_x$.

::: figure fig:fop-lens-focus {fig=e3-11-lens-focus width=1}
Một cách tử đặt sát phía trước một thấu kính mỏng tiêu cự $f$, được chiếu bằng một sóng phẳng từ bên trái. Cách tử phát ra ba sóng phẳng, ở các bậc $-1$, 0 và 1. Thấu kính bẻ các tia của mỗi sóng về một điểm của mặt phẳng tiêu. Chấm sáng bậc 1 nằm cách trục $X = \lambda f/d$.
:::

## Thang của biến đổi Fourier

@eq:fop-lens-transform đặt tần số không gian $f_x$ ở khoảng cách
$$ X = \lambda f f_x $$ {#eq:fop-scale}
tới trục. Thấu kính tiêu cự dài hơn trải ảnh nhiễu xạ rộng hơn, tỉ lệ với $f$. Bước sóng dài hơn cũng vậy. Tích $\lambda f$ đặt thang của biến đổi Fourier.

::: example ex:fop-lens-scale (Thang của thấu kính 200 mm)
Cách tử của @ex:fop-grating-angle, với 100 vạch trên milimét, đặt sát phía trước một thấu kính tiêu cự \qty{200}{mm}. Tìm vị trí của các chấm thứ nhất trong mặt phẳng tiêu, trong ánh sáng đỏ \qty{650}{nm} và trong ánh sáng lục \qty{532}{nm}.

*Ước lượng.* Trên bức tường cách \qty{2.0}{m}, các chấm thứ nhất nằm cách giữa \qty{130}{mm}. Tiêu cự ngắn hơn mười lần, nên các chấm phải gần hơn khoảng mười lần, cỡ \qty{13}{mm}.

*Lời giải.* Theo @eq:fop-scale, trong ánh sáng đỏ
$$ X = 650 \times 10^{-9}\,\mathrm{m} \times 0.200\,\mathrm{m} \times 1.0 \times 10^5\,\mathrm{m^{-1}} = \qty{13.0}{mm} . $$
Trong ánh sáng lục, cùng các bước đó cho $X = \qty{10.6}{mm}$.

*Kiểm tra.* Góc của các chấm đỏ là 0,065 rad, như trên tường, và $f\theta = 200\,\mathrm{mm} \times 0{,}065 = 13{,}0\,\mathrm{mm}$. Các chấm lục gần trục hơn theo tỉ số của hai bước sóng, 0,82.
:::

Điều này trả lời câu hỏi của @fig:fop-predict. Khi phim dịch sang ngang \qty{2}{mm}, các chấm đứng yên. Theo @eq:fop-shift, việc dịch chỉ đổi pha của biến đổi Fourier, còn mặt phẳng tiêu cho thấy độ rọi năng lượng. Các chấm không phải là ảnh của các khe. Mỗi chấm là một tần số không gian của cả cách tử, và mọi phần được chiếu sáng của cách tử đều gửi ánh sáng vào chấm đó. Khi phim tiến lại gần thấu kính, các chấm cũng đứng yên, vì chỉ có pha cong thay đổi. Tiêu cự và bước sóng thì có làm các chấm dịch đi (@fig:fop-scale).

::: figure fig:fop-scale {fig=e3-11-scale width=1}
Các chấm sáng của một cách tử vạch 100 vạch trên milimét, trong mặt phẳng tiêu của ba thấu kính, tính toán cho ánh sáng đỏ \qty{650}{nm}. (a) Thấu kính \qty{100}{mm}, với các chấm thứ nhất cách chấm giữa \qty{6.5}{mm}. (b) Thấu kính \qty{200}{mm}, với các chấm thứ nhất ở \qty{13.0}{mm}. (c) Thấu kính \qty{400}{mm}, với các chấm thứ nhất ở \qty{26.0}{mm}. Trong mỗi hàng, các chấm thứ ba nằm xa gấp ba lần các chấm thứ nhất.
:::

::: check chk:fop-lens
1. Một thấu kính tiêu cự \qty{200}{mm} được dùng trong ánh sáng \qty{650}{nm}. Tìm pha mà thấu kính thêm vào tại $\rho = \qty{5.0}{mm}$, so với pha trên trục, theo radian và theo số bước sóng.
2. Một mặt nạ đặt áp sát một thấu kính tiêu cự \qty{50}{mm}, trong ánh sáng \qty{633}{nm}. Tần số không gian \qty{20}{mm^{-1}} tới chỗ nào trong mặt phẳng tiêu?
3. Vì sao pha cong $e^{-ikX^2/(2f)}$ không hiện ra trong ảnh chụp mặt phẳng tiêu?
4. Một khe rộng \qty{0.10}{mm} đặt áp sát một thấu kính \qty{200}{mm}, trong ánh sáng \qty{650}{nm}. Tìm độ rộng của vân sáng giữa trong mặt phẳng tiêu.
:::
