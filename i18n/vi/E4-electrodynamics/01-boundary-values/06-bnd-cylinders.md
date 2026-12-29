---
title: Hình trụ trong điện trường đều
source: content/E4-electrodynamics/01-boundary-values/06-bnd-cylinders.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Lon trong khay là một hình trụ đứng xuyên qua một lớp nước mỏng. Đáy khay và mặt thoáng của nước không cho dòng điện đi qua, nên dòng điện chạy song song với đáy, và thế chỉ phụ thuộc vị trí trong mặt phẳng của khay. Dòng điện không đổi tuân theo $\nabla\cdot\mathbf{J} = 0$, và trong nước có độ dẫn điện đồng nhất thì $\mathbf{J} = \sigma\mathbf{E}$ với $\mathbf{E} = -\nabla V$. Vậy thế trong nước tuân theo phương trình Laplace, như trong một miền không gian không có điện tích. Từ đây cho tới bài thực hành, $\sigma$ là độ dẫn điện của nước, không phải điện tích mặt. Bài toán là hình trụ của @sec:bnd-lines đặt trong điện trường đều, và nó chứa câu trả lời cho câu hỏi ở đầu chương.

## Tách biến trong toạ độ cực

Lấy trục của lon làm trục $z$ và cho điện trường ở xa bằng $E_0$ dọc theo $x$, sao cho $V \to -E_0x = -E_0s\cos\phi$. Trong toạ độ cực $(s, \phi)$, toán tử Laplace giống như của mặt trống (@eq:bsl-polar-laplacian), và tích $R(s)\Phi(\phi)$ tách được biến. Phần góc cho $\cos n\phi$ và $\sin n\phi$, phần bán kính cho $s^n$ và $s^{-n}$, còn với $n = 0$ là $1$ và $\ln s$. Ở xa thế phải trở thành $-E_0s\cos\phi$, chỉ chứa $n = 1$. Biên là đường tròn $s = a$, và một điều kiện trên đó đúng với mọi $\phi$ không thể trộn các số hạng có $n$ khác nhau. Vậy đáp số có dạng
$$ V = -E_0\left(s - K\,\frac{a^2}{s}\right)\cos\phi , $$
với một số $K$ duy nhất để biên xác định. Theo tính đối xứng, lon ở thế $V = 0$, bằng thế mà nước có ở tâm lon nếu không có lon.

Lon để trần dẫn điện tốt hơn nước rất nhiều và là một mặt đẳng thế, nên $V = 0$ trên $s = a$ và $K = 1$:
$$ V = -E_0\left(s - \frac{a^2}{s}\right)\cos\phi , \qquad E_s(a) = 2E_0\cos\phi . $$ {#eq:bnd-cyl-conductor}
Trong tĩnh điện học, cũng thế này quanh một hình trụ kim loại ứng với điện tích $2\varepsilon_0E_0\cos\phi$ trên mỗi mét vuông mặt trụ. Trong khay, mật độ dòng điện ở mặt lon có độ lớn $2\sigma E_0|\cos\phi|$; dòng đi vào lon ở phía hướng về thế cao hơn và đi ra ở phía kia. Điện trường ở mặt trước và mặt sau bằng $2E_0$. Ở hai bên sườn, tại $\phi = \pm 90°$, nó bằng không.

Một vật không cho dòng điện đi qua, như lon quấn băng dính hay chai nhựa, đòi hỏi $\partial V/\partial s = 0$ trên $s = a$, nên $K = -1$:
$$ V = -E_0\left(s + \frac{a^2}{s}\right)\cos\phi , \qquad E_\phi(a) = -2E_0\sin\phi . $$ {#eq:bnd-cyl-insulator}
Dòng điện chảy vòng quanh nó, và điện trường dọc theo mặt có độ lớn $2E_0|\sin\phi|$: bằng $2E_0$ ở hai bên sườn và bằng không ở mặt trước. Theo @thm:bnd-first, hoặc theo @thm:bnd-second với vật cách điện, đây là những đáp số duy nhất.

Bán kính chỉ xuất hiện qua tỉ số $s/a$. Điều đó trả lời phần Dự đoán: lon \qty{10}{mm} và lon \qty{73}{mm} đều có $2E_0$ ngay ở mặt trước. Hai lon khác nhau ở chỗ phần điện trường tăng thêm lan ra xa đến đâu. Dọc theo trục phía trước lon để trần, điện trường bằng $E_0(1 + a^2/s^2)$, và phần dư giảm còn một phần mười tại $s = \sqrt{10}\,a$. Trước lon lớn, chỗ đó cách mặt lon \qty{79}{mm}, còn trước lon nhỏ là \qty{11}{mm}. Mặt phẳng $x = 0$ có $V = 0$, nên một nửa đáp số cũng đúng phía trên một mặt phẳng nối đất. Một gờ dài có tiết diện nửa hình tròn nằm trên mặt phẳng, trong điện trường vuông góc với mặt phẳng, có điện trường $2E_0$ ở đỉnh, trong khi chỗ lồi hình bán cầu của @sec:bnd-spheres có $3E_0$.

::: example ex:bnd-tins (Hai lon trong điện trường 3 V/m)
Một khay có điện trường $E_0 = \qty{3.0}{V/m}$. Một lon để trần \qty{73}{mm} đứng trong khay, và ở xa là một lon để trần \qty{10}{mm}. Tìm điện trường ngay ở mặt trước mỗi lon, và ở cách mặt mỗi lon \qty{1}{cm} về phía trước.

*Ước lượng.* Ở mặt lon cả hai đều có $2E_0 = \qty{6}{V/m}$. Ở cách lon bán kính \qty{36.5}{mm} một khoảng \qty{1}{cm}, ta vẫn còn gần so với bán kính, nên phần lớn phần dư còn lại. Với lon nhỏ, \qty{1}{cm} là hai lần bán kính, và phần dư còn lại ít.

*Lời giải.* Dọc theo trục, điện trường bằng $E_0(1 + a^2/s^2)$ với $s = a + d$. Tại $d = 0$ nó bằng \qty{6.0}{V/m} với cả hai lon. Tại $d = \qty{1}{cm}$,
$$ E = \qty{3.0}{V/m}\left(1 + \frac{36.5^2}{46.5^2}\right) = \qty{4.85}{V/m} , \qquad E = \qty{3.0}{V/m}\left(1 + \frac{5^2}{15^2}\right) = \qty{3.33}{V/m} . $$

*Kiểm tra.* Ở xa cả hai lon, điện trường giảm trở lại \qty{3.0}{V/m}, và phần tăng thêm giảm theo $1/s^2$, như trường của một lưỡng cực thẳng. Ở cách lon nhỏ \qty{5}{mm}, điện trường đã giảm xuống \qty{3.75}{V/m}, và một đầu dò có hai mũi cách nhau \qty{5}{mm}, đặt với tâm ở đó, đọc được \qty{3.80}{V/m}. Vì thế bài thực hành dùng lon lớn.
:::

## Dòng chảy qua hình trụ

F4 đã tìm dòng chảy lí tưởng của chất lỏng qua một hình trụ từ thế phức $\Phi = U(z + a^2/z)$ (@eq:anf-cylinder). Phần thực của nó là thế vận tốc $U(s + a^2/s)\cos\phi$, và chất lỏng không thể đi vào thành trụ. Đó chính là vật cách điện của @eq:bnd-cyl-insulator, với vận tốc thay cho dòng điện và $-V/E_0$ thay cho thế vận tốc. Tốc độ ở thành trụ, $2U|\sin\theta|$ (@eq:anf-cylinder-speed, ở đó F4 viết $\theta$ cho góc $\phi$ của ta), chính là thừa số 2 ở hai bên sườn chai.

Phần ảo của $\Phi$, hàm dòng $U(s - a^2/s)\sin\phi$, bằng không trên thành trụ. Nó có dạng thế của vật dẫn, quay đi một góc vuông. Trong hai chiều, mỗi hàm điều hoà có một hàm đi cặp, là phần kia của cùng một hàm phức, và các đường mức của hai hàm cắt nhau vuông góc. Các đường đẳng thế của bài toán này là các đường dòng của bài toán kia. Quay lon để trần của @fig:bnd-opening (a) đi $90°$ và đổi chỗ các đường xám với các đường màu mực, ta được lon quấn băng dính của (b). Tính đối ngẫu này đúng với vật có hình dạng bất kì trong mặt phẳng: các đường dòng quanh một vật cách điện trong điện trường dọc theo $x$ là các đường đẳng thế quanh chính vật ấy khi nó là vật dẫn trong điện trường dọc theo $y$ (@fig:bnd-flow).

::: figure fig:bnd-flow {fig=e4-01-flow width=1}
Một họ đường cong, hai bài toán. (a) Dòng chảy lí tưởng qua hình trụ theo @eq:anf-cylinder: các đường dòng (màu mực) vòng qua thành trụ, bản thân thành trụ cũng là một đường dòng, và chúng dồn sát nhau ở phía trên và phía dưới, nơi tốc độ bằng $2U$. (b) Cũng các đường cong ấy quay đi $90°$ quanh lon để trần của @eq:bnd-cyl-conductor, giờ là các đường đẳng thế (màu xám), cùng với các đường dòng điện (màu mực) kết thúc trên lon ở mặt trước và mặt sau, nơi điện trường bằng $2E_0$.
:::

## Khi nào lon là vật dẫn?

Giữa hai vật lí tưởng là một vật có độ dẫn điện $\sigma_1$ bất kì đặt trong nước có độ dẫn điện $\sigma_2$. Bên trong vật, thế bằng $-E_0Bs\cos\phi$, một điện trường đều, vì số hạng $1/s$ không thể có mặt ở tâm. Trên mặt vật, thế liên tục, và dòng điện đi qua mặt cũng liên tục, cho $1 - K = B$ và $\sigma_1B = \sigma_2(1 + K)$. Vậy
$$ K = \frac{\sigma_1 - \sigma_2}{\sigma_1 + \sigma_2} , \qquad E_\text{front} = (1 + K)E_0 , \qquad E_\text{side} = (1 - K)E_0 . $$ {#eq:bnd-contrast}
Một vật có $K = 0$, tức là có cùng độ dẫn điện với nước, không làm thay đổi điện trường, và $K$ chạy từ $-1$, vật cách điện, tới $1$, vật dẫn. Chương 3 gặp lại cùng công thức này cho hình trụ điện môi, với các độ điện thẩm thay cho các độ dẫn điện.

Lon làm bằng kim loại, và độ dẫn điện của nó cỡ $10^8$ lần của nước máy. Thế nhưng dòng điện phải đi từ nước sang kim loại, và ở mặt lon nó chuyển từ dòng ion sang dòng electron. Với một hiệu điện thế không đổi và nhỏ, không có phản ứng nào xảy ra ở mặt lon, không có điện tích nào đi qua, và lon để trần hoàn toàn không cho dòng một chiều đi qua. Các ion dồn lại thành một lớp dày vài nanômét, gọi là lớp kép, lớp này hoạt động như một tụ điện cỡ $C = \qty{0.1}{F/m^2}$. Với dòng xoay chiều $e^{i\omega t}$, lớp kép cho đi qua một dòng bằng $i\omega C$ nhân với hiệu điện thế trên nó. Đưa điều đó vào điều kiện biên: thế của nước ở mặt lon lớn hơn thế của lon một lượng $J_s/(i\omega C)$, trong đó $J_s$ là dòng điện đi vào lon trên mỗi mét vuông. Đưa thế bên ngoài cùng với $K$ của nó vào điều kiện này, ta được
$$ K = \frac{a - \ell}{a + \ell} , \qquad \ell = \frac{\sigma}{i\omega C} . $$ {#eq:bnd-surface-layer}
Độ dài $\ell$ là bề dày của lớp nước có cùng tổng trở với lớp kép. Lon là vật dẫn khi $|\ell| \ll a$ và là vật cách điện khi $|\ell| \gg a$.

Trong nước máy có $\sigma = \qty{0.05}{S/m}$, ở \qty{1}{kHz}, lớp kép cho $|\ell| = \qty{0.08}{mm}$. Với lon lớn, điện trường ở mặt trước bằng $|1 + K|E_0 = 2{,}000E_0$, còn với lon nhỏ là $1{,}9997E_0$. Thừa số này thấp hơn 2 là 5 % ở \qty{6.6}{Hz} với lon lớn và ở \qty{48}{Hz} với lon nhỏ, và với hiệu điện thế không đổi cả hai lon đều là vật cách điện (@fig:bnd-contrast (b)). Một lớp sơn dày \qty{10}{\micro m}, với $\varepsilon_\mathrm{r} = 3$, là một tụ điện $\varepsilon_0\varepsilon_\mathrm{r}/t = \qty{2.7e-6}{F/m^2}$, và ở \qty{1}{kHz} nó cho $|\ell| = \qty{3}{m}$. Một lon như vậy là vật cách điện, với $2{,}000E_0$ ở hai bên sườn và $0{,}024E_0$ ở mặt trước, còn băng dính thì dày hơn nữa. Vì thế bài thực hành dùng dòng xoay chiều gần \qty{1}{kHz}, một lon để trần làm vật dẫn, và chính lon đó quấn băng dính làm vật cách điện.

::: figure fig:bnd-contrast {fig=e4-01-contrast width=1}
Điện trường phía trước một vật tròn trong khay, theo đơn vị $E_0$. (a) Dọc theo trục phía trước lon để trần, theo khoảng cách tới mặt lon: $1 + a^2/s^2$ với lon \qty{73}{mm} (màu mực) và lon \qty{10}{mm} (màu nhấn). Cả hai đều bắt đầu từ 2. Các chấm là @ex:bnd-tins. (b) Thừa số $|1 + K|$ ở mặt trước theo tần số, từ @eq:bnd-surface-layer với lớp kép \qty{0.1}{F/m^2} trong nước \qty{0.05}{S/m}: lon lớn (màu mực) và lon nhỏ (màu nhấn) là vật dẫn ở \qty{1}{kHz} (đường chấm) và là vật cách điện ở tần số thấp; một lon phủ lớp sơn \qty{10}{\micro m} (nét đứt) là vật cách điện ở mọi tần số trên hình.
:::

## Hình dạng quyết định thừa số

Đường tròn cho thừa số 2 dù to hay nhỏ, vì nó chỉ có một độ dài. Một hình có hai độ dài cho thừa số chỉ phụ thuộc tỉ số của chúng. Một hình trụ elip dẫn điện có bán trục $a_x$ dọc theo điện trường và $a_y$ vuông góc với điện trường, có điện trường
$$ E_\text{tip} = \left(1 + \frac{a_x}{a_y}\right)E_0 $$ {#eq:bnd-ellipse}
ở hai đầu mút (@exr:bnd-ellipse, @fig:bnd-shape). Đường tròn cho 2, một dải phẳng nằm vuông góc với điện trường cho 1, còn một dải dài và mảnh nằm dọc theo điện trường cho thừa số lớn. Một vật không cho dòng điện đi qua có $(1 + a_y/a_x)E_0$ ở hai bên sườn, theo tính đối ngẫu ở trên. Trong ba chiều, một khối phỏng cầu thuôn bằng kim loại, có bán trục $c$ dọc theo điện trường và $b$ vuông góc với nó, có thừa số $1/n_z$ ở hai đầu mút, trong đó $n_z$ chỉ phụ thuộc tỉ số $c/b$. Với quả cầu nó bằng $1/3$, cho thừa số 3 của @sec:bnd-spheres, và thừa số bằng 18 khi $c/b = 5$, bằng 49 khi $c/b = 10$. Đó là lí do một thanh mảnh hay một đầu dây dễ phát tia lửa điện, và Chương 3 gặp lại $n_z$ này dưới tên hệ số khử cực của vật điện môi.

::: figure fig:bnd-shape {fig=e4-01-shape width=1 interactive=bnd-shape}
Điện trường ở đầu mút một vật dẫn trong điện trường đều, theo đơn vị $E_0$. (a) Một hình trụ elip có $a_x/a_y = 3$ dọc theo điện trường: các đường đẳng thế (màu xám) dồn sát ở hai đầu mút, nơi điện trường bằng $4E_0$ (@eq:bnd-ellipse). (b) Thừa số theo tỉ số hai trục: hình trụ elip, $1 + a_x/a_y$ (màu mực), và khối phỏng cầu thuôn dọc theo trục của nó, $1/n_z$ (màu nhấn). Ở tỉ số 1, chúng cho thừa số 2 của lon và thừa số 3 của quả cầu. Trong hình động, thanh trượt đặt tỉ số hai trục, và các đường đẳng thế cùng thừa số ở đầu mút thay đổi theo.
:::

::: check chk:bnd-cylinders
1. Một lon để trần bán kính \qty{4}{cm} đứng trong điện trường \qty{2}{V/m}. Điện trường ở mặt trước, ở bên sườn, và trên trục cách mặt lon \qty{4}{cm} về phía trước bằng bao nhiêu?
2. Vì sao thế quanh lon không thể có số hạng chứa $\cos 3\phi$?
3. Một chai nhựa thay cho lon. Điện trường lớn nhất ở đâu trên mặt chai, và bằng bao nhiêu?
4. Vì sao lon để trần hoạt động như vật cách điện khi hiệu điện thế đặt vào khay không đổi và nhỏ?
:::
