---
title: Tóm tắt
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/summary.md
source_hash: "12e0ee6f"
translator: agent
reviewed_by: ""
---

- Hai mệnh lệnh có thể cho kết quả khác nhau theo hai thứ tự. Hai phép quay của một quyển sách là như thế (@fig:cmt-book), và hai tấm phim cũng vậy (@fig:cmt-films).
- Trong một tích, toán tử bên phải tác dụng trước. Ma trận của một tích được tìm theo từng cột (@eq:cmt-two-films).
- Giao hoán tử $[\hat{A}, \hat{B}] = \hat{A}\hat{B} - \hat{B}\hat{A}$ đo xem thứ tự quan trọng đến mức nào (@eq:cmt-define). Nếu nó bằng không thì hai toán tử giao hoán.
- Với một tích, mỗi lần bước qua một toán tử bên cạnh phải trả một giao hoán tử: $[\hat{A}, \hat{B}\hat{C}] = [\hat{A}, \hat{B}]\,\hat{C} + \hat{B}\,[\hat{A}, \hat{C}]$ (@eq:cmt-product).
- Giao hoán tử của hai đại lượng quan sát được bằng $i$ nhân với một toán tử Hermite (@eq:cmt-hermitian).
- Với vị trí và động lượng, $[\hat{x}, \hat{p}] = i\hbar$ (@eq:cmt-xp). Bạn tìm ra nó bằng một hàm thử và quy tắc đạo hàm của một tích.
- Động lượng là toán tử của một phép dời nhỏ (@eq:cmt-small-move). Nó không giao hoán với vị trí, vì dời đi thì vị trí thay đổi.
- $[f(\hat{x}), \hat{p}] = i\hbar\,f'(\hat{x})$ (@eq:cmt-function). Giao hoán tử của năng lượng với $\hat{x}$ và $\hat{p}$ chứa vận tốc và lực (@eq:cmt-energy).
- Vết của giao hoán tử của các bảng hữu hạn bằng không. Vì thế vị trí và động lượng cần những bảng không có điểm cuối (@fig:cmt-cut-ladder).
- Hai đại lượng quan sát được có một cơ sở chung khi và chỉ khi các toán tử của chúng giao hoán (@thm:cmt-common). Khi đó chúng tương thích.
- Các giá trị của đủ nhiều đại lượng tương thích là tên của một trạng thái (@eq:cmt-label, @fig:cmt-labels). Đo một đại lượng trong số đó không làm hỏng các đại lượng kia.
- Một trạng thái riêng lẻ chỉ có thể có cả hai đại lượng cùng xác định nếu giao hoán tử biến nó thành không (@eq:cmt-one-state). Với vị trí và động lượng, không trạng thái nào như vậy.
- Một toán tử tách kết quả của nó thành một phần dọc theo trạng thái và một phần vuông góc. Phần thứ nhất là giá trị trung bình, và độ dài của phần thứ hai là độ tản (@eq:cmt-split).
- Với hai đại lượng quan sát được bất kì, $\Delta A\,\Delta B \ge \frac12|\langle[\hat{A}, \hat{B}]\rangle|$ (@thm:cmt-robertson). Cái bóng không dài hơn mũi tên của nó, và một số phức không nhỏ hơn phần ảo của nó.
- Các trạng thái của một chiếc hộp có $\Delta x\,\Delta p = 0{,}57\,\hbar$; $1{,}67\,\hbar$; $2{,}63\,\hbar$ và cứ thế tiếp (@eq:cmt-box). Các trạng thái có một cái bướu nằm gần giới hạn (@fig:cmt-eight).
- Nói chung giới hạn tuỳ thuộc trạng thái (@fig:cmt-photon). Nó có thể bằng không, và khi đó hệ thức không nói gì cả.
- Các độ tản thuộc về trạng thái. Chúng là độ tản mạn của các kết quả lấy từ nhiều bản sao mới, chứ không phải sai số của một dụng cụ.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T$, $K$ | xoay quyển sách trên bàn, và lật nó | @sec:cmt-order |
| $\hat{P}_\theta$ | phép chiếu của tấm phim có trục ở góc $\theta$ | @sec:cmt-order |
| $\hat{S}$, $\hat{R}$ | phép kéo giãn, và phép quay một phần tư vòng | @sec:cmt-order |
| $\hat{B}$ | toán tử của một đại lượng thứ hai $B$ | @sec:cmt-order |
| $[\hat{A}, \hat{B}]$ | giao hoán tử của hai toán tử | @sec:cmt-order |
| $\hat{C}$ | đại lượng hỏi ánh sáng quay theo chiều nào | @sec:cmt-order |
| $\hat{G}$ | toán tử Hermite trong một giao hoán tử | @sec:cmt-order |
| $\hat{D}$, $d$ | toán tử dời một trạng thái, và khoảng dời | @sec:cmt-xp |
| $\hat{M}$, $\hat{M}_1$, $\hat{M}_2$ | các gương | @sec:cmt-compatible |
| $\Delta A$, $\Delta B$ | độ tản của hai đại lượng | @sec:cmt-robertson |
| $\lvert f\rangle$ | phần của $\hat{A}\lvert\psi\rangle$ vuông góc với trạng thái | @sec:cmt-robertson |
| $\lvert g\rangle$ | phần của $\hat{B}\lvert\psi\rangle$ vuông góc với trạng thái | @sec:cmt-robertson |
| $z$ | số phức $\langle f\vert g\rangle$ | @sec:cmt-robertson |
| $\varphi$ | góc giữa hai thành phần của một photon | @sec:cmt-robertson |
