---
title: Dòng nhiệt trong thức ăn
source: content/B1-physics-of-everyday-things/06-cooking/01-cok-heat-flow.md
source_hash: "594a52db"
translator: agent
reviewed_by: ""
---

Cách nấu nào cũng đưa nhiệt vào thức ăn từ bên ngoài. Bếp làm nóng chảo, chảo làm nóng mặt dưới miếng bít tết, và miếng bít tết truyền nhiệt vào trong. Mỗi bước có tốc độ riêng của nó, và bước chậm nhất quyết định thời gian nấu. Trong mục này ta mô tả dòng nhiệt qua vật rắn và xem các vật liệu trong bếp dẫn nhiệt tốt đến đâu. Sau đó ta tìm năng lượng cần để làm nóng thức ăn, và thấy rằng năng lượng không phải là thứ làm cho việc nấu chậm.

## Định luật Fourier trong thành chảo

Nhiệt truyền từ chỗ nóng sang chỗ lạnh. Qua vật rắn, nhiệt truyền bằng **sự dẫn nhiệt**: các nguyên tử chuyển động nhanh truyền năng lượng cho các nguyên tử bên cạnh chậm hơn, và không có gì dịch chuyển cả khối. F3 đã viết định luật của dòng nhiệt này bằng gradien (@eq:grd-fourier). **Mật độ dòng nhiệt** $\mathbf{q}$ là năng lượng đi qua một đơn vị diện tích trong một đơn vị thời gian, và $\mathbf{q} = -k\nabla T$. Số $k$ là **độ dẫn nhiệt** của vật liệu, tính bằng $\unit{W/(m K)}$. F3 kí hiệu nó là $\lambda$, còn tập này kí hiệu là $k$.

Xét đáy phẳng của một cái chảo, dày $d$ (@fig:cok-pan). Bếp giữ mặt dưới ở $T_1$, còn thức ăn giữ mặt trên ở $T_2$. Ở trạng thái dừng, thành chảo không tích nhiệt, nên cùng một mật độ dòng nhiệt đi qua mọi lớp. Khi đó nhiệt độ giảm theo một đường thẳng qua thành chảo, gradien bằng $(T_1 - T_2)/d$, và mật độ dòng nhiệt là
$$ q = k\,\frac{T_1 - T_2}{d} . $$ {#eq:cok-flux}
Công thức này đúng cho dòng nhiệt dừng qua thành phẳng với $k$ không đổi. Thành cũng phải mỏng so với bề rộng của nó, để nhiệt đi thẳng qua.

::: figure fig:cok-pan {fig=b1-06-pan width=0.8}
Mặt cắt đáy chảo, bếp ở dưới và thức ăn ở trên. Mặt dưới ở $T_1$ và mặt trên ở $T_2$. Mật độ dòng nhiệt $q$ đi qua thành dày $d$, và nhiệt độ trong thành giảm theo một đường thẳng, vẽ ở bên phải.
:::

::: example ex:cok-pan (Mật độ dòng nhiệt qua chảo thép)
Một cái chảo thép không gỉ có đáy dày $\qty{3.0}{mm}$. Mặt dưới nóng hơn mặt trên $\qty{20}{K}$. Hãy tìm mật độ dòng nhiệt. Thép không gỉ có $k = \qty{14.9}{W/(m K)}$ [@bergman2011]. Một bếp $\qty{2.0}{kW}$ làm nóng chảo qua một hình tròn đường kính $\qty{20}{cm}$. Hiệu nhiệt độ giữa hai mặt đáy bằng bao nhiêu thì tải được mật độ dòng nhiệt này?

*Ước lượng.* $15 \times 20 / 0{,}003 = 10^5$, nên vào khoảng $\qty{1e5}{W/m^2}$.

*Lời giải.* Theo @eq:cok-flux,
$$ q = \qty{14.9}{W/(m K)} \times \frac{\qty{20}{K}}{\qty{0.0030}{m}} = \qty{9.9e4}{W/m^2} . $$
Hình tròn có diện tích $\pi \times (\qty{0.10}{m})^2 = \qty{0.0314}{m^2}$, nên bếp cho $q = \qty{2000}{W}/\qty{0.0314}{m^2} = \qty{6.37e4}{W/m^2}$. Theo @eq:cok-flux, hiệu nhiệt độ là
$$ T_1 - T_2 = \frac{qd}{k} = \frac{\qty{6.37e4}{W/m^2} \times \qty{0.0030}{m}}{\qty{14.9}{W/(m K)}} = \qty{12.8}{K} . $$

*Kiểm tra.* Đơn vị là $\unit{W/m^2}$ và $\unit{K}$. Hiệu $\qty{12.8}{K}$ nhỏ hơn $\qty{20}{K}$ của phần đầu, vì mật độ dòng nhiệt của bếp cũng nhỏ hơn. Nhôm có $k = \qty{237}{W/(m K)}$, nên cùng cái đáy ấy làm bằng nhôm chỉ cần $\qty{0.81}{K}$. Đó là một lí do khiến chảo tốt có một lớp nhôm hoặc đồng. Trong lớp ấy nhiệt lan sang ngang trước khi tới thức ăn, và các điểm nóng trên ngọn lửa được san đều.
:::

Vậy thành chảo không phải là thứ làm chậm việc nấu. Một thành kim loại dày vài milimét tải được toàn bộ công suất của bếp với hiệu nhiệt độ chỉ vài kelvin. Bước chậm đến sau, ở bên trong thức ăn.

## Vật dẫn nhiệt và vật cách nhiệt trong bếp

Độ dẫn nhiệt của các vật liệu trong bếp trải trên bốn bậc của mười (@fig:cok-conductivity). Đồng và nhôm dẫn nhiệt tốt nhất. Thép kém hơn vài lần, và thép không gỉ còn kém hơn nữa. Crôm và niken được thêm vào làm tán xạ các electron mang nhiệt trong kim loại. Thủy tinh, nước đá và nước nằm gần $\qty{1}{W/(m K)}$. Gỗ và không khí là vật cách nhiệt.

::: figure fig:cok-conductivity {fig=b1-06-conductivity width=0.85}
Độ dẫn nhiệt của mười vật liệu trong bếp, trên trục lôgarit. Các giá trị gần nhiệt độ phòng: nước ở $\qty{20}{°C}$ lấy từ NIST WebBook, nước đá ở $\qty{0}{°C}$, các vật liệu còn lại gần $\qty{300}{K}$ [@bergman2011; @lemmon2026]. Thức ăn nằm gần nước, còn kim loại tốt hơn hàng trăm lần.
:::

Thức ăn phần lớn là nước, nên nó dẫn nhiệt gần như nước. Thịt nạc có $k = \qty{0.41}{W/(m K)}$ và nước có $\qty{0.60}{W/(m K)}$, còn mỡ và protein trong thịt dẫn nhiệt kém hơn [@bergman2011]. Không khí dẫn nhiệt kém hơn nước 23 lần. Vì thế lớp vỏ đầy lỗ nhỏ, như vỏ ngoài của bánh mì, làm chậm nhiệt đi vào bên trong. Cũng vì lí do đó, cái thìa gỗ trong bát canh nóng vẫn mát, còn thìa thép thì không.

## Nhiệt dung của thức ăn

Nhiệt truyền vào thức ăn làm nó nóng lên. Để tăng nhiệt độ của khối lượng $m$ thêm $\Delta T$, khi không có chuyển pha, cần năng lượng
$$ Q = mc\,\Delta T , $$ {#eq:cok-heat}
trong đó $c$ là **nhiệt dung riêng** của thức ăn, tính bằng $\unit{J/(kg K)}$. Với chất rắn hay chất lỏng ở áp suất không khí, ta viết nó là $c_p$. Nước có giá trị lớn: $\qty{4184}{J/(kg K)}$ ở $\qty{20}{°C}$ [@lemmon2026]. Phần còn lại của thức ăn, gồm protein, chất béo, đường và tinh bột, có giá trị nhỏ hơn nhiều, gần $\qty{1700}{J/(kg K)}$, đây là giá trị mô hình. Khi đó thức ăn có tỉ lệ khối lượng nước $x_\mathrm{w}$ có nhiệt dung riêng vào khoảng
$$ c_p = x_\mathrm{w}\,c_{p,\mathrm{w}} + (1 - x_\mathrm{w})\,c_{p,\mathrm{d}} , $$ {#eq:cok-mix}
trong đó $c_{p,\mathrm{w}}$ là giá trị của nước và $c_{p,\mathrm{d}}$ là giá trị của phần khô. Quy tắc này cộng các phần theo khối lượng. Nó bỏ qua nhiệt cần để làm chảy mỡ hay làm biến đổi protein, và không đúng dưới $\qty{0}{°C}$, khi nước đông đá.

::: example ex:cok-egg-heat (Năng lượng để luộc một quả trứng)
Trứng sống chứa $\qty{76.15}{g}$ nước trong mỗi $\qty{100}{g}$ [@usda2019sr]. Hãy tìm nhiệt dung riêng của nó từ @eq:cok-mix, với $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$. Một quả trứng $\qty{60}{g}$ cần bao nhiêu năng lượng để nóng từ $\qty{4}{°C}$ lên $\qty{85}{°C}$? Một bếp ga $\qty{2.0}{kW}$ làm nóng nồi với hiệu suất khoảng 40 phần trăm, đây là giá trị mô hình. Bếp cần bao lâu để cung cấp năng lượng này?

*Ước lượng.* Ba phần tư là nước và một phần tư là phần khô cho khoảng $\qty{3.6}{kJ/(kg K)}$. Khi đó $0{,}06 \times 3600 \times 80 \approx \qty{17}{kJ}$, chỉ vài giây của bếp.

*Lời giải.* Theo @eq:cok-mix,
$$ c_p = 0.7615 \times \qty{4184}{J/(kg K)} + 0.2385 \times \qty{1700}{J/(kg K)} = \qty{3590}{J/(kg K)} . $$
Theo @eq:cok-heat,
$$ Q = \qty{0.060}{kg} \times \qty{3590}{J/(kg K)} \times \qty{81}{K} = \qty{17.4}{kJ} . $$
Nồi nhận $0{,}40 \times \qty{2000}{W} = \qty{800}{W}$, nên thời gian là $\qty{17400}{J}/\qty{800}{W} = \qty{22}{s}$.

*Kiểm tra.* $c_p$ nằm giữa giá trị của phần khô và của nước, gần nước hơn, đúng như phải thế. Quả trứng cần năng lượng của $\qty{22}{s}$ đun bếp, vậy mà phải mất nhiều phút mới chín. Nồi nước luộc đã chứa sẵn năng lượng này gấp nhiều lần.
:::

Tảng thịt quay cũng vậy. Một miếng thịt $\qty{1}{kg}$ chứa 70 phần trăm nước có $c_p = \qty{3440}{J/(kg K)}$ theo @eq:cok-mix. Làm nóng nó từ $\qty{5}{°C}$ lên $\qty{60}{°C}$ cần $\qty{189}{kJ}$, và một lò $\qty{2}{kW}$ cung cấp lượng này trong khoảng một phút rưỡi. Thế nhưng tảng thịt quay vẫn cần một giờ. Vậy thời gian nấu không do năng lượng quyết định, cũng không do công suất của bếp. Nó do tốc độ nhiệt đi từ bề mặt vào tâm quyết định. @sec:cok-diffusion tìm tốc độ đó.

::: check chk:cok-heat-flow
1. Một cái chảo đồng, $k = \qty{401}{W/(m K)}$, có đáy dày $\qty{2.0}{mm}$ và tải mật độ dòng nhiệt $\qty{5.0e4}{W/m^2}$. Hiệu nhiệt độ giữa hai mặt đáy bằng bao nhiêu?
2. Vì sao lớp vỏ đầy không khí làm chậm việc làm nóng phần ruột bánh mì?
3. Củ khoai tây chứa 79 phần trăm nước. Hãy dùng @eq:cok-mix với $c_{p,\mathrm{d}} = \qty{1700}{J/(kg K)}$ để tìm nhiệt dung riêng của nó.
:::
