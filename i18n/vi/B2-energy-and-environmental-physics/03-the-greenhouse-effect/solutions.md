---
title: Lời giải
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/solutions.md
source_hash: "5f889258"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:ghg-ready
1. Thông lượng được hấp thụ là $\qty{1361}{W/m^2} \times 0{,}709/4 = \qty{241.2}{W/m^2}$, nên $T_\mathrm{e} = (\qty{241.2}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{255.4}{K}$.
2. $T = (\qty{390}{W/m^2}/\qty{5.670e-8}{W/(m^2 K^4)})^{1/4} = \qty{288}{K}$.
3. $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{1000}{K} = \qty{2.898e-6}{m} = \qty{2.90}{µm}$.
4. Phương trình thứ nhất cho $y = 2x$. Khi đó $x - 4x = -3$, nên $x = 1$ và $y = 2$.
:::

::: answer chk:ghg-spectra
1. $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{3000}{K} = \qty{0.966}{µm}$, trong vùng hồng ngoại gần.
2. $100 - 99{,}86 = 0{,}14$ phần trăm.
3. Theo định luật Kirchhoff, một chất khí chỉ phát xạ tốt ở những bước sóng mà nó hấp thụ tốt. Một chất khí trong suốt với hồng ngoại sẽ không gửi xuống chút hồng ngoại nào. Khí quyển gửi xuống $\qty{346.4}{W/m^2}$, nên nó phải hấp thụ mạnh trong vùng hồng ngoại.
:::

::: answer chk:ghg-layer
1. $T_\mathrm{a} = T_\mathrm{e}$. Chỉ có lớp gửi hồng ngoại ra vũ trụ, nên tự nó phải phát ra toàn bộ lượng ánh nắng được hấp thụ $F = \sigma T_\mathrm{e}^4$.
2. $T_\mathrm{s} = \qty{255.4}{K} \times (2/1{,}5)^{1/4} = \qty{274.4}{K}$.
3. Ở trạng thái dừng, hành tinh phải phát ra đúng bằng lượng nó hấp thụ, và lớp không làm thay đổi lượng ánh nắng được hấp thụ. Chỉ có nguồn của hồng ngoại thay đổi, từ mặt đất sang lớp.
:::

::: answer chk:ghg-gases
1. Ôxi có hai nguyên tử giống nhau, và dao động duy nhất của nó, mode co giãn, giữ lưỡng cực bằng 0. Cacbon điôxit có mode uốn và mode co giãn phản đối xứng, hai mode này đẩy điện tích lệch về một phía và làm lưỡng cực thay đổi.
2. $\lambda = 1/(\qty{667}{cm^-1}) = \qty{1.50e-3}{cm} = \qty{15.0}{µm}$.
3. $e^{-3} = 0{,}050$, tức 5 phần trăm.
4. Trong dải này, khí quyển hấp thụ hồng ngoại của mặt biển trước khi nó ra tới vũ trụ. Hồng ngoại thoát ra đến từ lớp không khí cao và lạnh, gần $\qty{217}{K}$ trong khí quyển chuẩn.
:::

## Bài tập

::: answer exr:ghg-wien
(a) $\qty{3.93}{µm}$ và $\qty{13.2}{µm}$. (b) Ở phía ánh nắng, thấp hơn một chút so với $\qty{4}{µm}$.
:::

::: solution exr:ghg-wien
(a) Theo @eq:ghg-wien, $\lambda_\text{max} = \qty{2.898e-3}{m.K}/\qty{737}{K} = \qty{3.93}{µm}$, và $\qty{2.898e-3}{m.K}/\qty{220}{K} = \qty{13.2}{µm}$. (b) $\qty{3.93}{µm}$ nằm thấp hơn mốc phân chia một chút. Bề mặt nóng của Sao Kim phát ra phần lớn công suất của nó dưới $\qty{4}{µm}$. Vì vậy cách phân chia của @fig:ghg-two-spectra chỉ dùng được cho các vật có nhiệt độ gần nhiệt độ của Trái Đất.
:::

::: answer exr:ghg-mars
(a) $\qty{249.5}{K}$. (b) $\varepsilon = 0{,}15$. (c) Khí quyển của Sao Hoả loãng đến mức nó chứa rất ít khí trên mỗi mét vuông.
:::

::: solution exr:ghg-mars
(a) Theo @eq:ghg-one-layer, $T_\mathrm{s} = 1{,}1892 \times \qty{209.8}{K} = \qty{249.5}{K}$, cao hơn nhiều so với giá trị đo được $\qty{214}{K}$. (b) Theo @ex:ghg-grey, $\varepsilon = 2 - 2(209{,}8/214)^4 = 2 - 2 \times 0{,}9238 = 0{,}15$. (c) Áp suất ở bề mặt Sao Hoả là $\qty{0.00636}{bar}$ (@tbl:ebl-planets), nên cột khí nhỏ, dù gần như toàn bộ là cacbon điôxit. Theo @eq:ghg-beam, một $\Sigma$ nhỏ hấp thụ ít ở xa tâm các dải. Đáp số của câu (b) chỉ gần đúng, vì $\varepsilon$ phụ thuộc vào luỹ thừa bậc bốn của một tỉ số gần bằng 1.
:::

::: answer exr:ghg-half
(a) $T_\mathrm{s} = \qty{274.4}{K}$, $T_\mathrm{a} = \qty{230.8}{K}$. (b) A = $\qty{321.6}{W/m^2}$, B = $\qty{160.8}{W/m^2}$, C = D = $\qty{80.4}{W/m^2}$. (c) B + C = $\qty{241.2}{W/m^2}$.
:::

::: solution exr:ghg-half
(a) Theo @eq:ghg-grey, $T_\mathrm{s} = \qty{255.4}{K} \times (2/1{,}5)^{1/4} = \qty{255.4}{K} \times 1{,}0746 = \qty{274.4}{K}$, và $T_\mathrm{a} = T_\mathrm{s}/2^{1/4} = \qty{230.8}{K}$. (b) A $= \sigma T_\mathrm{s}^4 = 2F/(2-\varepsilon) = \qty{482.5}{W/m^2}/1{,}5 = \qty{321.6}{W/m^2}$. B $= (1-\varepsilon)$A $= \qty{160.8}{W/m^2}$. Lớp có $\sigma T_\mathrm{a}^4 = \text{A}/2 = \qty{160.8}{W/m^2}$, nên C = D $= \varepsilon\sigma T_\mathrm{a}^4 = \qty{80.4}{W/m^2}$. (c) B + C $= \qty{160.8}{W/m^2} + \qty{80.4}{W/m^2} = \qty{241.2}{W/m^2} = F$. Bề mặt cũng cân bằng: nó nhận $F$ + D $= \qty{321.6}{W/m^2}$, đúng bằng A.
:::

::: answer exr:ghg-slope
(b) $\qty{58}{K}$ cho mỗi đơn vị của $\varepsilon$. (c) $\qty{0.58}{K}$.
:::

::: solution exr:ghg-slope
(a) Viết $T_\mathrm{s} = T_\mathrm{e}\,2^{1/4}(2-\varepsilon)^{-1/4}$. Khi đó $\mathrm{d}T_\mathrm{s}/\mathrm{d}\varepsilon = T_\mathrm{e}\,2^{1/4} \times \tfrac{1}{4}(2-\varepsilon)^{-5/4} = T_\mathrm{s}/[4(2-\varepsilon)]$. (b) $\qty{288}{K}/(4 \times 1{,}237) = \qty{58.2}{K}$. (c) $0{,}01 \times \qty{58.2}{K} = \qty{0.58}{K}$. Tính trực tiếp, @eq:ghg-grey với $\varepsilon = 0{,}773$ cho $\qty{288.6}{K}$, tăng $\qty{0.6}{K}$. Hai kết quả khớp nhau, vì bước thay đổi nhỏ.
:::

::: answer exr:ghg-venus
(a) Khoảng 111 lớp. (b) Khoảng $\qty{1.0e6}{kg/m^2}$, chừng $150\,000$ lần cột khí của Trái Đất. (c) Khí quyển dày không giữ nguyên thành từng lớp: nó bị xáo trộn do đối lưu, và nhiệt độ giảm đều theo độ cao.
:::

::: hint exr:ghg-venus
Với câu (a), giải $(n+1)^{1/4} = 737/226{,}6$ để tìm $n$. Với câu (b), cột không khí có $\Sigma = p/g$ với $p = \qty{9.2e6}{Pa}$; lấy 96,5 phần trăm khối lượng của nó là cacbon điôxit. Tỉ lệ khối lượng thật lớn hơn một chút, vì một phân tử cacbon điôxit nặng hơn một phân tử nitơ.
:::

::: answer exr:ghg-sun-layer
(b) $\qty{290.7}{K}$. (c) Nó làm bề mặt lạnh đi, từ $\qty{303.7}{K}$ xuống $\qty{290.7}{K}$.
:::

::: hint exr:ghg-sun-layer
Hành tinh vẫn gửi $\sigma T_\mathrm{a}^4 = F$ ra vũ trụ. Lớp nhận $A + \sigma T_\mathrm{s}^4$ và phát ra $2\sigma T_\mathrm{a}^4$.
:::

::: answer exr:ghg-1959
(a) $\qty{112.7}{mol/m^2}$ và $\qty{4.96}{kg/m^2}$. (b) $\qty{2.66}{m}$. (c) Tăng 34 phần trăm.
:::

::: solution exr:ghg-1959
(a) Cột không khí là $\qty{3.565e5}{mol/m^2}$ (@ex:ghg-column). Lượng cacbon điôxit là $315{,}98\times10^{-6} \times \qty{3.565e5}{mol/m^2} = \qty{112.7}{mol/m^2}$, với khối lượng $\qty{112.7}{mol/m^2} \times \qty{0.04401}{kg/mol} = \qty{4.96}{kg/m^2}$. (b) $h = nRT/p = \qty{112.7}{mol/m^2} \times \const{R} \times \qty{288}{K}/\qty{101325}{Pa} = \qty{2.66}{m}$. (c) $424{,}61/315{,}98 = 1{,}344$, tức tăng 34 phần trăm, từ $\qty{2.66}{m}$ lên $\qty{3.58}{m}$.
:::

::: answer exr:ghg-cell
(a) $\kappa = \qty{2.0}{m^2/kg}$. (b) $\qty{0.35}{kg/m^2}$. (c) $1{,}6 \times 10^{-6}$.
:::

::: solution exr:ghg-cell
(a) Các giá trị của $\ln(P/P_0)$ là 0, −0,400, −0,801, −1,20, −1,60 và −2,00. Chúng nằm trên một đường thẳng đi qua gốc toạ độ với độ dốc $-\qty{2.0}{m^2/kg}$, nên theo @eq:ghg-beam $\kappa = \qty{2.0}{m^2/kg}$. (b) $P/P_0 = 1/2$ khi $\kappa\Sigma = \ln 2$, nên $\Sigma = 0{,}693/\qty{2.0}{m^2/kg} = \qty{0.35}{kg/m^2}$, khoảng 5 phần trăm cột khí của Trái Đất. (c) $e^{-2{,}0 \times 6{,}66} = e^{-13{,}3} = 1{,}6 \times 10^{-6}$. Ngay cả ở sườn của dải, cacbon điôxit trong khí quyển cũng gần như không cho bước sóng này đi từ mặt đất ra vũ trụ.
:::

::: answer exr:ghg-bt
(a) Khoảng $\qty{298}{K}$ và khoảng $\qty{217}{K}$. (b) $\qty{11.0}{km}$. (c) 3,5 lần.
:::

::: solution exr:ghg-bt
(a) Cửa sổ gần $\qty{900}{cm^-1}$ cho khoảng $\qty{298}{K}$, gần với nhiệt độ của mặt biển ấm. Gần $\qty{680}{cm^-1}$, đường cong nhảy từ vạch này sang vạch khác giữa $\qty{213}{K}$ và $\qty{220}{K}$, khoảng $\qty{217}{K}$. (b) $(\qty{288.15}{K} - \qty{216.65}{K})/\qty{6.5}{K/km} = \qty{11.0}{km}$. Vậy hồng ngoại gần $\qty{680}{cm^-1}$ đến từ độ cao khoảng $\qty{11}{km}$ hoặc cao hơn. (c) Ở $\qty{667}{cm^-1}$, $hc\tilde\nu/(k_\mathrm{B}T)$ bằng $1{,}4388 \times 667/298 = 3{,}220$ và $1{,}4388 \times 667/216 = 4{,}443$. Tỉ số là $(e^{4{,}443} - 1)/(e^{3{,}220} - 1) = 84{,}0/24{,}0 = 3{,}5$. Trong dải này, Trái Đất phát ra ít hơn một phần ba lượng mà mặt biển sẽ gửi qua một khí quyển trong suốt.
:::
