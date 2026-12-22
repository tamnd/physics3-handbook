---
title: Cú đẩy không có bề dài
source: content/F4-mathematical-methods-for-physics-ii/04-delta/01-dlt-impulse.md
source_hash: "ab09dbf8"
translator: agent
reviewed_by: ""
---

Hình dạng của cú đẩy ngắn quan trọng đến đâu? Gậy đánh vào bóng, búa nện vào đinh, bút chì gõ vào ly. Trong mỗi trường hợp, lực tăng rồi giảm trong khoảng thời gian ngắn hơn nhiều so với mọi thứ ta quan sát sau đó. Chuyển động sau cú đẩy chỉ phụ thuộc vào một con số của lực, và mục này tìm xem đó là con số nào. Câu trả lời dẫn tới xung hẹp hơn mọi xung thật nhưng có cùng diện tích: hàm delta Dirac.

## Xung lượng

Lực $F(t)$ tác dụng lên vật từ thời điểm $t_1$ đến thời điểm $t_2$. Theo định luật 2 Newton, động lượng thay đổi một lượng
$$ \Delta p = \int_{t_1}^{t_2} F(t)\,\mathrm{d}t = J , $$ {#eq:dlt-impulse}
gọi là xung lượng của lực (M1, Chương 5). Tích phân này là diện tích dưới đường $F$ theo $t$. Nhiều lực có chung diện tích ấy, dù yếu mà lâu hay mạnh mà ngắn, dù là hình chữ nhật, tam giác hay nửa hình sin. Lực nào cũng làm động lượng thay đổi cùng một lượng $J$.

Trong lúc cú đẩy ngắn tác dụng, vật hầu như không dịch chuyển. Nếu cú đẩy kéo dài $\tau$ và để lại tốc độ $\Delta v$ thì trong lúc đẩy, vật đi được nhiều nhất cỡ $\Delta v\,\tau$. Với bút chì rời ly ở tốc độ \qty{1}{m/s} sau \qty{1}{ms}, quãng đó là \qty{1}{mm}. Vậy trong cú đẩy ngắn, vị trí đứng yên còn động lượng nhảy một lượng $J$. Sau đó vật chuyển động dưới tác dụng của các lực khác, xuất phát từ động lượng mới. Hình dạng của cú đẩy đã biến mất, chỉ còn diện tích là quan trọng.

::: example ex:dlt-tap (Lực của cú gõ)
Đầu tẩy cao su của chiếc bút chì \qty{5.0}{g} đập vào ly với tốc độ \qty{1.0}{m/s} và bật lại với tốc độ \qty{1.0}{m/s}. Va chạm kéo dài \qty{1.0}{ms}. Tìm xung lượng lên ly và lực trung bình. Tìm lực cực đại khi lực có dạng hình chữ nhật, nửa hình sin và hình tam giác.

*Ước lượng.* Động lượng của bút đổi chiều, nên xung lượng vào khoảng hai lần $\qty{5}{g} \times \qty{1}{m/s}$, tức \qty{0.01}{N s}. Trải trên \qty{1}{ms}, đó là lực cỡ \qty{10}{N}, bằng trọng lượng của một lít nước.

*Lời giải.* Động lượng của bút đổi từ $mv$ thành $-mv$, nên ly truyền cho bút xung lượng $-2mv$. Theo định luật 3 Newton, ly nhận
$$ J = 2mv = 2 \times \qty{5.0e-3}{kg} \times \qty{1.0}{m/s} = \qty{0.010}{N s} . $$
Lực trung bình trong $\tau = \qty{1.0}{ms}$ là $J/\tau = \qty{10}{N}$. Hình chữ nhật có độ cao bằng giá trị trung bình, \qty{10}{N}. Nửa hình sin $F_0\sin(\pi t/\tau)$ với $0 < t < \tau$ có diện tích $2F_0\tau/\pi$, nên $F_0 = \pi J/2\tau = \qty{15.708}{N}$. Hình tam giác có diện tích $F_0\tau/2$, nên $F_0 = 2J/\tau = \qty{20}{N}$.

*Kiểm tra.* Ba hình có cùng diện tích \qty{0.010}{N s}, và hình nào càng hẹp ở đỉnh thì đỉnh càng cao. Đầu chì của cùng chiếc bút chạm ly trong \qty{0.10}{ms}, nên cần lực lớn gấp mười để có cùng xung lượng. Khi đó đỉnh của nửa hình sin là \qty{157}{N}, như trong @fig:dlt-opening.
:::

::: figure fig:dlt-tap-shapes {fig=f4-04-tap-shapes width=0.8}
Ba mô hình lực của cú gõ trong @ex:dlt-tap theo thời gian, mỗi mô hình có xung lượng \qty{0.010}{N s} trong \qty{1.0}{ms}. Đó là hình chữ nhật \qty{10}{N} (màu mực), nửa hình sin có đỉnh \qty{15.7}{N} (màu nhấn) và hình tam giác có đỉnh \qty{20}{N} (nét đứt). Ba diện tích bằng nhau.
:::

## Các xung hẹp có diện tích cố định

Có thể làm cú đẩy ngắn mãi mà vẫn giữ diện tích không? Lấy xung có diện tích $1$, ép nó theo thời gian bởi một thừa số và nâng nó lên cũng bởi thừa số đó. Diện tích vẫn là $1$, bề rộng co lại còn đỉnh cao lên. Ba họ xung như thế là
$$ \delta_\varepsilon(x) = \frac{1}{\varepsilon\sqrt{2\pi}}\,e^{-x^2/2\varepsilon^2} , \qquad \frac{1}{\varepsilon}\ \text{với}\ |x| < \frac{\varepsilon}{2} , \qquad \frac{\varepsilon/\pi}{x^2 + \varepsilon^2} , $$ {#eq:dlt-families}
tức hàm Gauss, hình chữ nhật và hàm Lorentz, mỗi họ có diện tích $1$ với mọi bề rộng $\varepsilon$. Khi $\varepsilon$ co lại, họ nào cũng cao hơn và hẹp hơn (@fig:dlt-narrow-pulses). Tại mỗi $x \ne 0$ cố định, họ nào cũng giảm về không, còn tại $x = 0$ họ nào cũng tăng không giới hạn.

::: figure fig:dlt-narrow-pulses {fig=f4-04-narrow-pulses width=1 interactive=narrow-pulses}
Các xung hẹp có diện tích cố định. (a) Hàm Gauss $\delta_\varepsilon$ của @eq:dlt-families với $\varepsilon = 1$, $0{,}5$, $0{,}25$ và $0{,}125$, có các đỉnh $0{,}399$, $0{,}798$, $1{,}596$ và $3{,}192$. (b) Diện tích tích lũy của chúng từ $-\infty$ đến $x$: mỗi đường tăng từ $0$ đến $1$, và xung càng hẹp thì đường tăng càng dốc. Trong hình động, thanh trượt đặt $\varepsilon$, và xung càng hẹp thì tích phân với $\cos x$ càng gần $\cos 0 = 1$.
:::

Giới hạn này không phải là hàm số: không hàm nào bằng không ở mọi nơi trừ một điểm mà vẫn có diện tích $1$. Cái mà họ xung có là giới hạn của tích phân với mọi hàm trơn $f$. Trên bề rộng của xung hẹp, $f$ hầu như không đổi, nên
$$ \int_{-\infty}^{\infty} f(x)\,\delta_\varepsilon(x)\,\mathrm{d}x \approx f(0)\int_{-\infty}^{\infty}\delta_\varepsilon(x)\,\mathrm{d}x = f(0) , $$
và sai số tiến về không cùng với $\varepsilon$. Hàm delta Dirac $\delta(x)$ là tên của giới hạn này. Trong tích phân, người ta viết nó như thể nó là hàm số, với quy tắc
$$ \int_{-\infty}^{\infty} f(x)\,\delta(x - a)\,\mathrm{d}x = f(a) $$ {#eq:dlt-sift}
cho mọi $f$ liên tục tại $a$. Đây là quy tắc chọn lọc: hàm delta nhặt ra giá trị của $f$ tại đúng điểm nó nằm (@fig:dlt-sifting). Với $f = 1$ quy tắc cho diện tích $1$. @sec:dlt-distributions sẽ nói hàm delta là loại đối tượng gì.

::: example ex:dlt-sift-three (Ba xung, một giới hạn)
Tính $\int\cos x\,\delta_\varepsilon(x)\,\mathrm{d}x$ cho ba họ của @eq:dlt-families, với $\varepsilon = 0{,}3$ và $\varepsilon = 0{,}1$. Họ nào gần giới hạn $\cos 0 = 1$ nhất?

*Ước lượng.* Gần $0$ thì $\cos x \approx 1 - x^2/2$, nên mỗi tích phân bằng $1$ trừ nửa giá trị trung bình của $x^2$ dưới xung. Xung có $x^2$ trải rộng nhất sẽ xa $1$ nhất.

*Lời giải.* Với hàm Gauss, biến đổi @eq:ftr-gaussian tại $\omega = 1$ cho $\int\cos x\,e^{-x^2/2\varepsilon^2}\,\mathrm{d}x = \varepsilon\sqrt{2\pi}\,e^{-\varepsilon^2/2}$, nên tích phân bằng $e^{-\varepsilon^2/2}$: $0{,}955997$ với $\varepsilon = 0{,}3$ và $0{,}995012$ với $\varepsilon = 0{,}1$. Với hình chữ nhật, $(1/\varepsilon)\int_{-\varepsilon/2}^{\varepsilon/2}\cos x\,\mathrm{d}x = \sin(\varepsilon/2)/(\varepsilon/2)$: $0{,}996254$ và $0{,}999583$. Với hàm Lorentz, thặng dư tại $x = i\varepsilon$ trong @eq:ctr-cos-integral cho $e^{-\varepsilon}$: $0{,}740818$ và $0{,}904837$.

*Kiểm tra.* Cả ba đều tiến về $1$. Hình chữ nhật gần nhất, vì trung bình của $x^2$ dưới nó là $\varepsilon^2/12$, so với $\varepsilon^2$ của hàm Gauss. Hàm Lorentz tụt xa phía sau: đuôi của nó chỉ giảm như $1/x^2$, nên sai số co lại như $\varepsilon$ chứ không như $\varepsilon^2$.
:::

::: figure fig:dlt-sifting {fig=f4-04-sifting width=1}
Quy tắc chọn lọc như một diện tích. (a) Hàm $f(x) = \cos x$ (màu mực), với giá trị $f(1) = \cos 1 = 0{,}5403$ (chấm), và xung Gauss $\delta_\varepsilon(x - 1)$ với $\varepsilon = 0{,}3$ (màu nhấn). (b) Tích của chúng, có diện tích (tô bóng) $0{,}5165$, gần $f(1)$. Với $\varepsilon = 0{,}1$ diện tích là $0{,}5376$.
:::

## Đơn vị của hàm delta

Hàm $\delta(x)$ có đơn vị gì? Quy tắc chọn lọc với $f = 1$ nói rằng $\int\delta(x)\,\mathrm{d}x = 1$, một số thuần túy. Vậy $\delta(x)$ có đơn vị của $1/x$. Hàm delta theo thời gian, $\delta(t)$, có đơn vị \unit{s^{-1}}. Hàm delta theo vị trí, $\delta(x)$, có đơn vị \unit{m^{-1}}. Các xung hẹp cũng khớp với điều này, vì mỗi xung có độ cao $1/\varepsilon$ theo đơn vị của $1/x$.

Vậy lực của cú hích có xung lượng $J$ tại thời điểm $t_0$ là
$$ F(t) = J\,\delta(t - t_0) , $$ {#eq:dlt-kick}
tính bằng \unit{N s} nhân \unit{s^{-1}}, tức \unit{N}. Tích phân của nó trên mọi khoảng thời gian chứa $t_0$ bằng $J$. Viết cú đẩy ngắn theo cách này giữ lại xung lượng, thứ quyết định chuyển động sau đó, và bỏ đi hình dạng, thứ không quyết định. @sec:dlt-fourier sẽ nói khi nào cú đẩy đủ ngắn để làm vậy, và câu trả lời tùy vào các tần số của vật bị đẩy.

::: check chk:dlt-impulse
1. Cú đẩy \qty{40}{N} trong \qty{0.05}{s} và cú đẩy \qty{2000}{N} trong \qty{1}{ms} tác dụng lên cùng một vật đang đứng yên. Cú nào để lại cho vật động lượng lớn hơn?
2. Tính $\int_{-\infty}^{\infty}(x^2 + 3)\,\delta(x - 2)\,\mathrm{d}x$ và $\int_{0}^{5}e^{x}\,\delta(x + 1)\,\mathrm{d}x$.
3. Điện tích $q$ nằm tại $x = a$ trên một đường thẳng. $q\,\delta(x - a)$ có đơn vị gì, và nó mô tả điều gì?
:::
