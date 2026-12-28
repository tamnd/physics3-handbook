---
title: Tóm tắt
source: content/E2-electronics/04-transistors/summary.md
source_hash: "ce53056c"
translator: agent
reviewed_by: ""
---

- Tranzito lưỡng cực là một tinh thể có ba lớp: cực phát, cực gốc và cực góp. Khi dùng bình thường, lớp chuyển tiếp của cực phát được phân cực thuận, còn lớp chuyển tiếp của cực góp được phân cực ngược. Cực gốc mỏng đến mức gần như mọi electron rời cực phát đều tới được cực góp. Các dòng điện tuân theo $I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B}$.
- Dòng điện cực góp là một hàm mũ của hiệu điện thế cực gốc, $I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}}$, không có hệ số lí tưởng. Mỗi $\qty{59}{mV}$ nhân nó lên mười lần. Với 2N3904, $I_\mathrm{S} = \qty{10}{fA}$ và $V_\mathrm{BE} = \qty{0.65}{V}$ ở $\qty{1}{mA}$. $V_\mathrm{BE}$ tăng 10 %, từ $\qty{0.60}{V}$ lên $\qty{0.66}{V}$, làm dòng điện tăng mười lần.
- Vì vậy không bao giờ điều khiển tranzito bằng một hiệu điện thế cố định đặt vào cực gốc. Dòng điện của nó sẽ tăng gấp đôi khi $V_\mathrm{BE}$ tăng $\qty{18}{mV}$, và thay đổi nhiều lần theo nhiệt độ.
- Hệ số khuếch đại dòng điện là $\beta = I_\mathrm{C}/I_\mathrm{B}$, khoảng 100 đến 300 với 2N3904 ở $\qty{10}{mA}$, và nhỏ hơn khi dòng điện lớn hoặc nhỏ. Thiết kế phải chạy được với $\beta$ nhỏ nhất trong bảng thông số, và không được phụ thuộc vào giá trị chính xác của nó.
- Các đường đặc trưng ra có ba vùng. Trong vùng tích cực, tranzito là một nguồn dòng, $I_\mathrm{C} \approx \beta I_\mathrm{B}$, tăng nhẹ theo điện áp Early, khoảng $\qty{120}{V}$. Trong vùng bão hoà, dưới khoảng $\qty{0.2}{V}$, nó là một công tắc đóng, còn trong vùng ngắt là một công tắc mở.
- Các giới hạn của 2N3904 là $\qty{40}{V}$, $\qty{200}{mA}$ và $\qty{625}{mW}$ trong không khí ở $\qty{25}{°C}$. Công suất làm lớp chuyển tiếp nóng thêm $\qty{200}{K}$ cho mỗi oát, và lớp chuyển tiếp được phép lên tới $\qty{150}{°C}$.
- Khoá tranzito nằm giữa tải và đất. Một điện trở từ chân cho dòng điện cực gốc khoảng một phần mười dòng điện của tải, để linh kiện tệ nhất cũng bão hoà. Từ một chân của Arduino, điện trở $\qty{470}{Ω}$ cho từ $\qty{6.7}{mA}$ đến $\qty{9.3}{mA}$, và đóng ngắt $\qty{60}{mA}$ với sụt áp nhiều nhất $\qty{0.3}{V}$.
- Trên đường tải, khoá nên nằm ở hai đầu, nơi công suất của nó nhỏ, và đi qua khoảng giữa thật nhanh. Với cuộn dây rơle $\qty{70}{Ω}$ từ nguồn $\qty{5}{V}$, tranzito tiêu hao $\qty{12}{mW}$ khi mở hẳn và $\qty{87}{mW}$ khi mở một nửa.
- Khi tranzito ngắt một cuộn dây, dòng điện của cuộn dây không thể dừng ngay. Không có lối đi, nó sẽ đẩy cực góp lên hàng nghìn vôn và đánh thủng tranzito. Điốt dập mắc song song với cuộn dây cho dòng điện một lối đi, và giữ cực góp cao hơn nguồn một sụt áp điốt. Khi đó dòng điện của một rơle $\qty{0.10}{H}$ tắt dần trong khoảng $\qty{3}{ms}$. Một điốt Zener mắc nối tiếp làm việc đó nhanh hơn.
- MOSFET có cực cổng nằm trên một lớp ôxit mỏng. Hiệu điện thế cực cổng trên ngưỡng hút electron vào một kênh dẫn giữa cực nguồn và cực máng. Nó không lấy dòng điện không đổi: với 2N7000, nhiều nhất là $\qty{10}{nA}$.
- Ngưỡng của 2N7000 nằm giữa $\qty{0.8}{V}$ và $\qty{3.0}{V}$. Ở ngưỡng, linh kiện chỉ mang $\qty{1}{mA}$. Khi cực cổng cao hơn ngưỡng nhiều, kênh dẫn là một điện trở, $R_\mathrm{on}$, nhiều nhất $\qty{5.3}{Ω}$ ở $\qty{4.5}{V}$.
- MOSFET chỉ là một khoá an toàn ở hiệu điện thế cực cổng mà bảng thông số của nó cho $R_\mathrm{on}$. Từ một chân $\qty{3.3}{V}$, 2N7000 đóng ngắt được một LED $\qty{10}{mA}$, nhưng không đóng ngắt được một quạt $\qty{200}{mA}$.
- Cực cổng là một tụ điện tới $\qty{50}{pF}$. Một điện trở nhỏ mắc nối tiếp giới hạn dòng điện ồ vào, còn một điện trở lớn xuống đất giữ cực cổng ở trạng thái tắt khi chân bị thả nổi. Lớp ôxit bị đánh thủng khi hiệu điện thế trên $\qty{20}{V}$, hoặc bởi một tia lửa tĩnh điện.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_\mathrm{B}$ | dòng điện cực gốc của tranzito lưỡng cực | @sec:trn-bjt |
| $I_\mathrm{C}$ | dòng điện cực góp của tranzito lưỡng cực | @sec:trn-bjt |
| $I_\mathrm{E}$ | dòng điện cực phát của tranzito lưỡng cực | @sec:trn-bjt |
| $V_\mathrm{BE}$ | hiệu điện thế từ cực gốc đến cực phát của tranzito lưỡng cực | @sec:trn-bjt |
| $V_\mathrm{CE}$ | hiệu điện thế từ cực góp đến cực phát của tranzito lưỡng cực | @sec:trn-bjt |
| $I_\mathrm{S}$ | dòng điện bão hoà của tranzito | @sec:trn-bjt |
| $\beta$ | hệ số khuếch đại dòng điện của tranzito lưỡng cực, $I_\mathrm{C}/I_\mathrm{B}$ | @sec:trn-bjt |
| $V_\mathrm{A}$ | điện áp Early của tranzito lưỡng cực | @sec:trn-bjt |
| $I_\mathrm{D}$ | dòng điện cực máng của MOSFET | @sec:trn-mosfet |
| $V_\mathrm{GS}$ | hiệu điện thế từ cực cổng đến cực nguồn của MOSFET | @sec:trn-mosfet |
| $V_\mathrm{DS}$ | hiệu điện thế từ cực máng đến cực nguồn của MOSFET | @sec:trn-mosfet |
| $V_\mathrm{th}$ | điện áp ngưỡng của MOSFET | @sec:trn-mosfet |
| $R_\mathrm{on}$ | điện trở của kênh dẫn khi MOSFET mở | @sec:trn-mosfet |
