---
title: Bài tập
source: content/E1-electricity-and-magnetism/08-sources-of-field/exercises.md
source_hash: "097cec65"
translator: agent:e1ch08
reviewed_by: ""
---

::: exercise exr:bsv-wire-distance {level=1 kind=computation}
Một dây thẳng dài mang dòng điện \qty{15}{A}. Ở khoảng cách nào từ dây thì từ trường của nó bằng \qty{50}{\micro T}, cỡ từ trường của Trái Đất? Ở khoảng cách nào thì nó bằng một phần trăm giá trị đó?
:::

::: exercise exr:bsv-solenoid-design {level=1 kind=computation}
Bạn quấn 1200 vòng dây lên một ống dài \qty{30}{cm} và có đường kính \qty{4.0}{cm}. Dòng điện nào cho từ trường \qty{10}{mT} gần giữa ống? Bạn cần bao nhiêu dây?
:::

::: exercise exr:bsv-toroid {level=1 kind=computation}
Một cuộn dây hình xuyến có 500 vòng trên một vành có bán kính trong \qty{10}{cm} và bán kính ngoài \qty{12}{cm}, và mang dòng điện \qty{2.0}{A}. Tìm từ trường ở mép trong và ở mép ngoài của vành, bên trong các vòng dây. Từ trường thay đổi bao nhiêu phần trăm qua bề rộng của vành?
:::

::: exercise exr:bsv-curl-check {level=1 kind=computation}
Trong một miền, từ trường là $\mathbf{B} = c\,(0, x, 0)$ với $c = \qty{1.0}{T/m}$. Tìm mật độ dòng điện tạo ra nó. Tìm cả đive của $\mathbf{B}$.
:::

::: exercise exr:bsv-not-a-field {level=1 kind=context}
Trường nào trong các trường sau có thể là một từ trường? Với mỗi trường có thể, tìm mật độ dòng điện mà nó cần. Ở đây $c$ là một hằng số. (a) $c\,(x, -y, 0)$. (b) $c\,(x, y, 0)$. (c) $c\,(-y, x, 0)$. (d) $c\,(y, 0, z)$.
:::

::: exercise exr:bsv-hairpin {level=2 kind=derivation}
Một dây dài được uốn thành hình kẹp tóc: hai đoạn thẳng dài song song nối với nhau bằng một nửa đường tròn bán kính $R$, @fig:bsv-exr-hairpin. Dây mang dòng điện $I$. (a) Chứng tỏ rằng từ trường tại tâm C của nửa đường tròn là $\frac{\mu_0 I}{4R}\left(1 + \frac{2}{\pi}\right)$, và cho biết hướng của nó. (b) Lấy $R = \qty{2.0}{cm}$ và $I = \qty{5.0}{A}$.
:::

::: figure fig:bsv-exr-hairpin {fig=e1-08-exr-hairpin width=0.6}
Một dây hình kẹp tóc: hai đoạn thẳng dài và một nửa đường tròn bán kính $R$ quanh điểm C.
:::

::: exercise exr:bsv-square-loop {level=2 kind=computation}
Một vòng dây hình vuông cạnh $a = \qty{10}{cm}$ mang dòng điện \qty{1.0}{A}, @fig:bsv-exr-square-loop. Dùng @eq:bsv-finite-wire cho mỗi cạnh để tìm từ trường tại tâm. So sánh nó với từ trường tại tâm của một vòng tròn vừa khít bên trong hình vuông, và của một vòng tròn vừa đi quanh hình vuông.
:::

::: figure fig:bsv-exr-square-loop {fig=e1-08-exr-square-loop width=0.55}
Một vòng dây hình vuông cạnh $a$, với đường tròn nội tiếp và đường tròn ngoại tiếp.
:::

::: exercise exr:bsv-two-wires {level=2 kind=computation}
Hai dây dài song song cách nhau \qty{10}{cm} và mỗi dây mang \qty{10}{A} theo hai chiều ngược nhau, @fig:bsv-exr-two-wires. Tìm độ lớn và hướng của từ trường tại điểm M ở giữa hai dây, và tại điểm P cách cả hai dây \qty{10}{cm}.
:::

::: figure fig:bsv-exr-two-wires {fig=e1-08-exr-two-wires width=0.6}
Hai dây nhìn từ đầu, với các dòng điện ngược chiều, trung điểm M và điểm P ở đỉnh của một tam giác đều.
:::

::: exercise exr:bsv-ampere-balance {level=2 kind=computation}
Trong một dạng đơn giản của định nghĩa cũ của ampe, hai dây thẳng dài \qty{0.50}{m} được giữ song song, cách nhau \qty{1.0}{cm}, và mang cùng một dòng điện. Một cái cân cho thấy chúng hút nhau với lực \qty{0.50}{mN}. Tìm dòng điện. Coi các dây là dài, và cho biết điều đó làm đáp số của bạn quá lớn hay quá nhỏ.
:::

::: exercise exr:bsv-coax {level=2 kind=derivation}
Một cáp đồng trục có một dây trong bán kính $a = \qty{0.50}{mm}$ mang dòng điện $I = \qty{2.0}{A}$ phân bố đều, và một ống mỏng bên ngoài bán kính $b = \qty{3.0}{mm}$ mang cùng dòng điện đó theo chiều ngược lại, @fig:bsv-exr-coax. Dùng định luật Ampère để tìm từ trường ở mọi khoảng cách $r$ từ trục. Vẽ $B$ theo $r$, và tìm nó tại $r = \qty{2.0}{mm}$ và $r = \qty{5.0}{mm}$.
:::

::: figure fig:bsv-exr-coax {fig=e1-08-exr-coax width=0.55}
Mặt cắt của một cáp đồng trục: một dây trong với dòng điện đi ra khỏi trang giấy và một ống bên ngoài với dòng điện đi vào trang giấy.
:::

::: exercise exr:bsv-sheet {level=2 kind=derivation}
Một tấm phẳng lớn trong mặt phẳng $z = 0$ mang dòng điện theo chiều $+x$, với dòng điện $K$ trên mỗi mét bề rộng, @fig:bsv-exr-sheet. (a) Dùng tính đối xứng và một vòng Ampère hình chữ nhật để chứng tỏ rằng $B = \mu_0 K/2$ ở mỗi phía, song song với tấm và ngược chiều nhau ở hai phía. (b) Một tấm thứ hai ở $z = d$ mang dòng điện $K$ theo chiều $-x$. Tìm từ trường giữa hai tấm và bên ngoài chúng. (c) Cặp tấm này giống một ống dây ở điểm nào?
:::

::: figure fig:bsv-exr-sheet {fig=e1-08-exr-sheet width=0.6}
Một tấm dòng điện nhìn từ cạnh, với dòng điện đi ra khỏi trang giấy, và một vòng hình chữ nhật cắt qua nó.
:::

::: exercise exr:bsv-earth-dipole {level=2 kind=estimation}
Tại các cực từ, từ trường của Trái Đất vào khoảng \qty{60}{\micro T}. Coi Trái Đất là một lưỡng cực từ ở tâm của nó và dùng @eq:bsv-dipole-axis để tìm mômen của nó. Nếu từ trường này do một vòng dòng điện ở mép lõi Trái Đất, bán kính \qty{3500}{km}, tạo ra, thì dòng điện đó lớn bao nhiêu?
:::

::: exercise exr:bsv-cable {level=2 kind=estimation}
Dây điện của một cái đèn có hai dây cách nhau \qty{5}{mm}, mang \qty{10}{A} đến đèn và trở về. Ước lượng từ trường ở cách dây điện \qty{5}{cm}, trong mặt phẳng của hai dây. So sánh nó với từ trường của một dây mang \qty{10}{A} ở cùng khoảng cách. Tại sao các dây điện mang dòng đi và dòng về nằm cạnh nhau?
:::

::: exercise exr:bsv-loop-axis-max {level=3 kind=derivation}
Từ trường trên trục của một vòng dây, @eq:bsv-loop-axis, lớn nhất ở tâm và giảm về hai phía. (a) Chứng tỏ rằng nó thay đổi theo $z$ nhanh nhất tại $z = \pm R/2$. (b) Tại hai điểm này đạo hàm cấp hai $\mathrm{d}^2B_z/\mathrm{d}z^2$ bằng không. Hai vòng dây đồng trục giống nhau cách nhau một khoảng $R$ mang cùng dòng điện theo cùng chiều. Dùng (b) để giải thích tại sao từ trường tổng của chúng rất phẳng gần trung điểm. (c) Khai triển từ trường tổng quanh trung điểm đến bậc $z^4$ và ước lượng nó còn nằm trong khoảng một phần trăm giá trị tại trung điểm đến cách trung điểm bao xa.
:::
