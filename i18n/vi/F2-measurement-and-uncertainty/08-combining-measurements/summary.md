---
title: Tóm tắt
source: content/F2-measurement-and-uncertainty/08-combining-measurements/summary.md
source_hash: "e800da38"
translator: agent
reviewed_by: ""
---

- Hai kết quả của cùng một đại lượng đo được kiểm tra bằng hiệu $d = x_2 - x_1$ và độ bất định chuẩn $u(d)$ của hiệu, có hiệp phương sai khi chúng chung một đầu vào. Chúng có tính tương thích đo lường khi hiệu đã chuẩn hóa thỏa mãn $\lvert \zeta \rvert = \lvert d \rvert/u(d) \le 2$. Với sai số chuẩn và độ bất định đúng, phép kiểm tra thất bại do ngẫu nhiên ở khoảng một cặp trong hai mươi. Con lắc điện thoại và viên bi rơi cho $\zeta = -3{,}45$ khi tính thước dây chung, và $-3{,}39$ khi không tính.
- Với các kết quả độc lập của cùng một đại lượng đo có độ bất định đúng, các trọng số $w_i = 1/u^2(x_i)$ cho tổ hợp có độ bất định nhỏ nhất. Trung bình có trọng số là $\bar{x}_\mathrm{w} = \sum_i w_i x_i / W$, với $W = \sum_i w_i$, và $u(\bar{x}_\mathrm{w}) = 1/\sqrt{W}$. Ba giá trị của $g$ cho $\qty{9.81183}{m/s^2}$ với $u = \qty{0.009101}{m/s^2}$, trong khi trung bình cộng cho 9,8012 m/s² với 0,0138 m/s².
- Khi bình phương $\chi^2 = \sum_i w_i (x_i - \bar{x}_\mathrm{w})^2$ kiểm tra các điều kiện: với $n$ kết quả nhất quán, giá trị kì vọng của nó là $n - 1$. Khi đó tỉ số Birge $R_\mathrm{B} = \sqrt{\chi^2/(n - 1)}$ gần 1, và giới hạn 95 phần trăm của nó giảm từ 1,96 với hai kết quả xuống 1,29 với mười sáu. Một $R_\mathrm{B}$ lớn trước hết đòi tìm nguyên nhân, sau đó mới đến mở rộng độ bất định; đừng bao giờ bỏ một kết quả vì giá trị của nó. Thêm viên bi rơi vào ba giá trị của $g$ cho $R_\mathrm{B} = 2{,}38$.
- Hai kết quả tương quan được gộp với trọng số $a = (u_2^2 - u_{12})/(u_1^2 + u_2^2 - 2u_{12})$. Khi $r$ vượt quá $u_2/u_1$, giá trị trung bình nằm ngoài cả hai giá trị. Hai con lắc treo trên cùng một cái móc cong cho $\qty{9.80894}{m/s^2}$, vượt ra ngoài con lắc tốt hơn. Một sai số chung không bị trung bình hóa mất; với $n$ kết quả, ma trận $\mathsf{V}$ cho các trọng số.
- Mười sáu giá trị của $G$, với ba cặp tương quan, cho $6{,}674300 \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ với $R_\mathrm{B} = 3{,}61$, và chín giá trị nằm cách giá trị trung bình hơn $2u$. CODATA giữ tất cả và mở rộng mọi $u$ theo hệ số 3,9, cho $6{,}674\,30(15)$.
- Tám giá trị của $h$ từ năm 2017 cho $R_\mathrm{B} = 1{,}83$. Các cân Kibble và các quả cầu silicon, xét riêng từng nhóm, đều qua phép kiểm tra $R_\mathrm{B}$, nhưng giá trị trung bình của hai nhóm lệch nhau với $\zeta = -2{,}99$. CODATA mở rộng mọi $u$ theo hệ số 1,7, và giá trị của CODATA trở thành $h$ chính xác của năm 2019.
- Trong bài thực hành mô phỏng, viên bi rơi 1,000 m trong $\bar{t} = \qty{0.4543}{s}$, nên $g = \qty{9.690}{m/s^2}$ với $u = \qty{0.029}{m/s^2}$. Kết quả này không tương thích với con lắc, nên hai kết quả không được lấy trung bình. Nguyên nhân là âm thanh chạm sàn đến muộn 2,9 ms và làm $g$ thấp đi 1,3 phần trăm; Chương 12 hiệu chính nó.
- Sáu ý sai hay gặp. Trung bình cộng không công bằng với kết quả tốt hơn, và một kết quả có $u$ lớn vẫn kiểm tra được các kết quả khác. Kết quả xa nhất không phải lúc nào cũng là kết quả sai. Gộp không phải lúc nào cũng làm $u$ nhỏ đi, các thanh chạm nhau không cho thấy sự không khớp, và các kết quả từ cùng một dụng cụ không độc lập.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $x_i$ | kết quả thứ $i$ của cùng một đại lượng đo | @sec:cmb-two-results |
| $d$ | hiệu của hai kết quả, $x_2 - x_1$ | @sec:cmb-two-results |
| $\zeta$ | hiệu đã chuẩn hóa, $d/u(d)$ | @sec:cmb-two-results |
| $a$ | trọng số của kết quả thứ nhất trong hai kết quả | @sec:cmb-weighted-mean |
| $w_i$ | trọng số của kết quả $x_i$ trong một trung bình có trọng số, $1/u^2(x_i)$ | @sec:cmb-weighted-mean |
| $W$ | tổng các trọng số $w_i$ | @sec:cmb-weighted-mean |
| $\bar{x}_\mathrm{w}$ | trung bình có trọng số của các kết quả | @sec:cmb-weighted-mean |
| $n$ | số kết quả | @sec:cmb-consistency |
| $\chi^2$ | tổng có trọng số của bình phương các phần dư của một trung bình có trọng số | @sec:cmb-consistency |
| $R_\mathrm{B}$ | tỉ số Birge, $\sqrt{\chi^2/(n - 1)}$ | @sec:cmb-consistency |
| $u_{12}$ | hiệp phương sai của hai kết quả, $u(x_1, x_2)$ | @sec:cmb-correlated |
| $G$ | hằng số hấp dẫn Newton | @sec:cmb-big-g |
| $h$ | hằng số Planck | @sec:cmb-planck |
| $H$ | độ cao rơi | @sec:cmb-free-fall-lab |
| $t$ | thời gian rơi của viên bi | @sec:cmb-free-fall-lab |
