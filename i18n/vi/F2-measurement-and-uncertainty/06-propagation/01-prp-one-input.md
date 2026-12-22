---
title: Một đầu vào và đường tiếp tuyến
source: content/F2-measurement-and-uncertainty/06-propagation/01-prp-one-input.md
source_hash: "1f23c2b2"
translator: agent
reviewed_by: ""
---

Hãy bắt đầu với một mô hình có một đầu vào, $Y = f(X)$. Bạn biết một ước lượng $x$ với độ bất định chuẩn $u(x)$, và bạn muốn tìm $u(y)$ với $y = f(x)$. Đầu vào có một sai số $\delta$ mà bạn không biết, và đầu ra thừa hưởng sai số $f(x + \delta) - f(x)$. Gần $x$, một đường cong trơn nằm sát đường tiếp tuyến của nó, nên
$$ f(x + \delta) - f(x) \approx f'(x)\, \delta . $$
Sai số của đầu ra bằng sai số của đầu vào nhân với độ dốc. Một hằng số nhân với một sai số có độ lệch chuẩn bằng độ lớn của hằng số nhân với độ lệch chuẩn của sai số (@sec:rep-standard-error). Vì vậy
$$ u(y) = \lvert f'(x) \rvert \, u(x) . $$ {#eq:prp-one-input}
@fig:prp-tangent vẽ quy tắc này. Một dải có nửa độ rộng $u(x)$ trên trục ngang đi lên tới tiếp tuyến rồi sang ngang tới trục đứng. Ở đó nó là một dải có nửa độ rộng $\lvert f'(x) \rvert u(x)$. Cùng một dải của $x$ cho một dải của $y$ rộng hơn ở nơi đường cong dốc hơn.

::: figure fig:prp-tangent {fig=f2-06-tangent width=0.9 interactive=tangent-line}
Quy tắc của một đầu vào dưới dạng một đường tiếp tuyến, với $y = x^2$. (a) Tại $x = 1$, một dải của $x$ với $u(x) = 0{,}25$ đi lên tới tiếp tuyến rồi sang ngang, và trở thành $y = 1$ với $u(y) = 0{,}5$. (b) Tại $x = 2{,}5$, cùng dải của $x$ đó trở thành $y = 6{,}25$ với $u(y) = 1{,}25$. Ở đó tiếp tuyến dốc hơn, và dải của $y$ rộng hơn. Trên toàn bộ dải, đường cong lệch khỏi tiếp tuyến nhiều nhất $u^2(x) = 0{,}0625$, tức 12,5 phần trăm của $u(y)$ trong (a) và 5 phần trăm trong (b).
:::

## Quy tắc đến từ đâu

Quy tắc dựa trên một khai triển Taylor có phần dư (math3:N1, Chương 9). Nếu $f$ có đạo hàm bậc hai giữa $x$ và $x + \delta$, thì
$$ f(x + \delta) = f(x) + f'(x)\, \delta + \tfrac{1}{2} f''(\xi)\, \delta^2 $$ {#eq:prp-taylor}
với một $\xi$ nào đó nằm giữa $x$ và $x + \delta$. @eq:prp-one-input bỏ đi số hạng cuối. Vì vậy quy tắc đúng với ba điều kiện:

- *Đường cong gần thẳng trên toàn bộ dải.* Số hạng bị bỏ phải nhỏ so với số hạng được giữ, với các sai số cỡ vài $u(x)$. Một phép thử an toàn là $\lvert f''(x) \rvert u(x) \ll \lvert f'(x) \rvert$: độ dốc thay đổi ít trên một độ bất định chuẩn.
- *Độ dốc khác không.* Ở nơi $f'(x) = 0$, quy tắc cho $u(y) = 0$, điều này sai. Đầu ra vẫn thay đổi, theo số hạng bậc hai.
- *Các đơn vị phù hợp.* Đạo hàm nhận $x$ theo đơn vị của $u(x)$. Một góc phải tính bằng radian, nên nửa độ đi vào dưới dạng $0{,}5 \times \pi/180 = 0{,}008727$ rad.

@sec:prp-nonlinear tìm điều gì xảy ra khi hai điều kiện đầu không thỏa mãn, và đưa ra một phép kiểm tra phát hiện điều đó.

## Bốn hàm

Bốn dạng hàm xuất hiện lặp đi lặp lại. @fig:prp-four-functions vẽ chúng, mỗi hàm với cùng một dải của $x$.

- *Bình phương,* $y = x^2$: $u(y) = 2x\, u(x)$. Chia cho $y = x^2$, ta được $u(y)/y = 2\, u(x)/x$: độ bất định tương đối tăng gấp đôi.
- *Căn bậc hai,* $y = \sqrt{x}$: $u(y) = u(x)/(2\sqrt{x})$, nên $u(y)/y = \tfrac{1}{2} u(x)/x$: độ bất định tương đối giảm một nửa.
- *Nghịch đảo,* $y = 1/x$: $u(y) = u(x)/x^2$, nên $u(y)/y = u(x)/x$: độ bất định tương đối giữ nguyên. Quy tắc thất bại gần $x = 0$, nơi đường cong uốn mạnh.
- *Sin,* $y = \sin x$: $u(y) = \lvert \cos x \rvert\, u(x)$. Ở 30 độ với $u(x) = 0{,}5$ độ, $u(y) = 0{,}866 \times 0{,}008727 = 0{,}00756$. Ở 90 độ quy tắc cho giá trị không, và thất bại.

::: figure fig:prp-four-functions {fig=f2-06-four-functions width=1}
Cùng một dải đầu vào qua bốn hàm. Mỗi hình vẽ đường cong, tiếp tuyến tại một điểm, và dải của $x$ cùng với dải của $y$ mà tiếp tuyến tạo ra từ nó. (a) $y = x^2$ tại $x = 2$. (b) $y = \sqrt{x}$ tại $x = 2$. (c) $y = 1/x$ tại $x = 2$ và tại $x = 0{,}5$; gần không, đường cong uốn xa khỏi tiếp tuyến của nó ngay trong dải. (d) $y = \sin x$ ở 30 và ở 90 độ; ở 90 độ tiếp tuyến nằm ngang, và dải của $y$ của nó có độ rộng bằng không. Dải của $x$ có nửa độ rộng $u(x) = 0{,}25$ trong mọi hình, với $x$ tính bằng radian trong (d).
:::

::: example ex:prp-tile (Diện tích của một viên gạch vuông)
Một viên gạch lát nền hình vuông có cạnh $a = \qty{300.0}{mm}$, đo với $u(a) = \qty{0.5}{mm}$. Tìm diện tích của nó và độ bất định chuẩn của diện tích.

*Ước lượng.* Cạnh biết tới 1 phần 600. Một diện tích có hai cạnh, nên nó biết tới khoảng 2 phần 600, tức 0,33 phần trăm của 90 000 mm², khoảng 300 mm².

*Giải.* Mô hình là $A = a^2$, nên $A = \qty{90000}{mm^2}$. Đạo hàm của nó là $\mathrm{d}A/\mathrm{d}a = 2a = \qty{600}{mm}$. Theo @eq:prp-one-input,
$$ u(A) = 2a\, u(a) = \qty{600}{mm} \times \qty{0.5}{mm} = \qty{300}{mm^2} . $$
Vậy $A = \qty{90000}{mm^2}$ với $u(A) = \qty{300}{mm^2}$, một độ bất định chuẩn tương đối 0,333 phần trăm.

*Kiểm tra.* Thay đổi cạnh một độ bất định chuẩn về mỗi phía, như trong @eq:bdg-step. Khi đó $(\qty{300.5}{mm})^2 - A = \qty{300.25}{mm^2}$ và $A - (\qty{299.5}{mm})^2 = \qty{299.75}{mm^2}$. Chúng khác quy tắc một lượng $u(a)^2 = \qty{0.25}{mm^2}$, chính là số hạng bị bỏ của @eq:prp-taylor. @fig:prp-tile cho thấy các dải tạo nên thay đổi đó.
:::

::: figure fig:prp-tile {fig=f2-06-tile width=0.8}
Vì sao diện tích của một hình vuông thay đổi $2a\,\delta$ (@ex:prp-tile). Một hình vuông cạnh $a$ lớn thêm $\delta$ về hai phía, không theo tỉ lệ. Thay đổi của diện tích gồm hai dải có diện tích $a\delta$ và một hình vuông nhỏ ở góc có diện tích $\delta^2$. Quy tắc bậc một giữ hai dải và bỏ hình vuông ở góc. Với $a = \qty{300}{mm}$ và $\delta = \qty{0.5}{mm}$, hai dải cộng lại là 300 mm² và góc là 0,25 mm².
:::

Phép kiểm tra của @ex:prp-tile đáng trở thành một thói quen. Quy tắc dùng độ dốc tại $x$, còn một bước $\pm u(x)$ dùng chính đường cong. Khi hai cách khớp nhau, đường cong đủ thẳng trên toàn bộ dải. Khi chúng khác nhau một phần đáng kể, quy tắc đã thất bại, và @sec:prp-nonlinear nói cần làm gì.

::: check chk:prp-one-input
1. Một hình tròn có bán kính 50,0 mm, với độ bất định chuẩn 0,2 mm. Tìm diện tích của nó và độ bất định chuẩn của diện tích.
2. Tìm độ bất định chuẩn tương đối của $\sqrt{x}$ và của $1/x$ khi $x$ biết tới 2 phần trăm.
3. Vì sao một góc với $u(\theta) = 0{,}5$ độ đi vào quy tắc dưới dạng 0,008727 mà không phải 0,5?
:::
