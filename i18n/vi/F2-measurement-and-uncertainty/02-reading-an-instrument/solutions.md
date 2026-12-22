---
title: Lời giải
source: content/F2-measurement-and-uncertainty/02-reading-an-instrument/solutions.md
source_hash: "36814a08"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ins-ready
1. 23,25(3) mm, hoặc $(23{,}25 \pm 0{,}03)$ mm, trong đó 0,03 mm là độ bất định chuẩn.
2. Cả hai đều có $\sqrt{0{,}3^2 + 0{,}4^2} = 0{,}5$ mm, vì phương sai của các sai số độc lập cộng lại.
3. $\int_{-a}^{a} x^2 \, dx = 2a^3/3$.
4. Một đỉnh phẳng cao $1/(2a)$ từ $-a$ đến $a$, và bằng không ở chỗ khác. Diện tích là $2a \times 1/(2a) = 1$.
5. Một ngày là 86 400 s, nên 1 s mỗi ngày là $1/86\,400 = 1{,}16 \times 10^{-5}$, hay 11,6 ppm.
:::

::: answer chk:ins-resolution
1. Số đọc có nghĩa là một khối lượng giữa 252,5 g và 253,5 g; nửa độ rộng là 0,5 g.
2. Một màn hiển thị cắt bỏ chữ số hiện 21,4 °C cho mọi giá trị từ 21,40 °C đến 21,50 °C. Giá trị đã hiệu chính là 21,45 °C, và nửa độ rộng là 0,05 °C.
3. $3\ \text{mm} \times \tan 10° = 0{,}53$ mm.
:::

::: answer chk:ins-rectangular
1. $a = 0{,}005$ mm, nên $u = 0{,}005/\sqrt{3} = 0{,}0029$ mm.
2. $1{,}5u = 1{,}5a/\sqrt{3} = 0{,}866a$, nên tỉ lệ là 0,866, hay 86,6 phần trăm.
3. Giá trị đúng là $0{,}1/\sqrt{12} = 0{,}029$ °C, nên 0,1 °C lớn quá $\sqrt{12} = 3{,}5$ lần.
:::

::: answer chk:ins-shapes
1. Mỗi số đọc có $a = 0{,}05$ °C. Hiệu, 0,2 °C, có sai số phân bố tam giác với $a_\mathrm{T} = 0{,}1$ °C, nên $u = 0{,}1/\sqrt{6} = 0{,}041$ °C.
2. Hình chữ U với $a = 0{,}5$ V, nên $0{,}5/\sqrt{2} = 0{,}35$ V, giá trị RMS của sóng sin.
3. $u = 0{,}6/2 = 0{,}3$ g. Với một $\pm 0{,}6$ g trơ trọi, hãy lấy một hình chữ nhật: $u = 0{,}6/\sqrt{3} = 0{,}35$ g.
:::

::: answer chk:ins-calibration
1. Số hiệu chính là $C = +0{,}012$ g, nên khối lượng đã hiệu chính là $199{,}993 + 0{,}012 = 200{,}005$ g, và $u(C) = 0{,}004/2 = 0{,}002$ g.
2. Nó giới hạn mọi dụng cụ của cấp đó; sai số của dụng cụ của bạn có thể mang dấu nào cũng được, nên không có gì đã biết để loại bỏ.
3. $L = 5$ m, nên sai số cho phép lớn nhất là $\pm(0{,}3 + 0{,}2 \times 5) = \pm 1{,}3$ mm, và $u = 1{,}3/\sqrt{3} = 0{,}75$ mm.
:::

::: answer chk:ins-clock-sampling
1. $u(T) = 20\ \text{ms}/(10\sqrt{6}) = 0{,}82$ ms.
2. Có: $1{,}6\ \text{s} \times 50\ \text{Hz} = 80$, nên $T = 80\,\Delta t$. Điều kiện thứ hai bị vi phạm. Mọi đỉnh đều rơi vào cùng một chỗ giữa các mẫu, nên sai số của mọi thời điểm đỉnh đều bằng nhau và hình tam giác không áp dụng được.
3. $0{,}81\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 23$ μs.
:::

## Độ phân giải

::: answer exr:ins-predict-check
(a) 0,29 mm, 0,029 °C, 0,0029 s. (b) Một số hiệu chính $+0{,}005$ s. (c) Không: thời gian phản ứng, gần 0,1 s.
:::

::: solution exr:ins-predict-check
(a) Thước: $\delta x = 1$ mm, $a = 0{,}5$ mm, $u = 0{,}29$ mm. Nhiệt kế: $\delta x = 0{,}1$ °C, $a = 0{,}05$ °C, $u = 0{,}029$ °C. Đồng hồ bấm giờ: $\delta x = 0{,}01$ s, $a = 0{,}005$ s, $u = 0{,}0029$ s. (b) Nửa độ rộng và $u$ giữ nguyên, và số đọc nhận số hiệu chính $+0{,}005$ s, thành 9,875 s (@ex:ins-stopwatch). (c) Không. Thời gian phản ứng của bàn tay bấm bắt đầu và dừng đồng hồ, gần 0,1 s, gấp khoảng 35 lần độ bất định chuẩn từ độ phân giải.
:::

::: answer exr:ins-voltmeter
(a) 0,058 V. (b) 0,012 V. (c) 0,087 V; tổng hợp 0,104 V và 0,087 V.
:::

::: solution exr:ins-voltmeter
(a) 6,4 V, với $a = 0{,}1$ V và $u = 0{,}058$ V. (b) 6,44 V, với $a = 0{,}02$ V và $u = 0{,}012$ V. (c) Biên là $0{,}015 \times 10\ \text{V} = 0{,}15$ V, nên $u = 0{,}15/\sqrt{3} = 0{,}087$ V. Tổng hợp với (a), $\sqrt{0{,}087^2 + 0{,}058^2} = 0{,}104$ V; với (b), 0,087 V. Việc đọc cẩn thận giảm $u$ đi 16 phần trăm; độ chính xác của đồng hồ đo chiếm ưu thế.
:::

## Các dạng phân bố

::: answer exr:ins-same-readings
(a) Không. (c) 0,0029 mm, và sự hiệu chuẩn của thước cặp.
:::

::: solution exr:ins-same-readings
(a) Không. Độ tản nhỏ hơn bước của màn hiển thị, nên mọi số đọc đều rơi vào một khoảng. (b) Độ phân giải che mất độ tản. (c) Từ độ phân giải, $u = 0{,}005/\sqrt{3} = 0{,}0029$ mm. Bảng ngân sách cũng cần sự hiệu chuẩn của thước cặp: sai số chỉ thị của nó ở 23 mm, từ một giấy chứng nhận hoặc một phép kiểm tra với một căn mẫu.
:::

::: answer exr:ins-thermostat
(a) 1,15 K. (b) 1,41 K. (c) Gần 2 K.
:::

::: solution exr:ins-thermostat
Nửa độ rộng là $a = 2$ K trong mỗi trường hợp. (a) Các đoạn tăng và giảm thẳng dành thời gian bằng nhau ở mỗi nhiệt độ, nên phân bố là hình chữ nhật: $u = 2/\sqrt{3} = 1{,}15$ K. (b) Một sóng sin cho hình chữ U: $u = 2/\sqrt{2} = 1{,}41$ K. (c) Hai gai nhọn gần các giới hạn: $u$ tiến tới $a = 2$ K. Một dao động dành nhiều thời gian hơn gần các giới hạn đặt nhiều số đọc hơn ở xa tâm.
:::

## Hiệu chuẩn

::: answer exr:ins-cert-95
19,95(6) °C.
:::

::: solution exr:ins-cert-95
Nhiệt độ đã hiệu chính là $19{,}8 + 0{,}15 = 19{,}95$ °C. Giấy chứng nhận nêu một phân bố chuẩn và 95 phần trăm, nên $k = 1{,}96$ và $u(C) = 0{,}10/1{,}96 = 0{,}0510$ °C. Số đọc có $u(r) = 0{,}05/\sqrt{3} = 0{,}0289$ °C. Theo @eq:ins-corrected, $u = \sqrt{0{,}0510^2 + 0{,}0289^2} = 0{,}0586$ °C, nên kết quả là 19,95(6) °C. Các điều kiện: sai số đọc và sai số hiệu chuẩn độc lập, một số hiệu chính tìm được ở 20 °C vẫn đúng ở 19,8 °C, và không có thay đổi nào kể từ khi hiệu chuẩn.
:::

::: answer exr:ins-tape
(a) $\pm 0{,}9$ mm. (b) 0,59 mm. (c) 0,37 mm.
:::

::: solution exr:ins-tape
(a) $L$ = 2,346 m được làm tròn lên 3 m, nên sai số cho phép lớn nhất là $\pm(0{,}3 + 0{,}2 \times 3) = \pm 0{,}9$ mm. (b) Cấp chính xác cho $u = 0{,}9/\sqrt{3} = 0{,}520$ mm, và số đọc cho $0{,}5/\sqrt{3} = 0{,}289$ mm, nên $u = \sqrt{0{,}520^2 + 0{,}289^2} = 0{,}59$ mm. (c) Cấp I: $\pm(0{,}1 + 0{,}1 \times 3) = \pm 0{,}4$ mm, $u = 0{,}231$ mm, và cùng với số đọc $u = 0{,}37$ mm. Lúc này số đọc là thành phần lớn hơn.
:::

::: answer exr:ins-multimeter
(a) 0,0257 V. (b) 0,0148 V. (c) Không có gì thấy được.
:::

::: solution exr:ins-multimeter
(a) $0{,}005 \times 4{,}732 + 2 \times 0{,}001 = 0{,}0257$ V. (b) Thông số là một biên trơ trọi cho mọi đồng hồ của mẫu đó, nên hãy lấy một hình chữ nhật: $u = 0{,}0257/\sqrt{3} = 0{,}0148$ V, và kết quả là 4,732(15) V. (c) Độ phân giải cho $0{,}0005/\sqrt{3} = 0{,}000\,29$ V, và $\sqrt{0{,}014\,81^2 + 0{,}000\,29^2}$ khác 0,014 81 V có 0,02 phần trăm: không đáng kể.
:::

::: answer exr:ins-ruler-correction
(a) 4,1. (b) 200,77(28) mm. (c) Nó nằm ngoài khoảng đã kiểm tra.
:::

::: solution exr:ins-ruler-correction
(a) $3{,}818/0{,}939 = 4{,}1$ độ bất định chuẩn, nên độ dốc khác không trong phạm vi độ bất định của nó. (b) $\ell = 200{,}0/(1 - 0{,}003\,818) = 200{,}77$ mm. Số hiệu chính có $u = 200{,}0 \times 0{,}000\,939 = 0{,}188$ mm. Số đọc là hiệu của hai số đọc với $a = 0{,}25$ mm, nên $u = 0{,}5/\sqrt{6} = 0{,}204$ mm. Gộp lại, $u(\ell) = \sqrt{0{,}188^2 + 0{,}204^2} = 0{,}28$ mm, và $\ell$ = 200,77(28) mm. (c) Phép kiểm tra chạy từ 23 mm đến 149 mm, và 200 mm nằm ngoài. Số liệu không cho thấy tỉ lệ vẫn đúng quá điểm kiểm tra cuối cùng.
:::

## Thời gian từ một chiếc điện thoại

::: answer exr:ins-pendulum-timing
(a) 0,408 ms và 0,058 ms. (b) 0,412 ms, $2{,}1 \times 10^{-4}$. (c) Có: $4{,}1 \times 10^{-4}$ trên $g$.
:::

::: solution exr:ins-pendulum-timing
(a) Lấy mẫu: $u = 20\ \text{ms}/(20\sqrt{6}) = 0{,}408$ ms. Đồng hồ: $2{,}006\ \text{s} \times 5 \times 10^{-5}/\sqrt{3} = 0{,}058$ ms. (b) $u(T) = \sqrt{0{,}408^2 + 0{,}058^2} = 0{,}412$ ms, và $u(T)/T = 2{,}1 \times 10^{-4}$. (c) Phép đo thời gian cho $2 \times 2{,}1 \times 10^{-4} = 4{,}1 \times 10^{-4}$ trên $g$, chưa bằng một nửa mục tiêu $1 \times 10^{-3}$. Nó đủ tốt, nếu chiều dài cũng được đo tốt như vậy (Chương 5).
:::

::: answer exr:ins-noise-data
(a) Khoảng 0,20 mg/√Hz từ 50 Hz trở lên. (b) Các hàng ở 12,5 Hz và 25 Hz. (c) 1,23.
:::

::: solution exr:ins-noise-data
(a) Từ 12,5 Hz trở lên: 0,222; 0,189; 0,200; 0,204; 0,201; 0,196; 0,200 và 0,199 mg/√Hz, cho các tần số cắt của trục $x$ và $y$. Từ 50 Hz trở lên, các giá trị nằm trong 2 phần trăm quanh 0,200 mg/√Hz, nên nhiễu đúng là tăng theo căn bậc hai của tần số cắt. (b) Một giá trị in đến 0,1 mg có thể lệch tới 0,05 mg. Trên 0,5 mg và 0,6 mg, ở 12,5 Hz và 25 Hz, đó là tới 10 phần trăm và 8 phần trăm. Điều này giải thích vì sao hai hàng đó lệch nhiều nhất. (c) $(0{,}200/0{,}18)^2 = 1{,}23$. Các bộ lọc thực cho qua một ít nhiễu trên tần số cắt của chúng, nên một băng thông nhiễu gấp 1,23 lần tần số cắt là hợp lí.
:::

::: answer exr:ins-lab-compare
(a) 0,8155(41) s. (b) Có: tỉ số là 1,1. (c) Khoảng 200 chu kì.
:::

::: solution exr:ins-lab-compare
Với kết quả mô phỏng: (a) $T = 16{,}31/20 = 0{,}8155$ s. Hiệu của hai sai số bấm nút có phân bố tam giác với $a_\mathrm{T} = 0{,}2$ s, nên thời gian 20 chu kì có $u = 0{,}2/\sqrt{6} = 0{,}0816$ s, và $u(T) = 4{,}08$ ms: $T$ = 0,8155(41) s. (b) Hiệu là 4,5 ms, với $u = \sqrt{4{,}08^2 + 0{,}41^2} = 4{,}10$ ms. Tỉ số là 1,1, dưới 2, nên các kết quả tương thích. (c) Đồng hồ bấm giờ cho $u(T) = 81{,}6\ \text{ms}/N$, bằng 0,41 ms khi $N = 200$ chu kì, gần ba phút dao động.
:::
