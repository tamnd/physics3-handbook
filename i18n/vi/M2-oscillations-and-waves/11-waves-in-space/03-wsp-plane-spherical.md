---
title: Sóng phẳng và sóng cầu
source: content/M2-oscillations-and-waves/11-waves-in-space/03-wsp-plane-spherical.md
source_hash: "f5c0f560"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy vỗ tay một cái giữa bãi đất trống. Bạn bè đứng ở mọi phía quanh bạn đều nghe thấy, và ai đứng xa hơn thì nghe nhỏ hơn. Màng truyền sóng trong hai chiều. Còn âm thanh trong không khí, ánh sáng và sóng trong lòng đất sau một trận động đất thì truyền trong ba chiều. Mục này viết phương trình sóng trong ba chiều và xét hai loại nghiệm đơn giản nhất của nó. Một sóng phẳng có các đỉnh sóng phẳng và giữ nguyên biên độ. Một sóng cầu lan ra từ một nguồn nhỏ, và biên độ của nó giảm khi nó lan ra. Xét năng lượng đi qua mỗi mặt cầu quanh nguồn, ta được định luật nghịch đảo bình phương của cường độ. Phần cuối cho biết khi nào định luật này không còn đúng.

## Phương trình sóng trong ba chiều {#sec:wsp-wave-equation-3d}

Gọi $\psi(\mathbf{r}, t)$ là đại lượng mà sóng làm thay đổi tại điểm $\mathbf{r} = (x, y, z)$: chẳng hạn độ thay đổi áp suất của không khí trong một sóng âm. Ta dùng $\psi$ chứ không dùng $y$, vì giờ $y$ là một tọa độ. Phương trình sóng của Chương 6 có một đạo hàm cấp hai theo không gian. Màng ở @sec:wsp-membrane có hai. Trong ba chiều có ba:

$$ \frac{\partial^2 \psi}{\partial t^2} = v^2 \nabla^2 \psi, \qquad \nabla^2 \psi = \frac{\partial^2 \psi}{\partial x^2} + \frac{\partial^2 \psi}{\partial y^2} + \frac{\partial^2 \psi}{\partial z^2}. $$ {#eq:wsp-wave-3d}

Ở đây $v$ là tốc độ của sóng. Với âm thanh, đó là tốc độ âm đo được, $\qty{343}{m/s}$ trong không khí khô ở $\qty{20}{°C}$ [@cramer1993]. Tập M6 suy ra @eq:wsp-wave-3d cho âm thanh từ các định luật của chất khí. Ở đây ta coi nó là đã biết và xét các nghiệm của nó.

## Sóng phẳng và vectơ sóng {#sec:wsp-plane-waves}

Chọn một hướng, vectơ đơn vị $\hat{\mathbf{n}}$, và một số sóng $k$. Tích của chúng là [vectơ sóng]{.idx} $\mathbf{k} = k\hat{\mathbf{n}}$. Sóng

$$ \psi = A\cos(\omega t - \mathbf{k}\cdot\mathbf{r}), \qquad \omega = v|\mathbf{k}|, $$ {#eq:wsp-plane-wave}

là một sóng phẳng. Mỗi đạo hàm cấp hai theo không gian cho ra một thừa số: $\partial^2\psi/\partial x^2 = -k_x^2\psi$, và tương tự với $y$ và $z$. Vậy $\nabla^2\psi = -|\mathbf{k}|^2\psi$, còn $\partial^2\psi/\partial t^2 = -\omega^2\psi$. Hai vế của @eq:wsp-wave-3d bằng nhau khi $\omega = v|\mathbf{k}|$, cùng hệ thức như với một sợi dây.

Giá trị của $\psi$ chỉ phụ thuộc vào $\mathbf{r}$ qua $\mathbf{k}\cdot\mathbf{r}$, tức là qua phần của $\mathbf{r}$ theo hướng $\hat{\mathbf{n}}$. Vậy các điểm của một đỉnh sóng nằm trên một mặt phẳng vuông góc với $\mathbf{k}$, và đỉnh sóng kế tiếp cách nó một bước sóng $\lambda = 2\pi/|\mathbf{k}|$ theo hướng $\hat{\mathbf{n}}$. @fig:wsp-plane-wavefronts cho thấy một mặt cắt qua các đỉnh sóng. Một mặt trên đó pha $\omega t - \mathbf{k}\cdot\mathbf{r}$ có cùng một giá trị là một [mặt sóng]{.idx}. Khi $t$ tăng, mỗi mặt sóng chuyển động theo hướng $\hat{\mathbf{n}}$ với tốc độ $v$. Dọc theo một đường thẳng bất kì, nó giống như một sóng trên dây. Theo hướng $\hat{\mathbf{n}}$, các đỉnh sóng cách nhau $\lambda$. Theo một hướng khác, chúng cách nhau xa hơn.

::: figure fig:wsp-plane-wavefronts {fig=m2-11-plane-wavefronts width=0.8}
Các đỉnh của một sóng phẳng là các mặt phẳng vuông góc với $\mathbf{k}$, cách nhau một bước sóng. Mọi điểm $P$ trên một đỉnh sóng có cùng phần của $\mathbf{r}$ theo hướng $\mathbf{k}$, nên chúng có cùng pha. Các đỉnh sóng màu xám cho thấy sóng sau đó một phần tư chu kì: mỗi đỉnh sóng đã dời đi theo hướng $\mathbf{k}$.
:::

::: example ex:wsp-plane-wave-components (Một sóng âm truyền xiên)
Một sóng âm có tần số $f = \qty{1.00}{kHz}$ truyền trong không khí, với $v = \qty{343}{m/s}$, trong mặt phẳng $xy$, hợp với trục $x$ một góc $30^\circ$. Tìm số sóng và các thành phần của $\mathbf{k}$.

*Lời giải.* Số sóng là

$$ k = \frac{2\pi f}{v} = \qty{18.3}{rad/m}, $$

và các thành phần là $k_x = k\cos 30^\circ = \qty{15.9}{rad/m}$, $k_y = k\sin 30^\circ = \qty{9.16}{rad/m}$ và $k_z = 0$.

*Kiểm tra.* Một micro chuyển động dọc trục $x$ gặp một đỉnh sóng sau mỗi $2\pi/k_x = \qty{0.396}{m}$. Khoảng này dài hơn bước sóng $\lambda = v/f = \qty{0.343}{m}$, đúng như phải thế: trục $x$ cắt xiên các đỉnh sóng.
:::

Một sóng phẳng có cùng biên độ ở mọi nơi, nên nó mang cùng một năng lượng qua mỗi mét vuông của mỗi mặt sóng, dù nó đi xa bao nhiêu. Không nguồn thật nào tạo ra một sóng như vậy. Nó là một mô hình tốt cho một phần nhỏ của một sóng ở xa nguồn, như phần tiếp theo cho thấy.

## Sóng cầu {#sec:wsp-spherical-waves}

Một nguồn nhỏ ở ngoài trời, một cái chuông hay một tiếng vỗ tay, phát sóng ra mọi hướng. Nếu nguồn như nhau theo mọi hướng, sóng chỉ phụ thuộc vào khoảng cách $r = |\mathbf{r}|$ tới nguồn và vào $t$. Một sóng có các mặt sóng là các mặt cầu quanh một điểm là một **sóng cầu**. Với một hàm chỉ của $r$, toán tử Laplace trong @eq:wsp-wave-3d có một dạng đơn giản, và phương trình sóng trở thành phương trình của một sợi dây.

::: derivation der:wsp-spherical-wave (Sóng cầu)
Cho $\psi = \psi(r, t)$ với $r = \sqrt{x^2 + y^2 + z^2}$, và lấy $r > 0$. Viết $\psi'$ thay cho $\partial\psi/\partial r$. Vì $\partial r/\partial x = x/r$, quy tắc đạo hàm hàm hợp cho
$$ \frac{\partial \psi}{\partial x} = \psi'\,\frac{x}{r}, \qquad \frac{\partial^2 \psi}{\partial x^2} = \psi''\,\frac{x^2}{r^2} + \psi'\left(\frac{1}{r} - \frac{x^2}{r^3}\right). $$
Cộng các số hạng tương tự cho $y$ và $z$, và dùng $x^2 + y^2 + z^2 = r^2$:
$$ \nabla^2 \psi = \psi'' + \frac{2}{r}\,\psi' = \frac{1}{r}\,\frac{\partial^2 (r\psi)}{\partial r^2}. $$
Dạng cuối suy ra từ $(r\psi)'' = r\psi'' + 2\psi'$. Thay nó vào @eq:wsp-wave-3d và nhân với $r$. Tích $u = r\psi$ thỏa mãn
$$ \frac{\partial^2 u}{\partial t^2} = v^2\,\frac{\partial^2 u}{\partial r^2}, $$
là phương trình sóng trên một đường thẳng, với $r$ thay cho $x$. Theo nghiệm của d'Alembert trong Chương 6, $u = f(r - vt)$ là một nghiệm với mọi hàm $f$ có đạo hàm cấp hai. Vậy
$$ \psi(r, t) = \frac{f(r - vt)}{r} $$ {#eq:wsp-spherical-wave}
là nghiệm của phương trình sóng trong ba chiều tại mọi điểm trừ nguồn, $r = 0$. Đó là một sóng đi ra từ nguồn với tốc độ $v$. Nghiệm $g(r + vt)/r$ đi vào phía nguồn, và một nguồn ở ngoài trời không tạo ra nó.
:::

::: lean der:wsp-spherical-wave
Lean kiểm tra rằng $\psi$ của @eq:wsp-spherical-wave thỏa mãn @eq:wsp-wave-3d tại mọi điểm có $r > 0$ và tại mọi thời điểm. Nó lấy các đạo hàm cấp hai theo $t$, $x$, $y$ và $z$ lần lượt từng cái. Nó giả thiết rằng $f$ có đạo hàm $f'$ tại mọi điểm và $f'$ có đạo hàm $f''$ tại mọi điểm.
:::

Hình dạng của sóng, tức hàm $f$, đi ra mà không đổi. Độ cao của nó giảm theo $1/r$. @fig:wsp-spherical-pulse theo dõi một xung ngắn, một tiếng vỗ tay, ở ba thời điểm: khi khoảng cách tăng gấp đôi, độ cao giảm một nửa, nhưng $r\psi$ giữ nguyên hình dạng. Ở xa nguồn, mặt sóng là một mặt cầu rất lớn, và một mảnh nhỏ của nó gần như phẳng. Ở đó sóng cầu trông như một sóng phẳng với $\mathbf{k}$ dọc theo đường thẳng từ nguồn. @fig:wsp-spherical-wavefronts cho thấy điều này với một sóng có một tần số, $f(s) = C\cos(ks)$, cho

$$ \psi = \frac{C}{r}\cos(\omega t - kr). $$

::: figure fig:wsp-spherical-pulse {fig=m2-11-spherical-pulse width=1.0}
Một xung đi ra từ một nguồn, ở ba thời điểm $t_1$, $t_2$, $t_3$. (a) Xung giữ nguyên hình dạng, nhưng độ cao của nó đi theo đường cong đứt nét $1/r$. (b) Tích $r\psi$ là cùng một xung ở mọi thời điểm: nó chuyển động như một sóng trên dây.
:::

::: figure fig:wsp-spherical-wavefronts {fig=m2-11-spherical-wavefronts width=1.0}
(a) Các đỉnh của một sóng cầu có một tần số là các mặt cầu, cách nhau một bước sóng. Trong ô nhỏ ở xa $S$, chúng gần như thẳng và song song: ở đó sóng gần như là một sóng phẳng. (b) Dọc theo một đường thẳng từ nguồn, sóng là một đường côsin có độ cao giảm theo $C/r$.
:::

## Năng lượng qua hai mặt cầu {#sec:wsp-energy-spheres}

Vì sao độ cao giảm theo $1/r$? Câu trả lời là năng lượng. Cường độ $I$ của một sóng là công suất đi qua một mét vuông của một mặt vuông góc với sóng, tính bằng $\mathrm{W/m^2}$, như ở Chương 7. Với mỗi loại sóng trong chương đó, $I$ tỉ lệ với $A^2$.

::: derivation der:wsp-inverse-square (Cường độ của một nguồn điểm)
Một nguồn nhỏ phát công suất $P$ đều theo mọi hướng, vào một môi trường không hấp thụ. Vẽ hai mặt cầu quanh nó, bán kính $r_1$ và $r_2$. Không có năng lượng nào được tạo ra hay mất đi trong lớp vỏ giữa chúng, và sóng đã ổn định. Vậy trong mỗi giây, cùng một năng lượng $P$ đi qua mỗi mặt cầu. Diện tích của một mặt cầu là $4\pi r^2$, và sóng như nhau tại mọi điểm của nó, nên
$$ I = \frac{P}{4\pi r^2}. $$ {#eq:wsp-inverse-square}
Vì $I$ tỉ lệ với $A^2$, biên độ tỉ lệ với $1/r$, đúng như @eq:wsp-spherical-wave cho biết.
:::

Kết quả là **định luật nghịch đảo bình phương của cường độ**: ở xa một nguồn nhỏ, cường độ giảm theo $1/r^2$. Khi khoảng cách tăng gấp đôi, cùng một công suất trải trên một diện tích gấp bốn, như @fig:wsp-energy-spheres cho thấy. Biên độ chỉ giảm theo $1/r$. Người ta hay nhầm rằng cường độ âm giảm theo $1/r$: đại lượng giảm như vậy là biên độ.

::: figure fig:wsp-energy-spheres {fig=m2-11-energy-spheres width=0.8 interactive=wsp-inverse-square}
Cùng một công suất $P$ đi qua mỗi mặt cầu quanh nguồn. Một hình nón mảnh từ $S$ cắt ra diện tích $A_1$ trên mặt cầu trong và diện tích gấp bốn lần trên một mặt cầu có bán kính gấp đôi. Vậy cường độ trên mặt cầu ngoài bằng một phần tư cường độ trên mặt cầu trong.
:::

::: example ex:wsp-speaker (Một loa nhỏ ở ngoài trời)
Một loa nhỏ phát công suất âm $P = \qty{1.00}{W}$ đều theo mọi hướng, ở xa tường và mặt đất. Tìm cường độ ở $r_1 = \qty{1.00}{m}$ và ở $r_2 = \qty{10.0}{m}$.

*Lời giải.* Theo @eq:wsp-inverse-square,

$$ I_1 = \frac{P}{4\pi r_1^2} = \qty{0.0796}{W/m^2}, \qquad I_2 = \frac{P}{4\pi r_2^2} = \qty{7.96e-4}{W/m^2}. $$

*Kiểm tra.* Khoảng cách lớn hơn mười lần, nên cường độ nhỏ hơn một trăm lần, và biên độ áp suất nhỏ hơn mười lần. Một âm có công suất $\qty{1}{W}$ là to: Tập M6 đặt các cường độ này lên thang [đêxiben]{.idx key="đêxiben"}. [Âm nhỏ nhất mà tai nghe được]{.idx key="ngưỡng nghe"} ở $\qty{1}{kHz}$ có cường độ khoảng $I_0 = \qty{1e-12}{W/m^2}$. Chỉ theo định luật nghịch đảo bình phương, loa sẽ đạt cường độ này ở $r = \sqrt{P/(4\pi I_0)} = \qty{282}{km}$. Không ai nghe được một cái loa ở xa như vậy, nên hẳn còn một nguyên nhân khác làm âm yếu đi. Phần tiếp theo cho biết đó là gì.
:::

## Giới hạn của định luật nghịch đảo bình phương {#sec:wsp-inverse-square-limits}

@eq:wsp-inverse-square cần bốn điều kiện: một nguồn nhỏ, một nguồn như nhau theo mọi hướng, không có phản xạ và không có hấp thụ. @fig:wsp-intensity-loglog cho thấy điều gì xảy ra khi từng điều kiện không được thỏa mãn. Trên thang logarit của cả $I$ và $r$, một luật lũy thừa là một đường thẳng. Định luật nghịch đảo bình phương là đường thẳng có hệ số góc $-2$.

::: figure fig:wsp-intensity-loglog {fig=m2-11-intensity-loglog width=1.0}
Cường độ ở khoảng cách $r$ từ một nguồn $\qty{1}{W}$, trên thang logarit. Định luật nghịch đảo bình phương là đường thẳng có hệ số góc $-2$. Hãy xem mỗi đường cong khác rời khỏi đường thẳng ở đâu: gần một nguồn dài, trong một căn phòng, và ở xa với tần số cao.
:::

- *Gần nguồn.* Định luật cần $r$ lớn hơn nhiều so với kích thước của nguồn và với bước sóng. Gần một nguồn không nhỏ, năng lượng chưa chảy ra theo các bán kính. Một con đường đông xe là một nguồn thẳng có chiều dài $L$. Ở $r \ll L$, năng lượng trải trên một mặt trụ, không phải một mặt cầu, và cường độ chỉ giảm theo $1/r$. Tổng cường độ của các phần nhỏ của đường cho $I = P\arctan\big(L/(2r)\big)/(2\pi L r)$. Ở xa, khi $r \gg L$, biểu thức này lại thành $P/(4\pi r^2)$: nhìn từ xa, mọi nguồn đều nhỏ.
- *Không như nhau theo mọi hướng.* Một cái loa phát các nốt cao ra phía trước nhiều hơn. Khi đó $I$ phụ thuộc vào hướng cũng như vào $r$. Theo mỗi hướng, ở xa, nó vẫn giảm theo $1/r^2$.
- *Phản xạ.* Một bức tường hay mặt đất gửi một phần âm thanh trở lại. Một cái loa đặt trên nền cứng phát công suất của nó vào một nửa không gian, nên $I = P/(2\pi r^2)$. Trong một căn phòng, âm thanh phản xạ nhiều lần và lấp đầy căn phòng gần như đều. Âm phản xạ này không giảm theo $r$; mức của nó phụ thuộc vào việc các bức tường hấp thụ bao nhiêu [@pierce2019]. Trong @fig:wsp-intensity-loglog, các bức tường hấp thụ bằng một cửa sổ mở rộng $\qty{75}{m^2}$. Từ $\qty{1.2}{m}$ trở đi, âm phản xạ to hơn âm đi thẳng, và một người nói nghe to như nhau ở mọi chỗ trong phòng.
- *Hấp thụ.* Không khí biến một phần nhỏ của âm thanh thành nhiệt trên mỗi mét đường đi. Khi đó $I = P e^{-\alpha r}/(4\pi r^2)$, và hệ số hấp thụ $\alpha$ tăng nhanh theo tần số. Ở đây $\alpha$ chỉ dùng trong chương này; nó không phải gia tốc góc của Tập M1. Trong không khí ở $\qty{20}{°C}$ với độ ẩm tương đối $\qty{50}{%}$, các giá trị chuẩn cho $\alpha = \qty{1.07e-3}{m^{-1}}$ ở $\qty{1}{kHz}$: một nửa cường độ bị biến thành nhiệt trên khoảng $\qty{650}{m}$. Ở $\qty{8}{kHz}$, $\alpha = \qty{0.0242}{m^{-1}}$, và một nửa mất đi trên $\qty{29}{m}$ [@iso1993]. Vì thế tiếng sấm ở xa là một tiếng ì ầm trầm: các nốt cao của nó không tới nơi.

Vậy định luật nghịch đảo bình phương là quy luật về năng lượng của một nguồn nhỏ ở ngoài trời, giữa vùng [trường gần]{.idx} và khoảng cách mà ở đó sự hấp thụ chiếm ưu thế. Nó cũng đúng cho ánh sáng của một ngôi sao và cho bức xạ của một ăngten nhỏ, như Tập E3 cho thấy, vì cùng một lí do: năng lượng đi qua mỗi mặt cầu.

::: check chk:wsp-plane-spherical
1. Một sóng âm phẳng có $\mathbf{k} = \qty{(0, 0, -20)}{rad/m}$. Nó truyền theo hướng nào, và bước sóng của nó là bao nhiêu?
2. Một nguồn nhỏ ở ngoài trời cho $\qty{0.040}{W/m^2}$ ở $\qty{2.0}{m}$. Cường độ ở $\qty{6.0}{m}$ là bao nhiêu, và công suất của nguồn là bao nhiêu?
3. Biên độ của một sóng cầu giảm theo $1/r$. Vì sao không phải theo $1/r^2$?
4. Một loa nhỏ đặt trên nền đất cứng và phẳng ngoài trời. Biểu thức nào thay cho $P/(4\pi r^2)$?
:::
