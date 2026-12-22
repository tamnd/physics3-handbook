---
title: Bài tập
source: content/A1-astronomy/06-distances-to-the-stars/exercises.md
source_hash: "5fe1d714"
translator: agent:m1ch12
reviewed_by: ""
---

## Thí nghiệm: thị sai với một chiếc điện thoại

::: exercise exr:dst-lab-calib (Khung thành làm thước) {level=2 kind=data}
Một bạn đọc hiệu chuẩn điện thoại bằng hai cột của một khung thành bóng đá, mà thước dây cho là cách nhau $\qty{7.32}{m}$. Bạn ấy đứng thẳng góc với khung thành, trên đường thẳng qua điểm giữa của nó, chụp một ảnh từ mỗi khoảng cách $d_\mathrm{c}$ dưới đây và đọc số điểm ảnh $n_\mathrm{c}$ giữa hai cột. Bản ghi là mô phỏng, @fig:dst-exr-lab-calib.

| $d_\mathrm{c}$ (m) | 14,0 | 18,0 | 22,0 | 26,0 | 30,0 | 34,0 |
| --- | --- | --- | --- | --- | --- | --- |
| $n_\mathrm{c}$ | 1645 | 1285 | 1048 | 888 | 768 | 679 |

(a) Tìm $\theta_\mathrm{px}$ từ bức ảnh chụp ở $\qty{22.0}{m}$, tính bằng radian và bằng độ trên một điểm ảnh. (b) Vẽ $n_\mathrm{c}$ theo $\ell/d_\mathrm{c}$ và khớp một đường thẳng qua gốc tọa độ. Hệ số góc của nó cho biết gì? So sánh với (a). (c) Với điện thoại này, bạn đọc chụp năm cặp ảnh của một tòa tháp trên một đường đáy $\qty{4.00}{m}$. Độ dịch trung bình là 52,0 điểm ảnh, tới 1,0 điểm ảnh, so với một ngọn núi cách $\qty{25}{km}$. Tìm khoảng cách đến tòa tháp và độ bất định do độ dịch. Có cần hiệu chỉnh cho ngọn núi không? (d) Giả sử các ảnh tòa tháp ở (c) được chụp ở mức thu phóng 2×, làm góc của mỗi điểm ảnh giảm một nửa. Khi đó tòa tháp cách bao xa, và thang góc ở mức 1× sẽ cho kết quả nào?
:::

::: figure fig:dst-exr-lab-calib {fig=a1-06-exr-lab-calib width=0.9}
Bản ghi mô phỏng của @exr:dst-lab-calib: số điểm ảnh $n_\mathrm{c}$ giữa hai cột của một khung thành, cách nhau $\ell = \qty{7.32}{m}$, theo $\ell/d_\mathrm{c}$, với các ảnh chụp từ $\qty{14}{m}$ đến $\qty{34}{m}$.
:::

::: exercise exr:dst-lab-baseline (Đường đáy dài bao nhiêu?) {level=1 kind=computation}
Điện thoại mẫu của @lab:dst-phone-parallax có $\theta_\mathrm{px} = \qty{3.342e-4}{rad}$, biết tới 0,509 phần trăm, và độ dịch của nó phân tán 2,30 điểm ảnh từ cặp này sang cặp khác. Một bạn đọc muốn đo khoảng cách đến một cột ăng-ten cách chừng $\qty{1.2}{km}$, so với một ngọn đồi xa đến mức không cần hiệu chỉnh. (a) Đường đáy dài bao nhiêu thì độ phân tán của một cặp bằng 3 phần trăm độ dịch? (b) Đường đáy dài bao nhiêu thì giá trị trung bình của năm cặp đạt được như vậy? (c) Trên một đường đáy $\qty{20}{m}$, đo tới 2 cm, cần bao nhiêu cặp để độ bất định của khoảng cách dưới 1 phần trăm? (d) Có số cặp nào đưa nó xuống dưới 0,5 phần trăm không?
:::

::: exercise exr:dst-lab-two-towers (Hai tòa tháp, một chiếc điện thoại) {level=3 kind=computation}
Một bạn đọc không hiệu chuẩn lấy thang góc từ trường nhìn của điện thoại, $\theta_\mathrm{px} = \qty{3.325e-4}{rad}$, có thể sai 3 phần trăm. Từ một đường đáy $b = \qty{6.00}{m}$, đo tới 2 cm, bạn ấy chụp hai tòa tháp đứng trên cùng một đường thẳng với đường đáy, tòa này sau tòa kia. Các độ dịch trung bình là $\Delta n_1 = 60{,}0$ và $\Delta n_2 = 24{,}0$ điểm ảnh, mỗi độ dịch tới 0,6 điểm ảnh. Bỏ qua ngọn đồi. (a) Tìm cả hai khoảng cách cùng độ bất định của chúng. (b) Tìm tỉ số $d_2/d_1$ và độ bất định của nó. Vì sao nó không cần thang góc? (c) Tìm khoảng cách từ tòa tháp này đến tòa tháp kia, $d_2 - d_1$, và độ bất định của nó. Bạn sẽ được gì nếu coi sai số của $d_1$ và $d_2$ là độc lập?
:::
