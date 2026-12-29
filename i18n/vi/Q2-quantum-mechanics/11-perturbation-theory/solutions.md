---
title: Lời giải
source: content/Q2-quantum-mechanics/11-perturbation-theory/solutions.md
source_hash: "9b77acd7"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ptb-small
1. Với một số hạng có độ lớn thay đổi theo vị trí, sao cho mật độ của các mức có vai trò. Một cái gờ ở chính giữa nâng các mức 1 và 3, và hầu như không nâng mức 2.
2. Không. Ở đây $E_1 = \qty{3.8}{meV}$, và mức kế tiếp chỉ cách $\qty{11}{meV}$. Cái bậc cao hơn bốn lần khoảng cách ấy.
3. Tốt hơn. Các mức rời xa nhau theo $1/L^2$, nên cùng một cái bậc thì nhỏ hơn so với khoảng cách của chúng.
:::

::: answer chk:ptb-first
1. Bằng không, vì mật độ của mọi trạng thái đều đối xứng.
2. Mức thứ ba. Trạng thái của nó có một nút ở $x = \frac13L$.
3. Với biên độ $0{,}02/0{,}50 = 0{,}04$. Bạn gặp nó trong $0{,}04^2 = 0{,}0016$ số lần đo, tức là 16 lần trong 10 000 lần.
:::

::: answer chk:ptb-second
1. Chỉ các trạng thái có $n$ chẵn được nối với trạng thái 3. Mức 2 đẩy nó lên. Các mức 4, 6 và cứ thế tiếp tục đẩy nó xuống. Tổng là âm, nên các mức ở trên mạnh hơn.
2. Mỗi mức dời đi $W^2/D = 0{,}01/2{,}0 = \qty{5.0}{meV}$. Giá trị chính xác là $\sqrt{1 + 0{,}01} - 1 = \qty{4.99}{meV}$.
3. Đi $4 \times 23 = \qty{93}{neV}$ (tính khi chưa làm tròn). Nó giữ nguyên, vì độ dịch phụ thuộc vào $\mathcal{E}^2$. Chỉ lưỡng cực là quay ngược lại.
:::

::: answer chk:ptb-test
1. Đi $\frac34 \times 0{,}001 \times 25 = 0{,}019$, tính theo đơn vị $\hbar\omega$.
2. Sau số hạng thứ chín hoặc thứ mười. Sai số khoảng 0,0004.
3. Không. Ở bậc hai, trạng thái cơ bản luôn đi xuống.
:::

::: answer chk:ptb-degenerate
1. Các độ dịch là $+3$ và $-\qty{3}{meV}$. Các trạng thái là $(\lvert1\rangle + \lvert2\rangle)/\sqrt2$ và $(\lvert1\rangle - \lvert2\rangle)/\sqrt2$.
2. Không có gì xảy ra. Cả hai kiểu rung đều có một đường nút đi qua chính giữa.
3. Không. Mọi trạng thái dời đi như nhau, và mọi hỗn hợp đều đúng.
:::

::: answer chk:ptb-stark
1. $3ea_0\mathcal{E} = \qty{0.32}{meV}$. Vậy ba mức cách nhau $\qty{0.32}{meV}$.
2. Theo $\mathcal{E}^2$. Mức 3s không có bạn cặp nào ở cùng năng lượng.
3. Thành năm mức. Mức ở giữa có ba trạng thái.
:::

::: answer chk:ptb-fine
1. $j = \frac52$ với 6 trạng thái và $j = \frac72$ với 8 trạng thái. Cộng lại là 14, đúng bằng $2 \times (2l + 1)$ khi $l = 3$.
2. Thành ba, với $j = \frac12$, $\frac32$ và $\frac52$. Mức có $j = \frac52$ nằm cao nhất.
3. Theo $Z^4 = 16$.
:::

::: answer chk:ptb-zeeman
1. Thành bốn. Khoảng cách là $\frac43\mu_\mathrm{B}B = \qty{0.77}{\micro eV}$, tức là $\qty{187}{MHz}$.
2. Năm: $m_l + 2m_s$ có các giá trị 2, 1, 0, $-1$ và $-2$, và số 0 xuất hiện hai lần.
3. Các trạng thái có $m_j = \frac32$ và $m_j = -\frac32$. Mỗi số này chỉ có một trạng thái, nên không có bạn cặp nào để trộn.
:::

::: answer chk:ptb-lab
1. Khi chỉ có tốc độ, nó là $0{,}2163 \times (0{,}4 - 0{,}25) = \qty{0.0324}{cm^{-1}}$. Khi có cả hai, nó là $0{,}2163 \times (0{,}3333 - 0{,}25) = \qty{0.0180}{cm^{-1}}$.
2. Khoảng $\qty{0.0004}{nm}$. Bước sóng ấy nhỏ quá.
3. Lại là $-\qty{1.04}{GHz}$, vì nguyên nhân nằm ở mức 2s.
:::

## Bài tập

::: answer exr:ptb-tilt
(a) $\qty{0.050}{eV}$ cho cả hai. (b) 0,064; có. (c) Khoảng $-\qty{1.1}{meV}$.
:::

::: solution exr:ptb-tilt
(a) Mật độ của mọi trạng thái đối xứng qua chính giữa. Vì thế độ cao trung bình của sàn bằng độ cao ở chính giữa, $\qty{0.050}{eV}$, với $n = 1$ cũng như với $n = 7$.

(b) $E_1 = \qty{0.376}{eV}/4 = \qty{0.094}{eV}$ và $E_2 - E_1 = 3E_1 = \qty{0.282}{eV}$. Biên độ là $-\qty{0.018}{eV}/(-\qty{0.282}{eV}) = 0{,}064$. Số này nhỏ hơn 1 nhiều, nên cái dốc là một số hạng nhỏ.

(c) Mức 2 cho $-(\qty{0.018}{eV})^2/\qty{0.282}{eV} = -\qty{1.1}{meV}$. Các mức khác góp thêm rất ít. Kết quả bằng 2 phần trăm của bậc một.
:::

::: answer exr:ptb-find-bump
(a) $x = 0{,}2$; 0,4; 0,6 hoặc $0{,}8\,L$. (b) 0,2 hoặc $0{,}8\,L$. (c) $\qty{0.10}{eV}$. (d) Không.
:::

::: solution exr:ptb-find-bump
(a) Mức 5 không dời đi, nên trạng thái của nó có một nút ở cái gờ. Các nút bên trong hộp nằm ở $x/L = 0{,}2$; 0,4; 0,6 và 0,8. (Hai thành cũng là nút, nhưng một cái gờ ở đó sẽ không nâng mức nào cả.)

(b) Độ dịch tỉ lệ với $\sin^2(n\pi x/L)$. Trên hình, chúng là $\qty{3.5}{meV}$ với $n = 1$ và $\qty{9.0}{meV}$ với $n = 2$. Ở $x = 0{,}2\,L$, hai bình phương là 0,35 và 0,90, và điều này khớp. Ở $x = 0{,}4\,L$, chúng sẽ là 0,90 và 0,35. Vậy cái gờ ở 0,2 hoặc ở $0{,}8\,L$.

(c) Với một cái gờ hẹp, độ dịch là $V\,b\cdot\frac2L\sin^2(n\pi x/L)$. Vậy $\qty{3.5}{meV} = V \times 0{,}05 \times 2 \times 0{,}35$, và $V = \qty{0.10}{eV}$.

(d) Không. Mọi mật độ của cái hộp đều đối xứng qua chính giữa. Ở bậc một, vị trí $x$ và vị trí $L - x$ cho cùng độ dịch ở mọi mức. Do tính đối xứng của cái hộp, điều này đúng ở mọi bậc. Bạn phải phá vỡ sự đối xứng, chẳng hạn bằng một cái sàn dốc.
:::

::: hint exr:ptb-nucleus
Ở câu (b), hãy đưa $|\psi(0)|^2$ ra ngoài tích phân, rồi cộng các vỏ có thể tích $4\pi r^2\,\mathrm{d}r$ từ tâm đến $r_\mathrm{p}$. Để có dạng thứ hai, dùng $|\psi(0)|^2 = 1/(\pi n^3a_0^3)$. Ở câu (d), hãy xem độ dịch phụ thuộc vào $E_\mathrm{R}$ và vào $a_0$ như thế nào.
:::

::: answer exr:ptb-nucleus
(c) $\qty{4.6e-9}{eV}$ hay $\qty{1.1}{MHz}$. (d) $\qty{3.7}{meV}$. (e) 10 phần trăm, tức là $\qty{0.36}{meV}$.
:::

::: solution exr:ptb-nucleus
(a) Bên ngoài vỏ không có gì thay đổi. Bên trong, thế năng là $-e^2/4\pi\varepsilon_0r_\mathrm{p}$ chứ không phải $-e^2/4\pi\varepsilon_0r$. Vậy với $r < r_\mathrm{p}$,
$$ \hat{H}' = \frac{e^2}{4\pi\varepsilon_0}\left(\frac1r - \frac{1}{r_\mathrm{p}}\right) . $$
Nó dương: lực hút yếu hơn lực hút của một điện tích điểm.

(b) Đưa $|\psi(0)|^2$ ra ngoài tích phân. Với các vỏ có thể tích $4\pi r^2\mathrm{d}r$,
$$ E^{(1)} = \frac{e^2}{\varepsilon_0}\,|\psi(0)|^2\int_0^{r_\mathrm{p}}\left(r - \frac{r^2}{r_\mathrm{p}}\right)\mathrm{d}r = \frac{e^2}{\varepsilon_0}\,|\psi(0)|^2\,\frac{r_\mathrm{p}^2}{6} . $$
Với $|\psi(0)|^2 = 1/(\pi n^3a_0^3)$ và $e^2 = 8\pi\varepsilon_0a_0E_\mathrm{R}$, bạn được dạng thứ hai.

(c) $\frac43 \times \qty{13.6}{eV} \times (0{,}84 \times 10^{-15}/5{,}29 \times 10^{-11})^2 = \qty{4.6e-9}{eV}$. Chia cho $h$, ta được $\qty{1.1}{MHz}$. Phần dư của trạng thái cơ bản trong bài thực hành là khoảng $\qty{8}{GHz}$, lớn gấp bảy nghìn lần. Độ lớn của proton không phải là lí do.

(d) Tỉ số $r_\mathrm{p}/a$ tăng 186 lần, và $E_\mathrm{R}$ cũng vậy. Vậy độ dịch tăng $186^3 = 6{,}4 \times 10^6$ lần. Với $n = 2$ có thêm thừa số $\frac18$. Kết quả là $\qty{3.7}{meV}$.

(e) Độ dịch tỉ lệ với $r_\mathrm{p}^2$, và $(0{,}88/0{,}84)^2 = 1{,}10$. Vậy nó sẽ lớn hơn 10 phần trăm, tức là thêm $\qty{0.36}{meV}$. Trong hiđrô thông thường, cùng câu hỏi ấy chỉ là chuyện khoảng $\qty{0.1}{MHz}$ ở mức 1s. Muon làm tác dụng của độ lớn proton mạnh đến mức không thể bỏ sót.
:::

::: answer exr:ptb-cross
(a) $\qty{0.40}{GHz}$. (b) $\qty{4.0}{GHz}$; $\qty{0.040}{GHz}$, chính xác là 0,0396. (c) Giữa khoảng 0,2 và $\qty{0.4}{T}$. (d) Tổng và hiệu, với hai phần bằng nhau.
:::

::: solution exr:ptb-cross
(a) Ở giao điểm, $D = 0$, và khoảng cách của hai mức là $2W$. Hình cho thấy ở đó, tại $\qty{0.30}{T}$, khoảng cách là $\qty{0.80}{GHz}$. Vậy $W = \qty{0.40}{GHz}$.

(b) Hai đường thẳng nằm ở $+2{,}0$ và $-\qty{2.0}{GHz}$, nên $D = \qty{4.0}{GHz}$. Độ đẩy là $W^2/D = 0{,}16/4{,}0 = \qty{0.040}{GHz}$. Giá trị chính xác là $\sqrt{2{,}0^2 + 0{,}4^2} - 2{,}0 = \qty{0.0396}{GHz}$.

(c) Ở nơi $W/D$ không nhỏ. Ở 0,2 và ở $\qty{0.4}{T}$, khoảng cách là $\qty{2.0}{GHz}$, và $W/D = 0{,}2$. Càng vào gần giữa, bậc hai càng sai nhanh, và ở $\qty{0.30}{T}$ nó không cho một con số nào cả.

(d) Ở đó, hai trạng thái cũ chung một mức. Các trạng thái đúng là $(\lvert1\rangle \pm \lvert2\rangle)/\sqrt2$, và bạn gặp mỗi trạng thái cũ trong một nửa số lần đo.
:::

::: answer exr:ptb-spring-field
(c) Parabol dời đi $F/m\omega^2$ và đi xuống $F^2/2m\omega^2$. (d) Tất cả đều bằng không.
:::

::: solution exr:ptb-spring-field
(a) Bậc một là $-F\langle x\rangle$. Các mật độ của lò xo đều đối xứng, nên $\langle x\rangle = 0$.

(b) Theo @eq:qho-neighbours, $x$ chỉ nối trạng thái $n$ với $n + 1$ và $n - 1$. Các bình phương là $\frac12x_0^2(n + 1)$ và $\frac12x_0^2n$. Các mẫu số là $-\hbar\omega$ và $+\hbar\omega$. Vậy
$$ E_n^{(2)} = \frac{F^2x_0^2}{2\hbar\omega}\,\bigl[-(n + 1) + n\bigr] = -\frac{F^2x_0^2}{2\hbar\omega} = -\frac{F^2}{2m\omega^2} , $$
vì $x_0^2 = \hbar/m\omega$.

(c) $\frac12m\omega^2x^2 - Fx = \frac12m\omega^2\left(x - \frac{F}{m\omega^2}\right)^2 - \frac{F^2}{2m\omega^2}$. Đó vẫn là cái lò xo ấy ở một vị trí khác, và mọi mức thấp hơn $F^2/2m\omega^2$.

(d) Độ dịch chính xác đúng bằng độ dịch bậc hai. Vậy mọi bậc cao hơn đều bằng không. Ở đây chuỗi kết thúc, và đó là một may mắn hiếm có.
:::

::: hint exr:ptb-exact-cloud
Ở câu (a), hãy viết $\chi = f\,\psi_{1\mathrm{s}}$. Khi ấy $\nabla^2(f\psi)$ có ba số hạng, và số hạng có $\nabla^2\psi$ triệt tiêu với thế năng và $E_1$. Dùng $\nabla^2z = 0$ và $\nabla^2(zr) = 4z/r$.
:::

::: answer exr:ptb-exact-cloud
(b) $E^{(2)} = -\frac98e^2\mathcal{E}^2a_0^2/E_\mathrm{R}$. (c) $\qty{7.42e-41}{C.m^2/V}$. (d) Khoảng hai phần ba.
:::

::: solution exr:ptb-exact-cloud
(a) Viết $\chi = f\,\psi$ với $\psi = \psi_{1\mathrm{s}}$. Các số hạng có $\nabla^2\psi$, $U$ và $E_1$ triệt tiêu, vì $\psi$ là nghiệm của phương trình cũ. Còn lại
$$ (\hat{H}_0 - E_1)\,f\psi = -\frac{\hbar^2}{2m}\left(\psi\,\nabla^2f + 2\,\nabla f\cdot\nabla\psi\right) . $$
Gradient của $\psi$ hướng vào trong, $\nabla\psi = -\psi/a_0$ dọc theo $r$. Lấy $f = z(1 + r/2a_0)$. Khi ấy $\nabla^2f = 2z/a_0r$, và độ dốc của $f$ dọc theo $r$ là $\frac zr(1 + r/a_0)$. Vậy dấu ngoặc là
$$ \psi\left[\frac{2z}{a_0r} - \frac{2}{a_0}\,\frac zr\left(1 + \frac{r}{a_0}\right)\right] = -\frac{2z}{a_0^2}\,\psi . $$
Với $\hbar^2/2ma_0^2 = E_\mathrm{R}$, điều này cho $(\hat{H}_0 - E_1)f\psi = 2E_\mathrm{R}\,z\,\psi$. Nhân với $-e\mathcal{E}/2E_\mathrm{R}$, và phương trình được thoả mãn.

(b) $E^{(2)} = -\frac{e^2\mathcal{E}^2}{2E_\mathrm{R}}\,\bigl\langle z^2(1 + r/2a_0)\bigr\rangle$. Trong một đám mây tròn, $\langle z^2r\rangle = \frac13\langle r^3\rangle = 2{,}5\,a_0^3$. Vậy giá trị trung bình là $(1 + 1{,}25)\,a_0^2$, và $E^{(2)} = -\frac98e^2\mathcal{E}^2a_0^2/E_\mathrm{R}$.

(c) So với $-\frac12\alpha_\mathrm{pol}\mathcal{E}^2$: $\alpha_\mathrm{pol} = \frac94e^2a_0^2/E_\mathrm{R}$. Với $e^2 = 8\pi\varepsilon_0a_0E_\mathrm{R}$, đó là $18\pi\varepsilon_0a_0^3 = 4{,}5 \times 4\pi\varepsilon_0a_0^3$. Giá trị là $4{,}5 \times 1{,}113 \times 10^{-10} \times 1{,}482 \times 10^{-31} = \qty{7.42e-41}{C.m^2/V}$.

(d) Từ @ex:ptb-polarizability, trạng thái 2p cho 2,96, và $2{,}96/4{,}5 = 0{,}66$. Phần còn lại đến từ các trạng thái p cao hơn và từ các trạng thái tự do ở trên giới hạn ion hoá.
:::

::: hint exr:ptb-attraction
Bình phương của $\hat{H}'$ có giá trị trung bình là một tổng các tích. Mọi số hạng chéo như $\langle x_1y_1\rangle$ đều bằng không.
:::

::: answer exr:ptb-attraction
(b) Các trạng thái mà *cả hai* nguyên tử đều ở một trạng thái p; $1{,}5\,E_\mathrm{R}$. (c) $16\,E_\mathrm{R}(a_0/R)^6$. (d) $-\qty{0.18}{meV}$.
:::

::: solution exr:ptb-attraction
(a) Giá trị trung bình của $x_1x_2$ là $\langle x_1\rangle\langle x_2\rangle = 0$, và các giá trị khác cũng vậy. Không nguyên tử nào có lưỡng cực của riêng mình.

(b) Mỗi số hạng chứa một toạ độ của mỗi electron. Vậy cả hai nguyên tử chuyển sang một trạng thái p. Cách rẻ nhất là 2p ở cả hai nguyên tử, và nó tốn $2 \times \frac34E_\mathrm{R} = 1{,}5\,E_\mathrm{R}$.

(c) Thay mọi mẫu số bằng $1{,}5\,E_\mathrm{R}$. Khi ấy tổng các bình phương trên mọi trạng thái là giá trị trung bình của $\hat{H}'^2$ (@eq:brk-closure). Các số hạng chéo bằng không, và $\langle x_1^2x_2^2\rangle = a_0^4$. Vậy giá trị trung bình của bình phương dấu ngoặc là $(1 + 1 + 4)\,a_0^4$. Với $e^2/4\pi\varepsilon_0 = 2E_\mathrm{R}a_0$,
$$ |E^{(2)}| < \frac{(2E_\mathrm{R}a_0)^2 \times 6a_0^4}{1.5\,E_\mathrm{R}\,R^6} = 16\,E_\mathrm{R}\left(\frac{a_0}{R}\right)^6 . $$

(d) Con số chính xác 13,0 nằm dưới cận ấy, đúng như phải thế, và chỉ thấp hơn một phần năm. Ở $R = 10\,a_0$, năng lượng là $-13{,}0 \times 13{,}6 \times 10^{-6}\,\mathrm{eV} = -\qty{0.18}{meV}$.

(e) Đó là độ dịch bậc hai của một trạng thái cơ bản, nên nó âm. Và nó lớn lên khi hai nguyên tử đến gần nhau. Vậy trên đường đi, năng lượng được giải phóng, và hai nguyên tử hút nhau. Lực này giữ heli lỏng lại với nhau, và nhờ nó mà con tắc kè đi được trên trần nhà.
:::

::: answer exr:ptb-when-stop
(a) Sau bậc sáu và sau bậc mười một. (b) Khoảng 0,001 và 0,00001. (c) Khoảng 33.
:::

::: solution exr:ptb-when-stop
(a) Tìm điểm thấp nhất của mỗi dãy chấm. Với các chấm đỏ, nó ở bậc 6, và bậc 7 cũng tốt như thế. Với các chấm đen, nó ở bậc 10 hoặc 11.

(b) Sai số lớn khoảng bằng số hạng nhỏ nhất: $1 \times 10^{-3}$ và $1{,}4 \times 10^{-5}$, theo đơn vị $\hbar\omega$.

(c) Bậc tốt nhất vào khoảng $1/3b$: công thức này cho 7 với 0,05 và 11 với 0,03. Với $b = 0{,}01$, nó khoảng 33. Không ai đi xa đến thế, vì ở đây vài bậc là đủ.
:::

::: answer exr:ptb-circuit
(b) $\omega/2\pi = \qty{5.30}{GHz}$ và $b = -0{,}019$. (c) Khoảng $-\qty{5}{MHz}$.
:::

::: solution exr:ptb-circuit
(a) Trong @eq:ptb-quartic-first, dấu ngoặc là $2n^2 + 2n + 1$. Với $n + 1$, nó lớn hơn $4(n + 1)$ đơn vị. Vậy bước ấy lớn thêm $\frac34b\hbar\omega \times 4(n + 1) = 3b(n + 1)\,\hbar\omega$.

(b) Bước thứ hai khác bước thứ nhất $3b\hbar\omega$, nên $3b\,\omega/2\pi = -\qty{0.30}{GHz}$. Bước thứ nhất là $\omega/2\pi - 0{,}30 = 5{,}00$, và $\omega/2\pi = \qty{5.30}{GHz}$. Khi ấy $b = -0{,}30/(3 \times 5{,}30) = -0{,}019$.

(c) $-\frac{21}{8}b^2 \times \qty{5.30}{GHz} = -2{,}625 \times 3{,}6 \times 10^{-4} \times \qty{5300}{MHz} = -\qty{5}{MHz}$. Nó bằng một phần nghìn của bước ấy.

(d) Với $b = 0$, mọi bước đều bằng nhau. Vi sóng đưa mạch từ 0 lên 1 sẽ đưa nó lên tiếp 2, 3 và cứ thế. Với $b = -0{,}019$, bước kế tiếp lệch đi $\qty{300}{MHz}$, và mạch ở lại trong hai mức thấp nhất của nó.
:::

::: answer exr:ptb-ring
(a) $-2W$. (b) Cả hai là $+W$. (c) $-\sqrt2\,W$, 0 và $+\sqrt2\,W$. (d) Tam giác, với $-4W$ so với $-2{,}83W$.
:::

::: solution exr:ptb-ring
(a) Bảng số và phép thử là
$$ \begin{pmatrix} 0 & -W & -W \\ -W & 0 & -W \\ -W & -W & 0 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} = -2W\begin{pmatrix} 1 \\ 1 \\ 1 \end{pmatrix} . $$

(b) Lấy một vectơ bất kì có $c_1 + c_2 + c_3 = 0$. Hàng thứ nhất cho $-W(c_2 + c_3) = +W\,c_1$, và các hàng khác cũng vậy. Vậy mọi vectơ như thế có độ dịch $+W$, và có hai vectơ độc lập. Tổng mọi độ dịch là $-2W + W + W = 0$, bằng tổng của đường chéo.

(c) Bây giờ các ô giữa nguyên tử 1 và nguyên tử 3 bằng không. Vectơ $(1, \sqrt2, 1)$ cho $-\sqrt2\,W$, vectơ $(1, 0, -1)$ cho 0, và $(1, -\sqrt2, 1)$ cho $+\sqrt2\,W$.

(d) Hai electron có spin ngược nhau đều có chỗ trong trạng thái thấp nhất. Tam giác cho $2 \times (-2W) = -4W$, còn dạng thẳng hàng cho $-2{,}83W$. Vậy tam giác thắng, và quả thật H₃⁺ là một tam giác.
:::

::: answer exr:ptb-where-grain
(a) 3,0. (b) $\qty{206.5}{Hz}$, ở bốn chấm. (c) Trên mép và ở chính giữa.
:::

::: solution exr:ptb-where-grain
(a) Theo @eq:ptb-grain, âm thấp dời đi $-\frac12\frac mM(u_{21}^2 + u_{12}^2)f$. Vậy giá trị là $2 \times \frac{2{,}8}{211{,}0} \times \frac{56}{0{,}50} = 3{,}0$. Hạt cát nằm đâu đó trên các đường khép kín có số 3.

(b) Giá trị cao nhất là 4,74. Nó cho $\Delta f = -\frac12 \times \frac{0{,}50}{56} \times 4{,}74 \times 211 = -\qty{4.5}{Hz}$, và âm là $\qty{206.5}{Hz}$. Hạt cát nằm ở một trong bốn chấm, trên các đường chéo của mặt trống.

(c) Ở nơi cả hai kiểu rung đều có nút: trên mép và đúng ở chính giữa.

(d) Kiểu (1, 1) thuộc về một mức riêng. Độ dịch của nó cho biết $u_{11}^2$ ở hạt cát, và giá trị này ứng với một bộ đường khép kín khác quanh chính giữa. Hạt cát nằm ở nơi hai đường cắt nhau. Do tính đối xứng của hình vuông, còn lại nhiều nhất tám vị trí như thế.
:::

::: answer exr:ptb-fan
(a) $n = 4$. (b) 1, 2, 3, 4, 3, 2, 1. (c) Cả chùm chỉ rộng khoảng $\qty{0.02}{eV}$.
:::

::: solution exr:ptb-fan
(a) Một mức tách thành $2n - 1$ đường. Hình có bảy đường, nên $n = 4$. Thử lại bằng độ dốc: các đường kề nhau cách nhau $\frac32n\,ea_0\mathcal{E} = 6\,ea_0\mathcal{E}$. Ở $\qty{1.0e7}{V/m}$, đó là $\qty{3.2}{meV}$, và hình cũng cho như vậy.

(b) Dãy số là 1, 2, 3, 4, 3, 2, 1. Tổng là $16 = n^2$.

(c) Ở $\qty{1.0e7}{V/m}$, hai đường ngoài cùng nằm ở $\pm\qty{9.5}{meV}$. Mức kế tiếp ở xa gấp hơn 30 lần. Vậy các trạng thái của nó đi vào với những biên độ nhỏ, và chúng chỉ có vai trò ở bậc hai.
:::

::: answer exr:ptb-large-atoms
(a) $\qty{47}{MHz}$. (b) $\qty{0.04}{MHz}$. (c) $\qty{0.21}{meV}$; ở khoảng $\qty{530}{V/m}$. (d) Khoảng $\qty{5}{GHz}$. Các nguyên tử cần thành kim loại bao quanh.
:::

::: solution exr:ptb-large-atoms
(a) Trạng thái cao nhất có $k = n - 1 = 49$. Độ dịch là $\frac32 \times 50 \times 49 \times ea_0\mathcal{E} = 3675 \times \qty{5.29e-11}{eV} = \qty{1.9e-7}{eV}$. Chia cho $h$, ta được $\qty{47}{MHz}$.

(b) Với $n = 2$, thừa số là 3 chứ không phải 3675. Độ dịch là $\qty{0.04}{MHz}$.

(c) $\qty{13.6}{eV} \times (1/2500 - 1/2601) = \qty{0.21}{meV}$. Trạng thái cao nhất của $n = 50$ đi lên với thừa số 3675, và trạng thái thấp nhất của $n = 51$ đi xuống với $\frac32 \times 51 \times 50 = 3825$. Chúng gặp nhau ở $\mathcal{E} = \qty{0.21}{meV}/(7500\,ea_0) = \qty{530}{V/m}$. Trên trường này, xét riêng từng $n$ không còn ý nghĩa.

(d) Mức ấy sẽ dời đi $100 \times \qty{47}{MHz} = \qty{4.7}{GHz}$, mà laser đo được những khoảng nhỏ hơn $\qty{1}{MHz}$. Vậy phải dùng thành kim loại để chặn cả những trường lạc yếu. Mặt kia của câu chuyện là một nguyên tử như thế làm cảm biến điện trường rất tốt.
:::

::: answer exr:ptb-deuterium
(a) Ở $\qty{656.2879}{nm}$. (b) $\qty{0.179}{nm}$, lớn gấp 13 lần.
:::

::: solution exr:ptb-deuterium
(a) Mọi số hạng của @eq:ptb-depth đều tỉ lệ với $R$. Vậy bước sóng đổi theo thừa số $109677{,}583/109707{,}427$, và vạch nằm ở $\qty{656.2879}{nm}$.

(b) Khoảng cách là $\qty{0.179}{nm}$. Nó lớn gấp 13 lần độ tách trong một chất khí. Bạn thấy được nó với một cách tử đơn giản.

(c) Hãy so sánh nhiều vạch. Giữa hai đồng vị, $\Delta\lambda/\lambda$ như nhau với mọi vạch, ở đây là $2{,}7 \times 10^{-4}$. Với cấu trúc tinh tế, khoảng cách theo *tần số* gần như nhau với mọi vạch kết thúc ở $n = 2$. Ngoài ra, với hai đồng vị, tỉ số độ mạnh phụ thuộc vào hỗn hợp trong đèn.
:::

::: answer exr:ptb-which-line
(b) 3,2 và $\qty{1.4}{GHz}$. (c) $n = 3$ và $n = 4$. (d) Phần yếu hơn, ở tần số thấp hơn.
:::

::: solution exr:ptb-which-line
(a) Nguyên tử xuất phát từ một mức p, vì $l$ phải đổi 1. Mức này có hai phần $j = \frac32$ và $j = \frac12$. Có 4 trạng thái với $j = \frac32$ và 2 trạng thái với $j = \frac12$, nên phần thứ nhất mạnh gấp đôi.

(b) Trong hình bên trái, hai phần cách nhau $\qty{3.2}{GHz}$, trong hình bên phải $\qty{1.4}{GHz}$.

(c) Theo @eq:ptb-fine, khoảng cách của $j = \frac12$ và $j = \frac32$ là $\alpha^2E_\mathrm{R}/2n^3$. Với $n = 2$, đó là $\qty{10.95}{GHz}$. Với $n = 3$, bạn được $10{,}95 \times \frac{8}{27} = \qty{3.24}{GHz}$, và với $n = 4$ là $10{,}95 \times \frac18 = \qty{1.37}{GHz}$. Vậy vạch bên trái xuất phát từ 3p, và vạch bên phải xuất phát từ 4p.

(d) Mức có $j = \frac12$ nằm sâu hơn, nên photon của nó có ít năng lượng hơn.
:::

::: answer exr:ptb-no-spin
(a) $-147{,}1$ và $-\qty{26.4}{\micro eV}$. (b) $\qty{29.2}{GHz}$, lớn gần gấp ba giá trị đo được.
:::

::: solution exr:ptb-no-spin
(a) Xem @ex:ptb-fine: $-\qty{147.1}{\micro eV}$ cho 2s và $-\qty{26.4}{\micro eV}$ cho 2p.

(b) Khoảng cách là $\qty{120.7}{\micro eV}$, và chia cho $h$ thì được $\qty{29.2}{GHz}$. Độ tách đo được là $\qty{10.97}{GHz}$. Vậy một lí thuyết không có spin cho kết quả lớn gấp 2,7 lần. Với một hạt không có spin, độ nhoè cũng không có, nên đây là toàn bộ câu trả lời của một lí thuyết như thế.

(c) Bạn dùng @eq:ptb-speed, không có số hạng của spin, và $E_\mathrm{R}$ với khối lượng của pion. Lấy khối lượng rút gọn thì còn tốt hơn. Pion nặng gấp 273 lần electron. Vậy $E_\mathrm{R}$ là vài nghìn electronvôn, và các vạch là tia X. Cấu trúc tinh tế của chúng theo đúng công thức không có spin. Đó là một phép thử tốt cho thấy pion không có spin.
:::

::: answer exr:ptb-middle
(a) Bằng không. (c) Tương tác ấy không làm nó dời đi, tốc độ thì có.
:::

::: solution exr:ptb-middle
(a) Có $2l + 2$ trạng thái với $j = l + \frac12$ và $2l$ trạng thái với $j = l - \frac12$. Tổng là
$$ \frac{2l + 2}{(l + 1)(2l + 1)} - \frac{2l}{l\,(2l + 1)} = \frac{2 - 2}{2l + 1} = 0 . $$

(b) Tổng trên đường chéo của một bảng số thì như nhau trong mọi cơ sở. Ở các trạng thái có $m_l$ và $m_s$ rõ, giá trị trung bình của $\hat{\mathbf{L}}\cdot\hat{\mathbf{S}}$ là $\hbar^2m_lm_s$. Với mỗi $m_l$ có hai giá trị $m_s = \pm\frac12$, và chúng triệt tiêu nhau.

(c) Trong một ngọn đèn, mọi trạng thái của mức đều thường gặp như nhau. Vậy vị trí trung bình của vạch không cảm thấy tương tác ấy. Số hạng của tốc độ thì âm với mọi trạng thái, nên nó làm điểm giữa dời đi.
:::

::: answer exr:ptb-inner
(a) $\qty{0.15}{T}$. (b) $\qty{0.062}{T}$. (c) $\qty{8.9}{\micro eV}$, ở $\qty{0.15}{T}$.
:::

::: solution exr:ptb-inner
(a) Theo @eq:ptb-one-over-cube, khi $l$ cố định, trung bình của $1/r^3$ tỉ lệ với $1/n^3$. Vậy từ trường là $0{,}52 \times \frac{8}{27} = \qty{0.15}{T}$.

(b) Với 3d, công thức cho $\langle1/\rho^3\rangle = 2/(27 \times 6 \times 5) = 1/405$. Với 2p, nó là $1/24$. Với $L$ gấp đôi, từ trường là $0{,}52 \times 2 \times \frac{24}{405} = \qty{0.062}{T}$.

(c) $\xi$ cũng tỉ lệ với $\langle1/r^3\rangle$, nên nó là $30{,}2 \times \frac{8}{27} = \qty{8.9}{\micro eV}$. Trường mà ở đó $\mu_\mathrm{B}B = \xi$ lại chính là trường bên trong, $\qty{0.15}{T}$.
:::

::: answer exr:ptb-strong
(a) $\mu_\mathrm{B}B$ lớn gấp 9,6 lần; mạnh. (b) $+594$, $+289$, $-15$ (hai lần), $-289$ và $-\qty{564}{\micro eV}$. (c) $\qty{15}{\micro eV}$.
:::

::: solution exr:ptb-strong
(a) $\mu_\mathrm{B}B = 5{,}79 \times 10^{-5} \times 5{,}0\,\mathrm{eV} = \qty{289}{\micro eV}$. Số này lớn gấp 9,6 lần $\xi$, nên trường là mạnh.

(b)

| $m_l$ | $m_s$ | phần của trường ($\mu$eV) | phần của tương tác ($\mu$eV) | độ dịch ($\mu$eV) |
| --- | --- | --- | --- | --- |
| 1 | $+\frac12$ | $+579$ | $+15$ | $+594$ |
| 0 | $+\frac12$ | $+289$ | 0 | $+289$ |
| $-1$ | $+\frac12$ | 0 | $-15$ | $-15$ |
| 1 | $-\frac12$ | 0 | $-15$ | $-15$ |
| 0 | $-\frac12$ | $-289$ | 0 | $-289$ |
| $-1$ | $-\frac12$ | $-579$ | $+15$ | $-564$ |

(c) Nhiều nhất là $\frac12\xi = \qty{15}{\micro eV}$. Bên cạnh nó còn có bậc hai, với cỡ $\xi^2/\mu_\mathrm{B}B$, khoảng $\qty{2}{\micro eV}$.
:::

::: answer exr:ptb-sodium
(a) $\pm\frac23$ và $\pm\frac43$; $\pm\frac13$, $\pm1$ và $\pm\frac53$. (b) Hình bên trái thuộc về $3\mathrm{p}_{1/2}$ và hình bên phải thuộc về $3\mathrm{p}_{3/2}$. (c) $\qty{1.5}{T}$. (d) Có.
:::

::: solution exr:ptb-sodium
(a) Vị trí của một phần là $g_jm_j$ của trạng thái trên trừ $2m_j$ của trạng thái dưới. Trạng thái dưới có $+1$ hoặc $-1$.

Từ $3\mathrm{p}_{1/2}$, các trạng thái trên ở $\pm\frac13$. Trừ đi $\pm1$, ta được $-\frac23$, $+\frac43$, $-\frac43$ và $+\frac23$: bốn phần.

Từ $3\mathrm{p}_{3/2}$, các trạng thái trên ở $\pm2$ và $\pm\frac23$. Từ $+2$, chỉ bước nhảy đến $+1$ là được phép, và nó cho $+1$. Từ $+\frac23$, bạn được $-\frac13$ và $+\frac53$. Làm lại với các dấu ngược lại, ta có tất cả sáu phần.

(b) Hình bên trái có bốn phần và hình bên phải có sáu phần. Vậy hình bên trái là vạch xuất phát từ $3\mathrm{p}_{1/2}$.

(c) Trong hình bên trái, các phần ngoài cùng nằm ở $\pm\qty{28}{GHz}$, và đó là $\frac43\mu_\mathrm{B}B/h$. Vậy $\mu_\mathrm{B}B/h = \qty{21}{GHz}$. Với $\qty{14.0}{GHz}$ cho mỗi tesla, từ trường là $\qty{1.5}{T}$. Trong hình bên phải, các phần ngoài cùng ở $\pm\qty{35}{GHz}$ cho cùng kết quả.

(d) $\qty{21}{GHz}$ bằng khoảng một phần hai mươi lăm của $\qty{515}{GHz}$. Vậy trường này là yếu, dù nó mạnh như trong máy chụp cộng hưởng từ ở bệnh viện.
:::
