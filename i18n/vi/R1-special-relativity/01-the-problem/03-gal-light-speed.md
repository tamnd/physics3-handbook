---
title: Một tốc độ duy nhất cho ánh sáng
source: content/R1-special-relativity/01-the-problem/03-gal-light-speed.md
source_hash: "6eb79307"
translator: agent
reviewed_by: ""
---

Âm thanh trong không khí đi với tốc độ khoảng \qty{343}{m/s}, nhưng so với cái gì? So với không khí, và vì thế gió làm thay đổi tốc độ của nó so với mặt đất. Ánh sáng cũng có tốc độ, và các phương trình Maxwell quy định giá trị của nó. Mục này đặt cùng câu hỏi ấy cho ánh sáng, và thấy rằng các phương trình không trả lời. Câu trả lời mà các nhà vật lí thế kỉ mười chín đưa ra, một môi trường gọi là ête, mở đường cho phần còn lại của chương.

## Một tốc độ từ hai hằng số

E1 đã tìm ra rằng các phương trình Maxwell cho phép sóng điện trường và từ trường tồn tại trong chân không, và chúng đi với tốc độ (@eq:emw-c)

$$
c = \frac{1}{\sqrt{\mu_0 \varepsilon_0}} .
$$ {#eq:gal-c}

Hai hằng số này đến từ những chiếc bàn và những cuộn dây. Hằng số $\varepsilon_0$ quy định lực giữa hai điện tích đứng yên; $\mu_0$ quy định lực giữa hai dây dẫn mang dòng điện. Không hằng số nào liên quan tới ánh sáng, vậy mà gộp lại chúng cho $c = \const{c}$.

Maxwell làm phép so sánh này năm 1865 với các con số của thời ông [@maxwell1865]. Weber và Kohlrausch đã so sánh một điện tích đo bằng lực của nó khi đứng yên với cùng điện tích ấy đo bằng tác dụng từ của dòng điện mà nó tạo ra. Tỉ số của họ cho tốc độ 310 740 000 mét trên giây. Bên cạnh đó có ba phép đo tốc độ ánh sáng: bánh xe răng cưa của Fizeau, gương quay của Foucault và hiện tượng quang sai của các ngôi sao (@fig:gal-maxwell). Maxwell nhận định rằng các con số "khớp nhau đủ tốt", và ông kết luận rằng ánh sáng "là một nhiễu động điện từ dưới dạng sóng" [@maxwell1865].

::: figure fig:gal-maxwell {fig=r1-01-maxwell-1865 width=0.9}
Các tốc độ mà Maxwell so sánh năm 1865 [@maxwell1865]. Hàng trên cùng chỉ đến từ các phép đo điện tích và dòng điện, của Weber và Kohlrausch. Ba hàng còn lại là các phép đo tốc độ ánh sáng: bánh xe răng cưa của Fizeau, gương quay của Foucault và hiện tượng quang sai của ánh sáng sao. Đường màu xám là giá trị $c$ ngày nay. Bốn giá trị chênh nhau khoảng 6 phần trăm, và giá trị điện nằm lẫn giữa các giá trị quang học.
:::

## Phương trình sóng không giữ được dạng

Tốc độ $c$ nằm trong phương trình sóng mà E1 suy ra từ các phương trình Maxwell. Với sóng truyền dọc $x$ có điện trường dọc $y$, phương trình là

$$
\frac{\partial^2 E_y}{\partial x^2} - \frac{1}{c^2} \frac{\partial^2 E_y}{\partial t^2} = 0 .
$$ {#eq:gal-wave}

E1 đã viết cùng phương trình này cho sóng truyền dọc $z$ (@eq:emw-wave-1d). Mọi sóng có dạng $f(x - ct)$ hoặc $f(x + ct)$ đều là nghiệm, với mọi hình dạng $f$: phương trình đẩy mọi hình dạng đi với tốc độ $c$, theo chiều này hay chiều kia. Nguyên lí tương đối hỏi liệu phương trình có giữ được dạng trong hệ quy chiếu $S'$ của đoàn tàu không, như $F = ma$ đã giữ trong @sec:gal-transformation.

::: derivation der:gal-wave (Phương trình sóng trong hệ quy chiếu chuyển động)
Viết trường thành hàm của các tọa độ trong $S'$, với $x' = x - vt$ và $t' = t$ theo @eq:gal-transformation. Thay đổi $x$ khi giữ $t$ cố định chỉ làm thay đổi $x'$, nên

$$
\frac{\partial}{\partial x} = \frac{\partial}{\partial x'} .
$$

Thay đổi $t$ khi giữ $x$ cố định làm $t'$ thay đổi cùng tốc độ và $x'$ thay đổi với tốc độ $-v$, nên theo quy tắc đạo hàm hàm hợp

$$
\frac{\partial}{\partial t} = \frac{\partial}{\partial t'} - v \frac{\partial}{\partial x'} .
$$

Áp dụng quy tắc thứ hai hai lần:

$$
\frac{\partial^2}{\partial t^2} = \frac{\partial^2}{\partial t'^2} - 2v \frac{\partial^2}{\partial x' \partial t'} + v^2 \frac{\partial^2}{\partial x'^2} .
$$

Thay hai quy tắc vào @eq:gal-wave và gom các số hạng:

$$
\left( 1 - \frac{v^2}{c^2} \right) \frac{\partial^2 E_y}{\partial x'^2} + \frac{2v}{c^2} \frac{\partial^2 E_y}{\partial x' \partial t'} - \frac{1}{c^2} \frac{\partial^2 E_y}{\partial t'^2} = 0 .
$$ {#eq:gal-wave-moving}
:::

Phương trình trong $S'$ có thêm một số hạng chứa đạo hàm hỗn hợp, và hệ số đứng trước số hạng đầu đã thay đổi. Nghiệm của nó là các sóng $f(x' - (c - v)t')$ và $f(x' + (c + v)t')$, như bạn có thể kiểm tra bằng cách thay chúng vào. Trong đoàn tàu, ánh sáng đi về phía trước với tốc độ $c - v$ và về phía sau với tốc độ $c + v$ (@fig:gal-wave).

::: figure fig:gal-wave {fig=r1-01-wave-frames width=1}
Một xung sáng trong hai hệ quy chiếu, nếu phép biến đổi Galilei đúng. (a) Trong hệ $S$, xung đi với tốc độ $c$; đồ thị của nó theo $x$ tại ba thời điểm cho các bước bằng nhau. (b) Trong hệ $S'$, đuổi theo xung với tốc độ $v = 0{,}3c$, các bước co lại còn $(c - v)$ nhân với thời gian. Tốc độ $0{,}3c$ được chọn chỉ để thấy rõ sự thay đổi.
:::

Vậy các phương trình Maxwell không giữ được dạng qua phép biến đổi Galilei. Chúng đúng trong một hệ quy chiếu, với ánh sáng đi với tốc độ $c$ theo mọi hướng, và không đúng trong hệ nào khác. Hoặc các phương trình sai, hoặc phép biến đổi sai, hoặc có một hệ quy chiếu khác hẳn mọi hệ còn lại.

## Tốc độ âm thanh có hệ quy chiếu riêng

Âm thanh cho một ví dụ quen thuộc về khả năng thứ ba. Phương trình sóng của âm thanh trong không khí có cùng dạng với @eq:gal-wave, với tốc độ âm thanh $c_\mathrm{s}$ thay cho $c$. Phương trình đúng trong hệ quy chiếu của không khí. Khi có gió, không khí chuyển động, và âm thanh đi xuôi gió nhanh hơn ngược gió (@fig:gal-sound).

::: figure fig:gal-sound {fig=r1-01-sound width=1}
Âm thanh trong gió. Chiếc còi bên trái phát một xung tới bức tường cách \qty{1}{km}, và tiếng vọng quay về. (a) Trong không khí lặng, xung đi với tốc độ \qty{343}{m/s} theo cả hai chiều. (b) Trong gió \qty{10}{m/s} dọc theo đường truyền, xung đi với tốc độ \qty{353}{m/s} xuôi gió và \qty{333}{m/s} khi quay về. Chuyến đi và về mất \qty{5.836}{s} thay vì \qty{5.831}{s}.
:::

::: example ex:gal-sound-wind (Tiếng vọng trong gió)
*Bài toán.* Chiếc còi và bức tường cách nhau \qty{1000}{m}. Âm thanh đi với tốc độ $c_\mathrm{s} = \qty{343}{m/s}$ trong không khí, và gió \qty{10}{m/s} thổi từ còi về phía tường. Tiếng vọng mất bao lâu để quay về? Hãy so sánh với thời gian trong không khí lặng.

*Lời giải.* Xuôi gió, âm thanh đi với tốc độ $343 + 10 = \qty{353}{m/s}$ so với mặt đất, và ngược gió với tốc độ $343 - 10 = \qty{333}{m/s}$. Các thời gian là

$$
t = \frac{\qty{1000}{m}}{\qty{353}{m/s}} + \frac{\qty{1000}{m}}{\qty{333}{m/s}} = \qty{2.833}{s} + \qty{3.003}{s} = \qty{5.836}{s} .
$$

Trong không khí lặng, chuyến đi và về mất $2000/343 = \qty{5.831}{s}$. Gió làm chậm thêm \qty{5}{ms}, một phần bằng $8{,}5 \times 10^{-4}$.

*Kiểm tra.* Gió cho thêm \qty{10}{m/s} lúc đi và lấy lại đúng chừng ấy lúc về, nhưng chặng chậm kéo dài hơn, nên phần thiệt trội hơn. Phần $8{,}5 \times 10^{-4}$ bằng $(10/343)^2$: hiệu ứng phụ thuộc vào bình phương của tỉ số các tốc độ, không phải vào chính tỉ số ấy. @sec:gal-ether-wind cho thấy vì sao.
:::

Tiếng vọng chứa một bài học. Người đứng ở chỗ còi, với một chiếc đồng hồ và thời gian tiếng vọng đi trong không khí lặng gió, có thể tìm ra gió chỉ từ chuyến đi và về, không cần chong chóng gió. Nếu ánh sáng hành xử như âm thanh, thì người trong phòng thí nghiệm, với một chiếc đồng hồ và thời gian ánh sáng đi khi không có gió, có thể tìm ra chuyển động của phòng so với hệ quy chiếu của ánh sáng theo cùng cách ấy.

## Ête

Mọi sóng mà các nhà vật lí biết năm 1865 đều có môi trường: nước cho sóng trên mặt ao, không khí cho âm thanh, dây đàn cho cây đàn ghita. Vì vậy họ coi là hiển nhiên rằng ánh sáng cũng là sóng trong một môi trường, và họ đặt tên cho nó là **ête**. Maxwell viết về "một môi trường ête lấp đầy không gian và thấm vào các vật" [@maxwell1865]. Ête phải lấp đầy khoảng không giữa các vì sao, vì ánh sáng sao đi qua đó. Nó phải cứng, vì sóng truyền nhanh, vậy mà các hành tinh chuyển động xuyên qua nó mà không ai tìm thấy lực cản nào.

Có ête, câu đố của phương trình sóng biến mất. Các phương trình Maxwell đúng trong hệ quy chiếu của ête, như phương trình của âm thanh đúng trong hệ quy chiếu của không khí. Trong mọi hệ chuyển động xuyên qua ête, theo quy tắc của @eq:gal-velocity, ánh sáng phải đi theo chiều này nhanh hơn chiều kia. Ête là hệ quy chiếu duy nhất khác hẳn mọi hệ còn lại: nó đứng yên theo nghĩa tuyệt đối, và nguyên lí tương đối không đúng với ánh sáng.

::: example ex:gal-headlamp (Đèn pha của ô tô)
*Ước lượng.* Trở lại chiếc ô tô của @fig:gal-predict, chạy với tốc độ \qty{30}{m/s}. Giả sử ête đứng yên so với mặt đường. Trên quãng \qty{100}{m}, ánh sáng của đèn pha về trước ánh sáng của ngọn đèn đứng yên bên đường bao lâu?

*Lời giải.* Theo @eq:gal-velocity, ánh sáng của đèn pha đi trên mặt đường với tốc độ $c + \qty{30}{m/s}$. Phần tốc độ thêm vào chiếm

$$
\frac{\qty{30}{m/s}}{c} = 1.0 \times 10^{-7} .
$$

Ánh sáng đi hết \qty{100}{m} trong $100/c = \qty{334}{ns}$, và đèn pha về trước ngọn đèn kia $1{,}0 \times 10^{-7}$ của thời gian ấy, khoảng \qty{33}{fs}.

*Kiểm tra.* Một femtô giây bằng $10^{-15}$ giây, và ánh sáng đi được \qty{0.3}{µm} trong thời gian đó. Ở những tốc độ như vậy, cuộc đua giữa hai ngọn đèn là vô vọng. Tốc độ của Trái Đất quanh Mặt Trời lớn hơn cả nghìn lần, và nó cho cơ hội tốt hơn nhiều, như mục sau cho thấy.
:::

Vậy ở thế kỉ mười chín, câu hỏi "so với cái gì?" có câu trả lời rõ ràng: so với ête. Và câu trả lời ấy kiểm chứng được. Trái Đất chuyển động quanh Mặt Trời với tốc độ khoảng \qty{30}{km/s}, nên nó không thể đứng yên trong ête suốt cả năm. Phòng thí nghiệm trên Trái Đất phải cảm thấy một luồng gió ête.

::: check chk:gal-light-speed
1. Hãy chứng tỏ rằng $1/\sqrt{\mu_0 \varepsilon_0}$ có đơn vị của tốc độ. Lấy $\mu_0$ theo niutơn trên ampe bình phương và $\varepsilon_0$ theo culông bình phương trên niutơn trên mét vuông.
2. Thay $E_y = f(x' - (c - v)t')$ vào @eq:gal-wave-moving và kiểm tra rằng đó là một nghiệm.
3. Chiếc còi và bức tường cách nhau \qty{500}{m}, trong gió \qty{20}{m/s} dọc theo đường nối chúng. Hãy tìm thời gian của tiếng vọng, và phần mà nó vượt thời gian trong không khí lặng.
4. Vì sao các nhà vật lí thế kỉ mười chín nghĩ rằng ánh sáng cần một môi trường? Hãy nêu một tính chất mà môi trường ấy phải có.
:::
