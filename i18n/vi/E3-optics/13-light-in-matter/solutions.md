---
title: Lời giải
source: content/E3-optics/13-light-in-matter/solutions.md
source_hash: "590b3a65"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:lim-ready
1. $\tilde{x} = (F_0/m)/(\omega_0^2 - \omega^2 + \mathrm{i}\gamma\omega)$.
2. Ở xa phía dưới cộng hưởng, độ trễ bằng không. Tại cộng hưởng, độ trễ là một phần tư chu kì, $90^\circ$. Ở xa phía trên, độ trễ là nửa chu kì, $180^\circ$.
3. Độ rộng toàn phần giữa hai điểm nửa công suất bằng $\gamma$.
4. $P = \varepsilon_0\chi E = \qty{1.11e-7}{C/m^2}$.
5. $1/(3 + 4\mathrm{i}) = (3 - 4\mathrm{i})/25$. Môđun của nó là $0{,}2$ và góc của nó là $-53{,}13^\circ$.
6. $n = \sin(49{,}325^\circ)/\sin(30^\circ) = 1{,}517$.
:::

::: answer chk:lim-lorentz
1. Lớn hơn 1, vì \qty{500}{nm} nằm dưới cộng hưởng về tần số. Chiết suất lớn hơn ở \qty{400}{nm}, gần cộng hưởng hơn.
2. $N_\mathrm{e}$ tăng gấp đôi, nên $\chi$ tăng gấp đôi. Với chất khí, $n - 1 = \chi/2$, nên $n - 1$ cũng tăng gấp đôi.
3. Ngược chiều lực đẩy, như một điện tích tự do. Khi đó $\chi < 0$, và $n < 1$.
4. $\lambda^2 = \qty{2.4025}{\mu m^2}$, nên $n^2 = 1 + 1{,}26460 \times 2{,}4025/(2{,}4025 - 0{,}0095) = 2{,}2696$, và $n = 1{,}5065$. SCHOTT cho $1{,}50065$.
:::

::: answer chk:lim-resonance
1. Theo @eq:lim-alpha, độ sâu là $\lambda/(4\pi\kappa) = \qty{39.8}{\mu m}$.
2. Từ $\omega_0 - \gamma/2$ đến $\omega_0 + \gamma/2$, dải mà trong đó sự hấp thụ lớn hơn một nửa giá trị đỉnh.
3. Chiết suất đến từ $\chi'$, và $\chi'$ đến từ các cộng hưởng trong vùng tử ngoại và hồng ngoại. Ở xa cộng hưởng, $\chi''$ giảm theo $1/\Delta^2$, còn $\chi'$ chỉ giảm theo $1/\Delta$.
4. $n - 1$ giảm còn một nửa, theo $1/\Delta$, và $\kappa$ giảm còn một phần tư, theo $1/\Delta^2$.
:::

::: answer chk:lim-dispersion
1. $n = 1{,}5000 + 0{,}0040/0{,}16 = 1{,}5250$ ở \qty{400}{nm}, và $1{,}5000 + 0{,}0040/0{,}49 = 1{,}5082$ ở \qty{700}{nm}.
2. Cộng hưởng của nó nằm gần \qty{10}{\mu m}, ở tần số thấp hơn ánh sáng nhìn thấy. Ở trên một cộng hưởng về tần số, các electron, mà ở đây là các nguyên tử, chuyển động ngược chiều lực đẩy, nên số hạng này âm.
3. Thủy tinh Q. Quy tắc cho $\lambda_0 = \sqrt{0{,}62/60}\ \mu\mathrm{m} = \qty{102}{nm}$ với P và $\sqrt{0{,}62/36}\ \mu\mathrm{m} = \qty{131}{nm}$ với Q.
4. Theo @eq:lim-thin-spread, $4{,}0^\circ/40 = 0{,}10^\circ$.
:::

::: answer chk:lim-absorption
1. Bốn lớp \qty{5}{mm} cho đi qua $0{,}80^4 = 0{,}41$.
2. Độ hấp thụ tăng theo $c\ell$, mà tích này giữ nguyên, nên nó vẫn là 0,30.
3. $z_{1/2} = \ln 2/\qty{0.34}{m^{-1}} = \qty{2.0}{m}$.
4. Ánh sáng bị tán xạ ra khỏi chùm cũng mất khỏi chùm, nên chùm giảm nhanh hơn mức mà riêng sự hấp thụ gây ra. Khi đó định luật cần một hệ số suy giảm cho cả hấp thụ và tán xạ cùng nhau.
:::

::: answer chk:lim-group
1. $n_\mathrm{g} = 1{,}600 + 500 \times 1{,}0 \times 10^{-4} = 1{,}650$, và $v_\mathrm{g} = c/1{,}650 = \qty{1.82e8}{m/s}$.
2. Ở nơi $\mathrm{d}n/\mathrm{d}\lambda > 0$, trong vùng tán sắc dị thường bên trong một vạch hấp thụ.
3. $\Delta\tau = 17 \times 0{,}2 \times 80\ \mathrm{ps} = \qty{272}{ps}$.
4. $D$ chỉ bằng không ở một bước sóng, và dải của một xung trải sang cả hai phía của bước sóng đó, nơi $D$ khác không. Ống dẫn sóng cũng thêm một độ tán sắc của riêng nó.
:::

::: answer chk:lim-metals
1. $\omega_\mathrm{p} = \qty{2.40e16}{rad/s}$, nên $\lambda_\mathrm{p} = \qty{78.5}{nm}$.
2. Ở đó $n^2 < 0$, nên $\tilde{n} = -\mathrm{i}\kappa$, và $|(\tilde{n} - 1)/(\tilde{n} + 1)|^2 = (1 + \kappa^2)/(1 + \kappa^2) = 1$.
3. Theo @eq:lim-fp, $N_\mathrm{e} = (\qty{6.0e6}{Hz}/\qty{8.98}{Hz})^2 = \qty{4.5e11}{m^{-3}}$.
4. Nó giảm còn một phần tư, vì nó tỉ lệ với $1/f^2$.
:::

::: answer chk:lim-scattering
1. Với $x = \lambda_0/\lambda$, @eq:lim-scatter ở xa vạch cho $\sigma_\mathrm{s} = \sigma_\mathrm{T}x^4/(1 - x^2)^2$. Tỉ số là 10,2, so với $(700/400)^4 = 9{,}38$ theo định luật đơn thuần.
2. $\tau = 2{,}15 \times 10^{29} \times 1{,}59 \times 10^{-30} = 0{,}34$.
3. Trong tinh thể, mỗi thể tích nhỏ ở bên cạnh có một thể tích đối tác mà sóng của nó đến muộn nửa chu kì, nên các sóng triệt tiêu nhau. Trong chất khí, số phân tử trong một thể tích biến đổi ngẫu nhiên, và sóng của các phần dư này cộng nhau theo công suất.
4. Bầu trời tán xạ ánh sáng Mặt Trời với trọng số $1/\lambda^4$, nên ánh sáng của nó màu lam. Ánh sáng trực tiếp của Mặt Trời thấp đi qua một quãng đường dài trong không khí, và quãng đường đó đã tán xạ đi phần lớn ánh sáng lam của nó.
:::

::: answer chk:lim-prism-lab
1. Chiết suất của mọi màu khác nhau chưa tới 0,01, nên @eq:rfr-min-deviation thay đổi mỗi chiết suất gần như cùng một lượng, $-0{,}0072$ cho mỗi độ của $A$.
2. Nó giảm $3 \times 1{,}0 \times 10^{-4} = 3 \times 10^{-4}$.
3. Nước tán sắc yếu. Hai vạch, cách nhau \qty{2.1}{nm}, chỉ bị lệch cách nhau $0{,}006^\circ$, tức 0,3 điểm ảnh, trong khi ảnh của khe rộng 0,9 điểm ảnh. Cách tử của đĩa DVD làm chúng lệch xa nhau hơn nhiều so với ảnh của khe.
:::

## Electron gắn với lò xo

::: answer exr:lim-hydrogen-spring
(a) $k_\mathrm{s} = \qty{1.56e3}{N/m}$, $\omega_0 = \qty{4.13e16}{rad/s}$, $\lambda_0 = \qty{45.6}{nm}$. (b) $\hbar\omega_0 = \qty{27.2}{eV}$. (c) Vạch Lyman $\alpha$ có bước sóng dài gấp 2,67 lần.
:::

::: solution exr:lim-hydrogen-spring
(a) Theo @eq:lim-thomson-spring, $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3)$ với $a = \qty{5.29e-11}{m}$, cho \qty{1.56e3}{N/m}. Khi đó $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}} = \qty{4.13e16}{rad/s}$, và $\lambda_0 = 2\pi c/\omega_0 = \qty{45.6}{nm}$.

(b) $\hbar\omega_0 = \qty{4.36e-18}{J}$, tức là \qty{27.2}{eV}. Giá trị này gấp đôi năng lượng cần để giải phóng electron, \qty{13.6}{eV}.

(c) Vạch Lyman $\alpha$ có năng lượng photon $hc/\lambda = \qty{10.2}{eV}$. Mô hình đặt cộng hưởng ở tần số gấp 2,67 lần. Quả cầu Thomson là bức tranh sai về nguyên tử hydro, vì electron của nó không nằm trong một đám mây điện tích dương. Dù vậy, mô hình vẫn cho đúng bậc độ lớn và đúng vùng tử ngoại xa.
:::

::: answer exr:lim-water-resonance
(a) $B = 0{,}7550$ và $\lambda_0 = \qty{99.9}{nm}$. (b) $1{,}33514$, thấp hơn giá trị đo $2{,}4 \times 10^{-4}$. (c) $\sqrt{1 + B} = 1{,}325$, so với 8,9. (d) $N_\mathrm{e} = \qty{8.44e28}{m^{-3}}$, khoảng 2,5 electron cho mỗi phân tử.
:::

::: solution exr:lim-water-resonance
(a) Tính theo micrômét, $1/(n^2 - 1)$ bằng $1{,}243825$ tại $1/\lambda^2 = 6{,}10567$, và bằng $1{,}293797$ tại $1/\lambda^2 = 2{,}32164$. Hệ số góc là $-0{,}049972/3{,}78403 = -0{,}0132060$, tính theo $\mu\mathrm{m}^2$. Đường thẳng cắt trục tại $1/B = 1{,}293797 + 0{,}0132060 \times 2{,}32164 = 1{,}324457$, nên $B = 0{,}75503$. Khi đó $\lambda_0^2 = 0{,}0132060 \times 0{,}75503 = \qty{0.0099709}{\mu m^2}$, và $\lambda_0 = \qty{99.9}{nm}$.

(b) Tại \qty{0.532}{\mu m}, $\lambda^2 = 0{,}283024$, và $n^2 = 1 + 0{,}75503 \times 0{,}283024/(0{,}283024 - 0{,}009971) = 1{,}78260$, nên $n = 1{,}33514$. Giá trị đo được là $1{,}33538$. Mô hình lệch gấp ba lần so với N-BK7. Nước có những cộng hưởng mạnh trong vùng hồng ngoại, gần \qty{3}{\mu m}, mà mô hình bỏ qua.

(c) Mô hình chỉ có electron. Trong một trường biến đổi chậm, các phân tử nước quay lưỡng cực của chúng theo trường, và điều đó tạo ra hằng số điện môi lớn. Ở tần số của ánh sáng, các phân tử không kịp quay, nên chỉ còn electron đóng góp.

(d) $\omega_0 = 2\pi c/\lambda_0 = \qty{1.886e16}{rad/s}$ và $\omega_\mathrm{p}^2 = B\omega_0^2 = \qty{2.69e32}{s^{-2}}$. Vậy $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{8.44e28}{m^{-3}}$. Một mét khối nước, \qty{998}{kg}, chứa $3{,}34 \times 10^{28}$ phân tử. Mô hình dùng khoảng 2,5 trong 8 electron lớp ngoài của mỗi phân tử, một tỉ lệ gần với tỉ lệ của N-BK7.
:::

::: answer exr:lim-air-index
(a) $\omega_\mathrm{p}^2 = \qty{2.02e29}{s^{-2}}$ và $N_\mathrm{e} = \qty{6.34e25}{m^{-3}}$. (b) Khoảng 2,4 trong 10 electron lớp ngoài. (c) $n - 1$ tỉ lệ với $N_\mathrm{e}$, do đó tỉ lệ với số phân tử trong một đơn vị thể tích.
:::

::: solution exr:lim-air-index
(a) Chất khí loãng, nên $n - 1 = \chi/2$. Ở xa cộng hưởng, $\chi = \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$, do đó $\omega_\mathrm{p}^2 = 2(n - 1)(\omega_0^2 - \omega^2)$. Ở đây $\omega_0 = 2\pi c/\lambda_0 = \qty{1.884e16}{rad/s}$ và $\omega = \qty{3.198e15}{rad/s}$, nên $\omega_0^2 - \omega^2 = \qty{3.446e32}{s^{-2}}$. Khi đó $\omega_\mathrm{p}^2 = 2 \times 2{,}93 \times 10^{-4} \times \qty{3.446e32}{s^{-2}} = \qty{2.02e29}{s^{-2}}$, và $N_\mathrm{e} = \varepsilon_0m_\mathrm{e}\omega_\mathrm{p}^2/e^2 = \qty{6.34e25}{m^{-3}}$.

(b) $6{,}34 \times 10^{25}/2{,}69 \times 10^{25} = 2{,}36$ electron cho mỗi phân tử. Cũng như với thủy tinh và nước, chỉ một phần các electron lớp ngoài xuất hiện trong phép khớp.

(c) Mỗi phân tử góp cùng một vectơ phân cực nhỏ, nên $\chi$ tỉ lệ với số phân tử trong một đơn vị thể tích. Ở nhiệt độ không đổi, số đó tỉ lệ với áp suất, và $n - 1 = \chi/2$ cũng vậy.
:::

::: answer exr:lim-x-ray
(a) $N_\mathrm{e} = \qty{7.55e29}{m^{-3}}$ và $\omega_\mathrm{p} = \qty{4.90e16}{rad/s}$. (b) $\delta = 8{,}0 \times 10^{-6}$. (c) $\theta_\mathrm{c} = 0{,}23^\circ$.
:::

::: solution exr:lim-x-ray
(a) Một đơn vị $\mathrm{SiO_2}$ có khối lượng mol $\qty{60.08}{g/mol}$. Một mét khối thủy tinh chứa $(2510/0{,}06008) \times 6{,}022 \times 10^{23} = 2{,}516 \times 10^{28}$ đơn vị, do đó $N_\mathrm{e} = 30 \times 2{,}516 \times 10^{28} = \qty{7.55e29}{m^{-3}}$. Khi đó $\omega_\mathrm{p} = \sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})} = \qty{4.90e16}{rad/s}$.

(b) Ở xa phía trên mọi cộng hưởng, $\omega_0^2$ không đáng kể so với $\omega^2$, và sự tắt dần cũng vậy. Khi đó $\chi = -\omega_\mathrm{p}^2/\omega^2$, và $n = \sqrt{1 - \omega_\mathrm{p}^2/\omega^2} \approx 1 - \omega_\mathrm{p}^2/(2\omega^2)$. Tia X có $\omega = 2\pi c/\lambda = \qty{1.223e19}{rad/s}$, nên $\delta = 8{,}0 \times 10^{-6}$.

(c) Từ $\cos\theta = n\cos\theta_\mathrm{t}$, tia trong thủy tinh có $\cos\theta_\mathrm{t} = \cos\theta/n$. Vì $n < 1$, giá trị này lớn hơn $\cos\theta$. Tia trong thủy tinh chỉ tồn tại nếu $\cos\theta_\mathrm{t} \le 1$, tức là nếu $\cos\theta \le n$. Giới hạn là $\cos\theta_\mathrm{c} = n = 1 - \delta$. Với góc nhỏ, $\cos\theta_\mathrm{c} \approx 1 - \theta_\mathrm{c}^2/2$, nên $\theta_\mathrm{c} = \sqrt{2\delta} = \qty{4.0e-3}{rad}$, hay $0{,}23^\circ$. Gương cho tia X làm việc ở những góc sượt như vậy.
:::

## Tán sắc và hấp thụ gần cộng hưởng

::: answer exr:lim-bk7-uv
(a) $\alpha_\mathrm{a} = \qty{120}{m^{-1}}$ ở \qty{300}{nm} và \qty{55.5}{m^{-1}} ở \qty{310}{nm}. (b) $0{,}30$ và $0{,}57$.
:::

::: solution exr:lim-bk7-uv
(a) Theo @eq:lim-alpha, $\alpha_\mathrm{a} = 4\pi\kappa/\lambda$. Ở \qty{300}{nm}, giá trị này là $4\pi \times 2{,}86 \times 10^{-6}/(\qty{3.00e-7}{m}) = \qty{120}{m^{-1}}$. Ở \qty{310}{nm}, nó là \qty{55.5}{m^{-1}}.

(b) Độ rọi năng lượng giảm theo $\mathrm{e}^{-\alpha_\mathrm{a}z}$. Qua $z = \qty{0.010}{m}$, phần đi qua là $\mathrm{e}^{-1{,}20} = 0{,}30$ ở \qty{300}{nm}, và $\mathrm{e}^{-0{,}555} = 0{,}57$ ở \qty{310}{nm}. Đây là các giá trị của @fig:lim-opening (c). Chỉ qua \qty{10}{nm} này, phần đi qua gần như giảm một nửa, nên thủy tinh cắt vùng tử ngoại rất gọn.
:::

::: answer exr:lim-dense-reflect
(a) Trong dải này, $1 + \chi$ là số thực âm. (b) $R = 1$. (c) Dải kéo dài từ $\omega_0$ đến $1{,}166\,\omega_0$. Ở $1{,}05\,\omega_0$, $\kappa = 1{,}585$, và trường giảm còn $1/\mathrm{e}$ sau $0{,}100\lambda$.
:::

::: solution exr:lim-dense-reflect
(a) Với $\gamma = 0$, $1 + \chi = 1 + \omega_\mathrm{p}^2/(\omega_0^2 - \omega^2)$ là số thực. Khi $\omega > \omega_0$, phân số này âm, và nó nhỏ hơn $-1$ khi $\omega^2 - \omega_0^2 < \omega_\mathrm{p}^2$. Vậy trong dải này, $1 + \chi$ là một số thực âm. Hai căn bậc hai của nó là $\pm\mathrm{i}\sqrt{-(1 + \chi)}$. Căn $-\mathrm{i}\kappa$ với $\kappa > 0$ cho một trường giảm theo độ sâu, $\mathrm{e}^{-\kappa k_0z}$, nên đó là căn phù hợp với sóng đi vào vật.

(b) Với $\tilde{n} = -\mathrm{i}\kappa$, $R = |(-\mathrm{i}\kappa - 1)/(-\mathrm{i}\kappa + 1)|^2$. Tử số và mẫu số có cùng bình phương môđun $1 + \kappa^2$, nên $R = 1$.

(c) Dải kéo dài đến $\sqrt{1 + 0{,}36}\,\omega_0 = 1{,}166\,\omega_0$. Ở $1{,}05\,\omega_0$, $1 + \chi = 1 + 0{,}36/(1 - 1{,}1025) = -2{,}512$, nên $\kappa = 1{,}585$. Trường giảm còn $1/\mathrm{e}$ sau $1/(\kappa k_0) = \lambda/(2\pi\kappa) = 0{,}100\lambda$. Ánh sáng hầu như chưa vào được trong vật đã quay trở lại.
:::

::: answer exr:lim-power-chi
(a) $\alpha_\mathrm{a}I = (2\kappa\omega/c)(\tfrac12n\varepsilon_0cE_0^2) = \varepsilon_0\omega n\kappa E_0^2$. (b) Với $2n\kappa = \chi''$, nó trở thành $\tfrac12\varepsilon_0\omega\chi''E_0^2$. (c) Cả hai bước đều chính xác.
:::

::: solution exr:lim-power-chi
(a) Lớp có diện tích một đơn vị và bề dày $\mathrm{d}z$ có thể tích $\mathrm{d}z$. Công suất ra khỏi lớp nhỏ hơn công suất đi vào một lượng $\alpha_\mathrm{a}I\,\mathrm{d}z$, nên công suất mất trên một đơn vị thể tích là $\alpha_\mathrm{a}I$. Với $\alpha_\mathrm{a} = 2\kappa\omega/c$ từ @eq:lim-alpha, nó bằng $(2\kappa\omega/c)(\tfrac12n\varepsilon_0cE_0^2) = \varepsilon_0\omega n\kappa E_0^2$.

(b) @eq:lim-n-kappa cho $n\kappa = \chi''/2$. Vậy công suất mất là $\tfrac12\varepsilon_0\omega\chi''E_0^2$, chính là @eq:lim-absorbed. Năng lượng mà sóng mất đi là năng lượng mà các electron nhận lấy rồi chuyển cho sự tắt dần.

(c) @eq:lim-n-kappa đúng với mọi $\chi$, nhỏ hay lớn, và @eq:lim-absorbed dùng trường $E_0$ tác dụng lên các electron. Không bước nào dùng $|\chi| \ll 1$.
:::

::: answer exr:lim-line-area
(a) Diện tích là $\kappa_\mathrm{max}\,\pi\gamma/2 = \pi\omega_\mathrm{p}^2/(4\omega_0)$. (b) $\kappa_\mathrm{max}$ giảm một nửa, độ rộng tăng gấp đôi, và diện tích giữ nguyên. (c) Diện tích đo $\omega_\mathrm{p}^2$, do đó đo số electron tham gia vào vạch.
:::

::: hint exr:lim-line-area
Viết $\mathrm{d}\omega = -\mathrm{d}\Delta$, rồi đổi sang biến $u = 2\Delta/\gamma$. Sau đó dùng $\int_{-\infty}^{\infty}\mathrm{d}u/(1 + u^2) = \pi$.
:::

## Tán sắc của thủy tinh và nước

::: answer exr:lim-cauchy-silica
(a) $A = 1{,}44815$ và $B_\mathrm{c} = 0{,}00354\ \mu\mathrm{m}^2$. (b) $1{,}46976$, $1{,}45128$ và $1{,}44963$, cao hơn lần lượt $0{,}00015$, $0{,}00165$ và $0{,}00561$. (c) Nó sai trong vùng hồng ngoại, vì nó thiếu số hạng hồng ngoại.
:::

::: solution exr:lim-cauchy-silica
(a) Trừ hai phương trình cho nhau: $B_\mathrm{c}(1/0{,}4861^2 - 1/0{,}6563^2) = 1{,}46313 - 1{,}45637$. Biểu thức trong ngoặc bằng $1{,}9104\ \mu\mathrm{m}^{-2}$, nên $B_\mathrm{c} = 0{,}00676/1{,}9104 = 0{,}00354\ \mu\mathrm{m}^2$. Khi đó $A = 1{,}46313 - 0{,}00354/0{,}2363 = 1{,}44815$.

(b) Ở \qty{404.7}{nm}, $n = 1{,}44815 + 0{,}00354/0{,}16378 = 1{,}46976$, cao hơn số liệu $0{,}00015$. Ở \qty{1064}{nm}, $n = 1{,}45128$, cao quá $0{,}00165$, và ở \qty{1550}{nm}, $n = 1{,}44963$, cao quá $0{,}00561$.

(c) Gần hai vạch, phép khớp tốt, và ra ngoài chúng một chút nó vẫn lệch không quá $2 \times 10^{-4}$. Trong vùng hồng ngoại nó lệch ngày càng nhiều, như phép khớp Cauchy của N-BK7. Chiết suất của nó chỉ giảm dần về $A$, trong khi số hạng hồng ngoại của @eq:lim-sellmeier kéo chiết suất thực xuống dưới $A$.
:::

::: answer exr:lim-sellmeier-terms
(a) $1{,}05800$, $0{,}24606$ và $-0{,}00338$, nên $n_\mathrm{d} = 1{,}51680$. (b) Chiết suất tăng $0{,}00111$ ở \qty{587.56}{nm} và $0{,}00797$ ở \qty{1550}{nm}. (c) Số hạng này tăng theo $\lambda^2$ khi $\lambda^2 \ll C_3$.
:::

::: solution exr:lim-sellmeier-terms
(a) Ở \qty{587.56}{nm}, $\lambda^2 = 0{,}345227\ \mu\mathrm{m}^2$. Số hạng thứ nhất là $1{,}03961 \times 0{,}345227/(0{,}345227 - 0{,}0060007) = 1{,}05800$. Tương tự, số hạng thứ hai là $0{,}24606$, và số hạng thứ ba là $1{,}01047 \times 0{,}345227/(0{,}345227 - 103{,}5607) = -0{,}00338$. Vậy $n^2 = 2{,}30068$ và $n_\mathrm{d} = 1{,}51680$, như trên bảng số liệu.

(b) Không có số hạng thứ ba, $n^2 = 2{,}30406$ và $n = 1{,}51791$, cao hơn $0{,}00111$. Ở \qty{1550}{nm} các số hạng là $1{,}04222$, $0{,}23374$ và $-0{,}02400$. Công thức đầy đủ cho $1{,}50065$, và không có số hạng thứ ba cho $1{,}50863$, cao hơn $0{,}00797$.

(c) Khi $\lambda^2 \ll C_3$, số hạng thứ ba xấp xỉ $-B_3\lambda^2/C_3$, nên nó tăng theo $\lambda^2$. Từ \qty{587.56}{nm} đến \qty{1550}{nm}, $\lambda^2$ tăng bảy lần, và số hạng này cũng vậy. Các số hạng tử ngoại thay đổi ít ở đó, vì chúng đã gần các giá trị của chúng ở bước sóng dài. Vậy số hạng hồng ngoại quyết định sự giảm của chiết suất trong vùng hồng ngoại gần.
:::

::: answer exr:lim-prism-pair
(a) $A_2 = 2{,}64^\circ$, và cặp lăng kính làm lệch ánh sáng vàng $3{,}10^\circ$. (b) $A_2 = 6{,}59^\circ$, và các tia F và C ló ra lệch nhau $0{,}121^\circ$. (c) Cặp của (b) hợp với một kính quang phổ nhìn thẳng, và cặp của (a) hợp với một lăng kính làm lệch chùm tia mà không tách màu.
:::

::: solution exr:lim-prism-pair
(a) Lăng kính thứ nhất tách F khỏi C một góc $(n_\mathrm{F} - n_\mathrm{C})_1A_1 = 0{,}00806 \times 10{,}0^\circ = 0{,}0806^\circ$. Lăng kính thứ hai, quay theo chiều ngược lại, kéo chúng lại một góc $0{,}03055\,A_2$. Hai góc triệt tiêu nhau khi $A_2 = 0{,}0806^\circ/0{,}03055 = 2{,}64^\circ$. Lăng kính thứ nhất làm lệch ánh sáng vàng $0{,}51680 \times 10{,}0^\circ = 5{,}17^\circ$, và lăng kính thứ hai làm nó lệch trở lại $0{,}78472 \times 2{,}64^\circ = 2{,}07^\circ$. Cặp lăng kính làm lệch nó $3{,}10^\circ$.

(b) Bây giờ các góc lệch triệt tiêu nhau: $0{,}78472\,A_2 = 5{,}168^\circ$, nên $A_2 = 6{,}59^\circ$. Khi đó lăng kính thứ hai tách các màu một góc $0{,}03055 \times 6{,}59^\circ = 0{,}201^\circ$, và lăng kính thứ nhất tách chúng $0{,}081^\circ$ theo chiều ngược lại. Các tia F và C ló ra lệch nhau $0{,}121^\circ$.

(c) Một kính quang phổ nhìn thẳng cần sự tách màu mà không cần góc lệch, tức là cặp của (b). Một lăng kính làm lệch chùm tia mà không tách màu cần góc lệch mà không có sự tách màu, tức là cặp của (a). Cặp của (a) hoạt động giống như thấu kính kép tiêu sắc của Chương 3 đối với thấu kính. Thủy tinh flint tách màu nhiều hơn so với góc lệch của nó, nên một lăng kính yếu hơn bằng thủy tinh này triệt tiêu được sự tách màu của thủy tinh crown.
:::

## Sự hấp thụ

::: answer exr:lim-dye-cross-section
(a) $\sigma = \qty{3.8e-20}{m^2}$. (b) $1{,}0 \times 10^{-5}\ \mathrm{mol/L}$, tức $6{,}0 \times 10^{21}$ phân tử trong một mét khối, bằng $1{,}8 \times 10^{-7}$ số phân tử nước. (c) $\sigma$ gấp $2 \times 10^9$ lần tiết diện của phân tử nước, và bằng khoảng \qty{4}{\%} kích thước của phân tử.
:::

::: solution exr:lim-dye-cross-section
(a) Theo @eq:lim-beer, $A_{10} = \alpha_\mathrm{a}\ell/\ln 10 = N\sigma\ell/\ln 10$. Với nồng độ $c$ tính theo mol trên một đơn vị thể tích, $N = N_\mathrm{A}c$. So sánh với $A_{10} = \varepsilon_\mathrm{m}c\ell$: $\varepsilon_\mathrm{m} = N_\mathrm{A}\sigma/\ln 10$, nên $\sigma = \varepsilon_\mathrm{m}\ln 10/N_\mathrm{A}$. Trong hệ SI, $1\ \mathrm{L\,mol^{-1}\,cm^{-1}} = 10^{-3}\ \mathrm{m^3}/(\mathrm{mol} \times 10^{-2}\ \mathrm{m}) = 0{,}1\ \mathrm{m^2/mol}$. Vậy $\varepsilon_\mathrm{m} = 1{,}0 \times 10^4\ \mathrm{m^2/mol}$ và $\sigma = 2{,}303 \times 10^4/(6{,}022 \times 10^{23})\ \mathrm{m^2} = \qty{3.8e-20}{m^2}$.

(b) $c = A_{10}/(\varepsilon_\mathrm{m}\ell) = 1/(1{,}0 \times 10^5 \times 1)\ \mathrm{mol/L} = 1{,}0 \times 10^{-5}\ \mathrm{mol/L}$. Đó là $\qty{1.0e-2}{mol/m^3}$, hay $N = 6{,}0 \times 10^{21}\ \mathrm{m^{-3}}$. Nước có $3{,}34 \times 10^{28}$ phân tử trong một mét khối, nên chất nhuộm chiếm $1{,}8 \times 10^{-7}$ số đó.

(c) $\sigma/\qty{1.9e-29}{m^2} = 2 \times 10^9$. Phân tử có diện tích khoảng $10^{-18}\ \mathrm{m^2}$, nên ở đỉnh dải hấp thụ nó bắt ánh sáng chiếu vào khoảng \qty{4}{\%} diện tích của nó. Ở một dải mạnh của các electron, tiết diện bằng vài phần trăm diện tích của phân tử; ở một họa âm của một dao động phân tử, nó chỉ bằng khoảng một phần hai tỉ giá trị đó.
:::

::: answer exr:lim-diver
(a) $0{,}91$ ở \qty{450}{nm}, $0{,}57$ ở \qty{550}{nm} và $0{,}033$ ở \qty{650}{nm}. (b) Hầu như không có ánh sáng đỏ tới được con cá, nên nó không có gì màu đỏ để gửi lại. (c) $0{,}51$.
:::

::: solution exr:lim-diver
(a) Theo @eq:lim-beer, phần đi tới là $\mathrm{e}^{-\alpha_\mathrm{a}z}$ với $z = \qty{10}{m}$: $\mathrm{e}^{-0{,}092} = 0{,}91$, $\mathrm{e}^{-0{,}565} = 0{,}57$ và $\mathrm{e}^{-3{,}40} = 0{,}033$.

(b) Con cá trông đỏ vì nó gửi lại ánh sáng đỏ và hấp thụ ánh sáng lam và lục. Ở độ sâu \qty{10}{m} chỉ còn \qty{3}{\%} ánh sáng đỏ của Mặt Trời, và ánh sáng đỏ mà con cá gửi lại còn bị cắt bớt thêm trên đường tới mắt. Con cá gửi lại ít ánh sáng của mọi màu, nên nó trông xám sẫm.

(c) Ánh sáng của đèn đi \qty{1}{m} tới con cá và \qty{1}{m} trở về, tổng cộng \qty{2}{m}. Ở \qty{650}{nm}, $\mathrm{e}^{-0{,}340 \times 2} = 0{,}51$ phần của nó trở về. Thợ lặn mang đèn để thấy màu thật của rạn san hô.
:::

## Chiết suất nhóm

::: answer exr:lim-group-cauchy
(b) $n = 1{,}51848$ và $n_\mathrm{g} = 1{,}54638$, so với $1{,}51852$ và $1{,}54620$. (c) \qty{9.2}{ps}.
:::

::: solution exr:lim-group-cauchy
(a) $\mathrm{d}n/\mathrm{d}\lambda = -2B_\mathrm{c}/\lambda^3$, nên theo @eq:lim-group-index $n_\mathrm{g} = A + B_\mathrm{c}/\lambda^2 + 2B_\mathrm{c}/\lambda^2 = A + 3B_\mathrm{c}/\lambda^2$.

(b) Tại $\lambda = \qty{0.55}{\mu m}$, $B_\mathrm{c}/\lambda^2 = 0{,}01395$. Vậy $n = 1{,}51848$ và $n_\mathrm{g} = 1{,}50453 + 0{,}04185 = 1{,}54638$. Chiết suất lệch $4 \times 10^{-5}$ và chiết suất nhóm lệch $1{,}8 \times 10^{-4}$. Chiết suất nhóm cần hệ số góc của đường cong, mà một phép khớp hai số hạng cho kém chính xác hơn chính đường cong.

(c) Xung cần thời gian $n_\mathrm{g}L/c$ và một đỉnh sóng cần $nL/c$. Hiệu là $(1{,}54620 - 1{,}51852) \times \qty{0.1}{m}/c = \qty{9.2}{ps}$.
:::

::: answer exr:lim-plasma-group
(b) $v_\mathrm{p} = c/n$ lớn hơn tốc độ ánh sáng và $v_\mathrm{g} = cn$ nhỏ hơn. (c) $n = 0{,}866$, $n_\mathrm{g} = 1{,}155$, $v_\mathrm{p} = 1{,}155c = \qty{3.46e8}{m/s}$ và $v_\mathrm{g} = 0{,}866c = \qty{2.60e8}{m/s}$.
:::

::: solution exr:lim-plasma-group
(a) Lấy đạo hàm $n^2 = 1 - \omega_\mathrm{p}^2/\omega^2$: $2n\,\mathrm{d}n/\mathrm{d}\omega = 2\omega_\mathrm{p}^2/\omega^3$. Vậy $\omega\,\mathrm{d}n/\mathrm{d}\omega = \omega_\mathrm{p}^2/(n\omega^2) = (1 - n^2)/n$, và $n_\mathrm{g} = n + (1 - n^2)/n = 1/n$.

(b) $v_\mathrm{p} = c/n$ và $v_\mathrm{g} = c/n_\mathrm{g} = cn$, nên $v_\mathrm{p}v_\mathrm{g} = c^2$. Ở trên $\omega_\mathrm{p}$, $n < 1$. Các đỉnh sóng chuyển động nhanh hơn ánh sáng, còn các nhóm sóng, vốn mang năng lượng, chuyển động chậm hơn.

(c) $n = \sqrt{1 - 1/4} = 0{,}866$ và $n_\mathrm{g} = 1/0{,}866 = 1{,}155$. Khi đó $v_\mathrm{p} = c/0{,}866 = \qty{3.46e8}{m/s}$ và $v_\mathrm{g} = 0{,}866c = \qty{2.60e8}{m/s}$.
:::

::: answer exr:lim-short-pulse
(a) \qty{3.53}{nm}, \qty{0.353}{nm} và \qty{0.0353}{nm}. (c) $\Delta t = \qty{78}{ps}$, xung ra dài \qty{110}{ps}. Một xung ngắn hơn có dải tần rộng hơn, và các màu của dải làm nó giãn ra nhiều hơn.
:::

::: hint exr:lim-short-pulse
Với (a), lấy vi phân $\lambda = c/\nu$. Với (b), viết bình phương thời lượng dưới dạng $\Delta t^2 + K^2/\Delta t^2$ với $K = 0{,}441\,DL\lambda^2/c$, và tìm nơi đạo hàm của nó theo $\Delta t^2$ bằng không.
:::

## Kim loại và plasma

::: answer exr:lim-silver-film
(a) $\omega_\mathrm{p} = \qty{1.37e16}{rad/s}$, $\hbar\omega_\mathrm{p} = \qty{9.0}{eV}$ và $\lambda_\mathrm{p} = \qty{138}{nm}$. (b) $\kappa = 3{,}86$, và độ sâu là \qty{11.3}{nm}. (c) \qty{52}{nm}. Các electron liên kết góp thêm vào độ cảm điện và dời bờ về phía tần số thấp hơn.
:::

::: solution exr:lim-silver-film
(a) Theo @eq:lim-free, $\omega_\mathrm{p} = \sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})} = \qty{1.37e16}{rad/s}$. Khi đó $\hbar\omega_\mathrm{p} = \qty{1.44e-18}{J} = \qty{9.0}{eV}$, và $\lambda_\mathrm{p} = 2\pi c/\omega_\mathrm{p} = \qty{138}{nm}$.

(b) $\omega_\mathrm{p}/\omega = 550/137{,}9 = 3{,}99$, nên $n^2 = 1 - 15{,}9 = -14{,}9$ và $\kappa = 3{,}86$. Theo @eq:lim-alpha, độ rọi năng lượng giảm còn $1/\mathrm{e}$ sau $\lambda/(4\pi\kappa) = \qty{11.3}{nm}$.

(c) Màng cho đi qua \qty{1}{\%} khi bề dày của nó bằng $\ln 100 = 4{,}6$ lần độ sâu đó, tức \qty{52}{nm}. Các electron liên kết của các ion bạc cũng đáp ứng với ánh sáng. Cũng như với kali trong @tbl:lim-alkali, chúng góp thêm vào độ cảm điện, nên $n^2$ đi qua không ở một tần số thấp hơn so với khi chỉ có các electron tự do, gần \qty{320}{nm} thay vì \qty{138}{nm}.
:::

::: answer exr:lim-slant-radio
(b) $f = f_\mathrm{p,max}/\cos\theta_0$. (c) \qty{18.0}{MHz} khi $60^\circ$, rơi xuống cách \qty{1040}{km}, và \qty{34.8}{MHz} khi $75^\circ$, rơi xuống cách \qty{2240}{km}.
:::

::: solution exr:lim-slant-radio
(a) Khi sóng đi lên, $n$ giảm, nên $\sin\theta = \sin\theta_0/n$ tăng. Tia lệch xa phương thẳng đứng. Nó quay đầu ở nơi nó đi nằm ngang, $\theta = 90^\circ$, tức là ở nơi $n = \sin\theta_0$. Nếu $n$ không bao giờ giảm thấp đến vậy, sóng đi xuyên qua.

(b) Sóng quay đầu ở nơi $n^2 = 1 - f_\mathrm{p}^2/f^2 = \sin^2\theta_0$, tức là ở nơi $f_\mathrm{p} = f\cos\theta_0$. Lớp chỉ đạt được giá trị này nếu $f\cos\theta_0 \le f_\mathrm{p,max}$. Vậy các sóng có tần số đến $f = f_\mathrm{p,max}/\cos\theta_0$ trở lại. Với $\theta_0 = 0$, đây là quy tắc cho sóng phát thẳng lên.

(c) Với $60^\circ$, $f = \qty{9.0}{MHz}/0{,}5 = \qty{18.0}{MHz}$. Với $75^\circ$, $f = \qty{9.0}{MHz}/\cos 75^\circ = \qty{34.8}{MHz}$. Một gương ở độ cao $h$ gửi sóng xuống ở khoảng cách $2h\tan\theta_0$: \qty{1040}{km} với $60^\circ$ và \qty{2240}{km} với $75^\circ$. Một sóng phát xiên có tần số gấp vài lần vẫn trở lại, và đó là lí do sóng ngắn đi được xa.
:::

::: answer exr:lim-gps-tec
(a) $\mathrm{TEC} = \qty{2.86e17}{m^{-2}}$. (b) \qty{4.64}{m} ở \qty{1575.42}{MHz} và \qty{7.64}{m} ở \qty{1227.60}{MHz}. (c) $a = f_1^2/(f_1^2 - f_2^2) = 2{,}546$ và $b = -f_2^2/(f_1^2 - f_2^2) = -1{,}546$.
:::

::: solution exr:lim-gps-tec
(a) Theo @eq:lim-tec, hiệu của hai quãng đường thêm là $40{,}3\,\mathrm{TEC}\,(1/f_2^2 - 1/f_1^2)$. Biểu thức trong ngoặc bằng $6{,}636 \times 10^{-19} - 4{,}029 \times 10^{-19} = 2{,}606 \times 10^{-19}\ \mathrm{s^2}$. Vậy $\mathrm{TEC} = \qty{3.0}{m}/(40{,}3 \times 2{,}606 \times 10^{-19}\ \mathrm{m^3}) = \qty{2.86e17}{m^{-2}}$, nằm trong khoảng mà ITU đưa ra.

(b) $\Delta L_1 = 40{,}3 \times 2{,}86 \times 10^{17}/(1{,}57542 \times 10^9)^2\ \mathrm{m} = \qty{4.64}{m}$, và $\Delta L_2 = \qty{7.64}{m}$. Hiệu của chúng là \qty{3.0}{m} đo được.

(c) Các quãng đường đo được là $L_1 = L + K/f_1^2$ và $L_2 = L + K/f_2^2$, với quãng đường thật $L$ và $K = 40{,}3\,\mathrm{TEC}$. Khi đó $aL_1 + bL_2 = L + K(a/f_1^2 + b/f_2^2)$ với $a + b = 1$. Biểu thức trong ngoặc bằng không khi $a f_2^2 = -b f_1^2$, cho $a = f_1^2/(f_1^2 - f_2^2) = 2{,}546$ và $b = -1{,}546$. Tổ hợp này loại bỏ tầng điện li, nhưng nó nhân nhiễu của mỗi quãng đường lên khoảng 3 lần.
:::

::: answer exr:lim-ito
(a) Trên \qty{1.22}{\mu m}. (b) $n = 1{,}74$ và $R = 0{,}073$. (c) Ở \qty{10}{\mu m}, $n^2 \approx -250$, nên màng gửi bức xạ nhiệt của căn phòng trở lại phòng.
:::

::: hint exr:lim-ito
Màng phản xạ toàn bộ ánh sáng ở nơi $n^2 < 0$, tức là ở nơi $\omega < \omega_\mathrm{p}/\sqrt{\varepsilon_\infty}$. Với $0{,}35\,m_\mathrm{e}$, $\omega_\mathrm{p} = \qty{3.02e15}{rad/s}$, ứng với bước sóng \qty{0.62}{\mu m}.
:::

## Tán xạ

::: answer exr:lim-sunset-light
(a) $\tau = 0{,}216$ ở \qty{450}{nm} và $0{,}0370$ ở \qty{700}{nm}. (b) Với $m = 1$, 0,805 và 0,964. Với $m = 38$, $2{,}7 \times 10^{-4}$ và 0,245. (c) Tỉ số giảm từ 0,84 xuống 0,0011, khoảng 760 lần.
:::

::: solution exr:lim-sunset-light
(a) $\tau(450) = 0{,}097 \times (550/450)^4 = 0{,}097 \times 2{,}231 = 0{,}216$, và $\tau(700) = 0{,}097 \times 0{,}381 = 0{,}0370$.

(b) Ánh sáng trực tiếp giảm theo $\mathrm{e}^{-m\tau}$. Khi Mặt Trời ở thiên đỉnh, $\mathrm{e}^{-0{,}2164} = 0{,}805$ phần ánh sáng lam và $\mathrm{e}^{-0{,}037} = 0{,}964$ phần ánh sáng đỏ tới được mặt đất. Khi Mặt Trời ở đường chân trời, $\mathrm{e}^{-8{,}23} = 2{,}7 \times 10^{-4}$ phần ánh sáng lam và $\mathrm{e}^{-1{,}405} = 0{,}245$ phần ánh sáng đỏ.

(c) Tỉ số giữa lam và đỏ là $0{,}805/0{,}964 = 0{,}84$ lúc trưa và $2{,}7 \times 10^{-4}/0{,}245 = 0{,}0011$ lúc hoàng hôn. Mặt Trời lặn đã mất gần hết ánh sáng lam, nhưng vẫn còn một phần tư ánh sáng đỏ, nên nó trông đỏ.
:::

::: answer exr:lim-fibre-rayleigh
(a) 0,27 dB/km ở \qty{1310}{nm} và 1,55 dB/km ở \qty{850}{nm}. (b) \qty{143}{km}, \qty{73}{km} và \qty{13}{km}. (c) Trên khoảng \qty{1.6}{\mu m} thủy tinh bắt đầu hấp thụ.
:::

::: solution exr:lim-fibre-rayleigh
(a) Mất mát tính theo đêxiben tỉ lệ với hệ số tán xạ, nên nó tỉ lệ với $1/\lambda^4$. Ở \qty{1310}{nm} nó là $0{,}14 \times (1550/1310)^4 = 0{,}27$ dB/km, và ở \qty{850}{nm} nó là $0{,}14 \times (1550/850)^4 = 1{,}55$ dB/km.

(b) Giảm còn \qty{1}{\%} là 20 dB. Điều đó cần $20/0{,}14 = \qty{143}{km}$ ở \qty{1550}{nm}, \qty{73}{km} ở \qty{1310}{nm} và \qty{13}{km} ở \qty{850}{nm}.

(c) Sự tán xạ còn giảm nữa ở các bước sóng dài hơn, nhưng cộng hưởng hồng ngoại của silica gần \qty{10}{\mu m} (@tbl:lim-resonances) làm thủy tinh hấp thụ trên khoảng \qty{1.6}{\mu m}. Mất mát nhỏ nhất ở giữa hai vùng đó, gần \qty{1550}{nm}.
:::

::: answer exr:lim-resonance-cross-section
(c) $\gamma_\mathrm{rad} = \qty{6.4e7}{s^{-1}}$, lớn hơn tốc độ đo được \qty{4}{\%}, và $\sigma_\mathrm{s} = \qty{1.66e-13}{m^2}$. Giá trị đó gấp $2{,}5 \times 10^{15}$ lần $\sigma_\mathrm{T}$, và gấp khoảng một triệu lần diện tích của nguyên tử.
:::

::: hint exr:lim-resonance-cross-section
Năng lượng của dao động là $\tfrac12m_\mathrm{e}\omega_0^2x_0^2$, và theo @der:lim-scatter nó bức xạ công suất trung bình $e^2\omega_0^4x_0^2/(12\pi\varepsilon_0c^3)$. Chia công suất cho năng lượng, và viết kết quả theo $r_\mathrm{e}$. Tại cộng hưởng, @eq:lim-scatter cho $\sigma_\mathrm{s} = \sigma_\mathrm{T}\omega_0^2/\gamma^2$.
:::

## Bài thực hành lăng kính

::: answer exr:lim-lab-apex
(a) $1{,}34246$ ở \qty{404.66}{nm} và $1{,}33424$ ở \qty{546.07}{nm}. (b) Các giá trị tham chiếu ở \qty{22}{°C} là $1{,}34255$ và $1{,}33426$; độ lệch là $-0{,}00009$ và $-0{,}00002$. (c) Mỗi chiết suất tăng $0{,}0007$, trong khi hiệu chỉ thay đổi $0{,}00002$. Góc chiết quang giới hạn chiết suất.
:::

::: solution exr:lim-lab-apex
(a) Theo @eq:rfr-min-deviation với $A = 60{,}20^\circ$, vạch tím cho $n = \sin(42{,}319^\circ)/\sin(30{,}10^\circ) = 1{,}34246$, và vạch lục cho $\sin(42{,}0005^\circ)/\sin(30{,}10^\circ) = 1{,}33424$.

(b) Nước nóng hơn \qty{20}{°C} \qty{2}{K}, nên mỗi giá trị tham chiếu giảm $0{,}0002$: $1{,}34275 - 0{,}0002 = 1{,}34255$ và $1{,}33446 - 0{,}0002 = 1{,}33426$. Các độ lệch, $-0{,}00009$ và $-0{,}00002$, nằm trong nhiễu điểm ảnh. Với góc chiết quang thực, độ lệch $-0{,}001$ trong @tbl:lim-lab-record không còn nữa.

(c) Với $A = 60{,}3^\circ$ các chiết suất là $1{,}34173$ và $1{,}33353$; mỗi chiết suất tăng $0{,}0007$ khi góc nhỏ hơn. Hiệu từ tím đến vàng là $0{,}00930$ với $60{,}3^\circ$ và $0{,}00932$ với $60{,}20^\circ$. Vậy góc chiết quang giới hạn mức của chiết suất, và hầu như không ảnh hưởng đến sự thay đổi của nó theo màu.
:::
