---
title: Điện môi tuyến tính
source: content/E4-electrodynamics/03-fields-in-matter/03-fim-linear.md
source_hash: "97aca115"
translator: agent
reviewed_by: ""
---

Trong phần lớn các chất, ở những điện trường thấp hơn nhiều so với ngưỡng đánh thủng, vectơ phân cực tỉ lệ với điện trường và cùng hướng với nó. Mục này lấy quy tắc đó, biến các bài toán điện môi thành các bài toán biên của Chương 1, và giải bài toán một tấm, một hình trụ, một quả cầu và một hốc trong điện trường đều. Mục này kết thúc bằng năng lượng của một điện môi và lực kéo điện môi vào trong tụ điện.

## Môi trường tuyến tính

Một **môi trường tuyến tính** có vectơ phân cực tỉ lệ với điện trường tại cùng điểm,
$$ \mathbf{P} = \varepsilon_0\chi_\mathrm{e}\mathbf{E} , \qquad \mathbf{D} = \varepsilon_0\varepsilon_\mathrm{r}\mathbf{E} = \varepsilon\mathbf{E} , \qquad \varepsilon_\mathrm{r} = 1 + \chi_\mathrm{e} , $$ {#eq:fim-linear}
với độ cảm điện $\chi_\mathrm{e}$ của E1 (@eq:cap-chi) và độ điện thẩm $\varepsilon = \varepsilon_0\varepsilon_\mathrm{r}$. Độ điện thẩm tương đối $\varepsilon_\mathrm{r}$ chính là hằng số điện môi $\kappa$ của E1. Quy tắc như đã viết giả thiết ba điều. $\mathbf{P}$ tỉ lệ với $\mathbf{E}$ (tuyến tính), nó cùng hướng với $\mathbf{E}$ dù điện trường hướng thế nào (đẳng hướng), và $\varepsilon_\mathrm{r}$ như nhau tại mọi điểm của chất (đồng nhất). Một tinh thể thạch anh là tuyến tính nhưng không đẳng hướng, còn một chất sắt điện thì hoàn toàn không tuyến tính. Trong sách này, "tuyến tính" có nghĩa là cả ba điều, trừ khi một mục nói khác.

Trong một môi trường tuyến tính, điện tích liên kết đi theo điện tích tự do. Với $\mathbf{P} = (\chi_\mathrm{e}/\varepsilon_\mathrm{r})\mathbf{D}$ và @eq:fim-gauss-d,
$$ \rho_\mathrm{b} = -\nabla\cdot\mathbf{P} = -\frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r}}\,\rho_\mathrm{f} . $$
Ở nơi không có điện tích tự do thì trong khối cũng không có điện tích liên kết, và thế thoả mãn phương trình Laplace bên trong mỗi chất. Khi đó toàn bộ điện tích liên kết nằm trên các mặt. Ở một mặt phân cách không có điện tích tự do, @eq:fim-boundary trở thành hai điều kiện cho thế:
$$ V_1 = V_2 , \qquad \varepsilon_1\frac{\partial V_1}{\partial n} = \varepsilon_2\frac{\partial V_2}{\partial n} . $$ {#eq:fim-potential-boundary}
Đây là các bài toán biên của Chương 1, với một điều kiện mới thay cho thế cho trước, và định lí duy nhất cũng đúng với chúng (@sec:bnd-uniqueness).

## Một tấm và một hình trụ trong điện trường đều

Một tấm rộng trong điện trường đều $E_0$ cho hai trường hợp đơn giản nhất. Khi điện trường vuông góc với tấm, $D_\perp$ liên tục, nên điện trường bên trong là $E_0/\varepsilon_\mathrm{r}$, kết quả của E1. Khi điện trường dọc theo tấm, $E_\parallel$ liên tục, nên điện trường bên trong là $E_0$, và tấm hoàn toàn không làm thay đổi nó. Một vật có hình dạng bất kì khác nằm giữa hai trường hợp này. Điện trường bên trong nó phụ thuộc vào việc bao nhiêu điện tích liên kết của nó quay mặt về phía điện trường.

Một hình trụ dài vuông góc với điện trường là trường hợp mà Chương 1 đã giải cho dòng điện trong nước (@eq:bnd-contrast). Với độ điện thẩm thay cho độ dẫn điện, điện trường bên ngoài mang thừa số $K = (\varepsilon_1 - \varepsilon_2)/(\varepsilon_1 + \varepsilon_2)$, cho một hình trụ có $\varepsilon_1$ nằm trong một môi trường có $\varepsilon_2$. Điện trường bên trong hình trụ là đều, bằng $(1 - K)E_0$. Với một hình trụ trong không khí, giá trị này là $2E_0/(\varepsilon_\mathrm{r} + 1)$, về dạng thì nằm giữa tấm vuông góc với điện trường và tấm dọc theo điện trường.

## Quả cầu điện môi

::: derivation der:fim-dielectric-sphere (Quả cầu điện môi trong điện trường đều)
Một quả cầu bán kính $a$ và độ điện thẩm tương đối $\varepsilon_\mathrm{r}$ nằm trong chân không, trong điện trường $E_0\hat{\mathbf{z}}$. Cả bên trong lẫn bên ngoài, $V$ thoả mãn phương trình Laplace. Ở xa, $V \to -E_0r\cos\theta$, còn bên trong, $V$ phải hữu hạn ở tâm. Các nghiệm của Chương 1 có cùng sự phụ thuộc vào góc (@sec:bnd-spheres) là
$$ V_\text{in} = -Ar\cos\theta , \qquad V_\text{out} = -E_0r\cos\theta + \frac{B\cos\theta}{r^2} . $$
Tại $r = a$, $V_\text{in} = V_\text{out}$ cho $Aa = E_0a - B/a^2$. Điều kiện cho đạo hàm theo pháp tuyến, $\varepsilon_\mathrm{r}\,\partial V_\text{in}/\partial r = \partial V_\text{out}/\partial r$, cho $\varepsilon_\mathrm{r}A = E_0 + 2B/a^3$. Kết hợp hai điều kiện ta được
$$ \mathbf{E}_\text{in} = \frac{3}{\varepsilon_\mathrm{r} + 2}\,\mathbf{E}_0 , \qquad \mathbf{p} = 4\pi\varepsilon_0a^3\,\frac{\varepsilon_\mathrm{r} - 1}{\varepsilon_\mathrm{r} + 2}\,\mathbf{E}_0 , $$ {#eq:fim-dielectric-sphere}
trong đó $\mathbf{p} = 4\pi\varepsilon_0B\hat{\mathbf{z}}$ là mômen của số hạng lưỡng cực bên ngoài.
:::

Điện trường bên trong là đều, và vectơ phân cực cũng vậy, $\mathbf{P} = \varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}_\text{in}$. Kết quả này phù hợp với @sec:fim-polarization. Một quả cầu có $\mathbf{P}$ đều tạo ra điện trường $-\mathbf{P}/3\varepsilon_0$ bên trong, nên điện trường bên trong là $\mathbf{E}_0 - \mathbf{P}/3\varepsilon_0$, và với $\mathbf{P} = \varepsilon_0(\varepsilon_\mathrm{r} - 1)\mathbf{E}_\text{in}$, ta lại được @eq:fim-dielectric-sphere. Mômen bằng $\tfrac43\pi a^3\mathbf{P}$, đúng như @eq:fim-sphere-out đòi hỏi.

Đây là câu trả lời cho câu hỏi ở phần mở đầu (@fig:fim-predict). Một quả cầu thuỷ tinh có $\varepsilon_\mathrm{r} = 6$ có điện trường $3E_0/8$ ở tâm, chứ không phải $E_0/6$. Một tấm vuông góc với điện trường mang toàn bộ điện tích liên kết trên hai mặt quay về phía điện trường, và triệt tiêu năm phần sáu điện trường. Một quả cầu mang điện tích liên kết dưới dạng $P\cos\theta$, yếu dần về phía xích đạo, nên triệt tiêu ít hơn. Khi $\varepsilon_\mathrm{r}$ tăng, điện trường bên trong giảm dần về không và mômen tăng dần tới $4\pi\varepsilon_0a^3E_0$, độ phân cực hoá của quả cầu dẫn điện ở @eq:bnd-polarizability (@fig:fim-dielectric-sphere). Một giọt nước, với $\varepsilon_\mathrm{r} = 78$, giữ lại chưa tới 4 % điện trường bên trong, và về phương diện này gần như là một vật dẫn. Ở hai cực của giọt nước, điện trường bên ngoài bằng $3\varepsilon_\mathrm{r}E_0/(\varepsilon_\mathrm{r} + 2) = 2{,}93E_0$.

::: figure fig:fim-dielectric-sphere {fig=e4-03-dielectric-sphere width=1}
Một quả cầu điện môi trong điện trường đều $E_0$ hướng lên. (a) Các đường sức của $\mathbf{E}$ với $\varepsilon_\mathrm{r} = 6$: bên ngoài, chúng dồn về hai cực, còn bên trong, chúng chạy thẳng và thưa, với điện trường $3E_0/8$. (b) Điện trường bên trong, theo đơn vị $E_0$, theo $\varepsilon_\mathrm{r}$ trên thang logarit từ 1 đến 100, cho quả cầu, $3/(\varepsilon_\mathrm{r} + 2)$, hình trụ vuông góc với điện trường, $2/(\varepsilon_\mathrm{r} + 1)$, và tấm vuông góc với điện trường, $1/\varepsilon_\mathrm{r}$. Thuỷ tinh ($\varepsilon_\mathrm{r} = 6$) và nước (78) được đánh dấu.
:::

## Một hốc trong điện môi

Lộn ngược bài toán. Một lỗ hình cầu trong một khối lớn bằng chất tuyến tính, với điện trường $\mathbf{E}_0$ trong chất ở xa lỗ, là bài toán quả cầu với vai trò đổi chỗ cho nhau. Các điều kiện vẫn như cũ khi thay $\varepsilon_\mathrm{r}$ bằng $1/\varepsilon_\mathrm{r}$, và ta được điện trường trong lỗ
$$ \mathbf{E}_\text{cav} = \frac{3\varepsilon_\mathrm{r}}{2\varepsilon_\mathrm{r} + 1}\,\mathbf{E}_0 . $$ {#eq:fim-cavity}
Điện trường trong lỗ lớn hơn trong chất, tới tối đa $3/2$ lần: 1,38 lần với thuỷ tinh và 1,49 lần với nước. Điện tích liên kết trên thành lỗ ngược với điện tích trên một quả cầu. Khi điện trường hướng lên, nó âm trên thành trên và dương trên thành dưới, và điện trường của nó bên trong cộng thêm vào $\mathbf{E}_0$.

Hai lỗ khác cho $\mathbf{E}$ và $\mathbf{D}$ một ý nghĩa mà ta có thể đo được (@fig:fim-cavity). Trong một lỗ mảnh hình kim dọc theo điện trường, các thành lỗ song song với $\mathbf{E}$, và $E_\parallel$ liên tục, nên điện trường trong lỗ là $\mathbf{E}$ của chất. Trong một lỗ phẳng mỏng vuông góc với điện trường, các mặt lỗ vuông góc với điện trường, và $D_\perp$ liên tục, nên điện trường trong lỗ là $\mathbf{D}/\varepsilon_0 = \varepsilon_\mathrm{r}\mathbf{E}$. Mỗi đại lượng $\mathbf{E}$ và $\mathbf{D}/\varepsilon_0$ là điện trường mà một đầu dò nhỏ cảm nhận được trong một lỗ có hình dạng phù hợp. Phần thứ hai của chương này dùng chính hai lỗ ấy trong một nam châm.

::: figure fig:fim-cavity {fig=e4-03-cavity width=1}
Các lỗ trong một khối điện môi có $\varepsilon_\mathrm{r} = 3$, trong điện trường đều $\mathbf{E}$ hướng lên. (a) Một lỗ hình kim dọc theo điện trường: điện trường trong lỗ là $\mathbf{E}$. (b) Một lỗ hình cầu: điện trường trong lỗ là $\tfrac97\mathbf{E}$. (c) Một lỗ hình đĩa phẳng vuông góc với điện trường: điện trường trong lỗ là $\mathbf{D}/\varepsilon_0 = 3\mathbf{E}$. Các điện tích liên kết trên thành lỗ được đánh dấu, không có điện tích nào trên thành dọc theo chiều dài của lỗ hình kim.
:::

## Năng lượng của một điện môi

Để tích điện cho một hệ, ta mang từng lượng nhỏ điện tích tự do $\delta\rho_\mathrm{f}$ từ xa tới các điểm có thế $V$. Công là $\delta W = \int V\,\delta\rho_\mathrm{f}\,\mathrm{d}V$. Với $\delta\rho_\mathrm{f} = \nabla\cdot\delta\mathbf{D}$, một phép tích phân từng phần trên toàn không gian, và $-\nabla V = \mathbf{E}$, công này trở thành
$$ \delta W = \int \mathbf{E}\cdot\delta\mathbf{D}\,\mathrm{d}V , \qquad W = \frac12\int \mathbf{D}\cdot\mathbf{E}\,\mathrm{d}V \quad \text{(môi trường tuyến tính)} . $$ {#eq:fim-energy}
Dạng thứ hai đúng khi $\mathbf{D} = \varepsilon\mathbf{E}$, vì khi đó $\mathbf{E}\cdot\delta\mathbf{D} = \tfrac12\delta(\mathbf{D}\cdot\mathbf{E})$. Trong chân không, nó là $\tfrac12\varepsilon_0E^2$ của E1. Trong một điện môi, ở cùng điện trường, nó lớn hơn $\varepsilon_\mathrm{r}$ lần. Phần thêm ấy là công để kéo giãn các phân tử hoặc để quay chúng ngược lại chuyển động nhiệt, và nó được trả lại khi bỏ điện trường đi.

## Lực kéo điện môi

Đẩy một tấm chất dẻo vào một phần trong một tụ điện đã tích điện rồi buông tay. Tấm bị kéo vào trong. Gọi $w$ là bề rộng của hai bản theo phương vuông góc với chuyển động, $d$ là khe và $L$ là chiều dài, và cho tấm, có độ điện thẩm tương đối $\varepsilon_\mathrm{r}$, lấp khe tới độ sâu $x$ (@fig:fim-pull). Hai phần là hai tụ điện đặt cạnh nhau, nên
$$ C(x) = \frac{\varepsilon_0w}{d}\,\bigl[\varepsilon_\mathrm{r}x + (L - x)\bigr] . $$
Khi một pin giữ hiệu điện thế cố định $V$, tụ điện nhận thêm năng lượng $\tfrac12V^2\,\delta C$ khi tấm đi vào một đoạn $\delta x$, trong khi pin thực hiện công $V\,\delta Q = V^2\,\delta C$, gấp đôi. Phần còn lại, $\tfrac12V^2\,\delta C$, là công thực hiện lên tấm:
$$ F = \frac12 V^2\frac{\mathrm{d}C}{\mathrm{d}x} = \frac{\varepsilon_0(\varepsilon_\mathrm{r} - 1)\,wV^2}{2d} . $$ {#eq:fim-pull}
Nếu thay vào đó giữ điện tích cố định, lực là $-\mathrm{d}(Q^2/2C)/\mathrm{d}x = (Q^2/2C^2)\,\mathrm{d}C/\mathrm{d}x$, bằng lực trên ở cùng hiệu điện thế.

Lực không phụ thuộc vào $x$, và điện trường đều nằm sâu bên trong tụ điện hoàn toàn không thể đẩy tấm theo phương ngang. Lực tác dụng ở mép hai bản, nơi điện trường phình ra ngoài. Ở đó điện trường có một thành phần dọc theo chuyển động, và thành phần này kéo tấm bị phân cực ở chỗ tấm đi qua vùng phình. Mép trước của tấm, nằm sâu giữa hai bản, ở trong điện trường đều và không chịu lực theo phương ngang nào. Chỗ phình luôn nằm ở mép hai bản, và khi tấm trượt vào, phần tấm nằm trong chỗ phình lúc nào cũng như nhau. Vì vậy lập luận năng lượng cho lực đúng mà không cần biết điện trường ở đó.

::: figure fig:fim-pull {fig=e4-03-pull width=1}
Một tấm có $\varepsilon_\mathrm{r} = 3$ nằm một phần trong một tụ điện có khe $d$, nhìn từ bên cạnh. Các đường sức phình ra ở mép phải của hai bản, và gần mép hai bản, chúng đi xiên qua phần tấm nằm ngay bên ngoài hai bản. Các điện tích liên kết ở đó chịu tác dụng của thành phần điện trường dọc theo chuyển động, và lực tổng hợp $F$ kéo tấm vào trong.
:::

::: example ex:fim-pull (Lực kéo một tấm ở 100 V)
Hai bản rộng \qty{10}{cm} đặt cách nhau \qty{1.0}{mm} ở \qty{100}{V}. Một tấm chất dẻo có $\varepsilon_\mathrm{r} = 3{,}0$, dày \qty{1.0}{mm}, nằm một phần bên trong. Tìm lực kéo tấm vào, và so sánh nó với trọng lượng của một hạt muối, khoảng \qty{0.1}{mg}.

*Ước lượng.* Mật độ năng lượng trong khe là $\tfrac12\varepsilon_0E^2$ với $E = \qty{1e5}{V/m}$, khoảng \qty{0.04}{J/m^3}. Lực là năng lượng trên một đơn vị chiều dài, nên trên tiết diện của khe, \qty{10}{cm} nhân \qty{1}{mm}, lực cỡ $\qty{0.04}{J/m^3} \times \qty{1e-4}{m^2} = \qty{4e-6}{N}$.

*Lời giải.* @eq:fim-pull cho $F = \qty{8.854e-12}{F/m} \times 2{,}0 \times \qty{0.10}{m} \times (\qty{100}{V})^2/(2 \times \qty{1.0e-3}{m}) = \qty{8.9e-6}{N}$. Trọng lượng của \qty{0.1}{mg} là \qty{9.8e-7}{N}, nên lực kéo bằng khoảng chín hạt muối.

*Kiểm tra.* @eq:fim-pull bằng mật độ năng lượng nhân với tiết diện $wd$ nhân với $\varepsilon_\mathrm{r} - 1 = 2$, đó là thừa số mà phép ước lượng đã bỏ qua. Lực kéo tăng theo $V^2$. Ở \qty{1}{kV}, nó sẽ là \qty{0.89}{mN}, với điện trường \qty{1}{MV/m} trong khe, bằng một phần ba điện trường đánh thủng không khí.
:::

## Dầu dâng lên giữa hai bản

Một chất lỏng cũng xử sự như tấm chất dẻo. Nhúng hai bản thẳng đứng vào một khay dầu và nối chúng với một nguồn cao áp. Dầu giữa hai bản dâng lên cao hơn mực bên ngoài (@fig:fim-rise). Lực trên một đơn vị bề rộng của @eq:fim-pull, trải trên khe $d$, là một áp suất $\tfrac12\varepsilon_0(\varepsilon_\mathrm{r} - 1)E^2$ với $E = V/d$. Áp suất này nâng một cột chất lỏng cao $h$ cho đến khi trọng lượng của cột trên một đơn vị diện tích, $\rho gh$, cân bằng với nó:
$$ h = \frac{\varepsilon_0(\varepsilon_\mathrm{r} - 1)E^2}{2\rho g} . $$ {#eq:fim-rise}

::: figure fig:fim-rise {fig=e4-03-rise width=1}
Hai bản thẳng đứng cách nhau \qty{2}{mm} nhúng vào một khay dầu. (a) Khi không có hiệu điện thế, dầu giữa hai bản đứng cao hơn bên ngoài một chút, do sức căng mặt ngoài kéo lên. (b) Ở \qty{1}{kV}, nó dâng thêm một đoạn $h$; độ cao được vẽ lớn hơn thực tế. Điện trường giữa hai bản là cùng một giá trị $E$ ở trên và ở dưới mặt dầu. Ở mặt thoáng, điện trường nằm dọc theo mặt và như nhau ở hai bên, nên nó không nâng dầu ở đó. Dầu bị kéo vào bởi điện trường phình ra ở mép dưới của hai bản, giống như tấm trong @fig:fim-pull.
:::

::: example ex:fim-rise (Dầu ở 1 kV)
Hai bản cách nhau \qty{2.0}{mm} nhúng vào dầu ăn có $\varepsilon_\mathrm{r} = 3{,}0$ và khối lượng riêng \qty{920}{kg/m^3}. Ở \qty{1.0}{kV}, dầu dâng lên cao bao nhiêu? Nó có thể dâng cao tới đâu trước khi không khí phía trên bị đánh thủng ở khoảng \qty{3}{MV/m}?

*Ước lượng.* Mật độ năng lượng $\tfrac12\varepsilon_0E^2$ ở \qty{5e5}{V/m} vào khoảng \qty{1}{J/m^3}, tức một áp suất \qty{1}{Pa}. Một cột dầu cao \qty{0.1}{mm} gây áp suất \qty{0.9}{Pa}, nên độ dâng cỡ một phần của milimét.

*Lời giải.* Với $E = \qty{1.0e3}{V}/\qty{2.0e-3}{m} = \qty{5.0e5}{V/m}$, áp suất là $\tfrac12 \times \qty{8.854e-12}{F/m} \times 2{,}0 \times (\qty{5.0e5}{V/m})^2 = \qty{2.21}{Pa}$, và $h = \qty{2.21}{Pa}/(\qty{920}{kg/m^3} \times \qty{9.81}{m/s^2}) = \qty{0.245}{mm}$. Ở \qty{3}{MV/m}, gấp sáu lần điện trường, độ cao lớn gấp 36 lần, bằng \qty{8.8}{mm}, ứng với \qty{6}{kV} đặt vào khe.

*Kiểm tra.* Riêng sức căng mặt ngoài đã nâng dầu trong một khe \qty{2}{mm} lên khoảng \qty{4}{mm}, nên độ dâng do điện ở \qty{1}{kV} chỉ là một thay đổi nhỏ chồng lên đó. Phải đọc nó là hiệu giữa mực dầu khi bật và khi tắt hiệu điện thế. Độ dâng tỉ lệ với $\varepsilon_\mathrm{r} - 1$, nên một phép đo $h$ và $E$ cho độ điện thẩm của chất lỏng mà hoàn toàn không cần máy đo điện dung.
:::

::: check chk:fim-linear
1. Một quả cầu chất dẻo có $\varepsilon_\mathrm{r} = 2{,}25$ nằm trong điện trường \qty{1000}{V/m}. Tìm điện trường bên trong và vectơ phân cực.
2. Một tấm rộng có $\varepsilon_\mathrm{r} = 4$ được đặt nghiêng sao cho điện trường đều $E_0$ bên ngoài gặp nó dưới góc $45°$ so với pháp tuyến. Tìm điện trường bên trong và góc của nó so với pháp tuyến.
3. Một tụ điện có điện tích cố định kéo một điện môi vào trong. Hiệu điện thế của nó tăng hay giảm khi điện môi đi vào, và công thực hiện lên điện môi lấy từ đâu?
:::
