---
title: Lời giải
source: content/M1-mechanics/05-momentum/solutions.md
source_hash: "c42cac0e"
translator: agent:m1ch05
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:impulse-momentum
1. $v = J/m = 4{,}0\ \mathrm{N\,s}/0{,}16\ \mathrm{kg} = 25\ \mathrm{m/s}$.
2. Chọn trục $x$ hướng ra xa tường. Khi đó $p_1 = (0{,}057\ \mathrm{kg})(-20\ \mathrm{m/s})$ và $p_2 = (0{,}057\ \mathrm{kg})(15\ \mathrm{m/s})$, nên $J = p_2 - p_1 = (0{,}057\ \mathrm{kg})(35\ \mathrm{m/s}) = 2{,}0\ \mathrm{N\,s}$, hướng ra xa tường.
3. Cái cốc chạm sàn với cùng một tốc độ, nên sàn phải truyền cho nó cùng một xung lượng để nó dừng lại. Tấm thảm lún xuống và kéo dài thời gian dừng, nên lực trung bình nhỏ hơn và không làm vỡ cốc.
:::

::: answer chk:momentum-conservation
1. $(2{,}0\ \mathrm{kg})(3{,}0\ \mathrm{m/s}) = (3{,}0\ \mathrm{kg})\,v$, nên $v = 2{,}0\ \mathrm{m/s}$.
2. Ném một vật ra xa bờ, chẳng hạn một chiếc giày hay một chiếc găng tay. Khi đó động lượng của bạn bằng và ngược chiều với động lượng của chiếc giày, nên bạn trượt về phía bờ. Bạn giữ nguyên vận tốc đó, vì mặt băng không tác dụng lực theo phương ngang.
3. Không: trọng lượng của hòn đá là ngoại lực tác dụng lên nó, nên động lượng của nó tăng. Có, gần đúng: hòn đá và Trái Đất hút nhau bằng những lực bằng nhau và ngược chiều, nên tổng động lượng của chúng không đổi. Chỉ lực hút nhỏ của Mặt Trời và Mặt Trăng lên cả hai làm nó thay đổi.
:::

::: answer chk:centre-of-mass
1. $X = (4{,}0\ \mathrm{kg})(5{,}0\ \mathrm{m})/5{,}0\ \mathrm{kg} = 4{,}0\ \mathrm{m}$.
2. Không. Nửa đường tròn có $\alpha = \pi/2$, nên khối tâm nằm trên trục, cách tâm một khoảng $R\sin(\pi/2)/(\pi/2) = 2R/\pi \approx 0{,}64R$. Điểm đó nằm trong khoảng trống bên trong nửa đường tròn.
3. Không. Trong lúc rơi, chỉ có trọng lượng (và một chút lực cản của không khí) tác dụng lên con mèo, còn cú xoay dùng nội lực. Khối tâm đi theo cùng một parabol, ở đây là một đường thẳng đứng, dù con mèo làm gì đi nữa.
:::

## Bài tập

::: solution exr:force-graph
*Đáp số.* $J = 2{,}4\ \mathrm{N\,s}$, $v = 40\ \mathrm{m/s}$, $F_\text{avg} = 300\ \mathrm{N}$.

Xung lượng là diện tích dưới đồ thị: hai tam giác đáy $2\ \mathrm{ms}$, cao $400\ \mathrm{N}$, và một hình chữ nhật $4\ \mathrm{ms}$ nhân $400\ \mathrm{N}$. Vậy $J = 2 \cdot \tfrac12 (0{,}002\ \mathrm{s})(400\ \mathrm{N}) + (0{,}004\ \mathrm{s})(400\ \mathrm{N}) = 0{,}8\ \mathrm{N\,s} + 1{,}6\ \mathrm{N\,s} = 2{,}4\ \mathrm{N\,s}$. Bóng ban đầu đứng yên, nên $v = J/m = 2{,}4\ \mathrm{N\,s}/0{,}060\ \mathrm{kg} = 40\ \mathrm{m/s}$. Lực trung bình là $J/\Delta t = 2{,}4\ \mathrm{N\,s}/0{,}008\ \mathrm{s} = 300\ \mathrm{N}$, nhỏ hơn giá trị cực đại $400\ \mathrm{N}$, đúng như phải thế.
:::

::: solution exr:cannon-recoil
*Đáp số.* $1{,}6\ \mathrm{m/s}$, lùi lại dọc theo đường ray.

Đường ray và trọng lực chỉ tác dụng lên khẩu pháo theo phương thẳng đứng, nên thành phần nằm ngang của tổng động lượng được bảo toàn. Trước khi bắn, nó bằng không. Sau khi bắn, $(10\ \mathrm{kg})(150\ \mathrm{m/s})\cos 30^\circ + (800\ \mathrm{kg})\,v_c = 0$, nên $v_c = -1299\ \mathrm{kg\,m/s}/800\ \mathrm{kg} = -1{,}6\ \mathrm{m/s}$. Thành phần thẳng đứng của động lượng viên đạn sau khi bắn là $(10\ \mathrm{kg})(150\ \mathrm{m/s})\sin 30^\circ = 750\ \mathrm{kg\,m/s}$, hướng lên, và khẩu pháo không thể lún xuống đường ray. Trong lúc bắn, đường ray đẩy khẩu pháo lên bằng một phản lực pháp tuyến lớn, và xung lượng của ngoại lực này tạo ra động lượng theo phương thẳng đứng.
:::

::: solution exr:three-masses
*Đáp số.* $\mathbf{R} = (1{,}33\ \mathrm{m}; 1{,}50\ \mathrm{m})$; có, khối tâm nằm bên trong tam giác.

$M = 6{,}0\ \mathrm{kg}$. $X = [(2{,}0\ \mathrm{kg})(4{,}0\ \mathrm{m})]/6{,}0\ \mathrm{kg} = 1{,}33\ \mathrm{m}$ và $Y = [(3{,}0\ \mathrm{kg})(3{,}0\ \mathrm{m})]/6{,}0\ \mathrm{kg} = 1{,}50\ \mathrm{m}$. Cạnh huyền của tam giác là đường thẳng $x/4 + y/3 = 1$, với $x$ và $y$ tính bằng mét. Tại khối tâm, $1{,}33/4 + 1{,}50/3 = 0{,}83 < 1$, nên điểm này nằm cùng phía với gốc tọa độ, tức là bên trong tam giác. Khối tâm của một hệ chất điểm luôn nằm trong hình lồi nhỏ nhất chứa các chất điểm, vì nó là trung bình có trọng số với các trọng số dương.
:::

::: solution exr:ice-push
*Đáp số.* $1{,}0\ \mathrm{m/s}$ theo chiều ngược lại; khối tâm đứng yên tại chỗ cũ.

Tổng động lượng vẫn bằng không: $(50\ \mathrm{kg})(1{,}5\ \mathrm{m/s}) + (75\ \mathrm{kg})\,v = 0$, nên $v = -1{,}0\ \mathrm{m/s}$. Khối tâm ban đầu đứng yên và hệ cô lập, nên theo @der:cm-motion nó tiếp tục đứng yên. Sau $2\ \mathrm{s}$, hai người cách khối tâm $3{,}0\ \mathrm{m}$ và $2{,}0\ \mathrm{m}$, ở hai phía; kiểm tra rằng $(50\ \mathrm{kg})(3{,}0\ \mathrm{m}) = (75\ \mathrm{kg})(2{,}0\ \mathrm{m})$.
:::

::: solution exr:punch-impulse
*Đáp số.* Cỡ $30\ \mathrm{N\,s}$ và $3\ \mathrm{kN}$.

Nắm đấm và cẳng tay chuyển động nhanh, cánh tay trên chậm hơn, và thân người phía sau cũng đẩy theo. Lấy khối lượng hiệu dụng khoảng $3\ \mathrm{kg}$ với tốc độ khoảng $10\ \mathrm{m/s}$. Bao cát làm nắm đấm dừng lại trong khoảng $10\ \mathrm{ms}$. Khi đó xung lượng khoảng $(3\ \mathrm{kg})(10\ \mathrm{m/s}) = 30\ \mathrm{N\,s}$, và lực trung bình khoảng $30\ \mathrm{N\,s}/0{,}01\ \mathrm{s} = 3\ \mathrm{kN}$. Mọi giá trị xung lượng từ $10\ \mathrm{N\,s}$ đến $100\ \mathrm{N\,s}$ đều là ước lượng hợp lí, nếu các giả thiết được nêu rõ.
:::

::: solution exr:boat-walk
*Đáp số.* $1{,}33\ \mathrm{m}$, ngược chiều đi của người; kết quả không phụ thuộc tốc độ đi.

Người và thuyền tạo thành một hệ cô lập theo phương ngang, ban đầu đứng yên, nên khối tâm của chúng không dịch chuyển. Gọi $\Delta x$ là độ dời của thuyền trong khi người đi $4{,}0\ \mathrm{m}$ dọc theo thuyền, nên người dời một đoạn $4{,}0\ \mathrm{m} + \Delta x$ so với mặt nước. Khối tâm đứng yên: $(70\ \mathrm{kg})(4{,}0\ \mathrm{m} + \Delta x) + (140\ \mathrm{kg})\,\Delta x = 0$. Từ đó $\Delta x = -(280\ \mathrm{kg\,m})/210\ \mathrm{kg} = -1{,}33\ \mathrm{m}$. Thuyền lùi lại $1{,}33\ \mathrm{m}$, và người tiến $2{,}67\ \mathrm{m}$ so với mặt nước. Chỉ vị trí đầu và vị trí cuối có mặt trong phép tính, nên tốc độ đi không quan trọng. Nếu kể đến lực cản của nước, thuyền còn trôi thêm một chút sau khi người dừng lại.
:::

::: solution exr:bullet-block
*Đáp số.* $2{,}0\ \mathrm{m/s}$ và $d = 0{,}51\ \mathrm{m}$.

Trong lúc va chạm, viên đạn và khối gỗ tạo thành một hệ có động lượng theo phương ngang được bảo toàn: $(0{,}010\ \mathrm{kg})(400\ \mathrm{m/s}) = (2{,}00\ \mathrm{kg})\,v$, nên $v = 2{,}0\ \mathrm{m/s}$. Sau va chạm, ma sát làm khối gỗ chậm dần với gia tốc $a = \mu_k g = 0{,}40 \times 9{,}81\ \mathrm{m/s^2} = 3{,}92\ \mathrm{m/s^2}$, nên nó trượt được $d = v^2/(2a) = (2{,}0\ \mathrm{m/s})^2/(7{,}85\ \mathrm{m/s^2}) = 0{,}51\ \mathrm{m}$. Va chạm kéo dài chưa tới một mili giây, và xung lượng của ma sát trong thời gian đó rất nhỏ so với $4{,}0\ \mathrm{N\,s}$ mà viên đạn truyền cho khối gỗ. Quá trình trượt kéo dài $v/a = 0{,}51\ \mathrm{s}$, nên khi đó ma sát lấy đi toàn bộ động lượng.
:::

::: solution exr:cone-cm
*Đáp số.* $Y = h/4$ tính từ đáy.

Đặt đáy tại $y = 0$ và đỉnh tại $y = h$. Đĩa ở độ cao $y$ có bán kính $R(1 - y/h)$ và thể tích $\pi R^2 (1 - y/h)^2\,\mathrm{d}y$. Với khối lượng riêng $\rho$,
$$ Y = \frac{\int_0^h y\,(1 - y/h)^2\,\mathrm{d}y}{\int_0^h (1 - y/h)^2\,\mathrm{d}y}. $$
Đặt $u = 1 - y/h$, nên $y = h(1 - u)$ và $\mathrm{d}y = -h\,\mathrm{d}u$. Mẫu số bằng $h\int_0^1 u^2\,\mathrm{d}u = h/3$. Tử số bằng $h^2\int_0^1 (1 - u)u^2\,\mathrm{d}u = h^2(1/3 - 1/4) = h^2/12$. Vậy $Y = (h^2/12)/(h/3) = h/4$. Khối nón tập trung khối lượng gần đáy nhiều hơn hẳn so với tam giác, nên khối tâm của nó thấp hơn mức $h/3$ của tam giác.
:::

::: solution exr:arc-cm
*Đáp số.* $Y = r\sin\alpha/\alpha$.

Đo góc $\varphi$ từ trục $y$, nên cung chạy từ $\varphi = -\alpha$ đến $\varphi = \alpha$. Một mảnh của cung có độ dài $r\,\mathrm{d}\varphi$, khối lượng tỉ lệ với độ dài đó, và độ cao $y = r\cos\varphi$. Do đối xứng, $X = 0$, và
$$ Y = \frac{\int_{-\alpha}^{\alpha} r\cos\varphi\; r\,\mathrm{d}\varphi}{\int_{-\alpha}^{\alpha} r\,\mathrm{d}\varphi} = \frac{2r^2\sin\alpha}{2r\alpha} = \frac{r\sin\alpha}{\alpha}. $$
Khi $\alpha \to 0$, $\sin\alpha/\alpha \to 1$ và $Y \to r$: một cung ngắn có khối tâm nằm ngay trên nó. Với đường tròn trọn vẹn, $\alpha = \pi$ và $Y = 0$: khối tâm ở tâm đường tròn, đúng như tính đối xứng đòi hỏi.
:::

::: solution exr:l-shape
*Đáp số.* $(2{,}2\ \mathrm{cm}; 2{,}2\ \mathrm{cm})$; không, khối tâm nằm ngoài tấm.

Phần đứng là hình chữ nhật $2\ \mathrm{cm}$ nhân $6\ \mathrm{cm}$, diện tích $12\ \mathrm{cm^2}$, tâm ở $(1; 3)$ tính bằng xentimét. Phần chân là hình chữ nhật $4\ \mathrm{cm}$ nhân $2\ \mathrm{cm}$, diện tích $8\ \mathrm{cm^2}$, tâm ở $(4; 1)$. Tấm dày đều, nên khối lượng mỗi phần tỉ lệ với diện tích của nó:
$$ X = \frac{12 \cdot 1 + 8 \cdot 4}{20}\,\mathrm{cm}, \qquad Y = \frac{12 \cdot 3 + 8 \cdot 1}{20}\,\mathrm{cm}, $$
nên $X = Y = 2{,}2\ \mathrm{cm}$. Điểm $(2{,}2; 2{,}2)$ có $x > 2$, nên không thuộc phần đứng, và có $y > 2$, nên không thuộc phần chân. Khối tâm nằm ở góc, bên ngoài tấm. Bạn vẫn có thể cân bằng tấm trên một đầu kim tại đó nếu dán một tờ giấy nhẹ ngang qua góc.
:::

::: solution exr:seat-belt-airbag
*Đáp số.* Dây an toàn nhận phần lớn: khoảng $875\ \mathrm{N\,s}$, so với khoảng $170\ \mathrm{N\,s}$ của túi khí, với các lực trung bình khoảng $9\ \mathrm{kN}$ và $3\ \mathrm{kN}$.

Tổng cộng người lái phải mất $(75\ \mathrm{kg})(13{,}9\ \mathrm{m/s}) = 1042\ \mathrm{kg\,m/s}$. Dây an toàn giữ hông và ngực, và cùng với chúng là phần lớn cơ thể. Túi khí giữ lại những gì dây không giữ: đầu, cổ và một phần ngực trên. Lấy $12\ \mathrm{kg}$ cho các phần này, và $63\ \mathrm{kg}$ cho phần còn lại. Khi đó túi khí nhận $(12\ \mathrm{kg})(13{,}9\ \mathrm{m/s}) = 167\ \mathrm{N\,s}$ và dây an toàn nhận $(63\ \mathrm{kg})(13{,}9\ \mathrm{m/s}) = 875\ \mathrm{N\,s}$, khoảng 84 phần trăm. Dây an toàn dừng cơ thể trong khoảng $0{,}10\ \mathrm{s}$, ứng với lực trung bình $8{,}8\ \mathrm{kN}$. Túi khí dừng đầu trong khoảng $60\ \mathrm{ms}$, ứng với lực trung bình $2{,}8\ \mathrm{kN}$. Những cách chọn khối lượng hợp lí khác làm thay đổi các con số, nhưng với mọi cách chọn, dây an toàn đều nhận phần lớn xung lượng. Túi khí bảo vệ cái đầu, phần nhẹ nhưng dễ bị tổn thương.
:::
