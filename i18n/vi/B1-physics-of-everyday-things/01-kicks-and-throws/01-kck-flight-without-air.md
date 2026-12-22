---
title: Bay khi không có không khí
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/01-kck-flight-without-air.md
source_hash: "85b3f0fd"
translator: agent
reviewed_by: ""
---

M1 đã cho mô hình đầu tiên của một quả bóng được ném. Trong mục này chúng ta nhắc lại mô hình đó, và tìm một phép thử cho biết khi nào mô hình đủ tốt. Phép thử so sánh lực đẩy của không khí với trọng lượng của quả bóng.

## Đường parabol

Trong mô hình của @mod:projectile, một quả bóng chuyển động chỉ dưới tác dụng của trọng lực, với gia tốc không đổi $\vec g$ hướng xuống. Tốc độ theo phương ngang của nó không đổi, và đường đi của nó là một parabol trong mặt phẳng thẳng đứng chứa vận tốc ban đầu. Một quả bóng rời mặt đất phẳng với tốc độ $v_0$ và góc $\theta$ so với phương ngang rơi xuống ở khoảng cách
$$ R_0 = \frac{v_0^2 \sin 2\theta}{g} $$ {#eq:kck-range-vacuum}
tính từ điểm xuất phát (@der:projectile-range). Tầm xa lớn nhất ở $\theta = \qty{45}{°}$, khi đó nó bằng $v_0^2/g$. Mô hình đúng cho một quả bóng rời mặt đất và rơi xuống ở cùng một độ cao, trong một trường trọng lực đều, không có không khí.

Không có quả bóng thật nào bay trong chân không. Câu hỏi là không khí thay đổi kết quả bao nhiêu. Với một quả tạ ở tốc độ của một cú ném, thay đổi đó nhỏ. Với một quả bóng bàn, nó lớn. Bây giờ chúng ta tìm một con số phân biệt hai trường hợp đó.

## Lực cản so với trọng lượng

Không khí đẩy lên một quả bóng ngược chiều vận tốc của nó. Ở các tốc độ của thể thao, lực đẩy đó là lực cản bậc hai của @mod:drag,
$$ F_\mathrm{D} = \tfrac12 \rho C_\mathrm{D} A v^2 , $$
trong đó $\rho$ là khối lượng riêng của không khí, $A = \pi d^2/4$ là diện tích của quả bóng nhìn từ phía trước, $d$ là đường kính của nó và $C_\mathrm{D}$ là hệ số cản của nó. Chúng ta lấy $\rho = \qty{1.2}{kg/m^3}$, khối lượng riêng của không khí gần $\qty{20}{°C}$ ở mực nước biển.

Lực cản bằng trọng lượng $mg$ ở tốc độ giới hạn $v_t$ của quả bóng, @eq:terminal-speed. Vì $mg = \tfrac12 \rho C_\mathrm{D} A v_t^2$, tỉ số của lực cản với trọng lượng ở một tốc độ $v$ bất kì là
$$ \frac{F_\mathrm{D}}{mg} = \left(\frac{v}{v_t}\right)^2 . $$ {#eq:kck-drag-weight}
Đây là con số mà chúng ta cần. M1 đã dùng nó trong @est:when-air-matters. Khi nó nhỏ, không khí chỉ thay đổi chuyển động một chút. Khi nó gần 1 hoặc lớn hơn, lực cản lớn bằng trọng lượng, và parabol không còn đúng.

::: example ex:kck-drag-weight (Khi lực cản bằng trọng lượng)
Một quả bóng đá có khối lượng $m = \qty{0.43}{kg}$ và đường kính $d = \qty{0.22}{m}$, gần giữa các giới hạn của luật [@ifab2026]. Một quả bóng bàn có $m = \qty{2.7}{g}$ và $d = \qty{40}{mm}$ [@ittf2022]. Ở tốc độ nào lực cản lên mỗi quả bóng bằng trọng lượng của nó?

Diện tích của quả bóng đá là $A = \pi (\qty{0.22}{m})^2/4 = \qty{0.0380}{m^2}$. Với một quả bóng đá được sút có xoáy, chúng ta lấy $C_\mathrm{D} = 0{,}25$, giá trị của @sec:kck-drag. Khi đó
$$ v_t = \sqrt{\frac{2mg}{\rho C_\mathrm{D} A}} = \sqrt{\frac{2 \times \qty{0.43}{kg} \times \const{g}}{\qty{1.2}{kg/m^3} \times 0.25 \times \qty{0.0380}{m^2}}} = \qty{27.2}{m/s} . $$
Với quả bóng bàn, $A = \qty{1.257e-3}{m^2}$ và $C_\mathrm{D} = 0{,}5$, giá trị cho một quả bóng nhẵn của M1. Khi đó $v_t = \qty{8.38}{m/s}$.

Một cú sút ở $\qty{25}{m/s}$ gần với tốc độ giới hạn của quả bóng đá: lúc bắt đầu, lực cản bằng $(25/27{,}2)^2 = 0{,}84$ lần trọng lượng. Một quả bóng bàn được đánh ở khoảng $\qty{10}{m/s}$ trong một loạt đánh chậm, lớn hơn tốc độ giới hạn của nó, nên lực cản đã bằng $1{,}42$ lần trọng lượng của nó.
:::

Bảng cho tỉ số đó với bốn quả bóng ở các tốc độ của môn chơi của chúng, trong không khí có khối lượng riêng $\qty{1.2}{kg/m^3}$. Các hệ số cản là các giá trị mô hình: $0{,}5$ cho một quả bóng nhẵn, như trong M1, và $0{,}25$ cho một quả bóng đá được sút, lấy từ @sec:kck-drag. Quả tạ và quả bóng bãi biển có các giá trị điển hình; hãy cân và đo quả bóng của bạn. Cột cuối là phần của tầm xa $R_0$ của @eq:kck-range-vacuum mà lực cản lấy đi, khi phóng ở $\qty{45}{°}$ từ mặt đất phẳng, được tính theo từng bước như trong M1.

| Bóng | $m$ (kg) | $d$ (m) | $C_\mathrm{D}$ | $v$ (m/s) | $v_t$ (m/s) | $(v/v_t)^2$ | Tầm xa mất ở 45° |
| --- | --- | --- | --- | --- | --- | --- | --- |
| quả tạ (nam) | 7,26 | 0,12 | 0,5 | 13 | 145 | 0,0081 | 0,6 % |
| bóng đá | 0,43 | 0,22 | 0,25 | 25 | 27,2 | 0,84 | 37 % |
| bóng bàn | 0,0027 | 0,040 | 0,5 | 10 | 8,38 | 1,42 | 49 % |
| bóng bãi biển | 0,10 | 0,40 | 0,5 | 8 | 5,10 | 2,46 | 61 % |


Tỉ số trải trên hơn hai bậc của mười. Quả tạ nặng và nhỏ, và không khí gần như không tác động lên nó. Quả bóng bãi biển nhẹ và lớn, và không khí làm nó dừng lại trong vài mét. @fig:kck-four-balls vẽ hai lực lên mỗi quả bóng.

::: figure fig:kck-four-balls {fig=b1-01-four-balls width=1}
Trọng lượng (hướng xuống) và lực cản (hướng về sau, ngược chiều chuyển động sang phải) lên bốn quả bóng của bảng ở các tốc độ của môn chơi của chúng. Trong mỗi hình, mũi tên trọng lượng có cùng độ dài, và mũi tên lực cản dài bằng $(v/v_t)^2$ lần. Các quả bóng không theo tỉ lệ.
:::

## Khi nào không khí là nhỏ?

Tỉ số của @eq:kck-drag-weight là độ lớn của lực cản lúc bắt đầu. Quả bóng chậm lại khi bay, nên lực cản giảm, nhưng trên đường rơi xuống quả bóng lại tăng tốc. Để biến tỉ số đó thành một thay đổi của tầm xa, chúng ta tính các đường đi theo từng bước, như trong @sec:quadratic-drag của M1, với nhiều giá trị của tỉ số. @fig:kck-loss cho thấy kết quả.

::: figure fig:kck-loss {fig=b1-01-loss width=0.9}
Phần của tầm xa mà lực cản lấy đi, theo tỉ số $(v_0/v_t)^2$ lúc phóng, khi phóng ở $\qty{30}{°}$, $\qty{45}{°}$ và $\qty{60}{°}$ từ mặt đất phẳng với lực cản bậc hai. Trục ngang theo thang logarit. Đường nét đứt đánh dấu mức mất 10 phần trăm. Các chấm là bốn quả bóng của bảng ở $\qty{45}{°}$.
:::

::: estimate est:kck-air-small (Phép thử 10 phần trăm)
Với một quả bóng được phóng từ mặt đất phẳng ở một góc từ $\qty{30}{°}$ đến $\qty{60}{°}$, với lực cản bậc hai, một $C_\mathrm{D}$ không đổi, không xoáy và không có gió, các bước tính cho các kết quả sau.

- Khi tỉ số nhỏ, phần tầm xa bị mất gần bằng $k\,(v_0/v_t)^2$, với $k = 0{,}61$ ở $\qty{30}{°}$, $0{,}78$ ở $\qty{45}{°}$ và $0{,}83$ ở $\qty{60}{°}$.
- Mức mất đạt 10 phần trăm ở $(v_0/v_t)^2 = 0{,}19$ ở $\qty{30}{°}$, $0{,}145$ ở $\qty{45}{°}$ và $0{,}136$ ở $\qty{60}{°}$.

Vậy mô hình không có không khí cho tầm xa sai không quá 10 phần trăm khi $(v_0/v_t)^2$ nhỏ hơn khoảng $0{,}13$ ở các góc này. Với quả tạ, tỉ số là $0{,}008$, và mô hình không có không khí đúng tới hơn 1 phần trăm. Với ba quả bóng còn lại của bảng thì không.
:::

Phép thử có các điều kiện. Một quả bóng được thả ra ở trên mặt đất, như quả tạ, bay lâu hơn và xa hơn, và góc tốt nhất của nó nhỏ hơn $\qty{45}{°}$ ngay cả khi không có không khí. Xoáy thêm vào một lực mà phép thử bỏ qua. Và hệ số cản của một quả bóng có thể thay đổi khi bay, như @sec:kck-drag cho thấy.

Với một quả bóng đá, không khí có ảnh hưởng. @fig:kck-range cho thấy tầm xa của một cú sút ở $\qty{25}{m/s}$ theo góc, có và không có lực cản. Với $C_\mathrm{D} = 0{,}25$, cú sút xa nhất đi được $\qty{40.1}{m}$ ở $\qty{41.5}{°}$, so với $\qty{63.7}{m}$ ở $\qty{45}{°}$ trong chân không. Với $C_\mathrm{D} = 0{,}5$, giá trị cho một quả bóng nhẵn, nó đi được $\qty{30.5}{m}$ ở $\qty{39.5}{°}$. Không khí lấy đi hơn một phần ba tầm xa, và nó làm góc tốt nhất nhỏ đi, như trong @sec:best-angle của M1.

::: figure fig:kck-range {fig=b1-01-range width=0.9 interactive=kck-range}
Tầm xa của một quả bóng đá được sút từ mặt đất ở $\qty{25}{m/s}$, theo góc phóng. Đường cong nét đứt không có không khí. Các đường cong nét liền có lực cản bậc hai với $C_\mathrm{D} = 0{,}25$ và $C_\mathrm{D} = 0{,}5$. Một chấm đánh dấu góc tốt nhất của mỗi đường cong. Trong hình động, các thanh trượt đặt tốc độ và góc, và hai đường đi được vẽ cùng với tầm xa của chúng.
:::

::: check chk:kck-flight
1. Một quả bóng golf có $v_t = \qty{32.4}{m/s}$ (M1). Mô hình không có không khí có đúng tới 10 phần trăm cho một cú đánh ngắn ở $\qty{10}{m/s}$ và $\qty{45}{°}$ không? Cho một cú phát bóng ở $\qty{70}{m/s}$ thì sao?
2. Hai quả bóng có cùng kích thước và cùng $C_\mathrm{D}$. Một quả có khối lượng gấp bốn lần quả kia. Tốc độ giới hạn của chúng so với nhau thế nào?
3. Vì sao lực cản ở đỉnh đường đi nhỏ hơn lúc phóng?
:::
