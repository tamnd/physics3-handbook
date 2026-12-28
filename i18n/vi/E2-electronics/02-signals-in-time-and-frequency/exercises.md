---
title: Bài tập
source: content/E2-electronics/02-signals-in-time-and-frequency/exercises.md
source_hash: "7d96afd4"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương, từ tín hiệu và các hàm sin của chúng đến bài thực hành với card âm thanh.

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

## Một mạch, hai bức tranh

::: exercise exr:sig-scope-rise {level=1 kind=computation}
Một máy hiện sóng được bán với nhãn "$\qty{20}{MHz}$", và đáp ứng của nó không có đỉnh. (a) Tìm thời gian tăng của chính nó. (b) Một sườn có thời gian tăng thật là $\qty{10}{ns}$ đi vào máy. Dùng quy tắc ở @ex:sig-rise-time để tìm thời gian tăng hiện trên màn hình. (c) Máy hiện sóng phải có bề rộng dải thông bao nhiêu để sườn đó hiện ra với thời gian tăng dài hơn thật không quá 5 %?
:::

::: exercise exr:sig-square-design {level=2 kind=computation}
Một sóng vuông $\qty{1.0}{kHz}$, từ $\qty{0}{V}$ đến $\qty{1.0}{V}$, đi vào một bộ lọc thông thấp RC. Bạn muốn trong mỗi nửa chu kì, tín hiệu ra tiến đến $\qty{1.0}{V}$, và đến $\qty{0}{V}$, với sai lệch không quá 1 %. (a) Dùng @eq:sig-square-levels để tìm $RC$ lớn nhất và tần số gãy nhỏ nhất. (b) Tìm thời gian tăng của tín hiệu ra. (c) Tần số gãy gấp bao nhiêu lần tần số của sóng? So sánh với ý nghĩ rằng một bộ lọc phải cho qua nhiều hoạ âm thì sóng vuông mới giữ được dạng vuông.
:::

::: exercise exr:sig-card-square {level=2 kind=context}
Một card âm thanh có bộ lọc thông cao ở đầu vào như ở @fig:sig-card-input, với $f_\mathrm{L} = \qty{8.0}{Hz}$, và toàn thang $\qty{1.0}{V}$. Nó ghi một sóng vuông $\qty{20}{Hz}$ đi giữa $\qty{-0.70}{V}$ và $\qty{+0.70}{V}$. (a) @eq:sig-tilt cho độ sụt bằng bao nhiêu, và vì sao kết quả đó không thể đúng? (b) Ở trạng thái ổn định, tìm hiệu điện thế ở đầu và ở cuối mỗi đoạn đỉnh phẳng của bản ghi. (Mỗi sườn nhảy một bước $\qty{1.40}{V}$, và do tính đối xứng, mỗi đoạn đỉnh bắt đầu ở đúng chỗ mà đoạn đáy trước đó bắt đầu, với dấu ngược lại.) (c) Bản ghi có bị xén đỉnh không, dù sóng ở giắc cắm vẫn nằm trong toàn thang? (d) Sóng vuông có tần số từ bao nhiêu trở lên thì bị sụt không quá 10 %?
:::

## Khi dây dẫn không chỉ là dây dẫn

::: exercise exr:sig-guitar-cable {level=2 kind=context}
Một cây đàn guitar điện được nối với bộ khuếch đại của nó bằng $\qty{6.0}{m}$ cáp, có điện dung giữa hai dây là $\qty{100}{pF}$ cho mỗi mét. Ở gần đầu trên của dải tần, bộ thu âm (pickup) của đàn có thể mô hình hoá, một cách thô, bằng một nguồn có điện trở Thévenin $\qty{50}{kΩ}$. (a) Với $v = \qty{2.0e8}{m/s}$, sợi cáp có coi được là thông số tập trung ở $\qty{20}{kHz}$ không? (b) Coi sợi cáp như một tụ điện, và tìm tần số gãy của bộ lọc thông thấp mà nó tạo thành cùng với bộ thu âm. Người chơi đàn nghe thấy gì? (c) Một micrô có điện trở Thévenin $\qty{200}{Ω}$ được nối bằng $\qty{50}{m}$ cùng loại cáp đó. Tìm tần số gãy, và cho biết vì sao cáp dài gây rắc rối cho nguồn này mà không gây rắc rối cho nguồn kia.
:::

::: exercise exr:sig-twin-lead {level=1 kind=computation}
Dây dẹt hai sợi song hành, trước đây dùng để nối ăng-ten của máy thu thanh và máy thu hình, có $L' = \qty{1.22}{\mu H/m}$ và $C' = \qty{13.5}{pF/m}$. (a) Tìm $Z_0$ và tốc độ $v$, tính theo phần của $c$. (b) Ở $\qty{100}{MHz}$, một đoạn dây này dài tối đa bao nhiêu thì còn coi được là thông số tập trung? (c) Ở tần số đó, đầu xa của một đoạn dây dài $\qty{3.0}{m}$ trễ pha so với đầu gần bao nhiêu?
:::

## Card âm thanh và bài thực hành

::: exercise exr:sig-lab-loading {level=2 kind=computation}
Trong @lab:sig-bode, kênh phải, với $R_\mathrm{in} = \qty{20}{kΩ}$, đọc tín hiệu ra của bộ lọc thông thấp có $R = \qty{1.0}{kΩ}$ và $C = \qty{100}{nF}$. (a) Từ $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$, tìm hệ số khuếch đại ở tần số thấp, theo đêxiben, và tần số gãy, nơi hệ số khuếch đại bằng $1/\sqrt{2}$ giá trị đó. (b) Điện trở vào phải bằng bao nhiêu để mức suy giảm ở tần số thấp dưới $0{,}1$ dB? (c) Một học sinh tạo cùng tần số gãy đó, $\qty{1.59}{kHz}$, từ $\qty{100}{kΩ}$ và $\qty{1.0}{nF}$. Card ghi được hệ số khuếch đại ở tần số thấp và tần số gãy bằng bao nhiêu?
:::

::: exercise exr:sig-lab-q {level=3 kind=data}
Dùng bản ghi mô phỏng của bộ lọc thông dải trong @lab:sig-bode. (a) Tìm tần số trung tâm, nơi pha đi qua số không, bằng cách nội suy giữa hai điểm của bảng. (b) Đỉnh ở $-2{,}3$ dB. Tìm hai tần số tại đó hệ số khuếch đại thấp hơn đỉnh $3$ dB, bằng cách nội suy tuyến tính hệ số khuếch đại tính theo đêxiben giữa các điểm kề nhau. Tìm bề rộng dải thông và $Q$. (c) So sánh với $Q = \omega_0L/(R' + R_\mathrm{coil})$ khi $L = \qty{10}{mH}$, $f_0 = \qty{5.03}{kHz}$ và $R' + R_\mathrm{coil} = \qty{130}{Ω}$. (d) Từ bảng, đọc pha tại hai tần số bạn vừa tìm được. Theo @sec:sig-second-order, pha ở đó phải bằng bao nhiêu?
:::
