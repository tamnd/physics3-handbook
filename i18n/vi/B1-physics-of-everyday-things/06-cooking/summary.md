---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/06-cooking/summary.md
source_hash: "95b005d5"
translator: agent
reviewed_by: ""
---

- Dòng nhiệt. Nhiệt truyền qua thành chảo từ mặt nóng sang mặt lạnh. Qua thành phẳng dày $d$, mật độ dòng nhiệt là $q = k(T_1 - T_2)/d$ (@eq:cok-flux), với độ dẫn nhiệt $k$. Thức ăn dẫn nhiệt gần như nước, $\qty{0.6}{W/(m K)}$, còn kim loại tốt hơn hàng trăm lần. Làm nóng khối lượng $m$ thêm $\Delta T$ cần $Q = mc\,\Delta T$ (@eq:cok-heat), và thức ăn có tỉ lệ nước $x_\mathrm{w}$ có nhiệt dung riêng vào khoảng $c_p = x_\mathrm{w}c_{p,\mathrm{w}} + (1 - x_\mathrm{w})c_{p,\mathrm{d}}$ (@eq:cok-mix). Quả trứng $\qty{60}{g}$ chỉ cần $\qty{17.4}{kJ}$ để chín, nên thời gian nấu không do năng lượng quyết định.
- Thời gian khuếch tán. Cân bằng năng lượng của một lớp mỏng cho phương trình truyền nhiệt $\partial T/\partial t = D\,\partial^2 T/\partial x^2$ (@eq:cok-heat-equation), với hệ số khuếch tán nhiệt $D = k/(\rho c_p)$ (@eq:cok-diffusivity), bằng $\qty{1.43e-7}{m^2/s}$ với nước ở $\qty{20}{°C}$. Mọi thời gian trong bài toán có kích thước $L$ đều bằng một số thuần túy nhân với $L^2/D$ (@eq:cok-diffusion-time): kích thước gấp đôi thì lâu gấp bốn. Tấm dày $L$ có hai mặt được giữ ở $T_\mathrm{s}$ thì tâm đạt $T_\mathrm{c}$ sau $t = (L^2/\pi^2 D)\ln\bigl((4/\pi)(T_\mathrm{s} - T_0)/(T_\mathrm{s} - T_\mathrm{c})\bigr)$ (@eq:cok-slab-time), bằng $\qty{12.7}{min}$ với miếng bít tết $\qty{2}{cm}$. Gần một mặt, bước nhảy nhiệt độ lan theo $\operatorname{erf}(x/2\sqrt{Dt})$ (@eq:cok-erf). Với các vật cùng hình dạng, $t \propto m^{2/3}$ (@eq:cok-mass-law); thời gian quay gà tây của USDA cho hệ số góc $0{,}68 \pm 0{,}05$.
- Luộc trứng. Quả trứng mô hình là hình cầu có khối lượng riêng của nước và $D = \qty{1.5e-7}{m^2/s}$. Tâm của nó đạt $T_\mathrm{c}$ sau $t = (R^2/\pi^2 D)\ln\bigl(2(T_\mathrm{w} - T_0)/(T_\mathrm{w} - T_\mathrm{c})\bigr)$ (@eq:cok-egg-time), với các thời gian dài hơn $\tau = R^2/(\pi^2 D)$. Quả trứng $\qty{60}{g}$ luộc chín, tâm ở $\qty{85}{°C}$, sau $\qty{16.9}{min}$ nếu lấy từ tủ lạnh và $\qty{15.7}{min}$ nếu để trong phòng. Nó luộc lòng đào, mép lòng đỏ ở $\qty{63}{°C}$, sau $\qty{4.8}{min}$ và $\qty{3.8}{min}$. Trên Phan Xi Păng nước sôi ở $\qty{89.5}{°C}$, và luộc chín trứng mất $\qty{24.2}{min}$, lâu hơn 43 phần trăm.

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
| $T_\mathrm{s}$ | nhiệt độ mà hai mặt được giữ | @sec:cok-diffusion |
| $\theta$ | phần bước nhảy nhiệt độ còn phải tới, $(T - T_\mathrm{s})/(T_0 - T_\mathrm{s})$ | @sec:cok-diffusion |
| $T_\mathrm{c}$, $\theta_\mathrm{c}$ | nhiệt độ và $\theta$ ở tâm | @sec:cok-diffusion |
| $m$ | khối lượng của miếng thức ăn | @sec:cok-diffusion |
| $R$ | bán kính của quả trứng mô hình | @sec:cok-egg |
| $r$ | khoảng cách tới tâm quả trứng | @sec:cok-egg |
| $T_\mathrm{w}$ | nhiệt độ của nước quanh quả trứng | @sec:cok-egg |
| $\tau$ | hằng số thời gian của hình cầu, $R^2/(\pi^2 D)$ | @sec:cok-egg |
