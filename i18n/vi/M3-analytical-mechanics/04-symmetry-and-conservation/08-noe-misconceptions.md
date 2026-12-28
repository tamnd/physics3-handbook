---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/04-symmetry-and-conservation/08-noe-misconceptions.md
source_hash: "c6ec2729"
translator: agent:m1ch12
reviewed_by: ""
---

Sáu [quan niệm sai]{.idx key="quan niệm sai!về đối xứng và bảo toàn"} về đối xứng và đại lượng bảo toàn khá phổ biến, kể cả ở những người học đã làm được các ví dụ của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:noe-no-friction (Không có ma sát thì năng lượng luôn được bảo toàn)
Hạt cườm trên vòng quay trượt không ma sát, vậy mà năng lượng của nó vẫn lên xuống \qty{8.8}{mJ} trong mỗi lần dao động (@ex:noe-hoop-energy). Động cơ giữ tốc độ góc thực hiện công lên nó qua dây. Cái không đổi là hàm năng lượng $h$, vì $t$ vắng mặt trong $\mathcal{L}$ (@sec:noe-energy). Khi không có ma sát, năng lượng chỉ được giữ khi các liên kết đứng yên.
:::

::: misconception mis:noe-symmetric-path (Có đại lượng bảo toàn nghĩa là quỹ đạo đối xứng)
Cái bát như cũ sau mọi phép quay quanh trục của nó, nhưng quỹ đạo của viên bi là một hình hoa thị, không phải đường tròn (@fig:noe-opening). Một đối xứng của hàm Lagrange biến một quỹ đạo thật thành một quỹ đạo thật khác; nó không làm mỗi quỹ đạo đối xứng. Đĩa trượt của @ex:noe-puck giữ $L_z$, vậy mà elip của nó nghiêng $7{,}6^\circ$. Chỉ phép quay nửa vòng giữ nó như cũ (@sec:noe-hidden).
:::

::: misconception mis:noe-separate-law (Bảo toàn động lượng là một định luật riêng của tự nhiên)
Trong cơ học Newton, động lượng được giữ vì các lực đi thành từng cặp bằng nhau và ngược chiều. Với hàm Lagrange, nó được giữ vì phép dời cả hệ không làm thay đổi gì (@sec:noe-translations). Cùng định lí đó cho mômen động lượng từ các phép quay và hàm năng lượng từ các phép dời theo thời gian (@sec:noe-theorem). Ba định luật là ba trường hợp của một quy tắc.
:::

::: misconception mis:noe-constant-velocity (Tọa độ cyclic có vận tốc không đổi)
Cái không đổi là động lượng $p_j$, không phải tốc độ biến thiên $\dot q_j$. Góc của viên bi quanh cái bát là tọa độ cyclic, và $p_\phi = m\rho^2\dot\phi$ giữ cố định. Tốc độ biến thiên $\dot\phi$ tăng khi viên bi trượt lại gần trục (@sec:noe-cyclic). Chỉ khi $p_j$ bằng $\dot q_j$ nhân một hằng số, như với hạt tự do trong tọa độ Descartes, thì tốc độ biến thiên mới cố định.
:::

::: misconception mis:noe-only-space-time (Mọi định luật bảo toàn đều đến từ một đối xứng của không gian hay thời gian)
Đĩa trượt trên lò xo giữ $A_{xy}$, và họ biến đổi cho nó dời mỗi điểm một lượng phụ thuộc vào vận tốc của điểm đó (@sec:noe-hidden). Bài toán Kepler giữ vectơ Runge-Lenz theo cùng cách. Không họ nào trong hai họ đó là phép dời, phép quay hay phép dời theo thời gian. Các phép dời, phép quay và phép dời theo thời gian cho những đại lượng bảo toàn thường gặp nhất, nhưng không cho tất cả.
:::

::: misconception mis:noe-unchanged-lagrangian (Định lí Noether cần một hàm Lagrange hoàn toàn không đổi)
Một hàm Lagrange thay đổi một đạo hàm toàn phần là đủ. Nâng một quả bóng đang bay làm $\mathcal{L}$ thay đổi $-mg\varepsilon$, tức tốc độ biến thiên của $-mg\varepsilon t$, và định lí giữ $m\dot z + mgt$ (@eq:noe-fall). Một phép đổi vận tốc làm thay đổi động năng, và định lí giữ vị trí ban đầu của khối tâm (@ex:noe-boost trong @sec:noe-theorem).
:::
