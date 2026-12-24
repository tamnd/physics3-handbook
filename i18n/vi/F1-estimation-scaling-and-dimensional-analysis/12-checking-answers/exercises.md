---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/exercises.md
source_hash: "2475b9b5"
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
Hai lò xo có độ cứng $k_1$ và $k_2$ treo cái này dưới cái kia. Một học sinh tìm được độ cứng của cặp lò xo là $k = k_1 k_2/(k_1 - k_2)$. (a) Kiểm tra công thức khi hai lò xo đổi chỗ cho nhau. (b) Kiểm tra nó với hai lò xo giống nhau. (c) Công thức đúng là $k = k_1 k_2/(k_1 + k_2)$. Kiểm tra nó khi $k_2 \to \infty$, một lò xo không giãn, và với hai lò xo giống nhau.
:::

::: exercise exr:san-incline {level=2 kind=derivation}
Một vật trượt xuống một mặt dốc có góc $\theta$ với hệ số ma sát $\mu$. Gia tốc của nó theo chiều xuống dốc là $a = g(\sin\theta - \mu\cos\theta)$. (a) Kiểm tra công thức tại $\mu = 0$ và tại $\theta = 90°$. (b) Với $\mu = 0.30$, tìm góc tại đó $a = 0$. (c) Với $\mu = 0.30$ và $\theta = 10°$, công thức cho một $a$ âm, một gia tốc hướng lên dốc, cho một vật bắt đầu từ trạng thái nghỉ. Phép kiểm tra dấu cho bạn biết gì về phạm vi công thức đúng?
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
