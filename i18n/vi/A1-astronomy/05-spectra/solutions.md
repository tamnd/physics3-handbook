---
title: Lời giải
source: content/A1-astronomy/05-spectra/solutions.md
source_hash: "70d1bf74"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:spc-ready
1. $f = c/\lambda = \const[4]{c}/(\qty{656e-9}{m}) = \qty{4.57e14}{Hz}$.
2. Nguồn đi ra xa, nên $v_\mathrm{src} = -v/20$ trong @eq:wsp-doppler, và $f' = \qty{1000}{Hz}/(1 + 1/20) = \qty{952}{Hz}$.
3. $\qty{30}{km/s}/\const[4]{c} = 1{,}0 \times 10^{-4}$. Mọi bước sóng tăng thêm một phần mười nghìn, quá nhỏ để mắt thấy được. Ánh sáng ra khỏi vùng đỏ ở một đầu được thay bằng ánh sáng hồng ngoại đi vào.
4. Trong một năm $\qty{365.26}{d}$, Trái Đất đi được $2\pi \times \qty{1}{au}$, nên tốc độ của nó là $\qty{29.8}{km/s}$.
5. Dọc theo đường đó, $\qty{50}{km/s} \times \cos\qty{60}{°} = \qty{25}{km/s}$. Vuông góc với nó, $\qty{50}{km/s} \times \sin\qty{60}{°} = \qty{43}{km/s}$.
:::

::: answer chk:spc-doppler
1. Vạch dời về phía bước sóng ngắn hơn, nên nguồn lại gần. $v_\mathrm{r} = \const[4]{c} \times (\qty{-0.12}{nm})/(\qty{500.00}{nm}) = \qty{-72}{km/s}$.
2. Ở $z = 0{,}5$, tốc độ gần bằng nửa tốc độ ánh sáng, không nhỏ so với $c$. Công thức chỉ giữ số hạng đầu theo $v/c$, và các số hạng nó bỏ đi không còn nhỏ nữa.
3. H$\beta$ dịch đi $0{,}01 \times \qty{486.14}{nm} = \qty{4.86}{nm}$, và H$\alpha$ dịch đi $\qty{6.56}{nm}$. Độ dịch tăng theo bước sóng; dịch chuyển đỏ như nhau cho cả hai.
4. Không dịch chút nào. Chỉ thành phần vận tốc dọc theo đường ngắm làm dịch các vạch, và ở đây nó bằng không.
5. Một chuyển động dọc theo đường đến Mặt Trời làm các vạch của cả hai mép dịch đi cùng một lượng. Hiệu của hai độ dịch không chứa nó.
:::

## Bài tập

::: answer exr:spc-earth-orbit
(a) Về phía ngôi sao ở D, ra xa nó ở B. (b) $\qty{0.0652}{nm}$, về phía lam ở D và về phía đỏ ở B. (c) $\qty{20.0}{km/s}$ ở A, $\qty{49.8}{km/s}$ ở B, $\qty{20.0}{km/s}$ ở C và $\qty{-9.8}{km/s}$ ở D.
:::

::: solution exr:spc-earth-orbit
(a) Ngôi sao ở xa, nên đường đến nó có cùng một hướng từ mọi chỗ trên quỹ đạo. Ở A và ở C, Trái Đất chuyển động vuông góc với đường đó. Ở D nó chuyển động dọc theo mũi tên, thẳng về phía ngôi sao, và ở B thẳng ra xa nó. (b) Theo @eq:spc-radial-velocity độ dịch là $\Delta\lambda = \lambda_0 v/c = \qty{656.28}{nm} \times \qty{29.8}{km/s}/\const[4]{c} = \qty{0.0652}{nm}$. (c) Vận tốc xuyên tâm đo được là tốc độ tăng của khoảng cách từ Trái Đất đến ngôi sao. Ở A và C Trái Đất không thêm gì, nên nó là $\qty{20.0}{km/s}$. Ở B Trái Đất đi ra xa ngôi sao và cộng thêm tốc độ của nó: $\qty{20.0}{km/s} + \qty{29.8}{km/s} = \qty{49.8}{km/s}$. Ở D nó trừ đi tốc độ đó: $\qty{20.0}{km/s} - \qty{29.8}{km/s} = \qty{-9.8}{km/s}$. Ở D ngôi sao thậm chí có vẻ lại gần. (d) Chuyển động của Trái Đất làm giá trị đo được thay đổi đến $\qty{29.8}{km/s}$ trong một năm, nhiều hơn vận tốc xuyên tâm của nhiều ngôi sao. Khi đã hiệu chỉnh về Mặt Trời, hai số đo lấy cách nhau nhiều tháng có thể so sánh được với nhau.
:::

::: answer exr:spc-resolving-speed
(a) $v = c/R$. (b) $\qty{3.0e2}{km/s}$ và $\qty{3.0}{km/s}$. (c) Khoảng $7{,}5 \times 10^4$.
:::

::: solution exr:spc-resolving-speed
(a) Theo @eq:spc-radial-velocity một độ dịch $\Delta\lambda = \lambda/R$ cần $v = c\,\Delta\lambda/\lambda = c/R$. Bước sóng bị triệt tiêu. (b) $\const[4]{c}/1000 = \qty{3.0e2}{km/s}$, và $\const[4]{c}/100\,000 = \qty{3.0}{km/s}$. (c) Hai vạch phải khác nhau ít nhất $\lambda/R$, nên $R \ge \qty{656.28}{nm}/\qty{0.0088}{nm} = 7{,}5 \times 10^4$. Trong thực tế các nhà thiên văn tìm tâm của một vạch đến một phần nhỏ độ rộng của nó, nên họ đo được những tốc độ nhỏ hơn $c/R$ nhiều.
:::

::: answer exr:spc-galaxy-lines
(a) $z = 0{,}01501$ từ K và $0{,}01500$ từ H. (b) $\qty{4.50e3}{km/s}$ từ mỗi vạch. (c) Khoảng $\qty{8}{km/s}$ cho mỗi vạch; hai vạch phù hợp nhau. (d) Ở $\qty{666.12}{nm}$.
:::

::: solution exr:spc-galaxy-lines
(a) Theo @eq:spc-redshift, $z = (\qty{399.27}{nm} - \qty{393.366}{nm})/\qty{393.366}{nm} = 0{,}01501$ với K, và $z = (\qty{402.80}{nm} - \qty{396.847}{nm})/\qty{396.847}{nm} = 0{,}01500$ với H. (b) $v_\mathrm{r} = c z$ cho $\qty{4499.6}{km/s}$ từ K và $\qty{4497.1}{km/s}$ từ H, cả hai đều là $\qty{4.50e3}{km/s}$. (c) Một số đọc lệch $\qty{0.01}{nm}$ làm tốc độ thay đổi $\const[4]{c} \times \qty{0.01}{nm}/\qty{393.4}{nm} = \qty{7.6}{km/s}$, và gần như vậy với H. Hai tốc độ khác nhau $\qty{2.5}{km/s}$, nhỏ hơn mức đó, nên chúng phù hợp nhau. (d) Với $z$ trung bình $= 0{,}01500$, H$\alpha$ ở $\qty{656.28}{nm} \times 1{,}01500 = \qty{666.12}{nm}$, trong vùng đỏ, cách chỗ của nó khi đứng yên $\qty{9.84}{nm}$.
:::

::: answer exr:spc-binary
(a) $P = \qty{4.0}{d}$, $\gamma = \qty{+12}{km/s}$, $K_\mathrm{A} = \qty{55}{km/s}$, $K_\mathrm{B} = \qty{110}{km/s}$. (b) Sao A, nặng gấp đôi sao B. (c) $a = \qty{0.0607}{au}$. (d) $M_\mathrm{A} = 1{,}24\,M_\odot$ và $M_\mathrm{B} = 0{,}62\,M_\odot$. (e) $\qty{0.361}{nm}$.
:::

::: solution exr:spc-binary
(a) Hai đường cong lặp lại sau mỗi $\qty{4.0}{d}$ và dao động quanh đường đứt nét ở $\qty{+12}{km/s}$. Sao A dao động từ khoảng $\qty{-43}{km/s}$ đến $\qty{+67}{km/s}$, nên $K_\mathrm{A} = \qty{55}{km/s}$; sao B từ khoảng $\qty{-98}{km/s}$ đến $\qty{+122}{km/s}$, nên $K_\mathrm{B} = \qty{110}{km/s}$. Đây là các giá trị của mô phỏng; số đọc từ hình sai khác trong vòng vài km/s. (b) Sao nặng hơn ở gần khối tâm hơn và chuyển động chậm hơn, nên $M_\mathrm{A}/M_\mathrm{B} = K_\mathrm{B}/K_\mathrm{A} = 2$. (c) Hai bán kính cộng lại bằng khoảng cách giữa hai sao: $a = (K_\mathrm{A} + K_\mathrm{B}) P/(2\pi) = \qty{165}{km/s} \times \qty{3.456e5}{s}/(2\pi) = \qty{9.076e6}{km} = \qty{0.06067}{au}$. (d) Với $P = 4{,}0/365{,}25 = \qty{0.010951}{yr}$, định luật của @ex:binary-masses cho $(M_\mathrm{A} + M_\mathrm{B})/M_\odot = 0{,}06067^3/0{,}010951^2 = 1{,}86$. Hai phần ba trong đó là A: $M_\mathrm{A} = 1{,}24\,M_\odot$ và $M_\mathrm{B} = 0{,}62\,M_\odot$. Nếu quỹ đạo nghiêng so với đường ngắm, các vận tốc xuyên tâm nhỏ hơn tốc độ thật, và khối lượng thật lớn hơn. (e) Khi đó hai vận tốc xuyên tâm khác nhau $K_\mathrm{A} + K_\mathrm{B} = \qty{165}{km/s}$, nên hai vạch cách nhau $\qty{656.28}{nm} \times \qty{165}{km/s}/\const[4]{c} = \qty{0.361}{nm}$.
:::

::: answer exr:spc-sun-synodic
(b) $\qty{0.139}{km/s}$. (d) $T_\mathrm{sid} = \qty{23.6}{d}$, ngắn hơn $\qty{1.6}{d}$.
:::

::: hint exr:spc-sun-synodic
(a) Các đường từ Trái Đất đến hai mép hợp với đường đến tâm các góc nhỏ $+R_\odot/d$ và $-R_\odot/d$. Tìm thành phần vận tốc của Trái Đất dọc theo mỗi đường. (c) Nhìn Mặt Trời và Trái Đất trong một hệ quy chiếu quay cùng với đường từ Mặt Trời đến Trái Đất.
:::

::: solution exr:spc-sun-synodic
(a) Vận tốc của Trái Đất vuông góc với đường đến tâm Mặt Trời. Đường đến một mép lệch khỏi nó một góc nhỏ $R_\odot/d$, nên thành phần của $v_\mathrm{E}$ dọc theo nó là $v_\mathrm{E} \sin(R_\odot/d) = v_\mathrm{E} R_\odot/d$. Trái Đất tiến về phía một mép và ra xa mép kia, điều này cộng thêm $\mp v_\mathrm{E} R_\odot/d$ vào vận tốc xuyên tâm của chúng. Nhìn từ phía bắc, cả quỹ đạo lẫn sự quay của Mặt Trời đều ngược chiều kim đồng hồ. Khi đó Trái Đất tiến về phía mép đang đi ra xa nó, nên cả hai mép có vẻ chậm hơn một lượng $v_\mathrm{E} R_\odot/d$. (b) Trái Đất đi được $2\pi d$ trong một năm, nên $v_\mathrm{E} = 2\pi d/(\qty{1}{yr})$ và $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr}) = 2\pi \times \qty{6.957e5}{km}/(\qty{3.156e7}{s}) = \qty{0.139}{km/s}$. (c) Hai mép cho tốc độ $v - 2\pi R_\odot/(\qty{1}{yr})$, trong đó $v = 2\pi R_\odot/T_\mathrm{sid}$ là tốc độ so với các sao. Chia $2\pi R_\odot$ cho tốc độ đó: $1/T_\mathrm{syn} = 1/T_\mathrm{sid} - 1/(\qty{1}{yr})$. Đó là chu kì trong hệ quy chiếu quay cùng Trái Đất, cũng là hệ thức giữa ngày mặt trời và ngày sao. (d) $1/T_\mathrm{sid} = 1/\qty{25.2}{d} + 1/\qty{365.25}{d}$ cho $T_\mathrm{sid} = \qty{23.6}{d}$.
:::
