---
title: Bài tập
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/exercises.md
source_hash: "d25d88a7"
translator: agent
reviewed_by: ""
---

Hãy ghi mỗi đáp án với số chữ số có nghĩa như dữ liệu. Giá trị ghi là giá trị mô hình là số tròn dùng cho mô hình, không phải kết quả đo. Trừ khi bài cho giá trị khác, hãy lấy $g = \qty{9.81}{m/s^2}$, $R = \qty{8.314}{J/(mol K)}$, $M = \qty{0.0290}{kg/mol}$ cho không khí và $M = \qty{0.018015}{kg/mol}$ cho nước. Với nước, hãy lấy $c = \qty{4184}{J/(kg K)}$, $L_\mathrm{f} = \qty{334}{kJ/kg}$ và $L_\mathrm{v} = \qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$.

## Áp suất của không khí

::: exercise exr:bol-lift (Ù tai trong thang máy nhanh) {level=1 kind=computation}
Một thang máy đưa bạn lên $\qty{300}{m}$ trong một tòa tháp cao, chưa tới một phút. (a) Coi khối lượng riêng của không khí là không đổi, $\qty{1.225}{kg/m^3}$, và dùng @eq:bol-hydrostatic để tìm độ giảm áp suất. (b) Độ giảm này bằng bao nhiêu phần của áp suất ở mặt đất? (c) Màng nhĩ có diện tích khoảng $\qty{0.65}{cm^2}$, đây là giá trị mô hình. Hãy tìm lực tác dụng lên nó trước khi không khí trong tai kịp cân bằng.
:::

::: exercise exr:bol-bag (Gói bim bim) {level=1 kind=computation}
Một gói bim bim được hàn kín ở Hà Nội, ở $\qty{101.20}{kPa}$ và $\qty{30}{°C}$, với $\qty{0.80}{L}$ không khí. Gói được mang lên Đà Lạt, nơi khí quyển chuẩn cho $\qty{84.56}{kPa}$. Coi vỏ gói là lỏng, nên không khí bên trong có áp suất bằng bên ngoài. (a) Hãy tìm thể tích không khí ở Đà Lạt khi nhiệt độ không đổi. (b) Không khí ở Đà Lạt có nhiệt độ $\qty{20}{°C}$. Hãy tìm thể tích lúc này. (c) Với gói bim bim, độ cao hay sự lạnh đi quan trọng hơn?
:::

::: exercise exr:bol-scale-height (Độ cao thang) {level=2 kind=computation}
(a) Dùng @eq:bol-scale-height để tìm độ cao thang của không khí trên Hà Nội vào mùa hè, ở $\qty{303}{K}$. Làm như vậy cho Siberia vào mùa đông, ở $\qty{243}{K}$. (b) Khí quyển của Sao Hỏa phần lớn là cacbon điôxit, với $M = \qty{0.0440}{kg/mol}$, ở khoảng $\qty{210}{K}$, với $g = \qty{3.71}{m/s^2}$. Hãy tìm độ cao thang của nó. (c) Hãy giải thích bằng lời vì sao khí quyển lạnh hơn có độ cao thang nhỏ hơn.
:::

::: exercise exr:bol-trip (Điện thoại trên đường lên Đà Lạt) {level=2 kind=data}
Một học sinh đọc khí áp kế của điện thoại trên xe khách đi từ bờ biển lên Đà Lạt. Ở bảy điểm, bạn ấy ghi độ cao theo bản đồ và áp suất. Ở các độ cao 0, 250, 500, 750, 1000, 1250 và $\qty{1500}{m}$, điện thoại đọc được 100,54; 97,59; 94,64; 91,89; 89,17; 86,50 và $\qty{83.85}{kPa}$. Các số đọc này là mô phỏng, không phải đo. Chúng lấy từ khí quyển chuẩn vào một ngày áp suất thấp, có thêm một chút nhiễu.

(a) Dùng @eq:bol-isothermal với số đọc đầu và số đọc cuối để tìm độ cao thang. (b) Làm như vậy với khí quyển chuẩn, $\qty{101.325}{kPa}$ ở $\qty{0}{m}$ và $\qty{84.56}{kPa}$ ở $\qty{1500}{m}$. Vì sao kết quả nhỏ hơn $\qty{8435}{m}$? (c) @fig:bol-exr-trip so sánh các số đọc với khí quyển chuẩn. Các số đọc thấp hơn bao nhiêu phần, và điều này nói gì về thời tiết hôm đó? (d) Điện thoại có thể tìm ra độ cao của Đà Lạt từ số đọc cuối cùng không? Hãy giải thích.
:::

::: figure fig:bol-exr-trip {fig=b1-07-exr-trip width=0.8}
Các số đọc mô phỏng của khí áp kế điện thoại trên đường lên Đà Lạt (các chấm rỗng) theo độ cao trên bản đồ. Đường liền là áp suất của Khí quyển chuẩn Hoa Kỳ năm 1976 [@ussa1976]. Các số đọc không phải đo: chúng bằng áp suất chuẩn nhân 0,992, có thêm một chút nhiễu.
:::

## Nóng chảy, sôi, bay hơi

::: exercise exr:bol-meter (Nhiệt hóa hơi từ công tơ điện cắm) {level=2 kind=data}
Một ấm đun nước đặt trên cân nhà bếp, và phích cắm của nó đi qua một công tơ điện cắm. Nước sôi, và nắp ấm được giữ mở để ấm không tự ngắt. Trong $\qty{300}{s}$ sôi, công tơ đếm được $\qty{0.154}{kW.h}$, và khối lượng giảm từ $\qty{1.712}{kg}$ xuống $\qty{1.483}{kg}$. Các số đọc này là mô phỏng. (a) Hãy tìm năng lượng tính bằng jun và khối lượng nước đã sôi bay đi. (b) Hãy tìm $L_\mathrm{v}$ từ các số đọc này, và so sánh với $\qty{2256}{kJ/kg}$. (c) Nếu giá trị đúng là $\qty{2256}{kJ/kg}$, hãy tìm công suất trung bình mà ấm mất cho căn phòng khi đang sôi. (d) Vì sao phương pháp này cần nước sôi suốt thời gian đo, chứ không chỉ nóng?
:::

::: exercise exr:bol-iced-tea (Đá trong cốc trà) {level=1 kind=computation}
Một cốc chứa $\qty{0.30}{kg}$ trà ở $\qty{30}{°C}$. Coi trà là nước, và bỏ qua cái cốc và căn phòng. (a) Cần bao nhiêu nước đá ở $\qty{0}{°C}$ để đưa trà xuống $\qty{5}{°C}$? (b) Cần bao nhiêu nước ở $\qty{0}{°C}$ để làm được như vậy? (c) Vì sao nước đá tốt hơn nhiều như vậy?
:::

::: exercise exr:bol-sweat (Mồ hôi khi chạy) {level=2 kind=computation}
Một người chạy vào ngày nóng mất $\qty{1.0}{kg}$ mồ hôi mỗi giờ. Trên da, ở $\qty{34}{°C}$, nhiệt hóa hơi riêng là $\qty{2420}{kJ/kg}$ (@fig:bol-latent). (a) Hãy tìm công suất mà mồ hôi mang đi nếu tất cả đều bay hơi. (b) Vào ngày ẩm, 40 phần trăm mồ hôi nhỏ giọt xuống mà không bay hơi. Hãy tìm công suất lúc này. (c) Vì sao mồ hôi nhỏ giọt xuống không làm mát cơ thể?
:::

::: exercise exr:bol-puddle (Vũng nước khô dần) {level=2 kind=estimation}
Một vũng nước rộng $\qty{1.0}{m^2}$, sâu $\qty{2.0}{mm}$, khô hết trong $\qty{3.0}{h}$ trên một con phố ở $\qty{30}{°C}$. (a) Hãy tìm khối lượng nước. (b) Hãy tìm năng lượng làm nó bay hơi, với $L_\mathrm{v} = \qty{2430}{kJ/kg}$ ở $\qty{30}{°C}$. (c) Hãy tìm công suất trung bình trên mỗi mét vuông. (d) Hãy nêu hai nguồn có thể cung cấp năng lượng này.
:::

## Nhiệt độ sôi

::: exercise exr:bol-town (Thị trấn ở độ cao 1000 mét) {level=1 kind=computation}
Khí quyển chuẩn cho $\qty{89.88}{kPa}$ ở $\qty{1000}{m}$. (a) Dùng @eq:bol-cc-boiling, xuất phát từ $\qty{99.97}{°C}$ ở $\qty{101.325}{kPa}$ với $L_\mathrm{v} = \qty{2256}{kJ/kg}$, để tìm nhiệt độ sôi ở đó. (b) Dữ liệu cho $\qty{96.65}{°C}$. Phương trình lệch bao nhiêu? (c) Quy tắc $\qty{3.3}{K}$ mỗi kilômét cho giá trị nào?
:::

::: exercise exr:bol-slope (Nhiệt độ sôi gần mực nước biển) {level=2 kind=derivation}
(a) Từ @eq:bol-cc-slope, hãy chứng tỏ điều sau. Gần $T_1$ và $p_1$, một thay đổi nhỏ $\Delta p$ của áp suất làm nhiệt độ sôi thay đổi $\Delta T_\mathrm{b} = RT_1^2\,\Delta p/(L_\mathrm{v}Mp_1)$. (b) Hãy tính $\Delta T_\mathrm{b}/\Delta p$ theo kelvin trên kilôpascan ở $T_1 = \qty{373.12}{K}$ và $p_1 = \qty{101.325}{kPa}$. (c) Dữ liệu cho độ dốc $\qty{3.62}{kPa/K}$ ở $\qty{100}{°C}$. Giá trị này cho $\Delta T_\mathrm{b}/\Delta p$ bằng bao nhiêu, và vì sao hai giá trị khác nhau?
:::

::: exercise exr:bol-tiny-bubble (Bọt nhỏ đến đâu thì lớn lên được) {level=2 kind=computation}
Áp suất bên trong một bọt bán kính $r$ trong nước lớn hơn áp suất của nước xung quanh một lượng $2\gamma/r$. Gần $\qty{100}{°C}$, ta có $\gamma = \qty{0.0589}{N/m}$. (a) Với bán kính nào thì $2\gamma/r$ bằng một atmôtphe, $\qty{101.325}{kPa}$? (b) Trong một nồi ở mực nước biển, gần mặt nước, hơi trong một bọt như thế phải đạt hai atmôtphe. Dữ liệu cho nhiệt độ sôi $\qty{120.63}{°C}$ ở $\qty{202.65}{kPa}$. Điều này nói gì về nhiệt độ mà ở đó một bọt nhỏ như vậy có thể lớn lên? (c) Vì sao nước trong một cái nồi có vết xước sôi ở gần $\qty{100}{°C}$?
:::

::: exercise exr:bol-everest-tea (Pha trà trên Everest) {level=2 kind=computation}
Một nhà leo núi trên đỉnh Everest, nơi áp suất là $\qty{33.7}{kPa}$, làm tan tuyết ở $\qty{-10}{°C}$ để có $\qty{0.50}{kg}$ nước sôi. Lấy $c = \qty{2100}{J/(kg K)}$ cho nước đá. (a) Dùng @sec:bol-boiling-point để tìm nhiệt độ sôi ở đó. (b) Hãy tìm năng lượng biến tuyết thành nước sôi. (c) Bếp cho $\qty{1.5}{kW}$, và một nửa công suất đi vào nồi. Mất bao lâu? (d) Vì sao trà pha trên Everest bị nhạt?
:::

## Nồi áp suất

::: exercise exr:bol-valve (Nồi áp suất điện ở Đà Lạt) {level=1 kind=computation}
Một nồi áp suất điện không có quả nặng trên van. Một lò xo và một cảm biến giữ hơi ở áp suất dư $\qty{70}{kPa}$, một giá trị mô hình. (a) Ở Đà Lạt, khí quyển chuẩn cho $\qty{84.56}{kPa}$. Tìm áp suất bên trong. (b) Dùng @eq:bol-cc-boiling, xuất phát từ $\qty{99.97}{°C}$ ở $\qty{101.325}{kPa}$, để tìm nhiệt độ sôi bên trong. Dữ liệu cho $\qty{112.25}{°C}$. (c) Làm lại như vậy trên Phan Xi Păng, với $\qty{68.86}{kPa}$ bên ngoài, nơi dữ liệu cho $\qty{109.04}{°C}$. (d) Vì sao một nồi giữ áp suất dư cố định lại mất bớt độ nóng khi lên núi?
:::

::: exercise exr:bol-cooker-egg (Luộc trứng bằng nồi áp suất trên Phan Xi Păng) {level=1 kind=computation}
Trên Phan Xi Păng, nồi áp suất của @ex:bol-cooker sôi ở $\qty{114.9}{°C}$. (a) Dùng @eq:cok-egg-time với $\tau = \qty{398.4}{s}$ để tìm khi nào tâm quả trứng của @ex:cok-egg-60 đạt $\qty{85}{°C}$, xuất phát từ $\qty{4}{°C}$. (b) So với $\qty{24.2}{min}$ trong nồi để hở trên Phan Xi Păng và $\qty{16.9}{min}$ trong nồi để hở ở $\qty{100}{°C}$.
:::

::: exercise exr:bol-flash (Mở nồi áp suất trên Phan Xi Păng) {level=2 kind=computation}
Một nồi áp suất trên Phan Xi Păng chứa $\qty{2.0}{kg}$ nước ở $\qty{114.9}{°C}$, và nắp của nó bị cố mở ra. Dữ liệu cho entanpi của nước lỏng là $\qty{482.2}{kJ/kg}$ ở $\qty{114.9}{°C}$ và $\qty{374.9}{kJ/kg}$ ở $\qty{89.5}{°C}$ [@lemmon2026]. Ở $\qty{89.5}{°C}$, dữ liệu cho $L_\mathrm{v} = \qty{2283.8}{kJ/kg}$ và khối lượng riêng của hơi là $\qty{0.416}{kg/m^3}$. (a) Bao nhiêu phần nước biến thành hơi? (b) Tìm khối lượng và thể tích của lượng hơi ấy. (c) Ước lượng lại phần ấy với $c = \qty{4184}{J/(kg K)}$ thay cho các entanpi. (d) Vì sao phần này lớn hơn ở Hà Nội?
:::

::: exercise exr:bol-rate (Thức ăn mềm nhanh tới đâu?) {level=2 kind=derivation}
@sec:bol-pressure-cooker lấy một tốc độ gấp đôi sau mỗi $\qty{10}{K}$. Giả sử thay vào đó tốc độ tăng theo $e^{-E/(RT)}$. (a) Tìm $E$ sao cho tốc độ gấp đôi từ $\qty{100}{°C}$ lên $\qty{110}{°C}$. (b) Với $E$ này, tìm thừa số mà tốc độ tăng lên từ $\qty{99.94}{°C}$ tới $\qty{120.38}{°C}$, tức từ nồi để hở tới nồi áp suất ở Hà Nội. So với $2^{2{,}05} = 4{,}1$. (c) Làm lại như vậy cho Phan Xi Păng, từ $\qty{89.50}{°C}$ tới $\qty{114.92}{°C}$. Ở đâu nồi áp suất tiết kiệm được nhiều thời gian hơn?
:::

## Đông đặc và muối

::: exercise exr:bol-skater (Lưỡi giày trượt có làm tan băng không?) {level=1 kind=computation}
Một người trượt băng $\qty{60}{kg}$ đứng trên một lưỡi giày, dài $\qty{10}{cm}$ và rộng $\qty{3}{mm}$. (a) Tìm áp suất dưới lưỡi giày. (b) Dùng $\mathrm{d}T/\mathrm{d}p = \qty{-7.41e-8}{K/Pa}$ từ @sec:bol-freezing để tìm độ thay đổi của điểm nóng chảy. (c) Khi vào cua, người ấy nghiêng lên một mép chỉ rộng $\qty{1}{mm}$. Tìm độ thay đổi lúc này. (d) Áp suất có làm tan được băng của một sân băng ở $\qty{-5}{°C}$ không?
:::

::: exercise exr:bol-sea (Nước biển) {level=1 kind=computation}
Nước biển chứa khoảng 3,5 phần trăm muối theo khối lượng. Coi toàn bộ là muối ăn, với $M = \qty{0.05844}{kg/mol}$ và $i = 2$. (a) Tìm $b$. (b) Dùng @eq:bol-freezing để tìm điểm đông đặc, và so với dữ liệu, $\qty{-2.07}{°C}$. (c) Với $K_\mathrm{b} = \qty{0.513}{K kg/mol}$, tìm nhiệt độ sôi của nước biển ở $\qty{101.325}{kPa}$.
:::

::: exercise exr:bol-freezing-derive (Điểm đông đặc từ áp suất hơi) {level=3 kind=derivation}
Trong nước muối, các phân tử nước chiếm phần $x_\mathrm{w}$ của tất cả các hạt, còn các ion chiếm phần $x_\mathrm{s} = 1 - x_\mathrm{w}$. Theo quy tắc Raoult, áp suất hơi của nước là $x_\mathrm{w}\,p_\mathrm{s}(T)$. Nước đá cân bằng với dung dịch khi áp suất hơi của chính nó bằng giá trị này. Gần $T_\mathrm{f}$, áp suất hơi của nước đá chia cho áp suất hơi của nước tinh khiết là $\exp[-(L_\mathrm{f}M/R)(1/T - 1/T_\mathrm{f})]$. (a) Chứng minh rằng sự cân bằng cho $\ln x_\mathrm{w} = -(L_\mathrm{f}M/R)(1/T - 1/T_\mathrm{f})$. (b) Với $x_\mathrm{s}$ nhỏ, chứng minh rằng $\Delta T_\mathrm{f} \approx RT_\mathrm{f}^2 x_\mathrm{s}/(L_\mathrm{f}M)$. (c) Trong dung dịch loãng, $x_\mathrm{s} \approx i b M$. Chứng minh rằng điều này cho @eq:bol-freezing. (d) Tính $x_\mathrm{s}$ và $\Delta T_\mathrm{f}$ theo (b) cho nước muối 5 phần trăm muối, và so với $\qty{3.34}{K}$ từ @ex:bol-brine.
:::

::: exercise exr:bol-can-ice (Lon nước trong đá) {level=1 kind=computation}
Một lon chứa $\qty{0.35}{kg}$ nước ngọt ở $\qty{30}{°C}$. Coi nước ngọt là nước, và bỏ qua vỏ lon. (a) Tìm nhiệt lượng rời khỏi nước ngọt khi nó nguội tới $\qty{0}{°C}$. (b) Khối lượng nước đá tan ra để nhận nhiệt lượng này là bao nhiêu? (c) Vì sao lon nguội nhanh hơn trong đá trộn muối so với trong đá không trộn muối?
:::

## Bài thực hành

::: exercise exr:bol-lab-i (Muối trong bài thực hành) {level=2 kind=data}
Ở @sec:bol-lab, nước muối 5 phần trăm muối đông đặc ở $\qty{-2.8}{°C}$, một số đọc mô phỏng. (a) Dùng @eq:bol-freezing với $b = \qty{0.9006}{mol/kg}$ để tìm giá trị $i$ mà số đọc này cho. (b) Tìm $i$ từ dữ liệu, $\qty{-3.03}{°C}$. (c) Vì sao muối trong nước tác dụng như ít hơn hai hạt cho mỗi đơn vị công thức?
:::

::: exercise exr:bol-lab-pot (Đáy nồi) {level=1 kind=computation}
Một nồi nấu nước dùng cao chứa nước tới độ sâu $\qty{20}{cm}$, với khối lượng riêng $\qty{958}{kg/m^3}$ ở $\qty{100}{°C}$. (a) Áp suất ở đáy lớn hơn áp suất ở mặt nước bao nhiêu? (b) Với độ dốc $\qty{3.62}{kPa/K}$ của @sec:bol-boiling-point, nhiệt độ sôi ở đáy cao hơn bao nhiêu? (c) Nhiệt kế của @sec:bol-lab có thấy được hiệu số này không?
:::
