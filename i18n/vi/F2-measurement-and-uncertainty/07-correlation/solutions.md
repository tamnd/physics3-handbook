---
title: Lời giải
source: content/F2-measurement-and-uncertainty/07-correlation/solutions.md
source_hash: "45d35fd8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:cov-ready
1. $\sqrt{0{,}3^2 + 0{,}4^2} = 0{,}5$ với cả hai.
2. $\sqrt{1^2 + 1^2} = 1{,}41$ phần trăm.
3. Giá trị trung bình là 4, và $s = \sqrt{(4 + 0 + 4)/2} = 2$.
4. $\begin{pmatrix} 1 & 2 \end{pmatrix} \begin{pmatrix} 6 \\ 19 \end{pmatrix} = 44$.
:::

::: answer chk:cov-shared-error
1. (a) và (c) có chung một nguyên nhân: hiệu chuẩn của cân, và thang chia của thước kẻ. (b) không có nguyên nhân chung nào, trừ khi một người bấm giờ cả hai bằng một tay.
2. Phần chung là $\qty{2000}{mm} \times 0{,}001 = \qty{2.0}{mm}$, và phần độc lập là 0,5 mm. Gộp lại chúng cho 2,06 mm.
3. Sai số của $z$: nó đi vào cả hai với dấu $-1$.
:::

::: answer chk:cov-covariance
1. $0{,}06/(0{,}2 \times 0{,}5) = 0{,}6$.
2. $2{,}000 \times 3{,}000 \times 0{,}001^2\ \mathrm{m^2} = \qty{6e-6}{m^2} = \qty{6}{mm^2}$.
3. Không: $r = 3/(1 \times 2) = 1{,}5$, vượt quá cận $\lvert r \rvert \le 1$.
:::

::: answer chk:cov-law
1. $\sqrt{1 + 1 + 1{,}6} = 1{,}90$ với tổng và $\sqrt{1 + 1 - 1{,}6} = 0{,}63$ với hiệu.
2. $2 \times 2 \times (-3)\, u(x_1, x_2) = -12\, u(x_1, x_2)$.
3. Một chiều dài 2,000 m: hệ số tỉ lệ đóng góp $\qty{2000}{mm} \times 0{,}0011547 = \qty{2.309}{mm}$ vào tổng, như vào một chiều dài 2 m.
:::

::: answer chk:cov-ratio
1. Hệ số đi vào $P = K^2 r_V^2/(K r_R)$ với lũy thừa $2 - 1 = 1$, nên nó cộng thêm 0,2 phần trăm.
2. Với $D/H$ các lũy thừa là $1$ và $-1$, nên số hạng chéo âm, và hiệp phương sai có ích.
3. Màn hình cộng một sai số độc lập vào mỗi số đọc, và sai số này không triệt tiêu.
:::

::: answer chk:cov-codata
1. $4 \times 10^{-10} \times \sqrt{2(1 - 0{,}98)} = 8 \times 10^{-11}$.
2. Trong $\alpha^2 m_\mathrm{e}$ các lũy thừa 2 và 1 cùng dấu, nên số hạng chéo có dấu của $r$, và một $r$ âm làm giảm độ bất định. Trong $m_\mathrm{p}/m_\mathrm{e}$ các lũy thừa trái dấu, nên một $r$ dương làm giảm độ bất định.
:::

::: answer chk:cov-lab
1. $0{,}28868$ phần trăm của 7,2555 g/cm³, tức 0,0209 g/cm³.
2. $D$ và $H$ đều nằm ở mẫu, nên $p_D p_H = 2$ dương, và độ lệch chung cho một hiệp phương sai dương.
3. Kim loại chiếm $7{,}2555/8{,}9$ của chồng xu, nên không khí chiếm 18,5 phần trăm của 19,508 mm, tức 3,6 mm: khoảng 0,36 mm cho mỗi đồng xu.
:::

## Sai số chung và hiệp phương sai

::: answer exr:cov-predict-check
(a) 0,627 mm so với 1,719 mm. (b) Hiệu chuẩn triệt tiêu, nên $u_\mathrm{r}$ gần 0; với màn hình hiện đến 0,1 g nó là 0,031 phần trăm. (c) Một hiệu hay một tỉ số được lợi; một tổng hay một tích bị thiệt.
:::

::: solution exr:cov-predict-check
(a) Theo @eq:cov-sum-difference, $\sqrt{1{,}41774^2 + 0{,}97125^2 - 2 \times 1{,}28} = \qty{0.627}{mm}$, so với $\sqrt{1{,}41774^2 + 0{,}97125^2} = \qty{1.719}{mm}$: tốt hơn 2,7 lần. (b) Hệ số hiệu chuẩn có lũy thừa $1 - 1 = 0$ trong tỉ số và triệt tiêu (@sec:cov-ratio). Chỉ còn lại màn hình, cho 0,031 phần trăm với 250,0 g và 100,0 g (@ex:cov-ratio). (c) Hiệu của hai chiều dài trên một thước dây được lợi; diện tích của một hình chữ nhật đọc bằng một thước dây bị thiệt (@exr:cov-rectangle).
:::

::: answer exr:cov-paired
(a) $s(q) = \qty{0.025495}{V}$, $s(w) = \qty{0.038471}{V}$, $s(q, w) = \qty{0.000975}{V^2}$, $r = 0{,}9941$. (b) 0,011402 V, 0,017205 V và $\qty{0.000195}{V^2}$. (c) $\qty{0.996}{V}$, với $u = \qty{0.0060}{V}$, hoặc 0,0206 V khi không có hiệp phương sai.
:::

::: solution exr:cov-paired
(a) Các giá trị trung bình là $\bar{q} = \qty{1.020}{V}$ và $\bar{w} = \qty{2.016}{V}$. @eq:rep-s cho $s(q)$ và $s(w)$. Tổng các tích của các độ lệch là $\qty{0.0039}{V^2}$, nên $s(q, w) = 0{,}0039/4 = \qty{0.000975}{V^2}$, và $r = 0{,}000975/(0{,}025495 \times 0{,}038471) = 0{,}9941$. (b) Chia mỗi đại lượng cho $\sqrt{5}$, và hiệp phương sai cho 5 (@eq:cov-s-means). (c) $\bar{w} - \bar{q} = \qty{0.996}{V}$. Theo @eq:cov-sum-difference, $u^2 = 0{,}011402^2 + 0{,}017205^2 - 2 \times 0{,}000195$, tức $3{,}6 \times 10^{-5}\ \mathrm{V^2}$, nên $u = \qty{0.0060}{V}$. Không có hiệp phương sai, $\sqrt{0{,}011402^2 + 0{,}017205^2} = \qty{0.0206}{V}$. (d) Các hiệu là 0,99; 1,01; 0,98; 1,01 và 0,99 V. $s$ của chúng là 0,013416 V, và $0{,}013416/\sqrt{5} = \qty{0.0060}{V}$, như trong (c).
:::

::: answer exr:cov-resistors
(a) $u(R_1) = \qty{0.10004}{\Omega}$, $u(R_2) = \qty{0.22002}{\Omega}$, $u(R_1, R_2) = \qty{0.022}{\Omega^2}$, $r = 0{,}9995$. (b) $\qty{0.3200}{\Omega}$, so với 0,2417 Ω. (c) 0,0032 phần trăm, so với 0,141 phần trăm.
:::

::: solution exr:cov-resistors
(a) Màn hình đóng góp $0{,}005/\sqrt{3} = \qty{0.0028868}{\Omega}$ vào mỗi số đọc. Hệ số đóng góp $\qty{0.100}{\Omega}$ vào $R_1$ và $\qty{0.220}{\Omega}$ vào $R_2$, nên $u(R_1) = \sqrt{0{,}1^2 + 0{,}0028868^2} = \qty{0.10004}{\Omega}$ và $u(R_2) = \qty{0.22002}{\Omega}$. Theo @eq:cov-shared, $u(R_1, R_2) = 100{,}00 \times 220{,}00 \times 0{,}001^2 = \qty{0.022}{\Omega^2}$, và $r = 0{,}022/(0{,}10004 \times 0{,}22002) = 0{,}9995$. (b) $\sqrt{0{,}10004^2 + 0{,}22002^2 + 2 \times 0{,}022} = \qty{0.3200}{\Omega}$, tức $0{,}1$ phần trăm của $\qty{320.00}{\Omega}$ đến bốn chữ số; không có hiệp phương sai, $\qty{0.2417}{\Omega}$. (c) Hệ số triệt tiêu, nên $u_\mathrm{r} = \sqrt{(0{,}0028868/100)^2 + (0{,}0028868/220)^2} = 0{,}0032$ phần trăm. Không có hiệp phương sai, $\sqrt{(0{,}10004/100)^2 + (0{,}22002/220)^2} = 0{,}141$ phần trăm.
:::

::: answer exr:cov-bounds
(b) $r = 1/2$. (c) Chỉ khi $r = 1$. (d) Gấp 10 lần.
:::

::: solution exr:cov-bounds
(a) Theo @eq:cov-sum-difference với $u(x_1, x_2) = r u^2$, $u^2(x_1 \pm x_2) = 2u^2 \pm 2ru^2 = 2u^2(1 \pm r)$. (b) $2(1 - r) = 1$ cho $r = 1/2$. (c) Giá trị trung bình có $u\sqrt{2(1 + r)}/2 = u\sqrt{(1 + r)/2}$, bằng $u$ chỉ khi $r = 1$. Một sai số chung không mất đi khi lấy trung bình. (d) $\sqrt{2}/\sqrt{2 \times 0{,}01} = 10$.
:::

::: answer exr:cov-not-a-matrix
(b) $-2{,}4$. (c) Không tập ước lượng nào có thể có những con số này: báo cáo sai.
:::

::: solution exr:cov-not-a-matrix
(a) Mỗi hệ số có độ lớn 0,9. (b) $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c} = 3 + 2[(1)(-1)(0{,}9) + (1)(1)(-0{,}9) + (-1)(1)(0{,}9)] = 3 - 5{,}4 = -2{,}4$. (c) Nó sẽ là phương sai của $x_1 - x_2 + x_3$, và một phương sai không thể âm. Vậy ma trận không nửa xác định dương và không phải là một ma trận độ bất định. (d) Nếu 1 đi cùng 2 và 2 đi cùng 3, thì 1 đi cùng 3. Các $r_{12}$ và $r_{23}$ dương mạnh buộc $r_{13}$ cũng phải dương.
:::

## Định luật với hiệp phương sai

::: answer exr:cov-rectangle
(a) 0,6708 mm, 0,5000 mm, $\qty{0.24}{mm^2}$, $r = 0{,}716$. (b) 2,173 mm, so với 1,673 mm. (c) $\qty{526.5}{mm^2}$, so với $\qty{402.5}{mm^2}$. (d) Nó có hại cho cả hai.
:::

::: solution exr:cov-rectangle
(a) $u(a) = \sqrt{0{,}6^2 + 0{,}3^2} = \qty{0.6708}{mm}$ và $u(b) = \sqrt{0{,}4^2 + 0{,}3^2} = \qty{0.5000}{mm}$. Theo @eq:cov-shared, $u(a, b) = 600 \times 400 \times 0{,}001^2\ \mathrm{mm^2} = \qty{0.24}{mm^2}$, và $r = 0{,}24/(0{,}6708 \times 0{,}5) = 0{,}716$. (b) Chu vi có $c = 2$ với cả hai: $2\sqrt{0{,}6708^2 + 0{,}5^2 + 2 \times 0{,}24} = \qty{2.173}{mm}$, so với $2\sqrt{0{,}6708^2 + 0{,}5^2} = \qty{1.673}{mm}$. (c) Diện tích có $c_a = b$ và $c_b = a$. Với $a$ và $b$ tính bằng mm, $u^2 = (400 \times 0{,}6708)^2 + (600 \times 0{,}5)^2 + 2 \times 400 \times 600 \times 0{,}24$, cho $\qty{526.5}{mm^2}$, tức 0,219 phần trăm của $\qty{0.24}{m^2}$. Không có hiệp phương sai, $\qty{402.5}{mm^2}$. (d) Cả hai đều là tổng hoặc tích với các hệ số dương, nên hiệp phương sai dương làm tăng độ bất định.
:::

::: answer exr:cov-tare
(a) $\qty{50.44}{g}$ và $\qty{34.87}{g}$, mỗi khối lượng có $u = \qty{0.0283}{g}$; $u(m_\mathrm{A}, m_\mathrm{B}) = \qty{0.0004}{g^2}$, $r = 0{,}5$. (b) 0,0283 g và 0,0490 g. (c) 0,0719 phần trăm, so với 0,0986 phần trăm.
:::

::: solution exr:cov-tare
(a) $m_\mathrm{A} = 135{,}64 - 85{,}20 = \qty{50.44}{g}$ và $m_\mathrm{B} = 120{,}07 - 85{,}20 = \qty{34.87}{g}$. Mỗi khối lượng có $u = 0{,}02\sqrt{2} = \qty{0.028284}{g}$. Chúng có chung $z$ với $a = b = -1$, nên @eq:cov-shared cho $u(m_\mathrm{A}, m_\mathrm{B}) = 0{,}02^2 = \qty{0.0004}{g^2}$, và $r = 0{,}0004/0{,}0008 = 0{,}5$. (b) $\sqrt{0{,}0008 + 0{,}0008 - 0{,}0008} = \qty{0.0283}{g}$ với hiệu, chính là hiệu của hai số đọc; $\sqrt{0{,}0008 + 0{,}0008 + 0{,}0008} = \qty{0.0490}{g}$ với tổng. (c) $m_\mathrm{A}/m_\mathrm{B} = 1{,}4465$. Theo @eq:cov-power, $u_\mathrm{r}^2 = (0{,}028284/50{,}44)^2 + (0{,}028284/34{,}87)^2 - 2 \times 0{,}0004/(50{,}44 \times 34{,}87)$, nên $u_\mathrm{r} = 0{,}0719$ phần trăm; không có số hạng cuối, 0,0986 phần trăm. (d) Trong hiệu, $z$ có các hệ số $-1$ và $+1$, cộng lại bằng không. Trong tỉ số, $\partial(m_\mathrm{A}/m_\mathrm{B})/\partial z = (m_\mathrm{A} - m_\mathrm{B})/m_\mathrm{B}^2$, khác không: một độ lệch không phải là một hệ số.
:::

::: answer exr:cov-three-lengths
(b) 1,058 mm, so với 0,707 mm. (c) 1,020 mm.
:::

::: solution exr:cov-three-lengths
(a) Đường chéo chứa $L_i^2 u^2(k) + 0{,}2^2$: 0,29; 0,13 và $\qty{0.08}{mm^2}$. Các ô ngoài đường chéo chứa $L_i L_j u^2(k)$: 0,15 với hai kệ đầu, 0,10 với kệ thứ nhất và thứ ba, và $\qty{0.06}{mm^2}$ với hai kệ cuối. (b) Với $\mathbf{c} = (1, 1, 1)$, @eq:cov-matrix-law cộng mọi ô: $0{,}50 + 2 \times 0{,}31 = \qty{1.12}{mm^2}$, nên $u = \qty{1.058}{mm}$. Không có các ô ngoài đường chéo, tổng là $\qty{0.707}{mm}$. (c) Một số đọc có $\sqrt{1{,}0^2 + 0{,}2^2} = \qty{1.020}{mm}$. Hệ số tỉ lệ đóng góp cùng 1,0 mm vào cả hai. Ba số đọc cộng ba sai số đọc, một số đọc cộng một.
:::

::: answer exr:cov-tree-heights
(a) $\qty{0.01068}{m^2}$, $r = 0{,}44$. (b) 0,133 m, so với 0,111 m. (c) Số không của phép đo độ nghiêng.
:::

::: solution exr:cov-tree-heights
(a) Số không có $u = 0{,}3^\circ/\sqrt{3} = 0{,}17321^\circ = \qty{0.0030230}{rad}$. Theo @eq:cov-shared với hai đầu vào chung, hiệp phương sai là $0{,}02^2 + 37{,}271 \times 30{,}190 \times 0{,}0030230^2 = 0{,}0004 + 0{,}010283 = \qty{0.010683}{m^2}$. Khi đó $r = 0{,}010683/(0{,}169 \times 0{,}143) = 0{,}44$. (b) Giá trị trung bình có $c = 1/2$ với mỗi chiều cao: $u = \tfrac12\sqrt{0{,}169^2 + 0{,}143^2 + 2 \times 0{,}010683} = \qty{0.133}{m}$. Không có hiệp phương sai, $\qty{0.111}{m}$. (c) Số không cho $\qty{0.010283}{m^2}$, 96 phần trăm của hiệp phương sai. Chương 8 quay lại giá trị trung bình của các kết quả tương quan.
:::

## Tỉ số, hằng số và bài thực hành

::: answer exr:cov-codata-ratio
(a) $4{,}01 \times 10^{-10}$, so với $5{,}95 \times 10^{-10}$ khi các khối lượng độc lập. (b) $1{,}25 \times 10^{-11}$, gấp ba lần giá trị công bố.
:::

::: solution exr:cov-codata-ratio
(a) Theo @eq:cov-power với các lũy thừa $1$ và $-1$, theo đơn vị $10^{-10}$: $\sqrt{5{,}075^2 + 3{,}109^2 - 2 \times 0{,}61281 \times 5{,}075 \times 3{,}109} = 4{,}01$. Giá trị này khớp với giá trị công bố 3,99 trong phạm vi làm tròn. (b) $\sqrt{2{,}991^2 + 3{,}109^2 - 2 \times 0{,}99991 \times 2{,}991 \times 3{,}109}$, với các độ bất định chưa làm tròn, là 0,125, nên $1{,}25 \times 10^{-11}$. (c) Trong (b) công thức trừ hai số gần 18,6 để còn lại khoảng 0,016. Năm chữ số của $r$ và hai chữ số của mỗi độ bất định không đủ để mang điều đó. Trong (a) kết quả không phải là một hiệu nhỏ, và sự làm tròn không quan trọng. Hãy dùng tỉ số đã công bố khi có (@sec:cov-codata).
:::

::: answer exr:cov-lab-result
(a) 0,0253 g/cm³, so với 0,0240 g/cm³. (b) 0,2007 phần trăm khi có nó và 0,1655 phần trăm khi không có nó, lớn hơn 21 phần trăm.
:::

::: solution exr:cov-lab-result
(a) Tổng là 0,12196 phần trăm bình phương khi có số hạng chéo và 0,10907 khi không có nó. Vậy $u_\mathrm{r}$ là 0,3492 và 0,3303 phần trăm, và $u_\mathrm{c}(\rho)$ là 0,0253 và 0,0240 g/cm³. (b) $\sqrt{0{,}00500 + 0{,}01384 + 0{,}00856 + 0{,}01289} = 0{,}2007$ phần trăm và $\sqrt{0{,}00500 + 0{,}01384 + 0{,}00856} = 0{,}1655$ phần trăm. Tỉ số là 1,213. (c) Số hạng chéo giữ nguyên trong khi tổng co lại, nên phần của nó tăng từ 11 lên 32 phần trăm của phương sai.
:::

::: answer exr:cov-lab-own
Các số đọc của riêng bạn. Hiệp phương sai của $D$ và $H$ sẽ cộng thêm vài phần trăm vào $u_\mathrm{c}(\rho)$, và khối lượng riêng của bạn sẽ thấp hơn hẳn khối lượng riêng của hợp kim.
:::

::: solution exr:cov-lab-own
(a) Cho các số đọc, các giá trị trung bình, $s$ và $u$ của mỗi giá trị trung bình, sai số của thước cặp như một số hạng chung, và các số hạng của $u_\mathrm{r}^2(\rho)$ như trong @sec:cov-coin-lab. (b) Đồng xu bằng đồng và niken có khối lượng riêng gần 8,9 g/cm³, bằng đồng thau gần 8,5 g/cm³, và bằng thép mạ đồng hoặc niken gần 7,8 g/cm³. Một đồng xu mạ là một hỗn hợp, và giá trị hợp kim của nó không chắc chắn. (c) Nếu vành nhô cao $t$ so với phần nền ở mỗi mặt, mỗi đồng xu thêm khoảng $2t$ không khí vào chồng xu, ít hơn ở những chỗ các hình nổi lồng vào nhau. So sánh $10 \times 2t$ với khoảng chênh $H(1 - \rho/\rho_\mathrm{alloy})$.
:::

::: hint exr:cov-var-derive
Trong (a), viết $\operatorname{Var}(Z) = \operatorname{E}[(Z - \operatorname{E}Z)^2]$ với $Z = aX + bY$ và khai triển bình phương. Trong (b), (a) cho $2 \pm 2r$, không thể âm. Trong (c), phương sai của $X/\sigma_X - Y/\sigma_Y$ bằng không.
:::

::: hint exr:cov-three-negative
Lấy $\mathbf{c} = (1, 1, 1)$, để $\mathbf{c}^\mathsf{T} \mathsf{V}\, \mathbf{c}$ là phương sai của tổng. Với $u = 1$ nó là $3 + 6r$. Với $N$ ước lượng, cùng cột đó cho $N + N(N - 1)r$.
:::
