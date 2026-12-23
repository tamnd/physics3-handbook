---
title: Bài tập
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/exercises.md
source_hash: "620c27d1"
translator: agent
reviewed_by: ""
---

## Độ phủ và số bậc tự do

::: exercise exr:rpt-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Một khoảng $\pm 2u_\mathrm{c}$ có luôn chứa giá trị với xác suất 95 phần trăm không? (b) Bạn nên in bao nhiêu chữ số của một độ bất định chuẩn? (c) Hai kết quả có các thanh bằng một độ bất định chuẩn không chồng lên nhau thì có mâu thuẫn không?
:::

::: exercise exr:rpt-rectangular {level=2 kind=derivation}
Một đại lượng trải đều từ $-a$ đến $a$. (a) Chứng tỏ rằng $u = a/\sqrt{3}$, và $\pm k u$ chứa phần $k/\sqrt{3}$ khi $k \le \sqrt{3}$. (b) Tìm các hệ số phủ cho 95 và 99 phần trăm. (c) Tổng của hai đại lượng như thế có phân bố tam giác, với $u = a\sqrt{2/3}$ và nửa độ rộng $2a$. Chứng tỏ rằng $\pm k u$ chứa $1 - (1 - k/\sqrt{6})^2$ khi $k \le \sqrt{6}$. Tìm $k$ cho 95 phần trăm và phần mà $\pm 2u$ chứa. (d) Vì sao hình dạng phẳng hơn lại cần $k$ nhỏ hơn? Hãy dùng @fig:rpt-shapes.
:::

::: exercise exr:rpt-ws-bounds {level=3 kind=derivation}
Dùng @eq:rpt-welch với $u_\mathrm{c}^2 = \sum u_i^2$ và mọi $\nu_i$ hữu hạn. Viết $a_i = u_i^2$. (a) Chứng tỏ rằng $\nu_\mathrm{eff} \ge \min_i \nu_i$. (b) Dùng bất đẳng thức Cauchy-Schwarz để chứng tỏ rằng $\nu_\mathrm{eff} \le \sum_i \nu_i$, với dấu bằng khi $u_i^2$ tỉ lệ với $\nu_i$. (c) Hai nhóm năm số đọc có cùng $s(\bar{q})$. Tìm $\nu_\mathrm{eff}$ của giá trị trung bình của hai giá trị trung bình nhóm. So sánh nó với $2(5 - 1) = 8$ bậc tự do của độ lệch chuẩn gộp.
:::

::: exercise exr:rpt-five-readings {level=1 kind=computation}
Một đồng hồ bấm giờ đo mười dao động của một con lắc năm lần: 18,02; 17,96; 18,05; 17,99 và 18,03 s. Màn hình của nó hiện 0,01 s, và các lần bấm bắt đầu và dừng của tay nằm trong độ tản mạn. (a) Tìm giá trị trung bình, độ bất định Loại A của nó, và độ bất định Loại B của màn hình coi như một phân bố chữ nhật. (b) Tìm $u_\mathrm{c}$, $\nu_\mathrm{eff}$ và $U$ cho 95 phần trăm. (c) Hãy cho chu kì cùng độ bất định mở rộng của nó. (d) Vì sao $\nu_\mathrm{eff}$ chỉ vừa trên 4?
:::

::: exercise exr:rpt-budget {level=2 kind=computation}
Một bảng ngân sách điện trở có ba số hạng. Một giấy chứng nhận hiệu chuẩn cho 2,0 mΩ, được coi là chính xác. Sáu số đọc cho 3,0 mΩ. Một đánh giá về ảnh hưởng của nhiệt độ cho 1,5 mΩ, đáng tin tới khoảng 20 phần trăm. (a) Cho mỗi số hạng $\nu_i$ của nó. (b) Tìm $u_\mathrm{c}$, $\nu_\mathrm{eff}$, $k$ cho 95 phần trăm và $U$. (c) Tìm $U$ với $k = 2$, và xác suất phủ mà nó có.
:::

## Chữ số, cách viết và đồ thị

::: exercise exr:rpt-round {level=1 kind=computation}
Làm tròn mỗi kết quả theo các quy tắc của @sec:rpt-rounding, và viết nó theo cách viết gọn. (a) $\lambda = \qty{632.99139}{nm}$ với $u = \qty{0.0012465}{nm}$. (b) $m = \qty{100.02147}{g}$ với $u = \qty{0.35}{mg}$. (c) $t = \qty{2.6489}{s}$ với $u = \qty{0.1047}{s}$. (d) Tốc độ ánh sáng, 299 792 458 m/s.
:::

::: exercise exr:rpt-concise {level=2 kind=data}
Dùng bảng của `codata-g` (trong `data/F2/codata-g/extract/`). (a) Viết các giá trị của NIST-82, LANL-97 và UWash-00, mỗi giá trị thành một giá trị và một độ bất định chuẩn, và tìm các độ bất định tương đối của chúng. So sánh chúng với cột độ bất định tương đối được in. (b) CODATA 2022 cho $6{,}674\,30(15)$ từ cả mười sáu giá trị. Vì sao $u_\mathrm{r}$ của nó lớn hơn của UWash-00? Hãy dùng @sec:cmb-big-g. (c) Viết giá trị của HUST_T-18 với một độ bất định mở rộng cho $k = 2$.
:::

::: exercise exr:rpt-intermediate {level=2 kind=computation}
Một sinh viên làm lại @ex:rpt-book nhưng làm tròn giá trị trung bình thành 24,4 mm và $s$ thành 0,05 mm trước khi lập bảng ngân sách. (a) Tìm $u_\mathrm{c}$, $\nu_\mathrm{eff}$ và $U$. (b) Giá trị đã dịch đi bao nhiêu, tính theo phần của $U$ đúng? (c) Lần làm tròn nào trong hai lần gây hại nhiều hơn?
:::

::: exercise exr:rpt-overlap {level=2 kind=derivation}
Hai kết quả độc lập cách nhau $\Delta$. (a) Với $u$ bằng nhau, chứng tỏ rằng các thanh $\pm k u$ chồng lên nhau đúng khi $\lvert \zeta \rvert < k\sqrt{2}$. (b) Với $u_1$ và $u_2$ khác nhau, chứng tỏ rằng các thanh $\pm u$ chồng lên nhau luôn có $\lvert \zeta \rvert < \sqrt{2}$. (c) Hai kết quả có chung một đầu vào, nên $u(x_1, x_2) > 0$. Sự chồng lên nhau của các thanh trở thành một chỉ dẫn chặt hơn hay lỏng hơn so với $\zeta$? Hãy dùng @eq:cmb-u-difference.
:::
