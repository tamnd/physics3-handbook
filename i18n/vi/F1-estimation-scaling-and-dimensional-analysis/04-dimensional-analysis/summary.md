---
title: "Tóm tắt"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/summary.md
source_hash: "ea01eefb"
translator: agent:f1
reviewed_by: ""
---

- Chu kì của một con lắc đơn có thể phụ thuộc vào $L$, $m$, $g$ và $\theta_0$. Thời gian duy nhất mà $L$, $m$ và $g$ tạo ra là $\sqrt{L/g}$, nên $T = \sqrt{L/g}\,f(\theta_0)$, và khối lượng bị triệt tiêu. Với dao động nhỏ $T = C\sqrt{L/g}$, và một phép đo cho $C = 6.288$, gần $2\pi$. Tỉ số của hai chu kì không cần hằng số.
- Phương pháp Rayleigh liệt kê các đại lượng, viết đại lượng cần tìm thành $C$ nhân một tích các lũy thừa của chúng, và cho thứ nguyên của hai vế bằng nhau. Mỗi thứ nguyên cơ bản cho một phương trình tuyến tính của các số mũ, và các phương trình phải có đúng một nghiệm. Phương pháp cho $c_\text{s} = C\sqrt{p/\rho}$ với âm thanh, ở đó $C = 1$ của Newton cho 290,1 m/s và $C = \sqrt{1.40}$ của Laplace cho giá trị đo được 343,4 m/s. Nó cũng cho $F = C\rho v^{2} A$ với lực cản khi chuyển động nhanh.
- Với một quỹ đạo, $T = C\sqrt{a^{3}/(GM)}$, định luật thứ ba của Kepler. Các hành tinh cho độ dốc log-log $1.498 \pm 0.001$ và các vệ tinh của Sao Mộc cho $1.5002 \pm 0.0001$. Tỉ số của hai quỹ đạo quanh cùng một vật cho chu kì của ISS từ Mặt Trăng, 92 phút, và với $C = 2\pi$ một năm cho khối lượng của Mặt Trời, $\qty{1.99e30}{kg}$.
- Sóng trên dây có $v = C\sqrt{F/\mu}$, với $C = 1$. Trên mặt nước, sóng trọng lực có $v = C\sqrt{g\lambda}$ và gợn sóng có $v = C\sqrt{\gamma_\mathrm{s}/(\rho\lambda)}$. Hệ thức đầy đủ có các hằng số $1/\sqrt{2\pi}$ và $\sqrt{2\pi}$, và hai loại sóng gặp nhau ở 17,1 mm, nơi tốc độ là 0,231 m/s.
- Phương pháp không cho được hằng số $C$, một hàm của một số thuần túy như $f(\theta_0)$ hay $f(r/L)$, hoặc tác dụng của một đại lượng không có trong danh sách. Một danh sách không có $g$ không cho nghiệm nào, và một danh sách có $\gamma_\mathrm{s}$ thay cho $g$ cho một định luật sai mà không có dấu hiệu nào của lỗi.
- Trong bài thực hành, chu kì của một con lắc ở năm độ dài cho độ dốc log-log $0.497 \pm 0.003$, phù hợp với $\frac{1}{2}$. Độ cao của đường thẳng tại 1 m cho $g = 9.75 \pm 0.05$ m/s². Các số đo của bài thực hành là mô phỏng.
- Sáu ý là sai. Phương pháp không cho toàn bộ công thức, và hằng số của nó không phải lúc nào cũng gần 1. Không phải danh sách nào cũng cho một định luật, và một khối lượng bị triệt tiêu vẫn có vai trò. Phương pháp xử lí một góc bằng một hàm tự do, và một quả nặng nặng hơn không dao động nhanh hơn.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T$ | chu kì của một con lắc hoặc của một quỹ đạo | @sec:dan-pendulum |
| $L$ | độ dài của một con lắc | @sec:dan-pendulum |
| $m$ | khối lượng quả nặng của một con lắc | @sec:dan-pendulum |
| $g$ | gia tốc rơi tự do | @sec:dan-pendulum |
| $\theta_0$ | biên độ của một con lắc | @sec:dan-pendulum |
| $C$ | hằng số không thứ nguyên của một định luật | @sec:dan-pendulum |
| $x$ | số mũ chưa biết thứ nhất | @sec:dan-pendulum |
| $y$ | số mũ chưa biết thứ hai | @sec:dan-pendulum |
| $z$ | số mũ chưa biết thứ ba | @sec:dan-pendulum |
| $f$ | một hàm của một đại lượng không thứ nguyên | @sec:dan-pendulum |
| $c_\text{s}$ | tốc độ âm thanh trong một chất khí | @sec:dan-rayleigh |
| $p$ | áp suất của một chất khí | @sec:dan-rayleigh |
| $\rho$ | khối lượng riêng của một chất khí hoặc của nước | @sec:dan-rayleigh |
| $\gamma$ | tỉ số của hai nhiệt dung của một chất khí | @sec:dan-rayleigh |
| $F$ | lực cản lên một quả cầu; lực căng của một sợi dây | @sec:dan-rayleigh |
| $v$ | tốc độ của một quả cầu; tốc độ của một sóng | @sec:dan-rayleigh |
| $A$ | diện tích của một quả cầu cắt ngang dòng chảy | @sec:dan-rayleigh |
| $a$ | kích thước của một quỹ đạo, bán trục lớn | @sec:dan-orbits |
| $G$ | hằng số hấp dẫn | @sec:dan-orbits |
| $M$ | khối lượng của vật trung tâm của một quỹ đạo | @sec:dan-orbits |
| $M_\odot$ | khối lượng của Mặt Trời | @sec:dan-orbits |
| $M_\text{J}$ | khối lượng của Sao Mộc | @sec:dan-orbits |
| $\mu$ | khối lượng trên một đơn vị độ dài của một sợi dây | @sec:dan-waves |
| $\lambda$ | bước sóng của một sóng trên mặt nước | @sec:dan-waves |
| $\gamma_\mathrm{s}$ | sức căng bề mặt của nước | @sec:dan-waves |
| $r$ | bán kính quả nặng của một con lắc | @sec:dan-limits |
| $n$ | số mũ của một định luật lũy thừa trong một phép khớp | @sec:dan-pendulum-lab |
| $T_1$ | chu kì của con lắc dài 1 m trong một phép khớp | @sec:dan-pendulum-lab |
| $L_1$ | độ dài 1 m | @sec:dan-pendulum-lab |
| $t_{10}$ | thời gian của 10 dao động | @sec:dan-pendulum-lab |
