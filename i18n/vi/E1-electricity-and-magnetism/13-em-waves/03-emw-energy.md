---
title: Năng lượng và vectơ Poynting
source: content/E1-electricity-and-magnetism/13-em-waves/03-emw-energy.md
source_hash: "7439dbf2"
translator: agent:e1ch13
reviewed_by: ""
---

Hãy đưa bàn tay ra nắng, và tay bạn ấm lên. Năng lượng làm ấm nó đã đi qua khoảng chân không giữa Mặt Trời và Trái Đất, không có vật chất nào chuyên chở. Vậy chính các trường của sóng phải mang năng lượng đó. Mục này tìm xem năng lượng của một sóng nằm ở đâu, chảy nhanh đến đâu và theo hướng nào. Câu trả lời là một vectơ dựng từ $\mathbf{E}$ và $\mathbf{B}$, vectơ Poynting. Vectơ ấy còn cho biết năng lượng đi vào một dây dẫn có dòng điện bằng đường nào, và câu trả lời thật bất ngờ.

## Năng lượng trong các trường

Chương 4 đã tìm ra năng lượng trên một đơn vị thể tích của điện trường, @eq:pot-energy-density, và Chương 11 tìm ra năng lượng trên một đơn vị thể tích của từ trường, $B^2/(2\mu_0)$. Ở nơi có cả hai trường, năng lượng trên một đơn vị thể tích là tổng,
$$ u = \frac{\varepsilon_0 E^2}{2} + \frac{B^2}{2\mu_0} . $$ {#eq:emw-energy-density}
Trong một sóng trong chân không, $B = E/c$ và $c^2 = 1/(\mu_0\varepsilon_0)$, nên
$$ \frac{B^2}{2\mu_0} = \frac{E^2}{2\mu_0 c^2} = \frac{\varepsilon_0 E^2}{2} . $$
Hai phần bằng nhau tại mọi điểm và mọi thời điểm. Năng lượng của sóng được chia đều giữa $\mathbf{E}$ và $\mathbf{B}$, và tổng là $u = \varepsilon_0 E^2$. Với sóng sin @eq:emw-sine, $u = \varepsilon_0 E_0^2\cos^2(kz - \omega t)$: năng lượng dồn lại ở nơi các trường lớn, và các cụm năng lượng chuyển động cùng sóng (@fig:emw-energy-along).

::: figure fig:emw-energy-along {fig=e1-13-energy-along width=1}
(a) Trường $E_x$ của một sóng sin dọc theo $z$ tại một thời điểm. (b) Năng lượng trên một đơn vị thể tích của phần điện và của phần từ: hai đường trùng nhau. (c) Tổng năng lượng trên một đơn vị thể tích và giá trị trung bình của nó trên một bước sóng (nét đứt). Hãy nhìn xem năng lượng bằng không ở đâu.
:::

## Dòng năng lượng

Sóng mang bao nhiêu năng lượng qua một diện tích trong một giây? Lấy một sóng phẳng truyền theo $z$ và một diện tích nhỏ $A$ vuông góc với $z$ (@fig:emw-poynting-flux). Trong thời gian $\mathrm{d}t$, sóng đi được $c\,\mathrm{d}t$, nên năng lượng trong một hộp có diện tích $A$ và chiều dài $c\,\mathrm{d}t$ đi qua diện tích đó. Năng lượng này là $u\,A\,c\,\mathrm{d}t$, nên công suất trên một đơn vị diện tích là $cu = c\varepsilon_0 E^2$. **Cường độ sóng** $I$ là giá trị trung bình theo thời gian của công suất trên một đơn vị diện tích mà sóng mang qua một diện tích vuông góc với hướng truyền của nó.

::: figure fig:emw-poynting-flux {fig=e1-13-poynting-flux width=0.9}
Năng lượng đi qua diện tích $A$ trong thời gian $\mathrm{d}t$ là năng lượng trong hộp dài $c\,\mathrm{d}t$ phía sau nó. Phần tô đậm: năng lượng trên một đơn vị thể tích của sóng, dồn lại ở nơi các trường lớn.
:::

::: derivation der:emw-intensity (Cường độ của một sóng phẳng)
Với sóng sin @eq:emw-sine, công suất trên một đơn vị diện tích tại một điểm là $c\varepsilon_0 E_0^2\cos^2(kz - \omega t)$. Trong một chu kì, giá trị trung bình của $\cos^2$ là $\tfrac{1}{2}$, vì $\cos^2\phi = \tfrac{1}{2}(1 + \cos 2\phi)$ và giá trị trung bình của $\cos 2\phi$ bằng không. Vậy
$$ I = \frac{1}{2}c\,\varepsilon_0 E_0^2 = \frac{E_0 B_0}{2\mu_0} . $$ {#eq:emw-intensity}
Dạng thứ hai dùng $B_0 = E_0/c$ và $c\varepsilon_0 = 1/(\mu_0 c)$.
:::

Cường độ tăng theo bình phương của biên độ. Đây là điều mà định luật Malus @eq:emw-malus đã dùng. Trường *căn quân phương* $E_\mathrm{rms} = E_0/\sqrt{2}$ cho $I = c\varepsilon_0E_\mathrm{rms}^2$, giống như điện áp hiệu dụng cho công suất của một mạch điện xoay chiều (Chương 11).

::: example ex:emw-sunlight (Các trường của ánh nắng)
Phía trên khí quyển, [ánh nắng]{.idx sub="cường độ của"} ở khoảng cách của Trái Đất có cường độ $I = \qty{1361}{W/m^2}$ [@kopp2011]. Tìm biên độ của $\mathbf{E}$ và $\mathbf{B}$, nếu ta coi nó là một sóng phẳng.

Từ @eq:emw-intensity,
$$ E_0 = \sqrt{\frac{2I}{c\,\varepsilon_0}} = \sqrt{\frac{2 \times \qty{1361}{W/m^2}}{\const{c}\times\const{epsilon_0}}} = \qty{1.013e3}{V/m} , $$
và $B_0 = E_0/c = \qty{1.013e3}{V/m}/\const{c} = \qty{3.38}{\mu T}$. Điện trường gấp khoảng mười lần điện trường lúc trời quang gần mặt đất, khoảng \qty{100}{V/m}. Từ trường bằng một phần mười lăm từ trường của Trái Đất. Không trường nào trông lớn. Nhưng năng lượng chảy với tốc độ ánh sáng, và mỗi mét vuông nhận \qty{1.36}{kJ} trong mỗi giây.

Ánh nắng không phải là một sóng phẳng có một tần số: nó không phân cực và có nhiều bước sóng. Kết quả trên là trường hiệu dụng của hỗn hợp, nhân với $\sqrt{2}$.
:::

## Vectơ Poynting

Trong một sóng phẳng, năng lượng chảy theo $\hat{\mathbf{k}}$, là hướng của $\mathbf{E}\times\mathbf{B}$, và độ lớn của dòng là $c\varepsilon_0E^2 = EB/\mu_0$. Cả hai điều này gói gọn trong một vectơ.

::: definition def:emw-poynting (Vectơ Poynting)
**Vectơ Poynting** là
$$ \mathbf{S} = \frac{1}{\mu_0}\,\mathbf{E}\times\mathbf{B} . $$ {#eq:emw-poynting}
Đơn vị của nó là $\mathrm{W/m^2}$. Nó hướng theo hướng mà năng lượng chảy, và độ lớn của nó là công suất trên một đơn vị diện tích qua một mặt vuông góc với nó. Cường độ của một sóng là giá trị trung bình theo thời gian của $|\mathbf{S}|$.
:::

[John Henry Poynting]{.idx key="Poynting, John Henry"} tìm ra vectơ này năm 1884 [@poynting1884]. Ông chỉ ra rằng nó đúng cho mọi trường, không chỉ cho sóng, theo nghĩa của định lí dưới đây. Định lí này là định luật bảo toàn năng lượng cho các trường, có cùng dạng với định luật bảo toàn điện tích của @sec:mxw-conservation (@eq:mxw-continuity): một mật độ, một dòng và một nguồn.

::: derivation der:emw-poynting-theorem (Định lí Poynting)
Khi năng lượng của các trường trong một miền giảm, nó phải đi đâu đó: ra ngoài qua mặt bao, hoặc vào các điện tích bên trong. Để thấy cả hai đường này trong các phương trình, hãy lấy các phương trình Maxwell với một mật độ dòng điện $\mathbf{J}$: định luật Faraday $\partial\mathbf{B}/\partial t = -\nabla\times\mathbf{E}$, và định luật Ampère-Maxwell $\nabla\times\mathbf{B} = \mu_0\mathbf{J} + \mu_0\varepsilon_0\,\partial\mathbf{E}/\partial t$ của @eq:mxw-diff-ampere. Đạo hàm theo thời gian của @eq:emw-energy-density là
$$ \frac{\partial u}{\partial t} = \varepsilon_0\,\mathbf{E}\cdot\frac{\partial\mathbf{E}}{\partial t} + \frac{1}{\mu_0}\,\mathbf{B}\cdot\frac{\partial\mathbf{B}}{\partial t} = \frac{1}{\mu_0}\,\mathbf{E}\cdot(\nabla\times\mathbf{B}) - \mathbf{J}\cdot\mathbf{E} - \frac{1}{\mu_0}\,\mathbf{B}\cdot(\nabla\times\mathbf{E}) . $$
Với mọi cặp trường trơn, $\nabla\cdot(\mathbf{E}\times\mathbf{B}) = \mathbf{B}\cdot(\nabla\times\mathbf{E}) - \mathbf{E}\cdot(\nabla\times\mathbf{B})$ (math3:N2, Chương 15). Vậy
$$ \frac{\partial u}{\partial t} + \nabla\cdot\mathbf{S} = -\mathbf{J}\cdot\mathbf{E} . $$ {#eq:emw-poynting-theorem}
Lấy tích phân trên một miền $V$ có mặt kín $\partial V$, và dùng định lí divergence (@sec:gau-divergence):
$$ -\frac{\mathrm{d}}{\mathrm{d}t}\int_V u\,\mathrm{d}V = \oint_{\partial V}\mathbf{S}\cdot\mathrm{d}\mathbf{A} + \int_V \mathbf{J}\cdot\mathbf{E}\,\mathrm{d}V . $$ {#eq:emw-poynting-integral}
:::

Hãy đọc @eq:emw-poynting-integral từ trái sang phải (@fig:emw-poynting-box). Năng lượng của các trường trong miền giảm với tốc độ bằng tốc độ năng lượng chảy ra qua mặt, cộng với tốc độ mà các trường thực hiện công lên các điện tích bên trong. Số hạng cuối là công suất mà trường truyền cho các dòng điện: trong một điện trở nó thành nhiệt, trong một động cơ nó thành công. Nếu nó âm, như trong một pin hay một máy phát điện, các điện tích truyền năng lượng cho các trường.

::: figure fig:emw-poynting-box {fig=e1-13-poynting-box width=0.9}
Định lí Poynting cho một miền $V$. Năng lượng $\int u\,\mathrm{d}V$ của các trường bên trong có thể thay đổi theo hai cách: do dòng $\mathbf{S}$ qua mặt, và do công $\mathbf{J}\cdot\mathbf{E}$ mà trường thực hiện lên các điện tích bên trong.
:::

## Dây dẫn được cấp năng lượng từ bên ngoài

Sợi dây trong lò nướng bánh mì đỏ rực khi có dòng điện chạy qua. Năng lượng làm nóng dây đi vào dây bằng đường nào? Câu trả lời tự nhiên, "dọc theo dây, cùng với dòng điện", là sai. Để biết vì sao, hãy áp dụng định lí cho một điện trở: một dây thẳng dài $L$, bán kính $a$, với điện áp $V$ giữa hai đầu và dòng điện $I$ chạy trong nó (@fig:emw-poynting-wire).

::: derivation der:emw-poynting-wire (Năng lượng chảy vào một điện trở)
Điện trường bên trong dây làm dòng điện chạy, và nó đều: $E = V/L$ dọc theo dây. Sát mặt dây, điện trường bên ngoài có cùng phần dọc theo dây. Phần đó của $\mathbf{E}$ như nhau ở hai phía của một mặt, vì lưu số quanh một vòng mỏng cắt ngang mặt bằng không. Từ trường tại mặt dây bao quanh dây và có độ lớn $B = \mu_0 I/(2\pi a)$, theo định luật Ampère (@law:bsv-ampere). $\mathbf{E}$ hướng theo dòng điện và $\mathbf{B}$ bao quanh nó theo quy tắc bàn tay phải, nên $\mathbf{E}\times\mathbf{B}$ hướng vào trong dây, về phía trục của nó. Độ lớn của vectơ Poynting tại mặt dây là
$$ S = \frac{1}{\mu_0}\,\frac{V}{L}\,\frac{\mu_0 I}{2\pi a} = \frac{VI}{2\pi a L} . $$
Mặt bên của dây có diện tích $2\pi aL$, nên công suất chảy vào qua nó là
$$ P = S \cdot 2\pi a L = VI . $$ {#eq:emw-poynting-wire}
Đây là nhiệt lượng mà điện trở tỏa ra mỗi giây.
:::

Năng lượng chảy vào dây từ không gian xung quanh, vuông góc với dây. Không có năng lượng nào chảy dọc theo dây: bên trong một điện trở, $\mathbf{S}$ hướng về trục. Trong cả một mạch điện, trường của các điện tích trên mặt dây đưa năng lượng từ pin qua không gian đến điện trở. Dây dẫn định hướng các trường, còn các trường mang năng lượng. Đây là cách một cáp đồng trục hoạt động (@exr:emw-poynting-coax): năng lượng chảy trong khoảng không gian giữa hai vật dẫn.

::: figure fig:emw-poynting-wire {fig=e1-13-poynting-wire width=1 interactive=poynting-resistor}
Một điện trở có dòng điện $I$. (a) Nhìn từ bên cạnh: $\mathbf{E}$ (màu mực) dọc theo dây, $\mathbf{B}$ (màu nhấn) hướng ra khỏi trang ở phía trên dây và hướng vào trang ở phía dưới, và $\mathbf{S}$ (các mũi tên hướng về trục). (b) Nhìn từ đầu: $\mathbf{B}$ bao quanh dây, và $\mathbf{S}$ hướng về trục từ mọi phía.
:::

## Cường độ quanh ta

::: estimate est:emw-intensities (Cường độ từ một điện thoại đến Mặt Trời)
Ban đêm, hãy đi ra xa một ngọn đèn nhỏ, và trang sách trên tay bạn tối dần. Ngọn đèn vẫn phát ra chừng ấy ánh sáng, nhưng ở chỗ mới của bạn, ánh sáng trải trên một mặt cầu lớn hơn. Một nguồn nhỏ phát công suất $P$ đều theo mọi hướng cho, ở khoảng cách $r$, cường độ $I = P/(4\pi r^2)$. Một nguồn \qty{1}{W} ở \qty{1}{m} cho $I = \qty{0.080}{W/m^2}$ và, theo @eq:emw-intensity, $E_0 = \qty{7.7}{V/m}$. Một [bút laser]{.idx} \qty{1}{mW} với chùm tia rộng \qty{1}{mm} có $I = \qty{1.3e3}{W/m^2}$, ngang với ánh nắng, trong một chùm tia cỡ đầu ghim; $E_0 = \qty{0.98}{kV/m}$. Đó là lí do bạn không bao giờ được nhìn vào một chùm tia laser: thủy tinh thể của mắt hội tụ một chùm sáng song song thành một chấm rất nhỏ trên võng mạc. @fig:emw-sunlight đặt các giá trị này trên một thang.
:::

::: figure fig:emw-sunlight {fig=e1-13-sunlight width=1}
Các cường độ trên một thang lũy thừa của mười, từ tín hiệu của một đài FM ở xa đến vi sóng trong ống dẫn sóng của một lò. Mỗi giá trị là một ước lượng từ $I = P/(4\pi r^2)$ hoặc từ diện tích của một chùm tia. Hãy tìm ánh nắng ở Trái Đất, và so sánh nó với bút laser.
:::

::: check chk:emw-energy
1. Trong một sóng phẳng, phần năng lượng nào lớn hơn, phần điện hay phần từ?
2. Tìm biên độ của $\mathbf{E}$ trong một sóng phẳng có cường độ \qty{1.0}{W/m^2}.
3. Một dòng điện chạy sang phải trong một dây nằm ngang là một điện trở. Phía trên dây, $\mathbf{E}$, $\mathbf{B}$ và $\mathbf{S}$ hướng về phía nào?
4. Định lí Poynting có số hạng $-\mathbf{J}\cdot\mathbf{E}$. Nó dương hay âm trong một điện trở? Trong một pin đang làm dòng điện chạy?
:::
