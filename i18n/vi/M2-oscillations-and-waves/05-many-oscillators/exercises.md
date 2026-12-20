---
title: Bài tập
source: content/M2-oscillations-and-waves/05-many-oscillators/exercises.md
source_hash: "bb906338"
translator: agent:e1ch02
reviewed_by: ""
---

Lấy $g = \const{g}$. Các lò xo tuân theo định luật Hooke, các sợi dây không có khối lượng, và không có ma sát trừ khi bài toán nói khác. Hai đầu của một chuỗi cố định trừ khi bài toán nói khác. Cho mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Các mode của một chuỗi

::: exercise exr:chn-two-check {level=1 kind=computation}
Hai vật \qty{0.20}{kg} được nối với nhau và với hai bức tường bằng ba lò xo \qty{20}{N/m}. (a) Tìm $f_1$ và $f_2$ bằng @eq:chn-omega-n với $N = 2$. (b) Tìm lại chúng bằng @eq:cpl-mode-1 và @eq:cpl-mode-2, rồi so sánh.
:::

::: exercise exr:chn-four {level=2 kind=derivation}
Một chuỗi có bốn vật. (a) Viết ma trận độ cứng của nó. (b) Viết dạng của mode 2 bằng @eq:chn-sine-shape với ba chữ số, và dùng ma trận để chứng tỏ rằng nó là một vectơ riêng. Tìm trị riêng của nó. (c) Tìm cả bốn giá trị $\omega_n/\omega_0$, và so sánh hai trong số đó với tỉ lệ vàng $(1 + \sqrt5)/2$.
:::

::: exercise exr:chn-tension {level=1 kind=computation}
Sợi dây của @ex:chn-ten-nuts có mode thấp nhất tại \qty{6.41}{Hz}. (a) Phải căng nó đến lực căng nào để đưa mode thấp nhất lên \qty{10.0}{Hz}? (b) Tỉ số $f_{10}/f_1$ có thay đổi không? Giải thích bằng @eq:chn-omega-n.
:::

::: exercise exr:chn-shape-read {level=1 kind=data}
@fig:chn-exr-shape là ảnh chụp bảy hạt trên một sợi dây, tại thời điểm dao động lớn nhất của một mode. (a) Đó là mode nào? (b) Tìm $\omega/\omega_0$. (c) Các hạt có khối lượng \qty{5.0}{g}, và chúng cách nhau \qty{10}{cm} trên một sợi dây có lực căng \qty{5.0}{N}. Tìm tần số của mode tính bằng hertz.
:::

::: figure fig:chn-exr-shape {fig=m2-05-exr-shape width=0.8}
Bảy hạt trên một sợi dây giữa hai cột, tại dao động lớn nhất của một mode (@exr:chn-shape-read). Các đường lưới cách nhau \qty{1}{cm}.
:::

::: exercise exr:chn-spectrum {level=2 kind=data}
Một học sinh buộc sáu đai ốc \qty{8.0}{g} lên một sợi dây, cách nhau \qty{12}{cm}. Học sinh đó dùng điện thoại tìm tần số của sáu mode: 4,6; 8,9; 12,7; 16,2; 18,4 và \qty{20.1}{Hz}, mỗi giá trị với sai số $\pm\qty{0.2}{Hz}$ (@fig:chn-exr-spectrum). (a) Chứng tỏ rằng dữ liệu không theo $f_n = nf_1$. (b) Vẽ $f_n$ theo $\sin(n\pi/14)$, và tìm $\omega_0$ từ hệ số góc của một đường thẳng đi qua gốc. (c) Tìm lực căng của sợi dây.
:::

::: figure fig:chn-exr-spectrum {fig=m2-05-exr-spectrum width=0.75}
Sáu tần số đo được của @exr:chn-spectrum theo số thứ tự mode, với các thanh sai số.
:::

::: exercise exr:chn-heavy-middle {level=2 kind=derivation}
Ba hạt nằm cách nhau $a$ trên một sợi dây có lực căng $F_\mathrm{T}$ giữa hai cái cột. Hai hạt ngoài có khối lượng $m$, và hạt giữa có khối lượng $2m$ (@fig:chn-exr-heavy-middle). Gọi $\kappa = F_\mathrm{T}/a$ và $\omega_0 = \sqrt{\kappa/m}$. (a) Chứng tỏ rằng dao động của hạt 1 và hạt 3 ngược pha, với hạt 2 đứng yên, là một mode, và tìm tần số của nó. (b) Dùng tính đối xứng gương của @sec:chn-symmetry để tìm hai mode còn lại và tần số của chúng. (c) So sánh ba tần số với ba tần số của ba hạt bằng nhau có khối lượng $m$. Giải thích vì sao một trong số chúng không thay đổi.
:::

::: figure fig:chn-exr-heavy-middle {fig=m2-05-exr-heavy-middle width=0.75}
Ba hạt trên một sợi dây giữa hai cái cột, cách nhau $a$ (@exr:chn-heavy-middle). Hạt giữa có khối lượng gấp đôi hai hạt ngoài.
:::

## Hệ thức tán sắc

::: exercise exr:chn-metal {level=1 kind=estimation}
Âm thanh truyền dọc một thanh kim loại với tốc độ khoảng \qty{4}{km/s}, và các nguyên tử cách nhau khoảng \qty{0.25}{nm}. Coi một hàng nguyên tử là một chuỗi, và ước lượng tần số cao nhất của âm thanh trong kim loại. So sánh nó với tần số cao nhất mà bạn có thể nghe thấy.
:::

::: exercise exr:chn-alias {level=1 kind=computation}
Các hạt nằm cách nhau \qty{5.0}{cm} trên một sợi dây với $\omega_0 = \qty{50}{rad/s}$. Một hình vẽ cho thấy một sóng sin có bước sóng \qty{6.0}{cm} đi qua các hạt. (a) Tìm bước sóng dài hơn \qty{10}{cm} cho cùng các độ dịch chuyển tại các hạt. (b) Tìm tần số góc của chuyển động này.
:::

::: exercise exr:chn-evanescent {level=3 kind=derivation}
Đầu của một chuỗi dài được lắc với $\omega = 2.1\,\omega_0$, hơi cao hơn tần số cắt. (a) Tìm tỉ số $r$ của biên độ dao động của hai vật kề nhau. (b) Cách đầu bao nhiêu vật thì biên độ giảm xuống \qty{1}{\%} biên độ của đầu? (c) Chứng tỏ rằng $r$ tiến tới 1 khi $\omega$ tiến tới tần số cắt từ phía trên, và giải thích điều gì xảy ra với một nguồn kích thích hơi cao hơn tần số cắt.
:::

::: exercise exr:chn-dispersion-read {level=2 kind=data}
Một phòng thí nghiệm giảng dạy có mười một xe trượt trên một đệm không khí, cách nhau \qty{0.20}{m}, nối với nhau bằng mười hai lò xo giống nhau. Hai lò xo ở hai đầu được gắn vào hai đầu của đệm, cách nhau $L = \qty{2.40}{m}$. @fig:chn-exr-dispersion-read cho thấy các tần số góc đo được của mười một mode theo $k_n = n\pi/L$. (a) Tìm tốc độ $v$ của các sóng dài từ hai điểm đầu tiên. (b) Tìm $\omega_0$ từ $v$ và @eq:chn-long-wave. Dự đoán tần số cắt và số sóng tại đó. (c) Tìm $\omega_6$ từ @eq:chn-dispersion, và so sánh nó với đồ thị.
:::

::: figure fig:chn-exr-dispersion-read {fig=m2-05-exr-dispersion-read width=0.75}
Các tần số góc của mười một mode của một chuỗi xe trượt theo số sóng, với thanh sai số của chúng (@exr:chn-dispersion-read).
:::

::: exercise exr:chn-pendulum-row {level=2 kind=context}
Một máy tạo sóng trong một bảo tàng là một hàng mười con lắc dài \qty{0.50}{m} với các quả nặng \qty{0.10}{kg}, nối với nhau bằng các lò xo yếu \qty{0.50}{N/m}. Hai quả nặng ở hai đầu được nối bằng các lò xo giống thế với hai cột cố định. (a) Chứng tỏ rằng mỗi quả nặng tuân theo @eq:chn-chain với lực thêm $-(mg/\ell)\,y_j$, trong đó $\ell$ là chiều dài. (b) Chứng tỏ rằng các dạng sin vẫn là các mode, với $\omega_n^2 = g/\ell + \omega_n'^2$, trong đó $\omega_n'$ là tần số của @eq:chn-omega-n. (c) Tìm khoảng tần số của các sóng của máy, tính bằng hertz. Điều gì xảy ra nếu bạn lắc một đầu với tần số \qty{0.5}{Hz}?
:::

## Tổng các mode

::: exercise exr:chn-struck {level=2 kind=computation}
Một chuỗi bốn vật nặng đứng yên ở vị trí cân bằng thì vật 1 bị đánh và bắt đầu chuyển động với vận tốc $v_0$. (a) Tìm $\dot q_n(0)$ cho mỗi mode. (b) Tìm phần năng lượng trong mỗi mode. Những mode nào có phần bằng nhau, và vì sao?
:::

::: exercise exr:chn-energy-read {level=2 kind=data}
Một chuỗi bảy vật nặng bắt đầu từ trạng thái nghỉ với một vật bị kéo lệch và các vật khác ở vị trí không. @fig:chn-exr-energy cho thấy phần năng lượng trong mỗi mode. (a) Mode 4 không có năng lượng. Những vật nào có thể đã bị kéo lệch? (b) Dùng các phần năng lượng khác để chọn giữa các vật đó. Các phần năng lượng có phân biệt được hai vật đối xứng gương với nhau không?
:::

::: figure fig:chn-exr-energy {fig=m2-05-exr-energy width=0.75}
Phần năng lượng trong mỗi mode của bảy mode của một chuỗi, sau khi bắt đầu với một vật bị kéo lệch (@exr:chn-energy-read).
:::

::: exercise exr:chn-ring-four {level=2 kind=derivation}
Bốn vật giống nhau trên một đường ray tròn được nối thành một vòng bằng bốn lò xo. (a) Tìm các số sóng được phép và bốn tần số từ @eq:chn-dispersion. (b) Vẽ dạng của mỗi mode bằng các mũi tên trên vòng. (c) Kiểm tra tần số cao nhất bằng định luật Newton cho một vật.
:::

::: exercise exr:chn-building {level=3 kind=context}
Một tòa nhà cao lắc lư như một chuỗi các tầng. Mô hình hóa một tòa nhà mười tầng thành mười vật nặng \qty{1.0e6}{kg} nối với nhau bằng các lò xo \qty{2.0e9}{N/m}, với lò xo thấp nhất gắn vào mặt đất và tầng trên cùng tự do. (a) Viết phương trình của tầng trên cùng, và chứng tỏ rằng một đầu tự do tương đương với $y_{N+1} = y_N$. (b) Chứng tỏ rằng các dạng sin khớp khi $\theta = (2n - 1)\pi/(2N + 1)$, và tìm $\omega_n$. (c) Tìm tần số của mode thấp nhất, và so sánh nó với quy tắc của các kĩ sư, khoảng $10/N$ hertz cho $N$ tầng.
:::

## Bài thực hành

::: exercise exr:chn-ringdown {level=1 kind=data}
Một học sinh quay phim dao động tự do của mode 2 của bốn hạt trên một sợi dây, như trong bài thực hành ở @sec:chn-beaded-string. Các hạt có khối lượng \qty{15}{g} và nằm cách nhau \qty{15}{cm}. @fig:chn-exr-ringdown cho thấy đường đi của hạt 1. (a) Tìm $f_2$ từ hai cực đại được đánh dấu, cách nhau 10 dao động. (b) Tìm $\omega_0$ bằng @eq:chn-omega-n với $N = 4$. (c) Tìm lực căng của sợi dây.
:::

::: figure fig:chn-exr-ringdown {fig=m2-05-exr-ringdown width=1}
Đường đi của hạt 1 trong dao động tự do của mode 2 của bốn hạt (@exr:chn-ringdown). Hai cực đại được đánh dấu cách nhau 10 dao động.
:::

::: exercise exr:chn-hand-drive {level=3 kind=context}
Giả sử tay bạn không thể kích thích sợi dây của @sec:chn-beaded-string nhanh hơn \qty{5.0}{Hz}, nên mode 5, ở \qty{7.5}{Hz}, nằm ngoài tầm. (a) Bạn phải giảm lực căng của sợi dây tới bao nhiêu để $f_5 = \qty{5.0}{Hz}$? (b) Tìm góc $mg/F_\mathrm{T}$ và độ võng của hạt giữa ở lực căng này bằng @eq:chn-lab-sag. Mô hình chuỗi còn đúng không? (c) Chứng tỏ rằng $mg/F_\mathrm{T} = g/(a\omega_0^2)$. Dùng nó để thiết kế một chuỗi gồm chính năm hạt đó với $f_5 = \qty{5.0}{Hz}$ và góc của bài thực hành, \qty{0.081}{rad}.
:::
