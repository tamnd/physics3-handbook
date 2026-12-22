---
title: Giữ ấm và giữ mát
source: content/B1-physics-of-everyday-things/04-the-body-as-an-engine/04-bdy-keeping-warm.md
source_hash: "a3b1edf9"
translator: agent
reviewed_by: ""
---

Người đạp xe của @sec:bdy-efficiency tạo ra $\qty{633}{W}$ nhiệt, và một người khi nghỉ tạo ra khoảng $\qty{80}{W}$. Vậy mà phần lõi của cơ thể vẫn ở gần $\qty{37}{°C}$ trong gió lạnh và trong một ngày nóng. Trong mục này chúng ta cộng các cách mà nhiệt rời khỏi cơ thể, và chúng ta tìm xem khi nào mỗi cách là đủ.

## Cân bằng nhiệt

Nhiệt rời khỏi da theo ba cách: bằng đối lưu ra không khí, bằng bức xạ tới các bức tường và bầu trời, và bằng sự bay hơi của nước. Phần nhiệt không thoát ra sẽ ở lại trong cơ thể và làm nó ấm lên. Năng lượng được bảo toàn, nên
$$ P_\mathrm{m} - P_\mathrm{mech} = P_\mathrm{conv} + P_\mathrm{rad} + P_\mathrm{evap} + P_\mathrm{store} , $$ {#eq:bdy-heat-balance}
trong đó $P_\mathrm{m}$ là công suất chuyển hoá, $P_\mathrm{mech}$ là công suất cơ học ra bên ngoài (@eq:bdy-efficiency), và $P_\mathrm{conv}$, $P_\mathrm{rad}$ và $P_\mathrm{evap}$ là các dòng nhiệt ra khỏi cơ thể. Một dòng là âm khi nhiệt đi vào cơ thể. $P_\mathrm{store}$ là tốc độ mà cơ thể nhận thêm nhiệt. Nó dương khi cơ thể ấm lên và âm khi cơ thể nguội đi.

Một trạng thái ổn định có $P_\mathrm{store} = 0$: cơ thể mất nhiệt đúng bằng tốc độ mà nó tạo ra nhiệt. Trong mục này chúng ta tính nhiệt mất qua hơi thở như một phần của đối lưu và bay hơi, đây là một lựa chọn của mô hình. Chúng ta cũng bỏ qua sự dẫn nhiệt sang một chiếc ghế hay sàn nhà, phần này nhỏ đối với một người đang đứng.

## Đối lưu

Không khí chạm vào da ấm được làm nóng, và nó di chuyển đi, nhờ lực nâng của chính nó hoặc theo gió. Nhiệt mà nó mang đi là
$$ P_\mathrm{conv} = h_\mathrm{c} A (T_\mathrm{s} - T_\mathrm{a}) , $$ {#eq:bdy-convection}
trong đó $A$ là diện tích của da, $T_\mathrm{s}$ là nhiệt độ da, $T_\mathrm{a}$ là nhiệt độ không khí và $h_\mathrm{c}$ là hệ số truyền nhiệt đối lưu. Hệ số này phụ thuộc vào hình dạng của cơ thể và vào tốc độ chuyển động của không khí. Nó không suy ra được từ một định luật đơn giản, nên chúng ta lấy nó từ các phép đo.

Một nghiên cứu với một mô hình người được làm nóng, một hình nộm gồm 16 phần, đã đo $h_\mathrm{c}$ trong không khí lặng và trong gió tới $\qty{5.0}{m/s}$, ở tư thế đứng và ngồi, trong nhà [@dedear1997]. Trong không khí lặng, không khí ấm bốc lên dọc theo cơ thể, và nghiên cứu tìm được $h_\mathrm{c} = \qty{3.4}{W/(m^2 K)}$ cho hình nộm đứng và $\qty{3.3}{W/(m^2 K)}$ cho hình nộm ngồi. Trong gió, toàn bộ cơ thể cho
$$ \frac{h_\mathrm{c}}{\unit{W/(m^2 K)}} = 10.3 \left( \frac{v}{\unit{m/s}} \right)^{0.6} , $$
với $v$ là tốc độ của không khí. Công thức đúng với các tốc độ tới $\qty{5.0}{m/s}$, đối với không khí trong một căn phòng; ở ngoài trời, các cơn gió giật và sự rối có thể làm nó thay đổi. @fig:bdy-hc-wind cho thấy công thức này. Một cơn gió $\qty{1}{m/s}$ làm $h_\mathrm{c}$ tăng gấp ba so với giá trị trong không khí lặng, và một cơn gió $\qty{5}{m/s}$ làm nó lớn gấp tám lần.

::: figure fig:bdy-hc-wind {fig=b1-04-hc-wind width=0.8}
Hệ số truyền nhiệt đối lưu $h_\mathrm{c}$ của toàn bộ cơ thể theo tốc độ $v$ của không khí, từ công thức $10{,}3\,v^{0{,}6}$ đo trên một hình nộm trong nhà [@dedear1997]. Đường nét đứt là giá trị trong không khí lặng cho một hình nộm đứng, $\qty{3.4}{W/(m^2 K)}$; đường chấm chấm là hệ số truyền nhiệt bức xạ $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$. Các chấm đánh dấu $\qty{15.6}{W/(m^2 K)}$ ở $\qty{2}{m/s}$ và $\qty{27.1}{W/(m^2 K)}$ ở $\qty{5}{m/s}$.
:::

## Bức xạ

Da bức xạ trong vùng hồng ngoại gần giống một vật đen. Hệ số phát xạ của nó không phụ thuộc vào bước sóng và bằng $\varepsilon = 0{,}98 \pm 0{,}01$, cho da sáng màu cũng như da sẫm màu [@steketee1973]. Màu mà chúng ta nhìn thấy do ánh sáng nhìn thấy quyết định, và nó không đóng vai trò gì trong bức xạ nhiệt của da. Các bức tường của một căn phòng bức xạ trở lại da. Theo định luật Stefan-Boltzmann (@eq:bbr-stefan), dòng thuần là
$$ P_\mathrm{rad} = \varepsilon \const{sigma} A_\mathrm{r} \left( T_\mathrm{s}^4 - T_\mathrm{w}^4 \right) , $$ {#eq:bdy-radiation}
trong đó $T_\mathrm{w}$ là nhiệt độ của các bức tường, cả hai nhiệt độ tính bằng kelvin, và $A_\mathrm{r}$ là diện tích bức xạ. Công thức giả thiết các bức tường lớn và gần như đen trong vùng hồng ngoại, điều này đúng với hầu hết các căn phòng.

Với da ở $\qty{33}{°C} = \qty{306.15}{K}$ và tường ở $\qty{20}{°C} = \qty{293.15}{K}$, mỗi mét vuông da bức xạ mất $0{,}98 \times \const{sigma} \times (306{,}15^4 - 293{,}15^4)\ \unit{K^4} = \qty{77.8}{W/m^2}$. Giá trị này lớn hơn đối lưu trong không khí lặng, $\qty{3.4}{W/(m^2 K)} \times \qty{13}{K} = \qty{44.2}{W/m^2}$, nên bức xạ có vai trò khi nghỉ.

Khi $T_\mathrm{s}$ và $T_\mathrm{w}$ chỉ khác nhau vài kelvin, chúng ta có thể viết bức xạ dưới cùng dạng với đối lưu, $P_\mathrm{rad} = h_\mathrm{r} A_\mathrm{r} (T_\mathrm{s} - T_\mathrm{w})$, với hệ số truyền nhiệt bức xạ
$$ h_\mathrm{r} = 4 \varepsilon \const{sigma} T^3 , $$ {#eq:bdy-radiation-linear}
trong đó $T$ là trung bình của hai nhiệt độ tính bằng kelvin. Hiệu $T_\mathrm{s}^4 - T_\mathrm{w}^4$ gần bằng $4T^3 (T_\mathrm{s} - T_\mathrm{w})$ khi hai nhiệt độ gần nhau. Với da và tường của chúng ta, $T = \qty{299.65}{K}$ và $h_\mathrm{r} = \qty{5.98}{W/(m^2 K)}$.

Không phải toàn bộ da đều nhìn thấy các bức tường. Mặt trong của tay và chân hướng vào các phần khác của cơ thể, và nhiệt mà chúng bức xạ quay trở lại. Nghiên cứu với hình nộm đã đo bức xạ của toàn bộ cơ thể là $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$ cho mỗi mét vuông của toàn bộ diện tích da $A$ [@dedear1997]. Vậy diện tích bức xạ bằng khoảng $4{,}5/5{,}98 = 0{,}75$ diện tích da, một giá trị mà chúng ta suy ra từ hai số này. Từ đây chúng ta viết bức xạ là $h_\mathrm{r} A (T_\mathrm{s} - T_\mathrm{w})$ với $h_\mathrm{r} = \qty{4.5}{W/(m^2 K)}$.

## Một cơ thể khi nghỉ trong bốn kiểu thời tiết

Lấy một người mô hình $\qty{70}{kg}$ và $\qty{175}{cm}$. Công thức của Du Bois cho diện tích da [@dubois1916], $A = 0{,}007184\, m^{0{,}425} h^{0{,}725}$ với $m$ tính bằng kilôgam, $h$ tính bằng xentimét và $A$ tính bằng mét vuông, cho $A = \qty{1.85}{m^2}$. Khi nghỉ, ở 1 MET, người đó tạo ra $P_\mathrm{m} = 1{,}162 \times 1 \times 70\ \unit{W} = \qty{81.3}{W}$ theo @eq:bdy-met. Khoảng 24 phần trăm nhiệt của một người đang nghỉ thoát ra nhờ nước bay hơi mà không có mồ hôi nhìn thấy được, qua da và trong hơi thở [@gagge1941], ở đây là $0{,}24 \times \qty{81.3}{W} = \qty{19.5}{W}$.

Để người đó đứng không mặc quần áo trong không khí lặng, với da ở $\qty{33}{°C}$ và các bức tường ở nhiệt độ của không khí. Khi đó $(h_\mathrm{c} + h_\mathrm{r})A = (3{,}4 + 4{,}5) \times 1{,}85\ \unit{W/K} = \qty{14.6}{W/K}$, và mỗi kelvin chênh lệch giữa da và không khí lấy đi $\qty{14.6}{W}$. Bảng cho bốn dòng của @eq:bdy-heat-balance trong bốn kiểu thời tiết, và @fig:bdy-heat-balance cho thấy chúng.

| Không khí | $P_\mathrm{conv}$ (W) | $P_\mathrm{rad}$ (W) | $P_\mathrm{evap}$ (W) | $P_\mathrm{store}$ (W) |
| --- | --- | --- | --- | --- |
| (a) $\qty{20}{°C}$ | 81,8 | 108,2 | 19,5 | $-128{,}2$ |
| (b) $\qty{29}{°C}$ | 25,2 | 33,3 | 19,5 | 3,3 |
| (c) $\qty{37}{°C}$, khô | $-25{,}2$ | $-33{,}3$ | 139,8 | 0 |
| (d) $\qty{37}{°C}$, ẩm | $-25{,}2$ | $-33{,}3$ | 0 | 139,8 |

Trong (a) phần nhiệt cơ thể mất lớn hơn phần nó tạo ra $\qty{128.2}{W}$, và nó nguội đi. Một người thật trong một căn phòng ở $\qty{20}{°C}$ mặc quần áo, và quần áo giữ nhiệt lại, như chúng ta thấy ở dưới. Da thật cũng mát đi và mất ít nhiệt hơn, trong khi mô hình của chúng ta giữ da ở $\qty{33}{°C}$. Trong (b) phần mất gần bằng phần tạo ra. Sự cân bằng là chính xác khi phần mất khô $(h_\mathrm{c} + h_\mathrm{r}) A (T_\mathrm{s} - T_\mathrm{a})$ bằng $\qty{81.3}{W} - \qty{19.5}{W} = \qty{61.8}{W}$, ở $T_\mathrm{a} = \qty{33}{°C} - \qty{61.8}{W}/(\qty{14.6}{W/K}) = \qty{28.8}{°C}$. Một người không mặc quần áo khi nghỉ cảm thấy dễ chịu trong không khí lặng ở gần nhiệt độ này, ấm hơn hầu hết các căn phòng.

Trong (c) không khí và các bức tường ấm hơn da, và đối lưu cùng bức xạ đưa $\qty{58.5}{W}$ nhiệt vào cơ thể. Bây giờ sự bay hơi phải lấy đi toàn bộ $\qty{81.3}{W} + \qty{58.5}{W} = \qty{139.8}{W}$, và cơ thể đổ mồ hôi. Trong (d) không khí ẩm đến mức không có nước nào bay hơi khỏi da, và cơ thể tích trữ $\qty{139.8}{W}$. Nhiệt độ của nó tăng lên cho đến khi người đó rời khỏi chỗ nóng hoặc bị ốm. Tất cả các số này là giá trị mô hình cho một nhiệt độ da và một người.

::: figure fig:bdy-heat-balance {fig=b1-04-heat-balance width=1 interactive=bdy-heat-balance}
Các dòng nhiệt của một người mô hình khi nghỉ (@eq:bdy-heat-balance): không mặc quần áo, đứng trong không khí lặng, da ở $\qty{33}{°C}$, các bức tường ở nhiệt độ của không khí, công suất chuyển hoá $\qty{81.3}{W}$. Các cột trên số không là phần mất, các cột dưới số không là phần nhận. (a) Không khí ở $\qty{20}{°C}$: cơ thể nguội đi với $\qty{128.2}{W}$. (b) Không khí ở $\qty{29}{°C}$: gần cân bằng. (c) Không khí khô ở $\qty{37}{°C}$: sự bay hơi lấy đi $\qty{139.8}{W}$. (d) Không khí ẩm ở $\qty{37}{°C}$: không có bay hơi, và cơ thể tích trữ $\qty{139.8}{W}$. Các giá trị là giá trị mô hình.
:::

## Mồ hôi

Khi không khí ấm hơn da, đối lưu và bức xạ đưa nhiệt vào, và chỉ còn lại một đường ra. **Làm mát bằng bay hơi** là sự làm mát một bề mặt bằng nước bay hơi khỏi nó: mỗi kilôgam nước biến thành hơi mang theo nhiệt hoá hơi của nó. Tốc độ tiết mồ hôi cần để lấy đi một dòng nhiệt $P_\mathrm{evap}$ là
$$ \dot m_\mathrm{sw} = \frac{P_\mathrm{evap}}{L_\mathrm{v}} , $$ {#eq:bdy-sweat}
trong đó $L_\mathrm{v}$ là nhiệt hoá hơi riêng của nước. Ở nhiệt độ của da, nó bằng $\qty{2420.30}{kJ/kg}$ ở $\qty{34}{°C}$ và $\qty{2417.92}{kJ/kg}$ ở $\qty{35}{°C}$ [@lemmon2026]; chúng ta dùng $L_\mathrm{v} = \qty{2.42}{MJ/kg}$. Công thức chỉ đúng với mồ hôi bay hơi. Mồ hôi nhỏ giọt khỏi cơ thể hầu như không mang nhiệt theo, nên cơ thể phải tiết nhiều mồ hôi hơn mức mà @eq:bdy-sweat cho.

::: example ex:bdy-cyclist-sweat (Mồ hôi của một người đạp xe trong một ngày nóng)
Người đạp xe của @sec:bdy-efficiency đẩy bàn đạp với $\qty{200}{W}$ ở $\eta = 0{,}24$ và tạo ra $\qty{633}{W}$ nhiệt. Không khí và các bức tường ở $\qty{35}{°C}$, và da cũng vậy. Bao nhiêu mồ hôi phải bay hơi trong một giờ?

*Ước lượng.* Khoảng $\qty{600}{W}$ trong một giờ là khoảng $\qty{2}{MJ}$, và mỗi kilôgam mồ hôi mang đi khoảng $\qty{2.4}{MJ}$, nên câu trả lời gần $\qty{1}{kg}$.

*Lời giải.* Da và môi trường xung quanh có cùng nhiệt độ, nên $P_\mathrm{conv} = P_\mathrm{rad} = 0$. Ở trạng thái ổn định toàn bộ nhiệt thoát ra bằng bay hơi, $P_\mathrm{evap} = \qty{633}{W}$. Theo @eq:bdy-sweat,
$$ \dot m_\mathrm{sw} = \frac{\qty{633}{W}}{\qty{2.42e6}{J/kg}} = \qty{2.616e-4}{kg/s} = \qty{0.942}{kg/h} , $$
nếu toàn bộ mồ hôi bay hơi.

*Kiểm tra.* Câu trả lời gần với ước lượng. Trong một chuyến đạp xe ba giờ, người đạp xe mất $\qty{2.8}{kg}$ nước, và nhiều hơn nếu một phần nhỏ giọt. Đây là lí do người đạp xe uống nước trong một ngày nóng.
:::

@fig:bdy-sweat-rate cho thấy lượng bay hơi cần thiết khi nghỉ và trên xe đạp, theo một mô hình. Dưới khoảng $\qty{24}{°C}$ không khí chuyển động lấy đi toàn bộ nhiệt của người đạp xe, và trên $\qty{35}{°C}$ không khí thêm nhiệt cho người đó. Ở $\qty{40}{°C}$ người đạp xe cần $\qty{1.38}{kg}$ mồ hôi mỗi giờ.

::: figure fig:bdy-sweat-rate {fig=b1-04-sweat-rate width=0.8}
Tốc độ bay hơi $\dot m_\mathrm{sw}$ cần ở trạng thái ổn định theo nhiệt độ không khí $T_\mathrm{a}$, theo @eq:bdy-sweat với $L_\mathrm{v} = \qty{2.42}{MJ/kg}$. Mô hình có da ở $\qty{35}{°C}$ và các bức tường ở nhiệt độ của không khí. Khi nghỉ, $\qty{81.3}{W}$ trong không khí lặng với $h_\mathrm{c} + h_\mathrm{r} = \qty{7.9}{W/(m^2 K)}$: cần mồ hôi trên $\qty{29.4}{°C}$. Người đạp xe, $\qty{633}{W}$ nhiệt trong gió $\qty{5}{m/s}$ với $h_\mathrm{c} + h_\mathrm{r} = \qty{31.6}{W/(m^2 K)}$: cần mồ hôi trên $\qty{24.2}{°C}$, và $\qty{1.38}{kg/h}$ ở $\qty{40}{°C}$. Cả hai đường là giá trị mô hình.
:::

Sự bay hơi cũng cần không khí đủ khô. Nước chỉ rời khỏi da khi hơi nước trong không khí có áp suất thấp hơn áp suất hơi bão hoà ở nhiệt độ của da. Áp suất đó bằng $\qty{5.04}{kPa}$ ở $\qty{33}{°C}$ và $\qty{5.63}{kPa}$ ở $\qty{35}{°C}$ [@lemmon2026]. Không khí bão hoà ở $\qty{36}{°C}$ có áp suất hơi $\qty{5.95}{kPa}$, nên không khí ở $\qty{36}{°C}$ với độ ẩm tương đối trên $5{,}04/5{,}95 = 0{,}85$ không lấy nước từ da ở $\qty{33}{°C}$. Áp suất hơi bão hoà tăng theo nhiệt độ, nên ở $\qty{37}{°C}$, như trong trường hợp (d) của @fig:bdy-heat-balance, một độ ẩm tương đối nhỏ hơn là đủ. Trong không khí nóng và ẩm, mồ hôi nhỏ giọt và không làm mát.

## Quần áo

Quần áo làm chậm dòng nhiệt. Chúng giữ một lớp không khí lặng giữa các sợi vải, và không khí lặng dẫn nhiệt kém. Chúng ta mô tả một lớp quần áo bằng nhiệt trở $R_\mathrm{cl}$ của nó, hiệu nhiệt độ qua lớp đó ứng với mỗi oát trên mét vuông chảy qua nó. Nhiệt rời khỏi da phải đi qua quần áo rồi qua lớp biên của không khí, nơi đối lưu và bức xạ lấy nó đi. Hai nhiệt trở cộng lại, như các điện trở mắc nối tiếp:
$$ P = \frac{A (T_\mathrm{s} - T_\mathrm{a})}{R_\mathrm{cl} + 1/(h_\mathrm{c} + h_\mathrm{r})} , $$ {#eq:bdy-clothes}
trong đó $P = P_\mathrm{conv} + P_\mathrm{rad}$ là dòng nhiệt khô và các bức tường ở nhiệt độ của không khí. Công thức giả thiết quần áo khô che toàn bộ da, một trạng thái ổn định, và không có gió xuyên qua vải.

Đơn vị của quần áo là clo. Năm 1941, Gagge và các đồng nghiệp định nghĩa $1$ clo là độ cách nhiệt giữ cho một người ngồi nghỉ cảm thấy dễ chịu trong một căn phòng ở $\qty{21}{°C}$ [@gagge1941]. Trong căn phòng của họ không khí chuyển động với $\qty{10}{cm/s}$, và độ ẩm dưới 50 phần trăm. Trong đơn vị SI, 1 clo bằng $\qty{0.155}{m^2 K/W}$ [@iups2001].

Chúng ta có thể kiểm tra @eq:bdy-clothes bằng các số của Gagge. Ở người nghỉ của ông, 24 phần trăm nhiệt thoát ra bằng bay hơi, và $\qty{38}{kcal}$ cho mỗi giờ và mỗi mét vuông, hay $\qty{44.2}{W/m^2}$, đi qua quần áo từ da ở $\qty{33}{°C}$ tới không khí ở $\qty{21}{°C}$ [@gagge1941]. Nhiệt trở toàn phần là $\qty{12}{K}/(\qty{44.2}{W/m^2}) = \qty{0.272}{m^2 K/W}$. Quần áo chiếm $\qty{0.155}{m^2 K/W}$, nên không khí chiếm $\qty{0.117}{m^2 K/W}$, tức là $h_\mathrm{c} + h_\mathrm{r} = \qty{8.5}{W/(m^2 K)}$. Các giá trị của hình nộm trong không khí lặng cộng lại được $\qty{7.9}{W/(m^2 K)}$, gần với giá trị đó. @fig:bdy-clothes-layer cho thấy nhiệt độ giảm như thế nào từ da tới không khí.

::: figure fig:bdy-clothes-layer {fig=b1-04-clothes-layer width=0.8}
Nhiệt độ giữa da và không khí của người định nghĩa $1$ clo [@gagge1941], theo nhiệt trở tính từ da. Dòng nhiệt $\qty{44.2}{W/m^2}$ như nhau trong mọi lớp, nên nhiệt độ giảm theo một đường thẳng. Nó giảm từ $\qty{33}{°C}$ ở da xuống $\qty{26.2}{°C}$ ở mặt ngoài của quần áo ($\qty{0.155}{m^2 K/W}$), và xuống $\qty{21}{°C}$ trong không khí ($\qty{0.272}{m^2 K/W}$).
:::

::: example ex:bdy-winter-clothes (Quần áo cho một cuộc đi bộ lạnh)
Một người có diện tích da $\qty{1.85}{m^2}$ đi bộ trong không khí ở $\qty{-5}{°C}$ ngược một cơn gió $\qty{2}{m/s}$. Lấy giá trị mô hình là $\qty{200}{W}$ nhiệt của việc đi bộ phải thoát ra dưới dạng nhiệt khô qua quần áo; phần còn lại thoát ra trong hơi thở và bằng bay hơi. Da dưới quần áo ở $\qty{33}{°C}$. Quần áo phải có bao nhiêu clo?

*Ước lượng.* Hiệu nhiệt độ khoảng $\qty{40}{K}$ và dòng nhiệt khoảng $\qty{100}{W}$ cho mỗi mét vuông, nên nhiệt trở toàn phần khoảng $\qty{0.4}{m^2 K/W}$, gần 2 clo.

*Lời giải.* Với công thức của hình nộm ở $\qty{2}{m/s}$, $h_\mathrm{c} = 10{,}3 \times 2^{0{,}6}\ \unit{W/(m^2 K)} = \qty{15.61}{W/(m^2 K)}$, và $h_\mathrm{c} + h_\mathrm{r} = \qty{20.11}{W/(m^2 K)}$. Không khí chiếm $1/(\qty{20.11}{W/(m^2 K)}) = \qty{0.0497}{m^2 K/W}$. Giải @eq:bdy-clothes để tìm nhiệt trở toàn phần:
$$ R_\mathrm{cl} + \frac{1}{h_\mathrm{c} + h_\mathrm{r}} = \frac{A (T_\mathrm{s} - T_\mathrm{a})}{P} = \frac{\qty{1.85}{m^2} \times \qty{38}{K}}{\qty{200}{W}} = \qty{0.3515}{m^2 K/W} . $$
Vậy $R_\mathrm{cl} = \qty{0.3515}{m^2 K/W} - \qty{0.0497}{m^2 K/W} = \qty{0.3018}{m^2 K/W}$, hay $0{,}3018/0{,}155 = 1{,}95$ clo.

*Kiểm tra.* Nhiệt trở của không khí bằng khoảng một phần bảy nhiệt trở toàn phần, nên quần áo làm phần lớn công việc. Công thức của hình nộm được đo trong nhà; ở ngoài trời nó là một mô hình. Câu trả lời, khoảng 2 clo, gấp đôi độ cách nhiệt của bộ quần áo định nghĩa clo.
:::

## Chỉ số gió lạnh

Trong một ngày lạnh và có gió, mặt và tay không có quần áo che, và gió làm $h_\mathrm{c}$ tăng lên. Các cơ quan khí tượng đưa ra chỉ số gió lạnh, một số tính bằng độ C cho biết gió làm mặt cảm thấy lạnh đến mức nào. Canada dùng công thức dưới đây, và Hoa Kỳ dùng cùng công thức đó với độ Fahrenheit và dặm trên giờ [@eccc2023windchill; @nws2001windchill]. Viết $\theta = T_\mathrm{a}/\unit{°C}$ cho nhiệt độ không khí và $u = v_{10}/(\unit{km/h})$ cho tốc độ gió ở độ cao $\qty{10}{m}$, cả hai là các số thuần tuý. Chỉ số gió lạnh $T_\mathrm{wc}$ là
$$ \frac{T_\mathrm{wc}}{\unit{°C}} = 13.12 + 0.6215\,\theta - 11.37\,u^{0.16} + 0.3965\,\theta\,u^{0.16} . $$ {#eq:bdy-wind-chill}
Công thức đúng với $T_\mathrm{a} \le \qty{0}{°C}$ và $v_{10} \ge \qty{5}{km/h}$ [@eccc2023windchill]. Với gió nhẹ hơn, cơ quan khí tượng Canada dùng một công thức khác, và trên $\qty{0}{°C}$ chỉ số gió lạnh không được đưa ra.

Ở $\qty{-10}{°C}$ và gió $\qty{30}{km/h}$, $u^{0{,}16} = 30^{0{,}16} = 1{,}723$, và @eq:bdy-wind-chill cho $T_\mathrm{wc} = \qty{-19.5}{°C}$, hay khoảng $-20$. Cơ quan khí tượng Canada giải thích một giá trị như vậy: mặt cảm thấy lạnh như trong một ngày lặng gió ở $\qty{-20}{°C}$ [@eccc2023windchill]. @fig:bdy-wind-chill cho thấy công thức với bốn nhiệt độ không khí.

::: figure fig:bdy-wind-chill {fig=b1-04-wind-chill width=0.85}
Chỉ số gió lạnh $T_\mathrm{wc}$ theo tốc độ gió $v_{10}$ ở độ cao $\qty{10}{m}$, theo @eq:bdy-wind-chill, với không khí ở $0$, $-10$, $-20$ và $\qty{-30}{°C}$ [@eccc2023windchill]. Công thức đúng từ $\qty{5}{km/h}$ và với không khí ở hoặc dưới $\qty{0}{°C}$. Chấm đánh dấu $\qty{-19.5}{°C}$ ở $\qty{-10}{°C}$ và $\qty{30}{km/h}$.
:::

Chỉ số gió lạnh không phải là nhiệt độ của bất kì vật nào. Một chiếc khăn ướt, một chiếc ô tô hay một chai nước trong gió nguội đi nhanh hơn, nhưng không bao giờ xuống dưới nhiệt độ của không khí, trừ khi nước bay hơi khỏi nó. Chỉ số gió lạnh mô tả tốc độ mất nhiệt của da trần, qua nhiệt độ của không khí lặng gió sẽ cho cùng mức mất nhiệt đó.

::: check chk:bdy-keeping-warm
1. Hãy kể tên ba cách mà nhiệt rời khỏi da, và cho biết cách nào vẫn hoạt động khi không khí ấm hơn da.
2. Một chiếc quạt làm gì với dòng nhiệt đối lưu của @eq:bdy-convection trong một căn phòng ở $\qty{25}{°C}$, và trong một căn phòng ở $\qty{40}{°C}$?
3. Một người có da sẫm màu có bức xạ nhiệt trong vùng hồng ngoại nhiều hơn một người có da sáng màu không?
4. Vì sao mồ hôi nhỏ giọt khỏi cơ thể không làm mát nó?
5. Nếu bạn nghĩ tới @eq:bdy-clothes, vì sao một chiếc áo ướt giữ ấm cho bạn kém hơn một chiếc áo khô?
:::
