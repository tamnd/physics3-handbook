---
title: Lời giải
source: content/F2-measurement-and-uncertainty/13-reporting-a-result/solutions.md
source_hash: "67afacf2"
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

::: answer chk:rpt-notebook
1. Mười số đọc, nên không ai tính lại được giá trị trung bình hay độ tản của chúng, và không ai biết có số đọc nào bị bỏ ra hay không và vì sao. Các điều kiện, như vị trí của điện thoại, cũng bị mất.
2. Một mục bị gạch vẫn đọc được. Người đọc thấy điều gì đã được sửa và vì sao, và có thể đánh giá việc sửa đó có công bằng không. Một mục bị tẩy không để lại dấu vết nào.
3. Phiên bản của bảng tính đã cho mỗi giá trị, tệp dữ liệu mà nó đọc, và một chữ về mỗi thay đổi. Khi đó hai phiên bản có thể được so sánh từng dòng một.
:::

::: answer chk:rpt-gravity
1. Thay đổi $9{,}832185 - 9{,}780325 = \qty{0.051860}{m/s^2}$, khoảng 5 phần nghìn. Xích đạo nằm xa tâm Trái Đất hơn, và sự quay kéo ra ngoài mạnh nhất ở đó.
2. Giảm $\qty{3.086e-6}{s^{-2}} \times \qty{120}{m} = \qty{3.70e-4}{m/s^2}$. Gradien hầu như không phụ thuộc vĩ độ.
3. Nó phải tìm nhiễu ở nơi đo của nó. $u_\mathrm{c}$ của nó nhỏ hơn $u_\mathrm{d}$, nên chính mô hình, chứ không phải phép đo, sẽ quyết định độ nhạy của phép kiểm tra.
:::

::: answer chk:rpt-milestone
1. Một sai số của cấp chính xác đi vào $\ell$, $d$ và $H$ như nhau. Nếu là ba hàng, nó sẽ được tính như ba sai số độc lập, và hiệp phương sai sẽ bị mất. Là một hàng, với tổng các hệ số độ nhạy đã nhân trọng số, nó chính xác, và các hàng vẫn độc lập, như @eq:rpt-welch cần.
2. Phép kiểm tra Monte Carlo xác nhận $\pm 2u_\mathrm{c}$ ở hai chữ số và loại $\pm 1{,}969\,u_\mathrm{c}$, với $d$ bằng 0,00086 và 0,00093 m/s² so với $\delta = \qty{0.0005}{m/s^2}$. Các lần thử rộng hơn $u_\mathrm{c}$ 4 phần trăm.
3. Không. Nó chỉ cho thấy khoảng cách nhỏ so với độ bất định. Một bảng ngân sách lớn gấp đôi cũng qua được, và dải $g \pm U$ gặp đường cong $\gamma_0$ từ 30,4° đến cực.
:::

## Độ phủ và số bậc tự do

::: answer exr:rpt-predict-check
(a) Không: chỉ với một đầu ra gần phân bố chuẩn và có nhiều bậc tự do hiệu dụng. (b) Nhiều nhất hai chữ số có nghĩa. (c) Không: các thanh $\pm u$ tách rời nhau từ $\zeta = 1{,}41$ trở đi, còn phép kiểm tra cho phép tới 2. (d) Không: sự khớp chỉ cho thấy khoảng cách nhỏ so với độ bất định.
:::

::: solution exr:rpt-predict-check
(a) Không. Quy tắc cần một đầu ra gần phân bố chuẩn và một $u_\mathrm{c}$ được biết rõ (@sec:rpt-expanded). Một phân bố $t$ với bốn bậc tự do chỉ cho 88,4 phần trăm với $\pm 2u$, còn một phân bố chữ nhật nằm trọn trong $\pm 2u$. (b) Nhiều nhất hai chữ số có nghĩa, vì bản thân một độ bất định chuẩn bất định khoảng $1/\sqrt{2\nu}$ (@sec:rpt-rounding). (c) Không nhất thiết. Các thanh $\pm u$ thôi chạm nhau tại $\zeta = 1{,}41$, nhưng phép kiểm định của @eq:cmb-compatible cho phép $\lvert \zeta \rvert$ tới 2 (@sec:rpt-plots). (d) Không. Dải $g \pm U$ của cột mốc gặp đường cong $\gamma_0$ ở mọi vĩ độ từ 30,4° đến cực. Một bảng ngân sách lớn gấp đôi cũng qua được (@sec:rpt-milestone-lab).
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

## Sổ ghi chép, trọng lực và cột mốc

::: answer exr:rpt-normal-data
(a) 0,032128 m/s², hay $3{,}283 \times 10^{-3}$. (b) Nó giảm 3,29 ms, từ 2,00842 s xuống 2,00514 s. (c) Khoảng 0,53°.
:::

::: solution exr:rpt-normal-data
(a) Bảng cho 9,786978 m/s² ở Hà Nội và 9,819106 m/s² ở Oslo. Hiệu là 0,032128 m/s², và $0{,}032128/9{,}786978 = 3{,}283 \times 10^{-3}$. (b) $T = 2\pi\sqrt{L/g}$ cho 2,008425 s ở Hà Nội và 2,005136 s ở Oslo, nên chu kì giảm 3,29 ms. Để kiểm tra, $\Delta T/T = -\tfrac{1}{2}\,\Delta g/g = -1{,}64 \times 10^{-3}$. (c) $0{,}00048/0{,}00091 = 0{,}53$°. Một vĩ độ đọc từ bản đồ tới 0,01° tốt hơn thế năm mươi lần.
:::

::: answer exr:rpt-free-air
(a) $g(h) = g\,(1 - 2h/R + 3h^2/R^2)$. (b) $\qty{3.078e-3}{m/s^2}$ và $\qty{7.25e-7}{m/s^2}$. (c) Ít hơn $\qty{0.002555}{m/s^2}$.
:::

::: solution exr:rpt-free-air
(a) $g(h) = GM/R^2 \times (1 + h/R)^{-2}$, và $(1 + x)^{-2} = 1 - 2x + 3x^2 - \dots$ khi $x$ nhỏ. Vậy $g(h) = g\,(1 - 2h/R + 3h^2/R^2)$. (b) Số hạng thứ nhất bớt đi $2gh/R = 2 \times 9{,}806198 \times 1000/6\,371\,000 = \qty{3.078e-3}{m/s^2}$ ở 1 km, ứng với gradien $\qty{3.078e-6}{s^{-2}}$. Elipxoit cho $\qty{3.086e-6}{s^{-2}}$, nhiều hơn 0,2 phần trăm, do hình dạng và sự quay của nó. Số hạng thứ hai thêm $3gh^2/R^2 = \qty{7.25e-7}{m/s^2}$, so với $\qty{7.2e-7}{m/s^2}$ khi dùng $a$ thay cho $R$. (c) Số hạng không khí tự do ở 25,2° bớt đi $\qty{0.002556}{m/s^2}$ cho 828 m, và số hạng chứa $h^2$ trả lại $\qty{4.9e-7}{m/s^2}$. Vậy trọng lực kế đọc ít hơn 0,002555 m/s² trên đỉnh. Khối lượng của chính tòa tháp bị bỏ qua.
:::

::: answer exr:rpt-improve
(a) $u_\mathrm{c} = \qty{0.012395}{m/s^2}$, $u_\mathrm{r} = 1{,}26 \times 10^{-3}$, $\nu_\mathrm{eff} = 142{,}9$, $U = \qty{0.025}{m/s^2}$. (b) $u_\mathrm{c} = \qty{0.011601}{m/s^2}$, $u_\mathrm{r} = 1{,}18 \times 10^{-3}$, $\nu_\mathrm{eff} = 109{,}7$. (c) Không. Độ cao $H$ là hàng tiếp theo.
:::

::: solution exr:rpt-improve
(a) Thay hàng của $d$ trong tổng các bình phương: $u_\mathrm{c}^2 = 0{,}014313^2 - 0{,}007840^2 + 0{,}003201^2$, nên $u_\mathrm{c} = \qty{0.012395}{m/s^2}$ khi giữ mọi chữ số. Khi đó $u_\mathrm{r} = 0{,}012395/9{,}822150 = 1{,}26 \times 10^{-3}$. Tổng $\sum u_i^4/\nu_i$ không đổi, vì $d$ có $\nu = \infty$, nên @eq:rpt-welch cho $\nu_\mathrm{eff} = 142{,}9$. Nó giảm vì các hàng có $\nu$ hữu hạn giờ chiếm phần lớn hơn. $U = 2u_\mathrm{c} = \qty{0.025}{m/s^2}$. (b) Hàng cấp chính xác giảm từ 0,005041 xuống 0,002520 m/s². Khi đó $u_\mathrm{c} = \qty{0.011601}{m/s^2}$, $u_\mathrm{r} = 1{,}18 \times 10^{-3}$ và $\nu_\mathrm{eff} = 109{,}7$. (c) Mục tiêu cần $u_\mathrm{c} \le \qty{0.0098}{m/s^2}$, nên nó vẫn chưa đạt. Hàng lớn nhất giờ là $H$, 0,005707 m/s², phần lớn đến từ viên bi được đọc tới $\pm 2$ mm. Sau nó là ba giá trị trung bình của các lần thả, mà thêm lần thả sẽ làm nhỏ đi.
:::

::: answer exr:rpt-mc-spread
(a) $\operatorname{Var}(sT) = s^2 \nu/(\nu - 2)$. (b) 0,014908 m/s². (c) Nó khớp với các lần thử tới $10^{-6}$ m/s². Công thức đánh giá $u_\mathrm{c}$ được biết rõ đến đâu, còn JCGM 101 mở rộng mỗi đầu vào Loại A.
:::

::: solution exr:rpt-mc-spread
(a) $T = Z/\sqrt{W/\nu}$, trong đó $Z$ là một biến chuẩn tắc và $W$ là một biến khi bình phương độc lập với $\nu$ bậc tự do. Khi đó $E(T^2) = \nu\,E(Z^2)\,E(1/W) = \nu/(\nu - 2)$, vì $E(1/W) = 1/(\nu - 2)$ khi $\nu > 2$. Giá trị trung bình của $T$ bằng không, nên $\operatorname{Var}(sT) = s^2 \nu/(\nu - 2)$. (b) Trong các lần thử, chỉ các đầu vào Loại A là biến $t$ đã co giãn. Đó là độ tản của $T_0$ với $\nu = 4$ và ba giá trị trung bình của các lần thả với $\nu = 9$. Các đánh giá của $r_\mathrm{g}^2$ và $C_\mathrm{b}$ là phân bố chữ nhật, như ở @sec:mcp-milestone-lab, dù @tbl:rpt-final cho chúng $\nu = 8$. Hàng của $T_0$ thêm $0{,}000946^2 \times (2 - 1) = 8{,}95 \times 10^{-7}$ m²/s⁴. Các lần thả thêm $0{,}007595^2 \times (9/7 - 1) = 1{,}648 \times 10^{-5}$ m²/s⁴. Với $u_\mathrm{c}^2 = 2{,}0486 \times 10^{-4}$ m²/s⁴, phương sai là $2{,}2224 \times 10^{-4}$ m²/s⁴, và căn của nó là 0,014908 m/s². (c) Các lần thử cũng cho 0,014908 m/s², và hình dạng vẫn gần với phân bố chuẩn. Hai phương pháp trả lời hai câu hỏi khác nhau. Welch và Satterthwaite giữ nguyên $u_\mathrm{c}$ và hỏi nó được biết rõ đến đâu, điều đó cho $\nu_\mathrm{eff} = 254$ và $t_{95} = 1{,}969$. JCGM 101 đưa sự nghi ngờ về mỗi $s$ vào độ rộng của đầu vào tương ứng, làm cho đầu ra rộng hơn.
:::

::: hint exr:rpt-mc-spread
Với (a), dùng tỉ số $Z/\sqrt{W/\nu}$ và giá trị trung bình của $1/W$. Với (b), xem các lần thử rút những đầu vào nào từ phân bố $t$ và những đầu vào nào từ phân bố chữ nhật.
:::
