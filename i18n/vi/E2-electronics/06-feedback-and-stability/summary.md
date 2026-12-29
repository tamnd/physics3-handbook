---
title: Tóm tắt
source: content/E2-electronics/06-feedback-and-stability/summary.md
source_hash: "03d5ede3"
translator: agent
reviewed_by: ""
---

- Một vòng hồi tiếp có một khối thuận với hệ số khuếch đại $A$, một nút làm phép trừ, và một khối hồi tiếp trả về phần $\beta_\mathrm{f}$ của đầu ra. Hệ số khuếch đại vòng kín là $G = A/(1 + L)$, với hệ số khuếch đại vòng $L = A\beta_\mathrm{f}$. Khi $L$ lớn lên, $G$ tiến tới $1/\beta_\mathrm{f}$.
- Hồi tiếp là âm khi tín hiệu quay về chống lại sự thay đổi đã gây ra nó. Khi đó sai lệch bằng đầu vào chia cho $1 + L$. Một thay đổi của $A$, hay một sai số mà khối thuận thêm vào đầu ra của nó, cũng bị chia cho $1 + L$. Một thay đổi của khối hồi tiếp thì đi qua nguyên vẹn.
- Khi vòng được khép quanh một cặp đẩy kéo, khoảng chết ở mỗi lần đi qua mức giữa co lại từ $\qty{0.2}{ms}$ còn vài micrô giây, là thời gian bộ khuếch đại thuật toán cần để nhảy qua khoảng hở.
- Hồi tiếp đổi hệ số khuếch đại lấy dải thông: tần số gãy của khối thuận dời lên $1 + L$ lần, và hệ số khuếch đại giảm cũng chừng ấy lần.
- Một hàm sin quay về với pha $-180^\circ$ sẽ cộng vào đầu vào, và hồi tiếp là dương. Trong một vòng có độ lớn chỉ giảm theo tần số, nó lớn lên sau mỗi lượt nếu ở đó $\lvert L\rvert > 1$.
- Độ dự trữ pha $\varphi_\mathrm{m}$ bằng $180^\circ$ cộng pha của $L$ tại tần số cắt $f_\mathrm{x}$, nơi $\lvert L\rvert = 1$. Một vòng ổn định khi độ dự trữ dương, và êm khi nó vào khoảng $60^\circ$ trở lên.
- Một cực quay pha nhiều nhất $90^\circ$, nên một vòng gồm một bộ khuếch đại thuật toán và các điện trở không thể dao động. Một cực thứ hai ở $f_2$ tạo ra một vòng bậc hai với $f_\mathrm{n} = \sqrt{f_\mathrm{u}f_2}$ và $Q = \sqrt{f_\mathrm{u}/f_2}$. Tại $f_\mathrm{x}$, hệ số khuếch đại vòng kín có độ lớn $(1/\beta_\mathrm{f})/[2\sin(\varphi_\mathrm{m}/2)]$.
- Điện dung của điốt quang là một cực thứ hai trong bộ khuếch đại của nó, và không có tụ điện mắc song song với $R_\mathrm{f}$ thì vòng rung. Một tụ $C_\mathrm{f} \approx \sqrt{C_\mathrm{d}/(2\pi R_\mathrm{f}f_\mathrm{GBW})}$ đặt một điểm không vào khối hồi tiếp và chữa được vòng.
- Theo điều kiện Barkhausen, một vòng duy trì được một hàm sin tần số $f_0$ mà không cần đầu vào nếu hệ số khuếch đại đi hết một vòng bằng 1 tại $f_0$. Pha chọn tần số, còn độ lớn quyết định hàm sin lớn lên hay tắt dần.
- Mạch dao động cầu Wien cấp cho một bộ khuếch đại không đảo có hệ số khuếch đại $K = 3$ qua một mạng trả về $1/3$ không có pha tại $f_0 = 1/(2\pi RC)$. Khi $K$ lớn hơn 3, hàm sin tăng theo $\mathrm{e}^{\sigma t}$ với $\sigma = (K - 3)/(2RC)$ cho tới khi bị xén, trừ khi một bóng đèn hay hai điốt giữ $K$ ở 3.
- Mạch dao động dịch pha quay pha $180^\circ$ bằng ba mắt $C$ và $R$ tại $f_0 = 1/(2\pi\sqrt{6}\,RC)$, nơi thang cho qua $1/29$; một bộ khuếch đại đảo có hệ số khuếch đại 29 khép vòng.
- Micrô và loa tạo thành một vòng có thời gian trễ $\tau = d/c$. Các cao độ được phép nằm gần các bội số của $1/\tau$, và tiếng rú lấy cao độ có hệ số khuếch đại vòng lớn nhất trên 1, ở gần đỉnh của dải thông. Giảm hệ số khuếch đại hay tăng khoảng cách sẽ chặn nó; đảo dấu chỉ làm nó dời đi.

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
