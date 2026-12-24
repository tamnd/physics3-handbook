---
title: Bài tập
source: content/T1-thermal-physics/12-phase-equilibria/exercises.md
source_hash: "6050e364"
translator: agent
reviewed_by: ""
---

## Các pha và bản đồ của chúng

::: exercise exr:phs-read-water {level=1 kind=data}
Dùng @fig:phs-water-diagram và các giá trị trong @sec:phs-phases. (a) Pha nào của nước là bền ở \qty{0}{°C} và \qty{100}{Pa}, ở \qty{25}{°C} và \qty{1}{kPa}, và ở \qty{25}{°C} và \qty{10}{kPa}? (b) Một khối nước đá ở \qty{-20}{°C} nằm trong một buồng có áp suất được hạ chậm từ \qty{1}{kPa}. Nó bắt đầu biến thành hơi ở áp suất nào, và nó có tan trước không? (c) Vì sao trên \qty{647.096}{K} không có chất lỏng ở bất kì áp suất nào?
:::

::: exercise exr:phs-freeze-dry {level=2 kind=context}
Cà phê hoà tan và thức ăn cho các chuyến bay vào vũ trụ thường được sấy đông khô. Thức ăn được làm đông tới \qty{-30}{°C}, rồi áp suất trong buồng được hạ xuống để nước đá biến thành hơi mà không tan. Ở \qty{-30}{°C}, nước đá cân bằng với hơi ở \qty{38.0}{Pa} [@iapws2011]. (a) Phải giữ buồng dưới áp suất nào? (b) Vì sao áp suất này phải nằm dưới điểm ba của nước? (c) Vì sao thức ăn giữ hình dạng và hương vị tốt hơn thức ăn được sấy nóng?
:::

::: exercise exr:phs-co2-cylinder {level=2 kind=computation}
Một bình \qty{1.00}{L} được nạp \qty{0.600}{kg} cacbon điôxit. Dùng các giá trị NIST trên đường bão hoà [@lemmon2026]. Ở \qty{293}{K}, số liệu cho chất lỏng \qty{774.98}{kg/m^3} và hơi \qty{193.03}{kg/m^3}. Ở \qty{303}{K}, số liệu cho \qty{599.86}{kg/m^3} và \qty{339.00}{kg/m^3}. (a) Tìm thể tích chất lỏng ở \qty{293}{K}. (b) Bình bị để trong một chiếc xe hơi nóng lên tới \qty{303}{K}. Chứng tỏ rằng khi đó chất lỏng chiếm đầy cả bình. (c) Trên \qty{304.13}{K} bình chứa gì, và khi đó điều gì quyết định áp suất của nó? Vì sao quy định chỉ cho phép khoảng \qty{0.7}{kg} cacbon điôxit trong mỗi lít của bình?
:::

## Điều kiện cân bằng

::: exercise exr:phs-steam-g {level=1 kind=data}
Ở \qty{473.15}{K}, số liệu NIST cho $h_\mathrm{l} = \qty{852.27}{kJ/kg}$, $s_\mathrm{l} = \qty{2.3305}{kJ/(kg.K)}$, $h_\mathrm{v} = \qty{2792.0}{kJ/kg}$ và $s_\mathrm{v} = \qty{6.4302}{kJ/(kg.K)}$ [@lemmon2026]. (a) Tìm năng lượng Gibbs của một kilôgam mỗi pha, và so sánh chúng. (b) Tìm $h_\mathrm{v} - h_\mathrm{l}$ và $T(s_\mathrm{v} - s_\mathrm{l})$, và cho biết vì sao chúng khớp nhau.
:::

::: exercise exr:phs-phase-rule {level=2 kind=derivation}
(a) Viết các điều kiện để nước đá Ih, nước đá III và nước lỏng cùng cân bằng. Chứng tỏ rằng chúng ấn định cả nhiệt độ lẫn áp suất. Các phương trình IAPWS đặt điểm này ở \qty{251.165}{K} và \qty{208.566}{MPa} [@iapws2011]. (b) Nước muối và nước đá là hai pha của hai chất. Theo $F = C - P + 2$, có bao nhiêu biến tự do? (c) Nước đá và nước tinh khiết ở áp suất không khí chỉ nằm cạnh nhau ở một nhiệt độ. Dùng (b) giải thích vì sao nước đá và nước muối có thể nằm cạnh nhau ở mọi nhiệt độ từ \qty{0}{°C} xuống khoảng \qty{-21}{°C}.
:::

::: exercise exr:phs-dew {level=2 kind=computation}
Một căn phòng ở \qty{25}{°C} có độ ẩm tương đối 80 %, và ở đó $p_\mathrm{s} = \qty{3169.9}{Pa}$. (a) Tìm $\mu_\mathrm{v} - \mu_\mathrm{l}$ cho một vũng nước trong phòng này. (b) Một cốc nước đá có mặt ngoài ở \qty{15}{°C}, nơi $p_\mathrm{s} = \qty{1705.8}{Pa}$ [@lemmon2026]. Tìm $\mu_\mathrm{v} - \mu_\mathrm{l}$ tại mặt ấy, với hơi của căn phòng. (c) Cái gì đọng trên cốc, và vì sao?
:::

## Độ dốc của một đường

::: exercise exr:phs-cooker {level=1 kind=computation}
Một nồi áp suất giữ nước bên trong ở \qty{120}{°C}. (a) Dùng @eq:bol-cc từ nhiệt độ sôi thường, $T_1 = \qty{373.124}{K}$ và $p_1 = \qty{101.325}{kPa}$, với $L_\mathrm{v} = \qty{2256.4}{kJ/kg}$, để tìm áp suất bên trong. (b) Số liệu cho \qty{198.67}{kPa} [@lemmon2026]. Tìm sai số phần trăm của (a). (c) Áp suất bên trong lớn hơn áp suất không khí bên ngoài bao nhiêu?
:::

::: exercise exr:phs-mountain-estimate {level=1 kind=estimation}
Gần \qty{100}{°C}, đường áp suất hơi của nước tăng \qty{3.62}{kPa} cho mỗi kelvin. (a) Ước lượng nhiệt độ sôi ở Đà Lạt, nơi áp suất là \qty{84.56}{kPa}. (b) Số liệu cho \qty{94.98}{°C}. Ước lượng của bạn cao hơn hay thấp hơn số liệu, và vì sao?
:::

::: exercise exr:phs-sublimation-slope {level=2 kind=computation}
Ở điểm ba của nước, ẩn nhiệt nóng chảy gần bằng \qty{333.43}{kJ/kg}, giá trị của nó ở áp suất không khí [@feistel2006]. Ẩn nhiệt hoá hơi là \qty{2500.9}{kJ/kg} [@wagner2002]. (a) Chứng tỏ rằng ẩn nhiệt thăng hoa ở đó bằng tổng của hai ẩn nhiệt ấy. (b) Coi hơi là lí tưởng và bỏ qua thể tích của chất rắn và chất lỏng. Tìm độ dốc của đường thăng hoa và của đường hơi tại điểm ba. (c) Đường nào dốc hơn, và gấp bao nhiêu lần? Giải thích chỗ gãy của @fig:phs-water-diagram tại điểm T.
:::

::: exercise exr:phs-co2-latent {level=2 kind=data}
Số liệu NIST cho áp suất hơi của cacbon điôxit là \qty{3.4713}{MPa} ở \qty{273}{K} và \qty{4.4855}{MPa} ở \qty{283}{K}. Ở \qty{278}{K}, số liệu cho chất lỏng \qty{897.02}{kg/m^3}, hơi \qty{114.07}{kg/m^3}, và $h_\mathrm{v} - h_\mathrm{l} = \qty{215.48}{kJ/kg}$ [@lemmon2026]. Khối lượng mol là \qty{0.0440098}{kg/mol}. (a) Tìm ẩn nhiệt từ hai áp suất bằng dạng lí tưởng @eq:bol-cc. (b) Tìm nó bằng @eq:phs-clapeyron và hai khối lượng riêng. (c) Vì sao ở đây dạng lí tưởng sai nhiều đến thế, trong khi nó dùng tốt cho nước ở \qty{85}{°C}?
:::

::: exercise exr:phs-kirchhoff {level=3 kind=derivation}
Ẩn nhiệt của nước giảm khi nhiệt độ tăng. (a) Với một pha, chứng tỏ rằng $\mathrm{d}h = c_p\,\mathrm{d}T + [v - T(\partial v/\partial T)_p]\,\mathrm{d}p$, nhờ @eq:mxr-ds-dp. (b) Áp dụng (a) cho hai pha dọc theo đường, và chứng tỏ rằng
$$ \frac{\mathrm{d}L}{\mathrm{d}T} = \Delta c_p + \left[\Delta v - T\,\Delta\left(\frac{\partial v}{\partial T}\right)_p\right]\frac{\mathrm{d}p}{\mathrm{d}T} . $$
(c) Với hơi lí tưởng và chất lỏng có thể tích nhỏ, chứng tỏ rằng biểu thức trong ngoặc vuông gần bằng không, nên $\mathrm{d}L/\mathrm{d}T \approx c_{p,\mathrm{v}} - c_{p,\mathrm{l}}$. (d) Ở \qty{373.15}{K}, $c_{p,\mathrm{v}} = \qty{2.0800}{kJ/(kg.K)}$ và $c_{p,\mathrm{l}} = \qty{4.2157}{kJ/(kg.K)}$ [@lemmon2026]. So sánh (c) với độ dốc $\lambda = \qty{-2.65}{kJ/(kg.K)}$ của @sec:phs-clapeyron, và cho biết chênh lệch đến từ đâu.
:::

## Nước đá dưới áp suất

::: exercise exr:phs-thomson {level=1 kind=computation}
Năm 1850, William Thomson nén một hỗn hợp nước đá và nước tới 16,8 atmôtphe, tức \qty{1.702}{MPa}. Một năm trước đó, anh trai ông là James đã dự đoán độ giảm của nhiệt độ nóng chảy. (a) Dùng @eq:phs-melt-slope để dự đoán độ giảm ấy. (b) Thomson đo được \qty{0.232}{°F} [@thomson1850]. Đổi nó ra kelvin và so sánh với (a).
:::

::: exercise exr:phs-glacier {level=2 kind=estimation}
Phần giữa của một khối băng lục địa dày khoảng \qty{3}{km}, và băng có khối lượng riêng \qty{917}{kg/m^3}. (a) Tìm áp suất ở đáy. (b) Ước lượng nhiệt độ nóng chảy ở đó bằng đường thẳng của @eq:phs-melt-slope. (c) Các nhà băng hà học dùng \qty{0.098}{K/MPa} cho băng trong nước có hoà tan không khí [@cuffey2010]. Giá trị ấy cho nhiệt độ nóng chảy bao nhiêu? (d) Đường IAPWS cho \qty{-2.12}{°C} với nước đá tinh khiết ở áp suất đó [@iapws2011]. Vì sao giá trị của (b) ấm hơn thực tế?
:::

::: exercise exr:phs-wire {level=1 kind=computation}
Một sợi dây đồng dày \qty{0.8}{mm} vắt qua một khối nước đá rộng \qty{6}{cm}, mỗi đầu treo \qty{2.0}{kg}. (a) Tìm áp suất của dây lên nước đá. (b) Áp suất ấy hạ nhiệt độ nóng chảy dưới dây bao nhiêu? (c) Khối nước đá lấy từ tủ đông ở \qty{-18}{°C}. Giải thích vì sao dây không cắt nó cho tới khi nó ấm lên.
:::

::: exercise exr:phs-ice-curve {level=2 kind=data}
Đường IAPWS của nước đá Ih cho áp suất nóng chảy \qty{60.0}{MPa} ở \qty{-5}{°C}, \qty{110.0}{MPa} ở \qty{-10}{°C}, \qty{154.0}{MPa} ở \qty{-15}{°C} và \qty{193.7}{MPa} ở \qty{-20}{°C} [@iapws2011]. (a) Tìm độ dốc của đường giữa từng cặp điểm liền nhau, bắt đầu từ điểm ba. (b) So sánh chúng với @eq:phs-melt-slope, và nêu hai lí do khiến độ dốc thoải dần. (c) Vì sao một người trượt băng ở \qty{-25}{°C} không thể làm tan nước đá dưới lưỡi giày ở bất kì áp suất nào?
:::

## Sôi trong một xilanh

::: exercise exr:phs-syringe-pull {level=2 kind=computation}
Dùng xilanh của @lab:phs-syringe-boil, với $V_\mathrm{d} = \qty{31.5}{mL}$, trong một căn phòng ở \qty{100.80}{kPa}. (a) Nếu xilanh chứa \qty{20}{mL} nước, nước ở \qty{85}{°C} sôi tại số đọc nào trên vạch chia? Áp suất hơi bão hoà là \qty{57.87}{kPa}. (b) Khi đó, áp suất thấp nhất mà cú kéo đạt được ở \qty{60}{mL} là bao nhiêu? Số liệu NIST cho \qty{78.4}{°C} ứng với áp suất hơi bão hoà ấy. (c) Làm thế nào để nước ở \qty{65}{°C} sôi được với cùng xilanh này?
:::

::: exercise exr:phs-lab-two {level=2 kind=data}
Chỉ dùng hàng đầu và hàng cuối của @tbl:phs-lab-boil. (a) Tìm ẩn nhiệt từ @eq:bol-cc, với nhiệt độ của bình. (b) Làm lại với cả hai nhiệt độ hạ đi \qty{0.9}{K}. (c) So sánh cả hai với phép khớp của @sec:phs-syringe-lab và với \qty{2297.89}{kJ/kg} của số liệu NIST. Bốn hàng còn lại thêm được gì?
:::
