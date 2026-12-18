---
title: Bài tập
source: content/M1-mechanics/03-newtons-laws/exercises.md
source_hash: "4b5ff0b2"
translator: agent:m1ch03
reviewed_by: ""
---

Lấy $g = \const[3]{g_n}$ và bỏ qua không khí, trừ khi bài cho khác. Với mỗi bài về lực, hãy vẽ giản đồ lực trước khi viết phương trình.

## Định luật 1 và hệ quy chiếu quán tính

::: exercise exr:frames-inertial {level=1 kind=context}
Với mỗi hệ quy chiếu dưới đây, hãy ước lượng độ lớn gia tốc của nó so với mặt đất. Sau đó cho biết hệ đó có là hệ quy chiếu quán tính với sai số 1 phần trăm của $g$ hay không. (a) Một đoàn tàu hãm phanh từ \qty{30}{m/s} đến dừng hẳn trong \qty{60}{s}. (b) Một ô tô chạy \qty{10}{m/s} trên một vòng xuyến bán kính \qty{20}{m}. (c) Một máy bay bay đều \qty{250}{m/s} theo một đường thẳng.
:::

::: exercise exr:air-track-limit {level=3 kind=data}
Mười lăm giá trị tốc độ trên @fig:air-track-coast ứng với các thời điểm từ \qty{0.1}{s} đến \qty{2.9}{s}, cách nhau \qty{0.2}{s}, và mỗi giá trị có độ bất định chuẩn \qty{0.0071}{m/s}. Coi các giá trị tốc độ là độc lập. (a) Tìm độ bất định chuẩn của hệ số góc của đường thẳng khớp với $v(t)$. (b) Với mức hai độ bất định chuẩn, bản ghi này có thể che giấu một lực ma sát lớn nhất bằng bao nhiêu trên một xe trượt \qty{0.20}{kg}? (c) Bạn thay đổi phép đo như thế nào để giới hạn này nhỏ đi mười lần?
:::

## Lực và khối lượng

::: exercise exr:mass-comparison {level=1 kind=computation}
Một lò xo ở một độ giãn cố định truyền cho vật chuẩn \qty{0.50}{kg} gia tốc \qty{1.2}{m/s^2}. Ở cùng độ giãn đó, nó truyền cho vật thứ hai gia tốc \qty{0.30}{m/s^2}. (a) Khối lượng của vật thứ hai bằng bao nhiêu? (b) Buộc hai vật vào nhau và kéo bằng cùng lò xo ở cùng độ giãn. Gia tốc của chúng bằng bao nhiêu?
:::

::: exercise exr:two-forces-angle {level=1 kind=computation}
Hai lực tác dụng lên một vật khối lượng \qty{2.0}{kg} nằm trên mặt bàn nằm ngang nhẵn, như trên @fig:exr-two-forces. $\mathbf{F}_1$ có độ lớn \qty{6.0}{N} theo trục $x$, và $\mathbf{F}_2$ có độ lớn \qty{8.0}{N} hợp với trục $x$ góc \qty{60}{\degree}. Tìm độ lớn và hướng của hợp lực, và gia tốc của vật.
:::

::: figure fig:exr-two-forces {fig=m1-03-exr-two-forces width=0.6 alt="Top view of a body on a table with two force arrows: F1 of 6 newtons along x and F2 of 8 newtons at 60 degrees to x."}
Hai lực của @exr:two-forces-angle, nhìn từ trên xuống.
:::

::: exercise exr:kibble-power {level=2 kind=estimation}
Ở chế độ chuyển động của một cân Kibble, cuộn dây chuyển động với tốc độ 2 mm/s. Ở chế độ cân, nó giữ một khối lượng \qty{1}{kg}. (a) Dùng @eq:kibble để tìm tích $UI$. (b) Hiệu điện thế ở chế độ chuyển động vào khoảng 1 V. Ở chế độ cân, cuộn dây phải mang dòng điện bao nhiêu? (c) Để đạt độ chính xác 1 phần $10^8$, cân phải biết tốc độ chính xác đến mức nào?
:::

## Định luật 2

::: exercise exr:stop-car {level=1 kind=context}
Một ô tô \qty{1500}{kg} chạy \qty{25}{m/s} (\qty{90}{km/h}) trên đường nằm ngang. Người lái hãm phanh, và xe dừng sau \qty{50}{m} với gia tốc không đổi. Tìm độ lớn gia tốc, thời gian hãm và lực ma sát của mặt đường lên xe.
:::

::: exercise exr:block-pulled-angle {level=2 kind=computation}
Một khối \qty{5.0}{kg} nằm trên sàn nằm ngang không ma sát. Một sợi dây kéo nó với lực \qty{20}{N} hướng lên, hợp với phương ngang góc \qty{30}{\degree}, như trên @fig:exr-block-angle. (a) Tìm gia tốc của khối. (b) Tìm phản lực pháp tuyến của sàn. (c) Lực kéo theo cùng sợi dây phải bằng bao nhiêu để nhấc khối lên khỏi sàn?
:::

::: figure fig:exr-block-angle {fig=m1-03-exr-block-angle width=0.7 alt="A block on a level floor pulled by a rope at 30 degrees above the horizontal with a force of 20 newtons."}
Khối của @exr:block-pulled-angle và sợi dây kéo nó.
:::

::: exercise exr:lift-scale-rope {level=2 kind=context}
Một buồng thang máy \qty{440}{kg} chở một người \qty{60}{kg} đứng trên một cân sức khỏe, như trên @fig:exr-lift-rope. Dây cáp kéo buồng lên với lực \qty{5.5}{kN}. (a) Vẽ giản đồ lực của buồng cùng với người, coi là một vật, và tìm gia tốc. (b) Vẽ giản đồ lực của người, và tìm số chỉ của cân tính bằng kilôgam. (c) Lực căng bằng bao nhiêu thì cân chỉ \qty{60}{kg}?
:::

::: figure fig:exr-lift-rope {fig=m1-03-exr-lift-rope width=0.6 alt="A lift car hangs from a cable with tension 5.5 kilonewtons. Inside, a person stands on a scale."}
Thang máy của @exr:lift-scale-rope.
:::

::: exercise exr:jump-force {level=2 kind=estimation}
Đứng thẳng, khuỵu gối, rồi bật nhảy thẳng lên. Hãy ước lượng lực trung bình của sàn lên chân bạn trong lúc bạn đạp sàn. Dùng khối lượng của chính bạn, độ hạ thấp người khi khuỵu và độ cao của cú nhảy, và nêu rõ mỗi con số bạn giả định. So sánh lực này với trọng lượng của bạn.
:::

## Định luật 3

::: exercise exr:book-pairs {level=1 kind=computation}
Một quyển sách \qty{1.2}{kg} nằm trên bàn, và một bàn tay ấn xuống nó với lực \qty{5.0}{N}. (a) Vẽ giản đồ lực của quyển sách và tìm phản lực pháp tuyến của mặt bàn. (b) Với mỗi lực tác dụng lên quyển sách, hãy nêu cặp lực tương tác của nó: vật tác dụng lực, vật chịu lực, độ lớn và hướng của lực.
:::

## Giản đồ lực và hệ vật

::: exercise exr:three-blocks {level=2 kind=computation}
Ba khối \qty{1.0}{kg}, \qty{2.0}{kg} và \qty{3.0}{kg} nằm thành một hàng trên một mặt bàn nằm ngang không ma sát. Hai sợi dây nhẹ nối chúng với nhau, như trong @fig:exr-three-blocks. Một bàn tay kéo khối \qty{3.0}{kg} bằng một lực nằm ngang \qty{12}{N}. (a) Tìm gia tốc và lực căng của mỗi sợi dây. (b) Bây giờ bàn tay kéo khối \qty{1.0}{kg} với cùng lực đó theo chiều ngược lại. Tìm lại hai lực căng. Vẽ giản đồ lực của từng khối.
:::

::: figure fig:exr-three-blocks {fig=m1-03-exr-three-blocks width=0.8 alt="Three blocks of 1, 2 and 3 kilograms in a row on a table, joined by two strings. A force of 12 newtons pulls the 3 kilogram block to the right."}
Ba khối của @exr:three-blocks.
:::

::: exercise exr:atwood-rider {level=2 kind=computation}
Một máy Atwood có hai vật \qty{1.0}{kg}. Một gia trọng nhỏ \qty{0.10}{kg} đặt trên vật bên phải, như trong @fig:exr-atwood-rider. Hệ bắt đầu chuyển động từ trạng thái nghỉ. (a) Tìm gia tốc và lực căng của dây. (b) Tìm lực của vật tác dụng lên gia trọng. (c) Sau khi vật bên phải đi xuống \qty{0.40}{m}, một vòng chặn nhấc gia trọng ra. Tìm tốc độ của các vật tại thời điểm này, và mô tả chuyển động của chúng sau đó.
:::

::: figure fig:exr-atwood-rider {fig=m1-03-exr-atwood-rider width=0.5 alt="An Atwood machine with two masses of 1.0 kilogram. A small rider of 0.10 kilogram sits on the right mass. A ring is fixed 0.40 metres below the rider."}
Máy Atwood có gia trọng của @exr:atwood-rider. Vòng chặn cho vật bên phải đi qua và giữ gia trọng lại.
:::

::: exercise exr:atwood-table {level=2 kind=derivation}
Một khối khối lượng $m_1$ nằm trên một mặt bàn nằm ngang không ma sát. Một sợi dây nhẹ vắt qua một ròng rọc nhẹ không ma sát ở mép bàn, nối khối này với một vật $m_2$ treo thẳng đứng. (a) Vẽ giản đồ lực của mỗi vật và viết liên kết. (b) Suy ra gia tốc và lực căng. (c) Kiểm tra kết quả với $m_1 = 0$, với $m_2 = 0$ và với $m_1 \gg m_2$. (d) Tìm cả hai đại lượng với $m_1 = \qty{2.0}{kg}$ và $m_2 = \qty{0.50}{kg}$.
:::

::: exercise exr:chain-table {level=3 kind=computation}
Một sợi xích đồng chất dài \qty{1.0}{m} nằm trên một mặt bàn nằm ngang không ma sát, với \qty{0.20}{m} buông qua một mép bàn nhẵn, như trong @fig:exr-chain-table. Xích bắt đầu chuyển động từ trạng thái nghỉ. (a) Chứng minh rằng phần dài $y$ buông qua mép bàn thoả mãn $\ddot{y} = (g/L)y$. (b) Giải phương trình này với các điều kiện ban đầu của bài toán. (c) Tìm thời điểm xích rời khỏi bàn, và tốc độ của nó lúc đó.
:::

::: figure fig:exr-chain-table {fig=m1-03-exr-chain-table width=0.6 alt="A chain lies on a table with a length y hanging over the edge. The total length is L."}
Sợi xích của @exr:chain-table. Phần dài buông qua mép bàn là $y$, và chiều dài toàn bộ là $L$.
:::

::: exercise exr:quadratic-drag {level=3 kind=derivation}
Một người đi xe đạp cùng chiếc xe có tổng khối lượng \qty{80}{kg} chạy theo quán tính trên một con đường nằm ngang với tốc độ \qty{10}{m/s}. Bỏ qua mọi lực dọc theo mặt đường trừ lực cản của không khí, $F = -bv^2$ với $b = \qty{0.20}{kg/m}$. (a) Giải phương trình chuyển động để tìm $v(t)$ và $x(t)$. (b) Khi nào tốc độ bằng một nửa giá trị ban đầu, và lúc đó người đi xe đã đi được bao xa? (c) Người đi xe có bao giờ dừng lại không? Quãng đường có giới hạn không?
:::

## Giải phương trình chuyển động

::: exercise exr:euler-midpoint {level=2 kind=computation}
Dùng chương trình `examples/M1/newton1d`, hoặc một bảng tính, cho mô hình chạy nước rút đã làm tròn $F/m = \qty{10}{m/s^2} - v/(\qty{1.0}{s})$ từ trạng thái nghỉ. (a) Với $\Delta t = \qty{0.1}{s}$, tìm giá trị Euler của $v$ tại $t = \qty{1.0}{s}$ và so sánh với giá trị chính xác. (b) Bắt đầu với $\Delta t = \qty{0.1}{s}$ và giảm bước một nửa mỗi lần cho đến khi sai số của $v$ tại $t = \qty{2.0}{s}$ nhỏ hơn \qty{0.01}{m/s}. Làm việc này với cả hai phương pháp. (c) Mỗi phương pháp phải tính lực bao nhiêu lần để đạt sai số này?
:::

::: exercise exr:bolt-splits {level=2 kind=data}
Bộ dữ liệu `berlin-2009-100m` cho thời gian của Bolt tại mỗi mốc \qty{10}{m} của trận chung kết \qty{100}{m} ở Berlin năm 2009, tính từ tiếng súng [@graubner2011]. Anh qua mốc \qty{10}{m} lúc \qty{1.88}{s}, mốc \qty{20}{m} lúc \qty{2.88}{s} và mốc \qty{30}{m} lúc \qty{3.78}{s}, và thời gian phản xạ của anh là \qty{0.146}{s}. Mỗi thời gian có độ bất định \qty{0.02}{s}. (a) Tìm tốc độ trung bình của anh từ 10 đến \qty{20}{m} và từ 20 đến \qty{30}{m}. (b) Lấy mỗi tốc độ trung bình làm tốc độ tại thời điểm giữa của đoạn đó, tính từ lúc anh bắt đầu chuyển động. Tìm gia tốc trung bình giữa hai thời điểm giữa, và hợp lực trên mỗi kilôgam. (c) Mô hình của @sec:equations-of-motion cho $F_\text{net}/m = (v_\text{max}/\tau)e^{-t/\tau}$ với $v_\text{max} = \qty{12.21}{m/s}$ và $\tau = \qty{1.24}{s}$. So sánh nó với (b) tại thời điểm nằm giữa hai thời điểm giữa. (d) Tìm độ bất định của kết quả (b). Vì sao khớp mô hình với cả mười thời gian là cách tốt hơn để tìm lực?
:::

::: exercise exr:tow-rope {level=2 kind=context}
Chiếc ô tô 1,5 t của bạn bị hết ắc quy trên một con đường dốc lên \qty{10}{\degree} so với phương ngang. Một người bạn muốn kéo nó lên dốc bằng một dây kéo chịu được \qty{5.0}{kN}, như trong @fig:exr-tow-rope. Ma sát lăn của ô tô bằng khoảng 1,5 phần trăm trọng lượng của nó. Bạn muốn đạt tốc độ đi bộ \qty{1.4}{m/s} trong khoảng \qty{3}{s}. Dây có đủ bền không? Người lái xe kéo cần tránh điều gì?
:::

::: figure fig:exr-tow-rope {fig=m1-03-exr-tow-rope width=0.8 alt="Two cars on a road that climbs at 10 degrees. A tow rope joins the front car to the car behind it."}
Việc kéo xe của @exr:tow-rope.
:::

## Các thí nghiệm

::: exercise exr:cart-lab-predict {level=1 kind=data}
Trong @lab:cart-second-law, phép khớp của @fig:cart-a-vs-force cho $M = \qty{1.207}{kg} \pm \qty{0.021}{kg}$ và $F_f = \qty{0.09}{N} \pm \qty{0.03}{N}$. (a) Dự đoán gia tốc của xe khi trong túi có \qty{0.400}{kg} và tổng khối lượng không đổi. (b) Độ bất định nào trong hai độ bất định góp phần nhiều hơn vào độ bất định của dự đoán? (c) Tìm lực căng của dây trong khi túi rơi. Nó có bằng trọng lượng của túi không?
:::
