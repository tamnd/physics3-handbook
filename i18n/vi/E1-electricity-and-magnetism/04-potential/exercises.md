---
title: Bài tập
source: content/E1-electricity-and-magnetism/04-potential/exercises.md
source_hash: "af5be4c3"
translator: agent
reviewed_by: ""
---

Lấy $k = \qty{8.99e9}{N m^2/C^2}$ và các hằng số ở cuối sách. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Công và thế năng

::: exercise exr:pot-square {level=1 kind=computation}
Bốn điện tích, mỗi điện tích $q = \qty{2.0}{nC}$, nằm ở bốn đỉnh của một hình vuông cạnh $a = \qty{10}{cm}$, như @fig:pot-exr-square cho thấy. (a) Tìm điện thế tại tâm $O$ của hình vuông. (b) Bạn phải thực hiện một công bằng bao nhiêu để đưa thật chậm một điện tích $q_0 = \qty{1.0}{nC}$ từ rất xa tới $O$? (c) Trong cùng quá trình đó, lực điện của bốn điện tích sinh công bao nhiêu trên $q_0$?
:::

::: figure fig:pot-exr-square {fig=e1-04-exr-square width=0.45}
Bốn điện tích bằng nhau ở bốn đỉnh của một hình vuông, và tâm $O$ của nó (@exr:pot-square).
:::

::: exercise exr:pot-alpha {level=2 kind=computation}
Năm 1911 Rutherford giải thích vì sao các hạt alpha bị bật ngược lại từ một lá vàng mỏng. Một hạt alpha (điện tích $2e$) có động năng $K_0 = \qty{5.0}{MeV}$ chuyển động thẳng về phía một hạt nhân vàng (điện tích $79e$). Coi hạt nhân là một điện tích điểm đứng yên. @fig:pot-exr-alpha vẽ các năng lượng. (a) Hạt alpha dừng lại và quay ngược ở khoảng cách $r_\text{min}$ bằng bao nhiêu? (b) Bán kính của hạt nhân vàng vào khoảng $\qty{7}{fm}$. Hạt alpha có chạm vào hạt nhân không?
:::

::: figure fig:pot-exr-alpha {fig=e1-04-exr-alpha width=0.7}
Thế năng $U(r)$ của một hạt alpha ở gần một hạt nhân vàng, và năng lượng toàn phần $K_0$ của nó (@exr:pot-alpha). Hạt quay ngược tại $r_\text{min}$, nơi $U = K_0$.
:::

::: exercise exr:pot-loop {level=3 kind=derivation}
Một điện trường trong mặt phẳng có các thành phần $E_x = -E_0 y/a$ và $E_y = E_0 x/a$, với $E_0$ và $a$ là các hằng số. (a) Tìm công mà điện trường này sinh ra trên một điện tích $q$ đi hết một vòng quanh một hình vuông cạnh $L$ có tâm ở gốc toạ độ, theo chiều ngược chiều kim đồng hồ. (b) Điện trường này có thể là điện trường của các điện tích đứng yên không? Dùng @eq:pot-loop. (c) Chương 10 chỉ ra một cách tạo ra điện trường như thế. Ở đó, cái gì thay đổi theo thời gian?
:::

## Điện thế

::: exercise exr:pot-aa-cell {level=1 kind=context}
Một pin AA ghi $\qty{1.5}{V}$, và nhà sản xuất nói rằng nó có thể cung cấp $\qty{2500}{mA h}$ (miliampe giờ) trước khi hết. Một ampe giờ là điện lượng $\qty{3600}{C}$. (a) Trong suốt thời gian sử dụng, pin đưa bao nhiêu điện tích đi qua mạch? (b) Nó cung cấp bao nhiêu năng lượng? (c) Điện tích ấy ứng với bao nhiêu electron? (d) Năng lượng này nâng được một vật khối lượng $\qty{1.0}{kg}$ lên độ cao bao nhiêu?
:::

::: exercise exr:pot-xray {level=1 kind=context}
Một ống tia X nha khoa tăng tốc các electron từ trạng thái nghỉ qua hiệu điện thế $\qty{70}{kV}$. (a) Động năng của một electron khi tới anốt là bao nhiêu, tính bằng keV và bằng jun? (b) So sánh nó với năng lượng nghỉ của electron, $m_e c^2 = \qty{511}{keV}$. (c) Công thức $K = \tfrac12 m v^2$ cho tốc độ bao nhiêu? Công thức này có đủ tốt ở đây không?
:::

::: exercise exr:pot-zero-points {level=2 kind=computation}
Một điện tích $+3q$ đặt ở gốc toạ độ, và một điện tích $-q$ đặt tại $x = \qty{40}{cm}$. (a) Tìm hai điểm trên trục $x$ tại đó $V = 0$. (b) Chứng tỏ rằng mọi điểm của mặt phẳng tại đó $V = 0$ nằm trên một đường tròn, và tìm tâm và bán kính của nó. (c) Tại điểm của câu (a) nằm giữa hai điện tích, điện trường có bằng không không?
:::

::: exercise exr:pot-dipole-field {level=2 kind=derivation}
Đặt một lưỡng cực $\mathbf{p} = p\,\hat{\mathbf{z}}$ ở gốc toạ độ. Ở xa, điện thế của nó là $V = kpz/r^3$, tức là @eq:pot-dipole với $\cos\theta = z/r$. Dùng @eq:pot-gradient để tìm điện trường (a) trên trục $z$ và (b) trong mặt phẳng $z = 0$. So sánh kết quả với @eq:efl-dipole-axis và @eq:efl-dipole-bisector của Chương 2.
:::

## Mặt đẳng thế và điện trường

::: exercise exr:pot-rank-map {level=1 kind=context}
@fig:pot-exr-rank-map là bản đồ các đường đẳng thế của hai điện tích do máy tính vẽ, cứ $\qty{200}{V}$ một đường, trên một lưới ô $\qty{1}{cm}$. (a) Đường đẳng thế $V = 0$ khép kín quanh một điện tích. Điện tích nào có độ lớn lớn hơn? (b) Xếp các điểm $A$, $B$, $C$ và $D$ theo độ lớn của điện trường, từ lớn nhất. (c) Tại $A$ điện trường hướng về phía nào? (d) Trên đường thẳng qua hai điện tích, các đường đẳng thế $\qty{800}{V}$ và $\qty{400}{V}$ nằm ở hai bên của $B$. Đọc khoảng cách giữa chúng trên bản đồ, và ước lượng điện trường tại $B$.
:::

::: figure fig:pot-exr-rank-map {fig=e1-04-exr-rank-map width=1}
Các đường đẳng thế của $+\qty{4.0}{nC}$ và $-\qty{2.0}{nC}$, cứ $\qty{200}{V}$ một đường, tính từ @eq:pot-superposition, với bốn điểm từ $A$ đến $D$ (@exr:pot-rank-map). Đường đẳng thế $V = 0$ được vẽ đậm hơn.
:::

::: exercise exr:pot-from-v {level=1 kind=computation}
Trong một miền không gian, điện thế là $V = a x^2 - b x y + c z$, với $a = \qty{5.0}{V/m^2}$, $b = \qty{3.0}{V/m^2}$ và $c = \qty{2.0}{V/m}$. Tìm điện trường tại điểm $(x, y, z) = (\qty{1.0}{m}, \qty{2.0}{m}, 0)$, và độ lớn của nó.
:::

::: exercise exr:pot-plates-proton {level=2 kind=computation}
Hai bản phẳng song song rộng đặt cách nhau $d = \qty{2.0}{cm}$, và hiệu điện thế giữa chúng là $\Delta V = \qty{500}{V}$. Một proton rời bản dương từ trạng thái nghỉ. (a) Tìm điện trường giữa hai bản. (b) Tìm tốc độ của proton khi nó tới bản âm. (c) Ở khoảng cách bao nhiêu tính từ bản dương thì động năng của nó bằng $\qty{200}{eV}$?
:::
