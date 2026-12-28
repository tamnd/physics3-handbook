---
title: Lời giải
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/solutions.md
source_hash: "f23b844b"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ebl-ready
1. $M = \sigma T^4 = \qty{5.670e-8}{W/(m^2 K^4)} \times (\qty{300}{K})^4 = \qty{459}{W/m^2}$, vậy một mét vuông phát ra $\qty{459}{W}$.
2. $T = (\qty{1000}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = (\qty{1.764e10}{K^4})^{1/4} = \qty{364}{K}$.
3. Ở $\qty{2.0}{m}$, $\qty{60}{W}/(4\pi \times (\qty{2.0}{m})^2) = \qty{1.2}{W/m^2}$. Ở $\qty{4.0}{m}$, diện tích lớn gấp bốn, và thông lượng là $\qty{0.30}{W/m^2}$.
4. $4\pi R^2/(\pi R^2) = 4$, với mọi bán kính.
:::

::: answer chk:ebl-sunlight
1. $S = \qty{1361}{W/m^2}/0{,}723^2 = \qty{2604}{W/m^2}$. Giá trị trung bình trên mặt cầu bằng một phần tư số đó, $\qty{651}{W/m^2}$.
2. $\qty{1.735e17}{W}/\qty{5.101e14}{m^2} = \qty{340}{W/m^2}$, tức $S_0/4$.
3. Với $\delta = 0$ và $\varphi = 0$, $h_0 = \pi/2$, và @eq:ebl-daily cho $\bar Q = S_0/\pi = \qty{433}{W/m^2}$.
4. Ngày 21 tháng 12, Mặt Trời ở thiên đỉnh tại vĩ độ $\qty{23.44}{°}$ Nam. Khi đó ở Bắc Cực, Mặt Trời ở dưới đường chân trời $\qty{23.44}{°}$ suốt cả ngày, nên không có ánh nắng nào tới đỉnh khí quyển ở đó. Mây không thể làm thay đổi một thông lượng vốn đã bằng không ở phía trên chúng.
:::

::: answer chk:ebl-albedo
1. Mái nhà gửi trở lại $\qty{900}{W/m^2} - \qty{180}{W/m^2} = \qty{720}{W/m^2}$, nên $\alpha = 720/900 = 0{,}80$.
2. $\alpha = 96/266 = 0{,}36$.
3. Đại dương mở (0,05), một khu rừng (0,13), Sahara (0,36), khối băng Greenland (0,81).
4. $\qty{340.5}{W/m^2} \times 0{,}70 = \qty{238}{W/m^2}$, ít hơn hiện nay khoảng $\qty{3}{W/m^2}$.
:::

::: answer chk:ebl-balance
1. $T_\mathrm{e} = [\qty{1361}{W/m^2} \times 0{,}5/(4 \times \qty{5.670e-8}{W/(m^2 K^4)})]^{1/4} = (\qty{3.000e9}{K^4})^{1/4} = \qty{234.0}{K}$.
2. $T_\mathrm{e} = (\qty{100}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{204.9}{K}$.
3. Theo @eq:ebl-sensitivity, $\Delta F/F = 4\,\Delta T_\mathrm{e}/T_\mathrm{e}$, vậy phải tăng 4 phần trăm.
4. Mặt đất tích một phần nhiệt của ban ngày trong các lớp trên cùng. Ban đêm lượng nhiệt này truyền ngược lên và được bức xạ đi, nhờ đó bề mặt giữ ở gần $\qty{100}{K}$.
:::

## Bài tập

::: answer exr:ebl-mars
(a) $\qty{586.0}{W/m^2}$. (b) $\qty{146.5}{W/m^2}$. (c) $\qty{109.9}{W/m^2}$.
:::

::: solution exr:ebl-mars
(a) Theo quy luật nghịch đảo bình phương, $S = \qty{1361}{W/m^2}/1{,}524^2 = \qty{586.0}{W/m^2}$, ít hơn một nửa $S_0$ một chút. (b) Theo @eq:ebl-quarter, giá trị trung bình là $\qty{586.0}{W/m^2}/4 = \qty{146.5}{W/m^2}$. (c) Sao Hoả hấp thụ $1 - 0{,}25 = 0{,}75$ của lượng đó, tức $\qty{109.9}{W/m^2}$. Khi đó @eq:ebl-te cho Sao Hoả $T_\mathrm{e} = \qty{210}{K}$.
:::

::: answer exr:ebl-orbit
(a) $\qty{1408}{W/m^2}$ và $\qty{1316}{W/m^2}$. (b) 7,0 phần trăm. (c) $\qty{257.6}{K}$ và $\qty{253.3}{K}$. (d) Độ nghiêng của trục quay quyết định các mùa.
:::

::: solution exr:ebl-orbit
(a) $\qty{1361}{W/m^2}/0{,}983^2 = \qty{1408}{W/m^2}$ và $\qty{1361}{W/m^2}/1{,}017^2 = \qty{1316}{W/m^2}$. (b) Tỉ số là $(1{,}017/0{,}983)^2 = 1{,}070$, nên thông lượng tháng 1 lớn hơn 7,0 phần trăm. (c) Vào tháng 1, Trái Đất hấp thụ $\qty{1408}{W/m^2} \times 0{,}709/4 = \qty{249.6}{W/m^2}$, và @eq:ebl-te cho $\qty{257.6}{K}$. Vào tháng 7, nó hấp thụ $\qty{233.3}{W/m^2}$, và $T_\mathrm{e} = \qty{253.3}{K}$. Khoảng chênh là $\qty{4.3}{K}$. Đại dương tích nhiệt qua nhiều tháng, nên dao động thật của cả Trái Đất nhỏ hơn nhiều. (d) Vào tháng 1, bán cầu Bắc nghiêng ra xa Mặt Trời. Ở Hà Nội, Mặt Trời lúc giữa trưa thấp hơn, và ngày ngắn. @ex:ebl-solstice cho $\qty{288}{W/m^2}$ vào ngày 21 tháng 12, so với $\qty{458}{W/m^2}$ vào ngày 21 tháng 6. Mức thay đổi 7 phần trăm theo khoảng cách là nhỏ so với chênh lệch này.
:::

::: answer exr:ebl-roof
(a) Mái trắng: $\qty{120}{W/m^2}$. Mái đen: $\qty{720}{W/m^2}$. (b) $\qty{60}{kW}$ và $\qty{360}{kW h}$. (c) Mái trắng: $\qty{4.8}{K}$. Mái đen: $\qty{29}{K}$.
:::

::: solution exr:ebl-roof
(a) Mái trắng hấp thụ $(1 - 0{,}85) \times \qty{800}{W/m^2} = \qty{120}{W/m^2}$, còn mái đen $(1 - 0{,}10) \times \qty{800}{W/m^2} = \qty{720}{W/m^2}$. (b) Hiệu là $\qty{600}{W/m^2} \times \qty{100}{m^2} = \qty{60}{kW}$. Trong 6 giờ, nó là $\qty{60}{kW} \times \qty{6}{h} = \qty{360}{kW h}$. (c) Ở trạng thái dừng, mái mất đi đúng lượng nó hấp thụ, nên $T - T_\text{air} = F/h$. Với mái trắng, $\qty{120}{W/m^2}/\qty{25}{W/(m^2 K)} = \qty{4.8}{K}$. Với mái đen, $\qty{720}{W/m^2}/\qty{25}{W/(m^2 K)} = \qty{29}{K}$. Mái thật còn bức xạ, nên cả hai hiệu đều nhỏ hơn, nhưng mái đen vẫn nóng hơn hẳn.
:::

::: answer exr:ebl-years
(a) Thấp nhất năm 2010, cao nhất năm 2021, trung bình $\qty{1.05}{W/m^2}$. (b) $\qty{3.72e23}{J}$. (c) $\qty{0.060}{K}$.
:::

::: solution exr:ebl-years
(a) Cột thấp nhất là năm 2010, với $\qty{0.24}{W/m^2}$, và cột cao nhất là năm 2021, với $\qty{1.73}{W/m^2}$. Đường nét đứt cho giá trị trung bình, $\qty{1.05}{W/m^2}$. Năm nào cũng trên không. (b) Công suất là $\qty{1.05}{W/m^2} \times \qty{5.101e14}{m^2} = \qty{5.36e14}{W}$. Trong $22 \times \qty{3.156e7}{s} = \qty{6.943e8}{s}$, năng lượng là $\qty{3.72e23}{J}$. (c) Đại dương tích $0{,}9 \times \qty{3.72e23}{J} = \qty{3.35e23}{J}$. Nhiệt dung của nó là $\qty{1.4e21}{kg} \times \qty{4.0e3}{J/(kg.K)} = \qty{5.6e24}{J/K}$. Mức tăng là $\qty{3.35e23}{J}/\qty{5.6e24}{J/K} = \qty{0.060}{K}$. Mức tăng nhỏ vì đại dương rất lớn. Thế nhưng công suất ấy, $\qty{5.36e14}{W}$, gấp khoảng 28 lần công suất sơ cấp của thế giới năm 2025, $\qty{1.9e13}{W}$.
:::

::: answer exr:ebl-quarter
(a) và (b) Lấy logarit của @eq:ebl-te. (c) Tăng 0,0071, lên 0,298.
:::

::: solution exr:ebl-quarter
(a) Lấy logarit của @eq:ebl-te, $\ln T_\mathrm{e} = \tfrac14[\ln S_0 + \ln(1-\alpha) - \ln(4\sigma)]$. Khi chỉ riêng $S_0$ thay đổi một lượng nhỏ, vế trái đổi $\Delta T_\mathrm{e}/T_\mathrm{e}$ và vế phải đổi $\tfrac14 \Delta S_0/S_0$. (b) Một thay đổi nhỏ của $\alpha$ làm $\ln(1-\alpha)$ đổi $-\Delta\alpha/(1-\alpha)$, nên $\Delta T_\mathrm{e}/T_\mathrm{e} = -\tfrac14 \Delta\alpha/(1-\alpha)$. (c) Hai thay đổi triệt tiêu nhau khi $\Delta S_0/S_0 = \Delta\alpha/(1-\alpha)$. Vậy $\Delta\alpha = 0{,}709 \times 0{,}01 = 0{,}0071$, và suất phản chiếu phải tăng từ 0,291 lên 0,298. Mức này lớn hơn một chút so với mức giảm 0,005 của suất phản chiếu từ năm 2001 đến năm 2022.
:::

::: answer exr:ebl-halves
(a) $\qty{250}{K}$. (b) $\qty{459.3}{W/m^2}$ và $\qty{90.7}{W/m^2}$, trung bình $\qty{275.0}{W/m^2}$. (c) $\qty{263.9}{K}$. (d) $\qty{250}{K} < \qty{263.9}{K}$.
:::

::: solution exr:ebl-halves
(a) Hai nửa có diện tích bằng nhau, nên $\bar T = (\qty{300}{K} + \qty{200}{K})/2 = \qty{250}{K}$. (b) Nửa ngày phát ra $\sigma \times (\qty{300}{K})^4 = \qty{459.3}{W/m^2}$, nửa đêm $\sigma \times (\qty{200}{K})^4 = \qty{90.7}{W/m^2}$. Giá trị trung bình là $\qty{275.0}{W/m^2}$. (c) $T = (\qty{275.0}{W/m^2}/\sigma)^{1/4} = \qty{263.9}{K}$. (d) Đây là $(\overline{T^4})^{1/4}$, và nó lớn hơn $\bar T$ một lượng $\qty{13.9}{K}$, đúng như @eq:ebl-means. Nửa nóng phát ra gấp năm lần nửa lạnh, nên nó quyết định phần lớn lượng phát ra.
:::

::: answer exr:ebl-snowball
(a) Khoảng $\qty{221}{K}$. (b) Khoảng 1,8 lần. (c) Bề mặt trắng gửi trở lại phần lớn lượng ánh nắng tăng thêm.
:::

::: hint exr:ebl-snowball
(a) Thay $\alpha = 0{,}6$ vào @eq:ebl-te. (b) $T_\mathrm{e}$ chỉ phụ thuộc vào tích $S_0(1-\alpha)$, nên tích này phải trở về giá trị hiện nay $S_0 \times 0{,}709$. (c) Dùng @eq:ebl-sensitivity để tìm $T_\mathrm{e}$ tăng bao nhiêu khi Mặt Trời sáng thêm vài phần trăm, rồi so sánh với mức nóng lên mà băng cần để tan.
:::
