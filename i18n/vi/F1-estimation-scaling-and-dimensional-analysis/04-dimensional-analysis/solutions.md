---
title: "Lời giải"
source: content/F1-estimation-scaling-and-dimensional-analysis/04-dimensional-analysis/solutions.md
source_hash: "5d36e5fd"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dan-ready
1. Một lực có $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}$, và một áp suất có $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$.
2. Phương trình thứ hai cho $x = 2y$, nên $3y = 1$. Khi đó $y = \frac{1}{3}$ và $x = \frac{2}{3}$.
3. Độ dốc là $\frac{3}{2}$, nên định luật là $y = k x^{3/2}$, với một hằng số $k$.
:::

::: answer chk:dan-pendulum
1. Độ dài lớn hơn 4 lần, nên chu kì dài hơn $\sqrt{4} = 2$ lần: 2,84 s.
2. $\sqrt{9.81/1.62} = 2.46$.
3. Không. Tỉ số $m/L$ có thứ nguyên $\mathsf{M}\mathsf{L}^{-1}$. Không có đại lượng nào khác trong danh sách mang $\mathsf{M}$, nên không có tích nào chứa $m$ là một thời gian.
:::

::: answer chk:dan-rayleigh
1. $t = C\sqrt{h/g}$. Khối lượng là đại lượng duy nhất có $\mathsf{M}$, nên nó bị loại ra.
2. Áp suất có thứ nguyên $\mathsf{M}$, còn tốc độ thì không. Một đại lượng thứ hai có $\mathsf{M}$, như khối lượng riêng, phải triệt tiêu nó.
3. Diện tích tỉ lệ với bình phương của đường kính, nên lực cản tăng lên 4 lần.
:::

::: answer chk:dan-orbits
1. $1.52^{3/2} = 1.87$ năm của Trái Đất.
2. Hành tinh. Với cùng một kích thước quỹ đạo, $T \propto 1/\sqrt{M}$, và Mặt Trời có khối lượng lớn hơn Sao Mộc.
3. Một vật rơi với một gia tốc không phụ thuộc vào khối lượng của chính nó, miễn là khối lượng của nó nhỏ so với khối lượng của vật ở tâm.
:::

::: answer chk:dan-waves
1. Tốc độ tăng lên $\sqrt{4} = 2$ lần.
2. Sóng dài hơn, nhanh hơn $\sqrt{4} = 2$ lần.
3. Trong $g$, $\lambda$ và $\rho$, chỉ $\rho$ có thứ nguyên $\mathsf{M}$. Không có đại lượng nào khác có thể triệt tiêu nó, nên số mũ của nó bằng không.
:::

::: answer chk:dan-limits
1. Không gì cả. Không có tích nào của $L$, $m$ và $\theta_0$ là một thời gian, và phương trình cho $\mathsf{T}$ thành $0 = 1$. Danh sách thiếu $g$.
2. Không. Tỉ số $r/L$ bằng 0,05 với một quả cầu và 0,25 với quả cầu kia, và $f(r/L)$ có thể khác nhau tại hai giá trị đó.
3. Hình cho khoảng 1,18 tại 90°, nên $C = 2\pi \times 1.18 = 7.4$.
:::

## Bài tập

::: answer exr:dan-spring
(a) $T = C\sqrt{m/k}$. (b) Chu kì tăng gấp đôi. (c) Số mũ của $g$ bằng 0.
:::

::: solution exr:dan-spring
(a) $\dim k = \mathsf{M}\mathsf{T}^{-2}$. Hãy thử $T = C m^{x} k^{y}$. Các phương trình là $x + y = 0$ cho $\mathsf{M}$ và $-2y = 1$ cho $\mathsf{T}$, nên $y = -\frac{1}{2}$ và $x = \frac{1}{2}$. (b) $\sqrt{4} = 2$. (c) Trong $m$, $k$ và $g$, chỉ $g$ mang $\mathsf{L}$. Phương trình cho $\mathsf{L}$ là $z = 0$ với số mũ $z$ của $g$. Trọng lực dời vị trí cân bằng của vật xuống dưới, nhưng nó không thay đổi chu kì.
:::

::: answer exr:dan-helium
(a) 780 m/s. (b) 1007 m/s. (c) 2,93.
:::

::: solution exr:dan-helium
(a) $\sqrt{101\,325/0.1664} = 780$ m/s. (b) $\sqrt{5/3} \times 780 = 1007$ m/s. (c) $1007/343.4 = 2.93$. Miệng và họng là các ống có kích thước cố định, và các nốt của chúng có tần số tăng theo tốc độ âm. Trong heli các nốt này cao hơn khoảng 3 lần. Dây thanh dao động với nhịp gần như cũ, nhưng giọng nói có âm sắc cao hơn.
:::

::: answer exr:dan-drop
(a) $\nu = C\sqrt{\gamma_\mathrm{s}/(\rho R^{3})}$. (b) 270 s⁻¹. (c) Tần số giảm đi, còn 0,354 lần.
:::

::: solution exr:dan-drop
(a) Hãy thử $\nu = C\gamma_\mathrm{s}^{x}\rho^{y}R^{z}$. Các phương trình là $x + y = 0$ cho $\mathsf{M}$, $-3y + z = 0$ cho $\mathsf{L}$ và $-2x = -1$ cho $\mathsf{T}$. Vậy $x = \frac{1}{2}$, $y = -\frac{1}{2}$ và $z = -\frac{3}{2}$. (b) $\sqrt{0.0728/(998 \times (10^{-3})^{3})} = 270$ s⁻¹. (c) $2^{-3/2} = 0.354$.
:::

::: answer exr:dan-drag-ratios
(a) Lực cản tăng 4 lần và công suất tăng 8 lần. (b) 1,78. (c) 829.
:::

::: solution exr:dan-drag-ratios
(a) $F \propto v^{2}$ cho $2^{2} = 4$, và $F v \propto v^{3}$ cho $2^{3} = 8$. (b) $(120/90)^{2} = 1.78$. (c) $F \propto \rho$ với cùng một tốc độ và cùng một diện tích, nên tỉ số là $998/1.204 = 829$.
:::

::: answer exr:dan-saturn
(a) $\qty{5.68e26}{kg}$. (b) Hai giá trị khớp nhau trong phạm vi 0,1 %. (c) Titan có khối lượng bằng $2.4 \times 10^{-4}$ khối lượng của Sao Thổ.
:::

::: solution exr:dan-saturn
(a) $T = 15.945421 \times 86\,400\ \mathrm{s} = \qty{1.3777e6}{s}$ và $a = \qty{1.22187e9}{m}$. Khi đó $M = 4\pi^{2} a^{3}/(G T^{2}) = \qty{5.68e26}{kg}$. (b) Tỉ số của hai khối lượng là 1,0009. (c) Định luật đúng cho một vệ tinh có khối lượng nhỏ, và Titan có khối lượng bằng $1.3455 \times 10^{23}/(5.68 \times 10^{26}) = 2.4 \times 10^{-4}$ khối lượng của Sao Thổ. Khối lượng của chính nó thay đổi đáp số khoảng chừng ấy phần.
:::

::: answer exr:dan-geostationary
(a) 42 300 km. (b) 35 900 km. (c) Các dữ kiện đã được làm tròn, và khối lượng của Mặt Trăng góp phần vào chu kì của chính nó.
:::

::: solution exr:dan-geostationary
(a) $T \propto a^{3/2}$ cho $a \propto T^{2/3}$. Vậy $a = 384\,000\ \mathrm{km} \times (0.99727/27.3)^{2/3} = 42\,276$ km, tức 42 300 km. (b) $42\,276 - 6378 = 35\,898$ km. (c) Đáp số lớn hơn 0,27 %. Chu kì và bán kính của Mặt Trăng được làm tròn đến ba chữ số. Mặt Trăng cũng có khối lượng bằng 1,2 % khối lượng của Trái Đất, và quỹ đạo của nó như thể vật ở tâm có tổng của hai khối lượng.
:::

::: answer exr:dan-tsunami
(a) $v = C\sqrt{gh}$. (b) 198 m/s, tức 713 km/h. (c) 14,0 h.
:::

::: solution exr:dan-tsunami
(a) Chỉ $\rho$ mang $\mathsf{M}$, nên số mũ của nó bằng không. Tốc độ duy nhất lập từ $g$ và $h$ là $\sqrt{gh}$. (b) $\sqrt{9.80665 \times 4000} = 198$ m/s, và $198 \times 3.6 = 713$ km/h. (c) $10^{7}\ \mathrm{m}/(198\ \mathrm{m/s}) = 50\,490$ s, tức 14,0 h.
:::

::: answer exr:dan-guitar
(a) $\nu = (C/L_\text{s})\sqrt{F/\mu}$. (b) 154 Hz. (c) Lực căng phải lớn hơn 4 lần.
:::

::: solution exr:dan-guitar
(a) Hãy thử $\nu = C L_\text{s}^{x} F^{y} \mu^{z}$. Các phương trình là $y + z = 0$ cho $\mathsf{M}$, $x + y - z = 0$ cho $\mathsf{L}$ và $-2y = -1$ cho $\mathsf{T}$. Vậy $y = \frac{1}{2}$, $z = -\frac{1}{2}$ và $x = -1$. (b) Tốc độ là 200 m/s theo @ex:dan-string, nên $\nu = 200/(2 \times 0.648) = 154$ Hz. (c) $\nu \propto \sqrt{F}$, nên tần số gấp đôi cần lực căng gấp $2^{2} = 4$ lần.
:::

::: answer exr:dan-spring-data
(a) 0,497. (b) Nó khớp với $\frac{1}{2}$ trong phạm vi độ bất định. (c) 19,9 N/m.
:::

::: solution exr:dan-spring-data
(a) $\log_{10}(0.983/0.313)/\log_{10}(0.50/0.05) = 0.497/1 = 0.497$. (b) Số mũ của $m$ trong @exr:dan-spring là $\frac{1}{2}$, và kết quả khớp khác nó ít hơn một phần mười độ bất định của nó. (c) Từ $T = 2\pi\sqrt{m/k}$, $k = 4\pi^{2} m/T^{2} = 4\pi^{2} \times 1/1.409^{2} = 19.9$ N/m.
:::

::: answer exr:dan-viscous-drag
(a) $x + w = 1$, $-3x + y + z - w = 1$ và $-y - w = -2$. (b) $x = 1 - w$, $y = 2 - w$ và $z = 2 - w$. (c) $F = \rho v^{2} D^{2}\, \phi(\rho v D/\eta)$.
:::

::: hint exr:dan-viscous-drag
Bốn số mũ và ba phương trình để lại một số mũ tự do. Hãy giải các phương trình để có $x$, $y$ và $z$ theo $w$. Sau đó gom các thừa số có số mũ $w$, và chứng tỏ rằng chúng tạo thành nhóm $\eta/(\rho v D)$. Một tổng của các số hạng như vậy với các $w$ và $C$ khác nhau vẫn là một định luật của danh sách.
:::
