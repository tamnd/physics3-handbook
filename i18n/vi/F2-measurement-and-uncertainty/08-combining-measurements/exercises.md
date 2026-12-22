---
title: Bài tập
source: content/F2-measurement-and-uncertainty/08-combining-measurements/exercises.md
source_hash: "d01c6dd6"
translator: agent
reviewed_by: ""
---

## Hai kết quả và trung bình có trọng số

::: exercise exr:cmb-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Gộp con lắc, $\qty{9.81}{m/s^2}$ với $u = \qty{0.02}{m/s^2}$, và chiếc điện thoại nằm yên, $\qty{9.78}{m/s^2}$ với $u = \qty{0.04}{m/s^2}$, bằng trung bình có trọng số. Tìm $u$ của nó và $\zeta$ của cặp kết quả. (b) Chứng minh rằng với hai kết quả độc lập có các thanh $\pm u$ chạm nhau ở đầu mút, $\zeta$ nằm giữa 1 và $\sqrt{2}$. (c) Chứng minh rằng thêm một kết quả không bao giờ làm tăng $u(\bar{x}_\mathrm{w})$ của @eq:cmb-u-wmean. Nêu trường hợp trong chương này mà độ bất định trung thực vẫn tăng lên.
:::

::: exercise exr:cmb-scales {level=1 kind=computation}
Một gói hàng được cân trên hai cân nhà bếp (@fig:cmb-exr-scales). Cân thứ nhất cho $\qty{1.254}{kg}$ với $u = \qty{0.004}{kg}$, cân thứ hai cho $\qty{1.262}{kg}$ với $u = \qty{0.003}{kg}$; các giá trị là mô phỏng. (a) Hai kết quả có tương thích không? (b) Tìm trung bình có trọng số và độ bất định chuẩn của nó. (c) Hai cân phải thỏa mãn điều gì để (b) đúng?
:::

::: figure fig:cmb-exr-scales {fig=f2-08-exr-scales width=0.8}
Cùng một gói hàng trên hai cân nhà bếp của @exr:cmb-scales, đặt cạnh nhau. Màn hình cân thứ nhất hiện 1,254 kg và cân thứ hai hiện 1,262 kg.
:::

::: exercise exr:cmb-weights-derive {level=2 kind=derivation}
Các kết quả $x_1, \ldots, x_n$ của cùng một đại lượng đo có sai số độc lập và các độ bất định chuẩn $u(x_i)$. Gộp chúng thành $\sum_i a_i x_i$ với $\sum_i a_i = 1$. (a) Viết phương sai của tổ hợp. (b) Đặt $a_i = w_i/W + e_i$, với $w_i = 1/u^2(x_i)$, $W = \sum_i w_i$ và $\sum_i e_i = 0$. Chứng minh rằng phương sai bằng $1/W + \sum_i e_i^2 u^2(x_i)$. (c) Kết luận rằng trung bình có trọng số có phương sai nhỏ nhất, và phương sai đó bằng $1/W$.
:::

::: exercise exr:cmb-thermometers {level=1 kind=computation}
Ba nhiệt kế cắm trong cùng một bể nước được khuấy (@fig:cmb-exr-thermometers). Nhiệt kế thủy tinh chỉ 20,4 °C với $u = 0{,}3$ °C, đầu dò số đã hiệu chuẩn chỉ 20,12 °C với $u = 0{,}05$ °C, và nhiệt kế số rẻ tiền chỉ 20,6 °C với $u = 0{,}2$ °C; các số đọc là mô phỏng. (a) Tìm trung bình có trọng số và $u$ của nó. (b) Tìm $\chi^2$ và $R_\mathrm{B}$, rồi so $R_\mathrm{B}$ với giới hạn 95 phần trăm cho ba kết quả, 1,73. (c) Nhiệt kế nào có phần dư lớn nhất, và bạn sẽ làm gì tiếp theo?
:::

::: figure fig:cmb-exr-thermometers {fig=f2-08-exr-thermometers width=0.8}
Bể nước của @exr:cmb-thermometers, có que khuấy và ba nhiệt kế cắm trong đó. Nhiệt kế thủy tinh chỉ 20,4 °C, đầu dò số chỉ 20,12 °C, và nhiệt kế số rẻ tiền chỉ 20,6 °C.
:::

## Sự nhất quán

::: exercise exr:cmb-birge-two {level=2 kind=derivation}
Hai kết quả độc lập $x_1$ và $x_2$ có các độ bất định chuẩn $u_1$ và $u_2$. (a) Chứng minh rằng $\chi^2$ của chúng quanh trung bình có trọng số bằng $(x_2 - x_1)^2/(u_1^2 + u_2^2)$. (b) Kết luận rằng $R_\mathrm{B} = \lvert \zeta \rvert$. (c) Kiểm tra (b) với con lắc và quả bóng rơi của bài thí nghiệm, coi là độc lập: $\zeta = -3{,}39$ và $R_\mathrm{B} = 3{,}39$.
:::

::: exercise exr:cmb-resistors {level=2 kind=computation}
Năm học sinh đo cùng một điện trở bằng năm đồng hồ vạn năng (@fig:cmb-exr-resistors). Tính bằng ôm, với độ bất định chuẩn trong ngoặc, các em tìm được 99,82 (0,05), 99,90 (0,08), 99,86 (0,04), 100,31 (0,10) và 99,79 (0,06); các giá trị là mô phỏng. (a) Tìm trung bình có trọng số, $u$ của nó, $\chi^2$ và $R_\mathrm{B}$. Giới hạn 95 phần trăm cho năm kết quả là 1,54. (b) Tìm các phần dư theo đơn vị $u$ của từng giá trị. (c) Học sinh thứ tư dùng hai dây, trong khi những bạn khác dùng bốn dây, và hai dây đo của đồng hồ ấy chỉ $\qty{0.42}{\Omega}$ khi chập vào nhau. Hiệu chính giá trị thứ tư rồi làm lại (a). (d) Có đúng không nếu bỏ giá trị thứ tư trước khi biết nguyên nhân?
:::

::: figure fig:cmb-exr-resistors {fig=f2-08-exr-resistors width=0.8}
Năm giá trị của điện trở trong @exr:cmb-resistors, tính bằng ôm, mỗi giá trị có một thanh bằng một độ bất định chuẩn, theo số thứ tự của học sinh. Bốn giá trị nằm giữa 99,79 và 99,90, còn giá trị của học sinh thứ tư nằm tách riêng ở 100,31.
:::

::: exercise exr:cmb-least-squares {level=3 kind=derivation}
Chứng minh rằng tổng bình phương có trọng số $S(c) = \sum_i w_i (x_i - c)^2$ nhỏ nhất tại $c = \bar{x}_\mathrm{w}$, và giá trị nhỏ nhất ấy là $\chi^2$ của @eq:cmb-chi2. Sau đó chứng minh rằng $S(c) = \chi^2 + W(c - \bar{x}_\mathrm{w})^2$, và tìm các giá trị của $c$ tại đó $S$ vượt cực tiểu của nó một lượng bằng 1.
:::

::: exercise exr:cmb-expected-chi2 {level=3 kind=derivation}
Cho $x_1, \ldots, x_n$ có sai số độc lập với kì vọng bằng không và phương sai $u^2(x_i)$ quanh cùng một giá trị thực $\mu$. Chứng minh rằng kì vọng của $\chi^2$ trong @eq:cmb-chi2 bằng $n - 1$. Vì sao nó không bằng $n$?
:::

## Các kết quả tương quan

::: exercise exr:cmb-corr-derive {level=2 kind=derivation}
(a) Cực tiểu hóa $u^2(\bar{x}) = a^2 u_1^2 + (1 - a)^2 u_2^2 + 2a(1 - a)u_{12}$ theo $a$, và suy ra @eq:cmb-corr-mean. (b) Cho $u_2 < u_1$. Chứng minh rằng trọng số $a$ của $x_1$ âm khi $r > u_2/u_1$. (c) Chứng minh rằng $u^2(\bar{x}) = 0$ khi $r = 1$ và $u_1 \ne u_2$. Khi đó mô hình khẳng định điều gì, và vì sao bạn không nên tin nó?
:::

::: exercise exr:cmb-tree {level=2 kind=data}
Bài thí nghiệm của @sec:prp-height-lab cho ba chiều cao của cùng một cái cây, $\qty{16.803}{m}$, $\qty{16.595}{m}$ và $\qty{16.328}{m}$, từ khoảng cách 8, 15 và 40 m, với $u_\mathrm{c} = \qty{0.169}{m}$, $\qty{0.143}{m}$ và $\qty{0.269}{m}$ (@fig:cmb-exr-tree). Cả ba có chung chiều cao mắt, với $u = \qty{0.02}{m}$ và hệ số 1, và có chung điểm không của độ nghiêng, với $u = 0{,}3^\circ/\sqrt{3}$. Các hệ số của góc là $\qty{37.271}{m/rad}$, $\qty{30.190}{m/rad}$ và $\qty{45.497}{m/rad}$. (a) Tìm ba hiệp phương sai. (b) Dùng bảng tính hoặc một chương trình ngắn, tìm các trọng số, giá trị trung bình và $u$ của nó bằng quy tắc ma trận của @sec:cmb-correlated. (c) Tìm trung bình có trọng số và $u$ của nó khi coi các chiều cao là độc lập. (d) Cái cây mô phỏng cao 16,50 m. Mỗi giá trị trung bình cách giá trị này bao xa, tính theo $u$ của chính nó?
:::

::: figure fig:cmb-exr-tree {fig=f2-08-exr-tree width=0.9}
Cái cây của @exr:cmb-tree được ngắm từ 8 m, 15 m và 40 m. Ba đường ngắm xuất phát từ cùng một chiều cao mắt, và ba góc được đọc bằng cùng một điện thoại với cùng một điểm không.
:::

## G, h và bài thí nghiệm

::: exercise exr:cmb-g-subset {level=2 kind=data}
Dùng `codata-g` (bảng nằm trong `data/F2/codata-g/extract/`) và một chương trình ngắn. (a) Bỏ BIPM-14 và JILA-18, rồi tìm trung bình có trọng số của mười bốn giá trị còn lại cùng các tương quan của chúng, $u$ của nó, $\chi^2$ và $R_\mathrm{B}$. So $R_\mathrm{B}$ với 1,31, giới hạn 95 phần trăm cho mười bốn kết quả. (b) Chia mười sáu giá trị thành mười hai giá trị từ cân xoắn và bốn giá trị từ các phương pháp khác. Tìm giá trị trung bình và $R_\mathrm{B}$ của mỗi nhóm, và $\zeta$ của hai giá trị trung bình. (c) Kết quả (a) và (b) nói gì về nguyên nhân của độ phân tán?
:::

::: exercise exr:cmb-planck-ccm {level=1 kind=data}
Dùng `planck-2017`. (a) Từ cột độ bất định chuẩn tương đối, đếm số giá trị của mỗi phương pháp bằng hoặc dưới $5 \times 10^{-8}$, và số giá trị bằng hoặc dưới $2 \times 10^{-8}$. Dữ liệu có đáp ứng hai điều kiện đầu của CCM không? (b) IAC-17 cách trung bình có trọng số của tám giá trị 3,26 lần $u$ của nó. Sau khi mở rộng với hệ số 1,7, con số này trở thành bao nhiêu? (c) Vì sao việc mở rộng giữ nguyên trung bình có trọng số?
:::

::: exercise exr:cmb-lab-result {level=2 kind=computation}
Hiệu chính kết quả mô phỏng của bài thí nghiệm cho âm thanh đến trễ (@fig:cmb-exr-lab). Thời gian trung bình là $\bar{t} = \qty{0.4543}{s}$ với $u = \qty{0.61554}{ms}$, và $H = \qty{1.000}{m}$ với $u(H) = \qty{1.2583}{mm}$. Âm thanh lúc chạm sàn đến trễ $\qty{2.91545}{ms}$, biết được trong khoảng $\pm\qty{0.3}{ms}$. (a) Tìm thời gian đã hiệu chính và $u$ của nó. (b) Tìm $g$ và $u(g)$. (c) Kiểm tra tính tương thích của giá trị $g$ này với con lắc, $\qty{9.808494}{m/s^2}$ với $u = \qty{0.019301}{m/s^2}$; bỏ qua thước dây dùng chung. (d) Nếu phép kiểm tra đạt, tìm trung bình có trọng số của hai kết quả, $u$ của nó, và $R_\mathrm{B}$.
:::

::: figure fig:cmb-exr-lab {fig=f2-08-exr-lab width=0.9}
Trục thời gian của lần thả trung bình mô phỏng trong @exr:cmb-lab-result, tính bằng ms. Tiếng gõ khởi động đồng hồ tại 0. Quả bóng chạm sàn ở 451,4 ms, và âm thanh của nó đến điện thoại muộn hơn 2,9 ms, ở 454,3 ms, khi đồng hồ dừng.
:::

::: exercise exr:cmb-lab-own {level=2 kind=context}
Làm bài thí nghiệm của @sec:cmb-free-fall-lab bằng điện thoại của chính bạn. (a) Báo cáo $g$ cùng bảng tổng hợp độ bất định, và kiểm tra nó với con lắc của bạn ở Chương 5. (b) Sau đó đặt điện thoại ở độ cao giữa quãng rơi, cạnh đường rơi, để cả hai âm thanh đi một quãng gần bằng nhau. Thả lại và kiểm tra lại. (c) Chỉ gộp hai kết quả bằng trung bình có trọng số nếu phép kiểm tra đạt, và nêu những điều kiện bạn đã kiểm tra.
:::
