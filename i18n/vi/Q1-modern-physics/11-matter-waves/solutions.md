---
title: Lời giải
source: content/Q1-modern-physics/11-matter-waves/solutions.md
source_hash: "685d3629"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dbw-de-broglie
1. Ở cùng tốc độ, $\lambda = h/(mv)$ tỉ lệ với $1/m$, nên electron có bước sóng dài hơn, dài hơn $m_\mathrm{p}/m_\mathrm{e} = 1836$ lần. Bước sóng của electron là $\qty{0.727}{nm}$, còn của proton là $\qty{3.96e-13}{m}$.
2. Theo @eq:dbw-electron-wavelength, $V = (\qty{1.2264}{nm}/\qty{0.100}{nm})^2 \times \qty{1}{V} = \qty{150}{V}$.
3. Electron có $v = \sqrt{2eV/m_\mathrm{e}} = \qty{4.36e6}{m/s}$. Vậy $c^2/v = (c/v)\,c = 68{,}8\,c$.
:::

::: answer chk:dbw-davisson-germer
1. Electron đã mất năng lượng có động lượng nhỏ hơn và bước sóng dài hơn giá trị do $V$ quyết định. Những electron như vậy đi ra theo mọi hướng và tạo một nền trơn. Chỉ các electron còn nguyên năng lượng mới có bước sóng đã biết $h/\sqrt{2m_\mathrm{e}eV}$ mà quy tắc cách tử cần đến.
2. Theo @eq:dbw-grating, $\sin\theta = 2\lambda/d = 2 \times \qty{0.1669}{nm}/\qty{0.215}{nm} = 1{,}55$. Không có góc nào có sin lớn hơn 1, nên ở $\qty{54}{V}$ không có chùm bậc hai.
3. Theo @eq:dbw-sqrtv-sin, $\sqrt{V} = 5{,}704/\sin 60^\circ = 6{,}587$, nên $V = \qty{43.4}{V}$.
:::

::: answer chk:dbw-thomson
1. Khi bỏ qua thuyết tương đối, $\lambda \propto 1/\sqrt{V}$, và theo @eq:dbw-ring, $D \propto \lambda$. Vậy mỗi đường kính thay đổi theo thừa số $1/\sqrt{2} = 0{,}707$.
2. Một tinh thể lớn có mỗi họ mặt mạng theo một hướng cố định. Chỉ vài họ thoả mãn điều kiện Bragg, và mỗi họ gửi một chùm theo một hướng, tạo thành một vết. Trong một màng, các tinh thể nhỏ hướng theo mọi phía, nên với mỗi họ mặt mạng luôn có những tinh thể đặt đúng góc Bragg ở khắp xung quanh trục. Các chùm của chúng lấp đầy một hình nón, và hình nón cắt tấm kính theo một vòng.
3. Theo @eq:dbw-ring, $D \propto 1/d$ và $d = a/\sqrt{h^2 + k^2 + l^2}$. Tỉ số là $\sqrt{4}/\sqrt{3} = 1{,}155$.
:::

::: answer chk:dbw-one-at-a-time
1. Nó cho biết một electron được tìm thấy ở đâu, tại một thời điểm. Nó không cho biết đường đi của electron, cũng không cho biết hình vân. Một chấm đơn lẻ phù hợp với mọi hình vân khác không tại chỗ đó.
2. Không có electron nào. Khi mở cả hai khe, biên độ tại đó là $\psi_1 + \psi_2 = 0$, nên theo @eq:dbw-two-slit mật độ bằng không.
3. Các electron đến cách nhau trung bình khoảng $\qty{124}{km}$, @ex:dbw-electron-gap, nên hầu như lúc nào trong kính hiển vi cũng chỉ có một electron. Hình vân được dựng nên bởi những electron chưa bao giờ gặp nhau.
:::

## Bài tập

::: answer exr:dbw-dust
(a) $\qty{6.6e-22}{m}$. (b) Cỡ $4 \times 10^{-7}$ lần kích thước của proton.
:::

::: solution exr:dbw-dust
(a) Động lượng là $p = \qty{1.0e-9}{kg} \times \qty{1.0e-3}{m/s} = \qty{1.0e-12}{kg.m/s}$. Khi đó $\lambda = h/p = \qty{6.63e-34}{J.s}/\qty{1.0e-12}{kg.m/s} = \qty{6.6e-22}{m}$. (b) Chia cho $\qty{1.7e-15}{m}$ được $3{,}9 \times 10^{-7}$. Ngay cả một hạt bụi chậm mà mắt chỉ vừa thấy được cũng có bước sóng nhỏ hơn rất xa kích thước của một hạt nhân.
:::

::: answer exr:dbw-fast-limit
(c) $\lambda = \qty{1.2392}{fm}$, lớn hơn $hc/K$ 0,05 phần trăm. Không có thuyết tương đối, bạn sẽ được $\qty{38.8}{fm}$, dài gấp 31 lần.
:::

::: solution exr:dbw-fast-limit
(a) Từ $E = K + mc^2$, ta có $E^2 - m^2c^4 = K^2 + 2Kmc^2$. Đại lượng này bằng $p^2c^2$, nên $p = \sqrt{K(K + 2mc^2)}/c$ và $\lambda = h/p = hc/\sqrt{K(K + 2mc^2)}$.

(b) Khi $K \ll mc^2$, $K(K + 2mc^2) \approx 2Kmc^2$, và $\lambda = h/\sqrt{2mK}$. Với $K = eV$ và $m = m_\mathrm{e}$, đó là @eq:dbw-electron-wavelength. Khi $K \gg mc^2$, $K(K + 2mc^2) \approx K^2$, và $\lambda = hc/K$. Photon có năng lượng $K$ có $p = K/c$ và cùng bước sóng ấy.

(c) Với $hc = \qty{1239.84}{eV.nm}$ và $2m_\mathrm{e}c^2 = \qty{1.022}{MeV}$, $\sqrt{K(K + 2m_\mathrm{e}c^2)} = \qty{1.000511e9}{eV}$, nên $\lambda = \qty{1.2392e-6}{nm} = \qty{1.2392}{fm}$. Dạng của photon cho $\qty{1.2398}{fm}$. Công thức không có thuyết tương đối cho $\qty{1.2264}{nm}/\sqrt{10^9} = \qty{38.8}{fm}$, dài gấp 31 lần. Electron ở năng lượng này có bước sóng cỡ kích thước hạt nhân.
:::

::: answer exr:dbw-c60-grating
(a) $\qty{25}{\micro rad}$. (b) $\qty{31}{\micro m}$. (c) Bước sóng, góc và khoảng cách đều tăng gấp đôi.
:::

::: solution exr:dbw-c60-grating
(a) Phân tử có khối lượng $60 \times \qty{12.011}{u} = \qty{1.197e-24}{kg}$, nên $\lambda = h/(mv) = \qty{2.52}{pm}$. Góc bậc một là $\lambda/d = \qty{2.52e-12}{m}/\qty{100e-9}{m} = \qty{2.52e-5}{rad}$. (b) Ở khoảng cách $\qty{1.25}{m}$, chùm rơi cách chùm giữa $\qty{1.25}{m} \times \qty{2.52e-5}{rad} = \qty{31}{\micro m}$. Vậy chùm phải hẹp hơn cỡ $\qty{10}{\micro m}$ thì mới tách được các chùm bên. (c) Tốc độ giảm một nửa thì bước sóng tăng gấp đôi, thành $\qty{5.03}{pm}$. Góc tăng lên $\qty{50}{\micro rad}$ và khoảng cách tăng lên $\qty{63}{\micro m}$.
:::

::: answer exr:dbw-grazing
(a) $\qty{32.5}{V}$ và $\qty{97.8}{V}$. (b) Ở $85^\circ$, bảng cho từ 32,0 đến $\qty{32.5}{V}$ và $\qty{97.5}{V}$. (c) Dưới hiệu điện thế này không có chùm bậc một.
:::

::: solution exr:dbw-grazing
(a) Với $\sin\theta = 1$, @eq:dbw-sqrtv-sin cho $V = (\qty{1.2264}{nm}/d)^2 \times \qty{1}{V}$. Với $d = \qty{0.215}{nm}$, giá trị ấy là $5{,}704^2 = \qty{32.5}{V}$, và với $d = \qty{0.124}{nm}$ là $9{,}891^2 = \qty{97.8}{V}$. (b) Ở $85^\circ$, $\sin\theta = 0{,}996$, nên các chùm phải xuất hiện ở trên các hiệu điện thế này 0,8 phần trăm. Bảng cho 32,0 và $\qty{32.5}{V}$ với các hàng cách nhau $\qty{0.215}{nm}$, và $\qty{97.5}{V}$ với các hàng cách nhau $\qty{0.124}{nm}$, thấp hơn dự đoán từ 1 đến 2 phần trăm, đúng sự thiếu hụt ở @sec:dbw-davisson-germer. (c) Dưới hiệu điện thế này, $\lambda > d$ và quy tắc đòi hỏi $\sin\theta > 1$. Chùm chìm vào bề mặt và mất đi.
:::

::: answer exr:dbw-65v
(a) $\lambda = \qty{0.1521}{nm}$ và $d\sin\theta = \qty{0.1494}{nm}$. (b) Thiếu 1,8 phần trăm; ở $\qty{54}{V}$ là 1,3 phần trăm. (c) Bước sóng bên trong tinh thể ngắn hơn.
:::

::: solution exr:dbw-65v
(a) Theo @eq:dbw-electron-wavelength, $\lambda = \qty{1.2264}{nm}/\sqrt{65} = \qty{0.1521}{nm}$. Hiệu đường đi là $\qty{0.215}{nm} \times \sin 44^\circ = \qty{0.1494}{nm}$. (b) Phần thiếu hụt là $1 - 0{,}1494/0{,}1521 = 1{,}8$ phần trăm. Ở $\qty{54}{V}$, $\lambda = \qty{0.1669}{nm}$ và $d\sin 50^\circ = \qty{0.1647}{nm}$, thiếu 1,3 phần trăm. (c) Các chùm này không chỉ do hàng nguyên tử trên cùng tạo ra. Chúng là sự phản xạ trên các mặt mạng bên trong tinh thể, nơi electron đã nhận thêm năng lượng từ thế bên trong và có bước sóng ngắn hơn (@ex:dbw-inner-potential). Quy tắc của các hàng trên bề mặt bỏ qua điều này, nên lệch từ 1 đến 2 phần trăm.
:::

::: answer exr:dbw-outlier
(b) Với cả năm điểm, 5,635 và $d = \qty{0.2176}{nm}$; khi bỏ điểm ở $65^\circ$, 5,703 và $d = \qty{0.2150}{nm}$. (c) Khoảng 11 lần độ lệch chuẩn.
:::

::: hint exr:dbw-outlier
Ở câu (c), hãy tính độ lệch chuẩn của bốn tích phù hợp với nhau, rồi chia khoảng lệch của tích thứ năm so với trung bình của chúng cho độ lệch chuẩn ấy. Ở câu (d), hãy xem hiệu điện thế thay đổi thế nào từ góc này sang góc kế tiếp trong mỗi góc phương vị.
:::

::: solution exr:dbw-outlier
(a) Theo thứ tự trong bảng, các tích là 5,679; 5,742; 5,715; 5,677 và 5,362. (b) Giá trị trung bình của cả năm điểm là 5,635, cho $d = \qty{1.2264}{nm}/5{,}635 = \qty{0.2176}{nm}$. Khi bỏ điểm cuối, giá trị trung bình là 5,703 và $d = \qty{0.2150}{nm}$, đúng giá trị đo bằng tia X. (c) Bốn điểm kia có độ lệch chuẩn 0,031. Điểm cuối nằm dưới chúng $(5{,}703 - 5{,}362)/0{,}031 = 11$ lần độ lệch chuẩn. (d) Một điểm lệch xa như vậy so với độ tản mạn của các điểm còn lại trong cùng hàng cho thấy có sai sót ở riêng lần đọc ấy. Bảng cho thấy một dấu hiệu: ở $65^\circ$, hiệu điện thế $\qty{35.0}{V}$ thấp hơn ở $70^\circ$, $\qty{36.5}{V}$, trong khi ở hai góc phương vị kia hiệu điện thế tăng khi góc giảm. Đó là một lí do để bỏ điểm này, hoặc đo lại nó, mà không dựa vào giá trị của $d$.
:::

::: answer exr:dbw-graphite-tube
(a) $\qty{19.35}{pm}$. (b) $\qty{24.5}{mm}$ và $\qty{42.5}{mm}$. (c) Theo thừa số 0,706, nhỏ hơn $1/\sqrt{2}$ một chút.
:::

::: solution exr:dbw-graphite-tube
(a) Biểu thức trong ngoặc của @eq:dbw-relativistic là $1 + \qty{4.0}{kV}/\qty{1022}{kV} = 1{,}00391$, nên $\lambda = \qty{1.2264}{nm}/\sqrt{4000 \times 1{,}00391} = \qty{19.35}{pm}$. (b) Theo @eq:dbw-ring, $D = 2L\lambda/d = 2 \times \qty{135}{mm} \times \qty{0.01935}{nm}/\qty{0.213}{nm} = \qty{24.5}{mm}$. Khoảng cách $\qty{0.123}{nm}$ cho $\qty{42.5}{mm}$. (c) Nếu không có thuyết tương đối, bước sóng sẽ giảm theo thừa số $1/\sqrt{2} = 0{,}707$. Biểu thức trong ngoặc tăng từ 1,0039 lên 1,0078, nên bước sóng giảm thêm một chút, còn 0,706 giá trị cũ, và các vòng cũng vậy.
:::

::: answer exr:dbw-thomson-relativity
(a) 1,0085 ở $\qty{17500}{V}$ và 1,0295 ở $\qty{61200}{V}$. (b) Thấp hơn 2,0 phần trăm. (c) Lớn bằng độ tản mạn của một tấm kính và gấp đôi độ bất định của giá trị trung bình, nên Thomson đúng.
:::

::: solution exr:dbw-thomson-relativity
(a) Với $2m_\mathrm{e}c^2/e = \qty{1.022e6}{V}$, thừa số là $\sqrt{1 + 17500/(1{,}022 \times 10^{6})} = 1{,}0085$ ở hiệu điện thế thấp nhất và $\sqrt{1 + 61200/(1{,}022 \times 10^{6})} = 1{,}0295$ ở hiệu điện thế cao nhất. (b) $425{,}6/434{,}2 - 1 = -2{,}0$ phần trăm. (c) Một tấm kính tản mạn từ 2 đến 3 phần trăm, nên một tấm kính không thể cho thấy thừa số này. Giá trị trung bình của chín tấm kính có độ bất định chuẩn $4{,}0/434{,}2 = 0{,}9$ phần trăm, và độ thay đổi gấp đôi con số ấy. Thừa số cũng tăng theo hiệu điện thế, nên bỏ nó đi sẽ làm cong đường thẳng của @fig:dbw-thomson-fit. Thomson giữ nó là đúng.
:::

::: answer exr:dbw-aluminium-50kv
(a) $\qty{5.355}{pm}$. (b) $\qty{14.9}{mm}$ và $\qty{17.2}{mm}$. (c) $\qty{19.0}{mm}$, gần vòng (200) nhất và lớn hơn nó 10 phần trăm. (d) Khoảng 1,21.
:::

::: solution exr:dbw-aluminium-50kv
(a) Biểu thức trong ngoặc là $1 + 50/1022 = 1{,}0489$, nên $\lambda = \qty{1.2264}{nm}/\sqrt{50000 \times 1{,}0489} = \qty{5.355}{pm}$. (b) Các khoảng cách là $a/\sqrt{3} = \qty{0.2336}{nm}$ và $a/2 = \qty{0.2023}{nm}$. Với $2L = \qty{650}{mm}$, @eq:dbw-ring cho $\qty{14.9}{mm}$ với (111) và $\qty{17.2}{mm}$ với (200). (c) Theo @eq:dbw-thomson-k, $D = 434{,}2/\sqrt{50000 \times 1{,}0489} = 1{,}896$ tính theo xentimét, tức $\qty{18.96}{mm}$. Giá trị này gần vòng (200) nhất, và $18{,}96/17{,}21 = 1{,}10$, lớn hơn 10 phần trăm. Nó lớn hơn vòng (111) 27 phần trăm, nên vòng trong cùng của lá nhôm của Thomson là (200), như @sec:dbw-thomson đã tìm ra. (d) $D \propto 1/\sqrt{V}$, nên các đường kính lớn hơn 10 phần trăm nếu hiệu điện thế thật thấp hơn hiệu điện thế đo được $1{,}10^2 = 1{,}21$ lần.
:::

::: answer exr:dbw-biprism-fringes
(a) $\qty{5.355}{pm}$. (b) $\qty{1.07}{\micro m}$. (c) Khoảng 930 lần.
:::

::: solution exr:dbw-biprism-fringes
(a) Như ở @exr:dbw-aluminium-50kv, $\lambda = \qty{5.355}{pm}$. (b) Hai nguồn ảo đóng vai hai khe cách nhau $d = \qty{1.0}{\micro m}$, nên theo quy tắc hai khe, $\Delta y = \lambda L/d$, các vân cách nhau $\lambda L/d = \qty{5.355e-12}{m} \times \qty{0.20}{m}/\qty{1.0e-6}{m} = \qty{1.07}{\micro m}$. (c) $\qty{1}{mm}/\qty{1.07}{\micro m} = 934$, nên cần độ phóng đại khoảng 930 lần.
:::

::: answer exr:dbw-gaussian
(a) $A = (2\pi\sigma^2)^{-1/4}$. (b) 0,683. (c) Không có gì thay đổi.
:::

::: solution exr:dbw-gaussian
(a) $|\psi|^2 = A^2 e^{-x^2/(2\sigma^2)}$, nên xác suất toàn phần là $A^2\sigma\sqrt{2\pi}$. Đặt nó bằng 1 được $A = (2\pi\sigma^2)^{-1/4}$. (b) Mật độ này là mật độ chuẩn với độ lệch chuẩn $\sigma$ (math3:P1, Chương 6). Xác suất nằm trong một độ lệch chuẩn quanh tâm là $\operatorname{erf}(1/\sqrt{2}) = 0{,}683$. (c) $|e^{i\phi}| = 1$, nên $|\psi|^2$ không đổi, $A$ và xác suất cũng vậy. Một pha không đổi không thể thấy được trong một sóng đơn lẻ. Nó chỉ lộ ra khi hai sóng cộng lại, như ở @eq:dbw-two-slit.
:::

::: answer exr:dbw-which-path
(a) Khoảng $\qty{272}{nm}$. (b) $\qty{2.4e-27}{kg.m/s}$ đối với photon và $\qty{1.32e-23}{kg.m/s}$ đối với electron. (c) Tới khoảng $\qty{1.8e-4}{rad}$, bằng góc giữa các vân, nên các vân bị xoá nhoà.
:::

::: hint exr:dbw-which-path
Một sóng không định vị được một vật chính xác hơn cỡ bước sóng của nó. Một photon có bước sóng $\lambda$ mang động lượng $h/\lambda$, và khi va chạm nó có thể truyền sang ngang một động lượng cỡ như vậy.
:::

::: solution exr:dbw-which-path
(a) Ánh sáng không định vị được một vật chính xác hơn cỡ bước sóng của nó. Để phân biệt hai khe cách nhau $\qty{272}{nm}$, bước sóng phải ngắn hơn cỡ $\qty{272}{nm}$, tức là thuộc vùng tử ngoại. (b) Một photon của ánh sáng ấy có $p = h/\lambda = \qty{2.4e-27}{kg.m/s}$ hoặc lớn hơn. Electron có $p = h/\qty{50.07}{pm} = \qty{1.32e-23}{kg.m/s}$. (c) Một photon tán xạ có thể truyền cho electron một động lượng ngang cỡ động lượng của chính nó. Điều đó làm electron lệch tới $\qty{2.4e-27}{}/\qty{1.32e-23}{} = \qty{1.8e-4}{rad}$. Đây là góc $\lambda/d$ giữa hai vân liền nhau ở @ex:dbw-bach, và cả hai đều bằng $\lambda_\mathrm{e}/d$. Mỗi electron bị dịch đi một phần ngẫu nhiên của khoảng vân, nên các vân sáng và tối bị lấp đầy, và hình vân trở thành $|\psi_1|^2 + |\psi_2|^2$. Ánh sáng có bước sóng dài hơn đẩy yếu hơn nhưng không còn phân biệt được hai khe.
:::
