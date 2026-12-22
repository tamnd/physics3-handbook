---
title: Lời giải
source: content/M1-mechanics/05-momentum/solutions.md
source_hash: "ccd3c1f6"
translator: agent:m1ch05
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:impulse-momentum
1. $v = J/m = \qty{4.0}{N s}/\qty{0.16}{kg} = \qty{25}{m/s}$.
2. Chọn trục $x$ hướng ra xa tường. Khi đó $p_1 = (\qty{0.057}{kg})(-\qty{20}{m/s})$ và $p_2 = (\qty{0.057}{kg})(\qty{15}{m/s})$, nên $J = p_2 - p_1 = (\qty{0.057}{kg})(\qty{35}{m/s}) = \qty{2.0}{N s}$, hướng ra xa tường.
3. Cái cốc chạm sàn với cùng một tốc độ, nên sàn phải truyền cho nó cùng một xung lượng để nó dừng lại. Tấm thảm lún xuống và kéo dài thời gian dừng, nên lực trung bình nhỏ hơn và không làm vỡ cốc.
:::

::: answer chk:momentum-conservation
1. $(\qty{2.0}{kg})(\qty{3.0}{m/s}) = (\qty{3.0}{kg})\,v$, nên $v = \qty{2.0}{m/s}$.
2. Ném một vật ra xa bờ, chẳng hạn một chiếc giày hay một chiếc găng tay. Khi đó động lượng của bạn bằng và ngược chiều với động lượng của chiếc giày, nên bạn trượt về phía bờ. Bạn giữ nguyên vận tốc đó, vì mặt băng không tác dụng lực theo phương ngang.
3. Không: trọng lượng của hòn đá là ngoại lực tác dụng lên nó, nên động lượng của nó tăng. Có, gần đúng: hòn đá và Trái Đất hút nhau bằng những lực bằng nhau và ngược chiều, nên tổng động lượng của chúng không đổi. Chỉ lực hút nhỏ của Mặt Trời và Mặt Trăng lên cả hai làm nó thay đổi.
:::

::: answer chk:centre-of-mass
1. $X = (\qty{4.0}{kg})(\qty{5.0}{m})/5{,}0\ \mathrm{kg} = \qty{4.0}{m}$.
2. Không. Nửa đường tròn có $\alpha = \pi/2$, nên khối tâm nằm trên trục, cách tâm một khoảng $R\sin(\pi/2)/(\pi/2) = 2R/\pi \approx 0{,}64R$. Điểm đó nằm trong khoảng trống bên trong nửa đường tròn.
3. Không. Trong lúc rơi, chỉ có trọng lượng (và một chút lực cản của không khí) tác dụng lên con mèo, còn cú xoay dùng nội lực. Khối tâm đi theo cùng một parabol, ở đây là một đường thẳng đứng, dù con mèo làm gì đi nữa.
:::

## Bài tập

::: answer exr:force-graph
$J = \qty{2.4}{N s}$, $v = \qty{40}{m/s}$, $F_\text{avg} = \qty{300}{N}$.
:::

::: solution exr:force-graph
Xung lượng là diện tích dưới đồ thị: hai tam giác đáy $\qty{2}{ms}$, cao $\qty{400}{N}$, và một hình chữ nhật $\qty{4}{ms}$ nhân $\qty{400}{N}$. Vậy $J = 2 \cdot \tfrac12 (\qty{0.002}{s})(\qty{400}{N}) + (\qty{0.004}{s})(\qty{400}{N}) = \qty{0.8}{N s} + \qty{1.6}{N s} = \qty{2.4}{N s}$. Bóng ban đầu đứng yên, nên $v = J/m = \qty{2.4}{N s}/\qty{0.060}{kg} = \qty{40}{m/s}$. Lực trung bình là $J/\Delta t = \qty{2.4}{N s}/\qty{0.008}{s} = \qty{300}{N}$, nhỏ hơn giá trị cực đại $\qty{400}{N}$, đúng như phải thế.
:::

::: answer exr:cannon-recoil
$\qty{1.6}{m/s}$, lùi lại dọc theo đường ray.
:::

::: solution exr:cannon-recoil
Đường ray và trọng lực chỉ tác dụng lên khẩu pháo theo phương thẳng đứng, nên thành phần nằm ngang của tổng động lượng được bảo toàn. Trước khi bắn, nó bằng không. Sau khi bắn, $(\qty{10}{kg})(\qty{150}{m/s})\cos 30^\circ + (\qty{800}{kg})\,v_c = 0$, nên $v_c = -\qty{1299}{kg m/s}/\qty{800}{kg} = -\qty{1.6}{m/s}$. Thành phần thẳng đứng của động lượng viên đạn sau khi bắn là $(\qty{10}{kg})(\qty{150}{m/s})\sin 30^\circ = \qty{750}{kg m/s}$, hướng lên, và khẩu pháo không thể lún xuống đường ray. Trong lúc bắn, đường ray đẩy khẩu pháo lên bằng một phản lực pháp tuyến lớn, và xung lượng của ngoại lực này tạo ra động lượng theo phương thẳng đứng.
:::

::: answer exr:three-masses
$\mathbf{R}_\mathrm{cm} = (\qty{1.33}{m}; \qty{1.50}{m})$; có, khối tâm nằm bên trong tam giác.
:::

::: solution exr:three-masses
$M = \qty{6.0}{kg}$. $X = [(\qty{2.0}{kg})(\qty{4.0}{m})]/\qty{6.0}{kg} = \qty{1.33}{m}$ và $Y = [(\qty{3.0}{kg})(\qty{3.0}{m})]/\qty{6.0}{kg} = \qty{1.50}{m}$. Cạnh huyền của tam giác là đường thẳng $x/4 + y/3 = 1$, với $x$ và $y$ tính bằng mét. Tại khối tâm, $1{,}33/4 + 1{,}50/3 = 0{,}83 < 1$, nên điểm này nằm cùng phía với gốc tọa độ, tức là bên trong tam giác. Khối tâm của một hệ chất điểm luôn nằm trong hình lồi nhỏ nhất chứa các chất điểm, vì nó là trung bình có trọng số với các trọng số dương.
:::

::: answer exr:ice-push
$\qty{1.0}{m/s}$ theo chiều ngược lại; khối tâm đứng yên tại chỗ cũ.
:::

::: solution exr:ice-push
Tổng động lượng vẫn bằng không: $(\qty{50}{kg})(\qty{1.5}{m/s}) + (\qty{75}{kg})\,v = 0$, nên $v = -\qty{1.0}{m/s}$. Khối tâm ban đầu đứng yên và hệ cô lập, nên theo @der:cm-motion nó tiếp tục đứng yên. Sau $\qty{2}{s}$, hai người cách khối tâm $\qty{3.0}{m}$ và $\qty{2.0}{m}$, ở hai phía; kiểm tra rằng $(\qty{50}{kg})(\qty{3.0}{m}) = (\qty{75}{kg})(\qty{2.0}{m})$.
:::

::: answer exr:punch-impulse
Cỡ $\qty{30}{N s}$ và $\qty{3}{kN}$.
:::

::: solution exr:punch-impulse
Nắm đấm và cẳng tay chuyển động nhanh, cánh tay trên chậm hơn, và thân người phía sau cũng đẩy theo. Lấy khối lượng hiệu dụng khoảng $\qty{3}{kg}$ với tốc độ khoảng $\qty{10}{m/s}$. Bao cát làm nắm đấm dừng lại trong khoảng $\qty{10}{ms}$. Khi đó xung lượng khoảng $(\qty{3}{kg})(\qty{10}{m/s}) = \qty{30}{N s}$, và lực trung bình khoảng $\qty{30}{N s}/\qty{0.01}{s} = \qty{3}{kN}$. Mọi giá trị xung lượng từ $\qty{10}{N s}$ đến $\qty{100}{N s}$ đều là ước lượng hợp lí, nếu các giả thiết được nêu rõ.
:::

::: answer exr:boat-walk
$\qty{1.33}{m}$, ngược chiều đi của người; kết quả không phụ thuộc tốc độ đi.
:::

::: solution exr:boat-walk
Người và thuyền tạo thành một hệ cô lập theo phương ngang, ban đầu đứng yên, nên khối tâm của chúng không dịch chuyển. Gọi $\Delta x$ là độ dịch chuyển của thuyền trong khi người đi $\qty{4.0}{m}$ dọc theo thuyền, nên người dời một đoạn $\qty{4.0}{m} + \Delta x$ so với mặt nước. Khối tâm đứng yên: $(\qty{70}{kg})(\qty{4.0}{m} + \Delta x) + (\qty{140}{kg})\,\Delta x = 0$. Từ đó $\Delta x = -(\qty{280}{kg m})/210\ \mathrm{kg} = -\qty{1.33}{m}$. Thuyền lùi lại $\qty{1.33}{m}$, và người tiến $\qty{2.67}{m}$ so với mặt nước. Chỉ vị trí đầu và vị trí cuối có mặt trong phép tính, nên tốc độ đi không quan trọng. Nếu kể đến lực cản của nước, thuyền còn trôi thêm một chút sau khi người dừng lại.
:::

::: answer exr:bullet-block
$\qty{2.0}{m/s}$ và $d = \qty{0.51}{m}$.
:::

::: solution exr:bullet-block
Trong lúc va chạm, viên đạn và khối gỗ tạo thành một hệ có động lượng theo phương ngang được bảo toàn: $(\qty{0.010}{kg})(\qty{400}{m/s}) = (\qty{2.00}{kg})\,v$, nên $v = \qty{2.0}{m/s}$. Sau va chạm, ma sát làm khối gỗ chậm dần với gia tốc $a = \mu_k g = 0{,}40 \times \const{g} = \qty{3.92}{m/s^2}$, nên nó trượt được $d = v^2/(2a) = (\qty{2.0}{m/s})^2/(\qty{7.85}{m/s^2}) = \qty{0.51}{m}$. Va chạm kéo dài chưa tới một mili giây, và xung lượng của ma sát trong thời gian đó rất nhỏ so với $\qty{4.0}{N s}$ mà viên đạn truyền cho khối gỗ. Quá trình trượt kéo dài $v/a = \qty{0.51}{s}$, nên khi đó ma sát lấy đi toàn bộ động lượng.
:::

::: answer exr:cone-cm
$Y = h/4$ tính từ đáy.
:::

::: solution exr:cone-cm
Đặt đáy tại $y = 0$ và đỉnh tại $y = h$. Đĩa ở độ cao $y$ có bán kính $R(1 - y/h)$ và thể tích $\pi R^2 (1 - y/h)^2\,\mathrm{d}y$. Với khối lượng riêng $\rho$,
$$ Y = \frac{\int_0^h y\,(1 - y/h)^2\,\mathrm{d}y}{\int_0^h (1 - y/h)^2\,\mathrm{d}y}. $$
Đặt $u = 1 - y/h$, nên $y = h(1 - u)$ và $\mathrm{d}y = -h\,\mathrm{d}u$. Mẫu số bằng $h\int_0^1 u^2\,\mathrm{d}u = h/3$. Tử số bằng $h^2\int_0^1 (1 - u)u^2\,\mathrm{d}u = h^2(1/3 - 1/4) = h^2/12$. Vậy $Y = (h^2/12)/(h/3) = h/4$. Khối nón tập trung khối lượng gần đáy nhiều hơn hẳn so với tam giác, nên khối tâm của nó thấp hơn mức $h/3$ của tam giác.
:::

::: answer exr:arc-cm
$Y = r\sin\alpha/\alpha$.
:::

::: solution exr:arc-cm
Đo góc $\varphi$ từ trục $y$, nên cung chạy từ $\varphi = -\alpha$ đến $\varphi = \alpha$. Một mảnh của cung có độ dài $r\,\mathrm{d}\varphi$, khối lượng tỉ lệ với độ dài đó, và độ cao $y = r\cos\varphi$. Do đối xứng, $X = 0$, và
$$ Y = \frac{\int_{-\alpha}^{\alpha} r\cos\varphi\; r\,\mathrm{d}\varphi}{\int_{-\alpha}^{\alpha} r\,\mathrm{d}\varphi} = \frac{2r^2\sin\alpha}{2r\alpha} = \frac{r\sin\alpha}{\alpha}. $$
Khi $\alpha \to 0$, $\sin\alpha/\alpha \to 1$ và $Y \to r$: một cung ngắn có khối tâm nằm ngay trên nó. Với đường tròn trọn vẹn, $\alpha = \pi$ và $Y = 0$: khối tâm ở tâm đường tròn, đúng như tính đối xứng đòi hỏi.
:::

::: answer exr:l-shape
$(\qty{2.2}{cm}; \qty{2.2}{cm})$; không, khối tâm nằm ngoài tấm.
:::

::: solution exr:l-shape
Phần đứng là hình chữ nhật $\qty{2}{cm}$ nhân $\qty{6}{cm}$, diện tích $\qty{12}{cm^2}$, tâm ở $(1; 3)$ tính bằng xentimét. Phần chân là hình chữ nhật $\qty{4}{cm}$ nhân $\qty{2}{cm}$, diện tích $\qty{8}{cm^2}$, tâm ở $(4; 1)$. Tấm dày đều, nên khối lượng mỗi phần tỉ lệ với diện tích của nó:
$$ X = \frac{12 \cdot 1 + 8 \cdot 4}{20}\,\mathrm{cm}, \qquad Y = \frac{12 \cdot 3 + 8 \cdot 1}{20}\,\mathrm{cm}, $$
nên $X = Y = \qty{2.2}{cm}$. Điểm $(2{,}2; 2{,}2)$ có $x > 2$, nên không thuộc phần đứng, và có $y > 2$, nên không thuộc phần chân. Khối tâm nằm ở góc, bên ngoài tấm. Bạn vẫn có thể cân bằng tấm trên một đầu kim tại đó nếu dán một tờ giấy nhẹ ngang qua góc.
:::

::: answer exr:seat-belt-airbag
Dây an toàn nhận phần lớn: khoảng $\qty{875}{N s}$, so với khoảng $\qty{170}{N s}$ của túi khí, với các lực trung bình khoảng $\qty{9}{kN}$ và $\qty{3}{kN}$.
:::

::: solution exr:seat-belt-airbag
Tổng cộng người lái phải mất $(\qty{75}{kg})(\qty{13.9}{m/s}) = \qty{1042}{kg m/s}$. Dây an toàn giữ hông và ngực, và cùng với chúng là phần lớn cơ thể. Túi khí giữ lại những gì dây không giữ: đầu, cổ và một phần ngực trên. Lấy $\qty{12}{kg}$ cho các phần này, và $\qty{63}{kg}$ cho phần còn lại. Khi đó túi khí nhận $(\qty{12}{kg})(\qty{13.9}{m/s}) = \qty{167}{N s}$ và dây an toàn nhận $(\qty{63}{kg})(\qty{13.9}{m/s}) = \qty{875}{N s}$, khoảng 84 phần trăm. Dây an toàn dừng cơ thể trong khoảng $\qty{0.10}{s}$, ứng với lực trung bình $\qty{8.8}{kN}$. Túi khí dừng đầu trong khoảng $\qty{60}{ms}$, ứng với lực trung bình $\qty{2.8}{kN}$. Những cách chọn khối lượng hợp lí khác làm thay đổi các con số, nhưng với mọi cách chọn, dây an toàn đều nhận phần lớn xung lượng. Túi khí bảo vệ cái đầu, phần nhẹ nhưng dễ bị tổn thương.
:::

::: answer exr:rain-cart
(a) $\qty{0.33}{m/s}$ và $\qty{0.25}{m/s}$. (b) Tốc độ giữ nguyên $\qty{0.25}{m/s}$. (c) $\qty{5.0}{mN}$.
:::

::: solution exr:rain-cart
(a) Mưa không mang theo động lượng ngang, và đường ray không tác dụng lực ngang. Vậy động lượng ngang của xe và nước trong xe giữ nguyên bằng $m_0 v_0 = (\qty{2.0}{kg})(\qty{0.50}{m/s}) = \qty{1.0}{kg m/s}$. Sau $\qty{100}{s}$ khối lượng là $\qty{3.0}{kg}$, nên $v = \qty{0.33}{m/s}$. Sau $\qty{200}{s}$ khối lượng là $\qty{4.0}{kg}$, nên $v = \qty{0.25}{m/s}$.

(b) Mỗi giọt rời xe với vận tốc của xe, nên $\mathbf{w} = \mathbf{v}$ trong @eq:changing-mass, và $m\,\mathrm{d}v/\mathrm{d}t = 0$. Tốc độ giữ nguyên $\qty{0.25}{m/s}$.

(c) Với $v$ không đổi và $w = 0$ theo phương đường ray, @eq:changing-mass cho $0 = F - v\,\mathrm{d}m/\mathrm{d}t$, giống như với băng tải. Vậy $F = (\qty{0.010}{kg/s})(\qty{0.50}{m/s}) = \qty{5.0}{mN}$.
:::

::: answer exr:rocket-gravity
(b) $\qty{2.1}{km/s}$. (c) $\qty{3.8}{kg/s}$.
:::

::: solution exr:rocket-gravity
(a) Chọn chiều dương hướng lên. Ngoại lực là trọng lượng, $F_\text{ext} = -m g$. @eq:rocket-motion cho $m\,\mathrm{d}v/\mathrm{d}t = -m g - u\,\mathrm{d}m/\mathrm{d}t$. Chia cho $m$ rồi nhân với $\mathrm{d}t$:
$$ \mathrm{d}v = -u\frac{\mathrm{d}m}{m} - g\,\mathrm{d}t. $$
Lấy tích phân trong suốt thời gian đốt. Số hạng thứ nhất cho $u\ln(m_0/m_1)$, như trong không gian tự do, và số hạng thứ hai cho $-g t_b$. Đó chính là @eq:rocket-gravity.

(b) $\Delta v = (\qty{2.6}{km/s})\ln 4 - (\const{g})(\qty{150}{s}) = \qty{3.60}{km/s} - \qty{1.47}{km/s} = \qty{2.13}{km/s}$.

(c) Tên lửa rời bệ khi lực đẩy lớn hơn trọng lượng, $u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert > m_0 g$. Vậy tốc độ đốt phải vượt quá $m_0 g/u = (\qty{1000}{kg})(\const{g})/(\qty{2600}{m/s}) = \qty{3.8}{kg/s}$.
:::

::: answer exr:two-stages
(a) $\qty{5.06}{km/s}$, $\qty{5.89}{km/s}$ và $\qty{6.28}{km/s}$. (b) Tầng thứ nhất khoảng $\qty{16.4}{t}$ cho $\qty{6.32}{km/s}$.
:::

::: solution exr:two-stages
(a) Một tầng đốt $\qty{18}{t}$ nhiên liệu, từ $\qty{21}{t}$ xuống $\qty{3}{t}$: $\Delta v = (\qty{2.6}{km/s})\ln 7 = \qty{5.06}{km/s}$. Hai tầng mỗi tầng $\qty{10}{t}$: tầng thứ nhất đốt từ $\qty{21}{t}$ xuống $\qty{12}{t}$ rồi bỏ lại $\qty{1}{t}$; tầng thứ hai đốt từ $\qty{11}{t}$ xuống $\qty{2}{t}$. Khi đó $\Delta v = (\qty{2.6}{km/s})(\ln 1{,}75 + \ln 5{,}5) = \qty{5.89}{km/s}$. Hai tầng $\qty{15}{t}$ và $\qty{5}{t}$ cho $\qty{6.28}{km/s}$, như trên @fig:staging.

(b) Gọi khối lượng tầng thứ nhất là $s$, tính bằng tấn. Nó đốt từ $21$ xuống $21 - 0{,}9 s$ rồi bỏ lại $0{,}1 s$. Tầng thứ hai, khối lượng $20 - s$, đốt từ $21 - s$ xuống $21 - s - 0{,}9(20 - s)$. Cộng hai số hạng $u\ln(m_0/m_1)$ rồi thử các giá trị của $s$ từ 1 đến 19 với bước 0,1. Tốc độ lớn nhất, $\qty{6.32}{km/s}$, đạt được tại $s = \qty{16.4}{t}$. Tầng thứ nhất tốt nhất lớn hơn nhiều so với tầng thứ hai, giống như ở các tên lửa thật.
:::

::: answer exr:saturn-v-stage
(a) Khoảng $\qty{1.1}{km/s}$. (b) Khoảng $\qty{2.8}{km/s}$, lớn hơn 7 phần trăm so với ở mực nước biển.
:::

::: solution exr:saturn-v-stage
(a) Trên mỗi đoạn, $\gamma$ là hàm bậc nhất của $t$, và $\gamma$ giảm một lượng $\lvert\Delta\gamma\rvert$ trong thời gian $\Delta t$. Khi đó $\int\sin\gamma\,\mathrm{d}t = (\Delta t/\lvert\Delta\gamma\rvert)(\cos\gamma_\text{end} - \cos\gamma_\text{start})$, với góc tính bằng radian. Đoạn thứ nhất kéo dài $\qty{134.9}{s}$ và quay được $\qty{1.170}{rad}$; nó cho $\qty{106.16}{s}$. Đoạn thứ hai kéo dài $\qty{26.4}{s}$ và quay được $\qty{0.0671}{rad}$; nó cho $\qty{9.47}{s}$. Tổn hao là $(\const{g})(\qty{115.6}{s}) = \qty{1.13}{km/s}$, nhỏ hơn cận $g t = \qty{1.58}{km/s}$.

(b) Độ tăng tốc độ đo được là $\qty{2764.1}{m/s} - \qty{408}{m/s} = \qty{2356}{m/s}$. Tính cả tổn hao do trọng lực, phương trình tên lửa phải cho $2356 + 1134 = \qty{3490}{m/s}$. Lôgarit của tỉ số khối lượng là 1,254, nên $u = \qty{3490}{m/s}/1{,}254 = \qty{2.78}{km/s}$. Giá trị này lớn hơn 7 phần trăm so với ở mực nước biển: trong không khí loãng, động cơ F-1 cho lực đẩy trên mỗi kilôgam khí lớn hơn, như thể nó phụt khí nhanh hơn. Lực cản, mà ta đã bỏ qua, sẽ làm giá trị $u$ cần thiết còn lớn hơn một chút.
:::

::: answer exr:lab-run-one
(a) $-\qty{0.050}{kg m/s}$ với xe A và $+\qty{0.043}{kg m/s}$ với xe B; chúng triệt tiêu nhau trong phạm vi một độ bất định tổng hợp. (b) Khoảng $\qty{4}{N}$. (c) Khoảng 52 phần trăm.
:::

::: solution exr:lab-run-one
(a) $\Delta p_A = (\qty{0.152}{kg})(0{,}32 - 0{,}65)\ \mathrm{m/s} = -\qty{0.050}{kg m/s}$ và $\Delta p_B = (\qty{0.148}{kg})(0{,}32 - 0{,}03)\ \mathrm{m/s} = +\qty{0.043}{kg m/s}$. Tổng của chúng, $-\qty{0.007}{kg m/s}$, chính là tổng động lượng sau trừ tổng động lượng trước, $0{,}096 - 0{,}103$ trong bảng của bài thực hành. Độ bất định của hiệu này là $\sqrt{0{,}004^2 + 0{,}006^2} = \qty{0.007}{kg m/s}$. Vậy hai độ biến thiên bằng nhau và ngược chiều trong phạm vi một độ bất định tổng hợp, đúng như định luật 3 Newton.

(b) Lực trung bình lên mỗi xe là độ biến thiên động lượng của nó chia cho thời gian. Lấy trung bình của hai độ lớn, $F \approx (\qty{0.046}{kg m/s})/(\qty{0.012}{s}) = \qty{3.9}{N}$, khoảng $\qty{4}{N}$. Đó là trọng lượng của $\qty{0.4}{kg}$, lớn hơn trọng lượng của cả hai xe cộng lại.

(c) Trước: $\tfrac12(\qty{0.152}{kg})(\qty{0.65}{m/s})^2 + \tfrac12(\qty{0.148}{kg})(\qty{0.03}{m/s})^2 = \qty{0.0322}{J}$. Sau: $\tfrac12(\qty{0.300}{kg})(\qty{0.32}{m/s})^2 = \qty{0.0154}{J}$. Hai xe mất $\qty{0.0168}{J}$, tức 52 phần trăm động năng. Phần này đi vào đất nặn, vốn bị biến dạng luôn, và thành nhiệt.
:::

::: answer exr:best-burn-rate
(c) Khoảng $\qty{660}{km}$ theo mô hình này.
:::

::: hint exr:best-burn-rate
Ở câu (a), viết khối lượng dưới dạng $m = m_0 - b t$ với $b = (m_0 - m_1)/t_b$, rồi lấy tích phân $v(t) = u\ln(m_0/m) - g t$ trong suốt thời gian đốt. Phép đổi biến $m = m_0 - b t$ đưa tích phân của $\ln(m_0/m)$ về một tích phân quen thuộc. Ở câu (b), giai đoạn bay theo quán tính thêm $v_1^2/2g$, với $v_1 = u\ln R - g t_b$. Cộng nó vào $h_b$: các số hạng chứa $t_b^2$ triệt tiêu, và số hạng chứa $t_b$ có thừa số $-u[R\ln R/(R - 1) - 1]$, âm với mọi $R > 1$. Khi $t_b \to 0$, độ cao bằng $(u\ln R)^2/2g$. Ở câu cuối, hãy nghĩ đến gia tốc mà tên lửa và phi hành đoàn chịu được, đến lực cản ở tốc độ lớn trong không khí đặc, và đến $g$ ở độ cao hàng trăm kilômét.
:::

::: answer exr:falling-chain
Ngay trước khi mắt xích cuối cùng chạm đĩa, cân chỉ $3 M g$; ngay sau đó, cân chỉ $M g$.
:::

::: hint exr:falling-chain
Các mắt xích phía trên đĩa rơi tự do, nên sau khi rơi được $x$ chúng có tốc độ $v = \sqrt{2 g x}$. Đặt $\lambda = M/L$. Trong thời gian $\mathrm{d}t$, một đoạn dài $v\,\mathrm{d}t$ chạm đĩa và dừng lại, nên đĩa lấy đi động lượng $\lambda v\,\mathrm{d}t \cdot v$. Việc này cần lực $\lambda v^2 = 2\lambda g x$, giống như với tia nước ở @eq:jet-force. Cộng thêm trọng lượng $\lambda g x$ của phần xích đã nằm trên đĩa.
:::
