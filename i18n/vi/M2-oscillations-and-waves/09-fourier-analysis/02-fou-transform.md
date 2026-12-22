---
title: Từ chuỗi đến biến đổi
source: content/M2-oscillations-and-waves/09-fourier-analysis/02-fou-transform.md
source_hash: "7cf777f2"
translator: agent:e1ch03
reviewed_by: ""
---

Một tiếng vỗ tay, một tiếng tách và một tiếng trống đơn lẻ không lặp lại. Chúng không có chu kì, nên @eq:fou-series không áp dụng được cho chúng. Cách giải quyết là coi như chúng lặp lại sau một thời gian dài $T$, rồi cho $T$ tăng không giới hạn. Các vạch của phổ ngày càng gần nhau hơn, và trong giới hạn chúng lấp đầy một đường cong trơn: biến đổi Fourier.

## Một dãy xung {#sec:fou-pulse-train}

Lấy một xung $p(t)$ bằng không ở ngoài khoảng $-T/2 < t < T/2$, và lặp lại nó với chu kì $T$. Trong một chu kì, dãy xung chính là xung đó, nên @eq:fou-coefficients cho
$$ Tc_n = \int_{-T/2}^{T/2} p(t)\,e^{-i2\pi nt/T}\,\mathrm{d}t = \int_{-\infty}^{\infty} p(t)\,e^{-i2\pi f t}\,\mathrm{d}t \quad \text{tại } f = \frac{n}{T} . $$
Tích phân cuối cùng không phụ thuộc vào $T$. Nó là một hàm của tần số $f$, và các số $Tc_n$ là giá trị của hàm đó tại các tần số $n/T$, cách nhau $1/T$. @fig:fou-pulse-train cho thấy điều này với một [xung chữ nhật]{.idx} có độ rộng $t_w$. Khi $T$ tăng từ $2t_w$ đến $8t_w$, các cột đến gần nhau hơn, nhưng vẫn nằm dưới cùng một đường cong.

::: figure fig:fou-pulse-train {fig=m2-09-pulse-train width=1}
Các dãy xung chữ nhật có độ rộng $t_w$ với các chu kì $T = 2t_w$, $4t_w$ và $8t_w$ (trái), và phổ $Tc_n$ của chúng tại các tần số $n/T$ (phải), dưới đường cong nét đứt $t_w\operatorname{sinc}(ft_w)$. Hãy theo dõi các cột lấp đầy đường cong khi chu kì tăng.
:::

Khi $T$ tăng không giới hạn, dãy xung trở thành một xung duy nhất, và tổng @eq:fou-series, viết dưới dạng $\sum_n Tc_n\,e^{i2\pi nt/T}\,(1/T)$, trở thành một tích phân theo $f$ với bước $\mathrm{d}f = 1/T$.

::: definition def:fou-transform (Biến đổi Fourier)
**Biến đổi Fourier** của một tín hiệu $x(t)$ là
$$ X(f) = \int_{-\infty}^{\infty} x(t)\,e^{-i2\pi ft}\,\mathrm{d}t , $$ {#eq:fou-transform}
và tín hiệu được khôi phục từ nó bằng [biến đổi ngược]{.idx key="biến đổi Fourier!ngược"}
$$ x(t) = \int_{-\infty}^{\infty} X(f)\,e^{i2\pi ft}\,\mathrm{d}f . $$ {#eq:fou-inverse}
$X(f)$ có đơn vị bằng đơn vị của $x$ nhân với giây. Với một tín hiệu thực, $X(-f) = \overline{X(f)}$.
:::

Biến đổi viết theo $f$ không có thừa số $2\pi$ nào trước các tích phân; các sách dùng $\omega$ đặt một thừa số $1/(2\pi)$ trước một trong hai tích phân. [Đẳng thức Parseval]{.idx key="đẳng thức Parseval!cho biến đổi Fourier"} vẫn đúng cho biến đổi, khi một tổng theo $n$ trở thành một tích phân theo $f$ [@bracewell2000]:
$$ \int_{-\infty}^{\infty} \lvert x(t)\rvert^2\,\mathrm{d}t = \int_{-\infty}^{\infty} \lvert X(f)\rvert^2\,\mathrm{d}f . $$ {#eq:fou-plancherel}
Vậy $\lvert X(f)\rvert^2$ là năng lượng của tín hiệu trên một đơn vị tần số. Đồ thị của nó là [phổ công suất]{.idx}, hay nói chính xác hơn là phổ năng lượng, của xung.

Với xung chữ nhật có độ cao 1 từ $-t_w/2$ đến $t_w/2$,
$$ X(f) = \int_{-t_w/2}^{t_w/2} e^{-i2\pi ft}\,\mathrm{d}t = \frac{\sin\pi ft_w}{\pi f} = t_w\operatorname{sinc}(ft_w) , \qquad \operatorname{sinc}u = \frac{\sin\pi u}{\pi u} . $$ {#eq:fou-rect}
Biến đổi có giá trị $t_w$, bằng diện tích của xung, tại $f = 0$, và có các điểm không đầu tiên tại $f = \pm 1/t_w$. Một xung ngắn có biến đổi rộng. Đây là gợi ý đầu tiên về @sec:fou-uncertainty.

## Hàm Gauss {#sec:fou-gaussian}

Có một xung có cùng hình dạng với biến đổi của nó. Lấy hàm Gauss
$$ x(t) = e^{-\pi t^2/t_0^2} , $$
với một thời gian $t_0$ quyết định độ rộng của nó. Diện tích của nó là $t_0$, vì $\int e^{-\pi u^2}\,\mathrm{d}u = 1$ (math3:N8).

::: derivation der:fou-gaussian (Biến đổi của một hàm Gauss)
Lấy đạo hàm của @eq:fou-transform theo $f$:
$$ X'(f) = \int_{-\infty}^{\infty} (-i2\pi t)\,e^{-\pi t^2/t_0^2}\,e^{-i2\pi ft}\,\mathrm{d}t . $$
Thừa số $t\,e^{-\pi t^2/t_0^2}$ bằng $-(t_0^2/2\pi)$ nhân với đạo hàm của $e^{-\pi t^2/t_0^2}$. Lấy tích phân từng phần; các số hạng biên bằng không, và đạo hàm của $e^{-i2\pi ft}$ bằng $-i2\pi f$ nhân với chính nó. Vậy
$$ X'(f) = i t_0^2 \int_{-\infty}^{\infty} \frac{\mathrm{d}}{\mathrm{d}t}\left(e^{-\pi t^2/t_0^2}\right) e^{-i2\pi ft}\,\mathrm{d}t = i t_0^2 \cdot i2\pi f\,X(f) = -2\pi t_0^2 f\,X(f) . $$
Nghiệm của phương trình này là $X(f) = X(0)\,e^{-\pi t_0^2f^2}$, và $X(0)$ là diện tích $t_0$:
$$ e^{-\pi t^2/t_0^2} \quad \longrightarrow \quad X(f) = t_0\,e^{-\pi t_0^2 f^2} . $$ {#eq:fou-gaussian}
:::

Biến đổi lại là một hàm Gauss. Theo thời gian, nó giảm còn $e^{-\pi} = 0{,}043$ giá trị đỉnh tại $t = t_0$; theo tần số, nó giảm còn cùng tỉ lệ đó tại $f = 1/t_0$. Một xung có $t_0 = \qty{2}{ms}$ có biến đổi trải tới $\qty{500}{Hz}$; một xung có $t_0 = \qty{6}{ms}$ chỉ trải tới $\qty{167}{Hz}$, với đỉnh cao gấp ba. @fig:fou-gaussian vẽ cả hai. Tích của hai độ rộng, $t_0 \times 1/t_0$, bằng 1 với mọi hàm Gauss.

::: figure fig:fou-gaussian {fig=m2-09-gaussian width=1}
(a) Hai xung Gauss có độ cao 1, với $t_0 = \qty{2}{ms}$ và $\qty{6}{ms}$. (b) Các biến đổi $X(f)$ của chúng. Hãy so sánh xem xung nào rộng hơn theo thời gian và biến đổi nào rộng hơn theo tần số.
:::

## Một nốt tắt dần {#sec:fou-decaying-note}

Một dây được gõ, một cái chuông hay một [âm thoa]{.idx} ngân ở tần số riêng $f_0$ của nó rồi tắt dần. Chương 2 đã tìm ra chuyển động @eq:dmp-underdamped. Khi sự tắt dần nhỏ, $\omega_\mathrm{d}$ gần bằng $\omega_0$, và ta lấy nốt là
$$ x(t) = e^{-\gamma t/2}\cos 2\pi f_0 t \quad (t \ge 0) , $$
và $x = 0$ trước cú gõ. Biên độ giảm theo $e^{-\gamma t/2}$ và năng lượng giảm theo $e^{-\gamma t} = e^{-t/\tau}$, với $\tau = 1/\gamma$ ở @eq:dmp-tau.

::: derivation der:fou-lorentzian (Phổ của một nốt tắt dần)
Viết hàm côsin thành $\tfrac12(e^{i2\pi f_0t} + e^{-i2\pi f_0t})$. Biến đổi của nửa thứ nhất là
$$ \frac12\int_0^{\infty} e^{(-\gamma/2 + i2\pi(f_0 - f))t}\,\mathrm{d}t = \frac{1/2}{\gamma/2 + i2\pi(f - f_0)} , $$
vì hàm mũ tiến tới không khi $t$ tăng. Nửa thứ hai cho cùng kết quả với $f_0$ được thay bằng $-f_0$. Gần $f = f_0$, nửa thứ hai có độ lớn khoảng $1/(8\pi if_0)$, trong khi nửa thứ nhất đạt tới $1/\gamma$. Khi $Q = 2\pi f_0/\gamma$ lớn, nửa thứ hai nhỏ, và
$$ \frac{\lvert X(f)\rvert^2}{\lvert X(f_0)\rvert^2} = \frac{(\gamma/2)^2}{(\gamma/2)^2 + 4\pi^2(f - f_0)^2} . $$ {#eq:fou-note-spectrum}
:::

Với $\omega - \omega_0 = 2\pi(f - f_0)$, @eq:fou-note-spectrum chính là đường Lorentz @eq:rsn-lorentzian của Chương 3. Một dao động tử bị gõ sẽ ngân lên, và phổ của tiếng ngân chính là đường cộng hưởng của nó. Phổ công suất giảm còn một nửa giá trị đỉnh tại $2\pi\lvert f - f_0\rvert = \gamma/2$, nên [độ rộng toàn phần ở nửa độ cao]{.idx} của nó là
$$ \frac{\gamma}{2\pi} = \frac{1}{2\pi\tau} = \frac{f_0}{Q} . $$ {#eq:fou-note-width}
Đây là $\Delta\omega/2\pi$ của @eq:rsn-width, nay được đọc từ một nốt tắt dần thay vì từ một lực cưỡng bức. Có hai điều cần lưu ý về cách dùng từ. Độ rộng ở đây là độ rộng của phổ công suất $\lvert X\rvert^2$, không phải của $\lvert X\rvert$, vốn rộng hơn $\sqrt{3}$ lần. Và thời gian trong @eq:fou-note-width là thời gian tắt dần $\tau$ của năng lượng. Biên độ cần $2\tau$ để giảm đi $e$ lần. Tính theo thời gian đó, độ rộng là $1/(\pi \cdot 2\tau)$, và @eq:dmp-q trở thành $Q = \omega_0\tau = \pi f_0 \cdot 2\tau$.

@fig:fou-lorentzian vẽ hai nốt ở $\qty{100}{Hz}$, một nốt với $\gamma = \qty{4}{s^{-1}}$ và một nốt với $\gamma = \qty{12}{s^{-1}}$. Nốt tắt nhanh gấp ba có vạch rộng gấp ba: $\qty{1.91}{Hz}$ so với $\qty{0.64}{Hz}$. Các chấm là phổ công suất mà chương trình của @sim:fou-fourier tìm được từ các mẫu của nốt tắt chậm hơn; chúng nằm trên đường Lorentz.

::: figure fig:fou-lorentzian {fig=m2-09-lorentzian width=1}
Hai nốt ở $f_0 = \qty{100}{Hz}$ tắt dần với tốc độ khác nhau. (a) Các dải nằm giữa các đường bao của hai nốt. (b) Phổ công suất của chúng, mỗi phổ được chia cho giá trị đỉnh của nó, với độ rộng toàn phần ở nửa độ cao được đánh dấu. Các chấm được tính bằng chương trình của @sim:fou-fourier cho nốt tắt chậm hơn. Hãy so sánh thời gian tắt dần ở (a) với độ rộng ở (b).
:::

::: example ex:fou-string-line (Độ rộng vạch của một dây đàn guitar)
Dây G buông ở @ex:dmp-guitar phát âm ở $f_0 = \qty{196}{Hz}$ với $Q = 1000$. Tìm độ rộng vạch của nó trong một phổ, và so sánh với khoảng cách $\qty{11.7}{Hz}$ tới nốt kế tiếp, $\mathrm{G}\sharp$.

Theo @eq:fou-note-width, độ rộng là $f_0/Q = \qty{196}{Hz}/1000 = \qty{0.196}{Hz}$. Kiểm tra lại từ sự tắt dần: $\tau = Q/\omega_0 = 1000/(2\pi \times \qty{196}{Hz}) = \qty{0.812}{s}$, và $1/(2\pi\tau) = 1/(2\pi \times \qty{0.812}{s}) = \qty{0.196}{Hz}$. Vạch hẹp hơn khoảng cách nửa cung 60 lần, nên độ cao của nốt sắc nét. Để thấy một vạch hẹp như vậy, phải tính phổ trên vài giây của nốt, gần bằng thời gian nốt kéo dài; @sec:fou-dft làm rõ điều này.
:::

::: check chk:fou-transform
1. Một xung chữ nhật dài $\qty{2}{ms}$. Biến đổi của nó bằng không tại những tần số nào?
2. Biến đổi của một xung Gauss giảm còn $0{,}043$ giá trị đỉnh tại $\qty{250}{Hz}$. $t_0$ của xung bằng bao nhiêu?
3. Một âm thoa ở $\qty{440}{Hz}$ ngân rất lâu, với biên độ giảm đi $e$ lần trong $\qty{8.0}{s}$. Tìm độ rộng vạch của nó và $Q$ của nó.
:::
