---
title: "Tóm tắt"
source: content/T1-thermal-physics/08-entropy/summary.md
source_hash: "b0c6e324"
translator: agent
reviewed_by: ""
---

- Cho một hệ đi hết một chu trình bất kì, tính nhiệt lượng nó nhận vào là dương, và chia mỗi nhiệt lượng cho nhiệt độ của vật cho nhiệt. Tổng ấy không bao giờ dương: $\oint \delta Q/T \le 0$. Đây là bất đẳng thức Clausius, và nó suy ra từ phát biểu Kelvin của nguyên lí thứ hai. Dấu bằng xảy ra với chu trình thuận nghịch. Bất đẳng thức này kiểm tra được máy có số nguồn nhiệt tuỳ ý, chẳng hạn chiếc tủ lạnh chạy bằng lửa.
- Trên mọi đường thuận nghịch giữa hai trạng thái, tổng của $\delta Q/T$ như nhau. Vậy có một hàm trạng thái, entropy $S$, với $\mathrm{d}S = \delta Q_\mathrm{rev}/T$. Một phần mười mol không khí đi từ A tới B theo hai đường nhận \qty{485}{J} trên đường này và \qty{571}{J} trên đường kia, nhưng trên cả hai đường nó đều được thêm \qty{1.419}{J/K}.
- Để tìm độ biến thiên entropy trong một quá trình thật, hãy chọn một đường thuận nghịch bất kì giữa đúng hai trạng thái ấy. Nhiệt lượng của quá trình thật không cho ta kết quả này: nước bị khuấy không nhận nhiệt mà entropy vẫn tăng.
- Khi đó nguyên lí thứ nhất viết thành $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. Mọi chữ trong đó đều thuộc về trạng thái, nên nó đúng cả cho thay đổi thuận nghịch lẫn thay đổi thật.
- Vật có nhiệt dung không đổi khi nóng lên được thêm $C\ln(T_2/T_1)$. Vật nóng chảy hay sôi được thêm $mL/T$: \qty{1.22}{kJ/K} với một kilôgam nước đá, và \qty{6.05}{kJ/K} với một kilôgam nước sôi cạn hết. Khí lí tưởng được thêm $C_V\ln(T_2/T_1) + nR\ln(V_2/V_1)$, một số hạng cho nhiệt độ và một số hạng cho chỗ.
- Trên giản đồ $T$-$S$, diện tích dưới một đường thuận nghịch là nhiệt lượng. Ở đó chu trình Carnot là một hình chữ nhật, và có thể đọc hiệu suất của nó bằng mắt.
- Khi nhiệt truyền từ vật nóng sang vật lạnh, vật lạnh được thêm nhiều entropy hơn phần vật nóng mất. Pha \qty{1.0}{kg} nước ở \qty{80}{°C} với \qty{1.0}{kg} nước ở \qty{20}{°C} sinh ra \qty{36.2}{J/K}. Một thay đổi chậm và thuận nghịch thì không sinh ra chút nào.
- Entropy của một hệ không trao đổi nhiệt không bao giờ giảm. Hãy tính mọi vật tham gia, và tổng các độ biến thiên là entropy sinh ra, $S_\mathrm{made} \ge 0$. Nó chỉ bằng không khi quá trình thuận nghịch. Riêng một vật thì vẫn có thể mất entropy, như nước khi đông lại.
- Entropy sinh ra là công bị mất. Khi môi trường xung quanh ở $T_0$, phần mất là $T_0\,S_\mathrm{made}$: \qty{1729}{J} cho một mol khí tăng thể tích gấp đôi qua một chiếc van ở \qty{300}{K}.
- Nguyên lí cho thời gian một chiều, nhưng chỉ khi đi cùng một khởi đầu có entropy thấp. Sinh vật tuân theo nguyên lí này. Chúng sống trong dòng chảy từ Mặt Trời nóng tới khoảng không lạnh, dòng chảy mang đi gấp hơn hai mươi lần phần entropy nó mang tới.
- Dạng Carathéodory không cần tới động cơ. Ở gần mọi trạng thái đều có những trạng thái không tới được nếu không trao đổi nhiệt. Từ đó suy ra $\delta Q_\mathrm{rev}$ có một thừa số tích phân, $1/T$, và các trạng thái xếp thành những lớp có entropy không đổi.
- Trong thí nghiệm, nước đá tan trong nước ấm cho nhiệt nóng chảy riêng từ độ dốc của một đường thẳng. Các số đo mô phỏng cho \qty{327(6)}{kJ/kg}, và do đó \qty{1.20(2)}{kJ/(kg.K)} cho entropy nóng chảy. Giá trị tham khảo là \qty{1.221}{kJ/(kg.K)}.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $S$ | entropy của một hệ | @sec:ent-state-function |
| $\delta Q_\mathrm{rev}$ | phần nhiệt nhỏ trên một đường thuận nghịch | @sec:ent-state-function |
| $Q_i$ | nhiệt lượng hệ nhận từ vật thứ $i$ | @sec:ent-clausius |
| $T_i$ | nhiệt độ của vật thứ $i$ | @sec:ent-clausius |
| $T_0$ | nhiệt độ của môi trường xung quanh, hay của một nguồn nhiệt lớn | @sec:ent-clausius |
| $T_\mathrm{f}$ | nhiệt độ cuối của hỗn hợp | @sec:ent-changes |
| $S_\mathrm{made}$ | entropy sinh ra, tổng tính cho mọi vật tham gia | @sec:ent-increase |
| $W_\mathrm{out}$ | công mà hệ sinh ra | @sec:ent-increase |
| $W_\mathrm{lost}$ | công bị mất, $T_0\,S_\mathrm{made}$ | @sec:ent-increase |
| $C_\mathrm{fl}$ | nhiệt dung của bình | @sec:ent-ice-lab |
| $Q_\mathrm{melt}$ | nhiệt lượng làm tan nước đá | @sec:ent-ice-lab |
