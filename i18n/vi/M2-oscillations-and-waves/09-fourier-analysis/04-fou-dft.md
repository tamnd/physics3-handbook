---
title: Biến đổi Fourier rời rạc
source: content/M2-oscillations-and-waves/09-fourier-analysis/04-fou-dft.md
source_hash: "1f3956f0"
translator: agent:e1ch03
reviewed_by: ""
---

Một chiếc điện thoại không ghi một tín hiệu $x(t)$ ở mọi thời điểm. Nó ghi các con số: giá trị của tín hiệu sau những bước thời gian bằng nhau, trong một khoảng thời gian hữu hạn. Bạn đã gặp những bản ghi như vậy ở Chương 1 của M1, lấy từ các cảm biến của điện thoại (@sec:sampling). Mục này tìm phổ của một bản ghi gồm các mẫu, và chỉ ra hai cái bẫy đi kèm.

## Các mẫu và DFT {#sec:fou-samples}

Một bản ghi có $N$ mẫu $x_n = x(n\Delta t)$ với $n = 0, 1, \dots, N - 1$, được lấy với [tần số lấy mẫu]{.idx} $f_\mathrm{s} = 1/\Delta t$. Độ dài của nó là $N\Delta t$. @fig:fou-sampling cho thấy một bản ghi gồm 16 mẫu. Tích phân @eq:fou-transform trên bản ghi trở thành một tổng, và các tần số vừa khít một số nguyên lần trong bản ghi là $j/(N\Delta t)$.

::: figure fig:fou-sampling {fig=m2-09-sampling width=1}
Một tín hiệu (màu xám) và 16 mẫu của một bản ghi (các chấm), được lấy sau mỗi bước $\Delta t$ trên độ dài $N\Delta t$. Mọi thứ nằm giữa các chấm đều bị mất.
:::

::: definition def:fou-dft (Biến đổi Fourier rời rạc)
**Biến đổi Fourier rời rạc** (DFT) của $N$ mẫu $x_n$ là tập hợp $N$ số phức
$$ X_j = \sum_{n=0}^{N-1} x_n\,e^{-i2\pi jn/N} , \qquad j = 0, 1, \dots, N - 1 . $$ {#eq:fou-dft}
Các mẫu được khôi phục bằng biến đổi ngược
$$ x_n = \frac{1}{N}\sum_{j=0}^{N-1} X_j\,e^{i2\pi jn/N} . $$ {#eq:fou-idft}
Số $X_j$ thuộc về tần số $j\,\delta f$, trong đó
$$ \delta f = \frac{f_\mathrm{s}}{N} = \frac{1}{N\Delta t} $$ {#eq:fou-bin}
là [độ rộng ô]{.idx}, bằng một chia cho độ dài của bản ghi.
:::

Biến đổi ngược cần thừa số $1/N$ vì cùng lí do mà @eq:fou-coefficients cần $1/T$. Tổng theo $n$ của $e^{i2\pi(j - j')n/N}$ bằng $N$ khi $j = j'$ và bằng $0$ trong các trường hợp khác, vì $N$ số hạng là các điểm phân bố đều quanh đường tròn đơn vị (math3:C6). DFT là chuỗi @eq:fou-series của bản ghi, nếu coi bản ghi lặp lại với chu kì $N\Delta t$. Một âm đơn $A\cos(2\pi j_0 n/N)$ có một số nguyên $j_0$ chu kì trong bản ghi cho $\lvert X_{j_0}\rvert = NA/2$ và cho giá trị bằng không ở mọi ô khác dưới $N/2$. Vậy $2\lvert X_j\rvert/N$ là biên độ của một âm đơn ở ô $j$. Đẳng thức Parseval trở thành $\sum_j\lvert X_j\rvert^2 = N\sum_n \lvert x_n\rvert^2$.

::: example ex:fou-audio-bins (Một giây âm thanh)
Một chiếc điện thoại ghi âm với $f_\mathrm{s} = \qty{48}{kHz}$. Một bản ghi dài $\qty{1.0}{s}$ có $N = 48\,000$ mẫu. Tìm độ rộng ô, và tần số cao nhất mà DFT có thể cho thấy.

Theo @eq:fou-bin, $\delta f = 1/(N\Delta t) = 1/\qty{1.0}{s} = \qty{1.0}{Hz}$. Các ô cách nhau $\qty{1}{Hz}$ dù tần số lấy mẫu là bao nhiêu: chỉ độ dài của bản ghi là quan trọng. Tần số cao nhất là $f_\mathrm{s}/2 = \qty{24}{kHz}$, vì lí do nêu ở dưới, cao hơn một chút so với giới hạn trên của tai người, ở gần $\qty{20}{kHz}$. Một bản ghi dài $\qty{0.1}{s}$ với cùng tần số lấy mẫu có các ô cách nhau $\qty{10}{Hz}$. Các đỉnh của nó rộng gấp mười lần, đúng như @sec:fou-bursts dự đoán cho một đoạn âm ngắn hơn mười lần.
:::

## Tần số Nyquist và hiện tượng chồng phổ {#sec:fou-nyquist}

Các ô trên $N/2$ không phải là các tần số mới. Với các mẫu thực, @eq:fou-dft cho $X_{N - j} = \overline{X_j}$, cùng phép đối xứng gương như @eq:fou-conjugate: ô $N - j$ đại diện cho tần số $-j\,\delta f$. @fig:fou-dft-comb cho thấy hàng ô hình răng lược của 16 mẫu của hai âm đơn. Các ô đến $N/2$ mang thông tin; phần còn lại là ảnh gương của chúng.

::: figure fig:fou-dft-comb {fig=m2-09-dft-comb width=1}
DFT của 16 mẫu của hai âm đơn, có 3 và 5 chu kì trong bản ghi. Các cột trên ô $N/2 = 8$ (màu xám) là ảnh gương của các cột dưới nó và đại diện cho các tần số âm. Hãy tìm mỗi âm đơn và ảnh gương của nó.
:::

Có một lí do cơ bản hơn khiến không thể thấy tần số nào trên $f_\mathrm{s}/2$. Một hàm côsin ở tần số $f_\mathrm{s} - f$, tại các thời điểm lấy mẫu $n\Delta t$, có pha $2\pi(f_\mathrm{s} - f)n\Delta t = 2\pi n - 2\pi fn\Delta t$, và các vòng trọn $2\pi n$ không có ảnh hưởng gì. Vậy
$$ \cos\left(2\pi(f_\mathrm{s} - f)n\Delta t\right) = \cos\left(2\pi fn\Delta t\right) \quad \text{for every } n . $$ {#eq:fou-alias}
Các mẫu của hai hàm côsin là cùng những con số, và không phép tính nào trên các mẫu có thể phân biệt được chúng. Điều này cũng đúng với $f + f_\mathrm{s}$, $f + 2f_\mathrm{s}$ và cứ thế.

::: definition def:fou-nyquist (Tần số Nyquist)
**Tần số Nyquist** của một bản ghi bằng một nửa tần số lấy mẫu của nó, $f_\mathrm{s}/2$. Một tín hiệu có tần số cao hơn nó cho cùng các mẫu như một tín hiệu có tần số thấp hơn nó, và được thấy ở tần số chồng phổ $\lvert f - kf_\mathrm{s}\rvert$, trong đó $k$ là số nguyên làm cho giá trị này nhỏ nhất.
:::

Chương 5 đã gặp cùng hiệu ứng này trong không gian (@def:chn-aliasing). Trên một chuỗi các vật nặng cách nhau một khoảng $a$, một sóng có số sóng lớn hơn $\pi/a$ làm các vật chuyển động đúng như một sóng dài hơn, vì chỉ vị trí của các vật là quan trọng. Ở đây chỉ các thời điểm lấy mẫu là quan trọng. @fig:fou-aliasing cho thấy một âm đơn ở $\qty{300}{Hz}$ và một âm đơn ở $\qty{100}{Hz}$ đi qua cùng các mẫu, và tần số mà một DFT báo cho mỗi âm đơn từ $0$ đến $\qty{800}{Hz}$.

::: figure fig:fou-aliasing {fig=m2-09-aliasing width=1 interactive=fou-aliasing}
Chồng phổ ở $f_\mathrm{s} = \qty{400}{Hz}$. (a) Các âm đơn ở $\qty{300}{Hz}$ (màu xám) và $\qty{100}{Hz}$ (màu nhấn) và các mẫu, nằm trên cả hai. (b) Tần số của đỉnh lớn nhất của DFT theo tần số của âm đơn; các chấm được tính bằng chương trình của @sim:fou-fourier. Hãy theo dõi đường gấp ngược lại tại $f_\mathrm{s}/2$.
:::

::: example ex:fou-accelerometer (Gia tốc kế của một chiếc điện thoại)
[Gia tốc kế]{.idx key="gia tốc kế!của điện thoại"} của một chiếc điện thoại lấy mẫu với $f_\mathrm{s} = \qty{400}{Hz}$. Chiếc điện thoại nằm trên một máy giặt có động cơ làm nó rung ở $\qty{300}{Hz}$. Phổ của bản ghi cho thấy gì?

Tần số Nyquist là $\qty{400}{Hz}/2 = \qty{200}{Hz}$, thấp hơn $\qty{300}{Hz}$. Theo @eq:fou-alias, sự rung được thấy ở $\qty{400}{Hz} - \qty{300}{Hz} = \qty{100}{Hz}$. Phổ cho thấy một đỉnh rõ nét ở $\qty{100}{Hz}$, và không có gì trong bản ghi cho biết đỉnh đó là giả. Để đo sự rung, hãy lấy mẫu trên $\qty{600}{Hz}$, hoặc dùng một [bộ lọc]{.idx key="bộ lọc chống chồng phổ"} loại bỏ mọi thứ trên $f_\mathrm{s}/2$ trước khi lấy mẫu. Các máy ghi âm tốt làm theo cách thứ hai: chúng lọc bỏ âm thanh trên khoảng $\qty{20}{kHz}$ trước khi lấy mẫu ở $\qty{48}{kHz}$.
:::

[Bánh của một cỗ xe]{.idx key="hiệu ứng bánh xe ngựa"} trong phim quay chậm về phía sau trong khi cỗ xe chạy về phía trước. Một bộ phim ghi 24 khung hình mỗi giây, đó là một tần số lấy mẫu. Một bánh xe có bốn nan hoa trông giống hệt như cũ sau một phần tư vòng quay. Nếu nó quay $80^\circ$ giữa hai khung hình, mỗi nan hoa dừng ở chỗ lùi $10^\circ$ so với chỗ của nan hoa đi trước nó, và mắt ghép các nan hoa gần nhau nhất, như trong @fig:fou-wagon-wheel. Chuyển động thật $80^\circ$ mỗi khung hình vượt quá giới hạn Nyquist $45^\circ$ mỗi khung hình, và chuyển động chồng phổ của nó là $-10^\circ$ mỗi khung hình.

::: figure fig:fou-wagon-wheel {fig=m2-09-wagon-wheel width=1}
Một bánh xe có bốn nan hoa quay $80^\circ$ về phía trước giữa hai khung hình của một bộ phim. Một nan hoa được vẽ có màu; các nan hoa nét đứt màu xám là vị trí của các nan hoa trong khung hình thứ nhất. Hãy so sánh góc quay của nan hoa có màu với góc quay của nan hoa gần đỉnh nhất.
:::

## Rò rỉ phổ và cửa sổ Hann {#sec:fou-leakage}

DFT xử lí bản ghi như thể nó lặp lại. Một âm đơn có một số nguyên chu kì trong bản ghi lặp lại một cách trơn tru, và nó rơi vào một ô. Một âm đơn có $100{,}5$ chu kì trong bản ghi thì không: bản sao tiếp theo của bản ghi bắt đầu ở một pha khác, và tín hiệu lặp lại có một bước nhảy ở mỗi chỗ nối. Một bước nhảy có phổ giảm chậm, theo $1/f$ (@rem:stw-convergence). Công suất của âm đơn rò rỉ ra khỏi ô của nó vào nhiều ô khác.

::: definition def:fou-leakage (Rò rỉ phổ)
**Rò rỉ phổ** là sự lan công suất của một âm đơn vào các ô ở xa tần số của nó, khi bản ghi không chứa một số nguyên chu kì của âm đó. Nguyên nhân của nó là bước nhảy giữa cuối bản ghi và đầu bản ghi, hai chỗ mà DFT coi như nối liền nhau.
:::

Cách khắc phục là làm cho bản ghi bắt đầu và kết thúc bằng không. Nhân các mẫu với một [cửa sổ]{.idx key="hàm cửa sổ"} $w_n$ tăng trơn tru từ không rồi giảm trở lại không. Cửa sổ phổ biến nhất là [cửa sổ Hann]{.idx},
$$ w_n = \sin^2\frac{\pi n}{N} . $$ {#eq:fou-hann}
Khi đó biên độ của một âm đơn là $2\lvert\sum_n w_nx_ne^{-i2\pi jn/N}\rvert/\sum_n w_n$, biểu thức này cho $A$ với một âm đơn nằm trên một ô, dù có hay không có cửa sổ. @fig:fou-leakage cho thấy một âm đơn nằm trên một ô và một âm đơn nằm giữa hai ô, với 1024 mẫu mỗi giây trong $\qty{1}{s}$. Ở giữa hai ô và không có cửa sổ, ô cao nhất bằng $0{,}638$ biên độ thật, và ở cách 20 ô sự rò rỉ vẫn còn $1{,}8 \times 10^{-2}$. Với cửa sổ Hann, ô cao nhất bằng $0{,}849$, và ở cách 20 ô sự rò rỉ là $4{,}3 \times 10^{-5}$, nhỏ hơn bốn trăm lần.

::: figure fig:fou-leakage {fig=m2-09-leakage width=1 interactive=fou-window}
DFT của $\qty{1}{s}$ của một âm đơn với 1024 mẫu mỗi giây, tính bằng decibel dưới biên độ của âm đơn, từ chương trình của @sim:fou-fourier. (a) Một âm đơn ở $\qty{100}{Hz}$, nằm trên một ô. (b) Một âm đơn ở $\qty{100.5}{Hz}$, nằm giữa hai ô, không có cửa sổ (các chấm rỗng) và với cửa sổ Hann (màu nhấn). Hãy so sánh mỗi phổ giảm nhanh đến đâu khi ra xa âm đơn.
:::

Dùng cửa sổ cũng phải trả giá. Cửa sổ coi trọng phần giữa hơn hai đầu, nên bản ghi thực chất ngắn đi, và theo @sec:fou-bursts một bản ghi ngắn hơn cho một đỉnh rộng hơn. Với cửa sổ Hann, đỉnh của một âm đơn trải ra đến $2\,\delta f$ ở mỗi bên trước điểm không đầu tiên của nó, so với $\delta f$ khi không có cửa sổ.

## Độ phân giải: khi nào hai vạch là hai đỉnh? {#sec:fou-resolution}

Hai âm đơn có tần số chênh nhau $\Delta$ chỉ cho hai đỉnh nếu các đỉnh không chồng lên nhau quá nhiều. @fig:fou-resolution cho thấy hai âm đơn cách nhau $1{,}1$, $2{,}1$ và $3{,}1$ ô, với cửa sổ Hann. Khi hai âm đơn lớn bằng nhau, chúng tạo thành một đỉnh rộng ở $1{,}1$ ô và hai đỉnh ở $2{,}1$ ô. Khi âm đơn thứ hai yếu hơn $16{,}5$ dB, ở $2{,}1$ ô nó chỉ tạo một đỉnh nhỏ trên sườn của đỉnh lớn. Với một độ lệch pha khác giữa hai âm đơn, nó có thể chỉ tạo một chỗ vai. Ở $3{,}1$ ô nó nổi lên rõ ràng. Vậy hai vạch có hiện ra hay không phụ thuộc vào khoảng cách giữa chúng và cả vào độ lớn của chúng.

::: figure fig:fou-resolution {fig=m2-09-resolution width=1}
Phổ Hann của hai âm đơn, cách nhau $1{,}1$, $2{,}1$ và $3{,}1$ ô, tính bằng decibel dưới giá trị lớn nhất. Nét liền: hai âm đơn lớn bằng nhau. Nét đứt: âm đơn thứ hai yếu hơn $16{,}5$ dB. Các dấu nhỏ chỉ hai tần số. Hãy tìm khoảng cách mà tại đó mỗi cặp bắt đầu cho hai đỉnh.
:::

Quy tắc nói bằng lời: với cửa sổ Hann, hai vạch cần [cách nhau khoảng hai ô]{.idx key="độ phân giải của phổ"}. Vì một ô bằng $1/(N\Delta t)$, bản ghi phải dài khoảng gấp đôi $1/\Delta$, và còn dài hơn nữa khi một vạch yếu hơn nhiều so với vạch bên cạnh.

::: example ex:fou-tide-resolution (Một tháng thủy triều)
[Trạm đo thủy triều]{.idx key="trạm đo thủy triều"} ở Boston cho một độ cao mỗi giờ, và bản ghi tháng 1 năm 2025 có 744 giờ, $\qty{31}{d}$ (@fig:tide-gauge-record). Các vạch chính của nó là M2 ở $\qty{1.9323}{d^{-1}}$ (số chu kì mỗi ngày), S2 ở $\qty{2.0000}{d^{-1}}$, N2 ở $\qty{1.8960}{d^{-1}}$, K1 ở $\qty{1.0027}{d^{-1}}$ và O1 ở $\qty{0.9295}{d^{-1}}$. Phổ Hann của bản ghi này có thể tách được những cặp nào?

Theo @eq:fou-bin, độ rộng ô là $1/\qty{31}{d} = \qty{0.0323}{d^{-1}}$. M2 và S2 cách nhau $\qty{2.0000}{d^{-1}} - \qty{1.9323}{d^{-1}} = \qty{0.0677}{d^{-1}}$, tức là $0{,}0677/0{,}0323 = 2{,}1$ ô. Hai ô cần một bản ghi dài $2/\qty{0.0677}{d^{-1}} = \qty{29.5}{d}$, và bản ghi này chỉ vừa đủ dài. K1 và O1 cách nhau $\qty{0.0732}{d^{-1}}$, tức $2{,}27$ ô, và cần $\qty{27.3}{d}$: chúng vừa đủ được phân giải, gần giống trường hợp của S2. N2 cách M2 $\qty{0.0363}{d^{-1}}$, tức $1{,}1$ ô, nên trong bản ghi này N2 và M2 tạo thành một đỉnh. @sec:fou-tides cho thấy mỗi cặp hiện ra thế nào trong phổ.
:::

## Biến đổi Fourier nhanh {#sec:fou-fft}

@eq:fou-dft có $N$ số hạng cho mỗi ô trong $N$ ô, nên tổng trực tiếp cần $N^2$ phép nhân. Với $N = 2^{16} = 65\,536$ mẫu, khoảng $\qty{1.4}{s}$ âm thanh, đó là $4{,}3 \times 10^9$ phép nhân. Năm 1965 Cooley và Tukey công bố một cách tách tổng thành hai tổng theo các mẫu chẵn và các mẫu lẻ, mỗi tổng là một DFT có độ dài bằng một nửa, rồi lặp lại phép tách [@cooley1965]. [Biến đổi Fourier nhanh]{.idx key="biến đổi Fourier nhanh"} (FFT) cần khoảng $N\log_2 N$ phép nhân, $1{,}05 \times 10^6$ với $N = 2^{16}$, tức là ít hơn $4096$ lần (math3:C6). Mọi ứng dụng đo phổ trên điện thoại đều chạy một FFT nhiều lần mỗi giây.

::: simulation sim:fou-fourier (DFT của các âm đơn, các đoạn âm, một nốt nhạc và thủy triều) {sim=fourier}
Chương trình `sims/M2/fourier` tính DFT bằng tổng trực tiếp và bằng một FFT, và tính biên độ ở một tần số bất kì, không có cửa sổ hoặc với cửa sổ Hann. FFT khớp với tổng trực tiếp đến $7{,}6 \times 10^{-13}$ với 1024 mẫu, biến đổi ngược @eq:fou-idft cho lại các mẫu đến $3{,}3 \times 10^{-15}$, và đẳng thức Parseval đúng đến $2{,}1 \times 10^{-15}$. Một âm đơn nằm trên một ô cho một đỉnh có độ cao $1{,}000000000000$, và ô khác lớn nhất bằng $1{,}3 \times 10^{-14}$. Một âm đơn nằm giữa hai ô cho các đỉnh $0{,}6383$ khi không có cửa sổ và $0{,}8488$ với cửa sổ Hann. Với 400 mẫu mỗi giây, mọi âm đơn từ $\qty{10}{Hz}$ đến $\qty{790}{Hz}$ có đỉnh tại tần số chồng phổ của nó, và các mẫu của các âm đơn ở $\qty{130}{Hz}$ và $\qty{270}{Hz}$ trùng nhau đến $3{,}7 \times 10^{-13}$. Với các đoạn âm gồm 3, 10 và 30 chu kì ở $\qty{100}{Hz}$, độ dài nhân với khoảng cách đến điểm không đầu tiên bằng $1{,}0000$. Nốt nhạc $e^{-\gamma t/2}\cos(2\pi \times \qty{100}{Hz} \times t)$ với $\gamma = \qty{4}{s^{-1}}$ có độ rộng toàn phần $\qty{0.636622}{Hz}$ ở nửa công suất, so với $\gamma/2\pi = \qty{0.636620}{Hz}$, và do đó $Q = 157{,}08$. Cờ `-gamma` của chương trình đặt tốc độ $\gamma/2$ của biên độ, ở đây là $\qty{2}{s^{-1}}$. Chương trình cũng tính phổ của bản ghi thủy triều của @sec:fou-tides. Thay đổi các đoạn âm bằng cờ `-cycles` và sự tắt dần bằng `-gamma`.
:::

::: check chk:fou-dft
1. Một bản ghi có $N = 1000$ mẫu ở $f_\mathrm{s} = \qty{200}{Hz}$. Tìm độ dài, độ rộng ô và tần số Nyquist của nó.
2. Với $f_\mathrm{s} = \qty{1000}{Hz}$, một âm đơn $\qty{1300}{Hz}$ được thấy ở tần số nào? Còn một âm đơn $\qty{700}{Hz}$ thì sao?
3. Hai âm đơn cách nhau $\qty{0.5}{Hz}$ và lớn bằng nhau. Bản ghi phải dài khoảng bao nhiêu để cho thấy hai đỉnh với cửa sổ Hann?
:::
