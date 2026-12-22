---
title: Bài tập
source: content/F3-mathematical-methods-for-physics-i/12-first-order/exercises.md
source_hash: "7f5addb1"
translator: agent
reviewed_by: ""
---

## Tốc độ và phương trình tách biến

::: exercise exr:fod-predict-check {level=1 kind=computation}
Cốc cà phê của @fig:fod-predict, trong một căn phòng ở \qty{20}{°C}, mất một phần ba phần nhiệt độ vượt trên nhiệt độ phòng trong mỗi mười phút. (a) Không dùng logarit, hãy tìm nhiệt độ của cốc ở phút thứ 40 và phút thứ 60. (b) Đường thẳng trong hình tới nhiệt độ phòng ở phút thứ ba mươi. Khi đó phần vượt của cốc còn bằng bao nhiêu lần phần vượt lúc đầu? (c) Khi nào cốc xuống tới \qty{25}{°C}? Hãy so sánh với dự đoán của bạn.
:::

::: exercise exr:fod-classify {level=1 kind=derivation}
Với mỗi phương trình, hãy nói nó là tách biến, tuyến tính, cả hai hay không loại nào, và tìm các nghiệm hằng, nếu có. (a) $\mathrm{d}N/\mathrm{d}t = -\lambda N$. (b) $\mathrm{d}v/\mathrm{d}t = g - cv^2/m$. (c) $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{a})/\tau$ trong một căn phòng ấm lên, với $T_\mathrm{a} = \qty{20}{°C} + bt$ và $b \ne 0$. (d) $\mathrm{d}y/\mathrm{d}t = ty^2$. (e) $\mathrm{d}y/\mathrm{d}t = y + t$. (f) $\mathrm{d}h/\mathrm{d}t = -k\sqrt{h}$.
:::

::: exercise exr:fod-tank {level=2 kind=computation}
Một bể tháo nước theo định luật Torricelli @eq:fod-torricelli với $k = \qty{0.010}{m^{1/2}/s}$, từ độ sâu $h_0 = \qty{0.40}{m}$. (a) Tách biến và tìm $h(t)$, nghiệm mà @sec:fod-rates đã nêu. (b) Khi nào bể cạn, và khi nào độ sâu bằng một nửa $h_0$? (c) Cà phê không bao giờ tới nhiệt độ phòng, nhưng bể cạn sau một thời gian hữu hạn. Tính chất nào của vế phải mỗi phương trình, tại nghiệm hằng, tạo ra sự khác biệt?
:::

::: exercise exr:fod-probe {level=1 kind=data}
Một nhiệt kế que ở nhiệt độ phòng \qty{20}{°C} được đặt vào nước sôi ở \qty{100}{°C} tại $t = 0$, và @fig:fod-exr-probe cho thấy số đọc của nó. Coi đầu đo tuân theo định luật làm nguội, với nước đóng vai trò căn phòng. (a) Đọc trên đồ thị thời điểm số đọc đã đi được 63,2 phần trăm quãng tới \qty{100}{°C}, rồi suy ra hằng số thời gian. (b) Vẽ tiếp tuyến lúc đầu, đọc độ dốc, và tìm hằng số thời gian theo cách thứ hai. (c) Sau khi nhúng đầu đo vào nước bao lâu thì số đọc cách \qty{100}{°C} không quá \qty{0.5}{°C}?
:::

::: figure fig:fod-exr-probe {fig=f3-12-exr-probe width=0.5}
Số đọc của đầu đo của @exr:fod-probe theo thời gian sau khi nó được đặt vào nước sôi, trên một lưới \qty{5}{s} và \qty{10}{°C}.
:::

::: exercise exr:fod-milk {level=2 kind=computation}
Một cốc chứa \qty{200}{g} cà phê ở \qty{80}{°C} trong một căn phòng ở \qty{20}{°C}, và mất một phần ba phần nhiệt độ vượt trên nhiệt độ phòng trong mỗi mười phút. Bạn sẽ thêm \qty{50}{g} sữa lấy từ tủ lạnh, ở \qty{5}{°C}, và uống sau mười phút nữa. Coi nhiệt lượng cần cho mỗi gam mỗi độ của cà phê và sữa là như nhau, và hằng số thời gian không đổi khi thêm sữa. (a) Tìm nhiệt độ lúc bạn uống nếu bạn thêm sữa ngay bây giờ. (b) Tìm nhiệt độ đó nếu bạn thêm sữa ngay trước khi uống. (c) Dùng định luật về tốc độ mất nhiệt để giải thích sự khác biệt. (d) Một cốc chứa nhiều chất lỏng hơn có hằng số thời gian dài hơn. Điều này có thay đổi câu trả lời cho (c) không?
:::

::: exercise exr:fod-radon-counts {level=2 kind=data}
Một máy dò đếm các phân rã của một mẫu radon kín, mỗi lần trong mười phút. Nó đếm được 1250 phân rã lúc đầu và 870 phân rã trong cùng một khoảng đếm \qty{2.00}{d} sau đó. Coi phông bằng không. (a) Tìm hằng số phân rã và chu kì bán rã. (b) Một số đếm $N$ có độ bất định chuẩn $\sqrt{N}$. Tìm độ bất định của $\ln(1250/870)$ và của chu kì bán rã. (c) So sánh với chu kì bán rã của @ex:fod-radon.
:::

::: exercise exr:fod-troposphere {level=3 kind=derivation}
Trong \qty{11}{km} thấp nhất của khí quyển chuẩn, nhiệt độ giảm theo một đường thẳng, $T = T_0 - Lz$ với $T_0 = \qty{288.15}{K}$ và $L = \qty{6.5}{K/km}$ (@fig:fod-pressure b). (a) Giải $\mathrm{d}p/\mathrm{d}z = -Mg\,p/\bigl(RT(z)\bigr)$ với $p(0) = p_0$ và chứng tỏ rằng $p = p_0\,(T/T_0)^{n}$ với $n = Mg/(RL)$. Tìm $n$ với các giá trị của @sec:fod-separable. (b) Tìm $p$ ở \qty{5}{km} và \qty{10}{km}, và so sánh với dữ liệu \qty{54048.3}{Pa} và \qty{26499.9}{Pa} của `ussa1976` và với mô hình đẳng nhiệt ở \qty{288.15}{K}. (c) Chứng tỏ rằng công thức của (a) tiến tới @eq:fod-barometric khi $L \to 0$.
:::

## Phương trình tuyến tính

::: exercise exr:fod-bleeder {level=1 kind=computation}
Tụ điện của một đèn flash máy ảnh, \qty{470}{\micro F} được tích tới \qty{300}{V}, có một điện trở \qty{100}{kΩ} mắc song song, để phóng điện cho tụ khi ngắt nguồn. (a) Tìm hằng số thời gian. (b) Hiệu điện thế cần bao lâu để giảm xuống \qty{30}{V}? (c) Tìm năng lượng $\tfrac12 CV^2$ dự trữ lúc đầu và công suất trên điện trở lúc đầu.
:::

::: exercise exr:fod-house {level=3 kind=derivation}
Trong một đợt nắng nóng mùa hè, không khí bên ngoài một ngôi nhà đóng kín dao động theo $T_\mathrm{out} = 28 + 6\cos\bigl(\omega(t - \qty{15}{h})\bigr)$ theo \unit{°C}, nóng nhất lúc ba giờ chiều, với $\omega = 2\pi/\qty{24}{h}$. Không khí bên trong đi theo nhiệt độ bên ngoài theo định luật làm nguội, $\mathrm{d}T/\mathrm{d}t = -(T - T_\mathrm{out})/\tau$, với $\tau = \qty{6.0}{h}$ (@fig:fod-exr-house). (a) Chứng tỏ rằng nghiệm ổn định là $T = 28 + 6r\cos\bigl(\omega(t - \qty{15}{h}) - \varphi\bigr)$ với $r = 1/\sqrt{1 + (\omega\tau)^2}$ và $\tan\varphi = \omega\tau$. (b) Tìm $r$, $\varphi$ và độ trễ $\varphi/\omega$ của thời điểm nóng nhất bên trong, và nhiệt độ nóng nhất và mát nhất bên trong. (c) Phần quá độ ra sao theo thời gian, và sau hai ngày nó còn lại bao nhiêu?
:::

::: figure fig:fod-exr-house {fig=f3-12-exr-house width=0.8}
Không khí bên ngoài ngôi nhà của @exr:fod-house, dao động giữa \qty{22}{°C} và \qty{34}{°C} mỗi ngày, và không khí bên trong (màu nhấn), dao động quanh cùng một mức giữa, ít hơn và muộn hơn.
:::

::: exercise exr:fod-square {level=2 kind=computation}
Pin của @ex:fod-rc-charge được nối vào vòng trong một giây và ngắt khỏi vòng trong một giây, lặp đi lặp lại (@fig:fod-exr-square). Sau vài chu kì, hiệu điện thế của tụ tăng từ $V_\mathrm{lo}$ tới $V_\mathrm{hi}$ trong mỗi giây có pin và giảm trở lại trong mỗi giây không có pin. (a) Viết @eq:fod-rc-solution cho mỗi đoạn trong hai đoạn, và tìm $V_\mathrm{hi}$ và $V_\mathrm{lo}$. (b) Tìm trung bình của hai giá trị này, và so sánh với một nửa suất điện động. (c) Bắt đầu từ một tụ chưa tích điện, từ đỉnh nào trở đi thì các đỉnh cách $V_\mathrm{hi}$ không quá \qty{0.01}{V}?
:::

::: figure fig:fod-exr-square {fig=f3-12-exr-square width=0.8}
Suất điện động của @exr:fod-square, lần lượt \qty{9.0}{V} và không trong mỗi giây (nét đứt), và hiệu điện thế của tụ (màu nhấn), ổn định thành một dao động đều giữa hai mức (nét chấm).
:::

## Lực cản

::: exercise exr:fod-fog {level=2 kind=computation}
Một giọt sương mù là một quả cầu nước, khối lượng riêng \qty{1000}{kg/m^3} và bán kính \qty{10}{\micro m}, trong không khí có độ nhớt $\eta = \qty{1.8e-5}{Pa.s}$ và khối lượng riêng \qty{1.2}{kg/m^3}. Lực cản lên giọt là $6\pi\eta r v$, và $g = \const{g}$. (a) Tìm tốc độ giới hạn của giọt. (b) Tìm hằng số thời gian của @eq:fod-linear-drag. (c) Nó cần bao lâu để lắng xuống \qty{100}{m} trong không khí đứng yên? (d) Tìm số Reynolds $\rho_\text{kk}v\,(2r)/\eta$ của giọt, và nói xem lực cản tuyến tính có phải là lựa chọn đúng không.
:::

::: exercise exr:fod-skydiver {level=2 kind=computation}
Một người nhảy dù \qty{80}{kg} rơi với tốc độ giới hạn \qty{55}{m/s} và mở dù, sau đó tốc độ giới hạn là \qty{5.0}{m/s}. Coi lực cản là bậc hai và $g = \const{g}$, và coi như dù mở ngay lập tức. (a) Tìm hằng số cản $c$ trước và sau. (b) Chứng tỏ rằng $v = v_\mathrm{t}\coth(gt/v_\mathrm{t} + x_0)$ là nghiệm của @eq:fod-quadratic-drag với $v > v_\mathrm{t}$. Tìm $x_0$ khi lúc đầu tốc độ là \qty{55}{m/s}, và thời gian để chậm lại tới \qty{6.0}{m/s}. (c) Tìm độ lớn của gia tốc hãm ngay sau khi mở dù, theo đơn vị $g$. Kết quả này nói gì về cách một chiếc dù phải mở?
:::

## Giải bằng máy tính

::: exercise exr:fod-euler-hand {level=1 kind=computation}
Hãy đi ba bước Euler với $h = \qty{0.05}{s}$ cho tờ giấy lọc của @ex:fod-filter, @eq:fod-quadratic-drag với $v_\mathrm{t} = \qty{1.20}{m/s}$ và $g = \const{g}$, từ trạng thái nghỉ. So sánh mỗi giá trị với @eq:fod-tanh. Vì sao ở đây chuỗi nằm trên đường cong, trong khi với cà phê của @fig:fod-euler-steps nó nằm dưới?
:::

::: exercise exr:fod-heun-order {level=3 kind=derivation}
(a) Với $\mathrm{d}y/\mathrm{d}t = -y/\tau$, chứng tỏ rằng một bước của phương pháp Euler cải tiến @eq:fod-heun nhân $y$ với $1 - x + x^2/2$, với $x = h/\tau$. (b) So sánh với chuỗi của $e^{-x}$, @eq:ser-exp, và tìm sai số của một bước tới bậc thấp nhất theo $x$. (c) Giải thích vì sao sai số tại một thời điểm cố định có cỡ $h^2$. (d) Kiểm tra (b) với cà phê của @ex:fod-euler-error và $h = \qty{3}{min}$. (e) Với những $x$ nào thì chuỗi giảm, và chuỗi có thể đổi dấu qua lại không?
:::

::: exercise exr:fod-stable {level=2 kind=computation}
Một chương trình tính nhiệt độ cà phê của @ex:fod-coffee trong một giờ, và cả số đọc của một đầu đo nhúng trong cà phê, đại lượng tuân theo $\mathrm{d}T_\mathrm{p}/\mathrm{d}t = -(T_\mathrm{p} - T)/\tau_\mathrm{p}$ với $\tau_\mathrm{p} = \qty{7.5}{s}$. Chương trình dùng phương pháp Euler với một bước $h$ chung cho cả hai. (a) Bước dài nhất để một sai số trong số đọc của đầu đo không tăng là bao nhiêu, và bước dài nhất để nó không dao động là bao nhiêu? (b) Một giờ cần bao nhiêu bước với bước ổn định dài nhất? (c) Với $h = \qty{1}{min}$, một sai số trong số đọc của đầu đo tăng bao nhiêu lần sau mỗi bước, và sau mười bước? (d) Nếu chỉ có cà phê thì có thể dùng các bước dài nhiều phút. Vậy điều gì quyết định bước?
:::

## Giới hạn và bài thực hành

::: exercise exr:fod-convection {level=3 kind=derivation}
Một chiếc cốc chỉ mất nhiệt bằng đối lưu tự nhiên tuân theo @eq:fod-convection. (a) Tách biến và chứng tỏ rằng $\Delta = \Delta_0\,(1 + t/(4\tau_0))^{-4}$. (b) Với $\Delta_0 = \qty{60}{°C}$ và $\tau_0 = \qty{20}{min}$, tìm các thời điểm mà phần vượt bằng \qty{30}{°C}, \qty{15}{°C} và \qty{7.5}{°C}, và ba thời gian giảm một nửa. (c) Chứng tỏ rằng mỗi thời gian giảm một nửa dài gấp $2^{1/4}$ lần thời gian ngay trước. (d) So sánh phần vượt ở \qty{60}{min} với phần vượt theo định luật Newton với $\tau = \tau_0$, và giải thích vì sao chiếc cốc mất nhiệt bằng đối lưu tự nhiên ấm hơn ở mọi thời điểm sau lúc bắt đầu.
:::

::: exercise exr:fod-two-mugs {level=2 kind=data}
Một chiếc cốc thứ hai, giống chiếc cốc của @lab:fod-cooling-mug nhưng được đậy một chiếc đĩa lót làm nắp, trong cùng căn phòng ở \qty{21.4}{°C}, cho các số đọc mô phỏng \qty{78.0}{°C}, \qty{65.5}{°C}, \qty{55.7}{°C}, \qty{48.1}{°C} và \qty{42.2}{°C} tại các phút 0, 10, 20, 30 và 40. (a) Tìm hằng số thời gian từ mỗi cặp số đọc liền nhau. (b) Tìm hằng số đó cho chiếc cốc để hở của bài thực hành, từ các số đọc tại phút 0 và 10, rồi từ các số đọc tại phút 30 và 40. (c) Nắp đậy thay đổi điều gì, và điều đó nói gì về sự bay hơi? (d) Khi nào mỗi chiếc cốc xuống tới \qty{50}{°C}?
:::

::: exercise exr:fod-room-error {level=2 kind=computation}
Trong @lab:fod-cooling-mug, giả sử nhiệt độ phòng bị đọc thành \qty{22.4}{°C}, cao hơn giá trị đúng \qty{1.0}{°C}. (a) Điều đó làm $\ln(T - T_\mathrm{a})$ thay đổi bao nhiêu tại các phút 0, 20 và 40? (b) Từ (a), ước lượng độ dốc mới của đường thẳng qua các phút từ 20 đến 40 và hằng số thời gian tương ứng. (c) Sai số này làm đồ thị logarit cong về phía nào, và làm sao phân biệt nó với sự bay hơi?
:::
