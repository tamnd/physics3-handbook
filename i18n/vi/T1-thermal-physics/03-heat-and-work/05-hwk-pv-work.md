---
title: "Công trên giản đồ $p$-$V$"
source: content/T1-thermal-physics/03-heat-and-work/05-hwk-pv-work.md
source_hash: "3b248a89"
translator: agent
reviewed_by: ""
---

Khí nóng trong xilanh động cơ ô tô đẩy pit-tông đi xuống và làm bánh xe quay. Khí thực hiện bao nhiêu công? Ở M1, công là lực nhân với quãng đường, nhưng ở đây lực đẩy lên pit-tông giảm dần khi khí giãn ra, nên không có một giá trị lực duy nhất. Mục này tính công từ áp suất và thể tích, rồi biểu diễn công thành diện tích trên giản đồ $p$-$V$ đã gặp ở @sec:gas-laws.

## Đủ chậm để có trạng thái

Khí chỉ có một áp suất và một nhiệt độ xác định khi nó ở trạng thái cân bằng. Đẩy mạnh pit-tông vào xilanh, lớp khí sát pit-tông bị nén lại trước khi đầu bên kia kịp cảm thấy gì. Trong khoảnh khắc đó, khí không có áp suất chung, nên trạng thái của khí không phải là một điểm trên giản đồ $p$-$V$. Còn nếu đẩy pit-tông thật chậm, khí kịp tự cân bằng sau mỗi bước, và đi qua một chuỗi trạng thái cân bằng.

::: definition def:hwk-quasi-static (Quá trình chuẩn tĩnh)
**Quá trình chuẩn tĩnh** là quá trình diễn ra đủ chậm để hệ luôn ở gần trạng thái cân bằng. Khi đó ở mỗi bước hệ đều có áp suất, thể tích và nhiệt độ xác định, và các trạng thái của hệ vẽ thành một đường trên giản đồ $p$-$V$.
:::

Chậm ở đây là chậm so với thời gian khí cần để tự cân bằng. Sóng áp suất đi qua xilanh dài \qty{10}{cm} với tốc độ âm thanh, mất chừng \qty{0.3}{ms}. Vì thế pit-tông di chuyển trong một phần mười giây vẫn là chậm, và các quá trình trong mục này đều là chuẩn tĩnh.

## Công thực hiện lên khí

Xét khí có áp suất $p$ trong xilanh, dưới pit-tông diện tích $A$ (@fig:hwk-boundary). Khí đẩy pit-tông ra ngoài với lực $pA$. Muốn pit-tông di chuyển chậm, môi trường xung quanh phải đẩy ngược lại với đúng lực $pA$, hướng vào trong khí. Cho pit-tông dịch ra một đoạn nhỏ $\mathrm{d}x$, thể tích tăng thêm $\mathrm{d}V = A\,\mathrm{d}x$. Lực của môi trường ngược chiều chuyển động, nên nó thực hiện lên khí công $-pA\,\mathrm{d}x = -p\,\mathrm{d}V$. Cộng các bước nhỏ từ thể tích $V_1$ đến $V_2$:
$$ W = -\int_{V_1}^{V_2} p\,\mathrm{d}V . $$ {#eq:hwk-work}

Ở đây $W$ là công thực hiện lên khí, giống như trong nguyên lí thứ nhất, @eq:hwk-first-law. Khi khí giãn ra, $\mathrm{d}V$ dương và $W$ âm, vì khí thực hiện công lên môi trường xung quanh. Khi khí bị nén, $W$ dương. Công thức đúng với bình chứa hình dạng bất kì, vì thành bình phồng ra cũng dịch chuyển giống như pit-tông.

## Công là một diện tích

Tích phân trong @eq:hwk-work chính là diện tích dưới đường đi trên giản đồ $p$-$V$, từ $V_1$ đến $V_2$ (@fig:hwk-area). Mỗi dải mảnh cao $p$ và rộng $\mathrm{d}V$, nên có diện tích $p\,\mathrm{d}V$. Khi đường đi chạy sang phải, khí giãn ra và thực hiện công bằng diện tích ấy, nên $W$ bằng trừ diện tích. Khi đường đi chạy sang trái, môi trường xung quanh thực hiện công, và $W$ bằng cộng diện tích.

::: figure fig:hwk-area {fig=t1-03-area width=1}
Công là một diện tích trên giản đồ $p$-$V$. (a) Khí giãn từ $V_1$ đến $V_2$. Phần tô màu dưới đường đi là công mà khí thực hiện, $-W$, mỗi dải mảnh góp thêm $p\,\mathrm{d}V$. (b) Khí đi hết một vòng khép kín theo chiều kim đồng hồ. Phần tô màu bên trong là công toàn phần mà khí thực hiện trong một vòng.
:::

Tích của áp suất và thể tích là một năng lượng. Một kilôpascal nhân một lít là $\qty{1000}{Pa} \times \qty{0.001}{m^3}$, đúng bằng một jun. Vậy trên giản đồ vẽ theo kilôpascal và lít, có thể đọc thẳng công ra jun.

## Bốn quá trình của khí lí tưởng

Có bốn đường đi đơn giản mà ta sẽ gặp đi gặp lại. Mỗi đường giữ một đại lượng không đổi, và @fig:hwk-four-processes vẽ cả bốn từ cùng một trạng thái. Với mỗi đường, ta tìm $W$ từ @eq:hwk-work. Nội năng của khí lí tưởng chỉ phụ thuộc nhiệt độ, theo @sec:hwk-internal-energy, và từ đó có $\Delta U$. Nguyên lí thứ nhất cho nốt nhiệt lượng, $Q = \Delta U - W$.

::: figure fig:hwk-four-processes {fig=t1-03-four-processes width=0.8 interactive=hwk-four-processes}
Bốn quá trình chuẩn tĩnh của khí lí tưởng đơn nguyên tử, xuất phát từ cùng trạng thái \qty{1.0}{L} và \qty{300}{kPa}. Khi thể tích không đổi, áp suất giảm xuống \qty{100}{kPa}. Khi áp suất không đổi, khí giãn tới \qty{3.0}{L}. Khi nhiệt độ không đổi, khí đi theo đường đẳng nhiệt xuống \qty{100}{kPa}. Khi không có nhiệt lượng, khí đi theo đường đoạn nhiệt dốc hơn xuống \qty{48}{kPa}.
:::

*Khi thể tích không đổi*, quá trình là *đẳng tích*, như khí trong bình kín cứng đặt trên bếp. Pit-tông không dịch chuyển nên $W = 0$, và toàn bộ nhiệt lượng đi vào nội năng, $Q = \Delta U$. Đường đi là một đoạn thẳng đứng trên giản đồ, không có diện tích nào bên dưới.

*Khi áp suất không đổi*, quá trình là *đẳng áp*, như khí dưới pit-tông tự do mang quả nặng cố định. Đường đi là một đoạn nằm ngang, và diện tích bên dưới là một hình chữ nhật:
$$ W = -p\,(V_2 - V_1) = -p\,\Delta V . $$
Với khí lí tưởng đơn nguyên tử, $\Delta U = \tfrac32 p\,\Delta V$, nên $Q = \tfrac52 p\,\Delta V$. Khi khí được đun nóng, hơn một nửa nhiệt lượng đi vào $U$, phần còn lại ra ngoài dưới dạng công đẩy pit-tông.

*Khi nhiệt độ không đổi*, ta có **quá trình đẳng nhiệt**. Khí tiếp xúc tốt với vật lớn ở nhiệt độ $T$, và biến đổi đủ chậm để luôn giữ nhiệt độ đó. Đường đi là một đường đẳng nhiệt, $p = nRT/V$, và tích phân cho
$$ W = -\int_{V_1}^{V_2} \frac{nRT}{V}\,\mathrm{d}V = -nRT \ln\frac{V_2}{V_1} . $$ {#eq:hwk-isothermal-work}
Nhiệt độ không đổi nên $\Delta U = 0$, và $Q = -W$. Khi giãn ra, khí trả lại dưới dạng công toàn bộ nhiệt lượng nó nhận. Khi bị nén, toàn bộ công thực hiện lên khí lại thoát ra dưới dạng nhiệt lượng.

*Khi không có nhiệt lượng*, ta có **quá trình đoạn nhiệt**. Khí nằm trong xilanh có thành đoạn nhiệt, hoặc biến đổi nhanh tới mức nhiệt lượng không kịp đi qua. Nhiệt lượng phải mất vài giây để lọt qua thành bình, còn áp suất tự cân bằng chỉ trong một phần nghìn giây, nên cú đẩy nhanh vẫn có thể vừa chuẩn tĩnh vừa đoạn nhiệt. Với khí lí tưởng, dọc theo đường đi tích $pV^\gamma$ không đổi, nên với hai trạng thái bất kì trên đường
$$ p_1 V_1^\gamma = p_2 V_2^\gamma , $$ {#eq:hwk-adiabat}
trong đó $\gamma = 5/3$ với khí đơn nguyên tử và $\gamma = 7/5$ với không khí ở gần nhiệt độ phòng. Chương 4 sẽ chứng minh định luật này, và cho thấy $\gamma$ là tỉ số của hai nhiệt dung [@schroeder2000]. Vì $Q = 0$, nguyên lí thứ nhất cho $W = \Delta U$. Mà $U = \tfrac32 pV$ với khí đơn nguyên tử và $\tfrac52 pV$ với không khí, và trong mỗi trường hợp, hệ số ấy đều bằng $1/(\gamma - 1)$. Do đó
$$ W = \Delta U = \frac{p_2 V_2 - p_1 V_1}{\gamma - 1} . $$ {#eq:hwk-adiabatic-work}

Vì sao đường đoạn nhiệt dốc hơn đường đẳng nhiệt? Khi giãn ra mà không nhận nhiệt lượng, khí phải lấy nội năng của chính mình để trả cho công. Vì thế khí nguội đi, và áp suất giảm nhanh hơn so với khi nhiệt độ giữ nguyên. Ngược lại, khí bị nén mà không trao đổi nhiệt lượng thì nóng lên.

| Quá trình | Giữ không đổi | $W$ | $\Delta U$ | $Q$ |
| --- | --- | --- | --- | --- |
| đẳng tích | $V$ | $0$ | $\tfrac32 nR\,\Delta T$ | $\Delta U$ |
| đẳng áp | $p$ | $-p\,\Delta V$ | $\tfrac32 nR\,\Delta T$ | $\Delta U - W$ |
| đẳng nhiệt | $T$ | $-nRT \ln(V_2/V_1)$ | $0$ | $-W$ |
| đoạn nhiệt | $Q = 0$ | $\Delta U$ | $\tfrac32 nR\,\Delta T$ | $0$ |

Bảng ghi $\Delta U$ cho khí lí tưởng đơn nguyên tử. Với không khí, thay $\tfrac32$ bằng $\tfrac52$.

::: example ex:hwk-pump (Nén không khí trong ống bơm xe đạp)
Bạn bịt đầu ra của ống bơm xe đạp chứa \qty{100}{mL} không khí ở \qty{101.3}{kPa} và \qty{20}{°C}. Bạn ấn cán bơm cho tới khi không khí chỉ còn chiếm \qty{50}{mL}. Tìm công thực hiện lên không khí trong hai trường hợp. (a) Bạn ấn chậm, để không khí luôn ở \qty{20}{°C}. (b) Bạn ấn nhanh, để không có nhiệt lượng nào thoát ra. Ở (b), tìm thêm áp suất và nhiệt độ lúc cuối.

*Giải.* (a) Quá trình là đẳng nhiệt, và $nRT = p_1 V_1 = \qty{101.3}{kPa} \times \qty{0.100}{L} = \qty{10.13}{J}$. Theo @eq:hwk-isothermal-work,
$$ W = -\qty{10.13}{J} \times \ln\frac{50}{100} = \qty{10.13}{J} \times \ln 2 = \qty{7.02}{J} . $$
Áp suất tăng gấp đôi, lên \qty{202.6}{kPa}, và \qty{7.02}{J} ấy rời không khí dưới dạng nhiệt lượng. Trong số công ấy, khí quyển bên ngoài pit-tông góp $\qty{101.3}{kPa} \times \qty{0.050}{L} = \qty{5.07}{J}$, còn tay bạn chỉ góp \qty{1.95}{J}.

(b) Quá trình là đoạn nhiệt, với $\gamma = 7/5$ cho không khí. Theo @eq:hwk-adiabat, áp suất tăng theo hệ số $2^{1{,}4} = 2{,}639$, lên $p_2 = \qty{267.3}{kPa}$. Khi đó $p_2 V_2 = \qty{13.37}{J}$, và theo @eq:hwk-adiabatic-work
$$ W = \frac{\qty{13.37}{J} - \qty{10.13}{J}}{0.4} = \qty{8.09}{J} . $$
Theo định luật khí lí tưởng, $T$ tỉ lệ với $pV$, nên $T_2 = \qty{293.15}{K} \times 13{,}37/10{,}13 = \qty{387}{K}$, tức khoảng \qty{114}{°C}.

*Kiểm tra.* Ấn nhanh tốn nhiều công hơn, vì không khí nóng lên đẩy ngược mạnh hơn suốt quãng nén. Đó là lí do ống bơm ấm lên khi bạn bơm mạnh tay: sau mỗi lần ấn, không khí nóng truyền nhiệt cho thân ống.
:::

## Hai đường đi, một độ biến thiên của $U$

Có thể đưa khí từ trạng thái này sang trạng thái kia theo nhiều đường khác nhau không? Có, và công phụ thuộc vào đường đi. Độ biến thiên nội năng thì không, vì $U$ là hàm trạng thái, như @sec:hwk-internal-energy đã chỉ ra. Vậy nhiệt lượng, $Q = \Delta U - W$, cũng phải phụ thuộc đường đi, như hai đường trên @fig:hwk-two-paths cho thấy.

::: figure fig:hwk-two-paths {fig=t1-03-two-paths width=1 interactive=hwk-pv-path}
Hai đường đi giữa cùng hai trạng thái của một khối khí: trạng thái 1 ở \qty{1.0}{L} và \qty{100}{kPa}, trạng thái 2 ở \qty{2.0}{L} và \qty{200}{kPa}. (a) Đi lên khi thể tích không đổi, rồi giãn ra khi áp suất không đổi: khí thực hiện \qty{200}{J} công. (b) Giãn ra trước, rồi đi lên: khí thực hiện \qty{100}{J}. Trên mỗi hình, đường còn lại vẽ nét đứt.
:::

::: example ex:hwk-two-paths (Nhiệt lượng và công trên hai đường đi)
Khối khí lí tưởng đơn nguyên tử đi từ trạng thái 1, ở \qty{1.0}{L} và \qty{100}{kPa}, sang trạng thái 2, ở \qty{2.0}{L} và \qty{200}{kPa}. Tìm $\Delta U$, $W$ và $Q$ trên mỗi đường đi của @fig:hwk-two-paths.

*Giải.* Với khí lí tưởng đơn nguyên tử, $U = \tfrac32 pV$, nên trên cả hai đường
$$ \Delta U = \tfrac32 \left( \qty{200}{kPa} \times \qty{2.0}{L} - \qty{100}{kPa} \times \qty{1.0}{L} \right) = \tfrac32 \times \qty{300}{J} = \qty{450}{J} . $$
Trên đường (a), đoạn thẳng đứng không có công. Ở đoạn nằm ngang, tại \qty{200}{kPa}, $W = -\qty{200}{kPa} \times \qty{1.0}{L} = \qty{-200}{J}$. Vậy $Q = \qty{450}{J} + \qty{200}{J} = \qty{650}{J}$. Trên đường (b), đoạn nằm ngang ở \qty{100}{kPa}, nên $W = \qty{-100}{J}$ và $Q = \qty{550}{J}$.

*Kiểm tra.* Công trên hai đường chênh nhau \qty{100}{J}, nhiệt lượng cũng chênh \qty{100}{J}, nên $Q + W$ đều bằng \qty{450}{J}. Đường (a) cho công lớn hơn vì khí giãn ra ở áp suất cao hơn.
:::

Đây lại là chuyến đi bộ qua đồi ở @sec:hwk-internal-energy. $\Delta U$ là độ chênh độ cao, như nhau với mọi lối đi. $W$ và $Q$ giống quãng đường bạn đi, nên tùy vào lối đi. Vì thế hỏi khối khí có bao nhiêu nội năng là có nghĩa, còn hỏi khí có bao nhiêu nhiệt lượng hay bao nhiêu công thì vô nghĩa.

## Đi hết một chu trình

Cho khí đi một vòng khép kín rồi trở về trạng thái ban đầu. Khi đó cả vòng có $\Delta U = 0$. Công bằng diện tích dưới những đoạn đường chạy sang trái, trừ đi diện tích dưới những đoạn chạy sang phải. Phần còn lại có độ lớn bằng diện tích bên trong vòng (@fig:hwk-area). Nếu vòng chạy theo chiều kim đồng hồ, công toàn phần thực hiện lên khí là âm, tức khí thực hiện công toàn phần lên môi trường xung quanh. Theo nguyên lí thứ nhất, khí nhận vào nhiệt lượng toàn phần đúng bằng chừng ấy. Nếu vòng chạy ngược chiều kim đồng hồ, cả hai dấu đều đổi ngược.

Lấy chu trình của @exr:gas-cycle, với đường cong từ C về A là đường đẳng nhiệt $pV = \qty{200}{J}$. Từ A đến B, khí bị nén ở \qty{100}{kPa}, nên $W = \qty{100}{J}$. Từ B đến C, thể tích không đổi, nên $W = 0$. Từ C về A, khí giãn theo đường đẳng nhiệt, và theo @eq:hwk-isothermal-work, $W = -\qty{200}{J} \times \ln 2 = \qty{-138.6}{J}$. Cả vòng có $W = \qty{-38.6}{J}$. Vậy khí sinh ra \qty{38.6}{J} công, đúng bằng diện tích bên trong vòng, và nhận vào \qty{38.6}{J} nhiệt lượng toàn phần. Động cơ biến nhiệt lượng thành công chính theo cách này, và Chương 6 sẽ dựng các động cơ trên ý tưởng đó.

::: check chk:hwk-pv-work
1. Một khối khí giãn ở áp suất không đổi \qty{200}{kPa}, từ \qty{3.0}{L} đến \qty{5.0}{L}. Tìm công thực hiện lên khí.
2. Một đường đi trên giản đồ $p$-$V$ chạy từ phải sang trái. Công thực hiện lên khí dương hay âm?
3. \qty{0.10}{mol} khí lí tưởng giãn chậm ở \qty{300}{K}, từ \qty{2.0}{L} đến \qty{6.0}{L}. Tìm $W$ và $Q$.
4. Một khối khí bị nén mà không có nhiệt lượng. Nhiệt độ của khí tăng hay giảm? Vì sao?
5. Một khối khí đi hết một chu trình ngược chiều kim đồng hồ trên giản đồ $p$-$V$. Công toàn phần thực hiện lên khí dương hay âm? Khí nhận nhiệt lượng hay tỏa nhiệt lượng?
:::
