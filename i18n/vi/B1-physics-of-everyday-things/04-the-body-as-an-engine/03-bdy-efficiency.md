---
title: Hiệu suất của các cơ
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/03-bdy-efficiency.md
source_hash: "f58526c4"
translator: agent
reviewed_by: ""
---

Một động cơ ô tô chỉ biến một phần năng lượng của nhiên liệu thành công, và phần còn lại thoát ra dưới dạng nhiệt qua khí thải và bộ tản nhiệt. Các cơ là động cơ thuộc một loại khác, nhưng cùng một cách tính năng lượng cũng đúng với chúng. Trong mục này chúng ta tìm xem các cơ biến phần nào của năng lượng thức ăn thành công, chúng ta có thể đo phần đó như thế nào, và vì sao trên một tốc độ nhất định thì không thể đi bộ được nữa.

## Công ra và năng lượng vào

**Hiệu suất của cơ** là tỉ số của công mà các cơ thực hiện lên thế giới bên ngoài với năng lượng thức ăn mà cơ thể dùng để thực hiện công đó:
$$ \eta = \frac{W}{E_\mathrm{in}} = \frac{P_\mathrm{mech}}{P_\mathrm{m}} , $$ {#eq:bdy-efficiency}
trong đó dạng thứ hai đúng với một hoạt động ổn định, với $P_\mathrm{mech}$ là công suất cơ học ra bên ngoài và $P_\mathrm{m}$ là công suất chuyển hoá. Công $W$ là công lên một vật bên ngoài cơ thể: bàn đạp của một chiếc xe đạp, cơ thể được nâng lên một cầu thang, một vật nặng được nhấc lên từ sàn.

Giá trị của $\eta$ phụ thuộc vào những gì chúng ta tính vào $E_\mathrm{in}$. Nếu $E_\mathrm{in}$ là toàn bộ năng lượng mà cơ thể dùng trong lúc thực hiện công, $\eta$ là hiệu suất gộp. Nếu chúng ta trừ đi năng lượng mà cơ thể sẽ dùng khi nghỉ trong cùng thời gian, $\eta$ là hiệu suất thuần, và nó lớn hơn. Vậy một giá trị của $\eta$ ít có ý nghĩa nếu nó không nêu rõ nó tính năng lượng nào.

Một bài tổng quan về hiệu suất của đạp xe cho rằng hiệu suất gộp là thước đo hữu ích nhất. Bài đó lưu ý rằng hiệu suất gộp tăng theo cường độ làm việc, vì năng lượng dùng khi nghỉ trở thành một phần nhỏ hơn của tổng [@ettema2009]. Chúng ta có thể thấy điều này trong các giá trị MET của đạp xe trên một xe đạp tại chỗ có máy đo công suất [@pacompendium2024]. Compendium cho công suất theo các khoảng, chẳng hạn 126 đến $\qty{150}{W}$. Lấy điểm giữa của mỗi khoảng, và một người đạp xe mô hình $\qty{70}{kg}$. @eq:bdy-met cho $P_\mathrm{m}$, và @eq:bdy-efficiency cho $\eta$:

| công suất đạp (W) | giá trị MET | $P_\mathrm{m}$ (W) | $\eta$ |
|---|---|---|---|
| 50 | 4,0 | 325,4 | 0,154 |
| 95 | 6,0 | 488,0 | 0,195 |
| 138 | 8,0 | 650,7 | 0,212 |
| 214,5 | 10,8 | 878,5 | 0,244 |

Đây là các hiệu suất gộp của một người đạp xe mô hình, tính từ các giá trị MET trung bình, nên chúng chỉ đúng đến vài phần trăm. Khi gắng sức mạnh, các cơ biến khoảng 20 đến 25 phần trăm năng lượng thức ăn thành công lên bàn đạp.

## Phần còn lại đi đâu

Năng lượng được bảo toàn, nên phần năng lượng thức ăn không trở thành công sẽ trở thành nhiệt trong cơ thể. Một người đạp xe đẩy bàn đạp với $\qty{200}{W}$ ở $\eta = 0{,}24$, gần hàng cuối của bảng, dùng, theo @eq:bdy-efficiency,
$$ P_\mathrm{m} = \frac{P_\mathrm{mech}}{\eta} = \frac{\qty{200}{W}}{0.24} = \qty{833}{W} , $$
và nhiệt tạo ra trong cơ thể là $\qty{833}{W} - \qty{200}{W} = \qty{633}{W}$ (@fig:bdy-cyclist-flow). Điều này trả lời câu hỏi Dự đoán thứ hai: phần lớn công suất từ thức ăn trở thành nhiệt, và chỉ khoảng một phần tư của nó trở thành công. Cơ thể phải thải $\qty{633}{W}$ nhiệt này ra, nếu không nhiệt độ của nó sẽ tăng lên. Trong @sec:bdy-keeping-warm chúng ta thấy cơ thể làm điều này như thế nào.

::: figure fig:bdy-cyclist-flow {fig=b1-04-cyclist-flow width=0.85}
Dòng năng lượng của một người đạp xe đẩy bàn đạp với $\qty{200}{W}$ ở hiệu suất $\eta = 0{,}24$. Bề rộng của mỗi dải tỉ lệ với công suất của nó. Trong công suất từ thức ăn $\qty{833}{W}$, $\qty{200}{W}$ trở thành công lên bàn đạp và $\qty{633}{W}$ trở thành nhiệt trong cơ thể.
:::

Hiệu suất thấp không phải là một lỗi thiết kế. Một cơ biến năng lượng của thức ăn thành công qua nhiều bước hoá học. Mỗi bước giải phóng một phần năng lượng dưới dạng nhiệt. Nhiệt này có ích khi trời lạnh, vì nó giữ ấm cơ thể, và cơ thể run lên để tạo thêm nhiệt. Khi trời nóng nó là một gánh nặng mà cơ thể phải loại bỏ.

## Đo hiệu suất trên một cầu thang

Để tìm $\eta$ chúng ta cần công, đại lượng dễ đo, và năng lượng đã dùng, đại lượng khó đo. Cơ thể không báo năng lượng thức ăn mà nó dùng. Nhưng mỗi lít oxi mà cơ thể dùng để đốt thức ăn cho một năng lượng gần như cố định, khoảng $\qty{20.3}{kJ}$ với một chế độ ăn bình thường, một giá trị tính từ công thức của Weir [@weir1949]. Chúng ta tìm giá trị này trong @sec:bdy-heart-and-breath. Vậy một mặt nạ đo oxi trong hơi thở sẽ đo được năng lượng đã dùng.

::: figure fig:bdy-stairs {fig=b1-04-stairs width=0.7}
Phép thử cầu thang. Một người khối lượng $m = \qty{70}{kg}$ leo ba đợt cầu thang, một độ cao $\qty{9.0}{m}$, trong $t = \qty{30}{s}$. Công là phần tăng thế năng; năng lượng đã dùng được tính từ oxi trong hơi thở.
:::

::: example ex:bdy-stairs (Hiệu suất của một lần leo cầu thang)
Một người $\qty{70}{kg}$ leo ba tầng, cao $\qty{9.0}{m}$, trong $\qty{30}{s}$ (@fig:bdy-stairs). Một mặt nạ cho thấy cơ thể dùng nhiều hơn mức nghỉ $\qty{1.2}{L}$ oxi, trong lúc leo và trong thời gian hồi phục sau đó. Đây là một giá trị mô hình. Lấy $\qty{20.3}{kJ}$ cho mỗi lít oxi. Hãy tìm công, công suất cơ học trung bình và hiệu suất thuần.

*Ước lượng.* Công khoảng $\qty{700}{N} \times \qty{9}{m} \approx \qty{6}{kJ}$ và năng lượng đã dùng khoảng $1{,}2 \times \qty{20}{kJ} = \qty{24}{kJ}$. Vậy $\eta$ gần $1/4$.

*Lời giải.* Các cơ thực hiện công chống lại trọng lực, theo @eq:work-gravity,
$$ W = m\const{g}h = \qty{70}{kg} \times \const{g} \times \qty{9.0}{m} = \qty{6180}{J} , $$
với công suất trung bình $P_\mathrm{mech} = \qty{6180}{J}/\qty{30}{s} = \qty{206}{W}$. Năng lượng dùng trên mức nghỉ là $E_\mathrm{in} = 1{,}2 \times \qty{20.3}{kJ} = \qty{24.36}{kJ}$. Theo @eq:bdy-efficiency,
$$ \eta = \frac{\qty{6180}{J}}{\qty{24360}{J}} = 0.254 . $$
Đây là một hiệu suất thuần, vì chúng ta đã trừ đi lượng oxi dùng khi nghỉ.

*Kiểm tra.* Giá trị này gần giá trị của người đạp xe khi gắng sức mạnh. Lần leo nâng cơ thể lên, và chúng ta không tính công để vung tay và chân, nên hiệu suất thật của các cơ lớn hơn một chút.
:::

Vì sao chúng ta cũng phải đo oxi trong thời gian hồi phục? Trong một lần leo ngắn và nặng, các cơ lấy một phần năng lượng từ các kho dự trữ không cần oxi ngay. Sau lần leo người đó thở mạnh trong vài phút để nạp lại các kho này. Nếu chúng ta chỉ đo trong lúc leo, chúng ta sẽ bỏ sót phần này, và $\eta$ sẽ ra quá lớn.

## Đi bộ như một con lắc

Khi bạn đi bộ, lần lượt mỗi chân giữ cứng trong lúc bàn chân của nó ở trên mặt đất. Cơ thể vượt qua chân trụ này như một con lắc ngược: hông chuyển động trên một cung tròn có tâm ở bàn chân (@fig:bdy-pendulum-walk). Hông ở cao nhất khi chân thẳng đứng và thấp hơn ở đầu và ở cuối bước. Trong mô hình này cơ thể chậm lại khi đi lên và nhanh lên khi đi xuống, nên động năng và thế năng chuyển hoá qua lại, như trong dao động của một con lắc.

::: figure fig:bdy-pendulum-walk {fig=b1-04-pendulum-walk width=0.65 interactive=bdy-walk-run}
Bước đi như một con lắc ngược. Hông chuyển động với tốc độ $v$ trên một cung tròn bán kính $L$, bằng chiều dài của chân, quanh bàn chân. Để ở trên cung tròn, hông cần gia tốc $v^2/L$ hướng về bàn chân. Chỉ trọng lực có thể cho gia tốc đó, nên $v^2/L$ không thể lớn hơn $\const{g}$.
:::

::: derivation der:bdy-walk-limit (Bước đi nhanh nhất)
Coi khối lượng của cơ thể tập trung ở hông, và chân trụ cứng, có chiều dài $L$. Trong lúc bàn chân ở trên mặt đất, hông chuyển động trên một đường tròn bán kính $L$ quanh bàn chân. Ở tốc độ $v$, chuyển động trên đường tròn cần gia tốc $v^2/L$ hướng về bàn chân, theo @eq:centripetal-acceleration. Ở đỉnh của cung, chân thẳng đứng và bàn chân ở ngay dưới hông. Hai lực tác dụng lên cơ thể ở đó: trọng lực, $m\const{g}$ hướng xuống, và lực đẩy của chân, hướng lên dọc theo chân. Chân có thể đẩy hông nhưng không thể kéo hông xuống. Vậy gia tốc hướng xuống nhiều nhất là $\const{g}$, và
$$ \frac{v^2}{L} \le \const{g} . $$
Chúng ta gọi tỉ số của hai gia tốc này là số Froude,
$$ \mathrm{Fr} = \frac{v^2}{\const{g}L} , $$ {#eq:bdy-froude}
và điều kiện là $\mathrm{Fr} \le 1$. Bước đi nhanh nhất trong mô hình này là
$$ v_\mathrm{max} = \sqrt{\const{g}L} . $$ {#eq:bdy-walk-limit}
Ở một tốc độ cao hơn, cơ thể sẽ rời mặt đất ở đỉnh của bước: nó sẽ chạy.
:::

Phép suy ra có ba điều kiện: khối lượng tập trung ở hông, chân cứng, và chân chỉ có thể đẩy. Một cơ thể thật có tay và chân vung qua lại, và đầu gối gập một chút, nên giới hạn không rõ nét. Nhưng phép suy ra cho thấy tốc độ đi bộ được quyết định bởi $\const{g}$ và chiều dài của chân. Số Froude là tỉ số của gia tốc hướng tâm của hông với gia tốc trọng trường, một số thuần tuý. Tập F1 dùng cùng số này để so sánh động vật và tàu thuyền có kích thước khác nhau.

Mô hình cho một giới hạn, $\mathrm{Fr} = 1$. Người ta chuyển từ đi bộ sang chạy ở dưới giới hạn đó khá xa. Trong một nghiên cứu trên 9 người có chiều dài chân trung bình $\qty{0.89}{m}$, sự chuyển đổi xảy ra ở $\qty{1.98}{m/s}$ trên Trái Đất, hay $\mathrm{Fr} = 0{,}45$ [@kram1997]. Các tác giả nêu rằng trên $\mathrm{Fr} = 1$ thì không thể đi bộ theo mô hình đơn giản của con lắc ngược, và rằng người ta thích chuyển đổi gần $\mathrm{Fr} = 0{,}5$ [@kram1997]. Để kiểm tra vai trò của $g$, các tác giả kéo những người tham gia lên bằng một lò xo cao su dài, như trong một trọng lực thấp hơn. Từ 1,0 đến 0,4 lần trọng lực của Trái Đất, sự chuyển đổi xảy ra ở một số Froude gần như cố định, 0,45 đến 0,56. Ở 0,2 và 0,1 lần trọng lực, nó xảy ra ở 0,83 và 1,13 [@kram1997]. Vậy quy tắc số Froude cố định đúng trong một khoảng của $g$, nhưng không đúng ở một trọng lực thấp hơn nhiều so với trọng lực của Trái Đất (@fig:bdy-froude).

::: figure fig:bdy-froude {fig=b1-04-froude width=0.8}
Tốc độ chuyển từ đi bộ sang chạy theo trọng lực, tính theo phần của trọng lực Trái Đất, đo trong một thiết bị mô phỏng trọng lực thấp [@kram1997]. Các chấm là các tốc độ trung bình đo được. Đường cong liền là một số Froude cố định đi qua giá trị trên Trái Đất. Đường cong nét đứt là giới hạn $\mathrm{Fr} = 1$ với chiều dài chân trung bình, $\qty{0.89}{m}$. Vạch đánh dấu trọng lực của Mặt Trăng.
:::

::: example ex:bdy-walk-speed (Bạn có thể đi bộ nhanh đến mức nào?)
Một người lớn có chiều dài chân $L = \qty{0.90}{m}$ và một đứa trẻ có chiều dài chân $\qty{0.50}{m}$. Hãy tìm với mỗi người bước đi nhanh nhất của mô hình, $v_\mathrm{max}$, và tốc độ ở $\mathrm{Fr} = 0{,}5$, nơi người ta chuyển từ đi bộ sang chạy. Rồi tìm hai tốc độ đó cho người lớn trên Mặt Trăng, nơi $g = \qty{1.62}{m/s^2}$ [@williams2024].

*Ước lượng.* Với người lớn $\sqrt{10 \times 0{,}9} = 3$, nên $v_\mathrm{max}$ khoảng $\qty{3}{m/s}$. Đứa trẻ có chiều dài chân khoảng một nửa, nên các tốc độ của đứa trẻ nhỏ hơn khoảng $\sqrt{2}$ lần.

*Lời giải.* Theo @eq:bdy-walk-limit, với người lớn $v_\mathrm{max} = \sqrt{\const{g} \times \qty{0.90}{m}} = \qty{2.97}{m/s}$. Ở $\mathrm{Fr} = 0{,}5$, theo @eq:bdy-froude,
$$ v = \sqrt{0.5\,\const{g}L} = \sqrt{0.5 \times \const{g} \times \qty{0.90}{m}} = \qty{2.10}{m/s} , $$
hay $\qty{7.6}{km/h}$. Với đứa trẻ, với $L = \qty{0.50}{m}$, các tốc độ là $\qty{2.21}{m/s}$ và $\qty{1.57}{m/s}$. Trên Mặt Trăng người lớn có $v_\mathrm{max} = \sqrt{\qty{1.62}{m/s^2} \times \qty{0.90}{m}} = \qty{1.21}{m/s}$, và bước đi chuyển thành chạy ở $\sqrt{0{,}5 \times \qty{1.62}{m/s^2} \times \qty{0.90}{m}} = \qty{0.854}{m/s}$.

*Kiểm tra.* Các tốc độ tỉ lệ với $\sqrt{L}$ và $\sqrt{g}$: $\sqrt{0{,}50/0{,}90} = 0{,}745$ và $2{,}97 \times 0{,}745 = 2{,}21$. Một đứa trẻ phải chạy để theo kịp một người lớn đi bộ nhanh. Trên Mặt Trăng trọng lực bằng 0,165 lần trọng lực của Trái Đất, dưới khoảng mà ở đó sự chuyển đổi xảy ra ở một số Froude cố định [@kram1997]. Vậy các tốc độ trên Mặt Trăng của mô hình là các giá trị thô, có lẽ quá thấp.
:::

::: check chk:bdy-efficiency
1. Một người chèo thuyền tạo ra $\qty{300}{W}$ công suất cơ học ở hiệu suất gộp 0,20. Công suất chuyển hoá là bao nhiêu, và cơ thể tạo ra bao nhiêu nhiệt?
2. Vì sao hiệu suất thuần của một hoạt động lớn hơn hiệu suất gộp của nó?
3. Một người trên Sao Hoả, nơi $g$ bằng khoảng $0{,}38$ lần trên Trái Đất, có cùng đôi chân như trên Trái Đất. Tốc độ chuyển từ đi bộ sang chạy thay đổi bao nhiêu lần?
:::
