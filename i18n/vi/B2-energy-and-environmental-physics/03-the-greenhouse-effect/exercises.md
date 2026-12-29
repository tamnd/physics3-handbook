---
title: Bài tập
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/exercises.md
source_hash: "9c332392"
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

## Cưỡng bức

::: exercise exr:ghg-dry-lapse (Không khí khô và không khí lặng) {level=1 kind=computation}
Lấy $T_\mathrm{e} = \qty{255.4}{K}$ và độ cao phát xạ $z_\mathrm{e} = \qty{5.02}{km}$ của @sec:ghg-forcing. (a) Tìm nhiệt độ bề mặt theo @eq:ghg-emission-height nếu không khí lạnh đi theo độ cao với tốc độ khô $\qty{9.76}{K/km}$. (b) Tìm nó nếu không khí có cùng một nhiệt độ ở mọi độ cao. (c) Với tốc độ khô, độ cao phát xạ bằng bao nhiêu thì bề mặt ở $\qty{288}{K}$?
:::

::: exercise exr:ghg-doublings (Không khí ít và không khí nhiều) {level=1 kind=computation}
Dùng @eq:ghg-forcing-log với $C_0 = \qty{278}{µmol/mol}$. (a) Tìm cưỡng bức khi $C = \qty{180}{µmol/mol}$, một giá trị mô hình. (b) Lượng cacbon điôxit nào cho cưỡng bức $\qty{1.00}{W/m^2}$? (c) Mức tăng từ 180 lên $\qty{278}{µmol/mol}$ và mức tăng từ 278 lên $\qty{424.61}{µmol/mol}$ cho cưỡng bức gần bằng nhau. Tìm cưỡng bức ứng với mỗi µmol/mol của từng mức tăng, và tỉ số của chúng.
:::

::: exercise exr:ghg-keeling-future (Khi nào xu hướng đạt tới một lần nhân đôi) {level=2 kind=data}
Dùng xu hướng khớp $a + b\tau + c\tau^2$ của @eq:ghg-keeling-fit với các giá trị $a$, $b$ và $c$ đã cho. (a) Vào năm nào xu hướng đạt tới $2C_0 = \qty{556}{µmol/mol}$? (b) Khi đó $C$ tăng nhanh tới mức nào? (c) Khi đó cưỡng bức tăng nhanh tới mức nào, theo @eq:ghg-forcing-log? So sánh với $\qty{0.0321}{W/m^2}$ mỗi năm của năm 2025. (d) Nêu một lí do để không tin vào năm tìm được ở câu (a).
:::

::: exercise exr:ghg-square-root (Hai cánh giảm chậm) {level=3 kind=derivation}
Ở xa tâm, một vạch đơn của chất khí có hai cánh giảm theo nghịch đảo bình phương, $\kappa = \kappa_0\gamma^2/(\tilde\nu - \tilde\nu_0)^2$, với $\gamma$ là một độ rộng không đổi. Dùng quy tắc của @der:ghg-wings, đen ở nơi $\kappa\Sigma > 1$, và coi $\kappa_0\Sigma \gg 1$. (a) Chứng minh rằng phần đen có độ rộng $w = 2\gamma\sqrt{\kappa_0\Sigma}$. (b) Một lần nhân đôi lượng khí làm nó rộng ra bao nhiêu lần? (c) Lấy $w = \qty{30}{cm^-1}$ ngày nay, một giá trị mô hình. Mỗi $\mathrm{cm^{-1}}$ chuyển sang đen làm lượng phát ra giảm $\qty{0.275}{W/m^2}$. Tìm cưỡng bức của lần nhân đôi thứ nhất và của lần thứ hai. (d) So sánh với dải của @der:ghg-wings khi $\ell = \qty{10}{cm^-1}$.
:::

::: exercise exr:ghg-methane (Mêtan so với cacbon điôxit) {level=2 kind=computation}
Dùng số hạng căn của @eq:ghg-methane và bỏ qua phần chồng lấn. (a) Tìm cưỡng bức của một lần nhân đôi mêtan từ $\qty{1745}{nmol/mol}$, lượng của nó vào năm 1998. So sánh nó với một lần nhân đôi cacbon điôxit. (b) Lấy đạo hàm của cả hai công thức. Tìm cưỡng bức của thêm một $\mathrm{nmol/mol}$ mêtan ở $\qty{1745}{nmol/mol}$, và của thêm một $\mathrm{nmol/mol}$ cacbon điôxit ở $\qty{365}{µmol/mol}$. Tìm tỉ số của chúng. (c) Mỗi phân tử mêtan có tác dụng lớn hơn, thế nhưng cưỡng bức của mêtan từ năm 1750 lại nhỏ hơn của cacbon điôxit. Giải thích vì sao.
:::

## Sự nóng lên

::: exercise exr:ghg-clouds (Khoảng giá trị của mây) {level=2 kind=computation}
Báo cáo năm 2021 cho phản hồi mây là $\qty{0.42}{W/(m^2 K)}$, với khoảng 90 phần trăm từ $-0{,}10$ đến 0,94 (@sec:ghg-warming). Giữ nguyên các phản hồi khác của @eq:ghg-feedback-sum và ERF $\qty{3.93}{W/m^2}$. (a) Tìm $\lambda_\mathrm{c}$ và ECS ở mỗi đầu của khoảng giá trị của mây. (b) Khoảng của $\lambda_\mathrm{c}$ như nhau ở hai phía của 1,16. Khoảng của ECS có như nhau ở hai phía của $\qty{3.39}{K}$ không? Giải thích. (c) Phản hồi mây bằng bao nhiêu thì cho ECS bằng $\qty{5}{K}$?
:::

::: exercise exr:ghg-ramp (Một cưỡng bức tăng đều) {level=3 kind=derivation}
Cho cưỡng bức tăng theo đường thẳng, $\Delta F = rt$, bắt đầu từ $\Delta T = 0$ ở $t = 0$. (a) Chứng minh rằng $\Delta T = (r/\lambda_\mathrm{c})\left[t - \tau\left(1 - e^{-t/\tau}\right)\right]$ là nghiệm của @eq:ghg-response, với $\tau = c_\mathrm{a}/\lambda_\mathrm{c}$. (b) Khi $t \gg \tau$, chứng minh rằng $\Delta T$ tụt lại sau độ nóng lên cân bằng của cưỡng bức ở thời điểm đó một lượng $r\tau/\lambda_\mathrm{c}$. (c) Lấy tốc độ năm 2025 của riêng cacbon điôxit, $r = \qty{0.0321}{W/m^2}$ mỗi năm (@sec:ghg-forcing), với $\lambda_\mathrm{c} = \qty{1.16}{W/(m^2 K)}$ và $\tau = \qty{8.0}{yr}$. Tìm tốc độ nóng lên mỗi thập niên sau thời gian dài và độ trễ của câu (b). (d) Tìm tốc độ mỗi thập niên khi có đại dương sâu của @eq:ghg-deep-ocean, $\lambda_\mathrm{c} + \kappa_\mathrm{o} = \qty{2.00}{W/(m^2 K)}$.
:::

::: exercise exr:ghg-imbalance (Phản hồi suy ra từ mức mất cân bằng) {level=2 kind=data}
Ở mọi thời điểm, nhiệt vẫn còn đang chảy vào là $N = \Delta F - \lambda_\mathrm{c}\Delta T$. Trong giai đoạn 2010 đến 2019, cưỡng bức là $\qty{2.42}{W/m^2}$ và độ nóng lên là $\qty{1.03}{K}$, cả hai tính từ 1880 đến 1900 (@sec:ghg-warming). (a) Lấy $N = \qty{1.05}{W/m^2}$, trung bình của CERES trong 2001 đến 2022. Tìm $\lambda_\mathrm{c}$ và ECS với ERF $\qty{3.93}{W/m^2}$. (b) Làm lại với $N = \qty{1.33}{W/m^2}$, trung bình trong 2012 đến 2022. (c) Nêu hai lí do khiến các giá trị này có thể khác $\qty{1.16}{W/(m^2 K)}$ của @eq:ghg-feedback-sum.
:::

## Thí nghiệm bầu trời

::: exercise exr:ghg-setting (Giá trị cài đặt của độ phát xạ) {level=2 kind=data}
Làm lại buổi tối ngày 12 tháng 12 trong @sec:ghg-sky-lab, với $M_\text{b}(\qty{-35.4}{°C}) = \qty{53.50}{W/m^2}$, $M_\text{b}(\qty{17}{°C}) = \qty{148.05}{W/m^2}$ và $\sigma T_\text{air}^4 = \qty{401.9}{W/m^2}$. (a) Một học sinh bỏ số hạng cuối của @eq:ghg-sky-signal và lấy $L_\text{z} = 0{,}95\,M_\text{b}(T_\text{r})$. Tìm $t_\text{z}$, $t_\text{F}$ và $F_\text{down}$. (b) Một học sinh khác quên giá trị cài đặt và lấy $L_\text{z} = M_\text{b}(T_\text{r})$. Tìm $F_\text{down}$. (c) So sánh cả hai sai số với $\qty{336}{W/m^2}$ của thí nghiệm và với $\qty{4}{W/m^2}$ mà một số đọc lệch $\qty{3}{K}$ gây ra.
:::

::: exercise exr:ghg-hemisphere (Từ thiên đỉnh tới cả bầu trời) {level=3 kind=computation}
@eq:ghg-flux-share cho phần $t_\text{F}$ của cửa sổ mà cả bầu trời để lọt qua. (a) Chứng minh rằng $t_\text{F} = 1$ khi $t_\text{z} = 1$. (b) Vì sao hàm dưới dấu tích phân bằng 0 tại $\mu = 0$ khi $t_\text{z} < 1$? (c) Với $t_\text{z} = 0{,}5$, tính tích phân bằng quy tắc Simpson với bốn dải rộng $h = 0{,}25$: $(h/3)[f_0 + 4f_1 + 2f_2 + 4f_3 + f_4]$. So sánh với @tbl:ghg-lab-flux. (d) Tìm số mũ $n$ sao cho $t_\text{z}^n = t_\text{F}$ khi $t_\text{z} = 0{,}5$, và nói nó có ý nghĩa gì với các đường đi nghiêng.
:::
