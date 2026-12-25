---
title: Bài tập
source: content/E2-electronics/01-circuits-as-models/exercises.md
source_hash: "58d95f90"
translator: agent
reviewed_by: ""
---

Các bài tập này dành cho ba mục đầu. Phần hai của chương bổ sung các bài tập về mạch tương đương Norton, đồng hồ vạn năng và bài thực hành.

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
