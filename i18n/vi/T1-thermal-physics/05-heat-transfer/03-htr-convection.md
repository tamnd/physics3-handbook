---
title: Đối lưu
source: content/T1-thermal-physics/05-heat-transfer/03-htr-convection.md
source_hash: "c443d815"
translator: agent
reviewed_by: ""
---

Đưa tay lại gần bên cạnh ngọn nến, cách vài xentimét, bạn thấy ấm dễ chịu. Đưa tay lên phía trên ngọn nến cũng khoảng cách ấy thì phải rụt lại ngay. Ngọn lửa nóng như nhau theo cả hai hướng, còn không khí đứng yên dẫn nhiệt kém đến mức không giải thích được sự khác biệt. Phía trên ngọn lửa, chính không khí đang chuyển động. Nó bốc lên và mang nhiệt đi theo.

## Chất lưu mang nhiệt

Không khí gần ngọn lửa ấm lên, nở ra và trở nên loãng hơn không khí xung quanh. Không khí lạnh hơn, đặc hơn, tràn vào từ hai bên và đẩy không khí ấm lên. Điều này không có nghĩa là nhiệt bốc lên: nhiệt đi từ nóng sang lạnh theo mọi hướng. Thứ bốc lên là chất lưu ấm, vì cùng thể tích thì nó nhẹ hơn.

::: definition def:htr-convection (Đối lưu)
**Đối lưu** là sự truyền nhiệt nhờ dòng chảy của chất lưu, tức chất lỏng hay chất khí, mang nội năng của nó đi theo. Trong *đối lưu tự nhiên*, chính các chênh lệch nhiệt độ gây ra dòng chảy. Trong *đối lưu cưỡng bức*, máy bơm, quạt hay gió gây ra dòng chảy.
:::

Nồi nước trên bếp điện cho thấy hoa văn của đối lưu tự nhiên (@fig:htr-cells). Nước ở đáy ấm lên rồi nổi lên, nguội đi ở mặt thoáng rồi chìm xuống cạnh dòng nước đang lên kế tiếp. Trong căn phòng có lò sưởi, không khí cũng đi vòng như thế. Đất liền và biển làm việc ấy ở quy mô cả bờ biển, và gió biển là nửa dưới của vòng tròn.

::: figure fig:htr-cells {fig=t1-05-cells width=1}
Hai kiểu đối lưu tự nhiên. (a) Các ô đối lưu trong nồi nước trên bếp điện. Nước ấm nổi lên, tỏa ra ở trên rồi chìm xuống khi nguội đi. (b) Không khí cạnh một bức tường ấm. Tường làm nóng một lớp mỏng, lớp này bốc lên dọc theo tường, còn sát mặt tường thì không khí đứng yên.
:::

## Hệ số truyền nhiệt

Dòng chảy mang đi bao nhiêu nhiệt từ một bề mặt ấm? Tính điều đó từ chuyển động của chất lưu thì khó, cả với máy tính. Làm thí nghiệm dễ hơn, và kết quả gói được vào một con số. Từ năm 1701, Newton đã thấy rằng sắt nóng đặt trong luồng gió đều mất nhiệt tỉ lệ với phần nhiệt độ vượt quá không khí [@newton1701].

::: definition def:htr-coefficient (Hệ số truyền nhiệt)
Một bề mặt diện tích $A$ ở nhiệt độ $T_\mathrm{s}$ tỏa nhiệt cho chất lưu có nhiệt độ $T_\mathrm{f}$ ở xa bề mặt. **Hệ số truyền nhiệt** $h$ được định nghĩa bởi
$$ \Phi = hA\,(T_\mathrm{s} - T_\mathrm{f}) , $$ {#eq:htr-convection}
và có đơn vị \unit{W/(m^2 K)}.
:::

Khác với $k$, hệ số này không phải là hằng số của vật liệu. Nó phụ thuộc vào chất lưu, vào tốc độ của chất lưu, vào kích thước và hình dạng của bề mặt. Trong đối lưu tự nhiên, nó còn tăng nhẹ theo hiệu nhiệt độ, vì bề mặt nóng hơn gây ra dòng chảy nhanh hơn. @fig:htr-h cho các khoảng thường gặp. Chất lưu chuyển động mang nhiều nhiệt hơn chất lưu lặng, chất lỏng nhiều hơn chất khí, và nước sôi nhiều nhất.

::: figure fig:htr-h {fig=t1-05-h width=0.85}
Các khoảng giá trị thường gặp của hệ số truyền nhiệt, trên trục lôgarit [@bergman2011, Chapter 1].
:::

Có thể hình dung con số này một cách đơn giản. Ngay tại bề mặt, chất lưu dính vào và không chuyển động, nên nhiệt phải đi qua một lớp mỏng bằng dẫn nhiệt. Một lớp dày $\delta$ cho qua mật độ dòng nhiệt $k(T_\mathrm{s} - T_\mathrm{f})/\delta$. So với @eq:htr-convection, ta có $h = k/\delta$. Trong nhà, không khí cạnh tường có $h$ vào khoảng \qty{2.5}{W/(m^2 K)} do đối lưu. Với $k = \qty{0.026}{W/(m.K)}$ của không khí, điều đó giống như có \qty{10}{mm} không khí đứng yên phủ lên tường. Gió làm lớp này mỏng đi.

Theo @eq:htr-resistance, một bề mặt có nhiệt trở $R = 1/(hA)$. Vậy các giá trị mà người làm nhà cho ta ở @sec:htr-conduction chính là hệ số truyền nhiệt viết dưới dạng khác. Ngoài trời, \qty{0.04}{m^2 K/W} nghĩa là $h = 1/0{,}04 = \qty{25}{W/(m^2 K)}$, một chỗ có gió. Trong nhà, \qty{0.13}{m^2 K/W} nghĩa là \qty{7.7}{W/(m^2 K)}. Trong đó chỉ khoảng \qty{2.5}{W/(m^2 K)} là đối lưu. Phần còn lại là bức xạ giữa tường và căn phòng, hoạt động như thể nó có một hệ số riêng. @sec:htr-radiation sẽ tính hệ số ấy.

## Gió và quần áo

Lớp không khí ấm mỏng cũng bám vào da bạn. Trong không khí lặng, người đứng có $h = \qty{3.4}{W/(m^2 K)}$ do đối lưu, còn trong gió \qty{5}{m/s} thì khoảng \qty{27}{W/(m^2 K)}, gấp tám lần [@dedear1997]. Vì vậy ngày có gió cho cảm giác lạnh hơn nhiều so với ngày lặng gió. Các cơ quan khí tượng quy nó thành *chỉ số gió lạnh*, một nhiệt độ mà B1 cho công thức (@sec:bdy-keeping-warm). Gió làm nhiệt mất nhanh hơn, nhưng không thể làm một vật khô nguội xuống dưới nhiệt độ không khí. Nhiệt kế chỉ như nhau dù ở trong gió hay ngoài gió.

Tấm chăn chống lại cả hai kiểu mất nhiệt. Các túi không khí đứng yên trong chăn dẫn nhiệt kém, còn lớp vải ngăn gió chạm tới lớp không khí sát da. Bản thân chăn không tỏa ra chút nhiệt nào. Hơi ấm đến do cơ thể bạn, mỗi giây biến khoảng \qty{100}{J} năng lượng thức ăn thành nhiệt. Quấn chính tấm chăn ấy quanh một tảng nước đá, nó sẽ làm đá tan chậm lại.

## Cốc trà nguội nhanh đến đâu

Để một cốc trà trên bàn, lúc đầu nó nguội nhanh rồi ngày càng chậm. F3 đã gặp điều này như một quy tắc rút ra từ kinh nghiệm, *định luật làm nguội Newton*. Giờ ta suy ra được nó, và tìm xem điều gì định nhịp nguội.

::: derivation der:htr-newton (Định luật làm nguội Newton)
Một vật có nhiệt dung $C$ và có cùng nhiệt độ $T$ ở mọi chỗ. Nó đặt trong chất lưu ở $T_\mathrm{a}$, với hệ số truyền nhiệt $h$ trên bề mặt $A$. Theo @eq:htr-convection, mỗi giây nó mất nhiệt $hA(T - T_\mathrm{a})$. Không có công nào thực hiện lên nó, nên theo nguyên lí thứ nhất, nội năng của nó giảm với tốc độ ấy. Vật nguội đi $\mathrm{d}T$ thì mất $C\,\mathrm{d}T$, nên
$$ C\,\frac{\mathrm{d}T}{\mathrm{d}t} = -hA\,(T - T_\mathrm{a}) . $$
Chia cho $C$, ta được phương trình của F3, @eq:fod-cooling, với hằng số thời gian
$$ \tau = \frac{C}{hA} . $$ {#eq:htr-tau}
Nếu $h$ giữ nguyên, phần vượt so với không khí giảm theo hàm mũ,
$$ T - T_\mathrm{a} = (T_0 - T_\mathrm{a})\,e^{-t/\tau} , $$ {#eq:htr-cooling}
trong đó $T_0$ là nhiệt độ lúc đầu.
:::

::: lean der:htr-newton
Lean kiểm tra phép suy ra này với $C$, $h$ và $A$ lớn hơn không. Nó xét một hàm $T(t)$ bất kì thoả $C\,\mathrm{d}T/\mathrm{d}t = -hA(T - T_\mathrm{a})$ tại mọi thời điểm, và chỉ ra rằng hàm đó là @eq:htr-cooling với $\tau = C/(hA)$. Vậy không có đường cong nào khác tuân theo định luật này. Định luật đối lưu là giả thiết ở đây.
:::

Vậy vật có nhiệt dung lớn mà ít bề mặt để tỏa nhiệt thì nguội chậm. Vì thế nồi đầy ấm lâu hơn cốc nước. Hằng số thời gian còn viết được là $\tau = RC$ với $R = 1/(hA)$, cùng dạng với tụ điện phóng điện qua điện trở. Định luật dựa trên hai điều kiện. Vật phải có một nhiệt độ duy nhất bên trong, nên nhiệt phải đi qua vật dễ hơn là rời khỏi bề mặt. Và $h$ không được thay đổi, điều này đúng khi có quạt hay gió, và gần đúng với đối lưu tự nhiên trong một khoảng nhiệt độ hẹp.

::: example ex:htr-tea (Hằng số thời gian của cốc trà)
Một cốc thủy tinh đựng \qty{0.25}{kg} trà, có nắp đậy. Cốc nặng \qty{0.30}{kg} và có nhiệt dung riêng \qty{750}{J/(kg.K)}. Trà có \qty{4186}{J/(kg.K)} như nước. Nắp và thành cốc có tổng diện tích \qty{0.028}{m^2}. Lấy $h = \qty{10}{W/(m^2 K)}$ cho cả đối lưu và bức xạ, đây là giá trị mô hình. Tìm hằng số thời gian, và thời gian để trà nguội từ \qty{80}{°C} xuống \qty{50}{°C} trong phòng ở \qty{20}{°C}.

*Giải.* Nhiệt dung là
$$ C = \qty{0.25}{kg} \times \qty{4186}{J/(kg.K)} + \qty{0.30}{kg} \times \qty{750}{J/(kg.K)} = \qty{1270}{J/K} . $$
Theo @eq:htr-tau,
$$ \tau = \frac{\qty{1270}{J/K}}{\qty{10}{W/(m^2 K)} \times \qty{0.028}{m^2}} = \qty{4540}{s} , $$
tức 76 phút. Phần vượt giảm từ \qty{60}{K} xuống \qty{30}{K}, còn một nửa, nên theo @eq:htr-cooling
$$ t = \tau \ln 2 = \qty{4540}{s} \times 0.693 = \qty{3150}{s} , $$
tức 52 phút.

*Kiểm tra.* Lúc đầu cốc mất $10 \times 0{,}028 \times 60 = \qty{17}{W}$, bằng công suất một bóng đèn nhỏ. Cốc không nắp nguội nhanh hơn thế nhiều. Mặt nước hở còn mất hơi nước, và mỗi gam bay hơi mang theo hơn \qty{2}{kJ}. Trong @lab:htr-cup-cooling bạn sẽ đo phần đó.
:::

::: check chk:htr-convection
1. Vì sao lò sưởi đặt dưới cửa sổ, còn máy lạnh treo cao trên tường?
2. Một tấm \qty{0.50}{m^2} ở \qty{60}{°C} đặt trong không khí \qty{20}{°C}, với $h = \qty{8.0}{W/(m^2 K)}$. Tìm dòng nhiệt.
3. Quạt làm $h$ trong câu 2 tăng lên \qty{40}{W/(m^2 K)}. Lớp không khí đứng yên cho qua cùng lượng nhiệt dày bao nhiêu, trước và sau khi bật quạt? Lấy $k = \qty{0.026}{W/(m.K)}$.
4. Một lon nhôm đựng \qty{0.33}{kg} nước, có bề mặt \qty{0.030}{m^2} và $h = \qty{10}{W/(m^2 K)}$. Bỏ qua phần kim loại, tìm hằng số thời gian.
5. Một chiếc xe máy khô ráo và không khí quanh nó đều ở \qty{10}{°C}. Gió mạnh cùng nhiệt độ ấy thổi vào xe suốt đêm. Chiếc xe lạnh tới mức nào?
:::
