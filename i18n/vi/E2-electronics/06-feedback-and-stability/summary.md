---
title: Tóm tắt
source: content/E2-electronics/06-feedback-and-stability/summary.md
source_hash: "61477056"
translator: agent
reviewed_by: ""
---

- Một vòng hồi tiếp có một khối thuận với hệ số khuếch đại $A$, một nút làm phép trừ, và một khối hồi tiếp trả về phần $\beta_\mathrm{f}$ của đầu ra. Hệ số khuếch đại vòng kín là $G = A/(1 + L)$, với hệ số khuếch đại vòng $L = A\beta_\mathrm{f}$. Khi $L$ lớn lên, $G$ tiến tới $1/\beta_\mathrm{f}$.
- Hồi tiếp là âm khi tín hiệu quay về chống lại sự thay đổi đã gây ra nó. Khi đó sai lệch bằng đầu vào chia cho $1 + L$. Một thay đổi của $A$, hay một sai số mà khối thuận thêm vào đầu ra của nó, cũng bị chia cho $1 + L$. Một thay đổi của khối hồi tiếp thì đi qua nguyên vẹn.
- Khi vòng được khép quanh một cặp đẩy kéo, vùng chết ở mỗi lần đi qua mức giữa co lại từ $\qty{0.2}{ms}$ còn vài micrô giây, là thời gian bộ khuếch đại thuật toán cần để nhảy qua khoảng hở.
- Hồi tiếp đổi hệ số khuếch đại lấy dải thông: tần số gãy của khối thuận dời lên $1 + L$ lần, và hệ số khuếch đại giảm cũng chừng ấy lần.
- Một hàm sin quay về với pha $-180^\circ$ sẽ cộng vào đầu vào, và hồi tiếp là dương. Trong một vòng có độ lớn chỉ giảm theo tần số, nó lớn lên sau mỗi lượt nếu ở đó $\lvert L\rvert > 1$.
- Độ dự trữ pha $\varphi_\mathrm{m}$ bằng $180^\circ$ cộng pha của $L$ tại tần số cắt $f_\mathrm{x}$, nơi $\lvert L\rvert = 1$. Một vòng ổn định khi độ dự trữ dương, và êm khi nó vào khoảng $60^\circ$ trở lên.
- Một cực quay pha nhiều nhất $90^\circ$, nên một vòng gồm một bộ khuếch đại thuật toán và các điện trở không thể dao động. Một cực thứ hai ở $f_2$ tạo ra một vòng bậc hai với $f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2}$ và $Q = \sqrt{f_\mathrm{u}/f_2}$. Tại $f_\mathrm{x}$, hệ số khuếch đại vòng kín có độ lớn $(1/\beta_\mathrm{f})/[2\sin(\varphi_\mathrm{m}/2)]$.
- Điện dung của điốt quang là một cực thứ hai trong bộ khuếch đại của nó, và không có tụ điện mắc song song với $R_\mathrm{f}$ thì vòng rung. Một tụ $C_\mathrm{f} \approx \sqrt{C_\mathrm{d}/(2\pi R_\mathrm{f}f_\mathrm{GBW})}$ đặt một điểm không vào khối hồi tiếp và chữa được vòng.
- Theo điều kiện Barkhausen, một vòng duy trì được một hàm sin tần số $f_0$ mà không cần đầu vào nếu hệ số khuếch đại đi hết một vòng bằng 1 tại $f_0$. Pha chọn tần số, còn độ lớn quyết định hàm sin lớn lên hay tắt dần.
- Mạch dao động cầu Wien cấp cho một bộ khuếch đại không đảo có hệ số khuếch đại $K = 3$ qua một mạng trả về $1/3$ không có pha tại $f_0 = 1/(2\pi RC)$. Khi $K$ lớn hơn 3, hàm sin tăng theo $\mathrm{e}^{\sigma t}$ với $\sigma = (K - 3)/(2RC)$ cho tới khi bị xén, trừ khi một bóng đèn hay hai điốt giữ $K$ ở 3.
- Mạch dao động dịch pha quay pha $180^\circ$ bằng ba mắt $C$ và $R$ tại $f_0 = 1/(2\pi\sqrt{6}\,RC)$, nơi thang cho qua $1/29$; một bộ khuếch đại đảo có hệ số khuếch đại 29 khép vòng.
- Micrô và loa tạo thành một vòng có thời gian trễ $\tau = d/c$. Các cao độ được phép nằm gần các bội số của $1/\tau$, và tiếng rú lấy cao độ có hệ số khuếch đại vòng lớn nhất trên 1, ở gần đỉnh của dải thông. Giảm hệ số khuếch đại hay tăng khoảng cách sẽ chặn nó; đảo dấu chỉ làm nó dời đi.

- Một bộ so sánh nhận một tín hiệu chậm và có nhiễu sẽ đổi trạng thái nhiều lần gần ngưỡng của nó. Một trigơ Schmitt đưa phần $\beta_\mathrm{f} = R_1/(R_1 + R_2)$ của đầu ra về đầu vào không đảo. Đầu vào tăng làm nó đổi trạng thái ở $V_\mathrm{T+}$, đầu vào giảm làm nó đổi ở $V_\mathrm{T-}$, và giữa hai ngưỡng là khoảng hở $\beta_\mathrm{f}(V_\mathrm{OH} - V_\mathrm{OL})$. Ở giữa hai ngưỡng, đầu ra giữ trạng thái cuối cùng của nó: đó là hiện tượng trễ của một mạch điện.
- Hồi tiếp dương với hệ số khuếch đại vòng lớn hơn 1 và không có thời gian trễ thì không dao động: nó đưa đầu ra tới một mức nguồn và giữ ở đó.
- Một mạch dao động tích thoát nạp một tụ điện qua $R$ từ chính đầu ra của nó, giữa hai ngưỡng của một trigơ Schmitt. Khi đầu ra dao động đều hai bên mức tham chiếu, $T = 2RC\ln[(1 + \beta_\mathrm{f})/(1 - \beta_\mathrm{f})]$. Đầu ra của nó là một sóng vuông, do $RC$ và các ngưỡng quyết định, chứ không do một cộng hưởng.
- Các ngưỡng của 74HC14 có thể nằm bất cứ đâu trong những khoảng rộng, nên một mạch dao động dùng một cổng có thể khác nhau tới gần sáu lần giữa các vi mạch.
- Mạch định thời 555 chứa một cầu chia gồm ba điện trở bằng nhau, hai bộ so sánh ở $\tfrac{2}{3}V_\mathrm{CC}$ và $\tfrac{1}{3}V_\mathrm{CC}$, một mạch lật, một tầng ra và một khóa xả. Khi làm mạch dao động, $t_\mathrm{H} = (R_\mathrm{A} + R_\mathrm{B})C\ln 2$, $t_\mathrm{L} = R_\mathrm{B}C\ln 2$ và $f \approx 1{,}44/[(R_\mathrm{A} + 2R_\mathrm{B})C]$. Nguồn bị triệt tiêu khỏi công thức, nên tần số hầu như không phụ thuộc vào nó. Đầu ra luôn ở mức cao trong hơn một nửa mỗi chu kì.
- Công thức dừng lại ở khóa xả, với $\qty{0.15}{V}$ làm $t_\mathrm{L}$ dài thêm 3,7 % ở $\qty{9}{V}$, và ở các điện trở trên khoảng $\qty{3.4}{MΩ}$ hay các tần số trên khoảng $\qty{100}{kHz}$. Tần số trôi 0,015 % cho mỗi độ và 0,3 % cho mỗi vôn. Ở $\qty{5}{V}$, mức cao của đầu ra chỉ còn $\qty{3.3}{V}$ khi dòng là $\qty{100}{mA}$.
- Trong bài thực hành, đồng hồ đo nguồn, các điện trở, các tụ điện khi đã tháo khỏi mạch và tần số; card âm thanh đọc đầu ra qua một cầu chia. Thời gian $t_\mathrm{H}$ cho biết tụ điện khi nằm trong mạch, còn $t_\mathrm{L}/t_\mathrm{H}$ cho biết hiệu điện thế của khóa xả. Một tụ hóa sai số $\pm 20$ % có thể làm tần số lệch 10 % mà không có lỗi nào.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | hệ số khuếch đại vòng, $A\beta_\mathrm{f}$, hệ số khuếch đại đi hết một vòng | @sec:fbk-loop |
| $A$ | hệ số khuếch đại của phần thuận của một vòng, có thể đổi theo tần số | @sec:fbk-loop |
| $\varphi_\mathrm{m}$ | độ dự trữ pha của một vòng, 180° cộng pha của hệ số khuếch đại vòng ở chỗ độ lớn của nó bằng 1 | @sec:fbk-stability |
| $f_\mathrm{x}$ | tần số cắt, nơi độ lớn của hệ số khuếch đại vòng bằng 1 | @sec:fbk-stability |
| $Q$ | hệ số phẩm chất của một vòng kín bị rung | @sec:fbk-stability |
| $C_\mathrm{d}$ | điện dung của một điốt quang | @sec:fbk-stability |
| $f_0$ | tần số của một mạch dao động | @sec:fbk-oscillators |
| $K$ | hệ số khuếch đại của bộ khuếch đại trong một mạch dao động; với tiếng rú, hệ số khuếch đại vòng ở đỉnh của loa khi micrô ở 1 m | @sec:fbk-oscillators |
| $\tau$ | thời gian trễ đi hết một vòng | @sec:fbk-oscillators |
| $V_\mathrm{T+}$ | ngưỡng trên của một trigơ Schmitt | @sec:fbk-schmitt |
| $V_\mathrm{T-}$ | ngưỡng dưới của một trigơ Schmitt | @sec:fbk-schmitt |
| $V_\mathrm{OH}$ | mức cao của một đầu ra | @sec:fbk-schmitt |
| $V_\mathrm{OL}$ | mức thấp của một đầu ra | @sec:fbk-schmitt |
| $R_\mathrm{A}$ | điện trở định thời phía trên của một mạch dao động 555, từ nguồn tới chân 7 | @sec:fbk-555 |
| $R_\mathrm{B}$ | điện trở định thời phía dưới của một mạch dao động 555, từ chân 7 tới tụ điện | @sec:fbk-555 |
| $t_\mathrm{H}$ | thời gian đầu ra của mạch 555 ở mức cao trong mỗi chu kì | @sec:fbk-555 |
| $t_\mathrm{L}$ | thời gian đầu ra của mạch 555 ở mức thấp trong mỗi chu kì | @sec:fbk-555 |
| $V_\mathrm{d}$ | hiệu điện thế trên khóa xả của mạch 555 khi khóa đóng | @sec:fbk-555 |
