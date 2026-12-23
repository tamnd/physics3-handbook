---
title: Tóm tắt
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/summary.md
source_hash: "1bffbde7"
translator: agent
reviewed_by: ""
---

- Áp suất của không khí. Không khí ép lên mặt đất bằng trọng lượng của lớp không khí phía trên, có khối lượng $\qty{10332}{kg}$ trên mỗi mét vuông ở mực nước biển. Trong chất lưu đứng yên, áp suất giảm theo độ cao như $\mathrm{d}p/\mathrm{d}z = -\rho g$ (@eq:bol-hydrostatic). Với không khí có một nhiệt độ, điều này cho $p = p_0 e^{-z/H}$ (@eq:bol-isothermal), với độ cao thang $H = RT/(Mg)$ (@eq:bol-scale-height), bằng $\qty{8435}{m}$ ở $\qty{288.15}{K}$. Khí quyển chuẩn Hoa Kỳ năm 1976 cho không khí lạnh đi $\qty{6.5}{K}$ mỗi kilômét và cho $p = p_0(1 - Lz/T_0)^{gM/(RL)}$ dưới $\qty{11}{km}$ (@eq:bol-standard). Trên Phan Xi Păng nó cho $\qty{68.86}{kPa}$, và mô hình đẳng nhiệt cao hơn 1,4 phần trăm. Gần mặt đất áp suất giảm $\qty{12.0}{Pa}$ mỗi mét, và khí áp kế của điện thoại phân biệt được mức đó.
- Nóng chảy, sôi, bay hơi. Làm sôi cạn khối lượng $m$ cần nhiệt $mL_\mathrm{v}$, với $L_\mathrm{v} = \qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$, còn làm tan nước đá cần $L_\mathrm{f} = \qty{334}{kJ/kg}$. Một lít nước từ $\qty{20}{°C}$ cần $\qty{335}{kJ}$ để tới sôi và $\qty{2256}{kJ}$ để sôi cạn. Trong lúc sôi, nhiệt độ của nước đứng yên ở nhiệt độ sôi, và lửa to hơn chỉ tạo hơi nhanh hơn. Nhiệt ẩn là $L_\mathrm{v} = h_\mathrm{v} - h_\mathrm{l}$ và giảm từ $\qty{2501}{kJ/kg}$ ở $\qty{0.01}{°C}$ xuống $\qty{2115}{kJ/kg}$ ở $\qty{149.6}{°C}$. Nước bay hơi ở mọi nhiệt độ, khi các phân tử nhanh nhất rời khỏi mặt nước, và nước nguội đi khi chúng đi. Trong một lọ kín, hơi tích lại cho tới khi số phân tử quay về bằng số rời đi.
- Nhiệt độ sôi. Áp suất hơi bão hòa $p_\mathrm{s}(T)$ là áp suất của hơi cân bằng với chất lỏng (@def:bol-saturation). Với nước, nó bằng $\qty{2.34}{kPa}$ ở $\qty{20}{°C}$ và $\qty{101.4}{kPa}$ ở $\qty{100}{°C}$. Nước sôi ở nhiệt độ $T_\mathrm{b}$ mà tại đó $p_\mathrm{s}(T_\mathrm{b}) = p$ (@eq:bol-boiling), vì chỉ khi ấy bọt hơi mới lớn lên được bên trong nước. Với hơi lí tưởng, thể tích chất lỏng bỏ qua được và $L_\mathrm{v}$ không đổi, phương trình Clausius-Clapeyron $\ln(p_2/p_1) = -(L_\mathrm{v}M/R)(1/T_2 - 1/T_1)$ (@eq:bol-cc) nghiệm đúng. Nó cho nhiệt độ sôi ở mọi áp suất (@eq:bol-cc-boiling). Trên Phan Xi Păng, nước sôi ở $\qty{89.50}{°C}$ theo dữ liệu và $\qty{89.28}{°C}$ theo phương trình. Gần mực nước biển, nhiệt độ sôi giảm khoảng $\qty{3.3}{K}$ mỗi kilômét.

## Đại lượng

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| độ biến thiên của áp suất theo độ cao | $\mathrm{d}p/\mathrm{d}z$ | $-\rho g$ | $\mathrm{Pa/m}$ |
| độ cao thang | $H$ | $RT/(Mg)$ | $\mathrm{m}$ |
| áp suất của không khí có một nhiệt độ | $p$ | $p_0 e^{-z/H}$ | $\mathrm{Pa}$ |
| áp suất của khí quyển chuẩn dưới $\qty{11}{km}$ | $p$ | $p_0(1 - Lz/T_0)^{gM/(RL)}$ | $\mathrm{Pa}$ |
| nhiệt để làm nóng chảy hay làm sôi cạn khối lượng $m$ | $Q$ | $mL$ | $\mathrm{J}$ |
| nhiệt hóa hơi riêng | $L_\mathrm{v}$ | $h_\mathrm{v} - h_\mathrm{l}$ | $\mathrm{J/kg}$ |
| độ dốc của đường cong bão hòa | $\mathrm{d}p_\mathrm{s}/\mathrm{d}T$ | $L_\mathrm{v}M\,p_\mathrm{s}/(RT^2)$ | $\mathrm{Pa/K}$ |
| nhiệt độ sôi ở áp suất $p$ | $T_\mathrm{b}$ | $\bigl(1/T_1 - (R/(L_\mathrm{v}M))\ln(p/p_1)\bigr)^{-1}$ | $\mathrm{K}$ |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $p$ | áp suất của không khí | @sec:bol-pressure |
| $p_0$ | áp suất ở mực nước biển | @sec:bol-pressure |
| $A$ | diện tích đáy của một cột | @sec:bol-pressure |
| $m$ | khối lượng không khí trong một cột, hoặc khối lượng nước | @sec:bol-pressure |
| $z$ | độ cao so với mực nước biển | @sec:bol-pressure |
| $\rho$, $\rho_0$ | khối lượng riêng, và khối lượng riêng ở mặt đất | @sec:bol-pressure |
| $M$ | khối lượng mol | @sec:bol-pressure |
| $T$ | nhiệt độ tuyệt đối | @sec:bol-pressure |
| $H$ | độ cao thang | @sec:bol-pressure |
| $T_0$ | nhiệt độ của khí quyển chuẩn ở mực nước biển | @sec:bol-pressure |
| $L$ | tốc độ lạnh đi của không khí chuẩn theo độ cao | @sec:bol-pressure |
| $L_\mathrm{v}$, $L_\mathrm{f}$ | nhiệt hóa hơi riêng và nhiệt nóng chảy riêng | @sec:bol-phase-changes |
| $h_\mathrm{v}$, $h_\mathrm{l}$ | entanpi trên một kilôgam của hơi và của chất lỏng | @sec:bol-phase-changes |
| $N_\mathrm{A}$ | hằng số Avogadro | @sec:bol-phase-changes |
| $k_\mathrm{B}$ | hằng số Boltzmann | @sec:bol-phase-changes |
| $p_\mathrm{s}$ | áp suất hơi bão hòa | @sec:bol-boiling-point |
| $T_\mathrm{b}$ | nhiệt độ sôi | @sec:bol-boiling-point |
| $d$ | độ sâu của một bọt dưới mặt nước | @sec:bol-boiling-point |
| $\gamma$ | sức căng bề mặt | @sec:bol-boiling-point |
| $r$ | bán kính của một bọt | @sec:bol-boiling-point |
| $\varepsilon$ | năng lượng của một phân tử | @sec:bol-boiling-point |
| $p_1$, $T_1$, $p_2$, $T_2$ | hai điểm trên đường cong bão hòa | @sec:bol-boiling-point |
