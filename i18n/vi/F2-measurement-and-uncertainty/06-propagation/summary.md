---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/06-propagation/summary.md
source_hash: "7ab8403f"
translator: agent
reviewed_by: ""
---

- Với một đầu vào, $u(y) = \lvert f'(x) \rvert u(x)$: một dải của đầu vào đi lên tới tiếp tuyến rồi sang ngang. Quy tắc bỏ số hạng bậc hai của một khai triển Taylor, nên nó đúng ở nơi độ dốc thay đổi ít trên $\pm u(x)$ và khác không. Một góc đi vào theo radian. Bình phương làm một độ bất định tương đối tăng gấp đôi, căn bậc hai làm nó giảm một nửa, và nghịch đảo giữ nguyên nó. Viên gạch có cạnh 300,0(5) mm có diện tích 90 000 mm² với $u = \qty{300}{mm^2}$.
- Với nhiều đầu vào độc lập, hệ số độ nhạy $c_i = \partial f/\partial X_i$, lấy tại các ước lượng, là độ dốc của mô hình theo mỗi đầu vào. Mặt phẳng tiếp xúc và phương sai của một tổng tuyến tính cho định luật lan truyền độ bất định, $u_\mathrm{c}^2(y) = \sum_i c_i^2 u^2(x_i)$. Nó cần các đầu vào độc lập, một mô hình gần tuyến tính trên các độ bất định, và các hệ số lấy tại các ước lượng. Với con lắc có $L = 0{,}800(2)$ m và $T = 1{,}794(2)$ s, $g = \qty{9.813}{m/s^2}$ với $u_\mathrm{c}(g) = \qty{0.033}{m/s^2}$; chiều dài chiếm 55,7 phần trăm phương sai.
- Với một tích của các lũy thừa, $Y = c X_1^{p_1} \cdots X_N^{p_N}$, các độ bất định chuẩn tương đối cộng theo cầu phương, mỗi độ bất định nhân với số mũ của nó: $u_\mathrm{r}^2(y) = \sum_i p_i^2 u_\mathrm{r}^2(x_i)$. Thừa số 2 trên $T$ làm một chu kì biết tới 0,11 phần trăm đóng góp 0,22 phần trăm vào $g$. Một viên bi đường kính 25,40(2) mm có thể tích biết tới 0,236 phần trăm.
- Lan truyền giúp thiết kế một phép đo. Bấm giờ $n$ chu kì bằng tay cho $u(T) = u_\mathrm{run}/n$, và 32 chu kì làm chu kì cân bằng với một chiều dài biết tới 0,25 phần trăm. Góc ngắm đóng góp $2u(\theta)/\sin 2\theta$ vào chiều cao của một cái cây, nhỏ nhất ở 45 độ và phẳng từ 30 đến 60 độ. Một cái cây ở 40 độ từ 20,00 m có ngọn cao hơn điện thoại 16,78 m với $u_\mathrm{c} = \qty{0.30}{m}$. Khi bấm giờ bằng tay, một con lắc dài hơn luôn tốt hơn, nhưng quá 0,32 m thì phép bấm giờ chiếm ưu thế.
- Đường thẳng thất bại ở nơi đường cong uốn trên toàn bộ dải. Giá trị trung bình dịch đi $\tfrac{1}{2} f'' u^2$, và với một đầu vào có phân bố chuẩn, phương sai tăng thêm $\tfrac{1}{2} f''^2 u^4 + f' f''' u^4$. Một tòa tháp ở 85 độ từ 5 m có các bước $+6{,}38$ và $-5{,}22$ m so với 5,74 m từ định luật, và 100 000 góc mô phỏng cho độ lệch chuẩn 6,01 m. Phép kiểm tra là thay đổi mỗi đầu vào $\pm u$: nếu hai thay đổi khác nhau quá khoảng 10 phần trăm, hoặc cùng dấu, định luật thất bại.
- Khối lượng riêng của Trái Đất của Cavendish, 5483,5 kg/m³ với $u = \qty{39.7}{kg/m^3}$, cho $G = 3g/(4\pi R\rho) = \qty{6.71e-11}{N m^2/kg^2}$ với $u_\mathrm{r} = 0{,}73$ phần trăm, 97,7 phần trăm trong đó đến từ khối lượng riêng. Nó cách giá trị CODATA 2022 một khoảng bằng 0,74 độ bất định chuẩn tổng hợp.
- Trong bài thực hành mô phỏng, một cái cây ngắm từ 8, 15 và 40 m cho 16,80(17), 16,59(14) và 16,33(27) m. Độ bất định nhỏ nhất ở 15 m, gần 45 độ, như đã dự đoán. Ba kết quả có chung độ cao của mắt và số không của phép đo độ nghiêng, nên chúng tương quan.
- Cần tránh sáu quan niệm sai. Các độ bất định tương đối của một tích không cộng lại, và một bình phương không giữ độ bất định tương đối của căn của nó. Các độ bất định nhỏ của đầu vào có thể cho một độ bất định lớn của đầu ra, và định luật không chính xác. Góc ngắm có quan trọng, và một bước bằng một độ bất định không phải lúc nào cũng khớp với đạo hàm.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c_i$ | thay đổi của $y$ trên một đơn vị thay đổi của $x_i$ | @sec:prp-law |
| $u_\mathrm{r}(x)$ | độ bất định chuẩn tương đối của $x$ | @sec:prp-products |
| $p_i$ | số mũ của đầu vào $X_i$ trong một tích của các lũy thừa | @sec:prp-products |
| $n$ | số chu kì bấm giờ trong một lượt | @sec:prp-design |
| $H$ | độ cao của một ngọn so với điện thoại | @sec:prp-design |
| $d$ | khoảng cách dọc theo mặt đất tới điểm nằm dưới ngọn | @sec:prp-design |
| $\theta$ | góc ngắm so với phương nằm ngang | @sec:prp-design |
| $h_\mathrm{e}$ | độ cao của điện thoại ở ngang mắt so với mặt đất | @sec:prp-height-lab |
| $G$ | hằng số hấp dẫn Newton | @sec:prp-cavendish-g |
| $R$ | bán kính trung bình của Trái Đất | @sec:prp-cavendish-g |
| $\rho$ | khối lượng riêng trung bình của Trái Đất | @sec:prp-cavendish-g |
