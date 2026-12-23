---
title: Bài tập
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/exercises.md
source_hash: "8412cb94"
translator: agent
reviewed_by: ""
---

## Khi bình phương và số bậc tự do của nó

::: exercise exr:gof-predict-check {level=1 kind=context}
Hãy quay lại các dự đoán của bạn ở đầu chương. (a) Một đường thẳng khớp mười điểm với $u$ đúng. Giá trị trung bình và độ lệch chuẩn của $\chi^2$ của nó là bao nhiêu, và trong khoảng 95 trường hợp trên 100 nó rơi vào khoảng nào? (b) Một phép khớp mười điểm có khi bình phương rút gọn bằng 0,2. Tìm xác suất của một giá trị nhỏ như vậy hoặc nhỏ hơn, và nêu nguyên nhân có khả năng nhất. (c) Với lò xo, đường bậc hai hạ $\chi^2$ đi 0,24. Đó có phải là bằng chứng cho một đường cong không?
:::

::: exercise exr:gof-expected-derive {level=2 kind=derivation}
Cho $Z$ là một biến chuẩn tắc, với $\langle Z^2 \rangle = 1$ và $\langle Z^4 \rangle = 3$. (a) Chứng minh rằng $Z^2$ có giá trị trung bình 1 và phương sai 2. (b) Với $\nu$ biến độc lập như vậy, chứng minh rằng $\sum_i Z_i^2$ có giá trị trung bình $\nu$ và độ lệch chuẩn $\sqrt{2\nu}$. (c) $n$ phần dư của một đường thẳng có trọng số thỏa mãn $\sum_i w_i d_i = 0$ và $\sum_i w_i x_i d_i = 0$ (Chương 9). Giải thích vì sao $\chi^2$ của chúng hành xử như tổng của $n - 2$ bình phương chứ không phải $n$.
:::

::: exercise exr:gof-dof {level=1 kind=computation}
Cho số bậc tự do $\nu$ trong mỗi trường hợp. (a) Một đường thẳng khớp với 12 điểm. (b) Một đường thẳng buộc đi qua gốc tọa độ, khớp với cùng 12 điểm đó. (c) Trung bình có trọng số của 5 kết quả, như ở Chương 8. (d) Một đường bậc hai khớp với 7 điểm. (e) Hai bộ 6 điểm được khớp bằng hai đường thẳng có chung một hệ số góc nhưng có tung độ gốc riêng.
:::

::: exercise exr:gof-chart {level=1 kind=computation}
Bốn phép khớp báo cáo một khi bình phương rút gọn và $\nu$: (a) 2,0 với $\nu = 4$; (b) 1,5 với $\nu = 20$; (c) 0,3 với $\nu = 10$; (d) 3,0 với $\nu = 3$. Từ @fig:gof-exr-chart, hãy đọc xác suất của một giá trị lớn hơn trong mỗi trường hợp. Bạn sẽ đặt câu hỏi với những phép khớp nào, và vì sao?
:::

::: figure fig:gof-exr-chart {fig=f2-10-exr-chart width=0.8}
Xác suất của một khi bình phương lớn hơn giá trị quan sát được, theo khi bình phương rút gọn từ 0 đến 4, mỗi đường cong cho một trong các giá trị $\nu = 1$, 2, 3, 4, 5, 10, 20, 50 và 100. Các đường đứt nét nằm ngang đánh dấu các xác suất 0,05 và 0,95. Các đường cong với $\nu$ nhỏ giảm chậm, còn các đường cong với $\nu$ lớn giảm dốc gần khi bình phương rút gọn bằng 1.
:::

## Đọc khi bình phương

::: exercise exr:gof-ohm {level=1 kind=computation}
Hãy quay lại điện trở của @exr:lsq-ohm (@fig:gof-exr-ohm). Năm điện áp mô phỏng của nó, mỗi điện áp có $u = \qty{0.010}{V}$, cho đường thẳng $V = A + RI$ với $\chi^2 = 6{,}53$. (a) Tìm $\nu$ và xác suất của một $\chi^2$ lớn hơn. Phép khớp có chấp nhận được không? (b) Các phần dư chuẩn hóa là $-1{,}32$, $+1{,}88$, $-0{,}52$, $+0{,}68$ và $-0{,}72$. Đếm số loạt, và so sánh với @eq:gof-runs. (c) Các dòng điện có $u = \qty{0.05}{mA}$. Dùng phương sai hiệu dụng của Chương 9 để tìm $\chi^2$ mới và xác suất của nó.
:::

::: figure fig:gof-exr-ohm {fig=f2-10-exr-ohm width=0.8}
Điện trở của @exr:gof-ohm. (a) Năm điện áp mô phỏng theo dòng điện từ 10 mA đến 50 mA, cùng đường thẳng khớp. (b) Các phần dư chuẩn hóa của chúng theo dòng điện, ở $-1{,}32$, $+1{,}88$, $-0{,}52$, $+0{,}68$ và $-0{,}72$, với một dải xám từ $-1$ đến $+1$.
:::

::: exercise exr:gof-small-chi {level=2 kind=context}
Một nhóm thực hành khớp một đường thẳng với 14 số đọc của một cân hiện số và được $\chi^2 = 3{,}1$. Họ lấy $u$ của mỗi số đọc bằng một nửa chữ số cuối, tức nửa độ rộng của hình chữ nhật ở Chương 2. (a) Tìm $\nu$ và xác suất của một khi bình phương bằng 3,1 hoặc nhỏ hơn. (b) Lẽ ra $u$ phải bằng bao nhiêu, và với $u$ đó $\chi^2$ trở thành bao nhiêu? (c) Nêu hai nguyên nhân khác của một khi bình phương nhỏ như vậy.
:::

## Dạng phần dư và mô hình

::: exercise exr:gof-patterns {level=1 kind=context}
@fig:gof-exr-patterns cho thấy các phần dư chuẩn hóa của bốn phép khớp đường thẳng mô phỏng, mỗi phép khớp có 20 điểm. Với mỗi phép khớp, hãy gọi tên dạng phần dư, nói xem nó gợi ý điều gì về mô hình hoặc về các độ bất định, và nói bạn sẽ làm gì tiếp theo. Ô (d) được vẽ theo thứ tự đọc các số đọc.
:::

::: figure fig:gof-exr-patterns {fig=f2-10-exr-patterns width=1}
Bốn đồ thị phần dư của các phép khớp đường thẳng mô phỏng với hai mươi điểm và $u = 1$ đã nêu, mỗi đồ thị có một dải xám từ $-1$ đến $+1$. (a) Theo $x$ từ 0,5 đến 10: các phần dư cao ở cả hai đầu, tới $+4{,}3$, và thấp ở giữa, xuống tới $-2{,}8$; $\chi^2 = 77{,}1$. (b) Theo $x$: các phần dư lên xuống ba lần trên khoảng đo, giữa $-3{,}4$ và $+3{,}6$; $\chi^2 = 77{,}7$. (c) Theo $x$: mọi phần dư nằm giữa $-0{,}64$ và $+0{,}37$; $\chi^2 = 1{,}26$. (d) Các phần dư của một bộ có $\chi^2 = 23{,}1$, vẽ theo thứ tự đọc từ 1 đến 20: mười phần dư đầu nằm giữa $-1{,}7$ và 0, và mười phần dư cuối nằm giữa 0,1 và $+2{,}0$.
:::

::: exercise exr:gof-runs {level=1 kind=computation}
16 phần dư của một phép khớp, theo thứ tự của $x$, có các dấu $+ + + - - + + + + - - - - + + +$. (a) Đếm $n_+$, $n_-$ và số loạt. (b) Tìm số loạt kì vọng. (c) Với các số dấu này theo thứ tự ngẫu nhiên, xác suất có 5 loạt hoặc ít hơn là 0,047. Bạn kết luận gì, và bạn sẽ xem xét thêm điều gì?
:::

::: exercise exr:gof-model {level=2 kind=data}
Tám điểm mô phỏng (@fig:gof-exr-model), mỗi điểm có $u = 0{,}30$:

| $x$ | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y$ | 2,92 | 4,88 | 6,57 | 7,53 | 9,36 | 11,00 | 12,19 | 12,91 |

(a) Khớp một đường thẳng. Tìm $\chi^2$, $\nu$ và xác suất của một giá trị lớn hơn. (b) Khớp $y = A + B(x - 4{,}5) + C(x - 4{,}5)^2$. Tìm $\chi^2$ và $C$ cùng $u(C)$. (c) Tìm $\Delta\chi^2$ và xác suất của nó. Bạn giữ mô hình nào, và điều gì sẽ giải quyết dứt điểm câu hỏi?
:::

::: figure fig:gof-exr-model {fig=f2-10-exr-model width=0.8}
Tám điểm mô phỏng của @exr:gof-model, $y$ theo $x$ từ 1 đến 8, với các thanh $\pm 0{,}30$. (a) Các điểm cùng một đường thẳng khớp và một parabol khớp, hai đường này chênh nhau ít hơn 0,4 trên khoảng đo. (b) Các phần dư chuẩn hóa của đường thẳng, từ $-1{,}92$ đến $+1{,}36$, thấp nhất ở cả hai đầu.
:::

::: exercise exr:gof-many-params {level=2 kind=derivation}
(a) Chứng minh rằng thêm một tham số vào mô hình không bao giờ có thể làm tăng $\chi^2$ nhỏ nhất, nếu mô hình cũ chính là mô hình mới với tham số đó đặt bằng không. (b) Chứng minh rằng một đa thức bậc $n - 1$ đi qua $n$ điểm bất kì có các $x$ khác nhau, nên $\chi^2 = 0$ và $\nu = 0$. (c) Một số hạng có giá trị thật bằng không làm $\chi^2$ giảm một lượng $\Delta\chi^2$ tuân theo phân bố khi bình phương với một bậc tự do. Giá trị trung bình của nó là bao nhiêu, và nó vượt 3,84 thường xuyên đến mức nào?
:::

## Cảm biến lực và chiếc cốc

::: exercise exr:gof-pontius-pure {level=2 kind=data}
Lấy bộ dữ liệu Pontius, tệp `data/F2/nist-strd-pontius/` của cuốn sách này [@nist-strd-pontius]. (a) Ghép cặp hai số đọc ở mỗi tải, và tìm $s_\mathrm{pe}$ theo @eq:gof-pure-error. (b) Khớp đường thẳng và đường bậc hai với các trọng số bằng nhau. Tìm $\chi^2$ của mỗi đường với $u = s_\mathrm{pe}$. (c) So sánh $s$ của đường bậc hai với $s_\mathrm{pe}$. Chúng có thể chênh nhau bao xa, với 37 và 20 bậc tự do?
:::

::: exercise exr:gof-pontius-cubic {level=2 kind=data}
Thêm số hạng $Dx^3$ vào đường bậc hai của @ex:gof-pontius, với cùng dữ liệu và $u = s_\mathrm{pe}$. (a) Tìm $\chi^2$ và $\Delta\chi^2$ so với đường bậc hai. (b) Tìm tỉ số $D/u(D)$. (c) Bạn có giữ đường bậc ba không? Hãy nhân $x$ với $10^{-6}$ trước, nếu không chương trình của bạn có thể mất chữ số.
:::

::: exercise exr:gof-glass-tau {level=2 kind=computation}
Dùng các số đọc mô phỏng của chiếc cốc đang ngân ở @sec:gof-sound-decay-lab, với $u = 0{,}40\ \mathrm{dB}$. (a) Từ $B = -10{,}320\ \mathrm{dB/s}$ và $u(B) = 0{,}080\ \mathrm{dB/s}$, tìm $\tau$ và $u(\tau)$ theo @eq:gof-tau. (b) Chỉ khớp 25 số đọc từ 0 đến 2,4 s, tức ba chu kì của phách. Tìm $B$, $\chi^2$, tỉ số Birge, và $\tau$ cùng $u$ đã nhân hệ số của nó. (c) So sánh cả hai kết quả với giá trị 0,850 s dùng trong mô phỏng. Vì sao phép khớp ngắn hơn lại tốt hơn, dù nó dùng ít số đọc hơn?
:::

::: exercise exr:gof-knee {level=2 kind=context}
Một chiếc cốc mô phỏng thứ hai có hai mode tắt dần với tốc độ khác nhau. @fig:gof-exr-knee cho thấy mức âm của nó theo thời gian và các phần dư của một đường thẳng khớp từ 0 đến 3,0 s: $B = -12{,}03\ \mathrm{dB/s}$, $\chi^2 = 1469$ với $\nu = 29$. (a) Mô tả dạng của các phần dư. Nó nói gì về mô hình? (b) Hai mode bắt đầu với các biên độ theo tỉ lệ 10 trên 1 và có các thời gian tắt dần 0,40 s và 1,50 s. Tìm thời điểm chúng to bằng nhau. (c) Một đường thẳng khớp từ 0 đến 0,8 s cho $B = -21{,}43\ \mathrm{dB/s}$, và một đường khớp từ 2,0 đến 3,0 s cho $B = -7{,}01\ \mathrm{dB/s}$. Tìm $\tau$ từ mỗi đường, và so sánh với hai thời gian tắt dần. Vì sao giá trị thứ hai lệch xa hơn?
:::

::: figure fig:gof-exr-knee {fig=f2-10-exr-knee width=1}
Chiếc cốc mô phỏng có hai mode của @exr:gof-knee. (a) 31 mức âm tính bằng decibel theo thời gian từ 0 đến 3,0 s, cùng đường thẳng khớp. Các điểm giảm dốc cho đến khoảng 1 s rồi giảm chậm hơn, nên chúng cong ra khỏi đường thẳng. (b) Các phần dư chuẩn hóa của đường thẳng theo thời gian: $+14$ ở 0 s, giảm xuống khoảng $-9$ gần 1,2 s và tăng lên $+10$ ở 3,0 s.
:::

::: exercise exr:gof-lab-own {level=3 kind=data}
Làm bài thực hành của @sec:gof-sound-decay-lab với một chiếc cốc của riêng bạn. (a) Cho $u$ từ âm ổn định, mức nền, các số đọc được giữ lại và phép khớp, cùng $\chi^2$, $\nu$, xác suất của một $\chi^2$ lớn hơn và số loạt. (b) Nếu các phần dư cho thấy một sóng, hãy tìm chu kì của nó và tần số phách. Khớp trên một số nguyên chu kì phách. (c) Gõ ba lần. Độ tản của ba giá trị $\tau$ của bạn có tương thích với $u(\tau)$ của mỗi phép khớp không?
:::
