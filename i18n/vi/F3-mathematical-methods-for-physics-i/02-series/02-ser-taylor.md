---
title: Chuỗi Taylor
source: content/F3-mathematical-methods-for-physics-i/02-series/02-ser-taylor.md
source_hash: "1448d98a"
translator: agent
reviewed_by: ""
---

Gần một điểm, một đường cong trơn trông giống một đường thẳng. Phóng to đồ thị của $\cos x$ gần $x = 0{,}5$, và khó phân biệt đường cong với tiếp tuyến của nó. Tiếp tuyến là đường thẳng tốt nhất đi qua điểm đó: nó có giá trị và hệ số góc của hàm tại đó,
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f(x) \approx f(a) + f'(a)\,(x - a) . $$ {#eq:ser-tangent-line}
Đây là ý tưởng đầu tiên của chương. Một đường thẳng dễ dùng, và gần $a$ nó gần với hàm. Gần đến đâu? Và một đường cong tốt hơn có thể làm tốt hơn không?

## Đa thức tốt nhất gần một điểm

Một đường thẳng khớp hai thứ tại $a$: giá trị và hệ số góc. Một parabol có thể khớp ba thứ: giá trị, hệ số góc và độ uốn, tức là đạo hàm bậc hai. Hãy thử $p(x) = c_0 + c_1(x - a) + c_2(x - a)^2$. Giá trị của nó tại $a$ là $c_0$, hệ số góc của nó tại $a$ là $c_1$, và đạo hàm bậc hai của nó bằng $2c_2$ ở mọi nơi. Để khớp với $f$, hãy lấy $c_0 = f(a)$, $c_1 = f'(a)$ và $c_2 = f''(a)/2$. Một đa thức bậc ba khớp cả đạo hàm bậc ba. Số hạng $c_3(x - a)^3$ của nó có đạo hàm bậc ba $6c_3 = 3!\,c_3$, nên $c_3 = f'''(a)/3!$. Quy luật cứ thế tiếp tục. Đa thức bậc $n$ khớp giá trị và $n$ đạo hàm đầu tiên của $f$ tại $a$ là
<!-- phb:allow U003 f is a function of one variable and f(t) its value, not a product -->
$$ f(x) \approx f(a) + f'(a)\,(x - a) + \frac{f''(a)}{2!}(x - a)^2 + \dots + \frac{f^{(n)}(a)}{n!}(x - a)^n , $$ {#eq:ser-taylor}
đa thức Taylor bậc $n$. Khi các số hạng tiếp tục không dừng và tổng của chúng tiến tới $f(x)$, tổng đó là chuỗi Taylor của $f$ tại $a$. Tại $a = 0$ nó còn được gọi là chuỗi Maclaurin. Math 3.0 cho biết khi nào chuỗi tiến tới hàm, trong math3:N1, các Chương 9 và 15; ở đây ta dùng nó.

Mỗi số hạng mới là một hiệu chỉnh cho số hạng trước nó, và gần $a$ nó nhỏ hơn. Các lũy thừa $(x - a)^n$ giảm nhanh khi $x - a$ nhỏ, và các giai thừa $n!$ ở mẫu số tăng nhanh. @fig:ser-best-polynomial cho thấy hàm côsin cùng ba đa thức của nó. Hằng số chỉ tốt tại chính điểm đó, parabol tốt đến khoảng $x = \pm 0{,}5$, và đa thức bậc bốn đến khoảng $x = \pm 1$.

::: figure fig:ser-best-polynomial {fig=f3-02-best-polynomial width=0.85}
Hàm $\cos x$ (nét liền) và các đa thức Taylor của nó tại $x = 0$ bậc 0, 2 và 4 (nét đứt): hằng số 1, parabol $1 - x^2/2$ và đa thức bậc bốn $1 - x^2/2 + x^4/24$. Mỗi đa thức bám sát đường cong trên một khoảng rộng hơn đa thức trước nó.
:::

## Các chuỗi của vật lí

Năm chuỗi làm phần lớn công việc trong vật lí. Mỗi chuỗi suy ra từ @eq:ser-taylor với $a = 0$.

Với hàm sin, các đạo hàm tại 0 lặp lại theo một vòng bốn giá trị: $\sin 0 = 0$, $\cos 0 = 1$, $-\sin 0 = 0$, $-\cos 0 = -1$, rồi lại từ đầu. Chỉ các lũy thừa lẻ còn lại, với dấu đan xen:
$$ \sin x = x - \frac{x^3}{3!} + \frac{x^5}{5!} - \frac{x^7}{7!} + \dots $$ {#eq:ser-sin}
Hàm côsin có cùng vòng đó lệch đi một bước, nên chỉ các lũy thừa chẵn còn lại:
$$ \cos x = 1 - \frac{x^2}{2!} + \frac{x^4}{4!} - \frac{x^6}{6!} + \dots $$ {#eq:ser-cos}
Ở đây $x$ là một góc tính bằng radian. Nếu tính bằng độ, mỗi số hạng sẽ mang một thừa số $\pi/180$, và chuỗi sẽ mất dạng đơn giản của nó. Đây là lí do vật lí đo góc bằng radian: số hạng đầu tiên của $\sin x$ là $x$ chỉ khi tính bằng radian. @fig:ser-sin-taylor cho thấy bốn đa thức đầu tiên của hàm sin vươn xa đến đâu.

::: figure fig:ser-sin-taylor {fig=f3-02-sin-taylor width=1 interactive=taylor-terms}
Hàm $\sin x$ (nét liền) và các đa thức Taylor của nó bậc 1, 3, 5 và 7 (nét đứt), với $x$ từ $-2\pi$ đến $2\pi$. Đa thức bậc 1 là đường thẳng $x$; mỗi số hạng mới uốn đa thức trở lại gần hàm sin trên một khoảng rộng hơn. Trên trang web, một thanh trượt thêm các số hạng.
:::

Hàm mũ là đạo hàm của chính nó, nên mọi đạo hàm của nó tại 0 đều bằng 1:
$$ e^x = 1 + x + \frac{x^2}{2!} + \frac{x^3}{3!} + \frac{x^4}{4!} + \dots $$ {#eq:ser-exp}
Đặt $x = i\varphi$ vào chuỗi này và tách các số hạng thành các số hạng thực và các số hạng có $i$. Các số hạng thực là chuỗi của $\cos\varphi$, và các số hạng kia là $i$ nhân với chuỗi của $\sin\varphi$. Điều này cho công thức Euler $e^{i\varphi} = \cos\varphi + i\sin\varphi$, mũi tên quay của Chương 1, theo một cách thứ hai (@exr:ser-euler-series).

Chuỗi nhị thức là chuỗi của một lũy thừa. Với $f(x) = (1 + x)^n$, các đạo hàm tại 0 là $n$, $n(n - 1)$, $n(n - 1)(n - 2)$, và cứ thế, nên
$$ (1 + x)^n = 1 + nx + \frac{n(n - 1)}{2!}\,x^2 + \frac{n(n - 1)(n - 2)}{3!}\,x^3 + \dots $$ {#eq:ser-binomial}
Với $n$ là số nguyên, chuỗi dừng sau số hạng $x^n$, và nó là khai triển của đại số phổ thông. Với mọi $n$ khác, như $n = \tfrac12$ cho một căn bậc hai hay $n = -1$ cho $1/(1 + x)$, nó tiếp tục không dừng. @fig:ser-binomial cho thấy ba trường hợp.

::: figure fig:ser-binomial {fig=f3-02-binomial width=1}
Quy tắc nhị thức $(1 + x)^n \approx 1 + nx$ với $n = \tfrac12$, $n = -1$ và $n = -2$, với $x$ từ $-0{,}5$ đến $0{,}5$. Các đường cong chính xác là nét liền và các đường thẳng là nét đứt. Cả ba đường thẳng đi qua $(0, 1)$ với hệ số góc $n$, và khoảng cách tăng như $x^2$.
:::

Hàm lôgarit có đạo hàm $1/(1 + x) = 1 - x + x^2 - \dots$, và chuỗi của $\ln(1 + x)$ là tổng các tích phân của các số hạng này:
$$ \ln(1 + x) = x - \frac{x^2}{2} + \frac{x^3}{3} - \frac{x^4}{4} + \dots $$ {#eq:ser-log}

Năm chuỗi này là bộ công cụ. Với chúng, bạn có thể khai triển mọi công thức được dựng từ các lũy thừa, căn, hàm sin, hàm mũ và hàm lôgarit.

::: example ex:ser-sqrt (Một căn bậc hai bằng chuỗi nhị thức)
Tìm $\sqrt{1{,}02}$ đến sáu chữ số mà không dùng máy tính.

*Ước lượng.* $\sqrt{1{,}02}$ lớn hơn 1 một chút. Căn bậc hai làm một thay đổi nhỏ giảm đi một nửa: câu trả lời gần $1{,}01$.

*Chuỗi.* Viết $\sqrt{1{,}02} = (1 + x)^{1/2}$ với $x = 0{,}02$. @eq:ser-binomial với $n = \tfrac12$ cho $n(n - 1)/2! = -\tfrac18$ và $n(n - 1)(n - 2)/3! = \tfrac{1}{16}$:
$$ \sqrt{1 + x} = 1 + \frac{x}{2} - \frac{x^2}{8} + \frac{x^3}{16} - \dots = 1 + 0.01 - 0.00005 + 0.0000005 - \dots $$
Tổng của ba số hạng đầu là $1{,}00995$, và số hạng thứ tư thêm $0{,}0000005$, dưới chữ số thứ sáu.

*Kiểm tra.* Một máy tính cho $\sqrt{1{,}02} = 1{,}0099505$. Ba số hạng khớp đến $5 \times 10^{-7}$, độ lớn của số hạng đầu tiên bị bỏ đi. Bình phương câu trả lời: $1{,}00995^2 = 1{,}019999$. Mỗi số hạng bằng $x/4$ đến $x/2$, tức là 0,005 đến 0,01, nhân với số hạng trước nó, nên mỗi số hạng thêm khoảng hai chữ số.
:::

## Bao nhiêu số hạng?

Các số hạng của một chuỗi chỉ giảm khi biến đủ nhỏ. Với $e^x$, số hạng bậc $n$ bằng $x/n$ nhân với số hạng trước nó. Tại $x = 0{,}1$ mỗi số hạng nhỏ hơn số hạng trước nó ít nhất mười lần: $1 + 0{,}1 + 0{,}005 + 0{,}000167 = 1{,}105167$, và giá trị chính xác là $1{,}105171$. Bốn số hạng cho sáu chữ số. Tại $x = 3$ các số hạng lúc đầu tăng, $1$, $3$, $4{,}5$, $4{,}5$, $3{,}375$, và chỉ giảm sau $n = 3$. Tám số hạng cho $19{,}85$, vẫn thấp hơn $e^3 = 20{,}09$ là 1,2 phần trăm (@fig:ser-exp-taylor). Chuỗi vẫn dùng được, nhưng nó cần nhiều số hạng.

::: figure fig:ser-exp-taylor {fig=f3-02-exp-taylor width=0.85}
Hàm $e^x$ (nét liền) và các đa thức Taylor của nó bậc 1, 2, 3 và 5 (nét đứt), với $x$ từ $-3$ đến $3$. Gần $x = 0$ tất cả đều khớp với $e^x$. Tại $x = 3$ đa thức bậc 5 vẫn thấp hơn 8 phần trăm.
:::

Như vậy bậc bạn cần phụ thuộc vào độ lớn của $x$ và vào độ chính xác bạn muốn. Vật lí cần ít số hạng, vì vật lí chọn $x$ nhỏ: một tỉ số của hai độ dài, hai tốc độ hay hai năng lượng, nhỏ trong bài toán đang xét. @sec:ser-small-parameter biến điều này thành một phương pháp, và @sec:ser-error cho biết cách chặn sai số của các số hạng bạn bỏ đi.

Chuỗi Taylor cũng giải thích sai số của các sai phân hữu hạn trong @sec:ser-rates. Hãy khai triển hai số đọc ở hai bên của $t$:
$$ f(t \pm h) = f(t) \pm h f'(t) + \frac{h^2}{2} f''(t) \pm \frac{h^3}{6} f'''(t) + \dots $$
Sai phân tiến $\bigl(f(t + h) - f(t)\bigr)/h$ bằng $f'(t) + (h/2)f''(t) + \dots$. Trong sai phân trung tâm, các số hạng chứa $h^2$ triệt tiêu, và $\bigl(f(t + h) - f(t - h)\bigr)/(2h) = f'(t) + (h^2/6)f'''(t) + \dots$. Đây là các sai số của @eq:ser-difference-errors.

## Khi một chuỗi thất bại

Một chuỗi Taylor không nhất thiết tiến tới hàm với mọi $x$. Chuỗi của $\ln(1 + x)$ là trường hợp rõ nhất. Tại $x = 0{,}5$ các số hạng của nó giảm khoảng một nửa mỗi lần, và 15 số hạng cho $\ln 1{,}5 = 0{,}405465$ với sai số dưới $10^{-6}$. Tại $x = 1$ các số hạng $1$, $-\tfrac12$, $\tfrac13$, $-\tfrac14$ giảm chậm, và các tổng riêng nhích dần về $\ln 2 = 0{,}693147$: mười số hạng cho $0{,}6456$, và một nghìn số hạng cho $0{,}6926$, vẫn sai ở chữ số thứ tư. Tại $x = 1{,}5$ các số hạng tăng, $(1{,}5)^n/n$, và các tổng riêng dao động ngày càng rộng. Chuỗi thất bại, dù $\ln 2{,}5$ vẫn tồn tại (@fig:ser-log-radius).

::: figure fig:ser-log-radius {fig=f3-02-log-radius width=1}
(a) Hàm $\ln(1 + x)$ (nét liền) và các đa thức Taylor của nó bậc 1, 2, 5 và 10 (nét đứt), với $x$ từ $-1$ đến $2$. Bên trong $-1 < x < 1$ các đa thức tiến tới đường cong; vượt quá $x = 1$ chúng dao động ra xa. (b) Các tổng riêng của chuỗi tại $x = 0{,}5$, $x = 1$ và $x = 1{,}5$, theo số số hạng. Tại $x = 0{,}5$ chúng ổn định nhanh, tại $x = 1$ chậm, và tại $x = 1{,}5$ không bao giờ.
:::

Chuỗi của $\ln(1 + x)$ chỉ tiến tới hàm khi $-1 < x \le 1$. Khoảng cách từ tâm đến biên của khoảng này là bán kính hội tụ, ở đây bằng 1. Chuỗi nhị thức của $(1 + x)^n$ với lũy thừa $n$ không phải số nguyên cũng có bán kính 1. Lí do là một điểm mà tại đó hàm hỏng: $\ln(1 + x)$ và $(1 + x)^{-1}$ là vô hạn tại $x = -1$, và $(1 + x)^{1/2}$ có hệ số góc vô hạn tại đó. Một chuỗi tại 0 không thể vươn qua điểm gần nhất như vậy, theo cả hai hướng.

Đôi khi điểm đó bị ẩn. Hàm $1/(1 + x^2)$ trơn với mọi $x$ thực, nhưng chuỗi của nó $1 - x^2 + x^4 - \dots$ thất bại khi $\lvert x \rvert \ge 1$. Các điểm xấu nằm ở $x = \pm i$, nơi $1 + x^2 = 0$. Chúng nằm ngoài trục thực, ở khoảng cách 1 từ 0 trong mặt phẳng phức của Chương 1, và chúng quyết định bán kính. Các chuỗi của $\sin x$, $\cos x$ và $e^x$ không có điểm nào như vậy, và chúng tiến tới hàm với mọi $x$: cuối cùng các giai thừa thắng.

Trong vật lí, biên của bán kính có một ý nghĩa. Chuỗi của chu kì con lắc trong @sec:ser-pendulum là một chuỗi theo $\sin^2(\theta_0/2)$, và nó thất bại tại $\theta_0 = 180^\circ$, nơi con lắc đứng lộn ngược và chu kì của nó là vô hạn.

::: check chk:ser-taylor
1. Viết đa thức Taylor bậc 3 của $\sin x$ tại $x = 0$, và dùng nó để tìm $\sin 0{,}2$. So sánh với một máy tính.
2. Tìm ba số hạng đầu của chuỗi của $1/\sqrt{1 - x}$ tại $x = 0$.
3. Tại sao @eq:ser-log không cho $\ln 3$? Viết $\ln 3 = \ln 1{,}5 + \ln 2$, với $\ln 2 = -\ln(1 - \tfrac12)$, và tìm $\ln 3$ đến ba chữ số bằng chuỗi.
:::
