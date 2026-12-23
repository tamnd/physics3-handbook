---
title: Bài tập
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/exercises.md
source_hash: "00019834"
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
