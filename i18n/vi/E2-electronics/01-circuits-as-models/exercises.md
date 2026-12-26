---
title: Bài tập
source: content/E2-electronics/01-circuits-as-models/exercises.md
source_hash: "506dd492"
translator: agent
reviewed_by: ""
---

Các bài tập đi theo thứ tự các mục của chương, từ linh kiện là những mô hình đến bài thực hành.

## Linh kiện là những mô hình

::: exercise exr:ckt-wire-model {level=1 kind=computation}
Một dây đồng dài $\qty{1.0}{m}$ với tiết diện $\qty{0.25}{mm^2}$. Đồng có điện trở suất $\qty{1.68e-8}{Ω m}$. (a) Tìm điện trở của dây. (b) Dây nối một nguồn với một tải $\qty{10}{Ω}$, rồi với một tải $\qty{0.50}{Ω}$. Trong mỗi trường hợp, dây làm giảm dòng điện đi một tỉ lệ bao nhiêu so với một dây dẫn hoàn hảo? Khi nào mô hình "dây dẫn không có điện trở" là đủ tốt?
:::

::: exercise exr:ckt-lamp-six-volts {level=2 kind=computation}
Dùng mô hình của bóng đèn ở @ex:ckt-lamp, $I = \qty{0.30}{A} \times (V/\qty{6.0}{V})^{0{,}6}$. (a) Bóng đèn được nối với một nguồn $\qty{6.0}{V}$ qua $\qty{10}{Ω}$. Tìm điểm làm việc với hai chữ số, bằng cách thử các điểm trên đường tải hoặc bằng đồ thị. (b) Điện trở của bóng đèn ở đó bằng bao nhiêu? (c) Nguồn nào, mắc nối tiếp với $\qty{20}{Ω}$, làm bóng đèn sáng đúng ở điểm định mức của nó?
:::

::: exercise exr:ckt-battery-hours {level=1 kind=context}
Một thiết bị nhỏ lấy một dòng điện không đổi từ một pin Energizer 522. Dùng các điện lượng đọc từ bảng dữ liệu của nó ở @fig:ckt-capacity. (a) Pin chạy được bao lâu ở $\qty{25}{mA}$, và ở $\qty{10}{mA}$? (b) Một người bạn lấy thời gian ở $\qty{50}{mA}$ rồi nhân với năm để có thời gian ở $\qty{10}{mA}$. Bạn ấy được bao nhiêu, và vì sao cách đó sai?
:::

## Điện thế nút

::: exercise exr:ckt-two-node {level=2 kind=computation}
Ở @fig:ckt-exr-network, một nguồn $\qty{9.0}{V}$ cấp điện cho nút 1 qua $\qty{1.0}{kΩ}$. Nút 1 có $\qty{2.0}{kΩ}$ tới nút gốc và $\qty{1.0}{kΩ}$ tới nút 2. Nút 2 có $\qty{1.0}{kΩ}$ tới nút gốc, và một nguồn dòng lí tưởng đẩy $\qty{1.0}{mA}$ vào nó. (a) Viết ma trận điện dẫn và danh sách các dòng điện nguồn, tính bằng milisimen và miliampe. (b) Tìm hai điện thế nút. (c) Kiểm tra đáp số bằng sự chồng chất: tìm các điện thế nút khi mỗi nguồn đứng một mình, rồi cộng lại.
:::

::: figure fig:ckt-exr-network {fig=e2-01-exr-network width=0.9}
Mạng điện của @exr:ckt-two-node: một nguồn $\qty{9.0}{V}$ và một nguồn dòng $\qty{1.0}{mA}$, với hai nút chưa biết, 1 và 2, ở trên nút gốc.
:::

::: exercise exr:ckt-bridge-balance {level=1 kind=computation}
Một cầu có $R_1 = \qty{1.0}{kΩ}$, $R_2 = \qty{2.2}{kΩ}$ và $R_3 = \qty{470}{Ω}$, đánh dấu như ở @fig:ckt-bridge. (a) Giá trị nào của $R_4$ làm cầu cân bằng? (b) Nếu thay vào đó $R_4 = \qty{1.00}{kΩ}$, với một nguồn $\qty{5.0}{V}$, thì một đồng hồ không lấy dòng điện chỉ bao nhiêu, và đầu ra nào cao hơn?
:::

## Mạch tương đương Thévenin

::: exercise exr:ckt-thevenin-network {level=2 kind=computation}
Tìm mạch tương đương Thévenin của mạng ở @fig:ckt-exr-network giữa nút 2 và nút gốc. Tìm $R_\mathrm{Th}$ theo hai cách: khi các nguồn được đặt bằng không, và từ $V_\mathrm{oc}$ và $I_\mathrm{sc}$. Nút 2 có điện thế bao nhiêu khi một tải $\qty{1.0}{kΩ}$ được nối từ nó tới nút gốc?
:::

::: exercise exr:ckt-charger {level=2 kind=context}
Một bộ sạc điện thoại chỉ $\qty{5.15}{V}$ khi không có tải và $\qty{4.95}{V}$ khi nó cấp $\qty{1.0}{A}$. (a) Mô hình hoá nó bằng một mạch tương đương Thévenin. (b) Mô hình cho dòng điện bao nhiêu khi đoản mạch? (c) Một bộ sạc thật loại này giới hạn dòng điện của nó ở khoảng $\qty{2}{A}$. Điều đó nói gì về phạm vi của mô hình?
:::

::: exercise exr:ckt-box-loads {level=1 kind=computation}
Dùng chiếc hộp ở @ex:ckt-box. (a) Tải nào cho $\qty{3.0}{V}$? (b) Hộp chỉ bao nhiêu với một tải $\qty{470}{Ω}$? (c) Dòng điện nào chạy trong một dây dẫn nối qua hộp?
:::

## Mạch Norton và phép biến đổi nguồn

::: exercise exr:ckt-norton-source {level=1 kind=computation}
Một nguồn có mạch tương đương Norton $I_\mathrm{N} = \qty{5.0}{mA}$ và $R_\mathrm{N} = \qty{2.0}{kΩ}$. (a) Tìm mạch tương đương Thévenin của nó. (b) Tìm hiệu điện thế của nó trên một tải $\qty{3.0}{kΩ}$. (c) Tìm dòng điện qua một tải $\qty{500}{Ω}$, tính thẳng từ dạng Norton.
:::

::: exercise exr:ckt-transform-ladder {level=2 kind=computation}
Ở @fig:ckt-exr-transform, một nguồn $\qty{10}{V}$ sau điện trở $\qty{2.0}{kΩ}$ cấp điện cho nút $a$; từ nút $a$ có $\qty{2.0}{kΩ}$ nối xuống nút gốc. Một điện trở $\qty{1.0}{kΩ}$ nối nút $a$ với nút $b$. Ở nút $b$, một nguồn dòng lí tưởng đẩy $\qty{1.0}{mA}$ vào, và có $\qty{2.0}{kΩ}$ nối xuống nút gốc. (a) Chỉ dùng phép biến đổi nguồn, tìm mạch tương đương Thévenin giữa nút $b$ và nút gốc. (b) Kiểm tra $V_b$ khi không có tải bằng phương pháp điện thế nút. (c) $V_b$ bằng bao nhiêu khi có tải $\qty{1.0}{kΩ}$?
:::

::: figure fig:ckt-exr-transform {fig=e2-01-exr-transform width=0.9}
Mạch hình thang của @exr:ckt-transform-ladder: một nguồn $\qty{10}{V}$ sau $\qty{2.0}{kΩ}$, và hai nút $a$ và $b$ nối với nhau qua $\qty{1.0}{kΩ}$. Mỗi nút có một điện trở $\qty{2.0}{kΩ}$ nối xuống nút gốc. Một nguồn dòng $\qty{1.0}{mA}$ đổ vào nút $b$.
:::

::: exercise exr:ckt-photodiode {level=2 kind=context}
Một điốt quang dưới ánh sáng, có hiệu điện thế ngược đặt vào, được mô hình hoá bằng một nguồn dòng $\qty{50}{\mu A}$ song song với $\qty{100}{MΩ}$. Ở @fig:ckt-exr-sensor, nó mắc nối tiếp với một nguồn $\qty{5.0}{V}$ và một điện trở $R$, và hiệu điện thế trên $R$ là tín hiệu. (a) Tìm tín hiệu khi $R = \qty{10}{kΩ}$. Điện trở $\qty{100}{MΩ}$ làm nó thay đổi bao nhiêu? (b) Mô hình cho kết quả gì khi $R = \qty{1.0}{MΩ}$? Vì sao kết quả đó không thể đúng, và mô hình còn đúng đến giá trị $R$ nào? (c) Một đồng hồ vạn năng $\qty{10}{MΩ}$ đọc tín hiệu trên $R = \qty{47}{kΩ}$. Nó chỉ bao nhiêu, và số chỉ thấp hơn bao nhiêu phần trăm?
:::

::: figure fig:ckt-exr-sensor {fig=e2-01-exr-sensor width=0.9}
Cảm biến ánh sáng của @exr:ckt-photodiode. (a) Một điốt quang mắc nối tiếp với một nguồn $\qty{5.0}{V}$ và một điện trở $R$, catốt của điốt hướng về cực dương. (b) Mô hình khi điốt có hiệu điện thế ngược: điốt trở thành một nguồn dòng $\qty{50}{\mu A}$ song song với $\qty{100}{MΩ}$, vẫn nối tiếp với nguồn và $R$. Tín hiệu là hiệu điện thế trên $R$.
:::

## Đồng hồ vạn năng

::: exercise exr:ckt-meter-series {level=2 kind=computation}
Một đồng hồ có $R_\mathrm{in} = \qty{10.0}{MΩ}$ chỉ $\qty{4.762}{V}$ giữa hai điểm của một mạch. Khi mắc thêm một điện trở $\qty{10.0}{MΩ}$ nối tiếp với đồng hồ, nó chỉ $\qty{2.439}{V}$. Tìm mạch tương đương Thévenin của mạch giữa hai điểm đó, và hiệu điện thế ở đó khi không có đồng hồ.
:::

::: exercise exr:ckt-meter-choice {level=1 kind=computation}
Một cảm biến có $V_\mathrm{Th} = \qty{2.00}{V}$ và $R_\mathrm{Th} = \qty{2.0}{MΩ}$. (a) Một đồng hồ vạn năng $\qty{10}{MΩ}$ mắc qua nó chỉ bao nhiêu? (b) Một máy hiện sóng có đầu vào $\qty{1.0}{MΩ}$ cho thấy bao nhiêu? (c) Điện trở vào phải bằng bao nhiêu để số chỉ lệch không quá 1 %?
:::

::: exercise exr:ckt-ammeter {level=2 kind=computation}
Ở @fig:ckt-exr-ammeter, ba pin mắc nối tiếp, tổng cộng có $\mathcal{E} = \qty{4.5}{V}$ và $r = \qty{0.60}{Ω}$, cấp điện cho một điện trở $\qty{22}{Ω}$. Một ampe kế có $R_\mathrm{in} = \qty{1.0}{Ω}$ được mắc nối tiếp. (a) Tìm dòng điện khi chưa có đồng hồ. (b) Tìm số chỉ và sụt áp trên đồng hồ. (c) Hiệu chỉnh số chỉ vì có đồng hồ. (d) Bỏ ampe kế ra, một vôn kế $\qty{10}{MΩ}$ mắc qua điện trở chỉ $\qty{4.38}{V}$. Nó cho dòng điện bằng bao nhiêu, và vì sao ở đây đó là cách tốt hơn?
:::

::: figure fig:ckt-exr-ammeter {fig=e2-01-exr-ammeter width=0.9}
Mạch điện của @exr:ckt-ammeter. (a) Ba pin, $\mathcal{E} = \qty{4.5}{V}$ và $r = \qty{0.60}{Ω}$, cấp điện cho $\qty{22}{Ω}$ qua một ampe kế có $R_\mathrm{in} = \qty{1.0}{Ω}$. (b) Cùng mạch đó khi không có ampe kế, với một vôn kế mắc qua điện trở.
:::

::: exercise exr:ckt-accuracy {level=1 kind=computation}
Một đồng hồ có độ chính xác $\pm(0{,}5\,\% + 2 \text{ đơn vị đếm})$ ở thang điện áp một chiều, với các thang $\qty{600.0}{mV}$, $\qty{6.000}{V}$ và $\qty{60.00}{V}$. (a) Cho độ bất định của số chỉ $\qty{9.36}{V}$ ở thang $\qty{60.00}{V}$. (b) Một hiệu điện thế khoảng $\qty{0.152}{V}$ có thể đọc ở thang $\qty{6.000}{V}$ hoặc thang $\qty{600.0}{mV}$. Cho độ bất định ở mỗi thang, tính bằng vôn và bằng phần trăm. Bạn dùng thang nào?
:::

::: exercise exr:ckt-four-wire-leads {level=2 kind=context}
(a) Thang ôm của một đồng hồ chỉ $\qty{0.3}{Ω}$ với đoạn dây ở @ex:ckt-four-wire, và $\qty{0.2}{Ω}$ khi chạm hai que đo vào nhau. Ở thang $\qty{600.0}{Ω}$, nó có độ chính xác $\pm(0{,}9\,\% + 2)$. Bạn có thể nói gì về điện trở của đoạn dây? (b) Trong cách lắp bốn dây ở @fig:ckt-four-wire, kẹp của mỗi dây dẫn dòng có $\qty{0.5}{Ω}$. Điều gì thay đổi, và kết quả cho $R_x$ có thay đổi không?
:::

::: exercise exr:ckt-square-wave {level=2 kind=context}
Một chân của vi điều khiển cho một sóng vuông tần số $\qty{100}{Hz}$, có giá trị $\qty{5.0}{V}$ trong một phần tư mỗi chu kì và $\qty{0}{V}$ trong phần còn lại (@fig:ckt-exr-rms). (a) Đồng hồ chỉ bao nhiêu ở thang điện áp một chiều? (b) Một đồng hồ đo giá trị hiệu dụng thực, ở thang xoay chiều có chặn giá trị trung bình, chỉ bao nhiêu? (c) Tìm giá trị hiệu dụng của toàn bộ sóng, và công suất trung bình trên một điện trở $\qty{100}{Ω}$ nối vào chân đó. (d) Một đồng hồ ở thang xoay chiều đo giá trị trung bình của độ lớn phần biến thiên rồi nhân với $1{,}11$ sẽ chỉ bao nhiêu?
:::

::: figure fig:ckt-exr-rms {fig=e2-01-exr-rms width=0.9}
Sóng của @exr:ckt-square-wave: $\qty{5.0}{V}$ trong một phần tư mỗi chu kì $\qty{10}{ms}$, và $\qty{0}{V}$ trong phần còn lại. Đường nét đứt là giá trị trung bình của nó.
:::

## Bài thực hành

::: exercise exr:ckt-lab-two-points {level=1 kind=computation}
Dùng bản ghi mẫu của @lab:ckt-battery-thevenin cho cục pin mới. (a) Tìm $\mathcal{E}$ và $r$ chỉ từ số chỉ khi để hở và số chỉ với $\qty{47}{Ω}$. (b) Tìm $r$ chỉ từ số chỉ khi để hở và số chỉ với $\qty{1.0}{kΩ}$. Một số chỉ có thể lệch một bước, $\qty{0.01}{V}$. Mỗi giá trị của $r$ có thể lệch bao nhiêu? (c) Mô hình cho dòng đoản mạch bằng bao nhiêu, và vì sao bạn không được thử nó?
:::

::: exercise exr:ckt-lab-box-inside {level=2 kind=computation}
Chiếc hộp trong bản ghi mẫu của @lab:ckt-battery-thevenin chứa một cục pin có $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$. Một điện trở $\qty{1.0}{kΩ}$ nối từ cực dương của pin đến cực $a$, và một điện trở $\qty{2.2}{kΩ}$ nối từ $a$ đến cực $b$, cũng là cực âm của pin. (a) Tìm mạch tương đương Thévenin của hộp trên giấy, và so sánh với mạch tìm được từ hai tải. (b) Hộp chỉ bao nhiêu với $\qty{47}{Ω}$? (c) Người bạn thay vào một cục pin cũ có $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{20}{Ω}$. Mạch tương đương thay đổi bao nhiêu?
:::

::: exercise exr:ckt-efficiency {level=1 kind=context}
Dùng mô hình của cục pin ở phần mở đầu, $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$. (a) Tìm công suất trên tải $\qty{4.0}{Ω}$, và phần công suất của pin đến được tải. (b) Làm như vậy với tải $\qty{100}{Ω}$. (c) Với cùng một năng lượng cấp cho tải, tải nào làm pin cạn nhanh hơn, và nhanh hơn bao nhiêu lần?
:::
