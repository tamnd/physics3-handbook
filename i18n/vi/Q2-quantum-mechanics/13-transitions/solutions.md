---
title: Lời giải
source: content/Q2-quantum-mechanics/13-transitions/solutions.md
source_hash: "2588dc20"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:tdp-two-states
1. Phần sang bên kia vẫn là 1, vì hai mức bằng nhau. Việc chuyển sang mất thời gian gấp đôi.
2. $1/(1 + 4) = 0{,}20$. Cực đại đầu tiên đến sau $\pi/(\sqrt5\,\Omega)$. Như thế là sớm hơn, bằng 0,45 lần thời gian của hai mức bằng nhau.
3. Cũng như theo chiều kia, $\Omega^2/(\Omega^2 + \omega_0^2)$. Bảng số của $\hat{H}$ không ưu tiên trạng thái nào trong hai trạng thái.
:::

::: answer chk:tdp-rabi
1. Xác suất lớn nhất vẫn là 1. Thời gian $\pi/\Omega$ chỉ còn một nửa.
2. Xác suất đi từ $\frac{1}{401}$ tới $\frac{4}{404}$, tức là lớn gần gấp bốn lần. Thời gian hầu như không đổi, vì $\delta$ quyết định nhịp.
3. Mũi tên đã trở về, nhưng trạng thái có thừa số $-1$, như sau mọi vòng quay trọn (@sec:spn-full-turn). Bạn chỉ thấy dấu này nếu so sánh với một phần không bị đẩy.
:::

::: answer chk:tdp-resonance
1. $0{,}80/\qty{20}{\micro s} = \qty{40}{kHz}$.
2. Bằng không. Tại cộng hưởng, mũi tên quay trọn một vòng và kết thúc ở chỗ nó bắt đầu.
3. Công thức Rabi chỉ chứa hiệu $\delta = \omega - |\gamma|B_0$. Bạn thay đổi số nào trong hai số cũng như nhau.
:::

::: answer chk:tdp-pulses
1. $\qty{16}{\micro s}$. Để lật trong $\qty{8}{\micro s}$, từ trường phải mạnh gấp đôi.
2. Hai xung cộng lại thành $180°$, nên $P_2 = 1$. Với $\delta T = 180°$, xung thứ hai xoá đi việc của xung thứ nhất, và $P_2 = 0$.
3. $1/T = \qty{100}{Hz}$.
:::

::: answer chk:tdp-first-order
1. Nó lớn quá khoảng một phần ba của 0,06, tức là 2 phần trăm.
2. Biên độ lớn gấp đôi, nên xác suất lớn gấp bốn: 0,016.
3. Dễ hơn. $\omega\tau$ chỉ còn một nửa, nên số mũ chỉ còn một phần tư số mũ cũ. Thừa số $1/(\hbar\omega)$ cũng tăng.
:::

::: answer chk:tdp-golden-rule
1. Tốc độ lớn gấp chín lần, và thời gian sống chỉ còn một phần chín.
2. Mật độ trạng thái lớn gấp đôi, và tốc độ cũng vậy.
3. Không. Năm mức không làm thành một tổng trơn. Xác suất đi qua đi lại mà không theo quy luật đơn giản nào, và nó quay về hết lần này đến lần khác.
:::

::: answer chk:tdp-light
1. Không lên được 3d, vì $l$ sẽ thay đổi 2. Lên 4p thì được.
2. Không phải cả hai. Ánh sáng đẩy xuống nhiều nguyên tử như đẩy lên, nên số photon cho ra bằng số photon lấy đi. Các nguyên tử tự rơi xuống thì gửi ánh sáng của chúng đi mọi hướng.
3. Tốc độ tỉ lệ với $\omega_0^3$. Vậy bước có $\qty{100}{nm}$ nhanh gấp 1000 lần.
:::

::: answer chk:tdp-decay
1. $0{,}20^2 = 0{,}04$. Trong mười nanogiây thứ hai, phần còn lại cũng bằng như trong mười nanogiây đầu.
2. $1/(2\pi \times \qty{16}{ns}) = \qty{9.9}{MHz}$.
3. Các tốc độ cộng lại. Thời gian sống là $1/(\Gamma_1 + \Gamma_2)$, ngắn hơn từng thời gian sống riêng.
:::

::: answer chk:tdp-lab
1. Liên kết mạnh lên. Vậy $\Omega$ lớn hơn, $t_0$ ngắn hơn, và phần chuyển sang với $\qty{3}{cm}$ lớn hơn.
2. Gần như giống với sợi chỉ dài hơn. Trong công thức, dấu của $\delta$ không quan trọng. Độ lệch tần số là $\qty{0.084}{rad/s}$ chứ không phải 0,080, nên phần chuyển sang nhỏ hơn một chút.
3. Về @sec:tdp-two-states: một liên kết không đổi giữa hai mức khác nhau. Trong hệ quy chiếu quay, một cú đẩy có nhịp trở thành một liên kết không đổi như thế, với $\delta$ ở chỗ của $\omega_0$.
:::

## Hai trạng thái

::: answer exr:tdp-read
(a) A. (b) $\Omega = \qty{0.785}{\micro s^{-1}}$ từ cả ba đường. (c) 125 và $\qty{250}{kHz}$. (d) 0,50 sau $\qty{1.4}{\micro s}$.
:::

::: solution exr:tdp-read
(a) Đường A, vì nó lên tới 1.

(b) Theo công thức Rabi, giá trị lớn nhất là $\Omega^2/\Omega_\mathrm{eff}^2$, và cực đại đầu tiên đến vào lúc $t = \pi/\Omega_\mathrm{eff}$. Vậy $\Omega = \sqrt{P_\mathrm{max}}\;\pi/t$.

- A: $1{,}00$ sau $\qty{4.0}{\micro s}$ cho $\Omega = \qty{0.785}{\micro s^{-1}}$.
- B: $0{,}50$ sau $\qty{2.83}{\micro s}$ cho $0{,}707 \times 1{,}11 = 0{,}785$.
- C: $0{,}20$ sau $\qty{1.79}{\micro s}$ cho $0{,}447 \times 1{,}76 = 0{,}785$.

Tất cả khớp nhau, và phải thế, vì cú đẩy là như nhau.

(c) Với B, phần sang bên kia là $\frac12$, nên $\delta = \Omega$. Tức là $\Omega/2\pi = \qty{125}{kHz}$. Với C, phần ấy là $\frac15$, nên $\delta = 2\Omega$, hay $\qty{250}{kHz}$.

(d) Bây giờ độ mạnh là $2\Omega$, lớn bằng độ lệch tần số. Giá trị lớn nhất là $\frac12$. Thời gian là $\pi/(2\sqrt2\,\Omega) = \qty{1.41}{\micro s}$.
:::

::: answer exr:tdp-hold
(a) $\qty{4.8}{MV/m}$. (b) $\qty{6.6}{ps}$. (c) 0,22. (d) Không, nó làm việc chuyển sang nhanh hơn và ít hơn.
:::

::: solution exr:tdp-hold
(a) Phần sang bên kia là $\frac{1}{10}$ khi $\omega_0 = 3\Omega$. Vậy $2d\mathcal{E} = 3 \times \qty{98.7}{\micro eV} = \qty{4.74e-23}{J}$, và
$$ \mathcal{E} = \frac{\qty{4.74e-23}{J}}{2 \times \qty{4.92e-30}{C.m}} = \qty{4.8}{MV/m} . $$

(b) $\Omega_\mathrm{eff} = \sqrt{10}\,\Omega = \qty{4.74e11}{s^{-1}}$. Cực đại đến sau $\pi/\Omega_\mathrm{eff} = \qty{6.6}{ps}$.

(c) Ở $\qty{3}{MV/m}$, tỉ số $\omega_0/\Omega$ là $3 \times 3/4{,}82 = 1{,}87$. Phần sang bên kia là $1/(1 + 1{,}87^2) = 0{,}22$. Vậy trong không khí ở áp suất thường, bạn không giữ được nguyên tử tốt hơn thế bao nhiêu.

(d) Không. Trạng thái chạy nhanh hơn trên đường tròn của nó, nhưng đường tròn ấy nhỏ.
:::

::: answer exr:tdp-who-pays
(b) $E_1$. (c) $-\frac12\hbar\Omega$. (d) Trường của cú đẩy.
:::

::: solution exr:tdp-who-pays
(a) Giá trị trung bình là $\sum c_m^*H_{mn}c_n$. Đường chéo cho hai số hạng đầu. Hai số hạng kia là $\frac12\hbar\Omega(c_1^*c_2 + c_2^*c_1) = \hbar\Omega\,\mathrm{Re}(c_1^*c_2)$.

(b) Năng lượng trung bình không thay đổi nếu $\hat{H}$ không đổi (@sec:cmt-conserved). Lúc đầu nó là $E_1$, nên nó luôn là $E_1$.

(c) Bớt $E_1$ ở cả hai vế. Với $|c_1|^2 = 1 - P_2$, bạn được
$$ 0 = P_2\,\hbar\omega_0 + \hbar\Omega\,\mathrm{Re}(c_1^*c_2) . $$
Vậy số hạng thứ ba là $-P_2\hbar\omega_0$. Với $\omega_0 = \Omega$, $P_2$ lớn nhất là $\frac12$, và số hạng ấy là $-\frac12\hbar\Omega$. Chính liên kết giữ năng lượng, và nó trả cho mức trên. Nếu liên kết bị tắt đột ngột đúng lúc này, số hạng thứ ba biến mất, và năng lượng trung bình là $E_1 + \frac12\hbar\Omega$. Ai tắt nó thì phải cung cấp năng lượng này.

(d) Bây giờ $\hat{H}$ thay đổi theo thời gian, và năng lượng trung bình không nhất thiết phải giữ nguyên. Năng lượng lấy từ trường của cuộn dây: một photon đã mất đi. Nếu hạt nhân lật trở lại, trường nhận lại nó.
:::

## Spin và từ trường

::: answer exr:tdp-electron
(a) $\qty{9.8}{GHz}$, $\qty{3.1}{cm}$. (b) $\qty{0.18}{\micro s}$. (c) 1750 vòng. (d) $\qty{4.5}{MHz}$, hay $\qty{0.16}{mT}$.
:::

::: solution exr:tdp-electron
(a) $f = \qty{28.0}{GHz/T} \times \qty{0.35}{T} = \qty{9.8}{GHz}$. Sóng dài $c/f = \qty{3.1}{cm}$. Đó là vi sóng.

(b) $\Omega/2\pi = \qty{28.0}{GHz/T} \times \qty{1.0e-4}{T} = \qty{2.80}{MHz}$. Nửa chu kì là $\qty{0.18}{\micro s}$.

(c) $\qty{9.8}{GHz} \times \qty{0.179}{\micro s} = 1750$.

(d) $\Delta f = 0{,}80/\qty{0.179}{\micro s} = \qty{4.5}{MHz}$. Tính theo từ trường, đó là $\qty{4.5}{MHz}/(\qty{28.0}{GHz/T}) = \qty{0.16}{mT}$, hay một phần 2000.
:::

::: answer exr:tdp-earth
(a) $\qty{2.13}{kHz}$. (b) $\qty{1.17}{ms}$, 2,5 chu kì. (c) Khoảng 1 phần trăm. (d) Ở đó phần này vào khoảng $10^{-11}$.
:::

::: solution exr:tdp-earth
(a) $\qty{42.58}{MHz/T} \times \qty{50}{\micro T} = \qty{2.13}{kHz}$.

(b) Từ trường dọc theo một đường thẳng là tổng của hai từ trường quay, mỗi cái $\qty{10}{\micro T}$. Vậy $\Omega/2\pi = \qty{426}{Hz}$, và quay $180°$ mất $\qty{1.17}{ms}$. Trong thời gian này, cú đẩy chỉ có 2,5 chu kì.

(c) @eq:tdp-wrong cho $(\Omega/2\omega_0)^2 = (426/4258)^2 = 0{,}010$. Đường cong ở gần công thức Rabi, kèm một chút rung trên nó, như trong @fig:tdp-wrong-way.

(d) Với $\qty{10}{\micro T}$ và $\qty{1.5}{T}$, tỉ số $\Omega/\omega_0$ là $6{,}7 \times 10^{-6}$. Một phần tư bình phương của nó là $1{,}1 \times 10^{-11}$.
:::

::: answer exr:tdp-nuclei
(b) 6,25, 16,5 và $\qty{40.0}{MHz/T}$. (c) 0,820, 3,25 và 2,62. (d) Gần 4,13 và $\qty{10.0}{MHz}$.
:::

::: solution exr:tdp-nuclei
(a) Khoảng cách giữa hai mức tỉ lệ với từ trường, $hf = \hbar|\gamma|B_0$. Không có từ trường thì không có khoảng cách.

(b) Chia mỗi tần số cho từ trường của nó. Liti 6 cho 6,25 cả ba lần. Liti 7 cho 16,53, 16,49, 16,51 và 16,50, trung bình là 16,5. Flo cho 39,9, 40,0 và 40,0.

(c) Với liti 7
$$ \mu = \tfrac32 \times \qty{6.626e-34}{J.s} \times \qty{16.5e6}{Hz/T} = \qty{1.64e-26}{J/T} , $$
tức là 3,25 manheton hạt nhân. Với liti 6 spin là 1, và bạn được 0,820. Với flo spin là $\frac12$, và bạn được 2,62.

(d) Liti 7 đáp lại ở $16{,}5 \times 0{,}250 = \qty{4.13}{MHz}$, còn flo ở $\qty{10.0}{MHz}$. Nếu nhìn kĩ, còn chỗ thứ ba ở $\qty{1.56}{MHz}$. Trong tất cả các nguyên tử liti, cứ 100 thì có 7 hoặc 8 là liti 6.

(e) Các electron trong một phân tử tạo ra những từ trường nhỏ của riêng chúng, và những từ trường ấy mỗi phân tử một khác. Nếu hai phân tử cho cùng một số, thì từ trường tại hạt nhân chính là từ trường của nam châm. Vậy con số thuộc về hạt nhân.
:::

::: answer exr:tdp-loop
(a) $\qty{15.2}{MHz/T}$. (b) $\qty{6.6}{cm}$. (c) $\qty{12}{kHz}$, hay $\qty{0.80}{mT}$. (d) Tăng gấp đôi dòng điện trong vòng dây.
:::

::: solution exr:tdp-loop
(a) Với spin $\frac12$, hai mức cách nhau $2\mu B_0$. Vậy $f/B_0 = 2\mu/h = 2 \times \qty{5.051e-27}{J/T}/(\qty{6.626e-34}{J.s}) = \qty{15.2}{MHz/T}$.

(b) Chỉ một nửa từ trường xoay chiều quay đúng chiều, $B_1 = \qty{0.50}{mT}$. Vậy $\Omega/2\pi = \qty{7.6}{kHz}$, và nửa chu kì mất $\qty{66}{\micro s}$. Trong thời gian này một phân tử bay được $\qty{6.6}{cm}$.

(c) $\Delta f = 0{,}80/\qty{66}{\micro s} = \qty{12}{kHz}$. Tính theo từ trường, đó là $12/15{,}2 = \qty{0.80}{mT}$.

(d) Tăng gấp đôi dòng điện. Khi ấy các hạt nhân lật trong một nửa thời gian. Cái giá là một đỉnh rộng gấp đôi. Bạn cũng có thể lấy các phân tử chậm hơn. Cách đó giữ cho đỉnh hẹp như trước.
:::

## Xung

::: answer exr:tdp-fringes
(a) $\qty{125}{Hz}$, $\qty{8.0}{ms}$. (b) $\qty{2.0}{m}$. (c) $6{,}8 \times 10^{-9}$. (d) Vân giữa. Từ khoảng vân thứ năm trở đi.
:::

::: solution exr:tdp-fringes
(a) Từ giữa tới đỉnh thứ tư là $\qty{500}{Hz}$. Vậy một vân là $\qty{125}{Hz}$, và $T = 1/\qty{125}{Hz} = \qty{8.0}{ms}$.

(b) $\qty{250}{m/s} \times \qty{8.0}{ms} = \qty{2.0}{m}$.

(c) Một đường $\cos^2$ rộng bằng nửa khoảng cách giữa các đỉnh của nó, $\qty{62.5}{Hz}$. Chia cho $\qty{9.19}{GHz}$, được $6{,}8 \times 10^{-9}$.

(d) Đỉnh ở giữa nằm tại $\delta = 0$ với mọi tốc độ, nên nó ở yên. Đỉnh thứ $n$ nằm tại $n/T$. Nếu $T$ sai khác 10 phần trăm, nó dời đi $0{,}1n$ vân. Với $n = 5$, đó là nửa vân về mỗi phía, và đỉnh rơi vào thung lũng. Vậy một hệ vân thật có vài vân rõ ở giữa và một giá trị trung bình phẳng ở bên ngoài. Điều này có ích: nó cho biết vân nào là vân đúng.
:::

::: hint exr:tdp-echo
Hãy theo một mũi tên có độ lệch tần số $\delta$. Nó có góc nào vào lúc $T$, sau khi quay, và vào lúc $2T$?
:::

::: answer exr:tdp-echo
(a) $230°$. (b) Ở $-\varphi$. (d) Một sự lộn xộn thay đổi trong lúc chờ.
:::

::: solution exr:tdp-echo
(a) Hai tần số vào cỡ $\qty{63.9}{MHz}$ và chênh nhau $\qty{63.9}{Hz}$. Trong $\qty{10}{ms}$, đó là 0,64 vòng, hay $230°$. Sau một thời gian như thế, các mũi tên chỉ đủ mọi hướng, và tín hiệu không còn nữa.

(b) Phép quay $180°$ giữ nguyên phần dọc theo $x$ và đảo ngược phần dọc theo $y$. Mũi tên vẫn ở trên xích đạo và đi từ $\varphi$ tới $-\varphi$.

(c) Giả sử mọi mũi tên bắt đầu ở góc $\varphi_0$. Trong lần chờ đầu, một mũi tên chạy tới $\varphi_0 + \delta T$. Phép quay đưa nó tới $-\varphi_0 - \delta T$. Trong lần chờ thứ hai, nó lại chạy thêm $\delta T$, theo cùng chiều như trước, và kết thúc ở $-\varphi_0$. Độ lệch tần số đã biến mất. Những mũi tên chạy nhanh nhất bị ném lùi xa nhất, nên chúng đến cùng lúc với các mũi tên khác.

(d) Chứng minh trên cần cùng một $\delta$ trong cả hai lần chờ. Có khi một proton đi sang chỗ khác, hoặc các hạt bên cạnh thay đổi từ trường của nó một cách ngẫu nhiên. Khi ấy lần chờ thứ hai không xoá được lần đầu. Vậy độ cao của tiếng vọng cho biết những thay đổi ngẫu nhiên ấy nhanh đến đâu. Các bác sĩ dùng điều này: con số ấy mỗi loại mô một khác.
:::

## Cú đẩy yếu

::: answer exr:tdp-shapes
(a) A, rồi C, rồi B và D với số không. (b) 0,41. (d) Trọn một chu kì. (e) Có.
:::

::: solution exr:tdp-shapes
(a) và (b) Theo @eq:tdp-kick, bạn cần độ lớn của $\int F\,e^{i\omega t}\,\mathrm{d}t$. Với cái gõ A, nó là $p$. Với một cú đẩy đều có độ dài $\tau$, nó là
$$ \frac{p}{\tau}\left|\frac{e^{i\omega\tau} - 1}{i\omega}\right| = p\,\left|\frac{\sin(\omega\tau/2)}{\omega\tau/2}\right| . $$
Cú đẩy C có $\omega\tau = \pi$. Thừa số là $2/\pi = 0{,}64$, và bình phương của nó là 0,41. Cú đẩy B có $\omega\tau = 2\pi$, và sin bằng không. Trong D, cái gõ thứ hai có thừa số $e^{i\pi} = -1$, nên hai nửa triệt tiêu nhau.

(c) Cái gõ đầu làm hạt chuyển động. Nửa chu kì sau, nó trở lại qua điểm giữa với cùng tốc độ theo hướng ngược lại. Cái gõ thứ hai chỉ theo hướng cũ và làm nó dừng lại.

(d) Trọn một chu kì, hoặc một số nguyên lần chu kì. Khi ấy cái gõ thứ hai đến lúc hạt chạy theo cùng hướng như ở cái gõ đầu.

(e) Có. Xác suất ấy là năng lượng mà một viên bi sẽ nhận được, chia cho $\hbar\omega$. Với lò xo, hai lí thuyết khớp nhau ở giá trị trung bình này.
:::

::: answer exr:tdp-limit
(b) $P \le 0{,}03$ và $\Omega t \le 0{,}35$. (c) Sau $126/\Omega$.
:::

::: solution exr:tdp-limit
(a) Đặt $x = \Omega t/2$, nên $P = x^2$. Khi ấy $\sin^2x \approx (x - x^3/6)^2 \approx x^2(1 - x^2/3)$. Giá trị chính xác nhỏ hơn một phần là $x^2/3 = P/3$.

(b) $P/3 = 0{,}01$ cho $P = 0{,}03$. Khi ấy $\Omega t = 2\sqrt{0{,}03} = 0{,}35$.

(c) Dao động chính xác có $\sqrt{\delta^2 + \Omega^2} \approx \delta + \Omega^2/(2\delta)$ ở chỗ của $\delta$. Hai hàm sin dao động ngược nhau khi đối số của chúng chênh nhau $\pi/2$:
$$ \frac{\Omega^2t}{4\delta} = \frac{\pi}{2} , \qquad t = \frac{2\pi\delta}{\Omega^2} = \frac{126}{\Omega} . $$
Trong thời gian này trạng thái đã đi đi về về 400 lần. Các độ cao vẫn khớp nhau tới một phần tư phần trăm.
:::

::: answer exr:tdp-tritium
(a) $\qty{1.2e-18}{s}$ so với $\qty{1.6e-17}{s}$. (c) 0,05.
:::

::: solution exr:tdp-tritium
(a) $\qty{5.29e-11}{m}/(\qty{4.4e7}{m/s}) = \qty{1.2e-18}{s}$. Thời gian kia là $\qty{6.58e-16}{eV.s}/\qty{40.8}{eV} = \qty{1.6e-17}{s}$, dài gấp 13 lần. Vậy sự thay đổi là đột ngột, và trạng thái không kịp theo.

(b) Trạng thái cũ là $e^{-r/a_0}/\sqrt{\pi a_0^3}$. Trạng thái mới có $a_0/2$ ở chỗ của $a_0$. Độ chồng phủ là
$$ \frac{\sqrt8}{\pi a_0^3}\int_0^\infty e^{-3r/a_0}\,4\pi r^2\,\mathrm{d}r = 4\sqrt8 \cdot \frac{2}{27} = \frac{16\sqrt2}{27} = 0.838 . $$
Bình phương của nó là 0,70.

(c) $(-\frac12)^2 = 0{,}25$ vào 2s. Phần còn lại là $1 - 0{,}70 - 0{,}25 = 0{,}05$. Nó vào các trạng thái cao hơn, và đôi khi electron rời khỏi ion.

(d) Trạng thái cũ có dạng tròn, với $l = 0$. Sự thay đổi điện tích ở tâm cũng có dạng tròn. Một trạng thái với $l = 1$ thì dương ở một phía và âm ở phía kia, nên độ chồng phủ của nó với một trạng thái tròn bằng không.
:::

## Nhiều trạng thái cuối

::: answer exr:tdp-wire
(b) Nó chỉ còn một nửa. (c) Thời gian sống chỉ còn một phần năm, và 80 phần trăm kết thúc trong dây thứ hai. (d) Ở đó các mức không sát nhau, và liên kết không như nhau với mọi mức.
:::

::: solution exr:tdp-wire
(a) Bước năng lượng trong dây là $\varepsilon = \pi\hbar v/L$, nên $\varrho = L/(\pi\hbar v)$. Thay vào @eq:tdp-golden:
$$ \Gamma = \frac{2\pi}{\hbar}\,w^2\,\frac{L}{\pi\hbar v} = \frac{2w^2L}{\hbar^2v} . $$

(b) Năng lượng gấp bốn nghĩa là tốc độ của electron gấp đôi. Tốc độ rò chỉ còn một nửa. Các mức nằm xa nhau hơn, nên có ít trạng thái cuối hơn.

(c) Tốc độ rò vào dây thứ hai lớn gấp $2^2 = 4$ lần tốc độ rò vào dây thứ nhất. Cộng lại, tốc độ lớn gấp năm lần tốc độ cũ, và thời gian sống chỉ còn một phần năm. Phần của dây thứ hai là $\frac45$.

(d) Gần đáy của dây, các mức là $n^2\pi^2\hbar^2/2mL^2$, và bên dưới chúng không có gì. Quy tắc cần một dải đi tiếp về cả hai phía, xa hơn $\hbar\Gamma$. Ở đây dải kết thúc ngay tại năng lượng của electron.
:::

::: answer exr:tdp-read-band
(a) $\qty{2.1}{ns}$. (b) $\qty{21}{ns}$, $\qty{0.20}{\micro eV}$. (c) $\qty{0.10}{\micro eV}$. (d) $\qty{8.4}{ns}$, và sự trở về đến cùng lúc như cũ.
:::

::: solution exr:tdp-read-band
(a) Đường cong giảm xuống $1/e = 0{,}37$ sau $\tau = \qty{2.1}{ns}$.

(b) Nó lại rời số không ở khoảng $\qty{21}{ns}$. Theo @eq:tdp-return, khoảng cách là $h/t_\mathrm{r} = \qty{4.14e-15}{eV.s}/\qty{21}{ns} = \qty{0.20}{\micro eV}$.

(c) $\Gamma = 1/\tau = \qty{4.8e8}{s^{-1}}$. Giải quy tắc vàng để tìm liên kết:
$$ w = \sqrt{\frac{\hbar\Gamma\varepsilon}{2\pi}} = \sqrt{\frac{\qty{0.316}{\micro eV} \times \qty{0.20}{\micro eV}}{2\pi}} = \qty{0.10}{\micro eV} . $$

(d) Tốc độ tỉ lệ với $w^2$, nên thời gian sống dài gấp bốn lần, $\qty{8.4}{ns}$. Thời gian trở về chỉ phụ thuộc vào $\varepsilon$ và giữ nguyên. Lúc $\qty{21}{ns}$, trạng thái vẫn còn xác suất $e^{-2{,}5} = 0{,}08$. Vậy sự phân rã gần xong khi sự trở về bắt đầu, nhưng không còn rõ ràng nữa.
:::

## Ánh sáng

::: answer exr:tdp-steps
(a) 3s → 2p, 4p → 1s và 4d → 3p. (b) 4f → 3d → 2p → 1s, ba photon. (c) 0. (d) Hai photon cùng lúc, hoặc một va chạm.
:::

::: solution exr:tdp-steps
(a) $l$ phải thay đổi 1. Trong 3s → 1s và 2s → 1s, nó không đổi. Trong 4f → 2p, nó thay đổi 2. Ba bước kia được phép.

(b) Từ 4f với $l = 3$, trạng thái thấp hơn duy nhất có $l = 2$ là 3d. Từ đó nó tới 2p, rồi tới 1s. Đó là ba photon. Các trạng thái có $l$ lớn nhất luôn đi xuống từng bước một.

(c) $z$ không làm $m_l$ thay đổi. Ở 1s nó là 0, nên ở 2p nó cũng là 0.

(d) Không có trạng thái thấp hơn nào có $l = 1$. Nguyên tử phát ra hai photon cùng lúc, trung bình sau một phần mười giây. Nếu một điện trường hoặc một va chạm trộn một chút 2p vào trạng thái, nó rơi xuống sớm hơn nhiều.
:::

::: answer exr:tdp-two-ways
(a) $\qty{1.67e8}{s^{-1}}$ và $\qty{2.24e7}{s^{-1}}$. (c) $\qty{5.3}{ns}$. (d) 12 phần trăm. Chúng kết thúc ở 2s và ở lại đó một phần mười giây.
:::

::: solution exr:tdp-two-ways
(a) So sánh với 2p → 1s, trong đó $\hbar\omega_0 = \qty{10.20}{eV}$, $z_{21}^2 = 0{,}555\,a_0^2$ và $A = \qty{6.27e8}{s^{-1}}$. Các năng lượng là $\frac89 \times 13{,}60 = \qty{12.09}{eV}$ và $\frac{5}{36} \times 13{,}60 = \qty{1.89}{eV}$. Vậy
$$ A_1 = \qty{6.27e8}{s^{-1}} \times \Bigl(\frac{12.09}{10.20}\Bigr)^3 \times \frac{0.0890}{0.555} = \qty{1.67e8}{s^{-1}} , $$
$$ A_2 = \qty{6.27e8}{s^{-1}} \times \Bigl(\frac{1.89}{10.20}\Bigr)^3 \times \frac{3.131}{0.555} = \qty{2.24e7}{s^{-1}} . $$

(b) Thừa số $\omega_0^3$ thắng. Năng lượng của bước thứ nhất lớn gấp 6,4 lần, và $6{,}4^3 = 262$.

(c) $1/(A_1 + A_2) = \qty{5.3}{ns}$.

(d) $A_2/(A_1 + A_2) = 0{,}12$. Các nguyên tử này phát ra vạch đỏ ở $\qty{656}{nm}$ và đáp xuống 2s. Từ đó, ánh sáng không thể đưa chúng xuống theo cách đơn giản (@sec:tdp-light).
:::

::: answer exr:tdp-ion-light
(a) $\omega_0 \propto Z^2$ và $z_{21} \propto 1/Z$. (b) $\qty{0.100}{ns}$. (c) $\qty{30.4}{nm}$. (d) Nó tăng như $Z^2$.
:::

::: solution exr:tdp-ion-light
(a) Mọi năng lượng tăng như $Z^2$, và mọi độ dài co lại như $1/Z$ (@sec:hyd-ends).

(b) $A \propto \omega_0^3z_{21}^2 \propto Z^6/Z^2 = Z^4$. Với $Z = 2$, tốc độ lớn gấp 16 lần. Thời gian sống là $\qty{1.60}{ns}/16 = \qty{0.100}{ns}$.

(c) Năng lượng lớn gấp bốn lần, nên bước sóng bằng một phần tư của $\qty{121.6}{nm}$.

(d) Độ rộng tỉ lệ với $Z^4$ và tần số với $Z^2$. Tỉ số của chúng tỉ lệ với $Z^2$. Với He⁺, nó là $1{,}6 \times 10^{-7}$.
:::

::: hint exr:tdp-half
Một phần đã dừng lại thì không thay đổi theo thời gian. Vậy hãy cho tốc độ thay đổi bằng không. Với câu (d), hãy đếm những gì đi vào mức 2 và những gì đi ra khỏi nó.
:::

::: answer exr:tdp-half
(a) $\mathrm{d}P/\mathrm{d}t = R(1 - P) - (R + A)P$. (c) Không, $P$ luôn nhỏ hơn $\frac12$. (d) $R > A$.
:::

::: solution exr:tdp-half
(a) Phần $1 - P$ ở dưới. Ánh sáng nâng nó lên với tốc độ $R$. Phần $P$ ở trên. Nó rơi xuống với tốc độ $R$ do cú đẩy của ánh sáng, và tự rơi xuống với tốc độ $A$:
$$ \frac{\mathrm{d}P}{\mathrm{d}t} = R(1 - P) - (R + A)P . $$

(b) Cho vế phải bằng không: $R = (2R + A)P$.

(c) $R/(2R + A)$ nhỏ hơn $\frac12$ với mọi $R$. Ánh sáng mạnh đưa $P$ tới gần một nửa, nhưng không bao giờ vượt quá. Lí do là hấp thụ và phát xạ kích thích mạnh bằng nhau. Ngay khi hai số nguyên tử bằng nhau, ánh sáng không làm được gì thêm.

(d) Mức 3 trống ngay lập tức, nên ở đó ánh sáng không tìm được ai để đẩy xuống. Bây giờ phần $P$ ở mức 2, và $1 - P$ ở mức 1. Cân bằng là $R(1 - P) = AP$, nên $P = R/(R + A)$. Nó lớn hơn một nửa khi $R > A$. Một bước cuối chậm thì có ích: nó làm $A$ nhỏ.

(e) Các tốc độ trong câu (a) đúng với ánh sáng có nhiều tần số và trong thời gian dài, như trong quy tắc vàng. Một xung $180°$ là một cú đẩy ngắn với một tần số, và pha của nó có vai trò. Trạng thái đang trên đường đi qua quả cầu. Nếu bạn dừng nó ở cực dưới, tất cả nguyên tử ở mức trên. Nếu cú đẩy tiếp tục, chúng quay về.
:::

::: answer exr:tdp-lamp
(a) $\qty{1.05e4}{V/m}$. (b) $\qty{1.5e5}{W/m^2}$. (c) $\qty{3e-5}{W/m^2}$. (d) Khoảng 70 000 lần.
:::

::: solution exr:tdp-lamp
(a) Từ $\Omega = e\,\mathcal{E}_0z_{21}/\hbar = A$ và $d = \qty{6.32e-30}{C.m}$, bạn được $\mathcal{E}_0 = \hbar A/d = \qty{1.05e4}{V/m}$.

(b) $\frac12\varepsilon_0c\,\mathcal{E}_0^2 = \qty{1.5e5}{W/m^2}$. Một laser $\qty{15}{W}$ chiếu vào một xentimét vuông là đủ.

(c) Vạch chiếm $10^8/(3 \times 10^{15}) = 3 \times 10^{-8}$ của tất cả các tần số. Vậy $\qty{3e-5}{W/m^2}$ của ánh sáng hợp với nguyên tử.

(d) $\Omega$ tỉ lệ với căn bậc hai của cường độ: $\sqrt{(3{,}3 \times 10^{-5})/(1{,}5 \times 10^5)} = 1{,}5 \times 10^{-5}$. Nguyên tử rơi xuống nhanh gấp 70 000 lần so với tốc độ mà ngọn đèn lật được nó. Vậy dưới ánh đèn, nguyên tử không dao động. Thỉnh thoảng chúng được nâng lên, với một tốc độ không đổi. Muốn thấy dao động, bạn cần một laser, hoặc một mức sống lâu.
:::
