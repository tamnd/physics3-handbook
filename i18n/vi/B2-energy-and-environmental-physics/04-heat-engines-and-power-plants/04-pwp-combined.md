---
title: Chu trình hỗn hợp
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/04-pwp-combined.md
source_hash: "2ebf22fd"
translator: agent
reviewed_by: ""
---

Tuabin khí của Mục 3 thải khí ra ở $\qty{599}{°C}$, nóng ngang hơi nước của một nhà máy than. Một nhà máy chu trình hỗn hợp cho khí thải ấy đi qua một lò hơi, gọi là lò hơi thu hồi nhiệt. Ở đó nó tạo hơi cho một chu trình Rankine giống chu trình của Mục 2. Chu trình hơi nước không đốt nhiên liệu riêng. Công của nó đến từ phần nhiệt mà tuabin khí lẽ ra đã vứt bỏ.

::: figure fig:pwp-combined {fig=b2-04-combined width=1 interactive=pwp-combined}
Một nhà máy chu trình hỗn hợp với một tuabin OGT5-4000F, các dòng tính bằng megaoát. Tuabin khí đốt nhiên liệu với công suất $\qty{802}{MW}$ và cho $\qty{329}{MW}$ công. Khí thải của nó đi qua lò hơi thu hồi nhiệt, lò làm nguội khí xuống khoảng $\qty{90}{°C}$, một giá trị giả định, và nhận vào khoảng $\qty{399}{MW}$. Tuabin hơi cho $\qty{156}{MW}$ và đưa phần còn lại tới bình ngưng. Các công suất ra là số liệu của nhà chế tạo [@omterra2026ogt5]. Các dòng khác được tìm trong bài. Trong hình động, người đọc chọn hiệu suất của tuabin khí, phần nhiệt của khí thải mà lò hơi nhận và hiệu suất của chu trình hơi nước.
:::

## Hiệu suất của cặp máy

T1 đã tìm hiệu suất của hai động cơ nối tiếp nhau (T1, @eq:eng-combined). Động cơ thứ nhất biến phần $\eta_1$ của nhiệt $Q_\mathrm{h}$ thành công. Phần còn lại, $(1 - \eta_1)Q_\mathrm{h}$, đi ra theo khí thải của nó. Trong một nhà máy thật, lò hơi không thể nhận hết phần ấy, vì khí thải phải rời ống khói khi còn ấm hơn không khí. Gọi $r$ là phần nhiệt của khí thải mà lò hơi nhận, và $\eta_2$ là phần mà chu trình hơi nước biến thành công trong số nhiệt nó nhận. Khi đó cặp máy có hiệu suất
$$ \eta = \eta_1 + r\,\eta_2\,(1 - \eta_1) . $$ {#eq:pwp-combined}
Với $r = 1$ đây là phương trình của T1.

::: definition def:pwp-combined-cycle (Chu trình hỗn hợp)
Một **chu trình hỗn hợp** là một tuabin khí có khí thải tạo hơi cho một chu trình hơi nước. Lò hơi thu hồi nhiệt nhận phần $r$ của nhiệt trong khí thải, và hiệu suất của cặp máy là $\eta = \eta_1 + r\,\eta_2\,(1 - \eta_1)$, với $\eta_1$ là hiệu suất của tuabin khí và $\eta_2$ là hiệu suất của chu trình hơi nước.
:::

::: example ex:pwp-combined (Một nhà máy với một tuabin khí)
Nhà chế tạo OGT5-4000F bán nó dưới dạng một nhà máy chu trình hỗn hợp với một tuabin khí và một tuabin hơi. Nhà máy cho $\qty{485}{MW}$ [@omterra2026ogt5]. Tìm hiệu suất của cặp máy và hiệu suất của chu trình hơi nước. Coi khí thải là nitơ, và cho nó rời ống khói ở $\qty{90}{°C}$.

*Kế hoạch.* Riêng tuabin khí cho $\qty{329}{MW}$ với hiệu suất 41 phần trăm. Tuabin hơi cho phần còn lại của $\qty{485}{MW}$ mà không cần thêm nhiên liệu. Nhiệt mà lò hơi nhận được suy ra từ entanpi của nitơ.

*Lời giải.* Tuabin khí đốt nhiên liệu với công suất $\qty{329}{MW}/0{,}41 = \qty{802}{MW}$, và $\qty{473}{MW}$ không biến thành công. Tuabin hơi cho $\qty{485}{MW} - \qty{329}{MW} = \qty{156}{MW}$. Vậy cặp máy có
$$ \eta = \frac{\qty{485}{MW}}{\qty{802}{MW}} = 0{,}604 . $$
Làm nguội nitơ từ $\qty{599}{°C}$ xuống $\qty{90}{°C}$ nhả ra $\qty{551}{kJ/kg}$ theo các bảng JANAF [@chase1998]. Với $\qty{724}{kg/s}$, con số đó là $\qty{399}{MW}$. Vậy $r = 399/473 = 0{,}84$, và chu trình hơi nước biến $\eta_2 = 156/399 = 0{,}39$ nhiệt của nó thành công. Để kiểm tra, @eq:pwp-combined cho $0{,}41 + 0{,}84 \times 0{,}39 \times 0{,}59 = 0{,}60$.

*Kiểm tra.* Nhà chế tạo cho nhà máy hiệu suất 61,0 phần trăm [@omterra2026ogt5], gần với 0,604 của ta. Chu trình hơi nước đạt khoảng 0,40 của chu trình đơn giản trong @ex:pwp-rankine. Cặp máy tốt hơn hẳn từng phần. Một tuabin khí 41 phần trăm và một nhà máy hơi nước 39 phần trăm cùng nhau đạt 60 phần trăm.
:::

Tuabin hơi thêm vào gần một nửa công của tuabin khí, mà không đốt gì cả. Vì thế một chu trình hỗn hợp làm ra mỗi đơn vị điện chỉ với khoảng hai phần ba lượng nhiên liệu của một tuabin khí chạy riêng.

## Vì sao ống khói vẫn ấm

Về nguyên tắc, lò hơi của một nhà máy than có thể làm nguội khói tới nhiệt độ của không khí mà nó hút vào. Lò hơi thu hồi nhiệt thì không thể, và lí do là sự sôi của nước.

Hãy theo khí và nước đi qua lò hơi theo hai chiều ngược nhau. Khí thải vào ở $\qty{599}{°C}$ và nguội dần khi nhả nhiệt. Nước từ bình ngưng vào lạnh và được đun nóng ở thể lỏng. Rồi nó sôi ở một nhiệt độ, và cuối cùng hơi được quá nhiệt. Nhiệt chỉ đi từ nóng sang lạnh, nên ở mỗi điểm của lò hơi khí phải nóng hơn nước. Chỗ chật nhất là nơi nước bắt đầu sôi. Ở đó khí vẫn phải nóng hơn nước sôi một chút. Các nhà thiết kế gọi hiệu số này là điểm thắt, và giữ nó ở gần $\qty{10}{K}$.

::: figure fig:pwp-pinch {fig=b2-04-pinch width=0.85}
Nhiệt độ của khí thải và của nước trong một lò hơi thu hồi nhiệt có một mức áp suất, theo nhiệt mà nước đã nhận. Khí thải của OGT5-4000F vào ở $\qty{599}{°C}$ bên phải và nguội dần sang trái. Nước vào ở $\qty{33}{°C}$, sôi ở $\qty{311}{°C}$ dưới áp suất $\qty{10}{MPa}$ và ra ở $\qty{565}{°C}$. Ở điểm thắt, khí nóng hơn nước sôi $\qty{10}{K}$. Khí ra ở $\qty{149}{°C}$. Các bảng hơi nước là các bảng của Mục 2 [@lemmon2026], và khí được coi là nitơ [@chase1998].
:::

Lấy một mức áp suất $\qty{10}{MPa}$ và hơi ở $\qty{565}{°C}$. Nước sôi ở $\qty{311}{°C}$, nên khí rời các ống sôi ở $\qty{321}{°C}$. Từ $\qty{599}{°C}$ xuống $\qty{321}{°C}$ khí nhả ra $\qty{223}{MW}$. Nhiệt đó làm sôi và quá nhiệt hơi, mà theo các bảng mỗi kilôgam hơi nhận $\qty{3539}{kJ/kg} - \qty{1408}{kJ/kg} = \qty{2131}{kJ/kg}$. Vậy lò tạo ra $\qty{104.5}{kg/s}$ hơi. Đun lượng nước ấy ở thể lỏng từ $\qty{33}{°C}$ tới điểm sôi tốn thêm $\qty{132}{MW}$, và nhiệt đó chỉ làm khí nguội tới $\qty{149}{°C}$. Phần còn lại lên ống khói.

Áp suất thấp hơn làm nước sôi ở nhiệt độ thấp hơn. Ở $\qty{2}{MPa}$ nước sôi ở $\qty{212}{°C}$, và khí ra ở $\qty{110}{°C}$. Lò hơi nhận nhiều nhiệt hơn, nhưng hơi kém hơn. Nhiệt của nó vào ở một nhiệt độ trung bình thấp hơn, và theo @eq:pwp-mean-temp chu trình của nó kém hiệu quả hơn. Với các cỗ máy lí tưởng, chu trình hơi nước ở $\qty{10}{MPa}$ biến 0,43 nhiệt của nó thành công, còn chu trình ở $\qty{2}{MPa}$ chỉ 0,37. Áp suất cao hơn thắng, nhưng chỉ hơn 7 phần trăm: $\qty{152}{MW}$ công so với $\qty{142}{MW}$.

| Áp suất lò hơi (MPa) | 2 | 4 | 8 | 10 |
| --- | --- | --- | --- | --- |
| Điểm sôi (°C) | 212 | 250 | 295 | 311 |
| Khí ra khỏi ống khói (°C) | 110 | 127 | 145 | 149 |
| Nhiệt nhận vào (MW) | 384 | 371 | 358 | 355 |
| Hiệu suất của chu trình hơi nước | 0,371 | 0,397 | 0,422 | 0,429 |
| Công của hơi (MW) | 142 | 148 | 151 | 152 |

: Một lò hơi thu hồi nhiệt có một mức áp suất trên khí thải của OGT5-4000F, $\qty{724}{kg/s}$ ở $\qty{599}{°C}$ [@omterra2026ogt5]. Hơi ra ở $\qty{565}{°C}$, điểm thắt là $\qty{10}{K}$ và bình ngưng ở $\qty{5}{kPa}$. Các cỗ máy là lí tưởng, và khí được coi là nitơ [@chase1998]. Hơi nước lấy từ các bảng của Mục 2 [@lemmon2026]. {#tbl:pwp-pressures}

Các nhà máy thật lấy cả hai cái lợi. Chúng đun sôi nước ở ba mức áp suất, mỗi mức trong một phần riêng của lò hơi. Áp suất cao tạo hơi tốt từ khí nóng nhất. Áp suất thấp nhận phần nhiệt còn lại gần ống khói. Nhà máy của @ex:pwp-combined có ba mức áp suất và quá nhiệt trung gian [@omterra2026ogt5]. Nhờ vậy nước bám sát nhiệt độ của khí dọc suốt lò hơi. Mục 1 đã chỉ ra rằng nhiệt đi qua một hiệu nhiệt độ lớn thì mất công, nên điều này có ý nghĩa.

## Giới hạn của cặp máy

Cặp máy nhận nhiệt trong buồng đốt của tuabin khí và nhả nhiệt trong bình ngưng của chu trình hơi nước. Giới hạn Carnot của nó do hai nhiệt độ ấy đặt ra. Với khí ở $\qty{1644}{K}$ và bình ngưng ở $\qty{306}{K}$, ứng với $\qty{5}{kPa}$, giới hạn đó là
$$ \eta_\mathrm{C} = 1 - \frac{\qty{306}{K}}{\qty{1644}{K}} = 0{,}814 . $$
Con số này cao hơn hẳn 0,638 của nhà máy than ở Mục 1. Tuabin khí có thể chạy nóng đến thế vì các cánh của nó được làm mát và khí nóng chỉ chạm vào chúng trong một khoảnh khắc. Các ống thép của lò hơi thì giữ hơi áp suất cao suốt hàng chục năm.

Mục 2 đã cho một thước đo tốt hơn. Một chu trình lí tưởng đạt $1 - T_\mathrm{c}/\bar T_\mathrm{h}$, với $\bar T_\mathrm{h}$ là nhiệt độ trung bình mà nó nhận nhiệt (@eq:pwp-mean-temp). Buồng đốt đun nóng không khí từ $\qty{678}{K}$ lên $\qty{1644}{K}$ ở áp suất không đổi. Với một chất khí có $c_p$ không đổi, nhiệt độ trung bình của phần nhiệt đó là
$$ \bar T_\mathrm{h} = \frac{T_3 - T_2}{\ln(T_3/T_2)} = \frac{\qty{1644}{K} - \qty{678}{K}}{\ln(1644/678)} = \qty{1091}{K} . $$
Một cặp máy lí tưởng nhận toàn bộ nhiệt ở đó và nhả toàn bộ nhiệt ở $\qty{306}{K}$ đạt $1 - 306/1091 = 0{,}72$. Nhà máy thật đạt 0,60. Các cỗ máy mất một phần công, ống khói lấy một phần nhiệt, và hơi nhận nhiệt từ khí thải qua những hiệu nhiệt độ.

Hiệu suất thuận nghịch trong của Mục 1 cho $1 - \sqrt{306/1644} = 0{,}569$ với cùng các nhiệt độ. Nhà máy vượt con số đó. Mô hình ấy là một ước đoán khá tốt cho một động cơ đơn lẻ ở công suất lớn nhất, chứ không phải một cận (@def:pwp-endoreversible). Một chu trình hỗn hợp không được thiết kế để cho công suất lớn nhất ở một nhiệt độ. Nó được thiết kế để phí ít nhiệt ở mỗi bước.

## Kỉ lục và các nhà máy của Việt Nam

Hiệu suất cao nhất của một chu trình hỗn hợp từng được ghi nhận mà chúng tôi tìm thấy, tính đến năm 2026, là của Keadby 2, ở miền bắc nước Anh. Nhà máy có một tuabin khí OGT5-9000HL, tuabin nén không khí lên 24 lần áp suất của không khí bên ngoài và thải khí ra ở $\qty{670}{°C}$ [@omterra2026hl]. Nhà máy cho $\qty{849.45}{MW}$ với hiệu suất 64,18 phần trăm, một kỉ lục được xác nhận vào tháng 5 năm 2024 [@omterra2024keadby]. Nhà chế tạo không nói công suất ấy là công suất thô hay công suất tịnh. Các nhà chế tạo tuabin khí tính hiệu suất theo nhiệt trị thấp của khí, nên con số này nhiều khả năng cũng tính như vậy. Nhà máy đốt khí với công suất $\qty{849.45}{MW}/0{,}6418 = \qty{1324}{MW}$. Một tuabin khí chạy nóng hơn biến nhiều nhiệt hơn thành công ngay ở động cơ thứ nhất, và để lại khí thải nóng hơn cho hơi tốt hơn.

Các nhà máy điện khí của Việt Nam nằm gần bờ biển ở miền Nam, nơi các đường ống từ các mỏ khí ngoài khơi vào bờ. Cụm lớn nhất ở Phú Mỹ, về phía đông nam trung tâm Thành phố Hồ Chí Minh. Phú Mỹ là một phần của thành phố từ tháng 7 năm 2025, khi thành phố sáp nhập tỉnh Bà Rịa-Vũng Tàu. Năm 2023 các nhà máy điện của Việt Nam đốt $\qty{190374}{TJ}$ khí thiên nhiên [@unsd2025balances, p. 349] và làm ra $\qty{26.36}{TW h}$ điện từ khí [@owid2026energy]. Đó là $\qty{94896}{TJ}$, nên
$$ \frac{\qty{94896}{TJ}}{\qty{190374}{TJ}} = 0{,}50 . $$
Đây là một con số thô, tính theo nhiệt trị thấp, và nó thấp hơn kỉ lục rất nhiều. Phần lớn các nhà máy đã cũ, nhiều nhà máy chạy dưới tải đầy đủ, và không khí ở miền Nam nóng. Mục 6 đo hai trong các ảnh hưởng này, tải và cái nóng của không khí, trong dữ liệu của các nhà máy thật.

::: check chk:pwp-combined
1. Một tuabin khí 38 phần trăm cấp khí thải cho một chu trình hơi nước 35 phần trăm, và lò hơi nhận toàn bộ khí thải. Tìm hiệu suất của cặp máy.
2. Làm lại với một lò hơi nhận 85 phần trăm nhiệt của khí thải.
3. Vì sao khí không thể rời lò hơi thu hồi nhiệt ở nhiệt độ của không khí?
4. Tìm giới hạn Carnot của một cặp máy với khí ở $\qty{1800}{K}$ và bình ngưng ở $\qty{300}{K}$.
:::
