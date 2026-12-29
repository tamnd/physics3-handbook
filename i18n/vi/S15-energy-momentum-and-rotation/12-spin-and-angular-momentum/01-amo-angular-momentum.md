---
title: Mômen động lượng
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/01-amo-angular-momentum.md
source_hash: "4c2c4d76"
translator: agent
reviewed_by: ""
---

Lật ngược một chiếc xe đạp, lấy tay quay bánh trước rồi buông ra. Bánh xe quay rất lâu, và sau mỗi vòng chỉ chậm đi một chút. Muốn dừng bánh xe nhanh, bạn phải ấn tay thật chặt lên lốp. Một bánh xe đồ chơi nhỏ quay nhanh như vậy thì dừng lại chỉ với một cái chạm nhẹ của ngón tay. Hai bánh xe có cùng vận tốc góc, nên vận tốc góc chưa nói lên hết mọi điều. Đại lượng nào đo lượng chuyển động quay của một vật?

## Động lượng của chuyển động quay

Ở Chương 6, động lượng $p = m v$ của một vật, @eq:imp-momentum, cho biết chuyển động của vật khó dừng tới mức nào. Khối lượng lớn hoặc tốc độ lớn cho động lượng lớn. Chuyển động quay cũng có hai phần như vậy. Mômen quán tính $I$ cho biết khó làm cho vật quay nhanh lên hay chậm lại tới mức nào, còn vận tốc góc $\omega$ cho biết vật quay nhanh tới mức nào. Tích của chúng là **mômen động lượng** của vật quay quanh một trục cố định [@urone2022, Section 10.5]:
$$ L = I\omega . $$ {#eq:amo-l}
Mỗi thừa số thay cho một thừa số trong $p = m v$: $I$ thay cho $m$, còn $\omega$ thay cho $v$.

Vận tốc góc tính bằng rad/s, với góc tính bằng radian (math3:S19, Chương 6). Mômen quán tính tính bằng $\mathrm{kg\,m^2}$ nhân với vận tốc góc tính bằng rad/s cho $\mathrm{kg\,m^2/s}$, đơn vị của mômen động lượng. Radian chỉ là một con số, nên nó không hiện ra trong đơn vị. Bánh xe đạp có phần lớn khối lượng ở xa trục, trên vành, nên $I$ của nó lớn. Với cùng $\omega$ như bánh xe đồ chơi, nó có $L$ lớn hơn nhiều, và khó dừng hơn.

Mômen động lượng có dấu, như vận tốc góc. Hãy chọn phía mà từ đó bạn nhìn dọc theo trục quay, và nói rõ phía đó. Nhìn từ phía đó, chuyển động quay ngược chiều kim đồng hồ có $L$ dương, còn quay cùng chiều kim đồng hồ có $L$ âm. Giống như mômen quán tính, mômen động lượng thuộc về một vật cùng với một trục. Vật có cần quay thì mới có mômen động lượng không?

## Một vật nhỏ

Xét một vật nhỏ khối lượng $m$ chuyển động trên đường tròn bán kính $r$ quanh một trục, @fig:amo-point(a). Mômen quán tính của vật là $I = m r^2$, @eq:moi-point, còn tốc độ của vật là $v = \omega r$, @eq:rot-speed. Khi đó mômen động lượng của vật là
$$ L = I\omega = m r^2 \omega = m (\omega r) r = m v r . $$
Đây là động lượng $m v$ của vật nhân với khoảng cách $r$ từ vật tới trục. Vận tốc hướng dọc theo đường tròn, vuông góc với bán kính.

Một vật nhỏ có mômen động lượng đối với một trục ngay cả khi nó không chuyển động trên đường tròn. Ở @fig:amo-point(b), một đĩa khúc côn cầu trượt thẳng trên mặt băng nhẵn và đi ngang qua điểm $O$. Lấy trục đi qua $O$, vuông góc với mặt băng. Khoảng cách từ trục tới đường thẳng mà vật đi theo là $r_\perp$, đo vuông góc với đường thẳng đó. Đó là cánh tay đòn ở Chương 9, @eq:trq-torque, ở đây dùng cho động lượng thay cho lực. Mômen động lượng của một vật nhỏ đối với trục là
$$ L = m v r_\perp . $$ {#eq:amo-point}
Trên đường tròn, vận tốc vuông góc với bán kính, nên $r_\perp = r$, và @eq:amo-point lại cho $m v r$.

::: figure fig:amo-point {fig=s15-12-point width=0.85}
Một vật nhỏ khối lượng $m$, nhìn từ trên xuống. (a) Trên đường tròn quanh một trục, vận tốc $v$ vuông góc với bán kính $r$. (b) Trên đường thẳng đi ngang qua điểm $O$, cánh tay đòn $r_\perp$ đi từ $O$ và vuông góc với đường thẳng. Hãy nhìn bản sao mờ của vật: $r$ của nó đã thay đổi, nhưng $r_\perp$ thì không.
:::

Nhìn từ trên xuống, đĩa đi vòng qua $O$ ngược chiều kim đồng hồ, nên $L$ của đĩa đối với $O$ dương. Khi đĩa đi tiếp, khoảng cách $r$ từ đĩa tới $O$ thay đổi, nhưng $r_\perp$ giữ nguyên. Không có hợp lực nào tác dụng lên đĩa, nên $m v$ cũng giữ nguyên. Vậy mômen động lượng của đĩa đối với $O$ như nhau tại mọi điểm trên đường thẳng. Đĩa chuyển động thẳng về phía $O$ có $r_\perp = 0$ và không có mômen động lượng đối với $O$. Ở trình độ đại học, Chương 9 của Tập M1 viết mômen động lượng thành vectơ, từ vị trí và động lượng của vật. Dạng đó cho các kết quả của mục này với vật chuyển động theo bất kì hướng nào.

## Mômen lực làm thay đổi mômen động lượng

Ở Chương 6, hợp lực làm thay đổi động lượng của vật: $F_\text{net} = \Delta p/\Delta t$, @eq:imp-newton. Chuyển động quay theo cùng quy tắc đó, với mômen lực tổng thay cho hợp lực [@ling2016, Section 11.2]:
$$ \tau_\text{net} = \frac{\Delta L}{\Delta t} . $$ {#eq:amo-torque}
Ở đây $\Delta L$ là mômen động lượng lúc sau trừ mômen động lượng lúc đầu. Mômen lực tổng ngược chiều kim đồng hồ làm $L$ tăng, còn mômen lực tổng cùng chiều kim đồng hồ làm $L$ giảm. Mômen lực tính bằng N m tác dụng trong một thời gian tính bằng s, và $\mathrm{N\,m\,s} = \mathrm{kg\,m^2/s}$, nên các đơn vị khớp nhau.

Với vật có mômen quán tính không đổi, $\Delta L = I\,\Delta\omega$. Với $\alpha = \Delta\omega/\Delta t$, @eq:rot-alpha, điều này cho
$$ \tau_\text{net} = \frac{I\,\Delta\omega}{\Delta t} = I\alpha , $$
tức là định luật 2 Newton cho chuyển động quay ở Chương 11, @eq:moi-second-law. Tuy vậy, @eq:amo-torque nói được nhiều hơn. Nó còn đúng cho vật thay đổi hình dạng, và do đó thay đổi $I$, trong khi quay. @sec:amo-conservation dùng điều này.

Khi không có mômen lực tổng, $\Delta L = 0$, và $L$ giữ nguyên. Vậy thì vì sao bánh xe đạp vẫn chậm dần? Ma sát ở trục và không khí gây ra một mômen lực nhỏ ngược chiều quay. Mômen lực nhỏ chỉ làm $L$ lớn thay đổi chậm. Bàn tay ấn lên lốp gây ra mômen lực lớn và dừng bánh xe trong thời gian ngắn.

::: example ex:amo-disc (Đĩa đang quay và mômen lực làm nó dừng lại)
Một đĩa đặc quay quanh trục đi qua tâm, @fig:amo-disc. Tìm mômen động lượng của đĩa. Sau đó một cái phanh tác dụng đều làm đĩa dừng lại. Tìm mômen lực tổng tác dụng lên đĩa trong lúc dừng.

Dữ kiện: khối lượng \qty{2.0}{kg}; bán kính \qty{0.15}{m}; vận tốc góc \qty{30}{rad/s}, ngược chiều kim đồng hồ; đĩa dừng lại trong \qty{3.0}{s}.

Ước lượng: $0{,}15^2$ vào khoảng 0,02, nên $I \approx \frac{1}{2} \times 2 \times 0{,}02 = \qty{0.02}{kg m^2}$. Khi đó $L \approx 0{,}02 \times 30 = \qty{0.6}{kg m^2/s}$.

*Mômen động lượng.* Đĩa đặc có $I = \frac{1}{2} m r^2$ đối với trục của nó, @tbl:moi-shapes:
$$ I = \frac{1}{2} \times \qty{2.0}{kg} \times (\qty{0.15}{m})^2 = \qty{0.0225}{kg m^2} . $$
Theo @eq:amo-l,
$$ L = I\omega = \qty{0.0225}{kg m^2} \times \qty{30}{rad/s} = \qty{0.675}{kg m^2/s} , $$
tức khoảng \qty{0.68}{kg m^2/s}.

*Lúc dừng.* Mômen động lượng lúc sau bằng không, nên $\Delta L = 0 - \qty{0.675}{kg m^2/s}$. Theo @eq:amo-torque,
$$ \tau_\text{net} = \frac{\Delta L}{\Delta t} = \frac{-\qty{0.675}{kg m^2/s}}{\qty{3.0}{s}} = -\qty{0.225}{N m} , $$
tức khoảng $-\qty{0.23}{N m}$. Dấu trừ cho biết mômen lực cùng chiều kim đồng hồ, ngược chiều quay.

Đơn vị: $\mathrm{kg\,m^2/s}$ chia cho s cho $\mathrm{kg\,m^2/s^2}$. Một niutơn là $\mathrm{kg\,m/s^2}$, nên đây là N m, đơn vị của mômen lực.

Kiểm tra: theo Chương 11, $\alpha = (0 - \qty{30}{rad/s})/\qty{3.0}{s} = -\qty{10}{rad/s^2}$, và $I\alpha = \qty{0.0225}{kg m^2} \times (-\qty{10}{rad/s^2}) = -\qty{0.225}{N m}$, đúng mômen lực đó. Muốn dừng trong một nửa thời gian thì cần mômen lực gấp đôi. Đĩa đứng yên có $L = 0$ và không cần mômen lực nào để tiếp tục đứng yên.
:::

::: figure fig:amo-disc {fig=s15-12-disc width=0.9}
Đĩa ở @ex:amo-disc. (a) Đĩa quay ngược chiều kim đồng hồ quanh trục của nó. (b) Mômen động lượng của đĩa trong lúc một mômen lực không đổi làm nó dừng lại. Hãy nhìn độ dốc của đường thẳng: đó là mômen lực tổng, như nhau ở mọi thời điểm trong lúc dừng.
:::

::: check chk:amo-angular-momentum
1. Bánh xe có mômen quán tính \qty{0.40}{kg m^2} đối với trục và quay với \qty{5.0}{rad/s}. Tìm mômen động lượng của bánh xe.
2. Hòn đá \qty{0.10}{kg} buộc vào sợi dây chuyển động trên đường tròn bán kính \qty{0.80}{m} với tốc độ \qty{4.0}{m/s}. Tìm mômen động lượng của hòn đá đối với tâm theo hai cách: từ $m v r$ và từ $I\omega$.
3. Đĩa khúc côn cầu \qty{0.50}{kg} trượt với tốc độ \qty{2.0}{m/s} trên một đường thẳng cách cái cọc \qty{0.30}{m}. Tìm mômen động lượng của đĩa đối với cọc, và cho biết nó thay đổi thế nào khi đĩa đi tiếp.
4. Quạt có mômen quán tính \qty{0.010}{kg m^2}. Động cơ đưa quạt từ trạng thái đứng yên lên \qty{50}{rad/s} trong \qty{2.0}{s}. Tìm mômen lực tổng tác dụng lên quạt, coi là không đổi.
5. Bánh xe có mômen quán tính \qty{0.20}{kg m^2} quay cùng chiều kim đồng hồ với \qty{3.0}{rad/s}, nhìn từ phía trước. Tìm mômen động lượng của bánh xe, kèm theo dấu.
:::
