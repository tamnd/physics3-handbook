---
title: Gương cầu
source: content/E3-optics/03-lenses-mirrors/04-lns-mirrors.md
source_hash: "eb548d2b"
translator: agent
reviewed_by: ""
---

Gương cạo râu làm khuôn mặt trông to hơn, còn gương chiếu hậu bên hông ô tô làm con đường phía sau trông xa hơn. Cả hai đều là gương cầu. Gương cầu gom các tia lại bằng phản xạ, nên nó có tiêu điểm như thấu kính. Nó cũng tuân theo công thức thấu kính mỏng, chỉ đổi một dấu.

## Tiêu điểm của gương cầu lõm

Xét một gương cầu lõm, cong như mặt trong của cái thìa, có tâm $C$ ở phía trước gương. Ánh sáng từ bên trái tới gương. Tia song song với trục ở độ cao $h$ gặp gương tại điểm có pháp tuyến đi qua $C$ (@fig:lns-concave). Tia phản xạ cắt trục ở đâu? Pháp tuyến hợp với trục góc $\varphi \approx h/|R|$. Theo định luật phản xạ, tia phản xạ hợp với trục góc $2\varphi$. Vì vậy nó cắt trục ở trước gương một khoảng $h/(2\varphi) = |R|/2$. Điều này đúng với mọi tia cận trục. Vậy các tia song song gặp nhau tại tiêu điểm $F$, ở chính giữa gương và $C$.

::: figure fig:lns-concave {fig=e3-03-concave width=1}
Gương cầu lõm với tâm $C$ và tiêu điểm $F$ ở chính giữa $C$ và gương. (a) Các tia song song gần trục gặp nhau tại $F$. (b) Gương cạo râu có $f = \qty{0.25}{m}$. Khuôn mặt ở \qty{0.15}{m}, trong $F$, cho ảnh ảo ở sau gương \qty{0.375}{m}, cùng chiều và lớn gấp 2,5 lần. Các tia kéo dài ra sau gương vẽ bằng nét đứt.
:::

## Công thức gương cầu

Còn với một điểm không ở xa thì sao? Cho tia từ điểm $O$ trên trục đi lên dưới góc $\alpha$. Tia gặp gương tại điểm có pháp tuyến hợp với trục góc $\varphi$. Tia phản xạ đi xuống dưới góc $\beta$ và cắt trục tại $I$. Pháp tuyến chia đôi góc giữa hai tia, nên $\varphi - \alpha = \beta - \varphi$, hay $\alpha + \beta = 2\varphi$. Trong gần đúng cận trục, $\alpha \approx h/s_\mathrm{o}$, $\beta \approx h/s_\mathrm{i}$ và $\varphi \approx h/|R|$. Độ cao lại bị giản ước, và $1/s_\mathrm{o} + 1/s_\mathrm{i} = 2/|R|$.

Gương gửi ánh sáng trở lại bên trái, phía có vật. Vì vậy ảnh thật nằm trước gương, và ở đó $s_\mathrm{i}$ dương. Với quy tắc này, gương tuân theo công thức thấu kính mỏng,
$$ \frac{1}{s_\mathrm{o}} + \frac{1}{s_\mathrm{i}} = \frac{1}{f} , \qquad f = -\frac{R}{2} . $$ {#eq:lns-mirror}
Gương cầu lõm có tâm ở bên trái, nên $R < 0$ và $f > 0$, giống thấu kính hội tụ. Gương cầu lồi có $R > 0$ và $f < 0$, giống thấu kính phân kì. Với cả hai, độ lớn của tiêu cự là $|R|/2$. Giá trị $s_\mathrm{i}$ âm cho biết ảnh ảo ở sau gương. Số phóng đại là $m = -s_\mathrm{i}/s_\mathrm{o}$, như với thấu kính.

Các tia đặc biệt thay đổi đôi chút. Tia song song với trục phản xạ qua $F$, và tia qua $F$ phản xạ song song với trục. Tia qua $C$ gặp gương theo pháp tuyến và quay ngược trở lại. Tia tới đỉnh gương phản xạ dưới cùng góc, ở phía bên kia trục.

Gương cầu lõm cho ba trường hợp như thấu kính hội tụ. Vật ở xa ngoài $C$ cho ảnh thật nhỏ gần $F$, lộn ngược. Kính thiên văn thu ánh sáng sao theo cách này. Đèn pha ô tô và đèn pin dùng các tia theo chiều ngược lại: bóng đèn đặt tại $F$ phát ra chùm song song. Vật ở trong $F$ cho ảnh ảo, cùng chiều và lớn hơn. Với gương cạo râu trên @fig:lns-concave (b), có $f = \qty{0.25}{m}$ và khuôn mặt ở \qty{0.15}{m}, $1/s_\mathrm{i} = 1/0{,}25 - 1/0{,}15$ cho $s_\mathrm{i} = -\qty{0.375}{m}$. Vậy ảnh nằm sau gương, với $m = 0{,}375/0{,}15 = +2{,}5$.

## Gương cầu lồi

Vì sao gương ở góc cửa hàng và trên ô tô lại cong ra ngoài? Với gương cầu lồi, $f < 0$, nên @eq:lns-mirror cho $s_\mathrm{i} < 0$ với mọi vật thật. Ảnh là ảnh ảo, cùng chiều và nhỏ hơn vật, nằm giữa gương và $F$, ở sau gương (@fig:lns-convex). Một gương cầu lồi nhỏ cho thấy một vùng rộng: cả một làn xe, hay cả một lối đi trong cửa hàng.

::: figure fig:lns-convex {fig=e3-03-convex width=0.85}
Gương cầu lồi có $f = -\qty{0.60}{m}$. Tiêu điểm $F$ và tâm $C$ nằm sau gương. Tia song song với trục phản xạ như thể đi ra từ $F$, và tia hướng tới $C$ quay ngược trở lại. Kéo dài ngược lại (nét đứt), chúng gặp nhau tại đỉnh của ảnh ảo ở sau gương, cùng chiều và nhỏ hơn vật. Không theo tỉ lệ.
:::

::: example ex:lns-car-mirror (Ô tô trong gương chiếu hậu)
Gương chiếu hậu bên hông ô tô là gương cầu lồi có $f = -\qty{0.60}{m}$. Một ô tô phía sau cách gương \qty{10}{m}, và mắt người lái cách gương \qty{1.0}{m}. Tìm ảnh và số phóng đại. Chiếc ô tô trông xa bao nhiêu?

*Ước lượng.* Ô tô ở xa ngoài $|f|$, nên ảnh của nó nằm gần $F$, ở sau gương khoảng \qty{0.6}{m}. Số phóng đại vào khoảng $0{,}6/10 = 0{,}06$.

*Lời giải.* @eq:lns-mirror cho $1/s_\mathrm{i} = 1/(-0{,}60) - 1/10 = -\qty{1.767}{m^{-1}}$, nên $s_\mathrm{i} = -\qty{0.566}{m}$. Số phóng đại là $m = 0{,}566/10 = +0{,}0566$. Ảnh cùng chiều, cao bằng $0{,}0566$ lần ô tô, và cách mắt $1{,}0 + 0{,}566 = \qty{1.566}{m}$. Với ô tô cao $h$, ảnh chiếm góc $0{,}0566\,h/1{,}566 = h/(\qty{27.7}{m})$ ở mắt. Nhìn trực tiếp, ô tô chiếm góc này khi ở cách \qty{27.7}{m}. Trong gương phẳng, ô tô sẽ trông cách $10 + 1{,}0 = \qty{11}{m}$.

*Kiểm tra.* Mắt đoán khoảng cách tới một chiếc ô tô quen thuộc theo độ lớn của nó. Vì vậy chiếc ô tô trông như cách khoảng \qty{28}{m}, trong khi theo đường đi của ánh sáng nó chỉ cách \qty{11}{m}. Vì lí do này, một số gương ghi dòng chữ "vật trong gương ở gần hơn so với vẻ ngoài".
:::

::: check chk:lns-mirrors
1. Một gương cầu lõm có $R = -\qty{0.40}{m}$. Tìm tiêu cự, và ảnh của ngọn đèn đặt trước gương \qty{0.60}{m}.
2. Đèn pin đặt bóng đèn tại tiêu điểm của gương cầu lõm. Cái gì ló ra khỏi đèn pin?
3. Vì sao gương cầu lồi cho ảnh ảo của mọi vật thật?
4. Bạn đứng trước một quả cầu gương bán kính \qty{0.10}{m} một khoảng \qty{0.50}{m}. Tìm khoảng cách ảnh và số phóng đại.
5. Khuôn mặt phải ở đâu trước gương cầu lõm có $f = \qty{0.25}{m}$ để cho ảnh cùng chiều, lớn gấp ba lần?
:::
