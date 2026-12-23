---
title: "Thực hành: nhiệt độ của dây tóc một bóng đèn pin"
source: content/Q1-modern-physics/03-heat-radiation/08-bbr-filament-lab.md
source_hash: "b8b6810f"
translator: agent
reviewed_by: ""
---

Dây tóc của bóng đèn pin nóng đến mức nào? Nó là một cuộn dây vonfram mảnh hơn sợi tóc, nằm trong bóng thuỷ tinh không có không khí. Dòng điện nung nó đến khi nó phát sáng, ở khoảng $\qty{2000}{K}$. Bạn không thể đặt nhiệt kế lên nó, nhưng dây tóc là nhiệt kế của chính nó. Điện trở của vonfram tăng hơn 10 lần giữa nhiệt độ phòng và lúc nóng trắng. Trong bài thực hành này bạn đo điện trở của dây tóc, khi nguội và khi nóng, và đọc nhiệt độ của nó từ một bảng. Sau đó bạn kiểm tra công suất của bóng đèn tăng theo nhiệt độ như thế nào, và kiểm tra nhiệt độ bằng máy quang phổ điện thoại của Chương 1.

## Điện trở như một nhiệt kế

Để đọc nhiệt độ từ điện trở, bạn cần một bảng cho vonfram. Năm 1925 William Forsythe và Alfred Worthing lập bảng đó tại một phòng thí nghiệm của xưởng đèn General Electric ở Cleveland. Họ đo các tính chất của vonfram từ nhiệt độ phòng đến điểm nóng chảy, $\qty{3655}{K}$ [@forsythe1925]. Bảng của họ cho điện trở $R'$ của một dây dài $\qty{1}{cm}$ và dày $\qty{1}{cm}$ ở mỗi nhiệt độ. Bảng cũng cho công suất $W'$ mà dây này phát ra dưới dạng bức xạ. Một dây có chiều dài $L$ và đường kính $d$, cả hai tính bằng xentimét, có điện trở $R'L/d^2$ và phát ra công suất $W'Ld$. Kích thước của dây triệt tiêu trong tỉ số của hai điện trở của cùng một dây tóc. Vậy lấy điện trở $R_\mathrm{f}$ của dây tóc ở nhiệt độ $T$ và điện trở $R_{295}$ của nó tại $\qty{295}{K}$. Tỉ số của chúng chỉ là hàm của $T$:
$$
\frac{R_\mathrm{f}}{R_{295}} = \frac{R'(T)}{R'(\qty{295}{K})}.
$$ {#eq:bbr-filament-ratio}
Bảng bắt đầu tại $\qty{300}{K}$, và đường thẳng qua hai hàng đầu tiên của bảng cho $R'(\qty{295}{K}) = 7{,}026 \times 10^{-6}\ \Omega$. @fig:bbr-tungsten-resistance cho thấy tỉ số này. Nó bằng 7,59 tại $\qty{1500}{K}$ và 12,01 tại $\qty{2200}{K}$. E1 dùng các giá trị khuyến nghị của Desai và các cộng sự cho điện trở suất của vonfram [@desai1984a]. Các giá trị này cho cùng tỉ số trong phạm vi 1,5 phần trăm từ $\qty{300}{K}$ đến $\qty{3000}{K}$. Nhưng @eq:bbr-filament-ratio chỉ đúng cho vonfram tinh khiết có cùng một nhiệt độ dọc theo chiều dài. Gần hai đầu dây tóc điều kiện này không thoả mãn, vì các dây dẫn làm nguội chúng.

::: figure fig:bbr-tungsten-resistance {fig=q1-03-tungsten-resistance width=1}
Điện trở của vonfram chia cho giá trị của nó tại $\qty{295}{K}$, từ bảng của Forsythe và Worthing (chấm) [@forsythe1925] và từ các điện trở suất của Desai và các cộng sự (vòng tròn) [@desai1984a]. Đây là các phép đo đã công bố, không phải các giá trị mô phỏng. Dải tô màu là khoảng của bài thực hành.
:::

::: example ex:bbr-filament-lookup (Một nhiệt độ từ một điện trở)
Một bóng đèn có $R_{295} = 0{,}69436\ \Omega$. Ở một mức đặt, hiệu điện thế giữa hai đầu nó là $\qty{1.843}{V}$, và dòng điện là $\qty{0.25213}{A}$. Tìm nhiệt độ của dây tóc.

Điện trở là $R_\mathrm{f} = 1{,}843/0{,}25213 = 7{,}3098\ \Omega$, và $R_\mathrm{f}/R_{295} = 7{,}3098/0{,}69436 = 10{,}5274$. Bảng cho tỉ số 10,0697 tại $\qty{1900}{K}$ và 10,7031 tại $\qty{2000}{K}$. Một đường thẳng giữa hai hàng cho
$$
T = \qty{1900}{K} + \qty{100}{K} \times \frac{10.5274 - 10.0697}{10.7031 - 10.0697} = \qty{1972.3}{K}.
$$
Ở đây tỉ số tăng 0,0063 cho mỗi kelvin. Vậy sai số 1 phần trăm của $R_{295}$ cho sai số khoảng $\qty{16.5}{K}$ của $T$.
:::

## Công suất và nhiệt độ

Bóng đèn cũng cho phép bạn kiểm tra công suất bức xạ tăng theo nhiệt độ như thế nào. Công suất điện đi vào dây tóc, $P = V_\mathrm{b}I$, rời khỏi nó theo hai cách. Một phần đi ra dưới dạng bức xạ, và một phần là nhiệt mà hai dây dẫn dày dẫn đi từ hai đầu dây tóc. Trong bóng đèn không có không khí để mang nhiệt. Nếu dây tóc phát bức xạ như một vật xám ở một nhiệt độ, thì theo @eq:bbr-stefan công suất bức xạ là
$$
P_\mathrm{rad} = \varepsilon(T)\,\sigma A T^4,
$$ {#eq:bbr-filament-power}
trong đó $A$ là diện tích bề mặt của dây tóc và $\varepsilon(T)$ là hệ số phát xạ của nó. Ở đây hệ số phát xạ là tỉ số giữa độ trưng toàn phần của dây tóc và độ trưng toàn phần của vật đen. Dây tóc cũng hấp thụ bức xạ từ căn phòng, nhưng tại $\qty{1500}{K}$ lượng này nhỏ hơn 0,2 phần trăm lượng nó phát ra, vì $(295/1496)^4 = 0{,}0015$. Vonfram khác xa vật đen. Từ các công suất $W'$ của Forsythe và Worthing, hệ số phát xạ của nó là 0,195 tại $\qty{1500}{K}$, 0,266 tại $\qty{2000}{K}$ và 0,286 tại $\qty{2200}{K}$. Nó tăng gần tỉ lệ với $T$, nên công suất bức xạ tăng theo $T^5$, không theo $T^4$. Trên các trục logarit, $\ln P$ theo $\ln T$ là đường thẳng có hệ số góc 5 nếu toàn bộ công suất được bức xạ. Các dây dẫn lấy phần công suất lớn hơn ở nhiệt độ thấp, và điều này làm hệ số góc nhỏ hơn.

## Bài thực hành

::: lab lab:bbr-filament (Nhiệt độ của dây tóc một bóng đèn pin) {kind=home kit=maker}
*Mục tiêu.* Đo điện trở của dây tóc bóng đèn pin ở nhiệt độ phòng và ở sáu mức đặt. Tìm mỗi nhiệt độ từ @eq:bbr-filament-ratio, và làm khớp hệ số góc của $\ln P$ theo $\ln T$. Kiểm tra hai trong các nhiệt độ bằng phổ của bóng đèn.

*Dụng cụ.* Một bóng đèn pin $\qty{2.5}{V}$ và $\qty{0.3}{A}$ với một đui đèn, hai pin AA trong một hộp pin, và đồng hồ vạn năng của bộ dụng cụ chế tạo. Bốn điện trở có dung sai 1 phần trăm: $\qty{220}{\ohm}$, và $\qty{1.0}{\ohm}$, $\qty{2.2}{\ohm}$ và $\qty{4.7}{\ohm}$ có công suất định mức ít nhất $\qty{0.5}{W}$. Các điện trở là phần thêm vào bộ dụng cụ trong kế hoạch của tập này. Một nhiệt kế cho căn phòng, và máy quang phổ điện thoại của @lab:cri-phone-spectrometer. Nếu bạn không có bộ dụng cụ, hãy làm phần phân tích với bản ghi mẫu bên dưới.

*Lắp đặt.* Nối các pin, một điện trở $R_\mathrm{s}$ và bóng đèn thành một vòng, @fig:bbr-filament-circuit. Dòng điện là hiệu điện thế $V_\mathrm{s}$ giữa hai đầu điện trở chia cho $R_\mathrm{s}$. Đo hiệu điện thế $V_\mathrm{b}$ với các que đo đặt trên các tiếp điểm của đui đèn, không đặt trên các dây. Khi đó điện trở của các dây không nằm trong số đọc. Với một đồng hồ vạn năng, đo hai hiệu điện thế lần lượt. Vôn kế lấy dòng điện nhỏ hơn $\qty{1}{\micro A}$, mà bạn có thể bỏ qua.

::: figure fig:bbr-filament-circuit {fig=q1-03-filament-circuit width=0.5}
Mạch của bài thực hành. Dòng điện là $I = V_\mathrm{s}/R_\mathrm{s}$, và điện trở của dây tóc là $R_\mathrm{f} = V_\mathrm{b}/I$.
:::

*Các bước.*

1. Đọc nhiệt độ của căn phòng. Để bóng đèn tắt vài phút trước phép đo khi nguội.
2. Điện trở khi nguội: dùng một pin và điện trở $\qty{220}{\ohm}$. Dòng điện khoảng $\qty{7}{mA}$, và nó làm nóng dây tóc khoảng $\qty{0.2}{K}$, làm $R_\mathrm{f}$ thay đổi 0,1 phần trăm. Đọc $V_\mathrm{s}$, và $V_\mathrm{b}$ trên thang $\qty{200}{mV}$. Không dùng thang ôm của đồng hồ. Các que đo và các tiếp điểm của nó thêm khoảng $\qty{0.2}{\ohm}$, một phần ba điện trở của dây tóc nguội.
3. Các mức đặt nóng: với một pin, dùng $R_\mathrm{s} = \qty{4.7}{\ohm}$, $\qty{2.2}{\ohm}$ và $\qty{1.0}{\ohm}$ (các mức 1 đến 3). Với hai pin, dùng cùng ba điện trở đó (các mức 4 đến 6). Ở mỗi mức, chờ 10 giây rồi đọc $V_\mathrm{b}$ và $V_\mathrm{s}$.
4. Ở các mức 4, 5 và 6, chụp một ảnh bóng đèn qua máy quang phổ. Khóa độ phơi sáng, và làm nó ngắn hơn cho các mức sáng hơn để không phần nào của dải bị trắng. Không di chuyển điện thoại, chụp thêm một ảnh đèn huỳnh quang để hiệu chuẩn.
5. Từ mỗi ảnh, đọc độ sáng theo số đếm tại $\qty{450}{nm}$, $\qty{500}{nm}$, $\qty{550}{nm}$, $\qty{600}{nm}$ và $\qty{650}{nm}$. Dùng sự hiệu chuẩn của @lab:cri-phone-spectrometer.

*Phân tích.*

1. Lấy $R_{295}$ từ các số đọc khi nguội. Nếu căn phòng không ở $\qty{295}{K}$, dùng tỉ số với $R'$ ở nhiệt độ của căn phòng trong @eq:bbr-filament-ratio.
2. Với mỗi mức, tính $I$, $R_\mathrm{f}$, $R_\mathrm{f}/R_{295}$ và $P = V_\mathrm{b}I$. Tìm $T$ từ bảng như trong @ex:bbr-filament-lookup.
3. Làm khớp một đường thẳng với $\ln P$ theo $\ln T$ bằng bình phương tối thiểu. Tìm hệ số góc của nó và sai số chuẩn của hệ số góc (math3:P2, Chương 10).
4. Cho các phổ: nếu $c_2/(\lambda T)$ lớn, định luật Wien @eq:bbr-wien-law đúng thay cho định luật Planck. Một số đọc là $N = K(\lambda)\,t\,\varepsilon_\lambda B_\lambda(T)$, trong đó $K(\lambda)$ là đáp ứng của camera, $t$ là thời gian phơi sáng và $\varepsilon_\lambda$ là hệ số phát xạ tại bước sóng $\lambda$. Với các mức 6 và 4 tại cùng một bước sóng,
$$
\ln\frac{N_6}{N_4} = \ln\frac{t_6\,\varepsilon_{\lambda,6}}{t_4\,\varepsilon_{\lambda,4}} + \frac{c_2}{\lambda}\left(\frac{1}{T_4} - \frac{1}{T_6}\right).
$$ {#eq:bbr-filament-spectra}
Đáp ứng của camera triệt tiêu. Cho hệ số phát xạ tại mỗi bước sóng thay đổi theo nhiệt độ với cùng một thừa số. Khi đó số hạng thứ nhất không phụ thuộc vào $\lambda$, và $\ln(N_6/N_4)$ theo $1/\lambda$ là một đường thẳng có hệ số góc $c_2(1/T_4 - 1/T_6)$. Với $T_6$ từ điện trở, hệ số góc cho $T_4$.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo. Chúng đến từ mô hình một bóng đèn có dây tóc tuân theo bảng của Forsythe và Worthing. Dây tóc của mô hình có đường kính $\qty{39.9}{\micro m}$ và chiều dài $\qty{1.573}{cm}$. Trong mô hình, các dây dẫn lấy 11,5 phần trăm công suất tại $\qty{1497}{K}$ và 2,7 phần trăm tại $\qty{2243}{K}$. Mỗi số đọc có sai số ngẫu nhiên 0,2 phần trăm, và mỗi pin cho $\qty{1.55}{V}$ với điện trở trong $\qty{0.15}{\ohm}$. Bóng đèn của bạn khác: hãy dùng các số đọc của riêng bạn.

Các số đọc khi nguội, với căn phòng ở $\qty{295}{K}$: $V_\mathrm{s} = \qty{1.543}{V}$ giữa hai đầu điện trở $\qty{220}{\ohm}$, nên $I = \qty{7.014}{mA}$, và $V_\mathrm{b} = \qty{4.87}{mV}$. Khi đó $R_{295} = 4{,}87 \times 10^{-3} \times 220/1{,}543 = 0{,}69436\ \Omega$.

| Mức | $R_\mathrm{s}$ ($\Omega$) | $V_\mathrm{b}$ (V) | $V_\mathrm{s}$ (V) | $I$ (A) | $R_\mathrm{f}$ ($\Omega$) | $R_\mathrm{f}/R_{295}$ | $T$ (K) | $P$ (W) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 4,7 | 0,806 | 0,721 | 0,15340 | 5,2541 | 7,5668 | 1495,6 | 0,12364 |
| 2 | 2,2 | 1,110 | 0,410 | 0,18636 | 5,9561 | 8,5778 | 1661,3 | 0,20686 |
| 3 | 1,0 | 1,316 | 0,206 | 0,20600 | 6,3883 | 9,2003 | 1761,2 | 0,27110 |
| 4 | 4,7 | 1,843 | 1,185 | 0,25213 | 7,3098 | 10,5274 | 1972,3 | 0,46467 |
| 5 | 2,2 | 2,370 | 0,644 | 0,29273 | 8,0963 | 11,6600 | 2146,2 | 0,69376 |
| 6 | 1,0 | 2,681 | 0,316 | 0,31600 | 8,4842 | 12,2187 | 2231,5 | 0,84720 |

Phép khớp của $\ln P$ theo $\ln T$ cho hệ số góc $4{,}784 \pm 0{,}019$, @fig:bbr-filament-power. Các phần dư nhỏ hơn 0,009 và không có quy luật. Hệ số góc khác xa 4. Nó cũng nhỏ hơn giá trị 5,00 mà các công suất $W'$ của bảng cho riêng bức xạ trên cùng khoảng đó. Hiệu số là sự dẫn nhiệt đến các dây dẫn. Một thừa số không đổi trong mọi nhiệt độ, hoặc trong mọi công suất, làm dịch đường thẳng nhưng không làm thay đổi hệ số góc.

::: figure fig:bbr-filament-power {fig=q1-03-filament-power width=1}
Công suất của bóng đèn theo nhiệt độ của dây tóc, từ bản ghi mẫu mô phỏng, không phải một phép đo, trên các trục logarit. Phép khớp có hệ số góc 4,78 (liền). Các đường có hệ số góc 4 (đứt) và 5 (chấm) được vẽ qua giữa các điểm để so sánh.
:::

Các số đọc mô phỏng của máy quang phổ, theo số đếm, với các thời gian phơi sáng 1, 1/2 và 1/4 ở các mức 4, 5 và 6:

| $\lambda$ (nm) | 450 | 500 | 550 | 600 | 650 |
| --- | --- | --- | --- | --- | --- |
| mức 4 | 65 | 201 | 474 | 911 | 983 |
| mức 5 | 125 | 335 | 707 | 1231 | 1239 |
| mức 6 | 118 | 295 | 595 | 1010 | 970 |

Tại $\qty{650}{nm}$ và $\qty{2231}{K}$, $c_2/(\lambda T) = 9{,}92$, nên định luật Wien khác định luật Planck ít hơn 1 phần $10^4$. Các giá trị của $\ln(N_6/N_4)$ là 0,5963, 0,3837, 0,2274, 0,1032 và $-0{,}0133$, @fig:bbr-filament-spectra. Theo $1/\lambda$ tính bằng $\mu\mathrm{m}^{-1}$, chúng nằm trên một đường thẳng có hệ số góc $(0{,}8836 \pm 0{,}0145)\ \mu\mathrm{m}$. Với $c_2 = \qty{14388}{\micro m K}$ và $T_6 = \qty{2231.5}{K}$ từ điện trở, $1/T_4 = 1/T_6 + 0{,}8836/14388$, nên $T_4 = \qty{1963}{K}$ với độ bất định $\qty{4}{K}$ từ hệ số góc. Tỉ số của các mức 5 và 4 cho hệ số góc $(0{,}6214 \pm 0{,}0085)\ \mu\mathrm{m}$ và, với $T_5 = \qty{2146.2}{K}$, $T_4 = \qty{1964}{K}$. Điện trở đã cho $T_4 = \qty{1972.3}{K}$.

::: figure fig:bbr-filament-spectra {fig=q1-03-filament-spectra width=1}
Phổ của bóng đèn ở các mức 4, 5 và 6, các số đọc mô phỏng của máy quang phổ điện thoại, không phải các phép đo. Trái: các số đọc (chấm), và định luật Planck ở các nhiệt độ từ điện trở nhân với đáp ứng của camera mô hình, được co giãn theo các chấm bằng bình phương tối thiểu (đường cong). Sự sụt giảm trên $\qty{630}{nm}$ đến từ camera, không phải từ bóng đèn. Phải: $\ln(N_6/N_4)$ và $\ln(N_5/N_4)$ theo $1/\lambda$, với các đường thẳng của @eq:bbr-filament-spectra.
:::

*Kết quả.* Dây tóc của bản ghi mẫu chạy ở $\qty{1496}{K}$ đến $\qty{2232}{K}$ trên sáu mức. Công suất tăng theo $T^{4{,}78}$. Bức xạ đi theo $T^5$ vì hệ số phát xạ của vonfram tăng theo $T$, và sự dẫn nhiệt đến các dây dẫn làm hệ số góc nhỏ hơn. Các phổ cho $T_4$ trong phạm vi $\qty{10}{K}$ so với giá trị từ điện trở.

*Những điểm cần nghi ngờ.* Mô hình biết các nhiệt độ thật: 1496,7, 1663,8, 1757,3, 1971,0, 2147,8 và $\qty{2242.9}{K}$. Phép phân tích tìm được chúng trong phạm vi $\qty{4}{K}$, trừ mức 6, thấp hơn $\qty{11}{K}$. $V_\mathrm{s} = \qty{0.316}{V}$ của nó, đọc đến chữ số cuối cùng $\qty{1}{mV}$, có sai số làm tròn đến 0,3 phần trăm. Cùng với các sai số ngẫu nhiên, điện trở của nó ra thấp khoảng 0,6 phần trăm. Với $T_6$ thật, các phổ cho $T_4 = \qty{1971}{K}$. Một sai số của $T_6$ đi vào $T_4$ từ các phổ với thừa số $\mathrm{d}T_4/\mathrm{d}T_6 = (T_4/T_6)^2 = 0{,}77$.

Các sai số của các nhiệt độ có tương quan. Sai số 1 phần trăm của $R_{295}$ làm cả sáu thay đổi theo gần cùng một tỉ lệ. Nếu $R_{295}$ lớn quá 1 phần trăm, $T_4$ từ điện trở giảm $\qty{16.5}{K}$ và $T_6$ giảm $\qty{18.5}{K}$. $T_6$ thấp hơn làm $T_4$ từ các phổ giảm $\qty{14.3}{K}$. Hiệu của hai giá trị $T_4$ chỉ thay đổi $\qty{2.1}{K}$, và hệ số góc của $\ln P$ theo $\ln T$ thay đổi ở chữ số thứ năm. Nếu bạn coi các sai số là độc lập, bạn nhận được cả hai độ bất định quá lớn. Nhiệt độ phòng đi vào qua $R_{295}$: sai số $\qty{1}{K}$ của nó làm $R'$ thay đổi 0,44 phần trăm và $T$ thay đổi khoảng $\qty{7}{K}$.

Hai đầu dây tóc nguội hơn phần giữa, nên điện trở cho một nhiệt độ trung bình, thấp hơn nhiệt độ của phần giữa. Điều này quan trọng nhất ở các mức thấp, nơi các dây dẫn lấy nhiều công suất hơn. Bóng đèn cũ có dây tóc mảnh hơn, điều này làm $R_\mathrm{f}$ thay đổi nhưng không làm $R_\mathrm{f}/R_{295}$ thay đổi. Vonfram không tinh khiết có bảng khác. Các điện trở có dung sai 1 phần trăm. Sai số này đi vào $I$ và $P$, nhưng không đi vào tỉ số $R_\mathrm{f}/R_{295}$ của các mức dùng cùng một điện trở. Dưới mức 4 bóng đèn quá mờ đối với máy quang phổ.

*Bản ghi của bạn.* Làm cùng bảng đó với bóng đèn của bạn, và cùng đồ thị đó. Hệ số góc của bạn có nằm giữa 4 và 5 không? Hãy thử một bóng đèn có định mức khác. Dây tóc dày hơn so với chiều dài của nó mất phần công suất lớn hơn cho các dây dẫn.

::: safety
Chỉ dùng pin $\qty{1.5}{V}$, không bao giờ dùng nguồn điện lưới. Không bao giờ nối các pin mà trong vòng không có bóng đèn hoặc điện trở. Đoản mạch làm nóng các dây và có thể làm hỏng pin. Điện trở $\qty{4.7}{\ohm}$ nhận $\qty{0.3}{W}$ ở mức 4 và bị ấm lên. Thuỷ tinh của bóng đèn trở nên nóng. Đừng chạm vào nó khi đèn đang bật, và để nó nguội trước khi bạn thay đổi mạch.
:::
:::

Cùng phương pháp này dùng được cho mọi loại đèn. Forsythe và Worthing đã dùng nó để định mức các bóng đèn mà General Electric sản xuất. Ngày nay hoả kế so sánh hai màu, như các phổ ở đây làm, đo nhiệt độ của thép nóng chảy.
