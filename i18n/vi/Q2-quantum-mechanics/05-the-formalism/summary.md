---
title: Tóm tắt
source: content/Q2-quantum-mechanics/05-the-formalism/summary.md
source_hash: "5ee5a97c"
translator: agent
reviewed_by: ""
---

- Ánh sáng gặp tấm phim dưới dạng từng photon nguyên vẹn. Mỗi photon đi qua hoặc bị chặn. Xác suất đi qua là $\cos^2\theta$ (@eq:brk-pass), và không gì cho biết những photon nào đi qua (@fig:brk-clicks).
- Photon có một biên độ để đi qua và một biên độ để bị chặn, $\cos\theta$ và $\sin\theta$ (@eq:brk-two). Hãy nghĩ đến một mũi tên có độ dài 1 và hình chiếu của nó lên trục của phim.
- Photon đã đi qua một tấm phim thì ở trong một trạng thái mới, trạng thái ứng với tấm phim ấy. Vì thế, một tấm thứ ba đặt giữa hai tấm bắt chéo cho ánh sáng đi qua, $\frac14\sin^2 2\theta$ (@eq:brk-third). Tấm phim không phải là cái sàng.
- Nhiều bước nhỏ dẫn một trạng thái đến bất cứ đâu mà mất rất ít (@fig:brk-row).
- Trạng thái là một vectơ, ket $\lvert\psi\rangle$. Trong một cơ sở, nó có các thành phần, và mỗi thành phần là một biên độ (@eq:brk-ket). Bình phương độ lớn của chúng cộng lại bằng 1.
- Một cơ sở khác cho một danh sách khác của cùng trạng thái ấy (@eq:brk-turn, @fig:brk-two-bases). Một trạng thái có là chồng chất hay không còn tuỳ vào cơ sở.
- Các thành phần có thể là số phức. Một thừa số $e^{i\gamma}$ đứng trước cả danh sách không làm thay đổi gì. Góc giữa hai thành phần thì có (@fig:brk-clock).
- Hàm sóng cũng là một danh sách như thế, mỗi ô của trục có một số $\psi_j\sqrt h$ (@eq:brk-grid). Các biên độ ứng với các mức là một danh sách khác của cùng trạng thái (@fig:brk-bars).
- Tích trong $\langle\phi\vert\psi\rangle$ là hình chiếu của một trạng thái lên một trạng thái khác. Danh sách thứ nhất nhận dấu sao ở mỗi số (@eq:brk-inner). Tích trong như nhau trong mọi cơ sở, và độ lớn của nó không bao giờ vượt quá 1.
- Quy tắc Born tổng quát: xác suất tìm thấy $\lvert\phi\rangle$ trong $\lvert\psi\rangle$ là $\bigl|\langle\phi\vert\psi\rangle\bigr|^2$ (@eq:brk-born).
- Với hàm sóng, tích trong là tích phân của $\phi^*\psi$ (@eq:brk-integral).
- Đại lượng quan sát được là một đại lượng đo được. Toán tử của nó là một ma trận. Các giá trị riêng là các kết quả có thể có, còn các vectơ riêng là những trạng thái chắc chắn cho các kết quả ấy (@eq:brk-eigen, @eq:brk-prob).
- Trung bình của nhiều kết quả là $\langle\psi\rvert\,\hat{A}\,\lvert\psi\rangle$ (@eq:brk-mean).
- Ma trận của một đại lượng quan sát được là Hermite, $A_{jk} = A_{kj}^*$ (@eq:brk-hermitian). Vì thế các giá trị riêng của nó là số thực, và các vectơ riêng có giá trị riêng khác nhau thì trực giao.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$ | góc của một tấm phim hoặc của tinh thể | @sec:brk-three-films |
| $P$ | xác suất của một kết quả | @sec:brk-three-films |
| $N$ | số photon, hoặc số tấm phim trong một dãy | @sec:brk-three-films |
| $\lvert\psi\rangle$ | vectơ trạng thái, một ket | @sec:brk-kets |
| $\lvert\mathrm{H}\rangle$, $\lvert\mathrm{V}\rangle$ | photon chắc chắn đi qua tấm phim ngang, hoặc tấm phim dọc | @sec:brk-kets |
| $\alpha$ | hướng của một photon | @sec:brk-kets |
| $a$, $b$ | các thành phần của trạng thái của một photon | @sec:brk-kets |
| $\beta$ | góc giữa hai cơ sở | @sec:brk-kets |
| $\lvert\mathrm{C}_+\rangle$, $\lvert\mathrm{C}_-\rangle$ | các trạng thái tròn của một photon | @sec:brk-kets |
| $h$ | độ dài một ô của trục | @sec:brk-kets |
| $\lvert j\rangle$ | hạt chắc chắn ở trong ô $j$ | @sec:brk-kets |
| $\langle\phi\rvert$ | bra | @sec:brk-inner-product |
| $\langle\phi\vert\psi\rangle$ | tích trong của hai trạng thái | @sec:brk-inner-product |
| $A$ | đại lượng đo được | @sec:brk-observables |
| $\hat{A}$ | toán tử của đại lượng $A$ | @sec:brk-observables |
| $\langle A\rangle$ | giá trị trung bình của $A$ | @sec:brk-observables |
| $A_{jk}$ | phần tử ma trận | @sec:brk-observables |
| $\lambda$ | giá trị riêng | @sec:brk-observables |
| $a_n$, $\lvert a_n\rangle$ | giá trị thứ $n$ của $A$, và vectơ riêng của nó | @sec:brk-observables |
