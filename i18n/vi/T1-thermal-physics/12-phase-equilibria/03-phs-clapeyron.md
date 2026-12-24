---
title: Phương trình Clausius-Clapeyron
source: content/T1-thermal-physics/12-phase-equilibria/03-phs-clapeyron.md
source_hash: "b3120cc1"
translator: agent
reviewed_by: ""
---

B1 đã coi độ dốc của đường áp suất hơi là cho sẵn, trong @eq:bol-cc-slope, và để phần suy ra lại cho cuốn này. Giờ điều kiện @eq:phs-equal-g cho ra nó trong vài dòng, với mọi đường của giản đồ pha và không cần mô hình nào cho hơi. Mục này suy ra phương trình, thử nó trên nước từ \qty{1}{°C} tới gần điểm tới hạn, rồi lấy tích phân để tìm nhiệt độ sôi trên Everest.

## Độ dốc của một đường

Mỗi đường trên bản đồ dốc tới đâu? Trên một đường của giản đồ pha, $\mu_1 = \mu_2$ tại mọi điểm. Hãy bước dọc đường từ $(T, p)$ tới $(T + \mathrm{d}T, p + \mathrm{d}p)$. Hai thế vẫn bằng nhau tại điểm mới, nên chúng đã thay đổi cùng một lượng.

::: derivation der:phs-clapeyron (Độ dốc của đường giữa hai pha)
Theo @eq:phs-dmu, hai độ biến thiên bằng nhau $\mathrm{d}\mu_1 = \mathrm{d}\mu_2$ có dạng
$$ -S_{\mathrm{m}1}\,\mathrm{d}T + V_{\mathrm{m}1}\,\mathrm{d}p = -S_{\mathrm{m}2}\,\mathrm{d}T + V_{\mathrm{m}2}\,\mathrm{d}p . $$
Gom các số hạng chứa $\mathrm{d}p$ về một vế và các số hạng chứa $\mathrm{d}T$ về vế kia:
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{S_{\mathrm{m}2} - S_{\mathrm{m}1}}{V_{\mathrm{m}2} - V_{\mathrm{m}1}} = \frac{\Delta s}{\Delta v} , $$
trong đó dạng cuối chia cả tử và mẫu cho khối lượng mol. Vậy $\Delta s$ và $\Delta v$ là độ biến thiên entropy và thể tích của một kilôgam. Một kilôgam đi từ pha 1 sang pha 2 ở nhiệt độ $T$ nhận ẩn nhiệt $L$, nên $\Delta s = L/T$ theo @eq:ent-melting. Do đó
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{L}{T\,\Delta v} . $$ {#eq:phs-clapeyron}
:::

::: lean der:phs-clapeyron
Lean kiểm tra phép suy ra này cho hai pha có thể tích khác nhau. Theo giả thiết, hai thế hóa học bằng nhau dọc theo đường giữa hai pha. Bằng quy tắc đạo hàm của hàm hợp trong Mathlib, nó tìm ra cả hai dạng của độ dốc. Lean cũng kiểm tra @der:phs-cc-linear: nó lấy tích phân độ dốc cho hơi lí tưởng và ẩn nhiệt giảm theo đường thẳng.
:::

Đây là **phương trình Clausius-Clapeyron**. Nó đúng trên mọi đường của giản đồ pha, với $L$ là ẩn nhiệt của một kilôgam và $\Delta v = v_2 - v_1$ là độ biến thiên thể tích của kilôgam ấy. Trong phương trình không có gì gần đúng. B1 đã đưa ra hai dạng của nó: @eq:bol-clapeyron, lật ngược phương trình cho sự nóng chảy, và @eq:bol-cc-slope, bỏ qua chất lỏng và coi hơi là lí tưởng.

Các dấu giải thích hình dạng của @fig:phs-water-diagram và @fig:phs-co2-diagram. Nóng chảy, sôi và thăng hoa đều nhận nhiệt, nên $L > 0$. Sôi và thăng hoa tạo ra thể tích lớn hơn nhiều, nên đường của chúng đi lên dốc về bên phải. Khi nước đá Ih tan, thể tích co lại, $\Delta v < 0$, và đường của nó nghiêng sang trái. Khi đá khô tan, thể tích tăng, và đường của nó nghiêng sang phải.

Phương trình cũng suy ra được từ một hệ thức Maxwell. Giữ một xilanh chứa lỏng và hơi ở nhiệt độ không đổi, và kéo pit-tông ra một lượng $\mathrm{d}V$. Một khối lượng $\mathrm{d}V/\Delta v$ bay hơi, và entropy tăng $\Delta s\,\mathrm{d}V/\Delta v$, nên $(\partial S/\partial V)_T = \Delta s/\Delta v$. Áp suất giữ ở $p_\mathrm{s}(T)$ với mọi thể tích, nên $(\partial p/\partial T)_V = \mathrm{d}p_\mathrm{s}/\mathrm{d}T$. Hệ thức $(\partial S/\partial V)_T = (\partial p/\partial T)_V$ của @eq:mxr-maxwell-ft làm hai vế bằng nhau, và ta lại được @eq:phs-clapeyron.

## Thử trên nước

::: example ex:phs-slope-100 (Độ dốc ở nhiệt độ sôi thường)
Ở \qty{373.15}{K}, số liệu NIST cho $h_\mathrm{v} - h_\mathrm{l} = 2675{,}6 - 419{,}17 = \qty{2256.43}{kJ/kg}$, hơi có \qty{0.59817}{kg/m^3} và chất lỏng có \qty{958.35}{kg/m^3} [@lemmon2026]. Tìm độ dốc của đường áp suất hơi từ @eq:phs-clapeyron, và so sánh với độ dốc của số liệu và với @eq:bol-cc-slope.

*Giải.* Một kilôgam hơi chiếm $1/0{,}59817 = \qty{1.67177}{m^3}$, còn một kilôgam chất lỏng chiếm $1/958{,}35 = \qty{0.00104}{m^3}$. Vậy $\Delta v = \qty{1.67072}{m^3/kg}$, và
$$ \frac{\mathrm{d}p}{\mathrm{d}T} = \frac{2256430}{373.15 \times 1.67072} = \qty{3619.4}{Pa/K} . $$

*Kiểm tra.* Số liệu cho \qty{0.097852}{MPa} ở \qty{372.15}{K} và \qty{0.10509}{MPa} ở \qty{374.15}{K}. Độ dốc giữa chúng là $(105090 - 97852)/2 = \qty{3619}{Pa/K}$, trùng tới bốn chữ số. Với hơi lí tưởng và bỏ qua thể tích chất lỏng, B1 tìm được \qty{3.56}{kPa/K}, thấp hơn 1,6 %. Hơi nước ở \qty{100}{°C} chiếm ít chỗ hơn khí lí tưởng 1,55 %, và chất lỏng lấy đi thêm 0,06 % của $\Delta v$.
:::

@fig:phs-slope lặp lại phép thử dọc cả đường. Trong khoảng từ \qty{275}{K} tới \qty{645}{K}, hai độ dốc không bao giờ lệch nhau quá 0,30 %. Các chênh lệch nhỏ đến từ sự làm tròn của số liệu. Hình cũng cho thấy dạng lí tưởng sai ra sao. Nó thấp hơn 1,6 % ở \qty{100}{°C}, 10 % ở \qty{200}{°C} và 34 % ở \qty{300}{°C}. Gần điểm tới hạn, nó chỉ cho một phần chín độ dốc thật, vì ở đó hơi đặc gần bằng chất lỏng.

::: figure fig:phs-slope {fig=t1-12-slope width=1}
Độ dốc của đường áp suất hơi của nước, từ số liệu NIST [@lemmon2026]. (a) Độ dốc theo @eq:phs-clapeyron với ẩn nhiệt và hai khối lượng riêng, vẽ thành đường, theo thang lũy thừa của mười. Các chấm là độ dốc của áp suất giữa hai hàng liền nhau. (b) Độ dốc của dạng lí tưởng @eq:bol-cc-slope chia cho độ dốc thật, $pM\,\Delta v/(RT)$.
:::

Các giá trị NIST đều lấy từ một phương trình trạng thái của nước, và mọi phương trình như thế đều thoả @eq:phs-clapeyron do cách chúng được dựng. Vậy phép thử này kiểm tra phần suy ra và phép tính của ta, chứ không kiểm tra bản thân nước. Công dụng của nó đi theo chiều ngược lại: từ một bảng áp suất hơi và khối lượng riêng, phương trình cho ẩn nhiệt mà không cần nhiệt lượng kế.

## Ẩn nhiệt thay đổi

B1 đã lấy tích phân dạng lí tưởng với ẩn nhiệt không đổi, @eq:bol-cc. Đường xuất phát từ \qty{100}{°C} cao hơn số liệu 21 % ở \qty{20}{°C}. Phần lớn sai số ấy đến từ ẩn nhiệt, vốn bằng \qty{2453.5}{kJ/kg} ở \qty{20}{°C} và \qty{2256.4}{kJ/kg} ở \qty{100}{°C}. Trong khoảng nhiệt độ của nhà bếp, nó giảm theo một đường gần như thẳng. Số liệu cho \qty{2307.99}{kJ/kg} ở \qty{80}{°C} và \qty{2202.09}{kJ/kg} ở \qty{120}{°C}, nên độ dốc của nó là $\lambda = (2202{,}09 - 2307{,}99)/40 = \qty{-2.65}{kJ/(kg.K)}$.

::: derivation der:phs-cc-linear (Đường với ẩn nhiệt giảm dần)
Vẫn coi hơi là lí tưởng và bỏ qua thể tích chất lỏng, như trong B1, nhưng để ẩn nhiệt thay đổi theo $L = L_0 + \lambda(T - T_0)$. Khi đó @eq:phs-clapeyron trở thành
$$ \frac{\mathrm{d}\ln p}{\mathrm{d}T} = \frac{M L}{R T^2} = \frac{M}{R}\left(\frac{L_0 - \lambda T_0}{T^2} + \frac{\lambda}{T}\right) . $$
Lấy tích phân từ điểm $(T_0, p_0)$ của đường tới $(T, p)$:
$$ \ln\frac{p}{p_0} = \frac{M}{R}\left[(L_0 - \lambda T_0)\left(\frac{1}{T_0} - \frac{1}{T}\right) + \lambda\ln\frac{T}{T_0}\right] . $$ {#eq:phs-cc-linear}
Với $\lambda = 0$, đây là @eq:bol-cc.
:::

Xuất phát từ nhiệt độ sôi thường, $T_0 = \qty{373.124}{K}$ và $p_0 = \qty{101.325}{kPa}$, với $L_0 = \qty{2256.4}{kJ/kg}$. @fig:phs-curve so sánh cả hai dạng với số liệu. Ở \qty{20}{°C}, ẩn nhiệt không đổi cho áp suất cao hơn 21,4 %, còn @eq:phs-cc-linear chỉ cao hơn 1,3 %. Xuống tới \qty{1}{°C} và lên tới \qty{120}{°C}, dạng mới lệch không quá 1,6 %. Sai số còn lại đến từ hơi, vốn không phải khí lí tưởng. Trên \qty{150}{°C}, sai số còn đến từ ẩn nhiệt, vì nó giảm nhanh hơn một đường thẳng.

::: figure fig:phs-curve {fig=t1-12-curve width=1}
Áp suất hơi bão hoà của nước theo các dạng đã lấy tích phân, so với số liệu NIST [@lemmon2026]. Cả hai đều xuất phát từ nhiệt độ sôi thường. (a) Áp suất của số liệu (các chấm) và của hai dạng (các đường), từ \qty{1}{°C} tới \qty{200}{°C}, theo thang lũy thừa của mười. (b) Sai số phần trăm của mỗi dạng: @eq:bol-cc với $L_0 = \qty{2256.4}{kJ/kg}$, nét đứt, và @eq:phs-cc-linear với $\lambda = \qty{-2.65}{kJ/(kg.K)}$, nét liền.
:::

::: simulation sim:phs-clapeyron (Đường áp suất hơi, từng bước một) {sim=clapeyron}
Làm sao biết chắc sai số còn lại là do ta coi hơi là khí lí tưởng? Chương trình `sims/T1/clapeyron` lấy tích phân phương trình theo từng bước nhỏ, nên không cần công thức nghiệm. Nó xuất phát từ cùng một điểm, \qty{373.124}{K} và \qty{101.325}{kPa}. Với ẩn nhiệt không đổi, hoặc giảm theo một đường thẳng, nó cho lại hai đường của @fig:phs-curve. Sau đó nó lấy $L$ và $\Delta v$ ở từng nhiệt độ từ bảng số liệu, không cần khí lí tưởng hay đường thẳng nào. Đường thứ ba này chỉ lệch khoảng 0,2 % so với số liệu từ \qty{1}{°C} tới \qty{100}{°C}. Đường có ẩn nhiệt giảm dần lệch nhiều nhất 1,6 %, còn đường có ẩn nhiệt không đổi lệch tới 36 %. Vậy @eq:phs-clapeyron đúng, và các sai số đến từ hai mô hình. Phần 1,6 % chủ yếu đến từ mô hình hơi lí tưởng. Chương trình còn đọc ngược đường cong và liệt kê nhiệt độ sôi ở các áp suất từ 20 tới \qty{200}{kPa}: ở \qty{70}{kPa}, nước sôi ở \qty{89.8}{°C}. Bạn đổi độ dốc $\lambda$ bằng cờ `-slope`.
:::

Đọc theo chiều ngược lại, hai điểm của đường cho ra ẩn nhiệt. Người ta thường đo ẩn nhiệt theo cách ấy: áp kế và nhiệt kế dễ dùng hơn nhiệt lượng kế đặt trên một chất lỏng đang sôi.

::: example ex:phs-latent-two (Ẩn nhiệt từ hai áp suất)
Số liệu NIST cho áp suất hơi của nước là \qty{47.414}{kPa} ở \qty{353.15}{K} và \qty{70.182}{kPa} ở \qty{363.15}{K} [@lemmon2026]. Tìm ẩn nhiệt giữa hai điểm ấy, trước hết bằng dạng lí tưởng, sau đó bằng @eq:phs-clapeyron với thể tích $\Delta v = \qty{2.82478}{m^3/kg}$ ở \qty{358.15}{K}.

*Giải.* Với ẩn nhiệt không đổi, @eq:bol-cc cho $L = (R/M)\ln(p_2/p_1)/(1/T_1 - 1/T_2)$. Ở đây $\ln(70{,}182/47{,}414) = 0{,}39217$ và $1/353{,}15 - 1/363{,}15 = \qty{7.7975e-5}{K^{-1}}$, nên
$$ L = \frac{461.52 \times 0.39217}{7.7975 \times 10^{-5}} = \qty{2.3212e6}{J/kg} . $$
Với @eq:phs-clapeyron, độ dốc giữa hai điểm là $(70182 - 47414)/10 = \qty{2276.8}{Pa/K}$. Ở nhiệt độ giữa,
$$ L = T\,\Delta v\,\frac{\mathrm{d}p}{\mathrm{d}T} = 358.15 \times 2.82478 \times 2276.8 = \qty{2.3034e6}{J/kg} . $$

*Kiểm tra.* Số liệu cho \qty{2295.29}{kJ/kg} ở \qty{358.15}{K}. Dạng lí tưởng cao hơn 1,1 %, vì hơi nước ở \qty{85}{°C} đặc hơn khí lí tưởng. Dạng chính xác cao hơn 0,35 %. Đường cong lên phía trên, nên dây cung của nó trên khoảng \qty{10}{K} dốc hơn độ dốc tại điểm giữa.
:::

## Nhiệt độ sôi trên Everest

Giờ có thể trả lời câu hỏi của chương, chính xác tới vài phần mười kelvin. Năm 1981, một đoàn thám hiểm trên đỉnh Everest đã đo áp suất không khí [@west1983]. Áp suất là \qty{33.7}{kPa}, cao hơn mức \qty{31.5}{kPa} của khí quyển chuẩn.

::: example ex:phs-everest (Nước trên đỉnh Everest)
Tìm nhiệt độ sôi của nước ở \qty{33.7}{kPa} từ @eq:phs-cc-linear, với $T_0 = \qty{373.124}{K}$, $p_0 = \qty{101.325}{kPa}$, $L_0 = \qty{2256.4}{kJ/kg}$ và $\lambda = \qty{-2.65}{kJ/(kg.K)}$. So sánh với kết quả khi ẩn nhiệt không đổi và với số liệu.

*Giải.* Nhiệt độ sôi là giá trị $T$ tại đó $\ln(p/p_0) = \ln(33{,}7/101{,}325) = -1{,}10084$. Không thể giải @eq:phs-cc-linear theo $T$ dưới dạng đóng, nhưng hai lần thử là đủ. Với $M/R = \qty{2.16674e-3}{kg.K/J}$ và $L_0 - \lambda T_0 = \qty{3.24518e6}{J/kg}$, phương trình cho $-1{,}12241$ ở \qty{344.15}{K} và $-1{,}07988$ ở \qty{345.15}{K}. Giá trị cần tìm nằm ở phần $0{,}02157/0{,}04253 = 0{,}507$ của bước, nên $T_\mathrm{b} = \qty{344.66}{K}$, tức \qty{71.51}{°C}.

*Kiểm tra.* Ẩn nhiệt không đổi, với @eq:bol-cc-boiling, cho \qty{71.06}{°C}. Số liệu cho \qty{71.79}{°C} [@lemmon2026]. Ẩn nhiệt giảm dần lấp được hơn nửa khoảng chênh, và hơi nước, vốn không phải khí lí tưởng, giải thích phần lớn phần còn lại.
:::

@fig:phs-height vẽ nhiệt độ sôi theo độ cao trong khí quyển chuẩn, cùng năm địa điểm của @fig:phs-opening. Gần mực nước biển, @eq:phs-clapeyron lật ngược cho $\mathrm{d}T/\mathrm{d}p = 1/3619{,}4 = \qty{0.276}{K/kPa}$. Ở mực nước biển, áp suất không khí giảm \qty{12.0}{Pa} cho mỗi mét độ cao, như B1 đã tìm ra, nên nhiệt độ sôi giảm $12{,}0 \times 0{,}276 = \qty{3.3}{K}$ cho mỗi kilômét. Lên cao, không khí loãng đi chậm hơn, nhưng đường của hơi thoải hơn, và hai điều ấy gần như bù nhau. Trên đỉnh Everest, tốc độ giảm là \qty{3.43}{K} cho mỗi kilômét, và từ Hà Nội lên tới đỉnh, nhiệt độ sôi giảm \qty{29.7}{K}.

::: figure fig:phs-height {fig=t1-12-height width=1 interactive=phs-mountain}
Nhiệt độ sôi của nước theo độ cao, ở áp suất của khí quyển chuẩn [@ussa1976]. (a) Nhiệt độ sôi theo số liệu NIST [@lemmon2026], cùng năm địa điểm của @fig:phs-opening. Vòng tròn rỗng đánh dấu áp suất đo được trên Everest năm 1981 [@west1983]. (b) Sai số của @eq:bol-cc-boiling, nét đứt, và của @eq:phs-cc-linear, nét liền, so với số liệu.
:::

Vậy lời đáp cho câu hỏi có hai phần. Nhiệt độ sôi giảm vì áp suất thấp hơn làm giảm thế hóa học của hơi, theo @eq:phs-mu-gas, trong khi thế của chất lỏng hầu như không đổi. Nó giảm $T\,\Delta v/L$ cho mỗi pascal, khoảng \qty{0.28}{K} cho mỗi kilôpascal gần mực nước biển. Trên núi nó giảm nhanh hơn, vì hơi loãng hơn và $\Delta v$ lớn hơn.

::: check chk:phs-clapeyron
1. Dùng @eq:phs-clapeyron giải thích vì sao đường giữa nước đá và nước nghiêng sang trái trên @fig:phs-water-diagram.
2. Ở \qty{20}{°C}, nước có $L = \qty{2453.5}{kJ/kg}$ và hơi của nó chiếm \qty{57.76}{m^3/kg}. Tìm độ dốc của đường áp suất hơi.
3. Vì sao dạng lí tưởng @eq:bol-cc-slope sai gần điểm tới hạn?
4. Nước sôi ở \qty{100.0}{°C} ở mực nước biển. Ước lượng nhiệt độ sôi của nó khi áp suất giảm \qty{3}{kPa} trước một cơn bão.
:::
