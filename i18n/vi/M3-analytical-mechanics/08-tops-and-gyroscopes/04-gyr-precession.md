---
title: Tuế sai đều
source: content/M3-analytical-mechanics/08-tops-and-gyroscopes/04-gyr-precession.md
source_hash: "fdf98932"
translator: agent:m1ch12
reviewed_by: ""
---

Con quay ở phần mở đầu vừa gật vừa đi vòng. Nếu khởi đầu đúng cách, con quay cũng có thể đi vòng với độ nghiêng không đổi, hoàn toàn không gật. Đây là chuyển động đơn giản nhất của con quay nặng. Nó cho tốc độ của M1, cho biết khi nào tốc độ ấy đúng, và trả lời câu dự đoán của @fig:gyr-predict.

## Điều kiện

Cho độ nghiêng giữ ở $\theta$, tức là $\dot\theta = \ddot\theta = 0$. Theo @eq:gyr-phidot, khi đó $\dot\phi$ cũng giữ nguyên, và trục đi vòng với tốc độ đều. Chia @eq:gyr-theta cho $\sin\theta$:

$$ I_1\cos\theta\,\dot\phi^2 - I_3\omega_3\,\dot\phi + mgl = 0 . $$ {#eq:gyr-steady}

Độ nghiêng được giữ nguyên với mọi tốc độ là nghiệm của phương trình bậc hai theo $\dot\phi$ này, và chỉ với những tốc độ ấy. Chuyển động như thế là **tuế sai đều** của con quay. Với $\theta < 90^\circ$, hai nghiệm là

$$ \dot\phi_\pm = \frac{I_3\omega_3 \pm \sqrt{I_3^2\omega_3^2 - 4I_1\,mgl\cos\theta}}{2I_1\cos\theta} . $$ {#eq:gyr-two-rates}

Chúng chỉ là số thực khi sự tự quay đủ nhanh,

$$ \omega_3 \ge \omega_\mathrm{min} = \frac{2\sqrt{I_1\,mgl\cos\theta}}{I_3} . $$ {#eq:gyr-least-spin}

Con quay chậm hơn không thể đi vòng đều ở độ nghiêng ấy, và nó phải gật. Với $\theta > 90^\circ$, khi khối tâm ở dưới mũi, $\cos\theta < 0$ và luôn có hai nghiệm thực trái dấu.

## Con quay nhanh

Với phần lớn con quay, sự tự quay lớn hơn $\omega_\mathrm{min}$ rất nhiều, và $I_3^2\omega_3^2 \gg 4I_1\,mgl\cos\theta$. Khai triển căn của @eq:gyr-two-rates đến bậc một, hai tốc độ trở thành

$$ \dot\phi_- \approx \frac{mgl}{I_3\omega_3} , \qquad \dot\phi_+ \approx \frac{I_3\omega_3}{I_1\cos\theta} . $$ {#eq:gyr-fast-top}

Tốc độ chậm là tốc độ của M1. Nó giảm khi sự tự quay tăng và không phụ thuộc vào độ nghiêng. Tốc độ nhanh tăng theo sự tự quay, và $g$ không còn trong nó, vì đó là dao động lắc của con quay tự do trong @eq:rgd-space-wobble. Trong tuế sai nhanh, $\mathbf{L}$ có phần $I_3\omega_3$ dọc trục và phần $I_1\dot\phi_+\sin\theta = I_3\omega_3\tan\theta$ vuông góc với trục. Vậy $\mathbf{L}$ chỉ thẳng lên, với $L = I_3\omega_3/\cos\theta$, và $\dot\phi_+ = L/I_1$. Tích hai nghiệm là $mgl/(I_1\cos\theta)$ dù sự tự quay thế nào, nên tốc độ nhanh càng lớn thì tốc độ chậm càng nhỏ.

@fig:gyr-rates vẽ cả hai tốc độ theo sự tự quay cho con quay mẫu ở $30^\circ$. Chúng gặp nhau tại $\omega_\mathrm{min}$ rồi tách ra từ đó, một tăng một giảm. Khi sự tự quay vượt vài lần $\omega_\mathrm{min}$, mỗi tốc độ đi theo đường thẳng của nó trong @eq:gyr-fast-top trên các thang này.

::: figure fig:gyr-rates {fig=m3-08-rates width=0.75}
Hai tốc độ tuế sai đều của con quay mẫu ở $30^\circ$, theo sự tự quay của nó, trên các thang logarit. Tốc độ chậm giảm, còn tốc độ nhanh tăng. Dưới $\omega_\mathrm{min} = \qty{75.2}{rad/s}$ không có tuế sai đều. Các đường chấm chấm là các giới hạn $mgl/(I_3\omega_3)$ và $I_3\omega_3/(I_1\cos\theta)$. Các chấm đánh dấu con quay ở 100 vòng mỗi giây.
:::

::: example ex:gyr-top-precession (Tuế sai của con quay mẫu)
*Bài toán.* Con quay của @ex:gyr-model-top quay 100 vòng mỗi giây với trục ở $30^\circ$. Tìm cả hai tốc độ tuế sai đều và thời gian của một vòng chậm. So sánh với quy tắc của M1, và tìm sự tự quay nhỏ nhất để có tuế sai đều ở độ nghiêng này.

*Ước lượng.* Quy tắc của M1 cho $mgl/(I_3\omega_3) = 0{,}01471/0{,}01414 \approx \qty{1}{rad/s}$, tức một vòng trong khoảng \qty{6}{s}. Tốc độ nhanh vào khoảng $I_3\omega_3/I_1 = \qty{250}{rad/s}$, lớn hơn một thừa số $1/\cos\theta$.

*Lời giải.* Ở đây $I_3\omega_3 = \qty{0.014137}{kg m^2/s}$ và $4I_1\,mgl\cos\theta = \qty{2.866e-6}{kg^2 m^4/s^2}$. @eq:gyr-two-rates cho
$$ \dot\phi_- = \qty{1.0443}{rad/s} , \qquad \dot\phi_+ = \qty{289.16}{rad/s} . $$
Một vòng chậm mất $2\pi/\dot\phi_- = \qty{6.017}{s}$. Quy tắc của M1 cho \qty{1.0405}{rad/s} và \qty{6.039}{s}, thấp hơn $0{,}36\%$, còn giới hạn nhanh $\qty{290.21}{rad/s}$ cao hơn đúng chừng ấy. @eq:gyr-least-spin cho $\omega_\mathrm{min} = \qty{75.25}{rad/s}$, tức 12,0 vòng mỗi giây, khi đó hai tốc độ gặp nhau ở \qty{17.4}{rad/s}.

*Kiểm tra.* Tích hai tốc độ là $1{,}0443 \times 289{,}16 = \qty{301.97}{s^-2}$, và $mgl/(I_1\cos\theta)$ cũng bằng chừng ấy. Khi sự tự quay giảm, sai số của quy tắc tăng: nó là $1{,}5\%$ ở 50 vòng mỗi giây và $10\%$ ở 20 vòng mỗi giây.
:::

## Con quay hồi chuyển của M1

Vì sao quy tắc của M1 cho kết quả đúng, khi M1 chỉ giữ phần tự quay $I_3\omega_3\,\mathbf{e}_3$ của mômen động lượng? Với một bánh xe trên trục nằm ngang, M1 tìm được tốc độ $Mgd/(I\omega)$ (@eq:precession-rate). Tại $\theta = 90^\circ$, số hạng thứ nhất của @eq:gyr-steady bằng không, và nghiệm duy nhất là

$$ \dot\phi = \frac{mgl}{I_3\omega_3} \qquad (\theta = 90^\circ) , $$ {#eq:gyr-level}

không bỏ sót gì. Lí do thấy rõ trong @eq:gyr-omega-sum: khi trục nằm ngang, tuế sai thêm $I_1\dot\phi\,\hat{\mathbf{z}}$ vào $\mathbf{L}$. Phần này thẳng đứng và không đổi, nên nó không thay đổi gì trong $\mathrm{d}\mathbf{L}/\mathrm{d}t$. Bánh xe đạp của @ex:bicycle-wheel-precession, bánh xe trong câu 5 của @chk:gyr-ready, tuế sai đều với \qty{0.347}{rad/s} mà không cần hiệu chỉnh. Ở các độ nghiêng khác, quy tắc của M1 là nghiệm chậm của con quay nhanh, đúng tới phần $I_1\,mgl\cos\theta/(I_3\omega_3)^2$.

Tuế sai đều cần khởi đầu đúng: độ nghiêng đứng yên và $\dot\phi$ bằng một trong hai tốc độ. Con quay được thả không vận tốc đầu lúc đầu có $\dot\phi = 0$, nên nó gật giữa hai độ nghiêng, như ở @ex:gyr-let-go. Tốc độ trung bình của nó gần với tốc độ chậm: con quay ở phần mở đầu đi vòng với tốc độ trung bình \qty{5.72}{rad/s}, so với tốc độ đều \qty{5.78}{rad/s} ở $30^\circ$.

Giờ đến câu dự đoán của @fig:gyr-predict. Con quay quay nhanh gấp đôi thì đi vòng chậm khoảng một nửa, vì tốc độ chậm tỉ lệ với $1/\omega_3$. Con quay cũng có thể đi vòng đều với tốc độ thứ hai, tốc độ nhanh, tăng gấp đôi theo sự tự quay. Con quay trên mặt bàn hầu như luôn đi theo tốc độ chậm, vì tốc độ nhanh cần đẩy mạnh trục của nó lúc đầu. Con quay quay càng nhanh thì đi vòng càng chậm. Đó là nửa sau của câu trả lời cho câu hỏi vì sao con quay không đổ.

::: check chk:gyr-precession
1. Con quay mẫu quay 50 vòng mỗi giây ở $30^\circ$. Hãy ước lượng tốc độ chậm của nó.
2. Vì sao tốc độ chậm của con quay nhanh không phụ thuộc vào độ nghiêng?
3. Tìm sự tự quay nhỏ nhất để con quay mẫu có thể tuế sai đều ở $60^\circ$.
:::
