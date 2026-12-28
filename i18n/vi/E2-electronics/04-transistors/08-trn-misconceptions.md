---
title: Quan niệm sai
source: content/E2-electronics/04-transistors/08-trn-misconceptions.md
source_hash: "0355f848"
translator: agent
reviewed_by: ""
---

Có năm ý tưởng sai hay gặp về tranzito. Mỗi ý tưởng dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:trn-two-diodes (Tranzito là hai điốt quay lưng vào nhau)
Phép thử điốt của đồng hồ vạn năng quả thật tìm thấy hai điốt trong một 2N3904. Chúng đi từ cực gốc tới cực phát và tới cực góp. Nhưng hai điốt nối chung anốt không làm thành một tranzito. Dòng điện đi vào điểm giữa chung sẽ ra qua điốt phân cực thuận, còn điốt phân cực ngược chỉ cho qua dòng rò của nó. Trong tranzito, cực gốc chỉ dày khoảng một micrômét, nên các electron từ cực phát tới được lớp chuyển tiếp thứ hai trước khi mất đi (@fig:trn-structure, @sec:trn-bjt). Vì thế một lớp chuyển tiếp phân cực ngược lại mang gần hết dòng điện của cực phát. Hai điốt là một mô hình tốt để thử nhanh một linh kiện, nhưng là một mô hình sai về cách nó hoạt động.
:::

::: misconception mis:trn-beta-gain (Hệ số khuếch đại của bộ khuếch đại là $\beta$ của tranzito)
Hệ số khuếch đại điện áp của tầng có nối thoát là $g_\mathrm{m}R_\mathrm{C} = I_\mathrm{C}R_\mathrm{C}/V_\mathrm{T} = 155$, và trong đó không có $\beta$ (@eq:trn-gain). Khi $\beta$ đổi từ 100 lên 300, dòng điện của tầng trên @fig:trn-bias chỉ đổi 6 %, và hệ số khuếch đại cũng đổi chừng ấy (@ex:trn-bias). Khi có hồi tiếp âm ở cực phát, hệ số khuếch đại là một tỉ số của các điện trở, khoảng 37 (@eq:trn-degen). $\beta$ chỉ có mặt trong điện trở vào, qua $r_\pi = \beta/g_\mathrm{m}$. Một hệ số khuếch đại phụ thuộc vào $\beta$ sẽ đổi tới ba lần từ linh kiện này sang linh kiện khác, như phân cực bằng một điện trở cực gốc ở @sec:trn-bias.
:::

::: misconception mis:trn-saturation-beta (Khoá đã bão hoà vẫn có $I_\mathrm{C} = \beta I_\mathrm{B}$)
Trong vùng bão hoà, mạch bên ngoài quyết định dòng điện cực góp, chứ không phải dòng điện cực gốc. Khoá rơle trên @fig:trn-saturation cấp cho cực gốc $\qty{6.7}{mA}$. Với $\beta = 150$, như vậy là $\qty{1.0}{A}$. Cuộn dây chỉ cho phép $(\qty{5.0}{V} - \qty{0.17}{V})/\qty{70}{Ω} = \qty{69}{mA}$, tỉ số bằng 10. Dòng điện cực gốc lớn hơn không làm dòng điện của tải tăng lên. Nó chỉ tích thêm điện tích trong cực gốc, nên tranzito tắt chậm hơn (@sec:trn-switch). Quy tắc $I_\mathrm{C} = \beta I_\mathrm{B}$ chỉ đúng trong vùng tích cực.
:::

::: misconception mis:trn-threshold-on (MOSFET mở ngay khi cực cổng vượt ngưỡng)
Ở ngưỡng, một 2N7000 chỉ mang $\qty{1}{mA}$, chính dòng điện dùng để định nghĩa ngưỡng (@def:trn-threshold, @sec:trn-mosfet). Nó mở hẳn khi cao hơn một hai vôn. Bảng thông số chỉ cam kết $R_\mathrm{on}$ ở $\qty{4.5}{V}$ và $\qty{10}{V}$. Một linh kiện có ngưỡng lớn nhất, $\qty{3.0}{V}$, chỉ cho nhiều nhất $\qty{36}{mA}$ từ một chân $\qty{3.3}{V}$ (@fig:trn-mosfet-curves). Nó thắp được một LED, nhưng một quạt $\qty{200}{mA}$ sẽ đứng và MOSFET sẽ nóng lên (@ex:trn-esp32). Một khoá cần hiệu điện thế cực cổng ở mức mà bảng thông số có cho $R_\mathrm{on}$.
:::

::: misconception mis:trn-more-gain (Hệ số khuếch đại càng lớn thì bộ khuếch đại càng tốt)
Hệ số khuếch đại đầy đủ của một tranzito đi kèm các nhược điểm của nó. Với hệ số khuếch đại 155, một đầu ra $\qty{1}{V}$ có 6,2 % hoạ âm bậc hai. Cùng đầu ra ấy với hệ số khuếch đại 37 chỉ có 1,3 % (@fig:trn-distortion, @lab:trn-amp). Hệ số khuếch đại đầy đủ còn trôi theo dòng điện và nhiệt độ, và nó nhân điện dung giữa cực góp và cực gốc lên 156 lần (@ex:trn-miller). Tầng có hồi tiếp âm ở cực phát bỏ bớt hệ số khuếch đại để có một hệ số khuếch đại ổn định, độ méo nhỏ hơn và dải tần rộng hơn. Các bộ khuếch đại tốt cũng đổi chác như thế ở quy mô lớn hơn. Chúng có hệ số khuếch đại cỡ một trăm nghìn và đưa phần lớn trở lại đầu vào, như Chương 5 và Chương 6 sẽ cho thấy.
:::
