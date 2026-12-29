---
title: "Ảnh điện: góc và quả cầu"
source: content/E4-electrodynamics/01-boundary-values/02-bnd-images.md
source_hash: "fadee356"
translator: agent
reviewed_by: ""
---

Một điện tích $q$ ở độ cao $h$ phía trên một mặt phẳng kim loại nối đất có điện trường của $q$ cộng với điện trường của một điện tích $-q$ ở độ sâu $h$, gọi là ảnh của nó (@eq:cap-image). Cặp điện tích này cho $V = 0$ trên mặt phẳng và $V \to 0$ ở xa, nên theo @thm:bnd-first nó cho thế phía trên mặt phẳng, và không gì khác cho được. Điện tích bị kéo vào mặt phẳng tổng cộng bằng $-q$, dày nhất ngay dưới điện tích (@eq:cap-induced), và nó hút điện tích với lực $q^2/(4\pi\varepsilon_0(2h)^2)$, chính là lực của ảnh (@eq:cap-image-force). F4 đã tìm ra cùng đáp số từ hàm Green của nửa không gian (@eq:grn-image). Phương pháp dùng được mỗi khi vài điện tích đặt ngoài miền làm cho biên thành một mặt đẳng thế. Mục này tìm các điện tích đó cho một góc và cho một quả cầu.

## Một góc

Hai tấm nối đất gặp nhau theo góc vuông dọc theo trục $z$, và một điện tích $q$ nằm giữa chúng tại $(x_0, y_0)$. Ảnh của $q$ qua tấm $x = 0$ là $-q$ tại $(-x_0, y_0)$. Ảnh này làm tấm $x = 0$ thành mặt đẳng thế, nhưng tấm $y = 0$ thì chưa. Lấy đối xứng cả hai điện tích qua $y = 0$: được $-q$ tại $(x_0, -y_0)$ và $+q$ tại $(-x_0, -y_0)$. Bốn điện tích giờ nằm ở bốn đỉnh một hình chữ nhật, với dấu xen kẽ khi đi vòng quanh. Mỗi tấm là một đường đối xứng gương với các điện tích trái dấu ở hai bên, nên mỗi tấm ở thế $V = 0$. Ba ảnh là đủ (@fig:bnd-corner (a)).

Cách làm ấy dùng được cho mọi góc $\pi/n$ với $n$ nguyên. Lấy đối xứng $q$ qua mỗi tấm, rồi lấy đối xứng các ảnh qua các tấm một lần nữa, và cứ thế tiếp tục. Các ảnh nằm trên một đường tròn quanh cạnh góc, với dấu xen kẽ, và sau $2n - 1$ ảnh thì chuỗi đối xứng khép lại đúng vào $q$. Với góc $60°$ có năm ảnh (@fig:bnd-corner (b)). Với góc không có dạng $\pi/n$, chuỗi đối xứng không khép lại, hoặc có một ảnh rơi vào trong miền, nơi nó sẽ thêm vào một điện tích không hề có. Khi đó phương pháp thất bại, và trường gần cạnh góc cần đến các phép biến hình bảo giác của F4 (@sec:anf-edges). Gần cạnh của một góc $\beta$, thế tăng như $r^{\pi/\beta}$, nên trong góc vuông điện trường và điện tích cảm ứng triệt tiêu ở cạnh góc, theo $r$. Điện tích trên các tấm dồn lại gần chân đường vuông góc hạ từ $q$ xuống mỗi tấm và thưa dần về phía cạnh góc.

::: figure fig:bnd-corner {fig=e4-01-corner width=1 interactive=bnd-corner}
Ảnh điện trong một góc nối đất. (a) Một góc vuông với điện tích $q$ (màu nhấn) tại $(1; 1{,}5)$ và ba ảnh (vòng tròn rỗng) mang dấu $-$, $+$, $-$ quanh một hình chữ nhật. Các đường đẳng thế của bốn điện tích được vẽ bên trong góc; hai tấm là mặt đẳng thế $V = 0$. (b) Một góc $60°$ với năm ảnh trên một đường tròn quanh cạnh góc, dấu xen kẽ nhau. Các ảnh ngoài miền được vẽ mờ, cùng các đường nét đứt của phép đối xứng. Trong hình động, các thanh trượt đặt góc $180°/n$ và vị trí của điện tích; các ảnh, các đường đẳng thế và lực hút lên điện tích thay đổi theo.
:::

Lực lên $q$ là lực của các ảnh. Đặt $q$ cách cả hai tấm của góc vuông một khoảng $d$. Hai ảnh $-q$ ở khoảng cách $2d$, mỗi ảnh dọc một trục, còn ảnh $+q$ ở khoảng cách $2\sqrt{2}\,d$ theo đường chéo qua góc. Lực hướng về cạnh góc và có độ lớn
$$ F = \frac{q^2}{4\pi\varepsilon_0 d^2}\left(\frac{2}{4}\cos 45° - \frac{1}{8}\right) = 0.229\,\frac{q^2}{4\pi\varepsilon_0 d^2} . $$
Hai tấm ở xa nhau, mỗi tấm hút bằng ảnh riêng của nó, sẽ cho $\sqrt{2}/4 = 0{,}354$ trong ngoặc. Góc hút yếu hơn, vì ảnh thứ ba đẩy. Mỗi tấm bị điện tích của tấm kia tác động, nên điện tích cảm ứng không phải là tổng các điện tích mà từng tấm giữ khi đứng riêng. Với $q = \qty{1}{nC}$ ở $d = \qty{1}{cm}$, lực bằng \qty{20.5}{\micro N}.

## Quả cầu nối đất

Một quả cầu kim loại nối đất bán kính $a$ có tâm ở gốc toạ độ, và một điện tích $q$ cách tâm một khoảng $d > a$. F4 đã tìm ra ảnh từ chuỗi đa thức Legendre (@ex:lgd-image). Sau đây là phép kiểm tra trực tiếp.

::: derivation der:bnd-sphere-image (Ảnh trong quả cầu) {lean="none: the algebra of the two distances is not in physics3-lean yet; it is asked for"}
Đặt ảnh $q'$ trên đường nối tâm với $q$, cách tâm một khoảng $b = a^2/d$. Lấy một điểm P bất kì trên mặt cầu, hợp với đường đó một góc $\theta$. Khoảng cách từ P tới $q$ và tới ảnh là $r_1$ và $r_2$, với
$$ r_1^2 = a^2 + d^2 - 2ad\cos\theta , \qquad r_2^2 = a^2 + b^2 - 2ab\cos\theta = \frac{a^2}{d^2}\left(d^2 + a^2 - 2ad\cos\theta\right) = \frac{a^2}{d^2}\,r_1^2 . $$
Vậy $r_2/r_1 = a/d$ tại mọi điểm của mặt cầu, và $q/r_1 + q'/r_2 = 0$ ở đó nếu
$$ q' = -\frac{a}{d}\,q , \qquad b = \frac{a^2}{d} . $$ {#eq:bnd-sphere-image}
:::

Ảnh nằm trong quả cầu và nhỏ hơn $q$. Bên ngoài quả cầu, $q$ và $q'$ cho thế, theo @thm:bnd-first. Điện tích trên quả cầu bằng $q'$, theo định luật Gauss áp cho một mặt bao quanh quả cầu: toàn bộ thông lượng kết thúc trên quả cầu là thông lượng của ảnh. Vậy quả cầu nối đất nhận từ đất điện tích $-qa/d$, có độ lớn nhỏ hơn $q$, vì một số đường sức từ $q$ không gặp quả cầu mà đi ra xa. Lực lên $q$ là lực hút của ảnh,
$$ F = \frac{q\,q'}{4\pi\varepsilon_0(d - b)^2} = -\frac{q^2\,a\,d}{4\pi\varepsilon_0\left(d^2 - a^2\right)^2} . $$ {#eq:bnd-sphere-force}
Ở xa, lực giảm như $1/d^3$, nhanh hơn lực giữa hai điện tích, vì điện tích cảm ứng nhỏ dần như $a/d$. Ở gần, khi khe hở $g = d - a$ nhỏ hơn $a$ nhiều, lực trở thành $-q^2/(4\pi\varepsilon_0(2g)^2)$, đúng là lực hút của một mặt phẳng.

## Quả cầu cô lập

Giờ cắt dây nối đất, để quả cầu giữ điện tích $Q$ của nó. Riêng ảnh $q'$ sẽ cho quả cầu điện tích $q'$ và thế bằng không. Thêm một ảnh thứ hai $Q - q'$ ở tâm. Một điện tích ở tâm giữ cho quả cầu vẫn là mặt đẳng thế, vì mọi điểm trên mặt cầu đều cách tâm một khoảng $a$, và nó đưa tổng điện tích về $Q$. Theo @thm:bnd-second, điện tích $q$ và hai ảnh cho điện trường bên ngoài quả cầu cô lập. Thế của quả cầu giờ bằng $(Q - q')/(4\pi\varepsilon_0a) = (Q + qa/d)/(4\pi\varepsilon_0 a)$.

Quả cầu trung hoà, $Q = 0$, mang $-qa/d$ tại điểm $b$ và $+qa/d$ tại tâm (@fig:bnd-sphere (a)). Ảnh gần ở gần $q$ hơn, nên lực hút thắng. Lực lên $q$ bằng
$$ F = -\frac{q^2}{4\pi\varepsilon_0}\left(\frac{a\,d}{(d^2 - a^2)^2} - \frac{a}{d^3}\right) = -\frac{q^2}{4\pi\varepsilon_0}\,\frac{a^3\left(2d^2 - a^2\right)}{d^3\left(d^2 - a^2\right)^2} . $$ {#eq:bnd-neutral-force}
Ở xa, lực trở thành $-2q^2a^3/(4\pi\varepsilon_0 d^5)$. Một vật dẫn trung hoà hút điện tích dù điện tích mang dấu nào. Đó là cách chiếc lược hút các mẩu giấy vụn, và Chương 2 tìm ra cùng quy luật $1/d^5$ cho lưỡng cực mà điện trường của $q$ gây ra trong một vật nhỏ.

::: figure fig:bnd-sphere {fig=e4-01-sphere width=1}
Một điện tích gần quả cầu cô lập. (a) Quả cầu trung hoà bán kính $a$ với điện tích $q$ (màu nhấn) ở $d = 2{,}5a$. Ảnh $-qa/d$ nằm tại $a^2/d$ và ảnh $+qa/d$ nằm ở tâm (vòng tròn rỗng). Các đường đẳng thế của ba điện tích được vẽ bên ngoài; mặt cầu là một trong số đó. (b) Lực $F$ lên $q$ theo đơn vị $F_0 = q^2/(4\pi\varepsilon_0a^2)$, theo $d/a$, cho quả cầu nối đất (màu mực), quả cầu trung hoà (nét đứt) và quả cầu mang điện tích $Q = q$ (màu nhấn). Lực dương là lực đẩy. Quả cầu tích điện đẩy khi ở xa và hút khi gần hơn $d/a = 1{,}618$ (chấm).
:::

Quả cầu mang $Q$ cùng dấu với $q$ thì đẩy khi ở xa, nơi điện tích ở tâm thắng thế. Nhưng ảnh gần lớn lên không giới hạn khi $q$ tiến lại gần, nên mọi quả cầu tích điện đều hút một điện tích đến đủ gần. Với $Q = q$, lực bằng không tại $d = 1{,}618\,a$, tỉ lệ vàng, và gần hơn thế thì quả cầu hút (@fig:bnd-sphere (b)). Vì vậy một vật tích điện vẫn nhặt được một hạt bụi tích điện cùng dấu, khi hạt bụi đã ở sát mặt nó.

::: example ex:bnd-sphere (Điện tích gần một quả cầu nhỏ)
Một quả cầu kim loại bán kính $a = \qty{2.0}{cm}$ ở gần một điện tích $q = \qty{1.0}{nC}$, khoảng cách từ điện tích tới tâm là $d = \qty{5.0}{cm}$. Tìm lực lên điện tích khi quả cầu nối đất, khi nó cô lập và trung hoà, và điện tích $Q$ mà quả cầu cần có để lực bằng không.

*Ước lượng.* Một mặt phẳng cách $d - a = \qty{3}{cm}$ sẽ hút với lực $q^2/(4\pi\varepsilon_0(\qty{6}{cm})^2) = \qty{2.5}{\micro N}$. Quả cầu nhỏ hơn mặt phẳng, nên nó hút yếu hơn, và quả cầu trung hoà còn hút yếu hơn nữa.

*Lời giải.* Ảnh là $q' = -qa/d = \qty{-0.40}{nC}$ cách tâm $b = a^2/d = \qty{0.80}{cm}$, cách $q$ \qty{4.2}{cm}. Khi nối đất, lực là lực hút của $q'$:
$$ F = \frac{\qty{8.99e9}{N m^2/C^2} \times \qty{1.0e-9}{C} \times \qty{0.40e-9}{C}}{(\qty{0.042}{m})^2} = \qty{2.04}{\micro N} . $$
Khi cô lập và trung hoà, tâm mang $+\qty{0.40}{nC}$ ở khoảng cách \qty{5.0}{cm}, đẩy với lực \qty{1.44}{\micro N}, và lực hút tổng hợp bằng \qty{0.60}{\micro N}, đúng như @eq:bnd-neutral-force cho. Để lực bằng không, tâm phải mang điện tích đẩy với lực \qty{2.04}{\micro N}, tức là \qty{0.567}{nC}. Trong đó \qty{0.40}{nC} cân bằng với ảnh, nên $Q = \qty{0.167}{nC}$.

*Kiểm tra.* Lực lên điện tích cảm ứng phải có cùng độ lớn. Mỗi mảnh nhỏ của quả cầu nối đất chịu lực kéo $\sigma^2/2\varepsilon_0$ trên một đơn vị diện tích, hướng ra ngoài theo pháp tuyến. Với $\sigma$ từ @eq:lgd-image-sigma, từ \qty{-3.09e-7}{C/m^2} ở phía gần tới \qty{-2.44e-8}{C/m^2} ở phía xa, tổng trên cả mặt cầu theo phương trục cho \qty{2.04}{\micro N} hướng về $q$. Quy luật ở xa $2q^2a^3/(4\pi\varepsilon_0d^5)$ cho \qty{0.46}{\micro N} với quả cầu trung hoà, thấp hơn 23 phần trăm ở $d = 2{,}5a$.
:::

Các ảnh không chỉ là một mẹo tính. Mỗi ảnh cho biết điện tích cảm ứng nằm ở đâu và có bao nhiêu, và lực lên vật dẫn là lực lên điện tích đó. Chương 5 tìm ra cùng lực ấy từ ứng suất của trường trên mặt vật, và phép kiểm tra ở trên là cái nhìn đầu tiên về điều đó.

::: check chk:bnd-images
1. Vì sao phương pháp ảnh không dùng được cho một góc $120°$?
2. Một điện tích ở cách một quả cầu nối đất $d = 3a$. Bao nhiêu phần đường sức của nó kết thúc trên quả cầu?
3. Trong @ex:bnd-sphere, quả cầu cô lập và mang $Q = \qty{1.0}{nC}$. Nó hút hay đẩy điện tích ở $d = \qty{5.0}{cm}$? Ở $d$ bằng bao nhiêu thì lực đổi dấu?
:::
