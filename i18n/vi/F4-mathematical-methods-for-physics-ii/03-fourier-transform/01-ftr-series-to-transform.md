---
title: Từ chuỗi đến biến đổi
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/01-ftr-series-to-transform.md
source_hash: "7ccd3cb9"
translator: agent
reviewed_by: ""
---

Tiếng vỗ tay chỉ xảy ra một lần. Nó chứa những tần số nào? Với tín hiệu lặp lại, F3, Chương 14 đã có câu trả lời. Đó là tổng các họa âm, với một vạch tại mỗi bội nguyên của tần số tín hiệu. Tiếng vỗ tay hay tia chớp không có chu kì, nên ta mượn một chu kì. Ta lặp lại xung sau mỗi khoảng $T$, tìm các vạch của đoàn xung này, rồi cho $T$ tăng không giới hạn. Khi chu kì tăng, các vạch dồn sát lại. Ở giới hạn, chúng hòa thành hàm trơn duy nhất của tần số, đó là biến đổi của xung.

## Các vạch của một đoàn xung

F3, Chương 14 đã viết tín hiệu có chu kì $T$ thành chuỗi các hàm mũ phức,
$$ f(t) = \sum_{n = -\infty}^{\infty} c_n\,e^{i\omega_n t} , \qquad \omega_n = \frac{2\pi n}{T} , $$ {#eq:ftr-series}
với các hệ số
$$ c_n = \frac{1}{T}\int_{-T/2}^{T/2} f(t)\,e^{-i\omega_n t}\,\mathrm{d}t . $$ {#eq:ftr-coefficients}
Các vạch nằm tại các tần số góc $\omega_n$, hai vạch kề nhau cách nhau $2\pi/T$. Với tín hiệu thực, $c_{-n}$ là liên hợp phức của $c_n$, và mỗi cặp $c_n e^{i\omega_n t} + c_{-n}e^{-i\omega_n t}$ là hàm cosin thực có tần số $\omega_n$.

Bây giờ lấy xung $p(t)$ bằng không bên ngoài $|t| < \tau/2$, rồi lặp lại nó sau mỗi khoảng $T$, với $T > \tau$. Trên một chu kì, từ $-T/2$ tới $T/2$, đoàn xung chính là xung, và xung bằng không bên ngoài chu kì đó. Vậy tích phân của @eq:ftr-coefficients có thể lấy trên mọi $t$:
$$ T c_n = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega_n t}\,\mathrm{d}t = \tilde{p}(\omega_n) , \qquad \tilde{p}(\omega) = \int_{-\infty}^{\infty} p(t)\,e^{-i\omega t}\,\mathrm{d}t . $$ {#eq:ftr-lines}
Chính bước này làm cho phép lấy giới hạn thực hiện được. Hàm $\tilde{p}(\omega)$ chỉ thuộc về xung, vì chu kì $T$ không xuất hiện trong hàm này. Đoàn xung chỉ quyết định nơi lấy mẫu $\tilde{p}$: tại các điểm $\omega_n$, cách nhau $2\pi/T$. Chu kì dài hơn đặt các mẫu gần nhau hơn và làm mỗi vạch nhỏ đi theo $1/T$. Nhưng $T c_n$ tại tần số cho trước vẫn giữ nguyên.

::: example ex:ftr-pulse-train (Các vạch của một đoàn xung)
Máy phát xung cho các xung chữ nhật có độ cao $1$ và độ dài $\tau = \qty{1.0}{ms}$, cứ mỗi $T = \qty{4.0}{ms}$ phát một xung. Tìm tần số và độ lớn của năm vạch đầu tiên, từ $c_0$ tới $c_4$. Cho biết điều gì thay đổi khi chu kì tăng gấp đôi.

*Ước lượng.* Tín hiệu bật trong một phần tư thời gian, nên giá trị trung bình $c_0$ bằng $0{,}25$. Các vạch nằm tại các bội của $1/T = \qty{250}{Hz}$.

*Lời giải.* Với xung chữ nhật, @eq:ftr-lines cho
$$ \tilde{p}(\omega) = \int_{-\tau/2}^{\tau/2} e^{-i\omega t}\,\mathrm{d}t = \frac{e^{-i\omega\tau/2} - e^{i\omega\tau/2}}{-i\omega} = \frac{2\sin(\omega\tau/2)}{\omega} , $$
và $c_n = \tilde{p}(\omega_n)/T$. Tại $\omega_n = 2\pi n/T$, $\omega_n\tau/2 = n\pi\tau/T = n\pi/4$, nên
$$ c_n = \frac{\tau}{T}\,\frac{\sin(n\pi/4)}{n\pi/4} . $$
Các vạch nằm tại $0$, \qty{250}{Hz}, \qty{500}{Hz}, \qty{750}{Hz} và \qty{1000}{Hz}, với $c_0 = 0{,}25$, $c_1 = 0{,}225079$, $c_2 = 0{,}159155$, $c_3 = 0{,}075026$ và $c_4 = 0$. Tại \qty{1000}{Hz} không có vạch. Xung chứa vừa khít số nguyên chu kì của họa âm đó, nên tích phân của họa âm trên xung bằng không. Với $T = \qty{8.0}{ms}$ các vạch nằm tại các bội của \qty{125}{Hz}, mỗi vạch chỉ cao bằng nửa trước. Vậy $c_2$ của đoàn xung mới, tại \qty{250}{Hz}, là $0{,}112540$, bằng nửa $c_1$ cũ.

*Kiểm tra.* $T c_n$ tại \qty{250}{Hz} bằng $\qty{4.0}{ms} \times 0{,}225079 = \qty{0.900}{ms}$ với đoàn xung thứ nhất và $\qty{8.0}{ms} \times 0{,}112540 = \qty{0.900}{ms}$ với đoàn xung thứ hai: cùng một mẫu của $\tilde{p}$.
:::

## Các vạch hòa vào nhau

Chuỗi trở thành gì khi $T$ tăng? Đưa @eq:ftr-lines trở lại chuỗi @eq:ftr-series. Với $1/T = (2\pi/T)/2\pi$, và khoảng cách giữa các vạch là $2\pi/T$,
$$ f(t) = \sum_{n} \frac{1}{T}\,\tilde{p}(\omega_n)\,e^{i\omega_n t} = \frac{1}{2\pi}\sum_{n}\tilde{p}(\omega_n)\,e^{i\omega_n t}\,\frac{2\pi}{T} . $$
Tổng cuối cộng các giá trị của $\tilde{p}(\omega)e^{i\omega t}$ tại các điểm cách nhau $2\pi/T$, mỗi giá trị nhân với khoảng cách. Đó chính là tổng dùng để định nghĩa tích phân. Khi $T$ tăng, xung kế tiếp của đoàn xung lùi ra vô cùng, và đoàn xung trở thành xung đơn lẻ. Tổng khi đó trở thành tích phân trên mọi $\omega$ (@fig:ftr-series-transform).

::: figure fig:ftr-series-transform {fig=f4-03-series-transform width=1 interactive=series-to-transform}
Từ các vạch đến biến đổi. Xung chữ nhật độ dài $\tau$ lặp lại với chu kì (a) $T = 2\tau$, (b) $T = 4\tau$ và (c) $T = 8\tau$: phía trên, đoàn xung; phía dưới, các vạch $Tc_n$ (các vạch đứng) theo tần số $\omega_n\tau/2\pi$, và biến đổi $\tilde{p}(\omega)$ của xung đơn lẻ (nét đứt), chia cho $\tau$. Mỗi lần chu kì tăng gấp đôi, các vạch gần nhau gấp đôi, và đỉnh của chúng vẫn nằm trên cùng một đường cong. Trong hình động, thanh trượt đặt chu kì $T$: khi $T$ tăng, các vạch xích lại gần và đỉnh vẫn nằm trên đường nét đứt. Các chấm đánh dấu chính $c_n$, giảm dần như $1/T$.
:::

Vậy xung là tổng các hàm mũ $e^{i\omega t}$ trên dải tần số liên tục, với trọng số $\tilde{p}(\omega)\,\mathrm{d}\omega/2\pi$ cho dải $\mathrm{d}\omega$. Hàm trọng số $\tilde{p}$ là phổ của xung. Độ lớn $|\tilde{p}(\omega)|$ cho biết xung chứa bao nhiêu ở mỗi tần số, còn góc của nó cho biết pha của phần ấy.

## Phép biến đổi và nghịch đảo của nó

Phép lấy giới hạn đã cho ta hai công thức. Công thức thứ nhất đưa tín hiệu sang phổ, công thức thứ hai đưa phổ trở về tín hiệu. Với hàm $f(t)$ của thời gian, phép biến đổi Fourier và phép nghịch đảo trong sách này là
$$ \tilde{f}(\omega) = \int_{-\infty}^{\infty} f(t)\,e^{-i\omega t}\,\mathrm{d}t , $$ {#eq:ftr-transform}
$$ f(t) = \frac{1}{2\pi}\int_{-\infty}^{\infty}\tilde{f}(\omega)\,e^{i\omega t}\,\mathrm{d}\omega . $$ {#eq:ftr-inverse}
Biến đổi có đơn vị của $f$ nhân với giây. Xung điện áp có biến đổi tính bằng vôn giây, tức là mật độ trên mỗi đơn vị tần số góc. Với hàm của vị trí $x$, biến là số sóng $k$, tính bằng radian trên mét; khi đó $\tilde{f}(k) = \int f(x)\,e^{-ikx}\,\mathrm{d}x$, với nghịch đảo $f(x) = (1/2\pi)\int\tilde{f}(k)\,e^{ikx}\,\mathrm{d}k$.

Biến đổi tồn tại khi $\int|f|\,\mathrm{d}t$ hữu hạn, và khi đó $\tilde{f}$ là hàm liên tục, tiến về không khi $|\omega|$ lớn (math3:N8). Phép nghịch đảo trả lại $f$ tại mỗi $t$ mà $f$ liên tục. Tại bước nhảy, như mép của xung chữ nhật, nó cho trung bình của hai giá trị ở hai bên. Chuỗi Fourier của F3, Chương 14 cũng làm như vậy.

Với tín hiệu thực, liên hợp phức của @eq:ftr-transform là biến đổi tại $-\omega$:
$$ \tilde{f}(-\omega) = \overline{\tilde{f}(\omega)} \quad \text{với hàm thực } f . $$ {#eq:ftr-real}
Vậy $|\tilde{f}|$ là hàm chẵn, và các tần số âm không mang thông tin mới. Dù vậy, ta vẫn cần đến chúng. Hàm cosin thực là tổng của $e^{i\omega_0 t}$ và $e^{-i\omega_0 t}$, nên biến đổi của nó có phần tại $+\omega_0$ và phần tại $-\omega_0$. Bản thân biến đổi chỉ là số thực khi $f$ cũng là hàm chẵn, như xung chữ nhật có tâm tại $t = 0$.

## Các quy ước

Vì sao với cùng một xung, sách khác lại cho biến đổi khác? Vì dấu của số mũ và chỗ đặt $2\pi$ thay đổi tùy sách. Sách này viết dao động dưới dạng $\operatorname{Re}(\tilde{x}\,e^{i\omega t})$, giống F3, M2 và E1. Phép biến đổi @eq:ftr-transform giữ dấu đó: phần của $f$ tại tần số $\omega$ là bội của $e^{+i\omega t}$. Bảng dưới đây cho các dạng khác mà bạn sẽ gặp.

| Ở đâu | Biến đổi | Nghịch đảo |
| --- | --- | --- |
| cuốn sách này, theo thời gian | $\int f\,e^{-i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{i\omega t}\,\mathrm{d}\omega$ |
| cuốn sách này, theo không gian | $\int f\,e^{-ikx}\,\mathrm{d}x$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{ikx}\,\mathrm{d}k$ |
| với tần số $\nu$ | $\int f\,e^{-2\pi i\nu t}\,\mathrm{d}t$ | $\int\tilde{f}\,e^{2\pi i\nu t}\,\mathrm{d}\nu$ |
| cơ học lượng tử, theo thời gian | $\int f\,e^{+i\omega t}\,\mathrm{d}t$ | $\frac{1}{2\pi}\int\tilde{f}\,e^{-i\omega t}\,\mathrm{d}\omega$ |

Dạng dùng $\nu$ không đặt $2\pi$ trước tích phân nào, và biến đổi của nó tại $\nu$ bằng biến đổi của sách này tại $\omega = 2\pi\nu$. Cơ học lượng tử, trong Q2, viết sóng dưới dạng $e^{i(kx - \omega t)}$: cùng dấu với sách này theo không gian, nhưng ngược dấu theo thời gian. Biến đổi theo thời gian của Q2 là biến đổi của sách này tại $-\omega$. Với tín hiệu thực, đó là liên hợp phức theo @eq:ftr-real. Để đọc kết quả theo thời gian của Q2, hãy đổi $i$ thành $-i$. Cả hai dạng mô tả cùng một sóng thực, $\cos(kx - \omega t)$, và cho cùng độ lớn $|\tilde{f}|$.

::: check chk:ftr-series-to-transform
1. Đoàn xung lặp lại sau mỗi \qty{2.0}{ms}. Các vạch của nó ở những tần số nào? Chúng nằm ở đâu khi chu kì là \qty{20}{ms}?
2. Đoàn xung chữ nhật với $\tau/T = 1/3$ có hệ số $c_0 = 1/3$. Những vạch nào bị khuyết?
3. Biến đổi của xung thực là $\tilde{f}(\omega) = 2/(1 + i\omega)$ tại $\omega = \qty{1}{rad/s}$. Nó bằng bao nhiêu tại $\omega = \qty{-1}{rad/s}$?
4. Có cuốn sách viết $\tilde{g}(\nu) = \int g(t)\,e^{-2\pi i\nu t}\,\mathrm{d}t$. Làm thế nào để suy ra biến đổi của sách này từ đó?
:::
