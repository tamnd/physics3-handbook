---
title: Cân bằng bức xạ
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/03-ebl-balance.md
source_hash: "e34a4c4e"
translator: agent
reviewed_by: ""
---

Trên mỗi mét vuông trung bình, Trái Đất hấp thụ $\qty{241.5}{W/m^2}$ ánh nắng (@sec:ebl-albedo). Nó không thể giữ mãi năng lượng này, nếu không nó sẽ nóng lên không ngừng. Nó mất năng lượng ra vũ trụ dưới dạng hồng ngoại, theo định luật của T1, $M = \varepsilon\sigma T^4$ (@eq:htr-stefan). Mục này cân hai dòng năng lượng đó và tìm nhiệt độ tại đó chúng bằng nhau.

## Hấp thụ bằng phát xạ

Vũ trụ không có không khí để mang nhiệt đi bằng dẫn nhiệt hay đối lưu. Đường duy nhất để năng lượng của một hành tinh thoát ra là bức xạ. Một hành tinh ở trạng thái dừng phát ra dưới dạng hồng ngoại đúng bằng công suất nó nhận dưới dạng ánh nắng.

::: definition def:ebl-energy-balance (Cân bằng năng lượng của hành tinh)
Một hành tinh ở trạng thái **cân bằng năng lượng của hành tinh** khi công suất ánh nắng nó hấp thụ bằng công suất hồng ngoại nó phát ra vũ trụ. Với một hành tinh có suất phản chiếu $\alpha$ dưới thông lượng $S_0$, tính trên mỗi mét vuông bề mặt của nó,
$$ \frac{S_0}{4}(1-\alpha) = F_\text{out} . $$ {#eq:ebl-balance}
:::

Vế trái dùng thừa số 4 của @eq:ebl-quarter và phần $1-\alpha$ của @eq:ebl-albedo. Vế phải là thông lượng hồng ngoại trung bình rời đỉnh khí quyển. Một hành tinh mất cân bằng sẽ nóng lên hay nguội đi cho tới khi hai vế bằng nhau. @fig:ebl-balance vẽ hai vế theo nhiệt độ của một vật phát hồng ngoại như vật đen, với $\varepsilon = 1$.

::: figure fig:ebl-balance {fig=b2-02-balance width=0.85 interactive=ebl-balance}
Hai vế của cân bằng năng lượng theo nhiệt độ. Đường nằm ngang là lượng ánh nắng Trái Đất hấp thụ, $\qty{241.2}{W/m^2}$, từ $S_0 = \qty{1361}{W/m^2}$ và $\alpha = 0{,}291$. Đường cong là hồng ngoại $\sigma T^4$ của vật đen. Chúng cắt nhau ở $\qty{255}{K}$. Dưới nhiệt độ đó, ánh nắng hấp thụ lớn hơn và vật nóng lên; trên nhiệt độ đó, vật nguội đi. Trong hình động, các thanh trượt chọn $S_0$ và $\alpha$, và hai đường cắt nhau ở $T_\mathrm{e}$.
:::

Điểm cắt là bền. Một vật lạnh hơn điểm cắt nhận vào nhiều hơn phát ra, nên nó nóng lên. Một vật nóng hơn điểm cắt phát ra nhiều hơn, nên nó nguội đi. Dù theo hướng nào, nó cũng trở về điểm cắt.

::: definition def:ebl-emission-temperature (Nhiệt độ phát xạ)
**Nhiệt độ phát xạ** $T_\mathrm{e}$ của một hành tinh là nhiệt độ của một vật đen phát ra cùng công suất hồng ngoại trên mỗi mét vuông như hành tinh đó. Với một hành tinh ở cân bằng năng lượng, $\sigma T_\mathrm{e}^4 = (S_0/4)(1-\alpha)$, nên
$$ T_\mathrm{e} = \left[ \frac{S_0(1-\alpha)}{4\sigma} \right]^{1/4} . $$ {#eq:ebl-te}
:::

Nhiệt độ phát xạ không phải nhiệt độ của mặt đất. Nó là thước đo lượng hồng ngoại rời đỉnh khí quyển, một phần từ mặt đất, một phần từ không khí và mây. A1 tìm cùng nhiệt độ này cho các ngoại hành tinh từ công suất của ngôi sao và khoảng cách, và gọi nó là nhiệt độ cân bằng (A1, @eq:exo-teq).

::: example ex:ebl-te (Nhiệt độ phát xạ của Trái Đất)
Tìm nhiệt độ phát xạ của Trái Đất, với $S_0 = \qty{1361}{W/m^2}$, $\alpha = 0{,}291$ và $\sigma = \qty{5.670e-8}{W/(m^2 K^4)}$.

*Ước lượng.* Khoảng $\qty{240}{W/m^2}$ được hấp thụ. Một vật đen ở $\qty{300}{K}$ phát ra $\sigma \times 300^4 \approx \qty{460}{W/m^2}$. Để phát một nửa lượng đó, nhiệt độ phải thấp hơn $2^{1/4} \approx 1{,}19$ lần, tức gần $\qty{250}{K}$.

*Lời giải.* Thông lượng được hấp thụ là $\qty{1361}{W/m^2} \times 0{,}709/4 = \qty{241.2}{W/m^2}$. Khi đó
$$ T_\mathrm{e} = \left( \frac{\qty{241.2}{W/m^2}}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \left( \qty{4.254e9}{K^4} \right)^{1/4} = \qty{255.4}{K} . $$
Tức là $-\qty{17.8}{°C}$.

*Kiểm tra.* CERES đo được lượng hồng ngoại đi ra là $\qty{240.5}{W/m^2}$ [@loeb2018]. Một vật đen phát ra lượng này ở $(240{,}5/5{,}670\times10^{-8})^{1/4}\,\mathrm{K} = \qty{255.2}{K}$, sát với $T_\mathrm{e}$.
:::

Bản ghi CERES cũng cho thấy cân bằng này gần đúng chứ không chính xác. Trong $\qty{340.5}{W/m^2}$ tới, $\qty{99.0}{W/m^2}$ trở lại dưới dạng ánh nắng và $\qty{240.5}{W/m^2}$ đi ra dưới dạng hồng ngoại. Còn lại $\qty{1.0}{W/m^2}$ ở trong Trái Đất. Khoảng chênh nhỏ này quan trọng đối với khí hậu, nhưng nó chỉ làm $T_\mathrm{e}$ đổi một phần tư kelvin.

## $T_\mathrm{e}$ thay đổi thế nào

Căn bậc bốn làm $T_\mathrm{e}$ đổi chậm. Lấy logarit của @eq:ebl-te rồi lấy vi phân. Một thay đổi nhỏ $\Delta F$ của thông lượng hấp thụ $F = (S_0/4)(1-\alpha)$ cho
$$ \frac{\Delta T_\mathrm{e}}{T_\mathrm{e}} = \frac{1}{4} \frac{\Delta F}{F} . $$ {#eq:ebl-sensitivity}
Ánh nắng hấp thụ đổi 1 phần trăm chỉ làm $T_\mathrm{e}$ đổi 0,25 phần trăm.

::: example ex:ebl-sensitivity (Hai thay đổi của ánh nắng hấp thụ)
Tìm độ thay đổi của $T_\mathrm{e}$ khi ánh nắng hấp thụ tăng $\qty{1}{W/m^2}$, và khi suất phản chiếu tăng 0,01.

*Ước lượng.* $\qty{1}{W/m^2}$ bằng khoảng 0,4 phần trăm của $\qty{241}{W/m^2}$, nên $T_\mathrm{e}$ tăng khoảng 0,1 phần trăm của $\qty{255}{K}$, tức một phần tư kelvin.

*Lời giải.* Theo @eq:ebl-sensitivity, $\Delta T_\mathrm{e} = T_\mathrm{e}\,\Delta F/(4F) = \qty{255.4}{K} \times 1/(4 \times 241{,}2) = \qty{0.26}{K}$. Suất phản chiếu tăng 0,01 làm thông lượng hấp thụ giảm $\qty{340.25}{W/m^2} \times 0{,}01 = \qty{3.40}{W/m^2}$. Vậy $\Delta T_\mathrm{e} = -3{,}40 \times \qty{0.26}{K} = -\qty{0.9}{K}$.

*Kiểm tra.* Tính thẳng từ @eq:ebl-te, $\alpha = 0{,}301$ cho $T_\mathrm{e} = \qty{254.5}{K}$, thấp hơn $\qty{0.9}{K}$.
:::

@fig:ebl-te-albedo cho $T_\mathrm{e}$ ứng với mọi suất phản chiếu. Một hành tinh đen, $\alpha = 0$, sẽ ở $\qty{278.3}{K}$. Một hành tinh trắng như tuyết mới, $\alpha = 0{,}8$, sẽ ở $\qty{186.1}{K}$. Gần vị trí của Trái Đất, đường cong giảm $\qty{0.9}{K}$ cho mỗi 0,01 suất phản chiếu. Vì thế mức giảm 0,005 của suất phản chiếu từ năm 2001 đến năm 2022 (@sec:ebl-albedo) đã làm $T_\mathrm{e}$ tăng khoảng $\qty{0.45}{K}$. Chu kì Mặt Trời làm $S_0$ đổi $\qty{1.1}{W/m^2}$, và $T_\mathrm{e}$ chỉ đổi $\qty{0.05}{K}$.

::: figure fig:ebl-te-albedo {fig=b2-02-te-albedo width=0.85}
Nhiệt độ phát xạ theo @eq:ebl-te, vẽ theo suất phản chiếu, với $S_0 = \qty{1361}{W/m^2}$. Dấu chấm đánh dấu Trái Đất, $\alpha = 0{,}291$ và $T_\mathrm{e} = \qty{255}{K}$.
:::

## Trung bình của $T$ và trung bình của $T^4$

Cân bằng quyết định lượng hồng ngoại đi ra, và do đó quyết định trung bình của $T^4$ trên hành tinh. Nó không quyết định trung bình của $T$. Một hành tinh có ngày nóng, đêm lạnh phát ra nhiều hồng ngoại hơn một hành tinh có nhiệt độ đều với cùng giá trị trung bình. Những phần nóng phát ra nhiều hơn hẳn, vì luỹ thừa bậc bốn. Do đó một hành tinh có nhiệt độ dao động mạnh sẽ có nhiệt độ trung bình thấp hơn $T_\mathrm{e}$. Viết bằng kí hiệu, trung bình $\bar T$ không vượt quá căn bậc bốn của trung bình $T^4$:
$$ \bar T \le \left( \overline{T^4} \right)^{1/4} , $$ {#eq:ebl-means}
dấu bằng chỉ xảy ra khi $T$ như nhau ở mọi nơi. Bất đẳng thức giữa các giá trị trung bình được chứng minh trong Math 3.0 (math3:N1).

Mặt Trăng là phép thử. Nó không có khí quyển và có suất phản chiếu 0,11 [@williams2024]. Một ngày của nó dài khoảng 29,5 ngày Trái Đất, đủ lâu để mặt đất gần đạt cân bằng với ánh nắng ở mỗi thời điểm. Bức xạ kế Diviner trên tàu Lunar Reconnaissance Orbiter đã lập bản đồ nhiệt độ của Mặt Trăng vào mọi giờ trong ngày của nó [@williams2017moon]. @fig:ebl-moon cho nhiệt độ trung bình của dải trong khoảng $\qty{5}{°}$ quanh xích đạo theo giờ địa phương.

::: figure fig:ebl-moon {fig=b2-02-moon width=1}
Nhiệt độ bề mặt Mặt Trăng trong khoảng $\qty{5}{°}$ quanh xích đạo của nó, theo giờ địa phương, từ bức xạ kế Diviner [@williams2017moon]. Đường đậm là số liệu. Đường mảnh là một mô hình không có nhiệt dung, cân bằng với ánh nắng ở mỗi thời điểm và ở độ không tuyệt đối vào ban đêm. Các đường nét đứt ứng với trung bình của số liệu, $\qty{217}{K}$, và căn bậc bốn của trung bình $T^4$, $\qty{290}{K}$.
:::

Giữa trưa, bề mặt đo được lên tới $\qty{390.9}{K}$, còn trước lúc bình minh nó xuống $\qty{95.0}{K}$. Trung bình qua ngày Mặt Trăng là $\qty{217.0}{K}$. Căn bậc bốn của trung bình $T^4$ là $\qty{290.3}{K}$, cao hơn hẳn giá trị trung bình.

Một mô hình đơn giản giải thích con số thứ hai. Giả sử mặt đất không có nhiệt dung. Khi đó tại điểm Mặt Trời ở thiên đỉnh, nó cân bằng với toàn bộ ánh nắng, $\sigma T_\text{ss}^4 = S_0(1-\alpha)$, nên
$$ T_\text{ss} = \left( \frac{\qty{1361}{W/m^2} \times 0.89}{\qty{5.670e-8}{W/(m^2 K^4)}} \right)^{1/4} = \qty{382.3}{K} . $$
Ở xích đạo, trung bình ánh nắng trong ngày là $S_0(1-\alpha)/\pi$, như trong @sec:ebl-sunlight. Vậy trung bình của $T^4$ là $T_\text{ss}^4/\pi$, và căn bậc bốn của nó là $\qty{382.3}{K}/\pi^{1/4} = \qty{287.2}{K}$. Giá trị này lệch chưa tới 1 phần trăm so với $\qty{290.3}{K}$ đo được.

Mô hình sai đối với trung bình của $T$. Với ban đêm ở độ không tuyệt đối, nó cho trung bình $\qty{164.3}{K}$ ở xích đạo, trong khi số đo là $\qty{217.0}{K}$. Mặt đất thật tích nhiệt vào ban ngày và toả ra vào ban đêm, nhờ đó đêm giữ ở gần $\qty{100}{K}$. Nhiệt dung làm trung bình của $T$ thay đổi nhiều, còn trung bình của $T^4$ thì ít. Với cả Mặt Trăng, @eq:ebl-te với $\alpha = 0{,}11$ cho $T_\mathrm{e} = \qty{270.3}{K}$. Thế nhưng nhiệt độ trung bình ở xích đạo của nó chỉ là $\qty{217.0}{K}$, và hai cực còn lạnh hơn nữa. Một hành tinh có đại dương và khí quyển mang nhiệt sang phía đêm sẽ có nhiệt độ trung bình gần với $T_\mathrm{e}$ của nó hơn.

Đến đây có thể trả lời câu hỏi ở phần mở đầu chương. Một Trái Đất không có khí quyển cũng sẽ không có mây, nên suất phản chiếu của nó gần bằng của mặt đất, 0,125. Khi đó @eq:ebl-te cho $T_\mathrm{e} = \qty{269.2}{K}$, tức $-\qty{4.0}{°C}$. Với ngày nóng và đêm lạnh như Mặt Trăng, nhiệt độ trung bình của nó còn thấp hơn nữa. Trái Đất thật, có khí quyển, có nhiệt độ bề mặt trung bình gần $\qty{288}{K}$ [@williams2024earth]. @sec:ebl-planets so sánh nó với các hành tinh khác, và Chương 3 giải thích khoảng chênh lệch đó.

## Cân bằng cho cả Trái Đất, không cho từng nơi

Cân bằng đúng cho Trái Đất xét như một tổng thể, không đúng cho từng vĩ độ. @fig:ebl-zonal so sánh lượng ánh nắng hấp thụ ở mỗi dải vĩ độ với lượng hồng ngoại rời khỏi dải đó, theo số liệu CERES. Gần xích đạo, các dải hấp thụ $\qty{323.2}{W/m^2}$ và phát ra $\qty{251.6}{W/m^2}$. Gần hai cực, chúng phát ra nhiều hơn lượng hấp thụ. Hai đường cong cắt nhau gần $\qty{37}{°}$ Nam và $\qty{36}{°}$ Bắc.

::: figure fig:ebl-zonal {fig=b2-02-zonal width=1}
Lượng ánh nắng hấp thụ và lượng hồng ngoại phát ra của từng dải vĩ độ ở đỉnh khí quyển, trung bình từ năm 2001 đến năm 2022 theo CERES [@loeb2018]. Trục ngang chia theo sin của vĩ độ, nên các khoảng rộng bằng nhau ứng với các diện tích bằng nhau. Phần dư được tô màu của vùng nhiệt đới được khí quyển và đại dương mang về phía hai cực.
:::

Vùng nhiệt đới không nóng lên mãi, và hai cực không lạnh đi mãi. Gió và các dòng hải lưu mang phần dư của vùng nhiệt đới về phía hai cực. Cộng dồn phần dư trên diện tích tính từ Nam Cực sẽ được dòng năng lượng này. Ở mức lớn nhất, nó là $\qty{5.8}{PW}$, tức $\qty{5.8e15}{W}$, hướng lên phía bắc gần $\qty{36}{°}$ Bắc, và $\qty{5.7}{PW}$ hướng xuống phía nam gần $\qty{37}{°}$ Nam. Con số đó gấp khoảng ba trăm lần công suất sơ cấp của thế giới. B6 theo dõi cách khí quyển và đại dương chia nhau dòng năng lượng này.

::: check chk:ebl-balance
1. Tìm $T_\mathrm{e}$ của một hành tinh ở 1 au có suất phản chiếu 0,5.
2. Một hành tinh hấp thụ $\qty{100}{W/m^2}$ trên mỗi mét vuông trung bình. Tìm nhiệt độ phát xạ của nó.
3. Tìm mức tăng của ánh nắng hấp thụ, tính bằng phần trăm, để $T_\mathrm{e}$ tăng 1 phần trăm.
4. Giải thích vì sao phía đêm của Mặt Trăng không xuống tới độ không tuyệt đối.
:::
