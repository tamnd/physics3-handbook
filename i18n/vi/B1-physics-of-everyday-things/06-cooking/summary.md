---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/06-cooking/summary.md
source_hash: "eeb8456e"
translator: agent
reviewed_by: ""
---

- Dòng nhiệt. Nhiệt truyền qua thành chảo từ mặt nóng sang mặt lạnh. Qua thành phẳng dày $d$, mật độ dòng nhiệt là $q = k(T_1 - T_2)/d$ (@eq:cok-flux), với độ dẫn nhiệt $k$. Thức ăn dẫn nhiệt gần như nước, $\qty{0.6}{W/(m K)}$, còn kim loại tốt hơn hàng trăm lần. Làm nóng khối lượng $m$ thêm $\Delta T$ cần $Q = mc\,\Delta T$ (@eq:cok-heat), và thức ăn có tỉ lệ nước $x_\mathrm{w}$ có nhiệt dung riêng vào khoảng $c_p = x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ (@eq:cok-mix). Quả trứng $\qty{60}{g}$ chỉ cần $\qty{17.4}{kJ}$ để chín, nên thời gian nấu không do năng lượng quyết định.
- Thời gian khuếch tán. Cân bằng năng lượng của một lớp mỏng cho phương trình truyền nhiệt $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ (@eq:cok-heat-equation), với hệ số khuếch tán nhiệt $D = k/(\rho c_p)$ (@eq:cok-diffusivity), bằng $\qty{1.43e-7}{m^2/s}$ với nước ở $\qty{20}{°C}$. Mọi thời gian trong bài toán có kích thước $L$ đều bằng một số thuần túy nhân với $L^2/D$ (@eq:cok-diffusion-time): kích thước gấp đôi thì lâu gấp bốn. Tấm dày $L$ có hai mặt được giữ ở $T_\mathrm{s}$ thì tâm đạt $T_\mathrm{c}$ sau $t = (L^2/\pi^2 D)\ln\bigl((4/\pi)(T_\mathrm{s} - T_0)/(T_\mathrm{s} - T_\mathrm{c})\bigr)$ (@eq:cok-slab-time), bằng $\qty{12.7}{min}$ với miếng bít tết $\qty{2}{cm}$. Gần một mặt, bước nhảy nhiệt độ lan theo $\operatorname{erf}(x/2\sqrt{Dt})$ (@eq:cok-erf). Với các vật cùng hình dạng, $t \propto m^{2/3}$ (@eq:cok-mass-law); thời gian quay gà tây của USDA cho hệ số góc $0{,}68 \pm 0{,}05$.
- Luộc trứng. Quả trứng mô hình là hình cầu có khối lượng riêng của nước và $D = \qty{1.5e-7}{m^2/s}$. Tâm của nó đạt $T_\mathrm{c}$ sau $t = (R^2/\pi^2 D)\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ (@eq:cok-egg-time), với các thời gian dài hơn $\tau = R^2/(\pi^2 D)$. Quả trứng $\qty{60}{g}$ luộc chín, tâm ở $\qty{85}{°C}$, sau $\qty{16.9}{min}$ nếu lấy từ tủ lạnh và $\qty{15.7}{min}$ nếu để trong phòng. Nó luộc lòng đào, mép lòng đỏ ở $\qty{63}{°C}$, sau $\qty{4.8}{min}$ và $\qty{3.8}{min}$. Trên Phan Xi Păng nước sôi ở $\qty{89.5}{°C}$, và luộc chín trứng mất $\qty{24.2}{min}$, lâu hơn 43 phần trăm.
- Bề mặt và bên trong. Chất lưu đưa nhiệt tới thức ăn với thông lượng $q = h\,(T_\mathrm{f} - T_\mathrm{s})$ (@eq:cok-surface-flux), với hệ số truyền nhiệt $h$: khoảng $\qty{20}{W/(m^2 K)}$ trong lò nướng và $\qty{1500}{W/(m^2 K)}$ trong nước sôi. Số Biot $\mathrm{Bi} = hR/k$ (@eq:cok-biot) so sức cản của bên trong với sức cản của bề mặt. Khi nó lớn, bên trong quyết định tốc độ, như với quả trứng trong nước sôi, $\mathrm{Bi} = 61$. Dưới khoảng 0,1, vật nóng lên như một khối, với $\tau = mc/(hA)$ (@eq:cok-lumped-tau). Tách trà tuân theo định luật Newton, và cho sữa sau làm trà nguội hơn $\qty{2.0}{K}$, chủ yếu vì khối lượng nhỏ hơn thì nguội nhanh hơn. Dầu nóng làm khô bề mặt thức ăn chiên ở trên $\qty{100}{°C}$, và lớp khô chuyển nâu thành vỏ giòn.
- Lò vi sóng. Magnetron tạo ra sóng $\qty{2.45}{GHz}$, với $\lambda = \qty{12.24}{cm}$ trong không khí. Thành kim loại phản xạ chúng thành sóng dừng (@eq:cok-standing), có các chỗ nóng cách nhau gần $\lambda/2$, và đĩa xoay đưa thức ăn đi qua các chỗ ấy. Trường làm nóng nước bằng cách xoay các phân tử của nó, với công suất trên mỗi đơn vị thể tích $p = \omega\varepsilon_0\varepsilon''E^2$ (@eq:cok-dielectric). Với nước ở $\qty{23}{°C}$, $\varepsilon'' = 9{,}3$, còn với nước đá nó nhỏ hơn hàng nghìn lần. Công suất giảm còn $1/e$ sau $\qty{19}{mm}$ nước lạnh. Khoảng cách $\ell$ giữa các chỗ chảy trên sô cô la cho tốc độ của sóng, $v = 2\ell f$ (@eq:cok-chocolate).
- Thực hành: trứng và sô cô la. Bề rộng $2a$ của lõi còn lỏng của trứng luộc từ 4 đến 6 phút, cùng với mô hình hình cầu, cho $D = \qty{1.53(5)e-7}{m^2/s}$ từ các số đọc mô phỏng. Năm thanh sô cô la cho $v = \qty{2.97(12)e8}{m/s}$, và tốc độ ánh sáng nằm trong khoảng này.
- Những quan niệm sai. Thức ăn rộng gấp đôi cần thời gian gấp bốn, không phải gấp đôi. Lửa to hơn không nấu nhanh hơn khi nước đã sôi; nó chỉ làm nước bay hơi. Không khí ở $\qty{180}{°C}$ làm nóng chậm hơn nước ở $\qty{100}{°C}$, vì $h$ của nó nhỏ. Vi sóng làm nóng một lớp từ ngoài vào trong, và photon của chúng quá yếu để bẻ gãy liên kết hay làm thức ăn nhiễm phóng xạ. Thìa kim loại có cảm giác lạnh hơn thìa gỗ ở cùng nhiệt độ, vì nó dẫn nhiệt tốt hơn 88 lần.

## Đại lượng

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| mật độ dòng nhiệt qua thành phẳng | $q$ | $k(T_1 - T_2)/d$ | $\mathrm{W/m^2}$ |
| nhiệt để làm nóng một vật | $Q$ | $mc\,\Delta T$ | $\mathrm{J}$ |
| nhiệt dung riêng của thức ăn | $c_p$ | $x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ | $\mathrm{J/(kg\,K)}$ |
| hệ số khuếch tán nhiệt | $D$ | $k/(\rho c_p)$ | $\mathrm{m^2/s}$ |
| thời gian khuếch tán | $t$ | $\sim L^2/D$ | $\mathrm{s}$ |
| thời gian để tâm của tấm đạt $T_\mathrm{c}$ | $t$ | $\frac{L^2}{\pi^2 D}\ln\bigl(\frac{4}{\pi}\frac{T_\mathrm{s} - T_0}{T_\mathrm{s} - T_\mathrm{c}}\bigr)$ | $\mathrm{s}$ |
| độ sâu của nửa bước nhảy nhiệt độ ở bề mặt | $x$ | $0{,}954\sqrt{Dt}$ | $\mathrm{m}$ |
| hằng số thời gian của hình cầu | $\tau$ | $R^2/(\pi^2 D)$ | $\mathrm{s}$ |
| thời gian để tâm của hình cầu đạt $T_\mathrm{c}$ | $t$ | $\tau\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ | $\mathrm{s}$ |
| thông lượng nhiệt từ chất lưu vào bề mặt | $q$ | $h\,(T_\mathrm{f} - T_\mathrm{s})$ | $\mathrm{W/m^2}$ |
| số Biot | $\mathrm{Bi}$ | $hR/k$ | $1$ |
| hằng số thời gian của vật nóng lên như một khối | $\tau$ | $mc/(hA)$ | $\mathrm{s}$ |
| công suất trên mỗi đơn vị thể tích của đun nóng điện môi | $p$ | $\omega\varepsilon_0\varepsilon''E^2$ | $\mathrm{W/m^3}$ |
| tốc độ của sóng tính từ các chỗ nóng | $v$ | $2\ell f$ | $\mathrm{m/s}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $q$ | mật độ dòng nhiệt, công suất trên một đơn vị diện tích | @sec:cok-heat-flow |
| $k$ | độ dẫn nhiệt | @sec:cok-heat-flow |
| $d$ | bề dày của thành | @sec:cok-heat-flow |
| $T_1$, $T_2$ | nhiệt độ ở hai mặt của thành | @sec:cok-heat-flow |
| $Q$ | nhiệt cần để làm nóng một vật | @sec:cok-heat-flow |
| $c$, $c_p$ | nhiệt dung riêng, nhiệt dung riêng đẳng áp | @sec:cok-heat-flow |
| $x_\mathrm{w}$ | tỉ lệ khối lượng nước trong thức ăn | @sec:cok-heat-flow |
| $c_{p,\mathrm{w}}$, $c_{p,\mathrm{d}}$ | nhiệt dung riêng của nước và của phần khô trong thức ăn | @sec:cok-heat-flow |
| $\rho$ | khối lượng riêng | @sec:cok-diffusion |
| $D$ | hệ số khuếch tán nhiệt | @sec:cok-diffusion |
| $L$ | bề dày của tấm | @sec:cok-diffusion |
| $s$ | thừa số của phép đổi tỉ lệ | @sec:cok-diffusion |
| $T_0$ | nhiệt độ ban đầu của thức ăn | @sec:cok-diffusion |
| $T_\mathrm{s}$ | nhiệt độ của bề mặt, được giữ cố định trong các mô hình khuếch tán | @sec:cok-diffusion |
| $\theta$ | phần bước nhảy nhiệt độ còn phải tới, $(T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ | @sec:cok-diffusion |
| $T_\mathrm{c}$, $\theta_\mathrm{c}$ | nhiệt độ và $\theta$ ở tâm | @sec:cok-diffusion |
| $m$ | khối lượng của miếng thức ăn | @sec:cok-diffusion |
| $R$ | bán kính của quả trứng mô hình | @sec:cok-egg |
| $r$ | khoảng cách tới tâm quả trứng | @sec:cok-egg |
| $T_\mathrm{w}$ | nhiệt độ của nước quanh quả trứng | @sec:cok-egg |
| $\tau$ | hằng số thời gian của hình cầu, $R^2/(\pi^2 D)$ | @sec:cok-egg |
| $h$ | hệ số truyền nhiệt | @sec:cok-surface |
| $T_\mathrm{f}$ | nhiệt độ của chất lưu ở xa thức ăn | @sec:cok-surface |
| $\mathrm{Bi}$ | số Biot | @sec:cok-surface |
| $A$ | diện tích bề mặt của một vật | @sec:cok-surface |
| $\tau$ | hằng số thời gian của vật nóng lên như một khối, $mc/(hA)$ | @sec:cok-surface |
| $\lambda$ | bước sóng | @sec:cok-microwave |
| $f$ | tần số của sóng | @sec:cok-microwave |
| $E$, $E_0$ | điện trường của sóng, và biên độ của nó | @sec:cok-microwave |
| $\omega$ | tần số góc, $2\pi f$ | @sec:cok-microwave |
| $\varepsilon'$, $\varepsilon''$ | phần thực và phần tổn hao của hằng số điện môi tương đối | @sec:cok-microwave |
| $\varepsilon_0$ | hằng số điện của chân không | @sec:cok-microwave |
| $p$ | công suất trên mỗi đơn vị thể tích | @sec:cok-microwave |
| $\ell$ | khoảng cách giữa hai chỗ nóng cạnh nhau | @sec:cok-microwave |
| $v$ | tốc độ của sóng | @sec:cok-microwave |
| $a$ | bán kính của lõi còn lỏng của quả trứng | @sec:cok-egg-lab |
