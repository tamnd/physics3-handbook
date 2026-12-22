---
title: Số Froude
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/03-smy-froude.md
source_hash: "f033fde8"
translator: agent:f1
reviewed_by: ""
---

Một con tàu tạo ra sóng, và trọng lực kéo phần nước bị nâng lên trở xuống. Vậy danh sách của một con tàu có $g$, và cùng với $v$ và $L$ nó cho một nhóm thứ hai. Với một vật có chiều dài $L$ chuyển động với tốc độ $v$ dưới gia tốc trọng trường $g$, **số Froude** là
$$ \mathrm{Fr} = \frac{v^{2}}{gL} . $$ {#eq:smy-fr}
Các kĩ sư đóng tàu thường dùng căn bậc hai, $v/\sqrt{gL}$, với cùng tên gọi. Hai dạng mang cùng một thông tin, nhưng một giá trị luôn phải nói nó dùng dạng nào. Sách này dùng @eq:smy-fr.

## Số này so sánh những gì

Lực quán tính trên một đơn vị thể tích nước có cỡ $\rho v^{2}/L$, như trong @sec:smy-reynolds. Trọng lực trên cùng thể tích đó là $\rho g$. Tỉ số của chúng là $v^{2}/(gL)$, nên $\mathrm{Fr}$ là cỡ của tỉ số giữa quán tính và trọng lực.

Điều kiện là có một mặt thoáng, hoặc một cách khác để trọng lực thay đổi chuyển động. Trong một ống kín đầy nước, trọng lực chỉ cộng trọng lượng của nước vào áp suất, và kiểu của dòng chảy không đổi. Khi đó $g$ không có trong danh sách, và $\mathrm{Fr}$ không có vai trò gì. Điều này cũng đúng với một tàu ngầm ở sâu dưới mặt nước.

## Tốc độ thân tàu

Một con tàu chạy với tốc độ $v$ tạo ra ở mũi tàu một con sóng chuyển động cùng nó, với tốc độ $v$. Nước sâu mang một sóng trọng lực có tốc độ $v$ khi bước sóng của nó là $2\pi v^{2}/g$, theo @eq:dan-water bỏ đi số hạng sóng lăn tăn. Khi con tàu chạy nhanh hơn, sóng mũi tàu dài ra. Tại một tốc độ, bước sóng bằng chiều dài thân tàu (@fig:smy-hull-wave).

::: figure fig:smy-hull-wave {fig=f1-06-hull-wave width=1}
Một con tàu ở tốc độ thân tàu. Mũi tàu và đuôi tàu nằm trên hai đỉnh của một con sóng, với một đáy sóng giữa chúng. Chiều cao không theo tỉ lệ.
:::

Tốc độ đó là tốc độ thân tàu:
$$ v_\text{hull} = \sqrt{\frac{gL}{2\pi}} , \qquad \mathrm{Fr} = \frac{1}{2\pi} = 0.159 . $$ {#eq:smy-hull}
Trên tốc độ đó, đuôi tàu chìm vào đáy sóng phía sau sóng mũi tàu, và con tàu phải leo lên chính con sóng của nó. Lực cản tăng nhanh. Một con tàu nổi nhờ thể tích của nó hiếm khi chạy nhanh hơn tốc độ thân tàu. Một chiếc thuyền nổi lên mặt nước và lướt đi thì có thể vượt qua tốc độ đó.

::: example ex:smy-hull (Tốc độ thân tàu của tàu container)
Tìm tốc độ thân tàu của con tàu dài 300 m của chương này theo mét trên giây và theo hải lí trên giờ, trong đó một hải lí trên giờ là 1852 m mỗi giờ. So sánh nó với tốc độ 12 m/s.

*Tốc độ thân tàu.* $v_\text{hull} = \sqrt{9.80665 \times 300/(2\pi)} = \qty{21.6}{m/s}$, tức là 42,1 hải lí trên giờ.

*Một quy tắc của thủy thủ.* Thủy thủ viết tốc độ thân tàu là $1.34\sqrt{L}$ hải lí trên giờ với $L$ tính bằng foot. Với 984 foot, nó cho 42,0 hải lí trên giờ. Hệ số 1,34 là $\sqrt{g/(2\pi)}$ trong các đơn vị này, và hai dạng là một định luật.

*Con tàu.* Ở 12 m/s, $\mathrm{Fr} = 12^{2}/(9.80665 \times 300) = 0.0489$, hay $0.221$ theo dạng của các kĩ sư đóng tàu. Nó chạy ở hơn một nửa tốc độ thân tàu một chút, và sóng mũi tàu của nó ngắn hơn một phần ba chiều dài của nó.
:::

## Đi bộ là một con lắc ngược

Trọng lực cũng quyết định chuyển động của một động vật đang đi bộ. Khi đi bộ, bàn chân trên mặt đất là một điểm tựa, và hông đi qua phía trên nó trên một cung tròn bán kính $L$, chiều dài của chân. Khi đó cơ thể là một con lắc ngược (@fig:smy-walk-pendulum).

::: figure fig:smy-walk-pendulum {fig=f1-06-walk-pendulum width=0.5}
Một người đi bộ như một con lắc ngược. Hông chuyển động trên một cung tròn bán kính $L$ quanh bàn chân. Không theo tỉ lệ.
:::

Trên một cung tròn bán kính $L$ với tốc độ $v$, hông cần gia tốc $v^{2}/L$ hướng về bàn chân. Ở đỉnh của cung, chỉ có trọng lực kéo cơ thể về phía bàn chân, và nó cho nhiều nhất là $g$. Vậy kiểu đi bộ này chỉ có thể khi
$$ \frac{v^{2}}{gL} \le 1 . $$ {#eq:smy-walk-limit}
Ở tốc độ cao hơn, cơ thể rời khỏi mặt đất, và đi bộ trở thành chạy. Giới hạn này đúng với một chân thẳng và một hông chuyển động trên một đường tròn. Người thật chuyển sang chạy sớm hơn, gần $\mathrm{Fr} = 0.5$. Động vật có nhiều cỡ khác nhau, từ chim nhỏ đến ngựa, đổi dáng đi tại các giá trị $\mathrm{Fr}$ gần nhau. Alexander dùng kết quả này để so sánh dáng đi của các động vật [@alexander2003].

Nếu sự chuyển từ đi bộ sang chạy xảy ra tại một giá trị của $\mathrm{Fr}$, thì trong một trọng lực yếu hơn nó phải xảy ra ở một tốc độ thấp hơn, theo $\sqrt{g}$. Kram, Domingo và Ferris đã kiểm tra điều này [@kram1997]. Chín người đi bộ trên một máy chạy bộ trong khi một bộ dây đai kéo họ lên với một lực không đổi, để mô phỏng một $g$ nhỏ hơn. @fig:smy-walk-run cho thấy kết quả của họ.

::: figure fig:smy-walk-run {fig=f1-06-walk-run width=1 interactive=smy-walk-run}
Tốc độ chuyển từ đi bộ sang chạy theo gia tốc trọng trường. Các chấm: trung bình của chín người trong trọng lực mô phỏng. Chấm rỗng: trung bình của tám người trong trọng lực của Mặt Trăng, với một thanh bằng một độ lệch chuẩn. Các đường cong: @eq:smy-fr với chiều dài chân trung bình của chín người.
:::

::: example ex:smy-walk-run (Đi bộ và chạy trên Trái Đất và trên Mặt Trăng)
Chiều dài chân trung bình của chín người là $L = \qty{0.89}{m}$, đo từ sàn đến khớp hông. (a) Tìm tốc độ chuyển dáng đi tại $\mathrm{Fr} = 0.5$ với $g = \qty{9.81}{m/s^2}$. Giá trị trung bình đo được là 1,98 m/s. (b) Dự đoán tốc độ đó trên Mặt Trăng, với $g = \qty{1.62}{m/s^2}$.

*Trên Trái Đất.* $v = \sqrt{0.5 \times 9.81 \times 0.89} = \qty{2.09}{m/s}$. Tốc độ đo được cho $\mathrm{Fr} = 1.98^{2}/(9.81 \times 0.89) = 0.45$, gần 0,5.

*Trên Mặt Trăng.* $v = \sqrt{0.5 \times 1.62 \times 0.89} = \qty{0.85}{m/s}$.

*Phép thử.* Trong trọng lực mô phỏng, $\mathrm{Fr}$ đo được nằm giữa 0,45 và 0,56 cho đến 0,4 lần trọng lực của Trái Đất [@kram1997]. Dưới mức đó nó tăng lên, đến 0,83 tại 0,2 và 1,13 tại 0,1. De Witt và cộng sự đã đo tám người trong trọng lực thật của Mặt Trăng, trên một máy bay bay theo một quỹ đạo cong [@dewitt2014]. Tốc độ chuyển dáng đi trung bình là $\qty{1.42}{m/s}$, với độ lệch chuẩn $\qty{0.24}{m/s}$. Giá trị đó gấp 1,67 lần dự đoán.

*Ý nghĩa.* Định luật một giá trị $\mathrm{Fr}$ khi đổi dáng đi đúng từ Trái Đất xuống đến khoảng 0,4 lần trọng lực của nó, và sai dưới mức đó. Một định luật đồng dạng sai nghĩa là danh sách đã bỏ sót một đại lượng.
:::

Kram và các cộng sự nhận xét rằng trong trọng lực thấp, một cái chân sẽ đưa về phía trước chậm hơn nếu nó là một con lắc thụ động [@kram1997]. Khi đó con người đưa chân bằng cơ bắp. Lực của cơ bắp không có trong danh sách $v$, $g$, $L$, và trong trọng lực thấp nó làm thay đổi kết quả. Các nhà du hành Apollo trên Mặt Trăng thường dùng một dáng đi thứ ba, một kiểu nhảy mà các nghiên cứu gọi là loping [@carr2009].

::: check chk:smy-froude
1. Một đứa trẻ có chân dài 0,50 m. Đứa trẻ chuyển từ đi bộ sang chạy ở tốc độ nào, tại $\mathrm{Fr} = 0.5$ và $g = \const{g_n}$?
2. Một chiếc thuyền đồ chơi dài 0,30 m. Tìm tốc độ thân tàu của nó.
3. Nước chảy qua một ống đầy nước đi lên một ngọn đồi. Vì sao $\mathrm{Fr}$ không phải là một trong các nhóm của dòng chảy?
:::
