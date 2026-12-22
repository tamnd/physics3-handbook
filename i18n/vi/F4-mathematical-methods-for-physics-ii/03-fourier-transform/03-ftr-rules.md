---
title: Các quy tắc
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/03-ftr-rules.md
source_hash: "157d192c"
translator: agent
reviewed_by: ""
---

Mỗi xung mới có phải tích phân lại từ đầu không? Không cần: khi đã biết vài quy tắc, bảng biến đổi ngắn cũng dùng được cho nhiều xung. Mỗi quy tắc cho biết phổ thay đổi ra sao khi xung bị dời, bị giãn, bị lấy đạo hàm hay bị làm nhòe. Quy tắc nào cũng suy ra từ @eq:ftr-transform trong một hai dòng. Nhờ chúng, nhiều biến đổi mới quy về các biến đổi đã biết. Phương trình tuyến tính theo thời gian cũng trở thành đại số theo tần số.

## Tính tuyến tính, phép dịch và phép điều biến

Quy tắc đầu tiên đến từ chính tích phân. Phép biến đổi có tính tuyến tính: biến đổi của $af + bg$ là $a\tilde{f} + b\tilde{g}$ với mọi hằng số $a$ và $b$, vì tích phân tuyến tính.

Độ trễ làm gì với phổ? Xung bị trễ $t_0$ là $f(t - t_0)$. Với $u = t - t_0$,
$$ \int f(t - t_0)\,e^{-i\omega t}\,\mathrm{d}t = e^{-i\omega t_0}\int f(u)\,e^{-i\omega u}\,\mathrm{d}u = e^{-i\omega t_0}\,\tilde{f}(\omega) . $$ {#eq:ftr-shift}
Độ trễ giữ nguyên độ lớn của phổ. Nó quay pha của từng tần số đi góc $-\omega t_0$, góc này tăng tỉ lệ với tần số (@fig:ftr-shift). Độ lớn $|\tilde{f}|$ cho biết xung chứa những tần số nào; pha cho biết, ngoài những điều khác, xung xảy ra lúc nào.

::: figure fig:ftr-shift {fig=f4-03-shift width=1}
Độ trễ chỉ thay đổi pha. (a) Xung Gauss $e^{-t^2/2\sigma^2}$ (nét đứt) và cùng xung đó bị trễ $t_0 = 3\sigma$ (màu mực), theo $t/\sigma$. (b) Biến đổi của xung bị trễ, chia cho $\sigma\sqrt{2\pi}$, theo $\sigma\omega$: phần thực của nó (màu nhấn) dao động bên trong độ lớn $e^{-\sigma^2\omega^2/2}$ và giá trị đối của nó (nét đứt); độ lớn này là độ lớn của biến đổi của xung không bị trễ. Phần thực là $e^{-\sigma^2\omega^2/2}\cos 3\sigma\omega$, bằng không tại $\sigma\omega = \pi/6$, $\pi/2$, $5\pi/6$ và cứ thế.
:::

Làm cùng bước đó theo tần số thì được quy tắc điều biến. Xung nhân với $e^{i\omega_0 t}$ có biến đổi $\tilde{f}(\omega - \omega_0)$: toàn bộ phổ dời tới $\omega_0$. Sóng mang thực $f(t)\cos\omega_0 t$ bằng nửa $e^{i\omega_0 t}$ cộng nửa $e^{-i\omega_0 t}$, nên
$$ f(t)\cos\omega_0 t \quad\longrightarrow\quad \tfrac{1}{2}\tilde{f}(\omega - \omega_0) + \tfrac{1}{2}\tilde{f}(\omega + \omega_0) . $$ {#eq:ftr-modulation}
Âm được bật trong thời gian $\tau$ là xung chữ nhật nhân với hàm cosin. Phổ của nó là hàm sinc của xung chữ nhật, dời tới $\pm\omega_0$. Đó là dải tần quanh âm, với các không điểm đầu tiên cách âm $\pm 1/\tau$ theo tần số.

## Phép co giãn

Phát bản ghi âm nhanh gấp đôi thì mỗi nốt cao lên một quãng tám. Xung $f(at)$, với $a > 0$, là $f$ bị nén theo thời gian với thừa số $a$. Với $u = at$,
$$ \int f(at)\,e^{-i\omega t}\,\mathrm{d}t = \frac{1}{a}\int f(u)\,e^{-i(\omega/a)u}\,\mathrm{d}u = \frac{1}{a}\,\tilde{f}\Bigl(\frac{\omega}{a}\Bigr) . $$ {#eq:ftr-scaling}
Với $a < 0$ các cận đổi chỗ và thừa số thành $1/|a|$. Nén xung theo thời gian $a$ lần thì phổ giãn ra $a$ lần và thấp đi bấy nhiêu lần (@fig:ftr-scaling). Đây là sự đánh đổi của @sec:ftr-pulses ở dạng tổng quát: không dạng xung nào thoát được.

::: figure fig:ftr-scaling {fig=f4-03-scaling width=1}
Xung được phát nhanh gấp đôi. (a) Xung Gauss $f(t) = e^{-t^2/2\sigma^2}$ (màu mực) và $f(2t)$ (màu nhấn), theo $t/\sigma$. (b) Các biến đổi của chúng, chia cho $\sigma\sqrt{2\pi}$, theo $\sigma\omega$: biến đổi của $f(2t)$ là $\tfrac{1}{2}e^{-\sigma^2\omega^2/8}$, cao bằng một nửa và rộng gấp đôi. Các chấm đánh dấu nơi mỗi biến đổi đã giảm còn $e^{-1/2} = 0{,}607$ của đỉnh, tại $\sigma\omega = 1$ và $2$.
:::

## Đạo hàm

Vì sao phép biến đổi làm phương trình vi phân trở nên dễ? Lấy đạo hàm phép nghịch đảo @eq:ftr-inverse dưới dấu tích phân. Mỗi thành phần $e^{i\omega t}$ cho $i\omega\,e^{i\omega t}$, nên
$$ f'(t) \quad\longrightarrow\quad i\omega\,\tilde{f}(\omega) , \qquad f^{(n)}(t) \quad\longrightarrow\quad (i\omega)^n\,\tilde{f}(\omega) . $$ {#eq:ftr-derivative}
Theo tần số, đạo hàm trở thành phép nhân. Quy tắc đúng khi $f$ tiến về không tại $\pm\infty$ và $f'$ có biến đổi. Vì vậy phương trình tuyến tính hệ số hằng trở thành phương trình đại số. Dao động tử $m(\ddot{x} + 2\gamma\dot{x} + \omega_0^2 x) = F(t)$ của @sec:ctr-response trở thành $m(-\omega^2 + 2i\gamma\omega + \omega_0^2)\tilde{x} = \tilde{F}$, nên $\tilde{x} = \chi(\omega)\tilde{F}$, với đáp ứng @eq:ctr-oscillator-response. Quy tắc cũng đúng theo chiều ngược lại: $t f(t)$ có biến đổi $i\,\mathrm{d}\tilde{f}/\mathrm{d}\omega$ (@exr:ftr-gauss-ode).

Quy tắc đạo hàm còn giải thích đuôi của phổ. Nếu $f$ cùng $n - 1$ đạo hàm đầu tiên liên tục, còn đạo hàm cấp $n$ nhảy bậc, thì $\tilde{f}$ giảm như $1/\omega^{n + 1}$. Xung chữ nhật nhảy bậc, nên phổ của nó giảm như $1/\omega$. Xung tam giác ở phần sau có góc, nên phổ giảm như $1/\omega^2$. Hàm Gauss không có góc ở đạo hàm nào, và phổ của nó giảm nhanh hơn mọi lũy thừa (@fig:ftr-tails).

::: figure fig:ftr-tails {fig=f4-03-tails width=0.8}
Đuôi của ba phổ, trên các trục logarit, theo $\nu\tau = \omega\tau/2\pi$ từ $0{,}1$ tới $20$. Xung chữ nhật độ dài $\tau$, $|\operatorname{sinc}(\pi\nu\tau)|$ (màu mực), giảm như $1/\nu$; xung tam giác đáy $2\tau$, $\operatorname{sinc}^2(\pi\nu\tau)$ (màu nhấn), giảm như $1/\nu^2$; hàm Gauss với $\sigma = \tau/2$, $e^{-(\pi\nu\tau)^2/2}$ (nét đứt), xuống dưới $10^{-6}$ trước $\nu\tau = 1{,}7$. Mỗi phổ được chia cho giá trị của nó tại $\nu = 0$, và các chỗ trũng đi xuống tới các không điểm của hàm sinc.
:::

## Tích chập

Ảnh chụp bị nhòe, bản ghi được làm trơn, mạch điện đáp lại cú đẩy kéo dài: cả ba hình thành theo cùng cách. Tích chập của hai hàm là
$$ (f * g)(t) = \int_{-\infty}^{\infty} f(t')\,g(t - t')\,\mathrm{d}t' . $$ {#eq:ftr-convolution}
Mỗi giá trị của $f$ tại $t'$ đặt xuống bản sao của $g$, dời tới $t'$ và nhân với trọng số $f(t')$. Các bản sao này cộng lại với nhau. Sự đáp lại của hệ tuyến tính với lực đẩy có dạng này (@eq:ctr-superposition). Đó là lực đẩy $F$ bị nhòe đi bởi sự đáp lại $G$ với cú hích đơn lẻ. Phép biến đổi biến sự làm nhòe này thành phép nhân. Thay $g(t - t') = (1/2\pi)\int\tilde{g}(\omega)e^{i\omega(t - t')}\,\mathrm{d}\omega$ vào rồi lấy tích phân theo $t'$ trước, tích phân này cho $\tilde{f}(\omega)$:
$$ \widetilde{f * g}(\omega) = \tilde{f}(\omega)\,\tilde{g}(\omega) . $$ {#eq:ftr-convolution-rule}
Với dao động tử, đây lại là $\tilde{x} = \chi\tilde{F}$, vì $\chi$ là biến đổi của $G$ (@eq:ctr-chi-from-g).

Hai xung chữ nhật độ dài $\tau$ và độ cao $1$ cho thấy quy tắc hoạt động thế nào. Hãy trượt xung này qua xung kia. Phần chồng nhau tăng từ không tới $\tau$ khi độ dịch đi từ $-\tau$ tới $0$, rồi giảm về không tại $\tau$. Tích chập là tam giác đáy $2\tau$, cao $\tau$, và biến đổi của nó là bình phương của @eq:ftr-rect,
$$ \tau^2\operatorname{sinc}^2\frac{\omega\tau}{2} , $$
dương ở mọi nơi, có cùng các không điểm với hàm sinc và có đuôi giảm như $1/\omega^2$ (@fig:ftr-convolution).

::: figure fig:ftr-convolution {fig=f4-03-convolution width=1 interactive=convolution-slide}
Tích chập của hai xung chữ nhật. (a) Xung chữ nhật độ dài $\tau$ (màu mực) và bản sao bị dời $t = 0{,}4\tau$ (màu nhấn); phần chồng nhau của chúng (tô bóng) có diện tích $0{,}6\tau$. (b) Tích chập, phần chồng nhau theo độ dịch $t/\tau$: tam giác từ $-1$ tới $1$ với đỉnh $\tau$, và điểm ứng với $t = 0{,}4\tau$ (chấm). (c) Các biến đổi theo $\omega\tau/2\pi$, chia cho $\tau$ và cho $\tau^2$: hàm sinc của xung chữ nhật (màu mực), có đổi dấu, và bình phương hàm sinc của tam giác (màu nhấn), không đổi dấu. Trong hình động, thanh trượt đặt độ dịch $t$, và chấm vẽ lại tam giác khi phần chồng nhau lớn lên rồi nhỏ đi. Hình động bỏ qua phần (c), vốn không phụ thuộc độ dịch.
:::

::: example ex:ftr-running-mean (Làm trơn bằng trung bình trượt)
Bộ ghi dữ liệu thay mỗi số đọc bằng trung bình của tín hiệu trong $\tau = \qty{1.0}{ms}$ vừa qua. Phép lấy trung bình này nhân tiếng ù \qty{50}{Hz}, âm \qty{1.0}{kHz} và âm \qty{1.5}{kHz} với những thừa số nào?

*Ước lượng.* Lấy trung bình trên \qty{1}{ms} hầu như không ảnh hưởng tới tiếng ù có chu kì \qty{20}{ms}. Nhưng nó xóa sạch âm có chu kì \qty{1}{ms}, vì trung bình trên trọn một chu kì bằng không.

*Lời giải.* Trung bình trượt là tích chập của tín hiệu với $g(t) = 1/\tau$ khi $0 \le t \le \tau$, bằng không ở chỗ khác. Tích phân $\int g(t')s(t - t')\,\mathrm{d}t'$ chính là trung bình của $s$ trong khoảng $\tau$ vừa qua. Theo @eq:ftr-rect và phép dịch @eq:ftr-shift đi $\tau/2$, ta có $\tilde{g}(\omega) = e^{-i\omega\tau/2}\operatorname{sinc}(\omega\tau/2)$. Theo @eq:ftr-convolution-rule, mỗi tần số của tín hiệu được nhân với $\tilde{g}$. Độ lớn của nó nhân với $|\operatorname{sinc}(\omega\tau/2)|$, còn pha bị trễ $\tau/2$, tức điểm giữa cửa sổ. Với $\omega\tau/2 = \pi\nu\tau$ cho tần số $\nu$:
$$ \operatorname{sinc}(0.05\pi) = 0.995893 , \qquad \operatorname{sinc}(\pi) = 0 , \qquad \operatorname{sinc}(1.5\pi) = -0.212207 . $$
Tiếng ù giữ $99{,}6\,\%$ độ lớn, còn âm \qty{1.0}{kHz} bị loại bỏ. Âm \qty{1.5}{kHz} giữ $21{,}2\,\%$ độ lớn, nhưng bị đảo dấu.

*Kiểm tra.* Tại $\nu = \qty{1.5}{kHz}$ cửa sổ chứa một chu kì rưỡi. Chu kì trọn vẹn có trung bình bằng không. Nửa chu kì còn lại có trung bình bằng $2/\pi$ của đỉnh, trải trên ba nửa chu kì: $(2/\pi)/3 = 0{,}212207$.
:::

## Đồng nhất thức Parseval và phổ năng lượng

Đếm năng lượng của xung theo từng tần số thì có được cùng kết quả không? Có. Năng lượng của tín hiệu, theo nghĩa $\int|f|^2\,\mathrm{d}t$, tính được theo thời gian hoặc theo tần số. Viết $|f|^2 = f\bar{f}$, thay phép nghịch đảo @eq:ftr-inverse cho $f$, rồi lấy tích phân theo $t$ trước; tích phân này cho $\overline{\tilde{f}(\omega)}$, và
$$ \int_{-\infty}^{\infty}|f(t)|^2\,\mathrm{d}t = \frac{1}{2\pi}\int_{-\infty}^{\infty}|\tilde{f}(\omega)|^2\,\mathrm{d}\omega . $$ {#eq:ftr-parseval}
Đây là đồng nhất thức Parseval, còn gọi là định lí Plancherel (math3:N8). Hàm $|\tilde{f}(\omega)|^2/2\pi$ là phổ năng lượng: năng lượng xung mang trong mỗi dải đơn vị của $\omega$. Với điện áp trên điện trở $R$, $\int|f|^2\,\mathrm{d}t/R$ là năng lượng tính bằng jun. Phổ năng lượng cho biết năng lượng ấy chia ra giữa các tần số thế nào.

::: example ex:ftr-parseval (Năng lượng của một sự phân rã trong một dải)
Sóng $e^{-\gamma t}e^{i\omega_0 t}$, với $t \ge 0$, đi qua bộ lọc chỉ giữ các tần số có $|\omega - \omega_0| < \gamma$. Bao nhiêu phần năng lượng đi qua được? Với bộ lọc rộng gấp ba thì sao?

*Ước lượng.* Hàm Lorentz @eq:ftr-lorentzian bằng nửa đỉnh tại hai mép của dải thứ nhất, và đuôi của nó giảm chậm. Khoảng nửa năng lượng sẽ đi qua.

*Lời giải.* Theo thời gian, $\int_0^\infty e^{-2\gamma t}\,\mathrm{d}t = 1/(2\gamma)$. Theo tần số, với $u = \omega - \omega_0$ và $\int\mathrm{d}u/(\gamma^2 + u^2) = (1/\gamma)\arctan(u/\gamma)$,
$$ \frac{1}{2\pi}\int_{-\infty}^{\infty}\frac{\mathrm{d}u}{\gamma^2 + u^2} = \frac{1}{2\pi}\,\frac{\pi}{\gamma} = \frac{1}{2\gamma} , $$
cho cùng kết quả, đúng như @eq:ftr-parseval đòi hỏi. Dải $|u| < \gamma$ chứa $(1/2\pi)(2/\gamma)\arctan 1 = 1/(4\gamma)$, tức nửa năng lượng, $0{,}5$. Dải $|u| < 3\gamma$ chứa phần $(2/\pi)\arctan 3 = 0{,}795167$.

*Kiểm tra.* Khi dải mở rộng, $(2/\pi)\arctan(u/\gamma)$ tiến tới $1$, nhưng chậm. Ngay cả dải $\pm 10\gamma$ cũng chỉ cho $0{,}937$ năng lượng đi qua, vì đuôi hàm Lorentz chỉ giảm như $1/u^2$.
:::

::: figure fig:ftr-parseval {fig=f4-03-parseval width=1}
Đồng nhất thức Parseval cho sự phân rã của @ex:ftr-parseval. (a) $|f|^2 = e^{-2\gamma t}$ theo $\gamma t$; diện tích tô bóng bằng $1/(2\gamma)$. (b) Phổ năng lượng $|\tilde{f}|^2/2\pi$ theo $(\omega - \omega_0)/\gamma$, tính theo đơn vị $1/\gamma^2$; tổng diện tích lại bằng $1/(2\gamma)$, và dải $|\omega - \omega_0| < \gamma$ (tô bóng) chứa một nửa của nó.
:::

::: check chk:ftr-rules
1. Cho xung có biến đổi $\tilde{f}$. Biến đổi của cùng xung đó bị trễ \qty{2}{ms} là gì? Của xung được phát nhanh gấp đôi là gì?
2. Tìm biến đổi của $f''$ theo $\tilde{f}$.
3. Xung chữ nhật độ dài \qty{1}{ms} được lấy tích chập với chính nó. Đáy của tam giác bằng bao nhiêu, và biến đổi của nó bằng không lần đầu ở đâu?
4. Cho xung có $\int|f|^2\,\mathrm{d}t = \qty{2.0e-3}{V^2 s}$. $\int|\tilde{f}|^2\,\mathrm{d}\omega$ bằng bao nhiêu?
:::
