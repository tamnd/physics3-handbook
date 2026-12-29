---
title: Lời giải
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/solutions.md
source_hash: "d2337ba6"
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

::: answer chk:ghg-forcing
1. Theo @eq:ghg-emission-height, $z_\mathrm{e} = (\qty{290}{K} - \qty{255.4}{K})/\qty{6.5}{K/km} = \qty{5.32}{km}$.
2. $\Delta F = \qty{5.35}{W/m^2} \times \ln 4 = \qty{5.35}{W/m^2} \times 1{,}386 = \qty{7.42}{W/m^2}$, gấp đôi cưỡng bức của một lần nhân đôi.
3. Hai cánh. Phần giữa đã đen cả trước lẫn sau, và phần đen lớn thêm ở hai mép của nó.
4. Trước. Cưỡng bức là cú đẩy khi bề mặt vẫn còn ở nhiệt độ cũ.
:::

::: answer chk:ghg-warming
1. Theo @eq:ghg-equilibrium, $\Delta T_\infty = \qty{2.0}{W/m^2}/\qty{1.0}{W/(m^2 K)} = \qty{2.0}{K}$.
2. Nhỏ hơn. Đó là một phản hồi dương, nên $\qty{1.30}{W/(m^2 K)}$ của nó bị trừ khỏi phản ứng Planck trong @eq:ghg-feedback-sum.
3. Đại dương vẫn đang nhận nhiệt, nên hành tinh chưa cân bằng. Khoảng $\qty{1}{W/m^2}$ vẫn đang chảy vào.
4. ECS tăng từ $\qty{3.39}{K}$ lên $\qty{3.93}{W/m^2}/\qty{1.00}{W/(m^2 K)} = \qty{3.93}{K}$. Vì nó tăng theo $1/\lambda_\mathrm{c}$, tỉ số là $1{,}16/1{,}00 = 1{,}16$, tức tăng 16 phần trăm.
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

::: answer exr:ghg-dry-lapse
(a) $\qty{304.4}{K}$. (b) $\qty{255.4}{K}$, bằng nhiệt độ phát xạ. (c) $\qty{3.34}{km}$.
:::

::: solution exr:ghg-dry-lapse
(a) $T_\mathrm{s} = \qty{255.4}{K} + \qty{9.76}{K/km} \times \qty{5.02}{km} = \qty{255.4}{K} + \qty{49.0}{K} = \qty{304.4}{K}$. (b) Với $\Gamma = 0$, @eq:ghg-emission-height cho $T_\mathrm{s} = T_\mathrm{e} = \qty{255.4}{K}$. Các chất khí vẫn hấp thụ, nhưng hồng ngoại thoát ra ấm bằng mặt đất, nên không có hiệu ứng nhà kính. (c) $z_\mathrm{e} = (\qty{288}{K} - \qty{255.4}{K})/\qty{9.76}{K/km} = \qty{3.34}{km}$. Nhiệt độ giảm càng dốc thì độ cao phát xạ cần càng thấp để có cùng một bề mặt ấm.
:::

::: answer exr:ghg-doublings
(a) $\qty{-2.33}{W/m^2}$. (b) $\qty{335.1}{µmol/mol}$. (c) $\qty{0.0238}{W/m^2}$ và $\qty{0.0155}{W/m^2}$ cho mỗi µmol/mol, tỉ số là 1,54.
:::

::: solution exr:ghg-doublings
(a) $\Delta F = \qty{5.35}{W/m^2} \times \ln(180/278) = \qty{5.35}{W/m^2} \times (-0{,}4347) = \qty{-2.33}{W/m^2}$. Ít khí hơn năm 1750 cho một cưỡng bức âm. (b) Giải $\ln(C/C_0) = 1{,}00/5{,}35 = 0{,}1869$. Khi đó $C = \qty{278}{µmol/mol} \times e^{0{,}1869} = \qty{278}{µmol/mol} \times 1{,}2055 = \qty{335.1}{µmol/mol}$. (c) Mức tăng thứ nhất là $\qty{98}{µmol/mol}$ và cho $\qty{2.33}{W/m^2}$, tức $\qty{0.0238}{W/m^2}$ cho mỗi µmol/mol. Mức tăng thứ hai là $\qty{146.61}{µmol/mol}$ và cho $\qty{2.27}{W/m^2}$ của @ex:ghg-forcing-2024, tức $\qty{0.0155}{W/m^2}$ cho mỗi đơn vị. Tỉ số là $0{,}0238/0{,}0155 = 1{,}54$. Độ dốc của @eq:ghg-forcing-log là $\qty{5.35}{W/m^2}/C$, nên khi đã có nhiều khí thì mỗi phân tử có tác dụng ít hơn.
:::

::: answer exr:ghg-keeling-future
(a) Năm 2067. (b) $\qty{3.68}{µmol/mol}$ mỗi năm. (c) $\qty{0.0354}{W/m^2}$ mỗi năm, nhiều hơn năm 2025 là 10 phần trăm.
:::

::: solution exr:ghg-keeling-future
(a) Giải $0{,}01345\,\tau^2 + 1{,}873\,\tau + 369{,}52 = 556$. Khi đó
$$ \tau = \frac{-1.873 + \sqrt{1.873^2 + 4 \times 0.01345 \times 186.48}}{2 \times 0.01345} = \frac{-1.873 + 3.680}{0.0269} = 67.2 , $$
nên xu hướng đạt tới $\qty{556}{µmol/mol}$ vào năm 2067. (b) $\mathrm{d}C/\mathrm{d}t = b + 2c\tau = 1{,}873 + 0{,}0269 \times 67{,}2 = \qty{3.68}{µmol/mol}$ mỗi năm. (c) $\qty{5.35}{W/m^2} \times 3{,}68/556 = \qty{0.0354}{W/m^2}$ mỗi năm. Con số này bằng $0{,}0354/0{,}0321 = 1{,}10$ lần tốc độ năm 2025. Hàm lôgarit làm cưỡng bức tăng chậm lại, nhưng $C$ tăng nhanh hơn nên vẫn thắng. (d) Đa thức bậc hai được khớp với quá khứ và không chứa chút vật lí nào. Lượng khí trong tương lai phụ thuộc vào lượng cacbon điôxit con người thải ra, điều mà không phép khớp nào với quá khứ có thể cho biết.
:::

::: answer exr:ghg-square-root
(b) Gấp $\sqrt 2 = 1{,}414$ lần. (c) $\qty{3.39}{W/m^2}$ và $\qty{4.80}{W/m^2}$. (d) Dải hàm mũ cho $\qty{3.78}{W/m^2}$ cho mỗi lần nhân đôi.
:::

::: hint exr:ghg-square-root
Với (a), hai mép của phần đen nằm ở nơi $\kappa\Sigma = 1$. Với (c), một lần nhân đôi làm phần đen rộng gấp $\sqrt 2$ lần; nhân phần rộng thêm của phần đen với $\qty{0.273}{W/m^2}$ cho mỗi $\mathrm{cm^{-1}}$. Với (d), dải của @der:ghg-wings rộng thêm $2\ell\ln 2$ sau mỗi lần nhân đôi.
:::

::: answer exr:ghg-methane
(a) $\qty{0.623}{W/m^2}$, khoảng một phần sáu của $\qty{3.71}{W/m^2}$ của cacbon điôxit. (b) $\qty{4.309e-4}{W/m^2}$ và $\qty{1.466e-5}{W/m^2}$, tỉ số là 29.
:::

::: solution exr:ghg-methane
(a) $\Delta F = \qty{0.036}{W/m^2} \times (\sqrt{3490} - \sqrt{1745}) = \qty{0.036}{W/m^2} \times (59{,}076 - 41{,}773) = \qty{0.623}{W/m^2}$. Con số này bằng $0{,}623/3{,}71 = 0{,}17$ của một lần nhân đôi cacbon điôxit. (b) Với mêtan, $\mathrm{d}\Delta F/\mathrm{d}M = \qty{0.036}{W/m^2}/(2\sqrt M) = \qty{0.036}{W/m^2}/(2 \times 41{,}773) = \qty{4.309e-4}{W/m^2}$ cho mỗi $\mathrm{nmol/mol}$. Với cacbon điôxit, $\mathrm{d}\Delta F/\mathrm{d}C = \qty{5.35}{W/m^2}/C = \qty{5.35}{W/m^2}/365 = \qty{0.01466}{W/m^2}$ cho mỗi µmol/mol. Tức là $\qty{1.466e-5}{W/m^2}$ cho mỗi $\mathrm{nmol/mol}$. Tỉ số là $4{,}309/0{,}1466 = 29{,}4$, khoảng 29. (c) Lượng mêtan ít hơn rất nhiều. Từ 1750 đến 1998, cacbon điôxit tăng $\qty{87}{µmol/mol}$, tức $87\,000$ $\mathrm{nmol/mol}$. Mêtan tăng $\qty{1045}{nmol/mol}$, chỉ bằng một phần 83 của con số đó.
:::

::: answer exr:ghg-clouds
(a) Ở $-0{,}10$: $\lambda_\mathrm{c} = \qty{1.68}{W/(m^2 K)}$ và ECS bằng $\qty{2.34}{K}$. Ở 0,94: $\qty{0.64}{W/(m^2 K)}$ và $\qty{6.14}{K}$. (b) Không: $\qty{1.05}{K}$ ở phía dưới và $\qty{2.75}{K}$ ở phía trên. (c) $\qty{0.79}{W/(m^2 K)}$.
:::

::: solution exr:ghg-clouds
(a) Hai đầu của khoảng nằm cách 0,42 một lượng $\qty{0.52}{W/(m^2 K)}$ về mỗi phía. Phản hồi mây $-0{,}10$ cho $\lambda_\mathrm{c} = 1{,}16 + 0{,}52 = \qty{1.68}{W/(m^2 K)}$ và ECS bằng $3{,}93/1{,}68 = \qty{2.34}{K}$. Phản hồi mây 0,94 cho $\lambda_\mathrm{c} = 1{,}16 - 0{,}52 = \qty{0.64}{W/(m^2 K)}$ và $3{,}93/0{,}64 = \qty{6.14}{K}$. (b) ECS nằm dưới giá trị giữa $3{,}39 - 2{,}34 = \qty{1.05}{K}$ và trên nó $6{,}14 - 3{,}39 = \qty{2.75}{K}$. ECS tăng theo $1/\lambda_\mathrm{c}$, hàm này tăng vọt khi $\lambda_\mathrm{c}$ nhỏ dần. Vì vậy một khoảng phản hồi đều hai phía cho một khoảng nóng lên có đuôi dài về phía ấm. (c) ECS bằng $\qty{5}{K}$ cần $\lambda_\mathrm{c} = 3{,}93/5 = \qty{0.786}{W/(m^2 K)}$, nhỏ hơn tổng $1{,}16$ một lượng $1{,}16 - 0{,}786 = 0{,}374$. Phản hồi mây phải là $0{,}42 + 0{,}374 = \qty{0.79}{W/(m^2 K)}$, vẫn nằm trong khoảng 90 phần trăm của nó.
:::

::: answer exr:ghg-ramp
(c) $\qty{0.277}{K}$ mỗi thập kỉ, và độ trễ $\qty{0.221}{K}$. (d) $\qty{0.161}{K}$ mỗi thập kỉ.
:::

::: hint exr:ghg-ramp
Với (a), thay nghiệm thử $\Delta T$ và độ dốc của nó vào hai vế của @eq:ghg-response, với $c_\mathrm{a} = \lambda_\mathrm{c}\tau$, rồi kiểm tra tại $t = 0$. Với (b), cho $e^{-t/\tau}$ tiến tới 0. Với (d), $\lambda_\mathrm{c} + \kappa_\mathrm{o}$ thay chỗ cho $\lambda_\mathrm{c}$ trong tốc độ.
:::

::: answer exr:ghg-imbalance
(a) $\lambda_\mathrm{c} = \qty{1.33}{W/(m^2 K)}$, ECS bằng $\qty{2.95}{K}$. (b) $\lambda_\mathrm{c} = \qty{1.06}{W/(m^2 K)}$, ECS bằng $\qty{3.71}{K}$.
:::

::: solution exr:ghg-imbalance
(a) $\lambda_\mathrm{c} = (\Delta F - N)/\Delta T = (2{,}42 - 1{,}05)/1{,}03 = \qty{1.33}{W/(m^2 K)}$. ECS là $3{,}93/1{,}33 = \qty{2.95}{K}$. (b) $\lambda_\mathrm{c} = (2{,}42 - 1{,}33)/1{,}03 = \qty{1.06}{W/(m^2 K)}$, và ECS là $3{,}93/1{,}06 = \qty{3.71}{K}$. (c) Mức mất cân bằng là trung bình trên những năm khác với các năm của cưỡng bức và độ nóng lên. Đáp số thay đổi nhiều theo các năm được chọn, như (a) và (b) cho thấy. Cưỡng bức của sol khí còn chưa chắc chắn, và một sai số trong $\Delta F$ đi thẳng vào $\lambda_\mathrm{c}$. Các phản hồi của sự nóng lên cho tới nay không nhất thiết giống các phản hồi của hành tinh khi nó gần trạng thái cân bằng mới. Các bản ghi ngắn còn chứa những dao động tự nhiên của đại dương, không phải là sự đáp lại cưỡng bức.
:::

::: answer exr:ghg-setting
(a) $t_\text{z} = 0{,}657$, $t_\text{F} = 0{,}501$, $F_\text{down} = \qty{327.7}{W/m^2}$. (b) $\qty{330.8}{W/m^2}$. (c) Thấp hơn khoảng $\qty{8}{W/m^2}$ và $\qty{5}{W/m^2}$, cả hai đều lớn hơn $\qty{4}{W/m^2}$ của số đọc.
:::

::: solution exr:ghg-setting
(a) $L_\text{z} = 0{,}95 \times \qty{53.50}{W/m^2} = \qty{50.83}{W/m^2}$, nên $\varepsilon_\text{z} = 50{,}83/148{,}05 = 0{,}343$ và $t_\text{z} = 0{,}657$. Từ @tbl:ghg-lab-flux, $t_\text{F} = 0{,}436 + 0{,}57 \times (0{,}550 - 0{,}436) = 0{,}501$. Khi đó $F_\text{down} = \qty{401.9}{W/m^2} - 0{,}501 \times \qty{148.05}{W/m^2} = \qty{327.7}{W/m^2}$. (b) $L_\text{z} = \qty{53.50}{W/m^2}$ cho $\varepsilon_\text{z} = 0{,}361$ và $t_\text{z} = 0{,}639$. Khi đó $t_\text{F} = 0{,}436 + 0{,}39 \times 0{,}114 = 0{,}480$ và $F_\text{down} = \qty{401.9}{W/m^2} - 0{,}480 \times \qty{148.05}{W/m^2} = \qty{330.8}{W/m^2}$. (c) Học sinh thứ nhất thấp hơn $336 - 327{,}7 = \qty{8.3}{W/m^2}$, học sinh thứ hai thấp hơn $\qty{5.2}{W/m^2}$. Cả hai sai số đều lớn hơn $\qty{4}{W/m^2}$ của một số đọc lệch $\qty{3}{K}$. Số hạng bị bỏ ở câu (a) là $0{,}05 \times \qty{148.05}{W/m^2} = \qty{7.40}{W/m^2}$, bằng 13 phần trăm của toàn bộ $L_\text{z}$. Một bầu trời lạnh gửi xuống ít tới mức một phần nhỏ của mặt đất ấm cũng đáng kể.
:::

::: answer exr:ghg-hemisphere
(c) 0,334, so với 0,335 trong bảng. (d) $n = 1{,}58$.
:::

::: hint exr:ghg-hemisphere
Với (a), dùng $\int_0^1 \mu\,\mathrm{d}\mu = 1/2$. Với (b), xét cả hai thừa số của hàm dưới dấu tích phân khi $\mu \to 0$. Với (c), hàm dưới dấu tích phân là $f = 2\mu\,(0{,}5)^{1/\mu}$, với $f = 0$ tại $\mu = 0$. Với (d), lấy lôgarit hai vế.
:::
