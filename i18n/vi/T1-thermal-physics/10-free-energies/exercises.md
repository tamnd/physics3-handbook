---
title: "Bài tập"
source: content/T1-thermal-physics/10-free-energies/exercises.md
source_hash: "13e2c871"
translator: agent
reviewed_by: ""
---

## Công lấy được

::: exercise exr:fre-bath {level=1 kind=computation}
Một bồn tắm chứa \qty{150}{kg} nước ở \qty{40}{°C}, trong căn nhà ở \qty{20}{°C}. Hãy dùng @ex:fre-three-boxes. (a) Tìm năng lượng nước bỏ ra khi nguội xuống \qty{20}{°C}. (b) Tìm công khả dụng của nước. (c) Một bình đun điện đã làm nóng bồn nước, và năng lượng ở (a) chính là công điện nó dùng. Có thể lấy lại được bao nhiêu phần của công ấy?
:::

::: exercise exr:fre-which-work {level=1 kind=context}
Các vật sau đặt trong một căn phòng ở \qty{20}{°C} và \qty{1}{bar}. Hãy cho biết mỗi vật có công khả dụng không, và nêu một cái máy hay một cách để lấy công ấy ra. (a) Một túi nước đá. (b) Một viên gạch ở \qty{20}{°C}. (c) Một chiếc phích đã hút hết không khí giữa hai lớp vỏ. (d) Một quả bóng bay đầy không khí ở \qty{20}{°C}. (e) Một viên gạch ở \qty{20}{°C} trên giá cao.
:::

::: exercise exr:fre-scuba {level=2 kind=estimation}
Bình của một thợ lặn chứa \qty{12}{L} không khí ở \qty{200}{bar} và \qty{20}{°C}. Không khí bên ngoài ở \qty{1.0}{bar} và \qty{20}{°C}. Coi không khí là khí lí tưởng. (a) Trước hết hãy đoán xem công khả dụng của bình nâng được một thợ lặn \qty{80}{kg} lên cao bao nhiêu. Sau đó tính độ cao ấy. (b) Một viên pin AA khi kiệt đã cho khoảng \qty{11}{kJ}. Bao nhiêu viên pin cho được nhiều công bằng chiếc bình? (c) Thợ lặn đã thở hết một nửa không khí. Bình có mất một nửa công khả dụng không? Hãy tính nó ở \qty{100}{bar}.
:::

::: exercise exr:fre-lukewarm {level=3 kind=derivation}
Một vật có nhiệt dung không đổi $C$ chênh với căn phòng một độ chênh nhỏ $\Delta T = T - T_0$. (a) Bắt đầu từ $W_\mathrm{av} = C[\Delta T - T_0\ln(1 + \Delta T/T_0)]$, hãy chứng minh rằng
$$ W_\mathrm{av} \approx \frac{C\,(\Delta T)^2}{2T_0} . $$
(b) So sánh với giá trị đúng \qty{2.73}{kJ} của một kilôgam nước ở \qty{40}{°C}. (c) Vì sao công khả dụng của một vật lạnh cũng dương? (d) Tìm tỉ phần khả dụng của năng lượng $C\,\Delta T$, và so sánh nó với hiệu suất của một động cơ Carnot bắt đầu ở $T$.
:::

## Năng lượng Helmholtz

::: exercise exr:fre-two-moles {level=1 kind=computation}
Hai mol khí lí tưởng nở từ \qty{10}{L} tới \qty{30}{L} ở nhiệt độ không đổi \qty{300}{K}. (a) Tìm $\Delta U$, $\Delta S$ và $\Delta F$. (b) Tìm công lớn nhất mà khí sinh được. (c) Trong một lần nở thật và nhanh, khí sinh \qty{4.0}{kJ}. Bao nhiêu entropy được sinh ra?
:::

::: exercise exr:fre-wall {level=2 kind=computation}
Một vách ngăn trượt được mà không để lọt khí, trong một xilanh kín đặt ở căn phòng \qty{298.15}{K} (@fig:fre-exr-wall). Bên trái vách có một mol khí lí tưởng, bên phải có hai mol. Gọi $x$ là phần thể tích ở bên trái. (a) Chứng minh rằng $F = -RT\left[\ln x + 2\ln(1 - x)\right]$ cộng một hằng số. (b) Tìm $x$ ứng với $F$ thấp nhất, và so sánh các áp suất khi đó. (c) Vách được giữ ở chính giữa rồi thả ra. Bao nhiêu công bị mất cho tới khi nó nằm yên?
:::

::: figure fig:fre-exr-wall {fig=t1-10-exr-wall width=1}
Vách trượt ở @exr:fre-wall. (a) Xilanh với vách ở chính giữa. (b) Năng lượng Helmholtz của hai khối khí theo phần thể tích $x$ ở bên trái, tính từ giá trị thấp nhất của nó.
:::

::: exercise exr:fre-light {level=2 kind=derivation}
Một chiếc hộp có thành nóng và không chứa gì khác thì chứa đầy ánh sáng. Với ánh sáng này $F = -\tfrac13 aT^4V$, trong đó $a$ là hằng số. (a) Tìm entropy và áp suất bằng @eq:fre-f-slopes. (b) Tìm năng lượng từ $U = F + TS$. (c) Chứng minh rằng $p = U/(3V)$. (d) Thể tích tăng gấp đôi khi giữ $T$. $U$ và $p$ thay đổi thế nào? Hãy so sánh với khí lí tưởng.
:::

## Năng lượng Gibbs

::: exercise exr:fre-potential {level=1 kind=context}
Hãy nêu tên thế nhiệt động mà phần giảm của nó cho câu trả lời, và nói vì sao. (a) Nhiệt lượng ngọn lửa gas cấp cho chiếc nồi trong một gian bếp thoáng. (b) Công điện của viên pin trong đèn pin. (c) Công của chất khí nở trong một xilanh bọc cách nhiệt kín. (d) Toàn bộ công mà một phản ứng có thể sinh ra trong một bình thép kín, đặt trong bể nước lớn.
:::

::: exercise exr:fre-diamond {level=2 kind=data}
Bảng cho các giá trị của một mol cacbon ở \qty{298.15}{K} và \qty{1}{bar} [@robie1995]. Entanpi được tính từ than chì.

| | $H$ (kJ) | $S$ (J/K) | $V$ (cm³) |
| --- | --- | --- | --- |
| than chì | 0 | 5,74 | 5,298 |
| kim cương | 1,9 | 2,38 | 3,417 |

(a) Tìm $\Delta G$ khi than chì biến thành kim cương ở \qty{1}{bar}. Dạng nào bền? (b) Vì sao kim cương trong tiệm không biến thành than chì? (c) Dùng @eq:fre-dg ở nhiệt độ không đổi để tìm áp suất mà tại đó hai dạng có cùng $G$ (@fig:fre-exr-diamond). Coi các thể tích là không đổi. (d) Trong lòng Trái Đất, cứ xuống thêm một kilômét thì áp suất tăng khoảng \qty{0.03}{GPa}. Phải xuống bao nhiêu kilômét mới tới áp suất ấy? Đá ở đó rất nóng, nên độ sâu thật còn lớn hơn.
:::

::: figure fig:fre-exr-diamond {fig=t1-10-exr-diamond width=0.8}
Năng lượng Gibbs của một mol than chì và của một mol kim cương ở \qty{298.15}{K} theo áp suất, cho @exr:fre-diamond. Cả hai được tính từ than chì ở \qty{1}{bar}. Độ dốc của mỗi đường là một thể tích.
:::

::: exercise exr:fre-vapour {level=3 kind=data}
Ở \qty{298.15}{K} và \qty{1}{bar}, một mol nước lỏng khi biến thành hơi nhận \qty{44.00}{kJ}, và entropy của nó tăng \qty{118.9}{J/K} [@cox1989]. (a) Tìm $\Delta G$. Trong căn phòng có hơi nước ở \qty{1}{bar}, nước có bay hơi hết không? (b) Dùng @eq:fre-dg, chứng minh rằng ở nhiệt độ không đổi, năng lượng Gibbs của một mol khí lí tưởng biến thiên $RT\ln(p_2/p_1)$. (c) Ở áp suất nào của hơi thì nước và hơi có cùng $G$? Bỏ qua biến thiên $G$ của chất lỏng. (d) Nếu $\Delta H$ và $\Delta S$ giữ nguyên thì ở nhiệt độ nào $\Delta G$ bằng không tại \qty{1}{bar}? Hãy so sánh với ấm nước sôi.
:::

::: exercise exr:fre-spring-transform {level=2 kind=derivation}
Một lò xo giãn ra một đoạn $x$ thì cất năng lượng $f(x) = \tfrac12 kx^2$. (a) Ở đây độ dốc $m$ có nghĩa là gì? (b) Tìm biến đổi Legendre $g(m)$. (c) Kiểm tra rằng $\mathrm{d}g/\mathrm{d}m = -x$. (d) Một vật nặng treo vào lò xo và kéo với lực $m$. Chứng minh rằng $g$ là năng lượng của cả lò xo và vật khi nằm yên. (e) Biến đổi $g$ thêm một lần nữa, với $x' = \mathrm{d}g/\mathrm{d}m$, để gặp lại $f$.
:::

## Pin và phản ứng

::: exercise exr:fre-cup {level=1 kind=estimation}
Một viên pin AA cho khoảng \qty{11}{kJ} trước khi cạn. (a) Hãy đoán xem phải mấy viên mới đun được một cốc nước, \qty{0.25}{kg}, từ \qty{20}{°C} tới \qty{100}{°C} bằng một sợi dây đốt nhỏ. Rồi tính con số ấy. (b) Pin điện thoại chứa \qty{15}{W.h}. Bằng bao nhiêu viên pin AA? (c) Một viên pin nặng \qty{23}{g}. Mỗi kilôgam pin cho bao nhiêu kilôjun? Bơ có \qty{30}{MJ/kg}.
:::

::: exercise exr:fre-daniell {level=1 kind=computation}
Loại pin từng nuôi những máy điện báo đầu tiên có một bản kẽm và một bản đồng nhúng trong dung dịch muối của chính chúng. Phản ứng là $\mathrm{Zn + Cu^{2+} \to Zn^{2+} + Cu}$, với $\Delta H = \qty{-218.3}{kJ/mol}$ và $\Delta S = \qty{-20.3}{J/(mol.K)}$ ở \qty{298.15}{K} [@cox1989]. (a) Tìm $\Delta G$ và điện áp. (b) Cứ mỗi mol kẽm, viên pin lí tưởng toả ra phòng bao nhiêu nhiệt? (c) Điện áp thay đổi bao nhiêu nếu đặt pin trong căn hầm lạnh hơn \qty{10}{K}?
:::

::: exercise exr:fre-recharge {level=1 kind=context}
Một viên pin sạc nhận vào \qty{2.2}{A.h} ở \qty{1.42}{V}. Sau đó nó cho ra \qty{1.9}{A.h} ở \qty{1.22}{V}. (a) Công đưa vào là bao nhiêu, công lấy ra là bao nhiêu? (b) Phần còn lại ở đâu? (c) Vì sao điện áp của bộ sạc phải cao hơn điện áp lúc nghỉ của pin? (d) Bạn của bạn nói rằng sạc pin là nạp thêm electron. Bạn trả lời thế nào?
:::

::: exercise exr:fre-button {level=2 kind=data}
Máy trợ thính chạy bằng một viên pin cúc áo biết thở (@fig:fre-exr-button). Kẽm của nó lấy oxi của không khí: $\mathrm{Zn + \tfrac12\,O_2 \to ZnO}$, với $z = 2$. Entropy của một mol oxi là \qty{205.15}{J/K} [@cox1989], các số khác lấy ở @ex:fre-cell-voltage. (a) Tìm $\Delta G$ và điện áp của viên pin lí tưởng. (b) Một viên pin thật cho \qty{650}{mA.h} ở \qty{1.25}{V}. Nó dùng hết bao nhiêu kẽm? (c) Nó hít vào bao nhiêu oxi, và viên pin nhẹ đi hay nặng thêm? (d) Bao nhiêu phần của $-\Delta G$ tới được máy trợ thính? (e) So với kích cỡ của mình, nó dùng được lâu hơn pin kiềm rất nhiều. Vì sao?
:::

::: figure fig:fre-exr-button {fig=t1-10-exr-button width=0.75}
Viên pin kẽm-không khí của @exr:fre-button, bổ đôi và vẽ to hơn thật nhiều lần. Một miếng dán bịt kín các lỗ cho tới khi dùng.
:::

::: exercise exr:fre-weston {level=2 kind=data}
Trong phần lớn thế kỉ trước, đơn vị vôn được giữ trong những viên pin thuỷ tinh chứa cađimi và thuỷ ngân, ngâm trong bể có nhiệt độ không đổi (@fig:fre-exr-weston). Phản ứng của chúng đưa $z = 2$ electron đi vòng. Từ \qty{0}{°C} tới \qty{40}{°C}, điện áp lúc nghỉ của một viên pin như thế là
$$ \mathcal{E} = \qty{1.01830}{V} - (\qty{40.6}{\micro V/K})(\theta - \qty{20}{°C}) - (\qty{0.95}{\micro V/K^2})(\theta - \qty{20}{°C})^2 , $$
trong đó $\theta$ là nhiệt độ tính bằng độ Celsius [@hamer1965]. (a) Tìm $\mathcal{E}$ và độ dốc của nó ở \qty{25}{°C}. (b) Tìm $\Delta G$, $\Delta S$ và $\Delta H$ của phản ứng ở \qty{25}{°C}. (c) Nhiệt độ của bể lệch đi \qty{0.01}{K} ở gần \qty{25}{°C}. Khi đó vôn sai đi bao nhiêu phần? (d) Ở đây chẳng ai đo nhiệt lượng cả. Vậy làm sao bạn vẫn tìm được $\Delta H$?
:::

::: figure fig:fre-exr-weston {fig=t1-10-exr-weston width=0.8}
Điện áp lúc nghỉ của một viên pin cađimi theo nhiệt độ, sau khi trừ đi giá trị ở \qty{20}{°C}, cho @exr:fre-weston. Đường thẳng tiếp xúc với đường cong tại \qty{25}{°C}.
:::

::: exercise exr:fre-inner {level=2 kind=computation}
Một viên pin có điện áp lúc nghỉ \qty{1.50}{V} và điện trở trong $r = \qty{0.30}{Ω}$. (a) Chứng minh rằng một tải có điện trở $R$ nhận được phần $R/(R + r)$ của $-\Delta G$. (b) Tìm phần ấy và công suất ở tải với $R = \qty{10}{Ω}$, \qty{1.0}{Ω} và \qty{0.30}{Ω}. (c) Tải \qty{0.30}{Ω} nhận công suất lớn nhất. Vì sao không ai làm đèn pin như vậy? (d) Phần ấy ra sao khi hai cực được nối bằng một sợi dây to?
:::

::: exercise exr:fre-engine-limit {level=3 kind=derivation}
Một phản ứng toả nhiệt, $\Delta H < 0$, và entropy của nó giảm, $\Delta S < 0$. Một động cơ và một pin nhiên liệu dùng nó trong căn phòng ở $T_0$. (a) Chứng minh rằng giới hạn của pin là $\Delta G/\Delta H = 1 - T_0\,\Delta S/\Delta H$. (b) Kể từ nhiệt độ $T_\mathrm{h}$ nào của vật nóng thì động cơ có giới hạn cao hơn? Tính nhiệt độ ấy cho hiđro với các số ở @ex:fre-fuel-cell. (c) Coi $\Delta H$ và $\Delta S$ là không đổi. Ở nhiệt độ này $\Delta G$ của phản ứng bằng bao nhiêu, và điều đó có nghĩa gì với ngọn lửa? (d) Ngọn lửa hiđro trong không khí nóng tới khoảng \qty{2400}{K}. Vì sao động cơ dùng ngọn lửa này rốt cuộc vẫn không thắng được pin nhiên liệu?
:::

::: exercise exr:fre-pressure {level=3 kind=derivation}
Xe buýt chở hiđro trong những bình có áp suất cao. (a) Đoán trước đã: áp suất tăng từ \qty{1}{bar} lên \qty{100}{bar}. Điện áp của pin nhiên liệu tăng gấp trăm, gấp đôi, hay hầu như không đổi? (b) Dùng $\Delta G = RT\ln(p_2/p_1)$ ở @exr:fre-vapour để chứng minh rằng hiđro ở áp suất $p$ làm điện áp tăng thêm $\dfrac{RT}{2F_\mathrm{c}}\ln\dfrac{p}{\qty{1}{bar}}$. (c) Tính lượng này ở \qty{298.15}{K} với \qty{100}{bar}. (d) Oxi lấy từ không khí, nơi áp suất riêng của nó là \qty{0.21}{bar}. Điện áp giảm đi bao nhiêu vì thế? (e) Bây giờ bỏ oxi đi. Cho hiđro ở \qty{100}{bar} vào một bên màng và hiđro ở \qty{1}{bar} vào bên kia. Có điện áp không? Nếu có thì công từ đâu ra?
:::
