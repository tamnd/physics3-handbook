---
title: Bài tập
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/exercises.md
source_hash: "94272268"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy $S_0 = \qty{1361}{W/m^2}$ và $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$ nếu bài không nói khác. Một giá trị được ghi là giá trị mô hình là một số tròn dùng cho mô hình, không phải một số đo.

## Hai phổ

::: exercise exr:ghg-wien (Đá nóng và không khí lạnh) {level=1 kind=computation}
Bề mặt Sao Kim ở $\qty{737}{K}$, còn không khí gần đỉnh tầng khí quyển dưới của Trái Đất ở $\qty{220}{K}$. (a) Tìm bước sóng ở đỉnh phổ của một vật đen ở mỗi nhiệt độ. (b) Đỉnh thứ nhất nằm ở phía ánh nắng hay phía hồng ngoại của mốc phân chia $\qty{4}{µm}$?
:::

## Mô hình lớp

::: exercise exr:ghg-mars (Sao Hoả dưới một lớp) {level=1 kind=computation}
Sao Hoả có nhiệt độ phát xạ $\qty{209.8}{K}$ và nhiệt độ bề mặt trung bình $\qty{214}{K}$ (@tbl:ebl-planets). (a) Tìm nhiệt độ bề mặt của nó dưới một lớp đen. (b) Tìm $\varepsilon$ của một lớp xám cho nhiệt độ bề mặt đo được. (c) Sao Hoả có một khí quyển mỏng gần như toàn là cacbon điôxit. Giải thích trong một câu vì sao $\varepsilon$ nhỏ.
:::

::: exercise exr:ghg-half (Một lớp hấp thụ một nửa) {level=1 kind=computation}
@fig:ghg-ex-half cho thấy một lớp xám với $\varepsilon = 0{,}5$, một giá trị mô hình, phía trên một hành tinh hấp thụ $F = \qty{241.2}{W/m^2}$ ánh nắng. (a) Tìm $T_\mathrm{s}$ và $T_\mathrm{a}$. (b) Tìm bốn dòng hồng ngoại được đánh dấu trên hình. (c) Kiểm tra rằng các dòng đi ra vũ trụ cộng lại bằng $F$.

:::

::: figure fig:ghg-ex-half {fig=b2-03-ex-half width=0.7}
Một lớp xám với $\varepsilon = 0{,}5$ phía trên một bề mặt. Cần tìm bốn dòng hồng ngoại A, B, C và D. A rời bề mặt, B đi qua lớp, C đi từ lớp ra vũ trụ và D đi từ lớp xuống bề mặt.
:::

::: exercise exr:ghg-slope (Bề mặt nhạy đến mức nào?) {level=2 kind=derivation}
(a) Lấy đạo hàm @eq:ghg-grey và chứng minh rằng $\mathrm{d}T_\mathrm{s}/\mathrm{d}\varepsilon = T_\mathrm{s}/[4(2-\varepsilon)]$. (b) Tính giá trị của nó tại $T_\mathrm{s} = \qty{288}{K}$ và $\varepsilon = 0{,}763$. (c) Khi $\varepsilon$ tăng 0,01, bề mặt ấm thêm bao nhiêu? So sánh với kết quả tính trực tiếp từ @eq:ghg-grey.
:::

::: exercise exr:ghg-venus (Một trăm lớp) {level=3 kind=estimation}
Sao Kim có $T_\mathrm{e} = \qty{226.6}{K}$ và bề mặt ở $\qty{737}{K}$. (a) @eq:ghg-layers cần bao nhiêu lớp đen để cho bề mặt này? (b) Mỗi lớp phải hấp thụ mọi hồng ngoại. Khí quyển của Sao Kim có áp suất ở bề mặt là $\qty{92}{bar}$, và 96,5 phần trăm số phân tử của nó là cacbon điôxit [@williams2024venus]. Ước lượng khối lượng cacbon điôxit phía trên mỗi mét vuông, với $g = \qty{8.87}{m/s^2}$, và so sánh với $\qty{6.66}{kg/m^2}$ của Trái Đất (@ex:ghg-column). (c) Nêu một lí do khiến khí quyển thật của Sao Kim không phải là một chồng lớp mỏng.
:::

::: exercise exr:ghg-sun-layer (Một lớp hấp thụ ánh nắng) {level=3 kind=derivation}
Trong khí quyển thật, lớp hấp thụ một phần ánh nắng. Cho một lớp đen hấp thụ $A = \qty{77.6}{W/m^2}$ ánh nắng, và bề mặt hấp thụ phần còn lại của $F = \qty{241.2}{W/m^2}$. (a) Viết cân bằng của hành tinh và của lớp. (b) Chứng minh rằng $\sigma T_\mathrm{s}^4 = 2F - A$, và tìm $T_\mathrm{s}$. (c) So với @ex:ghg-one-layer, ánh nắng bị hấp thụ trong khí quyển làm bề mặt ấm lên hay lạnh đi?
:::

## Các khí hấp thụ

::: exercise exr:ghg-1959 (Cột khí năm 1959) {level=1 kind=computation}
Lượng cacbon điôxit trung bình ở Mauna Loa là $\qty{315.98}{µmol/mol}$ vào năm 1959 [@noaagml2026]. Làm theo @ex:ghg-column. (a) Tìm số mol và khối lượng cacbon điôxit phía trên mỗi mét vuông. (b) Tìm bề dày của lớp khí nếu là khí tinh khiết ở $\qty{101325}{Pa}$ và $\qty{288}{K}$. (c) Đến năm 2024, cột khí đã tăng thêm bao nhiêu phần?
:::

::: exercise exr:ghg-cell (Một bình cacbon điôxit) {level=2 kind=data}
Một học sinh chiếu hồng ngoại có một bước sóng, ở sườn của dải $\qty{15}{µm}$, qua một bình chứa cacbon điôxit. Học sinh thay đổi khối lượng khí $\Sigma$ trên mỗi mét vuông của đường đi và đọc phần $P/P_0$ đi qua được. @fig:ghg-ex-cell cho thấy các số đọc. Đây là các giá trị mô hình, không phải số đo.

| $\Sigma$ ($\mathrm{kg/m^2}$) | 0 | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 |
| --- | --- | --- | --- | --- | --- | --- |
| $P/P_0$ | 1,000 | 0,670 | 0,449 | 0,301 | 0,202 | 0,135 |

: Phần chùm tia đi qua bình theo khối lượng cacbon điôxit trên đường đi. Giá trị mô hình. {#tbl:ghg-ex-cell}

(a) Vẽ $\ln(P/P_0)$ theo $\Sigma$ và tìm $\kappa$ từ độ dốc. (b) Tìm khối lượng khí làm chùm tia giảm còn một nửa. (c) Tìm phần của bước sóng này đi qua được toàn bộ lượng cacbon điôxit phía trên một mét vuông, $\qty{6.66}{kg/m^2}$.

:::

::: figure fig:ghg-ex-cell {fig=b2-03-ex-cell width=0.75}
Phần chùm tia đi qua được một bình cacbon điôxit theo khối lượng khí trên mỗi mét vuông của đường đi. Giá trị mô hình.
:::

::: exercise exr:ghg-bt (Đọc phổ nhìn từ vũ trụ) {level=2 kind=data}
@fig:ghg-ex-bt cho thấy nhiệt độ sáng của phổ trong @fig:ghg-cris từ $\qty{650}{cm^-1}$ đến $\qty{1100}{cm^-1}$. (a) Đọc nhiệt độ sáng gần $\qty{900}{cm^-1}$ và gần $\qty{680}{cm^-1}$. (b) Khí quyển chuẩn ở $\qty{288.15}{K}$ tại mặt đất và lạnh đi $\qty{6.5}{K/km}$ tới độ cao $\qty{11}{km}$ [@ussa1976]. Ở độ cao nào nó có nhiệt độ $\qty{216.65}{K}$? (c) Độ chói năng lượng của một vật đen trên một đơn vị số sóng tỉ lệ với $\tilde\nu^3/(e^{hc\tilde\nu/(k_\mathrm{B}T)} - 1)$, với $hc/k_\mathrm{B} = \qty{1.4388}{cm.K}$. Ở $\qty{667}{cm^-1}$, một vật đen ở $\qty{298}{K}$ phát ra nhiều gấp bao nhiêu lần một vật đen ở $\qty{216}{K}$?

:::

::: figure fig:ghg-ex-bt {fig=b2-03-ex-bt width=0.9}
Nhiệt độ sáng của hồng ngoại rời Trái Đất, từ $\qty{650}{cm^-1}$ đến $\qty{1100}{cm^-1}$, theo phổ trong @fig:ghg-cris [@han2012cris].
:::
