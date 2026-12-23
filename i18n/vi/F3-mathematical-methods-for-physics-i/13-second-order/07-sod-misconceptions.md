---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/13-second-order/07-sod-misconceptions.md
source_hash: "7c9f855d"
translator: agent
reviewed_by: ""
---

Phần lớn sáu quan niệm này sinh ra vì chỉ nhìn một phần của bản ghi: thấy đoạn đầu mà quên đoạn cuối, hoặc thấy độ cao của dao động mà quên thời điểm của nó. Với mỗi quan niệm, hãy tìm xem phần nào của bản ghi đã bị bỏ quên.

::: misconception mis:sod-own-frequency (Một dao động tử cưỡng bức chuyển động ở tần số riêng của nó)
Sau khi phần chuyển tiếp đã tắt, một dao động tử cưỡng bức chuyển động ở tần số của lực cưỡng bức, dù tần số riêng là bao nhiêu. Tần số riêng chỉ lộ ra ở hai chỗ. Nó có mặt trong phần chuyển tiếp, phần tạo phách với lực cưỡng bức lúc đầu, và nó quyết định độ lớn của dao động ổn định qua đường cong cộng hưởng. Xem @sec:sod-driven và @fig:sod-driven-start.
:::

::: misconception mis:sod-in-phase (Khi cộng hưởng, đáp ứng cùng pha với lực cưỡng bức)
Tại $\omega = \omega_0$ độ dịch chuyển trễ sau lực đúng một phần tư dao động, $\varphi = \pi/2$, với mọi độ cản. Đại lượng cùng pha với lực ở đó là vận tốc, không phải độ dịch chuyển. Lực luôn đẩy theo chiều chuyển động, nên lực cưỡng bức cấp năng lượng với công suất lớn nhất. Xem @sec:sod-resonance và @fig:sod-resonance.
:::

::: misconception mis:sod-damping-frequency (Độ cản làm tần số giảm nhiều)
Tần số của một dao động tắt dần là $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, nên độ lệch tần số chỉ là bậc hai theo $\gamma/\omega_0$. Một chiếc ô tô có dao động mất 85 phần trăm độ cao trong mỗi chu kì vẫn dao động ở 0,957 lần tần số riêng. Khi cản còn yếu, bạn đã thấy nó ở biên độ mà chưa thấy gì ở chu kì. Xem @sec:sod-damped và @ex:sod-car.
:::

::: misconception mis:sod-skip-transient (Có thể bỏ phần chuyển tiếp ngay từ đầu)
Chỉ riêng trạng thái ổn định thì không khớp với vị trí và vận tốc ban đầu. Phần chuyển tiếp bù vào chỗ chênh lệch, để chuyển động bắt đầu đúng như thực tế. Phần này tắt với tốc độ $\gamma$, nên khi cản yếu nó kéo dài nhiều dao động, và một hệ có $Q$ cỡ hàng nghìn có thể mất nhiều giây mới ổn định. Xem @sec:sod-driven, @eq:sod-general-driven và @ex:sod-steady.
:::

::: misconception mis:sod-infinite (Không có cản thì đáp ứng khi cộng hưởng là vô hạn)
Công thức của $X$ tăng không giới hạn tại $\omega_0$ khi $\gamma$ tiến tới không, nhưng một hệ thật luôn có cản. Tổn hao tăng theo biên độ, và dao động thôi lớn thêm khi tổn hao bằng năng lượng mà lực cưỡng bức cấp vào. Thường thì trước lúc đó, một dao động lớn đã ra khỏi vùng mà phương trình còn tuyến tính. Xem @sec:sod-resonance và @sec:sod-superposition.
:::

::: misconception mis:sod-chance (Lò xo và mạch RLC giống nhau một cách ngẫu nhiên)
Cả hai đều dự trữ một năng lượng chuyển động, $\tfrac{1}{2}m\dot x^2$ hoặc $\tfrac{1}{2}L\dot q^2$, và một năng lượng vị trí, $\tfrac{1}{2}kx^2$ hoặc $q^2/(2C)$. Cả hai đều mất năng lượng với công suất tỉ lệ với bình phương của $\dot x$ hoặc $\dot q$. Viết độ biến thiên năng lượng cho mỗi hệ, bạn được cùng một phương trình. Vì vậy, đo một mạch điện trong bài thực hành cũng là tìm hiểu về lò xo. Xem @sec:sod-damped và @lab:sod-rc-rlc.
:::
