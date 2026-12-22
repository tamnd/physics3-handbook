---
title: Động lượng và áp suất của ánh sáng
source: content/E1-electricity-and-magnetism/13-em-waves/04-emw-momentum.md
source_hash: "a5040c3e"
translator: agent:e1ch13
reviewed_by: ""
---

Đuôi của một sao chổi hướng ra xa Mặt Trời, dù sao chổi đang tiến lại gần Mặt Trời hay đi ra xa nó. [Kepler]{.idx key="Kepler, Johannes"} thấy điều này năm 1619 và đoán rằng ánh nắng đẩy cái đuôi. Với chiếc đuôi rộng gồm bụi, ông đã đúng. Theo các phương trình Maxwell, một sóng không chỉ mang năng lượng mà còn mang động lượng, và một bề mặt chặn sóng lại sẽ chịu một lực đẩy. Mục này tìm động lượng từ lực của sóng lên một điện tích. Rồi nó tìm áp suất của ánh sáng lên một tấm đen, lên một gương, lên một [cánh buồm Mặt Trời]{.idx} và lên bụi của một [sao chổi]{.idx sub="đuôi của"}.

## Lực đẩy của một sóng lên một điện tích

::: derivation der:emw-momentum (Động lượng của một sóng)
Điện trường $\mathbf{E}$ của một sóng vuông góc với đường truyền, nên nó chỉ có thể đẩy một điện tích sang hai bên. Lực đẩy về phía trước phải do một thứ khác. Để tìm ra nó, hãy lấy sóng phẳng của @sec:emw-plane-waves, với $E_x$ và $B_y = E_x/c$, truyền theo $+z$. Sóng chiếu vào một vật liệu hấp thụ nó, chẳng hạn một tấm đen. Trong vật liệu, trường $E_x$ kéo một điện tích $q$, và các va chạm của điện tích với các nguyên tử xung quanh biến công của trường thành nhiệt. Gọi $\mathbf{v}$ là vận tốc của điện tích. [Lực Lorentz]{.idx key="lực Lorentz" sub="của một sóng lên một điện tích"} của Chương 7 là
$$ \mathbf{F} = q\left(\mathbf{E} + \mathbf{v}\times\mathbf{B}\right) . $$
Lực từ vuông góc với $\mathbf{v}$ và không sinh công, nên công suất mà sóng truyền cho điện tích là $P = q\mathbf{E}\cdot\mathbf{v} = qE_xv_x$. $\mathbf{B}$ chỉ có thành phần $y$, và $\hat{\mathbf{x}}\times\hat{\mathbf{y}} = \hat{\mathbf{z}}$ còn $\hat{\mathbf{z}}\times\hat{\mathbf{y}} = -\hat{\mathbf{x}}$, nên thành phần $z$ của $\mathbf{v}\times\mathbf{B}$ là $v_xB_y$. Với $B_y = E_x/c$,
$$ F_z = qv_xB_y = \frac{qv_xE_x}{c} = \frac{P}{c} . $$
Tại mọi thời điểm, lực đẩy dọc theo sóng bằng công suất lấy từ sóng chia cho $c$. Cộng lại trong một khoảng thời gian: khi vật liệu lấy năng lượng $U$ từ sóng, nó nhận động lượng $U/c$ theo hướng của sóng. Động lượng được bảo toàn, nên sóng đã có động lượng này và trao nó đi. Một sóng mang năng lượng $U$ thì mang động lượng
$$ p = \frac{U}{c} $$ {#eq:emw-momentum}
theo hướng truyền của nó.
:::

Vậy lực đẩy về phía trước là do từ trường của sóng tác dụng lên dòng điện mà điện trường của sóng tạo ra. Nửa chu kì sau, $\mathbf{E}$, $\mathbf{v}$ và $\mathbf{B}$ đều đổi chiều, và lực đẩy $q\mathbf{v}\times\mathbf{B}$ vẫn hướng như trước (@fig:emw-charge-push). Năng lượng trên một đơn vị thể tích của sóng là $u$, nên động lượng trên một đơn vị thể tích của nó là $u/c$. Tập R1, Thuyết tương đối hẹp, tìm ra cùng hệ thức $E = pc$ cho một hạt không có khối lượng, và Tập Q1 dùng nó cho các hạt ánh sáng.

::: figure fig:emw-charge-push {fig=e1-13-charge-push width=1}
Một sóng truyền sang phải qua một vật liệu hấp thụ nó. Trường $\mathbf{E}$ của sóng kéo một điện tích $q$ dọc theo $\mathbf{E}$ với vận tốc $\mathbf{v}$, và từ trường của cùng sóng đó đẩy điện tích đang chuyển động bằng lực $q\mathbf{v}\times\mathbf{B}$. (a) và (b) cách nhau nửa chu kì. Hãy nhìn hướng của lực đẩy trong hai hình.
:::

## Áp suất bức xạ

**Áp suất bức xạ** là lực trên một đơn vị diện tích mà một sóng tác dụng lên một bề mặt hấp thụ hoặc phản xạ nó.

::: derivation der:emw-pressure (Áp suất của một sóng phẳng)
Cho một sóng phẳng cường độ $I$ chiếu vuông góc lên một tấm đen diện tích $A$. Trong thời gian $\Delta t$, tấm hấp thụ năng lượng $IA\,\Delta t$, và theo @eq:emw-momentum, động lượng $IA\,\Delta t/c$. Lực lên tấm là động lượng nó nhận được trong một đơn vị thời gian, $IA/c$, và áp suất là lực này chia cho $A$. Một [gương]{.idx sub="áp suất bức xạ lên"} gửi sóng trở lại với cùng cường độ. Động lượng của ánh sáng đổi từ $p$ thành $-p$, nên gương nhận $2p$ (@fig:emw-pressure), gấp đôi. Vậy áp suất lên một tấm đen, ở bên trái, và lên một gương, ở bên phải, là
$$ p_\mathrm{rad} = \frac{I}{c} , \qquad p_\mathrm{rad} = \frac{2I}{c} . $$ {#eq:emw-pressure}
:::

::: figure fig:emw-pressure {fig=e1-13-pressure width=1}
Động lượng của ánh sáng chiếu vuông góc lên một bề mặt. (a) Một tấm đen hấp thụ ánh sáng: động lượng $\mathbf{p}$ của ánh sáng đi vào tấm. (b) Một gương gửi ánh sáng trở lại với động lượng $-\mathbf{p}$, nên gương nhận động lượng $2\mathbf{p}$.
:::

Theo @sec:emw-energy, $I = c\bar u$, với $\bar u$ là năng lượng trung bình trên một đơn vị thể tích của sóng. Vậy áp suất lên một tấm đen là $\bar u$: áp suất của ánh sáng chính là năng lượng trên một đơn vị thể tích của nó, theo đơn vị $\mathrm{J/m^3} = \mathrm{N/m^2}$.

::: example ex:emw-sunlight-pressure (Áp suất của ánh nắng)
Tìm áp suất của ánh nắng ở Trái Đất, $I = \qty{1361}{W/m^2}$, lên một tấm đen và lên một gương, và lực lên một bàn tay có diện tích \qty{0.010}{m^2}.

Theo @eq:emw-pressure, $p_\mathrm{rad} = I/c = (\qty{1361}{W/m^2})/\const{c} = \qty{4.54e-6}{Pa}$ lên tấm đen và \qty{9.08e-6}{Pa} lên gương. Không khí ép với áp suất \const{atm}, lớn hơn $2 \times 10^{10}$ lần. Lên một bàn tay hấp thụ ánh sáng, lực là $\qty{4.54e-6}{Pa} \times \qty{0.010}{m^2} = \qty{4.5e-8}{N}$, bằng trọng lượng của một hạt bụi khoảng \qty{5}{\mu g}. Không ai cảm thấy nó.
:::

Áp suất của ánh sáng được đo lần đầu vào các năm 1900 và 1901, bằng những cánh mỏng trên một cân xoắn trong chân không (xem phần ghi chú). Trên Trái Đất nó quá nhỏ nên không đáng kể. Trong không gian không có không khí làm chậm một cánh buồm nhẹ, và lực đẩy của ánh nắng không bao giờ ngừng.

## Buồm Mặt Trời

::: example ex:emw-solar-sail (Một cánh buồm Mặt Trời)
Một cánh buồm vuông cạnh \qty{14}{m}, cỡ cánh buồm đầu tiên đã bay (xem phần ghi chú), có diện tích \qty{200}{m^2}. Màng của nó phản xạ ánh nắng như một gương, và nó quay mặt về phía Mặt Trời ở khoảng cách của Trái Đất. Cánh buồm và một tàu thăm dò nhỏ có khối lượng \qty{10}{kg}. Tìm lực, gia tốc, và tốc độ mà cánh buồm nhận thêm trong một ngày.

Theo @eq:emw-pressure cho một gương, $F = 2IA/c = 2 \times \qty{1361}{W/m^2} \times \qty{200}{m^2}/\const{c} = \qty{1.82e-3}{N}$, bằng trọng lượng của một phần năm gam. Gia tốc là $a = F/m = (\qty{1.82e-3}{N})/(\qty{10}{kg}) = \qty{1.82e-4}{m/s^2}$. Trong một ngày, \qty{86400}{s}, tốc độ tăng thêm \qty{15.7}{m/s}. Lực hút của Mặt Trời ở cùng khoảng cách cho gia tốc $GM_\odot/r^2 = \const{GM_sun}/(\const{au})^2 = \qty{5.93e-3}{m/s^2}$, lớn hơn 33 lần.
:::

Lực đẩy nhỏ, nhưng nó không tốn nhiên liệu, và nó cộng dồn: \qty{15.7}{m/s} mỗi ngày là \qty{5.7}{km/s} trong một năm. Cánh buồm không thể đứng yên chống lại Mặt Trời, vì lực hút lớn hơn 33 lần. Nhưng cả lực đẩy lẫn lực hút đều giảm theo $1/r^2$, nên tỉ số của chúng như nhau ở mọi khoảng cách, và cánh buồm chuyển động như thể Mặt Trời nhẹ đi 3 phần trăm. Khi nghiêng, cánh buồm đẩy theo chiều quỹ đạo hoặc ngược chiều quỹ đạo, nên nó có thể đi theo đường xoắn ra ngoài hoặc vào trong (@exr:emw-tilted-sail). Một màng thật phản xạ khoảng chín phần mười ánh sáng và hấp thụ phần còn lại, nên lực nhỏ hơn $2IA/c$ một chút.

## Đuôi sao chổi

Trên một bức ảnh đẹp của một sao chổi sáng, bạn thường thấy hai đuôi chứ không phải một (@fig:emw-comet). Đuôi thẳng màu xanh lam gồm các ion, bị gió các hạt mang điện từ Mặt Trời thổi đi. Đuôi rộng và cong gồm bụi, và ánh nắng đẩy nó.

::: figure fig:emw-comet {fig=e1-13-comet width=1}
(a) Một sao chổi gần Mặt Trời, không vẽ theo tỉ lệ. Đuôi ion hướng thẳng ra xa Mặt Trời. Đuôi bụi cong về phía sau sao chổi dọc theo quỹ đạo của nó. (b) Tỉ số $\beta$ giữa lực đẩy của ánh nắng và lực hút của Mặt Trời lên một hạt đen có khối lượng riêng \qty{1000}{kg/m^3}, theo bán kính của hạt. Phần nét đứt là nơi hạt nhỏ hơn bước sóng của ánh sáng và mô hình không còn đúng.
:::

::: estimate est:emw-comet (Ánh nắng thổi bay những hạt nào?)
Lấy một hạt đen bán kính $s$ và khối lượng riêng $\rho$ ở khoảng cách $r$ đến Mặt Trời. Mặt Trời phát ra công suất $L_\odot = 4\pi(\qty{1}{au})^2 \times \qty{1361}{W/m^2} = \qty{3.83e26}{W}$, đi qua diện tích $4\pi r^2$ ở khoảng cách $r$. Hạt hứng ánh sáng chiếu lên mặt cắt $\pi s^2$ của nó, nên theo @eq:emw-pressure lực đẩy là $L_\odot\pi s^2/(4\pi r^2c)$. Lực hút của Mặt Trời là $GM_\odot m/r^2$ với $m = \tfrac{4}{3}\pi s^3\rho$. Tỉ số là
$$ \beta = \frac{3L_\odot}{16\pi GM_\odot c\,\rho s} . $$ {#eq:emw-beta}
Khoảng cách $r$ bị triệt tiêu. Với $\rho = \qty{1000}{kg/m^3}$, $\beta = (\qty{0.57}{\mu m})/s$. Một hạt \qty{10}{\mu m} có $\beta = 0{,}06$, và một hạt \qty{1}{\mu m} có $\beta = 0{,}57$: ánh nắng lấy đi hơn một nửa lực hút của Mặt Trời lên nó.
:::

Các hạt rời sao chổi với tốc độ của nó, nhưng chúng chuyển động như thể Mặt Trời nhẹ đi theo hệ số $1 - \beta$. Vì thế chúng trôi dạt ra ngoài và tụt lại sau sao chổi, và đuôi bụi cong đi. Một hạt nhỏ hơn nhiều so với bước sóng của ánh sáng, khoảng \qty{0.5}{\mu m}, hứng ít ánh sáng hơn lượng chiếu lên mặt cắt của nó, nên @eq:emw-beta đánh giá quá cao $\beta$ của nó. Những hạt bị ánh nắng đẩy mạnh nhất có kích thước cỡ bước sóng.

::: check chk:emw-momentum
1. Một bút laser \qty{5.0}{mW} chiếu lên một tấm bìa đen, tấm bìa hấp thụ ánh sáng. Tìm lực lên tấm bìa.
2. Vì sao một gương chịu lực gấp đôi lực mà một tấm đen chịu trong cùng một chùm sáng?
3. Một cánh buồm Mặt Trời đi từ khoảng cách của Trái Đất đến khoảng cách gấp đôi. Lực đẩy của ánh nắng và lực hút của Mặt Trời thay đổi theo hệ số nào?
4. Một đèn pin trong vũ trụ phát ra \qty{1.0}{W} ánh sáng theo một hướng. Tìm lực lên đèn pin, và hướng của nó.
:::
