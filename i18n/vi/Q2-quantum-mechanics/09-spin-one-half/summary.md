---
title: Tóm tắt
source: content/Q2-quantum-mechanics/09-spin-one-half/summary.md
source_hash: "d40b845b"
translator: agent
reviewed_by: ""
---

- Spin một nửa cho $+\frac12\hbar$ hoặc $-\frac12\hbar$ trong mọi nam châm. Độ dài của spin không bao giờ đổi, $S^2 = \frac34\hbar^2$ (@eq:spn-length). Chỉ hướng của nó thay đổi được.
- Trạng thái là một danh sách hai số phức, một spinơ (@eq:spn-state). Các độ lớn cho biết xác suất dọc theo $z$. Góc giữa hai kim cho biết xác suất theo các hướng ngang.
- Hai hướng ngược nhau trong không gian có hai trạng thái trực giao.
- Nếu chỉ dùng số thực thì chỉ có chỗ cho các trục $z$ và $x$. Trục thứ ba cần đến số $i$ (@eq:spn-y).
- Ba thành phần bằng $\frac12\hbar$ nhân với các ma trận Pauli (@eq:spn-pauli). Mỗi ma trận có bình phương bằng 1 và các giá trị $+1$ và $-1$.
- Tích của hai ma trận khác nhau bằng $\pm i$ nhân với ma trận thứ ba (@eq:spn-products). Theo thứ tự ngược lại thì dấu đổi.
- Mọi bảng Hermite hai hàng là một con số $c_0$ và một mũi tên $\mathbf{c}$. Các giá trị của nó là $c_0 \pm |\mathbf{c}|$ (@eq:spn-values). Vậy có thể coi mọi hệ hai trạng thái như một spin.
- Trạng thái của một spin dọc theo $\mathbf{n}$ chứa một nửa của góc $\theta$: $\cos\frac{\theta}{2}$ và $e^{i\phi}\sin\frac{\theta}{2}$ (@eq:spn-n-state).
- Mọi trạng thái của spin một nửa đều chỉ về một hướng, và theo hướng đó nó cho câu trả lời chắc chắn. Các trạng thái là các điểm của một quả cầu (@fig:spn-ball).
- Ba giá trị trung bình là các thành phần của một mũi tên dài $\frac12\hbar$ (@eq:spn-mean-arrow). Một phép đo riêng lẻ chỉ cho $\pm\frac12\hbar$.
- Từ hướng này sang hướng kia, xác suất là $\cos^2\frac{\vartheta}{2}$, trong đó $\vartheta$ là góc giữa hai hướng (@eq:spn-two-directions).
- Với một hàng bộ lọc, bạn nhân tỉ lệ của mọi bước với nhau. Thêm một bộ lọc có thể đưa thêm nguyên tử qua (@ex:spn-row). Với nhiều bước nhỏ, gần như mọi nguyên tử đều lộn ngược được (@eq:spn-many).
- Một nam châm tách chùm ra thì chưa đo gì cả. Nếu hai chùm được nhập lại và không có gì giữ dấu vết của đường đi, trạng thái cũ trở về. Nếu có dấu vết, bạn cộng các xác suất (@tbl:spn-joined).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | độ dài spin của một hạt | @sec:spn-two-numbers |
| $\lvert{+z}\rangle$, $\lvert{-z}\rangle$ | các trạng thái có câu trả lời chắc chắn dọc theo $z$; với các hướng khác cũng vậy | @sec:spn-two-numbers |
| $a$, $b$ | biên độ của các kết quả $+\frac12\hbar$ và $-\frac12\hbar$ dọc theo $z$ | @sec:spn-two-numbers |
| $\phi$ | góc giữa hai kim; góc của một hướng quanh trục $z$ | @sec:spn-two-numbers |
| $\hat{S}_x$, $\hat{S}_y$, $\hat{S}_z$ | toán tử của ba thành phần của spin | @sec:spn-pauli |
| $\hat{S}_+$, $\hat{S}_-$ | bước lên và bước xuống giữa hai trạng thái | @sec:spn-pauli |
| $\hat{\sigma}_x$, $\hat{\sigma}_y$, $\hat{\sigma}_z$ | các ma trận Pauli | @sec:spn-pauli |
| $c_0$ | con số trong bảng của một hệ hai trạng thái | @sec:spn-pauli |
| $\mathbf{c}$ | mũi tên trong bảng của một hệ hai trạng thái | @sec:spn-pauli |
| $\mathbf{n}$ | hướng của nam châm, một mũi tên có độ dài 1 | @sec:spn-directions |
| $\theta$ | góc giữa một hướng và trục $z$ | @sec:spn-directions |
| $\hat{\sigma}_{\mathbf{n}}$ | thành phần của spin dọc theo $\mathbf{n}$ theo đơn vị $\frac12\hbar$ | @sec:spn-directions |
| $P_+$, $P_-$ | xác suất của các kết quả $+\frac12\hbar$ và $-\frac12\hbar$ | @sec:spn-directions |
| $\vartheta$ | góc giữa hai hướng | @sec:spn-directions |
| $\hat{P}_{\mathbf{n}}$ | phép chiếu của một bộ lọc dọc theo $\mathbf{n}$ | @sec:spn-filters |
| $N$ | số bước bằng nhau trong một hàng bộ lọc | @sec:spn-filters |
