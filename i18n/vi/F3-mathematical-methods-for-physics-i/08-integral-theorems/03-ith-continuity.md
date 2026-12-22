---
title: Phương trình liên tục
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/03-ith-continuity.md
source_hash: "85a689c4"
translator: agent
reviewed_by: ""
---

Nước trong một ống mềm, không khí trong một ống dẫn và điện tích trong một dây dẫn không bao giờ tự sinh ra từ hư không hay tự biến mất. Nếu lượng chất trong một miền tăng lên, thì nó đã đi vào qua mặt bao của miền. Sự cân đối sổ sách này là một định luật ở dạng tích phân, và định lí divergence biến nó thành một định luật tại từng điểm: phương trình liên tục.

## Dòng chảy ra khỏi một miền

Cho một chất lưu có khối lượng riêng $\rho(\mathbf{r}, t)$ và vận tốc $\mathbf{v}(\mathbf{r}, t)$. Trong một thời gian $\mathrm{d}t$, chất lưu đi qua một mảnh nhỏ có diện tích $\mathrm{d}A$ lấp đầy một hình lăng trụ xiên có thể tích $\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$, như trong Chương 7, với khối lượng $\rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$. Vậy $\rho\mathbf{v}$ là mật độ dòng khối lượng: khối lượng trên một đơn vị thời gian và trên một đơn vị diện tích đi qua một mặt vuông góc với dòng chảy, tính bằng $\mathrm{kg/(m^2\,s)}$.

Lấy một miền $V$ cố định trong không gian, với mặt kín $S$, như trong @fig:ith-fluid-box. Nếu khối lượng không được tạo ra hay mất đi trong miền, khối lượng bên trong giảm với tốc độ mà thông lượng của $\rho\mathbf{v}$ mang nó ra qua $S$:
$$ \frac{\mathrm{d}}{\mathrm{d}t} \int_V \rho\,\mathrm{d}V = -\oint_S \rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-mass-integral}
Đây là định luật bảo toàn khối lượng ở dạng tích phân. Dấu trừ cho biết một dòng chảy ra, với thông lượng dương, làm khối lượng bên trong giảm.

::: figure fig:ith-fluid-box {fig=f3-08-fluid-box width=0.8}
Một miền cố định trong không gian (cái hộp) trong một dòng khí, vẽ bằng các mũi tên của $\rho\mathbf{v}$. Khối lượng rời đi qua mặt phải nhiều hơn khối lượng đi vào qua mặt trái, nên thông lượng ra ngoài dương (màu nhấn) và khối lượng bên trong giảm. Độ đậm của màu tô chỉ khối lượng riêng, nhạt hơn ở thời điểm sau.
:::

## Định luật tại một điểm

Miền cố định, nên đạo hàm theo thời gian đi vào trong tích phân ở vế trái của @eq:ith-mass-integral dưới dạng một đạo hàm riêng. Định lí divergence biến vế phải thành một tích phân trên $V$:
$$ \int_V \left( \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) \right) \mathrm{d}V = 0 . $$
Đẳng thức này đúng với mọi miền, nên, như trong @sec:ith-gauss-law, hàm dưới dấu tích phân bằng không tại mọi điểm mà nó liên tục:
$$ \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0 . $$ {#eq:ith-continuity}
Đây là **phương trình liên tục**. Ở nơi $\rho\mathbf{v}$ có divergence dương, khối lượng rời khỏi một hộp nhỏ nhiều hơn khối lượng đi vào, và khối lượng riêng trong hộp giảm.

Các bước tương tự đúng với mọi đại lượng bảo toàn có một mật độ và một mật độ dòng. Với điện tích, đó là $\rho_q$ và mật độ dòng điện $\mathbf{J}$, tức là dòng điện trên một đơn vị diện tích, nên
$$ \frac{\partial \rho_q}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:ith-charge-continuity}
@eq:mxw-continuity tìm ra phương trình này từ các phương trình Maxwell. Ở đây nó chỉ đến từ sự cân đối sổ sách và định lí divergence, không cần điện từ học.

## Dòng chảy ổn định

Trong một dòng chảy ổn định, không có gì thay đổi theo thời gian tại một điểm cho trước, nên $\partial\rho/\partial t = 0$, $\nabla\cdot(\rho\mathbf{v}) = 0$ và thông lượng của $\rho\mathbf{v}$ ra khỏi mọi mặt kín bằng không. Hãy lấy mặt bao của một đoạn ống, như trong @fig:ith-pipe: hai đầu ống và thành ống. Không có chất lưu nào đi qua thành ống, nên khối lượng đi vào qua một đầu sẽ đi ra qua đầu kia:
$$ \rho_1 v_1 A_1 = \rho_2 v_2 A_2 , $$ {#eq:ith-pipe}
với $A$ là diện tích của mỗi đầu và $v$ là tốc độ ở đó, vuông góc với đầu ống. Nếu $\rho$ và $v$ thay đổi trên một đầu, $\rho v$ là giá trị trung bình của nó. Tích này là khối lượng trên một đơn vị thời gian, $\dot{m}$, như nhau qua mọi mặt cắt. Một chất lỏng hầu như không thay đổi khối lượng riêng, nên tốc độ của nó lớn hơn ở chỗ ống hẹp, và phương trình liên tục của nó trở thành $\nabla\cdot\mathbf{v} = 0$.

::: figure fig:ith-pipe {fig=f3-08-pipe width=0.9}
Một ống thu hẹp từ đường kính \qty{5.0}{cm} xuống \qty{3.5}{cm}, với các đường dòng của một chất khí. Mặt dùng cho định luật gồm hai mặt cắt và thành ống giữa chúng (màu nhấn). Các đường dòng dồn sát nhau ở phần hẹp, nơi tốc độ lớn hơn. Các con số là của @ex:ith-pipe: cùng \qty{0.1414}{kg/s} qua mỗi mặt cắt.
:::

::: example ex:ith-pipe (Không khí qua một ống hẹp)
Không khí chảy trong một ống có đường kính $d_1 = \qty{0.050}{m}$ với tốc độ $v_1 = \qty{60}{m/s}$ và khối lượng riêng $\rho_1 = \qty{1.20}{kg/m^3}$. Ống thu hẹp lại còn $d_2 = \qty{0.035}{m}$, ở đó một cảm biến đọc được khối lượng riêng $\rho_2 = \qty{1.134}{kg/m^3}$. Tìm khối lượng trên một đơn vị thời gian, và tốc độ ở phần hẹp, trước hết như với một chất lỏng và sau đó với khối lượng riêng của cảm biến.

*Ước lượng.* Diện tích tỉ lệ với bình phương đường kính, và $(5/3{,}5)^2$ vào khoảng 2, nên tốc độ tăng khoảng gấp đôi.

*Khối lượng trên một đơn vị thời gian.* Diện tích thứ nhất là $A_1 = \pi d_1^2/4 = \qty{1.9635e-3}{m^2}$, và
$$ \dot{m} = \rho_1 v_1 A_1 = \qty{0.1414}{kg/s} . $$

*Như với một chất lỏng.* Với cùng khối lượng riêng ở hai đầu, @eq:ith-pipe cho $v_\text{liq} = v_1 (d_1/d_2)^2 = \qty{122.4}{m/s}$.

*Với khối lượng riêng của cảm biến.* Diện tích thứ hai là $A_2 = \pi d_2^2/4 = \qty{9.621e-4}{m^2}$. Theo @eq:ith-pipe,
$$ v_2 = \frac{\dot{m}}{\rho_2 A_2} = \qty{129.6}{m/s} . $$

*Kiểm tra.* Không khí chảy nhanh hơn ở phần hẹp có áp suất thấp hơn và kém đặc hơn 5,5 %. Vì thế nó cần một tốc độ lớn hơn theo thừa số $1{,}20/1{,}134$, khoảng 6 %. Về đơn vị: $(\mathrm{kg/s})/((\mathrm{kg/m^3})\,\mathrm{m^2})$ là $\mathrm{m/s}$.
:::

Ở \qty{130}{m/s}, hơn một phần ba tốc độ âm thanh, quy tắc cho chất lỏng sai khoảng 6 %. Quanh một chiếc ô tô ở \qty{30}{m/s}, khối lượng riêng thay đổi chưa tới 1 %, và không khí tuân theo $\nabla\cdot\mathbf{v} = 0$ với độ chính xác đó. Gần tốc độ âm thanh, bạn cần phương trình đầy đủ.

## Điện tích tại một nút

Với một dòng điện không đổi, @eq:ith-charge-continuity cho $\nabla\cdot\mathbf{J} = 0$, và dòng điện ra khỏi mọi mặt kín bằng không. Vậy các dòng điện trong các dây cắt qua một mặt kín nhỏ quanh một nút, như trong @fig:ith-node-charge, cộng lại bằng không, khi tính dương theo chiều đi ra. Đây là quy tắc nút của Kirchhoff: phương trình liên tục cho một mặt cắt qua các dây dẫn. Một mặt kín quanh một bản tụ điện, như trong hình (b), cho dòng điện đi vào mà không cho đi ra. Vì vậy điện tích bên trong tăng với tốc độ bằng dòng điện, và dòng điện không còn là không đổi.

::: figure fig:ith-node-charge {fig=f3-08-node-charge width=0.8}
(a) Một mặt kín (nét đứt) quanh một nút nối ba dây dẫn. Một dòng điện \qty{2.0}{A} đi vào và \qty{1.2}{A} đi ra trên một dây, nên ở trạng thái ổn định \qty{0.8}{A} đi ra trên dây thứ ba (màu nhấn). (b) Một mặt kín quanh một bản của một tụ điện. Dòng điện đi vào qua dây dẫn và không có dòng nào rời đi, nên điện tích bên trong tăng lên.
:::

## Phương trình che giấu điều gì

Phương trình liên tục cần một đại lượng bảo toàn, một đại lượng chỉ được chuyển đi, không bao giờ được tạo ra hay mất đi: khối lượng, điện tích hay năng lượng. Nhiệt thì không: một dòng điện trong một dây dẫn hay một phản ứng trong một pin tạo ra nhiệt từ các dạng năng lượng khác. Với một đại lượng được tạo ra với tốc độ $s$ trên một đơn vị thể tích, vế phải của @eq:ith-continuity trở thành $s$ thay vì không. Với các nguyên tử của một nguyên tố phóng xạ, vốn phân rã trong khi chuyển động, $s$ âm. Với năng lượng trong một vật rắn đứng yên, mật độ dòng là mật độ dòng nhiệt $\mathbf{q} = -\lambda\nabla T$ của định luật Fourier trong Chương 5. Nếu $\lambda$ và nhiệt dung trên một đơn vị thể tích không đổi, phương trình này nối tốc độ thay đổi của nhiệt độ với divergence của gradient của nó. Đó là phương trình truyền nhiệt, mà F4 giải. [@feynman1964, Chapter 3] suy ra nó theo cách này.

Dạng vi phân cũng cần một khối lượng riêng và một vận tốc trơn. Qua một sóng xung kích, như ở phía trước một luồng nổ hay một máy bay phản lực bay nhanh hơn âm thanh, khối lượng riêng nhảy vọt trong một lớp mỏng. Ở đó các đạo hàm không xác định, nhưng dạng tích phân @eq:ith-mass-integral vẫn đúng với một hộp nằm vắt qua sóng xung kích. Nó cho bước nhảy của khối lượng riêng từ bước nhảy của tốc độ. Đây là một lí do để các chương trình tính dòng không khí quanh một máy bay phản lực dùng dạng tích phân, từng ô một.

::: check chk:ith-continuity
1. Một con sông rộng \qty{20}{m} chảy với tốc độ \qty{1.5}{m/s}. Ở hạ lưu nó mở rộng ra \qty{50}{m} với cùng độ sâu. Tìm tốc độ của nó ở đó, và cho biết bạn dùng định luật nào.
2. Một dòng chảy của một chất lỏng trong một mặt phẳng có vận tốc $\mathbf{v} = k(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, với một hằng số $k$. Chứng tỏ rằng nó tuân theo phương trình liên tục cho một chất lỏng. Dòng chảy $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ có tuân theo phương trình đó không?
:::
