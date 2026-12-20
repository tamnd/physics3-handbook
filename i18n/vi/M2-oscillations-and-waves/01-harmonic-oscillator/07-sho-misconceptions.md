---
title: Các quan niệm sai
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/07-sho-misconceptions.md
source_hash: "71fd7d7a"
translator: agent:m1ch10
reviewed_by: ""
---

Năm [ý tưởng sai]{.idx key="quan niệm sai!về dao động tử"} về dao động tử là phổ biến, cả ở những sinh viên giải được các bài toán của chương này. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:sho-larger-swing-longer (Dao động lớn hơn thì lâu hơn)
Một dao động lớn hơn có quãng đường dài hơn, nhưng lực tại mỗi điểm cũng lớn hơn theo cùng tỉ lệ, và hai hiệu ứng triệt tiêu nhau. Trên một lò xo tuyến tính, chu kì hoàn toàn không phụ thuộc vào biên độ. Một lần kéo lớn gấp đôi cho cùng một đường cong cao gấp đôi, với các điểm không tại cùng các thời điểm (@fig:sho-scaling, @sec:sho-restoring-force). Ý tưởng này đúng với một con lắc, vì lực của nó không tuyến tính theo góc, nhưng hiệu ứng nhỏ: ở $60^\circ$ chu kì dài hơn 7 phần trăm so với một dao động nhỏ (@ex:sho-pendulum-60, @fig:sho-pendulum-amplitude).
:::

::: misconception mis:sho-force-at-middle (Lực lớn nhất ở giữa, nơi tốc độ lớn nhất)
Lực của lò xo là $-kx$. Nó bằng không ở giữa, tại $x = 0$, và có độ lớn lớn nhất tại các điểm quay lui (@eq:sho, @sec:sho-restoring-force). Tốc độ thì ngược lại: lớn nhất ở giữa và bằng không tại các điểm quay lui, như @eq:sho-energy cho thấy. @fig:sho-misc-speed-force vẽ hai đại lượng này theo vị trí. Lực không đi theo tốc độ. Nó đi theo độ dịch chuyển và làm thay đổi tốc độ: nó làm vật nhanh lên trên đường về giữa và chậm lại trên đường đi ra.
:::

::: figure fig:sho-misc-speed-force {fig=m2-01-misc-speed-force width=0.8}
Tốc độ và lực của một dao động tử theo vị trí của nó, mỗi đại lượng tính theo phần của giá trị lớn nhất của nó. Các dấu chấm đánh dấu điểm giữa và hai điểm quay lui.
:::

::: misconception mis:sho-turning-point-at-rest (Tại một điểm quay lui gia tốc bằng không, vì vật đứng yên)
Tại một điểm quay lui vận tốc bằng không trong một khoảnh khắc, nhưng nó đang thay đổi nhanh nhất: từ một vận tốc hướng về điểm quay lui sang một vận tốc hướng ra xa nó. Gia tốc là $-\omega_0^2 x$, có độ lớn lớn nhất tại $x = \pm A$ (@eq:sho-velocity, @sec:sho-solution). Trong @fig:sho-xva, đường nét đứt thứ hai cắt vận tốc tại không và gia tốc tại đỉnh của nó. Một vật đứng yên trong một khoảnh khắc không phải là một vật ở trạng thái cân bằng. Một điện thoại ở điểm thấp nhất của dao động cho gia tốc lớn nhất, như trong @fig:sho-opening.
:::

::: misconception mis:sho-phase-angle (Pha ban đầu là một góc trong không gian)
Một vật trên lò xo chuyển động trên một đường thẳng, và không có gì trong nó quay. Pha ban đầu là một thời gian, đo bằng đơn vị $T/2\pi$: nó cho biết khi nào vật tới $x = +A$ (@sec:sho-solution). Bốn chuyển động của @fig:sho-phase-family có cùng quỹ đạo và chỉ khác nhau về thời điểm. Góc trong đường tròn tham chiếu (@fig:sho-circle) và góc của mũi tên trong mặt phẳng phức (@sec:sho-complex) là các hình ảnh của thời gian này, không phải các hướng trong phòng. Một con lắc thì có quay, nhưng pha ban đầu của nó cũng không phải là góc của nó: góc của con lắc là $\theta$, và biên độ của nó là $\theta_0$.
:::

::: misconception mis:sho-heavy-faster (Một vật nặng hơn trên cùng lò xo dao động nhanh hơn, vì trọng lực kéo nó mạnh hơn)
Chu kì trên một lò xo là $2\pi\sqrt{m/k}$, không có $g$ trong đó (@eq:sho). Trọng lực tác dụng lên một vật treo làm dời vị trí cân bằng xuống một đoạn $mg/k$ và không làm gì khác (@der:sho-hanging, @fig:sho-hanging-spring). Một vật nặng hơn có quán tính lớn hơn với cùng lực lò xo, nên nó dao động chậm hơn. @lab:sho-phone-spring cho thấy điều này: $T^2$ tăng theo một đường thẳng với khối lượng treo (@fig:sho-lab-fit). Cùng một lò xo cho cùng một chu kì trên Mặt Trăng, và trên quỹ đạo, nơi @exr:sho-space-scale dùng nó để đo một khối lượng.
:::
