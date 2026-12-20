---
title: Bài tập
source: content/E1-electricity-and-magnetism/12-maxwell-equations/exercises.md
source_hash: "e7538f27"
translator: agent:m1ch12
reviewed_by: ""
---

Lấy $\varepsilon_0 = \const[3]{epsilon_0}$ và $\mu_0 = \const[3]{mu_0}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Dòng điện dịch

::: exercise exr:mxw-mains-capacitor {level=1 kind=computation}
Một tụ điện \qty{2.2}{\mu F} trong một động cơ được nối với lưới điện, \qty{230}{V} hiệu dụng ở \qty{50}{Hz}, nên hiệu điện thế giữa hai bản của nó là $V = V_0\sin\omega t$ với $V_0 = \sqrt2 \times \qty{230}{V}$. (a) Tìm dòng điện dịch lớn nhất giữa hai bản. (b) Tìm giá trị hiệu dụng của dòng điện dịch. (c) Dòng điện nào chạy trong các dây nối tụ điện với lưới điện?
:::

::: exercise exr:mxw-profile {level=1 kind=computation}
Một dòng điện \qty{1.2}{A} nạp cho một tụ điện có hai bản tròn bán kính \qty{4.0}{cm} và một khe hẹp. (a) Tìm từ trường trong mặt phẳng giữa tại các điểm cách trục \qty{1.0}{cm}, \qty{4.0}{cm} và \qty{6.0}{cm}. (b) Phác đồ thị $B$ theo $r$ từ 0 đến \qty{8}{cm}, và đánh dấu ba điểm đó.
:::

::: exercise exr:mxw-closed-plate {level=2 kind=derivation}
Một mặt kín $S$ chứa một bản của tụ điện trong khi một dòng điện $I$ nạp cho tụ (@fig:mxw-exr-closed-plate). Dây đi vào $S$ và mặt đi qua khe. (a) Tìm dòng điện tích đi ra khỏi $S$. (b) Dùng định luật Gauss để tìm tốc độ biến thiên của thông lượng điện trường ra khỏi $S$, và dòng điện dịch ra khỏi $S$. (c) Chứng tỏ rằng tổng dòng điện ra khỏi $S$, gồm dòng điện tích và dòng điện dịch, bằng không. (d) Giải thích vì sao kết quả đúng với mọi mặt kín, không chỉ với mặt này.
:::

::: figure fig:mxw-exr-closed-plate {fig=e1-12-exr-closed-plate width=0.6}
Một mặt kín bao quanh một bản của tụ điện đang nạp (@exr:mxw-closed-plate). Dây mang dòng điện $I$ đi vào, và điện trường $\mathbf{E}$ trong khe cắt mặt.
:::

::: exercise exr:mxw-crossover {level=2 kind=estimation}
Trong một vật liệu có độ dẫn điện $\sigma$ và hằng số điện môi $\kappa$, dòng điện tích và dòng điện dịch có biên độ bằng nhau ở tần số $f = \sigma/(2\pi\kappa\varepsilon_0)$ (@sec:mxw-displacement). (a) Tìm tần số này cho đồng, $\sigma = \qty{5.95e7}{S/m}$ và $\kappa = 1$. Mô hình $\sigma$ không đổi có khả năng còn đúng ở đó không? (b) Tìm nó cho đất ẩm, $\sigma = \qty{0.01}{S/m}$ và $\kappa = 15$. (c) Một đài phát thanh phát sóng ở \qty{1}{MHz} trên vùng đất ẩm. Dòng điện nào chiếm ưu thế trong đất, và dòng nào chiếm ưu thế ở \qty{100}{MHz}?
:::

## Các phương trình tại một điểm

::: exercise exr:mxw-fields {level=1 kind=computation}
@fig:mxw-exr-fields cho ba trường trong mặt phẳng $xy$: $\mathbf{F}_1 = (x, -y, 0)$, $\mathbf{F}_2 = (-y, x, 0)$ và $\mathbf{F}_3 = (x, y, 0)$, mỗi trường tính theo đơn vị $\qty{1}{V/m^2}$ nếu là điện trường hoặc $\qty{1}{T/m}$ nếu là từ trường. (a) Tính divergence và rôta của mỗi trường. (b) Trường nào có thể là một điện trường tĩnh trong một miền không có điện tích? (c) Trường nào có thể là một từ trường không đổi? Với mỗi trường đó, tìm mật độ dòng điện mà nó cần.
:::

::: figure fig:mxw-exr-fields {fig=e1-12-exr-fields width=1}
Ba trường trong mặt phẳng $xy$ (@exr:mxw-fields). (a) $(x, -y)$. (b) $(-y, x)$. (c) $(x, y)$.
:::

::: exercise exr:mxw-growing-b {level=2 kind=derivation}
Trong một ống dây dài, từ trường đều và tăng dần: $\mathbf{B} = \beta t\,\hat{\mathbf{z}}$, với $\beta = \qty{0.40}{T/s}$. (a) Chứng tỏ rằng $\mathbf{E} = \tfrac12\beta\,(y, -x, 0)$ thỏa mãn cả bốn phương trình Maxwell trong không gian trống bên trong ống dây. (b) Chứng tỏ rằng $\mathbf{E}$ đi vòng quanh trục $z$ với độ lớn $\beta r/2$ ở khoảng cách $r$ đến trục. Nó đi theo chiều kim đồng hồ hay ngược chiều kim đồng hồ, khi nhìn từ một điểm ở cao trên trục $+z$? (c) Tìm $E$ và suất điện động quanh một đường tròn bán kính \qty{5.0}{cm} quanh trục, và kiểm tra suất điện động bằng định luật Faraday dạng tích phân.
:::

::: exercise exr:mxw-continuity-wire {level=1 kind=computation}
Trong một dây mảnh có tiết diện \qty{1.0}{mm^2}, dòng điện là \qty{2.0}{A} ở một đầu của một đoạn dài \qty{1.0}{cm} và \qty{2.1}{A} ở đầu kia, cả hai cùng chiều. (a) Điện tích trong đoạn dây thay đổi với tốc độ nào? (b) Nếu mật độ dòng điện thay đổi đều dọc theo đoạn dây, tìm $\nabla\cdot\mathbf{J}$ và $\partial\rho/\partial t$ ở đó. (c) Điều này có thể kéo dài trong một dây thật không? Điện tích sẽ ra sao?
:::

::: exercise exr:mxw-history {level=1 kind=context}
Trước năm 1860, định luật Ampère phù hợp với mọi thí nghiệm về dòng điện. Dùng @est:mxw-copper và @eq:mxw-b-outside để giải thích vì sao không thí nghiệm nào thời đó có thể cho thấy số hạng dịch, và nêu loại thí nghiệm đầu tiên cho thấy tác dụng của nó.
:::

::: exercise exr:mxw-wire-end {level=3 kind=derivation}
Một dây thẳng dài nằm dọc theo nửa âm của trục $z$ và kết thúc ở gốc tọa độ trên một quả cầu kim loại nhỏ. Dòng điện $I$ chạy trong dây về phía quả cầu, nên điện tích $Q$ của quả cầu tăng với tốc độ $\mathrm{d}Q/\mathrm{d}t = I$ (@fig:mxw-exr-wire-end). (a) Chứng tỏ rằng tại điểm có khoảng cách $s$ đến trục và độ cao $z$, từ trường đi vòng quanh trục với độ lớn
$$ B = \frac{\mu_0 I}{4\pi s}\left(1 - \frac{z}{\sqrt{z^2 + s^2}}\right) . $$
(b) Kiểm tra các giới hạn $z \to -\infty$ và $z \to +\infty$. (c) Tìm $B$ với $I = \qty{2.0}{A}$ và $s = \qty{5.0}{cm}$ tại $z = \qty{-5.0}{cm}$, $0$ và $\qty{5.0}{cm}$.
:::

::: figure fig:mxw-exr-wire-end {fig=e1-12-exr-wire-end width=0.6}
Một dây kết thúc trên một quả cầu nhỏ và nạp điện cho nó (@exr:mxw-wire-end). Một đường tròn bán kính $s$ ở độ cao $z$ bao quanh trục, và đĩa phẳng bên trong nó là mặt được chọn.
:::
