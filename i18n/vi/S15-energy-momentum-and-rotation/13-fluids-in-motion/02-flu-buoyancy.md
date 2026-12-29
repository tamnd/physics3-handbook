---
title: Lực đẩy Archimedes
source: content/S15-energy-momentum-and-rotation/13-fluids-in-motion/02-flu-buoyancy.md
source_hash: "0bc49f43"
translator: agent
reviewed_by: ""
---

Nâng một người bạn lên trong bể bơi, bạn thấy bạn ấy nhẹ hơn nhiều so với khi ở trên cạn. Hòn đá cầm dưới nước cũng có vẻ nhẹ hơn trong tay bạn. Quả bóng bị ấn xuống dưới mặt nước sẽ bật lên khi bạn buông tay. Nước đẩy lên mọi vật ở trong nó. Lực đẩy này từ đâu ra?

## Lực đẩy từ bên dưới

Giữ một khối hộp dưới nước, @fig:flu-block. Mặt trên của khối, có diện tích $A$, ở độ sâu $h_1$ dưới mặt thoáng. Mặt dưới, có cùng diện tích, ở độ sâu $h_2$. Mặt dưới sâu hơn, nên theo @eq:flu-depth áp suất ở đó lớn hơn. Nước đẩy xuống mặt trên với lực $p_1 A$ và đẩy lên mặt dưới với lực $p_2 A$. Ở các mặt bên, lực đẩy từ bên trái và từ bên phải bằng nhau ở mỗi độ sâu, nên chúng triệt tiêu nhau.

::: figure fig:flu-block {fig=s15-13-block width=0.45}
Khối hộp dưới nước, có mặt trên ở độ sâu $h_1$ và mặt dưới ở độ sâu $h_2$. Hãy nhìn xem lực đẩy nào lớn hơn, lực lên mặt trên hay lực lên mặt dưới, và các lực đẩy ở hai bên.
:::

Do đó hợp lực mà nước tác dụng lên khối hướng lên, và có độ lớn
$$ F_B = p_2 A - p_1 A = (p_0 + \rho g h_2) A - (p_0 + \rho g h_1) A = \rho g (h_2 - h_1) A . $$
Áp suất không khí $p_0$ cộng vào cả hai mặt, nên nó bị triệt tiêu. Tích $(h_2 - h_1) A$ là thể tích $V$ của khối hộp. Hợp lực hướng lên này mà chất lưu tác dụng lên vật ở trong nó gọi là **lực đẩy Archimedes** [@urone2022, Section 11.7]:
$$ F_B = \rho V g . $$ {#eq:flu-buoyancy}
Ở đây $\rho$ là khối lượng riêng của chất lưu, không phải của vật, còn $V$ là thể tích phần vật ở dưới mặt thoáng.

Tích $\rho V$ là khối lượng của phần nước bị vật chiếm chỗ, nên $\rho V g$ là trọng lượng của phần nước đó. Lập luận này có cần vật phải là khối hộp không? Hãy hình dung lấy vật ra và lấp chỗ của nó bằng nước có cùng hình dạng. Phần nước đó sẽ đứng yên, nên nước xung quanh phải đẩy nó lên với lực bằng trọng lượng của nó [@ling2016, Section 14.4]. Nước xung quanh đẩy theo đúng cách đó lên bất kì vật nào chiếm cùng chỗ ấy. Từ đó ta có **định luật Archimedes**: lực đẩy Archimedes lên một vật bằng trọng lượng của phần chất lưu bị vật chiếm chỗ [@urone2022, Section 11.7]. Chính Archimedes đã viết rằng vật rắn nặng hơn chất lưu, khi ở trong chất lưu, sẽ nhẹ đi đúng bằng trọng lượng của phần chất lưu bị chiếm chỗ [@heath1897, On Floating Bodies I, Proposition 7].

## Nổi và chìm

Xét một vật trong nước đứng yên, khi không có gì khác giữ nó. Có hai lực tác dụng lên vật: trọng lượng $F_g$ hướng xuống và lực đẩy Archimedes $F_B$ hướng lên. Giả sử vật ngập hoàn toàn dưới mặt thoáng. Nếu $F_B$ nhỏ hơn $F_g$, vật chìm xuống, còn nếu $F_B$ lớn hơn, vật nổi lên mặt thoáng. Ở đó vật nổi với một phần thể tích nhô lên khỏi mặt nước. Vật dừng lại ở vị trí mà phần nước bị nó chiếm chỗ nặng đúng bằng chính vật [@heath1897, On Floating Bodies I, Proposition 5]. Như vậy vật nổi chiếm chỗ một lượng nước có trọng lượng bằng trọng lượng của vật.

Khối lượng riêng cho ta cùng kết luận đó. Vật có thể tích $V$ và khối lượng riêng $\rho_\text{body}$ có trọng lượng $\rho_\text{body} V g$. Khi ngập hoàn toàn dưới mặt thoáng, vật chịu lực $F_B = \rho V g$. Cả hai lực đều chứa $V g$, nên chỉ hai khối lượng riêng quyết định. Vật chìm khi khối lượng riêng của nó lớn hơn của chất lưu, và nổi khi khối lượng riêng của nó nhỏ hơn [@urone2022, Section 11.7]. Vì vậy khúc gỗ lớn thì nổi, còn đồng xu nhỏ lại chìm: điều quyết định là khối lượng riêng, không phải trọng lượng.

Làm sao tàu bằng thép lại nổi được? Thép có khối lượng riêng gấp khoảng 8 lần của nước, nên khối thép thì chìm, @fig:flu-ship [@urone2022, Section 11.2]. Đem lượng thép đó làm thành một thân tàu mỏng, và thân tàu chứa một thể tích không khí lớn. Khi đó khối lượng riêng trung bình của thép cùng không khí bên trong nhỏ hơn của nước. Thân tàu chỉ chìm xuống cho tới khi chiếm chỗ một lượng nước nặng bằng chính nó, và nổi ở đó. Nếu nước tràn vào thân tàu, khối lượng riêng trung bình lại tăng lên, và tàu chìm.

::: figure fig:flu-ship {fig=s15-13-ship width=0.8}
(a) Khối thép trong nước. (b) Cũng lượng thép đó làm thành thân tàu, với không khí bên trong. Hãy nhìn độ dài của hai lực tác dụng lên mỗi vật.
:::

## Cân vật dưới nước

::: example ex:flu-buoyancy (Hòn đá treo vào lực kế)
Hòn đá \qty{1.5}{kg}, thể tích \qty{0.50}{L}, được treo bằng sợi dây vào một lực kế, @fig:flu-scale. Tìm số chỉ của lực kế khi hòn đá ở trong không khí, và khi hòn đá treo ngập hoàn toàn trong nước ngọt.

Dữ kiện: $m = \qty{1.5}{kg}$; $V = \qty{0.50}{L} = \qty{5.0e-4}{m^3}$; $\rho = \qty{1000}{kg/m^3}$, khối lượng riêng của nước; $g = \const{g}$.

Ước lượng: nửa lít nước có khối lượng \qty{0.5}{kg}, nên $F_B$ vào khoảng \qty{5}{N}. Trọng lượng vào khoảng \qty{15}{N}, nên số chỉ dưới nước vào khoảng \qty{10}{N}.

*Trong không khí.* Lực kế đỡ toàn bộ trọng lượng. Theo @eq:wgt-weight,
$$ F_g = \qty{1.5}{kg} \times \const{g} = \qty{14.715}{N} \approx \qty{14.7}{N} . $$

*Lực đẩy Archimedes.* Theo @eq:flu-buoyancy,
$$ F_B = \qty{1000}{kg/m^3} \times \qty{5.0e-4}{m^3} \times \const{g} = \qty{4.905}{N} \approx \qty{4.9}{N} . $$

*Dưới nước.* Hòn đá đứng yên, nên lực kéo của sợi dây cùng với $F_B$ cân bằng với $F_g$ (@sec:inr-equilibrium). Lực kế chỉ
$$ F_g - F_B = \qty{14.7}{N} - \qty{4.9}{N} = \qty{9.8}{N} . $$

Đơn vị: $\mathrm{kg/m^3} \times \mathrm{m^3} \times \mathrm{m/s^2} = \mathrm{kg\,m/s^2} = \mathrm{N}$.

Kiểm tra: hòn đá không có thể tích thì không chịu lực đẩy Archimedes, và khi ở dưới nước lực kế cũng chỉ \qty{14.7}{N}. Vật có cùng thể tích này và có khối lượng riêng bằng của nước, tức nặng \qty{0.50}{kg}, sẽ làm lực kế chỉ số 0: vật lơ lửng trong nước mà không cần đỡ.
:::

::: figure fig:flu-scale {fig=s15-13-scale width=0.7 interactive=flu-buoyancy}
Hòn đá của @ex:flu-buoyancy treo vào lực kế, trong không khí và khi ngập hoàn toàn dưới nước. Hãy nhìn số chỉ giảm đi bao nhiêu, và lực đẩy Archimedes bù vào phần chênh lệch đó.
:::

Hai số chỉ này cũng cho biết khối lượng riêng của hòn đá. Trong không khí, lực kế chỉ trọng lượng, $F_g = \rho_\text{body} V g$. Độ giảm số chỉ là $F_B = \rho V g$, với $\rho$ là khối lượng riêng của nước. Chia số này cho số kia, $V g$ bị triệt tiêu:
$$ \frac{\rho_\text{body}}{\rho} = \frac{F_g}{F_B} . $$
Vậy hòn đá có khối lượng riêng bao nhiêu? Khối lượng riêng của nó là $\qty{1000}{kg/m^3} \times \qty{14.7}{N} / \qty{4.9}{N} = \qty{3000}{kg/m^3}$, gấp 3 lần của nước, đúng như $m/V = \qty{1.5}{kg} / \qty{5.0e-4}{m^3}$ cũng cho. Cách này không cần đo thể tích, nên dùng được cho vật có hình dạng bất kì [@ling2016, Section 14.4]. Nhà văn La Mã Vitruvius, sống sau Archimedes hai thế kỉ, kể một câu chuyện, trong đó Archimedes kiểm tra một chiếc vương miện bằng vàng. Heath cho rằng Archimedes đã dùng một phép cân trong nước kiểu này [@heath1897, On Floating Bodies I, note after Proposition 7].

::: check chk:flu-buoyancy
1. Một chai kín \qty{2.0}{L} được giữ ngập hoàn toàn trong nước ngọt. Tìm lực đẩy Archimedes tác dụng lên chai.
2. Khối gỗ có khối lượng riêng \qty{600}{kg/m^3} nổi trong nước ngọt. Bao nhiêu phần thể tích của khối gỗ nằm dưới mặt thoáng?
3. Một miếng kim loại làm lực kế chỉ \qty{2.70}{N} trong không khí và \qty{1.70}{N} khi ngập hoàn toàn trong nước ngọt. Tìm lực đẩy Archimedes tác dụng lên miếng kim loại và khối lượng riêng của nó.
4. Khúc gỗ lớn thì nổi, nhưng đồng xu nhỏ lại chìm. Một người bạn nói rằng vật nặng thì chìm. Hãy giải thích điều gì thực sự quyết định.
5. Hòn đá treo vào lực kế, ngập hoàn toàn dưới nước. Bạn hạ hòn đá xuống sâu hơn, vẫn chưa chạm đáy. Số chỉ của lực kế có thay đổi không? Nêu lí do.
:::
