---
title: Bài tập
source: content/T1-thermal-physics/06-engines/exercises.md
source_hash: "6e7acb78"
translator: agent
reviewed_by: ""
---

## Động cơ và chu trình

::: exercise exr:eng-diagram {level=1 kind=computation}
Mỗi chu trình, một động cơ lấy \qty{1200}{J} từ nguồn nóng và nhả \qty{900}{J} cho nguồn lạnh. (a) Tìm công sinh ra trong mỗi chu trình. (b) Tìm hiệu suất của động cơ. (c) Động cơ chạy 40 chu trình mỗi giây. Tìm công suất của nó, và nhiệt lượng nó nhả cho nguồn lạnh mỗi giây.
:::

::: exercise exr:eng-car-budget {level=1 kind=estimation}
Chạy đều ở \qty{100}{km/h}, một ô tô tốn \qty{6.0}{L} xăng cho mỗi \qty{100}{km}. Lấy nhiệt lượng của một lít xăng là \qty{34}{MJ}. (a) Tìm công suất nhiên liệu mà động cơ đốt. (b) Động cơ có $\eta = 0{,}25$. Tìm công suất sinh công của nó và nhiệt lượng nó nhả ra mỗi giây. (c) Công đi đâu, và cuối cùng kết thúc ở đâu?
:::

::: exercise exr:eng-inventors {level=1 kind=context}
Hai nhà phát minh mang động cơ của mình tới cơ quan cấp bằng sáng chế. Mỗi chu trình, động cơ thứ nhất lấy \qty{1000}{J} từ nguồn nóng, sinh công \qty{1000}{J} và nhả \qty{100}{J} cho nguồn lạnh. Động cơ thứ hai chạy giữa \qty{400}{K} và \qty{300}{K}. Nó lấy \qty{1000}{J}, sinh công \qty{400}{J} và nhả \qty{600}{J} cho nguồn lạnh. (a) Động cơ thứ nhất vi phạm định luật nào? (b) Động cơ thứ hai có thoả mãn nguyên lí thứ nhất không? So hiệu suất của nó với @eq:eng-limit. (c) Trong hai lời khẳng định, lời nào chỉ bác bỏ được bằng định luật mà chương này coi là giả thiết?
:::

::: exercise exr:eng-watt-duty {level=2 kind=data source=thurston1878}
Thurston cho suất công của máy Newcomen là 105 nghìn pao-bộ cho mỗi pao than, và của máy tốt nhất của Watt là 320 nghìn [@thurston1878]. Lấy một pao-bộ bằng \qty{1.356}{J}, một pao bằng \qty{0.4536}{kg} và \qty{30}{MJ/kg} cho than. (a) Tìm hiệu suất của mỗi máy. (b) Watt đã cải tiến máy Newcomen lên bao nhiêu lần? (c) Nhà máy điện than ngày nay có $\eta = 0{,}34$. Tính suất công của nó theo pao-bộ cho mỗi pao than.
:::

## Chu trình Otto và chu trình Diesel

::: exercise exr:eng-otto-table {level=1 kind=computation}
(a) Tìm hiệu suất của chu trình Otto với không khí, $\gamma = 1{,}40$, cho $r = 6$, 8 và 12. (b) Hiệu suất tăng thêm bao nhiêu từ $r = 8$ đến $r = 12$? (c) Khí nóng trong động cơ thật có $\gamma$ gần 1,3 hơn. Tìm lại hiệu suất cho $r = 8$ và 12.
:::

::: exercise exr:eng-otto-states {level=2 kind=computation}
Một chu trình Otto với $r = 9$ nạp không khí ở \qty{300}{K} và \qty{100}{kPa}. Sự cháy làm khí nóng tới \qty{1800}{K}. Lấy $\gamma = 1{,}40$. (a) Tìm nhiệt độ và áp suất sau khi nén. (b) Tìm áp suất ở đỉnh chu trình, và nhiệt độ cùng áp suất ở cuối kì sinh công. (c) Tìm hiệu suất từ bốn nhiệt độ theo $1 - (T_4 - T_1)/(T_3 - T_2)$, và kiểm tra lại bằng @eq:eng-otto.
:::

::: exercise exr:eng-knock {level=1 kind=computation}
Hỗn hợp nhiên liệu và không khí vào động cơ xăng ở \qty{320}{K}. (a) Tìm nhiệt độ của nó sau khi bị nén đoạn nhiệt với $r = 8$, 10 và 12, với $\gamma = 1{,}40$. (b) Giải thích vì sao $r$ lớn hơn làm dễ kích nổ hơn. (c) Vì sao làm mát không khí trước khi vào động cơ lại có ích?
:::

::: exercise exr:eng-diesel-derive {level=3 kind=derivation}
Suy ra @eq:eng-diesel. Chu trình Diesel lí tưởng gồm một đường đoạn nhiệt từ $V_1$ tới $V_2 = V_1/r$, rồi nhận nhiệt ở áp suất không đổi từ $V_2$ tới $V_3 = \rho V_2$. Sau đó là một đường đoạn nhiệt từ $V_3$ trở về $V_1$, và nhả nhiệt ở thể tích không đổi $V_1$. (a) Viết $Q_\mathrm{h}$ và $Q_\mathrm{c}$ theo các nhiệt dung của @sec:cal-cp-cv. (b) Biểu diễn $T_2$, $T_3$ và $T_4$ theo $T_1$, $r$, $\rho$ và $\gamma$. (c) Tìm $\eta$, và chứng minh rằng nó trở thành @eq:eng-otto khi $\rho \to 1$.
:::

::: exercise exr:eng-diesel-numbers {level=2 kind=computation}
Một động cơ diesel có $r = 20$ và $\rho = 2{,}5$, nạp không khí ở \qty{300}{K}. Lấy $\gamma = 1{,}40$. (a) Tìm nhiệt độ ở các góc của chu trình. (b) Tìm hiệu suất của nó theo @eq:eng-diesel. (c) So sánh với chu trình Otto ở $r = 20$ và ở $r = 10$.
:::

## Chu trình Stirling và chu trình Carnot

::: exercise exr:eng-stirling-air {level=1 kind=computation}
Một chu trình Stirling lí tưởng đưa \qty{0.050}{mol} không khí đi giữa \qty{600}{K} và \qty{300}{K}, và giữa hai thể tích có tỉ số bằng 3. (a) Tìm công trong một vòng. (b) Tìm nhiệt lượng nhận vào trên đường đẳng nhiệt nóng, và hiệu suất khi có bộ hồi nhiệt hoàn hảo. (c) Khi không có bộ hồi nhiệt, nguồn nóng còn phải làm không khí nóng lên ở thể tích không đổi, với $C_V = \tfrac52 nR$. Tìm hiệu suất khi đó.
:::

::: exercise exr:eng-regenerator {level=2 kind=derivation}
(a) Chứng minh rằng với khí lí tưởng, nhiệt lượng khí nhả ra khi nguội ở thể tích không đổi $V_\mathrm{max}$ bằng nhiệt lượng khí cần để nóng lên ở thể tích không đổi $V_\mathrm{min}$. (b) Vì sao điều này không còn đúng nếu $C_V$ phụ thuộc vào thể tích? (c) Bộ hồi nhiệt là một tấm lưới nóng ở một đầu và lạnh ở đầu kia. Vì sao nó không được có cùng một nhiệt độ ở mọi chỗ?
:::

::: exercise exr:eng-carnot-steps {level=2 kind=computation}
Một chu trình Carnot đưa \qty{0.200}{mol} không khí, với $\gamma = 1{,}40$, đi giữa \qty{500}{K} và \qty{300}{K}. Đường đẳng nhiệt nóng đi từ \qty{2.0}{L} tới \qty{5.0}{L}. (a) Tìm thể tích ở hai góc còn lại. (b) Tìm $Q_\mathrm{h}$, $Q_\mathrm{c}$ và $W_\mathrm{out}$. (c) Tìm công khí sinh ra trên mỗi đường đoạn nhiệt, và chứng minh rằng hai công ấy triệt tiêu nhau.
:::

::: exercise exr:eng-carnot-hotter {level=1 kind=computation}
Một động cơ Carnot nhả nhiệt ở \qty{300}{K} và có $\eta = 0{,}25$. (a) Tìm nhiệt độ của nguồn nóng. (b) Nhiệt độ ấy phải tăng tới bao nhiêu để $\eta = 0{,}50$? (c) Nguồn lạnh phải ở nhiệt độ nào để $\eta = 1$?
:::

::: exercise exr:eng-ocean {level=2 kind=estimation}
Một nhà máy khai thác nhiệt năng của đại dương cho động cơ chạy giữa nước mặt ở \qty{25}{°C} và nước sâu ở \qty{5}{°C}. (a) Tìm hiệu suất Carnot và hiệu suất Curzon-Ahlborn của nó. (b) Nhà máy phát công suất điện \qty{100}{MW} với $\eta = 0{,}03$. Tìm nhiệt lượng mỗi giây nó lấy từ nước ấm và nhả vào nước lạnh. (c) Vì sao những nhà máy như vậy lại lớn và hiếm, dù nhiệt lượng của chúng không mất tiền?
:::

## Động cơ thật và nhà máy điện

::: exercise exr:eng-heat-rates {level=1 kind=data source=eia2025}
Suất tiêu hao nhiệt đo khi thử năm 2025 là 10040 Btu cho mỗi kilôoát giờ với nhà máy điện than và 7535 với chu trình hỗn hợp. Với nhà máy điện hạt nhân là 10443, còn với tuabin khí chạy riêng là 10975 [@eia2025]. Một kilôoát giờ bằng 3412,14 Btu. (a) Tìm hiệu suất của mỗi loại. (b) Xếp hạng chúng. (c) Vì sao tuabin khí chạy riêng lại kém hơn chu trình hỗn hợp có chứa nó?
:::

::: exercise exr:eng-combined-three {level=2 kind=computation}
(a) Dùng @eq:eng-combined để tìm hiệu suất của tuabin khí với $\eta_1 = 0{,}38$ ghép với chu trình hơi nước với $\eta_2 = 0{,}33$. (b) Một tuabin khí có $\eta_1 = 0{,}40$. $\eta_2$ phải bằng bao nhiêu để cả cặp đạt 0,60? (c) Chứng minh rằng @eq:eng-combined có thể viết thành $1 - \eta = (1 - \eta_1)(1 - \eta_2)$, và giải thích bằng lời.
:::

::: exercise exr:eng-ca-derive {level=3 kind=derivation}
Suy ra @eq:eng-ca cho một động cơ lí tưởng bên trong. Nhiệt chảy từ nguồn nóng vào khí ở $T_1$ với tốc độ $K(T_\mathrm{h} - T_1)$, và từ khí ở $T_2$ ra nguồn lạnh với tốc độ $K(T_2 - T_\mathrm{c})$. Bên trong, động cơ là một động cơ Carnot chạy giữa $T_1$ và $T_2$, nên $T_2 = (1 - \eta)T_1$. (a) Dùng hai tốc độ và @eq:eng-carnot-ratio để tìm $T_1$ theo $\eta$. (b) Chứng minh rằng công suất là $P = \tfrac12 K\,(T_\mathrm{h} + T_\mathrm{c} - uT_\mathrm{h} - T_\mathrm{c}/u)$ với $u = 1 - \eta$. (c) Tìm $u$ cho công suất lớn nhất, và từ đó suy ra $\eta_\mathrm{CA}$.
:::

::: exercise exr:eng-ca-stations {level=2 kind=data source=curzon1975}
(a) Từ các nhiệt độ, kiểm tra giới hạn Carnot và giới hạn Curzon-Ahlborn của ba nhà máy ở @tbl:eng-ca. (b) Một nhà máy điện than hiện đại tạo hơi nước ở \qty{600}{°C} và làm mát ở \qty{20}{°C}. Tìm hai giới hạn của nó. (c) Những nhà máy loại này tốt nhất đạt khoảng 0,45. Con số đó gần giới hạn Carnot hơn hay gần giới hạn Curzon-Ahlborn hơn?
:::

## Thực hành: động cơ Stirling đồ chơi

::: exercise exr:eng-lab-power {level=2 kind=data}
Dùng số đo mô phỏng của @lab:eng-stirling. Công lí tưởng trong một vòng là \qty{32.2}{mJ} ở $\Delta T = \qty{50}{K}$ và tỉ lệ với $\Delta T$. (a) Tìm công lí tưởng trong một vòng, và công suất lí tưởng, ở $t = 0$, 20 và \qty{50}{min}. (b) Trong đồ chơi này, toàn bộ công suất ấy dành cho ma sát. Vì sao công suất giảm nhanh hơn $\Delta T$? (c) Từ điểm dừng hẳn ở \qty{7.8}{K}, ước lượng công của ma sát khô trong một vòng.
:::

::: exercise exr:eng-cycle-program {level=2 kind=computation}
Viết một chương trình ngắn, bằng Go hay ngôn ngữ khác, đưa khối khí ở @fig:eng-otto-pv đi hết chu trình. (a) Trên mỗi đường đoạn nhiệt, cộng công $p\,\Delta V$ qua $k$ bước thể tích nhỏ theo quy tắc hình thang. Tìm nhiệt lượng ở hai bước thể tích không đổi từ $C_V$. (b) In ra $W_\mathrm{out}$, $Q_\mathrm{h} - Q_\mathrm{c}$ và $\eta$ với $k = 100$ và $k = 1000$, rồi so với @eq:eng-otto. (c) Khi $k$ tăng mười lần, sai số giảm đi bao nhiêu lần?
:::
