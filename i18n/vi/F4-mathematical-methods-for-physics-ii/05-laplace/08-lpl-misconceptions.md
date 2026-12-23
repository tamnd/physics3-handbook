---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/08-lpl-misconceptions.md
source_hash: "a5bcdb81"
translator: agent
reviewed_by: ""
---

Vì sao biến đổi Laplace hay gây nhầm lẫn? Nó giống biến đổi Fourier, và biến giải tích thành đại số trơn tru tới mức dễ quên điều kiện ban đầu và giới hạn. Từ đó nảy ra sáu ý sai phổ biến, và mỗi ý dưới đây đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:lpl-fourier-renamed (Biến đổi Laplace là biến đổi Fourier đổi tên biến)
Trọng số $e^{-st}$ có phần thực $\sigma$ làm tín hiệu tắt dần, và tích phân bắt đầu từ $t = 0$ (@sec:lpl-transform). Vì thế tích phân này hội tụ với $e^{t}$ và với hàm bậc thang, còn tích phân Fourier thì không. Giá trị $F(i\omega)$ trên trục ảo chỉ là biến đổi Fourier khi tín hiệu bắt đầu từ $0$ và mọi cực nằm bên trái.
:::

::: misconception mis:lpl-starts-ignored (Điều kiện ban đầu không quan trọng)
Mỗi đạo hàm mang giá trị ban đầu tương ứng vào biến đổi, dưới dạng $sF - f(0)$ (@sec:lpl-derivatives). Tụ bắt đầu ở \qty{1.0}{V} trong @ex:lpl-rc-charge nạp theo đường cong khác với tụ rỗng. Trong mạch, điều kiện ban đầu là một nguồn, $v_0/s$ đặt cạnh tụ (@sec:lpl-circuits). Hàm truyền giả thiết hệ đứng yên, nên phải cộng thêm phần do điều kiện ban đầu.
:::

::: misconception mis:lpl-left-grows (Cực ở bên trái cho đáp ứng tăng dần)
Cực tại $p$ cho mode $e^{pt}$, và mode chỉ tăng khi $\operatorname{Re}p > 0$ (@sec:lpl-partial-fractions). Cực bên trái như $-1000 \pm 3000i$ cho dao động tắt dần theo $e^{-1000t}$. Dấu âm trong cực là tốc độ tắt dần, không phải tốc độ tăng. Cây gậy của @ex:lpl-unstable đổ vì cực nằm tại $+2$, ở bên phải.
:::

::: misconception mis:lpl-zero-no-response (Hệ có không điểm tại $s = 0$ thì không có đáp ứng)
Không điểm tại $s = 0$ làm $H(0) = 0$, nên đáp ứng với đầu vào không đổi cuối cùng về không (@sec:lpl-transfer). Điều đó không nói gì về đáp ứng dọc đường. Điện trở của mạch mở đầu có không điểm như vậy, và điện áp trên điện trở đạt đỉnh \qty{2.09}{V} rồi trở về không (@fig:lpl-step).
:::

::: misconception mis:lpl-final-always (Quy tắc giá trị cuối đúng với mọi hệ)
Quy tắc $\lim_{t \to \infty}y = \lim_{s \to 0}sY$ cần giới hạn tồn tại, nên mọi cực của $sY$ phải nằm bên trái (@sec:lpl-transfer). Với cây gậy của @ex:lpl-unstable, quy tắc cho góc nghiêng ổn định ngược chiều cú đẩy, trong khi góc nghiêng thật tăng mãi. Với cực trên trục ảo, như vòng mạch có $R = 0$ ở @sec:lpl-circuits, đáp ứng dao động mãi và không có giá trị cuối.
:::

::: misconception mis:lpl-input-dependent (Hàm truyền phụ thuộc vào đầu vào)
$H(s)$ là tỉ số $Y/X$ của hệ đứng yên, và các hệ số của phương trình quyết định nó (@sec:lpl-transfer). Bậc thang, xung và cú hích đều cho cùng $H$; chỉ $X$ thay đổi. Bài thực hành đọc các cực của $H$ từ một đáp ứng bậc thang (@sec:lpl-rlc-lab), và @ex:lpl-rc-pulse dùng lại chúng cho xung.
:::
