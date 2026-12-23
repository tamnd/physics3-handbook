---
title: Bài tập
source: content/F4-mathematical-methods-for-physics-ii/06-pde/exercises.md
source_hash: "fd70bb69"
translator: agent
reviewed_by: ""
---

## Hình mở đầu

::: exercise exr:pde-predict-check {level=1 kind=computation}
Hãy quay lại @fig:pde-predict và dự đoán của bạn. (a) Một điểm nóng trên thanh đồng, với $D = \qty{1.16e-4}{m^2/s}$, ban đầu là một hàm Gauss có độ rộng $\sigma_0 = \qty{1.0}{cm}$. Dùng @eq:pde-width để tìm độ rộng sau \qty{1.0}{s}, và tỉ số giữa đỉnh mới và đỉnh cũ. (b) Một chỗ lồi hình Gauss trên sợi dây dài với $c = \qty{100}{m/s}$ được giữ yên rồi thả ra. Sau \qty{1.0}{ms}, hai nửa ở đâu và cao bao nhiêu? (c) Hình dạng nào về sau trong @fig:pde-predict thuộc về thanh, hình nào thuộc về sợi dây? Cả hai trường hợp có giữ nguyên diện tích dưới chỗ lồi không? Dự đoán của bạn có đúng không? (d) Cần điều gì để có hình 1, và vì sao hình 4 không bao giờ có thể đến từ thanh?
:::

## Khuếch tán

::: exercise exr:pde-scales {level=1 kind=computation}
Tế bào nhận oxy bằng khuếch tán qua nước, với $D = \qty{2.1e-9}{m^2/s}$. (a) Dùng $t = L^2/(2D)$ để tìm thời gian lan qua \qty{10}{\mu m}, cỡ một tế bào, qua \qty{1}{cm} và qua \qty{1}{m}. (b) Đọc cùng các thời gian ấy trên @fig:pde-exr-scales. (c) Vì sao một con vật lớn hơn vài milimét cần máu chảy? (d) Trong nước đứng yên, nhiệt lan được bao xa trong một phút?
:::

::: figure fig:pde-exr-scales {fig=f4-06-exr-scales width=0.8}
Thời gian $t = L^2/(2D)$ để lan qua khoảng cách $L$, trên thang logarit, cho oxy trong nước, nhiệt trong nước và hơi nước trong không khí. Mỗi đường tăng $100$ lần khi khoảng cách tăng $10$ lần. Các mức chấm đánh dấu một giây, một giờ, một ngày và một năm.
:::

::: exercise exr:pde-spoon {level=1 kind=computation}
Chiếc thìa con đứng trong cốc trà nóng, phần cán nhô \qty{10}{cm} trên mặt trà. Dùng $t = L^2/(2D)$ để ước lượng thời gian nhiệt truyền tới ngón tay. Làm việc này (a) cho thép không gỉ, với hệ số khuếch tán trong @chk:pde-diffusion, và (b) cho bạc, với $k = \qty{429}{W/(m.K)}$, $\rho = \qty{10490}{kg/m^3}$ và $c_p = \qty{235}{J/(kg.K)}$. (c) Bạc nhanh hơn bao nhiêu lần? Vì sao cán của những chiếc chảo tốt làm bằng thép?
:::

::: exercise exr:pde-gaussian-solves {level=2 kind=derivation}
Cho $u(x, t) = \dfrac{N}{\sqrt{4\pi Dt}}\,\exp\!\left(-\dfrac{x^2}{4Dt}\right)$ với $t > 0$. (a) Chứng tỏ rằng $u$ là nghiệm của @eq:pde-diffusion. (b) Chứng tỏ rằng $\int u\,\mathrm{d}x = N$ với mọi $t$, và độ rộng là $\sigma^2 = 2Dt$. (c) Giải thích vì sao $u(x, t + t_0)$, với $t_0 = \sigma_0^2/(2D)$, là hàm Gauss bắt đầu với độ rộng $\sigma_0$. (d) Với điểm nóng của @fig:pde-profiles, kiểm tra đỉnh \qty{11.3}{K} tại \qty{0.2}{s}.
:::

::: exercise exr:pde-travelling-diffusion {level=2 kind=derivation}
Dưới tác dụng của khuếch tán, một hình dạng có thể đi tới như trên sợi dây không? (a) Thay $u = f(x - vt)$ vào @eq:pde-diffusion, với $v > 0$, và chứng tỏ rằng $Df'' + vf' = 0$. (b) Giải phương trình đó: $f(s) = A + B\,e^{-vs/D}$. (c) Chứng tỏ rằng không chỗ lồi nào, tức hình dạng bằng không ở xa về cả hai phía, có dạng này. (d) Độ dài $D/v$ có ý nghĩa gì? Tính nó cho nhiệt trong đồng với $v = \qty{1}{cm/s}$.
:::

## Sóng

::: exercise exr:pde-pluck {level=2 kind=computation}
Sợi thừng dài với $c = \qty{8.0}{m/s}$ được giữ yên thành hình tam giác cao \qty{5.0}{cm} và rộng $2a = \qty{0.80}{m}$, rồi thả ra (@fig:pde-exr-pluck). (a) Dùng @eq:pde-dalembert để vẽ hình dạng tại $t = a/(2c) = \qty{0.025}{s}$, tại $t = a/c$ và tại $t = 2a/c$. (b) Chứng tỏ rằng tại $t = a/(2c)$, phần giữa phẳng, cao \qty{2.5}{cm}, trên $|x| < a/2$. (c) Khi nào điểm giữa sợi thừng lần đầu đứng yên tại $u = 0$?
:::

::: figure fig:pde-exr-pluck {fig=f4-06-exr-pluck width=0.8}
Sợi thừng được giữ yên thành hình tam giác cao \qty{5.0}{cm} và rộng \qty{0.80}{m} (màu nhấn). Theo d'Alembert, nó là tổng của hai tam giác cao bằng nửa (nét đứt). Lúc đầu chúng chồng lên nhau, rồi chạy xa nhau với $c = \qty{8.0}{m/s}$.
:::

::: exercise exr:pde-hammer {level=3 kind=derivation}
Búa đàn piano gõ vào sợi dây đang thẳng và đứng yên. Nó truyền cho đoạn $|x| < a$ vận tốc $v_0$, phần còn lại không có vận tốc (@fig:pde-exr-hammer). Lấy $v_0 = \qty{2.0}{m/s}$, $a = \qty{1.0}{cm}$ và $c = \qty{200}{m/s}$. (a) Dùng @eq:pde-dalembert để tìm $u(0, t)$ khi $t < a/c$ và khi $t > a/c$. (b) Tìm và phác họa hình dạng tại $t = \qty{1.0}{ms}$. (c) Một cú gảy để lại điểm giữa đứng yên sau khi hai nửa đã đi xa. Cú gõ của búa để lại gì? (d) Chứng tỏ rằng $\mu\int \partial u/\partial t\,\mathrm{d}x$, động lượng của sợi dây, không đổi.
:::

::: figure fig:pde-exr-hammer {fig=f4-06-exr-hammer width=1}
Cú gõ của búa. (a) Sợi dây thẳng đang đứng yên nhận vận tốc $v_0$ trên đoạn $|x| < a$ (các mũi tên). (b) Theo @eq:pde-dalembert, độ dịch chuyển tại điểm $(x, t)$ cộng dồn vận tốc ban đầu trên cửa sổ từ $x - ct$ tới $x + ct$ (các đường nét đứt). Chỉ phần cửa sổ nằm trong đoạn bị búa gõ (màu nhấn) được tính.
:::

::: exercise exr:pde-helium {level=1 kind=computation}
Bơm đầy heli ở \qty{20}{°C} vào ống của @fig:pde-pipe, với $\gamma = 5/3$, $p_0 = \qty{101325}{Pa}$ và $\rho_0 = \qty{0.1664}{kg/m^3}$. (a) Dùng @eq:pde-sound để tìm tốc độ âm. (b) Nốt của ống cao lên bao nhiêu lần, và nốt mới là gì? (c) Vì sao giọng nói nghe cao hơn sau khi hít heli, dù dây thanh vẫn rung với cùng tần số?
:::

## Trạng thái dừng

::: exercise exr:pde-laplace-test {level=1 kind=computation}
Hàm nào sau đây thỏa mãn phương trình Laplace? (a) $3x - 2y + 7$. (b) $x^3 - 3xy^2$. (c) $x^3 - 3x^2 y$. (d) $e^x\cos y$. (e) $x^2 + y^2 - 2z^2$, trong không gian. Với mỗi hàm không thỏa mãn, tính $\nabla^2 u$.
:::

::: exercise exr:pde-heated-slab {level=2 kind=computation}
Tấm bê tông dày \qty{0.60}{m}, với $k = \qty{1.4}{W/(m.K)}$, tỏa ra $p = \qty{500}{W/m^3}$ khi đông kết. Cả hai mặt được giữ ở \qty{20}{°C}, và tấm rộng nên nhiệt chỉ truyền theo chiều dày. (a) Giải phương trình Poisson $k\,T'' = -p$ để tìm phân bố dừng. (b) Tìm nhiệt độ ở giữa. (c) Tìm thông lượng ra khỏi mỗi mặt. Kiểm tra rằng hai thông lượng mang đi đúng lượng nhiệt sinh ra dưới mỗi mét vuông. @fig:pde-exr-heated-slab vẽ phân bố này.
:::

::: figure fig:pde-exr-heated-slab {fig=f4-06-exr-heated-slab width=0.8}
Nhiệt độ dừng trong tấm dày \qty{0.60}{m} tỏa ra \qty{500}{W/m^3}, với cả hai mặt ở \qty{20}{°C} (màu nhấn). Đó là một parabol có đỉnh \qty{36.07}{°C} ở giữa (chấm), và \qty{150}{W/m^2} thoát ra ở mỗi mặt (các mũi tên).
:::

::: exercise exr:pde-mean-check {level=2 kind=computation}
Lấy đường tròn bán kính $r$ quanh điểm $(1, 2)$. (a) Với $u = x^2 - y^2$, tính trung bình của $u$ trên đường tròn và so sánh với $u(1, 2)$. (b) Làm tương tự với $u = x^2 + y^2$. (c) Trung bình trong (b) lớn hơn giá trị tại tâm bao nhiêu? Liên hệ phần dư này với $\nabla^2 u$.
:::

::: exercise exr:pde-hot-spot {level=3 kind=derivation}
(a) Cho $\nabla^2 u = -f$ với $f$ không đổi trên đĩa bán kính $R$ quanh $(x_0, y_0)$. Chứng tỏ rằng trung bình của $u$ trên đường tròn bán kính $r \le R$ là $M(r) = u(x_0, y_0) - fr^2/4$. (b) Tấm mỏng với $k = \qty{50}{W/(m.K)}$ có một vùng được đốt nóng, tỏa ra $p$ trên mỗi mét khối với tốc độ đều. Tâm vùng đốt nóng cao hơn \qty{3}{K} so với trung bình trên đường tròn bán kính \qty{2}{cm} quanh nó. Đường tròn đó nằm trong vùng đốt nóng. Tìm $p$.
:::

## Điều kiện

::: exercise exr:pde-count-conditions {level=1 kind=computation}
Với mỗi bài toán, hãy gọi tên phương trình và cho biết nó cần bao nhiêu điều kiện ban đầu. Sau đó gọi tên loại điều kiện biên ở mỗi biên. (a) Dây đàn guitar giữ chặt hai đầu, được gảy rồi thả ra từ trạng thái đứng yên. (b) Thanh đồng ở nhiệt độ phòng, một đầu nhúng vào nước sôi, đầu kia quấn xốp. (c) Nhiệt độ dừng trong bức tường giữa không khí trong phòng và không khí ngoài trời. (d) Thế điện trong hộp kim loại kín có các vách được giữ ở những điện áp cho trước.
:::

::: exercise exr:pde-wall-air {level=2 kind=computation}
Bức tường gạch của @ex:pde-wall, dày \qty{0.20}{m} với $k = \qty{0.72}{W/(m.K)}$, nay có không khí ở cả hai phía. Không khí trong phòng ở \qty{20}{°C} và ngoài trời ở \qty{5}{°C}. Mỗi mặt tuân theo @eq:pde-robin, với $h = \qty{8}{W/(m^2 K)}$ ở trong và $h = \qty{25}{W/(m^2 K)}$ ở ngoài. (a) Chứng tỏ rằng thông lượng dừng là $q = (\qty{15}{K})/R$, với $R = 1/h_\mathrm{in} + L/k + 1/h_\mathrm{out}$. (b) Tìm $q$ và nhiệt độ của hai mặt. (c) So sánh $q$ với \qty{54}{W/m^2} của @ex:pde-wall, và giải thích vì sao nó nhỏ hơn. @fig:pde-exr-wall-air vẽ phân bố này.
:::

::: figure fig:pde-exr-wall-air {fig=f4-06-exr-wall-air width=0.8}
Bức tường của @ex:pde-wall giữa không khí trong phòng ở \qty{20}{°C} và không khí ngoài trời ở \qty{5}{°C}, với $h = \qty{8}{W/(m^2 K)}$ ở trong và \qty{25}{W/(m^2 K)} ở ngoài. Phân bố trong tường (màu nhấn) đi từ \qty{15.8}{°C} tới \qty{6.36}{°C} (các chấm). Tiếp tuyến của nó, kéo dài ra (nét đứt), chạm nhiệt độ không khí (chấm chấm) ở $k/h = \qty{9.0}{cm}$ phía trong và \qty{2.88}{cm} phía ngoài.
:::

::: exercise exr:pde-neumann {level=2 kind=computation}
Tấm nhôm \qty{10}{cm} nhân \qty{10}{cm}, dày \qty{2}{mm}, có hai mặt cách nhiệt. Một bộ đốt nóng đưa \qty{3}{W} vào một cạnh, và \qty{2}{W} thoát ra ở cạnh đối diện. Nhôm có $\rho = \qty{2700}{kg/m^3}$ và $c_p = \qty{900}{J/(kg.K)}$. (a) Chứng tỏ rằng tấm không có trạng thái dừng. (b) Nhiệt độ trung bình của tấm tăng với tốc độ bao nhiêu, theo \unit{K/min}? (c) Bây giờ cho \qty{3}{W} thoát ra ở cạnh đối diện. Trạng thái dừng tồn tại, nhưng các thông lượng không xác định được nó. Cần thêm dữ kiện nào?
:::

::: exercise exr:pde-backward-ripple {level=3 kind=computation}
Phân bố chất màu trong gel, trên $0 \le x \le L$ với hai đầu giữ ở không, đo được là $\sin(\pi x/L) + 0{,}001\sin(10\pi x/L)$. Đó là một chỗ lồi trơn với gợn sóng \qty{0.1}{\%}. (a) Cho phương trình khuếch tán chạy ngược thời gian. Tại $s = Dt/L^2$ nào thì gợn sóng lớn bằng mode chính? (b) Với $L = \qty{2}{cm}$ và $D = \qty{5e-10}{m^2/s}$, thời điểm đó cách đây bao nhiêu giờ? (c) Điều này nói gì về việc tìm phân bố của một giờ trước từ phép đo phân bố hiện nay?
:::

## Sự lan rộng và sóng nhiệt

::: exercise exr:pde-daily-wave {level=2 kind=data}
Cũng trạm ấy còn ghi được sóng theo ngày. @fig:pde-exr-daily cho thấy mùa hè năm 2024 ở Lincoln, từ 1 tháng 6 tới 31 tháng 8, đã trừ đi trung bình của từng ngày. Khớp một hàm cosin theo ngày cho các biên độ \qty{2.62}{K}, \qty{1.045}{K} và \qty{0.69}{K} ở \qty{5}{cm}, \qty{10}{cm} và \qty{20}{cm}. Các đỉnh đến lúc 16,0, 19,0 và 20,6 giờ theo giờ địa phương. (a) Giữa \qty{10}{cm} và \qty{20}{cm}, tìm độ sâu thấm nhiệt của sóng theo ngày từ sự giảm biên độ, rồi từ độ trễ. Tìm $D$ từ mỗi giá trị. (b) Làm lại như vậy giữa \qty{5}{cm} và \qty{10}{cm}. (c) Phép khớp theo năm cho $d = \qty{4.2}{m}$. Nó dự đoán độ sâu thấm nhiệt theo ngày là bao nhiêu? Lớp đất nào phù hợp với nó, và vì sao lớp trên cùng có thể không phù hợp?
:::

::: figure fig:pde-exr-daily {fig=f4-06-exr-daily width=1}
Sóng theo ngày ở Lincoln vào mùa hè năm 2024, nhiệt độ đất theo giờ trừ đi trung bình của từng ngày. Các chấm là trung bình của mỗi giờ theo giờ địa phương ở \qty{5}{cm}, \qty{10}{cm} và \qty{20}{cm}, còn các đường cong là hàm cosin theo ngày khớp được. Biên độ nhỏ dần và đỉnh đến muộn dần theo độ sâu, như sóng theo năm, nhưng trên vài centimét thay vì vài mét.
:::

::: exercise exr:pde-point-release {level=1 kind=computation}
Một xung nhiệt ngắn được đưa vào một thanh đồng mảnh tại $x = 0$, với $D = \qty{1.16e-4}{m^2/s}$. (a) Dùng @eq:pde-kernel để chứng tỏ rằng tại một điểm cố định $x$, nhiệt độ lớn nhất vào thời điểm $t^* = x^2/(2D)$. (b) Tìm $t^*$ tại \qty{10}{cm}. (c) Lúc \qty{1}{ms} và lúc \qty{1}{s}, so nhiệt độ tại \qty{10}{cm} với nhiệt độ ở tâm. Tốc độ vô hạn ở @sec:pde-spreading có quan trọng trong thực tế không?
:::

::: exercise exr:pde-cold-snap {level=2 kind=computation}
Đất ở \qty{5}{°C} khắp nơi có bề mặt bị một đợt rét giữ ở \qty{-5}{°C} từ $t = 0$. Với $D = \qty{5e-7}{m^2/s}$, nhiệt độ là $T = \qty{-5}{°C} + (\qty{10}{K})\,\mathrm{erf}\bigl(z/(2\sqrt{Dt})\bigr)$, vẽ trong @fig:pde-exr-cold-snap. (a) Kiểm tra rằng $T$ thoả điều kiện ở bề mặt và điều kiện đầu. (b) Dùng $\mathrm{erf}(0{,}476936) = 0{,}5$ để tìm độ sâu của \qty{0}{°C} sau một ngày, một tuần và bốn tuần. (c) Băng giá cần bao lâu để xuống tới \qty{1}{m}? (d) Vì sao độ sâu gấp đôi lại cần thời gian gấp bốn?
:::

::: figure fig:pde-exr-cold-snap {fig=f4-06-exr-cold-snap width=1}
Một đợt rét đi xuống lòng đất, với $D = \qty{5e-7}{m^2/s}$. Các phân bố sau một ngày, một tuần và bốn tuần (màu nhấn) đều bắt đầu từ \qty{-5}{°C} ở bề mặt. Các chấm đánh dấu độ sâu của \qty{0}{°C}, ở \qty{0.20}{m}, \qty{0.52}{m} và \qty{1.05}{m}.
:::

::: exercise exr:pde-pipe-depth {level=2 kind=computation}
Dùng mô hình Lincoln ở @fig:pde-ground-wave, với $\bar{T} = \qty{12.9}{°C}$, $A_0 = \qty{11.3}{K}$, $d = \qty{4.2}{m}$ và đỉnh ở bề mặt vào ngày 207. (a) Ở độ sâu nào thì đỉnh theo năm đến muộn ba tháng, và biên độ ở đó là bao nhiêu? (b) Tìm nhiệt độ thấp nhất ở \qty{1}{m} và ngày nó xảy ra. (c) Trong mô hình này, ống nước ở \qty{1}{m} có an toàn trước băng giá không? Mô hình bỏ qua những gì?
:::

## Lưới

::: exercise exr:pde-quadratic-exact {level=1 kind=derivation}
(a) Chứng tỏ rằng sai phân bậc hai của $u = ax^2 + bx + c$ bằng $2a$ với mọi $h$. (b) Chứng tỏ rằng nó cũng chính xác với $u = x^3$. (c) Với $u = x^4$ tại $x = 0$, tìm sai phân bậc hai và so sai số của nó với số hạng $\tfrac{1}{12}h^2u''''$ của @eq:pde-second-difference.
:::

::: exercise exr:pde-jacobi-hand {level=2 kind=computation}
Một tấm vuông có cạnh trên ở \qty{100}{°C} và ba cạnh kia ở \qty{0}{°C}. Đặt nó lên lưới bốn khoảng, như ở @fig:pde-exr-jacobi. (a) Bắt đầu từ \qty{0}{°C} bên trong và làm hai lượt quét Jacobi bằng tay. (b) Tính đối xứng gương để lại sáu ẩn. Viết sáu phương trình của quy tắc năm điểm và giải chúng. (c) Chứng tỏ rằng tâm ở \qty{25}{°C} mà không cần giải, bằng lập luận của @sec:pde-grids.
:::

::: figure fig:pde-exr-jacobi {fig=f4-06-exr-jacobi width=0.6}
Một tấm vuông trên lưới bốn khoảng, với cạnh trên ở \qty{100}{°C} và ba cạnh kia ở \qty{0}{°C}. Quy tắc năm điểm không bao giờ dùng các góc (chấm rỗng). Nhờ đối xứng gương, chín điểm bên trong chỉ mang sáu giá trị, từ $a$ tới $f$.
:::

::: exercise exr:pde-halve-cost {level=2 kind=computation}
Một thanh thép dài \qty{10}{cm}, với $D = \qty{4e-6}{m^2/s}$, được chạy \qty{100}{s} bằng phương pháp hiện với bước ổn định lớn nhất. (a) Tìm bước, số bước và số điểm bên trong với $h = \qty{1}{mm}$ và với $h = \qty{0.5}{mm}$. (b) Công sức tăng bao nhiêu lần, và sai số của @eq:pde-second-difference giảm bao nhiêu lần? (c) Với một tấm phẳng, và với một khối, thừa số đó là bao nhiêu?
:::

::: exercise exr:pde-stability-2d {level=3 kind=derivation}
Phương pháp hiện trên lưới vuông dùng toán tử Laplace năm điểm @eq:pde-five-point: $u_\mathrm{P}^{n+1} = u_\mathrm{P}^n + r\,(u_\mathrm{E}^n + u_\mathrm{W}^n + u_\mathrm{N}^n + u_\mathrm{S}^n - 4u_\mathrm{P}^n)$. (a) Tìm thừa số $g$ cho hình bàn cờ $u_{ij} = (-1)^{i+j}$, dạng tệ nhất trên lưới. (b) Chứng tỏ rằng phương pháp chỉ ổn định khi $r \le 1/4$. (c) Tìm bước lớn nhất cho nhiệt trong nước, $D = \qty{1.43e-7}{m^2/s}$, trên lưới \qty{1}{mm}, và so nó với @ex:pde-grid-step.
:::

::: exercise exr:pde-wave-cfl {level=2 kind=computation}
Một dây đàn guitar dài \qty{0.648}{m} phát nốt E ở \qty{329.63}{Hz}. (a) Tìm tốc độ sóng $c$ từ $f = c/(2L)$. (b) Đặt dây lên lưới 100 khoảng. Tìm bước lớn nhất mà $c\,\Delta t \le h$ cho phép, và số bước trong một giây. (c) Một chu kì của nốt nhạc gồm bao nhiêu bước? (d) Giảm $h$ một nửa. Bước thay đổi thế nào ở đây, và thế nào với phương trình nhiệt?
:::

## Bài thực hành

::: exercise exr:pde-lab-edge {level=3 kind=data}
Dùng kết quả của @lab:pde-dye-spread, $\sigma^2 = \qty{1.14}{mm^2} + (\qty{2.860}{mm^2/h})\,t$. Đỉnh $A_\mathrm{p}$ giảm theo $1/\sigma^2$, nên mép ở @sec:pde-dye-lab là $r_\mathrm{e}^2 = 2\sigma^2\ln(\sigma_*^2/\sigma^2)$. Mức nhạt $A_*$ xác định $\sigma_*$, ở đây khoảng \qty{30}{mm}. (a) Tìm độ rộng $\sigma$ tại đó mép lớn nhất, và $r_\mathrm{e}$ lớn nhất. (b) Khi nào thì điều đó xảy ra? (c) Khi nào mép biến mất, dù thuốc nhuộm vẫn còn đó?
:::
