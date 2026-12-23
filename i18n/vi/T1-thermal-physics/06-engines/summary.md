---
title: Tóm tắt
source: content/T1-thermal-physics/06-engines/summary.md
source_hash: "29dc68b7"
translator: agent
reviewed_by: ""
---

- Động cơ nhiệt làm việc theo chu trình giữa hai nguồn nhiệt. Mỗi vòng, nó lấy nhiệt lượng $Q_\mathrm{h}$ từ nguồn nóng ở $T_\mathrm{h}$, sinh công $W_\mathrm{out}$ và nhả nhiệt lượng $Q_\mathrm{c}$ cho nguồn lạnh ở $T_\mathrm{c}$. Sau mỗi vòng, khí trở về trạng thái ban đầu, nên nguyên lí thứ nhất cho $W_\mathrm{out} = Q_\mathrm{h} - Q_\mathrm{c}$. Hiệu suất nhiệt là $\eta = W_\mathrm{out}/Q_\mathrm{h}$. Máy Newcomen, theo số đo của Smeaton năm 1767, có $\eta = 0{,}0066$, còn máy của Watt có khoảng $0{,}036$.
- Động cơ xăng chạy gần với chu trình Otto: nén đoạn nhiệt, nhận nhiệt ở thể tích không đổi, kì sinh công đoạn nhiệt, rồi nhả nhiệt ở thể tích không đổi. Hiệu suất $\eta = 1 - r^{1-\gamma}$ chỉ phụ thuộc vào tỉ số nén $r$ và $\gamma$. Với $r = 10$ và không khí, $\eta = 0{,}602$. Kích nổ giữ $r$ trong khoảng 8 đến 12. Động cơ diesel chỉ nén không khí, tới $r$ từ 12 đến 24, nên nó tốt hơn, dù ở cùng một tỉ số nén chu trình Otto thắng.
- Chu trình Stirling có hai đường đẳng nhiệt nối với nhau bằng hai bước ở thể tích không đổi. Bộ hồi nhiệt hoàn hảo cất nhiệt lượng của một bước thể tích không đổi rồi trả lại ở bước kia, và khi đó $\eta = 1 - T_\mathrm{c}/T_\mathrm{h}$. Động cơ đồ chơi trên cốc nước \qty{70}{°C} sinh công lí tưởng khoảng \qty{32}{mJ} mỗi vòng.
- Chu trình Carnot có hai đường đẳng nhiệt và hai đường đoạn nhiệt. Với khí lí tưởng, các đường đoạn nhiệt cho $Q_\mathrm{c}/Q_\mathrm{h} = T_\mathrm{c}/T_\mathrm{h}$, nên hiệu suất là $\eta_\mathrm{C} = 1 - T_\mathrm{c}/T_\mathrm{h}$. Định lí Carnot, được chứng minh ở Chương 7, nói rằng không động cơ nào chạy giữa hai nguồn ấy làm tốt hơn. Hơi nước ở \qty{820}{K} và nước sông ở \qty{290}{K} cho phép nhiều nhất $0{,}646$.
- Nhà máy điện thật đạt từ một nửa tới hai phần ba giới hạn Carnot của chúng. Năm 2025, suất tiêu hao nhiệt của EIA cho $0{,}34$ với điện than, $0{,}33$ với điện hạt nhân và $0{,}45$ với điện khí chu trình hỗn hợp. Động cơ chạy ở công suất lớn nhất có hiệu suất xấp xỉ hiệu suất Curzon-Ahlborn $\eta_\mathrm{CA} = 1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, gần với mức các nhà máy thật đạt được. Tuabin khí có chu trình hơi nước chạy bằng khí xả làm tốt hơn từng cái riêng lẻ: $0{,}35$ và $0{,}30$ cho $0{,}545$.
- Trong bài thực hành, động cơ Stirling đồ chơi trên cốc nước đang nguội quay với tốc độ tăng tuyến tính theo độ chênh nhiệt độ. Số đọc mô phỏng cho $0{,}0544(10)$ vòng mỗi giây cho mỗi kelvin, và động cơ dừng ở độ chênh \qty{7.8(4)}{K}, khi công của một vòng không còn bù nổi ma sát. Trên nước đá, nó quay ngược lại.
- Không động cơ nào đạt $\eta = 1$ dù không có ma sát, và động cơ không huỷ năng lượng. Nhiệt lượng nhả cho phía lạnh là nguyên lí thứ hai đang tác động, chứ không phải lỗi thiết kế. Động cơ Carnot không cho công suất. Động cơ diesel thắng nhờ tỉ số nén chứ không nhờ nhiên liệu. Động cơ Stirling cần một độ chênh nhiệt độ, chứ không cần ngọn lửa.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $T_\mathrm{h}$ | nhiệt độ của nguồn nóng | @sec:eng-cycles |
| $T_\mathrm{c}$ | nhiệt độ của nguồn lạnh | @sec:eng-cycles |
| $Q_\mathrm{h}$ | nhiệt lượng lấy từ nguồn nóng trong một chu trình | @sec:eng-cycles |
| $Q_\mathrm{c}$ | nhiệt lượng nhả cho nguồn lạnh trong một chu trình | @sec:eng-cycles |
| $W_\mathrm{out}$ | công sinh ra trong một chu trình | @sec:eng-cycles |
| $\eta$ | hiệu suất nhiệt của động cơ | @sec:eng-cycles |
| $r$ | tỉ số nén | @sec:eng-otto-diesel |
| $\rho$ | tỉ số giãn nở sớm của chu trình Diesel | @sec:eng-otto-diesel |
| $\eta_\mathrm{C}$ | hiệu suất Carnot | @sec:eng-carnot |
| $\eta_\mathrm{CA}$ | hiệu suất Curzon-Ahlborn | @sec:eng-real |
