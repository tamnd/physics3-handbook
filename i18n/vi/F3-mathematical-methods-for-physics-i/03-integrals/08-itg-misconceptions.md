---
title: Các quan niệm sai
source: content/F3-mathematical-methods-for-physics-i/03-integrals/08-itg-misconceptions.md
source_hash: "d7dae90d"
translator: agent
reviewed_by: ""
---

Sáu quan niệm sai sau đây về tích phân rất hay gặp, cả ở những sinh viên biết tính tích phân. Mỗi quan niệm đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:itg-only-area (Tích phân chỉ là một diện tích)
Diện tích dưới một đường cong là một hình ảnh của tích phân, không phải bản chất của nó. Tích phân là giới hạn của một tổng các phần tử, và các phần tử có thể là khối lượng, điện tích, công, thời gian hay xác suất (@sec:itg-elements). Khối lượng của một thanh là tổng của các khối lượng nhỏ (@ex:itg-rod). Thời gian sống trung bình của một hạt nhân là tổng của các thời gian, mỗi thời gian có trọng số là xác suất tương ứng (@ex:itg-mean-life). Ngay cả "diện tích" dưới một đường cong lực cũng là một công tính bằng jun, không phải một diện tích tính bằng mét vuông. Hãy lập tích phân từ phần tử trước, rồi mới vẽ diện tích nếu thấy có ích.
:::

::: misconception mis:itg-force-times-distance (Công là lực nhân quãng đường, cả khi lực thay đổi)
Lực nhân quãng đường chỉ là công khi lực giữ nguyên trên toàn bộ quãng đường. Dây chun của @lab:itg-rubber-band kết thúc ở \qty{15.696}{N} sau \qty{0.240}{m}. Tích của hai số này là \qty{3.767}{J}, lớn hơn hai lần công \qty{1.723}{J} của bài thực hành, vì trên phần lớn quãng giãn lực nhỏ hơn thế (@fig:itg-misc-force-distance). Lấy lực trung bình nhân quãng đường thì đúng, nhưng muốn có giá trị trung bình phải tính tích phân: $\bar{F} = W/x = \qty{7.18}{N}$ với dây chun.
:::

::: figure fig:itg-misc-force-distance {fig=f3-03-misc-force-distance width=0.7}
Đường tăng tải của @lab:itg-rubber-band; diện tích được tô màu là công \qty{1.72}{J}. Hình chữ nhật của lực cuối và độ giãn cuối, viền nét đứt, chứa \qty{3.77}{J}. Đường màu nhấn ở $\bar{F} = \qty{7.18}{N}$ tạo thành một hình chữ nhật có cùng diện tích với phần được tô màu.
:::

::: misconception mis:itg-infinite-range (Một khoảng vô hạn cho một tích phân vô hạn)
Một tích phân trên một khoảng vô hạn vẫn hữu hạn khi hàm dưới dấu tích phân giảm đủ nhanh. Công để đưa một vật từ mặt đất ra xa vô cùng là hữu hạn, \qty{6.256e10}{J} cho một tấn (@ex:itg-escape), vì lực hấp dẫn giảm theo $1/r^2$. Tích phân của $x^{-p}$ từ 1 đến vô cùng là hữu hạn với $p > 1$ và vô hạn với $p \le 1$ (@sec:itg-improper), và hàm Gauss giảm nhanh hơn mọi lũy thừa. Chiều ngược lại cũng dễ nhầm: một khoảng hữu hạn có thể cho một tích phân vô hạn, như $\int_0^1 \mathrm{d}x/x$.
:::

::: misconception mis:itg-needs-formula (Số liệu phải được khớp với một công thức rồi mới tính tích phân được)
Tích phân là một giới hạn của các tổng, và tổng có thể được lập từ chính các số đọc. Quy tắc hình thang tính được công của dây chun từ chín cặp số đọc, không cần công thức nào cho lực (@lab:itg-rubber-band). Khối lượng của cột không khí được tính thẳng từ bảng của khí quyển chuẩn (@ex:itg-air-column). Khớp một công thức là thêm một giả thiết, và sai số do giả thiết đó khó đánh giá. Sai số của quy tắc trên các số đọc thì dễ ước lượng: chia đôi bước, hoặc so sánh với quy tắc Simpson.
:::

::: misconception mis:itg-trapezoid-enough (Quy tắc hình thang luôn đủ tốt)
Sai số của quy tắc hình thang giảm theo $h^2$, nhưng cũng tỉ lệ với độ cong, nên đường cong uốn gắt thì sai số lớn. Với bước \qty{10}{km}, quy tắc cho cột không khí nặng hơn 10 phần trăm, vì trong mỗi bước khối lượng riêng giảm quá $e$ lần (@ex:itg-air-column). Một đỉnh hẹp nằm giữa hai số đọc có thể bị quy tắc bỏ sót hoàn toàn. Hãy kiểm tra bằng cách chia đôi bước: nếu kết quả thay đổi, bước đã quá dài (@sec:itg-numerical).
:::

::: misconception mis:itg-units (Một tích phân có đơn vị của hàm dưới dấu tích phân)
Mỗi phần tử là hàm dưới dấu tích phân nhân với một độ rộng, nên tích phân có đơn vị của hàm dưới dấu tích phân nhân với đơn vị của biến. Mật độ của một thanh tính bằng kg/m; lấy tích phân theo độ dài tính bằng mét, ta được khối lượng tính bằng kilôgam (@ex:itg-rod). Phân bố tốc độ của @sec:itg-gaussian tính bằng s/m, nên khi lấy tích phân theo tốc độ tính bằng m/s, ta được một số thuần túy, xác suất toàn phần 1. Hãy kiểm tra đơn vị của một tích phân bằng đơn vị của phần tử $f(x)\,\mathrm{d}x$.
:::
