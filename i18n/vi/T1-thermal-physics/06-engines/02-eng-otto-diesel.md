---
title: Chu trình Otto và chu trình Diesel
source: content/T1-thermal-physics/06-engines/02-eng-otto-diesel.md
source_hash: "d0334a85"
translator: agent
reviewed_by: ""
---

Động cơ ô tô không có lò và cũng không có dòng sông. Nó đốt nhiên liệu ngay trong xilanh rồi thải khí nóng ra không khí. Bức tranh của @sec:eng-cycles còn mô tả được nó không? Được, nếu ta thay động cơ thật bằng một chu trình lí tưởng của chất khí. Chu trình ấy cho thấy điều gì quyết định hiệu suất của ô tô, và vì sao động cơ diesel tốt hơn động cơ xăng.

## Bốn kì

Năm 1876, Nikolaus Otto chế tạo loại động cơ mà phần lớn ô tô vẫn dùng đến nay. Mỗi xilanh lặp lại bốn kì của pit-tông, và trục khuỷu quay hai vòng trong một chu trình (@fig:eng-four-strokes).

1. *Nạp.* Pit-tông đi xuống khi van nạp mở, và hút vào hỗn hợp không khí và hơi xăng.
2. *Nén.* Cả hai van đóng, pit-tông đi lên. Nó nén hỗn hợp còn khoảng một phần mười thể tích.
3. *Sinh công.* Tia lửa điện đốt hỗn hợp, và hỗn hợp cháy trong vài phần nghìn giây. Áp suất vọt lên, và khí nóng đẩy pit-tông đi xuống.
4. *Xả.* Van xả mở, pit-tông đi lên và đẩy khí đã cháy ra ngoài.

::: figure fig:eng-four-strokes {fig=t1-06-four-strokes width=1}
Bốn kì của động cơ xăng: nạp, nén, sinh công và xả. Mũi tên trên mỗi pit-tông cho biết nó chuyển động theo chiều nào. Ở kì đầu, van nạp bên trái mở, còn ở kì cuối, van xả bên phải mở. Tia lửa điện xuất hiện ở cuối kì nén, khi pit-tông lên cao nhất.
:::

## Chu trình Otto

Động cơ thật mỗi chu trình lại nạp khí mới và đốt nó, nên khí của nó không đi hết một chu trình. Để tìm điều gì giới hạn hiệu suất, ta thay động cơ bằng một mô hình lí tưởng. Một lượng không khí cố định, là khí lí tưởng có $\gamma$ không đổi, nằm yên trong xilanh. Sự cháy được thay bằng nhiệt lượng lấy từ nguồn nóng, nhận vào nhanh đến mức pit-tông không kịp dịch chuyển. Kì xả và kì nạp được thay bằng sự mất nhiệt ra không khí bên ngoài ở thể tích không đổi, đưa khí về trạng thái ban đầu.

Chu trình lí tưởng thu được là **chu trình Otto**. Nó có bốn bước giữa thể tích lớn nhất $V_1$ và thể tích nhỏ nhất $V_2$ (@fig:eng-otto-pv).

- 1 sang 2: khí bị nén đoạn nhiệt từ $V_1$ xuống $V_2$, và nóng lên từ $T_1$ tới $T_2$.
- 2 sang 3: khí nhận nhiệt lượng $Q_\mathrm{h}$ ở thể tích không đổi $V_2$, và nóng lên tới $T_3$.
- 3 sang 4: khí giãn đoạn nhiệt trở lại $V_1$, và nguội xuống $T_4$.
- 4 sang 1: khí nhả nhiệt lượng $Q_\mathrm{c}$ ở thể tích không đổi $V_1$, và nguội về $T_1$.

Tỉ số $r = V_1/V_2$ là *tỉ số nén* của động cơ.

::: figure fig:eng-otto-pv {fig=t1-06-otto-pv width=0.8 interactive=eng-otto}
Chu trình Otto của \qty{0.020}{mol} không khí trên giản đồ $p$-$V$, với $r = 10$. Trạng thái 1 ở \qty{0.50}{L}, \qty{100}{kPa} và \qty{300}{K}, trạng thái 2 ở \qty{2.51}{MPa} và \qty{754}{K}. Nhiệt lượng $Q_\mathrm{h} = \qty{728}{J}$ đưa khí tới \qty{8.33}{MPa} và \qty{2500}{K} ở trạng thái 3. Trạng thái 4 ở \qty{332}{kPa} và \qty{995}{K}. Phần tô màu là công trong một vòng, \qty{438}{J}.
:::

::: derivation der:eng-otto (Hiệu suất của chu trình Otto)
Nhiệt chỉ đi qua biên của hệ ở hai bước có thể tích không đổi, khi khí không sinh công. Theo @sec:cal-cp-cv, nhiệt lượng ở mỗi bước bằng $C_V$ nhân với độ biến thiên nhiệt độ, nên
$$ Q_\mathrm{h} = C_V\,(T_3 - T_2) , \qquad Q_\mathrm{c} = C_V\,(T_4 - T_1) . $$
Hai bước còn lại là những đường đoạn nhiệt nối cùng hai thể tích. Theo @eq:cal-adiabat-temp, mỗi đường nhân nhiệt độ với $r^{\gamma - 1}$ theo chiều nén:
$$ T_2 = T_1\,r^{\gamma - 1} , \qquad T_3 = T_4\,r^{\gamma - 1} . $$
Lấy đẳng thức thứ hai trừ đẳng thức thứ nhất. Khi đó $T_3 - T_2 = r^{\gamma - 1}(T_4 - T_1)$, nên $Q_\mathrm{c}/Q_\mathrm{h} = r^{1 - \gamma}$. Theo @eq:eng-efficiency,
$$ \eta = 1 - \frac{1}{r^{\gamma - 1}} . $$ {#eq:eng-otto}
:::

::: lean der:eng-otto
Lean kiểm tra phép suy ra này với $C_V \ne 0$ bất kì và tỉ số $r > 0$ bất kì. Hai đường đoạn nhiệt, trên mỗi đường $TV^{\gamma-1}$ không đổi, là giả thiết ở đây. Từ đó và từ hai nhiệt lượng ở thể tích không đổi, Lean chỉ ra rằng $1 - Q_\mathrm{c}/Q_\mathrm{h} = 1 - 1/r^{\gamma-1}$.
:::

Hiệu suất của chu trình Otto chỉ phụ thuộc vào tỉ số nén và $\gamma$. Nó không phụ thuộc vào việc sự cháy làm khí nóng đến đâu, cũng không phụ thuộc vào nhiên liệu. Tỉ số nén $r$ càng lớn thì hiệu suất càng lớn.

::: example ex:eng-otto-ten (Động cơ xăng có tỉ số nén 10)
Tìm hiệu suất của chu trình Otto với $r = 10$ cho không khí, với $\gamma = 1{,}40$. Tìm công trong một vòng của chu trình ở @fig:eng-otto-pv, và so hiệu suất với hiệu suất của ô tô.

*Giải.* Theo @eq:eng-otto, $\eta = 1 - 10^{-0{,}4} = 1 - 0{,}398 = 0{,}602$. Trong @fig:eng-otto-pv, mỗi vòng khí nhận $Q_\mathrm{h} = \qty{728}{J}$, nên sinh công $W_\mathrm{out} = 0{,}602 \times 728 = \qty{438}{J}$. \qty{290}{J} còn lại ra ngoài dưới dạng $Q_\mathrm{c}$.

*Kiểm tra.* Động cơ xăng thật, lúc tốt nhất, biến khoảng 0,3 nhiệt lượng của nhiên liệu thành công, bằng một nửa giá trị lí tưởng. Khí đã cháy rất nóng, và $\gamma$ của nó gần 1,3 hơn là 1,4, nên theo @eq:eng-otto hiệu suất chỉ còn 0,50. Nhiệt còn rò vào thành xilanh được làm mát, và sự cháy cần thời gian trong khi pit-tông vẫn chuyển động. Ma sát lấy đi một phần công. Khi chạy non tải, động cơ còn tốn công hút không khí qua bướm ga.
:::

## Kích nổ

Sao không tăng tỉ số nén hơn nữa? Ở $r = 10$, quá trình đoạn nhiệt làm hỗn hợp nóng tới khoảng \qty{750}{K} trước khi có tia lửa, và $r$ lớn hơn thì còn nóng hơn. Khi phần hỗn hợp chưa cháy phía trước ngọn lửa quá nóng, nó tự nổ. Một sóng áp suất đột ngột dội khắp xilanh với tiếng gõ kim loại, và có thể làm nứt pit-tông. Vì thế động cơ xăng giữ $r$ trong khoảng 8 đến 12 [@heywood1988]. Xăng có chỉ số octan cao hơn chống kích nổ tốt hơn và cho phép $r$ lớn hơn.

## Chu trình Diesel

Năm 1892, Rudolf Diesel tìm ra cách tránh kích nổ. Động cơ của ông chỉ nén không khí, không có nhiên liệu bên trong, nên không gì có thể nổ sớm. Theo @eq:cal-adiabat-temp, không khí ở \qty{300}{K} bị nén còn một phần mười tám thể tích thì đạt \qty{953}{K}. Nhiệt độ ấy đủ để đốt cháy nhiên liệu ngay khi nó được phun vào ở cuối kì nén. Nhiên liệu tiếp tục được phun trong lúc pit-tông bắt đầu đi ra, nên nó cháy ở áp suất gần như không đổi. Động cơ diesel chạy với $r$ từ khoảng 12 đến 24 [@heywood1988].

*Chu trình Diesel* lí tưởng khác chu trình Otto ở một bước. Nhiệt được cấp ở áp suất không đổi, trong khi thể tích tăng từ $V_2$ lên $V_3$ (@fig:eng-diesel a). Tỉ số $\rho = V_3/V_2$ là *tỉ số giãn nở sớm*. Làm theo cùng các bước như ở @der:eng-otto, như trong @exr:eng-diesel-derive, ta được
$$ \eta = 1 - \frac{1}{r^{\gamma - 1}}\,\frac{\rho^\gamma - 1}{\gamma\,(\rho - 1)} . $$ {#eq:eng-diesel}
Thừa số cuối lớn hơn 1 với mọi $\rho > 1$. Vậy ở cùng $r$, chu trình Diesel có hiệu suất thấp hơn chu trình Otto. Với $r = 18$ và $\rho = 2$, nó cho 0,632, còn chu trình Otto với $r = 18$ sẽ cho 0,685. Nhưng không động cơ xăng nào chạy được ở $r = 18$. Động cơ diesel vẫn tốt hơn động cơ xăng có $r = 10$, loại cho 0,602 (@fig:eng-diesel b).

::: figure fig:eng-diesel {fig=t1-06-diesel width=1}
(a) Chu trình Diesel trên giản đồ $p$-$V$, với $r = 18$ và $\rho = 2$: nhiệt được cấp ở áp suất không đổi từ 2 sang 3. (b) Hiệu suất theo tỉ số nén của chu trình Otto và của chu trình Diesel với $\rho = 2$, cả hai với $\gamma = 1{,}40$. Các dải tô màu là những tỉ số nén thường gặp của động cơ xăng và động cơ diesel [@heywood1988].
:::

::: check chk:eng-otto-diesel
1. Tìm hiệu suất của chu trình Otto với $r = 8$ và $\gamma = 1{,}40$.
2. Tìm lại hiệu suất ấy với $r = 8$ cho khí đơn nguyên tử, với $\gamma = 5/3$.
3. Không khí ở \qty{290}{K} bị nén đoạn nhiệt với $r = 20$. Tìm nhiệt độ của nó.
4. Vì sao động cơ diesel nén không khí mà không có nhiên liệu bên trong?
5. Trong @der:eng-otto, vì sao nhiệt lượng ở mỗi bước có thể tích không đổi bằng $C_V$ nhân với độ biến thiên nhiệt độ?
:::
