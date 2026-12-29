---
title: Mô hình lớp
source: content/B2-energy-and-environmental-physics/03-the-greenhouse-effect/02-ghg-layer-model.md
source_hash: "34957465"
translator: agent
reviewed_by: ""
---

Mục 1 đã thấy rằng khí quyển cho phần lớn ánh nắng đi qua và hấp thụ phần lớn hồng ngoại. Mục này dựng mô hình đơn giản nhất có tính chất đó. Mô hình thay toàn bộ khí quyển bằng một tấm mỏng, rồi hỏi mặt đất phải có nhiệt độ bao nhiêu để mọi phần đều cân bằng.

## Một lớp đen

Xét một hành tinh có bề mặt ở nhiệt độ $T_\mathrm{s}$. Phía trên là một lớp không khí ở nhiệt độ $T_\mathrm{a}$. Lớp này cho mọi ánh nắng đi qua và hấp thụ mọi hồng ngoại, nên đối với hồng ngoại nó là một vật đen. Mỗi mét vuông của hành tinh hấp thụ thông lượng ánh nắng trung bình $F = (S_0/4)(1-\alpha)$ của @eq:ebl-balance, và toàn bộ lượng này tới được bề mặt.

Lớp mỏng nên nó chỉ có một nhiệt độ. Nó phát ra $\sigma T_\mathrm{a}^4$ từ mỗi mặt trong hai mặt của nó, lên vũ trụ và xuống mặt đất. @fig:ghg-one-layer cho thấy bốn dòng hồng ngoại và dòng ánh nắng.

::: figure fig:ghg-one-layer {fig=b2-03-one-layer width=0.8}
Mô hình một lớp. Ánh nắng $F$ đi qua lớp và bị bề mặt hấp thụ. Bề mặt gửi $\sigma T_\mathrm{s}^4$ lên, và lớp hấp thụ toàn bộ lượng đó. Lớp gửi $\sigma T_\mathrm{a}^4$ lên vũ trụ và một lượng bằng thế xuống bề mặt. Các giá trị là của Trái Đất, tính bằng $\mathrm{W/m^2}$.
:::

Ở trạng thái dừng, năng lượng đi vào mỗi phần lại rời khỏi phần đó. Ta viết cân bằng cho toàn bộ hành tinh, và cho lớp.

- Hành tinh. Chỉ có lớp gửi hồng ngoại ra vũ trụ, nên $\sigma T_\mathrm{a}^4 = F$.
- Lớp. Nó hấp thụ $\sigma T_\mathrm{s}^4$ và phát ra $2\sigma T_\mathrm{a}^4$, nên $\sigma T_\mathrm{s}^4 = 2\sigma T_\mathrm{a}^4$.

Cân bằng thứ nhất cho biết lớp có nhiệt độ phát xạ, $T_\mathrm{a} = T_\mathrm{e}$. Cân bằng thứ hai khi đó cho
$$ T_\mathrm{s} = 2^{1/4}\,T_\mathrm{e} . $$ {#eq:ghg-one-layer}
Cân bằng của bề mặt suy ra từ hai cân bằng kia. Bề mặt nhận $F$ từ Mặt Trời và $\sigma T_\mathrm{a}^4 = F$ từ lớp, và phát ra $\sigma T_\mathrm{s}^4 = 2F$.

::: example ex:ghg-one-layer (Trái Đất dưới một lớp đen)
Tìm nhiệt độ của bề mặt và của lớp đối với Trái Đất, với $F = \qty{241.2}{W/m^2}$ và $T_\mathrm{e} = \qty{255.4}{K}$.

*Ước lượng.* Căn bậc bốn của 2 vào khoảng 1,2, nên bề mặt ở gần $1{,}2 \times \qty{255}{K} \approx \qty{306}{K}$.

*Lời giải.* Lớp ở $T_\mathrm{a} = T_\mathrm{e} = \qty{255.4}{K}$. Theo @eq:ghg-one-layer,
$$ T_\mathrm{s} = 1.1892 \times \qty{255.4}{K} = \qty{303.7}{K} . $$
Bề mặt nhận $\qty{241.2}{W/m^2}$ ánh nắng và $\qty{241.2}{W/m^2}$ hồng ngoại từ lớp, tổng cộng $\qty{482.5}{W/m^2}$.

*Kiểm tra.* Một vật đen ở $\qty{303.7}{K}$ phát ra $\const{sigma} \times (\qty{303.7}{K})^4 = \qty{482.5}{W/m^2}$, đúng bằng $2F$.
:::

Bề mặt ấm hơn $\qty{48}{K}$ so với khi không có lớp. Thế nhưng hành tinh vẫn gửi ra vũ trụ đúng $\qty{241.2}{W/m^2}$ như trước, và nhiệt độ phát xạ của nó vẫn là $\qty{255.4}{K}$. Lớp không làm thay đổi lượng hồng ngoại đi ra. Nó thay đổi nơi hồng ngoại xuất phát: không còn từ mặt đất, mà từ lớp lạnh hơn ở phía trên.

Bề mặt thật của Trái Đất ở $\qty{288}{K}$, nên một lớp đen làm nó ấm quá mức. Mục 1 đã cho thấy lí do: khí quyển để một phần hồng ngoại thoát ra, qua cửa sổ từ $\qty{8}{µm}$ đến $\qty{13}{µm}$.

::: definition def:ghg-greenhouse-effect (Hiệu ứng nhà kính)
**Hiệu ứng nhà kính** là sự nóng lên của bề mặt một hành tinh tới trên nhiệt độ phát xạ của nó. Hiệu ứng này đến từ một khí quyển cho ánh nắng đi qua nhưng hấp thụ hồng ngoại. Khí quyển gửi một phần hồng ngoại đã hấp thụ trở xuống, nên bề mặt nhận được nhiều hơn chỉ riêng ánh nắng. Độ lớn của hiệu ứng là $T_\mathrm{s} - T_\mathrm{e}$, bằng $\qty{33}{K}$ đối với Trái Đất.
:::

Cái tên này đã cũ và hơi sai. Một nhà kính bằng kính giữ ấm phần lớn là nhờ lớp kính ngăn không khí ấm bên trong bốc lên rồi bay đi. Khí quyển của một hành tinh không có nắp đậy, và hiệu ứng của nó hoạt động qua bức xạ.

## Một lớp xám

Một mô hình tốt hơn cho lớp chỉ hấp thụ một phần $\varepsilon$ của hồng ngoại từ mặt đất. Nó để phần còn lại, $1-\varepsilon$, đi qua ra vũ trụ. Theo định luật Kirchhoff (Q1, @law:bbr-kirchhoff), một lớp hấp thụ phần $\varepsilon$ thì cũng có hệ số phát xạ $\varepsilon$. Nó phát ra $\varepsilon\sigma T_\mathrm{a}^4$ từ mỗi mặt. Một lớp như thế, có cùng $\varepsilon$ ở mọi bước sóng hồng ngoại, được gọi là lớp xám.

::: definition def:ghg-layer-model (Mô hình lớp)
**Mô hình lớp** của một khí quyển thay không khí bằng một hay nhiều lớp mỏng. Mỗi lớp cho mọi ánh nắng đi qua và hấp thụ phần $\varepsilon$ của hồng ngoại chiếu tới nó. Mỗi lớp có một nhiệt độ, phát ra $\varepsilon\sigma T^4$ từ mỗi mặt, và ở trạng thái cân bằng năng lượng.
:::

@fig:ghg-grey-flows cho thấy các dòng. Ta lại viết hai cân bằng.

- Hành tinh. Hồng ngoại đi ra gồm phần hồng ngoại của mặt đất mà lớp cho đi qua, và phần lớp gửi lên: $(1-\varepsilon)\sigma T_\mathrm{s}^4 + \varepsilon\sigma T_\mathrm{a}^4 = F$.
- Lớp. Nó hấp thụ $\varepsilon\sigma T_\mathrm{s}^4$ và phát ra $2\varepsilon\sigma T_\mathrm{a}^4$, nên $\sigma T_\mathrm{a}^4 = \sigma T_\mathrm{s}^4/2$.

::: figure fig:ghg-grey-flows {fig=b2-03-grey-flows width=0.85}
Một lớp xám có hệ số hấp thụ $\varepsilon$. Nó hấp thụ phần $\varepsilon$ của hồng ngoại từ bề mặt và cho $1-\varepsilon$ đi qua. Nó gửi $\varepsilon\sigma T_\mathrm{a}^4$ lên và một lượng bằng thế xuống. Các giá trị ứng với $\varepsilon = 0{,}763$, lớp cho bề mặt ở $\qty{288}{K}$, tính bằng $\mathrm{W/m^2}$.
:::

Nhiệt độ của lớp vẫn bằng $2^{-1/4}$ lần nhiệt độ bề mặt, dù $\varepsilon$ bằng bao nhiêu. Thay $\sigma T_\mathrm{a}^4 = \sigma T_\mathrm{s}^4/2$ vào cân bằng của hành tinh:
$$ \sigma T_\mathrm{s}^4 \left(1 - \varepsilon + \frac{\varepsilon}{2}\right) = F , \qquad \sigma T_\mathrm{s}^4 = \frac{2F}{2-\varepsilon} . $$
Với $F = \sigma T_\mathrm{e}^4$, nhiệt độ bề mặt là
$$ T_\mathrm{s} = T_\mathrm{e} \left(\frac{2}{2-\varepsilon}\right)^{1/4} . $$ {#eq:ghg-grey}
Khi $\varepsilon = 0$, lớp không làm gì và $T_\mathrm{s} = T_\mathrm{e}$. Khi $\varepsilon = 1$, ta trở lại @eq:ghg-one-layer. Ở giữa hai giá trị đó, $T_\mathrm{s}$ tăng đều theo $\varepsilon$, như @fig:ghg-grey cho thấy.

::: figure fig:ghg-grey {fig=b2-03-grey width=0.85}
Nhiệt độ bề mặt dưới một lớp xám theo hệ số hấp thụ $\varepsilon$ của lớp, theo @eq:ghg-grey, với $T_\mathrm{e} = \qty{255.4}{K}$. Đường cong dưới là nhiệt độ của lớp, bằng $2^{-1/4}$ lần nhiệt độ bề mặt. Các đường đứt nét đánh dấu nhiệt độ bề mặt trung bình đo được của Trái Đất, $\qty{288}{K}$, cần $\varepsilon = 0{,}763$.
:::

::: example ex:ghg-grey (Lớp cho Trái Đất nhiệt độ 288 K)
Nhiệt độ bề mặt trung bình của Trái Đất là $\qty{288}{K}$ [@williams2024earth]. Tìm $\varepsilon$ của lớp xám cho nhiệt độ đó, nhiệt độ của lớp, và lượng hồng ngoại lớp gửi xuống. Lấy $T_\mathrm{e} = \qty{255.4}{K}$.

*Ước lượng.* $\qty{288}{K}$ nằm khoảng hai phần ba quãng đường từ $\qty{255}{K}$ đến $\qty{304}{K}$, nên $\varepsilon$ vào khoảng 0,7.

*Lời giải.* Giải @eq:ghg-grey để tìm $\varepsilon$:
$$ \varepsilon = 2 - 2\left(\frac{T_\mathrm{e}}{T_\mathrm{s}}\right)^4 = 2 - \frac{2}{(288/255.4)^4} = 2 - \frac{2}{1.6170} = 0.763 . $$
Lớp ở $T_\mathrm{a} = \qty{288}{K}/1{,}1892 = \qty{242.2}{K}$. Nó gửi xuống
$$ \varepsilon\sigma T_\mathrm{a}^4 = 0.763 \times \const{sigma} \times (\qty{242.2}{K})^4 = \qty{148.8}{W/m^2} . $$

*Kiểm tra.* Bề mặt phát ra $\sigma T_\mathrm{s}^4 = \qty{390.1}{W/m^2}$. Nó nhận $\qty{241.2}{W/m^2}$ ánh nắng và $\qty{148.8}{W/m^2}$ từ lớp, cộng lại được $\qty{390.0}{W/m^2}$, bằng nhau nếu kể đến sai số làm tròn. Ra vũ trụ có $0{,}237 \times \qty{390.1}{W/m^2} = \qty{92.4}{W/m^2}$ từ mặt đất và $\qty{148.8}{W/m^2}$ từ lớp, tổng cộng $\qty{241.2}{W/m^2}$.
:::

Lớp xám giải thích được $\qty{33}{K}$ của Chương 2 (@sec:ebl-planets). Chỉ cần một khí quyển hấp thụ khoảng ba phần tư hồng ngoại của mặt đất. Nó để một phần tư thoát ra vũ trụ, và làm mặt đất ấm lên từ $\qty{255}{K}$ tới $\qty{288}{K}$. Gần giá trị này, bề mặt nhạy với $\varepsilon$: khi $\varepsilon$ tăng 0,01, bề mặt ấm thêm khoảng $\qty{0.6}{K}$ (@exr:ghg-slope).

Mô hình kém hơn đối với hồng ngoại đi xuống. Nó cho $\qty{148.8}{W/m^2}$, nhưng CERES đo được $\qty{346.4}{W/m^2}$ (@sec:ghg-two-spectra). Phần lớn hồng ngoại đi xuống tới mặt đất thật đến từ lớp không khí thấp nhất, lớp ấm gần bằng mặt đất. Một lớp ở $\qty{242}{K}$ không thể thay thế cho nó.

## Nhiều lớp

Sao Kim có nhiệt độ phát xạ $\qty{226.6}{K}$ nhưng bề mặt lại ở $\qty{737}{K}$ (@tbl:ebl-planets). Ngay cả một lớp đen cũng chỉ cho $2^{1/4} \times \qty{226.6}{K} = \qty{269.5}{K}$. Để bề mặt ấm hơn nữa, ta xếp chồng $n$ lớp đen lên trên nó, như trong @fig:ghg-layers.

::: derivation der:ghg-layers (Bề mặt dưới n lớp đen)
Đánh số các lớp từ trên xuống, $k = 1, 2, \ldots, n$, và gọi bề mặt là lớp $n+1$. Mỗi lớp hấp thụ mọi hồng ngoại, nên mỗi lớp chỉ thấy hai lớp kề nó.

Xét khoảng giữa lớp $k$ và lớp $k+1$ ngay bên dưới. Ở trạng thái dừng, dòng năng lượng tổng đi lên qua mọi khoảng đều như nhau, nếu không năng lượng sẽ dồn lại giữa hai khoảng. Mọi ánh nắng đều tới bề mặt, nên dòng tổng này bằng $F$, dòng rời khỏi đỉnh. Lớp $k+1$ gửi $\sigma T_{k+1}^4$ lên qua khoảng đó, còn lớp $k$ gửi $\sigma T_k^4$ xuống. Vậy
$$ \sigma T_{k+1}^4 - \sigma T_k^4 = F . $$
Phía trên lớp trên cùng chỉ có vũ trụ, nên $\sigma T_1^4 = F$. Mỗi bước đi xuống cộng thêm $F$. Bằng quy nạp, $\sigma T_k^4 = kF$ với mọi $k$: điều này đúng với $k = 1$, và nếu nó đúng với $k$ thì $\sigma T_{k+1}^4 = kF + F = (k+1)F$. Bề mặt là lớp $n+1$, nên
$$ T_\mathrm{s} = (n+1)^{1/4}\,T_\mathrm{e} . $$ {#eq:ghg-layers}
Với $n = 1$ ta được @eq:ghg-one-layer.
:::

::: figure fig:ghg-layers {fig=b2-03-layers width=1}
Bên trái: hai lớp đen trên một bề mặt, với dòng tổng $F$ đi lên qua mỗi khoảng. Bên phải: nhiệt độ của các lớp và của bề mặt khi $n = 1$ đến $4$, theo @eq:ghg-layers với $T_\mathrm{e} = \qty{255.4}{K}$. Lớp trên cùng luôn ở $T_\mathrm{e}$.
:::

Hai lớp đen cho Trái Đất một bề mặt ở $3^{1/4} \times \qty{255.4}{K} = \qty{336.1}{K}$, và bốn lớp cho $\qty{381.9}{K}$. Với Sao Kim, $(737/226{,}6)^4 = 111{,}9$, nên mô hình cần khoảng 111 lớp đen. Khí quyển của Sao Kim có khối lượng $\qty{4.8e20}{kg}$, gấp 94 lần khí quyển của Trái Đất. Trong số các phân tử của nó, 96,5 phần trăm là cacbon điôxit, nên ngay cả một lát mỏng của nó cũng hấp thụ hồng ngoại rất mạnh [@williams2024venus; @williams2024earth].

## Những gì mô hình bỏ qua

Mô hình lớp cho đúng độ lớn của hiệu ứng chỉ với vài con số, nhưng nó bỏ qua nhiều điều của khí quyển thật.

- **Đối lưu.** Không khí ấm bốc lên, nước bay hơi rồi ngưng tụ trong mây. Ở bề mặt thật, ánh nắng và hồng ngoại đi xuống mang tới $\qty{163.9}{W/m^2} + \qty{346.4}{W/m^2} = \qty{510.3}{W/m^2}$, còn hồng ngoại đi lên mang đi $\qty{398.8}{W/m^2}$. Ngoài mức mất cân bằng nhỏ của Chương 2, $\qty{111.5}{W/m^2}$ còn lại rời mặt đất dưới dạng không khí ấm và hơi nước bốc lên.
- **Nhiệt độ giảm đều.** Không khí thật lạnh dần theo độ cao. Khí quyển chuẩn lạnh đi $\qty{6.5}{K}$ cho mỗi kilômét, tới độ cao $\qty{11}{km}$ [@ussa1976]. Nó không phải một chồng lớp mỏng, mỗi lớp có một nhiệt độ. Phần còn lại của chương dùng sự giảm nhiệt độ này.
- **Ánh nắng trong khí quyển.** Khí quyển hấp thụ $\qty{77.6}{W/m^2}$ ánh nắng (@sec:ghg-two-spectra). Mô hình gửi toàn bộ lượng đó xuống mặt đất (@exr:ghg-sun-layer).
- **Một giá trị ε duy nhất.** Khí quyển thật không xám, vì nó gần như đen ở một số bước sóng và gần như trong suốt ở những bước sóng khác (@sec:ghg-absorbing-gases).

::: check chk:ghg-layer
1. Trong mô hình một lớp đen, nhiệt độ của lớp là bao nhiêu, và vì sao?
2. Một lớp xám có $\varepsilon = 0{,}5$. Tìm $T_\mathrm{s}$ khi $T_\mathrm{e} = \qty{255.4}{K}$.
3. Vì sao lượng hồng ngoại rời hành tinh không đổi khi thêm một lớp?
:::
