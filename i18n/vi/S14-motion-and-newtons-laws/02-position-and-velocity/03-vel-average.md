---
title: Vận tốc trung bình
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/03-vel-average.md
source_hash: "68e171c1"
translator: agent
reviewed_by: ""
---

Vật đã đi nhanh đến đâu? Độ dịch chuyển cho biết vật đi bao xa và theo chiều nào, nhưng không cho biết nhanh đến đâu. Để biết điều đó, hãy chia độ dịch chuyển cho thời gian mà chuyển động đã mất.

## Vận tốc trung bình và tốc độ trung bình

Một vật có độ dịch chuyển $\Delta x$ trong khoảng thời gian $\Delta t = t_\text{final} - t_\text{initial}$. **Vận tốc trung bình** của vật trong khoảng thời gian đó là
$$ \bar v = \frac{\Delta x}{\Delta t}. $$
Dấu gạch trên chữ $v$ có nghĩa là "giá trị trung bình", và đơn vị là mét trên giây, m/s. Khoảng thời gian luôn dương, nên vận tốc trung bình có dấu của độ dịch chuyển. Nó dương nếu vật dừng ở phía dương so với điểm xuất phát, và âm nếu vật dừng ở phía âm.

**Tốc độ trung bình** trong cùng khoảng thời gian là quãng đường đi được chia cho thời gian:
$$ \text{tốc độ trung bình} = \frac{s}{\Delta t}. $$
Nó không bao giờ âm và không có chiều. Nó chỉ bằng độ lớn của vận tốc trung bình nếu vật không quay lại lần nào trong khoảng thời gian đó. Nếu vật quay lại, tốc độ trung bình lớn hơn.

::: example ex:vel-dog-average (Lại con chó)
Con chó ở @fig:vel-there-and-back chạy \qty{30}{m} ra tới quả bóng trong \qty{6.0}{s} và \qty{20}{m} quay về trong \qty{6.5}{s}. Tìm vận tốc trung bình và tốc độ trung bình của nó cho cả chuyến đi.

Cả chuyến đi mất $\Delta t = \qty{6.0}{s} + \qty{6.5}{s} = \qty{12.5}{s}$. Từ @ex:vel-dog-trip, $\Delta x = +\qty{10}{m}$ và $s = \qty{50}{m}$. Vậy
$$ \bar v = \frac{+\qty{10}{m}}{\qty{12.5}{s}} = +\qty{0.80}{m/s}, \qquad \text{tốc độ trung bình} = \frac{\qty{50}{m}}{\qty{12.5}{s}} = \qty{4.0}{m/s}. $$
Tốc độ trung bình gấp năm lần độ lớn của vận tốc trung bình. Con chó chạy nhanh, nhưng nó dừng lại chỉ cách chỗ xuất phát \qty{10}{m}.

Kiểm tra: trên đường đi ra con chó không quay lại, nên trong phần đó vận tốc trung bình và tốc độ trung bình của nó bằng nhau: $\qty{30}{m} / \qty{6.0}{s} = \qty{5.0}{m/s}$ cho cả hai.
:::

## Dây cung trên đồ thị

Vận tốc trung bình hiện ra ở đâu trên đồ thị vị trí theo thời gian? Hãy lấy hai điểm ở đầu và ở cuối một khoảng thời gian. Đường thẳng qua chúng là một *dây cung* của đồ thị. Khoảng ngang của dây cung là $\Delta t$ và độ tăng là $\Delta x$, nên độ dốc của dây cung là vận tốc trung bình trong khoảng thời gian đó. Điều này đúng cho mọi đồ thị vị trí theo thời gian, thẳng hay cong.

@fig:vel-chord cho thấy đồ thị của một chiếc xe đẩy lăn xuống một dốc từ trạng thái đứng yên (một chuyển động giả định). Đồ thị cong lên trên, vì xe đẩy đi ngày càng nhanh. Lúc \qty{2.0}{s} xe đẩy ở \qty{2.0}{m}, và lúc \qty{5.0}{s} nó ở \qty{12.5}{m}.

::: figure fig:vel-chord {fig=s14-02-chord width=0.9}
Đồ thị vị trí theo thời gian của một chiếc xe đẩy lăn xuống một dốc từ trạng thái đứng yên (một chuyển động giả định). Dây cung nối các điểm của đồ thị lúc \qty{2.0}{s} và \qty{5.0}{s}. Tam giác tô màu cho thấy khoảng ngang $\Delta t$ và độ tăng $\Delta x$ của nó.
:::

Độ dốc của dây cung là
$$ \bar v = \frac{\qty{12.5}{m} - \qty{2.0}{m}}{\qty{5.0}{s} - \qty{2.0}{s}} = \frac{\qty{10.5}{m}}{\qty{3.0}{s}} = \qty{3.5}{m/s}. $$
Một dây cung trên một khoảng \qty{3.0}{s} muộn hơn thì dốc hơn, và một dây cung trên một khoảng sớm hơn thì ít dốc hơn. Trên một đồ thị cong, vận tốc trung bình phụ thuộc vào khoảng thời gian. Trên một đồ thị thẳng, như ở @fig:vel-table-graph, mọi dây cung đều nằm trên chính đồ thị, nên vận tốc trung bình là như nhau cho mọi khoảng thời gian.

## Mét trên giây và kilômét trên giờ

Biển báo đường và đồng hồ tốc độ dùng km/h, và một mét trên giây là \qty{3.6}{km/h}, vì $\qty{1}{m/s} = \qty{3600}{m} / \qty{1}{h} = \qty{3.6}{km/h}$, như trong @sec:msr-units. Để đổi m/s ra km/h, hãy nhân với 3,6; để đổi km/h ra m/s, hãy chia cho 3,6.

## Các thời gian chặng 10 m của Bolt

Các thời gian chặng của Bolt trong trận chung kết ở Berlin năm 2009 cho vị trí của anh ở mỗi mốc 10 m [@graubner2011]. @fig:vel-bolt-average cho thấy đồ thị vị trí theo thời gian của anh và vận tốc trung bình của mỗi 10 m, là độ dốc của mỗi dây cung. Các thời gian có độ bất định \qty{0.02}{s}, như trong @sec:msr-graphs.

::: example ex:vel-bolt-average (Vận tốc trung bình của Bolt)
Bolt về đích \qty{9.58}{s} sau tiếng súng, và qua các mốc 60 m và 80 m lúc \qty{6.29}{s} và \qty{7.92}{s}. Tìm vận tốc trung bình của anh từ 0 tới 100 m và từ 60 m tới 80 m, theo m/s và theo km/h.

Lấy chiều dương hướng về vạch đích. Từ tiếng súng tới vạch đích,
$$ \bar v = \frac{\qty{100}{m}}{\qty{9.58}{s}} = \qty{10.44}{m/s} = 10.44 \times 3.6\ \mathrm{km/h} = \qty{37.6}{km/h}. $$
Từ 60 m tới 80 m, độ dịch chuyển là \qty{20}{m} và thời gian là $\qty{7.92}{s} - \qty{6.29}{s} = \qty{1.63}{s}$, nên
$$ \bar v = \frac{\qty{20}{m}}{\qty{1.63}{s}} = \qty{12.27}{m/s} = \qty{44.2}{km/h}. $$

Kiểm tra: Bolt chạy theo một chiều và không quay lại, nên đây cũng là các tốc độ trung bình của anh. Giá trị trung bình cho cả cuộc đua nhỏ hơn giá trị trung bình từ 60 m tới 80 m, vì anh xuất phát từ trạng thái đứng yên. Nếu bạn bắt đầu tính giờ từ lúc anh đạp khỏi bàn đạp, \qty{0.146}{s} sau tiếng súng, thì giá trị trung bình từ 0 tới 100 m là $\qty{100}{m} / \qty{9.434}{s} = \qty{10.60}{m/s}$.
:::

::: figure fig:vel-bolt-average {fig=s14-02-bolt-average width=1}
Lần chạy của Bolt trong trận chung kết 100 m ở Berlin năm 2009, từ các thời gian chặng 10 m của Graubner và Nixdorf (2011). (a) Vị trí theo thời gian tính từ tiếng súng. Điểm đầu tiên là cú đạp khỏi bàn đạp, và các đoạn thẳng là các dây cung của mỗi 10 m. (b) Vận tốc trung bình của mỗi 10 m, là độ dốc của dây cung của nó, vẽ thành một cột trên 10 m đó.
:::

10 m đầu tiên mất \qty{1.73}{s} tính từ cú đạp, trung bình \qty{5.77}{m/s}. Từ 50 m tới 90 m mỗi 10 m mất từ \qty{0.81}{s} tới \qty{0.82}{s}, khoảng \qty{12.2}{m/s}. Cột từ 60 m tới 70 m là cao nhất, ở \qty{12.35}{m/s}, nhưng có phải Bolt nhanh nhất ở đó không? Sai số \qty{0.02}{s} ở mỗi đầu của chặng này có thể làm \qty{0.81}{s} thay đổi tới \qty{0.04}{s}, và làm giá trị trung bình thay đổi khoảng \qty{0.6}{m/s}. Vậy các thời gian chặng không thể cho thấy Bolt nhanh nhất trong 10 m nào.

::: check chk:vel-average
1. Một người đi xe đạp đi dọc một con đường thẳng từ $x = \qty{200}{m}$ tới $x = \qty{1100}{m}$ trong \qty{3.0}{min}. Tìm vận tốc trung bình theo m/s và theo km/h.
2. Với điều kiện nào thì tốc độ trung bình và độ lớn của vận tốc trung bình bằng nhau?
3. Trên một đồ thị vị trí theo thời gian, đường nào có độ dốc là vận tốc trung bình trong một khoảng thời gian?
:::
