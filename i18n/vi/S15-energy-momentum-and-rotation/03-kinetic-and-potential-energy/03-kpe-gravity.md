---
title: Thế năng trọng trường
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/03-kpe-gravity.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Nâng quyển sách từ mặt bàn lên giá sách cao rồi để sách nằm yên ở đó, không có động năng. Vậy mà nếu sách trượt khỏi giá, trọng lực làm nó nhanh dần, và nó rơi mạnh xuống sàn. Công mà bạn thực hiện để nâng sách không mất đi. Công đó nằm chờ trong độ cao của quyển sách, sẵn sàng trở lại dưới dạng động năng. Mục này đặt tên cho kho đó và chỉ cách đo nó.

## Năng lượng của độ cao

Nâng vật khối lượng $m$ lên cao thêm $h$. Trên đường đi lên, trọng lực thực hiện công $W_g = -m g h$ lên vật (@eq:wrk-gravity). Thả cho vật rơi trở lại, trọng lực thực hiện công $+m g h$, và công này trở thành động năng, như với quả bóng ở @ex:kpe-ball. Công của trọng lực chỉ phụ thuộc vào độ biến thiên độ cao, không phụ thuộc vào đường đi. Vậy độ cao của vật là một kho năng lượng. **Thế năng trọng trường** của vật khối lượng $m$ ở độ cao $h$ là
$$ U_g = m g h . $$ {#eq:kpe-gravity}

Ở đây $h$ là độ cao của vật so với mức không mà bạn chọn, chẳng hạn mặt sàn. Quy tắc này đúng gần bề mặt Trái Đất, nơi $g$ không đổi. Năng lượng này đến từ lực hút giữa vật và Trái Đất, nên nó thuộc về cả hai cùng nhau. Người ta thường nói tắt "thế năng của quyển sách", và chương này cũng nói như vậy.

Khi vật đi lên hoặc đi xuống, thế năng của vật thay đổi một lượng $\Delta U_g = m g\,\Delta h$. Ở đây $\Delta h$ là độ biến thiên độ cao, giá trị cuối trừ giá trị đầu. Khi vật đi lên, $\Delta h$ dương, và khi đó trọng lực thực hiện công âm. Vậy công của trọng lực bằng độ biến thiên thế năng với dấu ngược lại:
$$ W_g = -\Delta U_g . $$ {#eq:kpe-work-gravity}

Trọng lực thực hiện công dương lên vật đang rơi, và thế năng của vật giảm đúng một lượng bằng công đó. Khi bạn nâng quyển sách với tốc độ không đổi, hai bàn tay thực hiện công $+m g h$, còn trọng lực thực hiện $-m g h$. Động năng giữ nguyên. Công của hai bàn tay đi vào thế năng. Chỉ tính tác dụng của trọng lực một lần: hoặc là công của trọng lực, hoặc là độ biến thiên thế năng, không bao giờ cả hai. Đó là hai cách viết cùng một điều.

## Mức không

Độ cao bằng không ở đâu? Ở bất kì đâu bạn muốn, miễn là giữ cùng một mức trong suốt bài toán. Mức khác làm thay đổi mọi giá trị của $U_g$, nhưng thay đổi tất cả cùng một lượng. Vậy độ biến thiên của $U_g$, phần duy nhất mà công của trọng lực phụ thuộc vào, vẫn giữ nguyên.

::: example ex:kpe-shelf (Một giá sách, ba mức không)
Quyển sách \qty{2.0}{kg} được chuyển từ mặt bàn cao \qty{0.80}{m} so với sàn lên giá sách cao \qty{2.00}{m} so với sàn, @fig:kpe-shelf. Tìm thế năng của quyển sách trên bàn và trên giá. Đặt mức không ở sàn, rồi ở mặt bàn, rồi ở giá sách. Mỗi lần, tìm độ biến thiên thế năng.

Dữ kiện: $m = \qty{2.0}{kg}$; mặt bàn cao \qty{0.80}{m} và giá sách cao \qty{2.00}{m} so với sàn; $g = \const{g}$.

Ước lượng: quyển sách lên cao khoảng \qty{1.2}{m}, và trọng lượng của sách khoảng \qty{20}{N}, nên độ biến thiên khoảng \qty{24}{J}.

*Mức không ở sàn.* Trên bàn $h = \qty{0.80}{m}$, và @eq:kpe-gravity cho $U_g = \qty{2.0}{kg} \times \const{g} \times \qty{0.80}{m} = \qty{15.696}{J}$. Trên giá $h = \qty{2.00}{m}$, và $U_g = \qty{39.24}{J}$.

*Mức không ở mặt bàn.* Trên bàn $h = 0$, nên $U_g = 0$. Trên giá $h = \qty{1.20}{m}$, nên $U_g = \qty{2.0}{kg} \times \const{g} \times \qty{1.20}{m} = \qty{23.544}{J}$.

*Mức không ở giá sách.* Trên bàn, quyển sách ở dưới mức không: $h = -\qty{1.20}{m}$, nên $U_g = -\qty{23.544}{J}$. Trên giá $U_g = 0$.

| Mức không | $U_g$ trên bàn (J) | $U_g$ trên giá (J) | $\Delta U_g$ (J) |
| --- | --- | --- | --- |
| sàn | 15,696 | 39,240 | 23,544 |
| mặt bàn | 0 | 23,544 | 23,544 |
| giá sách | -23,544 | 0 | 23,544 |

Đơn vị: kilôgam nhân $\mathrm{m/s^2}$ nhân mét là niutơn mét, tức là jun.

Kiểm tra: mỗi độ biến thiên bằng $m g$ nhân độ cao tăng thêm \qty{1.20}{m}, tức \qty{23.544}{J}, khoảng \qty{23.5}{J}. Kết quả này khớp với ước lượng.
:::

::: figure fig:kpe-shelf {fig=s15-03-shelf width=1}
Quyển sách của @ex:kpe-shelf trên bàn, vẽ nét đứt, và trên giá sách, với ba cách chọn mức không. (a) Sàn. (b) Mặt bàn. (c) Giá sách. Các số là giá trị của $U_g$ tính bằng jun. Chúng khác nhau giữa các phần, nhưng hãy so sánh độ biến thiên từ bàn lên giá.
:::

Thế năng âm không có gì đáng lo: nó chỉ cho biết vật ở dưới mức không. Hãy chọn mức làm cho bài toán dễ nhất, thường là điểm thấp nhất của chuyển động, để không có giá trị nào âm.

## Leo đồi

::: example ex:kpe-hiker (Người leo núi lên đồi)
Người leo núi \qty{60}{kg} leo từ thung lũng lên đỉnh cao hơn \qty{300}{m}, @fig:kpe-hiker. Tìm độ biến thiên thế năng của cô ấy, và công của trọng lực lên cô ấy.

Dữ kiện: $m = \qty{60}{kg}$; $\Delta h = +\qty{300}{m}$; $g = \const{g}$.

Ước lượng: trọng lượng của cô ấy khoảng \qty{600}{N}, nên độ biến thiên khoảng $\qty{600}{N} \times \qty{300}{m} = \qty{180}{kJ}$.

*Độ biến thiên.* Trên \qty{300}{m}, $g$ thay đổi quá ít, không cần tính. Theo @eq:kpe-gravity, với độ biến thiên độ cao,
$$ \Delta U_g = m g\,\Delta h = \qty{60}{kg} \times \const{g} \times \qty{300}{m} = \qty{176.58}{kJ} \approx \qty{177}{kJ} . $$

*Công của trọng lực.* Theo @eq:kpe-work-gravity, $W_g = -\Delta U_g = -\qty{176.58}{kJ}$.

Đơn vị: niutơn nhân mét là jun.

Kiểm tra: kết quả gần với ước lượng. Cả mức không lẫn đường đi đều không làm thay đổi kết quả: đường thoải và đường dốc lên cùng một đỉnh cho cùng độ biến thiên.
:::

::: figure fig:kpe-hiker {fig=s15-03-hiker width=0.9}
Người leo núi của @ex:kpe-hiker ở chân đồi và trên đỉnh, cao hơn \qty{300}{m}. Hai đường dẫn lên đỉnh, một đường thoải dài và một đường dốc ngắn. Chỉ độ cao tăng thêm được tính vào độ biến thiên của $U_g$.
:::

Chân của cô ấy thực hiện ít nhất chừng ấy công để nâng cô ấy lên. Cơ thể cô ấy dùng nhiều năng lượng từ thức ăn hơn thế, vì cơ bắp khi làm việc cũng làm cơ thể ấm lên. Chương 4 theo dấu năng lượng đó, và Chương 5 hỏi năng lượng được dùng nhanh tới mức nào.

::: check chk:kpe-gravity
1. Cái hộp \qty{3.0}{kg} nằm trên giá cao \qty{1.5}{m} so với sàn. Tìm thế năng của hộp, với mức không ở sàn.
2. Tìm thế năng của hộp ở câu 1 với mức không ở trần nhà, cao \qty{2.5}{m} so với sàn.
3. Quả bóng \qty{0.50}{kg} rơi từ độ cao \qty{2.0}{m} xuống sàn. Tìm độ biến thiên thế năng của quả bóng và công của trọng lực lên quả bóng.
4. Hai học sinh chọn hai mức không khác nhau cho cùng một lần nâng. Các giá trị $U_g$ của họ có phải bằng nhau không? Các độ biến thiên $U_g$ của họ có phải bằng nhau không?
5. Thang máy đưa người \qty{70}{kg} lên cao \qty{12}{m}. Tìm độ biến thiên thế năng của người đó.
:::
