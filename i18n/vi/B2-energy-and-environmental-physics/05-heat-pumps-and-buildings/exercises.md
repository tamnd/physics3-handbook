---
title: Bài tập
source: content/B2-energy-and-environmental-physics/05-heat-pumps-and-buildings/exercises.md
source_hash: "5127b594"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $\qty{0}{°C} = \qty{273.15}{K}$. Lấy máy từ @tbl:bld-daikin và các nhiệt trở bề mặt từ @sec:bld-walls nếu đề bài không nói khác. Một giá trị ghi là giá trị mô hình là một số tròn dùng cho mô hình, không phải một số đo.

## Đưa nhiệt lên dốc

::: exercise exr:bld-street-heat (Nhiệt của một con phố) {level=1 kind=computation}
Một khu chung cư có 40 máy điều hòa giống máy của @fig:bld-opening, tất cả chạy ở điểm định mức trong một ngày $\qty{35}{°C}$. (a) Tìm nhiệt mà khu nhà lấy từ các căn hộ và nhiệt mà nó thải ra đường phố. (b) Điện chiếm bao nhiêu phần trong nhiệt thải ra đường phố?
:::

::: exercise exr:bld-dream-cop (Một máy đạt 15) {level=1 kind=estimation}
Một quảng cáo nói rằng một máy điều hòa chuyển 15 jun nhiệt ra khỏi một căn phòng ở $\qty{27}{°C}$ cho mỗi jun, trong một ngày $\qty{35}{°C}$. (a) Giới hạn Carnot giữa căn phòng và đường phố có cho phép điều đó không? (b) Máy thật đạt khoảng 0,45 giới hạn của các dàn của nó. Lấy dàn lạnh ở $\qty{290}{K}$, và tìm độ nâng giữa hai dàn mà một máy như vậy cần. (c) So sánh độ nâng đó với $\qty{8}{K}$ giữa căn phòng và đường phố, và đánh giá quảng cáo.
:::

::: exercise exr:bld-coil-size (Các dàn lớn hơn) {level=2 kind=computation}
Một nhà sản xuất lắp các dàn lớn hơn cho máy của @tbl:bld-daikin. Ở điểm định mức, dàn lạnh giờ chạy ở $\qty{14}{°C}$ và dàn nóng ở $\qty{41}{°C}$, các giá trị mô hình. (a) Tìm giới hạn mới của các dàn. (b) Máy giữ được 0,454 giới hạn của các dàn. Tìm $K_\mathrm{fr}$ mới của nó và công suất điện mà nó cần cho $\qty{3.52}{kW}$. (c) Điểm sương của căn phòng là $\qty{14.6}{°C}$. Căn phòng mất gì?
:::

## Mùa và nhãn

::: exercise exr:bld-three-bins (Một mùa ba khoảng) {level=2 kind=data}
Một mùa ngắn có 600 giờ ở $\qty{25}{°C}$, 400 giờ ở $\qty{30}{°C}$ và 100 giờ ở $\qty{35}{°C}$, các giá trị mô hình. Máy của @tbl:bld-daikin chạy ở một tốc độ, với tải của @eq:bld-load và $C_\mathrm{D} = 0{,}25$. (a) Trong mỗi khoảng, tìm tải, $X$, hệ số non tải và hệ số hiệu năng. (b) Tìm nhiệt và điện năng của mùa, và CSPF. (c) Kết quả cho một máy hai cụm dưới $\qty{4.5}{kW}$ bao nhiêu sao?
:::

::: figure fig:bld-ex-bins {fig=b2-05-ex-bins width=0.78}
Mùa của @exr:bld-three-bins: số giờ của ba khoảng dưới dạng các thanh, cùng tải của @eq:bld-load và công suất lạnh tối đa của @tbl:bld-daikin ở ba nhiệt độ.
:::

::: exercise exr:bld-label-cost (Ba sao hay năm sao) {level=1 kind=computation}
Một gia đình cần $\qty{1500}{kW.h}$ làm lạnh trong một năm. Họ có thể mua một máy hai cụm vừa đạt ba sao hoặc một máy vừa đạt năm sao, cả hai dưới $\qty{4.5}{kW}$ (@tbl:bld-tcvn). (a) Tìm điện năng của mỗi máy trong một năm. (b) Với giá tròn 3000 đồng cho mỗi kilôoát giờ, tìm khoản tiết kiệm trong một năm.
:::

## Tường và mái

::: exercise exr:bld-hollow-wall (Gạch rỗng và bê tông khí) {level=2 kind=computation}
Một căn phòng ở $\qty{26}{°C}$ có $\qty{12}{m^2}$ tường ngoài, với $\qty{15}{mm}$ vữa xi măng trát mỗi bên, trong một ngày $\qty{35}{°C}$. Lấy các hệ số dẫn nhiệt của @tbl:bld-u-values. (a) Tìm hệ số truyền nhiệt U và dòng nhiệt với một bức tường gạch rỗng dày $\qty{220}{mm}$. (b) Làm lại với khối bê tông khí dày $\qty{200}{mm}$. (c) Bức tường nào trong hai bức đạt giới hạn của QCVN 09 cho tường, và mỗi bức tốt hơn gạch đặc $\qty{220}{mm}$ bao nhiêu?
:::

::: figure fig:bld-ex-wall {fig=b2-05-ex-wall width=0.82}
Mặt cắt của hai bức tường trong @exr:bld-hollow-wall, vẽ theo tỉ lệ: gạch rỗng $\qty{220}{mm}$ và khối bê tông khí $\qty{200}{mm}$, mỗi bức có $\qty{15}{mm}$ vữa trát ở cả hai mặt. Đường phố ở bên trái và căn phòng ở bên phải.
:::

::: exercise exr:bld-metal-roof (Một mái tôn) {level=2 kind=computation}
Một xưởng $\qty{20}{m^2}$ có mái bằng tấm thép mỏng và không có trần. Thép hầu như không có nhiệt trở, nên chỉ hai mặt được tính, với nhiệt chảy xuống. Không khí ở $\qty{35}{°C}$, mặt trời cho $\qty{900}{W/m^2}$ và $\varepsilon \Delta R = \qty{60}{W/m^2}$. Căn phòng được giữ ở $\qty{26}{°C}$. (a) Tìm hệ số truyền nhiệt U của mái. (b) Tìm nhiệt độ không khí-mặt trời và nhiệt đi vào khi tấm thép màu đen, $a = 0{,}86$, và khi nó sáng màu, $a = 0{,}26$. (c) Với $K_\mathrm{fr} = 3{,}67$, tìm công suất điện mà mỗi mái tốn lúc giữa trưa.
:::

::: exercise exr:bld-harmonic (Vì sao hệ số theo mùa là một trung bình điều hòa) {level=3 kind=derivation}
Một mùa có các khoảng $j$ với số giờ $n_j$, tải $L_j$ và hệ số $K_j$. (a) Xuất phát từ nhiệt và điện năng của mỗi khoảng, hãy suy ra @eq:bld-cspf. Chứng tỏ rằng nó là trung bình của các $K_j$ với trọng số $w_j = n_j L_j$, trong đó các nghịch đảo được lấy trung bình. (b) Chứng tỏ rằng CSPF không bao giờ lớn hơn trung bình cộng có trọng số $\sum_j w_j K_j / \sum_j w_j$, và cho biết khi nào hai giá trị bằng nhau. (c) Hai khoảng mỗi khoảng mang $\qty{1000}{kW.h}$ nhiệt, một khoảng có $K = 6$ và một khoảng có $K = 3$. Tìm CSPF và trung bình cộng. (d) Dùng (c) để giải thích vì sao một nhãn không được chỉ lấy trung bình các hệ số của các phép thử.
:::
