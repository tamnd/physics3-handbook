---
title: Ở mọi góc, hiệu ứng ngang
source: content/R1-special-relativity/10-light-and-doppler/02-dop-any-angle.md
source_hash: "0569f740"
translator: agent
reviewed_by: ""
---

Ngọn đèn của @fig:dop-opening không chuyển động dọc theo đường thẳng tới người quan sát. Ánh sáng của nó tới người quan sát theo một góc so với chuyển động, và góc đó thay đổi khi đèn đi ngang qua. Mục này tìm hệ số Doppler cho ánh sáng đi theo một góc bất kì so với chuyển động của nguồn.

## Hệ số ở một góc bất kì

Cho máy thu đứng yên trong hệ quy chiếu $S$, và cho nguồn chuyển động với tốc độ $\beta c$ theo trục $+x$ của $S$. Nguồn đứng yên trong hệ quy chiếu $S'$, và trong $S'$ nó phát ánh sáng có tần số $f_0$. Một photon rời nguồn và tới máy thu. Trong $S$, nó đi theo một đường thẳng hợp góc $\theta$ với trục $+x$, tức là với hướng chuyển động của nguồn.

::: derivation der:dop-angle (Hệ số Doppler ở một góc bất kì)
Trong $S$ photon có năng lượng $E = hf$ và động lượng $E/c$, theo hướng $(\cos\theta, \sin\theta, 0)$. Động lượng bốn chiều của nó là

$$
P = \frac{E}{c} \left( 1,\ \cos\theta,\ \sin\theta,\ 0 \right) .
$$

Hệ quy chiếu $S'$ của nguồn chuyển động với tốc độ $\beta c$ dọc theo $x$. Dòng thứ nhất của phép chuyển hệ (@eq:fvc-boost) cho năng lượng của photon trong $S'$:

$$
\frac{E'}{c} = \gamma \left( \frac{E}{c} - \beta\,\frac{E}{c}\cos\theta \right) = \gamma\,(1 - \beta\cos\theta)\,\frac{E}{c} .
$$

Trong $S'$ photon có tần số của nguồn, nên $E' = hf_0$. Chia $E = hf$ cho $E' = hf_0$:

$$
\frac{f}{f_0} = \frac{1}{\gamma\,(1 - \beta\cos\theta)} .
$$ {#eq:dop-angle}
:::

Góc $\theta$ thuộc về hệ quy chiếu của máy thu: đó là góc giữa vận tốc của nguồn và đường đi của ánh sáng, cả hai đều đo trong $S$. Ánh sáng đi dọc theo chuyển động, ở $\theta = 0$, tới một máy thu nằm phía trước nguồn. Khi đó $1 - \beta\cos\theta = 1 - \beta$, và $1/(\gamma(1 - \beta))$ là hệ số $\sqrt{(1 + \beta)/(1 - \beta)}$ của @eq:dop-factor. Ở $\theta = 180°$, ánh sáng đi ngược về một máy thu nằm phía sau nguồn, và hệ số là hệ số của một nguồn lùi xa.

## Hiệu ứng Doppler ngang

Ở $\theta = 90°$, trong hệ quy chiếu của máy thu, ánh sáng rời nguồn theo phương vuông góc với chuyển động của nó. Côsin bằng không, và @eq:dop-angle cho

$$
f = \frac{f_0}{\gamma} .
$$ {#eq:dop-transverse}

Tần số thấp hơn, và ánh sáng bị dịch về phía đỏ, dù nguồn không tiến lại gần mà cũng không lùi xa. Sự dịch chuyển như vậy của ánh sáng đi cắt ngang chuyển động của nguồn là **hiệu ứng Doppler ngang**.

Đó chỉ là sự giãn thời gian. Hãy đếm các đỉnh sóng trong $S$. Đồng hồ của nguồn chạy chậm theo hệ số $\gamma$ (@eq:tdl-dilation), nên nguồn gửi các đỉnh cách nhau $\gamma T_0$. Trong khi ánh sáng rời đi theo phương vuông góc, khoảng cách từ nguồn tới máy thu không thay đổi ở bậc nhất. Vì vậy các đỉnh tới nơi cách nhau đúng như lúc rời đi, và tần số là $f_0/\gamma$. Ánh sáng là một chiếc đồng hồ mà máy thu đọc từ xa, và chiếc đồng hồ đó chạy chậm.

Ở tốc độ thấp, hiệu ứng này nhỏ. Hãy khai triển @eq:dop-angle với $1/\gamma = 1 - \beta^2/2 + \dots$ và $1/(1 - x) = 1 + x + x^2 + \dots$, trong đó $x = \beta\cos\theta$:

$$
\frac{f}{f_0} = 1 + \beta\cos\theta + \beta^2 \left( \cos^2\theta - \frac{1}{2} \right) + \dots
$$ {#eq:dop-angle-series}

Số hạng bậc nhất, $\beta\cos\theta$, là sự dịch chuyển của âm thanh và của vật lí Newton, với thành phần của vận tốc dọc theo đường đi của ánh sáng. Ở $90°$ nó bằng không, và số hạng đầu tiên còn lại là $-\beta^2/2$. Ở \qty{1000}{km/s}, số hạng đó là $5{,}6 \times 10^{-6}$, so với $3{,}3 \times 10^{-3}$ của sự dịch chuyển bậc nhất khi ánh sáng đi dọc theo chuyển động. @sec:dop-ives-stilwell cho thấy một thí nghiệm năm 1938 đã tách hai số hạng này ra như thế nào.

## Nhìn từ nguồn

Cũng photon đó có thể được mô tả từ $S'$. Cho nó rời nguồn theo góc $\theta'$ so với trục $+x$ trong $S'$. Động lượng bốn chiều của nó trong $S'$ là $(E'/c)(1, \cos\theta', \sin\theta', 0)$, với $E' = hf_0$. Phép chuyển hệ từ $S'$ về $S$ có $-\beta$ thay cho $\beta$ (@eq:lrt-inverse), nên dòng thứ nhất của nó cho

$$
\frac{E}{c} = \gamma \left( \frac{E'}{c} + \beta\,\frac{E'}{c}\cos\theta' \right) , \qquad \frac{f}{f_0} = \gamma\,(1 + \beta\cos\theta') .
$$ {#eq:dop-angle-source}

Ánh sáng mà nguồn phát theo phương vuông góc trong hệ quy chiếu của chính nó, $\theta' = 90°$, tới nơi với $f = \gamma f_0$, tức là bị dịch về phía xanh.

Vậy cùng một nguồn có hai hiệu ứng ngang trái dấu nhau. Chúng không mâu thuẫn, vì chúng thuộc về những photon khác nhau. Một photon phát ở $90°$ trong $S'$ không đi ở $90°$ trong $S$: @sec:dop-aberration cho thấy nó nghiêng về phía trước, với $\cos\theta = \beta$. Thay góc này vào @eq:dop-angle:

$$
\frac{f}{f_0} = \frac{1}{\gamma\,(1 - \beta^2)} = \frac{\gamma^2}{\gamma} = \gamma .
$$

Hai công thức cho cùng một kết quả với photon này. Câu hỏi "sự dịch chuyển ngang bằng bao nhiêu?" cần biết hệ quy chiếu trong đó góc bằng $90°$. Trong hệ quy chiếu của máy thu, nó là $1/\gamma$, sự dịch chuyển đỏ của một đồng hồ chạy chậm.

## Góc không có dịch chuyển

Giữa ánh sáng xanh phía trước và ánh sáng đỏ ở $90°$ có một hướng mà theo đó tần số không đổi. Đặt $f = f_0$ trong @eq:dop-angle. Khi đó $\gamma(1 - \beta\cos\theta) = 1$, và

$$
\cos\theta_0 = \frac{1 - 1/\gamma}{\beta} .
$$ {#eq:dop-no-shift}

Ở $0{,}6c$ thì $\gamma = 1{,}25$ và $\cos\theta_0 = 0{,}2/0{,}6 = 1/3$, nên $\theta_0 = 70{,}5°$. Ở tốc độ thấp, $1 - 1/\gamma \approx \beta^2/2$ và $\cos\theta_0 \approx \beta/2$, nên $\theta_0$ nằm trước $90°$ một chút. Với âm thanh, góc không có dịch chuyển đúng bằng $90°$. @fig:dop-angle vẽ hệ số ở hai tốc độ.

::: figure fig:dop-angle {fig=r1-10-angle width=1 interactive=dop-factor}
Hệ số Doppler $f/f_0$ của @eq:dop-angle theo góc $\theta$ giữa chuyển động của nguồn và đường đi của ánh sáng, trong hệ quy chiếu của máy thu. Nguồn chuyển động với tốc độ $0{,}2c$ (đường liền) và $0{,}6c$ (đường gạch). Đường nằm ngang đánh dấu $f = f_0$. Mỗi đường cong cắt nó tại một chấm, ở góc không có dịch chuyển của nó: $84{,}2°$ với $0{,}2c$, và $70{,}5°$ với $0{,}6c$. Đường chấm thẳng đứng đánh dấu $90°$. Ở $90°$, các hệ số bằng $1/\gamma$: 0,980 và 0,800.
:::

::: example ex:dop-passing (Ngọn đèn đi ngang qua)
*Bài toán.* Ngọn đèn của @fig:dop-opening phát \qty{532}{nm} trong hệ quy chiếu của nó và chuyển động với tốc độ $0{,}2c$. Hãy tìm bước sóng mà người quan sát nhận được từ nó ở $\theta = 0$, $90°$ và $180°$, và tìm góc không có dịch chuyển. Sau đó trả lời câu hỏi Dự đoán của chương, cho một ngọn đèn ở $0{,}6c$.

*Lời giải.* Ở $0{,}2c$ thì $\gamma = 1/\sqrt{0{,}96} = 1{,}0206$. Bước sóng là $\lambda = \lambda_0 f_0/f$, và theo @eq:dop-angle

$$
\lambda = \gamma\,(1 - \beta\cos\theta)\,\lambda_0 .
$$

Ở $\theta = 0$, bước sóng là $1{,}0206 \times 0{,}8 \times 532 = \qty{434.4}{nm}$, màu tím. Ở $90°$, nó là $1{,}0206 \times 532 = \qty{543.0}{nm}$, một màu lục ngả vàng hơn. Ở $180°$, nó là $1{,}0206 \times 1{,}2 \times 532 = \qty{651.6}{nm}$, màu đỏ. Theo @eq:dop-no-shift, $\cos\theta_0 = (1 - 1/1{,}0206)/0{,}2 = 0{,}1010$, và $\theta_0 = 84{,}2°$.

Ở $0{,}6c$ thì $\gamma = 1{,}25$, và ánh sáng phát ở $90°$ tới nơi với bước sóng $1{,}25 \times 532 = \qty{665}{nm}$. Nó có màu đỏ. Lúc đó ngọn đèn đi thẳng cắt ngang đường nhìn, vậy mà màu của nó vẫn thay đổi.

*Kiểm tra.* Các bước sóng ở $0$ và $180°$ là hai trường hợp của @eq:dop-wavelength, $532\sqrt{0{,}8/1{,}2} = 434{,}4$ và $532\sqrt{1{,}2/0{,}8} = 651{,}6$. Tích của chúng là $532^2$, đúng như $D(\beta)\,D(-\beta) = 1$ đòi hỏi.
:::

::: check chk:dop-any-angle
1. Một nguồn chuyển động với tốc độ $0{,}8c$. Hãy tìm $f/f_0$ cho ánh sáng đi ở $90°$ so với chuyển động của nó trong hệ quy chiếu của máy thu, và cho ánh sáng phát ở $90°$ trong hệ quy chiếu của nguồn.
2. Hãy tìm góc không có dịch chuyển ở $0{,}8c$.
3. Ở \qty{30}{km/s}, cỡ tốc độ của Trái Đất quanh Mặt Trời, sự dịch chuyển ngang $1 - 1/\gamma$ lớn bao nhiêu?
:::
