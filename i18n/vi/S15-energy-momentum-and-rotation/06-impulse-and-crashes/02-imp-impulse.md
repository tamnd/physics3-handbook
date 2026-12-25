---
title: Xung lượng
source: content/S15-energy-momentum-and-rotation/06-impulse-and-crashes/02-imp-impulse.md
source_hash: "c9005ee9"
translator: agent
reviewed_by: ""
---

Quả bóng quần vợt chỉ nằm trên lưới vợt vài phần nghìn giây. Trong khoảng thời gian ngắn đó, quả bóng dừng lại, rồi bay ngược trở ra nhanh hơn lúc tới. Phải có một lực lớn tác dụng lên quả bóng, nhưng chỉ trong khoảnh khắc. Mục này đo tác dụng của lực bằng cả độ lớn của lực lẫn thời gian lực tác dụng.

## Lực nhân thời gian

Nhân cả hai vế của @eq:imp-newton với $\Delta t$, ta được $F_\text{net} \Delta t = \Delta p$. Vế trái là lực nhân với thời gian lực tác dụng. Gọi $F_\text{avg}$ là giá trị trung bình của lực trong thời gian $\Delta t$. **Xung lượng** của lực là giá trị trung bình này nhân với thời gian:
$$ \mathbf{J} = \mathbf{F}_\text{avg} \Delta t . $$ {#eq:imp-impulse}
Xung lượng là vectơ cùng hướng với lực, và trên một đường thẳng, $J$ có dấu như $p$. Đơn vị của xung lượng là niutơn giây, N s, cũng chính là đơn vị của động lượng, vì $\mathrm{N\,s} = \mathrm{kg\,m/s^2} \times \mathrm{s} = \mathrm{kg\,m/s}$.

Xung lượng của hợp lực tác dụng lên vật bằng độ biến thiên động lượng của vật. Đó là **định lí biến thiên động lượng**:
$$ \mathbf{J} = \Delta \mathbf{p} . $$ {#eq:imp-theorem}
Lực nhỏ trong thời gian dài và lực lớn trong thời gian ngắn có thể cho cùng độ biến thiên động lượng [@urone2022, Section 8.2]. Thường có một lực lớn hơn hẳn mọi lực khác, như lực đẩy của vợt lên quả bóng. Khi đó riêng xung lượng của lực này đã gần bằng $\Delta p$.

::: example ex:imp-racket (Quả bóng trên lưới vợt)
Quả bóng quần vợt \qty{0.057}{kg} bay tới với tốc độ \qty{30}{m/s}. Sau \qty{4.0}{ms} trên lưới vợt, nó rời vợt theo chiều ngược lại với tốc độ \qty{40}{m/s}, @fig:imp-racket. Đây là các giá trị điển hình của một cú đánh mạnh. Chiều dương là chiều quả bóng bay đi. Tìm độ biến thiên động lượng của quả bóng và lực trung bình của vợt lên quả bóng.

Dữ kiện: $m = \qty{0.057}{kg}$; $v_\text{initial} = \qty{-30}{m/s}$; $v_\text{final} = \qty{40}{m/s}$; $\Delta t = \qty{4.0}{ms}$.

Ước lượng: vận tốc thay đổi 70 m/s, và khoảng 0,06 kg nhân 70 m/s là cỡ 4 kg m/s. Trong 4 ms, điều đó cần lực trung bình khoảng 1000 N.

*Các động lượng.* Theo @eq:imp-momentum,
$$ p_\text{initial} = m v_\text{initial} = \qty{0.057}{kg} \times (\qty{-30}{m/s}) = \qty{-1.71}{kg m/s} , $$
$$ p_\text{final} = m v_\text{final} = \qty{0.057}{kg} \times \qty{40}{m/s} = \qty{2.28}{kg m/s} . $$

*Độ biến thiên.*
$$ \Delta p = p_\text{final} - p_\text{initial} = \qty{2.28}{kg m/s} - (\qty{-1.71}{kg m/s}) = \qty{3.99}{kg m/s} . $$
Ở đây dấu của $p_\text{initial}$ rất quan trọng. Quả bóng quay ngược lại, nên độ biến thiên là tổng của hai độ lớn, chứ không phải hiệu.

*Lực trung bình.* Theo @eq:imp-impulse và @eq:imp-theorem,
$$ F_\text{avg} = \frac{\Delta p}{\Delta t} = \frac{\qty{3.99}{kg m/s}}{\qty{0.0040}{s}} = \qty{1.0}{kN} . $$
Lực dương, nên vợt đẩy quả bóng theo chiều quả bóng bay đi.

Đơn vị: $(\mathrm{kg\,m/s}) / \mathrm{s} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Kiểm tra: trọng lượng của quả bóng khoảng \qty{0.56}{N}, chưa tới một phần nghìn lực đẩy của vợt. Vậy lực đẩy gần như là toàn bộ hợp lực. Nếu quả bóng dừng lại trên lưới vợt, độ biến thiên chỉ là \qty{1.71}{kg m/s}.
:::

::: figure fig:imp-racket {fig=s15-06-racket width=1}
Quả bóng của @ex:imp-racket trước, trong và sau thời gian nằm trên lưới vợt, với chiều dương hướng sang phải. Hãy so sánh các mũi tên động lượng. Quả bóng quay ngược lại, nên độ biến thiên động lượng $\Delta p$, vẽ cùng tỉ lệ ở dưới hình (c), dài hơn cả hai mũi tên kia.
:::

## Diện tích dưới đồ thị lực theo thời gian

Lực của cây vợt hay của bàn chân không đều: lực tăng từ không lên tới đỉnh rồi giảm về không. @fig:imp-area vẽ một lực như thế theo thời gian, tức đồ thị lực theo thời gian. Với lực không đổi trong thời gian $\Delta t$, đồ thị là một hình chữ nhật, và diện tích hình chữ nhật là xung lượng $F \Delta t$. Hãy chia lực thay đổi thành những dải thời gian mỏng, trong mỗi dải lực gần như không đổi. Diện tích của mỗi dải là xung lượng trong khoảng thời gian ngắn của dải đó. Các dải cộng lại thành toàn bộ diện tích. Vậy xung lượng của lực là diện tích dưới đồ thị lực theo thời gian [@urone2022, Section 8.2]. Cũng quy tắc này đã cho độ dịch chuyển từ diện tích dưới đồ thị vận tốc theo thời gian, @sec:acc-area. Quy tắc đó còn cho công từ diện tích dưới đồ thị lực theo quãng đường, @sec:wrk-graphs.

Khi đó lực trung bình là chiều cao của hình chữ nhật có cùng đáy và cùng diện tích, $F_\text{avg} = J / \Delta t$.

::: example ex:imp-kick (Cú sút đọc từ đồ thị)
Quả bóng đá \qty{0.43}{kg} nằm yên. Cú sút đẩy quả bóng bằng một lực tăng theo đường thẳng lên \qty{2000}{N}, @fig:imp-area. Sau đó lực giảm về không theo cùng cách, \qty{8.0}{ms} sau lúc bắt đầu. Đây là các giá trị điển hình, không phải số đo. Bỏ qua các lực khác trong lúc sút. Tìm xung lượng, lực trung bình và tốc độ của quả bóng sau cú sút.

Dữ kiện: $m = \qty{0.43}{kg}$; $\Delta t = \qty{8.0}{ms}$; đỉnh \qty{2000}{N}.

Ước lượng: lực trung bình khoảng 1000 N, trong khoảng 0,01 s. Như vậy xung lượng cỡ 10 N s, và tốc độ khoảng 10 N s chia cho 0,4 kg, cỡ 25 m/s.

*Xung lượng.* Đồ thị là tam giác có đáy \qty{8.0}{ms} và chiều cao \qty{2000}{N}:
$$ J = \frac12 \times \qty{0.0080}{s} \times \qty{2000}{N} = \qty{8.0}{N s} . $$

*Lực trung bình.*
$$ F_\text{avg} = \frac{J}{\Delta t} = \frac{\qty{8.0}{N s}}{\qty{0.0080}{s}} = \qty{1000}{N} , $$
bằng một nửa giá trị đỉnh.

*Tốc độ.* Quả bóng xuất phát từ trạng thái đứng yên, nên $p_\text{initial} = 0$ và $\Delta p = m v_\text{final}$. Theo @eq:imp-theorem,
$$ v_\text{final} = \frac{J}{m} = \frac{\qty{8.0}{N s}}{\qty{0.43}{kg}} = \qty{18.6}{m/s} \approx \qty{19}{m/s} . $$

Đơn vị: $\mathrm{N\,s} / \mathrm{kg} = (\mathrm{kg\,m/s}) / \mathrm{kg} = \mathrm{m/s}$.

Kiểm tra: với tam giác, lực trung bình bằng một nửa giá trị đỉnh, như hình chữ nhật nét đứt ở @fig:imp-area cho thấy. Với cùng đỉnh mà thời gian gấp đôi, xung lượng và tốc độ đều gấp đôi.
:::

::: figure fig:imp-area {fig=s15-06-area width=0.8}
Lực của cú sút ở @ex:imp-kick theo thời gian. Tam giác tô màu là xung lượng, còn hình chữ nhật nét đứt ở mức lực trung bình có cùng đáy và cùng diện tích.
:::

## Nảy lại và dừng lại

Ném một cục đất sét vào tường, nó dính lại và dừng. Ném một quả bóng cao su, nó nảy lại. Vật nào nhận xung lượng lớn hơn từ bức tường? Trước hết, bức tường phải làm mỗi vật dừng lại. Muốn đẩy quả bóng cao su trở ra, tường còn phải cho nó thêm một động lượng theo chiều ngược lại. Vậy khi nảy lại, độ biến thiên động lượng lớn hơn khi dừng lại, và xung lượng cũng lớn hơn, @fig:imp-bounce.

::: example ex:imp-bounce (Dừng lại và nảy lại)
Quả bóng \qty{0.50}{kg} đập vào tường với tốc độ \qty{6.0}{m/s}. Lần thứ nhất nó dừng lại, lần thứ hai nó nảy lại với tốc độ \qty{4.0}{m/s}. Chiều dương hướng ra xa tường. Tìm độ biến thiên động lượng của quả bóng trong mỗi lần, từ đó suy ra xung lượng của tường.

Dữ kiện: $m = \qty{0.50}{kg}$; $v_\text{initial} = \qty{-6.0}{m/s}$; $v_\text{final} = 0$ khi dừng lại, và $v_\text{final} = \qty{4.0}{m/s}$ khi nảy lại.

Ước lượng: khi dừng lại, quả bóng mất 0,5 kg nhân 6 m/s, cỡ 3 kg m/s. Khi nảy lại, quả bóng còn nhận thêm 0,5 kg nhân 4 m/s, nên tổng cộng khoảng 5 kg m/s.

*Dừng lại.* Với $v_\text{final} = 0$, theo @eq:imp-theorem,
$$ J = m (v_\text{final} - v_\text{initial}) = \qty{0.50}{kg} \times \qty{6.0}{m/s} = \qty{3.0}{kg m/s} . $$

*Nảy lại.* Với $v_\text{final} = \qty{4.0}{m/s}$,
$$ J = m (v_\text{final} - v_\text{initial}) = \qty{0.50}{kg} \times \qty{10.0}{m/s} = \qty{5.0}{kg m/s} . $$
Cả hai xung lượng đều dương: tường đẩy quả bóng ra xa tường.

Đơn vị: kg nhân m/s cho kg m/s, cũng chính là N s.

Kiểm tra: quả bóng bật ra với nguyên tốc độ \qty{6.0}{m/s} sẽ nhận \qty{6.0}{kg m/s}, gấp đôi xung lượng khi dừng lại. Quả bóng bật ra với tốc độ gần bằng không sẽ nhận xung lượng gần bằng khi dừng lại. Quả bóng thật nằm giữa hai giới hạn đó.
:::

::: figure fig:imp-bounce {fig=s15-06-bounce width=0.9 interactive=imp-bounce}
Quả bóng của @ex:imp-bounce: (a) dừng lại ở tường; (b) nảy lại. Hãy so sánh độ biến thiên động lượng ở hàng dưới cùng của mỗi hình: khi nảy lại, mũi tên dài hơn.
:::

Nếu hai lần va chạm kéo dài như nhau, quả bóng nảy lại chịu lực trung bình lớn hơn. Trong hình động của @fig:imp-bounce, bạn đặt tốc độ nảy lại, và độ biến thiên động lượng cùng xung lượng thay đổi theo. Tập B1, Chương 3, quay lại với những cú nảy và cây vợt. Tập M1 Cơ học, Chương 5, trình bày xung lượng ở trình độ đại học.

@eq:imp-impulse cũng dùng được theo chiều ngược lại. Với độ biến thiên động lượng cho trước, xung lượng là cố định. Khi đó thời gian dài hơn cho lực trung bình nhỏ hơn, $F_\text{avg} = \Delta p / \Delta t$. @sec:imp-crashes dùng ý này cho vùng biến dạng và túi khí.

::: check chk:imp-impulse
1. Lực \qty{50}{N} đẩy xe đẩy trong \qty{0.20}{s}. Tìm xung lượng của lực.
2. Chứng tỏ rằng niutơn giây và kilôgam mét trên giây là cùng một đơn vị.
3. Lực tăng theo đường thẳng từ không lên \qty{600}{N} rồi giảm về không theo cùng cách, tổng cộng trong \qty{0.010}{s}. Tìm xung lượng và lực trung bình.
4. Quả bóng \qty{0.20}{kg} đập vào tường với tốc độ \qty{10}{m/s} và nảy lại với tốc độ \qty{10}{m/s}. Tìm độ lớn của độ biến thiên động lượng. Nếu quả bóng dừng lại thì độ lớn đó bằng bao nhiêu?
5. Cùng độ biến thiên động lượng \qty{3.0}{kg m/s} xảy ra một lần trong \qty{0.010}{s} và một lần trong \qty{0.10}{s}. Tìm lực trung bình mỗi lần.
:::
