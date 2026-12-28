---
title: Định luật 2 Newton cho chuyển động quay
source: content/S15-energy-momentum-and-rotation/11-rolling-and-inertia/03-moi-second-law.md
source_hash: "ae783f0a"
translator: agent
reviewed_by: ""
---

Quấn một sợi dây quanh bánh xe, treo một vật nhỏ vào đầu dây rồi thả tay. Vật rơi xuống, nhưng chậm hơn nhiều so với hòn đá được thả rơi. Cùng lúc đó, bánh xe quay ngày càng nhanh. Vật rơi chậm hơn bao nhiêu? Câu trả lời cần một định luật nối mômen lực tổng với gia tốc góc mà nó gây ra.

## Mômen lực và gia tốc góc

@sec:moi-mass-and-place đã đẩy một vật nhỏ gắn trên thanh nhẹ và tìm được $\alpha = \tau/(m r^2)$. Bánh xe thật gồm nhiều mẩu nhỏ ở nhiều khoảng cách khác nhau tới trục quay. Mỗi mẩu tuân theo cùng lập luận đó, và mọi mẩu có chung một gia tốc góc, như ở @sec:rot-angular-acceleration. Các mẩu còn đẩy và kéo lẫn nhau. Theo định luật 3 Newton (@sec:trd-systems), các nội lực này đi thành từng cặp cùng độ lớn, ngược chiều và cùng giá. Vì vậy mômen của chúng triệt tiêu nhau. Chỉ còn lại mômen của các ngoại lực. Cộng tất cả các mẩu lại, tổng các $m r^2$ của chúng chính là mômen quán tính ở @eq:moi-sum. Vậy mômen lực tổng tác dụng lên vật và gia tốc góc của vật liên hệ với nhau bởi
$$ \tau_\text{net} = I\alpha . $$ {#eq:moi-second-law}

Đây là **định luật 2 Newton cho chuyển động quay** [@urone2022, Section 10.3; @ling2016, Section 10.7]. Mômen lực tổng $\tau_\text{net}$ là tổng mômen của mọi ngoại lực, như ở @sec:trq-balance, với mômen ngược chiều kim đồng hồ mang dấu dương. Định luật đúng cho vật rắn quay quanh một trục cố định, khi $I$ và các mômen lực được tính đối với cùng trục đó. Mômen lực tổng \qty{0.30}{N m} tác dụng lên bánh xe có $I = \qty{0.060}{kg m^2}$ gây ra $\alpha = \qty{5.0}{rad/s^2}$.

Hãy so sánh với định luật của Tập S14 cho chuyển động thẳng, @eq:snd-second-law, $F_\text{net} = m a$, ở @sec:snd-law. Hợp lực gây ra gia tốc, còn khối lượng cho biết vật khó tăng tốc tới mức nào. Tương tự, mômen lực tổng gây ra gia tốc góc. Mômen quán tính cho biết vật khó quay nhanh dần tới mức nào, @tbl:moi-twins. Với vật có mômen quán tính gấp đôi, cùng một mômen lực chỉ gây ra gia tốc góc bằng một nửa. Khi mômen lực tổng bằng không, $\alpha = 0$, và vật giữ nguyên vận tốc góc. Vật đang đứng yên thì tiếp tục đứng yên, đó là điều kiện cân bằng ở @eq:trq-torque-balance.

| chuyển động trên một đường thẳng | chuyển động quay quanh một trục cố định |
| --- | --- |
| lực $F$, tính bằng N | mômen lực $\tau$, tính bằng N m |
| khối lượng $m$, tính bằng kg | mômen quán tính $I$, tính bằng kg m² |
| gia tốc $a$, tính bằng m/s² | gia tốc góc $\alpha$, tính bằng rad/s² |
| $F_\text{net} = m a$ | $\tau_\text{net} = I\alpha$ |

: Định luật 2 Newton cho chuyển động thẳng và định luật tương ứng cho chuyển động quay. Hãy so sánh với @tbl:rot-twins. {#tbl:moi-twins}

## Bánh xe và vật treo

Xét bánh xe là một đĩa đặc khối lượng $M$, bán kính $R$, quay quanh một trục cố định không ma sát. Một sợi dây nhẹ quấn quanh vành bánh xe, và một vật khối lượng $m$ treo ở đầu tự do của dây, @fig:moi-pulley. Máy Atwood ở @sec:nla-atwood có ròng rọc nhẹ, không cần mômen lực để quay. Bánh xe này có khối lượng, nên dây phải làm nó quay nhanh dần. Hãy xét riêng từng vật, mỗi vật với giản đồ lực của nó, rồi liên hệ hai vật qua sợi dây.

Vật treo chịu hai lực: trọng lượng $m g$ hướng xuống và lực căng $F_T$ của dây hướng lên, như ở @sec:spr-tension. Vật nhanh dần theo chiều đi xuống, nên chọn chiều dương hướng xuống. Theo @eq:snd-second-law,
$$ m g - F_T = m a . $$

Sợi dây tác dụng gì lên bánh xe? Bánh xe chịu ba lực. Lực căng $F_T$ kéo xuống tại vành. Trọng lượng $M g$ của bánh xe hướng xuống tại tâm, và trục đẩy lên tại tâm với lực $F_A$. Trọng lượng và lực đẩy của trục tác dụng tại trục quay, nên mômen của chúng bằng không. Dây rời vành theo phương tiếp tuyến, nên lực căng có cánh tay đòn $R$, theo @eq:trq-torque. Theo @eq:moi-second-law,
$$ F_T R = I\alpha . $$

Dây không trượt và không giãn. Vậy vật treo đi được quãng đường bằng quãng đường của một điểm trên vành. Gia tốc của vật là gia tốc tiếp tuyến của vành, $a = \alpha R$, theo @eq:rot-tangential. Thay $\alpha = a/R$ vào phương trình của bánh xe, ta được $F_T = (I/R^2)\,a$. Cộng phương trình này với phương trình của vật treo, ta được $m g = (m + I/R^2)\,a$, nên
$$ a = \frac{m g}{m + I/R^2} . $$ {#eq:moi-pulley}

Đại lượng $I/R^2$ có đơn vị của khối lượng. Nó đóng vai trò một khối lượng thêm mà trọng lượng cũng phải làm tăng tốc, dù chỉ có $m g$ kéo. Ba phép kiểm tra cho thấy kết quả hợp lí. Bánh xe nhẹ, với $I \to 0$, cho $a = g$, như khi rơi tự do. Khi $I$ tăng không giới hạn, $a \to 0$, và vật hầu như không chuyển động. Còn $F_T = m g - m a$ nhỏ hơn $m g$ khi vật nhanh dần. Hợp lực tác dụng lên vật treo hướng xuống.

::: figure fig:moi-pulley {fig=s15-11-pulley width=0.9 interactive=moi-pulley}
Vật 0,20 kg treo ở đầu sợi dây quấn quanh một đĩa đặc 1,0 kg, bán kính 0,10 m. (a) Vật nhanh dần theo chiều đi xuống, và bánh xe quay nhanh dần. (b) Các lực lên vật treo, theo tỉ lệ. (c) Các lực lên bánh xe, không theo tỉ lệ: lực căng tại vành, trọng lượng và lực đẩy của trục tại tâm.
:::

::: example ex:moi-pulley (Vật treo trên bánh xe rơi xuống)
Một vật \qty{0.20}{kg} treo ở đầu sợi dây nhẹ quấn quanh một đĩa đặc \qty{1.0}{kg}, bán kính \qty{0.10}{m}. Đĩa quay quanh một trục cố định không ma sát, @fig:moi-pulley. Tìm gia tốc của vật, lực căng của dây và gia tốc góc của bánh xe.

Dữ kiện: $m = \qty{0.20}{kg}$; $M = \qty{1.0}{kg}$; $R = \qty{0.10}{m}$; đĩa đặc có $I = \frac{1}{2} M R^2$, theo @tbl:moi-shapes.

Ước lượng: $I/R^2$ bằng một nửa $M$, khoảng \qty{0.5}{kg}. Vậy $a$ bằng $g$ nhân $0{,}2/0{,}7$, khoảng một phần ba của 10, tức \qty{3}{m/s^2}.

*Bánh xe.* Mômen quán tính và khối lượng thêm là
$$ I = \frac{1}{2} M R^2 = \frac{1}{2} \times \qty{1.0}{kg} \times (\qty{0.10}{m})^2 = \qty{0.0050}{kg m^2} , \qquad \frac{I}{R^2} = \qty{0.50}{kg} . $$

*Gia tốc.* Theo @eq:moi-pulley,
$$ a = \frac{m g}{m + I/R^2} = \frac{\qty{0.20}{kg} \times \qty{9.81}{m/s^2}}{\qty{0.20}{kg} + \qty{0.50}{kg}} = \qty{2.803}{m/s^2} , $$
hay \qty{2.80}{m/s^2} với ba chữ số có nghĩa.

*Lực căng.* Từ phương trình của vật treo,
$$ F_T = m (g - a) = \qty{0.20}{kg} \times (\qty{9.81}{m/s^2} - \qty{2.803}{m/s^2}) = \qty{1.40}{N} . $$

*Gia tốc góc.* Theo @eq:rot-tangential,
$$ \alpha = \frac{a}{R} = \frac{\qty{2.803}{m/s^2}}{\qty{0.10}{m}} = \qty{28}{rad/s^2} . $$

Đơn vị: $\mathrm{kg} \times (\mathrm{m/s^2})/\mathrm{kg} = \mathrm{m/s^2}$; $\mathrm{kg} \times \mathrm{m/s^2} = \mathrm{N}$; $(\mathrm{m/s^2})/\mathrm{m} = \mathrm{rad/s^2}$, vì radian là tỉ số của hai độ dài.

Kiểm tra: phương trình của bánh xe cũng cho $F_T = (I/R^2)\,a = \qty{0.50}{kg} \times \qty{2.803}{m/s^2} = \qty{1.40}{N}$. Lực căng nhỏ hơn trọng lượng của vật, $m g = \qty{1.96}{N}$, nên vật nhanh dần theo chiều đi xuống. Với bánh xe nhẹ, vật sẽ rơi với gia tốc \qty{9.81}{m/s^2}.
:::

Bản thân bánh xe không chuyển động tịnh tiến, nên các lực tác dụng lên nó có tổng bằng không. Lực đẩy của trục là $F_A = M g + F_T = \qty{9.81}{N} + \qty{1.40}{N} = \qty{11.2}{N}$, @fig:moi-pulley (c). Lực này lớn hơn trọng lượng của bánh xe, vì trục còn phải giữ cả sợi dây.

@fig:moi-pulley-a cho thấy gia tốc giảm thế nào khi khối lượng thêm $I/R^2$ tăng, với cùng một vật treo. Bánh xe có $I/R^2 = \qty{0.20}{kg}$, bằng khối lượng vật treo, làm gia tốc chỉ còn một nửa gia tốc rơi tự do. Trong hình động của @fig:moi-pulley, bạn có thể đặt mômen quán tính của bánh xe và quan sát gia tốc thay đổi.

::: figure fig:moi-pulley-a {fig=s15-11-pulley-a width=0.6}
Gia tốc của vật treo 0,20 kg theo khối lượng thêm $I/R^2$ của bánh xe. Đường nét đứt là $g$, ứng với bánh xe nhẹ. Chấm đánh dấu đĩa ở ví dụ, tại 0,50 kg và 2,80 m/s².
:::

Định luật $\tau_\text{net} = I\alpha$ cho gia tốc góc của mọi vật rắn quay quanh một trục cố định, khi đã biết mômen quán tính của vật. Bánh xe lăn trên mặt đất không có trục cố định, và @sec:moi-rolling xét nó bằng năng lượng. Chương 12 dựa trên cùng mômen quán tính này, cho mômen động lượng $L = I\omega$ của vật quay.

::: check chk:moi-second-law
1. Mômen lực tổng \qty{0.60}{N m} tác dụng lên bánh xe có $I = \qty{0.040}{kg m^2}$. Tìm gia tốc góc của bánh xe.
2. Cũng mômen lực đó tác dụng lên bánh xe có mômen quán tính gấp đôi. Tìm gia tốc góc của bánh xe này.
3. Đá mài là một đĩa đặc \qty{2.0}{kg}, bán kính \qty{0.10}{m}. Ma sát ở trục gây ra mômen lực \qty{0.050}{N m} cản chuyển động quay của đá. Tìm $I$ và gia tốc góc.
4. Giải thích trong một câu vì sao lực căng của dây nhỏ hơn $m g$ khi vật ở @ex:moi-pulley rơi xuống.
5. Thay đĩa ở @ex:moi-pulley bằng một vòng có cùng khối lượng và bán kính. Tìm gia tốc mới của vật treo. Gia tốc này lớn hơn hay nhỏ hơn?
:::
