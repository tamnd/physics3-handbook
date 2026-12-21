---
title: Bài tập
source: content/M1-mechanics/11-gravitation/exercises.md
source_hash: "14228f98"
translator: agent:m1ch11
reviewed_by: ""
---

Lấy $G = \const[3]{G}$. Cho mỗi đáp số với số chữ số có nghĩa của số liệu.

## Phép thử Mặt Trăng và định luật hấp dẫn

::: exercise exr:earth-moon-force {level=1 kind=computation}
Khối lượng của Trái Đất là \qty{5.97e24}{kg}, khối lượng của Mặt Trăng là \qty{7.35e22}{kg}, và khoảng cách giữa tâm của chúng là \qty{3.84e8}{m}. (a) Tìm lực của Trái Đất tác dụng lên Mặt Trăng. (b) Tìm gia tốc mà lực này gây ra cho Mặt Trăng và gia tốc mà nó gây ra cho Trái Đất. (c) Vật nào hút vật kia mạnh hơn?
:::

::: exercise exr:g-on-mars {level=1 kind=computation}
Sao Hỏa có khối lượng \qty{6.42e23}{kg} và bán kính trung bình \qty{3.39e6}{m}. (a) Tìm trường hấp dẫn tại bề mặt của nó. (b) Một người có thể nâng một cái túi \qty{20}{kg} trên Trái Đất. Với cùng một lực, người đó có thể nâng một khối lượng lớn đến đâu trên Sao Hỏa?
:::

::: exercise exr:two-people {level=1 kind=estimation}
Ước lượng lực hấp dẫn giữa hai người đứng cách nhau \qty{1}{m}. Coi mỗi người là một quả cầu. So sánh lực này với trọng lượng của một người. Vì sao mô hình hai quả cầu đủ tốt cho một phép ước lượng?
:::

::: exercise exr:phobos-moon-test {level=1 kind=computation}
Hãy làm phép thử Mặt Trăng cho Sao Hỏa. Vệ tinh Phobos của nó chuyển động trên một đường gần tròn bán kính \qty{9376}{km} quanh tâm Sao Hỏa, với chu kì \qty{7.65}{h}. Bán kính của Sao Hỏa là \qty{3390}{km}, và trường tại bề mặt của nó là \qty{3.73}{m/s^2}. (a) Tìm gia tốc hướng tâm của Phobos. (b) Tìm gia tốc mà định luật nghịch đảo bình phương dự đoán từ trường tại bề mặt. (c) Hai giá trị chênh nhau bao nhiêu phần trăm?
:::

::: exercise exr:earth-sun-zero {level=2 kind=computation}
Khối lượng của Mặt Trời gấp 332 946 lần khối lượng của Trái Đất, và khoảng cách giữa chúng là $\const[3]{au}$. (a) Tìm điểm trên đường thẳng nối chúng tại đó trường của hai vật triệt tiêu nhau. (b) So sánh khoảng cách từ điểm đó đến Trái Đất với khoảng cách đến Mặt Trăng, \qty{3.84e8}{m}. (c) Mặt Trăng luôn ở xa hơn điểm này. Vì sao Mặt Trăng vẫn quay quanh Trái Đất? Hãy trả lời ngắn gọn bằng lời; Chương 13 sẽ xét đầy đủ câu hỏi này.
:::

## Định lý vỏ cầu và trường bên trong một vật

::: exercise exr:ring-axis {level=2 kind=derivation}
Một vành mỏng đồng nhất có khối lượng $M$ và bán kính $a$. (a) Chứng tỏ rằng trường tại một điểm trên trục của vành, cách tâm của nó một khoảng $z$, hướng về tâm và có độ lớn
$$ g = \frac{GMz}{(a^2 + z^2)^{3/2}} . $$
(b) Kiểm tra rằng trường bằng không tại tâm và gần bằng $GM/z^2$ ở xa. (c) Tại $z$ nào thì trường lớn nhất? (d) Chứng tỏ rằng lực hút của một vành trong @der:shell-theorem chính là công thức này, với bán kính $a = R\sin\theta$ và khoảng cách dọc theo trục $z = r - R\cos\theta$.
:::

::: exercise exr:tunnel-chord-speed {level=2 kind=computation}
Một đường hầm thẳng nối hai thành phố xuyên qua một Trái Đất đồng nhất với $R_\oplus = \const{R_E_mean}$ và $g_\text{s} = \qty{9.82}{m/s^2}$. Điểm giữa của đường hầm cách tâm một khoảng $R_\oplus/2$. Một chiếc xe lăn qua đường hầm không có ma sát, bắt đầu từ trạng thái nghỉ. (a) Đường hầm dài bao nhiêu? (b) Chuyến đi mất bao lâu? (c) Tốc độ lớn nhất của xe là bao nhiêu, và xe đạt tốc độ đó ở đâu?
:::

::: exercise exr:density-linear {level=3 kind=derivation}
Một hành tinh bán kính $R$ có khối lượng riêng $\rho(r) = \rho_0 (1 - r/R)$: lớn nhất tại tâm và bằng không tại bề mặt. (a) Tìm khối lượng $m(r)$ nằm trong bán kính $r$, và khối lượng toàn phần $M$. (b) Tìm trường $g(r)$ bên trong hành tinh. (c) Tại $r$ nào thì trường lớn nhất, và tại đó nó lớn bao nhiêu so với trường tại bề mặt? (d) So sánh kết quả của bạn với trường của PREM trên @fig:field-inside-earth.
:::

::: exercise exr:water-tunnel {level=3 kind=derivation}
Một đường hầm thẳng đi qua tâm của một Trái Đất đồng nhất không quay, được bịt kín ở hai đầu và chứa nước. Nước chiếm đường hầm từ $x = -h$ đến $x = h$, trong đó $x$ là vị trí dọc theo đường hầm tính từ tâm, và khoảng không phía ngoài là chân không. (a) Vì sao nước nằm ở giữa, với hai mặt thoáng cách tâm như nhau? (b) Tìm áp suất của nước tại tâm. (c) Tìm áp suất đó cho một đường hầm đầy nước, $h = R_\oplus$, với các số liệu của @exr:tunnel-chord-speed.
:::

## Thế năng và sự thoát

::: exercise exr:asteroid-escape {level=1 kind=computation}
Một tiểu hành tinh nhỏ là một quả cầu bán kính \qty{5.0}{km} và khối lượng riêng \qty{2000}{kg/m^3}. (a) Tìm tốc độ thoát của nó. (b) Trên Trái Đất, bạn có thể nhảy cao khoảng \qty{0.5}{m}. Bạn rời mặt đất với tốc độ bao nhiêu? (c) Bạn có thể nhảy thoát khỏi tiểu hành tinh đó không?
:::

::: exercise exr:mgh-first-term {level=2 kind=derivation}
Một quả bóng được ném thẳng đứng lên từ bề mặt của một hành tinh bán kính $R$ với tốc độ $v_0$, không có không khí. Với thế năng $mg_\text{s}h$ của Chương 6, nó lên đến độ cao $h_0 = v_0^2/(2g_\text{s})$. (a) Dùng @eq:gravitational-potential-energy để chứng tỏ rằng nó lên đến độ cao $h = h_0/(1 - h_0/R)$. (b) Chứng tỏ rằng $h_0$ là số hạng đầu tiên trong chuỗi của $h$ theo $h_0/R$, và tìm số hạng thứ hai. (c) Trên Trái Đất, với $R_\oplus = \const{R_E_mean}$ và $g_\text{s} = \qty{9.82}{m/s^2}$, $h_0$ đúng đến 1 phần trăm cho tới tốc độ $v_0$ nào? So sánh tốc độ này với tốc độ vũ trụ cấp II.
:::

::: exercise exr:potential-inside-ball {level=3 kind=derivation}
(a) Suy ra @eq:potential-uniform-ball cho thế bên trong một quả cầu đồng nhất khối lượng $M$ và bán kính $R$. (b) Một quả bóng được bắn từ tâm lên dọc theo đường hầm qua tâm của một Trái Đất đồng nhất. Nó cần tốc độ bao nhiêu để rời Trái Đất mãi mãi? So sánh tốc độ đó với tốc độ thoát từ bề mặt, và cho giá trị số với Trái Đất, lấy $GM = \const{GM_E}$ và $R = \const{R_E_mean}$.
:::

## g trên Trái Đất thật và phép cân Trái Đất

::: exercise exr:plane-weight {level=2 kind=context}
Một hành khách \qty{70}{kg} đứng trên một cái cân sức khỏe trên mặt đất. Sau đó cô ấy đứng trên cùng cái cân đó trong một máy bay bay ngang với tốc độ không đổi ở độ cao \qty{10}{km} so với mặt đất. Bỏ qua sự quay của Trái Đất và độ cong của đường bay. (a) Trọng lượng của cô ấy trong máy bay nhỏ hơn bao nhiêu niutơn? (b) Số chỉ của cân giảm bao nhiêu kilôgam? (c) Cô ấy có thể thấy sự thay đổi này trên một cái cân sức khỏe đọc được đến \qty{0.1}{kg} không?
:::

::: exercise exr:pendulum-clock {level=2 kind=context}
Một đồng hồ quả lắc chạy đúng giờ ở mực nước biển tại Hà Nội, ở vĩ độ $21{,}0^\circ$. Người ta chuyển nó đến mực nước biển tại Oslo, ở vĩ độ $59{,}9^\circ$. (a) Tìm $g$ tại hai nơi từ @eq:normal-gravity. (b) Ở Oslo đồng hồ chạy nhanh hay chậm, và lệch bao nhiêu giây trong một ngày? (c) Phải thay đổi chiều dài con lắc bao nhiêu để chỉnh lại nó?
:::

::: exercise exr:mountain-plumb {level=2 kind=estimation}
Coi một ngọn đồi là một khối đá hình cầu bán kính \qty{1}{km} và khối lượng riêng \qty{2700}{kg/m^3}. Một dây dọi treo ở chân đồi, cách tâm khối cầu \qty{1}{km}, ngang mức với tâm đó. Ước lượng góc mà lực hút của ngọn đồi làm dây dọi lệch khỏi phương thẳng đứng, tính bằng giây cung. Các nhà thiên văn thế kỉ mười tám đã đo những góc cỡ này bằng cách so với các ngôi sao. Nếu biết thể tích và khối lượng riêng của ngọn đồi, một phép đo như vậy sẽ cho ta điều gì?
:::

::: exercise exr:cavendish-wires {level=2 kind=data}
Dùng bộ dữ liệu `cavendish-1798` của @lab:cavendish. (a) Tìm giá trị trung bình và độ bất định chuẩn của giá trị trung bình cho sáu giá trị đầu, mà Cavendish đo với sợi dây thứ nhất của ông. Làm tương tự cho 23 giá trị cuối. (b) Hiệu của hai giá trị trung bình có lớn hơn hai lần độ bất định của nó không? (c) Bạn nên dùng cả 29 giá trị cho kết quả, hay chỉ 23 giá trị cuối? Hãy nêu một lí do cho mỗi lựa chọn.
:::

::: exercise exr:lab-g-result {level=2 kind=data}
Một bạn đọc ở Hà Nội, tại vĩ độ $21{,}0^\circ$ và độ cao \qty{15}{m}, đã làm @lab:phone-pendulum-g. Phép khớp $T^2L$ theo $L^2$ cho hệ số góc $b = \qty{4.034}{s^2/m}$ với độ bất định chuẩn \qty{0.004}{s^2/m}. (a) Tìm $g$ và độ bất định chuẩn của nó. (b) So sánh nó với trọng lực chuẩn của @eq:normal-gravity tại nơi đó. (c) Bạn đọc giữ biên độ dưới $5^\circ$. Biên độ có thể làm thay đổi $g$ nhiều nhất bao nhiêu, và theo chiều nào? Điều đó có quan trọng so với độ bất định ở câu (a) không?
:::
