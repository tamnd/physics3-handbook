---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/09-straight-line-fit/summary.md
source_hash: "1d1f95de"
translator: agent
reviewed_by: ""
---

- Định luật tuyến tính hóa là một định luật viết lại sao cho hai đại lượng đo nằm trên đường thẳng $y = A + Bx$. Con lắc cho $T^2 = (4\pi^2/g)(L + c)$, sự nguội cho $\ln\theta$ theo $t$, và hiệu ứng quang điện cho hiệu điện thế hãm theo $\nu$. Các biến mới mang độ bất định mới: $u(T^2) = 2T\,u(T)$ và $u(\ln\theta) = u(\theta)/\theta$.
- Bình phương tối thiểu chọn $A$ và $B$ để tổng bình phương các phần dư $S = \sum_i d_i^2$ nhỏ nhất, với $d_i = y_i - A - Bx_i$. Cho cả hai đạo hàm bằng không ta được hai phương trình chuẩn, nên $B = \sum (x_i - \bar{x})(y_i - \bar{y}) / \sum (x_i - \bar{x})^2$ và $A = \bar{y} - B\bar{x}$. Lò xo cho $B = \qty{0.487}{m/kg}$, và đường qua hai điểm mút có $S$ lớn hơn.
- Khi các điểm có độ bất định khác nhau, phép khớp bình phương tối thiểu có trọng số làm $\chi^2 = \sum_i w_i d_i^2$ nhỏ nhất, với $w_i = 1/u^2(y_i)$. Nó giả thiết mô hình đúng, các $x_i$ được biết tốt hơn các $y_i$ nhiều, sai số độc lập và các $u(y_i)$ đúng. Con lắc mô phỏng cho $B = \qty{4.0224}{s^2/m}$ và $g = \qty{9.8146}{m/s^2}$; chiều dài ngắn nhất chiếm 32 phần trăm trọng số.
- Các tham số khớp là tổng của các $y_i$, nên định luật lan truyền cho $u^2(B) = 1/S_{xx}$, $u^2(A) = 1/W + \bar{x}_\mathrm{w}^2/S_{xx}$ và hiệp phương sai của các tham số khớp $u(A, B) = -\bar{x}_\mathrm{w}/S_{xx}$. Khi các $u$ bằng nhau nhưng chưa biết, thang đo lấy từ $s = \sqrt{\sum d_i^2/(n - 2)}$. Một giá trị $y_0$ dự đoán tại $x_0$ cần đến hiệp phương sai. Độ bất định của $y_0$ nhỏ nhất tại trọng tâm có trọng số, và tại $L = \qty{2.0}{m}$ hiệp phương sai hạ nó từ 0,0156 xuống 0,0096 s².
- Đồ thị phần dư tính theo đơn vị $u(y_i)$ kiểm tra mô hình: tản ngẫu nhiên trong khoảng $\pm 2$, không có hình vòm, không có xu hướng. Khi $x$ cũng có độ bất định, phương sai hiệu dụng $u_\mathrm{eff}^2 = u^2(y) + B^2 u^2(x)$ thay cho $u^2(y)$. Chỉ buộc đường thẳng qua gốc khi cả vật lí lẫn dụng cụ đều làm tung độ gốc bằng không: con lắc bị buộc cho $g_0 = \qty{9.053}{m/s^2}$ và $\chi^2 = 2608$.
- Các số đọc natri năm 1916 của Millikan cho sáu số đọc hãm từ các phép khớp đầu, với độ bất định từ 0,014 đến 0,034 V khi giữ hiệp phương sai. Phép khớp có trọng số cho $h/e = (4{,}159 \pm 0{,}043) \times 10^{-15}$ V s, cách giá trị chính xác 0,54 lần $u$ của nó. Phép khớp ấy có $r(A, B) = -0{,}976$ và $\chi^2 = 8{,}35$ với 4 bậc tự do. Phép khớp của chương này tái tạo các kết quả được chứng nhận của NIST cho bộ Norris tới ít nhất 13 chữ số có nghĩa. Điều đó kiểm tra phần số học chứ không kiểm tra mô hình. Các phần dư của bộ này tản rộng hơn ở $x$ lớn, nên trọng số bằng nhau không phải là lựa chọn tốt nhất cho nó.
- Trong bài thực hành mô phỏng, điện thoại dao động ở sáu chiều dài từ 0,300 m đến 1,500 m. Phép khớp với $u_\mathrm{eff}$ cho $g = 9{,}815(18)\ \mathrm{m/s^2}$ và $c = 81{,}3(1{,}7)$ mm, với $r(g, c) = +0{,}90$. Chu kì dự đoán tại 0,900 m là $\qty{1.98670}{s}$ với $u = \qty{0.00081}{s}$, nhỏ hơn ba lần so với khi bỏ qua hiệp phương sai. Kích thước của điện thoại sẽ ẩn vào các tham số: nó làm $g$ tăng $\qty{0.045}{m/s^2}$ và $c$ tăng 7,9 mm, nhưng không dịch phần dư nào quá 0,55 lần $u_\mathrm{eff}$. Vậy hãy trừ nó khỏi mỗi $T^2$ trước khi khớp.
- Sáu quan niệm sai hay gặp. Đường qua hai điểm mút kém hơn phép khớp, và một định luật không có số hạng hằng không có nghĩa là đường thẳng qua gốc. Thêm điểm giúp ít hơn trải rộng các điểm, và $u$ của hệ số góc đến từ các trọng số chứ không từ độ tản. Hệ số góc và tung độ gốc tương quan với nhau, và $r$ cao không có nghĩa là phép khớp tốt.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_i$ | giá trị $x$ của điểm thứ $i$ trong phép khớp đường thẳng | @sec:lsq-linear-laws |
| $y_i$ | giá trị $y$ của điểm thứ $i$ trong phép khớp đường thẳng | @sec:lsq-linear-laws |
| $A$ | tung độ gốc của đường thẳng đã khớp | @sec:lsq-linear-laws |
| $B$ | hệ số góc của đường thẳng đã khớp | @sec:lsq-linear-laws |
| $T$ | chu kì của con lắc | @sec:lsq-linear-laws |
| $\ell$ | chiều dài của con lắc đơn, từ điểm treo đến khối tâm | @sec:lsq-linear-laws |
| $L$ | chiều dài đo được, từ điểm treo đến đỉnh túi | @sec:lsq-linear-laws |
| $c$ | khoảng cách từ đỉnh túi đến khối tâm | @sec:lsq-linear-laws |
| $d_i$ | phần dư của điểm thứ $i$, $y_i - A - Bx_i$ | @sec:lsq-least-squares |
| $S$ | tổng bình phương các phần dư | @sec:lsq-least-squares |
| $w_i$ | trọng số của điểm thứ $i$, $1/u^2(y_i)$ | @sec:lsq-weighted |
| $W$ | tổng các trọng số $w_i$ | @sec:lsq-weighted |
| $\chi^2$ | tổng có trọng số của bình phương các phần dư của một phép khớp | @sec:lsq-weighted |
| $\bar{x}_\mathrm{w}$ | trung bình có trọng số của các $x_i$, trọng tâm của một phép khớp | @sec:lsq-weighted |
| $\bar{y}_\mathrm{w}$ | trung bình có trọng số của các $y_i$, trọng tâm của một phép khớp | @sec:lsq-weighted |
| $S_{xx}$ | tổng có trọng số của bình phương $x_i - \bar{x}_\mathrm{w}$ | @sec:lsq-weighted |
| $u(A, B)$ | hiệp phương sai của tung độ gốc và hệ số góc | @sec:lsq-parameter-uncertainty |
| $r(A, B)$ | hệ số tương quan của tung độ gốc và hệ số góc | @sec:lsq-parameter-uncertainty |
| $s$ | độ tản của các điểm quanh đường thẳng, $\sqrt{\sum d_i^2/(n - 2)}$ | @sec:lsq-parameter-uncertainty |
| $x_0$ | một giá trị $x$ được chọn | @sec:lsq-parameter-uncertainty |
| $y_0$ | giá trị của đường thẳng đã khớp tại $x_0$ | @sec:lsq-parameter-uncertainty |
| $u_\mathrm{eff}$ | độ bất định chuẩn hiệu dụng của một điểm có sai số theo cả $x$ và $y$ | @sec:lsq-residuals |
| $B_0$ | hệ số góc của đường thẳng bị buộc qua gốc | @sec:lsq-residuals |
| $P_\mathrm{s}$ | điện thế của cực phát tại đó dòng điện ngừng | @sec:lsq-millikan |
| $\nu$ | tần số của ánh sáng | @sec:lsq-millikan |
| $r_\mathrm{g}$ | bán kính quán tính của điện thoại đối với khối tâm của nó | @sec:lsq-pendulum-lengths-lab |
