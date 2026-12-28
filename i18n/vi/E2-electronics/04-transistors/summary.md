---
title: Tóm tắt
source: content/E2-electronics/04-transistors/summary.md
source_hash: "3a08be74"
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
- Bộ khuếch đại trước hết cần một điểm làm việc ổn định trong vùng tích cực, gần giữa đường tải. Một điện trở cực gốc chỉ đặt $I_\mathrm{B}$, và độ phân tán của $\beta$ làm $I_\mathrm{C}$ đổi tới ba lần. Cầu chia áp ở cực gốc và điện trở ở cực phát đặt $I_\mathrm{E} = (V_\mathrm{Th} - V_\mathrm{BE})/(R_\mathrm{E} + R_\mathrm{Th}/(\beta + 1))$. Từ $\qty{9}{V}$ với $\qty{47}{kΩ}$, $\qty{10}{kΩ}$, $\qty{1.0}{kΩ}$ và $\qty{4.7}{kΩ}$, dòng điện ấy nằm trong khoảng từ $\qty{0.85}{mA}$ đến $\qty{0.90}{mA}$, với cực góp ở gần $\qty{4.9}{V}$.
- Điện trở cực phát là hồi tiếp âm: dòng điện tăng thì cực phát lên cao và phần điều khiển bị giảm. Nó giữ điểm làm việc trước sự phân tán của $\beta$, trước nhiệt độ và khi pin sụt dần.
- Với tín hiệu nhỏ, tranzito là một hỗ dẫn $g_\mathrm{m} = I_\mathrm{C}/V_\mathrm{T}$, bằng $\qty{39}{mS}$ ở $\qty{1}{mA}$ với mọi tranzito lưỡng cực. Cực gốc trông như một điện trở $r_\pi = \beta/g_\mathrm{m}$, và hiệu ứng Early thêm $r_\mathrm{o}$ ở cực góp.
- Tầng phát chung có nối thoát có hệ số khuếch đại $-g_\mathrm{m}(R_\mathrm{C} \parallel r_\mathrm{o})$, tức sụt áp không đổi trên $R_\mathrm{C}$ tính theo đơn vị $V_\mathrm{T}$: bằng $-155$ với tầng của chương. Đầu ra bị lộn ngược. Các tụ ghép và tụ thoát quyết định các tần số gãy thấp, trong đó tụ thoát cho tần số gãy cao nhất.
- Khi $R_\mathrm{E}$ không được nối thoát, hệ số khuếch đại là $-R_\mathrm{C}/(R_\mathrm{E} + 1/g_\mathrm{m})$, gần bằng một tỉ số của các điện trở. Hồi tiếp âm ở cực phát bỏ bớt hệ số khuếch đại để có một hệ số khuếch đại ổn định, điện trở vào lớn hơn và độ méo nhỏ hơn.
- Hàm mũ làm méo một hình sin. Hoạ âm bậc hai của nó bằng khoảng $V/(4V_\mathrm{T})$ lần tín hiệu, tức 1 % khi cực gốc chỉ có $\qty{1}{mV}$. Ở cùng một đầu ra, hồi tiếp âm ở cực phát chia độ méo cho $1 + g_\mathrm{m}R_\mathrm{E}$.
- Phần dao động bị xén ở dưới bởi vùng bão hoà và ở trên khi dòng điện về không. Điện dung giữa cực góp và cực gốc tác động như một điện dung lớn gấp $1 + |A|$ lần, gọi là hiệu ứng Miller, và quyết định tần số gãy trên.
- Bài thực hành lắp một tầng có hệ số khuếch đại 28 chạy bằng pin $\qty{9}{V}$ và đo nó bằng card âm thanh. Hệ số khuếch đại phẳng từ vài trăm héc trở lên, và một dây nối tắt $\qty{100}{Ω}$ của hồi tiếp âm làm độ méo tăng khoảng năm lần.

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
| $g_\mathrm{m}$ | hỗ dẫn, $I_\mathrm{C}/V_\mathrm{T}$ | @sec:trn-small-signal |
| $r_\pi$ | điện trở tín hiệu nhỏ của cực gốc, $\beta/g_\mathrm{m}$ | @sec:trn-small-signal |
| $r_\mathrm{o}$ | điện trở ra tín hiệu nhỏ do hiệu ứng Early | @sec:trn-small-signal |
| $A$ | hệ số khuếch đại điện áp của một tầng, $v_\mathrm{out}/v_\mathrm{in}$ | @sec:trn-small-signal |
| $\mathrm{HD}_2$ | độ méo hoạ âm bậc hai | @sec:trn-limits |
