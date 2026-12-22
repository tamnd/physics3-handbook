---
title: Lời giải
source: content/M2-oscillations-and-waves/07-travelling-waves/solutions.md
source_hash: "df88175e"
translator: agent:m1ch10
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:trw-ready
1. $\partial y/\partial t = -\omega A\sin(\omega t - kx)$ và $\partial y/\partial x = kA\sin(\omega t - kx)$. Vậy $\partial y/\partial t = -(\omega/k)\,\partial y/\partial x = -v\,\partial y/\partial x$.
2. $v = \sqrt{(\qty{40}{N})/(\qty{0.20}{kg/m})} = \qty{14.1}{m/s}$.
3. $P = Fv = (\qty{2.0}{N})(\qty{3.0}{m/s}) = \qty{6.0}{W}$.
4. Một nửa năng lượng, $\tfrac14 kA^2$.
5. Lực là $bv = (\qty{0.50}{kg/s})(\qty{0.20}{m/s}) = \qty{0.10}{N}$, ngược chiều chuyển động, và công suất là $bv^2 = \qty{0.020}{W}$.
:::

::: answer chk:trw-energy
1. $\omega = 2\pi(\qty{3.0}{Hz}) = \qty{18.8}{rad/s}$, nên $\langle u \rangle = \tfrac12(\qty{0.10}{kg/m})(\qty{18.8}{rad/s})^2(\qty{0.020}{m})^2 = \qty{7.07e-3}{J/m}$.
2. Nó tăng 4 lần trong cả hai trường hợp, vì $\langle u \rangle$ tỉ lệ với $\omega^2A^2$.
3. Hai phần ở hai sườn, nơi sợi dây dốc nhất. Ở đỉnh độ dốc bằng không, nên $u_U = 0$, và phần dây ở đó đổi từ đi lên sang đi xuống, nên $u_K = 0$.
4. Nó hoàn toàn là động năng. Sợi dây thẳng, nên $u_U = 0$, nhưng các phần dây trong vùng chồng lên nhau chuyển động nhanh, vì vận tốc của hai xung cộng lại ở đó.
:::

::: answer chk:trw-power
1. Với $y = g(x + vt)$, $\partial y/\partial t = vg'$ và $\partial y/\partial x = g'$, nên $P = -F_\mathrm{T}vg'^2 < 0$. Năng lượng truyền về phía $-x$, cùng với sóng.
2. Thừa số 4 từ biên độ và thừa số $\tfrac14$ từ tần số triệt tiêu nhau. Công suất lại là \qty{0.139}{W}.
3. Bằng không. Độ dốc và vận tốc đều bằng không ở đỉnh.
4. $\omega = 2\pi(\qty{1.0e3}{Hz}) = \qty{6283}{rad/s}$, và $\langle I \rangle = \tfrac12(\qty{7.85e3}{kg/m^3})(\qty{5.05e3}{m/s})(\qty{6283}{rad/s})^2(\qty{1.0e-9}{m})^2 = \qty{7.8e-4}{W/m^2}$.
:::

::: answer chk:trw-impedance
1. $\sqrt{(\qty{40}{N})(\qty{0.20}{kg/m})} = \qty{2.83}{kg/s}$, và $\mu v = (\qty{0.20}{kg/m})(\qty{14.1}{m/s}) = \qty{2.82}{kg/s}$. Chúng chỉ khác nhau do làm tròn $v$.
2. Sợi dây nặng có tốc độ truyền sóng bằng một nửa và trở kháng gấp đôi.
3. $\sqrt{\mathrm{N}\cdot\mathrm{kg/m}} = \sqrt{(\mathrm{kg\,m\,s^{-2}})(\mathrm{kg\,m^{-1}})} = \sqrt{\mathrm{kg^2\,s^{-2}}} = \mathrm{kg/s}$.
4. $F = Zw = \qty{0.15}{N}$ và $P = Zw^2 = \qty{0.045}{W}$.
:::

::: answer chk:trw-reflection
1. $Z_2/Z_1 = \tfrac12$, nên $\mathcal{R} = \tfrac13$ và $\mathcal{T} = \tfrac43$. Các phần năng lượng là $\tfrac19$ và $\tfrac12 \times \tfrac{16}{9} = \tfrac89$.
2. $(-1)^2 + (Z_2/Z_1) \times 0 = 1$. Chúng cũng thỏa mãn $1 + \mathcal{R} = \mathcal{T}$. Nhưng điều kiện thứ hai, $Z_1(1 - \mathcal{R}) = Z_2\mathcal{T}$, cho $2Z_1 = 0$, điều này sai với mọi sợi dây thật. Riêng điều kiện năng lượng không xác định được các hệ số.
3. $\mathcal{R} = (Z - 2Z)/(Z + 2Z) = -\tfrac13$, và bộ giảm chấn lấy $1 - \tfrac19 = \tfrac89$ của năng lượng.
4. Tại nút mỗi xung kéo dài cùng một khoảng thời gian. Xung truyền qua chuyển động với tốc độ bằng một nửa, nên trong khoảng thời gian đó nó đi được một nửa chiều dài. Xung phản xạ chuyển động với tốc độ của xung tới.
:::

::: answer chk:trw-matching
1. $4(1{,}48 \times 10^{6})(3{,}96 \times 10^{7})/(1{,}48 \times 10^{6} + 3{,}96 \times 10^{7})^2 = 0{,}139$.
2. $\sqrt{(\qty{0.20}{kg/s})(\qty{0.80}{kg/s})} = \qty{0.40}{kg/s}$.
3. Bước sóng trong lớp bây giờ là \qty{33.3}{mm}, nên lớp dày nửa bước sóng. Nó phản xạ 0,8, như khi không có lớp.
4. Các tiếng vọng của một thay đổi từ từ triệt tiêu nhau với mọi bước sóng ngắn hơn sự thay đổi. Một lớp một phần tư bước sóng cần một lượt đi qua và quay lại mất nửa chu kì, điều này chỉ đúng với một tần số.
:::

::: answer chk:trw-rope-join
1. Ở hàng thứ nhất và hàng thứ ba. Xung đi từ một dây nhẹ vào dây phơi, nên $Z_2 > Z_1$ và $\mathcal{R} < 0$.
2. Xung phản xạ và xung truyền qua mỗi xung đi thêm \qty{1.60}{m} so với xung tới. Nếu sợi thừng làm mỗi độ cao nhỏ đi cùng một thừa số, thì thừa số đó triệt tiêu trong $h_\mathrm{r}/h_\mathrm{t}$.
3. Với giá trị dự đoán, $0{,}50 \times 1{,}33^2 = 0{,}88$. Với giá trị đo được, $0{,}50 \times 1{,}28^2 = 0{,}82$. Xung đo được đã mất năng lượng trên quãng đường \qty{1.60}{m} của nó, và $0{,}82/0{,}88 = 0{,}93$, gần $0{,}96^2 = 0{,}92$.
:::

## Bài tập

::: answer exr:trw-wire
(a) $v = \qty{126}{m/s}$, $\langle u \rangle = \qty{0.0158}{J/m}$, $\langle P \rangle = \qty{1.99}{W}$. (b) $Z = \qty{0.632}{kg/s}$, và $\tfrac12 Z\omega^2A^2 = \qty{2.00}{W}$.
:::

::: solution exr:trw-wire
(a) $v = \sqrt{(\qty{80}{N})/(\qty{5.0e-3}{kg/m})} = \qty{126}{m/s}$ và $\omega = 2\pi(\qty{200}{Hz}) = \qty{1257}{rad/s}$. Theo @eq:trw-energy-harmonic, $\langle u \rangle = \tfrac12(\qty{5.0e-3}{kg/m})(\qty{1257}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{0.0158}{J/m}$. Theo @eq:trw-power-u, $\langle P \rangle = (\qty{126}{m/s})(\qty{0.0158}{J/m}) = \qty{1.99}{W}$. (b) $Z = \sqrt{(\qty{80}{N})(\qty{5.0e-3}{kg/m})} = \qty{0.632}{kg/s}$, và $\tfrac12(\qty{0.632}{kg/s})(\qty{1257}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{2.00}{W}$. Hai kết quả chỉ khác nhau do làm tròn.
:::

::: answer exr:trw-triangle
(b) \qty{0.10}{J}, trong đó \qty{0.050}{J} là động năng. (c) Gấp đôi.
:::

::: solution exr:trw-triangle
(a) Mỗi cạnh của tam giác có độ dốc $\pm h/\ell$. Xung chuyển động theo một chiều, nên theo @eq:trw-energy-equal mật độ năng lượng dài trên mỗi cạnh là $F_\mathrm{T}(h/\ell)^2$. Hai cạnh có tổng chiều dài $2\ell$, nên $E = 2\ell\,F_\mathrm{T}h^2/\ell^2 = 2F_\mathrm{T}h^2/\ell$. (b) $E = 2(\qty{50}{N})(\qty{0.010}{m})^2/(\qty{0.10}{m}) = \qty{0.10}{J}$. Động năng và thế năng bằng nhau, nên \qty{0.050}{J} là động năng. (c) Với độ rộng bằng một nửa, các độ dốc tăng gấp đôi, nên mật độ năng lượng dài tăng 4 lần, trong khi chiều dài của xung giảm một nửa. Năng lượng tăng gấp đôi, tới \qty{0.20}{J}. Một xung hẹp có cùng độ cao thì dốc hơn, và năng lượng nằm ở các độ dốc.
:::

::: answer exr:trw-find-mu
(a) $Z_2/Z_1 = 1{,}5$ và $\mu_2 = \qty{4.5}{g/m}$. (b) 0,80 lần độ cao.
:::

::: solution exr:trw-find-mu
(a) $\mathcal{R} = -0{,}20$. Từ @eq:trw-coefficients, $Z_2/Z_1 = (1 - \mathcal{R})/(1 + \mathcal{R}) = 1{,}20/0{,}80 = 1{,}5$. Với cùng lực căng, $Z$ tỉ lệ với $\sqrt{\mu}$, nên $\mu_2 = 1{,}5^2 \times \qty{2.0}{g/m} = \qty{4.5}{g/m}$. (b) $\mathcal{T} = 1 + \mathcal{R} = 0{,}80$. Các phần năng lượng là $0{,}20^2 = 0{,}04$ và $1{,}5 \times 0{,}80^2 = 0{,}96$, và tổng của chúng bằng 1.
:::

::: answer exr:trw-slinky
(a) $v_2/v_1 = \tfrac14$ và $Z_2/Z_1 = 4$. (b) $\mathcal{R} = -0{,}6$ và $\mathcal{T} = 0{,}4$. (c) 0,36 và 0,64. (d) Một phần tư chiều dài.
:::

::: solution exr:trw-slinky
(a) Với cùng lực căng, $v$ tỉ lệ với $1/\sqrt{\mu}$ và $Z$ tỉ lệ với $\sqrt{\mu}$. Với $\mu_2 = 16\mu_1$, $v_2/v_1 = \tfrac14$ và $Z_2/Z_1 = 4$. (b) $\mathcal{R} = (1 - 4)/(1 + 4) = -0{,}6$ và $\mathcal{T} = 2/(1 + 4) = 0{,}4$. Trong các khung hình cuối của @fig:trw-opening, xung trên sợi thừng bị lộn ngược. Độ sâu của nó bằng 0,6 lần độ cao của xung tới, và xung trên lò xo cao bằng 0,4 lần. (c) $\mathcal{R}^2 = 0{,}36$ quay lại, và $4 \times 0{,}4^2 = 0{,}64$ đi tiếp. (d) Xung trên lò xo chuyển động với tốc độ bằng một phần tư, nên nó dài bằng một phần tư.
:::

::: answer exr:trw-bead
(c) Các tần số thấp đi qua và các tần số cao bị phản xạ. (d) $\omega = \qty{200}{rad/s}$, $f = \qty{31.8}{Hz}$.
:::

::: hint exr:trw-bead
Hạt chuyển động cùng sợi dây tại vị trí của nó, với vận tốc $w_\mathrm{t}$, và điều kiện thứ nhất $w_\mathrm{i} + w_\mathrm{r} = w_\mathrm{t}$ vẫn đúng. Với một chuyển động điều hòa, $\mathrm{d}/\mathrm{d}t$ trở thành một thừa số $i\omega$.
:::

::: solution exr:trw-bead
(a) Hợp lực dọc theo $y$ tác dụng lên hạt bằng $F_\mathrm{T}$ nhân với độ dốc bên phải trừ độ dốc bên trái. Như trong @der:trw-join, các độ dốc là $-w_\mathrm{t}/v$ bên phải và $-(w_\mathrm{i} - w_\mathrm{r})/v$ bên trái, nên lực là $Z(w_\mathrm{i} - w_\mathrm{r}) - Zw_\mathrm{t}$. Nó bằng $m\,\mathrm{d}w_\mathrm{t}/\mathrm{d}t$. (b) Thay $w_\mathrm{r} = w_\mathrm{t} - w_\mathrm{i}$ và $\mathrm{d}w_\mathrm{t}/\mathrm{d}t = i\omega w_\mathrm{t}$: $Z(2w_\mathrm{i} - w_\mathrm{t}) - Zw_\mathrm{t} = i\omega m\,w_\mathrm{t}$, nên $w_\mathrm{t} = 2Z w_\mathrm{i}/(2Z + i\omega m)$. Khi đó $\mathcal{R} = \mathcal{T} - 1 = -i\omega m/(2Z + i\omega m)$. (c) $|\mathcal{R}|^2 = \omega^2m^2/(4Z^2 + \omega^2m^2)$. Khi $\omega m \ll 2Z$ gần như không có gì phản xạ, và khi $\omega m \gg 2Z$ gần như toàn bộ phản xạ: hạt cho các tần số thấp đi qua và phản xạ các tần số cao. (d) $|\mathcal{R}|^2 = \tfrac12$ khi $\omega m = 2Z$, nên $\omega = 2(\qty{0.10}{kg/s})/(\qty{1.0e-3}{kg}) = \qty{200}{rad/s}$ và $f = \omega/2\pi = \qty{31.8}{Hz}$.
:::

::: answer exr:trw-probe
(a) 0,175. (b) \qty{7.44e6}{kg/(m^2 s)}. (c) \qty{0.125}{mm}. (d) \qty{4.49e6}{kg/(m^2 s)}.
:::

::: solution exr:trw-probe
(a) $4(3{,}4 \times 10^{7})(1{,}63 \times 10^{6})/(3{,}4 \times 10^{7} + 1{,}63 \times 10^{6})^2 = 0{,}175$. (b) $\sqrt{(3{,}4 \times 10^{7})(1{,}63 \times 10^{6})}\ \mathrm{kg/(m^2\,s)} = \qty{7.44e6}{kg/(m^2 s)}$. (c) $\lambda = (\qty{2500}{m/s})/(\qty{5.0e6}{Hz}) = \qty{0.50}{mm}$, và lớp dày $\lambda/4 = \qty{0.125}{mm}$. (d) $((3{,}4 \times 10^{7})(1{,}63 \times 10^{6})^2)^{1/3}\ \mathrm{kg/(m^2\,s)} = \qty{4.49e6}{kg/(m^2 s)}$. Một lớp một phần tư bước sóng chỉ triệt tiêu tiếng vọng ở một tần số. Một xung ngắn là tổng của các sóng điều hòa trên một dải tần số (Chương 9). Vì vậy đầu dò cần một lớp cho cả dải đi qua tốt, dù nó không triệt tiêu tiếng vọng hoàn toàn ở một tần số nào.
:::

::: answer exr:trw-local-energy
(b) Năng lượng giữa $a$ và $b$ thay đổi với tốc độ $P(a) - P(b)$. (c) $P = 0$ ở cả hai đầu.
:::

::: hint exr:trw-local-energy
Lấy đạo hàm $u$ theo quy tắc đạo hàm hàm hợp, và dùng $\partial^2 y/\partial x\,\partial t = \partial^2 y/\partial t\,\partial x$.
:::

::: solution exr:trw-local-energy
(a) $\partial u/\partial t = \mu\,y_t\,y_{tt} + F_\mathrm{T}\,y_x\,y_{xt}$, trong đó các chỉ số dưới là các đạo hàm riêng. $\partial P/\partial x = -F_\mathrm{T}(y_{xx}\,y_t + y_x\,y_{tx})$. Tổng là $y_t(\mu y_{tt} - F_\mathrm{T}y_{xx})$, bằng không theo @eq:weq-string. (b) $\dfrac{\mathrm{d}}{\mathrm{d}t}\displaystyle\int_a^b u\,\mathrm{d}x = -\int_a^b \frac{\partial P}{\partial x}\,\mathrm{d}x = P(a) - P(b)$. Năng lượng giữa $a$ và $b$ chỉ thay đổi bằng công suất đi vào tại $a$ trừ công suất đi ra tại $b$. Không có năng lượng nào xuất hiện hay biến mất ở bên trong. (c) Tại một đầu cố định $y_t = 0$, nên $P = 0$. Lấy $a$ và $b$ ở hai đầu: tổng năng lượng không thay đổi.
:::

::: answer exr:trw-underwater
(a) $1{,}11 \times 10^{-3}$. (b) Yếu hơn khoảng 30 đêxiben.
:::

::: solution exr:trw-underwater
(a) $4(412)(1{,}48 \times 10^{6})/(1{,}48 \times 10^{6} + 412)^2 = 1{,}11 \times 10^{-3}$. (b) $10\log_{10}(1{,}11 \times 10^{-3}) = -29{,}5$, nên âm thanh trong nước yếu hơn khoảng 30 đêxiben. Phần công suất còn lại phản xạ trở lại không khí, và gần như toàn bộ âm thanh ở lại phía trên mặt nước.
:::

::: answer exr:trw-power-history
(a) \qty{0.125}{s}, nên $f = \qty{4.0}{Hz}$. (b) \qty{0.50}{W} và \qty{0.25}{W}. (c) \qty{2.0}{cm}. (d) \qty{0.013}{J/m}.
:::

::: solution exr:trw-power-history
(a) Đồ thị có bốn đỉnh trong \qty{0.50}{s}, nên công suất có chu kì \qty{0.125}{s}. Công suất biến đổi theo bình phương của một hàm sin, và nó có hai đỉnh trong mỗi chu kì của sóng. Vậy sóng có chu kì \qty{0.25}{s} và $f = \qty{4.0}{Hz}$. (b) Công suất lớn nhất vào khoảng \qty{0.50}{W}. Giá trị trung bình của bình phương một hàm sin là một nửa, nên công suất trung bình là \qty{0.25}{W}. (c) $Z = \sqrt{(\qty{40}{N})(\qty{0.10}{kg/m})} = \qty{2.0}{kg/s}$ và $\omega = 2\pi(\qty{4.0}{Hz}) = \qty{25.1}{rad/s}$. Công suất lớn nhất là $Z\omega^2A^2$, nên $A = \sqrt{(\qty{0.50}{W})/((\qty{2.0}{kg/s})(\qty{25.1}{rad/s})^2)} = \qty{0.020}{m}$. (d) $v = \sqrt{(\qty{40}{N})/(\qty{0.10}{kg/m})} = \qty{20}{m/s}$. Theo @eq:trw-power-u, $\langle u \rangle = (\qty{0.25}{W})/(\qty{20}{m/s}) = \qty{0.013}{J/m}$.
:::

::: answer exr:trw-sketch-join
(a) $\mathcal{R} = -0{,}5$ và $\mathcal{T} = 0{,}5$. (b) Một xung lộn ngược sâu \qty{2.0}{cm} và rộng \qty{0.60}{m} với tâm tại \qty{-0.60}{m}, và một xung hướng lên cao \qty{2.0}{cm} và rộng \qty{0.20}{m} với tâm tại \qty{0.20}{m}. (c) 0,25 và 0,75 của năng lượng.
:::

::: solution exr:trw-sketch-join
(a) Với cùng một lực căng, $Z_2/Z_1 = \sqrt{9} = 3$, nên $\mathcal{R} = (1 - 3)/(1 + 3) = -0{,}5$ và $\mathcal{T} = 2/(1 + 3) = 0{,}5$. (b) Xung tới có độ cao \qty{4.0}{cm} và độ rộng \qty{0.60}{m}, và tâm của nó ở \qty{-0.90}{m}. Tâm của nó đi được \qty{1.50}{m} trên sợi dây nhẹ. Xung phản xạ là ảnh qua gương của quãng đường này, nên tâm của nó ở \qty{-0.60}{m}. Nó lộn ngược, sâu \qty{2.0}{cm} và rộng \qty{0.60}{m}. Tâm của xung truyền qua tới chỗ nối sau \qty{0.90}{m} của quãng đường. Trong thời gian của \qty{0.60}{m} cuối trên sợi dây nhẹ, nó đi được một phần ba quãng đường này trên sợi dây nặng, nên tâm của nó ở \qty{0.20}{m}. Nó cao \qty{2.0}{cm} và rộng bằng một phần ba, \qty{0.20}{m}. (c) Năng lượng của một xung tam giác là $2F_\mathrm{T}h^2/\ell$, trong đó $\ell$ là nửa độ rộng của nó. Xung phản xạ có độ cao bằng một nửa và cùng độ rộng, nên nó mang $0{,}5^2 = 0{,}25$ của năng lượng. Xung truyền qua có độ cao bằng một nửa và độ rộng bằng một phần ba, nên nó mang $0{,}5^2 \times 3 = 0{,}75$. Tổng bằng 1.
:::

::: answer exr:trw-middle
(a) \qty{-1.5}{cm} quay lại và \qty{1.5}{cm} vào đoạn nặng. (b) \qty{2.25}{cm} về bên phải và \qty{1.125}{cm} về bên trái. (c) Sau \qty{0.10}{s} và cách nhau \qty{3.0}{m}. (d) 0,25, 0,5625 và 0,1406, và 0,0469 trong đoạn nặng.
:::

::: solution exr:trw-middle
(a) $Z_2/Z_1 = 3$, nên tại chỗ nối thứ nhất $\mathcal{R} = -0{,}5$ và $\mathcal{T} = 0{,}5$. Xung quay lại sâu \qty{1.5}{cm}, và xung trong đoạn nặng cao \qty{1.5}{cm}. (b) Từ đoạn nặng vào sợi dây nhẹ $Z_2/Z_1 = 1/3$, nên $\mathcal{R} = (1 - 1/3)/(1 + 1/3) = 0{,}5$ và $\mathcal{T} = 2/(1 + 1/3) = 1{,}5$. Tại chỗ nối thứ hai $1{,}5 \times \qty{1.5}{cm} = \qty{2.25}{cm}$ đi ra về bên phải, và $0{,}5 \times \qty{1.5}{cm} = \qty{0.75}{cm}$ quay lại. Tại chỗ nối thứ nhất $1{,}5 \times \qty{0.75}{cm} = \qty{1.125}{cm}$ đi ra về bên trái, hướng lên, và \qty{0.375}{cm} quay lại vào đoạn nặng. (c) Tốc độ truyền sóng trong đoạn nặng là $(\qty{30}{m/s})/3 = \qty{10}{m/s}$. Lượt đi qua và quay lại mất $2(\qty{0.50}{m})/(\qty{10}{m/s}) = \qty{0.10}{s}$. Trong thời gian này xung thứ nhất đi được $(\qty{30}{m/s})(\qty{0.10}{s}) = \qty{3.0}{m}$. (d) Mỗi xung kéo dài cùng một khoảng thời gian, nên năng lượng của nó tỉ lệ với $Zh^2$. Xung tới có $Z_1(\qty{3.0}{cm})^2$. Các phần năng lượng là $(1{,}5/3{,}0)^2 = 0{,}25$, $(2{,}25/3{,}0)^2 = 0{,}5625$ và $(1{,}125/3{,}0)^2 = 0{,}1406$. Trong đoạn nặng còn lại $3 \times (0{,}375/3{,}0)^2 = 0{,}0469$. Tổng bằng 1.
:::

::: answer exr:trw-speaker
(b) \qty{8.0e-3}{W/m^2} và \qty{8.8e-4}{W/m^2}. (c) \qty{4.4e-8}{W}. (d) Diện tích mà công suất đi qua không tăng.
:::

::: solution exr:trw-speaker
(a) Cùng một công suất đi qua mỗi mặt cầu quanh nguồn, vì không khí giữ năng lượng. Diện tích của một mặt cầu là $4\pi r^2$. Trong @fig:trw-exr-sphere, phần âm thanh giữa các đường thẳng phủ một diện tích gấp bốn lần trên mặt cầu bán kính $2r$, nên cường độ ở đó bằng một phần tư. (b) $I = P/(4\pi r^2)$ cho $(\qty{0.10}{W})/(4\pi(\qty{1.0}{m})^2) = \qty{8.0e-3}{W/m^2}$ và $(\qty{0.10}{W})/(4\pi(\qty{3.0}{m})^2) = \qty{8.8e-4}{W/m^2}$. (c) $(\qty{8.8e-4}{W/m^2})(\qty{0.50e-4}{m^2}) = \qty{4.4e-8}{W}$. (d) Trong một ống, công suất đi qua cùng một diện tích ở mỗi khoảng cách. Nếu thành ống và không khí giữ năng lượng, cường độ giữ nguyên dọc theo ống. Trong một ống thật nó giảm chậm, do các mất mát ở thành ống.
:::

::: answer exr:trw-whip
(a) \qty{22.4}{m/s} và \qty{2.24}{kg/s} ở cán, \qty{224}{m/s} và \qty{0.224}{kg/s} ở ngọn. (b) 3,16. (c) \qty{63}{m/s}, và một tỉ số khoảng $8{,}7 \times 10^{4}$. (d) \qty{1.1}{m} và \qty{11}{m}.
:::

::: solution exr:trw-whip
(a) $v = \sqrt{F_\mathrm{T}/\mu}$ và $Z = \sqrt{F_\mathrm{T}\mu}$. Ở cán $v = \sqrt{(\qty{50}{N})/(\qty{0.10}{kg/m})} = \qty{22.4}{m/s}$ và $Z = \sqrt{(\qty{50}{N})(\qty{0.10}{kg/m})} = \qty{2.24}{kg/s}$. Ở ngọn $v = \qty{224}{m/s}$ và $Z = \qty{0.224}{kg/s}$. (b) Công suất trung bình là $\tfrac12 Z\omega^2A^2$, và $\omega$ như nhau dọc theo roi. Nếu công suất như nhau tại mỗi điểm, $ZA^2$ như nhau, nên $A$ tỉ lệ với $Z^{-1/2}$. Tỉ số là $\sqrt{2{,}24/0{,}224} = \sqrt{10} = 3{,}16$. (c) Công suất là $Zw^2$, nên vận tốc $w$ cũng biến đổi theo $Z^{-1/2}$. Ngọn chuyển động với vận tốc $3{,}16 \times \qty{20}{m/s} = \qty{63}{m/s}$. Để đạt \qty{343}{m/s}, vận tốc phải tăng $343/20 = 17{,}2$ lần. Khi đó $Z$ phải giảm $17{,}2^2 = 294$ lần, và $\mu$ giảm $294^2 = 8{,}7 \times 10^{4}$ lần. (d) Chiều dài là $v\tau$: $(\qty{22.4}{m/s})(\qty{0.05}{s}) = \qty{1.1}{m}$ ở cán và \qty{11}{m} ở ngọn. Gần ngọn, xung dài hơn cả cái roi, nên sự thay đổi của $\mu$ dọc theo xung không chậm, và một phần của xung phản xạ. Mô hình thay đổi chậm không còn đúng ở đó.
:::

::: answer exr:trw-ring-mass
(c) Ở tần số thấp vòng chuyển động như một đầu tự do, với $\mathcal{R} = 1$. Ở tần số cao nó gần như không chuyển động, và nó tác động như một đầu cố định, với $\mathcal{R} = -1$. (d) $\omega = \qty{100}{rad/s}$, $f = \qty{15.9}{Hz}$.
:::

::: hint exr:trw-ring-mass
Sợi dây kéo vòng dọc theo sợi dây. Thành phần của lực kéo theo phương ngang qua cột bằng $-F_\mathrm{T}$ nhân với độ dốc. Với các sóng, $\partial/\partial x$ trở thành $\mp ik$, và $F_\mathrm{T}k = Z\omega$.
:::

::: solution exr:trw-ring-mass
(a) Cột nhẵn, nên nó chỉ đẩy vòng dọc theo $x$. Theo phương ngang qua cột, chỉ có sợi dây kéo vòng. Sợi dây nằm bên trái vòng, nên lực kéo của nó theo phương ngang qua cột là $-F_\mathrm{T}\,\partial y/\partial x$. Điều này cho $m\,\mathrm{d}^2y/\mathrm{d}t^2 = -F_\mathrm{T}\,\partial y/\partial x$ tại $x = 0$. (b) Tại $x = 0$, $y = \operatorname{Re}((a + b)e^{i\omega t})$ và $\partial y/\partial x = \operatorname{Re}(ik(b - a)e^{i\omega t})$. Phương trình ở (a) cho $-m\omega^2(a + b) = iF_\mathrm{T}k(a - b) = iZ\omega(a - b)$. Chia cho $-\omega$ và gom các số hạng: $b(iZ - m\omega) = a(iZ + m\omega)$. Nhân cả tử và mẫu với $-i$: $\mathcal{R} = b/a = (Z - i\omega m)/(Z + i\omega m)$. Tử và mẫu là hai số phức liên hợp, nên chúng có cùng độ lớn, và $|\mathcal{R}| = 1$. Không có năng lượng nào đi qua vòng. (c) Với $\omega m \ll Z$, $\mathcal{R} \to 1$, như tại một đầu tự do. Vòng quá nhẹ để cản sợi dây. Với $\omega m \gg Z$, $\mathcal{R} \to -1$, như tại một đầu cố định. Vòng quá nặng để đi theo sợi dây. Ở giữa hai trường hợp đó, sóng phản xạ có đủ độ cao và một độ lệch pha. (d) $\mathcal{R} = -i$ khi $Z - i\omega m = -i(Z + i\omega m) = \omega m - iZ$, nên $\omega m = Z$. Khi đó $\omega = (\qty{0.20}{kg/s})/(\qty{2.0e-3}{kg}) = \qty{100}{rad/s}$ và $f = \qty{15.9}{Hz}$.
:::

::: answer exr:trw-lab-thin
(a) Đo được 0,17 và 1,12, dự đoán 0,17 và 1,17. (b) 0,95. (c) 0,70 và \qty{0.0098}{kg/m}. (d) 0,92.
:::

::: solution exr:trw-lab-thin
(a) $\mathcal{R} = 6{,}8/41{,}0 = 0{,}17$ và $\mathcal{T} = 46{,}1/41{,}0 = 1{,}12$. Cân cho $Z_2/Z_1 = \sqrt{0{,}0100/0{,}0200} = 0{,}71$, nên $\mathcal{R} = (1 - 0{,}71)/(1 + 0{,}71) = 0{,}17$ và $\mathcal{T} = 2/(1 + 0{,}71) = 1{,}17$. (b) $\mathcal{T} - \mathcal{R} = 1{,}12 - 0{,}17 = 0{,}95$. Bốn lần đo của bài thực hành cho 0,95 tới 0,97, nên lần đo này cho thấy cùng một mất mát. (c) $Z_2/Z_1 = 1 - 2(0{,}17/1{,}12) = 0{,}70$. Khi đó $\mu_2 = 0{,}70^2 \times \qty{0.0200}{kg/m} = \qty{0.0098}{kg/m}$, so với \qty{0.0100}{kg/m} từ cân. (d) $0{,}17^2 + 0{,}71 \times 1{,}12^2 = 0{,}92$. Chỗ nối giữ năng lượng. Các xung mất khoảng 4 phần trăm độ cao của chúng trên quãng đường \qty{1.60}{m} giữa các vạch, và $0{,}96^2 = 0{,}92$.
:::

::: answer exr:trw-pulse-points
(a) $+0{,}050$, 0 và $-0{,}10$. (b) \qty{1.0}{m/s} đi xuống, đứng yên, và \qty{2.0}{m/s} đi lên. (c) \qty{0.050}{J/m} và \qty{1.0}{W}, bằng không, và \qty{0.20}{J/m} và \qty{4.0}{W}.
:::

::: solution exr:trw-pulse-points
(a) Đường thẳng tại $P_1$ đi lên \qty{1}{cm} trên \qty{0.20}{m}, nên độ dốc là $+0{,}050$. Đỉnh có độ dốc 0. Đường thẳng tại $P_3$ đi xuống \qty{2}{cm} trên \qty{0.20}{m}, nên độ dốc là $-0{,}10$. (b) $v = \sqrt{(\qty{20}{N})/(\qty{0.050}{kg/m})} = \qty{20}{m/s}$. Với một xung $y = f(x - vt)$ chuyển động sang phải, vận tốc là $w = \partial y/\partial t = -v\,\partial y/\partial x$ (@sec:trw-power). Tại $P_1$, $w = -(\qty{20}{m/s})(0{,}050) = \qty{-1.0}{m/s}$, nên sợi thừng đi xuống. Tại đỉnh $w = 0$. Tại $P_3$, $w = \qty{2.0}{m/s}$, đi lên. Mặt trước của xung đi lên và mặt sau của nó đi xuống. (c) Theo @eq:trw-energy-equal, $u = F_\mathrm{T}(\partial y/\partial x)^2$, và theo @eq:trw-power-u, $P = vu$. Tại $P_1$, $u = (\qty{20}{N})(0{,}050)^2 = \qty{0.050}{J/m}$ và $P = \qty{1.0}{W}$. Tại đỉnh cả hai bằng không. Tại $P_3$, $u = (\qty{20}{N})(0{,}10)^2 = \qty{0.20}{J/m}$ và $P = \qty{4.0}{W}$. (d) $Z = \sqrt{(\qty{20}{N})(\qty{0.050}{kg/m})} = \qty{1.0}{kg/s}$. $Zw^2$ cho \qty{1.0}{W} tại $P_1$ và \qty{4.0}{W} tại $P_3$, như ở (c).
:::
