---
title: Bài tập
source: content/F2-measurement-and-uncertainty/04-distributions/exercises.md
source_hash: "959f89a6"
translator: agent
reviewed_by: ""
---

## Mật độ và phân bố Gauss

::: exercise exr:dis-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Bạn dự kiến bao nhiêu trong 20 số đọc theo phân bố Gauss nằm ngoài hai độ lệch chuẩn, và khả năng có ít nhất một số đọc như thế là bao nhiêu? (b) Độ bất định chuẩn của 400 số đếm là bao nhiêu, và trong những điều kiện nào? (c) Tổng của mười sai số chữ nhật nhỏ có hình dạng gì? (d) Có phải mọi biểu đồ tần số của nhiều số đọc đều là một hình chuông? Hãy nêu một phản ví dụ từ chương này.
:::

::: exercise exr:dis-bins {level=1 kind=computation}
Một học sinh bấm giờ một dao động của con lắc 100 lần; đây là các số đọc mô phỏng. @fig:dis-exr-bins cho thấy biểu đồ tần số của chúng với các khoảng 0,04 s từ 1,60 s đến 2,00 s, với các số đếm 1, 0, 8, 22, 25, 14, 16, 10, 3 và 1. (a) Tìm ước lượng mật độ của mỗi khoảng, và kiểm tra rằng tổng các diện tích bằng 1. (b) Tìm giá trị trung bình của biểu đồ tần số từ tâm các khoảng, và so sánh nó với giá trị trung bình của các số đọc, 1,7983 s. Vì sao hai giá trị khác nhau? (c) Một khoảng chứa 16 số đọc. Số đếm đó sẽ tản ra khoảng bao nhiêu nếu học sinh lặp lại 100 lần bấm giờ?
:::

::: figure fig:dis-exr-bins {fig=f2-04-exr-bins width=0.8}
Một biểu đồ tần số của 100 lần bấm giờ mô phỏng một dao động của con lắc, với mười khoảng 0,04 s từ 1,60 s đến 2,00 s. Các số đếm 1, 0, 8, 22, 25, 14, 16, 10, 3 và 1 được ghi phía trên các cột.
:::

::: exercise exr:dis-fractions {level=1 kind=computation}
Một nhiệt kế đặt trong một bể ở nhiệt độ ổn định cho các số đọc với sai số theo phân bố Gauss, giá trị trung bình 20,00 °C và độ lệch chuẩn 0,20 °C. (a) Bao nhiêu phần các số đọc nằm trên 20,50 °C? (b) Bao nhiêu phần nằm giữa 19,80 °C và 20,40 °C? (c) Trong 500 số đọc, bạn dự kiến bao nhiêu số đọc trên 20,50 °C? Một số đếm 6 có đáng ngạc nhiên không? Hãy dùng @eq:dis-sqrt-n.
:::

::: exercise exr:dis-fwhm {level=2 kind=derivation}
(a) Từ @eq:dis-gaussian, chứng minh rằng độ rộng toàn phần tại nửa chiều cao đỉnh là $2\sqrt{2\ln 2}\,\sigma = 2{,}355\sigma$. (b) Chứng minh rằng đường cong đổi từ lõm sang lồi tại $\mu \pm \sigma$. (c) @fig:dis-exr-line cho thấy một đỉnh trong phổ năng lượng của một detector tia gamma, được tính như một phân bố Gauss. Hãy đọc độ rộng toàn phần tại nửa chiều cao của nó từ hình, và tìm $\sigma$. (d) Vì sao từ một phổ có nhiễu, nửa độ rộng dễ đọc hơn các điểm mà tại đó đường cong đổi chiều uốn?
:::

::: figure fig:dis-exr-line {fig=f2-04-exr-line width=0.8}
Một đỉnh Gauss của số đếm theo năng lượng, từ 500 keV đến 800 keV, có tâm tại 662 keV. Một đường nằm ngang đánh dấu nửa chiều cao đỉnh, và hai điểm nơi nó cắt đường cong ở 637 keV và 687 keV.
:::

::: exercise exr:dis-shapes {level=2 kind=context}
@fig:dis-exr-qq cho thấy các đồ thị xác suất chuẩn của hai bộ 40 số đọc mô phỏng. (a) Với mỗi bộ, hãy nói hình dạng khác phân bố Gauss thế nào: lệch, đuôi ngắn, đuôi nặng, hay gồm hai nhóm. (b) Hãy gợi ý một nguyên nhân trong một phép đo thực cho mỗi bộ: một bộ là các thời gian phản ứng, bộ kia là các chiều dài do hai học sinh đọc. (c) Giá trị trung bình và $s$ của mỗi bộ có làm bạn hiểu sai không, và theo cách nào?
:::

::: figure fig:dis-exr-qq {fig=f2-04-exr-qq width=1}
Các đồ thị xác suất chuẩn của hai bộ 40 số đọc mô phỏng, số đọc theo phân vị Gauss, mỗi đồ thị có một đường thẳng đi qua nửa giữa của các điểm. (a) Các điểm cong lên ở đầu bên phải và nằm phẳng ở đầu bên trái. (b) Các điểm tạo thành hai dãy thẳng tách rời, dãy này nằm trên dãy kia, nối với nhau bằng một bậc gần chính giữa.
:::

::: exercise exr:dis-steps {level=2 kind=context}
Gia tốc kế của một điện thoại ở thang đo $\pm 8g$ biến gia tốc thành các số nguyên, 4096 bước cho $g = \qty{9.80665}{m/s^2}$. @fig:dis-exr-steps cho thấy một biểu đồ tần số của 10 000 số đọc mô phỏng với nhiễu của phòng thí nghiệm, được làm tròn đến các bước này, với các khoảng 0,0010 m/s². (a) Tìm độ lớn của một bước. (b) Hãy giải thích hình răng lược của các khoảng cao và các khoảng trống. Những độ rộng khoảng nào tránh được nó? (c) Việc làm tròn thêm một sai số chữ nhật vào mỗi số đọc. Theo @eq:dis-rectangular-variance, nó làm tăng phương sai của một nhiễu có độ lệch chuẩn 0,0127 m/s² thêm bao nhiêu phần? (d) Bạn sẽ thấy gì ở một điện thoại thực có nhiễu nhỏ hơn một bước?
:::

::: figure fig:dis-exr-steps {fig=f2-04-exr-steps width=0.8}
Một biểu đồ tần số của 10 000 số đọc gia tốc kế mô phỏng được làm tròn đến các bước 0,0024 m/s², với các khoảng 0,0010 m/s² từ 9,76 m/s² đến 9,85 m/s². Các cột cao và các cột trống xen kẽ theo một kiểu không đều trên toàn dải, và đỉnh của các cột cao theo một hình chuông.
:::

::: exercise exr:dis-two-uniforms {level=2 kind=derivation}
Hai sai số làm tròn độc lập, mỗi sai số có một phân bố chữ nhật nửa độ rộng $a$. (a) Chứng minh rằng tổng của chúng có một mật độ tam giác trên $-2a < x < 2a$, có chiều cao $1/(2a)$ tại không. (b) Chứng minh rằng độ lệch chuẩn của nó là $a\sqrt{2/3}$, cả từ hình tam giác lẫn từ quy tắc các phương sai cộng lại. (c) Tìm các tỉ lệ nằm trong $\pm\sigma$ và $\pm 2\sigma$, và so sánh chúng với hình chữ nhật và phân bố Gauss.
:::

## Phép đếm

::: exercise exr:dis-geiger {level=1 kind=computation}
Một ống đếm Geiger ở xa mọi nguồn đếm trung bình 30 lần mỗi phút. Bạn đếm trong các khoảng thời gian 10 s. (a) Số đếm trung bình mỗi khoảng thời gian là bao nhiêu? (b) Tìm xác suất của 0 và của 5 số đếm. (c) Trong 60 khoảng thời gian, bạn dự kiến bao nhiêu khoảng không có số đếm nào? (d) Cả 60 khoảng thời gian cộng lại chứa 300 số đếm. Hãy cho tốc độ mỗi phút với độ bất định chuẩn của nó.
:::

::: exercise exr:dis-cars {level=2 kind=computation}
Một học sinh đếm số ô tô đi qua một điểm trong 20 khoảng thời gian một phút, gần một đèn giao thông. Các số đếm mô phỏng là 2, 11, 3, 0, 12, 9, 1, 4, 13, 2, 8, 10, 3, 1, 14, 6, 2, 9, 0 và 10, thể hiện trong @fig:dis-exr-cars. (a) Tìm giá trị trung bình, $s^2$ và tỉ số của chúng. (b) So sánh tỉ số với 1, dùng độ lệch chuẩn $\sqrt{2/N}$ của @sec:dis-rutherford. (c) Vì sao các ô tô không theo định luật Poisson? (d) Tổng là 120 ô tô. So sánh $\sqrt{120}$ với một độ bất định của tổng tính từ độ tản của các số đếm. Bạn sẽ báo cáo giá trị nào?
:::

::: figure fig:dis-exr-cars {fig=f2-04-exr-cars width=0.8}
Các cột của số ô tô mô phỏng đếm được trong mỗi khoảng thời gian của 20 khoảng một phút, từ 0 đến 14, theo số thứ tự của khoảng thời gian. Các số đếm cao và thấp xen kẽ thành từng loạt.
:::

::: exercise exr:dis-split {level=2 kind=derivation}
Bạn có một tổng thời gian $T$ để chia giữa một lần đếm có nguồn, $t_\mathrm{s}$, và một lần đếm phông, $t_\mathrm{b} = T - t_\mathrm{s}$. Tốc độ khi có nguồn là $R_\mathrm{s}$ và tốc độ phông là $R_\mathrm{b}$. (a) Dùng @eq:dis-net-rate, với $N_\mathrm{s} \approx R_\mathrm{s} t_\mathrm{s}$ và $N_\mathrm{b} \approx R_\mathrm{b} t_\mathrm{b}$, để chứng minh rằng $u(R)$ nhỏ nhất khi $t_\mathrm{s}/t_\mathrm{b} = \sqrt{R_\mathrm{s}/R_\mathrm{b}}$. (b) Với $R_\mathrm{s} = \qty{2.0}{s^{-1}}$, $R_\mathrm{b} = \qty{0.5}{s^{-1}}$ và $T = \qty{1000}{s}$, tìm cách chia tốt nhất và $u(R)$, và so sánh với trường hợp hai thời gian bằng nhau.
:::

::: exercise exr:dis-dead-time {level=3 kind=computation}
Sau mỗi số đếm, một ống đếm Geiger chết trong $\tau = \qty{100}{\micro s}$ và bỏ lỡ mọi sự kiện trong thời gian đó (@fig:dis-exr-dead-time). Các sự kiện đến ngẫu nhiên với tốc độ thực $n = \qty{1000}{s^{-1}}$. (a) Chứng minh rằng tốc độ đếm được là $m = n/(1 + n\tau)$, và tính giá trị của nó. (b) Thời gian từ một số đếm đến số đếm tiếp theo là $\tau$ cộng một thời gian chờ ngẫu nhiên có giá trị trung bình $1/n$ và độ lệch chuẩn $1/n$. Với các số đếm trong các khoảng thời gian dài, tỉ số của phương sai và giá trị trung bình bằng bình phương của tỉ số giữa độ lệch chuẩn và giá trị trung bình của thời gian này. Tìm tỉ số đó. (c) Khi đó $\sqrt{N}$ là quá lớn hay quá nhỏ để làm độ bất định của một số đếm, và theo hệ số nào?
:::

::: figure fig:dis-exr-dead-time {fig=f2-04-exr-dead-time width=1}
Một trục thời gian của các sự kiện ngẫu nhiên, dưới dạng các vạch, trong 5 ms. Mỗi sự kiện được đếm bắt đầu một thời gian chết được tô bóng dài 0,1 ms. Các sự kiện rơi vào trong một thời gian được tô bóng được vẽ bằng vạch rỗng và không được đếm.
:::

## Tổng và các số đếm năm 1910

::: exercise exr:dis-two-dice {level=1 kind=computation}
(a) Tìm xác suất để hai con xúc xắc cân đối có tổng bằng 7. (b) Tìm giá trị trung bình và độ lệch chuẩn của tổng. (c) Ước lượng cùng xác suất đó từ phân bố Gauss của định lí giới hạn trung tâm, với nửa bước của @ex:dis-twenty-dice, và so sánh.
:::

::: exercise exr:dis-skew {level=3 kind=computation}
Thời gian phản ứng và thời gian chờ là lệch. Hãy viết một chương trình ngắn cộng $n$ sai số độc lập, mỗi sai số có mật độ hàm mũ $e^{-x}$ với $x > 0$, và lặp lại việc này 100 000 lần. (a) Với $n = 1$, 4, 10, 25 và 100, tìm độ xiên của các tổng, tức giá trị trung bình của $(x - \mu)^3/\sigma^3$. (b) So sánh với giá trị chính xác $2/\sqrt{n}$. (c) Cần bao nhiêu số hạng để đưa độ xiên xuống 0,2? So sánh với ba hoặc bốn số hạng mà các sai số làm tròn cần (@sec:dis-clt).
:::

::: exercise exr:dis-rutherford-classes {level=1 kind=computation}
Dùng giá trị trung bình 3,8715 của các số đếm năm 1910. (a) Tìm số khoảng thời gian dự đoán có 1, 2, 4 và 10 hạt, trong số 2608. (b) Bài báo đếm được 203, 383, 532 và 10. Tìm mỗi hiệu theo đơn vị căn bậc hai của giá trị dự đoán. (c) Bài báo đếm được 16 khoảng thời gian có 10 hạt trở lên. Hãy so sánh với dự đoán Poisson.
:::
