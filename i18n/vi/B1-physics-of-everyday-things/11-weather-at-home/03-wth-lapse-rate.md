---
title: Không khí bốc lên
source: content/B1-physics-of-everyday-things/11-weather-at-home/03-wth-lapse-rate.md
source_hash: "dc37898e"
translator: agent
reviewed_by: ""
---

Vào một buổi sáng nắng, mặt đất ấm lên nhanh hơn lớp không khí phía trên, và đến lượt lớp không khí sát mặt đất ấm lên. Không khí ấm nhẹ hơn không khí xung quanh, nên nó bốc lên thành những bọt khí mà diều hâu và tàu lượn cưỡi lên. Mỗi bọt khí nguội đi khi lên cao, và tới một độ cao nào đó một đám mây hiện ra trên đỉnh nó. Vì sao không khí bốc lên lại nguội đi, và nguội nhanh tới đâu? Câu trả lời cho ta độ cao chân mây từ hai con số ở mặt đất.

## Một khối khí

Hãy hình dung một khối không khí to bằng một ngôi nhà, đang bốc lên từ mặt đất ấm. Ta gọi nó là một [khối khí]{.idx}. Nó đủ lớn để không khí xung quanh chỉ trộn vào nó rất chậm. Không khí dẫn nhiệt kém, nên trong vài phút bốc lên, khối khí gần như không nhận và không mất nhiệt. Biến đổi của nó là đoạn nhiệt, theo nghĩa của T1 (@sec:hwk-pv-work).

Khi khối khí bốc lên, áp suất xung quanh nó giảm, khoảng $\qty{11}{Pa}$ cho mỗi mét (@sec:wth-air-pressure). Khối khí giãn ra cho cân bằng với áp suất đó, và khi lớn lên nó đẩy không khí xung quanh sang bên. Cú đẩy đó là công do khối khí thực hiện, và khi không có nhiệt đi vào, công này lấy từ nội năng của nó. Vậy khối khí nguội đi. @fig:wth-parcel phác quá trình bốc lên.

::: figure fig:wth-parcel {fig=b1-11-parcel width=0.85}
Một khối khí bốc lên từ mặt đất ấm. Áp suất xung quanh nó giảm, nên nó giãn ra và nguội đi. Ở chỗ nó đã nguội tới điểm sương, hơi nước trong nó ngưng tụ và mây hình thành. Hình vẽ không theo tỉ lệ.
:::

## Gradien đoạn nhiệt khô

Tốc độ đó suy ra từ T1. T1 đã thấy rằng một khí lí tưởng biến đổi mà không trao đổi nhiệt thì giữ $pV^\gamma$ không đổi (@eq:hwk-adiabat). Dùng phương trình trạng thái khí lí tưởng $pV = nRT$ để khử $V$, điều này có nghĩa là $T$ tỉ lệ với $p^{(\gamma - 1)/\gamma}$. Khi đó một thay đổi nhỏ của áp suất làm nhiệt độ thay đổi
$$ \frac{\mathrm{d}T}{T} = \frac{\gamma - 1}{\gamma}\,\frac{\mathrm{d}p}{p} . $$
Áp suất xung quanh khối khí giảm theo độ cao theo @eq:bol-hydrostatic, mà với không khí có một nhiệt độ thì có dạng $\mathrm{d}p/p = -Mg\,\mathrm{d}z/(RT)$. Khối khí và không khí xung quanh có nhiệt độ gần như nhau, nên hai $T$ triệt tiêu nhau:
$$ \mathrm{d}T = -\frac{\gamma - 1}{\gamma}\,\frac{Mg}{R}\,\mathrm{d}z . $$
Không khí khô chủ yếu là nitơ và ôxi, những phân tử hai nguyên tử có $\gamma = 7/5$. Vậy $(\gamma - 1)/\gamma = 2/7$, và nhiệt dung riêng đẳng áp của không khí khô là $c_p = 7R/(2M)$. Thừa số đứng trước $\mathrm{d}z$ là $g/c_p$. Tốc độ nguội đi của một khối khí khô khi bốc lên là [gradien đoạn nhiệt khô]{.idx}
$$ \Gamma_\mathrm{d} = -\frac{\mathrm{d}T}{\mathrm{d}z} = \frac{g}{c_p} . $$ {#eq:wth-dry-lapse}
Ở đây chữ "khô" chỉ có nghĩa là không có hơi nước ngưng tụ. Hơi nước trong khối khí làm $c_p$ tăng tới khoảng hai phần trăm, trong không khí ẩm của mùa hè Hà Nội.

Kết quả này có một ý nghĩa dễ hiểu về năng lượng. Viết lại, nó nói rằng $c_p T + gz$ giữ nguyên cho mỗi kilôgam của khối khí. Khối khí trả cho mỗi mét độ cao bằng nhiệt, với mức $g$ jun cho mỗi kilôgam [@wallace2006].

::: example ex:wth-dry-lapse (Khối khí nguội nhanh tới đâu)
Tìm gradien đoạn nhiệt khô, với $M = \qty{0.02896}{kg/mol}$ cho không khí khô.

*Ước lượng.* Nâng $\qty{1}{kg}$ lên $\qty{1}{km}$ cần khoảng $\qty{10}{kJ}$. Nếu năng lượng đó lấy từ không khí có nhiệt dung riêng gần $\qty{1}{kJ/(kg.K)}$, không khí nguội đi khoảng $\qty{10}{K}$.

*Lời giải.* Nhiệt dung riêng là
$$ c_p = \frac{7R}{2M} = \frac{3.5 \times \const{R}}{\qty{0.02896}{kg/mol}} = \qty{1005}{J/(kg.K)} . $$
Khi đó @eq:wth-dry-lapse cho
$$ \Gamma_\mathrm{d} = \frac{\qty{9.807}{m/s^2}}{\qty{1005}{J/(kg.K)}} = \qty{9.76e-3}{K/m} = \qty{9.76}{K/km} . $$

*Kiểm tra.* Các bảng cho $c_p = \qty{1004}{J/(kg.K)}$ với không khí khô [@wallace2006], nên mô hình phân tử hai nguyên tử đúng tốt. Một khối khí rời mặt đất ở $\qty{34}{°C}$ sẽ ở $\qty{24}{°C}$ khi lên cao một kilômét.
:::

## Điểm sương của khối khí bốc lên

Khối khí mang hơi nước của nó theo. Khi nó bốc lên, tỉ lệ số phân tử là nước giữ nguyên. Vậy theo @eq:gas-partial, áp suất hơi nước của nó giảm cùng nhịp với áp suất tổng. Áp suất hơi nước thấp hơn nghĩa là điểm sương thấp hơn. Vậy điểm sương của khối khí cũng giảm, nhưng chậm hơn nhiều so với nhiệt độ của nó.

Chậm tới đâu? Áp suất hơi nước giảm theo $\mathrm{d}\ln p_\mathrm{v}/\mathrm{d}z = -Mg/(RT)$, giống như áp suất. Điểm sương tuân theo $p_\mathrm{v} = p_\mathrm{s}(T_\mathrm{d})$. Theo công thức Magnus, $\ln p_\mathrm{s}$ tăng theo $T_\mathrm{d}$ với tốc độ $17{,}625 \times 243{,}04/(243{,}04 + T_\mathrm{d})^2$ cho mỗi kelvin. Chia tốc độ thứ nhất cho tốc độ thứ hai:
$$ \Gamma_\mathrm{dp} = -\frac{\mathrm{d}T_\mathrm{d}}{\mathrm{d}z} = \frac{Mg}{RT}\,\frac{(243.04 + T_\mathrm{d})^2}{17.625 \times 243.04} , $$ {#eq:wth-dew-lapse}
với $T$ là nhiệt độ của không khí tính bằng kelvin và $T_\mathrm{d}$ tính bằng độ C. Với điểm sương $\qty{24}{°C}$ trong không khí gần $\qty{27}{°C}$, $Mg/(RT) = \qty{1.138e-4}{m^{-1}}$ và thừa số thứ hai là $\qty{16.65}{K}$. Vậy $\Gamma_\mathrm{dp} = \qty{1.9}{K/km}$.

## Chân mây

Ở mặt đất, khối khí ấm hơn điểm sương của nó một lượng $T - T_\mathrm{d}$. Khi nó bốc lên, khoảng cách này thu hẹp với tốc độ $\Gamma_\mathrm{d} - \Gamma_\mathrm{dp} = 9{,}76 - 1{,}9 = \qty{7.9}{K/km}$. Ở chỗ khoảng cách không còn, khối khí bão hoà. Hơi nước trong nó bắt đầu ngưng tụ trên những hạt bụi và muối nhỏ mà không khí luôn mang theo. Độ cao đó là **chân mây**:
$$ z_\mathrm{b} = \frac{T - T_\mathrm{d}}{\Gamma_\mathrm{d} - \Gamma_\mathrm{dp}} \approx \qty{125}{m/K} \times (T - T_\mathrm{d}) . $$ {#eq:wth-cloud-base}
Thừa số $1/\qty{7.9}{K/km}$ bằng $\qty{127}{m/K}$ với điểm sương $\qty{24}{°C}$, và bằng $\qty{125}{m/K}$ với điểm sương $\qty{10}{°C}$. Các nhà khí tượng làm tròn nó thành $\qty{125}{m/K}$ [@lawrence2005]. Đây chính là quy tắc ở đầu chương.

::: example ex:wth-cloud-base (Chân mây của một buổi chiều nóng)
Không khí ở mặt đất có nhiệt độ $\qty{32}{°C}$ và điểm sương $\qty{24}{°C}$. Chân của các đám mây tích cao bao nhiêu?

*Ước lượng.* Khoảng cách $\qty{8}{K}$ thu hẹp với tốc độ khoảng $\qty{8}{K}$ mỗi kilômét, nên chân mây ở gần $\qty{1}{km}$.

*Lời giải.* Theo @eq:wth-cloud-base, $z_\mathrm{b} = \qty{125}{m/K} \times \qty{8}{K} = \qty{1000}{m}$. Với các tốc độ của mục này, $z_\mathrm{b} = \qty{8}{K}/(\qty{7.87}{K/km}) = \qty{1.02}{km}$.

*Kiểm tra.* Ở $\qty{1.02}{km}$, khối khí có nhiệt độ $32 - 9{,}76 \times 1{,}02 = \qty{22.0}{°C}$, và điểm sương của nó là $24 - 1{,}9 \times 1{,}02 = \qty{22.1}{°C}$. Hai giá trị khớp nhau trong phạm vi làm tròn. @fig:wth-crossing vẽ hai đường này.
:::

::: figure fig:wth-crossing {fig=b1-11-crossing width=0.85 interactive=wth-parcel}
Không khí rời mặt đất ở $\qty{32}{°C}$ với điểm sương $\qty{24}{°C}$. Khi nó bốc lên, nhiệt độ giảm $\qty{9.76}{K/km}$ và điểm sương giảm $\qty{1.9}{K/km}$. Hai đường gặp nhau ở chân mây, $\qty{1.02}{km}$. Phía trên đó, khối khí không còn nguội theo gradien khô nữa (nét chấm chấm).
:::

Quy tắc này cũng trả lời dự đoán thứ hai ở đầu chương. Vào một buổi sáng nắng, không khí ở mặt đất gần điểm sương của nó, nên chân mây thấp. Khi ngày ấm dần, $T$ tăng còn $T_\mathrm{d}$ giữ nguyên, và chân mây cao lên. @tbl:wth-july5 theo dõi ngày 5 tháng 7 năm 2024 ở Nội Bài.

| Giờ địa phương | $T$ (°C) | $T_\mathrm{d}$ (°C) | Chân mây, theo bản tin (m) | Chân mây, theo @eq:wth-cloud-base (m) |
| --- | --- | --- | --- | --- |
| 8:00 | 27 | 26 | 213 | 125 |
| 10:00 | 31 | 26 | 488 | 625 |
| 11:30 | 33 | 26 | 792 | 875 |
| 12:00 | 33 | 25 | 975 | 1000 |
| 13:00 | 34 | 24 | 1250 | 1250 |
| 14:30 | 35 | 24 | 1402 | 1375 |
| 16:00 | 34 | 26 | 1097 | 1000 |

: Chân của lớp mây thấp nhất ở Nội Bài ngày 5 tháng 7 năm 2024 [@smith2011]. Cột cuối áp dụng @eq:wth-cloud-base cho nhiệt độ và điểm sương trong bản tin. Các bản tin cho độ cao theo hàng trăm foot, nên 1250 m là 4100 ft. {#tbl:wth-july5}

Từ cuối buổi sáng tới cuối buổi chiều, quy tắc lệch khỏi bản tin không quá $\qty{150}{m}$. Các bản tin làm tròn nhiệt độ tới độ nguyên, và riêng điều đó đã làm quy tắc bất định khoảng $\qty{50}{m}$, và nhiều nhất $\qty{125}{m}$.

## Mây của cả một năm

Một ngày đẹp chưa phải là một phép thử, nên hãy thử quy tắc trên cả một năm. @fig:wth-cloud-base lấy các bản tin của Nội Bài năm 2024 từ 13:00 tới 15:30, khi mặt đất nóng nhất. Nó giữ lại những bản tin có ít mây hoặc mây rải rác và không có mưa. Đó là những đám mây do các bọt khí bốc lên tạo ra. Có 1007 bản tin như vậy.

::: figure fig:wth-cloud-base {fig=b1-11-cloud-base width=1}
Chân của lớp mây thấp nhất theo $T - T_\mathrm{d}$ ở Nội Bài [@smith2011]. 1007 bản tin lấy từ 13:00 tới 15:30 trong năm 2024, với ít mây hoặc mây rải rác và không có mưa. Chấm xám: các bản tin, dàn ra một chút theo chiều ngang cho dễ nhìn. Chấm đen và thanh: giá trị trung bình và độ lệch chuẩn cho mỗi kelvin nguyên. Đường thẳng: quy tắc @eq:wth-cloud-base. Khi không có mây nào dưới $\qty{1500}{m}$, các bản tin không ghi mây nào, nên dải tô bóng phía trên độ cao đó không có bản tin nào.
:::

Các giá trị trung bình bám theo đường thẳng. Với khoảng cách $\qty{5}{K}$, chân mây trung bình là $\qty{701}{m}$, so với $\qty{625}{m}$ theo quy tắc. Với $\qty{8}{K}$, nó là $\qty{1042}{m}$, so với $\qty{1000}{m}$. Đường thẳng qua gốc khớp tốt nhất có hệ số góc $\qty{125}{m/K}$, và hệ số tương quan là $0{,}81$. Từng đám mây tản ra khoảng $\qty{170}{m}$ quanh giá trị trung bình. Quy tắc cho chân mây của một buổi chiều, không phải của từng đám mây.

Hai đầu của đồ thị cần chú ý. Ở các khoảng cách 12 và $\qty{13}{K}$, giá trị trung bình nằm dưới đường thẳng. Các bản tin chỉ cho chân mây dưới $\qty{1500}{m}$, còn mây cao hơn được tính là không có mây, nên mẫu bị mất các chân mây cao. Ở các khoảng cách 1 và $\qty{2}{K}$, giá trị trung bình nằm trên đường thẳng. Trong không khí ẩm như vậy, mây thấp còn hình thành theo những cách khác ngoài các bọt khí bốc lên. Và một khoảng cách $\qty{1}{K}$ theo độ nguyên có thể là bất cứ giá trị nào từ $0{,}5$ tới $\qty{1.5}{K}$. Giữa hai đầu này, quy tắc đúng tốt.

## Thám không

Mỗi ngày hai lần, một quả bóng bay lên từ trạm khí tượng Hà Nội. Nó mang một máy vô tuyến nhỏ báo về áp suất, nhiệt độ và điểm sương. Các lần thám không này được lưu trong một kho dữ liệu thế giới [@durre2018]. @fig:wth-sounding cho thấy hai lần trong số đó.

::: figure fig:wth-sounding {fig=b1-11-sounding width=1}
Hai lần thám không không khí trên Hà Nội [@durre2018]. (a) 7:00 ngày 15 tháng 7 năm 2024: nhiệt độ lên tới $\qty{18}{km}$ (nét liền), cùng với Khí quyển chuẩn Hoa Kỳ (nét đứt) [@ussa1976]. Điểm lạnh nhất, $\qty{-81.9}{°C}$ ở $\qty{17.8}{km}$, là đỉnh tầng đối lưu. (b) 19:00 ngày 5 tháng 7 năm 2024, $\qty{2}{km}$ thấp nhất: nhiệt độ (chấm đặc) và điểm sương (chấm rỗng). Các đường bắt đầu từ giá trị ở mặt đất, với gradien đoạn nhiệt khô và với @eq:wth-dew-lapse.
:::

Hình b kiểm tra hai tốc độ. Lúc 19:00 ngày 5 tháng 7, không khí ở mặt đất có nhiệt độ $\qty{31.0}{°C}$ và điểm sương $\qty{25.0}{°C}$. Ở mực $\qty{930}{hPa}$, cao $\qty{688}{m}$, quả bóng đo được $\qty{24.4}{°C}$. Gradien đoạn nhiệt khô dự đoán $\qty{24.3}{°C}$. Điểm sương ở đó là $\qty{23.1}{°C}$, so với $\qty{23.7}{°C}$ theo @eq:wth-dew-lapse. Sau một buổi chiều nóng, các bọt khí bốc lên đã khuấy kilômét thấp nhất tới gradien đoạn nhiệt khô. Không khí gần $\qty{700}{m}$ gần bão hoà. Với không khí này, quy tắc cho chân mây ở $\qty{750}{m}$.

Hình a cho thấy toàn bộ bề dày của lớp có thời tiết. Từ mặt đất tới đỉnh tầng đối lưu, không khí nguội đi trung bình khoảng $\qty{6}{K}$ cho mỗi kilômét, ít hơn gradien khô. Phía trên chân mây, một khối khí bốc lên tự làm ấm mình bằng ẩn nhiệt của nước ngưng tụ, nên nó nguội chậm hơn. @sec:wth-clouds sẽ bàn về gradien ẩm đó. Phía trên đỉnh tầng đối lưu, không khí lại ấm lên, và thời tiết dừng lại. Trên vùng nhiệt đới, đỉnh tầng đối lưu cao hơn và lạnh hơn so với trong khí quyển chuẩn, vốn là giá trị trung bình cho các vĩ độ trung bình.

::: check chk:wth-lapse
1. Một khối khí rời mặt đất ở $\qty{33}{°C}$ và bốc lên $\qty{1.5}{km}$ mà chưa tới điểm sương. Nhiệt độ của nó là bao nhiêu?
2. Không khí ở mặt đất có nhiệt độ $\qty{30}{°C}$ và điểm sương $\qty{22}{°C}$. Theo quy tắc, chân mây cao bao nhiêu?
3. Vì sao không khí trong một chai đậy kín không nguội đi khi bạn mang nó lên đồi, trong khi một khối khí bốc lên thì nguội đi?
:::
