---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/exercises.md
source_hash: "5093f921"
translator: agent
reviewed_by: ""
---

## Phần mở đầu

::: exercise exr:bsl-predict-check {level=1 kind=computation}
Quay lại @fig:bsl-predict và dự đoán của bạn. (a) Vì sao gõ ở tâm C không làm mode nào có $n \ge 1$ ngân lên? (b) Dùng @eq:bsl-strike với $J_1(2{,}4048) = 0{,}5191$ và $J_1(5{,}5201) = -0{,}3403$ để tìm tỉ số năng lượng của mode $(0, 2)$ so với mode $(0, 1)$ sau cú gõ ở C. (c) Với cú gõ ở H, nằm giữa tâm và vành, dùng $J_0(1{,}2024) = 0{,}6699$ và $J_0(2{,}7601) = -0{,}1684$ để tìm cùng tỉ số đó. (d) Vì sao mode $(0, 2)$ yếu sau cú gõ ở H?
:::

## Những bài toán tròn

::: exercise exr:bsl-head-press {level=2 kind=computation}
Một mặt trống bán kính $a = \qty{18}{cm}$ bị ấn ở tâm với lực \qty{15}{N} qua một đồng xu bán kính \qty{1}{cm}. Một đồng hồ so đọc được độ lõm \qty{2.1}{mm} ở chỗ cách tâm \qty{3}{cm} và \qty{1.1}{mm} ở chỗ cách tâm \qty{7}{cm} (@fig:bsl-exr-press). (a) Dùng hình dạng $u = (F/2\pi S)\ln(r/a)$ của @sec:bsl-cylinder để viết hiệu của hai độ lõm. (b) Tìm lực căng $S$. (c) Kiểm tra độ lõm ở \qty{3}{cm} với giá trị $S$ này. (d) Vì sao hiệu của hai độ lõm là phép đo tốt hơn một độ lõm?
:::

::: figure fig:bsl-exr-press {fig=f4-10-exr-press width=0.8}
Phép ấn của @exr:bsl-head-press, vẽ theo một mặt cắt qua tâm, với độ lõm vẽ sâu hơn thật nhiều. Một đồng xu ấn tâm xuống với lực \qty{15}{N}, và mặt trống đi lên tới vành ở \qty{18}{cm} theo một đường lôgarit. Một đồng hồ so đọc độ lõm ở \qty{3}{cm} và ở \qty{7}{cm}.
:::

## Các hàm Bessel

::: exercise exr:bsl-series-check {level=1 kind=derivation}
(a) Thay ba số hạng đầu của $J_0$, $1 - x^2/4 + x^4/64$, vào $x^2y'' + xy' + x^2y$, và chứng tỏ mọi lũy thừa tới $x^4$ đều triệt tiêu. (b) Lấy đạo hàm chuỗi của $J_0$ từng số hạng và chứng tỏ $J_0' = -J_1$. (c) Chứng tỏ từ chuỗi rằng $(xJ_1)' = xJ_0$.
:::

::: exercise exr:bsl-zeros-estimate {level=1 kind=computation}
(a) Dùng @eq:bsl-zeros-large để ước lượng $j_{2,1}$, $j_{2,4}$ và $j_{3,1}$, rồi so sánh với @tbl:bsl-zeros. (b) Với những không điểm nào, ước lượng chính xác tới \qty{1}{\%}? (c) Vì sao với cùng $k$, cấp càng lớn thì ước lượng càng kém?
:::

::: exercise exr:bsl-half-order {level=2 kind=derivation}
(a) Dùng $\Gamma(\tfrac{1}{2}) = \sqrt{\pi}$ và @eq:bsl-gamma để tìm $\Gamma(\tfrac{3}{2})$ và $\Gamma(\tfrac{5}{2})$. (b) Viết ba số hạng đầu của $J_{1/2}$ từ @eq:bsl-series, với $\Gamma(j + \tfrac{3}{2})$ thay cho $(j + n)!$. Chứng tỏ chúng là ba số hạng đầu của $\sqrt{2/(\pi x)}\,\sin x$. (c) Đặt $y = v/\sqrt{x}$ vào @eq:bsl-bessel và chứng tỏ $v'' + \bigl(1 - (n^2 - \tfrac{1}{4})/x^2\bigr)v = 0$.
:::

::: exercise exr:bsl-sector {level=3 kind=computation}
Một mặt trống có hình một miếng quạt của đĩa tròn, bán kính $a$ và góc \qty{120}{°}, được giữ trên hai cạnh thẳng và trên cung tròn (@fig:bsl-exr-sector). (a) Chứng tỏ phần theo góc phải là $\sin(3m\varphi/2)$, với $m = 1, 2, \dots$, nên cấp của phần theo bán kính là $\nu = 3m/2$. (b) Hàm $J_{3/2}(x) = \sqrt{2/(\pi x)}\,(\sin x/x - \cos x)$ bằng không ở nơi $\tan x = x$. Tìm không điểm dương đầu tiên của nó tới bốn chữ số. (c) Một đĩa tròn đầy đủ cùng bán kính, cùng loại màng, có mode thấp nhất ở $j_{0,1} = 2{,}4048$. Tần số thấp nhất của miếng quạt cao hơn bao nhiêu lần?
:::

::: figure fig:bsl-exr-sector {fig=f4-10-exr-sector width=0.8}
Mặt trống của @exr:bsl-sector, một miếng quạt \qty{120}{°} của đĩa tròn bán kính $a$, giữ chặt khắp biên. Mode thấp nhất của nó nhô lên trên toàn bộ miếng quạt (màu nhấn), với dáng $J_{3/2}$ dọc mỗi bán kính và $\sin(3\varphi/2)$ theo chiều ngang.
:::

::: exercise exr:bsl-annulus {level=3 kind=computation}
Một mặt trống hình vành khăn được giữ ở mép trong, $r = b = \qty{7.5}{cm}$, và ở mép ngoài, $r = a = \qty{15}{cm}$ (@fig:bsl-exr-annulus). (a) Vì sao ở đây phần theo bán kính của một mode tròn cần cả $J_0$ lẫn $Y_0$? (b) Viết phần theo bán kính là $R = AJ_0(kr) + BY_0(kr)$ và chứng tỏ $k$ phải thỏa mãn $J_0(kb)Y_0(ka) = J_0(ka)Y_0(kb)$. (c) Ở xa tâm $Y_0(x) \approx \sqrt{2/(\pi x)}\,\sin(x - \pi/4)$. Dùng điều này và @eq:bsl-large để chứng tỏ điều kiện trở thành $\sin k(a - b) = 0$. (d) Tìm $k$ nhỏ nhất từ (c), rồi so sánh với giá trị chính xác $k = \qty{41.64}{m^{-1}}$. (e) Vì sao vành khăn xử sự như một dây đàn dài $a - b$?
:::

::: figure fig:bsl-exr-annulus {fig=f4-10-exr-annulus width=1}
Mặt trống hình vành khăn của @exr:bsl-annulus. (a) Mặt trống nhìn từ trên xuống, giữ ở $r = b$ và ở $r = a = 2b$. (b) Dáng theo bán kính của mode tròn thấp nhất trên vành khăn (màu nhấn), và hàm sin $\sin\bigl(\pi(r - b)/(a - b)\bigr)$ của một dây dài $a - b$ (nét đứt). Mode hơi lệch về phía mép trong.
:::

## Các mode của trống

::: exercise exr:bsl-tuning {level=1 kind=computation}
Một mặt trống bán kính \qty{17.5}{cm} có khối lượng trên một đơn vị diện tích $\sigma = \qty{0.26}{kg/m^2}$. (a) Lực căng $S$ nào đặt mode thấp nhất của nó ở \qty{147}{Hz}? (b) Tìm tần số của các mode $(1, 1)$ và $(0, 2)$. (c) $S$ phải tăng bao nhiêu phần trăm để nâng mọi tần số lên nửa cung, tức một hệ số $2^{1/12}$?
:::

::: exercise exr:bsl-patterns {level=1 kind=computation}
@fig:bsl-exr-patterns cho thấy các đường nút của bốn mode của một mặt trống, từ (a) tới (d), theo thứ tự xáo trộn. (a) Gọi tên mode $(n, k)$ của mỗi hình. (b) Xếp chúng theo tần số tăng dần nhờ @tbl:bsl-zeros. (c) Tìm bán kính của mỗi đường tròn nút theo tỉ lệ với $a$.
:::

::: figure fig:bsl-exr-patterns {fig=f4-10-exr-patterns width=1}
Các đường nút của bốn mode của một mặt trống, cho @exr:bsl-patterns, với phần nhô lên (màu nhấn) và phần lõm xuống (xám) tại một thời điểm. (a) Hai đường kính và một đường tròn. (b) Một đường tròn. (c) Ba đường kính. (d) Một đường kính và hai đường tròn.
:::

::: exercise exr:bsl-strike-point {level=2 kind=computation}
(a) Phải gõ mặt trống ở bán kính nào để mode $(0, 2)$ im lặng? (b) Gần tâm $J_n(x) \approx (x/2)^n/n!$. Dùng @eq:bsl-strike để chứng tỏ một cú gõ ở bán kính nhỏ $r_0$ cho mode $(n, 1)$ một năng lượng tăng như $r_0^{2n}$. (c) Khi gõ ở $r_0 = a/4$, mode nào trong sáu mode của @fig:bsl-opening yếu nhất? Dùng (b) để giải thích, không cần bảng.
:::

## Sợi xích và cái lon

::: exercise exr:bsl-chain-drum {level=2 kind=derivation}
(a) Đặt $x = Lr^2/a^2$ vào @eq:stl-chain, và chứng tỏ nó trở thành phương trình sóng tròn của @sec:bsl-chain-cylinder với $c^2 = ga^2/(4L)$. (b) Sợi xích phải dài bao nhiêu để tần số thấp nhất của nó là \qty{1}{Hz}? (c) Dùng @tbl:bsl-zeros để tìm hai điểm đứng yên của mode 3 trên một sợi xích dài \qty{80}{cm}, rồi so sánh với Chương 8.
:::

::: exercise exr:bsl-hot-dog {level=1 kind=computation}
Một chiếc xúc xích dày \qty{2.2}{cm} lấy ra khỏi tủ lạnh ở \qty{5}{°C} được thả vào nước sôi ở \qty{100}{°C}. Thịt của nó có $D = \qty{1.3e-7}{m^2/s}$. Coi nó là một hình trụ dài có bề mặt ở nhiệt độ của nước. (a) Sau bao lâu tâm của nó đạt \qty{70}{°C}? (b) Kiểm tra rằng khi đó mode thứ hai đã nhỏ. (c) Một chiếc xúc xích dày gấp đôi cần bao lâu?
:::

::: exercise exr:bsl-finite-can {level=2 kind=computation}
Lon của @ex:bsl-can cao \qty{11.3}{cm}, và hai đầu của nó cũng được giữ ở \qty{121}{°C} (@fig:bsl-exr-can). (a) Chứng tỏ tích của hình trụ dài trong @eq:bsl-cylinder-heat với tấm phẳng của Chương 7 thỏa mãn phương trình nhiệt trong lon, với đúng điều kiện biên và đúng trạng thái đầu. (b) Mode thứ nhất của một tấm dày $H$ bắt đầu ở $4/\pi$ và nhỏ dần theo $e^{-\pi^2Dt/H^2}$. Giữ mode thứ nhất của mỗi thừa số và tìm thời gian để tâm đạt \qty{115}{°C}. (c) Hai đầu lon tiết kiệm được bao nhiêu phút?
:::

::: figure fig:bsl-exr-can {fig=f4-10-exr-can width=1}
Lon của @exr:bsl-finite-can, rộng \qty{7.4}{cm} và cao \qty{11.3}{cm}. (a) Một mặt cắt qua trục với nhiệt độ sau \qty{40}{min} tô theo sắc độ, từ các mép ở \qty{121}{°C} tới tâm (chấm), nơi nguội nhất. (b) Nhiệt độ ở tâm theo thời gian, cho một hình trụ dài (nét đứt) và cho lon (màu nhấn). Lon đạt \qty{115}{°C} sớm hơn khoảng năm phút.
:::
