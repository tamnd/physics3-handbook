---
title: Một trạng thái dao động
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/07-qho-coherent.md
source_hash: "125e2820"
translator: agent
reviewed_by: ""
---

Một quả bóng trên lò xo thì dao động, và nó không đổi hình dạng. Các trạng thái $\psi_n$ thì không dao động chút nào. Bó sóng nào cũng dao động, nhưng nói chung dọc đường nó lúc rộng ra, lúc hẹp lại. Có sóng nào chạy qua chạy lại như quả bóng mà vẫn giữ nguyên dáng không? Schrödinger đặt câu hỏi này năm 1926, và ngay mùa hè ấy ông có câu trả lời [@schrodinger1926c]. Bạn tạo ra nó bằng tay: lấy trạng thái thấp nhất, dời nó sang một bên rồi thả ra.

## Dời trạng thái thấp nhất

Hãy kéo một quả bóng sang phải một đoạn $d$, giữ nó ở đó rồi thả ra. Với sóng ta cũng làm được như vậy. Hình dạng của nó là hàm Gauss $\psi_0$, có đỉnh tại $x = d$:
$$ \Psi(x, 0) = \psi_0(x - d) . $$
Đây không phải là một trạng thái dừng. Vậy hãy viết nó thành một tổng, như trong @eq:sst-sum, và hỏi xem trong đó có bao nhiêu phần của mỗi $\psi_n$. Ta có thể tính các tích phân. Với chiếc thang thì có đường ngắn hơn.

::: derivation der:qho-moved (Các thành phần của trạng thái bị dời)
Trạng thái thấp nhất thoả mãn $\psi_0' = -\xi\,\psi_0$. Với trạng thái bị dời, hãy đọc $\xi - d/x_0$ thay cho $\xi$. Vậy đạo hàm của nó là $-(\xi - d/x_0)\,\Psi$, và
$$ \hat{a}\,\Psi = \frac{1}{\sqrt2}\Bigl(\xi - \xi + \frac{d}{x_0}\Bigr)\,\Psi = \alpha\,\Psi , \qquad \alpha = \frac{d}{\sqrt2\,x_0} . $$
Với sóng này, $\hat{a}$ không làm gì khác ngoài việc nhân nó với một số. Bây giờ hãy thay tổng $\Psi = \sum c_n\psi_n$ vào. Ở vế trái, $\hat{a}\,\psi_n$ là $\sqrt n\,\psi_{n-1}$. So sánh thừa số của $\psi_{n-1}$ ở hai vế:
$$ \sqrt n\;c_n = \alpha\,c_{n-1} . $$
Vậy $c_1 = \alpha c_0$, $c_2 = \alpha^2c_0/\sqrt2$, và tổng quát $c_n = \alpha^nc_0/\sqrt{n!}$. Các bình phương phải cộng lại thành 1. Tổng của chúng là $c_0^2$ nhân với chuỗi của $e^{\alpha^2}$, và điều này quy định $c_0^2 = e^{-\alpha^2}$.
:::

Vậy một phép đo năng lượng tìm thấy mức $n$ với xác suất
$$ |c_n|^2 = e^{-\alpha^2}\,\frac{\alpha^{2n}}{n!} . $$ {#eq:qho-poisson}
Bạn đã biết quy luật này. Đó là phân bố Poisson của @eq:dis-poisson, với trung bình $\alpha^2$. Nó đếm các tiếng tách của một máy dò và các giọt mưa trên một viên ngói, những thứ đến từng cái một và chẳng bận tâm đến nhau. Ở đây nó đếm các bậc. Số bậc trung bình là
$$ \bar{n} = \alpha^2 = \frac{d^2}{2x_0^2} , $$ {#eq:qho-mean-n}
và độ tản mạn quanh nó là $\sqrt{\bar{n}}$, @fig:qho-weights.

::: figure fig:qho-weights {fig=q2-04-weights width=1}
Xác suất của mức $n$ trong trạng thái thấp nhất đã được dời đi một đoạn $d$. Với $d = 1$, 3 và $6\,x_0$, trung bình là 0,5; 4,5 và 18.
:::

## Thả nó ra

Bây giờ các đồng hồ bắt đầu chạy. Trạng thái $\psi_n$ nhận thừa số $e^{-i(n + 1/2)\omega t}$. Một phần của nó, $e^{-i\omega t/2}$, như nhau với mọi trạng thái và không lộ ra. Phần kia là $(e^{-i\omega t})^n$. Cùng với $\alpha^n$, nó làm thành $(\alpha e^{-i\omega t})^n$. Vậy ở thời điểm $t$, sóng vẫn có dạng như lúc đầu, chỉ có con số là mới:
$$ \alpha(t) = \alpha\,e^{-i\omega t} . $$ {#eq:qho-alpha}
Và $\hat{a}\,\Psi = \alpha(t)\,\Psi$ vẫn đúng. Một trạng thái có tính chất này gọi là **trạng thái kết hợp**. Số $\alpha(t)$ chạy theo một đường tròn, theo nhịp của quả bóng.

Trong lúc chạy, sóng trông ra sao? Phương trình $\hat{a}\,\Psi = \alpha(t)\,\Psi$ lại là một phương trình đơn giản:
$$ \frac{\partial\Psi}{\partial\xi} = -\bigl(\xi - \sqrt2\,\alpha(t)\bigr)\,\Psi . $$
Nghiệm của nó là một hàm Gauss. Phần thực của $\sqrt2\,\alpha(t)$ là chỗ của đỉnh, $(d/x_0)\cos\omega t$. Phần ảo cho một thừa số $e^{ipx/\hbar}$, tức là sóng của một động lượng. Vậy
$$ |\Psi(x, t)|^2 = \psi_0^2(x - d\cos\omega t) , \qquad \langle p\rangle = -m\omega d\,\sin\omega t . $$ {#eq:qho-coherent}
Ngọn đồi chạy qua chạy lại giữa $d$ và $-d$, và nó giữ nguyên hình dạng mãi mãi, @fig:qho-coherent. Đỉnh của nó ở đúng chỗ của quả bóng, và động lượng của nó là động lượng của quả bóng. Một hạt lượng tử không thể giống quả bóng trên lò xo hơn thế được nữa. Ở mỗi thời điểm, tích của hai độ tản mạn là $\hbar/2$.

::: figure fig:qho-coherent {fig=q2-04-coherent width=1 interactive=qho-coherent}
(a) Mật độ của trạng thái thấp nhất đã được dời đi $d = 3\,x_0$, vào lúc đầu và sau mỗi một phần tám chu kì, cho đến nửa chu kì. Các chấm là một quả bóng được thả ở cùng chỗ vào cùng lúc. (b) Cũng điều ấy trong cả một chu kì, nhìn từ trên xuống: thời gian chạy sang phải, và dải đậm là nơi dễ tìm thấy hạt. Trong hình động, hãy thả bó sóng ở một chỗ khác hoặc với một độ tản mạn khác.
:::

Vì sao ở đây nó giữ được hình dạng, còn bó sóng tự do thì loe ra? Trong bó sóng tự do, các phần nhanh bỏ xa các phần chậm. Trên lò xo, các phần nhanh đi ra xa hơn, nhưng mọi phần cần cùng một thời gian để trở lại. Và trạng thái thấp nhất có đúng cái bề rộng mà ở đó lực kéo về của lò xo và sự loe ra của sóng cân bằng nhau.

::: example ex:qho-gram (Một gam có bao nhiêu bậc?)
Một vật một gam trên một lò xo mềm dao động với $\qty{1.0}{Hz}$ và $\qty{1.0}{cm}$ về mỗi phía. Từ @tbl:qho-scales, $x_0 = \qty{1.3e-16}{m}$. Vậy
$$ \bar{n} = \tfrac12\Bigl(\frac{\qty{1.0e-2}{m}}{\qty{1.30e-16}{m}}\Bigr)^2 = 3.0 \times 10^{27} . $$
Độ tản mạn là căn của nó, $5 \times 10^{13}$ bậc. Nghe thì rất nhiều. Nhưng so với trung bình, nó chỉ là 2 phần $10^{14}$. Không dụng cụ nào đo năng lượng tốt đến thế. Vậy vật một gam ấy có một năng lượng xác định, ít ra là trong mức ai đó có thể nhận biết, mà nó vẫn dao động. Vị trí của nó cũng rõ ràng như vậy: $\Delta x = \qty{9e-17}{m}$.
:::

Đây là chỗ hai thế giới gặp nhau. Với quả bóng, "nó có năng lượng $E$" và "nó dao động" đi cùng nhau. Với một sóng, hai điều ấy loại trừ nhau. Năng lượng xác định thì không có chuyển động, còn chuyển động thì cần nhiều mức. Khi $\bar{n} = 3 \times 10^{27}$, có đủ chỗ cho cả hai.

## Nhìn thấy trong một cái bẫy

Năm 1996, một nhóm ở Boulder tạo ra những trạng thái như thế với một ion berili duy nhất [@meekhof1996]. Ion nằm trong một cái bẫy điện và dao động với khoảng $\qty{11}{MHz}$. $x_0$ của nó là $\qty{10}{nm}$. Họ làm lạnh nó đến trạng thái thấp nhất, rồi đẩy nó trong vài micrô giây bằng một lực có tần số của bẫy. Người ta đẩy một đứa trẻ trên xích đu cũng như thế, đúng lúc đúng nhịp.

Để xem kết quả, họ không nhìn vị trí của ion. Họ đo xem nó được tìm thấy ở mỗi bậc bao nhiêu lần. Các con số tuân theo @eq:qho-poisson với $\bar{n} = 3{,}1 \pm 0{,}1$. Theo @eq:qho-mean-n, ion này dao động $d = \sqrt{2\bar{n}}\,x_0 \approx \qty{25}{nm}$ về mỗi phía, và sóng của nó chỉ rộng $\qty{7}{nm}$.

## Các bề rộng khác thì phập phồng

Còn nếu lúc đầu bó sóng quá hẹp thì sao? Tâm của nó vẫn chuyển động như quả bóng, theo @eq:wfn-ehrenfest. Nhưng bề rộng của nó thì thay đổi. Một bó sóng hẹp có độ tản mạn động lượng lớn, và nó bung ra. Sau một phần tư chu kì, nó rộng nhất, rồi lò xo lại dồn nó vào. Với độ tản mạn $s$ lúc đầu, ta được
$$ (\Delta x)^2 = s^2\cos^2\omega t + \Bigl(\frac{\hbar}{2m\omega s}\Bigr)^2\sin^2\omega t . $$ {#eq:qho-breathing}
Bó sóng phập phồng như đang thở, hai lần trong mỗi chu kì. Với $s = x_0/\sqrt2$, hai thừa số đứng trước bằng nhau, và vì $\cos^2\omega t + \sin^2\omega t = 1$, bề rộng giữ nguyên. Đó chính là trạng thái kết hợp. Bạn sẽ chứng minh công thức này ở @exr:qho-breathing.

::: check chk:qho-coherent
1. Bạn dời trạng thái thấp nhất đi $d = 2\,x_0$ rồi thả ra. Tìm $\bar{n}$ và xác suất để một phép đo năng lượng vẫn cho $\frac12\hbar\omega$.
2. Vào lúc nào trong dao động, hàm sóng của một trạng thái kết hợp có bước sóng ngắn nhất ở dưới ngọn đồi của nó?
3. Năng lượng trung bình của một trạng thái kết hợp là $\hbar\omega(\bar{n} + \frac12)$. Hãy chứng tỏ rằng đó là năng lượng của quả bóng cộng với năng lượng điểm không.
:::
