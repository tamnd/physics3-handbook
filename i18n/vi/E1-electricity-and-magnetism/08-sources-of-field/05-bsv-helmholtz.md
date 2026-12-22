---
title: Cuộn dây cho từ trường đều
source: content/E1-electricity-and-magnetism/08-sources-of-field/05-bsv-helmholtz.md
source_hash: "4d62dea2"
translator: agent:e1ch08
reviewed_by: ""
---

Nhiều thí nghiệm cần một từ trường như nhau trên cả một vùng: một chùm electron phải cong theo một đường tròn, một la bàn phải được hiệu chuẩn, một mẫu vật mà mọi mômen từ của nó phải chịu cùng một từ trường. Một ống dây dài cho từ trường đều, nhưng khó đưa vật vào bên trong nó. Hai cuộn dây ngắn trên cùng một trục, có khe hở giữa chúng, để trống phần ở giữa. Mục này tìm khoảng cách làm cho từ trường của chúng phẳng nhất.

## Hai cuộn dây trên một trục

Đặt hai cuộn dây giống nhau, bán kính $R$, có $N$ vòng, trên trục $z$, tại $z = -d/2$ và $z = +d/2$, với cùng dòng điện $I$ theo cùng một chiều. Trên trục, từ trường của chúng cộng lại. Theo @eq:bsv-loop-axis,
$$ B(z) = \frac{\mu_0 N I R^2}{2}\left[\frac{1}{\left(R^2 + (z - d/2)^2\right)^{3/2}} + \frac{1}{\left(R^2 + (z + d/2)^2\right)^{3/2}}\right] . $$ {#eq:bsv-two-coils}
Từ trường của mỗi cuộn dây giảm dần khi ra xa mặt phẳng của nó. Khi hai cuộn dây ở gần nhau, hai hình chuông chồng lên nhau thành một hình chuông có đỉnh ở tâm. Khi chúng ở xa nhau, từ trường có hai đỉnh với một chỗ trũng ở giữa. Giữa hai trường hợp này có một khoảng cách mà tại đó đỉnh là phẳng.

::: derivation der:bsv-helmholtz (Điều kiện Helmholtz)
Từ trường @eq:bsv-two-coils là hàm chẵn của $z$, nên chuỗi Taylor của nó quanh $z = 0$ chỉ có các lũy thừa chẵn: $B(z) = B(0) + \tfrac12 B''(0) z^2 + \tfrac1{24} B''''(0) z^4 + \dots$. Từ trường phẳng nhất có $B''(0) = 0$. Đặt $f(u) = (R^2 + u^2)^{-3/2}$. Khi đó
$$ f'(u) = -3u\,(R^2 + u^2)^{-5/2}, \qquad f''(u) = 3\,(4u^2 - R^2)\,(R^2 + u^2)^{-7/2} . $$
Hai số hạng của @eq:bsv-two-coils là $f(z - d/2)$ và $f(z + d/2)$, và tại $z = 0$ mỗi số hạng có đạo hàm bậc hai $f''(d/2)$. Vậy $B''(0) = 0$ khi $4(d/2)^2 = R^2$, tức là khi
$$ d = R . $$ {#eq:bsv-helmholtz}
Khoảng cách bằng bán kính. Từ trường tại tâm khi đó là
$$ B_0 = \mu_0 N I R^2 \left(R^2 + \frac{R^2}{4}\right)^{-3/2} = \left(\frac{4}{5}\right)^{3/2} \frac{\mu_0 N I}{R} = 0.7155\,\frac{\mu_0 N I}{R} . $$ {#eq:bsv-helmholtz-centre}
:::

Một cặp cuộn dây đặt ở khoảng cách này là một **cuộn Helmholtz**, theo tên Hermann von Helmholtz, người đã dùng nó vào khoảng năm 1849 để làm cho từ trường của một điện kế tang đều hơn. Vì số hạng $z^2$ bằng không, gần tâm từ trường chỉ khác $B_0$ một số hạng $z^4$:
$$ \frac{B(z)}{B_0} \approx 1 - \frac{144}{125}\,\frac{z^4}{R^4} . $$
Một lũy thừa bậc bốn giữ giá trị nhỏ trên một đoạn dài rồi tăng nhanh. Trên trục, từ trường sai khác $B_0$ không quá 1 phần trăm cho đến $z = 0{,}31R$, tức là hơn nửa quãng đường từ tâm đến mỗi cuộn dây.

@fig:bsv-helmholtz-spacing vẽ @eq:bsv-two-coils cho ba khoảng cách. Tại $d = R/2$ từ trường có một đỉnh, tại $d = 3R/2$ nó có một chỗ trũng ở tâm, và tại $d = R$ nó phẳng ở giữa. @fig:bsv-helmholtz vẽ các đường sức từ của cặp cuộn dây và vùng mà từ trường sai khác $B_0$ không quá 1 phần trăm.

::: figure fig:bsv-helmholtz-spacing {fig=e1-08-helmholtz-spacing width=0.9 interactive=helmholtz-spacing}
Từ trường trên trục của hai cuộn dây bán kính $R$, theo đơn vị $\mu_0 N I/R$, theo $z/R$, cho các khoảng cách $d = R/2$, $d = R$ và $d = 3R/2$. Tại $d = R$ đỉnh là phẳng: dải màu cho thấy nơi từ trường sai khác giá trị tại tâm không quá 1 phần trăm. Trên trang web, một thanh trượt đặt khoảng cách.
:::

::: figure fig:bsv-helmholtz {fig=e1-08-helmholtz width=1}
(a) Một cặp Helmholtz cắt dọc theo trục, với các đường sức tính từ định luật Biot-Savart. Giữa hai cuộn dây các đường sức gần như thẳng và cách đều nhau. (b) Từ trường trong mặt phẳng chứa trục, vẽ thành bản đồ độ sai khác so với $B_0$: vùng sai khác không quá 1 phần trăm là một hình hộp bo tròn ở tâm.
:::

::: example ex:bsv-helmholtz (Một cặp Helmholtz cho phòng thí nghiệm)
Hai cuộn dây bán kính \qty{15}{cm}, mỗi cuộn 100 vòng, được đặt thành một cặp Helmholtz và mang dòng điện \qty{2.0}{A}. Hãy tìm khoảng cách giữa chúng, từ trường tại tâm, và độ dài của đoạn trục trên đó từ trường sai khác không quá 1 phần trăm.

*Lời giải.* Khoảng cách là $d = R = \qty{15}{cm}$. Theo @eq:bsv-helmholtz-centre,
$$ B_0 = 0.7155 \times \frac{\const{mu_0} \times 100 \times \qty{2.0}{A}}{\qty{0.15}{m}} = \qty{1.20e-3}{T} . $$
Từ trường sai khác không quá 1 phần trăm khi $|z| < 0{,}31R = \qty{4.7}{cm}$, trên \qty{9.4}{cm} của trục.

*Kiểm tra.* \qty{1.2}{mT} lớn gấp khoảng 25 lần từ trường của Trái Đất. Với trục đặt dọc theo từ trường của Trái Đất và khoảng \qty{80}{mA} theo chiều ngược lại, chính cặp này triệt tiêu từ trường của Trái Đất tại tâm của nó.
:::

## Nam châm của máy MRI

Một máy chụp cộng hưởng từ (MRI) đặt cơ thể trong một từ trường \qty{1.5}{T} hoặc \qty{3}{T}, từ trường này phải đều đến vài phần triệu trên một hình cầu đường kính khoảng \qty{40}{cm}. Trong từ trường, spin của các proton trong cơ thể quay quanh hướng của từ trường với tốc độ tỉ lệ với $B$. Nhờ tốc độ đó, máy tìm được nơi phát ra mỗi tín hiệu. Nếu từ trường không đều, tín hiệu sẽ bị đặt vào sai chỗ.

Không cặp cuộn dây nào cho từ trường đủ phẳng. [Nam châm]{.idx key="nam châm MRI"} là một ống dây ngắn và rộng, làm bằng dây siêu dẫn ở \qty{4}{K}, với dòng điện vài trăm ampe chạy trong nhiều năm mà không cần nguồn. Các vòng dây của nó không cách đều nhau: giống như cặp Helmholtz triệt tiêu số hạng $z^2$ bằng hai cuộn dây, một nam châm có sáu nhóm vòng dây (ba cặp) có thể triệt tiêu các số hạng $z^2$ và $z^4$, và các nam châm có nhiều nhóm hơn còn triệt tiêu cả $z^6$ và các số hạng bậc cao hơn. Các cuộn dây phụ nhỏ, và các miếng sắt được đặt vào chỗ tại bệnh viện, sửa phần sai khác còn lại. Bên trong nam châm, [ba cuộn dây nữa]{.idx key="nam châm MRI!cuộn dây gradient"} thay đổi từ trường một lượng nhỏ, tăng tuyến tính theo $x$, $y$ và $z$. Chúng là các cặp có dòng điện ngược chiều, có từ trường triệt tiêu nhau ở tâm và tăng theo hai phía. @fig:bsv-mri vẽ một nam châm như vậy và từ trường của nó trên trục.

::: figure fig:bsv-mri {fig=e1-08-mri width=1}
(a) Nam châm của một máy MRI cắt dọc theo trục: các nhóm vòng dây siêu dẫn ở những vị trí được chọn dọc theo một hình trụ, và người bệnh nằm trên trục. (b) Từ trường trên trục của sáu nhóm vòng dây, theo $z$, cùng với từ trường của một ống dây dài có cùng độ dài để so sánh: các nhóm được đặt sao cho từ trường phẳng ở phần giữa.
:::

::: check chk:bsv-helmholtz
1. Hai cuộn dây bán kính \qty{20}{cm} tạo thành một cặp Helmholtz. Chúng cách nhau bao xa?
2. Một cặp Helmholtz có từ trường $B_0$ tại tâm. Dòng điện tăng gấp đôi và bán kính tăng gấp đôi, với cùng số vòng. Từ trường mới tại tâm bằng bao nhiêu?
3. Hai cuộn dây giống nhau trên một trục mang các dòng điện bằng nhau theo hai chiều ngược nhau. Từ trường tại trung điểm bằng bao nhiêu? Nó thay đổi thế nào dọc theo trục gần trung điểm?
:::
