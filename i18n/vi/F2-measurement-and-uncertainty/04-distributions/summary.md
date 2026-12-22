---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/04-distributions/summary.md
source_hash: "485c4a2e"
translator: agent
reviewed_by: ""
---

- Một biểu đồ tần số của $N$ số đọc trong các khoảng có độ rộng $\Delta$ ước lượng mật độ xác suất, $\hat{f}_j = n_j/(N\Delta)$. Độ rộng khoảng đánh đổi độ tản, khoảng $\sqrt{n_j}$ trong một khoảng, lấy chi tiết. Mật độ cho xác suất dưới dạng diện tích, và giá trị trung bình $\mu$ và phương sai $\sigma^2$ của nó là những gì mà $\bar{q}$ và $s^2$ của Chương 3 ước lượng. Các sai số làm các số đọc lặp lại bị tản là các sai số ngẫu nhiên.
- Phân bố Gauss, hay phân bố chuẩn, được xác định bởi $\mu$ và $\sigma$. Nó chứa 68,3, 95,4 và 99,7 phần trăm trong $\pm\sigma$, $\pm 2\sigma$ và $\pm 3\sigma$, và 95,0 phần trăm trong $\pm 1{,}960\sigma$. Các đuôi của nó giảm nhanh: một trên 370 ngoài $3\sigma$, $6{,}3 \times 10^{-5}$ ngoài $4\sigma$. Các tỉ lệ này chỉ đúng với một phân bố Gauss; các đuôi nặng hơn, từ các sơ suất hay từ một hình dạng $t$ Student, cho nhiều hơn hẳn. Trong 20 số đọc theo phân bố Gauss, có một hoặc nhiều số nằm ngoài $2\sigma$ với xác suất 0,61. Một đồ thị xác suất chuẩn kiểm tra hình dạng: một mẫu theo phân bố Gauss nằm trên một đường thẳng. Khi dùng $s(\bar{q})$ thay cho độ lệch chuẩn thực của giá trị trung bình, $t = (\bar{q} - \mu)/s(\bar{q})$ tuân theo phân bố $t$ Student với $\nu = n - 1$ bậc tự do. Khi đó $\pm 2s(\bar{q})$ chứa $\mu$ với xác suất 0,923 cho mười số đọc.
- Một phân bố chữ nhật có nửa độ rộng $a$ có $\sigma = a/\sqrt{3}$. Nó chứa 57,7 phần trăm trong $\pm\sigma$ và toàn bộ trong $\pm\sqrt{3}\sigma$. Phương sai của các sai số độc lập cộng lại với mọi hình dạng; tổng của ba sai số làm tròn đã gần với một hình chuông.
- Số đếm các sự kiện độc lập với tốc độ không đổi tuân theo phân bố Poisson, có phương sai bằng giá trị trung bình. Khi đó một số đếm cho độ bất định của chính nó, $u(N) = \sqrt{N}$. Đây là một quy tắc của thống kê số đếm. Các điều kiện là: sự kiện độc lập, tốc độ không đổi, đếm trực tiếp không nhân hệ số và ít sự kiện bị bỏ sót, và số đếm không quá nhỏ. Một số đếm phông đo riêng được trừ đi dưới dạng tốc độ, và các phương sai cộng lại: $R = N_\mathrm{s}/t_\mathrm{s} - N_\mathrm{b}/t_\mathrm{b}$.
- Định lí giới hạn trung tâm làm cho một tổng của nhiều sai số độc lập có phương sai hữu hạn gần với một phân bố Gauss, nếu không sai số nào chiếm ưu thế. Nó giải thích hình chuông của gia tốc kế, của các số đếm lớn và của các giá trị trung bình. Nó thất bại khi một sai số chiếm ưu thế, và với các đuôi nặng: giá trị trung bình của các số đọc Cauchy không tốt hơn một số đọc. Với một tổng các số nguyên, phân bố Gauss cần nửa bước; với 20 con xúc xắc nó cho 0,107 so với giá trị chính xác 0,1075.
- Rutherford và Geiger đếm các hạt alpha trong 2608 khoảng thời gian 7,5 s. Các số đếm của họ tuân theo định luật Poisson với giá trị trung bình 3,8715. Tỉ số giữa phương sai và giá trị trung bình là 0,955, thấp hơn 1 một khoảng 1,6 độ lệch chuẩn, và độ lệch lớn nhất ở tám hạt, 2,8 độ lệch chuẩn.
- Trong bài thực hành mô phỏng, 10 000 số đọc gia tốc kế tuân theo các tỉ lệ của phân bố Gauss trong phạm vi độ tản của chúng. Các số đếm sự kiện hiếm cho tỉ số giữa phương sai và giá trị trung bình gần 1. Muối thay thế cho tốc độ ròng 1,34(6) số đếm mỗi giây trên một phông 0,43 số đếm mỗi giây.
- Cần tránh sáu quan niệm sai: không phải mọi sai số đều theo phân bố Gauss, và một số đọc ngoài $2\sigma$ không sai chỉ vì lí do đó. Một biểu đồ tần số không phải là phân bố, và $\sqrt{N}$ không phải là độ bất định của mọi số đếm. Lấy trung bình không phải lúc nào cũng cho một hình chuông, và một biểu đồ tần số rộng không nhất thiết có nghĩa là một dụng cụ kém.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $N$ | số các số đọc, hoặc một số đếm sự kiện | @sec:dis-histograms |
| $\Delta$ | độ rộng của một khoảng | @sec:dis-histograms |
| $n_j$ | số số đọc trong khoảng $j$ | @sec:dis-histograms |
| $\hat{f}_j$ | ước lượng của mật độ trong khoảng $j$ | @sec:dis-histograms |
| $f(x)$ | mật độ xác suất của một số đọc $x$ | @sec:dis-histograms |
| $\mu$ | giá trị trung bình của một phân bố | @sec:dis-histograms |
| $\sigma$ | độ lệch chuẩn của một phân bố | @sec:dis-histograms |
| $z$ | khoảng cách đến giá trị trung bình tính theo đơn vị $\sigma$, $(x - \mu)/\sigma$ | @sec:dis-gaussian |
| $t$ | sai số của một giá trị trung bình tính theo đơn vị $s(\bar{q})$ | @sec:dis-gaussian |
| $\nu$ | số bậc tự do của $t$ | @sec:dis-gaussian |
| $a$ | nửa độ rộng của một phân bố chữ nhật | @sec:dis-uniform |
| $r$ | tâm của một phân bố chữ nhật, tức số đọc | @sec:dis-uniform |
| $k$ | số sự kiện trong một khoảng thời gian | @sec:dis-poisson |
| $P(k)$ | xác suất có $k$ sự kiện trong một khoảng thời gian | @sec:dis-poisson |
| $\bar{k}$ | giá trị trung bình của một tập số đếm | @sec:dis-poisson |
| $R$ | một tốc độ sự kiện | @sec:dis-poisson |
| $N_\mathrm{s}$ | số đếm khi có nguồn | @sec:dis-poisson |
| $t_\mathrm{s}$ | thời gian đếm khi có nguồn | @sec:dis-poisson |
| $N_\mathrm{b}$ | số đếm phông | @sec:dis-poisson |
| $t_\mathrm{b}$ | thời gian đếm phông | @sec:dis-poisson |
| $\gamma$ | nửa độ rộng của một phân bố Cauchy | @sec:dis-clt |
