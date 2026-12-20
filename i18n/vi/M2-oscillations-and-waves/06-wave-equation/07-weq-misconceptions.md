---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/06-wave-equation/07-weq-misconceptions.md
source_hash: "d0f2a66c"
translator: agent:m1ch10
reviewed_by: ""
---

Năm [ý tưởng sai]{.idx key="quan niệm sai!về sóng trên một sợi dây"} về sóng trên một sợi dây là phổ biến, cả ở những sinh viên giải được các bài toán của chương này. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:weq-shake-harder (Rung mạnh hơn hay nhanh hơn thì xung đi nhanh hơn)
Tốc độ của một xung là $\sqrt{F_\mathrm{T}/\mu}$, và cả độ cao lẫn bề rộng của xung đều không có mặt trong đó (@eq:weq-speed). Một cú rung nhanh tạo ra một xung hẹp, và một cú rung lớn tạo ra một xung cao, nhưng cả hai chuyển động với cùng một tốc độ trên cùng một sợi dây (@sec:weq-dalembert, @fig:weq-predict). Chỉ sợi dây quyết định tốc độ: kéo nó căng hơn, hoặc dùng một sợi dây nhẹ hơn. Bước 8 của @lab:weq-pulse-speed kiểm tra điều này. Quy tắc này chỉ sai với một cú gảy lớn đến mức lực căng tăng theo nó (@sec:weq-linearity).
:::

::: misconception mis:weq-rope-moves-along (Sóng mang sợi dây đi theo nó)
Mỗi đoạn của một sợi dây chuyển động vuông góc với sợi dây và trở về chỗ của nó khi sóng đã đi qua (@sec:weq-harmonic, @fig:weq-piece-motion). Vòng được đánh dấu của @fig:weq-opening nâng lên và hạ xuống tại cùng một chỗ dọc theo lò xo. Cái chuyển động dọc theo sợi dây là hình dạng, và cùng với nó là năng lượng (Chương 7). Một sóng dọc làm các vòng chuyển động dọc theo lò xo, nhưng tới lui quanh chỗ của chúng, chứ không đi theo sóng (@fig:weq-two-kinds).
:::

::: misconception mis:weq-high-frequency-faster (Sóng có tần số cao hơn đi nhanh hơn, vì $v = f\lambda$)
Hệ thức $v = f\lambda$ liên hệ ba đại lượng. Nó không nói đại lượng nào cố định. Trên một sợi dây, sợi dây cố định $v$, còn bàn tay rung nó cố định $f$. Một tần số cao hơn cho một bước sóng ngắn hơn, và $f\lambda$ giữ nguyên (@sec:weq-harmonic, @eq:weq-omega-vk, @ex:weq-shake). Trên một chuỗi hạt, tốc độ có phụ thuộc vào tần số, nhưng theo chiều ngược lại: một sóng có tần số cao hơn thì chậm hơn, như @fig:weq-chain-dispersion cho thấy (@sec:weq-continuum). Chương 10 nghiên cứu các môi trường trong đó tốc độ phụ thuộc vào tần số.
:::

::: misconception mis:weq-pulses-bounce (Hai xung gặp nhau thì bật ra khỏi nhau)
Phương trình sóng là tuyến tính, nên tại mọi thời điểm sợi dây là tổng của hai xung (@sec:weq-linearity). Trong @fig:weq-pass-through, một xung cao và hẹp gặp một xung rộng, và mỗi xung đi ra ở phía bên kia với hình dạng và tốc độ của chính nó. Nếu chúng bật ra, xung cao sẽ quay trở lại bên trái. Với hai xung cùng hình dạng và cùng kích thước, hai hình ảnh trông giống nhau, nên chỉ các xung có hình dạng khác nhau mới phân biệt được chúng.
:::

::: misconception mis:weq-energy-gone (Khi hai xung triệt tiêu nhau, năng lượng của chúng mất đi)
Trong @fig:weq-misc-cancel, một xung hướng lên và chính xung đó lộn ngược gặp nhau. Tại một thời điểm, sợi dây nằm thẳng, nên nó không có thế năng. Nhưng nó không đứng yên. Vận tốc của tổng là tổng các vận tốc (@sec:weq-linearity). Tại mỗi điểm, hai xung làm sợi dây chuyển động theo cùng một chiều: xuống ở bên trái điểm giữa và lên ở bên phải. Vậy tại thời điểm đó toàn bộ năng lượng là động năng. Một lúc sau sợi dây lại cong, và hai xung đi ra với toàn bộ năng lượng của chúng. @exr:weq-hammer-energy tìm thấy cùng sự chia sẻ giữa động năng và thế năng trên một sợi dây bị gõ.
:::

::: figure fig:weq-misc-cancel {fig=m2-06-misc-cancel width=0.8}
Một xung hướng lên chuyển động sang phải và chính xung đó lộn ngược chuyển động sang trái, tại ba thời điểm $t_1$, $t_2$ và $t_3$. Tại $t_2$ chúng chồng khít lên nhau và sợi dây nằm thẳng. Các mũi tên trên sợi dây cho biết vận tốc của nó tại thời điểm đó.
:::
