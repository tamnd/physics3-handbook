---
title: "Lời giải"
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/solutions.md
source_hash: "96b7195d"
translator: agent:f1
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:dim-ready
1. $x^{6} y^{-3}/(x y^{2}) = x^{5} y^{-5}$.
2. $1000/3600 = 0.278$ m/s.
3. $(0.03\ \mathrm{m})^{2} = 9 \times 10^{-4}$ m².
:::

::: answer chk:dim-si
1. Hằng số Planck $h$ cố định kilôgam. Đơn vị của nó là kg m² s⁻¹, nên giây và mét phải được cố định trước.
2. 1 J = 1 kg m² s⁻² và 1 Pa = 1 N/m² = 1 kg m⁻¹ s⁻².
3. 1 kWh = 1000 W × 3600 s = $3.6 \times 10^{6}$ J.
:::

::: answer chk:dim-dimensions
1. $\mathsf{M} \times \mathsf{L}\mathsf{T}^{-1} = \mathsf{M}\mathsf{L}\mathsf{T}^{-1}$.
2. $\mathsf{M}\mathsf{L}\mathsf{T}^{-2}/\mathsf{L}^{2} = \mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$.
3. Công suất, $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$.
:::

::: answer chk:dim-homogeneity
1. Có. $\dim(vt) = \mathsf{L}\mathsf{T}^{-1} \times \mathsf{T} = \mathsf{L}$ và $\dim(at^{2}) = \mathsf{L}\mathsf{T}^{-2} \times \mathsf{T}^{2} = \mathsf{L}$. Phương trình qua được phép kiểm tra, nhưng phương trình đúng có $\frac{1}{2}at^{2}$.
2. $\dim(mc^{2}) = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$, thứ nguyên của một năng lượng, nên phương trình đồng nhất.
3. $t/\tau$ và $v/c$, vì chúng không thứ nguyên. Bản thân $t$ là một thời gian.
:::

::: answer chk:dim-dimensionless
1. $1.0 \times 10^{-3}/2.000 = 5.0 \times 10^{-4}$.
2. $5.0/4.0 = 1.25$ rad, tức $1.25 \times 180/\pi = 71.6°$.
3. Không: con số của $c$ thay đổi theo đơn vị độ dài và thời gian. Có: $\alpha$ không thứ nguyên, nên con số của nó như nhau trong mọi đơn vị.
:::

## Bài tập

::: answer exr:dim-convert
(a) 62,14 mph. (b) 14,70 lbf/in². (c) 1,000 g/cm³.
:::

::: solution exr:dim-convert
(a) $100\ \mathrm{km/h} \times (1000\ \mathrm{m}/1\ \mathrm{km}) \times (1\ \mathrm{mile}/1609.344\ \mathrm{m}) = 62.14$ mph. Giờ giữ nguyên chỗ. (b) $101\,325\ \mathrm{N/m^{2}} \times (0.0254\ \mathrm{m}/1\ \mathrm{in})^{2} \times (1\ \mathrm{lbf}/4.448\ \mathrm{N}) = 14.70$ lbf/in². Phân số của inch được bình phương, vì mét được bình phương. (c) $1000\ \mathrm{kg/m^{3}} \times (1000\ \mathrm{g}/1\ \mathrm{kg}) \times (1\ \mathrm{m}/100\ \mathrm{cm})^{3} = 1.000$ g/cm³.
:::

::: answer exr:dim-cs-metre
(a) $\mathsf{L}\mathsf{T}^{-1}/\mathsf{T}^{-1} = \mathsf{L}$. (b) 3,261 cm. (c) 30,66 bước sóng.
:::

::: solution exr:dim-cs-metre
(a) Một tốc độ chia cho một tần số là $\mathsf{L}\mathsf{T}^{-1} \times \mathsf{T} = \mathsf{L}$. (b) $299\,792\,458/9\,192\,631\,770 = 0.03261$ m, tức 3,261 cm, trong dải vi sóng. (c) $9\,192\,631\,770/299\,792\,458 = 30.66$. Mét không phải là một số nguyên lần các bước sóng này, vì mét đã được cố định từ rất lâu trước định nghĩa bằng xêsi, và SI năm 2019 giữ nguyên độ lớn của nó.
:::

::: answer exr:dim-impulse
(a) 44,5 N s. (b) 4,448. (c) Đơn vị.
:::

::: solution exr:dim-impulse
(a) $10.0\ \mathrm{lbf\,s} \times (4.448\ \mathrm{N}/1\ \mathrm{lbf}) = 44.5$ N s. (b) Chương trình thứ hai dùng 10,0 N s thay cho 44,5 N s, nhỏ đi 4,448 lần. (c) Nó nên ghi đơn vị kèm theo mỗi con số, ví dụ `10.0 lbf s`. Khi đó chương trình thứ hai có thể đổi con số, hoặc dừng lại khi đơn vị không phải là đơn vị nó chờ.
:::

::: answer exr:dim-columns
(a) A: $\mathsf{M}\mathsf{L}^{-3}$. B: $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-1}$. C: $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$. D: $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. (b) A là khối lượng riêng, B là mômen động lượng, C là áp suất, D là động lượng. (c) B.
:::

::: solution exr:dim-columns
(a) Đọc các số mũ của $\mathsf{L}$, $\mathsf{M}$ và $\mathsf{T}$ từ các thanh: A là $(-3, 1, 0)$, B là $(2, 1, -1)$, C là $(-1, 1, -2)$ và D là $(1, 1, -1)$. (b) Khối lượng riêng là khối lượng trên thể tích, $\mathsf{M}\mathsf{L}^{-3}$, nên đó là A. Áp suất là lực trên diện tích, $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$, nên đó là C. Động lượng $mv$ là $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$, nên đó là D, và $mvr$ thêm một độ dài, $(2, 1, -1)$, nên đó là B. (c) Một năng lượng, $(2, 1, -2)$, nhân với một thời gian, $(0, 0, 1)$, cho $(2, 1, -1)$, cột B. Hằng số Planck có thứ nguyên của một mômen động lượng.
:::

::: answer exr:dim-rc-time
(a) $\dim V = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$, $\dim R = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$, $\dim C = \mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$. (b) $\dim(RC) = \mathsf{T}$. (c) 1,0 s.
:::

::: solution exr:dim-rc-time
(a) Công suất là năng lượng trên thời gian, $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$, và $V = P/I$, nên $\dim V = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}$. Khi đó $R = V/I$ cho $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-2}$. Điện tích có $\dim Q = \mathsf{I}\mathsf{T}$, và $C = Q/V$ cho $\mathsf{I}\mathsf{T}/(\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}\mathsf{I}^{-1}) = \mathsf{M}^{-1}\mathsf{L}^{-2}\mathsf{T}^{4}\mathsf{I}^{2}$. (b) Trong tích, các số mũ của $\mathsf{M}$, $\mathsf{L}$ và $\mathsf{I}$ cộng lại bằng 0, và các số mũ của $\mathsf{T}$ cộng lại bằng $-3 + 4 = 1$. Vậy $RC$ là một thời gian, và một ôm nhân với một fara là một giây. (c) $10 \times 10^{3}\ \Omega \times 100 \times 10^{-6}\ \mathrm{F} = 1.0$ s.
:::

::: answer exr:dim-kepler
(a) $\mathsf{T}^{2}\mathsf{L}^{-3}$, theo s²/m³. (b) $k = 2.975 \times 10^{-19}$ s²/m³. (c) 1,000 năm²/AU³.
:::

::: solution exr:dim-kepler
(a) $k = T^{2}/a^{3}$, nên $\dim k = \mathsf{T}^{2}\mathsf{L}^{-3}$, và đơn vị của nó là s²/m³. (b) $\dim(G M_\odot) = \mathsf{M}^{-1}\mathsf{L}^{3}\mathsf{T}^{-2} \times \mathsf{M} = \mathsf{L}^{3}\mathsf{T}^{-2}$, và $4\pi^{2}$ là một số thuần túy, nên $\dim k = \mathsf{T}^{2}\mathsf{L}^{-3}$, như ở (a). Giá trị là $k = 4\pi^{2}/(1.327 \times 10^{20}) = 2.975 \times 10^{-19}$ s²/m³. (c) Nhân với $(1.496 \times 10^{11}\ \mathrm{m}/1\ \mathrm{AU})^{3}$ và với $(1\ \mathrm{yr}/3.156 \times 10^{7}\ \mathrm{s})^{2}$: $k = 1.000$ năm²/AU³. Trái Đất có $T = 1$ năm và $a = 1$ AU, nên định luật cho Trái Đất là $1 = k \times 1$. Các đơn vị của Trái Đất làm hằng số bằng 1.
:::

::: answer exr:dim-find-error
(a) Sai. (b) Đúng. (c) Đúng. (d) Sai.
:::

::: solution exr:dim-find-error
(a) $\dim(\frac{1}{2} m v) = \mathsf{M}\mathsf{L}\mathsf{T}^{-1}$, một động lượng, còn một năng lượng là $\mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-2}$. Công thức sai: nó phải có $v^{2}$. (b) $\dim(v^{2}/g) = \mathsf{L}^{2}\mathsf{T}^{-2}/(\mathsf{L}\mathsf{T}^{-2}) = \mathsf{L}$, một độ cao. (c) $\dim(Fv) = \mathsf{M}\mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}\mathsf{T}^{-1} = \mathsf{M}\mathsf{L}^{2}\mathsf{T}^{-3}$, một công suất. (d) $\dim(\rho g h^{2}) = \mathsf{M}\mathsf{L}^{-3} \times \mathsf{L}\mathsf{T}^{-2} \times \mathsf{L}^{2} = \mathsf{M}\mathsf{T}^{-2}$, còn một áp suất là $\mathsf{M}\mathsf{L}^{-1}\mathsf{T}^{-2}$. Công thức sai: nó phải có $h$ thay cho $h^{2}$.
:::

::: answer exr:dim-sin-degrees
(a) Khoảng 0,02 ở 30° và 0,18 ở 60°. (b) 0,51 % ở 10° và 4,7 % ở 30°. (c) Khoảng 14°.
:::

::: solution exr:dim-sin-degrees
(a) Ở 30° đường thẳng ở 0,524 và đường cong ở 0,500, cách nhau 0,024. Ở 60° đường thẳng ở 1,047 và đường cong ở 0,866, cách nhau 0,181. (b) Ở 10°, $\theta = 0.17453$ rad và $\sin\theta = 0.17365$, nên $\theta$ lớn hơn $\sin\theta$ 0,51 %. Ở 30°, $\theta = 0.5236$ rad và $\sin\theta = 0.5000$, sai số 4,7 %. (c) Sai số gần bằng $\theta^{2}/6$, bằng 1 % khi $\theta = \sqrt{0.06} = 0.245$ rad. Một lời giải số cho 0,244 rad, tức 14,0°.
:::

::: answer exr:dim-kmh-rule
(a) $d = (0.1894\ \mathrm{m\,h/km})\, v + (0.005884\ \mathrm{m\,h^{2}/km^{2}})\, v^{2}$. (b) 52,8 m, so với 53 m trong bảng.
:::

::: solution exr:dim-kmh-rule
(a) Một km/h là $1000/3600 = 0.2778$ m/s. Hằng số thứ nhất là $0.6818\ \mathrm{s} \times 0.2778\ \mathrm{m/s}$ cho mỗi km/h $= 0.1894$ m cho mỗi km/h. Hằng số thứ hai là $(0.2778\ \mathrm{m/s})^{2}/(13.11\ \mathrm{m/s^{2}}) = 0.005884$ m cho mỗi (km/h)². (b) Ở 80 km/h quy tắc cho $0.1894 \times 80 + 0.005884 \times 80^{2} = 15.15 + 37.66 = 52.81$ m. Hàng 50 mph có 53 m. 50 mph là 80,47 km/h, lớn hơn 80 km/h 0,6 %, và ở tốc độ đó quy tắc cho 53,3 m. Bảng cũng làm tròn đến mét nguyên.
:::

::: answer exr:dim-check-program
Trên các phương trình của @exr:dim-find-error, chương trình thấy (a) và (d) không đồng nhất, còn (b) và (c) đồng nhất.
:::

::: hint exr:dim-check-program
Lưu một cột dưới dạng một bộ ba số nguyên, như `(1, 1, -2)` cho một lực. Cột của $x^{p} y^{q}$ là `p*col(x) + q*col(y)`, tính theo từng phần tử. Một số hạng là một danh sách các cặp gồm một đại lượng và một lũy thừa. Hãy tính cột của mỗi số hạng, đưa các cột vào một tập hợp, và in ra rằng phương trình đồng nhất khi tập hợp có một phần tử. Các số thuần túy như $\frac{1}{2}$ không đi vào các cột.
:::
