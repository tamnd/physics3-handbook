---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/13-second-order/07-sod-misconceptions.md
source_hash: "f7cf9b8f"
translator: agent
reviewed_by: ""
---

::: misconception mis:sod-own-frequency (Một dao động tử cưỡng bức chuyển động ở tần số riêng của nó)
Sau khi phần chuyển tiếp đã tắt, một dao động tử cưỡng bức chuyển động ở tần số của lực cưỡng bức, bất kể tần số riêng của nó là bao nhiêu. Tần số riêng chỉ thể hiện trong phần chuyển tiếp, tạo phách với lực cưỡng bức lúc đầu, và trong độ lớn của dao động ổn định, qua đường cong cộng hưởng. Xem @sec:sod-driven và @fig:sod-driven-start.
:::

::: misconception mis:sod-in-phase (Khi cộng hưởng, đáp ứng cùng pha với lực cưỡng bức)
Tại $\omega = \omega_0$ độ dời trễ sau lực đúng một phần tư dao động, $\varphi = \pi/2$, với mọi độ cản. Chính vận tốc mới cùng pha với lực ở đó, và vì vậy lực cưỡng bức cấp năng lượng với tốc độ lớn nhất. Xem @sec:sod-resonance và @fig:sod-resonance.
:::

::: misconception mis:sod-damping-frequency (Độ cản làm tần số giảm nhiều)
Tần số của một dao động tắt dần là $\omega_\mathrm{d} = \sqrt{\omega_0^2 - \gamma^2}$, nên độ dịch là bậc hai theo $\gamma/\omega_0$. Một chiếc ô tô có dao động mất 85 phần trăm độ cao trong mỗi chu kì vẫn dao động ở 0,957 tần số riêng của nó. Độ cản thể hiện ở biên độ từ lâu trước khi nó thể hiện ở chu kì. Xem @sec:sod-damped và @ex:sod-car.
:::

::: misconception mis:sod-skip-transient (Có thể bỏ phần chuyển tiếp ngay từ đầu)
Chỉ riêng trạng thái ổn định không thỏa mãn vị trí và vận tốc ban đầu; phần chuyển tiếp là cái làm chuyển động bắt đầu đúng chỗ của nó. Nó tắt với tốc độ $\gamma$, nên với độ cản nhẹ nó kéo dài nhiều dao động, và một hệ có $Q$ cỡ hàng nghìn có thể mất nhiều giây mới ổn định. Xem @sec:sod-driven, @eq:sod-general-driven và @ex:sod-steady.
:::

::: misconception mis:sod-infinite (Không có cản thì đáp ứng khi cộng hưởng là vô hạn)
Công thức của $X$ tăng không giới hạn tại $\omega_0$ khi $\gamma$ tiến tới không, nhưng một hệ thật luôn có một chút cản, và dao động của nó chỉ tăng cho đến khi các tổn hao, tăng theo biên độ, cân bằng với lực cưỡng bức. Từ lâu trước đó, một dao động lớn đã ra khỏi vùng mà phương trình còn tuyến tính. Xem @sec:sod-resonance và @sec:sod-superposition.
:::

::: misconception mis:sod-chance (Lò xo và mạch RLC giống nhau một cách ngẫu nhiên)
Cả hai đều dự trữ một năng lượng chuyển động, $\tfrac{1}{2}m\dot x^2$ hoặc $\tfrac{1}{2}L\dot q^2$, và một năng lượng vị trí, $\tfrac{1}{2}kx^2$ hoặc $q^2/(2C)$, và cả hai đều mất năng lượng tỉ lệ với bình phương của một tốc độ. Cùng một cách tính sổ sách cho cùng một phương trình, và vì vậy bài thực hành đo một mạch điện để hiểu về lò xo. Xem @sec:sod-damped và @lab:sod-rc-rlc.
:::
