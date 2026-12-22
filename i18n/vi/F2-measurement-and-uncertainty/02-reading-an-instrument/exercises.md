---
title: Bài tập
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/exercises.md
source_hash: "411c744d"
translator: agent
reviewed_by: ""
---

## Độ phân giải

::: exercise exr:ins-predict-check {level=1 kind=computation}
Quay lại ba màn hiển thị của @fig:ins-predict và các dự đoán của bạn. (a) Với mỗi màn hiển thị, cho biết độ phân giải, nửa độ rộng và độ bất định chuẩn từ độ phân giải, nếu màn hiển thị làm tròn. (b) Đồng hồ bấm giờ cắt bỏ chữ số. Điều gì thay đổi? (c) Đồng hồ bấm giờ có đo thời gian một cuộc đua đến một phần trăm giây không? Hãy nêu thành phần lớn hơn độ phân giải của nó.
:::

::: exercise exr:ins-voltmeter {level=1 kind=computation}
Một vôn kế kim có thang đo từ 0 V đến 10 V với các vạch cách nhau 0,2 V (@fig:ins-exr-voltmeter). Nhà sản xuất cho độ chính xác của nó là $\pm 1{,}5$ phần trăm của toàn thang. (a) Đọc kim đến vạch gần nhất, và tìm độ bất định chuẩn của số đọc. (b) Đọc nó đến một phần năm độ chia, và làm tương tự. (c) Tìm độ bất định chuẩn từ độ chính xác của nhà sản xuất, và tổng hợp nó với mỗi kết quả (a) và (b) cho các sai số độc lập. Việc đọc cẩn thận có đáng không?
:::

::: figure fig:ins-exr-voltmeter {fig=f2-02-exr-voltmeter width=0.8}
Mặt số của một vôn kế kim từ 0 V đến 10 V, với các vạch cách nhau 0,2 V và các số cách nhau 2 V. Kim nằm giữa các vạch 6,4 V và 6,6 V, cao hơn 6,4 V khoảng một phần năm độ chia. Một dải gương chạy dọc theo thang đo. Một hình nhỏ phóng to thang đo từ 6 V đến 7 V.
:::

## Các dạng phân bố

::: exercise exr:ins-same-readings {level=2 kind=context}
Bạn đo một cái chốt năm lần bằng một thước cặp số làm tròn đến 0,01 mm, và cả năm số đọc đều là 23,25 mm. Độ lệch chuẩn của các số đọc bằng không. (a) Độ bất định chuẩn của chiều dài có bằng không không? (b) Con số không nói gì về độ tản và độ phân giải? (c) Cho độ bất định chuẩn từ độ phân giải, và nêu thêm một thành phần mà bảng ngân sách cần.
:::

::: exercise exr:ins-thermostat {level=2 kind=computation}
Một lò nướng được đặt ở 180 °C, và bộ điều nhiệt của nó giữ không khí trong khoảng 178 °C đến 182 °C. Bạn đọc nhiệt độ một lần, vào một lúc không liên quan đến chu trình. Tìm độ bất định chuẩn của số đọc như một ước lượng của nhiệt độ trung bình. (a) Nhiệt độ tăng và giảm theo các đường thẳng. (b) Nó dao động theo hình sin. (c) Nó nhảy nhanh giữa các giới hạn và ở gần mỗi giới hạn trong phần lớn thời gian. Tại sao dạng của dao động làm thay đổi câu trả lời, khi các giới hạn là như nhau?
:::

## Hiệu chuẩn

::: exercise exr:ins-cert-95 {level=1 kind=computation}
Ở 20 °C, giấy chứng nhận của một nhiệt kế số cho một số hiệu chính $+0{,}15$ °C. Độ bất định mở rộng của nó là 0,10 °C "ở mức tin cậy 95 phần trăm, phân bố chuẩn", không có $k$. Nhiệt kế làm tròn đến 0,1 °C và đọc 19,8 °C. Tìm nhiệt độ đã hiệu chính và độ bất định chuẩn của nó. Nêu các điều kiện mà bạn đã dùng.
:::

::: exercise exr:ins-tape {level=1 kind=computation}
Một thước cuộn thép cấp II đọc 2,346 m, từ móc của nó ở một đầu đến một vạch ở đầu kia, đọc đến milimét gần nhất. (a) Tìm sai số cho phép lớn nhất của nó ở chiều dài này [@eu2014mid]. (b) Tìm độ bất định chuẩn của chiều dài từ cấp chính xác và số đọc. (c) Làm tương tự cho một thước cuộn cấp I, với $a_0 = 0{,}1$ mm và $b_0 = 0{,}1$ mm mỗi mét.
:::

::: exercise exr:ins-multimeter {level=1 kind=computation}
Một đồng hồ vạn năng số hiển thị 4,732 V, với bước 0,001 V. Nhà sản xuất cho độ chính xác ở thang này là $\pm(0{,}5\ \text{phần trăm số đọc} + 2\ \text{chữ số})$, trong đó một chữ số là một bước của hàng cuối. (a) Tìm biên của sai số. (b) Tìm độ bất định chuẩn từ biên đó, và nói bạn đã chọn dạng phân bố nào và vì sao. (c) Độ phân giải thêm bao nhiêu, nếu bạn coi nó là một hình chữ nhật riêng?
:::

::: exercise exr:ins-ruler-correction {level=2 kind=data}
Dùng sáu cặp số đọc mô phỏng của thước và thước cặp trong @sec:ins-calibration. Một đường thẳng qua gốc khớp với các hiệu, mỗi hiệu có $u = 0{,}20$ mm, với độ dốc $s = -3{,}818$ phần nghìn và $u(s) = 0{,}939$ phần nghìn. (a) $s$ cách không bao nhiêu độ bất định chuẩn? (b) Thước đọc $\ell_\mathrm{r} = 200{,}0$ mm, đọc ở cả hai đầu đến nửa milimét. Hiệu chính số đọc bằng $\ell = \ell_\mathrm{r}/(1 + s)$. Số hiệu chính $\ell - \ell_\mathrm{r}$ gần bằng $-s\,\ell_\mathrm{r}$, nên độ bất định chuẩn của nó là $\ell_\mathrm{r}\,u(s)$. Tìm độ bất định chuẩn của $\ell$ từ số đọc và số hiệu chính, coi là độc lập. (c) Chiều dài 200 mm kéo căng điều kiện nào của một số hiệu chính?
:::

## Thời gian từ một chiếc điện thoại

::: exercise exr:ins-pendulum-timing {level=2 kind=computation}
Một chiếc điện thoại dao động như quả nặng của một con lắc với chu kì gần 2,006 s, và ghi con quay hồi chuyển của nó ở 50 Hz. Bạn tìm thời gian của 20 chu kì từ các mẫu lớn nhất. Đồng hồ có thông số $\pm 50$ ppm. Giả sử nhiễu đủ nhỏ để điều kiện thứ nhất của @eq:ins-peak-time được thỏa mãn. (a) Tìm độ bất định chuẩn của $T$ từ việc lấy mẫu, và từ đồng hồ. (b) Tổng hợp chúng cho các sai số độc lập, và tìm độ bất định chuẩn tương đối của $T$. (c) Mục tiêu là một độ bất định chuẩn tương đối của $g$ gần $1 \times 10^{-3}$. Vì $g$ tỉ lệ với $1/T^2$, độ bất định tương đối của nó từ $T$ gấp đôi của $T$. Phép đo thời gian có đủ tốt không?
:::

::: exercise exr:ins-noise-data {level=2 kind=data}
Bộ dữ liệu `accelerometer-specs` liệt kê, cho một gia tốc kế điện thoại, nhiễu RMS và tần số cắt của bộ lọc ở mỗi tần số lấy mẫu từ 12,5 Hz đến 1600 Hz [@bosch2020bmi160]. (a) Với mỗi tần số, chia nhiễu cho căn bậc hai của tần số cắt. Kết quả có gần như không đổi, như văn bản đã khẳng định trong @sec:ins-clock-sampling không? (b) Nhiễu được in đến 0,1 mg. Phép làm tròn đó ảnh hưởng nhiều nhất đến các hàng nào, và bao nhiêu? (c) Bảng dữ liệu cho mật độ nhiễu điển hình 0,18 mg/√Hz, thấp hơn các giá trị của bạn ở (a). Băng thông nhiễu của bộ lọc phải vượt tần số cắt của nó bao nhiêu lần để giải thích sự chênh lệch?
:::

::: exercise exr:ins-lab-compare {level=2 kind=data}
Dùng các kết quả của chính bạn từ @lab:ins-spring-period, hoặc kết quả mô phỏng $T = 0{,}8110(4)$ s ở 50 Hz. Một người bạn đo thời gian 20 chu kì của cùng lò xo bằng một đồng hồ bấm giờ và được 16,31 s. Coi sai số của mỗi lần bấm nút có phân bố chữ nhật trong $\pm 0{,}1$ s, độc lập với lần bấm kia. (a) Tìm chu kì từ đồng hồ bấm giờ và độ bất định chuẩn của nó. (b) Kết quả của đồng hồ bấm giờ và của điện thoại có tương thích theo @eq:msr-compatible không? (c) Đồng hồ bấm giờ cần bao nhiêu chu kì để bằng độ bất định của điện thoại ở 50 Hz?
:::
