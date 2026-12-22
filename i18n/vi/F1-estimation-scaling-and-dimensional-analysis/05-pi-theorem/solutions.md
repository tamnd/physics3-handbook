---
title: "Lời giải"
source: content/F1-estimation-scaling-and-dimensional-analysis/05-pi-theorem/solutions.md
source_hash: "88d3d2f2"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:bpi-ready
1. $\eta = F y/(A v)$, nên $\dim\eta = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}\,\mathsf{L}/(\mathsf{L}^{2}\,\mathsf{L}\mathsf{T}^{-1}) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-1}$.
2. Hàng thứ hai bằng 2 lần hàng thứ nhất, nên hạng bằng 1.
3. $\log(a^{2} b^{-3}) = 2\log a - 3\log b$.
:::

::: answer chk:bpi-groups
1. $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$, nên $\dim(G M T^{2}/a^{3}) = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}\,\mathsf{M}\,\mathsf{T}^{2}/\mathsf{L}^{3} = 1$.
2. Có, khi $\Pi_2$ khác không. Dạng thứ hai chia hai vế của dạng thứ nhất cho $\Pi_2^{2}$.
3. Một tích chứa khối lượng có thứ nguyên $\mathsf{M}$ mũ số mũ của khối lượng. Không đại lượng nào khác triệt tiêu được nó, nên số mũ phải bằng không.
:::

::: answer chk:bpi-matrix
1. Theo các hàng $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, các cột là $(1, 1, -2)$ cho $F$, $(-3, 1, 0)$ cho $\rho$, $(1, 0, -1)$ cho $v$ và $(2, 0, 0)$ cho $A$.
2. Các cột của $\rho$, $v$ và $A$ độc lập, nên hạng bằng 3.
3. $F\rho^{-1}v^{-2}A^{-1} = F/(\rho v^{2} A)$, hằng số $C$ của định luật lực cản.
:::

::: answer chk:bpi-theorem
1. $k = 7 - 3 = 4$.
2. $n = 5$, $r = 3$ và $k = 2$. Nhóm mới là $m/M$.
3. Cột của nó bằng không, nên đại lượng đó không có thứ nguyên. Véctơ có 1 ở vị trí của nó và 0 ở các chỗ khác nằm trong không gian rỗng, nên tự đại lượng đó là một nhóm, như $\theta_0$ và $\gamma$.
:::

::: answer chk:bpi-choosing
1. $T\sqrt{g/L}$ và $\theta_0$. Khối lượng là đại lượng duy nhất có $\mathsf{M}$, nên số mũ của nó bằng không trong cả hai nhóm.
2. $\eta^{2}/\rho$ có thứ nguyên $\mathsf{M}^{2}\mathsf{L}^{-2}\mathsf{T}^{-2}/(\mathsf{M}\mathsf{L}^{-3}) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2}$ của một lực, nên nhóm là $\rho F/\eta^{2}$. Số mũ của $D$ bằng không.
3. $n = 1$. $C_\mathrm{D}\mathrm{Re}$ bằng một số nhân với $F/(\eta v D)$, nhóm của giới hạn chậm.
:::

::: answer chk:bpi-drag
1. $\mathrm{Re} = 1.204 \times 3.0 \times 10^{-3} \times 10^{-5}/(1.81 \times 10^{-5}) = 2.0 \times 10^{-3}$. Nó nhỏ hơn 1 rất nhiều, nên định luật Stokes đúng.
2. $F = 3\pi\eta D v$, nên lực cản tăng gấp đôi.
3. Cùng một $\mathrm{Re}$ trong cùng một chất lưu cần cùng một tích $vD$. Quả cầu lớn hơn chuyển động với tốc độ bằng một nửa tốc độ của quả cầu nhỏ hơn.
:::

::: answer chk:bpi-trinity
1. $8^{1/5} = 1.52$.
2. $32^{2/5} = 4$.
3. Mặt đầu sóng là một sóng xung kích mạnh. Áp suất phía sau nó lớn hơn áp suất của không khí phía trước rất nhiều, nên áp suất của không khí không thay đổi chuyển động.
:::

## Bài tập

::: answer exr:bpi-spring-matrix
(b) $r = 3$ và $k = 2$. (c) $T\sqrt{k_\text{s}/m}$ và $m g/(k_\text{s} A)$.
:::

::: solution exr:bpi-spring-matrix
(a) $\dim k_\text{s} = \mathsf{M}\mathsf{T}^{-2}$. Theo các hàng $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, các cột của $T$, $m$, $k_\text{s}$, $g$, $A$ là $(0, 0, 1)$, $(0, 1, 0)$, $(0, 1, -2)$, $(1, 0, -2)$ và $(1, 0, 0)$. (b) Các cột của $T$, $m$ và $A$ độc lập, nên $r = 3$ và $k = 5 - 3 = 2$. (c) Với $m$, $k_\text{s}$ và $A$ là các đại lượng lặp lại, $T$ cho $T\sqrt{k_\text{s}/m}$, và $g$ cho $m g/(k_\text{s} A)$. Định luật là $T\sqrt{k_\text{s}/m} = f\bigl(mg/(k_\text{s}A)\bigr)$. Với một lò xo tuân theo định luật Hooke, lí thuyết đầy đủ cho $f = 2\pi$: trọng lực dời vị trí cân bằng xuống dưới nhưng không thay đổi chu kì.
:::

::: answer exr:bpi-star
(a) $n = 4$, $r = 3$, $k = 1$. (b) $T = C/\sqrt{G\rho}$, không có $R$. (c) 3260 s, tức 54 phút.
:::

::: solution exr:bpi-star
(a) $\dim G = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2}$. Các cột của $T$, $R$ và $\rho$ độc lập, nên $r = 3$ và $k = 1$. (b) $G\rho$ có thứ nguyên $\mathsf{T}^{-2}$, nên nhóm là $T\sqrt{G\rho}$, và nó là một hằng số: $T = C/\sqrt{G\rho}$. Bán kính không có trong nhóm nào, nên một ngôi sao lớn và một ngôi sao nhỏ có cùng khối lượng riêng thì có cùng chu kì. (c) Với $G = \const{G}$, $1/\sqrt{G \times 1410} = \qty{3260}{s}$.
:::

::: answer exr:bpi-spring-stretch
(b) $r = 2$ và $k = 2$. (c) $x/\ell$ và $F/(k_\text{s}\ell)$, với $x/\ell = F/(k_\text{s}\ell)$.
:::

::: solution exr:bpi-spring-stretch
(a) Theo các hàng $\mathsf{L}$, $\mathsf{M}$, $\mathsf{T}$, các cột của $x$, $F$, $k_\text{s}$, $\ell$ là $(1, 0, 0)$, $(1, 1, -2)$, $(0, 1, -2)$ và $(1, 0, 0)$. (b) Hàng của $\mathsf{T}$ bằng $-2$ lần hàng của $\mathsf{M}$, vì $\mathsf{M}$ và $\mathsf{T}$ chỉ xuất hiện dưới dạng $\mathsf{M}\mathsf{T}^{-2}$. Các hàng của $\mathsf{L}$ và $\mathsf{M}$ độc lập, nên $r = 2$ và $k = 4 - 2 = 2$. (c) Các nhóm $x/\ell$ và $F/(k_\text{s}\ell)$ cho định luật $x/\ell = f\bigl(F/(k_\text{s}\ell)\bigr)$. Định luật Hooke là trường hợp $f(u) = u$.
:::

::: answer exr:bpi-new-quantity
(a) $n$ tăng thêm 1 và $r$ không đổi. (b) Cả $n$ và $r$ đều tăng thêm 1. (c) Hai nhóm, $T\sqrt{g/L}$ và $\theta_0$, và $\Theta$ không có trong nhóm nào.
:::

::: hint exr:bpi-new-quantity
Hãy dùng $k = n - r$. Một cột là tổ hợp của các cột cũ không thay đổi hạng. Một cột có một thứ nguyên cơ bản mới thêm một hàng trong đó chỉ có cột này khác không, nên hạng tăng thêm 1. Trong (c), ma trận có thêm một hàng cho nhiệt độ.
:::

::: answer exr:bpi-pipe-flow
(a) $k = 2$: $Q\eta/\bigl((p_1 - p_2)D^{3}\bigr)$ và $l/D$. (c) $Q = \qty{3.92e-7}{m^3/s}$, khoảng 24 mL mỗi phút, với tốc độ trung bình 0,125 m/s.
:::

::: solution exr:bpi-pipe-flow
(a) $\dim(p_1 - p_2) = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$ và $\dim Q = \mathsf{L}^{3}\mathsf{T}^{-1}$. Các cột của $p_1 - p_2$, $D$ và $\eta$ độc lập, nên $r = 3$ và $k = 2$. Với ba đại lượng này là các đại lượng lặp lại, $Q$ cho $Q\eta/\bigl((p_1 - p_2)D^{3}\bigr)$ và $l$ cho $l/D$. (b) Danh sách $Q$, $(p_1 - p_2)/l$, $D$, $\eta$ có $\dim\bigl((p_1 - p_2)/l\bigr) = \mathsf{M}\mathsf{L}^{-2}\mathsf{T}^{-2}$ và hạng 3, nên nó có một nhóm, $Q\eta l/\bigl((p_1 - p_2)D^{4}\bigr)$, và nhóm đó là một hằng số. (c) $Q = (\pi/128) \times 1000 \times (0.0020)^{4}/(1.002 \times 10^{-3}) = \qty{3.92e-7}{m^3/s}$. Diện tích là $\qty{3.14e-6}{m^2}$, nên tốc độ trung bình là 0,125 m/s. Khi đó $\mathrm{Re} = 249$, và dòng chảy chậm và êm, như định luật cần.
:::

::: answer exr:bpi-stokes
(a) $\qty{1.39e-3}{m/s}$. (b) $\mathrm{Re} = 3.9 \times 10^{-4}$, nên định luật đúng. (c) 72 s.
:::

::: solution exr:bpi-stokes
(a) $3\pi\eta D v = (\rho_\text{b} - \rho) g \pi D^{3}/6$ cho $v = D^{2}(\rho_\text{b} - \rho) g/(18\eta) = (0.0020)^{2} \times 6400 \times g/(18 \times 10) = \qty{1.39e-3}{m/s}$, với $g = \const{g_n}$. (b) $\mathrm{Re} = 1400 \times 1.39 \times 10^{-3} \times 0.0020/10 = 3.9 \times 10^{-4}$, nhỏ hơn 1 rất nhiều. (c) $0.10/(1.39 \times 10^{-3}) = 72$ s. Cùng phương trình đó giải theo $\eta$ cho độ nhớt từ thời gian rơi đo được: $\eta = D^{2}(\rho_\text{b} - \rho) g t/(18 \times \qty{0.10}{m})$.
:::

::: answer exr:bpi-sand
$\mathrm{Re} = 5.3$ và $v = \qty{0.027}{m/s}$. Định luật Stokes cho 0,036 m/s, nhanh quá 34 %.
:::

::: hint exr:bpi-sand
Trọng lượng trừ lực đẩy là $F = (2650 - 998) \times g \times \pi (2.0 \times 10^{-4})^{3}/6 = \qty{6.79e-8}{N}$, với $g = \const{g_n}$. Với @eq:bpi-cd, $C_\mathrm{D}\mathrm{Re}^{2} = (8/\pi)\rho F/\eta^{2} = 172$, và nhóm này không chứa tốc độ. Hãy thử các giá trị của $\mathrm{Re}$ trên đường cong cho đến khi $C_\mathrm{D}\mathrm{Re}^{2} = 172$. Khi đó $v = \mathrm{Re}\,\eta/(\rho D)$.
:::

::: answer exr:bpi-ship
(a) $P/(\rho v^{3} L^{2}) = f\bigl(v^{2}/(gL)\bigr)$. (b) $v_\text{m} = v/5 = \qty{2.0}{m/s}$. (c) $1/78\,125 = 1.28 \times 10^{-5}$. (d) Không.
:::

::: solution exr:bpi-ship
(a) Các cột của $\rho$, $v$ và $L$ độc lập, nên $k = 5 - 3 = 2$. Với chúng là các đại lượng lặp lại, $P$ cho $P/(\rho v^{3} L^{2})$ và $g$ cho $gL/v^{2}$, nghịch đảo của $v^{2}/(gL)$. (b) Sóng có cùng hình dạng khi $v^{2}/(gL)$ như nhau, nên $v_\text{m} = v\sqrt{L_\text{m}/L} = v/5$. (c) Hai nhóm như nhau cho con tàu và mô hình, nên $P \propto \rho v^{3} L^{2}$ trong cùng một loại nước. Tỉ số là $(1/5)^{3} \times (1/25)^{2} = 1/78\,125$. (d) $\mathrm{Re}$ của mô hình bằng $(1/5) \times (1/25) = 1/125$ của con tàu trong cùng một loại nước. Hai nhóm không thể cùng khớp một lúc, và Chương 6 cho thấy các phép thử tàu xử lí điều này thế nào.
:::

::: answer exr:bpi-trinity-density
(a) 17,2 kt. (b) 1,025, tức lớn quá 2,5 %.
:::

::: solution exr:bpi-trinity-density
(a) $E$ tỉ lệ với $\rho_0$, nên $19.5 \times 1.06/1.2 = 17.2$ kt. (b) $E$ tỉ lệ với $R^{5}$, nên hệ số là $(1.2/1.06)^{1/5} = 1.025$.
:::

::: answer exr:bpi-trinity-time
(a) 21,1 kt. (b) 226 m. (c) Điểm đó nằm ngoài khoảng của dữ liệu, và sóng xung kích ở đó yếu hơn.
:::

::: solution exr:bpi-trinity-time
(a) $E = 1.2 \times 48.7^{5}/(1.93 \times 10^{-3})^{2} = \qty{8.82e13}{J}$, tức 21,1 kt. (b) Với cùng một năng lượng $R \propto t^{2/5}$, nên $R = 130 \times (100/25)^{2/5} = \qty{226}{m}$. (c) Đường khớp chỉ kiểm tra định luật từ 0,24 ms đến 62 ms. Sau 62 ms, áp suất phía sau mặt đầu sóng tiến gần hơn đến áp suất của không khí, nên điều kiện sóng xung kích mạnh kém đúng hơn, và các điểm muộn đã nằm dưới đường thẳng.
:::

::: answer exr:bpi-supernova
(a) 4,6 pc. (b) 2,51. (c) Sự giải phóng tại một điểm.
:::

::: solution exr:bpi-supernova
(a) $t = 1000 \times 3.156 \times 10^{7} = \qty{3.156e10}{s}$, và $R = (10^{44} \times t^{2}/1.67 \times 10^{-21})^{1/5} = \qty{1.43e17}{m}$, tức 4,6 pc. (b) $10^{2/5} = 2.51$, nên bán kính là 11,6 pc ở 10 000 năm. (c) Khối lượng của khí từ ngôi sao không có trong danh sách. Định luật cần năng lượng đến từ một điểm không có khối lượng riêng của nó, nên nó chỉ đúng sau khi sóng xung kích đã quét được nhiều khí hơn rất nhiều so với khí ngôi sao bắn ra.
:::

::: answer exr:bpi-tin-data
(a) $\frac{1}{2}$. (b) 0,505. (c) Chúng khớp nhau trong phạm vi một độ bất định chuẩn. (d) 902, 920, 906, 919 và 909: như nhau trong phạm vi 2 %.
:::

::: solution exr:bpi-tin-data
(a) Với $h_2 = 0$, @eq:bpi-drain cho $t \propto \sqrt{H}$ với cùng một $d$ và cùng một $D$. (b) $\log(129.8/57.6)/\log(0.20/0.04) = 0.505$. (c) $0.505 - 0.500 = 0.005$, nhỏ hơn độ bất định 0,007. (d) Với $H = 0.04$ m, $57.6 \times \sqrt{g/0.04} = 902$ với $g = \const{g_n}$, và các điểm khác cho 920, 906, 919 và 909. Nhóm này không đổi, như định luật nói cho một hộp thiếc. @eq:bpi-drain cho hằng số $(D/d)^{2}\sqrt{2}/c$, nên $c$ gần 0,62.
:::
