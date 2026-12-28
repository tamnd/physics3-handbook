---
title: Tranzito lưỡng cực
source: content/E2-electronics/04-transistors/01-trn-bjt.md
source_hash: "bac2610c"
translator: agent
reviewed_by: ""
---

Tranzito trong @fig:trn-opening là 2N3904, một linh kiện nhỏ có vỏ nhựa đen và ba chân. Nó là một trong những tranzito thông dụng nhất thế giới, và giá chỉ vài xu. Mục này mô tả nó theo bảng thông số [@onsemi2021bjt]. Mục đưa ra định luật đặt ra dòng điện của nó, tỉ số giữa hai dòng điện, các đường đặc trưng và các giới hạn. Mô tả ấy đúng cho mọi tranzito lưỡng cực, mỗi loại với những con số riêng.

## Hai lớp chuyển tiếp trong một tinh thể

::: figure fig:trn-structure {fig=e2-04-structure width=1}
(a) Ba lớp của một tranzito npn, phóng to rất nhiều. Cực phát (n) được pha tạp mạnh, cực gốc (p) mỏng, còn cực góp (n) rộng. Lớp chuyển tiếp của cực phát được phân cực thuận, lớp chuyển tiếp của cực góp được phân cực ngược. Phần lớn electron rời cực phát băng qua cực gốc mỏng và bị cuốn vào cực góp; một ít electron dừng lại ở dây cực gốc. (b) Kí hiệu, với ba dòng điện tính theo chiều quen dùng. Bên cạnh là vỏ của 2N3904 nhìn từ mặt phẳng, với các chân E, B và C từ trái sang phải [@onsemi2021bjt].
:::

Lấy một tinh thể silic và pha tạp nó thành ba lớp: n, rồi p, rồi n, như trên @fig:trn-structure (a). Có hai lớp chuyển tiếp pn quay lưng vào nhau. Nếu chúng nằm xa nhau, linh kiện sẽ chỉ là hai điốt, và không dòng điện nào đi được từ đầu này sang đầu kia, vì một trong hai lớp chuyển tiếp sẽ chặn nó. Điều làm nên tranzito là lớp ở giữa: nó mỏng đến mức, cỡ một micrômét, mà hai lớp chuyển tiếp làm việc cùng nhau.

::: definition def:trn-bjt (Tranzito lưỡng cực)
**Tranzito lưỡng cực** là một tinh thể có ba lớp, cực phát, cực gốc và cực góp, theo thứ tự npn hoặc pnp. Trong tranzito npn, dòng điện cực gốc $I_\mathrm{B}$ và dòng điện cực góp $I_\mathrm{C}$ chạy vào linh kiện, còn dòng điện cực phát $I_\mathrm{E}$ chạy ra. Các hiệu điện thế được tính từ cực phát. $V_\mathrm{BE}$ là điện thế của cực gốc trừ điện thế của cực phát, còn $V_\mathrm{CE}$ là điện thế của cực góp trừ điện thế của cực phát.
:::

Khi dùng bình thường, lớp chuyển tiếp của cực phát được phân cực thuận, với $V_\mathrm{BE}$ khoảng $\qty{0.65}{V}$. Lớp chuyển tiếp của cực góp được phân cực ngược, cực góp dương hơn cực gốc. Vậy làm sao dòng điện đi qua được một lớp chuyển tiếp đang phân cực ngược? Lớp chuyển tiếp thuận đẩy electron từ cực phát vào cực gốc, như trong mọi điốt. Trong điốt, chúng sẽ gặp lỗ trống trong lớp p và biến mất. Ở đây cực gốc mỏng đến mức gần như mọi electron tới được lớp chuyển tiếp thứ hai trước. Điện trường của lớp này, vốn chặn lỗ trống của cực gốc, kéo các electron sang cực góp. Như vậy dòng điện của cực phát đi tiếp vào cực góp, qua một lớp chuyển tiếp đang phân cực ngược.

Một ít electron vẫn biến mất trong cực gốc, và một ít lỗ trống đi từ cực gốc sang cực phát. Cả hai đều cần một dòng điện nhỏ chạy vào cực gốc, gọi là dòng điện cực gốc. Điện tích được bảo toàn, nên ba dòng điện tuân theo định luật Kirchhoff:
$$ I_\mathrm{E} = I_\mathrm{C} + I_\mathrm{B} . $$ {#eq:trn-currents}
Mức pha tạp và bề dày của cực gốc được chọn để dòng điện cực gốc chỉ bằng khoảng một phần trăm dòng điện cực góp. Cực phát được pha tạp mạnh hơn nhiều so với cực gốc, để ít lỗ trống đi sai chiều. Tranzito pnp cũng như vậy, chỉ đảo ngược các lớp, các dòng điện và các hiệu điện thế; chương này dùng loại npn.

## Định luật của dòng điện cực góp

Các electron băng qua lớp chuyển tiếp của cực phát tuân theo định luật điốt ở @sec:dio-shockley. Số electron tăng theo hàm mũ của hiệu điện thế thuận, và gần như tất cả tới được cực góp. Vì vậy dòng điện cực góp là một hàm mũ của $V_\mathrm{BE}$. Hiệu điện thế của cực góp hầu như không ảnh hưởng, miễn là nó cao hơn cực gốc.

::: law law:trn-ebers-moll (Định luật của tranzito) {lean="none: an empirical law of a device; the evidence is the measured curve of each transistor, as in the data sheet of the 2N3904"}
Giả sử cực góp cao hơn cực phát quá vài phần mười vôn. Khi đó dòng điện cực góp của tranzito lưỡng cực là
$$ I_\mathrm{C} = I_\mathrm{S}\,\mathrm{e}^{V_\mathrm{BE}/V_\mathrm{T}} , $$ {#eq:trn-ic}
trong đó $V_\mathrm{T} = k_\mathrm{B}T/e$ là điện áp nhiệt và $I_\mathrm{S}$ là dòng điện bão hoà của tranzito.
:::

Định luật này giống @eq:dio-shockley với $n = 1$, và đó không phải là ngẫu nhiên. Dòng điện tới được cực góp là phần lí tưởng của dòng điện qua lớp chuyển tiếp. Các hạt tải biến mất trong lớp chuyển tiếp, thứ đã làm cho $n = 2$ ở 1N4148, thì rơi vào dòng điện cực gốc. Vì vậy dòng điện cực góp theo đúng hàm mũ lí tưởng qua nhiều bậc mười. Ở $\qty{25}{°C}$, cứ mỗi lần dòng điện tăng mười lần, hiệu điện thế tăng thêm $V_\mathrm{T}\ln 10 = \qty{59}{mV}$.

::: figure fig:trn-vbe {fig=e2-04-vbe width=0.9}
Dòng điện cực góp (đường trên) và dòng điện cực gốc (đường dưới) của 2N3904 trên thang logarit, theo $V_\mathrm{BE}$, ở $\qty{25}{°C}$. Đường trên là @eq:trn-ic với $I_\mathrm{S} = \qty{10}{fA}$ và một điện trở $\qty{1}{Ω}$ ở cực phát, làm nó cong xuống trên $\qty{10}{mA}$. Các chấm được đọc từ đường đặc trưng điển hình trong bảng thông số [@onsemi2021bjt]. Đường dưới là đường trên chia cho 150. Mỗi bước $\qty{59}{mV}$ nhân cả hai dòng điện lên mười lần.
:::

@fig:trn-vbe cho thấy định luật ấy với 2N3904, mà đường đặc trưng điển hình trong bảng thông số cho $V_\mathrm{BE} = \qty{0.65}{V}$ ở $I_\mathrm{C} = \qty{1}{mA}$. Khi đó $I_\mathrm{S} = \qty{1}{mA} \times \mathrm{e}^{-\qty{0.65}{V}/\qty{25.69}{mV}} = \qty{10}{fA}$, mười femtôampe. Cũng như $I_\mathrm{S}$ của điốt, đây là con số làm cho định luật khớp với số liệu, chứ không phải một dòng điện mà ta đo được. Ở $\qty{10}{mA}$, định luật cho $\qty{0.709}{V}$, còn bảng thông số cho $\qty{0.725}{V}$. Ở $\qty{100}{mA}$, định luật cho $\qty{0.768}{V}$, còn bảng thông số cho $\qty{0.87}{V}$. Phần hiệu điện thế dư ra là sụt áp của dòng điện trên điện trở của silic và của các chân, khoảng $\qty{1}{Ω}$.

::: example ex:trn-ten-percent (Tăng hiệu điện thế mười phần trăm)
*Bài toán.* Một tranzito 2N3904 mang $I_\mathrm{C} = \qty{0.14}{mA}$ ở $V_\mathrm{BE} = \qty{0.60}{V}$, như trên @fig:trn-predict. Tìm dòng điện cực góp ở $V_\mathrm{BE} = \qty{0.66}{V}$.

*Lời giải.* Theo @eq:trn-ic, tỉ số của hai dòng điện chỉ phụ thuộc vào độ thay đổi $\Delta V = \qty{0.06}{V}$:
$$ I_\mathrm{C,2} = I_\mathrm{C,1}\,\mathrm{e}^{\Delta V/V_\mathrm{T}} = \qty{0.14}{mA} \times \mathrm{e}^{\qty{0.06}{V}/\qty{25.69}{mV}} = \qty{1.4}{mA} . $$

*Kiểm tra.* Hàm mũ bằng $\mathrm{e}^{2{,}34} = 10{,}3$, nên $\qty{60}{mV}$ nhỉnh hơn một bước $\qty{59}{mV}$ trên @fig:trn-vbe một chút, và dòng điện tăng mười lần. Định luật với $I_\mathrm{S} = \qty{10}{fA}$ cũng cho $\qty{1.4}{mA}$ ở $\qty{0.66}{V}$. Hiệu điện thế tăng 10 % làm dòng điện tăng mười lần, và đó là câu trả lời cho @fig:trn-predict.
:::

Ví dụ này có một bài học cho thiết kế: không thể điều khiển tranzito bằng một hiệu điện thế cố định đặt vào cực gốc. Chỉ cần $V_\mathrm{BE}$ thay đổi $\qty{18}{mV}$ là dòng điện tăng gấp đôi. Nhiệt độ làm $V_\mathrm{BE}$ dịch đi khoảng $\qty{-2}{mV}$ cho mỗi kelvin, như ở điốt, nên một ngày nóng làm dòng điện thay đổi nhiều lần. Mạch nào chạy được cũng đặt dòng điện theo một cách khác, và để $V_\mathrm{BE}$ tự tìm lấy giá trị của nó.

## Hệ số khuếch đại dòng điện

Dòng điện cực gốc cũng là một hàm mũ của $V_\mathrm{BE}$, như đường dưới trên @fig:trn-vbe cho thấy. Hai đường song song với nhau, nên tỉ số của hai dòng điện hầu như không đổi dọc theo chúng. Tỉ số ấy có tên riêng.

::: definition def:trn-gain (Hệ số khuếch đại dòng điện)
**Hệ số khuếch đại dòng điện** $\beta$ của tranzito lưỡng cực trong vùng tích cực là tỉ số giữa dòng điện cực góp và dòng điện cực gốc của nó, $\beta = I_\mathrm{C}/I_\mathrm{B}$. Bảng thông số gọi nó là $h_\mathrm{FE}$.
:::

Có $\beta$, dòng điện cực gốc đặt ra dòng điện cực góp: $I_\mathrm{C} = \beta I_\mathrm{B}$. Đây là mô hình đầu tiên quen dùng của tranzito, và nó đủ tốt cho một khoá. Về mặt vật lí, $V_\mathrm{BE}$ đặt ra cả hai dòng điện, và $I_\mathrm{B}$ là dòng nhỏ hơn. Nhưng một điện trở mắc nối tiếp với cực gốc giữ $I_\mathrm{B}$ ổn định tốt hơn nhiều so với giữ $V_\mathrm{BE}$, nên người thiết kế nghĩ theo dòng điện cực gốc.

Điểm yếu của mô hình chính là $\beta$. Bảng thông số của 2N3904 cho $\beta$ trong khoảng từ 100 đến 300 ở $I_\mathrm{C} = \qty{10}{mA}$ [@onsemi2021bjt]. Hai linh kiện trong cùng một túi có thể chênh nhau ba lần. Hệ số khuếch đại cũng nhỏ hơn ở hai đầu của dải dòng điện: ít nhất 70 ở $\qty{1}{mA}$, 60 ở $\qty{50}{mA}$, và chỉ 30 ở $\qty{100}{mA}$. Nó còn tăng theo nhiệt độ, nên một mạch chạy được nhờ đúng giá trị $\beta$ thì chỉ chạy với một linh kiện, ở một nhiệt độ. Các hình vẽ của chương này dùng $\beta = 150$ cho một linh kiện điển hình.

::: example ex:trn-base-current (Dòng điện cực gốc ở 10 mA)
*Bài toán.* Một tranzito 2N3904 phải mang $I_\mathrm{C} = \qty{10}{mA}$ trong vùng tích cực. Nó cần dòng điện cực gốc bao nhiêu, với $\beta$ nhỏ nhất và lớn nhất trong bảng thông số? $V_\mathrm{BE}$ bằng bao nhiêu?

*Lời giải.* Với $\beta = 300$, $I_\mathrm{B} = \qty{10}{mA}/300 = \qty{33}{\mu A}$. Với $\beta = 100$, $I_\mathrm{B} = \qty{10}{mA}/100 = \qty{100}{\mu A}$. Đường đặc trưng điển hình trong bảng thông số cho $V_\mathrm{BE} = \qty{0.725}{V}$, dù hệ số khuếch đại là bao nhiêu.

*Kiểm tra.* Dòng điện cực phát bằng $I_\mathrm{C} + I_\mathrm{B}$, trong khoảng từ $\qty{10.03}{mA}$ đến $\qty{10.1}{mA}$, nên trong hầu hết các trường hợp có thể coi $I_\mathrm{E} = I_\mathrm{C}$. Dòng điện cực gốc bất định đến ba lần, còn $V_\mathrm{BE}$ chỉ bất định vài chục milivôn.
:::

## Các đường đặc trưng ra

::: figure fig:trn-output {fig=e2-04-output width=1}
Các đường đặc trưng ra của một tranzito 2N3904 có $\beta = 150$ và $V_\mathrm{A} = \qty{120}{V}$, theo mô hình của @eq:trn-ic. Chúng cho dòng điện cực góp theo $V_\mathrm{CE}$, với dòng điện cực gốc từ $\qty{10}{\mu A}$ đến $\qty{50}{\mu A}$. (a) Đến $\qty{10}{V}$. Trong vùng tích cực, mỗi đường gần như nằm ngang ở mức $\beta I_\mathrm{B}$; từ $\qty{5}{V}$ đến $\qty{10}{V}$ nó chỉ tăng khoảng 4 %. Khi không có dòng điện cực gốc, tranzito ở vùng ngắt. (b) Vôn đầu tiên. Dưới khoảng $\qty{0.2}{V}$, tranzito ở vùng bão hoà, và dòng điện của nó nhỏ hơn $\beta I_\mathrm{B}$.
:::

Tranzito có hai dòng điện và hai hiệu điện thế, nên một đường cong không mô tả hết được nó. Đồ thị quen dùng giữ cố định dòng điện cực gốc và vẽ dòng điện cực góp theo $V_\mathrm{CE}$, mỗi dòng điện cực gốc một đường, như trên @fig:trn-output. Đồ thị có ba vùng.

- Trong *vùng tích cực*, $V_\mathrm{CE}$ lớn hơn vài phần mười vôn. Dòng điện cực góp gần bằng $\beta I_\mathrm{B}$, dù hiệu điện thế là bao nhiêu. Tranzito hoạt động như một nguồn dòng do cực gốc điều khiển. Đây là vùng của các bộ khuếch đại, @sec:trn-bias.
- Trong *vùng bão hoà*, $V_\mathrm{CE}$ nhỏ hơn khoảng $\qty{0.2}{V}$. Cả hai lớp chuyển tiếp đều phân cực thuận, và dòng điện cực góp nhỏ hơn $\beta I_\mathrm{B}$. Mạch bên ngoài đặt ra dòng điện ấy. Tranzito hoạt động như một công tắc đóng có sụt áp nhỏ.
- Trong *vùng ngắt*, không có dòng điện cực gốc, và dòng điện cực góp rất nhỏ, với 2N3904 nhiều nhất là $\qty{50}{nA}$ ở $\qty{30}{V}$ [@onsemi2021bjt]. Tranzito hoạt động như một công tắc mở.

Vì sao các đường trong vùng tích cực không nằm ngang hẳn? $V_\mathrm{CE}$ lớn hơn làm vùng nghèo của cực góp lấn sâu vào cực gốc. Cực gốc mỏng đi, và electron băng qua nó dễ hơn. Khi ấy dòng điện tăng chậm theo hiệu điện thế:
$$ I_\mathrm{C} = \beta I_\mathrm{B}\left(1 + \frac{V_\mathrm{CE}}{V_\mathrm{A}}\right) , $$ {#eq:trn-early}
trong đó $V_\mathrm{A}$ là *điện áp Early*, mang tên James Early, người giải thích hiện tượng này năm 1952 [@early1952]. Các đường đặc trưng điển hình của 2N3904 cho khoảng $\qty{120}{V}$. Với $I_\mathrm{B} = \qty{20}{\mu A}$ và $\beta = 150$, dòng điện bằng $\qty{3.13}{mA}$ ở $\qty{5}{V}$ và $\qty{3.25}{mA}$ ở $\qty{10}{V}$. Một nguồn dòng hoàn hảo sẽ cho một đường nằm ngang; nguồn này chính xác đến 4 % trên một khoảng $\qty{5}{V}$.

## Các giới hạn trong bảng thông số

Tranzito có thể hỏng nếu bất kì giới hạn nào của nó bị vượt, có giới hạn chỉ cần vượt trong một khoảnh khắc. Bảng thông số của 2N3904 cho các giá trị cực đại sau [@onsemi2021bjt]:

- $V_\mathrm{CE}$ nhiều nhất là $\qty{40}{V}$, khi cực gốc để hở; trên mức đó lớp chuyển tiếp của cực góp bị đánh thủng;
- $I_\mathrm{C}$ nhiều nhất là $\qty{200}{mA}$, với dòng điện không đổi;
- công suất nhiều nhất là $\qty{625}{mW}$ trong không khí ở $\qty{25}{°C}$, và giảm $\qty{5}{mW}$ cho mỗi độ cao hơn;
- nhiệt độ lớp chuyển tiếp nhiều nhất là $\qty{150}{°C}$.

Công suất, bằng tích $V_\mathrm{CE}I_\mathrm{C}$ cộng thêm phần nhỏ $V_\mathrm{BE}I_\mathrm{B}$, làm nóng lớp chuyển tiếp. Bảng thông số cho *nhiệt trở* từ lớp chuyển tiếp ra không khí, $\qty{200}{°C/W}$: mỗi oát làm lớp chuyển tiếp nóng hơn không khí $\qty{200}{K}$. Vì sao giới hạn là $\qty{625}{mW}$? Vì $\qty{0.625}{W} \times \qty{200}{°C/W} = \qty{125}{K}$ đưa lớp chuyển tiếp từ $\qty{25}{°C}$ lên $\qty{150}{°C}$.

::: example ex:trn-heat (Quá nóng trong hộp)
*Bài toán.* Một tranzito 2N3904 mang $\qty{100}{mA}$ với $V_\mathrm{CE} = \qty{6.0}{V}$. Tìm nhiệt độ lớp chuyển tiếp của nó trong không khí ở $\qty{25}{°C}$, và trong một hộp kín phơi nắng ở $\qty{40}{°C}$.

*Lời giải.* Công suất là $P = \qty{6.0}{V} \times \qty{0.100}{A} = \qty{0.60}{W}$. Lớp chuyển tiếp nóng hơn không khí $\qty{0.60}{W} \times \qty{200}{K/W} = \qty{120}{K}$. Lớp chuyển tiếp lên tới $\qty{145}{°C}$ trong không khí ở $\qty{25}{°C}$, và $\qty{160}{°C}$ trong hộp, vượt giới hạn $\qty{150}{°C}$.

*Kiểm tra.* Theo quy tắc giảm $\qty{5}{mW}$ cho mỗi độ, giới hạn ở $\qty{40}{°C}$ là $\qty{625}{mW} - 15 \times \qty{5}{mW} = \qty{550}{mW}$, nhỏ hơn $\qty{0.60}{W}$. Tính cách nào thì linh kiện cũng quá nóng trong hộp. Một linh kiện chạy ở $\qty{145}{°C}$ trong phòng mát cũng đã quá sát giới hạn; người thiết kế luôn giữ xa dưới giới hạn.
:::

Ví dụ cho thấy vì sao một tranzito mang dòng điện lớn không nên đồng thời chịu hiệu điện thế lớn. Khoá đóng ngắt tránh được điều đó, như @sec:trn-switch sẽ cho thấy: khi tắt thì dòng điện bằng không, khi mở thì hiệu điện thế nhỏ.

::: check chk:trn-bjt
1. Một tranzito 2N3904 mang $\qty{1.0}{mA}$ ở $V_\mathrm{BE} = \qty{0.65}{V}$. Theo @eq:trn-ic, $V_\mathrm{BE}$ bằng bao nhiêu thì dòng điện là $\qty{0.1}{mA}$?
2. Một tranzito có $\beta = 200$ và $I_\mathrm{B} = \qty{25}{\mu A}$ trong vùng tích cực. Tìm $I_\mathrm{C}$ và $I_\mathrm{E}$.
3. Một tranzito có $I_\mathrm{B} = \qty{30}{\mu A}$ và $V_\mathrm{CE} = \qty{0.05}{V}$ nằm ở vùng nào trên @fig:trn-output? Còn với $I_\mathrm{B} = 0$ và $V_\mathrm{CE} = \qty{9}{V}$?
4. Một tranzito 2N3904 có $V_\mathrm{CE} = \qty{12}{V}$. Trong không khí ở $\qty{25}{°C}$, nó mang được dòng điện cực góp lớn nhất là bao nhiêu?
:::
