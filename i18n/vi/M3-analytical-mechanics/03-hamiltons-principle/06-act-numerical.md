---
title: Đường đi trên một lưới
source: content/M3-analytical-mechanics/03-hamiltons-principle/06-act-numerical.md
source_hash: "d537e686"
translator: agent:m1ch12
reviewed_by: ""
---

Nguyên lí Hamilton biến việc tìm một chuyển động thành việc tìm một con số dừng. Máy tính có thể làm trực tiếp việc tìm đó. Chia thời gian thành các bước, coi đường đi là một danh sách các vị trí, và tác dụng trở thành một tổng. Mục này làm tổng đó dừng theo hai cách: dời các điểm của một đường đi xuống dốc, và tiến từng bước một về phía trước.

## Tác dụng rời rạc

Chia khoảng thời gian từ $t_1$ đến $t_2$ thành $N$ bước dài $\Delta t$, với $t_k = t_1 + k\,\Delta t$. Một đường đi trên lưới này là một danh sách các vị trí $q_0, q_1, \dots, q_N$, và hai đầu $q_0$ và $q_N$ cố định. Giữa hai điểm, lấy tốc độ là $(q_{k+1} - q_k)/\Delta t$ và thế năng là trung bình của hai giá trị ở hai đầu. Tác dụng trở thành tác dụng rời rạc

$$ S_\mathrm{d} = \sum_{k=0}^{N-1}\Delta t\left[\frac{m}{2}\left(\frac{q_{k+1} - q_k}{\Delta t}\right)^2 - \frac{U(q_k) + U(q_{k+1})}{2}\right] , $$ {#eq:act-discrete-action}

một hàm của $N - 1$ điểm bên trong. Mỗi điểm bên trong $q_k$ có mặt trong hai số hạng của tổng. Đặt $\partial S_\mathrm{d}/\partial q_k = 0$: hai số hạng động năng cho $m(q_k - q_{k-1})/\Delta t - m(q_{k+1} - q_k)/\Delta t$, và thế năng cho $-\Delta t\,U'(q_k)$. Vậy một đường đi dừng trên lưới tuân theo

$$ m\,\frac{q_{k+1} - 2q_k + q_{k-1}}{\Delta t^2} = -U'(q_k) . $$ {#eq:act-grid-rule}

Vế trái là khối lượng nhân với hiệu bậc hai, dạng trên lưới của gia tốc. Vậy quy tắc lưới là định luật II Newton trên lưới. Nó đến từ một tổng, không cần vẽ lực nào.

::: example ex:act-grid-throw (Một cú ném trên lưới)
*Bài toán.* Một quả bóng \qty{0.15}{kg} được ném thẳng lên và được bắt ở cùng độ cao sau $T = \qty{1.0}{s}$. Chia thời gian thành $N = 10$ bước. Tìm đường đi dừng trên lưới và tác dụng rời rạc của nó, và so sánh chúng với đường đi thật trơn.

*Lời giải.* Ở đây $U = mgq$ và $U' = mg$, nên @eq:act-grid-rule đòi hiệu bậc hai bằng $-g\,\Delta t^2$ tại mọi điểm bên trong. Parabol $q = \tfrac12 g\,t(T - t)$ có đúng hiệu bậc hai này, vì một hàm bậc hai có hiệu bậc hai không đổi. Vậy các điểm lưới nằm trên đường đi thật, với $q_5 = gT^2/8 = \qty{1.226}{m}$ ở giữa. Tổng @eq:act-discrete-action cho $S_\mathrm{d} = \qty{-0.5955}{J.s}$. Đường đi trơn có $-mg^2T^3/24 = \qty{-0.6015}{J.s}$.

*Kiểm tra.* Hai tác dụng khác nhau \qty{0.0060}{J.s}, tức là $mg^2T\,\Delta t^2/24$. Hiệu này giảm theo $\Delta t^2$: với 20 bước nó còn một phần tư. Các điểm là chính xác, và chỉ có tổng dùng để chấm điểm chúng là khác tích phân.
:::

Nâng một điểm bên trong của đường đi dừng lên $\delta$, như trên @fig:act-grid (a). Hai số hạng động năng bên cạnh nó đổi, và số hạng thế năng cũng vậy. Các biến thiên bậc nhất triệt tiêu nhau, đúng như quy tắc lưới đòi hỏi. Phần còn lại là một lượng tăng $m\delta^2/\Delta t$, dạng trên lưới của biến thiên bậc hai ở @sec:act-minimum.

::: figure fig:act-grid {fig=m3-03-grid interactive=act-grid width=1}
Cú ném của @ex:act-grid-throw trên một lưới mười bước. (a) Đường đi dừng trên lưới (các chấm) nằm trên parabol trơn. Một điểm được nâng lên $\delta$ (chấm rỗng) làm cong hai đoạn bên cạnh nó, và làm tăng tác dụng rời rạc. (b) Hồi phục từ đường thẳng $q = 0$: đường đi trên lưới sau 5, 20 và 50 lượt quét (từ xám đến mực), mỗi lần $S_\mathrm{d}$ thấp hơn, tiến dần đến parabol.
:::

## Hồi phục

Với quả bóng, có thể giải quy tắc lưới cho điểm ở giữa: $q_k = \tfrac12(q_{k-1} + q_{k+1}) + \tfrac12 g\,\Delta t^2$. Vị trí này làm $S_\mathrm{d}$ dừng khi giữ nguyên hai điểm bên cạnh. Bắt đầu từ đường thẳng $q = 0$, và lần lượt đi qua các điểm bên trong, dời mỗi điểm đến vị trí này. Mỗi lần dời làm giảm $S_\mathrm{d}$, vì $S_\mathrm{d}$ là một parabol theo mỗi $q_k$ có bề lõm hướng lên. Lượt quét này sang lượt quét khác, đường đi hồi phục về parabol (@fig:act-grid (b)).

| số lượt quét | $S_\mathrm{d}$ (J s) | $q_5$ (m) | sai số lớn nhất (m) |
| --- | --- | --- | --- |
| 0 | 0 | 0 | 1,226 |
| 5 | -0,366 | 0,438 | 0,788 |
| 20 | -0,584 | 1,051 | 0,175 |
| 50 | -0,5954 | 1,218 | 0,009 |

Sau 100 lượt quét sai số dưới \qty{0.1}{mm}. Tác dụng lúc đầu giảm nhanh rồi sau đó nhích dần. Tác dụng thấp là một đường đi tốt, nhưng những milimét cuối cùng tốn nhiều lượt quét nhất.

Hồi phục đi xuống dốc, nên nó tìm thấy các cực tiểu. @sec:act-minimum thấy rằng đường đi của một dao động tử kéo dài quá nửa chu kì là một điểm yên ngựa. Thử với dao động tử của @ex:act-oscillator, từ $x = 0$ đến $x = \qty{0.10}{m}$, với $\Delta t = \qty{0.1}{s}$. Với $T = \qty{0.8}{s}$ các lượt quét dừng lại trên đường đi thật. Với $T = \qty{1.2}{s}$ chúng chạy mất. Sau 100 lượt quét điểm giữa của đường đi lệch ra \qty{2.98}{m}, gấp ba mươi lần giá trị ở đầu, và $S_\mathrm{d}$ giảm sau mỗi lượt quét. Các bước xuống dốc không thể tìm thấy một điểm yên ngựa.

## Tiến về phía trước

Cũng có thể đọc quy tắc lưới theo chiều kia. Giải nó cho điểm tiếp theo:

$$ q_{k+1} = 2q_k - q_{k-1} - \frac{\Delta t^2}{m}\,U'(q_k) . $$ {#eq:act-leapfrog}

Biết hai điểm đầu, nó cho điểm thứ ba, rồi điểm thứ tư, và cứ thế. Đây là quy tắc nhảy cóc. Verlet dùng nó năm 1967 để theo dõi các nguyên tử của một mô hình chất lỏng, và nó thường mang tên ông [@verlet1967]. Nó không cần điểm cuối: nó tiến từ điểm xuất phát, như các định luật Newton. Vậy quả bóng không cần biết nó sẽ rơi xuống đâu. Hai đầu và một điểm xuất phát là hai cách xác định cùng một đường đi (@sec:act-principle).

Vì sao lấy một quy tắc từ tác dụng? Quy tắc đơn giản nhất từ định luật Newton là quy tắc Euler. Nó đưa vị trí và tốc độ tiến lên bằng giá trị của chúng ở đầu mỗi bước: $x_{k+1} = x_k + \Delta t\,v_k$ và $v_{k+1} = v_k - \Delta t\,\omega_0^2 x_k$. Ví dụ tiếp theo so sánh hai quy tắc.

::: example ex:act-two-rules (Hai quy tắc cho một dao động tử)
*Bài toán.* Một dao động tử \qty{1.0}{kg} có chu kì \qty{2.0}{s} được thả từ trạng thái nghỉ tại \qty{0.10}{m}. Theo dõi nó trong \qty{10}{s} với các bước $\Delta t = \qty{0.02}{s}$, bằng quy tắc Euler và bằng quy tắc nhảy cóc. So sánh năng lượng của chúng.

*Lời giải.* Với quy tắc Euler, $v_{k+1}^2 + \omega_0^2 x_{k+1}^2 = (1 + \omega_0^2\Delta t^2)(v_k^2 + \omega_0^2 x_k^2)$; khai triển cả hai bình phương để thấy điều đó. Vậy năng lượng tăng theo thừa số $1 + \omega_0^2\Delta t^2 = 1{,}0039$ sau mỗi bước. Sau 500 bước nó gấp 7,17 lần lúc đầu. Với quy tắc nhảy cóc, bắt đầu với $x_1 = x_0(1 - \tfrac12\omega_0^2\Delta t^2)$, vị trí sau một bước từ trạng thái nghỉ. Lấy tốc độ tại bước $k$ là $(x_{k+1} - x_{k-1})/(2\Delta t)$. Năng lượng khi đó nằm giữa 0,9990 và 1,0000 lần lúc đầu trong suốt quá trình (@fig:act-energy).

*Kiểm tra.* Mức tăng năng lượng của quy tắc Euler không phụ thuộc vào vị trí hay tốc độ, chỉ phụ thuộc vào $\omega_0\Delta t$. Chia đôi bước làm mỗi thừa số thành $1 + \omega_0^2\Delta t^2/4$ trên gấp đôi số bước, nên mức tăng sau \qty{10}{s} giảm từ 7,17 xuống 2,68. Nó tăng như $\mathrm{e}^{\omega_0^2\Delta t\,t}$, nên bước nhỏ hơn làm chậm mức tăng nhưng không bao giờ dừng được nó.
:::

::: figure fig:act-energy {fig=m3-03-energy width=1}
Dao động tử của @ex:act-two-rules, với các bước \qty{0.02}{s}. (a) Năng lượng chia cho giá trị ban đầu của nó, theo thời gian. Với quy tắc Euler nó tăng sau mỗi bước; với quy tắc nhảy cóc nó giữ ở 1. (b) Quy tắc nhảy cóc phóng to: năng lượng dao động nhẹ hai lần trong mỗi chu kì, và nằm trong khoảng một phần nghìn.
:::

Quy tắc nhảy cóc không giữ năng lượng một cách chính xác. Nó giữ chính xác một đại lượng gần đó (@exr:act-leapfrog-energy), nên sai số của nó không thể dồn lại từ bước này sang bước khác. Điều này đến từ nguồn gốc của nó: nó làm một tác dụng rời rạc dừng. Các quy tắc xây dựng theo cách này được gọi là bộ tích phân biến phân [@marsden2001]. Chúng là công cụ được chọn cho những lần chạy dài của các hành tinh và phân tử [@hairer2003]. Quy tắc nhảy cóc phải trả giá ở chu kì: tại $\Delta t = \qty{0.02}{s}$ nó dao động với chu kì \qty{1.99967}{s}, không phải \qty{2}{s} (@exr:act-leapfrog-period).

::: check chk:act-numerical
1. Tìm hiệu bậc hai $q_{k+1} - 2q_k + q_{k-1}$ của $q = t^2$ trên một lưới có bước $\Delta t$.
2. Trong @ex:act-grid-throw với $\Delta t = \qty{0.05}{s}$, việc nâng một điểm lên \qty{0.10}{m} làm $S_\mathrm{d}$ tăng bao nhiêu?
3. Dùng @eq:act-leapfrog cho quả bóng của @ex:act-grid-throw, từ $q_0 = 0$ và $q_1 = \qty{0.4415}{m}$. Tìm $q_2$, và so sánh nó với parabol tại $t = \qty{0.2}{s}$.
4. Vì sao hồi phục không thể tìm thấy đường đi thật của một dao động tử kéo dài \qty{1.2}{s}?
:::
