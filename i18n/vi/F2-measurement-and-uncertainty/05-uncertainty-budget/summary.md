---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/summary.md
source_hash: "f267ec0c"
translator: agent
reviewed_by: ""
---

- Một mô hình đo $Y = f(X_1, \dots, X_N)$ biến các đại lượng đầu vào thành đại lượng đầu ra. Các hiệu chính cũng là đầu vào, với một ước lượng và một độ bất định chuẩn, ngay cả khi ước lượng bằng không. Mô hình của con lắc điện thoại có sáu đầu vào: $\ell$, $d$, $T$, $\theta_0$, $r_\mathrm{g}^2$ và $C_\mathrm{b}$. Ba hệ số hiệu chính của nó cho kích thước của điện thoại, biên độ và không khí làm $g$ tăng 0,65 phần trăm.
- Một sơ đồ nhân quả tìm các nguồn, trong năm nhóm: dụng cụ, phương pháp, đối tượng, môi trường và con người. Mỗi nguồn đi vào mô hình, bị phương pháp loại bỏ, được đánh giá và chỉ ra là nhỏ, hoặc được nêu tên là chưa đánh giá. Một nguồn nhỏ hơn một phần mười $u_\mathrm{c}$ làm nó tăng 0,5 phần trăm, và một câu kèm con số của nó là đủ cho nó.
- Mỗi đầu vào nhận một ước lượng và một độ bất định chuẩn bằng một đánh giá loại A hoặc loại B. Bảng tổng hợp liệt kê chúng cùng loại, phân bố và số bậc tự do. Trước khi dùng bút chì, khối tâm dựa trên một lời đoán $\pm 10$ mm, $u(d) = \qty{5.77}{mm}$.
- Với các đầu vào độc lập, bình phương của các thành phần cộng lại: $u_\mathrm{c}^2(y) = \sum_i u_i^2(y)$. Quy tắc cần các đầu vào độc lập và, với một mô hình không phải là tổng, một mô hình gần tuyến tính trên một bước $u(x_i)$. Thay đổi từng đầu vào một một lượng bằng độ bất định chuẩn của nó cho mỗi thành phần $u_i(y)$, theo đơn vị của đầu ra. Trước khi dùng bút chì, $g = \qty{9.857}{m/s^2}$ với $u_\mathrm{c} = \qty{0.071}{m/s^2}$, và $d$ chiếm 97,8 phần trăm phương sai.
- Hãy xếp hạng các thành phần, không phải các độ bất định chuẩn của các đầu vào. Cải thiện đầu vào chiếm ưu thế trước: bút chì giảm $u(d)$ xuống 1,258 mm và $u_\mathrm{c}(g)$ xuống 0,0187 m/s². Sau đó, giảm một nửa thành phần của $d$, vẫn lớn nhất, lợi được 30 phần trăm, và giảm một nửa thành phần của $r_\mathrm{g}^2$ lợi được 7 phần trăm. Dừng lại khi đạt mục tiêu, hoặc khi mức sàn của các đầu vào khác làm bước tiếp theo trở nên vô ích.
- Trọng lực kế tuyệt đối FG5 có mười lăm số hạng tổng hợp thành 11 nm/s², khoảng một phần $10^9$. Hai số hạng lớn nhất của nó, khe không khí và độ dịch pha điện tử, chiếm 59 phần trăm phương sai. Bảng tổng hợp của nó chỉ bao gồm dụng cụ; địa điểm thêm vào thủy triều, sự đè nén do thủy triều đại dương, áp suất không khí và độ cao.
- Trong bài thực hành mô phỏng, năm lượt của con lắc điện thoại cho $g = \qty{9.808(19)}{m/s^2}$, cách giá trị thực của mô phỏng 0,08 lần $u_\mathrm{c}$. Khối tâm chiếm 67 phần trăm phương sai và bán kính quán tính 18 phần trăm. Nếu $\ell$ và $d$ có chung hoàn toàn sai số của thước dây, $u_\mathrm{c}$ sẽ tăng 3,5 phần trăm.
- Cần tránh sáu quan niệm sai: các độ bất định không cộng lại, và đầu vào có độ bất định lớn nhất không nhất thiết chiếm ưu thế. Một nguồn không đánh giá được không bị bỏ qua mà được giới hạn bằng một phán đoán, và một hiệu chính đã biết được áp dụng dù nhỏ đến đâu. Nhiều dòng hơn không làm bảng tổng hợp tốt hơn, và cải thiện một đầu vào không chiếm ưu thế lợi được ít.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Y$ | đại lượng đầu ra của một mô hình đo | @sec:bdg-measurement-model |
| $X_i$ | một đại lượng đầu vào của một mô hình đo | @sec:bdg-measurement-model |
| $y$ | ước lượng của đại lượng đầu ra $Y$ | @sec:bdg-measurement-model |
| $x_i$ | ước lượng của đại lượng đầu vào $X_i$ | @sec:bdg-measurement-model |
| $f$ | hàm của một mô hình đo | @sec:bdg-measurement-model |
| $\delta_\mathrm{c}$ | hiệu chính theo cấp của một thước dây | @sec:bdg-measurement-model |
| $\ell$ | chiều dài sợi chỉ, từ điểm treo đến đỉnh của túi | @sec:bdg-measurement-model |
| $d$ | khoảng cách từ đỉnh của túi đến khối tâm | @sec:bdg-measurement-model |
| $L$ | chiều dài của con lắc, $\ell + d$ | @sec:bdg-measurement-model |
| $r_\mathrm{g}$ | bán kính quán tính của điện thoại đối với khối tâm của nó | @sec:bdg-measurement-model |
| $C_\mathrm{b}$ | hệ số hiệu chính của một con lắc cho lực đẩy của không khí | @sec:bdg-measurement-model |
| $\rho_\mathrm{a}$ | khối lượng riêng của không khí | @sec:bdg-measurement-model |
| $\rho_\mathrm{p}$ | khối lượng riêng của quả nặng của một con lắc, tức chiếc điện thoại | @sec:bdg-measurement-model |
| $\omega_\mathrm{max}$ | vận tốc góc đỉnh của một dao động | @sec:bdg-evaluating |
| $u_\mathrm{c}(y)$ | độ bất định chuẩn tổng hợp của $y$ | @sec:bdg-combining |
| $c_i$ | thay đổi của $y$ trên một đơn vị thay đổi của $x_i$ | @sec:bdg-combining |
| $u_i(y)$ | thành phần của đầu vào $X_i$ trong độ bất định của $y$ | @sec:bdg-combining |
