---
title: "Thí nghiệm: entropy khi nước đá tan"
source: content/T1-thermal-physics/08-entropy/06-ent-ice-lab.md
source_hash: "f53e1e88"
translator: agent
reviewed_by: ""
---

Vài viên nước đá giữ cho bình nước chanh lạnh suốt một bữa trưa dài. Nếu thay chúng bằng nước lạnh thì mới dọn món đầu, bình đã hết lạnh. Khác nhau ở chỗ nước đá nhận nhiệt trong lúc tan. Bạn có thể đo nhiệt lượng ấy tại nhà, sai chỉ vài phần trăm, bằng một bình giữ nhiệt, một cái cân và một đầu đo (@fig:ent-lab-setup). Chia thêm một lần cho nhiệt độ là ra entropy nóng chảy, con số mà các bảng ghi tới năm chữ số.

::: figure fig:ent-lab-setup {fig=t1-08-lab-setup width=0.95}
Bộ dụng cụ của @lab:ent-ice-fusion, vẽ không theo tỉ lệ. (a) Các viên đá nằm trong bát cho tới khi ướt đều, rồi được lau khô bằng khăn. (b) Chúng rơi vào nước ấm trong bình giữ nhiệt đặt trên cân nhà bếp. Đầu đo xuyên qua nút bình và nối với một mạch Arduino.
:::

::: lab lab:ent-ice-fusion (Entropy khi nước đá tan) {kind=home kit=maker}
*Mục tiêu.* Cho năm khối lượng nước đá khác nhau tan trong nước ấm. Tìm nhiệt nóng chảy riêng từ độ dốc của một đường thẳng, rồi từ đó tìm entropy nóng chảy. Sau cùng, tính entropy sinh ra trong một lần đo.

*Dụng cụ.* Bạn cần chiếc bình giữ nhiệt ở @lab:cal-kettle, đã biết nhiệt dung, một cái cân nhà bếp đọc tới \qty{1}{g} và một ấm đun nước. Dùng đầu đo DS18B20 và mạch Arduino ở @lab:tem-jar-zero. Thêm khoảng \qty{0.5}{kg} nước đá viên, một cái bát, một chiếc khăn sạch và khô, và một nhiệt kế đo nhiệt độ phòng.

*Các bước.*

1. Cho đá vào bát và chờ chừng hai mươi phút, tới khi viên nào cũng ướt đều và không còn sương trắng. Lúc này nước đá ở \qty{0}{°C}. Đá lấy thẳng từ ngăn đá lạnh hơn nhiều và sẽ làm hỏng kết quả.
2. Pha nước nóng với nước lạnh tới nhiệt độ ban đầu trong bảng bên dưới. Cân \qty{0.300}{kg} nước ấy vào bình. Đậy bình, lắc xoay nhẹ một phút rồi ghi nhiệt độ $T_1$.
3. Đặt bình lên cân và chỉnh cân về số không. Lấy số viên đá cho lần đo này, lau khô từng viên rồi thả ngay vào bình, đừng để nước bắn ra. Đọc khối lượng $m$ của chúng.
4. Đậy bình và lắc xoay nhẹ, cứ \qty{10}{s} ghi một số đo. Nhiệt độ giảm nhanh rồi chậm dần. Khi nó thôi giảm, ghi giá trị thấp nhất $T_\mathrm{f}$.
5. Mở bình và xem có còn đá không. Nếu còn, đậy lại và làm tiếp.
6. Đổ nước đi, rồi lặp lại các bước 2 đến 5 với những khối lượng khác. Sau lần đo với \qty{100}{g}, ghi tiếp mười phút nữa để biết bình lạnh ấm lên nhanh bao nhiêu.

| Nước đá, khoảng | Bắt đầu ở khoảng |
| --- | --- |
| \qty{40}{g} | \qty{29}{°C} |
| \qty{60}{g} | \qty{32}{°C} |
| \qty{80}{g} | \qty{35}{°C} |
| \qty{100}{g} | \qty{37}{°C} |
| \qty{120}{g} | \qty{39}{°C} |

Các nhiệt độ này dành cho căn phòng ở \qty{22}{°C}. Lần đo nào cũng bắt đầu cao hơn nhiệt độ phòng một khoảng gần bằng khoảng nó thấp hơn lúc cuối. Khi nước còn ấm, bình mất một ít nhiệt, và khi nước lạnh, bình nhận vào một ít. Hai sai số ấy bù nhau một phần.

::: safety
Nước trong ấm có thể gây bỏng, nên hãy rót nước lạnh trước rồi mới thêm nước nóng. Đừng bao giờ thả nước đá vào bình đang chứa nước nóng, vì lớp thuỷ tinh bên trong có thể nứt. Đừng lắc mạnh một bình nước ấm đậy kín: không khí bên trong có thể đẩy bật nút. Nước đổ ra phải lau ngay, và giữ nước xa mạch Arduino cùng dây của nó.
:::
:::

## Nhiệt nóng chảy riêng

Gọi $C_\mathrm{fl}$ là nhiệt dung của bình và $m_\mathrm{w}$ là khối lượng nước ấm. Khi nguội từ $T_1$ xuống $T_\mathrm{f}$, nước và bình nhả nhiệt. Nhiệt ấy làm tan nước đá, rồi làm phần nước vừa tan ấm lên tới $T_\mathrm{f}$. Với $T_\mathrm{ice} = \qty{0}{°C}$,
$$ (m_\mathrm{w}c + C_\mathrm{fl})(T_1 - T_\mathrm{f}) = mL + mc\,(T_\mathrm{f} - T_\mathrm{ice}) . $$ {#eq:ent-lab-balance}
Chuyển số hạng cuối sang vế trái, và gọi kết quả là $Q_\mathrm{melt}$, nhiệt lượng đã làm tan nước đá. Nó phải bằng $mL$. Vậy đồ thị của $Q_\mathrm{melt}$ theo $m$ là một đường thẳng qua gốc toạ độ có độ dốc $L$.

*Số đo mô phỏng.* Các số dưới đây là mô phỏng, không phải đo thật. Chúng ứng với một bình có nhiệt dung \qty{30}{J/K} trong căn phòng ở \qty{22.0}{°C}. Một dòng nhiệt nhỏ rò qua vách và nút bình, \qty{0.1}{W} cho mỗi kelvin chênh lệch. Mỗi nhiệt độ được làm tròn theo nấc của đầu đo, \qty{0.0625}{K} [@maxim2019ds18b20], và mỗi khối lượng theo \qty{1}{g}.

| $m$ (g) | $T_1$ (°C) | $T_\mathrm{f}$ (°C) | $Q_\mathrm{melt}$ (kJ) |
| --- | --- | --- | --- |
| 41 | 29,6875 | 17,0625 | 13,30 |
| 60 | 32,2500 | 14,3125 | 19,47 |
| 81 | 34,7500 | 11,3750 | 26,20 |
| 99 | 36,7500 | 8,8125 | 32,27 |
| 121 | 39,1875 | 6,3125 | 39,07 |

Lấy lần đo thứ tư. Nước và bình có nhiệt dung $0{,}300 \times 4186 + 30 = \qty{1285.8}{J/K}$, và đã nguội đi \qty{27.9375}{K}, nên chúng nhả \qty{35.92}{kJ}. Làm \qty{99}{g} nước mới tan ấm lên tới \qty{8.8125}{°C} tốn \qty{3.65}{kJ}. Phần còn lại, \qty{32.27}{kJ}, đã làm tan nước đá.

Năm điểm nằm sát một đường thẳng (@fig:ent-lab-curves). Độ dốc theo phương pháp bình phương tối thiểu là \qty{323(2)}{kJ/kg}. Khi không có nước đá, đường thẳng đi qua \qty{0.1}{kJ}, coi như bằng không.

::: figure fig:ent-lab-curves {fig=t1-08-lab-curves width=1}
Số đo mô phỏng của @lab:ent-ice-fusion. (a) Nhiệt độ trong bình ở lần đo với \qty{99}{g} nước đá. (b) Nhiệt lượng làm tan nước đá theo khối lượng nước đá, trong năm lần đo, cùng với đường thẳng bình phương tối thiểu. Độ dốc của nó là nhiệt nóng chảy riêng.
:::

*Điều gì kéo độ dốc xuống.* Có hai sai số nhỏ không bù nhau, và cả hai đều làm $L$ quá nhỏ. Thứ nhất là nhiệt rò. Trong phần lớn thời gian đo, nước lạnh hơn phòng, nên nhiệt từ phòng đi vào và làm tan giúp một ít nước đá. Mười phút ghi thêm cho ta đo được nó. Bình lạnh đã ấm lên \qty{0.46}{K}. Với \qty{1700}{J/K} của nó, đó là \qty{1.3}{W}. Mỗi lần đo có khoảng năm phút như thế, tức \qty{0.4}{kJ} trên \qty{32}{kJ}, hay \qty{1}{\%}. Bù phần này vào, $L$ thành \qty{327}{kJ/kg}. Sai số thứ hai là nước bám trên đá. Cân tính nó là nước đá, nhưng nó đã tan rồi. Một lớp nước chỉ dày \qty{0.07}{mm} trên viên đá \qty{25}{g} đã nặng \qty{0.4}{g}, bằng \qty{1.5}{\%} viên đá. Không chiếc khăn nào lau được hết, nên giá trị thật của $L$ có thể cao hơn tới \qty{5}{kJ/kg}. Tính cả sai số của nhiệt dung bình, ta ghi $L = \qty{327(6)}{kJ/kg}$.

## Entropy

Nước đá tan ở \qty{273.15}{K}, nên mỗi kilôgam của nó được thêm
$$ \frac{L}{T} = \frac{\qty{327}{kJ/kg}}{\qty{273.15}{K}} = \qty{1.20(2)}{kJ/(kg.K)} . $$
Đây là cột mốc của cuốn sách: entropy của một biến đổi mà bạn tận mắt theo dõi, tìm được nhờ một cái cân nhà bếp và một nhiệt kế. Các giá trị được công nhận là \qty{333.4}{kJ/kg} và \qty{1.221}{kJ/(kg.K)} [@feistel2006]. Kết quả thí nghiệm thấp hơn \qty{2}{\%}, đúng về phía mà lớp nước bám kéo nó tới.

Lần đo thứ tư đã sinh ra bao nhiêu entropy? Hãy tính đủ mọi vật tham gia, như ở @sec:ent-increase.

- Nước đá tan: $32\,270/273{,}15 = \qty{+118.1}{J/K}$.
- Nước từ đá ấm lên tới \qty{8.8125}{°C}: $0{,}099 \times 4186 \ln(281{,}96/273{,}15) = \qty{+13.2}{J/K}$.
- Nước ấm và bình nguội đi: $1285{,}8 \ln(281{,}96/309{,}90) = \qty{-121.5}{J/K}$.

Tổng là \qty{+9.8}{J/K}. Nó chỉ bằng một phần mười hai con số đầu, nhưng nó có thật, và trong cả năm lần đo nó đều dương. @fig:ent-lab-count cho thấy nó lớn dần trong lúc nước đá tan. Phần lớn sinh ra trong phút đầu, khi nước đá nằm trong nước ở \qty{37}{°C}. Nhiệt đi qua một độ chênh nhiệt độ lớn thì sinh ra nhiều entropy nhất.

::: figure fig:ent-lab-count {fig=t1-08-lab-count width=0.9 interactive=ent-ice}
Bảng tính entropy cho lần đo với \qty{99}{g} nước đá, tính từ mô phỏng. Nước đá và nước từ nó được thêm (phía trên), nước ấm và bình thì mất (phía dưới), và đường đậm là tổng. Tổng ấy không lúc nào đi xuống.
:::

::: check chk:ent-ice-lab
1. Vì sao nước đá phải ướt đã rồi mới lau khô?
2. Một lần đo với \qty{80}{g} nước đá làm nước và bình, có nhiệt dung tổng cộng \qty{1286}{J/K}, nguội từ \qty{35.0}{°C} xuống \qty{11.8}{°C}. Tìm nhiệt nóng chảy riêng từ lần đo này.
3. Bạn bắt đầu cả năm lần đo ở \qty{25}{°C}. Nhiệt rò sẽ đẩy độ dốc về phía nào, nhiều hơn hay ít hơn lúc trước?
4. Có người quên mất chiếc bình và lấy $C_\mathrm{fl} = 0$. Khi đó $L$ quá lớn hay quá nhỏ, và lệch khoảng bao nhiêu?
:::
