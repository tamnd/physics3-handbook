---
title: Bài tập
source: content/E2-electronics/02-signals-in-time-and-frequency/exercises.md
source_hash: "d9ace6fc"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương, từ tín hiệu và các hàm sin của chúng đến các mạch bậc hai.

## Tín hiệu và các hàm sin

::: exercise exr:sig-rms-sum {level=1 kind=computation}
(a) Một hiệu điện thế gồm một phần không đổi $\qty{2.0}{V}$ cộng với một hàm sin biên độ $\qty{3.0}{V}$. Tìm giá trị hiệu dụng của nó. (b) Một hiệu điện thế là tổng của một hàm sin biên độ $\qty{1.0}{V}$ ở $\qty{1}{kHz}$ và một hàm sin biên độ $\qty{0.50}{V}$ ở $\qty{3}{kHz}$. Tìm giá trị hiệu dụng của nó. (c) Vì sao ở câu (b) ta được cộng bình phương các giá trị hiệu dụng, dù hai hàm sin không cùng nhịp? Quy tắc ấy có còn đúng với hai hàm sin cùng tần số không?
:::

::: exercise exr:sig-delay {level=2 kind=context}
Một thay đổi truyền dọc theo cáp đồng trục với tốc độ bằng $0{,}66$ lần tốc độ ánh sáng. (a) Nó mất bao lâu để đi hết một sợi cáp dài $\qty{5.0}{m}$? (b) Độ trễ đó làm một hàm sin $\qty{100}{MHz}$, và một hàm sin $\qty{20}{kHz}$, lệch pha bao nhiêu độ? (c) Dựa vào các kết quả, hãy cho biết sợi nào trong hai sợi cáp ở phần mở đầu "chỉ là một đôi dây".
:::

::: exercise exr:sig-triangle {level=2 kind=computation}
Một sóng tam giác biên độ $A$ và tần số góc $\omega$ là tổng
$$ v(t) = \frac{8A}{\pi^2}\left(\sin\omega t - \frac{1}{9}\sin3\omega t + \frac{1}{25}\sin5\omega t - \dots\right) . $$
(a) Sóng tam giác đi theo các đoạn thẳng giữa $-A$ và $A$. Chứng minh rằng trung bình bình phương của nó là $A^2/3$. (b) Thành phần cơ bản mang bao nhiêu phần của trung bình bình phương đó? So sánh với con số $0{,}811$ của sóng vuông ở @ex:sig-square-power, và giải thích vì sao sóng tam giác gần với hàm sin hơn. (Nếu muốn kiểm tra rằng mọi số hạng cộng lại thành $A^2/3$, hãy dùng $\sum 1/n^4 = \pi^4/96$ lấy trên các $n$ lẻ.)
:::

## Đáp ứng ở mỗi tần số

::: exercise exr:sig-corner-design {level=1 kind=computation}
Một đường dây điện thoại truyền tiếng nói đến khoảng $\qty{3.4}{kHz}$. Bạn muốn một bộ lọc thông thấp RC có tần số gãy này, với một tụ điện $\qty{10}{nF}$. (a) Tìm điện trở. (b) Điện trở được bán theo các bậc $\qty{3.3}{kΩ}$, $\qty{3.9}{kΩ}$, $\qty{4.7}{kΩ}$ và $\qty{5.6}{kΩ}$. Chọn giá trị gần nhất, và tìm tần số gãy mà nó cho. (c) Tìm hệ số khuếch đại ở $\qty{10}{kHz}$, dưới dạng tỉ số và theo đêxiben.
:::

::: exercise exr:sig-coupling {level=2 kind=computation}
Tụ ghép của @ex:sig-coupling cấp tín hiệu cho một đầu vào $\qty{10}{kΩ}$. Bạn muốn hệ số khuếch đại ở $\qty{20}{Hz}$ không dưới $-0{,}5$ dB. (a) Hệ số khuếch đại nhỏ nhất dưới dạng tỉ số là bao nhiêu, và tần số gãy lớn nhất là bao nhiêu? (b) Tìm điện dung nhỏ nhất. (c) Tụ hoá được bán theo các bậc $\qty{1.0}{\mu F}$, $\qty{2.2}{\mu F}$, $\qty{4.7}{\mu F}$ và $\qty{10}{\mu F}$. Bạn chọn tụ nào, và tụ $\qty{2.2}{\mu F}$ cho hệ số khuếch đại bao nhiêu ở $\qty{20}{Hz}$?
:::

::: exercise exr:sig-loaded-filter {level=2 kind=computation}
Bộ lọc thông thấp RC của @ex:sig-corner, với $R = \qty{10}{kΩ}$ và $C = \qty{10}{nF}$, có một tải $\qty{10}{kΩ}$ mắc vào đầu ra. (a) Chứng minh rằng đáp ứng tần số của nó là $H = 1/(2 + \mathrm{i}\omega RC)$. (b) Tìm hệ số khuếch đại ở tần số thấp, dưới dạng tỉ số và theo đêxiben. (c) Tìm tần số gãy, nơi hệ số khuếch đại bằng $1/\sqrt{2}$ giá trị của nó ở tần số thấp. (d) Tìm mạch tương đương Thévenin của bộ lọc ở tần số thấp, và dùng nó để giải thích các kết quả trên.
:::

## Đồ thị Bode

::: exercise exr:sig-db-chain {level=1 kind=computation}
Một ăng-ten cấp cho máy thu một tín hiệu hiệu dụng $\qty{10}{\mu V}$. Tín hiệu đi qua một bộ khuếch đại $+20$ dB, một sợi cáp làm mất $6$ dB, và một bộ khuếch đại $+26$ dB. (a) Tìm hệ số khuếch đại của cả chuỗi theo đêxiben và dưới dạng tỉ số hiệu điện thế, và tín hiệu ra. (b) Cần khuếch đại thêm bao nhiêu đêxiben nữa để tín hiệu đạt giá trị hiệu dụng $\qty{1.0}{V}$? (c) Ở câu (a), công suất của tín hiệu trên cùng một điện trở đã tăng lên bao nhiêu lần?
:::

## Các mạch bậc hai

::: exercise exr:sig-rlc-design {level=2 kind=computation}
Bạn muốn một bộ lọc thông dải nối tiếp có tần số trung tâm $\qty{1.0}{kHz}$ và $Q = 5$, với một cuộn cảm $\qty{10}{mH}$. (a) Tìm điện dung. (b) Tìm điện trở tổng của vòng mạch, và bề rộng dải thông. (c) Dây quấn của cuộn cảm có điện trở $\qty{4.0}{Ω}$. Bạn mắc nối tiếp điện trở nào, và cuộn cảm ảnh hưởng thế nào đến tín hiệu ra, vốn chỉ lấy trên điện trở đó?
:::

::: exercise exr:sig-ringing {level=2 kind=computation}
Một cuộn cảm $\qty{10}{mH}$ có điện trở dây quấn $\qty{20}{Ω}$ và một tụ điện $\qty{100}{nF}$ tạo thành một bộ lọc thông thấp, tín hiệu ra lấy trên tụ điện, và không có điện trở nào khác. (a) Tìm $f_0$ và $Q$. (b) Tìm đỉnh của hệ số khuếch đại, dưới dạng tỉ số và theo đêxiben. (c) Tín hiệu vào nhảy bậc từ $\qty{0}{V}$ lên $\qty{1.0}{V}$. Tìm đỉnh đầu tiên của tín hiệu ra, và số chu kì cho đến khi dao động giảm còn khoảng 4 %.
:::
