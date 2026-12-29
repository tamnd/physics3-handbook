---
title: Tóm tắt
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/summary.md
source_hash: "462c447a"
translator: agent
reviewed_by: ""
---

- Khối lượng và vị trí của khối lượng. Một vật nhỏ khối lượng $m$, cách trục quay một khoảng $r$, có mômen quán tính $I = m r^2$ (@sec:moi-mass-and-place, @eq:moi-point). Đơn vị của nó là kg m². Với nhiều vật nhỏ, hãy cộng các phần lại: $I = m_1 r_1^2 + m_2 r_2^2 + \dots$ (@eq:moi-sum). Khoảng cách được tính theo bình phương, nên khối lượng ở xa trục quay góp nhiều nhất.
- Một vật và một trục quay. $I$ thuộc về một vật cùng với một trục quay. Quả tạ đôi ở @ex:moi-dumbbell có \qty{0.18}{kg m^2} đối với trục ở giữa, và \qty{0.36}{kg m^2} đối với trục ở một đầu.
- Bảng mômen quán tính. @tbl:moi-shapes cho $I$ của các vật đồng chất (@sec:moi-shapes). Vòng mỏng có $m r^2$, đĩa đặc có $\frac{1}{2} m r^2$, quả cầu đặc có $\frac{2}{5} m r^2$, còn quả cầu rỗng thành mỏng có $\frac{2}{3} m r^2$. Thanh mỏng có $\frac{1}{12} m L^2$ đối với trung điểm, và $\frac{1}{3} m L^2$ đối với một đầu.
- Tỉ số $I/(m r^2)$. Tỉ số này không có đơn vị. Nó chỉ phụ thuộc vào cách khối lượng phân bố, không phụ thuộc vào khối lượng hay kích thước. Tỉ số bằng 1 với vòng và bằng 0,4 với quả cầu đặc. Lon đầy đồ uống loãng có tỉ số khoảng 0,04, vì đồ uống hầu như không quay.
- Định luật 2 Newton cho chuyển động quay. Mômen lực tổng truyền cho vật gia tốc góc theo $\tau_\text{net} = I\alpha$ (@sec:moi-second-law, @eq:moi-second-law). Định luật đúng cho vật rắn quay quanh một trục cố định, với $I$ và các mômen lực lấy đối với cùng trục đó. $I$ đóng vai trò mà khối lượng đóng trong $F_\text{net} = m a$.
- Bánh xe và vật treo. Vật khối lượng $m$ treo ở đầu sợi dây quấn quanh bánh xe bán kính $R$ rơi xuống với $a = m g/(m + I/R^2)$ (@eq:moi-pulley). Số hạng $I/R^2$ đóng vai trò một khối lượng thêm mà trọng lượng cũng phải làm tăng tốc. Lực căng $F_T$ nhỏ hơn $m g$ trong lúc vật tăng tốc.
- Chuyển động lăn. Vật lăn không trượt khi $v = \omega r$, và khi đó điểm ở đáy của vật đứng yên tức thời (@sec:moi-rolling, @eq:moi-rolling). Vật đang quay có $K_\text{rot} = \frac{1}{2} I\omega^2$ (@eq:moi-krot), còn vật đang lăn có $K = \frac{1}{2} m v^2 (1 + I/(m r^2))$.
- Tốc độ ở chân ván. Lăn từ trạng thái nghỉ xuống một độ cao $h$, vật đạt tốc độ $v = \sqrt{2 g h/(1 + I/(m r^2))}$ (@der:moi-rolling-speed, @eq:moi-rolling-speed). Khối lượng và bán kính triệt tiêu, chỉ còn lại $I/(m r^2)$. Trên mặt dốc nghiêng góc $\theta$, $a = g\sin\theta/(1 + I/(m r^2))$ (@eq:moi-slope-a).
- Cuộc đua. Vật có $I/(m r^2)$ nhỏ nhất thắng. Lon đầy về nhất, quả cầu đặc về nhì, còn lon rỗng và vòng về cuối, sát nhau. Hai lon có khối lượng phân bố theo cùng một cách thì về đích cùng lúc, dù khối lượng của chúng thế nào.
- Bài thực hành. Cho các vật đua từng cặp xuống tấm ván, và đo thời gian từ video. Các vật về đích theo thứ tự của $I/(m r^2)$, chứ không theo khối lượng (@sec:moi-race-lab, @lab:moi-race). Từ thời gian $t$ trên quãng đường $d$, @eq:moi-lab-ratio cho $I/(m r^2) = g\sin\theta\, t^2/(2 d) - 1$. Ở 30 khung hình mỗi giây, một khung hình kéo dài \qty{0.033}{s}. Lực cản lăn nhỏ và lực cản của không khí làm mọi giá trị đo được đều lớn. Lon rỗng nhẹ còn cho giá trị lớn hơn 1.
- Quan niệm sai. Vật nặng hơn không lăn nhanh hơn, và hai vật cùng khối lượng có thể có $I$ khác nhau (@sec:moi-misconceptions). Vật đang lăn còn có động năng của chuyển động quay, và điểm ở đáy của bánh xe đang lăn đứng yên tức thời.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I$ | mômen quán tính của một vật đối với một trục quay, tính bằng kg m² | @sec:moi-mass-and-place |
| $m$, $M$ | khối lượng của một vật nhỏ hoặc của cả vật, và khối lượng của bánh xe, tính bằng kg | @sec:moi-mass-and-place |
| $r$, $R$ | khoảng cách tới trục quay hoặc bán kính của một vật, và bán kính của bánh xe, tính bằng m | @sec:moi-mass-and-place |
| $L$ | chiều dài của thanh mỏng hoặc của tấm ván, tính bằng m | @sec:moi-shapes |
| $\tau_\text{net}$ | mômen lực tổng của các ngoại lực đối với trục quay, tính bằng N m | @sec:moi-second-law |
| $\alpha$ | gia tốc góc, tính bằng rad/s² | @sec:moi-second-law |
| $a$ | gia tốc của vật treo, hoặc của tâm vật đang lăn, tính bằng m/s² | @sec:moi-second-law |
| $F_T$ | lực căng của sợi dây, tính bằng N | @sec:moi-second-law |
| $g$ | gia tốc rơi tự do, \qty{9.81}{m/s^2} | @sec:moi-second-law |
| $v$, $\omega$ | tốc độ của tâm vật đang lăn, tính bằng m/s, và vận tốc góc của vật, tính bằng rad/s | @sec:moi-rolling |
| $K_\text{rot}$, $K$ | động năng quay, và toàn bộ động năng của vật đang lăn, tính bằng J | @sec:moi-rolling |
| $h$, $\theta$ | độ cao mà vật mất đi, tính bằng m, và góc của mặt dốc so với phương ngang | @sec:moi-rolling |
| $d$ | quãng đường mà vật lăn dọc theo tấm ván, tính bằng m | @sec:moi-rolling |
| $t$ | thời gian vật lăn hết quãng đường $d$ từ trạng thái nghỉ, tính bằng s | @sec:moi-race-lab |
