---
title: Quan niệm sai
source: content/E2-electronics/01-circuits-as-models/07-ckt-misconceptions.md
source_hash: "b44cb0f9"
translator: agent
reviewed_by: ""
---

Có sáu ý tưởng sai hay gặp về nguồn điện, đồng hồ đo và mạch tương đương. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:ckt-fixed-current (Cục pin cho một dòng điện cố định)
Cục pin cho một hiệu điện thế gần như cố định, còn tải quyết định dòng điện. Cục pin ở phần mở đầu cho $\qty{9.4}{mA}$ qua tải $\qty{1.0}{kΩ}$ và $\qty{184}{mA}$ qua tải $\qty{47}{Ω}$, gấp hai mươi lần, trong khi hiệu điện thế của nó giảm chưa đến 8 % (@lab:ckt-battery-thevenin). Nguồn cho dòng điện cố định là nguồn dòng lí tưởng ở @sec:ckt-parts-as-models. Những nguồn thật gần với nó, như điốt quang, có một điện trở lớn mắc song song, chứ không phải một điện trở nhỏ mắc nối tiếp (@sec:ckt-norton).
:::

::: misconception mis:ckt-fixed-voltage (Cục pin cho một hiệu điện thế cố định)
Hiệu điện thế của cục pin giảm khi dòng điện của nó tăng, theo đường $V = \mathcal{E} - Ir$. Một cục pin 9 V còn mới chỉ $\qty{9.40}{V}$ khi để hở và $\qty{8.66}{V}$ với $\qty{47}{Ω}$ (@fig:ckt-opening), còn một cục pin cũ giảm nhiều hơn, vì $r$ của nó lớn hơn. Ngay cả $\mathcal{E}$ và $r$ cũng không cố định: trong bài thực hành, chúng đã thay đổi sau mười phút nối với tải $\qty{220}{Ω}$ (@lab:ckt-battery-thevenin). "Pin 9 V" là tên một loại pin, không phải một hiệu điện thế.
:::

::: misconception mis:ckt-meter-no-current (Vôn kế không lấy dòng điện)
Một vôn kế số là một điện trở khoảng $\qty{10}{MΩ}$, nên nó lấy $\qty{1}{\mu A}$ cho mỗi $\qty{10}{V}$ mà nó đọc. Trên một cục pin, dòng này quá nhỏ để đáng kể. Trên một mạch chia điện áp gồm hai điện trở $\qty{1.0}{MΩ}$, nó làm hiệu điện thế cần đọc giảm 5 % (@ex:ckt-meter-divider). Trên một mạch chia điện áp gồm hai điện trở $\qty{100}{MΩ}$, nó chỉ còn đọc được một phần sáu hiệu điện thế thật (@fig:ckt-meter-loading). Một đồng hồ có "không lấy dòng" hay không là tuỳ vào cái nó đo, qua tỉ số $R_\mathrm{Th}/R_\mathrm{in}$ (@sec:ckt-multimeter).
:::

::: misconception mis:ckt-rth-wires (Điện trở Thévenin là điện trở của dây nối)
Điện trở Thévenin là độ dốc của đường đặc trưng của một nguồn, và nó đến từ mọi điện trở bên trong, chứ không phải từ dây nối. Mạch chia điện áp của E1 có $R_\mathrm{Th} = \qty{5.0}{kΩ}$, do hai điện trở $\qty{10}{kΩ}$ mắc song song quyết định; dây nối của nó chỉ thêm vài phần trăm ôm (@ex:ckt-divider-thevenin). Điện trở $r$ của cục pin đến từ các phản ứng hoá học và đường đi của các ion bên trong, và nó tăng dần khi pin được dùng (@lab:ckt-battery-thevenin). Dây nối chỉ đáng kể khi phần điện trở còn lại chỉ là một phần nhỏ của một ôm, như trong phép đo bốn dây ở @sec:ckt-multimeter.
:::

::: misconception mis:ckt-thevenin-nonlinear (Một chiếc hộp có bóng đèn hay điốt bên trong cũng có mạch tương đương Thévenin)
Chứng minh ở @der:ckt-thevenin cần bên trong là tuyến tính: mỗi nguồn góp phần của nó vào hiệu điện thế, và phần mà dòng điện của tải góp vào tỉ lệ với dòng điện đó. Một bóng đèn hay một điốt bên trong hộp phá vỡ điều này, và số chỉ của hộp theo dòng điện của nó là một đường cong, không phải một đường thẳng. Khi đó hai tải xác định một đường thẳng qua hai điểm của đường cong, và tải thứ ba không nằm trên đường thẳng đó. Điều được phép là một bóng đèn hay một điốt ở bên ngoài hộp, làm tải: hộp vẫn tuyến tính, và đường tải của nó tìm ra điểm làm việc (@sec:ckt-parts-as-models). Gần một điểm làm việc, có thể thay đường cong bằng tiếp tuyến của nó, và Chương 3 làm điều này cho điốt, nhưng mạch tương đương đó chỉ đúng với những thay đổi nhỏ.
:::

::: misconception mis:ckt-max-power-efficiency (Tải nhận công suất lớn nhất là tải có hiệu suất cao nhất)
Tải bằng $R_\mathrm{Th}$ nhận công suất lớn nhất, và với tải đó mạch tương đương mất trên $R_\mathrm{Th}$ đúng bằng phần nó cấp cho tải (@sec:ckt-thevenin). Mô hình của cục pin ở phần mở đầu cấp $\qty{5.5}{W}$ cho tải $\qty{4.0}{Ω}$, và biến thêm $\qty{5.5}{W}$ nữa thành nhiệt ở bên trong. Với $\qty{100}{Ω}$, nó chỉ cấp $\qty{0.82}{W}$, nhưng 96 % năng lượng đến được tải và cục pin dùng được lâu hơn nhiều lần. Các nguồn năng lượng được chế tạo cho tải lớn hơn nhiều so với điện trở của chúng; sự phối hợp tải dành cho những tín hiệu yếu, nơi công suất nhỏ đến mức mất một nửa ở bên trong cũng không sao (@fig:ckt-power).
:::
