---
title: Thông lượng qua một mặt
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/04-lsi-flux.md
source_hash: "c5c5fa4a"
translator: agent
reviewed_by: ""
---

Hãy giữ một tấm lưới trong dòng sông. Lượng nước qua lưới mỗi giây phụ thuộc vào tốc độ dòng chảy, vào kích thước tấm lưới và vào cách bạn cầm nó. Nếu bạn xoay lưới cho cạnh hướng vào dòng chảy, không có nước đi qua. Mưa rơi xuống mái nhà và ánh nắng chiếu lên tấm pin mặt trời cũng theo quy luật đó. Để đếm những gì đi qua một mặt, chúng ta cộng một trường trên cả mặt, thay cho cộng dọc theo một đường đi. Ở đây chúng ta bắt đầu với các mặt phẳng.

## Nước qua một khung

Nước chảy với vận tốc đều $\mathbf{v}$ qua một khung phẳng có diện tích $A$. Nếu khung quay mặt về phía dòng chảy, nước đi qua khung trong thời gian $\Delta t$ chiếm một hình hộp có tiết diện $A$ và chiều dài $v\,\Delta t$, như trong @fig:lsi-frame a. Thể tích đi qua mỗi giây là $vA$. Bây giờ hãy xoay khung cho đến khi pháp tuyến hợp với dòng chảy một góc $\theta$. Hình hộp nghiêng đi, như trong @fig:lsi-frame b. Chiều dài dọc theo dòng chảy vẫn là $v\,\Delta t$, nhưng tiết diện vuông góc với dòng chảy là $A\cos\theta$. Thể tích mỗi giây là
$$ \Phi = vA\cos\theta . $$ {#eq:lsi-flux-tilt}

::: figure fig:lsi-frame {fig=f3-07-frame width=1}
Nước qua một khung. (a) Khung quay mặt về phía dòng chảy, với pháp tuyến $\hat{\mathbf{n}}$ dọc theo $\mathbf{v}$. Nước đi qua khung trong thời gian $\Delta t$ chiếm hình hộp có chiều dài $v\,\Delta t$ ở phía sau khung. (b) Khung xoay một góc $\theta$: hình hộp nghiêng, và thể tích bằng $\cos\theta$ lần thể tích trong (a).
:::

Hãy tưởng tượng bạn nhìn khung dọc theo dòng chảy. Khi khung quay mặt về phía bạn, bạn thấy cả bề rộng của khung. Khi khung xoay đi, bạn thấy nó hẹp dần, và $\cos\theta$ là tỉ số giữa bề rộng nhìn thấy và bề rộng thật. Ở $\theta = 90^\circ$, bạn chỉ thấy một cạnh, và không có nước đi qua. @fig:lsi-tilted-frame cho thấy khung ở ba góc, và thông lượng theo góc.

::: figure fig:lsi-tilted-frame {fig=f3-07-tilted-frame width=1 interactive=tilted-frame}
Một khung ở ba góc trong một dòng chảy đều, nhìn từ trên xuống. Các đường dòng chạm vào hai mép của khung cho thấy bề rộng $a\cos\theta$ tính theo phương vuông góc với dòng chảy. (a) $\theta = 0$, cả bề rộng; (b) $\theta = 50^\circ$, $0{,}643$ bề rộng; (c) $\theta = 80^\circ$, $0{,}174$ bề rộng. (d) Tỉ số giữa thông lượng và giá trị khi khung quay mặt về phía dòng chảy, $\cos\theta$, theo $\theta$. Ba chấm ứng với ba khung.
:::

Diện tích và hướng của khung có thể gộp vào một vectơ. Gọi $\hat{\mathbf{n}}$ là pháp tuyến đơn vị của khung, và đặt $\mathbf{A} = A\,\hat{\mathbf{n}}$, vectơ diện tích. Khi đó $vA\cos\theta = \mathbf{v} \cdot \mathbf{A}$, và @eq:lsi-flux-tilt trở thành $\Phi = \mathbf{v} \cdot \mathbf{A}$.

::: example ex:lsi-water-frame (Một tấm lưới trong một con suối)
Một con suối chảy với tốc độ \qty{0.40}{m/s} qua một tấm lưới hình chữ nhật \qty{0.50}{m} nhân \qty{0.30}{m}. Tìm thể tích nước mỗi giây qua tấm lưới khi nó quay mặt về phía dòng chảy, và khi pháp tuyến của nó hợp với dòng chảy các góc $30^\circ$ và $60^\circ$.

*Ước lượng.* Diện tích vào khoảng \qty{0.15}{m^2}, và dòng chảy đi được khoảng nửa mét mỗi giây, nên khi quay mặt về phía dòng chảy có gần $\qty{0.06}{m^3/s}$ đi qua.

*Quay mặt về phía dòng chảy.* $A = \qty{0.15}{m^2}$, nên $\Phi = vA = (\qty{0.40}{m/s})(\qty{0.15}{m^2}) = \qty{0.060}{m^3/s}$, tức là \qty{60}{L} mỗi giây.

*Khi xoay.* Theo @eq:lsi-flux-tilt, $\Phi = \qty{0.060}{m^3/s} \times \cos 30^\circ = \qty{0.0520}{m^3/s}$, và $\Phi = \qty{0.060}{m^3/s} \times \cos 60^\circ = \qty{0.030}{m^3/s}$.

*Kiểm tra.* Ở $60^\circ$, bề rộng của lưới vuông góc với dòng chảy còn một nửa, và lượng nước đi qua cũng còn một nửa.
:::

## Dấu và pháp tuyến

Một mặt phẳng có hai pháp tuyến đơn vị, $\hat{\mathbf{n}}$ và $-\hat{\mathbf{n}}$. Dấu của thông lượng tùy vào pháp tuyến mà bạn chọn: cùng một dòng nước cho thông lượng dương với pháp tuyến này và âm với pháp tuyến kia. Với một mặt hở, như tấm lưới, hãy nói rõ bạn đã chọn pháp tuyến nào. Với một mặt kín, như mặt của một quả bóng hay một cái hộp, quy ước là lấy pháp tuyến hướng ra ngoài. Khi đó thông lượng dương ở nơi trường đi ra và âm ở nơi trường đi vào. @fig:lsi-normal cho thấy cả hai trường hợp.

::: figure fig:lsi-normal {fig=f3-07-normal width=1}
Pháp tuyến và dấu của thông lượng. (a) Một mặt phẳng, nhìn ngang theo cạnh, trong một trường đều $\mathbf{F}$. Với pháp tuyến $\hat{\mathbf{n}}_1$, thông lượng dương. Với $\hat{\mathbf{n}}_2 = -\hat{\mathbf{n}}_1$, thông lượng âm, với cùng độ lớn. (b) Mặt cắt của một mặt kín, với pháp tuyến hướng ra ngoài tại tám điểm: trường đi vào ở phần bên trái, nơi $\mathbf{F} \cdot \hat{\mathbf{n}} < 0$, và đi ra ở phần bên phải.
:::

## Một trường bất kì qua một mặt bất kì

Một tấm lưới thật thì phồng lên, và một con sông thật chảy nhanh hơn ở giữa dòng. Vì vậy hãy chia mặt $S$ thành các mảnh nhỏ, như bạn đã chia đường đi thành các bước. Một mảnh nhỏ gần như phẳng, với diện tích $\mathrm{d}A$ và pháp tuyến đơn vị $\hat{\mathbf{n}}$, và trường $\mathbf{F}$ trên mảnh gần như đều. Vectơ diện tích của mảnh là
$$ \mathrm{d}\mathbf{A} = \hat{\mathbf{n}}\,\mathrm{d}A , $$ {#eq:lsi-vector-area}
và thông lượng qua mảnh là $\mathbf{F} \cdot \mathrm{d}\mathbf{A}$. Tổng trên các mảnh tiến tới tích phân mặt
$$ \Phi = \int_S \mathbf{F} \cdot \mathrm{d}\mathbf{A} = \int_S \mathbf{F} \cdot \hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:lsi-flux}
Đây là **thông lượng của trường** qua mặt. Chỉ thành phần của trường dọc theo pháp tuyến được tính, vì một trường chạy dọc theo mặt thì không đi qua mặt đó. Với vận tốc của một chất lưu, $\Phi$ là thể tích mỗi giây, tính bằng $\mathrm{m^3/s}$. Với các trường khác, tên gọi vẫn giữ nguyên, dù không có gì chảy: thông lượng của một điện trường có đơn vị $\mathrm{N\,m^2/C}$.

::: example ex:lsi-tilted-field (Một hình vuông nghiêng trong một trường)
Một điện trường đều \qty{150}{N/C} hướng thẳng xuống. Một hình vuông cạnh \qty{2.0}{m} nghiêng một góc $30^\circ$ so với phương ngang. Tìm thông lượng qua nó, với pháp tuyến hướng lên.

*Ước lượng.* Diện tích là \qty{4}{m^2}, nên nếu mặt vuông góc với trường, thông lượng có độ lớn \qty{600}{N m^2/C}. Khi mặt nghiêng, độ lớn này giảm đi một chút. Thông lượng âm, vì trường hướng xuống còn pháp tuyến hướng lên.

*Góc.* Pháp tuyến nghiêng một góc $30^\circ$ so với phương thẳng đứng, nên nó hợp với trường một góc $180^\circ - 30^\circ = 150^\circ$.

*Thông lượng.* Theo @eq:lsi-flux với một trường đều,
$$ \Phi = EA\cos 150^\circ = (\qty{150}{N/C})(\qty{4.0}{m^2})(-0{,}866) = \qty{-519.6}{N m^2/C} . $$

*Kiểm tra.* Bóng của hình vuông trên mặt đất, theo phương của trường, có diện tích $\qty{4.0}{m^2} \times \cos 30^\circ = \qty{3.464}{m^2}$, và $\qty{150}{N/C} \times \qty{3.464}{m^2} = \qty{519.6}{N m^2/C}$.
:::

## Nước sông qua một mặt cắt ngang

Một con sông mang bao nhiêu nước? Tốc độ của dòng sông không giống nhau ở mọi nơi. Nước chảy chậm ở gần bờ và gần đáy, và nhanh nhất ở gần giữa mặt nước. Vì vậy hãy chia mặt cắt ngang thành các mảnh, lấy tốc độ ở giữa mỗi mảnh, rồi cộng các tích $v\,\Delta A$, như trong @fig:lsi-river. Các nhà thủy văn đo lưu lượng sông theo cách này: một lưu tốc kế gắn trên cây sào đo tốc độ tại các điểm của một lưới trên mặt cắt.

::: figure fig:lsi-river {fig=f3-07-river width=1}
Mô hình một con sông rộng \qty{10}{m} và sâu \qty{2.0}{m}, nhìn dọc theo dòng chảy. Các dải xám cho biết tốc độ của nước qua mặt cắt, cách nhau \qty{0.25}{m/s} (dải đậm hơn là nhanh hơn): bằng không ở bờ và đáy, và bằng \qty{1.5}{m/s} ở giữa mặt nước. Lưới chia mặt cắt thành 40 mảnh \qty{1.0}{m} nhân \qty{0.5}{m}.
:::

::: example ex:lsi-river (Đo lưu lượng một con sông)
Trong mô hình của @fig:lsi-river, tốc độ là $v = v_0\,(1 - 4y^2/w^2)\sqrt{z/d}$, với $v_0 = \qty{1.5}{m/s}$, bề rộng $w = \qty{10}{m}$, độ sâu $d = \qty{2.0}{m}$, $y$ đo ngang từ giữa và $z$ đo lên từ đáy. Tìm thể tích mỗi giây, từ 40 mảnh và từ tích phân.

*Ước lượng.* Tốc độ trung bình vào khoảng một nửa $v_0$, và diện tích là \qty{20}{m^2}, nên gần $\qty{15}{m^3/s}$.

*Các mảnh.* Mặt cắt phẳng và dòng chảy vuông góc với nó, nên $\mathbf{v} \cdot \mathrm{d}\mathbf{A} = v\,\mathrm{d}A$. Tổng của $v\,\Delta A$ ở giữa 40 mảnh là \qty{13.53}{m^3/s}.

*Tích phân.* Tốc độ là tích của một hàm của $y$ và một hàm của $z$, nên tích phân tách thành tích của hai tích phân, như trong Chương 4:
$$ \Phi = v_0 \int_{-w/2}^{w/2} \Bigl(1 - \frac{4y^2}{w^2}\Bigr)\mathrm{d}y \int_0^d \sqrt{\frac{z}{d}}\,\mathrm{d}z = v_0 \times \frac{2w}{3} \times \frac{2d}{3} = \frac{4}{9}\,v_0 w d = \qty{13.33}{m^3/s} . $$

*Kiểm tra.* Tốc độ trung bình là $\Phi/(wd) = \qty{0.667}{m/s}$, gần một nửa $v_0$. Tổng trên các mảnh lớn hơn giá trị đúng 1,5 phần trăm, chủ yếu vì căn bậc hai tăng nhanh ở gần đáy.
:::

::: check chk:lsi-flux
1. Gió với tốc độ \qty{8.0}{m/s} thổi qua một cửa sổ \qty{1.2}{m^2}, hợp một góc $40^\circ$ với pháp tuyến của cửa sổ. Tìm thể tích không khí mỗi giây qua cửa sổ.
2. Một trường đều $\mathbf{E} = (\qty{200}{N/C})\,\hat{\mathbf{z}}$ đi qua một mặt phẳng \qty{0.50}{m^2} nằm trong mặt phẳng $xz$. Tìm thông lượng.
3. Bạn đổi pháp tuyến của một mặt từ $\hat{\mathbf{n}}$ sang $-\hat{\mathbf{n}}$. Thông lượng thay đổi thế nào?
:::
