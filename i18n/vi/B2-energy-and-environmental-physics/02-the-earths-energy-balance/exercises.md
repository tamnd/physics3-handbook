---
title: Bài tập
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/exercises.md
source_hash: "98e84af3"
translator: agent
reviewed_by: ""
---

Bạn hãy cho mỗi đáp số với số chữ số có nghĩa của dữ kiện. Lấy $S_0 = \qty{1361}{W/m^2}$ và $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$, trừ khi bài cho giá trị khác. Một giá trị được ghi là giá trị mô hình là một số tròn dùng cho mô hình, không phải số đo.

## Ánh nắng và suất phản chiếu

::: exercise exr:ebl-mars (Ánh nắng trên Sao Hoả) {level=1 kind=computation}
Sao Hoả cách Mặt Trời trung bình 1,524 au. (a) Tìm thông lượng ánh nắng ở khoảng cách của Sao Hoả. (b) Tìm bức xạ mặt trời tới trung bình trên mặt cầu của Sao Hoả. (c) Lấy suất phản chiếu của Sao Hoả là 0,25, tìm lượng ánh nắng nó hấp thụ trên mỗi mét vuông trung bình.
:::

::: exercise exr:ebl-orbit (Gần nhất và xa nhất) {level=1 kind=computation}
@fig:ebl-ex-orbit vẽ quỹ đạo của Trái Đất. Trái Đất cách Mặt Trời 0,983 au vào đầu tháng 1 và 1,017 au vào đầu tháng 7. (a) Tìm thông lượng ánh nắng ở đỉnh khí quyển tại cả hai khoảng cách. (b) Tìm xem thông lượng tháng 1 lớn hơn bao nhiêu phần trăm. (c) Tìm nhiệt độ phát xạ của Trái Đất, với $\alpha = 0{,}291$, ứng với mỗi thông lượng, coi như Trái Đất đạt cân bằng ngay lập tức. (d) Giải thích vì sao tháng 1 vẫn là mùa đông ở Hà Nội.
:::

::: figure fig:ebl-ex-orbit {fig=b2-02-ex-orbit width=0.7}
Quỹ đạo của Trái Đất với Mặt Trời ở một tiêu điểm, gần nhất vào tháng 1 và xa nhất vào tháng 7. Hình elip được vẽ dẹt hơn thực tế rất nhiều; ở cỡ hình này, quỹ đạo thật trông như một đường tròn.
:::

::: exercise exr:ebl-roof (Mái trắng và mái đen) {level=2 kind=computation}
@fig:ebl-ex-roof vẽ hai mái bằng dưới cùng một nắng, $\qty{800}{W/m^2}$. Một mái sơn trắng, với $\alpha = 0{,}85$, mái kia màu đen, với $\alpha = 0{,}10$. (a) Tìm lượng ánh nắng mỗi mái hấp thụ trên một mét vuông. (b) Mỗi mái có diện tích $\qty{100}{m^2}$. Tìm hiệu công suất hấp thụ của hai mái, và hiệu năng lượng trong 6 giờ nắng như thế, tính bằng kW h. (c) Một mái mất nhiệt cho không khí bằng đối lưu với tốc độ $h(T - T_\text{air})$ trên mỗi mét vuông, với $h = \qty{25}{W/(m^2 K)}$, một giá trị mô hình (T1, @def:htr-coefficient). Bỏ qua bức xạ và nhiệt truyền vào trong nhà, tìm xem mỗi mái ổn định ở nhiệt độ cao hơn không khí bao nhiêu.
:::

::: figure fig:ebl-ex-roof {fig=b2-02-ex-roof width=0.7}
Một mái trắng và một mái đen dưới cùng một nắng. Các mũi tên đi ngược lên có bề rộng tỉ lệ với lượng ánh nắng mỗi mái gửi trở lại. Đây là hình minh hoạ; các con số là của bài toán.
:::

::: exercise exr:ebl-years (Hai mươi hai năm thông lượng ròng) {level=2 kind=data}
@fig:ebl-ex-years cho thông lượng ròng đi vào Trái Đất ở đỉnh khí quyển, tức ánh nắng tới trừ ánh nắng đi ra và trừ hồng ngoại đi ra, cho mỗi năm từ 2001 đến 2022 [@loeb2018]. (a) Đọc trên hình năm có thông lượng ròng thấp nhất, năm có thông lượng ròng cao nhất, và giá trị trung bình của 22 năm. (b) Bề mặt Trái Đất là $\qty{5.101e14}{m^2}$. Tìm năng lượng Trái Đất thu thêm trong 22 năm, với một năm dài $\qty{3.156e7}{s}$. (c) Coi 90 phần trăm năng lượng này được tích trong đại dương, có khối lượng $\qty{1.4e21}{kg}$ và nhiệt dung riêng $\qty{4.0}{kJ/(kg.K)}$, cả hai đều là giá trị mô hình. Tìm mức tăng nhiệt độ trung bình của toàn bộ đại dương.
:::

::: figure fig:ebl-ex-years {fig=b2-02-ex-years width=0.9}
Thông lượng ròng đi vào Trái Đất ở đỉnh khí quyển cho mỗi năm từ 2001 đến 2022, theo CERES [@loeb2018]. Đường nét đứt là giá trị trung bình của 22 năm.
:::

## Cân bằng bức xạ

::: exercise exr:ebl-quarter (Luỹ thừa một phần tư) {level=2 kind=derivation}
(a) Từ @eq:ebl-te, chứng minh rằng một thay đổi nhỏ của tổng độ rọi Mặt Trời cho $\Delta T_\mathrm{e}/T_\mathrm{e} = \tfrac14 \Delta S_0/S_0$. (b) Chứng minh rằng một thay đổi nhỏ của suất phản chiếu cho $\Delta T_\mathrm{e}/T_\mathrm{e} = -\tfrac14 \Delta\alpha/(1-\alpha)$. (c) Mặt Trời sáng thêm 1 phần trăm. Tìm mức tăng suất phản chiếu của Trái Đất, từ 0,291, để giữ nguyên $T_\mathrm{e}$.
:::

::: exercise exr:ebl-halves (Hành tinh hai nửa) {level=2 kind=computation}
@fig:ebl-ex-halves vẽ một hành tinh có nửa ngày ở $\qty{300}{K}$ và nửa đêm ở $\qty{200}{K}$. Mỗi nửa bức xạ như một vật đen. (a) Tìm nhiệt độ trung bình của hành tinh. (b) Tìm thông lượng hồng ngoại của mỗi nửa và thông lượng trung bình của hành tinh. (c) Tìm nhiệt độ của một hành tinh có nhiệt độ đều và phát ra cùng thông lượng trung bình. (d) Chứng tỏ rằng các kết quả phù hợp với @eq:ebl-means.
:::

::: figure fig:ebl-ex-halves {fig=b2-02-ex-halves width=0.8}
Một hành tinh có nửa ngày ở $\qty{300}{K}$ và nửa đêm ở $\qty{200}{K}$. Bề rộng của các mũi tên tỉ lệ với thông lượng hồng ngoại của mỗi nửa, $\sigma T^4$.
:::

::: exercise exr:ebl-snowball (Trái Đất trắng) {level=3 kind=estimation}
Giả sử băng phủ kín Trái Đất, làm suất phản chiếu của nó tăng lên 0,6, một giá trị mô hình. (a) Ước lượng nhiệt độ phát xạ của nó dưới Mặt Trời hiện nay. (b) Ước lượng Mặt Trời phải sáng lên bao nhiêu lần để đưa $T_\mathrm{e}$ về giá trị hiện nay. (c) Giải thích vì sao, một khi Trái Đất đã trắng, nó có thể vẫn trắng ngay cả khi Mặt Trời sáng lên một chút.
:::
