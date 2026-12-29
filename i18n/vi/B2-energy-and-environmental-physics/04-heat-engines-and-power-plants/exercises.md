---
title: Bài tập
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/exercises.md
source_hash: "8b7d2283"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy các bảng hơi nước từ @tbl:pwp-states, hoặc từ đề bài. Coi không khí là khí lí tưởng với $\gamma = 1{,}4$ nếu đề bài không nói khác. Một giá trị ghi là giá trị mô hình là một số tròn dùng cho mô hình, không phải một số đo.

## Giới hạn của một nhà máy điện

::: exercise exr:pwp-older-plant (Một nhà máy cũ hơn) {level=1 kind=computation}
Một nhà máy than cũ hơn tạo hơi nước ở $\qty{538}{°C}$ và làm mát nó bằng nước sông ở $\qty{30}{°C}$. Hiệu suất tịnh của nó là 36 phần trăm. (a) Tìm hiệu suất Carnot và hiệu suất Curzon-Ahlborn của nó. (b) Nhà máy đạt bao nhiêu phần của mỗi giới hạn?
:::

::: exercise exr:pwp-flame (Ngọn lửa than nóng đến đâu?) {level=2 kind=computation}
Đốt một mol cacbon trong không khí, $\mathrm{C} + \mathrm{O_2} \to \mathrm{CO_2}$, tỏa ra $\qty{393.5}{kJ}$ nhiệt. Coi không khí gồm $3{,}76$ mol nitơ cho mỗi mol oxi, một giá trị mô hình. Không có nhiệt nào thoát ra ngoài. Các bảng JANAF cho entanpi của một mol mỗi chất khí, tính từ $\qty{298.15}{K}$ [@chase1998].

| $T$ | $\mathrm{CO_2}$ | $\mathrm{N_2}$ |
| --- | --- | --- |
| $\qty{2400}{K}$ | $\qty{115.779}{kJ}$ | $\qty{70.640}{kJ}$ |
| $\qty{2500}{K}$ | $\qty{121.917}{kJ}$ | $\qty{74.296}{kJ}$ |

: Entanpi của một mol khí tính từ $\qty{298.15}{K}$, theo các bảng JANAF [@chase1998]. {#tbl:pwp-ex-flame}

(a) Tìm entanpi của lượng khí mà một mol cacbon tạo ra, ở mỗi nhiệt độ của bảng. (b) Tìm nhiệt độ của ngọn lửa, nội suy tuyến tính giữa hai hàng. (c) Tìm hiệu suất Carnot cho jun nhiệt đầu tiên rời ngọn lửa này, với nước sông ở $\qty{303.15}{K}$. (d) Trong một lò thật, khí bắt đầu ở gần $\qty{2160}{K}$. Coi nhiệt dung $C$ của nó không đổi. Khí nguội tới $\qty{303.15}{K}$ và trao toàn bộ nhiệt ấy cho một động cơ. Chứng minh rằng nó trao nhiệt ở nhiệt độ trung bình $\bar T = (T_\mathrm{h} - T_\mathrm{c})/\ln(T_\mathrm{h}/T_\mathrm{c})$, và tìm công lớn nhất cho mỗi jun. (e) Nêu một lí do khiến một lò thật nguội hơn đáp số của câu (b).
:::

::: exercise exr:pwp-hotter-steam (Hơi nóng hơn, ít công mất hơn) {level=2 kind=computation}
Nhiệt rời khí của ngọn lửa khi khí vẫn ở $\qty{2160}{K}$, và truyền sang hơi nước. Gần đó có nước sông ở $\qty{303.15}{K}$. (a) Tìm entropy sinh ra và công bị mất cho mỗi jun khi hơi ở $\qty{620}{°C}$. (b) Làm lại với hơi ở $\qty{760}{°C}$. (c) So sánh với $\qty{0.221}{J}$ của hơi ở $\qty{565}{°C}$ trong Mục 1, và cho biết hơi nóng hơn được lợi gì.
:::

::: exercise exr:pwp-heating-values (Hai nhiệt trị) {level=1 kind=computation}
Thiết kế cận tới hạn của @tbl:pwp-plants có hiệu suất tịnh 0,386 tính theo nhiệt trị cao của than và 0,401 tính theo nhiệt trị thấp. (a) Tìm tỉ số giữa nhiệt trị cao và nhiệt trị thấp. (b) Một nhà máy mới đốt cùng loại than và công bố 45 phần trăm tính theo nhiệt trị thấp. Tìm hiệu suất của nó tính theo nhiệt trị cao.
:::

## Chu trình Rankine

::: exercise exr:pwp-pump-25 (Máy bơm cho hơi siêu tới hạn) {level=1 kind=computation}
Một nhà máy siêu tới hạn bơm nước từ bình ngưng ở $\qty{10}{kPa}$ lên $\qty{25}{MPa}$. Lấy $v = \qty{0.00101027}{m^3/kg}$. (a) Tìm công của một máy bơm lí tưởng. (b) Tuabin lí tưởng của cùng chu trình sinh $\qty{1479.0}{kJ/kg}$. Bao nhiêu phần công ấy dùng để chạy máy bơm?
:::

::: exercise exr:pwp-cold-sea (Nhà máy bên biển lạnh) {level=2 kind=computation}
Nhà máy của @ex:pwp-rankine chuyển đến bên một vùng biển lạnh, và bình ngưng của nó giờ chạy ở $\qty{5}{kPa}$. Với nước sôi ở $\qty{5}{kPa}$, các bảng hơi nước cho $T = \qty{32.87}{°C}$, $v_\mathrm{l} = \qty{0.00100533}{m^3/kg}$, $h_\mathrm{l} = \qty{137.75}{kJ/kg}$, $h_\mathrm{v} = \qty{2560.73}{kJ/kg}$, $s_\mathrm{l} = \qty{0.4762}{kJ/(kg K)}$ và $s_\mathrm{v} = \qty{8.3938}{kJ/(kg K)}$ [@lemmon2026]. Lò hơi vẫn tạo hơi ở $\qty{10}{MPa}$ và $\qty{500}{°C}$. (a) Tìm phần hơi ở cửa ra của tuabin. (b) Tìm công của máy bơm, công của tuabin và nhiệt cấp vào. (c) Tìm hiệu suất, và so sánh với @ex:pwp-rankine.
:::

::: exercise exr:pwp-600 (Hơi ở 600 °C) {level=1 kind=computation}
Lò hơi của @ex:pwp-rankine được đổi để tạo hơi ở $\qty{600}{°C}$, vẫn ở $\qty{10}{MPa}$. Ở đó các bảng cho $h_3 = \qty{3625.76}{kJ/kg}$ và $s_3 = \qty{6.9045}{kJ/(kg K)}$ [@lemmon2026]. Bình ngưng vẫn ở $\qty{10}{kPa}$. (a) Tìm phần hơi và entanpi ở cửa ra của tuabin. (b) Tìm hiệu suất. (c) Tìm nhiệt độ trung bình của nhiệt cấp vào.
:::

::: exercise exr:pwp-reheat (Quá nhiệt trung gian trên giản đồ) {level=2 kind=data}
@fig:pwp-ex-reheat vẽ chu trình của @ex:pwp-rankine có quá nhiệt trung gian. Hơi rời lò hơi ở trạng thái 3 và giãn nở xuống $\qty{2}{MPa}$ ở trạng thái 4. Nó trở lại lò hơi và được nung tới $\qty{500}{°C}$ ở trạng thái 5. Sau đó nó giãn nở xuống bình ngưng ở trạng thái 6. Các bảng cho $h_4 = \qty{2930.74}{kJ/kg}$, $h_5 = \qty{3468.24}{kJ/kg}$ và $s_5 = \qty{7.4337}{kJ/(kg K)}$ [@lemmon2026]. Lấy các trạng thái khác từ @tbl:pwp-states. (a) Đọc nhiệt độ của trạng thái 4 trên hình. (b) Tìm phần hơi và entanpi ở trạng thái 6. (c) Tìm công của hai tuabin, nhiệt cấp vào và hiệu suất. (d) Quá nhiệt trung gian được lợi gì, và không được lợi gì?
:::

::: figure fig:pwp-ex-reheat {fig=b2-04-ex-reheat width=0.81}
Chu trình Rankine lí tưởng của @ex:pwp-rankine có quá nhiệt trung gian ở $\qty{2}{MPa}$ lên $\qty{500}{°C}$, trên giản đồ nhiệt độ và entropy, lấy từ các bảng nước của NIST [@lemmon2026]. Các số đánh dấu các trạng thái của @exr:pwp-reheat.
:::

::: exercise exr:pwp-netl-chain (Từ than đến lưới điện) {level=1 kind=computation}
Nghiên cứu thiết kế cho suất tiêu hao nhiệt $\qty{7770}{kJ/(kW h)}$ của chu trình hơi trong tổ máy cận tới hạn [@netl2019, p. 376]. Đó là nhiệt của hơi cho mỗi kilôoát giờ điện phát ra. (a) Tìm hiệu suất của chu trình hơi. (b) Với lò hơi đạt 0,881 và $\qty{37}{MW}$ trong $\qty{687}{MW}$ dành cho nhà máy tự dùng, tìm hiệu suất tịnh. (c) Tìm hiệu suất tịnh nếu các quạt và máy bơm tốt hơn giảm phần tự dùng xuống $\qty{20}{MW}$, một giá trị mô hình.
:::

::: exercise exr:pwp-vietnam-coal (Than của một quốc gia) {level=2 kind=data}
Năm 2023, các nhà máy nhiệt điện than của Việt Nam nhận $\qty{1430323}{TJ}$ nhiệt chứa trong than [@unsd2025balances, p. 349]. Chúng phát ra $\qty{129.8}{TW h}$ điện [@owid2026energy]. (a) Tìm tỉ số giữa lượng điện và lượng nhiệt. (b) Cùng lượng điện ấy sẽ cần bao nhiêu phần lượng than nếu mọi nhà máy đều đạt 0,40? (c) Nêu hai lí do khiến tỉ số của câu (a) chỉ là gần đúng.
:::

## Tuabin khí

::: exercise exr:pwp-ratio-10 (Tỉ số áp suất nhỏ hơn) {level=1 kind=computation}
Một chu trình Brayton lí tưởng hút không khí ở $\qty{288.15}{K}$ với $r_p = 10$, và khí rời buồng đốt ở $\qty{1644}{K}$. (a) Tìm nhiệt độ sau máy nén và sau tuabin. (b) Tìm hiệu suất. (c) Tìm phần công của tuabin dùng để quay máy nén.
:::

::: exercise exr:pwp-cool-gas (Một tuabin chạy nguội) {level=2 kind=computation}
Mỗi cỗ máy của một tuabin khí mất 10 phần trăm, một giá trị mô hình. Máy nén cần $1/0{,}9$ công lí tưởng của nó, và tuabin sinh 0,9 công lí tưởng của nó. Không khí vào ở $\qty{288.15}{K}$ và $r_p = 20$. (a) Tìm hiệu suất khi khí ra khỏi buồng đốt ở $\qty{1644}{K}$. (b) Làm lại với khí ở $\qty{1200}{K}$. (c) Dựa vào công nén, giải thích vì sao khí nguội hơn mất nhiều hơn.
:::

::: exercise exr:pwp-best-ratio (Tỉ số áp suất tốt nhất) {level=3 kind=derivation}
Công có ích của mỗi kilôgam trong chu trình Brayton lí tưởng là $w = c_p[(T_3 - T_4) - (T_2 - T_1)]$. Cho $T_1$ và $T_3$ cố định. (a) Viết $w$ theo $k = T_2/T_1 = T_3/T_4$, và chứng minh rằng nó lớn nhất khi $k = \sqrt{T_3/T_1}$. (b) Chứng minh rằng khi đó $T_2 = T_4 = \sqrt{T_1 T_3}$, và suy ra @eq:pwp-best-ratio. (c) Chứng minh rằng công lớn nhất là $w = c_p T_1(\sqrt{T_3/T_1} - 1)^2$. (d) Với $T_1 = \qty{288.15}{K}$, tìm tỉ số tốt nhất, hiệu suất và $w/(c_p T_1)$ ở $\qty{1200}{K}$ và ở $\qty{1644}{K}$. Kiểm tra chúng trên @fig:pwp-ex-best-ratio.
:::

::: figure fig:pwp-ex-best-ratio {fig=b2-04-ex-best-ratio width=0.82}
Công có ích của mỗi kilôgam trong chu trình Brayton lí tưởng, tính theo đơn vị $c_p T_1$, theo tỉ số áp suất. Không khí vào ở $\qty{288.15}{K}$, và khí rời buồng đốt ở $\qty{1200}{K}$, $\qty{1373}{K}$ hoặc $\qty{1644}{K}$.
:::

::: exercise exr:pwp-exhaust-boiler (Lò hơi đặt trên đường khí thải) {level=2 kind=estimation}
Tuabin OGT5-4000F thải ra $\qty{724}{kg/s}$ khí ở $\qty{599}{°C}$ và đốt nhiên liệu với công suất $\qty{802}{MW}$ để phát ra $\qty{329}{MW}$ [@omterra2026ogt5]. Coi khí thải là nitơ, với $M = \qty{28.0}{g/mol}$. Các bảng JANAF cho entanpi của nó tính từ $\qty{298.15}{K}$ là $\qty{17.34}{kJ/mol}$ ở $\qty{872}{K}$ và $\qty{2.19}{kJ/mol}$ ở $\qty{373}{K}$ [@chase1998]. (a) Tìm nhiệt mà một lò hơi lấy từ khí thải nếu nó làm nguội khí xuống $\qty{100}{°C}$. (b) Một chu trình hơi biến một phần ba nhiệt ấy thành công, một giá trị mô hình. Tìm công đó, và hiệu suất của tuabin khí cùng chu trình hơi.
:::
