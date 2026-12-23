---
title: Lời giải
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/solutions.md
source_hash: "15084dad"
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

::: solution exr:rpt-predict-check
(a) Không. Quy tắc cần một đầu ra gần phân bố chuẩn và một $u_\mathrm{c}$ được biết rõ (@sec:rpt-expanded). Một phân bố $t$ với bốn bậc tự do chỉ cho 88,4 phần trăm với $\pm 2u$, còn một phân bố chữ nhật nằm trọn trong $\pm 2u$. (b) Nhiều nhất hai chữ số có nghĩa, vì bản thân một độ bất định chuẩn bất định khoảng $1/\sqrt{2\nu}$ (@sec:rpt-rounding). (c) Không nhất thiết. Các thanh $\pm u$ thôi chạm nhau tại $\zeta = 1{,}41$, nhưng phép kiểm định của @eq:cmb-compatible cho phép $\lvert \zeta \rvert$ tới 2 (@sec:rpt-plots).
:::

::: answer exr:rpt-rectangular
(b) $k = 1{,}645$ cho 95 phần trăm và $k = 1{,}715$ cho 99 phần trăm. (c) $k = 1{,}902$, và $\pm 2u$ chứa 96,6 phần trăm.
:::

::: solution exr:rpt-rectangular
(a) Mật độ là $1/(2a)$ trên $[-a, a]$, nên $u^2 = \int_{-a}^{a} x^2\,\mathrm{d}x/(2a) = a^2/3$. Khoảng $\pm k u$ có nửa độ rộng $ka/\sqrt{3}$. Khi nửa độ rộng đó còn nhỏ hơn $a$, khoảng chứa phần $(2ka/\sqrt{3})/(2a) = k/\sqrt{3}$. (b) $k = 0{,}95\sqrt{3} = 1{,}645$ và $k = 0{,}99\sqrt{3} = 1{,}715$. (c) Phân bố tam giác chạy từ $-2a$ đến $2a$ với đỉnh $1/(2a)$ tại 0. Bên ngoài $\pm x$ nó để lại hai tam giác ở hai góc với tổng diện tích $(1 - x/(2a))^2$. Với $x = ka\sqrt{2/3}$, $x/(2a) = k/\sqrt{6}$, điều này cho phần $1 - (1 - k/\sqrt{6})^2$. Đặt nó bằng 0,95 cho $k = \sqrt{6}\,(1 - \sqrt{0{,}05}) = 1{,}902$. Với $k = 2$, phần đó là $1 - (1 - 2/\sqrt{6})^2 = 0{,}966$. (d) Một hình dạng phẳng không có đuôi: toàn bộ nó nằm trong $\pm\sqrt{3}\,u$. Một hình dạng chuẩn giữ 5 phần trăm ngoài $\pm 1{,}96u$, và một hình dạng $t$ giữ nhiều hơn. Các đuôi, chứ không phải độ rộng, quyết định $k$, như các đường cong của @fig:rpt-shapes cho thấy.
:::

::: answer exr:rpt-ws-bounds
(c) $\nu_\mathrm{eff} = 8$, tổng của hai $\nu_i$ và bằng số bậc tự do của độ lệch chuẩn gộp. Dấu bằng trong (b) xảy ra, vì hai $u_i^2$ bằng nhau và hai $\nu_i$ cũng bằng nhau.
:::

::: solution exr:rpt-ws-bounds
(a) Gọi $\nu_\mathrm{min}$ là $\nu_i$ nhỏ nhất. Mẫu số $\sum a_i^2/\nu_i$ nhiều nhất bằng $\sum a_i^2/\nu_\mathrm{min}$. Vậy $\nu_\mathrm{eff} \ge \nu_\mathrm{min}(\sum a_i)^2/\sum a_i^2 \ge \nu_\mathrm{min}$, vì các số hạng chéo của $(\sum a_i)^2$ đều dương. (b) Theo Cauchy và Schwarz, $(\sum a_i)^2 = \bigl(\sum (a_i/\sqrt{\nu_i})\sqrt{\nu_i}\bigr)^2 \le (\sum a_i^2/\nu_i)(\sum \nu_i)$. Chia cho $\sum a_i^2/\nu_i$ cho $\nu_\mathrm{eff} \le \sum \nu_i$. Dấu bằng cần $a_i/\sqrt{\nu_i}$ tỉ lệ với $\sqrt{\nu_i}$, tức là $a_i = u_i^2$ tỉ lệ với $\nu_i$. (c) Giá trị trung bình của hai giá trị trung bình là $(\bar{q}_1 + \bar{q}_2)/2$, nên mỗi số hạng có $u_i = s(\bar{q})/2$ và $\nu_i = 4$. Với $a = s(\bar{q})^2/4$, $\nu_\mathrm{eff} = (2a)^2/(2a^2/4) = 8$. Đó là tổng của hai $\nu_i$, như với độ lệch chuẩn gộp của mười số đọc. Hai $a_i$ bằng nhau và hai $\nu_i$ cũng bằng nhau, đúng là trường hợp dấu bằng trong (b).
:::

::: hint exr:rpt-ws-bounds
(a) Thay mọi $\nu_i$ ở mẫu số bằng giá trị nhỏ nhất, và dùng $(\sum a_i)^2 \ge \sum a_i^2$ với các $a_i$ dương. (b) Viết $a_i = (a_i/\sqrt{\nu_i})\sqrt{\nu_i}$ trước khi áp dụng bất đẳng thức cho $\sum a_i$.
:::

::: answer exr:rpt-five-readings
(a) 18,010 s, $\qty{0.0158}{s}$ và $\qty{0.0029}{s}$. (b) $u_\mathrm{c} = \qty{0.0161}{s}$, $\nu_\mathrm{eff} = 4{,}27$, hạ xuống 4, nên $k = 2{,}776$ và $U = \qty{0.045}{s}$. (c) $T = (1{,}8010 \pm 0{,}0045)$ s với $k = 2{,}78$ và $p = 95$ phần trăm.
:::

::: solution exr:rpt-five-readings
(a) Giá trị trung bình là 18,010 s và $s = \qty{0.0354}{s}$, nên $u_\mathrm{A} = 0{,}0354/\sqrt{5}\ \mathrm{s} = \qty{0.0158}{s}$. Màn hình làm tròn tới 0,01 s, một phân bố chữ nhật có nửa độ rộng 0,005 s, nên $u_\mathrm{B} = 0{,}005/\sqrt{3}\ \mathrm{s} = \qty{0.0029}{s}$. (b) $u_\mathrm{c} = \sqrt{0{,}0158^2 + 0{,}0029^2}\ \mathrm{s} = \qty{0.0161}{s}$. Chỉ số hạng Loại A có $\nu$ hữu hạn, nên $\nu_\mathrm{eff} = 4\,(u_\mathrm{c}/u_\mathrm{A})^4 = 4{,}27$, hạ xuống 4. Khi đó $k = t_{95}(4) = 2{,}776$ và $U = \qty{0.045}{s}$. (c) Một chu kì là một phần mười của thời gian: $T = (1{,}8010 \pm 0{,}0045)$ s với $k = 2{,}78$ và $p = 95$ phần trăm. (d) Số hạng của màn hình nhỏ: $u_\mathrm{B}^2/u_\mathrm{A}^2 = 0{,}0333$. Vậy $(u_\mathrm{c}/u_\mathrm{A})^4 = 1{,}0333^2 = 1{,}068$, và bảng ngân sách giữ gần trọn bốn bậc tự do của độ tản mạn.
:::

::: answer exr:rpt-budget
(a) $\infty$, 5 và 12. (b) $u_\mathrm{c} = \qty{3.91}{m\ohm}$, $\nu_\mathrm{eff} = 13{,}99$, hạ xuống 13, $k = 2{,}160$ và $U = \qty{8.4}{m\ohm}$. (c) $U = \qty{7.8}{m\ohm}$, chứa 93,3 phần trăm.
:::

::: solution exr:rpt-budget
(a) Số hạng của giấy chứng nhận được coi là chính xác, nên $\nu = \infty$. Sáu số đọc cho $\nu = 5$. Một đánh giá đáng tin tới 20 phần trăm cho $\nu \approx 1/(2 \times 0{,}2^2) = 12{,}5$ theo quy tắc của @sec:ins-type-b, lấy là 12. (b) $u_\mathrm{c} = \sqrt{2{,}0^2 + 3{,}0^2 + 1{,}5^2}\ \mathrm{m\Omega} = \sqrt{15{,}25}\ \mathrm{m\Omega} = \qty{3.91}{m\ohm}$. Khi đó $\nu_\mathrm{eff} = 15{,}25^2/(3{,}0^4/5 + 1{,}5^4/12) = 232{,}56/16{,}62 = 13{,}99$, hạ xuống 13. Vậy $k = t_{95}(13) = 2{,}160$ và $U = \qty{8.4}{m\ohm}$. (c) $U = 2 \times \qty{3.91}{m\ohm} = \qty{7.8}{m\ohm}$. Với 13 bậc tự do, $\pm 2u_\mathrm{c}$ chứa 93,3 phần trăm, thiếu so với 95.
:::

## Chữ số, cách viết và đồ thị

::: answer exr:rpt-round
(a) $\lambda = 632{,}9914(12)$ nm. (b) $m = 100{,}021\,47(35)$ g. (c) $t = 2{,}65(10)$ s, hoặc $2{,}65(11)$ s nếu bạn làm tròn lên. (d) Nó chính xác theo định nghĩa của mét, nên nó không có độ bất định nào để viết.
:::

::: solution exr:rpt-round
(a) $u = \qty{0.0012}{nm}$ với hai chữ số, nên giá trị được làm tròn tới chữ số thập phân thứ tư: $632{,}9914(12)$ nm. (b) $u = \qty{0.35}{mg} = \qty{0.00035}{g}$, kết thúc ở chữ số thập phân thứ năm của giá trị tính bằng gam, nên $m = 100{,}021\,47(35)$ g. (c) $u = \qty{0.10}{s}$ với hai chữ số, và $t = 2{,}65(10)$ s. GUM cũng cho phép làm tròn $u$ lên, thành 0,11 s, là lựa chọn thận trọng. (d) Mét được định nghĩa sao cho $c = 299\,792\,458$ m/s chính xác. Giá trị không có độ bất định và không cần dấu ngoặc.
:::

::: answer exr:rpt-concise
(a) $u_\mathrm{r} = 6{,}4 \times 10^{-5}$, $1{,}0 \times 10^{-4}$ và $1{,}4 \times 10^{-5}$, như được in. (c) $(6{,}674\,18 \pm 0{,}000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ với $k = 2$.
:::

::: solution exr:rpt-concise
(a) Theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$: NIST-82 là $6{,}67248(43)$, với $u_\mathrm{r} = 0{,}00043/6{,}67248 = 6{,}4 \times 10^{-5}$. LANL-97 là $6{,}67398(70)$, với $u_\mathrm{r} = 1{,}0 \times 10^{-4}$. UWash-00 là $6{,}674\,255(92)$, với $u_\mathrm{r} = 1{,}4 \times 10^{-5}$. Cả ba khớp với cột được in. (b) $u_\mathrm{r} = 0{,}00015/6{,}67430 = 2{,}2 \times 10^{-5}$. Mười sáu giá trị lệch nhau nhiều hơn mức các độ bất định của chúng cho phép, nên CODATA nhân mọi $u$ với 3,9 trước khi lấy trung bình (@sec:cmb-big-g). Giá trị trung bình của tập đã mở rộng có $u$ lớn hơn mức mà thí nghiệm đơn lẻ tốt nhất nêu. (c) $U = 2 \times 0{,}000078 = 0{,}000156$, nên $G = (6{,}674\,18 \pm 0{,}000\,16) \times 10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$ với $k = 2$.
:::

::: answer exr:rpt-intermediate
(a) $u_\mathrm{c} = \qty{0.0252}{mm}$, $\nu_\mathrm{eff} = 6{,}42$, hạ xuống 6, và $U = \qty{0.062}{mm}$. (b) 0,036 mm, bằng 0,62 của $U$ đúng.
:::

::: solution exr:rpt-intermediate
(a) Với $s = \qty{0.05}{mm}$, $u_\mathrm{A} = 0{,}05/\sqrt{5}\ \mathrm{mm} = \qty{0.0224}{mm}$ và $u_\mathrm{c} = \sqrt{0{,}0224^2 + 0{,}0115^2}\ \mathrm{mm} = \qty{0.0252}{mm}$. Khi đó $\nu_\mathrm{eff} = 4\,(0{,}0252/0{,}0224)^4 = 6{,}42$, hạ xuống 6 như trước, và $U = 2{,}447 \times \qty{0.0252}{mm} = \qty{0.062}{mm}$. (b) Giá trị trung bình dịch từ 24,364 mm thành 24,4 mm, tức 0,036 mm. Đó là 0,62 của $U = \qty{0.058}{mm}$ đúng. (c) Việc làm tròn giá trị trung bình. Nó dịch giá trị đi hơn một nửa $U$. Việc làm tròn $s$ từ 0,0462 mm thành 0,05 mm chỉ làm $U$ lớn hơn 6,4 phần trăm, và về phía an toàn.
:::

::: answer exr:rpt-overlap
(c) Một chỉ dẫn lỏng hơn: hiệp phương sai làm $u(d)$ nhỏ hơn mức các thanh gợi ý, nên các thanh chồng lên nhau có thể che giấu một khác biệt thật.
:::

::: solution exr:rpt-overlap
(a) Các thanh $\pm ku$ quanh hai giá trị cách nhau một khoảng $\Delta$ chồng lên nhau khi $\lvert \Delta \rvert < 2ku$. Với $\zeta = \Delta/(\sqrt{2}\,u)$, điều này thành $\lvert \zeta \rvert < 2k/\sqrt{2} = k\sqrt{2}$. (b) Các thanh $\pm u$ chồng lên nhau khi $\lvert \Delta \rvert < u_1 + u_2$. Vì $(u_1 + u_2)^2 \le 2(u_1^2 + u_2^2)$, điều này cho $\lvert \Delta \rvert < \sqrt{2}\sqrt{u_1^2 + u_2^2}$, nên $\lvert \zeta \rvert < \sqrt{2}$. (c) Một chỉ dẫn lỏng hơn. Theo @eq:cmb-u-difference, $u^2(d) = u_1^2 + u_2^2 - 2u(x_1, x_2)$, nhỏ hơn so với các kết quả độc lập. Vậy $\zeta$ lớn hơn mức các thanh gợi ý, và các thanh chồng lên nhau có thể che giấu một khác biệt không qua phép kiểm định.
:::
