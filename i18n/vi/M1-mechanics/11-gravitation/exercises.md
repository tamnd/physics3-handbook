---
title: Bài tập
source: content/M1-mechanics/11-gravitation/exercises.md
source_hash: "5ed81e5e"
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
Một đường hầm thẳng nối hai thành phố xuyên qua một Trái Đất đồng nhất với $R_\oplus = \qty{6371}{km}$ và $g_\text{s} = \qty{9.82}{m/s^2}$. Điểm giữa của đường hầm cách tâm một khoảng $R_\oplus/2$. Một chiếc xe lăn qua đường hầm không có ma sát, bắt đầu từ trạng thái nghỉ. (a) Đường hầm dài bao nhiêu? (b) Chuyến đi mất bao lâu? (c) Tốc độ lớn nhất của xe là bao nhiêu, và xe đạt tốc độ đó ở đâu?
:::

::: exercise exr:density-linear {level=3 kind=derivation}
Một hành tinh bán kính $R$ có khối lượng riêng $\rho(r) = \rho_0 (1 - r/R)$: lớn nhất tại tâm và bằng không tại bề mặt. (a) Tìm khối lượng $m(r)$ nằm trong bán kính $r$, và khối lượng toàn phần $M$. (b) Tìm trường $g(r)$ bên trong hành tinh. (c) Tại $r$ nào thì trường lớn nhất, và tại đó nó lớn bao nhiêu so với trường tại bề mặt? (d) So sánh kết quả của bạn với trường của PREM trên @fig:field-inside-earth.
:::

::: exercise exr:water-tunnel {level=3 kind=derivation}
Một đường hầm thẳng đi qua tâm của một Trái Đất đồng nhất không quay, được bịt kín ở hai đầu và chứa nước. Nước chiếm đường hầm từ $x = -h$ đến $x = h$, trong đó $x$ là vị trí dọc theo đường hầm tính từ tâm, và khoảng không phía ngoài là chân không. (a) Vì sao nước nằm ở giữa, với hai mặt thoáng cách tâm như nhau? (b) Tìm áp suất của nước tại tâm. (c) Tìm áp suất đó cho một đường hầm đầy nước, $h = R_\oplus$, với các số liệu của @exr:tunnel-chord-speed.
:::
