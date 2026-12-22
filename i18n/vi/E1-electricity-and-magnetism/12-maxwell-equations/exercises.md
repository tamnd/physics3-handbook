---
title: Bài tập
source: content/E1-electricity-and-magnetism/12-maxwell-equations/exercises.md
source_hash: "1f9022b8"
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
Trong một dây mảnh có diện tích mặt cắt \qty{1.0}{mm^2}, dòng điện là \qty{2.0}{A} ở một đầu của một đoạn dài \qty{1.0}{cm} và \qty{2.1}{A} ở đầu kia, cả hai cùng chiều. (a) Điện tích trong đoạn dây thay đổi với tốc độ nào? (b) Nếu mật độ dòng điện thay đổi đều dọc theo đoạn dây, tìm $\nabla\cdot\mathbf{J}$ và $\partial\rho/\partial t$ ở đó. (c) Điều này có thể kéo dài trong một dây thật không? Điện tích sẽ ra sao?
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

## Các phương trình trong vật chất

::: exercise exr:mxw-dielectric-ac {level=1 kind=computation}
Một tụ điện màng \qty{1.0}{\mu F} có lớp polypropylen giữa các lá kim loại, với $\kappa = 2{,}2$. Nó được nối với lưới điện, \qty{230}{V} hiệu dụng ở \qty{50}{Hz} (@fig:mxw-exr-dielectric). (a) Tìm dòng điện hiệu dụng trong các dây. (b) Tìm dòng điện dịch hiệu dụng trong màng, và tách nó thành phần $\varepsilon_0\,\partial E/\partial t$ và dòng điện phân cực. (c) Lấy màng ra và giữ các lá ở nguyên chỗ cũ. Tìm điện dung mới và dòng điện mới.
:::

::: figure fig:mxw-exr-dielectric {fig=e1-12-exr-dielectric width=0.6}
Một tụ điện có một màng nhựa trong khe, được nối với lưới điện (@exr:mxw-dielectric-ac). Trong màng, dòng điện dịch là tổng của điện trường biến thiên và dòng điện phân cực.
:::

::: exercise exr:mxw-bound-slab {level=2 kind=derivation}
Một tấm điện môi chiếm khoảng không gian từ $x = 0$ đến $x = L$ và có các mặt diện tích $A$. Vectơ phân cực của nó tăng dần theo bề dày, $\mathbf{P} = P_0\,(x/L)\,\hat{\mathbf{x}}$ (@fig:mxw-exr-bound). (a) Tìm mật độ điện tích liên kết bên trong tấm. (b) Tìm điện tích liên kết trên một đơn vị diện tích ở mỗi mặt. (c) Chứng tỏ rằng tổng điện tích liên kết của tấm bằng không. (d) Tìm các điện tích liên kết với $P_0 = \qty{3.0e-6}{C/m^2}$, $L = \qty{2.0}{mm}$ và $A = \qty{1.0}{cm^2}$.
:::

::: figure fig:mxw-exr-bound {fig=e1-12-exr-bound width=0.6}
Một tấm có vectơ phân cực tăng từ không ở mặt trái đến $P_0$ ở mặt phải (@exr:mxw-bound-slab).
:::

::: exercise exr:mxw-leaky-film {level=1 kind=computation}
Một tụ điện có màng nhựa với $\kappa = 3{,}0$ được nạp đến \qty{9.0}{V} rồi ngắt khỏi nguồn. Một vôn kế gần như không lấy dòng điện theo dõi hiệu điện thế của nó, giảm dần như trong @fig:mxw-exr-leaky. (a) Đọc hằng số thời gian $\tau$ từ đồ thị. (b) Tìm độ dẫn điện của màng. (c) Một tụ điện có diện tích gấp đôi, với cùng loại màng, có cho $\tau$ khác không? (d) Tìm hiệu điện thế sau \qty{2.0}{h}.
:::

::: figure fig:mxw-exr-leaky {fig=e1-12-exr-leaky width=0.6}
Hiệu điện thế giữa hai bản của một tụ điện màng đã nạp và được ngắt khỏi nguồn, theo thời gian (@exr:mxw-leaky-film). Dấu chấm đánh dấu điểm mà hiệu điện thế đã giảm còn $1/e$ giá trị ban đầu của nó.
:::

::: exercise exr:mxw-linear-bound {level=2 kind=derivation}
(a) Chứng tỏ rằng trong một vật liệu có $\mathbf{D} = \kappa\varepsilon_0\mathbf{E}$, vectơ phân cực là $\mathbf{P} = (1 - 1/\kappa)\,\mathbf{D}$. (b) Chứng tỏ rằng trong một vật liệu đồng nhất loại này, mật độ điện tích liên kết là $\rho_\mathrm{b} = -(1 - 1/\kappa)\,\rho_\mathrm{f}$. Vậy điện tích liên kết chỉ xuất hiện bên trong ở nơi có điện tích tự do. (c) Một quả cầu nhỏ mang điện tích tự do \qty{1.0}{nC} nằm trong một bể dầu lớn với $\kappa = 2{,}2$. Tìm điện tích liên kết trên lớp dầu sát quả cầu, và điện trường cách tâm quả cầu \qty{5.0}{cm}.
:::

## Tỉ số của các đơn vị và bài thực hành

::: exercise exr:mxw-wk-run {level=1 kind=data}
Dùng bộ dữ liệu `weber-kohlrausch1856` (bảng trong @sec:mxw-weber-kohlrausch). (a) Với lần đo 5, $E = 49{,}66 \times 10^6$ đơn vị và $\varphi = 0{,}0075962$. Tìm $\tau$, rồi $E/\tau$ theo m/s, và nó cách $c$ bao nhiêu phần trăm. (b) Lần đo 2 cho giá trị lớn nhất. Bỏ nó ra và tìm giá trị trung bình của bốn lần đo còn lại, sai số chuẩn của nó, và số lần sai số chuẩn giữa giá trị trung bình và $c$. (c) Bỏ lần đo 2 ra có hợp lí không? Nêu một lí do.
:::

::: exercise exr:mxw-gaussian-units {level=2 kind=computation}
Hệ centimét-gam-giây có hai đơn vị của @der:mxw-units-ratio, với xentimét thay cho milimét và gam thay cho miligam. Đơn vị lực là đyn, \qty{1e-5}{N}. (a) Chứng tỏ rằng \qty{1}{C} bằng $2{,}998 \times 10^9$ đơn vị tĩnh điện của điện tích. (b) Chứng tỏ rằng \qty{1}{C} bằng $0{,}1$ đơn vị từ của điện tích. (c) Tìm tỉ số của hai số, kèm đơn vị của nó, và so sánh nó với giá trị trung bình của Weber và Kohlrausch.
:::

::: exercise exr:mxw-lab-student {level=1 kind=computation}
Một học sinh làm @lab:mxw-speed-of-light với kết quả của chính mình: $\varepsilon_0 = \qty{9.2(5)e-12}{F/m}$ từ tụ điện lá nhôm và $\mu_0 = \qty{1.27(3)e-6}{T m/A}$ từ từ trường của một cuộn dây. (a) Tìm $c_\text{lab}$. (b) Tìm độ bất định của nó bằng @eq:mxw-c-uncertainty. (c) Nó cách giá trị chính xác bao nhiêu lần độ bất định? Nó có phù hợp không?
:::

::: exercise exr:mxw-eps0-from-mu0 {level=2 kind=computation}
Từ năm 2019, $\mu_0$ được đo và $\varepsilon_0 = 1/(\mu_0 c^2)$ suy ra từ nó. (a) Dùng cân cuộn dây của Chương 8, $\mu_0 = \qty{1.262e-6}{T m/A}$ với 4,0 phần trăm (@lab:bsv-coil-balance), và giá trị chính xác của $c$ để tìm $\varepsilon_0$ kèm độ bất định của nó. (b) So sánh nó với kết quả của tụ điện lá nhôm, $\qty{8.88e-12}{F/m}$ với 4,0 phần trăm (@lab:cap-epsilon0): chúng cách nhau bao nhiêu lần độ bất định tổng hợp? (c) Vì sao phép so sánh ở (b) là một phép kiểm tra các phương trình Maxwell?
:::

::: exercise exr:mxw-wk-galvanometer {level=3 kind=estimation}
Giả sử toàn bộ khoảng chênh giữa giá trị trung bình của Weber và Kohlrausch, $\qty{3.108e8}{m/s}$, và $c$ là do một sai số duy nhất trong hằng số $A$ của điện kế của họ. (a) Lẽ ra $A$ phải lớn hơn hay nhỏ hơn, và bao nhiêu phần trăm? (b) Giải thích vì sao độ phân tán của năm lần đo không thể cho thấy sai số này. (c) Nêu một đại lượng khác của thí nghiệm đi vào cả năm lần đo theo cùng một cách.
:::
