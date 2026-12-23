---
title: Lời giải
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/solutions.md
source_hash: "424dec28"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:rpt-ready
1. $u_\mathrm{c} = \sqrt{0{,}3^2 + 0{,}4^2 + 1{,}2^2}\ \mathrm{mm} = \sqrt{1{,}69}\ \mathrm{mm} = \qty{1.3}{mm}$.
2. Với xác suất 0,884, vì $(\bar{q} - \mu)/s(\bar{q})$ tuân theo phân bố $t$ với bốn bậc tự do.
3. Sắp xếp các giá trị và lấy các giá trị ở vị trí 25 000 và 975 000, vốn để lại 2,5 phần trăm các giá trị ở mỗi bên.
4. $\zeta = 0{,}05/\sqrt{0{,}02^2 + 0{,}02^2} = 0{,}05/0{,}0283 = 1{,}77$. Giá trị này nằm trong giới hạn 2, nên chúng tương thích.
:::

::: answer chk:rpt-expanded
1. $u = U/k = \qty{0.03}{mm}$.
2. Toàn bộ, vì nửa độ rộng $\sqrt{3}\,u_\mathrm{c} = \qty{0.52}{g}$ nhỏ hơn $2u_\mathrm{c} = \qty{0.60}{g}$. Với 95 phần trăm, $U = 1{,}645 \times \qty{0.30}{g} = \qty{0.49}{g}$.
3. 90 phần trăm và 99 phần trăm.
:::

::: answer chk:rpt-dof
1. $\nu = 9$, nên $t_{95}(9) = 2{,}262$ và $U = 2{,}262 \times \qty{0.12}{s} = \qty{0.27}{s}$.
2. $u_\mathrm{c} = 0{,}5$ và $\nu_\mathrm{eff} = 0{,}5^4/(0{,}4^4/4) = 9{,}77$, hạ xuống 9, nên $k = 2{,}262$.
3. Nó cộng $u_i^2$ vào $u_\mathrm{c}^2$, đại lượng đi vào tử số của @eq:rpt-welch dưới dạng bình phương, và nó không cộng gì vào mẫu số. Tỉ phần của các số hạng có ít bậc tự do giảm xuống.
:::

::: answer chk:rpt-rounding
1. $u = \qty{0.0027}{m}$ và $y = \qty{3.1416}{m}$, hoặc $y = 3{,}1416(27)$ m.
2. $G = 6{,}674\,255 \times 10^{-11}$ với $u = 0{,}000\,092 \times 10^{-11}$, theo $\mathrm{m^3\,kg^{-1}\,s^{-2}}$. Khi đó $u_\mathrm{r} = 0{,}000092/6{,}674255 = 1{,}4 \times 10^{-5}$.
3. Tới khoảng 24 phần trăm, giá trị của bảng GUM; @eq:rpt-uu cho $1/\sqrt{18} = 0{,}24$.
:::

::: answer chk:rpt-plots
1. $\sqrt{10} = 3{,}16$ lần, vì $u(\bar{q}) = s/\sqrt{10}$.
2. $\zeta = 0{,}7/(\sqrt{2} \times 0{,}3) = 1{,}65$. Giá trị này nằm trong 2, nên chúng tương thích dù các thanh tách rời nhau.
3. Không. Các thanh chồng lên nhau có $\Delta < u_1 + u_2$, và $u_1 + u_2 \le \sqrt{2}\sqrt{u_1^2 + u_2^2}$. Vậy $\lvert \zeta \rvert < 1{,}41$.
:::

## Độ phủ và số bậc tự do

::: answer exr:rpt-predict-check
(a) Không: chỉ với một đầu ra gần phân bố chuẩn và có nhiều bậc tự do hiệu dụng. (b) Nhiều nhất hai chữ số có nghĩa. (c) Không: các thanh $\pm u$ tách rời nhau từ $\zeta = 1{,}41$ trở đi, còn phép kiểm định cho phép tới 2.
:::

::: answer exr:rpt-rectangular
(b) $k = 1{,}645$ cho 95 phần trăm và $k = 1{,}715$ cho 99 phần trăm. (c) $k = 1{,}902$, và $\pm 2u$ chứa 96,6 phần trăm.
:::

::: answer exr:rpt-ws-bounds
(c) $\nu_\mathrm{eff} = 8$, tổng của hai $\nu_i$ và bằng số bậc tự do của độ lệch chuẩn gộp. Dấu bằng trong (b) xảy ra, vì hai $u_i^2$ bằng nhau và hai $\nu_i$ cũng bằng nhau.
:::

::: answer exr:rpt-five-readings
(a) 18,010 s, $\qty{0.0158}{s}$ và $\qty{0.0029}{s}$. (b) $u_\mathrm{c} = \qty{0.0161}{s}$, $\nu_\mathrm{eff} = 4{,}27$, hạ xuống 4, nên $k = 2{,}776$ và $U = \qty{0.045}{s}$. (c) $T = (1{,}8010 \pm 0{,}0045)$ s với $k = 2{,}78$ và $p = 95$ phần trăm.
:::

::: answer exr:rpt-budget
(a) $\infty$, 5 và 12. (b) $u_\mathrm{c} = \qty{3.91}{m\ohm}$, $\nu_\mathrm{eff} = 13{,}99$, hạ xuống 13, $k = 2{,}160$ và $U = \qty{8.4}{m\ohm}$. (c) $U = \qty{7.8}{m\ohm}$, chứa 93,3 phần trăm.
:::

## Chữ số, cách viết và đồ thị

::: answer exr:rpt-round
(a) $\lambda = 632{,}9914(12)$ nm. (b) $m = 100{,}021\,47(35)$ g. (c) $t = 2{,}65(10)$ s, hoặc $2{,}65(11)$ s nếu bạn làm tròn lên. (d) Nó chính xác theo định nghĩa của mét, nên nó không có độ bất định nào để viết.
:::

::: answer exr:rpt-concise
(a) $u_\mathrm{r} = 6{,}4 \times 10^{-5}$, $1{,}0 \times 10^{-4}$ và $1{,}4 \times 10^{-5}$, như được in. (c) $(6{,}674\,18 \pm 0{,}000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ với $k = 2$.
:::

::: answer exr:rpt-intermediate
(a) $u_\mathrm{c} = \qty{0.0252}{mm}$, $\nu_\mathrm{eff} = 6{,}42$, hạ xuống 6, và $U = \qty{0.062}{mm}$. (b) 0,036 mm, bằng 0,62 của $U$ đúng.
:::

::: answer exr:rpt-overlap
(c) Một chỉ dẫn lỏng hơn: hiệp phương sai làm $u(d)$ nhỏ hơn mức các thanh gợi ý, nên các thanh chồng lên nhau có thể che giấu một khác biệt thật.
:::
