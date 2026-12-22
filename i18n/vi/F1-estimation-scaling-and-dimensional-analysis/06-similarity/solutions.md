---
title: "Lời giải"
source: content/F1-estimation-scaling-and-dimensional-analysis/06-similarity/solutions.md
source_hash: "e2669d82"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:smy-ready
1. $\dim(\eta/\rho) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}/(\mathsf{M}\mathsf{L}^{-3}) = \mathsf{L}^{2}\mathsf{T}^{-1}$.
2. $\dim(v^{2}/(gL)) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}) = 1$.
3. $50^{1/2} = 7.07$, $50^{3/2} = 354$ và $8^{1/9} = 1.26$.
:::

::: answer chk:smy-similarity
1. Các diện tích có tỉ số $4^{2} = 16$ và các thể tích có tỉ số $4^{3} = 64$.
2. Theo @eq:smy-force-ratio với cùng một chất lưu, $F/F_\text{m} = (1/3)^{2} \times 10^{2} = 11.1$, nên $F = \qty{22.2}{N}$.
3. Cùng hình dạng chỉ là đồng dạng hình học. Các dòng chảy chỉ đồng dạng khi các nhóm của dòng chảy, như $\mathrm{Re}$, cũng có cùng giá trị.
:::

::: answer chk:smy-reynolds
1. $\mathrm{Re} = 0.02 \times 0.05/(7 \times 10^{-3}) = 0.14$. Nó nhỏ hơn 1, nên độ nhớt thắng.
2. $\mathrm{Re} = 5.0 \times 3.0 \times 10^{-4}/(1.503 \times 10^{-5}) = 99.8$. Giá trị này nằm giữa 49 và 190, nên sợi dây tạo ra một dãy xoáy.
3. Các độ dài và các tốc độ trong hai lực là thô. Tốc độ thay đổi trên một độ dài cỡ $L$, chứ không đúng bằng $L$, và các thừa số cỡ 1 bị bỏ qua.
:::

::: answer chk:smy-froude
1. $v = \sqrt{0.5 \times 9.80665 \times 0.50} = \qty{1.57}{m/s}$.
2. $v_\text{hull} = \sqrt{9.80665 \times 0.30/(2\pi)} = \qty{0.684}{m/s}$.
3. Một ống đầy nước không có mặt thoáng. Trọng lực chỉ cộng trọng lượng của nước vào áp suất và không thay đổi kiểu dòng chảy, nên $g$ không có trong danh sách.
:::

::: answer chk:smy-model-tests
1. $v_\text{m} = 8.0/\sqrt{16} = \qty{2.0}{m/s}$.
2. $C_\mathrm{R}$ chỉ phụ thuộc vào $\mathrm{Fr}$, và hai vật có cùng $\mathrm{Fr}$. $C_\mathrm{F}$ phụ thuộc vào $\mathrm{Re}$, và con tàu có $\mathrm{Re}$ lớn hơn 298 lần.
3. $C_\mathrm{F} = 0.075/(8 - 2)^{2} = 0.00208$.
:::

::: answer chk:smy-rowing
1. $(4/2)^{1/9} = 2^{1/9} = 1.080$.
2. Với cùng $n$, công suất của đội chèo tỉ lệ với $v^{3}$, nên tốc độ thay đổi theo thừa số $1.1^{1/3} = 1.032$.
3. Một thuyền lướt nhô lên khỏi mặt nước khi nó chạy nhanh hơn, nên diện tích ướt của nó phụ thuộc vào tốc độ chứ không chỉ vào khối lượng. Cả giả thiết về khối lượng và giả thiết về lực cản đều sai.
:::

## Bài tập

::: answer exr:smy-scale-ratios
Thời gian $\lambda^{1/2}$, lưu lượng $\lambda^{5/2}$, lực $\lambda^{3}$, công suất $\lambda^{7/2}$, tất cả đều nhỏ hơn trong mô hình.
:::

::: solution exr:smy-scale-ratios
Cùng $\mathrm{Fr}$ dưới cùng $g$ cho $v/v_\text{m} = \lambda^{1/2}$, theo @eq:smy-froude-speed. Một thời gian là một độ dài chia cho một tốc độ, nên $t/t_\text{m} = \lambda/\lambda^{1/2} = \lambda^{1/2}$. Một lưu lượng thể tích trên giây là một tốc độ nhân với một diện tích, nên $Q/Q_\text{m} = \lambda^{1/2}\lambda^{2} = \lambda^{5/2}$. Theo @eq:smy-force-ratio với cùng một chất lưu, $F/F_\text{m} = (\lambda^{1/2})^{2}\lambda^{2} = \lambda^{3}$. Một công suất là một lực nhân với một tốc độ, nên $P/P_\text{m} = \lambda^{3}\lambda^{1/2} = \lambda^{7/2}$. Lực tỉ lệ theo thể tích, như một trọng lượng, vì trọng lực quyết định dòng chảy.
:::

::: answer exr:smy-spillway
(a) $\qty{389}{m^3/s}$, 12 s và $\qty{7.0e5}{N}$.
:::

::: solution exr:smy-spillway
(a) Theo @exr:smy-scale-ratios, $Q = 0.050 \times 36^{5/2} = 0.050 \times 7776 = \qty{389}{m^3/s}$. Thời gian là $2.0 \times 36^{1/2} = \qty{12}{s}$. Lực là $15 \times 36^{3} = \qty{7.0e5}{N}$. (b) Lớp nước trên mặt tràn của một mô hình nhỏ thì mỏng và chậm. Khi đó $\mathrm{Re}$ trở nên nhỏ, độ nhớt làm lớp nước chậm lại, và sức căng bề mặt tạo ra gợn sóng và giọt. Mô hình khi đó có cùng $\mathrm{Fr}$ nhưng có các giá trị khác của $\mathrm{Re}$ và $\mathrm{We}$, và các giá trị này có ảnh hưởng.
:::

::: answer exr:smy-three-re
(a) 865, quán tính. (b) $1.13 \times 10^{6}$, quán tính. (c) $6.7 \times 10^{-3}$, độ nhớt.
:::

::: solution exr:smy-three-re
(a) $\mathrm{Re} = 6.5 \times 2.0 \times 10^{-3}/(1.503 \times 10^{-5}) = 865$. (b) $\mathrm{Re} = 10 \times 1.7/(1.503 \times 10^{-5}) = 1.13 \times 10^{6}$. (c) $\mathrm{Re} = 10^{-3} \times 8 \times 10^{-6}/(1.2 \times 10^{-6}) = 6.7 \times 10^{-3}$. Quán tính thắng với giọt mưa và người đi xe đạp, và độ nhớt thắng với hồng cầu.
:::

::: answer exr:smy-honey-swimmer
(a) $\qty{2.3e-7}{m/s}$. (b) Khoảng 50 ngày.
:::

::: solution exr:smy-honey-swimmer
(a) $v = \mathrm{Re}\,\nu/L = 6.0 \times 10^{-5} \times 7 \times 10^{-3}/1.8 = \qty{2.3e-7}{m/s}$. (b) $t = 1/(2.33 \times 10^{-7}) = \qty{4.3e6}{s}$, khoảng 50 ngày. (c) Người bơi trong mật ong sẽ có dòng chảy của vi khuẩn. Mỗi chuyển động sẽ dừng ngay khi người bơi dừng, và không thể lướt đi. Một vi khuẩn sống trong dòng chảy đó suốt thời gian.
:::

::: answer exr:smy-kayak
(a) 2,85 m/s, 5,54 hải lí trên giờ. (b) $\mathrm{Fr} = 0.490$, gấp 3,08 lần giá trị ở tốc độ thân tàu.
:::

::: solution exr:smy-kayak
(a) $v_\text{hull} = \sqrt{9.80665 \times 5.2/(2\pi)} = \qty{2.85}{m/s}$, tức là $2.85/0.5144 = 5.54$ hải lí trên giờ. (b) $\mathrm{Fr} = 5.0^{2}/(9.80665 \times 5.2) = 0.490$, bằng $0.490/0.159 = 3.08$ lần giá trị của @eq:smy-hull. (c) Ở tốc độ thân tàu, thuyền phải leo lên con sóng ở mũi của nó. Độ cao của con sóng đó phụ thuộc vào lượng nước mà thân thuyền đẩy sang hai bên. Một thân hẹp tạo ra sóng thấp, nên việc leo sóng tốn ít công suất, và phần lớn lực cản của nó là ma sát. Một thân rộng tạo ra sóng cao, và lực cản của nó tăng nhanh ở tốc độ thân tàu.
:::

::: answer exr:smy-ferry-drag
$F = \qty{4.40e5}{N}$ và $P = \qty{4.40}{MW}$. Cách chuyển theo $\rho\lambda^{3}$ cho $\qty{6.93e5}{N}$, lớn quá 1,57 lần.
:::

::: hint exr:smy-ferry-drag
Hãy làm theo @ex:smy-froude-method. Mô hình chuyển động với tốc độ $10/\sqrt{30} = \qty{1.826}{m/s}$, dài 4,0 m và có $S_\text{m} = \qty{3.33}{m^2}$. $\mathrm{Re}$ của nó là $7.27 \times 10^{6}$, và chiếc phà có $1.01 \times 10^{9}$. Hãy tìm $C_\mathrm{T}$ của mô hình, trừ đi $C_\mathrm{F}$ của nó, và cộng thêm $C_\mathrm{F}$ của chiếc phà.
:::

::: answer exr:smy-mars-walk
(a) 1,28 m/s. (b) Sao Hỏa có 0,38 gia tốc trọng trường của Trái Đất, hơi thấp hơn khoảng mà quy tắc đúng. Tốc độ đo được có lẽ cao hơn một chút.
:::

::: solution exr:smy-mars-walk
(a) $v = \sqrt{0.5 \times 3.71 \times 0.89} = \qty{1.28}{m/s}$. (b) $3.71/9.81 = 0.38$. Trên @fig:smy-walk-run, các chấm đi theo đường cong $\mathrm{Fr} = 0.5$ xuống đến 0,4 gia tốc trọng trường của Trái Đất và lên cao hơn nó khi trọng trường nhỏ hơn. Sao Hỏa nằm ở mép của khoảng đó, nên dự đoán sẽ đúng một cách thô, với tốc độ thật cao hơn một chút.
:::

::: answer exr:smy-rowing-sculls
(a) 5,118, 5,560 và 6,024 m/s. (b) 0,117. (c) 4,676, 5,034 và 5,478 m/s, và độ dốc 0,114. (d) Cả hai đều gần $\frac{1}{9} = 0.111$ và cao hơn các đường khớp của các thuyền mỗi người một mái chèo.
:::

::: solution exr:smy-rowing-sculls
(a) Các thời gian 390,74, 359,72 và 332,03 s cho $v = 2000/t$: 5,118, 5,560 và 6,024 m/s. (b) $\log_{10}(6.024/5.118)/\log_{10} 4 = 0.117$. (c) Các thời gian 427,71, 397,31 và 365,13 s cho 4,676, 5,034 và 5,478 m/s, và độ dốc $\log_{10}(5.478/4.676)/\log_{10} 4 = 0.114$. (d) Độ dốc của các thuyền chèo đôi cao hơn $\frac{1}{9}$ là 0,006 và 0,003. Các đường khớp của @fig:smy-rowing thấp hơn nó, ở 0,102 và 0,098. Thuyền tám chở một người lái, người này thêm khối lượng nhưng không thêm công suất, và điều này phá vỡ hai giả thiết đầu. Các thuyền chèo đôi không có người lái, và mỗi người chèo cầm hai mái chèo trong mọi thuyền của dãy.
:::

::: answer exr:smy-rowing-friction
(a) $v \propto n^{1/7}$. (b) $\frac{1}{7} = 0.143$ cao hơn đường khớp của nam 7,4 độ bất định chuẩn và cao hơn đường khớp của nữ 4,6. (c) Ra xa nó.
:::

::: hint exr:smy-rowing-friction
Với $L \propto n^{1/3}$, $\mathrm{Re} \propto vL$, nên $C_\mathrm{F} \propto v^{-1/5}n^{-1/15}$. Hãy thay điều này vào $P = C_\mathrm{F}\frac{1}{2}\rho v^{3} S$ với $S \propto n^{2/3}$ và $P \propto n$, rồi giải ra $v$. Với (c), hãy hỏi người lái làm thuyền tám nhanh hơn hay chậm hơn mô hình.
:::

::: answer exr:smy-case-height
(a) 0,22 m, 0,88 m và 1,98 m. (b) 2,98 m.
:::

::: solution exr:smy-case-height
(a) Giải @eq:smy-cases-speed ra $y$: $y = -\frac{v_\text{t}^{2}}{2g}\ln\left(1 - 0.99^{2}\right) = 3.92\,\frac{v_\text{t}^{2}}{2g}$. Với $v_\text{t} = 1.05$, 2,10 và 3,15 m/s, điều này cho 0,22 m, 0,88 m và 1,98 m (@fig:smy-exr-cases). (b) Chồng cốc phải rơi 1,98 m trước dải băng dính ở 1,00 m, nên nó bắt đầu ở $1.98 + 1.00 = \qty{2.98}{m}$.
:::

::: answer exr:smy-case-size
(a) Cả hai đều lớn hơn 4 lần. (b) Cùng $W/(\rho v_\text{t}^{2} D^{2})$ cho cùng $v_\text{t}$. (c) $C_\mathrm{D}$ phải không đổi trong khoảng $\mathrm{Re}$ của hai cỡ.
:::

::: solution exr:smy-case-size
(a) Giấy có một độ dày, nên khối lượng tăng theo diện tích giấy, $2^{2} = 4$ lần. Diện tích mặt trước cũng tăng 4 lần. (b) Nếu $f$ trong @eq:smy-cases-law là một hằng số, $v_\text{t}^{2} \propto W/D^{2}$. Cả $W$ và $D^{2}$ đều tăng 4 lần, nên $v_\text{t}$ giữ nguyên. (c) Cốc lớn có $\mathrm{Re}$ gấp đôi cốc nhỏ, khoảng $9 \times 10^{3}$ thay cho $4.7 \times 10^{3}$. Kết quả đúng nếu $C_\mathrm{D}$ như nhau ở hai giá trị đó. Độ dày của giấy không tỉ lệ theo $D$, nên các cốc không đồng dạng hoàn toàn, nhưng giấy mỏng ít ảnh hưởng đến lực cản.
:::
