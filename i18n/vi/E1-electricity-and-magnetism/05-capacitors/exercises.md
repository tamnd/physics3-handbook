---
title: Bài tập
source: content/E1-electricity-and-magnetism/05-capacitors/exercises.md
source_hash: "53f3aaf8"
translator: agent:e1ch02
reviewed_by: ""
---

Lấy $\varepsilon_0 = \const[3]{epsilon_0}$, $k = 1/(4\pi\varepsilon_0) = \qty{8.99e9}{N m^2/C^2}$ và $g = \const{g}$. Không khí bị đánh thủng khi điện trường vào khoảng \qty{3.0e6}{V/m}. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Vật dẫn

::: exercise exr:cap-van-de-graaff {level=1 kind=computation}
Vòm của một máy phát Van de Graaff là một quả cầu kim loại bán kính \qty{15}{cm}. Tìm điện thế lớn nhất và điện tích lớn nhất mà vòm có thể giữ trước khi không khí tại bề mặt của nó bị đánh thủng.
:::

::: exercise exr:cap-two-spheres {level=2 kind=computation}
Hai quả cầu kim loại có bán kính \qty{1.0}{cm} và \qty{4.0}{cm} ở xa nhau và được nối với nhau bằng một dây dẫn dài, mảnh (@fig:cap-exr-two-spheres). Chúng mang tổng cộng \qty{50}{nC}. (a) Tìm điện tích trên mỗi quả cầu và điện thế chung của chúng. (b) Tìm điện trường tại bề mặt của mỗi quả cầu. Không khí có bị đánh thủng ở quả cầu nào không?
:::

::: figure fig:cap-exr-two-spheres {fig=e1-05-exr-two-spheres width=0.5}
Hai quả cầu nối với nhau bằng một dây dẫn dài (@exr:cap-two-spheres).
:::

## Ảnh điện

::: exercise exr:cap-image-ball {level=2 kind=computation}
Một quả cầu nhỏ có khối lượng \qty{0.50}{g} mang \qty{20}{nC}. Nó ở phía dưới một tấm kim loại rộng, nằm ngang, được nối đất (@fig:cap-exr-image-ball). (a) Ở khoảng cách $a$ bằng bao nhiêu phía dưới tấm thì lực hút của tấm bằng trọng lượng của quả cầu? (b) Quả cầu có ở trạng thái cân bằng bền ở đó không?
:::

::: figure fig:cap-exr-image-ball {fig=e1-05-exr-image-ball width=0.5}
Một quả cầu tích điện phía dưới một tấm nối đất, và ảnh của nó (@exr:cap-image-ball).
:::

::: exercise exr:cap-corner {level=3 kind=derivation}
Hai tấm kim loại rộng được nối đất gặp nhau theo một góc vuông. Một điện tích $q$ ở cách mỗi tấm một khoảng $a$ (@fig:cap-exr-corner). (a) Chứng tỏ rằng ba điện tích ảnh trong hình, $-q$, $-q$ và $+q$, làm cho $V = 0$ trên cả hai tấm. (b) Tìm độ lớn và hướng của lực tác dụng lên $q$.
:::

::: figure fig:cap-exr-corner {fig=e1-05-exr-corner width=0.5}
Một điện tích trong một góc vuông bằng kim loại, và ba ảnh của nó (@exr:cap-corner).
:::

## Điện dung

::: exercise exr:cap-concentric {level=2 kind=derivation}
Hai mặt cầu kim loại mỏng đồng tâm có bán kính $a$ và $b > a$. Mặt trong mang $+Q$ và mặt ngoài mang $-Q$. (a) Dùng định luật Gauss để tìm điện trường giữa hai mặt cầu, và chứng tỏ rằng $C = 4\pi\varepsilon_0 ab/(b - a)$. (b) Chứng tỏ rằng $C$ tiến tới $\varepsilon_0 A/d$, với $A = 4\pi a^2$, khi khe hở $d = b - a$ nhỏ. (c) Chứng tỏ rằng $C$ tiến tới điện dung của một quả cầu đứng riêng khi $b$ tiến tới vô cùng. (d) Với $a = \qty{10.0}{cm}$ và $b = \qty{11.0}{cm}$, so sánh $C$ chính xác với giá trị của câu (b).
:::

::: exercise exr:cap-cable-length {level=1 kind=computation}
Một đoạn cáp của @ex:cap-coax dài bao nhiêu thì có cùng điện dung với một quả cầu kim loại đứng riêng bán kính \qty{80}{cm}?
:::

::: exercise exr:cap-body {level=1 kind=estimation}
Coi cơ thể bạn là một quả cầu nước có khối lượng \qty{70}{kg}. Ước lượng điện dung của nó như một quả cầu đứng riêng, và điện tích trên nó khi bạn đi trên một tấm thảm và đạt \qty{5}{kV}.
:::

## Ghép tụ điện

::: exercise exr:cap-network2 {level=2 kind=computation}
Trong @fig:cap-exr-network, $C_1 = \qty{1.0}{µF}$ và $C_2 = \qty{3.0}{µF}$ ghép nối tiếp, $C_3 = \qty{2.0}{µF}$ ghép song song với chúng, và $C_4 = \qty{4.0}{µF}$ ghép nối tiếp với cả nhóm, vào một nguồn \qty{10}{V}. (a) Tìm điện dung tương đương. (b) Tìm điện tích và hiệu điện thế của mỗi tụ điện.
:::

::: figure fig:cap-exr-network {fig=e1-05-exr-network width=0.8}
Một mạng gồm bốn tụ điện (@exr:cap-network2).
:::

::: exercise exr:cap-series-rating {level=2 kind=context}
Bạn có hai tụ điện \qty{1.0}{µF} và \qty{4.0}{µF}. Mỗi tụ có hiệu điện thế định mức \qty{50}{V}, là hiệu điện thế lớn nhất mà nó chịu được. Bạn ghép chúng nối tiếp để làm một tụ điện cho hiệu điện thế cao hơn. Hiệu điện thế lớn nhất mà bạn có thể đặt vào cặp tụ bằng bao nhiêu? Vì sao nó không phải là \qty{100}{V}?
:::

## Năng lượng

::: exercise exr:cap-supercap {level=1 kind=computation}
Một siêu tụ điện \qty{10}{F} có hiệu điện thế định mức \qty{2.7}{V}. (a) Tìm điện tích và năng lượng của nó ở hiệu điện thế định mức. (b) Năng lượng này có thể nâng một vật khối lượng \qty{1.0}{kg} lên độ cao bao nhiêu? (c) Nó có thể cho bao nhiêu lần chớp đèn như trong @ex:cap-flash?
:::

::: exercise exr:cap-constant-v {level=2 kind=derivation}
Hai bản có diện tích $A$ cách nhau một khoảng $d$ vẫn được nối với một nguồn điện có hiệu điện thế $V$ trong khi bạn kéo chúng ra từ từ tới khoảng cách $2d$ (@fig:cap-exr-constant-v). Đặt $C_0 = \varepsilon_0 A/d$. (a) Tìm độ biến thiên năng lượng của tụ điện. (b) Bao nhiêu điện tích chạy ngược về nguồn, và nguồn nhận lại bao nhiêu năng lượng? (c) Tìm công mà bạn thực hiện, từ các phần (a) và (b), và một lần nữa từ lực $F = \varepsilon_0 A V^2/(2x^2)$ ở khoảng cách $x$. (d) Vì sao công của bạn dương, trong khi năng lượng của tụ điện giảm?
:::

::: figure fig:cap-exr-constant-v {fig=e1-05-exr-constant-v width=0.6}
Hai bản được kéo ra từ khoảng cách $d$ tới $2d$ trong khi một nguồn điện giữ hiệu điện thế giữa chúng bằng $V$ (@exr:cap-constant-v).
:::

## Điện môi

::: exercise exr:cap-cable-plastic {level=1 kind=computation}
Cáp mảnh của @ex:cap-coax được lấp đầy bằng một chất nhựa có $\kappa = 2{,}3$. Tìm điện dung trên mỗi mét của nó.
:::

::: exercise exr:cap-side-slab {level=2 kind=computation}
Một tấm có $\kappa = 3{,}0$ lấp đầy nửa bên trái diện tích của hai bản, từ bản này tới bản kia; nửa bên phải là không khí (@fig:cap-exr-side-slab). Điện dung khi chỉ có không khí là $C_0$. (a) Chứng tỏ rằng hai nửa hoạt động như hai tụ điện ghép song song, và tìm $C/C_0$. (b) So sánh điện trường và điện tích tự do trên mỗi đơn vị diện tích ở hai nửa. (c) So sánh với một tấm có cùng $\kappa$ lấp đầy nửa khe trên toàn bộ diện tích, như trong @ex:cap-predict.
:::

::: figure fig:cap-exr-side-slab {fig=e1-05-exr-side-slab width=0.6}
Một tấm lấp đầy một nửa diện tích của tụ điện, từ bản này tới bản kia (@exr:cap-side-slab).
:::

::: exercise exr:cap-slab-pull {level=3 kind=derivation}
Hai bản hình chữ nhật có chiều rộng $w$, chiều dài $L$ và khoảng cách $d$. Một tấm có hằng số điện môi $\kappa$, dày bằng khe và rộng bằng các bản, được đẩy vào một đoạn $x$ dọc theo $L$. (a) Chứng tỏ rằng $C = \varepsilon_0 w\,(L + (\kappa - 1)x)/d$, nếu bỏ qua các mép. (b) Với điện tích $Q$ không đổi, tìm lực tác dụng lên tấm từ $U = Q^2/(2C)$, và chứng tỏ rằng nó bằng $\tfrac12 V^2\,\mathrm{d}C/\mathrm{d}x$, trong đó $V$ là hiệu điện thế ứng với $x$ đó. Lực hướng về phía nào? (c) Tìm lực khi $w = \qty{10}{cm}$, $d = \qty{1.0}{mm}$, $\kappa = 3{,}0$ và $V = \qty{1.0}{kV}$.
:::

## Thí nghiệm

::: exercise exr:cap-lab-unweighted {level=2 kind=data}
Khớp một đường thẳng với năm số đọc trong bảng của @sec:cap-epsilon0-lab bằng phương pháp bình phương tối thiểu không có trọng số. (a) Tìm hệ số góc và tung độ gốc, với sai số của chúng suy từ độ phân tán của các điểm. (b) Hệ số góc này xa giá trị CODATA hơn hệ số góc có trọng số, nhưng sai số của nó lại nhỏ hơn. Giải thích vì sao, và cho biết bạn tin phép khớp nào.
:::

