---
title: Lời giải
source: content/Q1-modern-physics/08-bohr-model/solutions.md
source_hash: "0affd497"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bhr-hydrogen-lines
1. Trong chân không, bước sóng là $1{,}000279 \times \qty{500.000}{nm} = \qty{500.1395}{nm}$. Số sóng là $1/\lambda_\mathrm{vac} = \qty{19994.42}{cm^{-1}}$.
2. Vạch Lyman dài nhất là bước nhảy từ $n = 2$, ở $4/(3R_\mathrm{H}) = \qty{121.567}{nm}$. Mọi vạch Lyman khác nằm giữa vạch này và giới hạn ở $\qty{91.18}{nm}$. Vì vậy không vạch Lyman nào có bước sóng dài tới $\qty{150}{nm}$.
3. Hiệu $T_3 - T_4$ thuộc về bước nhảy từ $n = 4$ xuống $n = 3$. Đó là Paschen-alpha, vạch đầu tiên của dãy Paschen, gần $\qty{1875}{nm}$.
:::

::: answer chk:bhr-bohr-model
1. Theo @eq:bhr-radius, bán kính tăng $3^2 = 9$ lần. Theo @eq:bhr-speed, tốc độ giảm còn một phần ba. Theo @eq:bhr-energy, năng lượng chỉ còn một phần chín và giữ nguyên dấu: nó đi từ $\qty{-13.606}{eV}$ tới $\qty{-1.512}{eV}$.
2. Mỗi cặp mức cho một vạch. Bốn mức cho $4 \times 3/2 = 6$ cặp, nên có sáu vạch. Ba vạch kết thúc trên $n = 1$ và thuộc dãy Lyman, từ $n = 2$, 3 và 4. Hai vạch kết thúc trên $n = 2$ và thuộc dãy Balmer, từ $n = 3$ và 4. Một vạch, từ $n = 4$ xuống $n = 3$, thuộc dãy Paschen.
3. Ánh sáng của một bước nhảy không đến từ chuyển động trên một quỹ đạo. Tần số của nó suy ra từ hiệu năng lượng của hai quỹ đạo, mà tần số quỹ đạo của chúng khác nhau nhiều khi $n$ nhỏ. Với $n = 2$, tần số quỹ đạo của $n = 1$ gấp tám lần của $n = 2$, và ánh sáng nằm ở giữa hai tần số ấy. Chỉ khi $n$ lớn, hai quỹ đạo kề nhau mới có tần số gần bằng nhau.
:::

::: answer chk:bhr-rydberg-constant
1. Tử số có đơn vị $\mathrm{kg\,C^4}$. Mẫu số có $(\mathrm{C^2\,N^{-1}\,m^{-2}})^2 \times (\mathrm{J\,s})^3 \times \mathrm{m\,s^{-1}} = \mathrm{C^4\,N^{-2}\,m^{-3}\,J^3\,s^2}$. Với $\mathrm{J} = \mathrm{N\,m}$, thương số là $\mathrm{kg\,N^{-1}\,s^{-2}}$. Vì $\mathrm{N} = \mathrm{kg\,m\,s^{-2}}$, đơn vị này là $\mathrm{m^{-1}}$.
2. Bước sóng là $hc/E = \qty{91.125}{nm}$. Nó gần giới hạn của dãy Lyman, $\qty{91.18}{nm}$. Năng lượng Rydberg là năng lượng mà một electron đứng yên ở rất xa toả ra khi rơi về trạng thái cơ bản.
3. Tần số đo được chứa nhiều hơn $R_\infty$. Nó còn chứa các độ dịch do điện động lực học lượng tử và do kích thước của proton, và độ dịch sau phụ thuộc vào $r_\mathrm{p}$. Một vạch cho một phương trình, nên không thể xác định hai ẩn. Cần một vạch thứ hai với tỉ phần khác của hai đại lượng này.
:::

## Bài tập

::: answer exr:bhr-hgamma
$\qty{434.1692}{nm}$, $\qty{23032.50}{cm^{-1}}$, $\qty{6.90497e14}{Hz}$ và $\qty{2.85567}{eV}$.
:::

::: solution exr:bhr-hgamma
Trong chân không, bước sóng là $n_\mathrm{air}\lambda_\mathrm{air} = 1{,}000281 \times \qty{434.0472}{nm} = \qty{434.1692}{nm}$. Theo @eq:bhr-wave-number, số sóng là $1/(\qty{434.1692e-7}{cm}) = \qty{23032.50}{cm^{-1}}$. Tần số là $c/\lambda_\mathrm{vac} = \qty{6.90497e14}{Hz}$. Năng lượng của một photon là $h\nu = \qty{4.57528e-19}{J}$, chia cho $e$ được $\qty{2.85567}{eV}$. Hãy dùng bước sóng trong chân không cho cả ba: trong không khí tần số không đổi, nhưng bước sóng thì đổi.
:::

::: answer exr:bhr-balmer-constant
(b) $R_\mathrm{H} = \qty{1.096900e7}{m^{-1}}$. (c) Nó lớn hơn 1 phần $10^4$, vì các bước sóng của năm 1885 ngắn hơn cỡ chừng ấy.
:::

::: solution exr:bhr-balmer-constant
(a) Công thức Balmer cho $1/\lambda = (n^2 - 4)/(Bn^2) = (4/B)(1/4 - 1/n^2)$. Đó là @eq:bhr-rydberg với $m = 2$ và $R_\mathrm{H} = 4/B$. (b) Trong chân không $B = 1{,}000285 \times \qty{364.56}{nm} = \qty{364.664}{nm}$, nên $R_\mathrm{H} = 4/B = \qty{1.096900e7}{m^{-1}}$. Nếu không đổi sang chân không, bạn sẽ được $\qty{1.097213e7}{m^{-1}}$, lớn hơn thêm 3 phần $10^4$. (c) Giá trị này lớn hơn giá trị từ H-alpha $9{,}9 \times 10^{-5}$. Balmer lấy các bước sóng từ Ångström, người cho H-alpha là $\qty{656.210}{nm}$ [@balmer1885]. Con số ấy thấp hơn giá trị ngày nay $1{,}05 \times 10^{-4}$. Bước sóng quá ngắn cho hằng số quá lớn, đúng theo tỉ phần ấy.
:::

::: answer exr:bhr-lyman-beta
$\qty{102.5720}{nm}$, thấp hơn vạch đo được $\qty{0.0008}{nm}$, tức 8 phần triệu. Đó là 2,8 độ bất định chuẩn.
:::

::: solution exr:bhr-lyman-beta
Với $m = 1$ và $n = 3$, @eq:bhr-rydberg cho $1/\lambda = R_\mathrm{H}(1 - 1/9) = \frac{8}{9}R_\mathrm{H}$. Vậy $\lambda = 9/(8R_\mathrm{H}) = \qty{102.5720}{nm}$, một bước sóng trong chân không giống như giá trị đo. Hiệu là $\qty{-0.0008}{nm}$, tức $-8{,}2$ phần triệu. Nó bằng $0{,}00084/0{,}0003 = 2{,}8$ lần độ bất định của vạch đo. Như vậy một hằng số lấy từ H-alpha khớp với Lyman-beta tới 8 phần triệu, nhưng chưa tới độ chính xác đầy đủ của phép đo. Các Mục 4 và 5 tìm ra hai hiệu ứng nhỏ mà công thức đơn giản bỏ qua.
:::

::: answer exr:bhr-ritz-halpha
(a) H-alpha. (b) $\qty{15232.57(32)}{cm^{-1}}$, nên $\qty{656.488(14)}{nm}$. (c) Chênh lệch so với H-alpha là $\qty{0.64}{cm^{-1}}$, bằng 2,0 độ bất định chuẩn.
:::

::: solution exr:bhr-ritz-halpha
(a) Lyman-alpha là $T_1 - T_2$ và Lyman-beta là $T_1 - T_3$, nên hiệu của chúng là $T_2 - T_3$, tức vạch H-alpha. (b) Các số sóng là $1/\lambda = \qty{82259.16}{cm^{-1}}$ và $\qty{97491.73}{cm^{-1}}$. Một độ bất định $u(\lambda)$ cho $u(\tilde{\nu}) = \tilde{\nu}\,u(\lambda)/\lambda$, tức $\qty{0.142}{cm^{-1}}$ và $\qty{0.285}{cm^{-1}}$. Hai vạch được đo riêng, nên ta coi sai số của chúng là độc lập. Khi đó các độ bất định cộng theo bình phương, và hiệu là $\qty{15232.57(32)}{cm^{-1}}$. Bước sóng của nó trong chân không là $\qty{656.488(14)}{nm}$. (c) H-alpha trong chân không có $\qty{15233.21}{cm^{-1}}$. Chênh lệch $\qty{0.64}{cm^{-1}}$ bằng 2,0 lần độ bất định, hay 4 phần $10^5$ của vạch. Nguyên lí tổ hợp đúng trong phạm vi độ chính xác của hai vạch Lyman.
:::

::: answer exr:bhr-overlap
(b) Điều kiện là $(m + 1)^2 < 2m^2$. (c) Paschen và Brackett chồng lên nhau, Brackett và Pfund cũng vậy.
:::

::: solution exr:bhr-overlap
(a) Dãy $m$ trải từ vạch đầu tiên, có bước sóng dài nhất, xuống tới giới hạn của nó. Dãy $m + 1$ nằm ở các bước sóng dài hơn. Hai dãy chồng lên nhau khi vạch dài nhất của dãy $m$ vượt quá bước sóng ngắn nhất của dãy $m + 1$, tức giới hạn của dãy ấy. (b) Vạch đầu tiên có $1/\lambda = R_\mathrm{H}[1/m^2 - 1/(m + 1)^2]$, còn giới hạn tiếp theo có $1/\lambda = R_\mathrm{H}/(m + 1)^2$. Bước sóng dài hơn nghĩa là số sóng nhỏ hơn:
$$
\frac{1}{m^2} - \frac{1}{(m + 1)^2} < \frac{1}{(m + 1)^2}, \qquad (m + 1)^2 < 2m^2, \qquad m + 1 < \sqrt{2}\,m.
$$
Vậy $m > 1/(\sqrt{2} - 1) = 1 + \sqrt{2} = 2{,}414$. (c) Dãy Lyman kết thúc ở $\qty{121.6}{nm}$ và dãy Balmer bắt đầu ở $\qty{364.7}{nm}$, nên chúng tách rời. Dãy Balmer kết thúc ở $\qty{656.5}{nm}$ và dãy Paschen bắt đầu ở $\qty{820.6}{nm}$. Từ $m = 3$ trở đi các dãy chồng lên nhau: Paschen kéo dài tới $\qty{1875.6}{nm}$, vượt qua giới hạn Brackett ở $\qty{1458.8}{nm}$. Brackett kéo dài tới $\qty{4052}{nm}$, vượt qua giới hạn Pfund ở $\qty{2279}{nm}$. Mọi bước sóng này đều trong chân không.
:::

::: answer exr:bhr-n3-orbit
$r_3 = \qty{4.763e-10}{m}$, $v_3 = \qty{7.292e5}{m/s}$, $E_3 = \qty{-1.5117}{eV}$, và chu kì là $\qty{4.104e-15}{s}$.
:::

::: solution exr:bhr-n3-orbit
Theo @eq:bhr-radius, $r_3 = 9a_0 = \qty{4.763e-10}{m}$. Theo @eq:bhr-speed, $v_3 = v_1/3 = \qty{2.1877e6}{m/s}/3 = \qty{7.292e5}{m/s}$. Theo @eq:bhr-energy, $E_3 = \qty{-13.6057}{eV}/9 = \qty{-1.5117}{eV}$. Chu kì là $2\pi r_3/v_3 = \qty{4.104e-15}{s}$, gấp 27 lần chu kì của quỹ đạo $n = 1$, vì chu kì tăng theo $n^3$. Mômen động lượng là $m_\mathrm{e}v_3r_3 = \qty{3.1637e-34}{J s}$. Chia cho $\hbar$ được 3,000, đúng như @eq:bhr-quant đòi hỏi.
:::

::: answer exr:bhr-ionize-from-2
(a) $\qty{3.4014}{eV}$. (b) $\qty{364.507}{nm}$. (c) Nó ngắn hơn 5,3 phần $10^4$, cỡ $m_\mathrm{e}/m_\mathrm{p}$; hạt nhân không đứng yên.
:::

::: solution exr:bhr-ionize-from-2
(a) Electron phải đi từ $E_2 = \qty{-13.6057}{eV}/4$ lên 0, nên nó cần $\qty{3.4014}{eV}$. (b) Bước sóng dài nhất ứng với năng lượng nhỏ nhất, nên $\lambda = hc/|E_2| = 4/R_\infty = \qty{364.507}{nm}$, trong chân không. (c) Giới hạn của dãy Balmer nằm ở $\qty{364.700}{nm}$, dài hơn 5,3 phần $10^4$. Con số này gần $m_\mathrm{e}/m_\mathrm{p} = 5{,}4 \times 10^{-4}$. Mẫu giữ hạt nhân đứng yên. Mục 4 cho thấy chuyển động của proton hạ mọi năng lượng của hiđrô đi cỡ tỉ phần ấy. Trong nguyên tử thật, ngưỡng ion hoá từ $n = 2$ nằm ở giới hạn Balmer, và mọi bước sóng ngắn hơn cũng ion hoá được.
:::

::: answer exr:bhr-virial
(a) Xem lời giải. (b) Nhanh hơn: tốc độ tăng gấp đôi, và động năng tăng $\qty{10.20}{eV}$. Thế năng giảm $\qty{20.41}{eV}$, và photon mang đi nửa còn lại.
:::

::: solution exr:bhr-virial
(a) @eq:bhr-force cho $m_\mathrm{e}v^2 = e^2/(4\pi\varepsilon_0 r)$. Vậy $K = \frac{1}{2}m_\mathrm{e}v^2 = e^2/(8\pi\varepsilon_0 r)$, còn $U = -e^2/(4\pi\varepsilon_0 r) = -2K$. Khi đó $E = K + U = -K$, nên $K_n = -E_n$ và $U_n = 2E_n$. (b) Theo @eq:bhr-speed, tốc độ tăng gấp đôi từ $n = 2$ xuống $n = 1$. Động năng đi từ $\qty{3.4014}{eV}$ lên $\qty{13.6057}{eV}$, tăng $\qty{10.2043}{eV}$. Thế năng đi từ $\qty{-6.8028}{eV}$ xuống $\qty{-27.2114}{eV}$, giảm $\qty{20.4085}{eV}$. Một nửa phần giảm đi vào chuyển động, nửa kia, $\qty{10.2043}{eV}$, ra đi cùng photon. (c) Với một lực hút $C/r^2$, thế năng là $U = -C/r$. Quỹ đạo tròn đòi hỏi $m v^2/r = C/r^2$, nên $K = \frac{1}{2}mv^2 = C/(2r) = -U/2$. Điều này cũng đúng cho một hành tinh trên quỹ đạo tròn quanh Mặt Trời.
:::

::: answer exr:bhr-big-atom
(a) $n = 138$, với $r = \qty{1.008}{\micro m}$. (b) $\qty{2.5311}{GHz}$ và $\qty{11.84}{cm}$. (c) $f_{138} = \qty{2.5036}{GHz}$; ánh sáng cao hơn 1,1 phần trăm.
:::

::: solution exr:bhr-big-atom
(a) Theo @eq:bhr-radius, $n^2 = \qty{1e-6}{m}/a_0 = 18897$, nên $n = 137{,}47$. Số nguyên nhỏ nhất lớn hơn nó là $n = 138$, với $r = 138^2a_0 = \qty{1.0078}{\micro m}$. (b) @eq:bhr-lines với $n_i = 138$ và $n_f = 137$ cho $\nu = R_\infty c\,(1/137^2 - 1/138^2) = \qty{2.5311e9}{Hz}$. Bước sóng của nó là $c/\nu = \qty{11.84}{cm}$, trong vùng sóng vô tuyến. (c) Theo @eq:bhr-orbit-frequency, $f_{138} = 2R_\infty c/138^3 = \qty{2.5036e9}{Hz}$. Ánh sáng cao hơn theo thừa số 1,011, gần 1 như @fig:bhr-correspondence cho thấy với $n$ lớn. Nguyên tử cỡ này lớn gấp 19 000 lần nguyên tử ở trạng thái cơ bản.
:::

::: answer exr:bhr-circular
(a) Xem lời giải. (b) Phép tính như vậy chỉ trả lại $R_\infty$ của CODATA, nên nó không kiểm tra được gì.
:::

::: solution exr:bhr-circular
(a) Với $\varepsilon_0 = e^2/(2\alpha hc)$, ta có $\varepsilon_0^2 = e^4/(4\alpha^2h^2c^2)$. Khi đó
$$
\frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c} = \frac{2hR_\infty}{\alpha^2c} \cdot \frac{4\alpha^2h^2c^2}{8h^3c} = R_\infty.
$$
Hằng số $\alpha$ triệt tiêu, nên kết quả là $R_\infty$ dù $\alpha$ có giá trị nào. (b) Các giá trị CODATA của $m_\mathrm{e}$ và $\varepsilon_0$ được tính từ $R_\infty$ và $\alpha$. Vì thế phép tính ở @ex:bhr-rinf-value trả lại đúng $R_\infty$ đã đưa vào. Nó không kiểm tra công thức Bohr. Điều đó cũng có nghĩa là sai số của $m_\mathrm{e}$ và $\varepsilon_0$ tương quan với nhau, và không được kết hợp các độ bất định của chúng như thể chúng độc lập.
:::

::: answer exr:bhr-bohr-1913
(a) $\qty{3.104e15}{Hz}$, thấp hơn giá trị từ các vạch 5,6 phần trăm. (b) Các thay đổi là $-0{,}109$ do $e$, $-0{,}007$ do $e/m$ và $+0{,}058$ do $h$. Phần lớn sai số đến từ $e$, và $h$ bù lại một nửa.
:::

::: solution exr:bhr-bohr-1913
(a) Khối lượng là $m = e/(e/m) = 4{,}7 \times 10^{-10}/(5{,}31 \times 10^{17}) = 8{,}851 \times 10^{-28}$ g. Khi đó $R_\infty c = 2\pi^2me^4/h^3 = \qty{3.104e15}{Hz}$, bằng 0,944 lần $\qty{3.290e15}{Hz}$ của các vạch. (b) Viết $R_\infty c = 2\pi^2e^5/[(e/m)h^3]$. Khi đó $\ln(R_\infty c)$ thay đổi $5\ln(4{,}7/4{,}8032) = -0{,}109$ do $e$. Nó thay đổi $-\ln(5{,}31/5{,}2728) = -0{,}007$ do $e/m$ và $-3\ln(6{,}5/6{,}6261) = +0{,}058$ do $h$. Tổng $-0{,}058$ cho thừa số $e^{-0{,}058} = 0{,}944$ ở câu (a). Luỹ thừa bậc năm biến sai số nhỏ 2 phần trăm của $e$ thành 11 phần trăm. Sai số của $h$ tình cờ bù lại một nửa.
:::

::: answer exr:bhr-1s2s
(a) $\qty{121.5673}{nm}$, và $\qty{243.1346}{nm}$ cho mỗi photon trong hai photon. (b) $R_\mathrm{H} = \qty{1.0967861e7}{m^{-1}}$, cao hơn giá trị ở Mục 4 là 9,3 phần triệu.
:::

::: solution exr:bhr-1s2s
(a) Một photon sẽ có $\lambda = c/\nu = \qty{121.5673}{nm}$, gần Lyman-alpha, vạch nối cùng hai mức $n = 1$ và $n = 2$. Mỗi photon trong hai photon mang một nửa năng lượng, nên bước sóng của nó dài gấp đôi, $\qty{243.1346}{nm}$. (b) $R_\mathrm{H} = 4\nu/(3c) = \qty{1.0967861e7}{m^{-1}}$. Giá trị này cao hơn giá trị có tính chuyển động của proton $9{,}3 \times 10^{-6}$. Mẫu Bohr có tính chuyển động của proton đúng tới 9 phần triệu. Phần còn lại thuộc về thuyết tương đối và điện động lực học lượng tử, như @sec:bhr-rydberg-constant đã nói.
:::

::: answer exr:bhr-proton-shift
(a) Cỡ $\qty{4.6e-9}{eV}$, hay $\qty{1.1}{MHz}$. (b) Độ dịch 1S giảm $\qty{95}{kHz}$, và $R_\infty$ phải giảm cỡ $3{,}4 \times 10^{-11}$, gần với $3{,}2 \times 10^{-11}$ của năm 2018.
:::

::: hint exr:bhr-proton-shift
Bên trong một quả cầu tích điện đều, thế năng của electron là $-\frac{e^2}{8\pi\varepsilon_0R}(3 - r^2/R^2)$. Lấy tích phân hiệu của nó với năng lượng ứng với điện tích điểm trên toàn quả cầu, có trọng số là mật độ xác suất.
:::

::: solution exr:bhr-proton-shift
(a) Hiệu so với điện tích điểm là $\Delta U(r) = \frac{e^2}{4\pi\varepsilon_0}\left[\frac{1}{r} - \frac{3 - r^2/R^2}{2R}\right]$ khi $r < R$ và bằng không ở ngoài. Tích phân của nó trên quả cầu là
$$
\int_0^R \Delta U(r)\,4\pi r^2\,\mathrm{d}r = \frac{e^2}{4\pi\varepsilon_0} \cdot \frac{2\pi R^2}{5}.
$$
Quả cầu nhỏ hơn $a_0$ cỡ $10^5$ lần, nên mật độ gần như không đổi trên nó. Độ dịch bằng tích phân nhân với $1/(\pi a_0^3)$:
$$
\Delta E = \frac{2}{5} \cdot \frac{e^2}{4\pi\varepsilon_0} \cdot \frac{R^2}{a_0^3} = \frac{2}{3} \cdot \frac{e^2}{4\pi\varepsilon_0a_0}\left(\frac{r_\mathrm{p}}{a_0}\right)^2.
$$
Thừa số đầu bằng $\qty{27.211}{eV}$, và $r_\mathrm{p}/a_0 = 1{,}590 \times 10^{-5}$. Vậy $\Delta E = \qty{4.586e-9}{eV}$, và $\Delta E/h = \qty{1.109}{MHz}$. Đó là 3,4 phần $10^{10}$ của năng lượng trạng thái cơ bản. (b) Với $r_\mathrm{p} = \qty{0.8768}{fm}$, độ dịch là $\qty{1.204}{MHz}$, nên bán kính mới làm nó giảm $\qty{95}{kHz}$. Viết tần số 1S-2S thành $\frac{3}{4}R_\infty c$ trừ đi $\frac{7}{8}$ độ dịch 1S, vì mức 2S chỉ nâng lên một phần tám chừng ấy. Độ dịch nhỏ hơn làm tần số tính được tăng $\frac{7}{8} \times \qty{95}{kHz} = \qty{83}{kHz}$. Để giữ tần số đo được, $\frac{3}{4}R_\infty c$ phải giảm đúng lượng ấy. Đó là thay đổi tương đối $\qty{83}{kHz}/\qty{2.467e15}{Hz} = 3{,}4 \times 10^{-11}$. CODATA đã dời $R_\infty$ đi $3{,}2 \times 10^{-11}$, @ex:bhr-rinf-shift. Ước lượng này bỏ qua các vạch khác của lần điều chỉnh, nhưng nó cho thấy phần lớn độ dịch đến từ đâu.
:::
