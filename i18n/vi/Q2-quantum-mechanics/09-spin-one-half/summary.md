---
title: Tóm tắt
source: content/Q2-quantum-mechanics/09-spin-one-half/summary.md
source_hash: "2fca7e13"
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
- Từ trường cho spin hai mức cách nhau $\hbar|\gamma|B$ (@eq:spn-larmor). Một spin chỉ theo hướng nghiêng với từ trường thì chạy quanh từ trường với $\omega_\mathrm{L} = |\gamma|B$ (@eq:spn-precession). Một spin dọc theo từ trường thì giữ nguyên.
- Trong một đoạn từ trường, một chùm quay đi góc $|\gamma|B\ell/v$ (@eq:spn-angle). Bằng cách này, bạn đưa được spin về bất kì hướng nào mà không mất nguyên tử nào.
- Sau một vòng trọn vẹn, hướng đã trở về còn trạng thái có thừa số $-1$. Sau hai vòng, trạng thái cũng trở về (@eq:spn-full-turn). Hai phần của cùng một sóng neutron đã cho thấy điều này (@eq:spn-paths, @fig:spn-two-periods).
- Hai spin một nửa có bốn trạng thái: ba trạng thái có spin toàn phần bằng 1 (@eq:spn-triplet) và một trạng thái có spin toàn phần bằng 0 (@eq:spn-singlet).
- Trong singlet, cả cặp có một trạng thái xác định, còn không spin nào có trạng thái riêng. Theo mọi trục, kết quả là một nửa và một nửa. Theo hai trục giống nhau, hai kết quả luôn ngược nhau (@eq:spn-pairs).
- Một nguyên tử có spin thì có hai hàm sóng, mỗi hàm cho một kết quả dọc theo $z$ (@eq:spn-two-waves). Một nam châm có gradient đẩy chúng rời nhau và gắn spin với vị trí (@eq:spn-joined-state).
- Câu trả lời chắc chắn dọc theo $x$ mất đi khi hai hàm không còn khớp với nhau (@eq:spn-overlap). Nhập lại thật chính xác thì nó trở về, trừ khi có vật nào đã ghi nhận đường đi (@eq:spn-trace).
- Thắt lưng có số vòng xoắn chẵn có thể phẳng ra mà hai đầu không quay. Với số vòng xoắn lẻ thì không thể (@tbl:spn-belt).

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
| $\gamma$ | tỉ số từ hồi chuyển của một hạt, kể cả dấu | @sec:spn-field |
| $B$ | độ lớn của từ trường | @sec:spn-field |
| $\omega_\mathrm{L}$ | tần số góc của chuyển động tuế sai Larmor, luôn dương | @sec:spn-field |
| $\ell$ | độ dài đoạn từ trường trên đường đi của chùm | @sec:spn-field |
| $\alpha$ | góc mà spin quay đi | @sec:spn-field |
| $\hat{R}_{\mathbf{n}}$ | toán tử của một phép quay quanh $\mathbf{n}$ | @sec:spn-full-turn |
| $P_1$, $P_2$ | phần của hai máy đếm phía sau hai con đường | @sec:spn-full-turn |
| $\hat{\mathbf{S}}_1$, $\hat{\mathbf{S}}_2$ | toán tử spin của hạt thứ nhất và của hạt thứ hai | @sec:spn-two-spins |
| $\lvert 1, 0\rangle$ | trạng thái triplet có thành phần bằng 0 dọc theo $z$; $\lvert 1, 1\rangle$ và $\lvert 1, -1\rangle$ cũng vậy | @sec:spn-two-spins |
| $\lvert 0, 0\rangle$ | trạng thái singlet | @sec:spn-two-spins |
| $P_{++}$, $P_{+-}$ | xác suất để cả hai spin đi qua, và để chỉ spin thứ nhất đi qua | @sec:spn-two-spins |
| $\psi_+$, $\psi_-$ | hàm sóng ứng với spin lên và spin xuống dọc theo $z$ | @sec:spn-space-and-spin |
| $B_0$ | từ trường ở độ cao của phần giữa chùm | @sec:spn-space-and-spin |
| $G$ | gradient của từ trường dọc theo $z$ | @sec:spn-space-and-spin |
| $\lvert D_+\rangle$, $\lvert D_-\rangle$ | các trạng thái của một máy đếm đã ghi nhận đường trên hoặc đường dưới | @sec:spn-space-and-spin |
