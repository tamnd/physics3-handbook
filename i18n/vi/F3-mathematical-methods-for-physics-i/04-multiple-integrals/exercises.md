---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/exercises.md
source_hash: "b620cb1b"
translator: agent
reviewed_by: ""
---

## Tấm phẳng và tọa độ cực

::: exercise exr:mul-predict-check {level=1 kind=computation}
Quay lại bốn vật của @fig:mul-predict, trên con dốc của @ex:mul-rolling-race. (a) Theo bảo toàn năng lượng, $Mgd\sin\alpha = \tfrac12 (1 + \beta) M v_\mathrm{cm}^2$ ở cuối dốc. Tìm tốc độ của mỗi vật ở đó. (b) Tìm tốc độ và thời gian của một khối trượt xuống không ma sát. (c) Một ống thép có đường kính trong \qty{45}{mm} và đường kính ngoài \qty{50}{mm}. Dùng @eq:mul-pipe tìm hệ số của ống, rồi tìm thời gian lăn của nó. So sánh với các dự đoán của bạn.
:::

::: exercise exr:mul-phone-plate {level=1 kind=derivation}
(a) Chứng tỏ bằng @eq:mul-plate-inertia rằng một tấm đồng chất có các cạnh $a$ và $b$ có $I = M(a^2 + b^2)/12$ đối với trục vuông góc với tấm đi qua tâm của nó. (b) Chứng tỏ rằng các mômen đối với hai trục nằm trong mặt tấm đi qua tâm, song song với các cạnh, cộng lại bằng $I$ này. (c) Một điện thoại gần giống một tấm có $M = \qty{0.19}{kg}$, $a = \qty{147}{mm}$ và $b = \qty{71.5}{mm}$. Tìm ba mômen quán tính của nó. Quay điện thoại quanh trục nào là dễ nhất?
:::

::: exercise exr:mul-swap-order {level=2 kind=derivation}
Miền giữa các đường cong $v = u^2$ và $v = u$, với $0 \le u \le 1$, là một hình thấu kính của các số thuần túy (@fig:mul-exr-lens). (a) Tìm diện tích của nó dưới dạng một tích phân lặp theo cả hai thứ tự, với các cận của mỗi thứ tự. (b) Tìm trọng tâm của nó. (c) Tích phân $\int_0^1\int_u^1 e^{v^2}\,\mathrm{d}v\,\mathrm{d}u$ không thể tính theo thứ tự này, vì không viết được nguyên hàm của $e^{v^2}$ bằng các hàm phổ thông. Đổi thứ tự, và tính nó.
:::

::: figure fig:mul-exr-lens {fig=f3-04-exr-lens width=0.6}
Hình thấu kính giữa $v = u^2$ và $v = u$ với $0 \le u \le 1$ (tô đậm). Một dải dọc chạy từ $u^2$ đến $u$, một dải ngang (nét đứt) từ $v$ đến $\sqrt{v}$. Trọng tâm ở $(0{,}5;\ 0{,}4)$ (chấm màu nhấn).
:::

::: exercise exr:mul-sector {level=2 kind=derivation}
Một tấm đồng chất có dạng một hình quạt của một đĩa bán kính $R$, giữa các góc $-\alpha$ và $\alpha$ quanh trục $x$ (@fig:mul-exr-sector). (a) Chứng tỏ trong tọa độ cực rằng khối tâm của nó nằm trên trục $x$ tại $x_\mathrm{cm} = 2R\sin\alpha/(3\alpha)$. (b) Kiểm tra nó với @ex:mul-half-disc, và tìm các giá trị của nó khi $\alpha \to 0$ và tại $\alpha = \pi$. (c) Khối tâm của một phần tám chiếc bánh pizza bán kính \qty{15}{cm} cách đầu nhọn bao xa?
:::

::: figure fig:mul-exr-sector {fig=f3-04-exr-sector width=0.7}
(a) Một hình quạt của một đĩa bán kính $R$ với nửa góc ở tâm $\alpha$, và khối tâm của nó trên trục đối xứng (chấm màu nhấn). (b) Khoảng cách $x_\mathrm{cm}/R = 2\sin\alpha/(3\alpha)$ theo $\alpha$ từ 0 đến $\pi$: nó bắt đầu ở $\tfrac23$, đi qua $4/(3\pi) = 0{,}424$ tại $\pi/2$ (nửa hình tròn, chấm) và đạt 0 tại $\pi$ (cả đĩa).
:::

::: exercise exr:mul-high-jump {level=1 kind=estimation}
Một vận động viên nhảy cao vượt qua xà với cơ thể uốn cong thành vòm trên xà. Hãy mô hình hóa cơ thể như một thanh đồng chất chiều dài $\ell = \qty{1.8}{m}$ uốn thành một cung tròn có điểm giữa vừa vượt qua xà (@fig:mul-exr-high-jump). (a) Chứng tỏ rằng một sợi dây uốn thành một cung bán kính $R$ giữa các góc $-\alpha$ và $\alpha$ có khối tâm cách tâm đường tròn $R\sin\alpha/\alpha$. (b) Với một nửa đường tròn, khối tâm ở dưới xà bao xa? (c) Với một cung $120^\circ$ thì sao? Tại sao tư thế uốn vòm giúp ích cho vận động viên?
:::

::: figure fig:mul-exr-high-jump {fig=f3-04-exr-high-jump width=0.8}
Một cơ thể dài \qty{1.8}{m} uốn qua xà thành một nửa đường tròn bán kính \qty{0.573}{m} (nét liền) và thành một cung $120^\circ$ bán kính \qty{0.859}{m} (nét đứt). Khối tâm của chúng (các chấm màu nhấn) ở dưới đỉnh cung \qty{0.208}{m} và \qty{0.149}{m}.
:::

::: exercise exr:mul-parallel-axis {level=2 kind=derivation}
(a) Một tấm có mômen quán tính $I_\mathrm{cm}$ đối với một trục đi qua khối tâm của nó. Dời trục đi một khoảng $d$ trong @eq:mul-plate-inertia, và chứng tỏ rằng $I = I_\mathrm{cm} + Md^2$. (b) Tìm mômen quán tính của một đĩa đồng chất đối với một trục song song đi qua vành đĩa. (c) Một cánh cửa khối lượng \qty{25}{kg} và bề rộng $\ell = \qty{0.90}{m}$ quay trên các bản lề của nó. Tìm mômen quán tính của nó, và so sánh với giá trị đối với một trục thẳng đứng đi qua điểm giữa của nó.
:::

::: exercise exr:mul-hatch {level=2 kind=context}
Một cửa sập tròn bán kính $a = \qty{0.30}{m}$ đóng một lỗ trên thành thẳng đứng của một bể nước. Tâm của nó ở độ sâu $H = \qty{2.0}{m}$, và nước có $\rho = \qty{1000}{kg/m^3}$. Ở độ sâu $z$, nước gây thêm áp suất $\rho g z$. (a) Chứng tỏ rằng lực của nước là $F = \rho g H \pi a^2$, như thể toàn bộ cửa sập nằm ở tâm của nó, và tính lực đó. (b) Chứng tỏ rằng lực tác dụng ở độ sâu $H + a^2/(4H)$, gọi là tâm áp lực. (c) Cửa sập có bản lề ở trên và khóa ở dưới. Khóa phải giữ một lực bằng bao nhiêu?
:::

## Khối và tọa độ cầu

::: exercise exr:mul-atmosphere {level=1 kind=estimation}
Khối lượng riêng của không khí giảm theo độ cao $z$ như $\rho = \rho_0 e^{-z/H}$, với $\rho_0 = \qty{1.2}{kg/m^3}$ và $H = \qty{8.4}{km}$. (a) Tìm khối lượng của khí quyển bằng @eq:mul-shell-element, lấy $R + z \approx R$ với $R = \const{R_E_mean}$. (b) Không khí ép lên mặt đất với áp suất \const{atm}, chính là trọng lượng của nó trên một đơn vị diện tích. Từ đó tìm khối lượng, và so sánh. (c) Hiệu chỉnh do $R + z$ lớn bao nhiêu?
:::

::: exercise exr:mul-hemisphere {level=2 kind=derivation}
(a) Chứng tỏ bằng @eq:mul-spherical-element rằng diện tích của một mặt cầu giữa hai mặt phẳng ở các độ cao $z$ và $z + \Delta z$ là $2\pi R\,\Delta z$, như nhau ở mọi độ cao. (b) Dùng kết quả đó để tìm khối tâm của một vỏ bán cầu mỏng đồng chất, và so sánh với nửa quả cầu đặc của @chk:mul-triple. (c) Phần nào của bề mặt Trái Đất nằm giữa hai chí tuyến, ở $23{,}44^\circ$, phía bắc vĩ tuyến $30^\circ$ B, và phía bắc vòng Bắc Cực, ở $66{,}56^\circ$ B? Coi Trái Đất là một mặt cầu.
:::

::: exercise exr:mul-gauss-3d {level=2 kind=derivation}
(a) Tìm $\iiint e^{-(x^2 + y^2 + z^2)/a^2}\,\mathrm{d}V$ trên toàn không gian dưới dạng một tích của ba tích phân, bằng @eq:mul-gauss-value. (b) Tính cùng tích phân đó theo các vỏ cầu, và từ hai kết quả tìm $\int_0^\infty r^2 e^{-r^2/a^2}\,\mathrm{d}r$. (c) Phần bên trong quả cầu $r < a$ chiếm bao nhiêu trong tích phân?
:::

::: exercise exr:mul-wheel {level=2 kind=context}
Một bánh xe đạp có một vành \qty{0.45}{kg} ở bán kính \qty{0.30}{m} và một lốp \qty{0.35}{kg} ở \qty{0.33}{m}. Nó có 32 nan hoa, mỗi nan \qty{6.0}{g}, chạy từ \qty{0.02}{m} đến \qty{0.30}{m}, và một moay-ơ \qty{0.30}{kg}, là một hình trụ bán kính \qty{0.025}{m}. Nó lăn trên mặt đất với bán kính \qty{0.34}{m}. (a) Tìm khối lượng, mômen quán tính và hệ số của nó. (b) Chuyển động lăn thêm $\tfrac12 (I/R^2) v_\mathrm{cm}^2$ vào động năng, như thể mỗi bánh xe mang thêm khối lượng $I/R^2$. So sánh khối lượng đó của cả hai bánh với một người đi xe cùng chiếc xe nặng \qty{80}{kg}. (c) Bớt một gam ở lốp có lợi gấp mấy lần bớt một gam ở khung xe?
:::

::: exercise exr:mul-rolling-friction {level=2 kind=context}
Một vật lăn không trượt chỉ khi lực ma sát mà nó cần, $F = \beta Mg\sin\alpha/(1 + \beta)$ theo @sec:mul-cylindrical-spherical, không vượt quá $\mu Mg\cos\alpha$, trong đó $\mu$ là hệ số ma sát nghỉ. (a) Chứng tỏ rằng con dốc dốc nhất mà trên đó vật còn lăn có $\tan\alpha = \mu(1 + \beta)/\beta$. (b) Tìm con dốc đó cho vành, vỏ cầu, đĩa và quả cầu với $\mu = 0{,}30$. (c) Tại sao vành trượt trước tiên?
:::

::: exercise exr:mul-two-cylinders {level=3 kind=derivation}
Hai hình trụ đặc bán kính $R$ có các trục cắt nhau vuông góc. Tìm thể tích phần chung của chúng, và so sánh nó với hình lập phương cạnh $2R$ bao quanh nó và với quả cầu bán kính $R$ nằm bên trong nó.
:::

## Phép đổi tọa độ và Trái Đất

::: exercise exr:mul-hyperbola-map {level=2 kind=derivation}
Miền thuộc góc phần tư thứ nhất nằm giữa các hyperbol $xy = \ell^2$ và $xy = 4\ell^2$ và giữa các đường thẳng $y = x$ và $y = 4x$ có các cạnh cong (@fig:mul-exr-hyperbolas). (a) Ánh xạ $u = xy/\ell^2$, $v = y/x$ biến nó thành một hình chữ nhật. Hình chữ nhật nào? (b) Tìm $\partial(u, v)/\partial(x, y)$, và từ đó tìm $\lvert J \rvert$ của @eq:mul-jacobian như một hàm của $u$ và $v$. (c) Tìm diện tích của miền.
:::

::: figure fig:mul-exr-hyperbolas {fig=f3-04-exr-hyperbolas width=0.8}
(a) Miền giữa các hyperbol $xy = \ell^2$ và $xy = 4\ell^2$ và các đường thẳng $y = x$ và $y = 4x$ (tô đậm), theo đơn vị $\ell$, với vài đường cong $u$ không đổi và $v$ không đổi. (b) Ảnh của nó, hình chữ nhật $1 \le u \le 4$, $1 \le v \le 4$. Diện tích của miền là $\tfrac32\ln 4\,\ell^2 = 2{,}079\,\ell^2$.
:::

::: exercise exr:mul-ellipsoid {level=1 kind=computation}
(a) Kéo giãn quả cầu đơn vị theo các thừa số $a$, $b$ và $c$ dọc theo ba trục, như trong @eq:mul-stretch, và chứng tỏ rằng ellipsoid có các bán trục $a$, $b$ và $c$ có thể tích $4\pi abc/3$. (b) Ellipsoid WGS 84 của Trái Đất có $a = b = \qty{6378137}{m}$ và bán trục cực $c = a(1 - f)$, với độ dẹt $f = 1/298{,}257223563$ [@nima2000]. Tìm thể tích của nó và bán kính của quả cầu có cùng thể tích, và so sánh với bán kính trung bình $(2a + c)/3$.
:::

::: exercise exr:mul-earth-spin {level=1 kind=context}
Lấy $M = \const{GM_E}/\const{G}$, $\beta = 0{,}3307$, $R = \const{R_E_mean}$ và $\omega = \qty{7.292115e-5}{rad/s}$ [@petit2010] cho Trái Đất. (a) Tìm mômen động lượng $L = I\omega$ và động năng quay $K = \tfrac12 I\omega^2$ của nó. (b) Với một Trái Đất đồng chất, $K$ sẽ lớn bao nhiêu? (c) So sánh $K$ với động năng của Trái Đất trên quỹ đạo của nó, với tốc độ $\sqrt{\const{GM_sun}/\const{au}}$. (d) Thủy triều làm sự quay chậm lại. Trái Đất mất bao nhiêu năng lượng khi ngày của nó, $T = \qty{86164}{s}$, dài thêm \qty{1}{ms}?
:::

::: exercise exr:mul-shell-potential {level=3 kind=derivation}
Một vỏ cầu mỏng đồng chất khối lượng $M$ và bán kính $R$ hút một điểm ở khoảng cách $r$ đến tâm của nó. Cắt vỏ cầu thành các vành quanh đường thẳng nối tâm với điểm đó; $\ell$ là khoảng cách từ điểm đến một vành (@fig:mul-exr-shell-potential). Chứng tỏ rằng thế năng trên một đơn vị khối lượng, $\Phi = -G\int \mathrm{d}m/\ell$, bằng $-GM/r$ bên ngoài vỏ cầu và $-GM/R$ bên trong nó. Sau đó tìm trường bên trong một quả cầu đồng chất, và thời gian một hòn đá rơi qua một đường hầm dọc theo một đường kính của một Trái Đất đồng chất rồi quay về.
:::

::: figure fig:mul-exr-shell-potential {fig=f3-04-exr-shell-potential width=0.85}
(a) Một vỏ cầu bán kính $R$ cắt thành các vành quanh trục đi qua điểm P; một vành ở góc $\theta$ cách P một khoảng $\ell$. (b) Thế năng trên một đơn vị khối lượng theo đơn vị $GM/R$, theo $r/R$ từ 0 đến 4: bằng $-1$ bên trong vỏ cầu và $-R/r$ bên ngoài (màu nhấn), với một điểm gãy tại $r = R$.
:::

## Số liệu và tính toán

::: exercise exr:mul-lab-cm {level=2 kind=data}
Dùng các số đọc mô phỏng của @lab:mul-cardboard, hoặc số đọc của chính bạn. (a) Từ các lỗ và các dấu, tìm điểm mà các đường 1 và 2 cắt nhau. (b) Tìm trung bình của ba giao điểm và độ bất định chuẩn của nó. (c) Giả sử tấm bìa dày hơn ở bên phải, với khối lượng trên một đơn vị diện tích $\sigma = \sigma_0 (1 + 0{,}05\,x/\ell)$ và $\ell = \qty{24.0}{cm}$. Khối tâm dời đi bao nhiêu? Phép treo có phát hiện được điều đó không? Phép đếm thì sao? (d) Tại sao không nên đục lỗ gần khối tâm?
:::

::: exercise exr:mul-prem-shells {level=2 kind=data}
Tệp `prem-profile.csv` của bộ dữ liệu `prem` cho khối lượng riêng của PREM cứ mỗi \qty{10}{km}, với hai hàng ở mỗi ranh giới. (a) Tìm khối lượng, mômen quán tính và hệ số của Trái Đất bằng quy tắc hình thang, và so sánh với @ex:mul-earth-mass. (b) Tìm bán kính của quả cầu chứa một nửa khối lượng, và so sánh với một Trái Đất đồng chất. (c) Lặp lại (a) với các hàng cách nhau \qty{100}{km} và hàng ở mặt đất, trước hết không có các hàng thêm ở các ranh giới và sau đó có chúng. Giải thích sự khác nhau.
:::

::: exercise exr:mul-go-disc {level=2 kind=computation}
Hệ số của một đĩa đồng chất, $\tfrac12$, là trung bình của $(r/R)^2$ trên đĩa. Viết một chương trình tìm nó theo ba cách, cho một đĩa bán kính 1. (a) Đặt một lưới $n$ nhân $n$ ô vuông lên hình vuông $-1 \le x, y \le 1$, và lấy trung bình $r^2$ trên các tâm ô nằm trong đĩa, với $n = 10$, 100 và 1000. (b) Gieo $N$ điểm ngẫu nhiên vào cùng hình vuông đó và lấy trung bình $r^2$ trên các điểm rơi vào đĩa, với $N$ từ 100 đến $10^7$. Sai số giảm theo $N$ như thế nào? So sánh với lưới ở cùng số điểm (@fig:mul-exr-grid-mc). (c) Cộng $n$ vành mỏng có bề rộng bằng nhau, mỗi vành lấy ở bán kính giữa của nó. Chứng tỏ rằng kết quả là $\tfrac12 - 1/(4n^2)$.
:::

::: figure fig:mul-exr-grid-mc {fig=f3-04-exr-grid-mc width=0.8}
Sai số của hệ số của một đĩa theo số điểm, từ $10^2$ đến $10^7$, trên các trục lôgarit. Lưới (các chấm, nét liền) giảm từ $8{,}0 \times 10^{-3}$ ở 100 điểm xuống $3{,}7 \times 10^{-5}$ ở $10^6$ và $1{,}9 \times 10^{-6}$ ở $10^7$. Sự giảm này không đều: một lưới mịn hơn hay thô hơn một chút có thể sai nhiều hơn vài lần, vì các ô ở mép lọt vào hay ra khỏi đĩa theo từng bước nhảy. Các điểm ngẫu nhiên (các vòng tròn rỗng, căn quân phương của 20 lần chạy) giảm dọc theo đường nét đứt $0{,}326/\sqrt{N}$ (màu nhấn), từ $3{,}4 \times 10^{-2}$ xuống $9{,}7 \times 10^{-5}$.
:::

::: exercise exr:mul-card-pendulum {level=2 kind=context}
Tấm bìa của @lab:mul-cardboard dao động trên cái ghim qua lỗ C. Một vật dao động trên một cái ghim cách khối tâm của nó một khoảng $d$ có chu kì $T = 2\pi\sqrt{I/(Mgd)}$ với các dao động nhỏ, trong đó $I$ lấy đối với ghim. (a) Tìm $I_\mathrm{cm}/M$ của tấm bìa đối với khối tâm của nó, coi vết khoét là một khối lượng âm và dùng quy tắc của @exr:mul-parallel-axis. (b) Tìm chu kì đối với lỗ C. (c) Tìm chu kì của hình chữ nhật chưa cắt đối với cùng điểm đó. (d) Với $d$ nào thì chu kì ngắn nhất?
:::
