---
title: Hàm truyền
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/04-lpl-transfer.md
source_hash: "77a965c1"
translator: agent
reviewed_by: ""
---

Mạch điện làm gì với một đầu vào bất kì? Đến đây mỗi câu trả lời đều trộn hai thứ, bản thân hệ và điều ta đã làm với nó. Hãy lấy hệ đứng yên trước $t = 0$. Khi đó đầu ra chỉ phụ thuộc vào đầu vào, và tỉ số giữa hai biến đổi thuộc về hệ. Tỉ số ấy chứa các mode, tính ổn định và mọi đáp ứng.

## Đầu ra chia đầu vào

Cho hệ có đầu vào $x(t)$ và đầu ra $y(t)$ tuân theo phương trình tuyến tính hệ số hằng, chẳng hạn
$$ a_2\,y'' + a_1\,y' + a_0\,y = b_1\,x' + b_0\,x . $$
Khi hệ đứng yên, mọi giá trị ban đầu bằng không, và @eq:lpl-derivative biến mỗi đạo hàm thành phép nhân với $s$. Vậy $(a_2 s^2 + a_1 s + a_0)\,Y = (b_1 s + b_0)\,X$, và
$$ Y(s) = H(s)\,X(s) , \qquad H(s) = \frac{b_1 s + b_0}{a_2 s^2 + a_1 s + a_0} . $$ {#eq:lpl-transfer}
Tỉ số $H(s)$ là **hàm truyền** của hệ. Các hệ số của phương trình xác định nó, còn đầu vào không có mặt trong nó. Với mạch ở phần mở đầu, lấy điện áp nguồn $x$ làm đầu vào, ta có $LC\,v_C'' + RC\,v_C' + v_C = x$, và điện áp trên tụ có
$$ H_C(s) = \frac{1}{LC\,s^2 + RC\,s + 1} . $$ {#eq:lpl-transfer-rlc}

Theo thời gian thì $H$ là gì? Hãy đưa vào một cú hích, $x = \delta(t)$. Khi đó $X = 1$, và $Y = H$. Vậy hàm truyền là biến đổi của đáp ứng xung $h(t)$ ở Chương 4:
$$ H(s) = \mathcal{L}\{h\}(s) . $$ {#eq:lpl-h}
Theo thời gian, đầu ra là tích chập @eq:dlt-convolution của $h$ với đầu vào. Trong biến đổi, nó là tích $H X$, như @fig:lpl-block cho thấy. Nửa sau của chương suy ra quy tắc tích chập này. Trên trục ảo, $H(i\omega)$ chính là hàm $\tilde{h}(\omega)$ của @eq:dlt-transfer, cho đáp ứng với lực kích thích đều ở $\omega$.

::: figure fig:lpl-block {fig=f4-05-block width=1}
Hệ như một chiếc hộp. Theo thời gian (trên), đầu vào $x(t)$ đi vào hộp $h(t)$, và đầu ra là tích chập $y = h * x$. Trong biến đổi (dưới), $X(s)$ đi vào hộp $H(s)$, và đầu ra là tích $Y = H X$.
:::

## Cực và không điểm

Tại nơi mẫu số $Q$ của $H = P/Q$ bằng không, $H$ trở nên vô hạn. Mỗi nghiệm của $Q$ là một **cực của đáp ứng**. Tại điểm $p$ như vậy, hệ có thể đáp lại bằng $e^{pt}$, ngay cả sau khi đầu vào đã dừng. Phương trình $Q(s) = 0$ là phương trình đặc trưng ở F3, Chương 13, với các nghiệm là các mode ở @sec:lpl-partial-fractions. Các nghiệm của $P$ là các không điểm của $H$. Tại đó, đầu vào $e^{zt}$ bị chặn lại và không cho đầu ra dạng ấy.

Đầu ra $Y = HX$ có hai loại cực. Cực của $H$ thuộc về hệ, còn cực của $X$ đến từ đầu vào. Trong @ex:lpl-rlc-step, cặp $-1000 \pm 3000i$ đến từ $H_C$, còn cực tại $s = 0$ đến từ bậc thang $V_0/s$. Cực của hệ quyết định hệ ngân thế nào. Cực của đầu vào quyết định hệ dừng lại ở đâu.

@fig:lpl-pole-response cho thấy một cặp cực và đáp ứng xung mà cặp ấy sinh ra. Với $H = 1/\bigl((s - \sigma)^2 + \omega^2\bigr)$, bảng cho $h(t) = e^{\sigma t}\sin(\omega t)/\omega$. Dời cặp cực sang trái thì tiếng ngân tắt nhanh hơn. Dời lên trên thì tiếng ngân nhanh hơn.

::: figure fig:lpl-pole-response {fig=f4-05-pole-response width=1 interactive=pole-response}
Cặp cực và đáp ứng tương ứng. (a) Các cực $\sigma \pm i\omega$ của $H(s) = 1/\bigl((s - \sigma)^2 + \omega^2\bigr)$ tại $\sigma = \qty{-0.3}{s^{-1}}$ và $\omega = \qty{2}{s^{-1}}$, nằm trong nửa mặt phẳng trái ổn định (tô màu). (b) Đáp ứng xung $h(t) = e^{\sigma t}\sin(\omega t)/\omega$ (màu nhấn) nằm trong đường bao $\pm e^{\sigma t}/\omega$ (nét đứt). Đỉnh đầu tiên bằng $0{,}40$ tại \qty{0.71}{s}. Trong hình động, thanh trượt đặt $\sigma$ và $\omega$, và đáp ứng tăng lên khi các cực sang nửa mặt phẳng phải.
:::

## Tính ổn định

Khi nào bật một hệ lên là an toàn? Gọi hệ là ổn định nếu đáp ứng xung tắt dần. Khi đó mọi đầu vào bị chặn cho đầu ra bị chặn. Theo @eq:lpl-fractions, $h$ là tổng các số hạng $A_k e^{p_k t}$, và mỗi số hạng tắt dần khi và chỉ khi $\operatorname{Re}p_k < 0$. Vậy hệ ổn định khi và chỉ khi mọi cực của hàm truyền nằm ở nửa trái của mặt phẳng $s$.

Cực trên trục ảo là trường hợp ranh giới. Cặp cực tại $\pm i\omega_0$ ngân mãi sau cú hích, như dao động tử không ma sát. Hệ đó cũng không ổn định. Lực kích thích ở $\omega_0$ đặt thêm một cặp nữa lên đúng những điểm ấy, và cực kép cho đáp ứng tăng theo $t\sin\omega_0 t$ (@exr:lpl-resonance). Cực ở nửa mặt phẳng phải làm mọi nhiễu nhỏ lớn dần.

::: example ex:lpl-unstable (Cây gậy dựng thăng bằng trên một đầu)
Một quả cầu nhỏ và nặng nằm trên đỉnh cây gậy nhẹ dài $l = \qty{2.4525}{m}$, đứng trên một trục quay. Với góc nghiêng nhỏ $\theta$, ta có $\theta'' = (g/l)\,\theta + u$, trong đó $u$ là gia tốc góc do cú đẩy. Tìm hàm truyền và các cực của nó. Gậy bắt đầu đứng yên ở $\theta_0 = \qty{1}{mrad}$, không bị đẩy. Khi nào góc nghiêng đạt \qty{100}{mrad}?

*Ước lượng.* Với $g = \qty{9.81}{m/s^2}$, ta có $g/l = \qty{4.00}{s^{-2}}$. Trọng lực kéo quả cầu xa phương thẳng đứng hơn, nên góc nghiêng sẽ tăng như $e^{2t}$, với $t$ tính bằng giây. Nếu $\theta \approx \tfrac{1}{2}\theta_0 e^{2t}$, hệ số $100$ đòi hỏi $e^{2t} \approx 200$, nên $t \approx \ln(200)/2 \approx \qty{2.6}{s}$.

*Lời giải.* Ở đây $\Theta(s)$ là biến đổi của góc nghiêng, không phải hàm bậc thang $\Theta(t)$ ở Chương 4. Khi đứng yên, $s^2\,\Theta = 4\,\Theta + U$, nên $H(s) = 1/(s^2 - 4)$, với các cực tại $s = \pm\qty{2}{s^{-1}}$. Cực tại $+2$ nằm ở nửa mặt phẳng phải, nên gậy không ổn định. Khi gậy đổ tự do từ $\theta_0$, các giá trị ban đầu đi vào qua @eq:lpl-second:
$$ s^2\Theta - s\,\theta_0 - 4\,\Theta = 0 , \qquad \Theta = \frac{s\,\theta_0}{s^2 - 4} = \frac{\theta_0}{2}\Bigl(\frac{1}{s - 2} + \frac{1}{s + 2}\Bigr) . $$
Vậy $\theta(t) = \theta_0\cosh 2t$. Góc nghiêng đạt $100\,\theta_0$ tại $t = \operatorname{arccosh}(100)/2 = \qty{2.6491}{s}$ (@fig:lpl-unstable).

*Kiểm tra.* Tại $t = 0$, $\theta = \theta_0$ và $\theta' = 0$, như đã cho, và $(\cosh 2t)'' = 4\cosh 2t$. Đến lúc đó, mode của cực tại $-2$ đã giảm còn $\tfrac{1}{2}\theta_0 e^{-2t} < \qty{0.003}{mrad}$. Vậy ước lượng từ cực bên phải khớp đến ba chữ số. Ở \qty{100}{mrad}, $\sin\theta$ khác $\theta$ là $0{,}17$ phần trăm, nên dạng góc nhỏ vẫn đúng.
:::

::: figure fig:lpl-unstable {fig=f4-05-unstable width=1}
Cây gậy dựng thăng bằng trên một đầu. (a) Gậy nghiêng với quả cầu trên đỉnh. (b) Các cực của $H = 1/(s^2 - 4)$ tại $\pm 2$, một cực ở nửa mặt phẳng trái ổn định (tô màu) và một cực ở nửa phải. (c) Góc nghiêng $\theta_0\cosh 2t$ từ $\theta_0 = \qty{1}{mrad}$, đạt \qty{100}{mrad} tại \qty{2.65}{s} (chấm).
:::

## Đáp ứng bậc thang

Phép thử quen thuộc của mạch điện là bật một đầu vào không đổi rồi xem điều gì xảy ra. Đầu vào là hàm bậc thang đơn vị $\Theta(t)$ ở @eq:dlt-step, có biến đổi $1/s$. Đầu ra là **đáp ứng bậc thang**
$$ Y(s) = \frac{H(s)}{s} . $$ {#eq:lpl-step}
Đạo hàm của nó là đáp ứng xung, vì đạo hàm của hàm bậc thang là hàm delta (@eq:dlt-step-derivative). Trong @ex:lpl-rlc-step, đầu vào là \qty{5}{V} nhân hàm bậc thang, và $v_C$ bằng \qty{5}{V} nhân đáp ứng bậc thang của $H_C$.

Đáp ứng bậc thang dừng lại ở đâu? Cho $s \to 0$ trong @eq:lpl-derivative áp dụng cho $y$. Trọng số trở thành $1$, và tích phân của $y'$ bằng $y(\infty) - y(0)$. Ta được quy tắc giá trị cuối, và giới hạn tương tự khi $s$ lớn cho quy tắc giá trị đầu:
$$ \lim_{t \to \infty} y(t) = \lim_{s \to 0} s\,Y(s) , \qquad y(0^+) = \lim_{s \to \infty} s\,Y(s) . $$ {#eq:lpl-final-value}
Với hàm bậc thang, $sY = H$, nên giá trị cuối là $H(0)$, tức đáp ứng với đầu vào không đổi. Quy tắc giá trị cuối chỉ đúng khi $y$ có giới hạn, tức khi mọi cực của $sY$ nằm ở nửa mặt phẳng trái. Với cây gậy ở @ex:lpl-unstable, quy tắc sẽ cho cú đẩy đều $u$ góc nghiêng $H(0)\,u = -u/4$, nghiêng đều ngược chiều cú đẩy. Thật ra góc nghiêng tăng mãi.

@fig:lpl-step áp dụng quy tắc này cho hai đầu ra của mạch ở phần mở đầu. Tụ điện có $H_C(0) = 1$, nên kết thúc ở \qty{5}{V}. Điện áp trên điện trở bằng $R$ nhân dòng điện, tức $RC\,v_C'$, nên hàm truyền của nó là $H_R = RC\,s\,H_C$. Hàm này có không điểm tại $s = 0$, nên $H_R(0) = 0$. Điện áp trên điện trở về không, đúng như dòng điện phải về không khi tụ đã nạp đầy. Lúc đầu, $s\,Y = H_R$ tiến về $0$ khi $s$ lớn, và $v_R(0^+)$ cũng vậy.

::: figure fig:lpl-step {fig=f4-05-step width=1}
Hai đáp ứng bậc thang của mạch ở phần mở đầu với \qty{5.0}{V}. (a) Tụ điện, với $H_C(0) = 1$, kết thúc ở \qty{5}{V} (nét đứt). (b) Điện trở, với $H_R(0) = 0$, bắt đầu và kết thúc ở không. Đỉnh là \qty{2.09}{V} tại \qty{0.416}{ms} (chấm), khi dòng điện bằng \qty{10.4}{mA}.
:::

::: check chk:lpl-transfer
1. Một hệ có $H(s) = 3/(s + 3)$. Tìm đáp ứng xung, đáp ứng bậc thang và giá trị cuối của đáp ứng bậc thang.
2. Hệ nào trong $1/(s^2 + s + 1)$, $1/(s^2 - s + 1)$ và $1/(s^2 + 4)$ là ổn định?
3. Vì sao quy tắc giá trị cuối không dùng được cho $Y(s) = 1/\bigl(s\,(s - 1)\bigr)$?
:::
