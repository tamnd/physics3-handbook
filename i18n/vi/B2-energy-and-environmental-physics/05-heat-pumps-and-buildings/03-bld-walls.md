---
title: Nhiệt qua tường, cửa sổ và mái
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/03-bld-walls.md
source_hash: "27c9072a"
translator: agent
reviewed_by: ""
---

Máy điều hòa chuyển ra ngoài lượng nhiệt đi vào. Phần lớn nhiệt đó đi qua vỏ công trình: tường, cửa sổ và mái. Kilôoát giờ làm lạnh rẻ nhất là kilôoát giờ mà một lớp vỏ tốt hơn không bao giờ cho vào. Mục này cộng các nhiệt trở của T1 cho các bức tường thật, rồi để mặt trời chiếu lên chúng.

## Hệ số truyền nhiệt U

T1 đã thấy rằng nhiệt đi qua các lớp nối tiếp giống như dòng điện qua các điện trở nối tiếp, và các nhiệt trở cộng lại (T1, @eq:htr-series). Người làm xây dựng dùng nhiệt trở của một mét vuông, tính bằng $\unit{m^2 K/W}$. Một lớp dày $d$ có hệ số dẫn nhiệt $k$ có nhiệt trở $d/k$. Mỗi mặt của bức tường thêm một nhiệt trở riêng, cho lớp không khí mỏng bám vào nó và truyền nhiệt bằng đối lưu và bức xạ.

::: definition def:bld-u-value (Hệ số truyền nhiệt U)
**Hệ số truyền nhiệt U** của một bức tường, cửa sổ hay mái là dòng nhiệt ổn định đi qua một mét vuông của nó cho mỗi kelvin chênh lệch giữa không khí ở hai bên. Nó là nghịch đảo của nhiệt trở tổng của một mét vuông, từ không khí ở bên này tới không khí ở bên kia.
:::

Với một bức tường nhiều lớp,
$$ U = \frac{1}{R_\mathrm{si} + \sum_i d_i/k_i + R_\mathrm{se}} , $$ {#eq:bld-u}
trong đó $R_\mathrm{si}$ và $R_\mathrm{se}$ là nhiệt trở của mặt trong và mặt ngoài. Khi đó dòng nhiệt qua diện tích $A$ là $\dot Q = U A\,(T_\mathrm{o} - T_\mathrm{i})$. ISO 6946 cho $R_\mathrm{si} = \qty{0.13}{m^2 K/W}$ với một bức tường, khi nhiệt chảy theo phương ngang, và $R_\mathrm{se} = \qty{0.04}{m^2 K/W}$ [@iso1996, tbl. 1]. Mặt ngoài có nhiệt trở nhỏ hơn vì gió quét lớp không khí của nó đi. Với nhiệt chảy xuống qua mái vào phòng, $R_\mathrm{si}$ tăng lên $\qty{0.17}{m^2 K/W}$, vì không khí ấm ở trên một trần mát thì đứng yên. Quy chuẩn Việt Nam về năng lượng trong công trình, QCVN 09:2017/BXD, dùng cùng các giá trị này và liệt kê hệ số dẫn nhiệt của các vật liệu thông dụng [@bxd2017, pp. 21-23].

::: example ex:bld-brick-wall (Một bức tường gạch trong mùa nóng)
Một căn phòng ở $\qty{27}{°C}$ có $\qty{10}{m^2}$ tường ngoài bằng gạch đất sét đặc, dày $\qty{220}{mm}$, với $\qty{15}{mm}$ vữa xi măng trát mỗi bên. Đường phố ở $\qty{35}{°C}$. Tìm hệ số truyền nhiệt U và nhiệt đi vào. Sau đó thêm $\qty{50}{mm}$ xốp polystyrene giãn nở ở mặt ngoài và tìm lại các đại lượng ấy. Hệ số dẫn nhiệt là $\qty{0.81}{W/(m.K)}$ với gạch, $\qty{0.93}{W/(m.K)}$ với vữa và $\qty{0.04}{W/(m.K)}$ với xốp [@bxd2017, pp. 22, 26].

*Ước lượng.* Riêng gạch cho khoảng $0{,}22/0{,}8 \approx \qty{0.3}{m^2 K/W}$, và hai mặt thêm khoảng 0,2. Vậy $U \approx 2$, và $2 \times 10 \times 8 \approx \qty{160}{W}$. Riêng xốp cho $0{,}05/0{,}04 = \qty{1.25}{m^2 K/W}$, lớn hơn gạch nhiều.

*Lời giải.* Theo @eq:bld-u,
$$ R = 0.13 + \frac{0.015}{0.93} + \frac{0.220}{0.81} + \frac{0.015}{0.93} + 0.04 = \qty{0.474}{m^2 K/W} , $$
nên $U = \qty{2.11}{W/(m^2 K)}$ và $\dot Q = 2{,}11 \times 10 \times 8 = \qty{169}{W}$. Xốp thêm $\qty{1.25}{m^2 K/W}$, nên $R = \qty{1.724}{m^2 K/W}$, $U = \qty{0.58}{W/(m^2 K)}$ và $\dot Q = \qty{46}{W}$.

*Kiểm tra.* Xốp dày bằng một phần tư lớp gạch nhưng có nhiệt trở lớn hơn bốn lần. QCVN 09 yêu cầu tường của các công trình lớn có điều hòa không khí có nhiệt trở tổng ít nhất $\qty{0.56}{m^2 K/W}$, tức $U \le \qty{1.79}{W/(m^2 K)}$ [@bxd2017, p. 10]. Theo phép tính này, bức tường gạch trần không đạt, còn bức tường có xốp đạt dễ dàng. Bảng các loại tường thông dụng trong quy chuẩn cho 0,62 với bức tường trần, và phần ghi chú xem xét khoảng chênh này.
:::

::: figure fig:bld-wall {fig=b2-05-wall width=0.85 interactive=bld-wall}
Nhiệt độ qua bức tường của @ex:bld-brick-wall, từ đường phố ở $\qty{35}{°C}$ tới căn phòng ở $\qty{27}{°C}$. Khi không có xốp, các bước nhảy ở hai mặt nhỏ và gạch chịu phần lớn độ giảm; mặt trong ở $\qty{29.2}{°C}$. Với $\qty{50}{mm}$ xốp bên ngoài, xốp chịu phần lớn độ giảm, dòng nhiệt giảm từ 16,9 xuống $\qty{4.6}{W/m^2}$, và mặt trong ở $\qty{27.6}{°C}$. Trong hình động, bạn chọn bề dày của gạch, của xốp và nhiệt độ ngoài trời.
:::

@fig:bld-wall cho thấy nhiệt độ giảm ở đâu. Ở trạng thái dừng, cùng một dòng nhiệt đi qua mọi lớp, nên mỗi lớp chịu một phần độ giảm tỉ lệ với nhiệt trở của nó. Mặt trong của bức tường trần ấm hơn căn phòng $\qty{2.2}{K}$. Người trong phòng cảm thấy hơi ấm đó qua bức xạ, ngay cả khi nhiệt kế chỉ $\qty{27}{°C}$.

## Cửa sổ

Kính là một chất cách nhiệt kém, và một lớp kính đơn mỏng đến mức hai mặt của nó làm phần lớn công việc. Một tấm kính $\qty{6}{mm}$ có $R = 0{,}13 + 0{,}006/0{,}78 + 0{,}04 = \qty{0.178}{m^2 K/W}$ và $U = \qty{5.6}{W/(m^2 K)}$. Hai lớp kính $\qty{4}{mm}$ với $\qty{15}{mm}$ không khí tĩnh ở giữa thêm $\qty{0.17}{m^2 K/W}$ của lớp không khí [@iso1996, tbl. 2], và $U = \qty{2.9}{W/(m^2 K)}$. Một cửa sổ $\qty{2}{m^2}$ với chênh lệch $\qty{8}{K}$ cho qua $\qty{90}{W}$ với một lớp kính và $\qty{46}{W}$ với hai lớp.

Ở khí hậu nóng, dòng nhiệt đó không phải là tải chính. Ánh nắng đi qua kính và bị hấp thụ bên trong. Phần ánh nắng chiếu lên cửa sổ trở thành nhiệt trong phòng là hệ số hấp thụ nhiệt mặt trời của nó, SHGC. QCVN 09 đổi hệ số che nắng SC cũ hơn theo $\mathrm{SHGC} = 0{,}86\,\mathrm{SC}$, nên kính trong, loại chuẩn với $\mathrm{SC} = 1$, có SHGC bằng 0,86 [@bxd2017, p. 8]. Lấy một cửa sổ hướng tây $\qty{2}{m^2}$ vào buổi chiều, với $\qty{400}{W/m^2}$ nắng chiếu lên nó, một giá trị tròn. Khi đó nó cho vào $2 \times 400 \times 0{,}86 = \qty{690}{W}$, gấp tám lần dòng nhiệt qua một lớp kính. Lớp kính thứ hai hầu như không giúp được gì với lượng đó. Kính màu hay kính phủ, rèm che bên ngoài kính và mái hiên sâu thì giúp được. Với một bức tường hướng đông hay tây có kính trên 40 phần trăm diện tích, quy chuẩn yêu cầu SHGC tối đa 0,46 [@bxd2017, tbl. 2.1].

## Mặt trời trên tường và mái

Mặt trời cũng làm nóng tường và mái. Mặt ngoài của chúng hấp thụ một phần $a$ của ánh nắng chiếu lên nó, gọi là hệ số hấp thụ. Nhiệt hấp thụ làm mặt ngoài nóng hơn không khí, và một phần của nó chảy tiếp vào phòng.

::: derivation der:bld-sol-air (Nhiệt độ không khí-mặt trời)
Cho ánh nắng cường độ $I$ chiếu lên mặt ngoài của một mái, ở nhiệt độ $T_\mathrm{f}$, trong không khí ở $T_\mathrm{o}$. Mặt mái hấp thụ $aI$ cho mỗi mét vuông. Nó mất nhiệt cho không khí với tốc độ $h_\mathrm{o}(T_\mathrm{f} - T_\mathrm{o})$, trong đó $h_\mathrm{o} = 1/R_\mathrm{se}$ tính cả đối lưu lẫn bức xạ, như thể xung quanh ở nhiệt độ của không khí. Một mái hướng lên bầu trời, lạnh hơn không khí, và mất thêm $\varepsilon \Delta R$ cho bầu trời bằng bức xạ. Phần còn lại chảy vào trong:
$$ q = aI - \varepsilon \Delta R - h_\mathrm{o}(T_\mathrm{f} - T_\mathrm{o}) . $$
Viết nó thành $q = h_\mathrm{o}(T_\mathrm{sa} - T_\mathrm{f})$, dòng nhiệt mà không khí ở nhiệt độ $T_\mathrm{sa}$ sẽ đẩy vào mặt mái khi không có chút nắng nào. Khi đó
$$ T_\mathrm{sa} = T_\mathrm{o} + \frac{aI - \varepsilon \Delta R}{h_\mathrm{o}} . $$ {#eq:bld-sol-air}
Mặt ngoài giờ gặp không khí ở $T_\mathrm{sa}$ qua nhiệt trở $R_\mathrm{se}$, nên hệ số truyền nhiệt U của @eq:bld-u áp dụng không đổi, và dòng nhiệt vào phòng là $q = U(T_\mathrm{sa} - T_\mathrm{i})$.
:::

Nhiệt độ không khí-mặt trời gộp mặt trời vào nhiệt độ ngoài trời, nên mọi phép tính cho tường vẫn đúng. Với $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$, mỗi $\qty{100}{W/m^2}$ nắng được hấp thụ thêm $\qty{4}{K}$.

::: figure fig:bld-sol-air {fig=b2-05-sol-air width=0.85}
Nhiệt độ không khí-mặt trời của một mái bằng theo hệ số hấp thụ của nó. Không khí ở $\qty{35}{°C}$, ánh nắng $\qty{900}{W/m^2}$, $\varepsilon \Delta R = \qty{60}{W/m^2}$ và $h_\mathrm{o} = \qty{25}{W/(m^2 K)}$ đều là các giá trị mô hình tròn. Các chấm đánh dấu các bề mặt lấy từ các bảng của QCVN 09 [@bxd2017, pp. 24-25]: tôn sáng màu và gạch men trắng, 0,26; sơn trắng, 0,40; bê tông nhẵn, tới 0,65; sơn sẫm màu, 0,73; tôn đen, 0,86.
:::

::: example ex:bld-roof (Một mái bằng lúc giữa trưa)
Phòng trên cùng của một ngôi nhà được giữ ở $\qty{26}{°C}$ dưới một mái bằng $\qty{30}{m^2}$: $\qty{100}{mm}$ bê tông cốt thép với $\qty{15}{mm}$ vữa trát bên dưới. Lúc giữa trưa, không khí ở $\qty{35}{°C}$ và mặt trời cho $\qty{900}{W/m^2}$. Lấy $\varepsilon \Delta R = \qty{60}{W/m^2}$. Tìm nhiệt đi vào khi bê tông để trần, với $a = 0{,}65$, và khi nó được lát gạch men trắng, với $a = 0{,}26$. Bê tông có $k = \qty{1.55}{W/(m.K)}$ [@bxd2017, p. 21].

*Ước lượng.* Mái trần hấp thụ khoảng $\qty{600}{W/m^2}$, làm nhiệt độ không khí-mặt trời tăng khoảng $\qty{20}{K}$. Một mái có $U \approx 3$ với $\qty{30}{K}$ chênh lệch qua nó cho vào khoảng $\qty{90}{W/m^2}$.

*Lời giải.* Với nhiệt chảy xuống, $R = 0{,}17 + 0{,}100/1{,}55 + 0{,}015/0{,}93 + 0{,}04 = \qty{0.291}{m^2 K/W}$ và $U = \qty{3.44}{W/(m^2 K)}$. Theo @eq:bld-sol-air, mái trần có
$$ T_\mathrm{sa} = 35 + \frac{0.65 \times 900 - 60}{25} = \qty{56.0}{°C} , $$
nên $q = 3{,}44 \times (56{,}0 - 26) = \qty{103}{W/m^2}$, và $\qty{3.1}{kW}$ cho cả mái. Gạch men trắng cho $T_\mathrm{sa} = \qty{42.0}{°C}$, $q = \qty{55}{W/m^2}$ và $\qty{1.6}{kW}$.

*Kiểm tra.* Riêng mái trần đã cần gần hết $\qty{3.52}{kW}$ của máy ở @tbl:bld-daikin. Với $\qty{50}{mm}$ xốp, $R$ trở thành $\qty{1.541}{m^2 K/W}$, và mái trần cho vào $\qty{0.58}{kW}$, mái trắng $\qty{0.31}{kW}$. QCVN 09 yêu cầu $R \ge \qty{1.00}{m^2 K/W}$ cho mái bằng, hoặc 0,80 cho mái phản xạ 0,70 đến 0,75 ánh nắng [@bxd2017, p. 10].
:::

Các đáp số của @ex:bld-roof chỉ đúng lúc giữa trưa, và chỉ khi mái đã có thời gian ổn định. Một mái bê tông $\qty{100}{mm}$ trữ nhiều nhiệt và cần hàng giờ để nóng xuyên qua. Vì thế nhiệt tới phòng vào cuối buổi chiều và sang buổi tối, nhỏ hơn và muộn hơn các phép tính dừng cho biết. Trên cả một ngày, dòng nhiệt trung bình theo nhiệt độ không khí-mặt trời trung bình. Trung bình trong hai mươi bốn giờ, mặt trời cho ít hơn $\qty{900}{W/m^2}$ nhiều, nhưng các tỉ lệ vẫn giữ nguyên. Một mái sáng màu và một lớp xốp giảm tải của phòng trên cùng nhiều lần, với giá thấp hơn nhiều so với một máy điều hòa lớn hơn.

| Bộ phận | Các lớp | $R$ ($\unit{m^2 K/W}$) | $U$ ($\unit{W/(m^2 K)}$) |
| --- | --- | --- | --- |
| Tường | gạch đặc 105 | 0,33 | 3,01 |
| Tường | gạch đặc 220 | 0,47 | 2,11 |
| Tường | gạch rỗng 220 | 0,63 | 1,60 |
| Tường | khối bê tông khí 200 | 1,51 | 0,66 |
| Tường | gạch đặc 220 + xốp 50 | 1,72 | 0,58 |
| Cửa sổ | một lớp kính, 6 | 0,18 | 5,63 |
| Cửa sổ | hai lớp kính, 4 + không khí 15 + 4 | 0,35 | 2,86 |
| Mái | bê tông 100 | 0,29 | 3,44 |
| Mái | bê tông 100 + xốp 50 | 1,54 | 0,65 |

: Nhiệt trở tổng và hệ số truyền nhiệt U của một số tường, cửa sổ và mái, theo @eq:bld-u. Bề dày tính bằng milimét, và tường và mái có $\qty{15}{mm}$ vữa trên mỗi mặt được trát. Hệ số dẫn nhiệt lấy theo QCVN 09: gạch đặc 0,81, gạch rỗng 0,52, bê tông khí 0,153, kính 0,78, bê tông 1,55 và xốp $\qty{0.04}{W/(m.K)}$ [@bxd2017, pp. 21-22, 26]. Quy chuẩn yêu cầu tường có $U \le 1{,}79$ và mái bằng có $U \le \qty{1.00}{W/(m^2 K)}$. {#tbl:bld-u-values}

::: figure fig:bld-u-values {fig=b2-05-u-values width=0.85}
Hệ số truyền nhiệt U của @tbl:bld-u-values dưới dạng các thanh. Các đường nét đứt là giới hạn của QCVN 09 cho tường và mái bằng của các công trình lớn có điều hòa không khí, $U \le 1{,}79$ và $U \le \qty{1.00}{W/(m^2 K)}$ [@bxd2017, p. 10]. Với cửa sổ, quy chuẩn đặt giới hạn cho SHGC thay vì cho hệ số truyền nhiệt U.
:::

@tbl:bld-u-values và @fig:bld-u-values tập hợp các phép tính như vậy. Một bức tường bằng khối bê tông khí có nhiệt trở gấp ba lần gạch đặc cùng bề dày, vì các lỗ rỗng của nó chứa đầy không khí tĩnh. Các bộ phận tệ nhất của mọi lớp vỏ là mái bê tông trần và kính một lớp, và chúng cũng là những bộ phận bị mặt trời chiếu mạnh nhất.

::: check chk:bld-walls
1. Tìm hệ số truyền nhiệt U của một lớp xốp $\qty{100}{mm}$ với $k = \qty{0.04}{W/(m.K)}$, với hai mặt của một bức tường.
2. Một bức tường có $U = \qty{2}{W/(m^2 K)}$. Bao nhiêu nhiệt đi qua $\qty{15}{m^2}$ của nó khi chênh lệch qua nó là $\qty{10}{K}$?
3. Tìm nhiệt độ không khí-mặt trời của một mái có $a = 0{,}86$ trong không khí ở $\qty{35}{°C}$, với các giá trị của @fig:bld-sol-air.
4. Vì sao lớp kính thứ hai giúp ít trước ánh nắng?
:::
