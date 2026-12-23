---
title: Nhiệt độ sôi
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/03-bol-boiling-point.md
source_hash: "714fdd15"
translator: agent
reviewed_by: ""
---

Chương 6 lấy nhiệt độ sôi trên Phan Xi Păng, $\qty{89.5}{°C}$, từ một bảng. Từ đó chương ấy thấy luộc trứng ở đó lâu hơn 43 phần trăm (@ex:cok-fansipan). Chương ấy chưa nói vì sao nước sôi ở nhiệt độ thấp hơn, nhưng hai mục trước đã có đủ các mảnh ghép. Trên núi, không khí ép ít hơn, và hơi nước có áp suất tăng theo nhiệt độ. Đặt hai điều ấy cạnh nhau, và nhiệt độ sôi hiện ra.

## Áp suất hơi bão hòa

Hơi trong cái lọ đậy kín của @fig:bol-evaporation b thôi tăng khi số phân tử trở lại nước bằng số phân tử rời đi. Khi đó áp suất của hơi có một giá trị chỉ phụ thuộc vào nhiệt độ.

::: definition def:bol-saturation (Áp suất hơi bão hòa)
**Áp suất hơi bão hòa** $p_\mathrm{s}(T)$ của một chất lỏng là áp suất của hơi cân bằng với chất lỏng ở nhiệt độ $T$. Trong sự cân bằng này, mỗi giây số phân tử đi vào chất lỏng bằng số phân tử rời khỏi nó. Với nước, đó là một tính chất của nước và của $T$, cho mặt phẳng của nước tinh khiết.
:::

Bộ dữ liệu `water-properties` cho $p_\mathrm{s}$ của nước từ $\qty{0.01}{°C}$ đến $\qty{150}{°C}$ [@lemmon2026]. Nó bằng $\qty{0.612}{kPa}$ ở $\qty{0.01}{°C}$ và $\qty{2.34}{kPa}$ ở $\qty{20}{°C}$. Ở $\qty{60}{°C}$ nó là $\qty{19.9}{kPa}$, ở $\qty{100}{°C}$ là $\qty{101.4}{kPa}$, và ở $\qty{120}{°C}$ là $\qty{198.7}{kPa}$. @fig:bol-vapour-pressure vẽ đường cong này. Lúc đầu nó tăng chậm, rồi tăng dốc, và gần nhiệt độ phòng nó gấp đôi sau khoảng mỗi $\qty{12}{K}$.

::: figure fig:bol-vapour-pressure {fig=b1-07-vapour-pressure width=0.85}
Áp suất hơi bão hòa của nước theo nhiệt độ, từ bộ dữ liệu `water-properties` [@lemmon2026]. Các đường chấm đánh dấu áp suất của khí quyển chuẩn ở Hà Nội, Đà Lạt, trên Phan Xi Păng và trên Everest [@ussa1976]. Mỗi đường gặp đường cong tại nhiệt độ sôi của nơi đó: $\qty{99.9}{°C}$, $\qty{95.0}{°C}$, $\qty{89.5}{°C}$ và $\qty{70.2}{°C}$.
:::

Vì sao dốc như vậy? Một phân tử cần khoảng 18 lần $k_\mathrm{B}T$ để rời khỏi nước (@sec:bol-phase-changes). Chỉ một phần nhỏ phân tử có nhiều năng lượng như thế, và phần ấy tăng nhanh khi nhiệt độ tăng. Trong chất khí, phần phân tử có năng lượng lớn hơn $\varepsilon$ biến đổi gần như theo $e^{-\varepsilon/(k_\mathrm{B}T)}$. Với $\varepsilon/k_\mathrm{B} = L_\mathrm{v}M/R$, bước từ $\qty{25}{°C}$ lên $\qty{35}{°C}$ nhân phần ấy lên
$$ \exp\left[\frac{L_\mathrm{v}M}{R}\left(\frac{1}{\qty{298.15}{K}} - \frac{1}{\qty{308.15}{K}}\right)\right] = e^{0.573} = 1.77 , $$
với $L_\mathrm{v} = \qty{2430}{kJ/kg}$ ở $\qty{30}{°C}$. Dữ liệu cho $5{,}629/3{,}170 = 1{,}78$.

## Khi nào bọt hơi hình thành

Điều gì xảy ra trong một cái nồi được đun từ dưới? Gần đáy nóng, một bọt hơi nhỏ hình thành. Hơi trong bọt có áp suất bão hòa của nước quanh nó, $p_\mathrm{s}(T)$. Từ bên ngoài, nước ép lên bọt (@fig:bol-bubble). Lực ép đó bằng áp suất của không khí trên nồi cộng với trọng lượng của lớp nước phía trên bọt. Bọt chỉ lớn lên được nếu hơi đẩy ra ít nhất mạnh bằng nước ép vào. Nếu không, bọt xẹp lại, và nồi reo nhưng không sôi.

::: figure fig:bol-bubble {fig=b1-07-bubble width=0.75}
Một bọt hơi ở đáy nồi, ở độ sâu $d$ dưới mặt nước, không theo tỉ lệ. Hơi bên trong đẩy ra với $p_\mathrm{s}(T)$. Nước ép vào với áp suất $p$ của không khí cộng $\rho g d$. Bọt lớn lên khi $p_\mathrm{s}(T) \geq p + \rho g d$.
:::

::: definition def:bol-boiling-point (Nhiệt độ sôi)
**Nhiệt độ sôi** $T_\mathrm{b}$ của một chất lỏng dưới áp suất $p$ là nhiệt độ mà tại đó áp suất hơi bão hòa của nó bằng $p$:
$$ p_\mathrm{s}(T_\mathrm{b}) = p . $$ {#eq:bol-boiling}
Ở $T_\mathrm{b}$, các bọt hơi có thể lớn lên bên trong chất lỏng, và chất lỏng sôi.
:::

Dưới $T_\mathrm{b}$, nước vẫn bay hơi từ mặt thoáng, nhưng bọt hơi không lớn lên được bên trong nó. Ở đáy nồi có hai số hạng nhỏ cộng thêm vào $p$. Lớp nước phía trên thêm $\rho g d$, bằng $\qty{0.94}{kPa}$ với độ sâu $\qty{10}{cm}$. Điều này nâng nhiệt độ sôi ở đáy lên $\qty{0.26}{K}$. Một bọt nhỏ còn có áp suất $2\gamma/r$ của mặt ngoài, với sức căng bề mặt $\gamma = \qty{0.0589}{N/m}$ của nước ở $\qty{100}{°C}$ [@lemmon2026]. Với bọt bán kính $\qty{0.1}{mm}$, số hạng này thêm $\qty{1.2}{kPa}$ và $\qty{0.3}{K}$.

Với bọt bán kính $\qty{1}{µm}$, mặt ngoài thêm $\qty{118}{kPa}$, và nước phải đạt tới $\qty{123}{°C}$. Vậy bọt hơi không tự sinh ra từ hư không. Chúng lớn lên từ những túi khí nhỏ mắc trong các vết xước ở đáy nồi, vốn đã đủ lớn. Một cốc nước sạch, thành nhẵn, trong lò vi sóng có ít túi khí như vậy. Nước có thể vượt quá $\qty{100}{°C}$ mà không sôi, rồi sôi bùng lên một lúc khi bạn xê dịch cốc.

## Phương trình Clausius-Clapeyron

Dữ liệu cho $p_\mathrm{s}$ dưới dạng bảng, nhưng một bảng không nói vì sao đường cong uốn như vậy. Clausius và Clapeyron đã tìm ra cách $p_\mathrm{s}$ thay đổi theo $T$ từ các định luật nhiệt động lực học. Phần chứng minh thuộc về T1, nên ở đây ta nêu kết quả rồi kiểm tra nó. Coi hơi là khí lí tưởng, và thể tích chất lỏng nhỏ so với thể tích hơi. Khi đó độ dốc của đường cong là
$$ \frac{\mathrm{d}p_\mathrm{s}}{\mathrm{d}T} = \frac{L_\mathrm{v}M\,p_\mathrm{s}}{RT^2} . $$ {#eq:bol-cc-slope}
Nếu $L_\mathrm{v}$ cũng không đổi giữa hai nhiệt độ $T_1$ và $T_2$, ta lấy tích phân được phương trình:
$$ \ln\frac{p_2}{p_1} = -\frac{L_\mathrm{v}M}{R}\left(\frac{1}{T_2} - \frac{1}{T_1}\right) . $$ {#eq:bol-cc}
Đây là *phương trình Clausius-Clapeyron*. Nó có ba điều kiện: hơi là khí lí tưởng, thể tích chất lỏng có thể bỏ qua, và $L_\mathrm{v}$ không đổi. Đặt $p_2 = p$ và $T_2 = T_\mathrm{b}$, thì @eq:bol-boiling cho nhiệt độ sôi dưới áp suất $p$ bất kì:
$$ \frac{1}{T_\mathrm{b}} = \frac{1}{T_1} - \frac{R}{L_\mathrm{v}M}\ln\frac{p}{p_1} . $$ {#eq:bol-cc-boiling}

Gần $\qty{100}{°C}$, các điều kiện này đúng đến mức nào? Ở $\qty{99.726}{°C}$, hơi có khối lượng riêng $\qty{0.5927}{kg/m^3}$, lớn hơn 1,6 phần trăm so với khí lí tưởng ở cùng $p$ và $T$. Chất lỏng đặc hơn hơi 1617 lần, nên thể tích của nó bằng 0,06 phần trăm thể tích hơi. $L_\mathrm{v}$ thay đổi vài phần trăm trong khoảng nhiệt độ của nhà bếp (@fig:bol-latent). Với $L_\mathrm{v} = \qty{2256}{kJ/kg}$, @eq:bol-cc-slope cho $\qty{3.56}{kPa/K}$ ở $\qty{100}{°C}$, còn dữ liệu cho $\qty{3.62}{kPa/K}$.

@eq:bol-cc nói rằng $\ln p_\mathrm{s}$ nằm trên một đường thẳng theo $1/T$, với độ dốc $-L_\mathrm{v}M/R$. @fig:bol-clausius kiểm tra điều này trên dữ liệu. Từ $\qty{80}{°C}$ đến $\qty{120}{°C}$, đường thẳng vẽ từ $\qty{100}{°C}$ lệch khỏi dữ liệu không quá 2 phần trăm. Xa điểm xuất phát, nó trôi dần ra xa. Ở $\qty{20}{°C}$ nó cho $\qty{2.84}{kPa}$, cao hơn 21 phần trăm, vì ở đó $L_\mathrm{v}$ lớn hơn.

::: figure fig:bol-clausius {fig=b1-07-clausius width=0.85}
Kiểm tra phương trình Clausius-Clapeyron. Các chấm là lôgarit tự nhiên của áp suất hơi bão hòa của nước, tính bằng kilôpascan, theo $1/T$. Chúng lấy từ bộ dữ liệu `water-properties`, cứ mười hàng lấy một [@lemmon2026]. Đường thẳng là @eq:bol-cc, xuất phát từ nhiệt độ sôi ở $\qty{101.325}{kPa}$ với $L_\mathrm{v} = \qty{2256}{kJ/kg}$. Ở nhiệt độ thấp, dữ liệu cong khỏi đường thẳng, vì ở đó $L_\mathrm{v}$ lớn hơn.
:::

## Sôi trên núi

Giờ ta đã trả lời được câu hỏi của chương. Trên Phan Xi Păng, không khí ép với khoảng $\qty{69}{kPa}$ (@ex:bol-fansipan-pressure). Nước ở đó sôi khi $p_\mathrm{s}$ đạt giá trị này, và điều đó xảy ra dưới $\qty{100}{°C}$.

::: example ex:bol-fansipan-boiling (Nhiệt độ sôi trên Phan Xi Păng)
Hãy tìm nhiệt độ sôi của nước trên đỉnh Phan Xi Păng, nơi khí quyển chuẩn cho $p = \qty{68.86}{kPa}$. Dùng @eq:bol-cc-boiling, xuất phát từ nhiệt độ sôi $\qty{99.97}{°C}$ ở $p_1 = \qty{101.325}{kPa}$, với $L_\mathrm{v} = \qty{2256}{kJ/kg}$. Sau đó dùng dữ liệu.

*Ước lượng.* Gần $\qty{100}{°C}$, đường cong tăng $\qty{3.6}{kPa}$ cho mỗi kelvin. Khi đó áp suất giảm $\qty{32}{kPa}$ ứng với khoảng $\qty{9}{K}$. Nhưng ở thấp hơn, đường cong thoải hơn, nên độ giảm lớn hơn một chút.

*Clausius-Clapeyron.* Với $T_1 = \qty{373.12}{K}$ và $M = \qty{0.018015}{kg/mol}$, ta có $R/(L_\mathrm{v}M) = \qty{2.0458e-4}{K^{-1}}$ và $\ln(68{,}86/101{,}325) = -0{,}3863$. Theo @eq:bol-cc-boiling,
$$ \frac{1}{T_\mathrm{b}} = \qty{2.68010e-3}{K^{-1}} + \qty{2.0458e-4}{K^{-1}} \times 0.3863 = \qty{2.75913e-3}{K^{-1}} , $$
nên $T_\mathrm{b} = \qty{362.43}{K} = \qty{89.28}{°C}$.

*Dữ liệu.* Bộ dữ liệu có $\qty{67.898}{kPa}$ ở $\qty{89.131}{°C}$ và $\qty{69.530}{kPa}$ ở $\qty{89.755}{°C}$. Giữa hai hàng, $\ln p_\mathrm{s}$ gần như là một đường thẳng theo $T$. Áp suất $\qty{68.86}{kPa}$ nằm ở phần $\ln(68{,}86/67{,}898)/\ln(69{,}530/67{,}898) = 0{,}590$ của bước, nên $T_\mathrm{b} = 89{,}131 + 0{,}590 \times 0{,}624 = \qty{89.50}{°C}$.

*Kiểm tra.* Phương trình thấp hơn dữ liệu $\qty{0.22}{K}$. Ở $\qty{90}{°C}$, $L_\mathrm{v}$ thật lớn hơn giá trị ở $\qty{100}{°C}$, và @eq:bol-cc bỏ qua điều đó. Nhiệt độ sôi của Chương 6, $\qty{89.5}{°C}$, chính là giá trị này của dữ liệu.
:::

@tbl:bol-places cho nhiệt độ sôi ở bốn nơi của chương. @fig:bol-boiling-height vẽ nó theo độ cao. Gần mực nước biển, nhiệt độ sôi giảm khoảng $\qty{1}{K}$ cho mỗi $\qty{300}{m}$. Áp suất không khí giảm $\qty{12.0}{Pa}$ mỗi mét, còn $p_\mathrm{s}$ giảm $\qty{3.62}{kPa}$ mỗi kelvin. Vậy nhiệt độ sôi giảm $12{,}0/3620 = \qty{3.3e-3}{K}$ mỗi mét, tức $\qty{3.3}{K}$ mỗi kilômét.

| Nơi | Độ cao (m) | Áp suất (kPa) | $T_\mathrm{b}$, dữ liệu (°C) | $T_\mathrm{b}$, @eq:bol-cc-boiling (°C) |
| --- | --- | --- | --- | --- |
| Hà Nội | 10 | 101,20 | 99,94 | 99,93 |
| Đà Lạt | 1500 | 84,56 | 94,98 | 94,89 |
| Phan Xi Păng | 3143 | 68,86 | 89,50 | 89,28 |
| Everest | 8849 | 31,50 | 70,22 | 69,42 |

: Nhiệt độ sôi của nước ở bốn nơi, ở áp suất của khí quyển chuẩn [@ussa1976]. Giá trị lấy từ bộ dữ liệu `water-properties` [@lemmon2026] và từ @eq:bol-cc-boiling với $L_\mathrm{v} = \qty{2256}{kJ/kg}$. {#tbl:bol-places}

::: figure fig:bol-boiling-height {fig=b1-07-boiling-height width=0.85}
Nhiệt độ sôi của nước theo độ cao, ở áp suất của khí quyển chuẩn [@ussa1976]. Đường liền dùng bộ dữ liệu `water-properties` [@lemmon2026], còn đường nét đứt dùng @eq:bol-cc-boiling với $L_\mathrm{v} = \qty{2256}{kJ/kg}$. Các chấm đánh dấu các nơi trong @tbl:bol-places. Vòng tròn rỗng là nhiệt độ sôi ở áp suất đo được trên Everest năm 1981, $\qty{33.7}{kPa}$ [@west1983].
:::

Thời tiết cũng làm nhiệt độ sôi thay đổi. Khi áp suất giảm $\qty{3}{kPa}$, như trước một cơn bão, nhiệt độ sôi hạ $\qty{0.84}{K}$. Trên Everest, áp suất đo năm 1981 cao hơn khí quyển chuẩn, và nước ở đó sôi ở $\qty{71.8}{°C}$. Ở đó không thể luộc chín trứng trong nồi để hở, vì lòng đỏ đông lại ở gần $\qty{85}{°C}$ (@sec:cok-egg).

::: check chk:bol-boiling-point
1. Theo @fig:bol-vapour-pressure, nước sôi ở $\qty{80}{°C}$ dưới áp suất nào?
2. Một nồi nước ở $\qty{98}{°C}$ tại Hà Nội có những bọt nhỏ ở đáy, chúng co lại khi nổi lên. Vì sao chúng không lên tới mặt nước?
3. Theo quy tắc $\qty{3.3}{K}$ mỗi kilômét, nhiệt độ sôi ở một thị trấn cao $\qty{600}{m}$ là bao nhiêu?
:::
