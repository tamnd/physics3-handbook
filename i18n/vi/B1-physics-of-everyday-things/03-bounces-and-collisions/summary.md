---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/summary.md
source_hash: "b5ab0268"
translator: agent
reviewed_by: ""
---

- Đo độ nảy. Mỗi môn thể thao quy định độ nảy của quả bóng của mình bằng một phép thử thả rơi lên một bề mặt được chỉ định, và khi không có không khí, phép thử cho $e = \sqrt{h_1/h_0}$ (@eq:e-from-heights). Giá trị của $e$ thuộc về cả quả bóng lẫn bề mặt, và quả bóng giữ lại phần $e^2$ động năng của nó. Quy định của môn bóng quần có hai nhiệt độ, và quả bóng ấm phải nảy cao gấp khoảng hai lần. Với các sai số độc lập của hai độ cao, $\sigma_e/e$ bằng một nửa căn của tổng bình phương các sai số tương đối (@eq:bnc-e-heights-unc); một sai số thang đo chung cho cả hai độ cao thì triệt tiêu. Với một quả bóng nhẹ, lực cản làm giảm tốc độ tại sàn (@eq:bnc-fall-drag) và độ cao nảy lên (@eq:bnc-rise-drag), nên $\sqrt{h_1/h_0}$ nhỏ hơn giá trị $e$ thật. Với một quả bóng bàn thả từ $\qty{305}{mm}$ và nảy lên tới $\qty{250}{mm}$, nó là $0{,}905$ thay vì $0{,}941$. Các tiếng cạch của các lần nảy cho $e$ ở mỗi tốc độ va chạm (@sec:bnc-measuring-e).
- Năng lượng đi đâu. Trong mô hình lò xo và bộ giảm chấn, một quả bóng tuân theo $m\ddot x = -kx - b\dot x$ trong khi nó chạm sàn (@eq:bnc-spring-damper). Với $\gamma < 2\omega_0$, thời gian tiếp xúc là nửa chu kì, $t_\mathrm{c} = \pi/\omega_\mathrm{d}$ (@eq:bnc-contact-time), và $e = \exp(-\pi\gamma/(2\omega_\mathrm{d}))$ (@eq:bnc-damper-e); trong mô hình này không đại lượng nào phụ thuộc vào tốc độ. Một quả bóng quần vợt có $t_\mathrm{c} \approx \qty{5}{ms}$ và một lực đỉnh cỡ vài trăm lần trọng lượng của nó. Lực của mô hình nhảy vọt lúc chạm và âm ở gần cuối, điều mà một quả bóng thật không làm. Vòng của lực theo độ nén chứa năng lượng mất đi $(1 - e^2)\frac12 mv^2$ (@eq:bnc-loop-area), và phần lớn năng lượng này trở thành nội năng của cao su. Với một tiếp xúc Hertz, $F = Kx^{3/2}$ (@eq:bnc-hertz) và $t_\mathrm{c} \propto v^{-1/5}$ (@eq:bnc-hertz-time). Một quả bóng quần lạnh hầu như không nảy vì cao su của nó biến phần lớn công của mỗi lần nén thành nội năng. Việc làm ấm làm giảm các mất mát của cao su, còn không khí bên trong quyết định rất ít phần mất mát. Một trăm cú đánh mạnh có thể làm quả bóng ấm lên tới khoảng $\qty{19}{K}$ (@sec:bnc-where-energy-goes).
- Xoáy và góc. Đáy của một quả bóng trượt dọc sàn với tốc độ $u = v_x - R\omega$ (@eq:bnc-slip-speed). Mômen động lượng quanh điểm tiếp xúc trước và sau một lần tiếp xúc ngắn là như nhau. Vì vậy một quả bóng đặc lăn khi rời đi có $v_x' = (5v_x + 2a)/7$ (@eq:bnc-roll-speed), và một quả bóng không xoáy giữ lại $5/7$ tốc độ dọc sàn của nó, dù $\mu$ và $e$ là bao nhiêu. Điều này chỉ đúng nếu $|u| \le \frac72\mu(1 + e)v_y$ (@eq:bnc-roll-condition); nếu không, quả bóng trượt trong suốt lần tiếp xúc (@eq:bnc-slide). Một quả bóng có $I = \kappa mR^2$ và không xoáy giữ lại $1/(1 + \kappa)$. Xoáy lên làm một quả bóng rời đi nhanh hơn và thấp hơn; xoáy xuống làm nó rời đi chậm hơn và dốc hơn. Trong mô hình của Garwin, một quả bóng siêu nảy đảo chiều trượt, $u' = -u$, và không mất năng lượng, nên khi không xoáy nó giữ lại $3/7$ tốc độ dọc sàn của nó và rời đi với xoáy lên (@eq:bnc-superball). Các quả bóng thật bám và biến dạng, điều này làm các con số thay đổi vài phần trăm (@sec:bnc-spin-and-angle).
- Gậy và vợt. Một quả bóng đập vào một thanh được giữ tại một điểm quay cho xung lượng $J_\mathrm{P} = J(mdq/I_\mathrm{P} - 1)$ tại điểm quay (@eq:bnc-hand-impulse). Xung lượng này bằng không tại tâm va chạm, $q_\mathrm{c} = I_\mathrm{P}/(md)$ (@eq:bnc-percussion), nằm ở $2L/3$ với một thanh đồng chất được giữ ở một đầu và dịch đi khi bàn tay dịch đi. Trong lần tiếp xúc ngắn, một cây gậy hoạt động như một vật tự do có khối lượng hiệu dụng $m/(1 + ms^2/I_\mathrm{cm})$ tại điểm đánh (@eq:bnc-effective-mass). Một cú đánh tại một nút của mode uốn thứ nhất, ở $0{,}224L$ từ mỗi đầu của một thanh đồng chất, không kích thích dao động nào của mode đó. Điểm ngọt là vùng gần các điểm này, nơi một cú đánh cho cảm giác tốt nhất và đưa quả bóng đi tốt. Trên một cây gậy nó rộng khoảng $\qty{3}{cm}$, và trên một cây vợt các điểm này nằm xa nhau hơn (@sec:bnc-bats-and-rackets).
- Các quả bóng xếp chồng. Nếu quả bóng lớn nảy khỏi sàn trước khi nó gặp quả bóng nhỏ, và cả hai va chạm có cùng $e$, quả bóng trên rời đi với $v_\mathrm{top} = v\,(e(2 + e) - r)/(1 + r)$ (@eq:bnc-stack) và nảy lên tới $H$ của @eq:bnc-stack-height. Với $e = 1$ và $r \to 0$, giá trị này là $3v$ và $9h$, và $n$ quả bóng đàn hồi cho $(2^n - 1)v$. Một chồng bóng thật đạt ít hơn, do các mất mát, không khí, thứ tự của các va chạm và việc căn thẳng hàng. Một quả bóng bàn đặt trên một quả bóng rổ thả từ $\qty{1}{m}$ nảy lên tới $\qty{8.89}{m}$ trong mô hình đàn hồi không có không khí, tới $\qty{4.47}{m}$ khi có không khí, và tới $\qty{3.11}{m}$ với $e = 0{,}8$ và có không khí (@sec:bnc-stacked-balls).
- Bài thực hành. Một chiếc điện thoại ghi các tiếng cạch của một quả bóng quần thả từ $\qty{1.00}{m}$ ở ba nhiệt độ. Khoảng thời gian thứ nhất cho $e_0 = \tau_1\sqrt{g/(8h_0)}$ (@eq:bnc-e-first-interval), và các khoảng thời gian sau cho $e_n$ ở các tốc độ thấp hơn. Trong bản ghi mẫu mô phỏng, $e_0$ là $0{,}301$ ở $\qty{5}{°C}$, $0{,}381$ ở $\qty{22}{°C}$ và $0{,}539$ ở $\qty{45}{°C}$, mỗi giá trị $\pm 0{,}002$, nên năng lượng giữ lại ở một lần nảy tăng khoảng ba lần từ lạnh tới ấm (@lab:bnc-squash-sound).
- Các quan niệm sai. Một lần nảy kéo dài vài mili giây, không phải một khoảnh khắc. Giá trị của $e$ thuộc về va chạm và thay đổi theo tốc độ, bề mặt và nhiệt độ. Không quả bóng thật nào giữ được độ cao của mình. Điểm ngọt không phải là tâm của mặt lưới. Ma sát tại chỗ tiếp xúc làm thay đổi độ xoáy. Năng lượng mất đi trở thành nội năng và âm thanh, và nó làm quả bóng ấm lên (@sec:bnc-misconceptions).

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| hệ số phục hồi từ các độ cao, không có không khí | $e$ | $\sqrt{h_1/h_0}$ | $1$ |
| độ bất định tương đối của $e$ từ các độ cao | $\sigma_e/e$ | $\frac12\sqrt{(\sigma_1/h_1)^2 + (\sigma_0/h_0)^2}$ | $1$ |
| tốc độ tại sàn khi có lực cản | $v$ | $v_t\sqrt{1 - \mathrm{e}^{-2gh_0/v_t^2}}$ | $\mathrm{m/s}$ |
| độ cao nảy lên khi có lực cản | $h_1$ | $(v_t^2/2g)\ln(1 + v'^2/v_t^2)$ | $\mathrm{m}$ |
| thời gian tiếp xúc của mô hình tuyến tính | $t_\mathrm{c}$ | $\pi/\omega_\mathrm{d}$ | $\mathrm{s}$ |
| hệ số phục hồi của mô hình | $e$ | $\exp(-\pi\gamma/(2\omega_\mathrm{d}))$ | $1$ |
| năng lượng mất đi trong một lần nảy | $\oint F\,\mathrm{d}x$ | $(1 - e^2)\frac12 mv^2$ | $\mathrm{J}$ |
| thời gian tiếp xúc của một tiếp xúc Hertz | $t_\mathrm{c}$ | $\propto v^{-1/5}$ | $\mathrm{s}$ |
| tốc độ trượt của đáy quả bóng | $u$ | $v_x - R\omega$ | $\mathrm{m/s}$ |
| tốc độ của một quả bóng đặc lăn khi rời đi | $v_x'$ | $(5v_x + 2a)/7$ | $\mathrm{m/s}$ |
| điều kiện để lăn khi rời đi | $\lvert u \rvert$ | $\le \frac72\mu(1 + e)v_y$ | $\mathrm{m/s}$ |
| quả bóng siêu nảy không xoáy | $v_x'$ | $\frac37 v_x$ | $\mathrm{m/s}$ |
| xung lượng tại điểm quay | $J_\mathrm{P}$ | $J(mdq/I_\mathrm{P} - 1)$ | $\mathrm{N\,s}$ |
| tâm va chạm | $q_\mathrm{c}$ | $I_\mathrm{P}/(md)$ | $\mathrm{m}$ |
| khối lượng hiệu dụng tại điểm đánh | $m_\mathrm{eff}$ | $m/(1 + ms^2/I_\mathrm{cm})$ | $\mathrm{kg}$ |
| tốc độ của quả bóng trên cùng của một chồng bóng | $v_\mathrm{top}$ | $v\,(e(2 + e) - r)/(1 + r)$ | $\mathrm{m/s}$ |
| $e$ từ khoảng thời gian thứ nhất | $e_0$ | $\tau_1\sqrt{g/(8h_0)}$ | $1$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\sigma_e$ | độ bất định chuẩn của $e$ | @sec:bnc-measuring-e |
| $\sigma_0$ | độ bất định chuẩn của độ cao thả | @sec:bnc-measuring-e |
| $\sigma_1$ | độ bất định chuẩn của độ cao nảy lên | @sec:bnc-measuring-e |
| $v_t$ | tốc độ giới hạn của quả bóng | @sec:bnc-measuring-e |
| $v'$ | tốc độ của quả bóng ở cuối lần nảy | @sec:bnc-measuring-e |
| $x$ | độ nén, quãng đường tâm đã đi được từ lúc mới chạm | @sec:bnc-where-energy-goes |
| $k$ | độ cứng của lò xo của quả bóng mô hình | @sec:bnc-where-energy-goes |
| $b$ | hằng số của bộ giảm chấn của quả bóng mô hình | @sec:bnc-where-energy-goes |
| $\gamma$ | tốc độ tắt dần $b/m$ | @sec:bnc-where-energy-goes |
| $\omega_\mathrm{d}$ | tần số góc của dao động tắt dần | @sec:bnc-where-energy-goes |
| $t_\mathrm{c}$ | thời gian tiếp xúc của một lần nảy | @sec:bnc-where-energy-goes |
| $K$ | hằng số của định luật Hertz | @sec:bnc-where-energy-goes |
| $x_\mathrm{m}$ | độ nén lớn nhất | @sec:bnc-where-energy-goes |
| $v_x$ | tốc độ dọc sàn trước lần nảy | @sec:bnc-spin-and-angle |
| $v_y$ | tốc độ đi xuống trước lần nảy | @sec:bnc-spin-and-angle |
| $a$ | tốc độ của vành $R\omega$, dương với xoáy lên | @sec:bnc-spin-and-angle |
| $u$ | tốc độ trượt của đáy quả bóng, $v_x - a$ | @sec:bnc-spin-and-angle |
| $J_x$ | xung lượng ma sát của sàn | @sec:bnc-spin-and-angle |
| $J_y$ | xung lượng pháp tuyến của sàn | @sec:bnc-spin-and-angle |
| $\kappa$ | tỉ số $I/(mR^2)$ | @sec:bnc-spin-and-angle |
| $q$ | khoảng cách từ điểm đánh tới bàn tay | @sec:bnc-bats-and-rackets |
| $d$ | khoảng cách từ khối tâm tới bàn tay | @sec:bnc-bats-and-rackets |
| $J_\mathrm{P}$ | xung lượng tại bàn tay | @sec:bnc-bats-and-rackets |
| $I_\mathrm{P}$ | mômen quán tính quanh bàn tay | @sec:bnc-bats-and-rackets |
| $q_\mathrm{c}$ | khoảng cách từ tâm va chạm tới bàn tay | @sec:bnc-bats-and-rackets |
| $s$ | khoảng cách từ điểm đánh tới khối tâm | @sec:bnc-bats-and-rackets |
| $m_\mathrm{eff}$ | khối lượng hiệu dụng của một cây gậy tại điểm đánh | @sec:bnc-bats-and-rackets |
| $M$ | khối lượng của quả bóng lớn | @sec:bnc-stacked-balls |
| $m$ | khối lượng của quả bóng nhỏ | @sec:bnc-stacked-balls |
| $r$ | tỉ số khối lượng $m/M$ | @sec:bnc-stacked-balls |
| $v_\mathrm{top}$ | tốc độ của quả bóng trên cùng sau va chạm | @sec:bnc-stacked-balls |
| $H$ | độ cao nảy lên của quả bóng trên cùng | @sec:bnc-stacked-balls |
| $\tau_n$ | thời gian giữa tiếng cạch $n$ và tiếng cạch $n + 1$ | @sec:bnc-sound-lab |
| $e_0$ | hệ số phục hồi của lần nảy thứ nhất | @sec:bnc-sound-lab |
