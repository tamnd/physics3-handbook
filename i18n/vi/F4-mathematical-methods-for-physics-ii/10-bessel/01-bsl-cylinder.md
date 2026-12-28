---
title: Những bài toán tròn
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/01-bsl-cylinder.md
source_hash: "23b801e2"
translator: agent
reviewed_by: ""
---

Mặt trống, lon súp và lõi sợi quang có chung một hình dạng: biên của chúng là đường tròn. Trong tọa độ Descartes, vành trống là $x^2 + y^2 = a^2$, và điều kiện trên vành trộn lẫn $x$ với $y$. Trong tọa độ cực, cũng vành ấy là $r = a$, chỉ một tọa độ giữ cố định. Vậy các phương trình của trống hẳn phải tách được theo $r$ và $\varphi$, như phương trình Laplace trên mặt cầu ở Chương 9. Mục này tìm phương trình mà phần theo bán kính phải thỏa mãn.

## Mặt trống là một màng

Mặt trống là một tấm phim nhựa mỏng căng chặt trên một khung tròn. Nó mỏng tới mức gần như không có độ cứng riêng, chỉ có lực căng kéo nó về. Một tấm như thế là một màng. Lực căng $S$ của nó là lực trên một đơn vị chiều dài của mọi vết cắt qua tấm, tính bằng \unit{N/m}, và như nhau ở mọi nơi, theo mọi hướng. Gọi $\sigma$ là khối lượng trên một đơn vị diện tích của tấm, và $u(x, y, t)$ là độ dịch chuyển nhỏ của nó lên khỏi mặt phẳng của khung.

Xét một hình chữ nhật nhỏ $\Delta x$ nhân $\Delta y$ trên tấm. Hai cạnh dọc theo $y$ chịu các lực $S\,\Delta y$, và phần hướng lên của lực ở mỗi cạnh là $S\,\Delta y\,\partial u/\partial x$. Hai phần ấy chỉ khác nhau vì độ dốc thay đổi từ cạnh này sang cạnh kia, như trên dây đàn ở Chương 6. Hai cạnh dọc theo $x$ đóng góp y như vậy, với $x$ và $y$ đổi chỗ. Định luật hai Newton cho hình chữ nhật, chia cho $\sigma\,\Delta x\,\Delta y$, cho
$$ \frac{\partial^2 u}{\partial t^2} = c^2\left(\frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2}\right) = c^2\,\nabla^2 u , \qquad c = \sqrt{\frac{S}{\sigma}} . $$ {#eq:bsl-membrane}
Đây là phương trình sóng của Chương 6 trong hai chiều. Sóng chạy trên mặt trống với tốc độ $c$, còn vành, dán vào khung, có $u = 0$.

## Tọa độ cực

Tọa độ của một điểm trên mặt trống là khoảng cách $r$ từ tâm tới nó và góc $\varphi$ tính từ một đường cố định (@fig:bsl-coords). F3, Chương 9, đã tìm toán tử Laplace trong các tọa độ này:
$$ \nabla^2 u = \frac{\partial^2 u}{\partial r^2} + \frac{1}{r}\frac{\partial u}{\partial r} + \frac{1}{r^2}\frac{\partial^2 u}{\partial\varphi^2} . $$ {#eq:bsl-polar-laplacian}
Số hạng ở giữa là mới. Nó có mặt vì một vòng bán kính $r$ dài $2\pi r$, nên các vòng dài dần ra phía ngoài. Một chỗ nhô lan ra từ tâm phải phủ những vòng ngày càng dài, nên độ cao của nó giảm cả ở nơi mặt cắt của nó thẳng.

::: figure fig:bsl-coords {fig=f4-10-coords width=0.8}
Tọa độ cực trên một mặt trống bán kính $a$. Điểm P cách tâm một khoảng $r$ và hợp với đường $\varphi = 0$ một góc $\varphi$. Vành $r = a$ (nét đậm) là một giá trị của một tọa độ, và được giữ ở $u = 0$. Mảnh nhỏ nằm giữa hai bán kính $r$ và $r + \Delta r$, giữa hai góc $\varphi$ và $\varphi + \Delta\varphi$ (màu nhấn) có diện tích $r\,\Delta r\,\Delta\varphi$.
:::

Ngay khi trống đứng yên, số hạng mới đã lộ ra. Ấn một ngón tay vào giữa mặt trống, tấm màng lõm xuống thành một cái phễu. Hình dạng này không đổi theo thời gian, nên $\nabla^2 u = 0$, và nó không chứa $\varphi$. Khi đó $(r u')' = 0$, nên $r u'$ là hằng số và $u$ là một hàm lôgarit của $r$. Trên dây đàn, hình dạng đứng yên giữa hai điểm là đường thẳng. Trên màng, nó cong, vì cùng một lực kéo phải trải ra trên những vòng dài hơn.

::: example ex:bsl-head-tension (Mặt trống căng tới mức nào?)
Một mặt trống bán kính $a = \qty{15}{cm}$ bị một ngón tay ấn vào tâm với lực $F = \qty{10}{N}$. Ngón tay chạm mặt trống trên một đường tròn bán kính $b = \qty{8}{mm}$, và mặt trống lõm xuống $d = \qty{2.3}{mm}$ ở đó. Mặt trống là phim polyester dày \qty{0.19}{mm}, khối lượng riêng \qty{1390}{kg/m^3}. Tìm lực căng và tốc độ sóng trên mặt trống.

*Ước lượng.* Một dây có lực căng $F_\mathrm{T}$ bị đẩy ngang bởi lực $F$ ở giữa sẽ lõm xuống khoảng $FL/(4F_\mathrm{T})$. Coi mặt trống như một dải rộng $2b$, dài $2a$. Khi đó phần lực căng của dải là $2bS$, và $d \approx Fa/(4bS)$, nên $S \approx Fa/(4bd) \approx \qty{2e4}{N/m}$. Con số ấy quá cao, vì tấm thật trải lực kéo ra cả một đĩa chứ không phải một dải. Đáp số phải nhỏ hơn.

*Lời giải.* Bên ngoài ngón tay, độ lõm là $u = -A\ln(a/r)$, bằng không ở vành. Cắt mặt trống theo đường tròn bán kính $r$. Lực căng kéo phần bên trong lên với $S\,u'(r)$ trên mỗi đơn vị chiều dài đường tròn, còn ngón tay đẩy xuống với lực $F$. Vậy $2\pi r\,S\,u'(r) = F$, và $A = F/(2\pi S)$. Tại $r = b$ độ lõm là $d = F\ln(a/b)/(2\pi S)$, nên
$$ S = \frac{F\ln(a/b)}{2\pi d} = \frac{\qty{10}{N}\times\ln 18.75}{2\pi\times\qty{2.3e-3}{m}} = \qty{2.0e3}{N/m} . $$
Tấm phim có $\sigma = \qty{0.19e-3}{m}\times\qty{1390}{kg/m^3} = \qty{0.26}{kg/m^2}$, nên theo @eq:bsl-membrane $c = \sqrt{S/\sigma} = \qty{88}{m/s}$ (@fig:bsl-press).

*Kiểm tra.* Độ dốc của phễu lớn nhất ở ngón tay, $A/b = 0{,}10$. Con số này nhỏ, nên lực căng gần như không đổi khi ấn, và mô hình độ dốc nhỏ dùng được. Ước lượng cao gấp mười lần, đúng như dự đoán: hàm lôgarit dồn phần lớn độ lõm vào sát ngón tay.
:::

::: figure fig:bsl-press {fig=f4-10-press width=1}
Mặt trống của @ex:bsl-head-tension bị ấn ở tâm với lực \qty{10}{N}, vẽ theo một mặt cắt qua tâm. (a) Độ lõm $u = -A\ln(a/r)$ bên ngoài ngón tay (màu nhấn), với độ sâu tính bằng milimét và bán kính tính bằng xentimét, nên trông nó dốc hơn thật nhiều. Dưới ngón tay bán kính \qty{8}{mm}, mặt trống phẳng. (b) Cũng độ lõm ấy theo $r$ trên thang lôgarit, một đường thẳng từ \qty{2.3}{mm} ở ngón tay về không ở vành.
:::

## Tách biến

Một mode của mặt trống chuyển động đồng bộ ở mọi nơi, $u = U(r, \varphi)\cos\omega t$. Thay vào @eq:bsl-membrane, hàm cosin triệt tiêu:
$$ \nabla^2 U + k^2 U = 0 , \qquad k = \frac{\omega}{c} . $$ {#eq:bsl-helmholtz}
Đây là phương trình Helmholtz. Nhiệt trong một thanh dài có tiết diện bất kì cũng cho phương trình này, qua $T = U e^{-\lambda t}$ và $k^2 = \lambda/D$. Vậy trống và thanh đang nguội có chung các hình dạng.

Thử một tích $U = R(r)\,\Phi(\varphi)$, như ở Chương 7. Thay vào @eq:bsl-polar-laplacian và @eq:bsl-helmholtz, nhân với $r^2$ rồi chia cho $R\,\Phi$:
$$ \frac{r^2R'' + rR'}{R} + k^2r^2 = -\frac{\Phi''}{\Phi} . $$
Vế trái chỉ phụ thuộc $r$, vế phải chỉ phụ thuộc $\varphi$. Cả hai phải bằng cùng một hằng số, ta gọi là $n^2$. Khi đó $\Phi'' = -n^2\Phi$, nên $\Phi$ là $\cos n\varphi$ hoặc $\sin n\varphi$. Đi một vòng quanh tâm thì một điểm trở về chính nó, nên $\Phi(\varphi + 2\pi) = \Phi(\varphi)$. Điều đó đòi $n = 0, 1, 2, \dots$, một số nguyên (@fig:bsl-angle). Đường tròn đã làm với $\Phi$ điều mà hai đầu dây đàn làm với $X$.

::: figure fig:bsl-angle {fig=f4-10-angle width=1}
Vì sao $n$ phải nguyên trên một đĩa. (a) $\cos n\varphi$ đi một vòng quanh tâm, từ $\varphi = 0$ tới $2\pi$. Với $n = 2$ (màu nhấn), điểm cuối gặp điểm đầu. Với $n = 1{,}5$ (nét đứt), nó kết thúc ở $-1$ trong khi bắt đầu ở $1$, nên mặt trống sẽ rách dọc đường $\varphi = 0$. (b) Dấu của $\cos 2\varphi$ trên đĩa, nhô lên (màu nhấn) và lõm xuống (xám), với hai đường nút qua tâm.
:::

Phần theo bán kính còn lại
$$ r^2R'' + rR' + (k^2r^2 - n^2)\,R = 0 . $$ {#eq:bsl-radial}
Đặt $x = kr$. Khi đó $r\,\mathrm{d}/\mathrm{d}r = x\,\mathrm{d}/\mathrm{d}x$, $k$ biến mất, và $y(x) = R(r)$ thỏa mãn
$$ x^2y'' + xy' + (x^2 - n^2)\,y = 0 . $$ {#eq:bsl-bessel}
Đây là phương trình Bessel cấp $n$. Phần theo bán kính của mọi mode đều là một nghiệm của nó, giãn dọc theo $r$ với hệ số $1/k$. Kích thước của trống chỉ xuất hiện qua vành, nơi điều kiện $R(a) = 0$ chọn ra các giá trị của $k$.

## Dạng của Chương 8

Chia @eq:bsl-radial cho $r$:
$$ \bigl(rR'\bigr)' - \frac{n^2}{r}R + k^2 r R = 0 . $$ {#eq:bsl-sl}
Đây là dạng @eq:stl-form, với $p = r$, $q = n^2/r$, $w = r$ và $\lambda = k^2$. Hàm trọng $r$ là chiều dài một vòng chia cho $2\pi$, nên mỗi vòng được tính theo tỉ lệ với cỡ của nó. Tại tâm $p = 0$, như ở chân sợi xích treo, và điều kiện duy nhất ở đó là $R$ hữu hạn. Tại vành $R(a) = 0$. Vậy Chương 8 cho ta các kết quả trước khi biết một nghiệm nào. Các giá trị của $k^2$ là số thực dương, và với mỗi $n$ chúng xếp thành một dãy tăng. Hai phần theo bán kính cùng $n$ trực giao với hàm trọng $r$. Mode ứng với giá trị thứ $k$ của $k$ có $k - 1$ không điểm ở bên trong.

Một hình trụ dài cần thêm một tọa độ, độ cao $z$ dọc theo trục. Khi đó toán tử Laplace có thêm số hạng $\partial^2 u/\partial z^2$. Ở xa hai đầu của một lon hay một ống dài, không có gì thay đổi theo $z$, và bài toán lại là bài toán đĩa. @sec:bsl-chain-cylinder làm nóng một lon theo cách đó.

::: check chk:bsl-cylinder
1. Một màng có hình một phần tư đĩa tròn được giữ dọc hai cạnh thẳng $\varphi = 0$ và $\varphi = \pi/2$, và dọc cung tròn. Những phần theo góc $\Phi$ nào được phép?
2. Mặt trống của @ex:bsl-head-tension bị ấn với lực \qty{20}{N} trên cùng đường tròn. Mặt trống lõm xuống bao nhiêu?
3. Chứng tỏ rằng phương trình theo bán kính @eq:bsl-radial với $n = 0$ và $k = 0$ có hai nghiệm $1$ và $\ln r$. Tổng nào của hai nghiệm bằng không ở vành? Vì sao nó không thể đúng tới tận tâm?
:::
