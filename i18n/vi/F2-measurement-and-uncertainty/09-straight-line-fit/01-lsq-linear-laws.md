---
title: Định luật dưới dạng đường thẳng
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/01-lsq-linear-laws.md
source_hash: "8170925f"
translator: agent
reviewed_by: ""
---

Một đường cong qua các điểm thì khó đánh giá bằng mắt, còn một đường thẳng thì dễ. Có thể biến một định luật vật lí thành đường thẳng không? Nhiều định luật làm được, nhờ cách chọn đại lượng để vẽ.

## Cách chọn trục

Con lắc đơn chiều dài $\ell$ có chu kì $T = 2\pi\sqrt{\ell/g}$ khi biên độ nhỏ. Bạn không đo trực tiếp được $\ell$ tới khối tâm của điện thoại. Thay vào đó bạn đo $L$, từ điểm treo đến đỉnh túi, còn khối tâm nằm thấp hơn một khoảng $c$. Vậy $\ell = L + c$, và bình phương định luật cho
$$ T^2 = \frac{4\pi^2}{g}\, L + \frac{4\pi^2}{g}\, c . $$ {#eq:lsq-pendulum-line}
Đây là đường thẳng $y = A + Bx$ với $x = L$ và $y = T^2$. Hệ số góc là $B = 4\pi^2/g$ và tung độ gốc là $A = Bc$. @fig:lsq-period-line vẽ đường cong của $T$ và đường thẳng của $T^2$.

::: figure fig:lsq-period-line {fig=f2-09-period-line width=1}
Sáu chu kì mô phỏng của con lắc điện thoại, vẽ theo hai cách. (a) Chu kì $T$ theo chiều dài $L$: các điểm nằm trên một đường cong dốc lên ngày càng ít. (b) Bình phương chu kì theo chiều dài: cũng các điểm ấy nằm trên một đường thẳng. Ở cả hai hình, các thanh độ bất định chuẩn nhỏ hơn các chấm.
:::

Một định luật viết thành đường thẳng theo những biến thích hợp là một **định luật tuyến tính hóa**. Ba ví dụ nữa cho thấy ý này:

- Một cốc nước nóng nguội đi sao cho nhiệt độ vượt trên nhiệt độ phòng, $\theta$, giảm theo $\theta = \theta_0 \mathrm{e}^{-t/\tau}$. Khi đó $\ln(\theta/\text{K}) = \ln(\theta_0/\text{K}) - t/\tau$ là đường thẳng theo $t$, với hệ số góc $-1/\tau$.
- Trong hiệu ứng quang điện, hiệu điện thế hãm là $V = (h/e)\nu - \phi/e$, đường thẳng theo tần số $\nu$ với hệ số góc $h/e$. @sec:lsq-millikan khớp đường này.
- Một lò xo giãn tỉ lệ với tải. Chiều dài của nó là $L = L_0 + (g/k) m$ khi treo khối lượng $m$, đường thẳng với hệ số góc $g/k$.

Con lắc và lò xo là đường thẳng theo chính các đại lượng đo. Sự nguội chỉ thành đường thẳng sau khi lấy lôgarit các số đọc (@fig:lsq-cooling). Lôgarit cần một số thuần túy, nên $\theta$ phải chia cho đơn vị của nó trước.

::: figure fig:lsq-cooling {fig=f2-09-cooling width=1}
Một cốc nước nguội dần trong phòng, từ các số đọc mô phỏng cứ 2 phút một lần trong 20 phút. (a) Nhiệt độ vượt $\theta$ theo thời gian, trên thang tuyến tính: các điểm nằm trên một đường cong thoải dần. (b) Cũng các điểm ấy với $\ln(\theta/\mathrm{K})$ trên trục đứng: chúng nằm trên một đường thẳng. Các thanh của hình (b), vẽ dài gấp mười lần, lớn dần từ trái sang phải, từ 0,004 đến 0,015.
:::

## Độ bất định của biến mới

Biến mới thừa hưởng độ bất định của các số đọc. Với một đầu vào, quy tắc của @sec:prp-one-input cho $u(y) = \lvert f'(x) \rvert\, u(x)$. Với bình phương chu kì, $f(T) = T^2$, nên
$$ u(T^2) = 2T\, u(T) . $$ {#eq:lsq-u-t2}
Độ bất định tương đối tăng gấp đôi: $u(T^2)/T^2 = 2\, u(T)/T$. Với lôgarit, $f(\theta) = \ln \theta$, và
$$ u(\ln \theta) = \frac{u(\theta)}{\theta} . $$ {#eq:lsq-u-ln}
Cả hai quy tắc đều là bậc nhất, và chúng đúng khi $u(T)/T$ và $u(\theta)/\theta$ dưới vài phần trăm. Khi đó đường cong của $f$ gần như thẳng trên khoảng của sai số (@sec:prp-nonlinear).

Số đọc có độ bất định bằng nhau không cho biến mới có độ bất định bằng nhau. Nhiệt kế đọc mọi nhiệt độ với $u = 0{,}2$ °C. Thế nhưng khi cốc đã nguội tới $\theta = 13$ K, $u(\ln\theta)$ lớn gần gấp bốn lần lúc đầu. @sec:lsq-weighted chỉ ra cách một phép khớp tính đến điều này.

::: example ex:lsq-u-t2 (Độ bất định của $T^2$)
Ở $L = \qty{1.500}{m}$, điện thoại đo 20 chu kì. Trung bình của chúng là $\bar{T} = \qty{2.52130}{s}$, và độ lệch chuẩn thực nghiệm của giá trị trung bình là $u(\bar{T}) = \qty{0.00178}{s}$. Tìm $T^2$ và $u(T^2)$.

*Ước lượng.* $T \approx 2{,}5$ s, nên $T^2 \approx 6{,}4$ s². Độ bất định tương đối của $T$ vào khoảng $0{,}07$ phần trăm, nên của $T^2$ vào khoảng $0{,}14$ phần trăm, gần 0,009 s².

*Giải.* $T^2 = 2{,}52130^2 = \qty{6.35695}{s^2}$. Theo @eq:lsq-u-t2, $u(T^2) = 2 \times 2{,}52130 \times 0{,}0017802 = \qty{0.0089766}{s^2}$, làm tròn thành 0,0090 s².

*Kiểm tra.* Các độ bất định tương đối là $0{,}0017802/2{,}52130 = 0{,}0706$ phần trăm và $0{,}0089766/6{,}35695 = 0{,}1412$ phần trăm, lớn gấp đôi.

*Ý nghĩa.* Ở chiều dài ngắn nhất, 0,300 m, cùng quy tắc cho $u(T^2) = \qty{0.0051}{s^2}$. Sáu giá trị của $u(T^2)$ chênh nhau tới hai lần, nên sáu điểm không đáng có tiếng nói ngang nhau trong phép khớp.
:::

Bảng cho sáu chiều dài và chu kì của bài thực hành ở @sec:lsq-pendulum-lengths-lab. Đây là số đọc mô phỏng, không phải phép đo, tạo ra với $g = \qty{9.8100}{m/s^2}$ và $c = \qty{0.0800}{m}$, mỗi chu kì có độ tản 0,010 s. Cột cuối lấy từ @eq:lsq-u-t2.

| $L$ (m) | $\bar{T}$ (s) | $u(\bar{T})$ (s) | $T^2$ (s²) | $u(T^2)$ (s²) |
| --- | --- | --- | --- | --- |
| 0,300 | 1,23700 | 0,00207 | 1,5302 | 0,0051 |
| 0,540 | 1,58315 | 0,00233 | 2,5064 | 0,0074 |
| 0,780 | 1,86170 | 0,00172 | 3,4659 | 0,0064 |
| 1,020 | 2,10435 | 0,00182 | 4,4283 | 0,0077 |
| 1,260 | 2,32310 | 0,00222 | 5,3968 | 0,0103 |
| 1,500 | 2,52130 | 0,00178 | 6,3570 | 0,0090 |

## Đường thẳng vẽ bằng mắt

Cách khớp đường thẳng lâu đời nhất là đặt một cây thước sao cho các điểm tản đều hai bên. Một lối tắt hay dùng là đường thẳng qua điểm đầu và điểm cuối, vẽ trong @fig:lsq-by-eye cho năm chiều dài của lò xo ở @sec:lsq-least-squares.

::: figure fig:lsq-by-eye {fig=f2-09-by-eye width=0.8}
Chiều dài của lò xo theo khối lượng treo, năm số đọc mô phỏng với thanh 1,5 mm. Trục đứng cho chiều dài trừ đi đường tham chiếu $L_\mathrm{r} = \qty{0.250}{m} + (\qty{0.490}{m/kg})\,m$, tính bằng milimét. Đường nét đứt nối điểm đầu với điểm cuối và có hệ số góc 0,490 m/kg. Đường liền là đường bình phương tối thiểu của @sec:lsq-least-squares, với hệ số góc 0,487 m/kg. Điểm thứ tư nằm dưới cả hai đường.
:::

Đường thẳng vẽ bằng mắt có ba vấn đề. Hai người vẽ ra hai đường, nên kết quả phụ thuộc vào người vẽ. Đường ấy không cho độ bất định của hệ số góc. Bạn có thể vẽ đường dốc nhất và đường thoải nhất mà trông vẫn được, nhưng đó chỉ là phỏng đoán. Còn đường qua hai điểm mút bỏ qua các điểm ở giữa, trong khi nhận trọn sai số của hai điểm mút. Quy tắc của mục sau không mắc vấn đề nào trong số này.

::: check chk:lsq-linear-laws
1. Những trục nào biến sự rơi tự do $h = \tfrac{1}{2} g t^2$ thành đường thẳng, khi bạn đo $h$ và $t$? Hệ số góc là gì?
2. Một chu kì có $T = \qty{1.00}{s}$ và $u(T) = \qty{0.004}{s}$. Tìm $u(T^2)$ và độ bất định tương đối của $T^2$.
3. Một tốc độ đếm giảm từ 400 xuống 25 số đếm mỗi giây, mỗi giá trị có $u = \qty{2}{s^{-1}}$. Độ bất định $u$ của lôgarit của nó tăng lên bao nhiêu lần?
:::
