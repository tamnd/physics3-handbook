---
title: Divergence và rôta từ dữ liệu
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/06-dvc-grids.md
source_hash: "5d8cd506"
translator: agent
reviewed_by: ""
---

Từ dữ liệu vệ tinh, bạn nhận được một bảng dài: với mỗi điểm của một lưới trên đại dương, có hai con số cho dòng chảy về phía đông và về phía bắc. Đâu đó trong bảng này có những xoáy nước rộng \qty{100}{km}. Bạn có thể vẽ hàng nghìn mũi tên rồi tìm bằng mắt, hoặc tính rôta tại mỗi điểm và để các con số chỉ ra chúng.

Nhưng ở đây không có công thức nào để lấy đạo hàm, chỉ có các giá trị trên một lưới. Gió đo tại các trạm khí tượng hay trường của một nam châm đo trên giấy kẻ ô cũng vậy. @sec:grd-maps đã ước lượng gradient của một lưới độ cao bằng sai phân trung tâm. Dùng chính các sai phân đó, ta tính được divergence và rôta của một lưới vectơ.

## Sai phân trung tâm

Tại một điểm của một lưới có các bước $\Delta x$ và $\Delta y$, gọi bốn điểm lân cận là E (đông), W (tây), N (bắc) và S (nam), như trong @eq:grd-central-gradient. Mỗi đạo hàm riêng trong @eq:dvc-div và @eq:dvc-curl-z trở thành một sai phân trung tâm của một thành phần giữa hai điểm lân cận đối diện:
$$ \nabla \cdot \mathbf{v} \approx \frac{v_{x,\mathrm{E}} - v_{x,\mathrm{W}}}{2\,\Delta x} + \frac{v_{y,\mathrm{N}} - v_{y,\mathrm{S}}}{2\,\Delta y} , \qquad (\nabla \times \mathbf{v})_z \approx \frac{v_{y,\mathrm{E}} - v_{y,\mathrm{W}}}{2\,\Delta x} - \frac{v_{x,\mathrm{N}} - v_{x,\mathrm{S}}}{2\,\Delta y} . $$ {#eq:dvc-central}
Giá trị tại chính điểm đó không có mặt trong công thức. Ở mỗi điểm lân cận, divergence dùng thành phần hướng ra xa tâm, còn rôta dùng thành phần hướng quanh tâm, ngược chiều kim đồng hồ (@fig:dvc-stencil). Nếu bước dọc theo hai trục cùng bằng $h$, bạn chỉ cần cộng bốn thành phần rồi chia cho $2h$.

::: figure fig:dvc-stencil {fig=f3-06-stencil width=0.8}
Khuôn sai phân năm điểm cho divergence và rôta của một lưới vectơ. (a) Với divergence, các thành phần của bốn điểm lân cận dọc theo các đường nối tới tâm. (b) Với rôta, các thành phần vuông góc với các đường đó, ngược chiều kim đồng hồ.
:::

## Chọn bước lưới

Có tin được một ước lượng như vậy không? Hãy thử nó với một trường đã biết rôta. Lấy một lưới các ô quay, $\mathbf{v} = U\,(-\sin ky\,\hat{\mathbf{x}} + \sin kx\,\hat{\mathbf{y}})$, trong đó một cặp ô có kích thước $2\pi/k$. Rôta của trường này là $Uk\cos kx + Uk\cos ky$, bằng $2Uk$ tại gốc tọa độ. Với bước $h$ dọc theo cả hai trục, sai phân trung tâm là
$$ \frac{U\sin kh - U\sin(-kh)}{2h} + \frac{U\sin kh - U\sin(-kh)}{2h} = 2Uk\,\frac{\sin kh}{kh} . $$
Theo chuỗi của $\sin$, $\sin(kh)/(kh) = 1 - (kh)^2/6 + \dots$, nên giá trị ước lượng thấp hơn giá trị đúng một tỉ lệ $(kh)^2/6$. Sai số giảm theo bình phương của bước, như @sec:grd-maps đã thấy với gradient.

| Bước $kh$ | 1 | 0,5 | 0,25 | 0,1 | 0,05 |
| --- | --- | --- | --- | --- | --- |
| Ước lượng$/(Uk)$ | 1,6829 | 1,9177 | 1,9792 | 1,99667 | 1,99917 |
| Sai số | 16 phần trăm | 4,1 phần trăm | 1,0 phần trăm | 0,17 phần trăm | 0,04 phần trăm |

Giảm bước đi một nửa thì sai số giảm bốn lần (@fig:dvc-grid-error). Để có sai số 1 phần trăm, bước phải bằng một phần tư của $1/k$, tức là một phần hai mươi lăm của kích thước $2\pi/k$ của một cặp ô. Nếu chỉ có hai hoặc ba điểm lưới trên bề rộng của một xoáy hay một nam châm, rôta tính được sẽ thấp hơn hàng chục phần trăm, và giá trị ước lượng tăng lên khi bước nhỏ lại.

Vậy sao không lấy bước nhỏ hết mức có thể? Một lưới đo được còn có sai số thứ hai, do nhiễu trong mỗi giá trị. Hiệu của hai giá trị có nhiễu được chia cho $2h$, nên sai số này tăng khi bước nhỏ lại. Bước tốt nhất là một sự dung hòa giữa hai sai số, và @lab:dvc-magnet-map tìm bước đó cho phép đo bằng điện thoại.

::: figure fig:dvc-grid-error {fig=f3-06-grid-error width=1 interactive=grid-estimate}
(a) Trường thử gồm các ô quay, với một lưới bước $h$ và khuôn sai phân tại gốc tọa độ. (b) Sai số của giá trị ước lượng rôta theo bước trên các trục logarit; đường nét đứt là $(kh)^2/6$.
:::

## Các dòng hải lưu

Bộ dữ liệu `ocean-currents` chứa các dòng chảy gần mặt biển của Bắc Đại Tây Dương trong vùng dòng Gulf Stream, ngày 2 tháng 7 năm 2012. Nó được lấy từ OSCAR, một sản phẩm của Earth and Space Research [@esr2009]. OSCAR tính dòng chảy ở độ sâu \qty{15}{m} trên một lưới một phần ba độ. Nó dùng ba phép đo bằng vệ tinh: độ cao mặt biển, gió và nhiệt độ bề mặt [@bonjean2002]. Vậy bản đồ này là kết quả của một mô hình, không phải số đọc của một máy đo dòng chảy. Các giá trị là trung bình trong khoảng năm ngày và trên kích thước của một ô lưới. Lưới phủ từ $30^\circ$ đến $44^\circ$ vĩ bắc và từ $76^\circ$ đến $56^\circ$ kinh tây, 43 nhân 61 điểm, với 207 điểm trên đất liền.

Các ô của lưới này không vuông. Ở $36{,}3333^\circ$ vĩ bắc, vĩ độ của xoáy được đánh dấu trong @fig:dvc-ocean, một phần ba độ là $\Delta x = \qty{29.859}{km}$ theo hướng đông tây và $\Delta y = \qty{37.065}{km}$ theo hướng nam bắc, tính với bán kính trung bình của Trái Đất. Trong @eq:dvc-central, $v_x = u$ là dòng chảy về phía đông và $v_y = v$ là dòng chảy về phía bắc. Rôta dương có nghĩa là nước quay ngược chiều kim đồng hồ, nhìn từ trên xuống. Trong hải dương học, thành phần thẳng đứng của rôta gọi là độ xoáy tương đối, kí hiệu $\zeta$.

::: figure fig:dvc-ocean {fig=f3-06-ocean width=1}
Các dòng chảy gần mặt biển của Bắc Đại Tây Dương ngày 2 tháng 7 năm 2012, từ OSCAR. (a) Dòng chảy vẽ bằng các mũi tên, cứ ba điểm lưới một mũi tên, ở những nơi nhanh hơn \qty{0.35}{m/s}, với tốc độ được tô xám; dòng Gulf Stream chạy từ góc dưới bên trái lên góc trên bên phải. (b) Thành phần thẳng đứng của rôta, độ xoáy tương đối, từ @eq:dvc-central, với chuyển động quay ngược chiều kim đồng hồ bằng màu nhấn và chuyển động quay theo chiều kim đồng hồ bằng màu xám. Khung đánh dấu xoáy của @ex:dvc-eddy.
:::

Dòng Gulf Stream là một luồng nước rộng khoảng \qty{100}{km}, uốn khúc về phía đông với tốc độ tới \qty{1.6}{m/s}. Nhìn xuôi dòng, rôta dương ở phía bên trái và âm ở phía bên phải, như với dòng sông của @ex:dvc-river. Những vành có rôta cùng một dấu cho thấy các xoáy, do các khúc uốn thắt lại và tách ra. Trên bản đồ, rôta thay đổi từ \qty{-3.60e-5}{s^{-1}} đến \qty{3.60e-5}{s^{-1}}.

::: example ex:dvc-eddy (Sự quay của một xoáy)
Ở phía nam dòng Gulf Stream trên bản đồ OSCAR ngày 2 tháng 7 năm 2012, một xoáy có tâm tại điểm lưới ở $36{,}3333^\circ$ vĩ bắc và $62{,}3333^\circ$ kinh tây. Bốn điểm lân cận của điểm đó có các dòng chảy $v_\mathrm{E} = \qty{0.4374}{m/s}$ và $v_\mathrm{W} = \qty{-0.6325}{m/s}$ về phía bắc, và $u_\mathrm{N} = \qty{-0.4692}{m/s}$ và $u_\mathrm{S} = \qty{0.6535}{m/s}$ về phía đông. Tìm độ xoáy tương đối tại tâm, cùng tốc độ góc và chu kì quay của nước ở đó. So sánh độ xoáy với $f = 2\Omega\sin\varphi$, đại lượng do sự quay của Trái Đất tạo ra tại vĩ độ $\varphi$.

*Ước lượng.* Ở phía đông của tâm nước chảy lên bắc, ở phía tây chảy xuống nam, ở phía nam chảy sang đông, và ở phía bắc chảy sang tây: ngược chiều kim đồng hồ. Vận tốc thay đổi khoảng \qty{1}{m/s} trên khoảng \qty{60}{km}, nên mỗi số hạng vào khoảng \qty{1.7e-5}{s^{-1}}. Hai số hạng cộng lại vào cỡ \qty{3e-5}{s^{-1}}.

*Độ xoáy.* Theo @eq:dvc-central, với $2\Delta x = \qty{59.718}{km}$ và $2\Delta y = \qty{74.130}{km}$,
$$ \frac{\partial v}{\partial x} \approx \frac{\qty{0.4374}{m/s} + \qty{0.6325}{m/s}}{\qty{59718}{m}} = \qty{1.7916e-5}{s^{-1}} , \qquad \frac{\partial u}{\partial y} \approx \frac{\qty{-0.4692}{m/s} - \qty{0.6535}{m/s}}{\qty{74130}{m}} = \qty{-1.5145e-5}{s^{-1}} , $$
nên $\zeta = \qty{1.7916e-5}{s^{-1}} + \qty{1.5145e-5}{s^{-1}} = \qty{3.306e-5}{s^{-1}}$, ngược chiều kim đồng hồ.

*Sự quay.* Theo @eq:dvc-paddle, nước quay với tốc độ góc $\zeta/2 = \qty{1.653e-5}{rad/s}$, mỗi vòng mất $2\pi/(\qty{1.653e-5}{rad/s}) = \qty{3.80e5}{s}$, hay 4,40 ngày.

*Trái Đất.* Tại $\varphi = 36{,}3333^\circ$, với $\Omega = \qty{7.2921e-5}{rad/s}$ từ @ex:dvc-rigid, $f = 2\Omega\sin\varphi = \qty{8.641e-5}{s^{-1}}$: thành phần thẳng đứng của rôta mà nước có được từ sự quay của Trái Đất. Tỉ số $\zeta/f = 0{,}383$ là số Rossby của xoáy. Nó nhỏ hơn 1, nên sự quay của Trái Đất chi phối chuyển động, và xoáy ở gần trạng thái cân bằng giữa lực do áp suất và lực Coriolis.

*Kiểm tra.* Lấy các điểm lân cận cách tâm hai điểm lưới, cùng công thức đó cho $\zeta = \qty{2.934e-5}{s^{-1}}$; cách ba điểm lưới, ta được \qty{1.980e-5}{s^{-1}}. Xoáy chỉ rộng vài ô, nên khuôn sai phân rộng hơn trộn lõi của nó với vùng nước chậm hơn xung quanh. Giá trị ước lượng vẫn còn tăng khi bước nhỏ lại, nên độ xoáy thật của lõi có lẽ lớn hơn. Hãy ghi kết quả là khoảng \qty{3.3e-5}{s^{-1}} trên lưới này. Để kiểm tra thêm, lưu số quanh hình chữ nhật đi qua tám điểm gần nhất là \qty{1.441e5}{m^2/s}, trên diện tích \qty{4.427e9}{m^2}. Từ đó độ xoáy trung bình bên trong hình chữ nhật là \qty{3.256e-5}{s^{-1}}, gần với giá trị của sai phân trung tâm.
:::

@fig:dvc-eddy vẽ lưới quanh xoáy. Chỉ từ bốn con số, bạn đã biết xoáy quay theo chiều nào, nhanh bao nhiêu, và so với sự quay của Trái Đất thì thế nào.

::: figure fig:dvc-eddy {fig=f3-06-eddy width=0.8}
Xoáy của @ex:dvc-eddy: các dòng chảy trên lưới quanh tâm của nó, với bốn điểm lân cận của khuôn sai phân được đánh dấu và vòng kín hình chữ nhật của phần kiểm tra được vẽ qua tám điểm gần nhất.
:::

## Nước trồi

Dọc theo một số bờ biển, nước lạnh giàu thức ăn dâng lên từ bên dưới. Đó là hiện tượng nước trồi, và divergence của dòng chảy bề mặt cho thấy nó. Nếu nước ở bề mặt tỏa ra, nước khác phải dâng lên thế chỗ. Nước biển gần như không thay đổi thể tích, nên divergence đầy đủ $\partial u/\partial x + \partial v/\partial y + \partial w/\partial z$ bằng không, trong đó $w$ là vận tốc hướng lên. Khi dòng chảy bề mặt tỏa ra, $\partial u/\partial x + \partial v/\partial y > 0$, thì $\partial w/\partial z < 0$: càng gần bề mặt, dòng chảy lên càng yếu. Giả sử $w$ bằng không tại bề mặt, và divergence như nhau từ bề mặt đến độ sâu $H$. Khi đó nước ở độ sâu ấy dâng lên với tốc độ $w = H\,(\partial u/\partial x + \partial v/\partial y)$.

Trên bản đồ OSCAR, divergence của dòng chảy bề mặt nhỏ. Nó thay đổi từ \qty{-2.11e-6}{s^{-1}} đến \qty{1.74e-6}{s^{-1}}, và căn quân phương của nó trên bản đồ là \qty{2.48e-7}{s^{-1}}, nhỏ hơn 32 lần so với rôta. Tại tâm của xoáy, hai số hạng của nó là \qty{1.48e-6}{s^{-1}} và \qty{-1.48e-6}{s^{-1}}, và chúng triệt tiêu nhau còn \qty{1.8e-8}{s^{-1}}. Phần lớn dòng chảy trong OSCAR được tính từ độ dốc của mặt biển cân bằng với lực Coriolis [@bonjean2002], và một dòng chảy ở trạng thái cân bằng đó gần như không có divergence. Vậy trên bản đồ, các xoáy hiện ra rõ, còn hiện tượng nước trồi thì mờ nhạt.

Giá trị lớn nhất, \qty{1.74e-6}{s^{-1}} tại $38{,}3333^\circ$ vĩ bắc và $66{,}3333^\circ$ kinh tây, sẽ nâng nước ở độ sâu \qty{30}{m} với tốc độ $w = (\qty{30}{m})(\qty{1.74e-6}{s^{-1}}) = \qty{5.2e-5}{m/s}$, hay \qty{4.5}{m} mỗi ngày, nếu nó giữ nguyên trong suốt \qty{30}{m} trên cùng. Đây là một giá trị ước lượng từ mô hình, không phải một phép đo. Dòng chảy thẳng đứng của đại dương quá chậm để vệ tinh thấy được.

::: check chk:dvc-grids
1. Trên một lưới với $\Delta x = \Delta y = \qty{2.0}{cm}$, bốn điểm lân cận của một điểm có $B_{x,\mathrm{E}} = \qty{30}{\mu T}$, $B_{x,\mathrm{W}} = \qty{26}{\mu T}$, $B_{y,\mathrm{N}} = \qty{14}{\mu T}$ và $B_{y,\mathrm{S}} = \qty{16}{\mu T}$. Ước lượng divergence của trường trong mặt phẳng.
2. Sai số của một sai phân trung tâm giảm bao nhiêu lần khi bước giảm từ \qty{2.0}{cm} xuống \qty{0.50}{cm}?
3. Một xoáy ở Nam Bán Cầu quay theo chiều kim đồng hồ, nhìn từ trên xuống. Độ xoáy tương đối của nó mang dấu gì, và $f$ ở đó mang dấu gì?
:::
