---
title: Bài tập
source: content/E1-electricity-and-magnetism/09-magnetism-in-matter/exercises.md
source_hash: "bfc2b126"
translator: agent:e1ch03
reviewed_by: ""
---

::: exercise exr:mmt-coil-moment {level=1 kind=computation}
Một cuộn dây phẳng gồm 50 vòng, bán kính $\qty{2.0}{cm}$, mang dòng điện $\qty{0.30}{A}$. Tìm mômen của nó, và từ trường trên trục của nó ở cách tâm $\qty{20}{cm}$. So sánh từ trường này với từ trường của Trái Đất, khoảng $\qty{50}{\mu T}$.
:::

::: exercise exr:mmt-nickel {level=1 kind=computation}
Niken có khối lượng riêng $\qty{8908}{kg/m^3}$, khối lượng mol $\qty{58.69}{g/mol}$ và độ từ hoá bão hoà $\qty{4.85e5}{A/m}$ ở nhiệt độ phòng [@kittel2005]. Tìm mômen của một nguyên tử niken trong kim loại, tính theo magneton Bohr. So sánh nó với giá trị của sắt trong @est:mmt-iron-atom.
:::

::: exercise exr:mmt-toroid {level=1 kind=computation}
Một vòng sắt có bán kính trung bình $\qty{5.0}{cm}$ mang một cuộn dây 300 vòng với dòng điện $\qty{0.20}{A}$, @fig:mmt-exr-toroid. Lấy $\mu_r = 1500$. Tìm $H$, $B$ và $M$ trong sắt. Nếu không có sắt thì $B$ bằng bao nhiêu?
:::

::: figure fig:mmt-exr-toroid {fig=e1-09-exr-toroid width=0.5}
Một vòng sắt có bán kính trung bình $r$ với một cuộn dây quấn đều quanh toàn bộ vòng. Đường tròn nét đứt là đường đi dùng cho định luật Ampère. Chỉ một số vòng dây được vẽ.
:::

::: exercise exr:mmt-salt-cold {level=1 kind=computation}
Một muối thuận từ có $\chi_m = 3{,}0 \times 10^{-4}$ ở $\qty{300}{K}$. Tìm $\chi_m$ trong nitơ lỏng, ở $\qty{77}{K}$, nếu muối tuân theo định luật Curie. Ở $\qty{2}{K}$ trong từ trường $\qty{5}{T}$, định luật Curie có còn là một chỉ dẫn tốt không? (Xem @exr:mmt-two-state.)
:::

::: exercise exr:mmt-which-pole {level=1 kind=context}
Một dải bismut treo trên một sợi chỉ giữa hai cực của một nam châm điện mạnh, gần một cực. Bạn đảo chiều dòng điện trong cuộn dây, để hai cực đổi chỗ cho nhau. Dải bismut có chuyển động theo hướng ngược lại không? Giải thích bằng @eq:mmt-force-linear.
:::

::: exercise exr:mmt-orientation {level=2 kind=derivation}
Các mômen có độ lớn $m$ hướng theo mọi phương với cơ hội như nhau. Chứng minh rằng giá trị trung bình của $\cos^2\theta$, với $\theta$ là góc với từ trường, bằng $1/3$. Dùng dải của mặt cầu nằm giữa $\theta$ và $\theta + \mathrm{d}\theta$ trong @fig:mmt-exr-orientation, có diện tích bằng một phần $\tfrac12\sin\theta\,\mathrm{d}\theta$ của mặt cầu. Sau đó dùng kết quả này để giải thích thừa số $1/3$ trong @eq:mmt-curie: trong từ trường yếu, cơ hội của mỗi phương được nhân với $1 + mB\cos\theta/(k_\mathrm{B}T)$.
:::

::: figure fig:mmt-exr-orientation {fig=e1-09-exr-orientation width=0.5}
Các phương của một mômen biểu diễn bằng các điểm của một mặt cầu, với $\mathbf{B}$ dọc theo trục. Dải tô màu chứa các phương nằm giữa $\theta$ và $\theta + \mathrm{d}\theta$. Dải được vẽ rộng hơn so với $\mathrm{d}\theta$.
:::

::: exercise exr:mmt-liquid-oxygen {level=2 kind=computation}
Ôxi lỏng có $\chi_m = 3{,}9 \times 10^{-3}$ và khối lượng riêng $\qty{1141}{kg/m^3}$. Một dòng ôxi lỏng được rót vào giữa hai cực của một nam châm điện, @fig:mmt-exr-lox. Tìm giá trị của $B\,|\mathrm{d}B/\mathrm{d}z|$ tại đó lực từ lên chất lỏng bằng trọng lượng của nó. So sánh với giá trị của nước trong @ex:mmt-frog, và giải thích vì sao một nam châm của phòng thí nghiệm ở trường có thể giữ ôxi lỏng mà không giữ được nước.
:::

::: figure fig:mmt-exr-lox {fig=e1-09-exr-lox width=0.5}
Ôxi lỏng được rót vào giữa hai cực của một nam châm điện. Một phần của dòng chất lỏng ở lại trong khe, nơi từ trường mạnh. Hình phác hoạ, không theo tỉ lệ.
:::

::: exercise exr:mmt-two-state {level=3 kind=computation}
Trong mô hình hai trạng thái của @der:mmt-curie, lấy các mômen bằng một magneton Bohr. (a) Tìm $x = mB/(k_\mathrm{B}T)$ và $\tanh x$ ở $\qty{5}{T}$ và $\qty{300}{K}$, và ở $\qty{5}{T}$ và $\qty{2}{K}$. (b) Định luật Curie, dùng $\tanh x \approx x$, cho độ từ hoá lớn hơn giá trị thật bao nhiêu lần ở $\qty{2}{K}$? (c) @fig:mmt-exr-two-state vẽ $\tanh x$ và $x$. Dựa vào đồ thị, giải thích vì sao độ từ hoá của một chất thuận từ bão hoà trong từ trường mạnh ở nhiệt độ thấp.
:::

::: figure fig:mmt-exr-two-state {fig=e1-09-exr-two-state width=0.6}
Mômen trung bình dọc theo từ trường trong mô hình hai trạng thái, $\tanh x$, và định luật Curie, đường nét đứt $x$. Các chấm ở $x = 1{,}68$.
:::

::: exercise exr:mmt-lab-moment {level=2 kind=data}
Giả sử trong @lab:mmt-magnet-moment bạn đọc được, sau khi trừ nền, $\qty{370}{\mu T}$ tại $z = \qty{6.0}{cm}$ và $\qty{46}{\mu T}$ tại $z = \qty{12.0}{cm}$, là trung bình của hai mặt. (a) Hai số đọc có phù hợp với sự giảm theo $1/z^3$ không? (b) Tìm $m$ từ số đọc tại $\qty{6.0}{cm}$. (c) Nam châm là một đĩa đường kính $\qty{10}{mm}$ và dày $\qty{5.0}{mm}$. Tìm $M$ và $\mu_0 M$. (d) Vị trí của cảm biến không chắc chắn trong phạm vi $\qty{5}{mm}$. $m$ không chắc chắn đến mức nào? Hãy dùng số đọc của chính bạn nếu bạn đã làm thí nghiệm.
:::

::: exercise exr:mmt-loop-area {level=2 kind=computation}
@fig:mmt-exr-loop-area cho thấy một mô hình chu trình từ trễ của một loại thép, vẽ trên một lưới. Ước lượng diện tích của chu trình bằng cách đếm ô vuông, và tìm năng lượng biến thành nhiệt trong mỗi mét khối thép mỗi chu kì. Một lõi $\qty{2.0}{kg}$ bằng thép này, với khối lượng riêng $\qty{7650}{kg/m^3}$, tổn hao bao nhiêu công suất ở 50 chu kì mỗi giây?
:::

::: figure fig:mmt-exr-loop-area {fig=e1-09-exr-loop-area width=1}
Một mô hình chu trình từ trễ của một loại thép, trên một lưới ô vuông rộng $\qty{20}{A/m}$ và cao $\qty{0.25}{T}$. Đây là một mô hình, không phải một phép đo.
:::

::: exercise exr:mmt-gap-design {level=2 kind=computation}
Trong nam châm điện của @ex:mmt-gap, khe nào cho $B = \qty{0.50}{T}$ với cùng cuộn dây và dòng điện? Dòng điện nào cho $\qty{0.50}{T}$ với khe $\qty{2.0}{mm}$?
:::

::: exercise exr:mmt-ring-magnet {level=3 kind=derivation}
Một nam châm vĩnh cửu hình vòng xuyến có chiều dài trung bình $\ell$ có một khe mỏng rộng $g$ và không có cuộn dây. Độ từ hoá $M$ của nó cố định. Dùng định luật Ampère cho $\mathbf{H}$ khi không có dòng điện tự do, và việc cùng một $B$ đi qua vòng xuyến và khe, để chứng tỏ rằng từ trường trong khe là $B = \mu_0 M\,\ell/(\ell + g)$ và $H$ trong nam châm là $-M g/(\ell + g)$. $H$ trong nam châm thay đổi thế nào khi khe rộng ra?
:::
