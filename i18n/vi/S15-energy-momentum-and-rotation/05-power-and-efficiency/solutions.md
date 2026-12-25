---
title: Lời giải
source: content/S15-energy-momentum-and-rotation/05-power-and-efficiency/solutions.md
source_hash: "a691025f"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:pwr-ready
1. $W = \qty{50}{N} \times \qty{4.0}{m} = \qty{200}{J}$.
2. $\Delta U_g = \qty{50}{kg} \times \const{g} \times \qty{3.0}{m} = \qty{1471.5}{J}$, khoảng \qty{1.5}{kJ}.
3. $K = \tfrac12 \times \qty{1000}{kg} \times (\qty{20}{m/s})^2 = \qty{200}{kJ}$.
4. $F_D = \qty{0.40}{kg/m} \times (\qty{20}{m/s})^2 = \qty{160}{N}$.
5. Bề rộng của mỗi dải cho biết năng lượng mà dải đó mang, theo cùng một tỉ lệ cho cả biểu đồ.
:::

::: answer chk:pwr-energy-per-time
1. Theo @eq:pwr-power, $P = \qty{6000}{J} / \qty{20}{s} = \qty{300}{W}$.
2. Hai bạn nhận cùng một lượng $U_g$, nên thực hiện cùng một công. Bạn leo trong \qty{5}{s} có công suất gấp đôi bạn kia.
3. $\qty{75000}{W} / \qty{746}{W} = 100{,}5$, nên công suất vào khoảng \qty{101}{hp}.
4. $\Delta E = \qty{1.5}{kW} \times \qty{2.0}{h} = \qty{3.0}{kW h}$, và $3{,}0 \times \qty{3.6}{MJ} = \qty{10.8}{MJ}$.
5. Năng lượng, vì kilôoát giờ là công suất nhân với thời gian.
:::

::: answer chk:pwr-force-times-velocity
1. Theo @eq:pwr-fv, $P = \qty{500}{N} \times \qty{2.0}{m/s} = \qty{1.0}{kW}$.
2. Theo @eq:pwr-angle, $P = \qty{100}{N} \times \qty{1.5}{m/s} \times \cos 30^\circ = \qty{129.9}{W}$, khoảng \qty{130}{W}.
3. Lực đẩy là $F = P / v$. Ở tốc độ thấp hơn, lực đẩy là $\qty{30000}{W} / \qty{10}{m/s} = \qty{3.0}{kN}$, còn ở tốc độ cao hơn là \qty{1.0}{kN}.
4. Theo @eq:pwr-topspeed, $P = \qty{0.40}{kg/m} \times (\qty{40}{m/s})^3 = \qty{25.6}{kW}$.
5. Công suất tăng theo $v^3$, nên tốc độ gấp ba cần công suất gấp $3^3 = 27$ lần.
:::

::: answer chk:pwr-efficiency
1. Theo @eq:pwr-efficiency, $\eta = \qty{400}{J} / \qty{500}{J} = 0{,}80$, tức 80 phần trăm.
2. $\eta = \qty{2.0}{W} / \qty{10}{W} = 0{,}20$, còn \qty{8.0}{W} kia làm ấm căn phòng.
3. Năng lượng được bảo toàn, nên năng lượng có ích đi ra không thể nhiều hơn năng lượng đi vào. Vậy hiệu suất nhiều nhất là 1, tức 100 phần trăm.
4. Theo @eq:pwr-chain, $\eta = 0{,}50 \times 0{,}80 = 0{,}40$.
5. Các bề rộng tỉ lệ thuận với các năng lượng, nên $\eta = \qty{0.8}{cm} / \qty{4.0}{cm} = 0{,}20$.
:::

::: answer chk:pwr-stairs-lab
1. Theo @eq:pwr-stairs, $P = \qty{50}{kg} \times \const{g} \times \qty{3.0}{m} / \qty{5.0}{s} = \qty{294}{W}$.
2. Thời gian trung bình là $\qty{31.5}{s} / 5 = \qty{6.30}{s}$, và một nửa khoảng biến thiên là $\qty{0.6}{s} / 2 = \qty{0.3}{s}$. Vậy thời gian là $\qty{6.3}{s} \pm \qty{0.3}{s}$.
3. Leo đều an toàn hơn chạy trên cầu thang. Ở tốc độ không đổi, động năng giữ nguyên, nên $m g \Delta h / t$ là toàn bộ công suất có ích. Các lần leo đều cũng cho thời gian lặp lại tốt hơn.
4. Thời gian giới hạn kết quả, với 3,75 phần trăm. Khối lượng chỉ góp 0,9 phần trăm, còn bậc thang 0,6 phần trăm. Hãy đo thời gian một lần leo dài hơn, qua nhiều tầng cầu thang. Khi đó cùng độ phân tán ấy chỉ là phần nhỏ hơn của thời gian.
5. Cả hai nhận cùng năng lượng, $m g \Delta h$. Bạn leo trong \qty{6.0}{s} có công suất gấp $9{,}0 / 6{,}0 = 1{,}5$ lần bạn kia.
:::

## Bài tập

::: answer exr:pwr-lift
(a) \qty{188}{kJ}. (b) \qty{11.8}{kW}, tức \qty{15.8}{hp}. (c) \qty{1.5}{m/s}.
:::

::: solution exr:pwr-lift
(a) $\Delta U_g = \qty{800}{kg} \times \const{g} \times \qty{24}{m} = \qty{188352}{J} \approx \qty{188}{kJ}$.

(b) Theo @eq:pwr-power, $P = \qty{188352}{J} / \qty{16}{s} = \qty{11772}{W} \approx \qty{11.8}{kW}$. Tính bằng mã lực, $\qty{11772}{W} / \qty{746}{W} = \qty{15.8}{hp}$. Động cơ điện phải cho nhiều hơn thế. Đáp số bỏ qua ma sát trong giếng thang và phần hao phí trong động cơ điện.

(c) Tốc độ là $\qty{24}{m} / \qty{16}{s} = \qty{1.5}{m/s}$. Ở tốc độ không đổi, dây cáp kéo lên với lực bằng trọng lượng của buồng thang, $\qty{800}{kg} \times \const{g} = \qty{7848}{N}$. Vậy $P = \qty{7848}{N} \times \qty{1.5}{m/s} = \qty{11772}{W}$, bằng công suất ở (b).
:::

::: answer exr:pwr-bill
(a) \qty{0.50}{kW h}, \qty{1.2}{kW h} và \qty{0.60}{kW h}. (b) \qty{69.0}{kW h}, \qty{248}{MJ}, 1380 xu. (c) Ấm đun nước; tủ lạnh. (d) \qty{95.8}{W}.
:::

::: solution exr:pwr-bill
(a) Mỗi năng lượng bằng công suất nhân với thời gian. Ấm đun nước nhận $\qty{2.0}{kW} \times \qty{0.25}{h} = \qty{0.50}{kW h}$, còn tủ lạnh nhận $\qty{0.150}{kW} \times \qty{8.0}{h} = \qty{1.2}{kW h}$. Ti vi nhận $\qty{0.120}{kW} \times \qty{5.0}{h} = \qty{0.60}{kW h}$.

(b) Mỗi ngày ba thiết bị nhận \qty{2.30}{kW h}, nên trong 30 ngày chúng nhận \qty{69.0}{kW h}. Theo @eq:pwr-kwh, lượng này là $69{,}0 \times \qty{3.6}{MJ} = \qty{248}{MJ}$, và giá của nó là $69{,}0 \times 20 = 1380$ xu.

(c) Ấm đun nước có công suất lớn nhất, nhưng tủ lạnh nhận nhiều năng lượng nhất. Năng lượng phụ thuộc vào thời gian cũng như vào công suất, và tủ lạnh chạy lâu gấp 32 lần ấm.

(d) $P = \qty{2.30}{kW h} / \qty{24}{h} = \qty{0.0958}{kW} = \qty{95.8}{W}$.
:::

::: answer exr:pwr-horsepower
(a) \qty{735.5}{W}. (b) \qty{745.7}{W}. (c) 1,4 phần trăm. (d) 122 PS và \qty{121}{hp}; không.
:::

::: solution exr:pwr-horsepower
(a) Lực nâng bằng trọng lượng, $\qty{75}{kg} \times \const{g_n} = \qty{735.50}{N}$. Ở \qty{1}{m/s}, công suất của lực này là $\qty{735.50}{N} \times \qty{1}{m/s} = \qty{735.5}{W}$.

(b) Mỗi giây, công là $550 \times \qty{0.3048}{m} \times \qty{4.448}{N} = \qty{745.66}{J}$, nên $\qty{1}{hp} = \qty{745.7}{W}$. Làm tròn, ta được \qty{746}{W} của @sec:pwr-energy-per-time.

(c) $(\qty{745.66}{W} - \qty{735.50}{W}) / \qty{735.50}{W} = 0{,}014$, nên 1 hp lớn hơn 1 PS 1,4 phần trăm.

(d) Động cơ cho $\qty{90000}{W} / \qty{735.50}{W} = 122$ PS, và $\qty{90000}{W} / \qty{745.66}{W} = \qty{121}{hp}$. Với \qty{746}{W} cho mỗi mã lực, kết quả cũng là \qty{121}{hp}. Với hai chữ số có nghĩa, cả hai số đều là 120, nên trong quảng cáo đó sự khác biệt không quan trọng.
:::

::: answer exr:pwr-phone
(a) \qty{54}{kJ}. (b) \qty{0.019}{kW h} mỗi ngày, \qty{6.8}{kW h} mỗi năm. (c) Khoảng 140 xu. (d) Khoảng 70 lần. (e) \qty{0.78}{W}.
:::

::: solution exr:pwr-phone
(a) $\qty{15}{W} \times \qty{3600}{s} = \qty{54000}{J} = \qty{54}{kJ}$.

(b) Mỗi ngày, ổ cắm cung cấp $\qty{15}{W h} / 0{,}80 = \qty{18.75}{W h} = \qty{0.01875}{kW h}$. Trong một năm, lượng đó là $365 \times \qty{0.01875}{kW h} = \qty{6.84}{kW h}$.

(c) Chi phí là $6{,}84 \times 20 = 137$ xu, khoảng 140 xu.

(d) $\qty{6.84}{kW h} / \qty{0.10}{kW h} = 68$. Vậy sạc điện thoại trong một năm tốn năng lượng bằng khoảng 70 lần đun ấm nước.

(e) $P = \qty{18.75}{W h} / \qty{24}{h} = \qty{0.78}{W}$. Ước lượng này bỏ qua năng lượng mà bộ sạc nhận khi vẫn cắm trong ổ cắm mà không nối với điện thoại. Ước lượng cũng bỏ qua những ngày sạc hai lần, và những lần sạc bắt đầu khi pin chưa cạn.
:::

::: answer exr:pwr-bolt-splits
(a) \qty{10.0}{m/s} và \qty{4.70}{kJ}; \qty{11.1}{m/s} và \qty{5.80}{kJ}. (b) \qty{2.3}{kW} và \qty{1.2}{kW}. (c) \qty{174}{J}; không. (d) Khoảng \qty{560}{W}.
:::

::: solution exr:pwr-bolt-splits
(a) Từ 10 m tới 20 m, anh mất $\qty{2.88}{s} - \qty{1.88}{s} = \qty{1.00}{s}$, nên tốc độ trung bình của anh là \qty{10.0}{m/s}. Khi đó $K = \tfrac12 \times \qty{94}{kg} \times (\qty{10.0}{m/s})^2 = \qty{4700}{J}$. Từ 20 m tới 30 m anh mất \qty{0.90}{s}, nên $v = \qty{11.11}{m/s}$ và $K = \qty{5802}{J}$.

(b) Tính từ cú đạp, điểm giữa thứ hai ở $(\qty{1.88}{s} + \qty{2.88}{s}) / 2 - \qty{0.146}{s} = \qty{2.234}{s}$, và điểm giữa thứ ba ở \qty{3.184}{s}. Theo @eq:pwr-power,
$$ P = \frac{\qty{4700}{J} - \qty{1563}{J}}{\qty{2.234}{s} - \qty{0.867}{s}} = \qty{2295}{W} \approx \qty{2.3}{kW} , \qquad P = \frac{\qty{5802}{J} - \qty{4700}{J}}{\qty{0.95}{s}} = \qty{1160}{W} \approx \qty{1.2}{kW} . $$
Sau chặng 10 m thứ hai, phần công suất của anh đi vào động năng ngày càng ít.

(c) Các tốc độ là $\qty{10}{m} / \qty{0.82}{s} = \qty{12.20}{m/s}$ và $\qty{10}{m} / \qty{0.81}{s} = \qty{12.35}{m/s}$. Vậy $K = \qty{6990}{J}$ và \qty{7164}{J}, và độ thay đổi là \qty{174}{J}. Thời gian \qty{0.81}{s} có độ bất định $0{,}04 / 0{,}81 = 4{,}9$ phần trăm. Động năng tỉ lệ với $v^2$, nên độ bất định của nó gấp đôi, khoảng 10 phần trăm hay \qty{700}{J}. Độ thay đổi \qty{174}{J} nhỏ hơn nhiều so với con số này, nên dữ liệu không thể cho thấy nó. Trong phạm vi dữ liệu, động năng của anh giữ nguyên.

(d) Lực cản là $F_D = \qty{0.30}{kg/m} \times (\qty{12.35}{m/s})^2 = \qty{45.7}{N}$, ngược chiều chuyển động. Vậy lực cản lấy năng lượng với tốc độ $F_D v = \qty{45.7}{N} \times \qty{12.35}{m/s} = \qty{565}{W}$, khoảng \qty{560}{W}. Con số này bằng một phần tư công suất thứ nhất ở (b) và một nửa công suất thứ hai. Ở tốc độ tối đa, cơ của anh còn vung chân, nâng người lên ở mỗi sải chân và làm ấm cơ thể.
:::

::: answer exr:pwr-crane
(a) \qty{11.8}{kN}. (b) \qty{5.89}{kW}. (c) \qty{60}{s}, \qty{353}{kJ}. (d) \qty{7.36}{kW}. (e) \qty{1.00}{m/s}.
:::

::: solution exr:pwr-crane
(a) Ở tốc độ không đổi, hợp lực lên vật nặng bằng không, nên lực căng bằng trọng lượng. $T = \qty{1200}{kg} \times \const{g} = \qty{11772}{N} \approx \qty{11.8}{kN}$.

(b) Lực căng hướng dọc theo vận tốc, nên theo @eq:pwr-fv $P = \qty{11772}{N} \times \qty{0.50}{m/s} = \qty{5886}{W} \approx \qty{5.89}{kW}$.

(c) Lần nâng mất $\qty{30}{m} / \qty{0.50}{m/s} = \qty{60}{s}$, và dây cáp thực hiện công $W = \qty{5886}{W} \times \qty{60}{s} = \qty{353160}{J} \approx \qty{353}{kJ}$. Độ tăng $U_g$ là $\qty{1200}{kg} \times \const{g} \times \qty{30}{m} = \qty{353160}{J}$, đúng bằng công đó.

(d) Theo @eq:pwr-efficiency-power, $P_\text{in} = \qty{5886}{W} / 0{,}80 = \qty{7357.5}{W} \approx \qty{7.36}{kW}$. Phần \qty{1.47}{kW} còn lại làm ấm động cơ điện và các bánh răng.

(e) Tốc độ là $v = P / (m g) = \qty{5886}{W} / (\qty{600}{kg} \times \const{g}) = \qty{1.00}{m/s}$. Vật nặng bằng một nửa thì đi lên với tốc độ gấp đôi.
:::

::: answer exr:pwr-tow
(a) \qty{587}{W}. (b) \qty{444}{W}. (c) \qty{143}{W} thành nhiệt năng; \qty{57.2}{N}. (d) \qty{94}{kJ}.
:::

::: solution exr:pwr-tow
(a) Theo @eq:pwr-angle, $P = \qty{250}{N} \times \qty{2.5}{m/s} \times \cos 20^\circ = \qty{587.3}{W} \approx \qty{587}{W}$.

(b) Mỗi giây, cô đi được \qty{2.5}{m} dọc theo dốc và lên cao $\qty{2.5}{m} \times \sin 15^\circ = \qty{0.647}{m}$. Vậy $U_g$ tăng $\qty{70}{kg} \times \const{g} \times \qty{0.647}{m} = \qty{444.3}{J}$ mỗi giây, tức công suất \qty{444}{W}.

(c) Phần còn lại, $\qty{587.3}{W} - \qty{444.3}{W} = \qty{143}{W}$, trở thành nhiệt năng của ván trượt và tuyết. Lực ma sát hướng dọc theo dốc, ngược chiều chuyển động. Vậy $F_f = \qty{143}{W} / \qty{2.5}{m/s} = \qty{57.2}{N}$.

(d) Một lượt kéo mất $\qty{400}{m} / \qty{2.5}{m/s} = \qty{160}{s}$, nên sợi dây cung cấp $\qty{587.3}{W} \times \qty{160}{s} = \qty{94}{kJ}$.
:::

::: answer exr:pwr-rolling
(b) \qty{13.8}{kW}, 45 phần trăm để thắng lực cản; \qty{65}{kW}, 77 phần trăm để thắng lực cản. (c) \qty{27.4}{m/s}. (d) \qty{45.0}{m/s}, thấp hơn \qty{50.0}{m/s} 10 phần trăm.
:::

::: hint exr:pwr-rolling
Ở tốc độ không đổi, lực đẩy về phía trước của mặt đường bằng tổng hai lực cản trở chuyển động. Ở (d), hãy bắt đầu dưới \qty{50}{m/s}, vì giờ mỗi tốc độ cần công suất lớn hơn ở @ex:pwr-topspeed.
:::

::: solution exr:pwr-rolling
(a) Trên đường nằm ngang, ở tốc độ không đổi, hợp lực bằng không. Vậy lực đẩy về phía trước của mặt đường lên bánh xe bằng $F_r + b v^2$. Lực này hướng dọc theo vận tốc, nên theo @eq:pwr-fv $P = (F_r + b v^2) v = F_r v + b v^3$.

(b) Ở \qty{25}{m/s}, $F_r v = \qty{7500}{W}$ và $b v^3 = \qty{6250}{W}$, nên $P = \qty{13750}{W} \approx \qty{13.8}{kW}$. Lực cản lấy $6250 / 13750 = 45$ phần trăm công suất đó. Ở \qty{50}{m/s}, $P = \qty{15000}{W} + \qty{50000}{W} = \qty{65}{kW}$, và lực cản lấy 77 phần trăm.

(c) Hai lực bằng nhau khi $F_r = b v^2$, nên $v = \sqrt{\qty{300}{N} / \qty{0.40}{kg/m}} = \qty{27.4}{m/s}$.

(d) Ở \qty{45}{m/s}, $P = \qty{13500}{W} + \qty{36450}{W} = \qty{49950}{W}$, thấp hơn \qty{50}{kW} một chút. Ở \qty{45.05}{m/s}, $P = \qty{50087}{W}$, cao hơn một chút. Vậy tốc độ tối đa là \qty{45.0}{m/s}, thấp hơn 10 phần trăm so với \qty{50.0}{m/s} của @ex:pwr-topspeed.

(e) Quy tắc căn bậc ba đến từ $P = b v^3$, khi không có lực cản lăn. Ở tốc độ cao, lực cản lớn hơn nhiều so với $F_r$, nên số hạng $F_r v$ ít làm thay đổi $P$. Ở tốc độ thấp, $F_r v$ là số hạng lớn hơn, và $P$ tăng gần như tỉ lệ thuận với $v$.
:::

::: answer exr:pwr-pump
(a) \qty{177}{kJ}. (b) \qty{240}{W}. (c) \qty{12.3}{min}. (d) \qty{294}{kJ}, tức \qty{0.082}{kW h}. (e) \qty{118}{kJ}, dưới dạng nhiệt năng.
:::

::: solution exr:pwr-pump
(a) $\Delta U_g = \qty{1500}{kg} \times \const{g} \times \qty{12}{m} = \qty{176580}{J} \approx \qty{177}{kJ}$.

(b) Theo @eq:pwr-efficiency-power, $P_\text{out} = 0{,}60 \times \qty{400}{W} = \qty{240}{W}$.

(c) $t = \qty{176580}{J} / \qty{240}{W} = \qty{735.75}{s} = \qty{12.3}{min}$.

(d) $E_\text{in} = \qty{400}{W} \times \qty{735.75}{s} = \qty{294300}{J} \approx \qty{294}{kJ}$. Tính bằng kilôoát giờ, lượng này là $\qty{294300}{J} / \qty{3.6}{MJ} = \qty{0.082}{kW h}$.

(e) Phần $\qty{117720}{J} \approx \qty{118}{kJ}$ còn lại trở thành nhiệt năng. Nhiệt năng này làm ấm động cơ điện, máy bơm và nước, do sự cọ xát giữa các bộ phận và của nước trong ống.
:::

::: answer exr:pwr-ebike
(a) 0,684. (b) \qty{100}{J}, \qty{45}{J} và \qty{171}{J} hao phí; \qty{684}{J} có ích. (c) 0,722. (d) \qty{0.29}{kW h}, 5,8 xu.
:::

::: solution exr:pwr-ebike
(a) Theo @eq:pwr-chain, $\eta = 0{,}90 \times 0{,}95 \times 0{,}80 = 0{,}684$.

(b) Bộ sạc hao phí 10 phần trăm của \qty{1000}{J}, tức \qty{100}{J}, và chuyển tiếp \qty{900}{J}. Pin hao phí 5 phần trăm của \qty{900}{J}, tức \qty{45}{J}, và trả lại \qty{855}{J}. Động cơ điện hao phí 20 phần trăm của \qty{855}{J}, tức \qty{171}{J}, và cho \qty{684}{J} công ở bánh xe. Kiểm tra: $100 + 45 + 171 + 684 = 1000$, tính bằng jun.

(c) $\eta = 0{,}95 \times 0{,}95 \times 0{,}80 = 0{,}722$.

(d) Ở bánh xe, người lái dùng $\qty{0.200}{kW} \times \qty{1.0}{h} = \qty{0.20}{kW h}$. Lượng đó cần $\qty{0.20}{kW h} / 0{,}684 = \qty{0.29}{kW h}$ từ ổ cắm, với giá $0{,}292 \times 20 = 5{,}8$ xu.
:::

::: answer exr:pwr-perpetual
(a) 0,727. (b) \qty{727}{J}; sau ba vòng. (c) Máy có thể tiếp tục quay, nhưng không thể thắp sáng đèn.
:::

::: solution exr:pwr-perpetual
(a) Theo @eq:pwr-chain, $\eta = 0{,}90 \times 0{,}85 \times 0{,}95 = 0{,}727$.

(b) Sau một vòng, còn lại $\qty{1000}{J} \times 0{,}727 = \qty{727}{J}$. Sau hai vòng còn \qty{528}{J}, và sau ba vòng còn \qty{384}{J}, ít hơn một nửa.

(c) Nếu mỗi bước có hiệu suất bằng 1, toàn bộ năng lượng sẽ quay về pin sau mỗi vòng. Vậy máy có thể tiếp tục quay, nhưng không còn năng lượng dư nào. Đèn lấy năng lượng ra khỏi vòng, và không có gì đưa năng lượng vào. Theo bảo toàn năng lượng (@law:cen-energy), khi đó pin sẽ mất phần năng lượng của đèn, và máy sẽ dừng. Máy thật còn hao phí 27 phần trăm dưới dạng nhiệt năng ở mỗi vòng. Vì vậy máy dừng sau vài vòng, ngay cả khi không có đèn.
:::

::: answer exr:pwr-long-climb
(a) \qty{7.92}{m}, \qty{4.82}{kJ}. (b) $\qty{24.1}{s} \pm \qty{0.5}{s}$. (c) $\qty{200}{W} \pm \qty{4}{W}$. (d) 0,8 phần trăm, 0,6 phần trăm và 2,1 phần trăm; thời gian; $\qty{200}{W} \pm \qty{7}{W}$.
:::

::: hint exr:pwr-long-climb
Quy tắc của @sec:msr-how-sure lấy nửa khoảng biến thiên với một chữ số có nghĩa. Giá trị trung bình được làm tròn tới cùng hàng đó. Thương có cùng độ bất định phần trăm với thời gian. Xấu nhất, các độ bất định phần trăm của một tích hay một thương cộng lại, như ở @sec:spr-wire-lab.
:::

::: solution exr:pwr-long-climb
(a) Độ cao là $48 \times \qty{0.165}{m} = \qty{7.92}{m}$. Vậy $\Delta U_g = \qty{62.0}{kg} \times \const{g} \times \qty{7.92}{m} = \qty{4817}{J} \approx \qty{4.82}{kJ}$.

(b) Thời gian trung bình là $\qty{120.38}{s} / 5 = \qty{24.076}{s}$. Khoảng biến thiên là $\qty{24.58}{s} - \qty{23.56}{s} = \qty{1.02}{s}$, nên một nửa khoảng biến thiên là \qty{0.51}{s}, tức \qty{0.5}{s} với một chữ số. Thời gian là $\qty{24.1}{s} \pm \qty{0.5}{s}$.

(c) Theo @eq:pwr-stairs, $P = \qty{4817}{J} / \qty{24.1}{s} = \qty{199.9}{W} \approx \qty{200}{W}$. Thời gian có độ bất định $0{,}5 / 24{,}1 = 2{,}1$ phần trăm, và công suất cũng vậy. Vậy $P = \qty{200}{W} \pm \qty{4}{W}$.

(d) Khối lượng có độ bất định $0{,}5 / 62{,}0 = 0{,}8$ phần trăm, còn bậc thang $0{,}001 / 0{,}165 = 0{,}6$ phần trăm. Thời gian, với 2,1 phần trăm, vẫn giới hạn kết quả, nhưng ít hơn mức 3,75 phần trăm của bài thực hành. Xấu nhất, ba độ bất định cộng lại thành 3,5 phần trăm, nên $P = \qty{200}{W} \pm \qty{7}{W}$.

(e) Khi leo mười tầng, Minh sẽ mệt và chậm lại, nên nhịp leo không còn đều. Kết quả sẽ là công suất trung bình của Minh trong một lần leo dài. Công suất đó nhỏ hơn công suất mà Minh duy trì được trong \qty{24}{s}.
:::

::: answer exr:pwr-claims
(a) Sai. (b) Sai. (c) Sai. (d) Sai.
:::

::: solution exr:pwr-claims
(a) Sai. Kilôoát là đơn vị của công suất, không phải của năng lượng. Lò sưởi nhận \qty{2.0}{kW} ở mọi thời điểm, nên mỗi giờ nó dùng \qty{2.0}{kW h}, tức \qty{7.2}{MJ}.

(b) Sai. Thanh tạ không chuyển động, nên theo @eq:pwr-fv công suất truyền cho thanh tạ bằng không. Cơ của chị vẫn dùng năng lượng hóa học để giữ thanh tạ trên cao, và năng lượng đó làm ấm cơ thể chị.

(c) Sai. Vật nặng nhận $\qty{100}{kg} \times \const{g} \times \qty{1.0}{m} = \qty{981}{J}$, còn lực kéo của chị thực hiện công $\qty{250}{N} \times \qty{4.0}{m} = \qty{1000}{J}$. Hệ ròng rọc trả ra ít năng lượng hơn chị đưa vào, với hiệu suất 0,981.

(d) Sai. $U_g$ của chị tăng $\qty{55}{kg} \times \const{g} \times \qty{0.20}{m} = \qty{108}{J}$ mỗi giây, nên chị cho công suất ít nhất \qty{108}{W}.
:::
