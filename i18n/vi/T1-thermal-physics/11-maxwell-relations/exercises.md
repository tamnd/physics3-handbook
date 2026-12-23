---
title: Bài tập
source: content/T1-thermal-physics/11-maxwell-relations/exercises.md
source_hash: "d8de0045"
translator: agent
reviewed_by: ""
---

## Độ dốc và biến được giữ cố định

::: exercise exr:mxr-cyclic-gas {level=1 kind=derivation}
Một chất khí mà phân tử có thể tích riêng tuân theo $p = nRT/(V - nb)$, trong đó $b$ là hằng số. (a) Tìm $(\partial p/\partial T)_V$, $(\partial p/\partial V)_T$ và $(\partial V/\partial T)_p$. (b) Dùng chúng kiểm tra quy tắc vòng @eq:mxr-cyclic. (c) Tìm $\alpha_V$ và $\kappa_T$, và chứng tỏ rằng chúng dần tới các giá trị của khí lí tưởng khi $b$ dần tới không.
:::

::: exercise exr:mxr-gas-water {level=1 kind=computation}
So sánh không khí và nước ở \qty{25}{°C} và \qty{1}{bar}. Coi không khí là khí lí tưởng, và dùng các giá trị của nước trong @sec:mxr-derivatives. (a) Tìm $\alpha_V$ và $\kappa_T$ của không khí. (b) Chúng lớn gấp bao nhiêu lần các giá trị của nước? (c) Tỉ số nào trong hai tỉ số ấy giải thích vì sao bình kín đầy nước dễ vỡ hơn bình kín đầy không khí?
:::

::: exercise exr:mxr-mercury {level=2 kind=computation}
Bầu và ống của một nhiệt kế được đổ đầy thủy ngân rồi hàn kín, không chừa khoảng trống. Lấy $\alpha_V = \qty{1.81e-4}{K^{-1}}$ và $\kappa_T = \qty{4.0e-11}{Pa^{-1}}$ cho thủy ngân. (a) Coi thủy tinh là cứng, tìm độ tăng áp suất cho mỗi kelvin. (b) Thủy tinh nở với $\alpha_V = \qty{2.6e-5}{K^{-1}}$. Tìm lại độ tăng ấy. (c) Tìm áp suất sau khi ấm thêm \qty{10}{K}, và cho biết vì sao nhiệt kế phải chừa một khoảng trống phía trên thủy ngân.
:::

## Các hệ thức

::: exercise exr:mxr-enthalpy {level=2 kind=derivation}
(a) Từ $\mathrm{d}H = T\,\mathrm{d}S + V\,\mathrm{d}p$, suy ra $(\partial T/\partial p)_S = (\partial V/\partial S)_p$. (b) Viết $(\partial V/\partial S)_p$ thành $(\partial V/\partial T)_p/(\partial S/\partial T)_p$, và chứng tỏ rằng hệ thức cho ra @eq:mxr-dt-dp. (c) Tìm $(\partial T/\partial p)_S$ cho một mol khí lí tưởng có $C_p = \tfrac{7}{2}R$ ở \qty{300}{K} và \qty{1.0}{bar}.
:::

::: exercise exr:mxr-square-read {level=1 kind=context}
Vẽ lại hình vuông của @fig:fre-square theo trí nhớ. (a) Đọc từ đó hệ thức đến từ $F$, và giải thích dấu của nó bằng quy tắc của @sec:mxr-relations. (b) Làm như thế với $G$. (c) Vì sao hai hệ thức này hữu ích nhất trên bàn thí nghiệm?
:::

::: exercise exr:mxr-wrong-sign {level=2 kind=derivation}
Một sinh viên viết $(\partial S/\partial p)_T = +(\partial V/\partial T)_p$. (a) Dùng entropy của khí lí tưởng, $S = nC_p\ln T - nR\ln p$ cộng một hằng số, để tìm $(\partial S/\partial p)_T$. (b) Tìm $(\partial V/\partial T)_p$, và chứng tỏ rằng sinh viên viết sai dấu. (c) Giải thích bằng lời: chất khí làm gì với nhiệt khi bị nén ở nhiệt độ không đổi?
:::

## Nước, kim loại và chất khí

::: exercise exr:mxr-cold-water {level=2 kind=data}
Ở \qty{2}{°C} và \qty{1}{atm}, NIST WebBook cho nước khối lượng riêng \qty{999.943}{kg/m^3}, $\alpha_V = \qty{-3.27e-5}{K^{-1}}$ và $c_p = \qty{4213}{J/(kg.K)}$ [@lemmon2026]. Một kilôgam nước bị nén thêm \qty{100}{bar}. (a) Tìm độ biến thiên entropy của nó ở nhiệt độ không đổi, và nhiệt lượng nó nhận vào. (b) Tìm độ biến thiên nhiệt độ của nó khi bị nén nhanh, ở entropy không đổi. (c) So sánh cả hai dấu với dấu của nước ở \qty{25}{°C} trong @ex:mxr-squeeze.
:::

::: exercise exr:mxr-deep-squeeze {level=2 kind=estimation}
Nước ở \qty{25}{°C} chìm nhanh từ mặt biển xuống độ sâu \qty{4}{km}, nơi áp suất gần \qty{40}{MPa}. Coi đó là nước tinh khiết, dùng $(\partial T/\partial p)_S$ của @sec:mxr-uses, và cho rằng entropy của nước giữ nguyên. (a) Ước lượng độ ấm lên của nước. (b) Vì sao các nhà hải dương học so sánh các khối nước sâu bằng một nhiệt độ đã hiệu chỉnh cho độ ấm lên này?
:::

::: exercise exr:mxr-aluminium {level=1 kind=computation}
Lấy $\alpha_L = \qty{23.1e-6}{K^{-1}}$, $\kappa_T = \qty{1.32e-11}{Pa^{-1}}$, $\rho = \qty{2700}{kg/m^3}$ và $c_p = \qty{897}{J/(kg.K)}$ cho nhôm ở \qty{25}{°C}. (a) Tìm $c_p - c_V$ theo @eq:mxr-cp-cv. (b) Tìm tỉ lệ của nó so với $c_p$, và so sánh với đồng trong @ex:mxr-copper.
:::

::: exercise exr:mxr-vdw-energy {level=3 kind=derivation}
Khí van der Waals có $p = nRT/(V - nb) - an^2/V^2$. (a) Dùng @eq:mxr-energy để tìm $(\partial U/\partial V)_T$. (b) Chứng tỏ rằng $U = C_V T - an^2/V$ cộng một hằng số, khi $C_V$ không phụ thuộc vào $V$. (c) Một mol cacbon điôxit, với $a = \qty{0.364}{Pa.m^6/mol^2}$, giãn nở từ \qty{1.0}{L} tới \qty{2.0}{L} ở nhiệt độ không đổi. Tìm độ biến thiên năng lượng của nó.
:::

::: exercise exr:mxr-hot-water {level=2 kind=data}
Ở \qty{80}{°C} và \qty{1}{atm}, nước có $\rho = \qty{971.79}{kg/m^3}$, $\alpha_V = \qty{6.414e-4}{K^{-1}}$ và $\kappa_T = \qty{4.614e-10}{Pa^{-1}}$ [@lemmon2026]. (a) Tìm $(\partial p/\partial T)_V$ và áp suất trong $(\partial U/\partial V)_T$. (b) So sánh nó với \qty{1.70e8}{Pa} ở \qty{25}{°C}. (c) Tìm $c_p - c_V$, và so sánh với các giá trị của WebBook $c_p = \qty{4196.75}{J/(kg.K)}$ và $c_V = \qty{3872.84}{J/(kg.K)}$.
:::

## Cao su

::: exercise exr:mxr-band-heat {level=2 kind=computation}
Một dây cao su tự nhiên có $L_0 = \qty{9.0}{cm}$ và $A_0 = \qty{7.0}{mm^2}$, với $\mu = \qty{0.40}{MPa}$ ở \qty{295}{K}. Dây được kéo chậm tới gấp đôi chiều dài, ở nhiệt độ không đổi \qty{295}{K}. (a) Tìm lực căng của dây lúc cuối. (b) Tìm công thực hiện lên dây. (c) Năng lượng của dây không đổi. Tìm nhiệt lượng dây nhả ra không khí và độ biến thiên entropy của dây.
:::

::: exercise exr:mxr-steel-wire {level=3 kind=computation}
Một dây thép ở \qty{298}{K} có $\alpha_L = \qty{12e-6}{K^{-1}}$, $\rho = \qty{7850}{kg/m^3}$ và $c = \qty{450}{J/(kg.K)}$. Ở chiều dài không đổi, lực căng của nó giảm khi ấm lên, theo $(\partial f/\partial T)_L = -EA\alpha_L$, trong đó $E$ là môđun Young và $A$ là tiết diện của dây. (a) Chứng tỏ rằng kéo nhanh làm nhiệt độ của dây thay đổi $\mathrm{d}T = -T\alpha_L\,\mathrm{d}\sigma/(\rho c)$, với $\sigma = f/A$ là ứng suất. (b) Tìm độ thay đổi ấy khi ứng suất tăng nhanh từ không lên \qty{200}{MPa}. (c) So sánh dấu và độ lớn của nó với dây cao su của @ex:mxr-band-twice.
:::

::: exercise exr:mxr-chain-four {level=1 kind=computation}
Một chuỗi đồ chơi có $N = 4$ mắt xích dài $b$, mỗi mắt xích chỉ sang phải hoặc sang trái. (a) Liệt kê số hình dạng $\Omega$ ứng với mỗi số $n$ mắt xích sang phải, cùng chiều dài $L$ đi kèm. (b) Tìm độ biến thiên entropy, tính theo đơn vị $k_\mathrm{B}$, khi chuỗi đi từ $L = 0$ tới $L = 2b$, và tới $L = 4b$. (c) So sánh kết quả thứ nhất với phép gần đúng của @der:mxr-chain.
:::

::: exercise exr:mxr-lab-ratio {level=2 kind=data}
Dùng @tbl:mxr-lab-heat. (a) Tìm $\mu$ ở \qty{52}{°C} với chiều dài tự nhiên \qty{9.0}{cm}. (b) Chiều dài tự nhiên tăng thêm $2{,}2 \times 10^{-4}$ lần chính nó cho mỗi kelvin. Tìm chiều dài tự nhiên ở \qty{52}{°C}, rồi tìm lại $\mu$. (c) So sánh cả hai tỉ số $\mu(\qty{52}{°C})/\mu(\qty{22}{°C})$ với tỉ số các nhiệt độ tuyệt đối.
:::
