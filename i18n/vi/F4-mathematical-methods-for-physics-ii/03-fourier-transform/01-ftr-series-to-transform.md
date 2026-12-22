---
title: Từ chuỗi đến biến đổi
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/01-ftr-series-to-transform.md
source_hash: "9d1b8493"
translator: agent
reviewed_by: ""
---

Một tín hiệu tuần hoàn là một tổng các họa âm, mỗi vạch ở một bội nguyên của tần số của nó. Một xung đơn lẻ, một tiếng vỗ tay hay một tia chớp, không có chu kì. Mục này xem xung như giới hạn của một đoàn xung tuần hoàn có chu kì tăng không giới hạn. Các vạch của đoàn xung dồn sát lại khi chu kì tăng, và ở giới hạn chúng hòa thành một hàm trơn duy nhất của tần số, biến đổi của xung.

## Các vạch của một đoàn xung

F3, Chương 14 đã viết một tín hiệu có chu kì $T$ thành một chuỗi các hàm mũ phức,
$$ f(t) = \sum_{n = -\infty}^{\infty} c_n\,e^{i\omega_n t} , \qquad \omega_n = \frac{2\pi n}{T} , $$ {#eq:ftr-series}
với các hệ số
$$ c_n = \frac{1}{T}\int_{-T/2}^{T/2} f(t)\,e^{-i\omega_n t}\,\mathrm{d}t . $$ {#eq:ftr-coefficients}
Các vạch nằm tại các tần số góc $\omega_n$, với khoảng cách $2\pi/T$ giữa hai vạch kề nhau. Với một tín hiệu thực, $c_{-n}$ là liên hợp phức của $c_n$, và mỗi cặp $c_n e^{i\omega_n t} + c_{-n}e^{-i\omega_n t}$ là một hàm cosin thực có tần số $\omega_n$.

Bây giờ lấy một xung $p(t)$ bằng không bên ngoài $|t| < \tau/2$, và lặp lại nó sau mỗi khoảng $T$, với $T > \tau$. Trên một chu kì, từ $-T/2$ tới $T/2$, đoàn xung chính là xung, và xung bằng không bên ngoài chu kì đó. Vậy tích phân của @eq:ftr-coefficients có thể lấy trên mọi $t$:
$$ T c_n = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega_n t}\,\mathrm{d}t = \tilde{p}(\omega_n) , \qquad \tilde{p}(\omega) = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega t}\,\mathrm{d}t . $$ {#eq:ftr-lines}
Hàm $\tilde{p}(\omega)$ thuộc về xung và không thuộc về gì khác; chu kì $T$ không có mặt trong nó. Đoàn xung chỉ quyết định nơi $\tilde{p}$ được lấy mẫu: tại các điểm $\omega_n$, cách nhau $2\pi/T$. Một chu kì dài hơn đặt các mẫu gần nhau hơn và làm mỗi vạch nhỏ đi, như $1/T$, nhưng $T c_n$ tại một tần số cho trước vẫn giữ nguyên.

::: example ex:ftr-pulse-train (Các vạch của một đoàn xung)
Một máy phát xung cho các xung chữ nhật có độ cao $1$ và độ dài $\tau = \qty{1.0}{ms}$, cứ mỗi $T = \qty{4.0}{ms}$ một xung. Tìm các tần số và độ lớn của năm vạch đầu tiên từ $c_0$ tới $c_4$, và cho biết điều gì thay đổi khi chu kì tăng gấp đôi.

*Ước lượng.* Tín hiệu bật trong một phần tư thời gian, nên trung bình của nó, $c_0$, bằng $0{,}25$. Các vạch nằm tại các bội của $1/T = \qty{250}{Hz}$.

*Lời giải.* Với xung chữ nhật, @eq:ftr-lines cho
$$ \tilde{p}(\omega) = \int_{-\tau/2}^{\tau/2} e^{-i\omega t}\,\mathrm{d}t = \frac{e^{-i\omega\tau/2} - e^{i\omega\tau/2}}{-i\omega} = \frac{2\sin(\omega\tau/2)}{\omega} , $$
và $c_n = \tilde{p}(\omega_n)/T$. Tại $\omega_n = 2\pi n/T$, $\omega_n\tau/2 = n\pi\tau/T = n\pi/4$, nên
$$ c_n = \frac{\tau}{T}\,\frac{\sin(n\pi/4)}{n\pi/4} . $$
Các vạch nằm tại $0$, \qty{250}{Hz}, \qty{500}{Hz}, \qty{750}{Hz} và \qty{1000}{Hz}, với $c_0 = 0{,}25$, $c_1 = 0{,}225079$, $c_2 = 0{,}159155$, $c_3 = 0{,}075026$ và $c_4 = 0$. Tại \qty{1000}{Hz} vạch bị khuyết: một số nguyên chu kì của họa âm đó vừa khít trong xung, và tích phân của nó trên xung bằng không. Với $T = \qty{8.0}{ms}$ các vạch nằm tại các bội của \qty{125}{Hz}, mỗi vạch cao bằng một nửa, và $c_2$ của đoàn xung mới, tại \qty{250}{Hz}, bằng $0{,}112540$, một nửa của $c_1$ cũ.

*Kiểm tra.* $T c_n$ tại \qty{250}{Hz} bằng $\qty{4.0}{ms} \times 0{,}225079 = \qty{0.900}{ms}$ với đoàn xung thứ nhất và $\qty{8.0}{ms} \times 0{,}112540 = \qty{0.900}{ms}$ với đoàn xung thứ hai: cùng một mẫu của $\tilde{p}$.
:::

## Các vạch hòa vào nhau

Đưa @eq:ftr-lines trở lại chuỗi @eq:ftr-series. Với $1/T = (2\pi/T)/2\pi$, và khoảng cách giữa các vạch $2\pi/T$,
$$ f(t) = \sum_{n} \frac{1}{T}\,\tilde{p}(\omega_n)\,e^{i\omega_n t} = \frac{1}{2\pi}\sum_{n}\tilde{p}(\omega_n)\,e^{i\omega_n t}\,\frac{2\pi}{T} . $$
Tổng cuối cùng là một tổng các giá trị của $\tilde{p}(\omega)e^{i\omega t}$ tại các điểm cách nhau $2\pi/T$, mỗi giá trị nhân với khoảng cách: tổng định nghĩa một tích phân. Khi $T$ tăng, xung tiếp theo của đoàn xung lùi ra vô cùng, đoàn xung trở thành xung đơn lẻ, và tổng trở thành tích phân trên mọi $\omega$ (@fig:ftr-series-transform).

::: figure fig:ftr-series-transform {fig=f4-03-series-transform width=1 interactive=series-to-transform}
Từ các vạch đến một biến đổi. Một xung chữ nhật độ dài $\tau$ lặp lại với chu kì (a) $T = 2\tau$, (b) $T = 4\tau$ và (c) $T = 8\tau$: phía trên, đoàn xung; phía dưới, các vạch $Tc_n$ (các vạch đứng) theo tần số $\omega_n\tau/2\pi$, và biến đổi $\tilde{p}(\omega)$ của xung đơn lẻ (nét đứt), chia cho $\tau$. Mỗi lần chu kì tăng gấp đôi, các vạch gần nhau gấp đôi, và đỉnh của chúng vẫn nằm trên cùng một đường cong. Trong hình động, thanh trượt đặt chu kì.
:::

Vậy một xung là một tổng, trên một continuum các tần số, của các hàm mũ $e^{i\omega t}$, với trọng số $\tilde{p}(\omega)\,\mathrm{d}\omega/2\pi$ cho dải $\mathrm{d}\omega$. Hàm trọng số $\tilde{p}$ là phổ của xung. Độ lớn $|\tilde{p}(\omega)|$ của nó cho biết xung chứa bao nhiêu của mỗi tần số, và góc của nó cho biết pha của phần đó.

## Phép biến đổi và nghịch đảo của nó

Với một hàm $f(t)$ của thời gian, biến đổi Fourier và nghịch đảo của nó trong cuốn sách này là
$$ \tilde{f}(\omega) = \int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,\mathrm{d}t , $$ {#eq:ftr-transform}
$$ f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega t}\,\mathrm{d}\omega . $$ {#eq:ftr-inverse}
Biến đổi có đơn vị của $f$ nhân với giây: một xung điện áp có biến đổi tính bằng vôn giây, một mật độ trên một đơn vị tần số góc. Với một hàm của vị trí $x$, biến là số sóng $k$, tính bằng radian trên mét, và $\tilde{f}(k) = \int f(x)\,e^{-ikx}\,\mathrm{d}x$, với nghịch đảo $f(x) = (1/2\pi)\int\tilde{f}(k)\,e^{ikx}\,\mathrm{d}k$.

Biến đổi tồn tại khi $\int|f|\,\mathrm{d}t$ hữu hạn, và khi đó $\tilde{f}$ là một hàm liên tục tiến về không khi $|\omega|$ lớn (math3:N8). Phép nghịch đảo trả lại $f$ tại mỗi $t$ mà $f$ liên tục; tại một bước nhảy, như mép của một xung chữ nhật, nó cho trung bình của các giá trị ở hai bên, như chuỗi Fourier của F3, Chương 14.

Với một tín hiệu thực, liên hợp phức của @eq:ftr-transform là biến đổi tại $-\omega$:
$$ \tilde{f}(-\omega) = \overline{\tilde{f}(\omega)} \quad \text{for a real } f . $$ {#eq:ftr-real}
Vậy $|\tilde{f}|$ là hàm chẵn, và các tần số âm không mang thông tin mới. Dù vậy chúng vẫn cần thiết: một hàm cosin thực là tổng của $e^{i\omega_0 t}$ và $e^{-i\omega_0 t}$, và biến đổi của nó có một phần tại $+\omega_0$ và một phần tại $-\omega_0$. Bản thân biến đổi chỉ là số thực khi $f$ cũng là hàm chẵn, như xung chữ nhật có tâm tại $t = 0$.

## Các quy ước

Dấu của số mũ và vị trí của $2\pi$ khác nhau từ sách này sang sách khác. Cuốn sách này viết một dao động là $\operatorname{Re}(\tilde{x}\,e^{i\omega t})$, như F3, M2 và E1, và phép biến đổi @eq:ftr-transform giữ dấu đó: phần của $f$ tại tần số $\omega$ là một bội của $e^{+i\omega t}$. Bảng cho thấy các dạng khác mà bạn sẽ gặp.

| Ở đâu | Biến đổi | Nghịch đảo |
| --- | --- | --- |
| cuốn sách này, theo thời gian | $\int f\,e^{-i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$ |
| cuốn sách này, theo không gian | $\int f\,e^{-ikx}\,\mathrm{d}x$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{ikx}\,\mathrm{d}k$ |
| với tần số $\nu$ | $\int f\,e^{-2\pi i\nu t}\,\mathrm{d}t$ | $\int\tilde{f}\,e^{2\pi i\nu t}\,\mathrm{d}\nu$ |
| cơ học lượng tử, theo thời gian | $\int f\,e^{+i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{-i\omega t}\,\mathrm{d}\omega$ |

Dạng với $\nu$ không đặt $2\pi$ trước tích phân nào, và biến đổi của nó tại $\nu$ là biến đổi của cuốn sách này tại $\omega = 2\pi\nu$. Cơ học lượng tử, trong Q2, viết một sóng là $e^{i(kx - \omega t)}$: cùng dấu với cuốn sách này theo không gian, ngược dấu theo thời gian. Biến đổi theo thời gian của nó là biến đổi của cuốn sách này tại $-\omega$, mà với một tín hiệu thực là liên hợp phức theo @eq:ftr-real. Để đọc một kết quả theo thời gian của Q2, đổi $i$ thành $-i$. Cả hai dạng mô tả cùng một sóng thực, $\cos(kx - \omega t)$, và các độ lớn $|\tilde{f}|$ như nhau trong cả hai.

::: check chk:ftr-series-to-transform
1. Một đoàn xung lặp lại sau mỗi \qty{2.0}{ms}. Các vạch của nó ở những tần số nào? Chúng ở đâu khi chu kì là \qty{20}{ms}?
2. Một đoàn xung chữ nhật với $\tau/T = 1/3$ có hệ số $c_0 = 1/3$. Những vạch nào bị khuyết?
3. Biến đổi của một xung thực là $\tilde{f}(\omega) = 2/(1 + i\omega)$ tại $\omega = \qty{1}{rad/s}$. Nó bằng bao nhiêu tại $\omega = \qty{-1}{rad/s}$?
4. Một cuốn sách viết $\tilde{g}(\nu) = \int g(t)\,e^{-2\pi i\nu t}\,\mathrm{d}t$. Làm thế nào để có biến đổi của cuốn sách này từ nó?
:::
