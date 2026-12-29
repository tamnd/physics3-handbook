---
title: Bài tập
source: content/E2-electronics/07-noise/exercises.md
source_hash: d48d7b90
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương. Hãy lấy nhiệt độ phòng là $\qty{20}{°C}$, để $4k_\mathrm{B}T = \qty{1.62e-20}{J}$, và dùng $e = \qty{1.602e-19}{C}$.

## Mô tả nhiễu

::: exercise exr:nse-budget {level=1 kind=computation}
Đầu vào của một bộ khuếch đại có ba nguồn nhiễu trắng độc lập. Điện trở nguồn $\qty{10}{kΩ}$ cho nhiễu Johnson của nó. Bộ khuếch đại thuật toán thêm một nhiễu hiệu điện thế $\qty{8.0}{nV/Hz^{1/2}}$, và một nhiễu dòng điện $\qty{1.0}{pA/Hz^{1/2}}$ chạy qua điện trở $\qty{10}{kΩ}$. (a) Tìm ba mật độ tính bằng $\mathrm{nV/Hz^{1/2}}$ và tổng của chúng. (b) Tìm nhiễu hiệu dụng trong một dải $\qty{20}{kHz}$. (c) Bạn có thể giảm một trong ba nguồn đi một nửa. Nguồn nào giúp ích nhiều nhất, và khi đó tổng bằng bao nhiêu?
:::

::: exercise exr:nse-two-rc {level=2 kind=derivation}
Hai bộ lọc thông thấp RC có cùng tần số gãy $f_\mathrm{c}$ mắc nối tiếp nhau, với một tầng đệm ở giữa, nên $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)^2$. (a) Chứng minh rằng băng thông nhiễu là $(\pi/4)f_\mathrm{c}$. Dùng $\int_0^\infty \mathrm{d}x/(1 + x^2)^2 = \pi/4$. (b) Tìm tần số $f_3$ tại đó hệ số khuếch đại công suất của cặp bằng một nửa. (c) Tìm $B_\mathrm{n}/f_3$, và so với tỉ số ấy của một tầng RC. Điều đó nói gì về các bộ lọc có sườn dốc hơn?
:::

::: exercise exr:nse-welch-time {level=2 kind=computation}
Phổ của một nhiễu trắng được tìm bằng phương pháp Welch. Mỗi khoảng tần số của một đoạn tản mát bằng chính độ lớn của nó, và trung bình của $M$ đoạn tản mát bằng $1/\sqrt{M}$ độ lớn của nó. (a) Bao nhiêu đoạn cho độ tản mát 2 %? Bản ghi dài bao lâu với các đoạn $\qty{0.1}{s}$? (b) Câu hỏi như trên với các khoảng tần số $\qty{1}{Hz}$. (c) Chứng minh rằng độ tản mát là $1/\sqrt{T\,\delta f}$, với một bản ghi dài $T$ và các khoảng tần số rộng $\delta f$. Một khoảng tần số hẹp phải trả giá gì?
:::

::: exercise exr:nse-snr-band {level=1 kind=computation}
Một hàm sin biên độ $\qty{10}{\mu V}$ nằm trong một nhiễu trắng $\qty{50}{nV/Hz^{1/2}}$. (a) Tìm tỉ số tín hiệu trên nhiễu trong một dải $\qty{20}{kHz}$, dưới dạng một tỉ số và tính bằng đêxiben. (b) Dải nào quanh tần số của hàm sin cho tỉ số 100, tức 20 dB?
:::

## Nhiễu Johnson

::: exercise exr:nse-ice {level=1 kind=computation}
Một điện trở $\qty{100}{kΩ}$ lúc đầu ở $\qty{20}{°C}$ rồi được đặt trong nước đá đang tan. (a) Tìm mật độ nhiễu của nó ở mỗi nhiệt độ, và nhiễu hiệu dụng trong một dải $\qty{20}{kHz}$. (b) Bình phương trung bình giảm đi bao nhiêu phần? (c) Một phổ lấy từ 20 đoạn tản mát 22 % trong mỗi khoảng tần số, và người ta lấy trung bình 1000 khoảng tần số. Độ tản mát của trung bình ấy lớn bao nhiêu? Có thấy được độ giảm ở câu (b) không?
:::

::: exercise exr:nse-divider {level=2 kind=derivation}
Một mạch chia điện áp gồm $R_1 = \qty{10}{kΩ}$ ở trên và $R_2 = \qty{1.0}{kΩ}$ ở dưới không có nguồn ở đầu vào, đầu vào được nối đất. (a) Mô hình hóa mỗi điện trở bằng nguồn nhiễu nối tiếp của nó. Tìm phần đóng góp của mỗi nguồn ở đầu ra, rồi cộng chúng theo căn bậc hai của tổng bình phương. (b) Chứng minh trong trường hợp tổng quát rằng tổng là $4k_\mathrm{B}T\,R_1R_2/(R_1 + R_2)$, tức nhiễu Johnson của hai điện trở mắc song song. (c) Tìm mật độ ở đầu ra bằng số. Điện trở nào cho phần lớn nhiễu, và vì sao?
:::

::: exercise exr:nse-receiver {level=2 kind=context}
Công suất nhiễu lớn nhất mà một điện trở có thể cho là $k_\mathrm{B}T\,\Delta f$. Lấy $T = \qty{290}{K}$. (a) Tìm công suất ấy, tính bằng oát và bằng dBm, cho một dải $\qty{10}{kHz}$ như của một đài phát thanh sóng trung, và cho $\qty{20}{MHz}$ như của một kênh WiFi. (b) Một anten $\qty{50}{Ω}$ để hở. Tìm hiệu điện thế nhiễu hiệu dụng của nó trong $\qty{10}{kHz}$. (c) Một tải $\qty{50}{Ω}$ được nối vào anten. Tìm hiệu điện thế trên tải và công suất trong tải, rồi so với câu (a).
:::

::: exercise exr:nse-ktc-adc {level=2 kind=computation}
Một bộ chuyển đổi lấy một mẫu cho mỗi con số nạp một tụ điện $\qty{4}{pF}$ tới hiệu điện thế ở đầu vào, rồi ngắt khóa. (a) Tìm nhiễu hiệu dụng $\sqrt{k_\mathrm{B}T/C}$ ở nhiệt độ phòng. (b) Một bộ chuyển đổi 16 bit trên một khoảng đo $\qty{2}{V}$ có các bước $2/2^{16}$ vôn. Hãy so sánh. (c) Tụ điện nào giữ nhiễu ở một phần tư bước ấy? (d) Tụ điện nào giữ nhiễu ở một bước của một bộ chuyển đổi 24 bit? Vì sao một vi mạch không chứa được tụ ấy?
:::

## Nhiễu bắn

::: exercise exr:nse-average-band {level=3 kind=derivation}
@der:nse-shot dùng băng thông nhiễu của một phép lấy trung bình trong thời gian $\tau$. (a) Một hàm sin $\cos 2\pi ft$ được lấy trung bình từ $t$ đến $t + \tau$. Chứng minh rằng độ lớn của kết quả là $\lvert\sin(\pi f\tau)/(\pi f\tau)\rvert$. (b) Dùng @eq:nse-bandwidth và $\int_0^\infty (\sin x/x)^2\,\mathrm{d}x = \pi/2$ để chứng minh rằng $B_\mathrm{n} = 1/(2\tau)$. (c) Ở những tần số nào phép lấy trung bình không cho qua gì cả? Vì sao điều đó hợp lí?
:::

::: exercise exr:nse-photons {level=2 kind=computation}
Một điốt phát quang màu đỏ chiếu $\qty{1.0}{nW}$ ánh sáng bước sóng $\qty{650}{nm}$ lên một điốt quang, điốt này cho $\qty{0.40}{A}$ với mỗi oát. (a) Tìm số photon và số electron trong mỗi giây. (b) Bao nhiêu electron đi qua trong $\qty{1}{ms}$, và số đếm ấy tản mát bao nhiêu, theo giá trị tuyệt đối và theo tỉ lệ? (c) Một phép lấy trung bình trong $\qty{1}{ms}$ có băng thông nhiễu $\qty{500}{Hz}$. Tìm nhiễu bắn của dòng điện trong dải ấy theo @eq:nse-shot, dưới dạng một tỉ lệ của dòng điện, rồi so với câu (b).
:::

::: exercise exr:nse-shot-tia {level=1 kind=computation}
Một bộ khuếch đại xuyên trở với $R = \qty{1.0}{MΩ}$ cho $\qty{2.0}{V}$ ứng với dòng điện của một điốt quang được chiếu sáng. (a) Nhiễu của nó do nhiễu bắn hay do điện trở quyết định? Tìm tỉ số các bình phương trung bình của chúng. (b) Cùng ánh sáng ấy chiếu tới khi $R = \qty{10}{MΩ}$. Dưới dòng điện nào thì điện trở chiếm ưu thế?
:::

## Nhiễu $1/f$ và can nhiễu

::: exercise exr:nse-flicker-band {level=2 kind=computation}
Một bộ khuếch đại thuật toán có nhiễu trắng $\qty{5.0}{nV/Hz^{1/2}}$ và tần số gãy của nhiễu $1/f$ ở $\qty{200}{Hz}$. (a) Tìm phần trắng và phần $1/f$ của nhiễu từ $\qty{0.1}{Hz}$ đến $\qty{10}{Hz}$, và tổng của chúng. (b) Trên một máy ghi chậm, nhiễu ấy trông cao cỡ bao nhiêu? (c) Một bản ghi dài $\qty{1000}{s}$ xuống tới $\qty{0.001}{Hz}$. Tìm lại nhiễu cho tới $\qty{10}{Hz}$. Bản ghi dài hơn đã phải trả giá bao nhiêu?
:::

::: exercise exr:nse-hum-loop {level=2 kind=context}
Một cặp dây tín hiệu chạy tách xa nhau, quanh một vòng $\qty{20}{cm}$ nhân $\qty{5}{cm}$, gần một dây cáp điện lưới. Từ trường của cáp ở $\qty{50}{Hz}$ có giá trị đỉnh $\qty{0.5}{\mu T}$ qua vòng. (a) Tìm giá trị đỉnh và giá trị hiệu dụng của suất điện động thu được. Hãy so với nhiễu Johnson của $\qty{10}{kΩ}$ trong $\qty{20}{kHz}$. (b) Khi được xoắn lại, cặp dây chỉ còn một vòng tổng cộng $\qty{1}{cm^2}$. Tìm suất điện động lúc này. (c) Một đầu vào $\qty{1}{MΩ}$ có điện dung $\qty{0.1}{pF}$ với một dây ở $\qty{230}{V}$. Tìm hiệu điện thế tiếng ù. Xoắn dây có giúp chống lại nó không?
:::

## Nhiễu của một bộ khuếch đại

::: exercise exr:nse-feedback-noise {level=2 kind=derivation}
Một tầng không đảo có hệ số khuếch đại $G = 1 + R_\mathrm{f}/R_\mathrm{g}$, như trên @fig:nse-amp-model (b). Hãy nối đất đầu vào của nó, và coi bộ khuếch đại thuật toán là lí tưởng. (a) Đặt nhiễu Johnson $e_\mathrm{f}$ của $R_\mathrm{f}$ nối tiếp với nó. Chứng tỏ rằng nhiễu ấy tới đầu ra với hệ số khuếch đại 1. (b) Làm như vậy với nhiễu $e_\mathrm{g}$ của $R_\mathrm{g}$, nhiễu này tới đầu ra với hệ số khuếch đại $R_\mathrm{f}/R_\mathrm{g}$. (c) Chia cả hai cho $G$ và cộng chúng theo căn bậc hai của tổng bình phương. Chứng tỏ rằng tổng là nhiễu Johnson của $R_\mathrm{f}$ và $R_\mathrm{g}$ mắc song song. (d) Chứng tỏ rằng nhiễu dòng điện của đầu vào đảo cũng gặp đúng điện trở song song ấy. Tìm ba mật độ ở đầu vào với $R_\mathrm{f} = \qty{100}{kΩ}$, $R_\mathrm{g} = \qty{1}{kΩ}$ và OPA2134.
:::

::: exercise exr:nse-ropt-chip {level=1 kind=computation}
Một bộ khuếch đại thuật toán lưỡng cực làm cho các nguồn ít nhiễu có $e_\mathrm{n} = \qty{1.0}{nV/Hz^{1/2}}$ và $i_\mathrm{n} = \qty{1.5}{pA/Hz^{1/2}}$. (a) Tìm điện trở nguồn tốt nhất và hệ số nhiễu nhỏ nhất của nó. (b) Tìm hệ số nhiễu của nó với các nguồn $\qty{200}{Ω}$ và $\qty{5}{kΩ}$. (c) Hãy so nó với NE5534A ở $\qty{200}{Ω}$, có hệ số nhiễu 6,8 dB ở đó.
:::

::: exercise exr:nse-microphone {level=2 kind=context}
Một micrô điện động có điện trở $\qty{200}{Ω}$. (a) Tìm mật độ nhiễu tổng ở đầu vào của một OPA2134 và của một NE5534A ở $\qty{20}{°C}$, và nhiễu hiệu dụng của mỗi bộ trong $\qty{20}{kHz}$. (b) Tìm hai hệ số nhiễu. (c) Một biến áp có $n$ vòng ở đầu ra ứng với mỗi vòng ở đầu vào nâng hiệu điện thế của nguồn lên gấp $n$ lần, và điện trở của nó lên gấp $n^2$ lần. Giá trị $n$ nào đưa micrô về nguồn tốt nhất của NE5534A? Khi ấy một biến áp lí tưởng cho hệ số nhiễu bao nhiêu?
:::

::: exercise exr:nse-friis {level=2 kind=computation}
Một bộ khuếch đại nhỏ đặt ở anten có hệ số nhiễu 1,0 dB và hệ số khuếch đại công suất 20 dB. Nó cấp tín hiệu cho một máy thu có hệ số nhiễu 8,0 dB. (a) Tìm hệ số nhiễu của cả hai, theo quy tắc Friis. (b) Đổi chỗ hai bộ, và cho máy thu cũng có hệ số khuếch đại 20 dB. Tìm hệ số nhiễu lúc này. (c) Trở lại thứ tự ban đầu, với tầng thứ nhất chỉ khuếch đại 10 dB. Hệ số nhiễu là bao nhiêu? Ba con số ấy nói gì về tầng thứ nhất?
:::

## Hai bài thực hành

::: exercise exr:nse-record-length {level=1 kind=computation}
Trong @lab:nse-johnson-kb mỗi bản ghi có 60 đoạn dài $\qty{1}{s}$, cắt không dùng cửa sổ, và dải chứa 1032 khoảng tần số rộng $\qty{1}{Hz}$. (a) Một bản ghi phải dài bao lâu để giá trị trung bình theo dải tản mát 0,20 %? (b) Thu hẹp dải còn từ $\qty{400}{Hz}$ đến $\qty{800}{Hz}$. Bỏ đi các khoảng tần số gần tiếng ù, còn lại 344. Tìm độ tản mát của một bản ghi dài $\qty{60}{s}$, và độ dài đưa nó trở về 0,40 %. (c) Vì sao bài thực hành không dùng cả dải từ $\qty{20}{Hz}$ đến $\qty{20}{kHz}$?
:::

::: exercise exr:nse-capacitance {level=2 kind=computation}
Một điện trở $R$ ở đầu vào với một điện dung $C$ xuống đất tạo thành một bộ lọc thông thấp với $|H|^2 = 1/(1 + f^2/f_\mathrm{c}^2)$. (a) Chứng tỏ rằng giá trị trung bình của $|H|^2$ từ $f_1$ đến $f_2$ là $f_\mathrm{c}[\arctan(f_2/f_\mathrm{c}) - \arctan(f_1/f_\mathrm{c})]/(f_2 - f_1)$. Tìm nó với $\qty{1}{MΩ}$ và $\qty{15}{pF}$ trên dải của bài thực hành, từ $\qty{400}{Hz}$ đến $\qty{1.6}{kHz}$. (b) Tìm nó với $\qty{10}{MΩ}$. (c) Điện dung chỉ biết được tới $\pm\qty{3}{pF}$. Điều đó dời giá trị của $k_\mathrm{B}$ từ mỗi điện trở đi bao nhiêu?
:::

::: exercise exr:nse-hidden-errors {level=2 kind=context}
Phép mô phỏng đứng sau bản ghi mẫu của @lab:nse-johnson-kb chứa ba sai số mà người đọc không biết. Đồng hồ đọc hàm sin hiệu chuẩn cao hơn 0,6 %. Nước ấm hơn số đọc của nhiệt kế $\qty{0.3}{K}$. Điện dung là $\qty{17}{pF}$, và giá trị ấy nâng độ dốc lên 0,3 % khi đặt vào chỗ của 15. (a) Hãy hiệu chỉnh kết quả $\qty{1.391e-23}{J/K}$ lần lượt cho từng sai số trong ba sai số ấy. (b) So giá trị đã hiệu chỉnh với giá trị chính xác. Phần còn lại có phù hợp với độ tản mát của độ dốc, 0,3 %, không?
:::

::: exercise exr:nse-shot-load {level=2 kind=derivation}
Trong @lab:nse-shot-e dòng quang điện $I$ chạy qua tải $R_\mathrm{L}$, ở một hiệu điện thế một chiều $V = IR_\mathrm{L}$ tới $\qty{0.50}{V}$. Lấy $T = \qty{294}{K}$, một mức nền $\qty{88}{nV^2/Hz}$ và $\qty{40}{pF}$ ở đầu vào. (a) Chứng tỏ rằng tỉ số giữa nhiễu bắn và nhiễu Johnson của $R_\mathrm{L}$, theo bình phương trung bình, là $eV/(2k_\mathrm{B}T)$, dù $R_\mathrm{L}$ bằng bao nhiêu. (b) Với $R_\mathrm{L} = \qty{1}{kΩ}$, $\qty{10}{kΩ}$ và $\qty{1}{MΩ}$ ở $\qty{0.50}{V}$, tìm dòng điện, nhiễu bắn tính theo bội của mức nền, và tần số gãy của bộ lọc thông thấp. (c) Vì sao $\qty{10}{kΩ}$ là một lựa chọn tốt?
:::

::: exercise exr:nse-ek-ratio {level=2 kind=computation}
Tỉ số $e/k_\mathrm{B}$ của @lab:nse-shot-e không cần hiệu chuẩn. (a) Chứng tỏ rằng độ dốc của $\bar{S}$ theo $V$, chia cho nhiễu Johnson $S_\mathrm{J}$ của $R_\mathrm{L}$, là $e/(2k_\mathrm{B}T)$. Vì sao hệ số $K$ của card và giá trị của $R_\mathrm{L}$ bị triệt tiêu? (b) Bản ghi mẫu cho độ dốc $\qty{3.247e-15}{V/Hz}$ và $S_\mathrm{J} = \qty{163.6}{nV^2/Hz}$ ở $\qty{294.15}{K}$. Tìm $e/k_\mathrm{B}$. (c) Đồng hồ ở thang vôn một chiều đọc cao hơn 0,5 %, còn nhiệt kế đọc thấp hơn $\qty{1}{K}$. Mỗi sai số dời kết quả theo chiều nào, và bao nhiêu?
:::
