---
title: Tóm tắt
source: content/Q2-quantum-mechanics/06-commutators-and-uncertainty/summary.md
source_hash: "8d21de95"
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
- Một trạng thái chạm tới giới hạn nếu hai phần vuông góc của nó nằm trên một đường thẳng, với một thừa số thuần ảo (@eq:cmt-equality). Với vị trí và động lượng, đó là hàm Gauss, không phải hình dạng nào khác (@der:cmt-gaussian).
- Ở trạng thái nén, một độ tản nhỏ hơn ở trạng thái thấp nhất, còn độ tản kia lớn hơn. Trên lò xo, cứ sau một phần tư chu kì chúng lại đổi vai cho nhau (@fig:cmt-squeezed).
- Vị trí bây giờ và vị trí về sau không giao hoán. Vì thế $\Delta x\,\Delta x_t \ge \hbar t/2m$ (@eq:cmt-two-places): một chùm không thể mảnh ở cả hai đầu.
- Sau một khe có mép sắc, độ lệch chuẩn của động lượng là vô hạn. Ở đó người ta dùng những bề rộng khác, và tích của chúng vào khoảng $h$. Khe hẹp làm chùm loe ra đến $0{,}89\,\lambda L/a$ (@eq:cmt-beam).
- Nhịp biến đổi của một giá trị trung bình là $\frac{i}{\hbar}\langle[\hat{H}, \hat{A}]\rangle$ (@eq:cmt-rate). Hai định luật của Ehrenfest suy ra từ đó trong hai dòng.
- Với một hạt tự do, $\hat{x}_t = \hat{x} + \hat{p}\,t/m$ (@eq:cmt-free-motion), và từ đó suy ra bề rộng của mọi bó sóng (@eq:cmt-spreading).
- Đại lượng nào giao hoán với $\hat{H}$ thì được bảo toàn. Giá trị trung bình và mọi xác suất của nó không đổi, ở mọi trạng thái (@fig:cmt-rates).
- Thời gian không phải là đại lượng quan sát được. Trong $\Delta E\,t_A \ge \hbar/2$, thời gian $t_A$ cho biết trung bình của $A$ mất bao lâu để dời đi một độ tản (@eq:cmt-energy-time).
- Một mức có thời gian sống $\tau$ cho một vạch phổ rộng $\Gamma = \hbar/\tau$ ở nửa chiều cao (@eq:cmt-line). Không bao giờ có năng lượng nào được vay.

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
| $\gamma$ | thừa số giữa hai phần vuông góc, khi ở giới hạn | @sec:cmt-least |
| $\hat{x}_t$, $\hat{p}_t$ | toán tử của vị trí và của động lượng tại thời điểm $t$ | @sec:cmt-least |
| $\Delta x_t$ | độ tản của vị trí tại thời điểm $t$ | @sec:cmt-least |
| $\hat{A}_t$ | toán tử của đại lượng $A$ tại thời điểm $t$ | @sec:cmt-conserved |
| $\hat{S}_x$, $\hat{S}_y$, $\hat{S}_z$ | các thành phần của một spin | @sec:cmt-least |
| $w$ | bề rộng của vệt ở nửa chiều cao | @sec:cmt-least |
| $\hat{T}$ | toán tử của thời gian, một thứ không tồn tại | @sec:cmt-energy-time |
| $t_A$ | thời gian để $\langle A\rangle$ dời đi một độ tản | @sec:cmt-energy-time |
| $\Gamma$ | bề rộng toàn phần của vạch ở nửa chiều cao | @sec:cmt-energy-time |
| $\tau$ | thời gian sống của một mức | @sec:cmt-energy-time |
| $W$, $S$, $q$ | bề rộng của chùm, cái bóng của nó, và phần còn lại | @sec:cmt-molecules-lab |
