---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/summary.md
source_hash: "1ec7c60b"
translator: agent
reviewed_by: ""
---

- Độ bất định mở rộng $U = k\,u_\mathrm{c}$ cho một khoảng phủ từ $y - U$ đến $y + U$. Một báo cáo nêu $U$, hệ số phủ $k$ và xác suất phủ $p$ cùng nhau. Với một đầu ra chuẩn, $k = 1$, 2 và 3 cho 68,27; 95,45 và 99,73 phần trăm, và 95 phần trăm cần $k = 1{,}960$. Quy tắc $k = 2$ cho khoảng 95 phần trăm cần một đầu ra gần phân bố chuẩn và một $u_\mathrm{c}$ được biết rõ. Một đầu ra chữ nhật chỉ cần $k = 1{,}645$ và được $\pm 2u$ chứa trọn; một phân bố $t$ với bốn bậc tự do cần $k = 2{,}776$. Cột mốc của Chương 7, $g = \qty{9.808494}{m/s^2}$ với $u_\mathrm{c} = \qty{0.019301}{m/s^2}$, trở thành $(9{,}808 \pm 0{,}039)$ m/s² với $k = 2$. Dấu $\pm$ thuộc về độ bất định mở rộng, và câu "sai số là $\pm 3$ g" cho phép bốn nghĩa.
- Một $u_\mathrm{c}$ bất định cần một $k$ lớn hơn. Với giá trị trung bình của $n$ số đọc, $k = t_p(n - 1)$. Với một bảng ngân sách, công thức Welch-Satterthwaite cho $\nu_\mathrm{eff} = u_\mathrm{c}^4/\sum u_i^4/\nu_i$, hạ xuống một số nguyên. Công thức đúng cho các đầu vào độc lập và một đầu ra gần phân bố chuẩn. Các số hạng có $\nu_i = \infty$ chỉ cộng vào $u_\mathrm{c}$. Cuốn sách đo năm lần bằng thước kẹp có $u_\mathrm{c} = \qty{0.023650}{mm}$, $\nu_\mathrm{eff} = 6{,}90$ và $U = \qty{0.058}{mm}$ với $k = 2{,}447$. Bảng ngân sách con lắc có $\nu_\mathrm{eff} = 273{,}2$, do đánh giá của $r_\mathrm{g}^2$ quyết định, nên $k = 2$ chứa 95,35 phần trăm. Từ $\nu_\mathrm{eff} = 61$ trở lên, $k = 2$ chứa ít nhất 95 phần trăm.
- Bản thân một độ bất định bất định khoảng $1/\sqrt{2\nu}$: 24 phần trăm với mười số đọc và 4,3 phần trăm với cột mốc. Vậy $u_\mathrm{c}$ và $U$ được nhiều nhất hai chữ số có nghĩa, và giá trị được làm tròn tới cùng vị trí thập phân. Một hệ số tương quan gần 1 được ba chữ số. Bài thực hành của Chương 12 được viết $g = (9{,}822 \pm 0{,}029)$ m/s² với $k = 2$, hoặc $9{,}822(14)$ m/s² theo cách viết gọn. Các chữ số trong ngoặc của cách viết gọn luôn là một độ bất định chuẩn. $U$ được lập trước khi làm tròn. Làm tròn $T_0$ thành 1,80 s trước khi tính $g$ làm $g$ dịch đi 0,78 độ bất định chuẩn của nó, nên mọi giá trị trung gian giữ mọi chữ số của nó.
- Một đồ thị phải nói các thanh của nó là gì: $\pm s$, $\pm u$ của một giá trị trung bình và $\pm U$ khác nhau tới 3,2 lần với mười số đọc. Sự chồng lên nhau của các thanh không phải là một phép kiểm định. Với $u$ bằng nhau, các thanh $\pm u$ tách rời nhau từ $\zeta = 1{,}41$ trở đi, và các thanh $\pm 2u$ chồng lên nhau tới $\zeta = 2{,}83$. Phép kiểm định tính tương thích đặt giới hạn ở 2. Các thanh không thể hiện hiệp phương sai. Một đường thẳng khớp được trình bày cùng dải và các phần dư của nó. Đường thẳng của các lần rơi của Chương 12 được biết rõ nhất gần 0,542 m, với $u = 0{,}365$ ms. Các phần dư của nó cho $\chi^2 = 0{,}44$ cho một bậc tự do.
- Sổ ghi chép được viết trong lúc làm việc, để người khác kiểm tra được kết quả. Nó chứa ngày, nơi và điều kiện, và các số đọc thô với đơn vị của chúng. Nó cũng chứa các lỗi bị gạch đi kèm lí do, và mô hình với mỗi phiên bản của bảng ngân sách. Tên và phiên bản của các tệp dữ liệu cũng được ghi vào. Quy tắc bỏ một số đọc được viết ra trước khi biết giá trị trung bình.
- Trọng lực chuẩn của elipxoit WGS 84 theo công thức của Somigliana. Nó bằng 9,780325 m/s² ở xích đạo, 9,806198 m/s² ở 45° và 9,832185 m/s² ở hai cực, và bộ dữ liệu `normal-gravity` liệt kê nó. Nó giảm theo độ cao với gradien không khí tự do, $\qty{3.086e-6}{s^{-2}}$ ở 45°, tức 0,0031 m/s² mỗi kilômét. Với một bài thực hành ở nhà, độ cao so với mực nước biển là đủ, vì 100 m chỉ dời $\gamma$ đi $\qty{3.1e-4}{m/s^2}$. Mô hình bỏ qua nhiễu trọng lực, có căn quân phương trên đất liền là $u_\mathrm{d} = \qty{0.00048}{m/s^2}$. Một giá trị $g$ đo được được so với mô hình bằng $\zeta = (g - \gamma)/\sqrt{u_\mathrm{c}^2 + u_\mathrm{d}^2}$, đúng khi hai bên không chung đầu vào nào.
- Bảng ngân sách cuối cùng của bài thực hành có mười một hàng độc lập. Cấp chính xác của thước dây là một hàng, và $t_\mathrm{f}$ được tách thành ba giá trị trung bình của nó với các trọng số 0,308; 0,385 và 0,308. Nó cho $u_\mathrm{c} = \qty{0.014313}{m/s^2}$ và $\nu_\mathrm{eff} = 254{,}1$, và các chiều dài chiếm 62 phần trăm của $u_\mathrm{c}^2$. $10^6$ lần thử mô phỏng rộng hơn 4 phần trăm, vì JCGM 101 mở rộng mỗi đầu vào Loại A. Chúng xác nhận $\pm 2u_\mathrm{c}$ ở hai chữ số và loại $\pm t_{95}\,u_\mathrm{c}$. Vậy $g = (9{,}822 \pm 0{,}029)$ m/s² với $k = 2$, hay $9{,}822(14)$ m/s², với $u_\mathrm{r} = 1{,}46 \times 10^{-3}$, chưa đạt mục tiêu $10^{-3}$. Ở 49,21°, nơi các số đọc mô phỏng được tạo ra, $\zeta = 0{,}85$, còn ở Hà Nội cùng giá trị đó cho 2,46. Sự khớp không cho thấy bảng ngân sách là đúng: dải $g \pm U$ gặp đường cong $\gamma_0$ từ 30,4° đến cực.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $U$ | độ bất định mở rộng, $k\,u_\mathrm{c}$ | @sec:rpt-expanded |
| $k$ | hệ số phủ | @sec:rpt-expanded |
| $p$ | xác suất phủ của một khoảng | @sec:rpt-expanded |
| $y$, $Y$ | ước lượng và đại lượng cần đo | @sec:rpt-expanded |
| $\nu$ | số bậc tự do của một độ bất định | @sec:rpt-dof |
| $t_p(\nu)$ | hệ số của phân bố $t$ cho xác suất $p$ | @sec:rpt-dof |
| $u_i(y)$ | đóng góp của đầu vào $i$ vào $u_\mathrm{c}(y)$ | @sec:rpt-dof |
| $\nu_\mathrm{eff}$ | số bậc tự do hiệu dụng của một bảng ngân sách | @sec:rpt-dof |
| $u_\mathrm{r}$ | một độ bất định chuẩn tương đối, $u/\lvert y \rvert$ | @sec:rpt-rounding |
| $r$ | một hệ số tương quan | @sec:rpt-rounding |
| $\Delta$ | khoảng cách giữa hai kết quả | @sec:rpt-plots |
| $\zeta$ | khoảng cách giữa hai kết quả theo đơn vị độ bất định chuẩn của nó | @sec:rpt-plots |
| $\gamma_0$ | trọng lực chuẩn trên elipxoit | @sec:rpt-gravity-model |
| $\gamma$ | trọng lực chuẩn ở một vĩ độ và một độ cao | @sec:rpt-gravity-model |
| $\varphi$ | vĩ độ trắc địa | @sec:rpt-gravity-model |
| $h$ | độ cao so với elipxoit | @sec:rpt-gravity-model |
| $u_\mathrm{d}$ | độ bất định chuẩn của trọng lực chuẩn do nhiễu mà nó bỏ qua | @sec:rpt-gravity-model |
