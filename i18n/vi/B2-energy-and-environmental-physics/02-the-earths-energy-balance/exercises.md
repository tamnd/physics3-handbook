---
title: Bài tập
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/exercises.md
source_hash: "fff60040"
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

## Các hành tinh, nhiệt dung và thí nghiệm

::: exercise exr:ebl-depth (Ao, đất và biển) {level=1 kind=computation}
Lấy $\lambda_\mathrm{c} = \qty{3.78}{W/(m^2 K)}$ và, với nước, $\rho c = \qty{4.18e6}{J/(m^3 K)}$. (a) Tìm nhiệt dung của khí hậu và thời gian hồi phục của một cái ao sâu $\qty{2}{m}$, tính bằng ngày. (b) Làm lại như vậy cho một lớp đại dương sâu $\qty{200}{m}$, tính bằng năm. (c) Trong một mùa, nhiệt đi vào đất ẩm sâu khoảng $\qty{1}{m}$. Lấy $\rho c = \qty{2.5e6}{J/(m^3 K)}$ cho đất, một giá trị mô hình, và tìm thời gian hồi phục của nó, tính bằng ngày. (d) Giải thích vì sao trong năm, đất liền nóng lên và nguội đi nhanh hơn biển.
:::

::: exercise exr:ebl-step-read (Đọc đáp ứng với một bước tăng) {level=2 kind=data}
@fig:ebl-ex-step cho thấy một hành tinh mô hình nóng lên thế nào sau khi ánh nắng được hấp thụ tăng một bước $\Delta F = \qty{2.0}{W/m^2}$. Lớp xáo trộn của nó là nước, với $\rho c = \qty{4.18e6}{J/(m^3 K)}$. (a) Đọc từ hình độ nóng lên cuối cùng $\Delta T_\infty$ và thời gian hồi phục $\tau$. (b) Tìm $\lambda_\mathrm{c}$ của hành tinh. (c) Tìm nhiệt dung của khí hậu $c_\mathrm{a}$ của nó, và độ sâu của lớp xáo trộn. (d) So sánh $\lambda_\mathrm{c}$ với $\qty{3.78}{W/(m^2 K)}$ của vật đen ở $\qty{255.4}{K}$, và cho biết sự khác nhau đó có ý nghĩa gì với sự nóng lên.
:::

::: figure fig:ebl-ex-step {fig=b2-02-ex-step width=0.9}
Sự nóng lên của một hành tinh mô hình sau khi ánh nắng được hấp thụ tăng $\qty{2.0}{W/m^2}$ tại $t = 0$. Đường cong tuân theo @eq:ebl-relax.
:::

::: exercise exr:ebl-relax-proof (Nghiệm của phương trình nóng lên) {level=2 kind=derivation}
(a) Chứng minh rằng $\Delta T(t) = (\Delta F/\lambda_\mathrm{c})(1 - e^{-t/\tau})$ với $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$ là nghiệm của $c_\mathrm{a}\,\mathrm{d}\Delta T/\mathrm{d}t = \Delta F - \lambda_\mathrm{c}\Delta T$ với $\Delta T(0) = 0$. (b) Chứng minh rằng độ dốc tại $t = 0$ là $\Delta F/c_\mathrm{a}$, nên không phụ thuộc vào $\lambda_\mathrm{c}$. (c) Chứng minh rằng một nửa độ nóng lên cuối cùng đạt được tại $t = \tau \ln 2$, và tìm thời gian này cho lớp xáo trộn $\qty{70}{m}$, với $\tau = \qty{2.46}{yr}$.
:::

::: exercise exr:ebl-ice (Lượng băng mà nhiệt đã làm tan) {level=2 kind=context}
Từ 1971 tới 2020, Trái Đất nhận thêm $\qty{381}{ZJ}$, và khoảng 4 phần trăm trong số đó làm tan băng [@vonschuckmann2023]. (a) Tìm năng lượng đã làm tan băng. (b) Lấy nhiệt nóng chảy là $\qty{3.34e5}{J/kg}$, và tìm khối lượng băng ở $\qty{0}{°C}$ mà năng lượng này làm tan. (c) Tìm khối lượng trung bình tan ra mỗi năm. (d) Giả sử toàn bộ lượng băng này nằm trên đất liền. Lấy diện tích đại dương là $\qty{3.61e14}{m^2}$, một giá trị mô hình, và tìm mực nước biển dâng thêm bao nhiêu.
:::

::: exercise exr:ebl-hazy (Một buổi trưa có sương mù) {level=2 kind=data}
Thí nghiệm của @sec:ebl-can-lab được làm lại vào giữa trưa một ngày có sương mù, với Mặt Trời ở cùng độ cao, $\qty{78.5}{°}$. Lon ngoài nắng nóng lên $\qty{0.260}{K/min}$ và lon trong bóng râm $\qty{0.045}{K/min}$. (a) Dùng @eq:ebl-can với các giá trị của thí nghiệm để tìm ánh nắng trực tiếp. (b) Lấy $S_\text{top} = \qty{1361}{W/m^2}$, và tìm tỉ phần $k$ mà một khối lượng không khí cho đi qua vào ngày này. (c) So sánh nó với $k = 0{,}72$ của ngày quang đãng trong bộ số liệu mẫu, và giải thích vì sao lon trong bóng râm nóng lên nhanh hơn vào ngày có sương mù.
:::

::: exercise exr:ebl-deep-ocean (Một kho chứa sâu hơn) {level=3 kind=estimation}
Trái Đất nhận thêm khoảng $\qty{1}{W/m^2}$. (a) Ước lượng độ nóng lên trong mười năm nếu toàn bộ nhiệt này ở lại trong một lớp xáo trộn $\qty{70}{m}$ phủ khắp Trái Đất. (b) Ước lượng lại nếu nhiệt lan khắp $\qty{700}{m}$ trên cùng của đại dương. (c) Trong những năm này, bề mặt Trái Đất nóng lên khoảng $\qty{0.2}{K}$ mỗi thập kỉ, một giá trị làm tròn. Cho biết ước lượng nào gần hơn, và điều đó nói gì về nơi nhiệt đi tới.
:::
