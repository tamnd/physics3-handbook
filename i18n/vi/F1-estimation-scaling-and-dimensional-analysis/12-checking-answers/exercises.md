---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/exercises.md
source_hash: "cef95e8e"
translator: agent:f1
reviewed_by: ""
---

## Phép kiểm tra đơn vị

::: exercise exr:san-impulse-file {level=1 kind=computation}
Một tệp chứa xung lượng của ba lần đốt một động cơ đẩy: 0,20, 0,35 và 0,90. Tệp không nói gì về đơn vị. (a) Viết ba xung lượng theo niutơn giây nếu các con số là pound-lực giây. (b) Một chương trình đọc chúng theo niutơn giây. Nó đánh giá thấp tổng của ba xung lượng bao nhiêu? (c) Viết một dòng mà tệp lẽ ra có thể chứa để ngăn lỗi này.
:::

::: exercise exr:san-gimli-litres {level=1 kind=computation}
Nhiên liệu của chiếc Boeing 767 trong @ex:san-gimli có khoảng 0,80 kg trong mỗi lít. (a) Với hệ số này, hãy tìm số lít mà tổ bay phải đổ thêm vào 7682 L trong các bình để có 22 300 kg. (b) Số này lớn gấp bao nhiêu lần 4916 L đã được đổ thêm? (c) Viết phép tính của (a) với đơn vị trong mỗi dòng, và chỉ ra chỗ mà phép kiểm tra đơn vị đã có thể dừng phép tính của tổ bay.
:::

::: exercise exr:san-dose {level=2 kind=context}
Một loại thuốc được cho với liều 5 mg cho mỗi kilôgam khối lượng của một đứa trẻ. Một đứa trẻ nặng 44 lb, và một y tá viết liều là $5 \times 44 = 220$ mg. (a) Cho mỗi con số đơn vị của nó và tìm lỗi. (b) Tìm liều đúng, với $1\ \mathrm{lb} = \qty{0.4536}{kg}$. (c) Thói quen nào trong ba thói quen của @sec:san-units đã có thể ngăn lỗi này?
:::

## Trường hợp giới hạn, tính đối xứng và dấu

::: exercise exr:san-springs {level=1 kind=derivation}
Hai lò xo có độ cứng $k_1$ và $k_2$ treo cái này dưới cái kia, như trong @fig:san-exr-springs. Một học sinh tìm được độ cứng của cặp lò xo là $k = k_1 k_2/(k_1 - k_2)$. (a) Kiểm tra công thức khi hai lò xo đổi chỗ cho nhau. (b) Kiểm tra nó với hai lò xo giống nhau. (c) Công thức đúng là $k = k_1 k_2/(k_1 + k_2)$. Kiểm tra nó khi $k_2 \to \infty$, một lò xo không giãn, và với hai lò xo giống nhau.
:::

::: figure fig:san-exr-springs {fig=f1-12-exr-springs width=0.5}
Hai lò xo có độ cứng $k_1$ và $k_2$ treo cái này dưới cái kia, và một lò xo có độ cứng $k$ giãn bằng cả cặp dưới cùng một vật, cho @exr:san-springs.
:::

::: exercise exr:san-incline {level=2 kind=derivation}
Một vật trượt xuống một mặt dốc có góc $\theta$ với hệ số ma sát $\mu$. @fig:san-exr-incline cho thấy các lực tác dụng lên nó. Gia tốc của nó theo chiều xuống dốc là $a = g(\sin\theta - \mu\cos\theta)$. (a) Kiểm tra công thức tại $\mu = 0$ và tại $\theta = 90°$. (b) Với $\mu = 0.30$, tìm góc tại đó $a = 0$. (c) Với $\mu = 0.30$ và $\theta = 10°$, công thức cho một $a$ âm, một gia tốc hướng lên dốc, cho một vật bắt đầu từ trạng thái nghỉ. Phép kiểm tra dấu cho bạn biết gì về phạm vi công thức đúng?
:::

::: figure fig:san-exr-incline {fig=f1-12-exr-incline width=0.8}
Các lực tác dụng lên một vật trượt xuống một mặt dốc có góc $\theta$, cho @exr:san-incline: trọng lượng $mg$ của nó, phản lực pháp tuyến $N$, và lực ma sát $\mu N$ hướng lên dốc, ngược với vận tốc $v$. Các lực được vẽ theo tỉ lệ với $\theta = 30°$ và $\mu = 0.30$.
:::

::: exercise exr:san-pendulum {level=2 kind=data}
@fig:san-exr-pendulum cho chu kì $T$ của một con lắc, theo đơn vị $T_0 = 2\pi\sqrt{L/g}$, theo biên độ $\theta_0$, tính từ định luật chính xác. Ba công thức được vẽ cùng với nó: $1 + \theta_0^{2}/16$, $1 - \theta_0^{2}/16$ và $1/\sqrt{\cos(\theta_0/2)}$. (a) Kiểm tra mỗi công thức khi $\theta_0 \to 0$. (b) Kiểm tra dấu của độ thay đổi của mỗi công thức khi dao động lớn hơn. (c) Một con lắc thả từ vị trí lộn ngược, tại $\theta_0 = 180°$, giữ thăng bằng và không bao giờ dao động. Công thức nào qua được giới hạn này? (d) Đọc từ hình xem mỗi công thức qua được (b) nằm trong phạm vi 1 % của chu kì chính xác cho tới biên độ nào.
:::

::: figure fig:san-exr-pendulum {fig=f1-12-exr-pendulum width=0.8}
Chu kì của một con lắc theo đơn vị $T_0 = 2\pi\sqrt{L/g}$ theo biên độ, cho @exr:san-pendulum. Các điểm là chu kì chính xác. Các đường cong là ba công thức, và các đường nhạt đánh dấu các giới hạn ở 0° và 180°.
:::

::: exercise exr:san-drag {level=3 kind=derivation}
Một quả bóng rơi từ trạng thái nghỉ trong không khí, với lực cản tỉ lệ với $v^{2}$. Tốc độ của nó tiến tới tốc độ giới hạn $v_\mathrm{t}$, và theo định luật thứ hai của Newton $\mathrm{d}v/\mathrm{d}t = g(1 - v^{2}/v_\mathrm{t}^{2})$. Hai học sinh cho tốc độ là $v = v_\mathrm{t}\tanh(gt/v_\mathrm{t})$ và $v = v_\mathrm{t}(1 - \mathrm{e}^{-gt/v_\mathrm{t}})$, vẽ trong @fig:san-exr-drag. (a) Kiểm tra cả hai công thức khi $t \to 0$, lúc quả bóng rơi tự do, và khi $t \to \infty$. (b) Tại thời điểm $v = v_\mathrm{t}/2$, tìm gia tốc mà định luật Newton đòi hỏi, và gia tốc mà mỗi công thức cho. (c) Công thức nào đúng? Công thức kia đúng với định luật cản nào?
:::

::: figure fig:san-exr-drag {fig=f1-12-exr-drag width=0.8}
Hai công thức của tốc độ của một quả bóng rơi từ trạng thái nghỉ trong không khí, theo đơn vị tốc độ giới hạn $v_\mathrm{t}$, theo $gt/v_\mathrm{t}$, cho @exr:san-drag. Cả hai bắt đầu với độ dốc của rơi tự do, đường chấm chấm, và cả hai tiến tới $v_\mathrm{t}$.
:::

## Độ lớn có đúng không?

::: exercise exr:san-estimate-first {level=1 kind=estimation}
Một học sinh cho ba kết quả. Không khí trong một phòng học 10 m nhân 8 m nhân 3 m có khối lượng 288 kg. Một bồn tắm đầy chứa 1500 kg nước. Một ấm đun 1 L nước từ 20 °C lên 100 °C trong 3 phút có công suất 1,9 kW. (a) Ước lượng nhẩm mỗi kết quả, trước mọi phép tính. (b) Kết quả nào sai, và sai một hệ số bao nhiêu?
:::

::: exercise exr:san-opera-numbers {level=2 kind=computation}
Dùng đường cơ sở $L = \qty{730534.61}{m}$ của OPERA. (a) Tìm $(v - c)/c$ mà riêng một độ lệch thời gian 73,2 ns sẽ cho. (b) Tìm $(v - c)/c$ từ độ lệch đã sửa 6,5 ns, và so sánh nó với $2.7 \times 10^{-6}$ của bài báo. (c) Độ lệch đã sửa có các độ bất định 7,4 ns và 8,3 ns. Gộp chúng lại bằng căn của tổng các bình phương. Độ lệch có phù hợp với không không?
:::

::: exercise exr:san-far-sources {level=1 kind=computation}
Giả sử neutrino nhanh hơn ánh sáng một phần $2.48 \times 10^{-5}$, như OPERA tuyên bố lúc đầu. (a) Neutrino từ Mặt Trời sẽ tới trước ánh sáng của nó bao lâu, biết ánh sáng mất 500 s? (b) Neutrino của một siêu tân tinh cách 10 000 năm ánh sáng trong thiên hà của chúng ta sẽ tới trước ánh sáng của nó bao lâu? (c) Với nguồn nào trong hai nguồn, các máy dò trên Trái Đất có thể thử tuyên bố đó, và vì sao?
:::

::: exercise exr:san-neutrino-mass {level=3 kind=estimation}
Một neutrino có khối lượng $m$ và năng lượng $E \gg mc^{2}$ đi chậm hơn ánh sáng một chút, với $(c - v)/c \approx m^{2}c^{4}/(2E^{2})$. 11 neutrino của Kamiokande II từ SN 1987A có năng lượng từ 7,5 đến 36 MeV và tới trong vòng 13 s [@hirata1987]. (a) Tìm hiệu thời điểm tới của một neutrino 7,5 MeV và một neutrino 36 MeV sau 162 000 năm, dưới dạng một công thức theo $mc^{2}$. (b) Giả sử chúng rời ngôi sao cùng lúc, và toàn bộ độ trải 13 s là do khối lượng. Tìm $mc^{2}$ lớn nhất theo electronvôn. (c) Vì sao đáp số của (b) là một cận trên chứ không phải một phép đo?
:::

::: exercise exr:san-rounding {level=1 kind=computation}
Một học sinh tìm xem một neutrino có $(v - c)/c = 2.48 \times 10^{-5}$ tới sớm hơn ánh sáng bao lâu trên đường cơ sở của OPERA, $L = \qty{730534.61}{m}$. Cô tính thời gian của ánh sáng, $t_c = L/c$, và thời gian của neutrino, $L/v$, mỗi số tới năm chữ số theo mili giây, rồi trừ chúng cho nhau. (a) Cô tìm được hiệu bằng bao nhiêu? (b) Tìm hiệu thật từ $\epsilon t_c$. (c) Mỗi thời gian phải có bao nhiêu chữ số để cho hiệu tới ba chữ số? (d) Vì sao công thức $\epsilon t_c$ chỉ cần ba chữ số?
:::

::: exercise exr:san-two-methods {level=1 kind=context}
Một học sinh tìm thời gian ánh sáng đi qua 730 535 m của OPERA là $L/c$. Cô lấy $c = 3.00 \times 10^{5}$ từ một bảng và được 2,44 s. Để kiểm tra, cô nhập cùng những số đó vào một bảng tính, và nó cũng cho 2,44 s. (a) Bảng cho $c$ theo kilômét trên giây. Tìm thời gian đúng. (b) Vì sao hai cách cho cùng kết quả? (c) Phép kiểm tra nào của chương này bắt được lỗi, và bằng cách nào?
:::

## Thí nghiệm: neutrino nhanh đến đâu?

::: exercise exr:san-lab-clock {level=1 kind=data}
Kamiokande II cho thời điểm của sự kiện đầu tiên của nó là 7:35:35 UT, trong vòng một phút [@hirata1987], và IMB cho 7:35:41,37 UT. (a) Theo hai đồng hồ, hai sự kiện đầu tiên cách nhau bao lâu? Điều này có phù hợp với một loạt neutrino duy nhất không? (b) Tìm $\Delta t$ tới những tấm ảnh lúc 10:37:55 UT và cận của @eq:san-lab-light với thời điểm của Kamiokande II. Mối nghi ngờ một phút có làm thay đổi cận không? (c) Một phút đó sẽ quan trọng cho việc gì?
:::

::: exercise exr:san-lab-order {level=2 kind=data}
Dùng 11 sự kiện của Kamiokande II không kể nền trong bộ dữ liệu `sn1987a-neutrinos`. (a) Chia chúng thành ba nhóm theo thời điểm: trước 1 s, từ 1 s tới 2 s, và sau 9 s. Tìm năng lượng trung bình của mỗi nhóm. (b) Giả sử $(v - c)/c$ tăng theo năng lượng. Những sự kiện nào sẽ tới trước? Dữ liệu có cho thấy điều này không? (c) Một neutrino có khối lượng thì chậm hơn ở năng lượng thấp (@exr:san-neutrino-mass). Các sự kiện muộn có năng lượng thấp có phải là bằng chứng của một khối lượng không?
:::

::: exercise exr:san-lab-square {level=2 kind=data}
Giả sử $\epsilon = (v - c)/c$ tăng theo bình phương của năng lượng, $\epsilon = 2.48 \times 10^{-5}\,(E/\qty{17}{GeV})^{2}$, để nó khớp với OPERA ở 17 GeV. (a) Tìm $\epsilon$ ở 7,5 MeV và ở 35,4 MeV. (b) Sau thời gian $T = \qty{5.10e12}{s}$, hai neutrino này sẽ tới cách nhau bao lâu? (c) Định luật này có qua được cận từ ánh sáng không, và cận từ độ trải thì sao? @fig:san-exr-square cho thấy thời gian đi trước ánh sáng với định luật này và với $\epsilon$ tỉ lệ với $E$.
:::

::: figure fig:san-exr-square {fig=f1-12-exr-square width=0.8}
Thời gian mà một neutrino của SN 1987A sẽ tới trước ánh sáng, theo năng lượng của nó, cho @exr:san-lab-square. Ở đây $(v - c)/c$ bằng $2.48 \times 10^{-5}$ ở 17 GeV và tăng tỉ lệ với $E$, đường liền, hoặc với $E^{2}$, đường đứt nét. Các đường xám đánh dấu năng lượng thấp nhất và cao nhất của Kamiokande II, và đường chấm chấm là 3,04 h từ neutrino đầu tiên tới những tấm ảnh.
:::
