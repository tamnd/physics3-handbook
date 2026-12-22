---
title: Hiệu ứng Hall
source: content/E1-electricity-and-magnetism/07-magnetic-field/05-mag-hall.md
source_hash: "e625c240"
translator: agent
reviewed_by: ""
---

Mở ứng dụng la bàn rồi xoay điện thoại: mũi tên vẫn chỉ về hướng bắc, dù trong điện thoại không có cái kim nào. Trong nhiều chiếc điện thoại, cảm biến là một dải mỏng có dòng điện, và nó dùng lực của @sec:mag-force-on-wire. Lực này tác dụng lên các điện tích chuyển động bên trong dải. Chúng không thể rời khỏi dải, nhưng có thể dịch đi một chút về một phía. Sự dịch chuyển nhỏ này tạo ra một điện áp giữa hai bên của dải, gọi là [điện áp Hall]{.idx}. Điện áp này cho biết từ trường mạnh hay yếu. Nó còn cho biết dấu của các điện tích mang dòng điện và số điện tích đó trong mỗi mét khối.

## Điện áp Hall

Lấy một dải phẳng có bề rộng $w$ và bề dày $h$, có dòng điện $I$ chạy dọc theo chiều dài của nó, trong một từ trường $\mathbf{B}$ vuông góc với dải, dọc theo bề dày của nó (@fig:mag-hall). Trước hết giả sử các hạt tải điện là dương, với điện tích $q$. Chúng trôi theo chiều dòng điện với tốc độ trôi $v_\mathrm{d}$, và lực $q\mathbf{v}_\mathrm{d}\times\mathbf{B}$ đẩy chúng về phía một mép. Điện tích tích tụ trên mép đó, và mép đối diện còn lại điện tích trái dấu. Hai mép tạo ra một điện trường $\mathbf{E}_\mathrm{H}$ theo bề ngang của dải, và lực của điện trường này tác dụng lên các hạt tải điện ngược chiều với lực từ. Sau một thời gian ngắn, hai lực cân bằng nhau, và khi đó các hạt tải điện lại trôi thẳng dọc theo dải. Lực đẩy sang bên này lên các hạt tải điện, cùng với điện áp $V_\mathrm{H}$ mà nó tạo ra giữa hai mép của dải, là **hiệu ứng Hall**. @fig:mag-hall-strip cho thấy dải trong không gian: $\mathbf{B}$ dọc theo bề dày $h$, còn $V_\mathrm{H}$ đo theo bề rộng $w$.

::: figure fig:mag-hall {fig=e1-07-hall width=0.95 interactive=hall-effect}
Một dải có dòng điện $I$ hướng sang phải trong một từ trường $\mathbf{B}$ hướng ra khỏi trang giấy. (a) Các hạt tải điện dương trôi sang phải. Lực từ đẩy chúng về phía mép dưới, mép này trở nên dương, và mép trên trở nên âm. (b) Với cùng dòng điện đó, các hạt tải điện âm trôi sang trái. Lực tác dụng lên chúng cũng hướng về phía mép dưới, và bây giờ mép này trở nên âm. Dấu của điện áp Hall giữa hai mép ngược nhau trong hai trường hợp.
:::

::: figure fig:mag-hall-strip {fig=e1-07-hall-strip width=0.7}
Dải của @fig:mag-hall trong không gian, với các hạt tải điện dương. Dòng điện $I$ chạy dọc theo chiều dài, và từ trường $\mathbf{B}$ đi xuyên qua dải dọc theo bề dày $h$ của nó. Mặt trước trở nên dương và mặt sau trở nên âm, nên điện trường Hall $\mathbf{E}_\mathrm{H}$ hướng theo bề rộng $w$, từ mặt trước đến mặt sau. Một vôn kế nối giữa tâm của hai mặt đó đo $V_\mathrm{H}$. Bề dày được vẽ lớn hơn so với tỉ lệ thật: trong @ex:mag-hall-copper, bề rộng bằng 100 lần bề dày.
:::

::: derivation der:mag-hall-voltage (Điện áp Hall)
Ở trạng thái dừng, lực điện và lực từ tác dụng lên một hạt tải điện triệt tiêu nhau, $qE_\mathrm{H} = qv_\mathrm{d}B$, nên $E_\mathrm{H} = v_\mathrm{d}B$. Điện áp giữa hai mép theo bề rộng là $V_\mathrm{H} = E_\mathrm{H}w = v_\mathrm{d}Bw$. Chương 6 liên hệ tốc độ trôi với cường độ dòng điện: với $n$ hạt tải điện trong một đơn vị thể tích, $I = nqv_\mathrm{d}A$, trong đó $A = wh$ là diện tích mặt cắt. Vậy $v_\mathrm{d} = I/(nqwh)$, và
$$ V_\mathrm{H} = \frac{IB}{nqh} . $$ {#eq:mag-hall-voltage}
:::

Từ @eq:mag-hall-voltage suy ra ba điều.

- *Dấu của các hạt tải điện.* Với cùng một dòng điện, các hạt tải điện dương trôi cùng chiều dòng điện và các hạt tải điện âm trôi ngược chiều, nhưng lực từ đẩy cả hai loại về phía cùng một mép (@fig:mag-hall). Vậy dấu của điện áp Hall là dấu của $q$. Một vôn kế mắc giữa hai mép của dải cho biết các điện tích mang dòng điện có dấu nào, điều mà không phép đo nào của chính dòng điện cho biết được.
- *Số hạt tải điện.* Khi đã biết $I$, $B$ và $h$, giá trị đo được của $V_\mathrm{H}$ cho $nq$, và với $q = \pm e$ nó cho $n$.
- *Một dải mỏng có ít hạt tải điện cho một điện áp lớn.* $V_\mathrm{H}$ tăng theo $1/(nh)$. Một kim loại có khoảng một electron tự do cho mỗi nguyên tử, nên điện áp Hall của nó nhỏ. Một [chất bán dẫn]{.idx sub="điện áp Hall trong"} có số hạt tải điện ít hơn hàng triệu lần, nên điện áp Hall của nó lớn. Với cùng dòng điện, từ trường và bề dày, hai điện áp khác nhau khoảng mười triệu lần (@fig:mag-hall-carriers).

::: example ex:mag-hall-copper (Điện áp Hall của một dải đồng)
Một dải [đồng]{.idx sub="điện áp Hall trong"} rộng $\qty{1.0}{cm}$, dày $\qty{0.10}{mm}$, mang dòng điện $\qty{10}{A}$ trong một từ trường $\qty{1.0}{T}$ vuông góc với nó. Đồng có $n = \qty{8.5e28}{m^-3}$ electron tự do trong mỗi mét khối, một electron cho mỗi nguyên tử. Tìm tốc độ trôi và điện áp Hall.

Tốc độ trôi là
$$ v_\mathrm{d} = \frac{I}{newh} = \frac{\qty{10}{A}}{\qty{8.5e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-2}{m} \times \qty{1.0e-4}{m}} = \qty{7.3e-4}{m/s} , $$
chưa tới một milimét mỗi giây. Theo @eq:mag-hall-voltage,
$$ V_\mathrm{H} = \frac{IB}{neh} = \frac{\qty{10}{A} \times \qty{1.0}{T}}{\qty{8.5e28}{m^-3} \times \const[4]{e} \times \qty{1.0e-4}{m}} = \qty{7.3e-6}{V} , $$
khoảng $\qty{7}{\mu V}$. Điện áp này nhỏ nhưng dễ đo bằng một vôn kế tốt. Dấu của nó cho thấy các hạt tải điện trong đồng là âm, đúng như với electron.
:::

## Các phép đo cho thấy điều gì

[Edwin Hall]{.idx key="Hall, Edwin H."} tìm ra hiệu ứng này năm 1879, trong một lá vàng mỏng đặt trên một tấm thủy tinh [@hall1879]. Đó là 18 năm trước khi Thomson tìm ra electron, và dấu của các hạt tải điện trong kim loại khi ấy chưa được biết. Với đồng, bạc, vàng và các kim loại kiềm, điện áp Hall đo được có dấu của các hạt tải điện âm, và @eq:mag-hall-voltage với $q = -e$ cho một số $n$ cỡ một electron cho mỗi nguyên tử. Với một số kim loại, như nhôm và berili, điện áp Hall có dấu của các hạt tải điện dương [@ashcroft1976]. @fig:mag-hall-carriers cho thấy các giá trị đo được của sáu kim loại. Mô hình đơn giản về các điện tích tự do không giải thích được điều này. Lí thuyết về electron trong tinh thể (Tập C1) giải thích được nó: trong một số kim loại, dòng điện xử sự như thể nó được mang bởi các "lỗ trống" dương, tức là những chỗ thiếu một electron.

::: figure fig:mag-hall-carriers {fig=e1-07-hall-carriers width=0.95}
(a) Sáu kim loại trong từ trường mạnh [@ashcroft1976]. Mỗi cột là $(nq)_\mathrm{Hall}$, giá trị của $nq$ mà điện áp Hall đo được cho, chia cho $-e\,n_\mathrm{val}$, trong đó $n_\mathrm{val}$ là số electron hóa trị trong mỗi mét khối. Mô hình electron tự do cho giá trị 1, và liti và natri ở gần giá trị đó. Với berili, magie, indi và nhôm, cột có giá trị âm: điện áp Hall có dấu của các hạt tải điện dương. (b) Điện áp Hall $V_\mathrm{H} = IB/(neh)$ theo $n$, với $I = \qty{1.0}{mA}$, $B = \qty{0.10}{T}$ và $h = \qty{10}{\mu m}$, như trong @ex:mag-hall-sensor. Cảm biến cho $\qty{6.2}{mV}$, còn một lớp đồng cùng kích thước cho $\qty{0.73}{nV}$.
:::

Trong chất bán dẫn, hiệu ứng Hall là cách tiêu chuẩn để đo các hạt tải điện. Silic có pha một lượng nhỏ phốtpho có các hạt tải điện âm ([loại n]{.idx key="chất bán dẫn!loại n"}), và silic có pha một lượng nhỏ bo có các hạt tải điện dương ([loại p]{.idx key="chất bán dẫn!loại p"}). Điện áp Hall cho biết là loại nào, và có bao nhiêu hạt tải điện.

## Cảm biến Hall

Đảo ngược @eq:mag-hall-voltage. Với một dòng điện không đổi chạy qua một dải đã biết $n$ và $h$, điện áp Hall tỉ lệ với $B$:
$$ B = \frac{nqh}{I}\,V_\mathrm{H} . $$
Một **cảm biến Hall** là một con chip nhỏ bằng chất bán dẫn làm việc này, với một bộ khuếch đại trên cùng con chip. Nó đo một thành phần của $\mathbf{B}$, là thành phần vuông góc với dải của nó. Ba cảm biến đặt vuông góc với nhau đo được vectơ $\mathbf{B}$. Nhiều chiếc điện thoại có một cảm biến ba trục như vậy để tìm hướng bắc cho bản đồ của chúng. Những chiếc điện thoại khác dùng các cảm biến có điện trở thay đổi trong từ trường. Bài thí nghiệm của chương này dùng cảm biến của một chiếc điện thoại để đo từ trường của Trái Đất.

::: example ex:mag-hall-sensor (Một cảm biến bán dẫn)
Một cảm biến Hall có $n = \qty{1.0e22}{m^-3}$ hạt tải điện trong mỗi mét khối, trong một lớp dày $\qty{10}{\mu m}$, với dòng điện $\qty{1.0}{mA}$. Tìm điện áp Hall trong từ trường $\qty{50}{\mu T}$ của Trái Đất và trong một từ trường $\qty{0.10}{T}$ gần một nam châm.

Theo @eq:mag-hall-voltage với $q = e$, trong từ trường của Trái Đất,
$$ V_\mathrm{H} = \frac{\qty{1.0e-3}{A} \times \qty{50e-6}{T}}{\qty{1.0e22}{m^-3} \times \const[4]{e} \times \qty{10e-6}{m}} = \qty{3.1e-6}{V} , $$
và trong từ trường $\qty{0.10}{T}$ điện áp lớn hơn 2000 lần, bằng $\qty{6.2}{mV}$. Bộ khuếch đại trên con chip làm cho các điện áp này đủ lớn để đọc được.
:::

::: check chk:mag-hall
1. Trong @fig:mag-hall, từ trường bị đổi chiều còn dòng điện giữ nguyên. Điện áp Hall thay đổi thế nào?
2. Một dải làm bằng một vật liệu mới cho một điện áp Hall có dấu của các hạt tải điện dương. Điều này cho bạn biết gì về các hạt tải điện?
3. Vì sao một cảm biến Hall dùng một lớp mỏng chất bán dẫn, chứ không dùng một miếng đồng dày?
:::
