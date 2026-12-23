---
title: Trạng thái dừng và thế
source: content/F4-mathematical-methods-for-physics-ii/06-pde/03-pde-laplace.md
source_hash: "a7588032"
translator: agent
reviewed_by: ""
---

Dòng nhiệt và sóng còn lại gì khi không còn gì thay đổi? Bức tường giữa căn phòng ấm và con phố lạnh thôi thay đổi sau một ngày thời tiết ổn định. Mặt trống căng trên vành cong thôi rung và lắng về một dạng đứng yên. Cả hai trạng thái cuối tuân theo một phương trình, và thế điện của không gian trống cũng vậy.

## Khi không còn gì thay đổi

Khi phân bố thôi thay đổi, phương trình còn lại gì? Trong không gian, phương trình khuếch tán có dạng $\partial u/\partial t = D\,\nabla^2 u$, như ở @sec:pde-diffusion. Ở trạng thái dừng $\partial u/\partial t = 0$, mà $D$ khác không, nên
$$ \nabla^2 u = \frac{\partial^2 u}{\partial x^2} + \frac{\partial^2 u}{\partial y^2} + \frac{\partial^2 u}{\partial z^2} = 0 , $$ {#eq:pde-laplace}
đó là phương trình Laplace. Phương trình sóng $\partial^2 u/\partial t^2 = c^2\,\nabla^2 u$ ở @sec:pde-wave cho cùng phương trình ấy với màng đứng yên. E1, Chương 4 đã gặp nó cho thế điện trong vùng không có điện tích. Hàm tuân theo nó là hàm điều hòa, như ở Chương 1.

@eq:pde-laplace nói gì? Tốc độ thay đổi của $u$ theo tổng ba độ cong, nên ở trạng thái dừng chúng triệt tiêu nhau. Nơi phân bố cong xuống theo $x$ thì nó cong lên theo $y$ hoặc $z$. Trong một chiều chỉ còn một độ cong, nên $\mathrm{d}^2 u/\mathrm{d}x^2 = 0$ và phân bố là đường thẳng. Khi đó mật độ dòng nhiệt $q = -k\,\mathrm{d}T/\mathrm{d}x$ như nhau ở mọi độ sâu, và nhiệt đi vào ở mặt này ra ở mặt kia.

::: example ex:pde-wall (Nhiệt qua tường gạch)
Bức tường gạch dày \qty{0.20}{m}, với $k = \qty{0.72}{W/(m.K)}$. Sau một ngày thời tiết ổn định, mặt trong ở \qty{20}{°C} và mặt ngoài ở \qty{5}{°C}. Tìm nhiệt độ ở giữa tường, và nhiệt mất qua \qty{10}{m^2} tường.

*Ước lượng.* Nhiệt độ giảm \qty{15}{K} qua \qty{0.2}{m}, gần \qty{100}{K/m}. Với $k$ gần \qty{1}{W/(m.K)}, mật độ dòng nhiệt gần \qty{100}{W/m^2}, nên \qty{10}{m^2} mất vài trăm oát.

*Lời giải.* Không có nguồn, @eq:pde-laplace trong một chiều làm $T$ là đường thẳng giữa hai mặt:
$$ T(x) = \qty{20}{°C} - \qty{75}{K/m}\,x , \qquad 0 \le x \le \qty{0.20}{m} . $$
Tại $x = \qty{0.10}{m}$ ta được \qty{12.5}{°C}. Mật độ dòng nhiệt là $q = -k\,\mathrm{d}T/\mathrm{d}x = \qty{0.72}{W/(m.K)} \times \qty{75}{K/m} = \qty{54}{W/m^2}$ ở mọi độ sâu, và \qty{10}{m^2} mất \qty{540}{W}.

*Kiểm tra.* Đơn vị của $\unit{W/(m.K)} \times \unit{K/m}$ là \unit{W/m^2}. Giá trị ở giữa là trung bình của hai mặt, đúng như đường thẳng đòi hỏi. Gạch có $\rho = \qty{1920}{kg/m^3}$ và $c_p = \qty{835}{J/(kg.K)}$, nên $D = \qty{4.49e-7}{m^2/s}$. Thời gian ổn định $L^2/D = (\qty{0.20}{m})^2/\qty{4.49e-7}{m^2/s} = \qty{8.9e4}{s}$ vào khoảng một ngày, vì thế bài toán đòi một ngày thời tiết ổn định.
:::

@fig:pde-wall vẽ đường thẳng và dòng nhiệt. Tường dày hơn hay $k$ thấp hơn làm đường bớt dốc và nhiệt mất ít hơn.

::: figure fig:pde-wall {fig=f4-06-wall width=0.8}
Nhiệt độ dừng trong bức tường gạch của @ex:pde-wall (màu nhấn), từ \qty{20}{°C} ở mặt trong tới \qty{5}{°C} ở mặt ngoài. Nó là đường thẳng, ở \qty{12.5}{°C} tại chính giữa (chấm). Mật độ dòng nhiệt $q = \qty{54}{W/m^2}$ (mũi tên) như nhau ở mọi độ sâu.
:::

## Nguồn: phương trình Poisson

Điều gì thay đổi khi nhiệt được sinh ra bên trong vật? Dây dẫn có dòng điện, bê tông đang đông kết và đá chứa nguyên tử phóng xạ đều tỏa nhiệt. Gọi $p$ là nhiệt tỏa ra trong mỗi mét khối trong mỗi giây, tính bằng \unit{W/m^3}. Phép đếm năng lượng ở @sec:pde-diffusion có thêm $p$ ở vế phải, $\rho c_p\,\partial T/\partial t = k\,\nabla^2 T + p$. Ở trạng thái dừng $k\,\nabla^2 T = -p$. Thế điện ở E1, Chương 4 tuân theo $\nabla^2 V = -\rho/\varepsilon_0$ trong vùng có mật độ điện tích $\rho$. Cả hai có dạng
$$ \nabla^2 u = -f , $$ {#eq:pde-poisson}
đó là phương trình Poisson, với nguồn $f = p/k$ hoặc $f = \rho/\varepsilon_0$. Nơi $f = 0$, ta lại có phương trình Laplace.

Nguồn làm phân bố cong đi. Trong một chiều $u'' = -f$, nên nguồn dương làm $u'' < 0$ ở mọi nơi, dạng của đỉnh đồi. Tấm phẳng sinh nhiệt với tốc độ không đổi, hai mặt giữ lạnh, có phân bố là parabol. Đỉnh parabol nằm ở chính giữa, và @exr:pde-heated-slab tìm xem nó cao bao nhiêu.

## Nhiệt trong một tấm

Có thể tìm trạng thái dừng trong hai chiều mà không cần phương pháp của các chương sau không? Phần lớn thì không, nhưng có một trạng thái viết ra được ngay. Một tấm mỏng rộng chiếm nửa mặt phẳng $y \ge 0$, hai mặt của tấm được cách nhiệt, nên nhiệt chỉ chảy trong mặt phẳng. Biên $y = 0$ được giữ ở \qty{20}{°C}, trừ dải đốt nóng $|x| < a$ ở \qty{60}{°C}, với $a = \qty{1}{cm}$. Nhìn từ điểm $(x, y)$ của tấm, dải đốt chiếm góc $\varphi$ giữa hai đường nối tới hai đầu dải. Nhiệt độ dừng là
$$ T = \qty{20}{°C} + \qty{40}{K}\,\frac{\varphi}{\pi} . $$ {#eq:pde-plate}

Trước hết kiểm tra biên. Điểm nằm trên dải đốt nhìn thấy hai đầu dải theo hai hướng ngược nhau, nên $\varphi = \pi$ và $T = \qty{60}{°C}$. Điểm trên biên nằm ngoài dải đốt nhìn thấy cả hai đầu theo cùng một hướng, nên $\varphi = 0$ và $T = \qty{20}{°C}$. Giờ kiểm tra phương trình. Với $z = x + iy$, góc là $\varphi = \arg(z - a) - \arg(z + a)$, phần ảo của $\ln\bigl((z - a)/(z + a)\bigr)$. Hàm này giải tích trong tấm, và Chương 1 đã chỉ ra rằng phần ảo của nó điều hòa. Vậy @eq:pde-plate tuân theo @eq:pde-laplace và khớp với biên, và @sec:pde-conditions chứng tỏ không có nhiệt độ nào khác làm được vậy.

Các đường đẳng nhiệt là các đường $\varphi$ không đổi. Những điểm nhìn một đoạn thẳng dưới một góc cố định nằm trên cung tròn đi qua hai đầu đoạn. Vậy mỗi đường đẳng nhiệt là một cung đi qua $x = \pm a$ (@fig:pde-plate). Đường đẳng nhiệt \qty{40}{°C} có $\varphi = \pi/2$, và theo định lí Thales nó là nửa đường tròn bán kính $a$. Trên đường trục giữa $\varphi = 2\arctan(a/y)$, nên $T$ bằng \qty{40}{°C} tại $y = a$ và \qty{31.8}{°C} tại $y = 2a$. Ở xa, $\varphi$ giảm theo $2ay/r^2$, và tấm nguội về \qty{20}{°C}. Nhiệt chảy dọc các đường cắt vuông góc các đường đẳng nhiệt, ra khỏi dải đốt rồi trở về biên lạnh.

::: figure fig:pde-plate {fig=f4-06-plate width=1}
Nhiệt độ dừng của tấm có dải đốt nửa rộng $a = \qty{1}{cm}$ ở \qty{60}{°C} trên biên ở \qty{20}{°C} (@eq:pde-plate). (a) Các dải xám, càng nóng càng đậm, giữa các đường đẳng nhiệt 25, 30, 40 và \qty{50}{°C}. Mỗi đường đẳng nhiệt là một cung đi qua hai đầu dải đốt, và đường \qty{40}{°C} là nửa đường tròn bán kính $a$. Nhiệt chảy dọc các đường màu nhấn, cắt vuông góc các đường đẳng nhiệt. (b) Nhiệt độ trên đường trục giữa theo độ cao, \qty{40}{°C} tại $y = a$ (chấm), giảm dần về \qty{20}{°C} (nét đứt).
:::

## Quy tắc giá trị trung bình

Hàm điều hòa xử sự thế nào khi lấy trung bình? Chọn một điểm của tấm và vẽ đường tròn bán kính $r$ quanh nó. Nếu $u$ điều hòa trên cả hình tròn, trung bình của $u$ trên đường tròn bằng giá trị tại tâm:
$$ u(x_0, y_0) = \frac{1}{2\pi}\int_0^{2\pi} u(x_0 + r\cos\theta,\ y_0 + r\sin\theta)\,\mathrm{d}\theta . $$ {#eq:pde-mean-value}
Trong @fig:pde-mean-value, tâm ở $(\qty{1.5}{cm}, \qty{1.5}{cm})$, nơi $T = \qty{29.02}{°C}$. Trên đường tròn bán kính \qty{1}{cm} quanh tâm, $T$ chạy từ \qty{24.31}{°C} tới \qty{38.00}{°C}, và trung bình là \qty{29.02}{°C}.

::: figure fig:pde-mean-value {fig=f4-06-mean-value width=1}
Quy tắc giá trị trung bình trong tấm của @fig:pde-plate. (a) Đường tròn bán kính $r = \qty{1}{cm}$ (màu nhấn) quanh điểm $(\qty{1.5}{cm}, \qty{1.5}{cm})$, nơi $T = \qty{29.02}{°C}$. (b) Nhiệt độ trên đường tròn theo góc $\theta$ tính từ hướng $x$ (màu nhấn). Nó đạt đỉnh \qty{38.00}{°C} ở phía hướng về dải đốt và giảm xuống \qty{24.31}{°C}, còn trung bình (nét đứt) là \qty{29.02}{°C}, đúng giá trị tại tâm.
:::

Vì sao quy tắc đúng? Gọi $M(r)$ là trung bình trên đường tròn bán kính $r$. Lấy đạo hàm dưới dấu tích phân:
$$ M'(r) = \frac{1}{2\pi}\int_0^{2\pi} \frac{\partial u}{\partial r}\,\mathrm{d}\theta = \frac{1}{2\pi r}\oint \nabla u \cdot \mathbf{n}\,\mathrm{d}s = \frac{1}{2\pi r}\iint \nabla^2 u\,\mathrm{d}A = 0 . $$
Bước ở giữa viết $\mathrm{d}s = r\,\mathrm{d}\theta$, còn bước kế tiếp là định lí divergence ở F3, Chương 8. Vậy $M$ không phụ thuộc $r$. Khi $r \to 0$, đường tròn co về tâm, và $M$ tiến tới $u(x_0, y_0)$. Trong không gian, các bước tương tự cho trung bình trên mặt cầu.

Quy tắc này có hệ quả mạnh. Hàm điều hòa $u$ không có cực đại hay cực tiểu bên trong miền xác định, trừ khi nó là hằng số. Nếu một điểm bên trong là nóng nhất, mọi đường tròn nhỏ quanh nó sẽ có trung bình thấp hơn giá trị tại đó. Vậy điểm nóng nhất và điểm lạnh nhất của tấm ở trạng thái dừng nằm trên biên. E1, Chương 4 đã rút ra cùng kết luận cho thế điện. Kết luận ấy dẫn tới định lí Earnshaw: không điện tích nào nằm cân bằng bền ở nơi không có điện tích khác. Nguồn phá vỡ quy tắc này, như @exr:pde-hot-spot cho thấy.

::: check chk:pde-laplace
1. Thanh không có nguồn có hai đầu giữ ở \qty{30}{°C} tại $x = 0$ và \qty{70}{°C} tại $x = \qty{0.40}{m}$. Nhiệt độ dừng tại $x = \qty{0.10}{m}$ bằng bao nhiêu?
2. Hàm nào trong $x^2 - y^2$, $x^2 + y^2$ và $xy$ tuân theo phương trình Laplace?
3. Biên của tấm ở trạng thái dừng luôn ở giữa \qty{10}{°C} và \qty{40}{°C}. Một điểm bên trong có thể ở \qty{45}{°C} không?
4. Trong tấm của @eq:pde-plate, nhiệt độ tại điểm $(a, a)$, phía trên đầu phải của dải đốt, bằng bao nhiêu?
:::
