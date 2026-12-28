---
title: Tenxơ của một môi trường
source: content/F4-mathematical-methods-for-physics-ii/12-tensors/05-tns-media.md
source_hash: "fa69194c"
translator: agent
reviewed_by: ""
---

Năm 1847, Henri de Sénarmont phủ sáp lên những tấm tinh thể mỏng, luồn một sợi dây nóng qua một lỗ nhỏ ở giữa mỗi tấm, rồi quan sát sáp chảy [@senarmont1847]. Trên tấm thủy tinh, vùng sáp chảy lan ra thành hình tròn. Trên tấm thạch anh cắt sao cho trục tinh thể nằm trong mặt tấm, nó lan ra thành hình elip, dài theo trục hơn là theo phương ngang. Nhiệt truyền dọc theo trục của thạch anh dễ hơn: ở nhiệt độ phòng, độ dẫn nhiệt của nó khoảng \qty{10.4}{W/(m K)} dọc theo trục và \qty{6.21}{W/(m K)} theo phương vuông góc với trục [@powell1966]. Nhưng chỉ biết nhiệt lan dọc trục nhanh hơn thì chưa đủ để định ra hình dạng của vùng sáp chảy, hay hướng mà nhiệt chảy qua từng điểm trên mép của nó. Cả hai điều ấy đều suy ra từ một tenxơ.

## Nhiệt chảy lệch khỏi độ dốc

Trong thủy tinh, cũng như trong mọi vật liệu có tính chất như nhau theo mọi hướng, nhiệt chảy thẳng xuống theo độ dốc của nhiệt độ, $\mathbf{q} = -k\,\nabla T$, với độ dẫn nhiệt $k$. Đó là định luật Fourier, và $\mathbf{q}$ là lượng nhiệt đi qua một mét vuông trong mỗi giây. Trong thạch anh, một độ dốc dọc theo trục tạo ra dòng nhiệt dọc theo trục lớn gấp $k_\parallel$ lần nó, còn một độ dốc vuông góc với trục tạo ra dòng nhiệt vuông góc với trục lớn gấp $k_\perp$ lần. Một độ dốc xiên có một phần dọc theo trục và một phần vuông góc với trục, và mỗi phần tạo ra dòng nhiệt của riêng nó. Viết theo các thành phần, trong một hệ trục bất kì,
$$ q_i = -k_{ij}\,\partial_jT . $$ {#eq:tns-conduction}
Định luật này nối hai vectơ, dòng nhiệt và gradient nhiệt độ, và nó đúng trong mọi hệ trục. Vậy theo phép thử của @sec:tns-rotations, bảng $k_{ij}$ là một tenxơ hạng 2, gọi là tenxơ dẫn nhiệt. Các phép đo trên tinh thể cho thấy nó đối xứng, nên nó có ba trục chính vuông góc với nhau. Trong thạch anh, một trục chính là trục tinh thể, và mọi phương vuông góc với trục ấy đều là trục chính, với cùng một giá trị $k_\perp$. Lấy $x_1$ dọc theo trục tinh thể thì bảng có dạng chéo, với $k_\parallel$, $k_\perp$ và $k_\perp$. Một độ dốc dọc theo một trục chính đẩy nhiệt chảy dọc theo chính trục ấy. Một độ dốc xiên đẩy nhiệt chảy lệch khỏi độ dốc, về phía trục dẫn nhiệt tốt hơn.

::: example ex:tns-quartz-heat (Nhiệt trong một tấm thạch anh)
Một tấm thạch anh có trục tinh thể nằm trong mặt tấm. Nhiệt độ trong tấm giảm \qty{10}{K} trên mỗi xentimét theo phương lệch $45^\circ$ so với trục. Tìm dòng nhiệt, độ lớn và hướng của nó.

*Ước lượng.* Gradient bằng \qty{1000}{K/m}, nên dòng nhiệt nằm giữa \qty{6.2}{kW/m^2} và \qty{10.4}{kW/m^2}. Phần dọc theo trục được đẩy mạnh hơn, nên dòng nhiệt ngả về phía trục, lệch khỏi trục chưa tới $45^\circ$.

*Lời giải.* Lấy $x_1$ dọc theo trục và $x_2$ vuông góc với trục, trong mặt tấm. Nhiệt độ giảm theo hướng $(\cos 45^\circ, \sin 45^\circ)$, nên $-\nabla T = (707, 707)\,\unit{K/m}$. Theo @eq:tns-conduction
$$ q_1 = \qty{10.4}{W/(m K)}\times\qty{707}{K/m} = \qty{7350}{W/m^2} , \qquad q_2 = \qty{6.21}{W/(m K)}\times\qty{707}{K/m} = \qty{4390}{W/m^2} . $$
Dòng nhiệt có độ lớn $\sqrt{7350^2 + 4390^2} = \qty{8570}{W/m^2}$, lệch $\arctan(4390/7350) = 30{,}8^\circ$ so với trục. Nó chạy lệch $14{,}2^\circ$ khỏi độ dốc.

*Kiểm tra.* Xoay hệ trục một góc $45^\circ$, để $x'_1$ chạy xuôi theo độ dốc. Theo @eq:tns-tensor-rule, $k'_{11} = (k_\parallel + k_\perp)/2 = \qty{8.31}{W/(m K)}$ và $k'_{21} = (k_\perp - k_\parallel)/2 = \qty{-2.10}{W/(m K)}$. Theo độ dốc, dòng nhiệt bằng $8{,}31\times 1000 = \qty{8310}{W/m^2}$, và theo phương ngang với độ dốc bằng $2{,}10\times 1000 = \qty{2100}{W/m^2}$, hướng về phía trục. Gộp lại được $\sqrt{8310^2 + 2100^2} = \qty{8570}{W/m^2}$, lệch $\arctan(2100/8310) = 14{,}2^\circ$ khỏi độ dốc, như trên. Về đơn vị, $\unit{W/(m K)}\times\unit{K/m} = \unit{W/m^2}$.
:::

## Hình dạng của vùng sáp chảy

Bây giờ đến hình elip. Khi nhiệt độ đã ổn định, nhiệt không dồn lại ở chỗ nào trong tấm, trừ chỗ sợi dây, nên dòng nhiệt đi ra khỏi mỗi mảnh nhỏ bằng không: $\partial_iq_i = 0$. Trong các trục chính nằm trên mặt tấm, @eq:tns-conduction cho
$$ k_\parallel\,\frac{\partial^2T}{\partial x_1^2} + k_\perp\,\frac{\partial^2T}{\partial x_2^2} = 0 . $$
Giãn các tọa độ, $x_1 = \sqrt{k_\parallel}\,u$ và $x_2 = \sqrt{k_\perp}\,v$. Phương trình trở thành $\partial^2T/\partial u^2 + \partial^2T/\partial v^2 = 0$, đúng phương trình của một tấm thủy tinh. Quanh một sợi dây nóng mảnh trong thủy tinh, nhiệt độ chỉ phụ thuộc vào khoảng cách tới sợi dây. Vậy ở đây nó chỉ phụ thuộc vào $u^2 + v^2 = x_1^2/k_\parallel + x_2^2/k_\perp$. Các đường đẳng nhiệt, và cùng với chúng là mép vùng sáp chảy, là những elip có hai bán trục theo tỉ số
$$ \sqrt{\frac{k_\parallel}{k_\perp}} = \sqrt{\frac{10.4}{6.21}} = 1.29 , $$
bán trục dài nằm dọc theo trục tinh thể (@fig:tns-wax). Tấm còn mất nhiệt ra không khí qua hai mặt của nó, với tốc độ tỉ lệ với độ nóng của nó và như nhau theo mọi hướng. Điều đó thêm vào phương trình một số hạng chỉ chứa $T$, mà phép giãn tọa độ không làm thay đổi, nên các mép vẫn là elip. Trên một tấm thạch anh cắt vuông góc với trục, mọi phương trong mặt tấm đều có $k_\perp$, và sáp chảy thành hình tròn.

Hình elip còn cho thấy nhiệt đi về đâu. Với $T$ là một hàm của $s = x_1^2/k_\parallel + x_2^2/k_\perp$, gradient bằng $(2x_1/k_\parallel,\ 2x_2/k_\perp)\,\mathrm{d}T/\mathrm{d}s$, vuông góc với elip. Nhân với bảng, ta được dòng nhiệt $-2(x_1, x_2)\,\mathrm{d}T/\mathrm{d}s$, chạy thẳng ra theo bán kính từ sợi dây. Trên hai trục của elip, hai hướng này trùng nhau. Ở giữa, nhiệt cắt xiên qua mỗi elip. Tại điểm có bán kính lệch $30{,}8^\circ$ so với trục, gradient nghiêng $45^\circ$, đúng trường hợp của @ex:tns-quartz-heat.

::: figure fig:tns-wax {fig=f4-12-wax width=1}
Sáp của Sénarmont, được nung bằng một sợi dây nóng luồn qua lỗ ở giữa tấm. (a) Trên thủy tinh, vùng sáp chảy (tô đậm) và các đường đẳng nhiệt là những đường tròn. (b) Trên một tấm thạch anh cắt dọc theo trục tinh thể (mũi tên), chúng là những elip, dài theo trục gấp $1{,}29$ lần theo phương ngang. (c) Tại một điểm trên mép elip, lệch $30{,}8^\circ$ so với trục, độ dốc $-\nabla T$ vuông góc với elip, nghiêng $45^\circ$ so với trục. Dòng nhiệt $\mathbf{q}$ (màu nhấn) chạy theo bán kính từ sợi dây, lệch $14{,}2^\circ$ khỏi độ dốc.
:::

## Dòng điện và ánh sáng trong tinh thể

Quy tắc ấy cũng đúng với dòng điện. Trong một tinh thể, mật độ dòng điện và điện trường liên hệ với nhau qua $j_i = \sigma_{ij}E_j$, với tenxơ độ dẫn điện $\sigma_{ij}$. Trong than chì, nơi các nguyên tử cacbon xếp thành những lớp phẳng, dòng điện chạy dọc theo các lớp dễ hơn nhiều so với chạy xuyên qua chúng, và một điện trường xiên tạo ra dòng điện ngả về phía các lớp.

Điện trường còn kéo các điện tích trong mỗi nguyên tử lệch ra xa nhau một chút. Trong thủy tinh, các lưỡng cực xếp dọc theo $\mathbf{E}$, và vectơ $\mathbf{D} = \varepsilon_0\mathbf{E} + \mathbf{P}$ cũng nằm dọc theo $\mathbf{E}$. Trong tinh thể, các điện tích dịch chuyển theo một số hướng dễ hơn theo các hướng khác, và
$$ D_i = \varepsilon_0\,\varepsilon_{ij}\,E_j , $$ {#eq:tns-permittivity}
với tenxơ độ điện thẩm tương đối $\varepsilon_{ij}$. Đối với ánh sáng, các giá trị chính của nó là bình phương các chiết suất. Canxit, ở bước sóng \qty{589.3}{nm}, có chiết suất $n_\mathrm{o} = 1{,}65834$ với điện trường vuông góc với quang trục và $n_\mathrm{e} = 1{,}48613$ với điện trường dọc theo quang trục [@ghosh1999]. Vậy $\varepsilon_\perp = 1{,}65834^2 = 2{,}7501$ và $\varepsilon_\parallel = 1{,}48613^2 = 2{,}2086$.

Tenxơ này giải thích vì sao nhìn qua một tinh thể canxit, mỗi chữ hiện thành hai ảnh. Trong một sóng ánh sáng, $\mathbf{D}$ vuông góc với vectơ sóng $\mathbf{k}$, vì $\nabla\cdot\mathbf{D} = 0$. Năng lượng truyền theo $\mathbf{E}\times\mathbf{H}$, vuông góc với $\mathbf{E}$. Chiếu một sóng có $\mathbf{k}$ nghiêng $45^\circ$ so với quang trục và $\mathbf{D}$ nằm trong mặt phẳng chứa $\mathbf{k}$ và quang trục, để $\mathbf{D}$ cũng nghiêng $45^\circ$ so với quang trục. Theo @eq:tns-permittivity, các phần của $\mathbf{E}$ dọc theo và vuông góc với quang trục bằng $D_\parallel/(\varepsilon_0\varepsilon_\parallel)$ và $D_\perp/(\varepsilon_0\varepsilon_\perp)$. Vậy $\mathbf{E}$ hợp với quang trục góc $\arctan(2{,}2086/2{,}7501) = 38{,}77^\circ$, lệch $6{,}23^\circ$ so với $\mathbf{D}$. Dòng năng lượng và $\mathbf{k}$ lần lượt vuông góc với $\mathbf{E}$ và $\mathbf{D}$, nên chúng cũng lệch nhau $6{,}23^\circ$ (@fig:tns-walkoff). Đó là góc lệch tia mà E3, Chương 5 đã tìm từ các sóng con Huygens. Một tinh thể dày \qty{1}{cm} làm ảnh này dịch sang ngang $\qty{1}{cm}\times\tan 6{,}23^\circ = \qty{1.09}{mm}$ so với ảnh của tia thường.

::: figure fig:tns-walkoff {fig=f4-12-walkoff width=0.6}
Một sóng ánh sáng trong canxit, trong mặt phẳng chứa vectơ sóng và quang trục của tinh thể (nét đứt). Vectơ sóng $\mathbf{k}$ nghiêng $45^\circ$ so với quang trục, và $\mathbf{D}$ vuông góc với nó. Độ điện thẩm theo phương vuông góc với quang trục lớn hơn, nên $\mathbf{E}$ ngả $6{,}23^\circ$ từ $\mathbf{D}$ về phía quang trục. Dòng năng lượng $\mathbf{S}$ (màu nhấn), vuông góc với $\mathbf{E}$, ngả $6{,}23^\circ$ so với $\mathbf{k}$.
:::

## Một phân tử

Một phân tử riêng lẻ cũng có tenxơ của nó. Trong điện trường $\mathbf{E}$, nó có mômen lưỡng cực $p_i = \alpha_{ij}E_j$, với độ phân cực $\alpha_{ij}$ [@feynman1964]. Phân tử cacbon đioxit, O=C=O thẳng hàng, bị phân cực dọc theo đường thẳng của nó dễ hơn theo phương vuông góc, nên bảng của nó có $\alpha_\parallel$ dọc theo đường thẳng ấy và một giá trị $\alpha_\perp$ nhỏ hơn theo phương vuông góc. Trong chất khí, các phân tử hướng theo đủ mọi phía. Trung bình của $n_in_j$ trên mọi hướng $\hat{\mathbf{n}}$ bằng $\delta_{ij}/3$ (@exr:tns-gas-average), nên chất khí cư xử như thể mỗi phân tử có bảng $\alpha\,\delta_{ij}$ với $\alpha = (\alpha_\parallel + 2\alpha_\perp)/3$, như nhau theo mọi hướng. Phép lấy trung bình che mất tenxơ của từng phân tử. Một điện trường mạnh làm các phân tử của chất lỏng xếp hàng đôi chút, và khi đó chất lỏng tách ánh sáng làm hai như một tinh thể yếu.

::: check chk:tns-media
1. Trong một tinh thể, $k_{ij}$ có $10{,}4$, $6{,}21$ và $6{,}21$ trên đường chéo, tính bằng \unit{W/(m K)}, và các số không ở ngoài đường chéo. Nhiệt độ giảm dọc theo $x_2$. Nhiệt chảy theo hướng nào?
2. Trên một tấm thạch anh cắt dọc theo trục, sáp của Sénarmont chảy thành một elip dài \qty{13}{mm}. Nó rộng bao nhiêu?
3. Vì sao khí cacbon đioxit không tách ánh sáng làm hai, dù mỗi phân tử có một tenxơ không như nhau theo mọi hướng?
:::
