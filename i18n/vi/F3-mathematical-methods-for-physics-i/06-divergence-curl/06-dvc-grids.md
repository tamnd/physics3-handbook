---
title: Divergence và rôta từ dữ liệu
source: content/F3-mathematical-methods-for-physics-i/06-divergence-curl/06-dvc-grids.md
source_hash: "d681f639"
translator: agent
reviewed_by: ""
---

Một trường đo được đến dưới dạng các giá trị trên một lưới: dòng hải lưu cứ mỗi một phần ba độ, gió tại một tập các trạm khí tượng, trường của một nam châm trên một tờ giấy kẻ ô. Không có công thức nào để lấy đạo hàm. @sec:grd-maps đã ước lượng gradient của một lưới độ cao bằng sai phân trung tâm, và cũng các sai phân đó cho divergence và rôta của một lưới vectơ.

## Sai phân trung tâm

Tại một điểm của một lưới có các bước $\Delta x$ và $\Delta y$, đặt tên bốn điểm lân cận là E, W, N và S, như trong @eq:grd-central-gradient. Mỗi đạo hàm riêng trong @eq:dvc-div và @eq:dvc-curl-z trở thành một sai phân trung tâm của một thành phần giữa hai điểm lân cận đối diện:
$$ \nabla \cdot \mathbf{v} \approx \frac{v_{x,\mathrm{E}} - v_{x,\mathrm{W}}}{2\,\Delta x} + \frac{v_{y,\mathrm{N}} - v_{y,\mathrm{S}}}{2\,\Delta y} , \qquad (\nabla \times \mathbf{v})_z \approx \frac{v_{y,\mathrm{E}} - v_{y,\mathrm{W}}}{2\,\Delta x} - \frac{v_{x,\mathrm{N}} - v_{x,\mathrm{S}}}{2\,\Delta y} . $$ {#eq:dvc-central}
Giá trị tại chính điểm đó không tham gia. Divergence dùng thành phần của mỗi điểm lân cận hướng ra xa tâm, và rôta dùng thành phần hướng quanh tâm, ngược chiều kim đồng hồ (@fig:dvc-stencil). Vậy giá trị ước lượng của divergence là dòng chảy trung bình hướng ra qua bốn điểm lân cận, và giá trị ước lượng của rôta là dòng chảy trung bình quanh chúng, mỗi giá trị chia cho khoảng cách.

::: figure fig:dvc-stencil {fig=f3-06-stencil width=0.8}
Khuôn sai phân năm điểm cho divergence và rôta của một lưới vectơ. (a) Với divergence, các thành phần của bốn điểm lân cận dọc theo các đường nối tới tâm. (b) Với rôta, các thành phần vuông góc với các đường đó, ngược chiều kim đồng hồ.
:::

## Bước lưới lớn bao nhiêu

Một sai phân trung tâm có sai số giảm theo bình phương của bước, như @sec:grd-maps đã thấy với gradient. Để thấy độ lớn của nó với rôta, hãy lấy một trường thử có rôta đã biết: một lưới các ô quay, $\mathbf{v} = U\,(-\sin ky\,\hat{\mathbf{x}} + \sin kx\,\hat{\mathbf{y}})$, với kích thước $2\pi/k$ của một cặp ô. Rôta của nó tại gốc tọa độ là $Uk\cos kx + Uk\cos ky = 2Uk$. Sai phân trung tâm với bước $h$ dọc theo cả hai trục cho
$$ \frac{U\sin kh - U\sin(-kh)}{2h} + \frac{U\sin kh - U\sin(-kh)}{2h} = 2Uk\,\frac{\sin kh}{kh} . $$
Theo chuỗi của $\sin$, $\sin(kh)/(kh) = 1 - (kh)^2/6 + \dots$, nên giá trị ước lượng thấp hơn một tỉ lệ $(kh)^2/6$.

| Bước $kh$ | 1 | 0,5 | 0,25 | 0,1 | 0,05 |
| --- | --- | --- | --- | --- | --- |
| Ước lượng$/(Uk)$ | 1,6829 | 1,9177 | 1,9792 | 1,99667 | 1,99917 |
| Sai số | 16 phần trăm | 4,1 phần trăm | 1,0 phần trăm | 0,17 phần trăm | 0,04 phần trăm |

Giảm bước đi một nửa thì sai số giảm bốn lần (@fig:dvc-grid-error). Để có sai số 1 phần trăm, bước phải bằng một phần tư của $1/k$, tức là một phần hai mươi lăm của kích thước $2\pi/k$ của một cặp ô. Một lưới lấy mẫu một cấu trúc, một xoáy hay một nam châm, với chỉ hai hoặc ba điểm ngang qua nó, cho rôta của nó thấp hơn hàng chục phần trăm, và giá trị ước lượng tăng khi bước co lại. Một lưới đo được có một sai số thứ hai, từ nhiễu trong mỗi giá trị, sai số này tăng khi bước co lại, vì hiệu của hai giá trị có nhiễu được chia cho $2h$. Bước tốt nhất là một sự dung hòa, điều mà bài thực hành của chương này gặp phải với chiếc điện thoại.

::: figure fig:dvc-grid-error {fig=f3-06-grid-error width=1 interactive=grid-estimate}
(a) Trường thử gồm các ô quay, với một lưới bước $h$ và khuôn sai phân tại gốc tọa độ. (b) Sai số của giá trị ước lượng rôta theo bước trên các trục logarit; đường nét đứt là $(kh)^2/6$.
:::

## Các dòng hải lưu

Bộ dữ liệu `ocean-currents` chứa các dòng chảy gần mặt biển của Bắc Đại Tây Dương trên vùng dòng Gulf Stream, trên bản đồ ngày 2 tháng 7 năm 2012 từ OSCAR, một sản phẩm của Earth and Space Research [@esr2009]. OSCAR tính dòng chảy ở độ sâu \qty{15}{m} trên một lưới một phần ba độ từ ba phép đo bằng vệ tinh: độ cao mặt biển, gió và nhiệt độ bề mặt [@bonjean2002]. Đó là đầu ra của một mô hình, không phải số đọc của một máy đo dòng chảy, và các giá trị của nó là trung bình trên khoảng năm ngày và trên kích thước của một ô lưới. Lưới phủ từ $30^\circ$ đến $44^\circ$ vĩ bắc và từ $76^\circ$ đến $56^\circ$ kinh tây, 43 nhân 61 điểm, với 207 điểm trên đất liền.

Ở $36{,}3333^\circ$ vĩ bắc, vĩ độ của xoáy được đánh dấu trong @fig:dvc-ocean, một phần ba độ là $\Delta x = \qty{29.859}{km}$ theo hướng đông tây và $\Delta y = \qty{37.065}{km}$ theo hướng nam bắc, với bán kính trung bình của Trái Đất, nên các ô không vuông. Trong @eq:dvc-central, $v_x = u$ là dòng chảy về phía đông và $v_y = v$ là dòng chảy về phía bắc, và một rôta dương có nghĩa là nước quay ngược chiều kim đồng hồ, nhìn từ trên xuống. Trong đại dương, thành phần thẳng đứng của rôta được gọi là độ xoáy tương đối, và được viết là $\zeta$.

::: figure fig:dvc-ocean {fig=f3-06-ocean width=1}
Các dòng chảy gần mặt biển của Bắc Đại Tây Dương ngày 2 tháng 7 năm 2012, từ OSCAR. (a) Dòng chảy dưới dạng các mũi tên tại mỗi điểm thứ ba của lưới nơi nó nhanh hơn \qty{0.35}{m/s}, với tốc độ được tô xám; dòng Gulf Stream chạy từ góc dưới bên trái lên góc trên bên phải. (b) Thành phần thẳng đứng của rôta, độ xoáy tương đối, từ @eq:dvc-central, với chuyển động quay ngược chiều kim đồng hồ bằng màu nhấn và chuyển động quay theo chiều kim đồng hồ bằng màu xám. Khung đánh dấu xoáy của @ex:dvc-eddy.
:::

@fig:dvc-ocean cho thấy bản đồ. Dòng Gulf Stream là một tia nước tới \qty{1.6}{m/s}, rộng khoảng \qty{100}{km}, uốn khúc về phía đông. Ở phía bên trái của nó, khi nhìn xuôi dòng, rôta dương, và ở phía bên phải nó âm, như với dòng sông của @ex:dvc-river. Các vành rôta có một dấu đánh dấu các xoáy, những vùng nước xoáy rộng chừng \qty{100}{km} mà các khúc uốn tách ra. Trên bản đồ rôta chạy từ \qty{-3.60e-5}{s^{-1}} đến \qty{3.60e-5}{s^{-1}}.

::: example ex:dvc-eddy (Sự quay của một xoáy)
Ở phía nam dòng Gulf Stream trên bản đồ OSCAR ngày 2 tháng 7 năm 2012, một xoáy có tâm tại điểm lưới ở $36{,}3333^\circ$ vĩ bắc và $62{,}3333^\circ$ kinh tây. Bốn điểm lân cận của điểm đó có các dòng chảy $v_\mathrm{E} = \qty{0.4374}{m/s}$ và $v_\mathrm{W} = \qty{-0.6325}{m/s}$ về phía bắc, và $u_\mathrm{N} = \qty{-0.4692}{m/s}$ và $u_\mathrm{S} = \qty{0.6535}{m/s}$ về phía đông. Tìm độ xoáy tương đối tại tâm, tốc độ và chu kì quay của nước ở đó, và so sánh độ xoáy với sự quay của Trái Đất, $f = 2\Omega\sin\varphi$ tại vĩ độ $\varphi$.

*Ước lượng.* Nước chảy về phía bắc ở phía đông và về phía nam ở phía tây, về phía đông ở phía nam và về phía tây ở phía bắc: ngược chiều kim đồng hồ. Một độ thay đổi khoảng \qty{1}{m/s} trên khoảng \qty{60}{km} cho khoảng \qty{1.7e-5}{s^{-1}} với mỗi số hạng, và hai số hạng cộng lại, vào cỡ \qty{3e-5}{s^{-1}}.

*Độ xoáy.* Theo @eq:dvc-central, với $2\Delta x = \qty{59.718}{km}$ và $2\Delta y = \qty{74.130}{km}$,
$$ \frac{\partial v}{\partial x} \approx \frac{\qty{0.4374}{m/s} + \qty{0.6325}{m/s}}{\qty{59718}{m}} = \qty{1.7916e-5}{s^{-1}} , \qquad \frac{\partial u}{\partial y} \approx \frac{\qty{-0.4692}{m/s} - \qty{0.6535}{m/s}}{\qty{74130}{m}} = \qty{-1.5145e-5}{s^{-1}} , $$
nên $\zeta = \qty{1.7916e-5}{s^{-1}} + \qty{1.5145e-5}{s^{-1}} = \qty{3.306e-5}{s^{-1}}$, ngược chiều kim đồng hồ.

*Sự quay.* Theo @eq:dvc-paddle nước quay với $\zeta/2 = \qty{1.653e-5}{rad/s}$, mỗi vòng mất $2\pi/(\qty{1.653e-5}{rad/s}) = \qty{3.80e5}{s}$, hay 4,40 ngày.

*Trái Đất.* Tại $\varphi = 36{,}3333^\circ$, với $\Omega = \qty{7.2921e-5}{rad/s}$ từ @ex:dvc-rigid, $f = 2\Omega\sin\varphi = \qty{8.641e-5}{s^{-1}}$: thành phần thẳng đứng của rôta mà nước có được từ sự quay của Trái Đất. Tỉ số $\zeta/f = 0{,}383$ là số Rossby của xoáy. Nó nhỏ hơn 1, nên sự quay của Trái Đất chi phối chuyển động, và xoáy ở gần trạng thái cân bằng giữa áp suất và lực Coriolis.

*Kiểm tra.* Với các điểm lân cận cách hai điểm lưới, cùng công thức đó cho $\zeta = \qty{2.934e-5}{s^{-1}}$, và cách ba điểm cho \qty{1.980e-5}{s^{-1}}: xoáy chỉ rộng vài ô, và một khuôn sai phân rộng hơn lấy trung bình lõi của nó với vùng nước chậm hơn xung quanh. Giá trị ước lượng là một cận dưới của độ xoáy của lõi, và lưới không cho một giá trị hội tụ; hãy báo cáo nó là khoảng \qty{3.3e-5}{s^{-1}}. Lưu số quanh hình chữ nhật đi qua tám điểm gần nhất, \qty{1.441e5}{m^2/s} trên diện tích \qty{4.427e9}{m^2}, cho độ xoáy trung bình \qty{3.256e-5}{s^{-1}} bên trong hình chữ nhật, gần với giá trị của sai phân trung tâm.
:::

@fig:dvc-eddy cho thấy lưới quanh xoáy. Rôta của một xoáy, ước lượng từ bốn con số, đã cho biết nó quay theo chiều nào, nhanh bao nhiêu, và so với Trái Đất thì thế nào.

::: figure fig:dvc-eddy {fig=f3-06-eddy width=0.8}
Xoáy của @ex:dvc-eddy: các dòng chảy trên lưới quanh tâm của nó, với bốn điểm lân cận của khuôn sai phân được đánh dấu và vòng kín hình chữ nhật của phần kiểm tra được vẽ qua tám điểm gần nhất.
:::

## Nước trồi

Divergence của dòng chảy bề mặt cho biết nước trồi lên từ bên dưới hay chìm xuống. Nước biển không thay đổi thể tích, nên divergence đầy đủ $\partial u/\partial x + \partial v/\partial y + \partial w/\partial z$ bằng không, trong đó $w$ là dòng chảy hướng lên. Một dòng chảy bề mặt tỏa ra, với $\partial u/\partial x + \partial v/\partial y > 0$, cần $\partial w/\partial z < 0$: dòng chảy hướng lên gần bề mặt yếu hơn ở bên dưới, nơi nó mang nước lên. Nếu $w$ bằng không tại bề mặt, nước trồi lên ở độ sâu $H$ với tốc độ $w = H\,(\partial u/\partial x + \partial v/\partial y)$, nếu divergence như nhau trên suốt độ sâu đó. Đây là hiện tượng nước trồi, mang nước lạnh giàu thức ăn lên từ bên dưới dọc theo một số bờ biển.

Trên bản đồ OSCAR, divergence nhỏ. Nó chạy từ \qty{-2.11e-6}{s^{-1}} đến \qty{1.74e-6}{s^{-1}}, và căn quân phương của nó trên bản đồ là \qty{2.48e-7}{s^{-1}}, nhỏ hơn của rôta 32 lần. Tại tâm của xoáy, hai số hạng của nó là \qty{1.48e-6}{s^{-1}} và \qty{-1.48e-6}{s^{-1}}, và chúng triệt tiêu nhau còn \qty{1.8e-8}{s^{-1}}. Phần lớn dòng chảy trong OSCAR được tính từ độ dốc của mặt biển cân bằng với lực Coriolis [@bonjean2002], và một dòng chảy ở trạng thái cân bằng đó gần như không có divergence. Vậy bản đồ cho thấy các xoáy rõ và hiện tượng nước trồi kém. Giá trị lớn nhất, \qty{1.74e-6}{s^{-1}} tại $38{,}3333^\circ$ vĩ bắc và $66{,}3333^\circ$ kinh tây, sẽ nâng nước ở \qty{30}{m} với $w = (\qty{30}{m})(\qty{1.74e-6}{s^{-1}}) = \qty{5.2e-5}{m/s}$, hay \qty{4.5}{m} mỗi ngày, nếu nó giữ nguyên trên \qty{30}{m} trên cùng. Đây là một giá trị ước lượng từ mô hình, không phải một phép đo: dòng chảy thẳng đứng của đại dương quá chậm để một vệ tinh thấy được.

::: check chk:dvc-grids
1. Trên một lưới với $\Delta x = \Delta y = \qty{2.0}{cm}$, bốn điểm lân cận của một điểm có $B_{x,\mathrm{E}} = \qty{30}{\mu T}$, $B_{x,\mathrm{W}} = \qty{26}{\mu T}$, $B_{y,\mathrm{N}} = \qty{14}{\mu T}$ và $B_{y,\mathrm{S}} = \qty{16}{\mu T}$. Ước lượng divergence của trường trong mặt phẳng.
2. Sai số của một sai phân trung tâm giảm bao nhiêu lần khi bước giảm từ \qty{2.0}{cm} xuống \qty{0.50}{cm}?
3. Một xoáy ở Nam Bán Cầu quay theo chiều kim đồng hồ, nhìn từ trên xuống. Dấu của độ xoáy tương đối của nó, và của $f$ ở đó, là gì?
:::
