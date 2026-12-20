---
title: Lời giải
source: content/M2-oscillations-and-waves/08-standing-waves/solutions.md
source_hash: "3b78ff56"
translator: agent:e1ch03
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:stw-ready
1. Tốc độ là $v = \omega/k = \qty{24}{m/s}$ và bước sóng là $\lambda = 2\pi/k = \qty{2.51}{m}$. Pha $\omega t - kx$ giữ nguyên khi $x$ tăng theo $t$, nên sóng chạy về phía $x$ lớn hơn.
2. $v = \sqrt{F_\mathrm{T}/\mu} = \qty{63.2}{m/s}$.
3. Xung phản xạ có cùng hình dạng và kích thước, bị lật ngược, và chạy ngược lại dọc theo dây. Phía trước của nó là phần đã tới tường trước tiên.
4. $\sin a\,\sin b = \tfrac12\left[\cos(a - b) - \cos(a + b)\right]$ và $\sin a + \sin b = 2\sin\tfrac{a + b}{2}\cos\tfrac{a - b}{2}$.
5. $\int_0^{\pi}\sin^2 x\,\mathrm{d}x = \pi/2$, suy từ $\sin^2 x = \tfrac12(1 - \cos 2x)$. Tích phân từng phần cho $\int_0^{\pi} x\sin x\,\mathrm{d}x = \left[-x\cos x\right]_0^{\pi} + \int_0^{\pi}\cos x\,\mathrm{d}x = \pi$.
:::

::: answer chk:stw-standing
1. Hai sóng cộng lại thành một sóng dừng có các nút cách nhau nửa bước sóng, tức \qty{20}{cm}, và có biên độ $2A = \qty{1.0}{cm}$ ở các bụng.
2. Dây thẳng khi $\cos\omega t = 0$, tức là lúc $t = T/4$ và $t = 3T/4$ của mỗi chu kì. Khi đó toàn bộ năng lượng là động năng, và phần lớn năng lượng nằm gần các bụng, nơi dây chuyển động nhanh nhất.
3. Một nút nằm ở $kx = \pi/2$. Xa thêm một phần tám bước sóng thì $kx = 3\pi/4$, và $\lvert\cos(3\pi/4)\rvert = 0{,}707$ lần biên độ ở bụng.
:::

::: answer chk:stw-string-modes
1. $v = 2Lf_1 = \qty{176}{m/s}$. Mode 3 có $\lambda_3 = 2L/3$, nên các nút của nó nằm ở $0$, $\qty{0.267}{m}$, $\qty{0.533}{m}$ và $\qty{0.800}{m}$.
2. Tần số tỉ lệ với $\sqrt{F_\mathrm{T}}$, nên nó thay đổi theo hệ số $\sqrt{1{,}21} = 1{,}10$.
3. Với 99 hạt, $n\pi a/(2L) = 10\pi/200 = 0{,}157$, và $\sin(0{,}157)/0{,}157 = 0{,}9959$: mode này thấp hơn công thức của dây 0,41 phần trăm. Với chín hạt, mode 9 thấp hơn 30 phần trăm. Chuỗi gần giống một sợi dây khi $n \ll N$.
:::

::: answer chk:stw-air-columns
1. Hở cả hai đầu: $v/(2L) = \qty{343}{Hz}$. Kín một đầu: $v/(4L) = \qty{171.5}{Hz}$, thấp hơn một quãng tám.
2. $1 : 3 : 5$. Ống kín một đầu chỉ có các hoạ âm lẻ.
3. Tần số của một ống tỉ lệ với tốc độ âm. Ở \qty{0}{°C} tốc độ là $\qty{331.3}{m/s}$ so với $\qty{343.2}{m/s}$, tỉ số $0{,}965$, nên sáo bị non 3,5 phần trăm, hơn nửa cung.
:::

::: answer chk:stw-fourier-series
1. Hàm số này đã là tổng của các dạng mode, nên $b_3 = \qty{2.0}{mm}$, $b_7 = \qty{0.5}{mm}$, và mọi hệ số khác bằng không. Nhờ tính trực giao, tích phân ở @eq:stw-coefficients cũng cho kết quả đó.
2. Tại $x = 0$ mọi số hạng đều bằng không, nên chuỗi cho $0$, là trung bình của $-h$ và $h$ ở hai bên bước nhảy. Tại $x = L/2$, $\sin(n\pi/2)$ bằng $1, -1, 1, \dots$ với $n = 1, 3, 5, \dots$, nên chuỗi cho $(4h/\pi)(1 - 1/3 + 1/5 - \dots) = h$.
3. Khi có một góc gãy, các hệ số giảm như $1/n^2$, nên $b_{30}$ nhỏ hơn $b_{10}$ khoảng $3^2 = 9$ lần. (Một thừa số như $\sin(n\pi d/L)$ có thể làm thay đổi điều này với từng mode riêng lẻ.)
:::

::: answer chk:stw-timbre
1. Các mode có nút tại $L/3$: các mode 3, 6, 9 và mọi bội của 3.
2. Với $\theta = \pi/4$, $E_1/E = 2\sin^2(\pi/4)/((\pi/4)(3\pi/4)) = 16/(3\pi^2) = 0{,}540$.
3. Theo @eq:stw-pluck-energy, năng lượng tỉ lệ với $1/(d(L - d))$. Ở chính giữa $d(L - d) = 0{,}25L^2$, còn ở một phần mười chiều dài thì bằng $0{,}09L^2$. Vậy cú gảy ở một phần mười chiều dài tích trữ năng lượng lớn gấp $0{,}25/0{,}09 = 2{,}78$ lần: các sườn của dây dốc hơn.
:::

## Bài tập

::: answer exr:stw-snapshot
(a) Mode 4. (b) $\lambda = \qty{0.50}{m}$ và $v = \qty{30}{m/s}$. (c) $f_1 = \qty{15}{Hz}$.
:::

::: solution exr:stw-snapshot
(a) Dây có bốn múi sóng giữa hai đầu, với ba nút ở bên trong, nên nó dao động ở mode 4. (b) Mỗi múi dài nửa bước sóng, tức $\qty{25}{cm}$, nên $\lambda = \qty{0.50}{m}$. Khi đó $v = f\lambda = (\qty{60}{Hz})(\qty{0.50}{m}) = \qty{30}{m/s}$. (c) $f_1 = f_4/4 = \qty{15}{Hz}$, hoặc $v/(2L) = \qty{15}{Hz}$.
:::

::: answer exr:stw-violin
(a) $v = \qty{286}{m/s}$ và $F_\mathrm{T} = \qty{49.1}{N}$. (b) Cách lược đàn $\qty{35.5}{mm}$.
:::

::: solution exr:stw-violin
(a) Theo @eq:stw-string-frequencies, $v = 2Lf_1 = 2(\qty{0.325}{m})(\qty{440}{Hz}) = \qty{286}{m/s}$, và $F_\mathrm{T} = \mu v^2 = (\qty{6.0e-4}{kg/m})(\qty{286}{m/s})^2 = \qty{49.1}{N}$. (b) Tần số tỉ lệ với $1/L$, nên phần dây dao động phải dài $L/2^{2/12} = 0{,}8909L = \qty{0.2895}{m}$. Ngón tay đặt cách lược đàn $\qty{0.325}{m} - \qty{0.2895}{m} = \qty{35.5}{mm}$.
:::

::: answer exr:stw-unequal-waves
(a) Xem lời giải. (b) $A_1 + A_2$ ở những chỗ $kx$ là bội của $\pi$, và $A_1 - A_2$ ở cách đó một phần tư bước sóng. (c) $A_1 = \qty{4.0}{mm}$ và $A_2 = \qty{2.0}{mm}$.
:::

::: solution exr:stw-unequal-waves
(a) Tách sóng thứ nhất: $A_1\cos(\omega t - kx) = (A_1 - A_2)\cos(\omega t - kx) + A_2\cos(\omega t - kx)$. Phần có biên độ $A_2$ cộng với sóng thứ hai cho sóng dừng $2A_2\cos(kx)\cos(\omega t)$ ở @eq:stw-standing. Phần còn lại, $(A_1 - A_2)\cos(\omega t - kx)$, là một sóng chạy. (b) Tại vị trí $x$, hai sóng là hai dao động cùng tần số $\omega$ với độ lệch pha $2kx$. Chúng cộng cùng pha khi $2kx$ là bội của $2\pi$, cho $A_1 + A_2$, và ngược pha khi $2kx$ là bội lẻ của $\pi$, cho $A_1 - A_2$. Các điểm này cách nhau một phần tư bước sóng. (c) $A_1 + A_2 = \qty{6.0}{mm}$ và $A_1 - A_2 = \qty{2.0}{mm}$ cho $A_1 = \qty{4.0}{mm}$ và $A_2 = \qty{2.0}{mm}$. Sóng phản xạ có biên độ bằng một nửa và năng lượng bằng một phần tư so với sóng tới.
:::

::: answer exr:stw-mode-energy
(a) $E = \qty{1.06}{mJ}$. (b) $\qty{4.04}{m/s}$. (c) 9 lần.
:::

::: solution exr:stw-mode-energy
(a) Tần số cơ bản là $f_1 = \qty{321.8}{Hz}$ (@ex:stw-guitar), nên $\omega_1 = 2\pi f_1 = \qty{2022}{rad/s}$. Theo @eq:stw-mode-energy, $E = \tfrac14\mu L\omega_1^2 b_1^2 = \tfrac14(\qty{4.0e-4}{kg/m})(\qty{0.65}{m})(\qty{2022}{rad/s})^2(\qty{2.0e-3}{m})^2 = \qty{1.06}{mJ}$. (b) Điểm giữa dây chuyển động theo $b_1\cos\omega_1 t$, nên tốc độ lớn nhất của nó là $\omega_1 b_1 = \qty{4.04}{m/s}$. (c) Năng lượng tỉ lệ với $\omega_n^2 b_n^2$. Với cùng biên độ và $\omega_3 = 3\omega_1$, năng lượng lớn gấp 9 lần.
:::

::: answer exr:stw-four-beads
(a) $1{,}902f_1$, $2{,}618f_1$ và $3{,}078f_1$. (b) 4,9 phần trăm và 23,1 phần trăm. (c) Không; xem lời giải.
:::

::: solution exr:stw-four-beads
(a) Với $N = 4$, công thức của chuỗi ở @sec:stw-chain-limit cho $\omega_n \propto \sin(n\pi/10)$. Tỉ số so với mode thấp nhất là $\sin(n\pi/10)/\sin(\pi/10) = 1{,}902$, $2{,}618$ và $3{,}078$ với $n = 2, 3, 4$. (b) $1{,}902/2 = 0{,}951$, nên mode 2 thấp hơn $2f_1$ một lượng 4,9 phần trăm. $3{,}078/4 = 0{,}769$, nên mode 4 thấp hơn $4f_1$ một lượng 23,1 phần trăm. (c) Các tần số không phải là bội nguyên của $f_1$, nên một chuyển động gồm nhiều mode không bao giờ lặp lại, và tai không nghe thấy một độ cao rõ ràng. Âm thanh giống tiếng chuông hay tiếng trống hơn là tiếng dây đàn.
:::

::: answer exr:stw-tube-mode
(a) Kín một đầu, là đầu có độ dịch chuyển bằng không. (b) $\lambda = \qty{0.68}{m}$ và $f = \qty{504}{Hz}$. (c) $f_1 = \qty{101}{Hz}$; mode này là hoạ âm thứ năm.
:::

::: solution exr:stw-tube-mode
(a) Độ dịch chuyển bằng không ở đầu bên trái và lớn nhất ở đầu bên phải, nên đầu trái kín và đầu phải hở. (b) Đường cong có năm phần tư bước sóng trong ống, nên $5\lambda/4 = L$ và $\lambda = 4(\qty{0.85}{m})/5 = \qty{0.68}{m}$. Khi đó $f = v/\lambda = (\qty{343}{m/s})/(\qty{0.68}{m}) = \qty{504}{Hz}$. (c) Theo @eq:stw-closed-tube, $f_1 = v/(4L) = \qty{101}{Hz}$, và mode trên hình là $f_5 = 5f_1$, hoạ âm thứ năm. Hoạ âm thứ hai và thứ tư không có trong ống này.
:::

::: answer exr:stw-pan-flute
(a) $\qty{19.1}{cm}$. (b) Khoảng $\qty{428}{Hz}$.
:::

::: solution exr:stw-pan-flute
(a) Ống phát âm như một ống kín có chiều dài $L_\mathrm{eff} = v/(4f) = (\qty{343}{m/s})/(4 \times \qty{440}{Hz}) = \qty{0.1949}{m}$. Theo @eq:stw-end-correction, ống thật ngắn hơn một đoạn $0{,}6r = \qty{0.36}{cm}$, nên $L = \qty{19.1}{cm}$. (b) Ở $\qty{5}{°C}$ tốc độ âm khoảng $\qty{343}{m/s} - 15 \times \qty{0.6}{m/s} = \qty{334}{m/s}$. Tần số tỉ lệ với tốc độ, nên nó giảm xuống $(\qty{334}{m/s})/(4 \times \qty{0.1949}{m}) = \qty{428}{Hz}$, non khoảng nửa cung.
:::

::: answer exr:stw-organ-pipes
(a) Ống hở dài $\qty{1.31}{m}$ và ống kín dài $\qty{0.655}{m}$. (b) Ống hở: 131, 262, 393 và 524 Hz. Ống kín: 131, 393, 655 và 917 Hz. (c) Xem lời giải.
:::

::: solution exr:stw-organ-pipes
(a) Ống hở cả hai đầu có $L = v/(2f_1) = \qty{1.31}{m}$. Ống kín một đầu có $L = v/(4f_1) = \qty{0.655}{m}$. (b) Ống hở có mọi hoạ âm $nf_1$; ống kín chỉ có các hoạ âm lẻ (@eq:stw-closed-tube). (c) Độ cao của âm do $f_1$ quyết định, mà $f_1$ như nhau. Âm sắc do phần đóng góp của các hoạ âm quyết định, và ống kín không có hoạ âm chẵn, nên nó nghe êm hơn và rỗng hơn. Ống kín chỉ dài bằng một nửa, nên tiết kiệm chỗ và kim loại; cái giá phải trả là thiếu các hoạ âm chẵn.
:::

::: answer exr:stw-sawtooth
(a) Xem lời giải. (b) $0$. (c) $\pi^2/6$.
:::

::: solution exr:stw-sawtooth
(a) Theo @eq:stw-coefficients và tích phân từng phần,
$$ b_n = \frac{2h}{L^2}\int_0^L x\sin\frac{n\pi x}{L}\,\mathrm{d}x = \frac{2h}{L^2}\left[-\frac{Lx}{n\pi}\cos\frac{n\pi x}{L}\right]_0^L + \frac{2h}{L^2}\int_0^L \frac{L}{n\pi}\cos\frac{n\pi x}{L}\,\mathrm{d}x = -\frac{2h}{n\pi}\cos n\pi . $$
Tích phân cuối bằng không, và $-\cos n\pi = (-1)^{n+1}$. (b) Mọi số hạng đều bằng không tại $x = L$. Hình dạng lặp lại nhảy từ $h$ xuống $-h$ ở đó, và chuỗi cho giá trị trung bình, $0$. Chính bước nhảy này làm các hệ số giảm như $1/n$. (c) Vế trái của @eq:stw-parseval là $(2/L)\int_0^L h^2x^2/L^2\,\mathrm{d}x = 2h^2/3$, còn vế phải là $(4h^2/\pi^2)\sum 1/n^2$. Vậy $\sum 1/n^2 = \pi^2/6$, tổng mà Euler đã tìm ra năm 1734.
:::

::: answer exr:stw-modes-sum
(a) $b_1 = \qty{3.0}{mm}$ và $b_3 = \qty{1.0}{mm}$. (b) $\qty{-2.5}{mm}$ lúc $T_1/3$ và $\qty{-2.0}{mm}$ lúc $T_1/2$. (c) Ở đây thì đúng; với hình dạng bất kì, xem lời giải.
:::

::: solution exr:stw-modes-sum
(a) Tại $x = L/2$, $\sin(\pi/2) = 1$ và $\sin(3\pi/2) = -1$, nên $b_1 - b_3 = \qty{2.0}{mm}$. Tại $x = L/6$, $\sin(\pi/6) = 0{,}5$ và $\sin(\pi/2) = 1$, nên $0{,}5b_1 + b_3 = \qty{2.5}{mm}$. Cộng hai phương trình, $1{,}5b_1 = \qty{4.5}{mm}$, nên $b_1 = \qty{3.0}{mm}$ và $b_3 = \qty{1.0}{mm}$. (b) Theo @eq:stw-motion-sum, điểm giữa dây chuyển động theo $y = b_1\cos\omega_1 t - b_3\cos 3\omega_1 t$. Lúc $t = T_1/3$, $\omega_1 t = 2\pi/3$, và $y = (\qty{3.0}{mm})(-0{,}5) - (\qty{1.0}{mm})(1) = \qty{-2.5}{mm}$. Lúc $t = T_1/2$, $y = (\qty{3.0}{mm})(-1) - (\qty{1.0}{mm})(-1) = \qty{-2.0}{mm}$. (c) Lúc $T_1/2$ mỗi mode được nhân với $\cos n\pi = (-1)^n$. Ở đây cả hai mode đều lẻ, nên toàn bộ hình dạng bị lật ngược. Với hình dạng bất kì, các mode chẵn giữ nguyên dấu, và vì $\sin(n\pi(L - x)/L) = (-1)^{n+1}\sin(n\pi x/L)$ nên hình dạng lúc $T_1/2$ là $-f(L - x)$: hình dạng ban đầu bị lật ngược và đảo từ trái sang phải. Đó chính là hình tam giác ở @fig:stw-pluck-motion sau nửa chu kì.
:::

::: answer exr:stw-gibbs-peak
(a) $S_9(L/10) = 1{,}182h$. (b) Cao hơn giới hạn 0,3 phần trăm. (c) Gần $x = L/100$, cao khoảng $1{,}179h$.
:::

::: solution exr:stw-gibbs-peak
(a) $S_9(L/10) = (4h/\pi)\left[\sin 18^\circ + \tfrac13\sin 54^\circ + \tfrac15\sin 90^\circ + \tfrac17\sin 126^\circ + \tfrac19\sin 162^\circ\right] = (4h/\pi)(0{,}3090 + 0{,}2697 + 0{,}2000 + 0{,}1156 + 0{,}0343) = 1{,}182h$. (b) Kết quả đã gần với giới hạn $1{,}179h$; khi $N$ tăng, đỉnh hẹp lại nhưng hầu như không thấp đi. (c) Đỉnh đầu tiên nằm gần $x = L/(N + 1)$, nên gần $L/100$ với $N = 99$. Độ cao của nó gần bằng $1{,}179h$, tức là vượt lên trên $h$ một lượng bằng 9 phần trăm bước nhảy.
:::

::: answer exr:stw-bridge-pluck
(a) $0{,}811$ ở phím thứ mười hai và $0{,}104$ ở gần ngựa đàn. (b) Xem lời giải.
:::

::: solution exr:stw-bridge-pluck
(a) Ở chính giữa $\theta = \pi/2$ và $E_1/E = 8/\pi^2 = 0{,}811$. Ở gần ngựa đàn $\theta = \pi/20$, và @eq:stw-energy-share cho $E_1/E = 2\sin^2(\pi/20)/((\pi/20)(19\pi/20)) = 0{,}104$. (b) Ở gần ngựa đàn, gần 90 phần trăm năng lượng nằm ở các hoạ âm, nên âm thanh sáng và sắc; ở phím thứ mười hai, phần lớn năng lượng nằm ở mode cơ bản và không có hoạ âm chẵn, nên âm thanh tròn và êm. Độ cao của âm như nhau vì cả hai chuyển động đều lặp lại với chu kì $2L/v$ của mode cơ bản.
:::

::: answer exr:stw-two-corners
(a) $b_n = (6h/(n^2\pi^2))\left[\sin(n\pi/3) + \sin(2n\pi/3)\right]$. (b) $b_1 = 1{,}053h$ và $b_5 = -0{,}0421h$. (c) $9/\pi^2 = 0{,}912$, so với $0{,}811$ khi gảy ở chính giữa.
:::

::: hint exr:stw-two-corners
(a) Tích phân từng phần hai lần, như ở @der:stw-pluck-coefficients. Mỗi góc gãy mà tại đó độ dốc giảm một lượng $s$ góp thêm $(2s/(Lk_n^2))\sin(k_n c)$ vào $b_n$, với $c$ là vị trí của góc gãy; hãy kiểm tra quy tắc này với cú gảy một điểm. Ở đây cả hai góc gãy đều có $s = 3h/L$. Sau đó viết tổng của hai hàm sin thành tích: nó bằng $2\sin(n\pi/2)\cos(n\pi/6)$. (c) Năng lượng lúc thả bằng $\tfrac12F_\mathrm{T}$ nhân với tích phân của bình phương độ dốc, $E = 3F_\mathrm{T}h^2/L$. Dùng @eq:stw-mode-energy với $\mu\omega_1^2 = F_\mathrm{T}\pi^2/L^2$.
:::
