---
title: Phép đổi biến và tích phân từng phần
source: content/F3-mathematical-methods-for-physics-i/03-integrals/03-itg-techniques.md
source_hash: "303ad93a"
translator: agent
reviewed_by: ""
---

Định lí cơ bản biến một tích phân thành việc tìm một nguyên hàm. Một số nguyên hàm bạn có thể đọc ngược từ một bảng đạo hàm: $x^3/3$ cho $x^2$, $-\cos x$ cho $\sin x$, $\ln x$ cho $1/x$. Phần lớn các tích phân của vật lí trước hết cần một trong hai phương pháp. Phép đổi biến đến từ quy tắc đạo hàm hàm hợp, và tích phân từng phần đến từ quy tắc đạo hàm của một tích. Mỗi phương pháp đổi một tích phân thành một tích phân khác, mà bạn hi vọng có trong bảng.

## Phép đổi biến

Quy tắc đạo hàm hàm hợp nói rằng $\frac{\mathrm{d}}{\mathrm{d}x} G(u(x)) = G'(u)\,u'(x)$. Hãy đọc nó theo chiều ngược lại. Một hàm dưới dấu tích phân có dạng $f(u(x))\,u'(x)$ có nguyên hàm $G(u(x))$, với $G' = f$. Trong cách viết bằng phần tử, $u'(x)\,\mathrm{d}x = \mathrm{d}u$, và
$$ \int_a^b f(u(x))\,u'(x)\,\mathrm{d}x = \int_{u(a)}^{u(b)} f(u)\,\mathrm{d}u . $$ {#eq:itg-substitution}
Các cận đổi theo biến: khi $x$ chạy từ $a$ đến $b$, $u$ chạy từ $u(a)$ đến $u(b)$. Trong hình ảnh các dải, một phép đổi biến kéo giãn trục ngang. Một dải có độ rộng $\mathrm{d}x$ trở thành một dải có độ rộng $\mathrm{d}u = u'(x)\,\mathrm{d}x$, và thừa số $u'$ trong hàm dưới dấu tích phân bù cho sự kéo giãn, để mỗi dải giữ nguyên diện tích của nó.

Một trường hợp hay gặp có $u = x^2$. Khi đó $\mathrm{d}u = 2x\,\mathrm{d}x$, và một hàm dưới dấu tích phân có thừa số $x$ đứng trước một hàm của $x^2$ trở nên đơn giản:
$$ \int_0^X x\,e^{-ax^2}\,\mathrm{d}x = \frac{1}{2}\int_0^{X^2} e^{-au}\,\mathrm{d}u = \frac{1}{2a}\Bigl( 1 - e^{-aX^2} \Bigr) . $$ {#eq:itg-x-gauss}
Không có thừa số $x$, phép đổi biến thất bại, và $\int e^{-ax^2}\,\mathrm{d}x$ không có công thức qua các hàm sơ cấp. @sec:itg-gaussian tìm giá trị của nó trên cả trục bằng một con đường khác.

::: example ex:itg-quarter-period (Chu kì của lò xo từ một tích phân)
Một vật khối lượng $m = \qty{0.50}{kg}$ trên một lò xo với $k = \qty{200}{N/m}$ dao động với biên độ $A$. Định luật bảo toàn năng lượng cho tốc độ của nó tại vị trí $x$: $\tfrac12 mv^2 + \tfrac12 kx^2 = \tfrac12 kA^2$, nên $v = \omega\sqrt{A^2 - x^2}$, với $\omega = \sqrt{k/m}$. Tìm thời gian để nó đi từ vị trí giữa, $x = 0$, đến biên, $x = A$.

*Phần tử.* Vật đi quãng ngắn $\mathrm{d}x$ trong thời gian $\mathrm{d}t = \mathrm{d}x/v$. Vậy thời gian là
$$ t_{1/4} = \int_0^A \frac{\mathrm{d}x}{\omega\sqrt{A^2 - x^2}} . $$
Hàm dưới dấu tích phân tăng không giới hạn tại $x = A$, nơi vật dừng lại. Diện tích dưới nó vẫn hữu hạn, như phép đổi biến cho thấy.

*Đổi biến.* Đặt $x = A\sin\theta$. Khi đó $\mathrm{d}x = A\cos\theta\,\mathrm{d}\theta$ và $\sqrt{A^2 - x^2} = A\cos\theta$. Khi $x$ chạy từ 0 đến $A$, $\theta$ chạy từ 0 đến $\pi/2$. Theo @eq:itg-substitution,
$$ t_{1/4} = \int_0^{\pi/2} \frac{A\cos\theta\,\mathrm{d}\theta}{\omega A\cos\theta} = \frac{1}{\omega}\int_0^{\pi/2} \mathrm{d}\theta = \frac{\pi}{2\omega} . $$ {#eq:itg-quarter-period}
*Số liệu.* $\omega = \sqrt{(\qty{200}{N/m})/(\qty{0.50}{kg})} = \qty{20}{rad/s}$, và $t_{1/4} = \pi/(\qty{40}{rad/s}) = \qty{0.0785}{s}$.

*Kiểm tra.* Cả chu kì bằng bốn lần thời gian đó, $T = 2\pi/\omega = \qty{0.314}{s}$, đúng chu kì của vật lí phổ thông cho một vật trên lò xo. Biên độ đã triệt tiêu: một dao động lớn đi quãng đường dài hơn với tốc độ lớn hơn, trong cùng một thời gian. Đơn vị khớp: $\mathrm{d}x/v$ tính bằng giây, và sau phép đổi biến, tích phân theo $\theta$ là một số thuần tuý còn $1/\omega$ mang đơn vị giây.
:::

::: figure fig:itg-substitution {fig=f3-03-substitution width=1}
Phép đổi biến của @ex:itg-quarter-period. (a) Hàm dưới dấu tích phân $1/v$ theo $x$, từ 0 đến $A$. Nó tăng không giới hạn tại $x = A$, và diện tích được tô là thời gian $t_{1/4}$. (b) Cùng tích phân đó theo biến $\theta$, với $x = A\sin\theta$. Hàm dưới dấu tích phân là hằng số $1/\omega$, và diện tích là một hình chữ nhật có độ rộng $\pi/2$.
:::

Một phép đổi biến tốt thường làm biến mới thành một số thuần tuý, như $\theta$ hay $x/A$. Khi đó thang đo của bài toán chuyển ra đứng trước tích phân, và tích phân còn lại là một con số mà bạn có thể tính một lần cho mọi bài toán cùng loại. Đơn vị của đáp số đứng trước nó, nơi bạn có thể kiểm tra chúng.

## Tích phân từng phần

Quy tắc đạo hàm của một tích nói rằng $(uv)' = u'v + uv'$. Lấy tích phân hai vế từ $a$ đến $b$, và chuyển một số hạng sang vế kia:
$$ \int_a^b u\,\frac{\mathrm{d}v}{\mathrm{d}x}\,\mathrm{d}x = \Bigl[ uv \Bigr]_a^b - \int_a^b v\,\frac{\mathrm{d}u}{\mathrm{d}x}\,\mathrm{d}x . $$ {#eq:itg-parts}
Phương pháp này chuyển đạo hàm từ thừa số này sang thừa số kia. Nó có ích khi một thừa số trở nên đơn giản hơn khi lấy đạo hàm, như $x$ trở thành 1, và thừa số kia có một nguyên hàm không khó hơn, như $e^x$ hay $\sin x$. @fig:itg-parts cho thấy quy tắc này như hai diện tích lấp đầy một hình chữ nhật.

::: figure fig:itg-parts {fig=f3-03-parts width=0.7}
Tích phân từng phần dưới dạng diện tích. Một đường cong chạy từ điểm $(u(a), v(a))$ đến điểm $(u(b), v(b))$. Diện tích $\int v\,\mathrm{d}u$ phía dưới đường cong và diện tích $\int u\,\mathrm{d}v$ bên trái nó cộng lại bằng hình chữ nhật lớn $u(b)v(b)$ trừ hình chữ nhật nhỏ $u(a)v(a)$.
:::

::: example ex:itg-mean-life (Thời gian sống trung bình của một hạt nhân)
Một mẫu hạt nhân phóng xạ có $N_0$ hạt nhân tại $t = 0$. Số hạt nhân còn lại tại thời điểm $t$ là $N_0 e^{-t/\tau}$, nên số hạt nhân phân rã giữa $t$ và $t + \mathrm{d}t$ là $(N_0/\tau)\,e^{-t/\tau}\,\mathrm{d}t$. Tìm thời gian sống trung bình của một hạt nhân, giá trị trung bình của $t$ trên mọi lần phân rã. Với một hạt nhân có chu kì bán rã \qty{10.0}{min}, tìm $\tau$ và thời gian sống trung bình.

*Phần tử.* Mỗi lần phân rã tại thời điểm $t$ được tính với trọng số $t$, như trong một khối tâm (@eq:itg-cm). Phần hạt nhân phân rã trong $\mathrm{d}t$ là $e^{-t/\tau}\,\mathrm{d}t/\tau$, nên thời gian sống trung bình là tích phân của $t\,e^{-t/\tau}/\tau$ trên mọi thời điểm. Trước hết dừng ở một thời điểm $T$ và sau đó cho $T$ tăng; @sec:itg-improper xét các giới hạn như vậy.

*Từng phần.* Lấy $u = t$, trở thành 1 khi lấy đạo hàm, và $\mathrm{d}v/\mathrm{d}t = e^{-t/\tau}/\tau$, nên $v = -e^{-t/\tau}$. Theo @eq:itg-parts,
$$ \int_0^T \frac{t}{\tau}\,e^{-t/\tau}\,\mathrm{d}t = \Bigl[ -t\,e^{-t/\tau} \Bigr]_0^T + \int_0^T e^{-t/\tau}\,\mathrm{d}t = -T e^{-T/\tau} + \tau\bigl( 1 - e^{-T/\tau} \bigr) . $$
Khi $T$ tăng, $e^{-T/\tau}$ giảm nhanh hơn $T$ tăng, cả hai số hạng chứa $T$ tiến tới không, và thời gian sống trung bình là $\tau$.

*Số liệu.* Một nửa số hạt nhân còn lại sau một chu kì bán rã: $e^{-t_{1/2}/\tau} = \tfrac12$, nên $\tau = t_{1/2}/\ln 2 = \qty{10.0}{min}/0{,}6931 = \qty{14.43}{min}$. Thời gian sống trung bình là \qty{14.43}{min}, dài hơn chu kì bán rã.

*Kiểm tra.* Giá trị trung bình dài hơn chu kì bán rã vì số ít hạt nhân sống qua nhiều chu kì bán rã kéo nó lên, như trong @fig:itg-decay. Đơn vị: $t/\tau$ và $\mathrm{d}t/\tau$ là các số thuần tuý trong hàm dưới dấu tích phân, nên đáp số có đơn vị thời gian, $\tau$.
:::

::: figure fig:itg-decay {fig=f3-03-decay width=0.8}
Phần hạt nhân phân rã trong một đơn vị thời gian, $e^{-t/\tau}/\tau$, theo thời gian. Một nửa số lần phân rã xảy ra trước chu kì bán rã $t_{1/2} = 0{,}693\tau$. Thời gian sống trung bình $\tau$ muộn hơn, vì cái đuôi dài của các lần phân rã muộn được tính với trọng số lớn.
:::

## Một bảng, một máy tính và một phép kiểm tra

Phần lớn các tích phân của vật lí nằm trong một danh sách ngắn. Bảng dưới đây tập hợp những tích phân mà chương này và các chương sau dùng. Mỗi dòng là một đạo hàm đọc ngược, và mỗi dòng có thể kiểm tra bằng đạo hàm của nó. Hãy cộng một hằng số vào mỗi nguyên hàm.

| Hàm dưới dấu tích phân $f(x)$ | Nguyên hàm $G(x)$ | Dùng ở đâu |
| --- | --- | --- |
| $x^n$, $n \ne -1$ | $x^{n+1}/(n+1)$ | lò xo, hình nón |
| $1/x$ | $\ln\lvert x \rvert$ | thanh của @ex:itg-rod-charge |
| $e^{ax}$ | $e^{ax}/a$ | phân rã, @sec:itg-improper |
| $x\,e^{ax}$ | $e^{ax}(x/a - 1/a^2)$ | thời gian sống trung bình |
| $\sin ax$, $\cos ax$ | $-\cos(ax)/a$, $\sin(ax)/a$ | dao động |
| $\sin^2 x$ | $x/2 - \sin(2x)/4$ | công suất trung bình |
| $1/\sqrt{a^2 - x^2}$ | $\arcsin(x/a)$ | chu kì của lò xo |
| $1/(a^2 + x^2)$ | $\arctan(x/a)/a$ | trường của một tấm tích điện |
| $x\,e^{-ax^2}$ | $-e^{-ax^2}/(2a)$ | tốc độ của các phân tử |
| $1/(x^2 + d^2)^{3/2}$ | $x/\bigl(d^2\sqrt{x^2 + d^2}\bigr)$ | trường của một đường, @sec:itg-improper |
| $\ln x$ | $x\ln x - x$ | công thức Stirling, $\ln N! \approx N\ln N - N$ |

Một chương trình đại số máy tính biết những tích phân này và nhiều tích phân khác. Trong SymPy, `integrate(x*exp(-a*x**2), x)` trả về dòng của bảng. Với một tích phân không có nguyên hàm sơ cấp, chương trình gọi tên một hàm đặc biệt: `integrate(exp(-x**2), (x, 0, 2))` trả về $\tfrac{\sqrt{\pi}}{2}\operatorname{erf}(2)$, hàm sai số của @sec:itg-gaussian. Bảng và chương trình hiếm khi sai về dấu hay về thừa số, nhưng bạn có thể sai khi chép lại. Một chương trình cũng có thể coi một chữ cái là số phức, hay là số âm, nếu bạn không nói khác đi, và khi đó nó trả lời một câu hỏi khác với câu hỏi của bạn.

Vì vậy hãy kiểm tra mọi nguyên hàm bằng đạo hàm của nó. Với trường của một đường, đạo hàm của $x(x^2 + d^2)^{-1/2}$ là $(x^2 + d^2)^{-1/2} - x^2(x^2 + d^2)^{-3/2} = d^2(x^2 + d^2)^{-3/2}$, và thừa số $1/d^2$ của bảng khử $d^2$. Sau đó kiểm tra đơn vị: nếu $x$ và $d$ là các độ dài, hàm dưới dấu tích phân có đơn vị $\mathrm{m^{-3}}$, tích phân theo $\mathrm{d}x$ có đơn vị $\mathrm{m^{-2}}$, và $x/(d^2\sqrt{x^2 + d^2})$ cũng có đơn vị $\mathrm{m^{-2}}$. Cuối cùng, kiểm tra một giới hạn mà bạn biết. Với $a$ nhỏ, nguyên hàm $e^{ax}/a$ tăng không giới hạn, nhưng tích phân từ 0 đến $X$, bằng $(e^{aX} - 1)/a$, tiến tới $X$, tích phân của 1, như phải thế.

::: check chk:itg-techniques
1. Tìm $\int_0^1 x\,e^{-x^2}\,\mathrm{d}x$ bằng phép đổi biến $u = x^2$.
2. Tìm $\int_0^\pi x\sin x\,\mathrm{d}x$ bằng tích phân từng phần. Bạn đã lấy thừa số nào làm $u$, và vì sao?
3. Kiểm tra dòng cho $\ln x$ trong bảng tích phân bằng đạo hàm của nó.
:::
