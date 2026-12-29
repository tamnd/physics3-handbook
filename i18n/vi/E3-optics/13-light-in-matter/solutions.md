---
title: Lời giải
source: content/E3-optics/13-light-in-matter/solutions.md
source_hash: "b2c9b5f3"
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

## Electron gắn với lò xo

::: answer exr:lim-hydrogen-spring
(a) $k_\mathrm{s} = \qty{1.56e3}{N/m}$, $\omega_0 = \qty{4.13e16}{rad/s}$, $\lambda_0 = \qty{45.6}{nm}$. (b) $\hbar\omega_0 = \qty{27.2}{eV}$. (c) Vạch Lyman $\alpha$ có bước sóng dài gấp 2,67 lần.
:::

::: solution exr:lim-hydrogen-spring
(a) Theo @eq:lim-thomson-spring, $k_\mathrm{s} = e^2/(4\pi\varepsilon_0a^3)$ với $a = \qty{5.29e-11}{m}$, cho \qty{1.56e3}{N/m}. Khi đó $\omega_0 = \sqrt{k_\mathrm{s}/m_\mathrm{e}} = \qty{4.13e16}{rad/s}$, và $\lambda_0 = 2\pi c/\omega_0 = \qty{45.6}{nm}$.

(b) $\hbar\omega_0 = \qty{4.36e-18}{J}$, tức là \qty{27.2}{eV}. Giá trị này gấp đôi năng lượng cần để giải phóng electron, \qty{13.6}{eV}.

(c) Vạch Lyman $\alpha$ có năng lượng phôtôn $hc/\lambda = \qty{10.2}{eV}$. Mô hình đặt cộng hưởng cao hơn 2,67 lần về tần số. Quả cầu Thomson là bức tranh sai về nguyên tử hiđrô, vì electron của nó không nằm trong một đám mây điện tích dương. Dù vậy, mô hình vẫn cho đúng bậc độ lớn và đúng vùng tử ngoại xa.
:::

::: answer exr:lim-water-resonance
(a) $B = 0{,}7550$ và $\lambda_0 = \qty{99.9}{nm}$. (b) $1{,}33514$, thấp hơn giá trị đo $2{,}4 \times 10^{-4}$. (c) $\sqrt{1 + B} = 1{,}325$, so với 8,9. (d) $N_\mathrm{e} = \qty{8.44e28}{m^{-3}}$, khoảng 2,5 electron cho mỗi phân tử.
:::

::: solution exr:lim-water-resonance
(a) Tính theo micrômét, $1/(n^2 - 1)$ bằng $1{,}243825$ tại $1/\lambda^2 = 6{,}10567$, và bằng $1{,}293797$ tại $1/\lambda^2 = 2{,}32164$. Hệ số góc là $-0{,}049972/3{,}78403 = -0{,}0132059$, tính theo $\mu\mathrm{m}^2$. Đường thẳng cắt trục tại $1/B = 1{,}293797 + 0{,}0132059 \times 2{,}32164 = 1{,}324456$, nên $B = 0{,}75503$. Khi đó $\lambda_0^2 = 0{,}0132059 \times 0{,}75503 = \qty{0.0099708}{\mu m^2}$, và $\lambda_0 = \qty{99.9}{nm}$.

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
(a) Một đơn vị $\mathrm{SiO_2}$ có khối lượng mol $\qty{60.08}{g/mol}$. Một mét khối thủy tinh chứa $(2510/0{,}06008) \times 6{,}022 \times 10^{23} = 2{,}52 \times 10^{28}$ đơn vị, do đó $N_\mathrm{e} = 30 \times 2{,}52 \times 10^{28} = \qty{7.55e29}{m^{-3}}$. Khi đó $\omega_\mathrm{p} = \sqrt{N_\mathrm{e}e^2/(\varepsilon_0m_\mathrm{e})} = \qty{4.90e16}{rad/s}$.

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
