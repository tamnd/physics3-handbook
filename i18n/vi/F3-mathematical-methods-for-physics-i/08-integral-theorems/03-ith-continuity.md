---
title: Phương trình liên tục
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/03-ith-continuity.md
source_hash: "141ef571"
translator: agent
reviewed_by: ""
---

Khi tưới cây, bạn lấy ngón tay bịt bớt miệng ống, và nước phun ra nhanh hơn. Nước không thể dồn lại trong ống hay biến mất dọc đường, nên bao nhiêu nước đi vào thì bấy nhiêu nước phải đi ra, nay qua một lỗ nhỏ hơn. Điện tích trong dây dẫn và không khí trong ống dẫn cũng như vậy.

Đây là chuyện sổ sách: nếu lượng chất trong một miền tăng lên thì phần tăng đã đi vào qua mặt bao của miền. Viết thành công thức, đó là một định luật ở dạng tích phân. Định lí divergence chuyển nó thành một định luật tại từng điểm, gọi là phương trình liên tục.

## Dòng chảy ra khỏi một miền

Xét một chất lưu có khối lượng riêng $\rho(\mathbf{r}, t)$ và vận tốc $\mathbf{v}(\mathbf{r}, t)$. Trong khoảng thời gian $\mathrm{d}t$, chất lưu đi qua một mảnh nhỏ có diện tích $\mathrm{d}A$ lấp đầy một hình lăng trụ xiên, như trong Chương 7. Thể tích của lăng trụ là $\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$, và khối lượng là $\rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$. Vậy $\rho\mathbf{v}$ là mật độ dòng khối lượng. Nó cho biết bao nhiêu khối lượng đi qua một đơn vị diện tích vuông góc với dòng chảy trong một đơn vị thời gian, tính bằng $\mathrm{kg/(m^2\,s)}$.

Lấy một miền $V$ cố định trong không gian, với mặt kín $S$, như trong @fig:ith-fluid-box. Nếu khối lượng không được tạo ra hay mất đi trong miền, khối lượng bên trong giảm đúng bằng tốc độ mà dòng $\rho\mathbf{v}$ mang nó ra qua $S$:
$$ \frac{\mathrm{d}}{\mathrm{d}t} \int_V \rho\,\mathrm{d}V = -\oint_S \rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-mass-integral}
Đây là định luật bảo toàn khối lượng ở dạng tích phân. Dấu trừ cho biết một dòng chảy ra, với thông lượng dương, làm khối lượng bên trong giảm.

::: figure fig:ith-fluid-box {fig=f3-08-fluid-box width=0.8}
Một miền cố định trong không gian (cái hộp) trong một dòng khí, vẽ bằng các mũi tên của $\rho\mathbf{v}$. Khối lượng rời đi qua mặt phải nhiều hơn khối lượng đi vào qua mặt trái, nên thông lượng ra ngoài dương (màu nhấn) và khối lượng bên trong giảm. Màu tô càng đậm thì khối lượng riêng càng lớn; ở thời điểm sau, màu nhạt hơn.
:::

## Định luật tại một điểm

Miền cố định, nên ở vế trái của @eq:ith-mass-integral ta đưa được đạo hàm theo thời gian vào trong tích phân, dưới dạng đạo hàm riêng. Định lí divergence cũng chuyển vế phải thành một tích phân trên $V$, và gộp lại ta có
$$ \int_V \left( \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) \right) \mathrm{d}V = 0 . $$
Đẳng thức này đúng với mọi miền. Vì thế, như trong @sec:ith-gauss-law, hàm dưới dấu tích phân bằng không tại mọi điểm mà nó liên tục:
$$ \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0 . $$ {#eq:ith-continuity}
Đây là **phương trình liên tục**. Ở nơi $\rho\mathbf{v}$ có divergence dương, khối lượng rời khỏi một hộp nhỏ nhiều hơn khối lượng đi vào, và khối lượng riêng trong hộp giảm.

Các bước tương tự đúng với mọi đại lượng bảo toàn có một mật độ và một mật độ dòng. Với điện tích, đó là $\rho_q$ và mật độ dòng điện $\mathbf{J}$, tức là dòng điện trên một đơn vị diện tích, nên
$$ \frac{\partial \rho_q}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:ith-charge-continuity}
@eq:mxw-continuity tìm ra phương trình này từ các phương trình Maxwell. Ở đây chỉ cần tính sổ và dùng định lí divergence là đủ, không cần đến điện từ học.

## Dòng chảy ổn định

Trong một dòng chảy ổn định, không có gì thay đổi theo thời gian tại một điểm cho trước, nên $\partial\rho/\partial t = 0$. Khi đó $\nabla\cdot(\rho\mathbf{v}) = 0$, và thông lượng của $\rho\mathbf{v}$ ra khỏi mọi mặt kín bằng không. Hãy lấy mặt bao của một đoạn ống, như trong @fig:ith-pipe: hai đầu ống và thành ống. Không có chất lưu nào đi qua thành ống, nên khối lượng đi vào qua một đầu sẽ đi ra qua đầu kia:
$$ \rho_1 v_1 A_1 = \rho_2 v_2 A_2 , $$ {#eq:ith-pipe}
với $A$ là diện tích của mỗi đầu và $v$ là tốc độ ở đó, vuông góc với mặt đầu ống. (Nếu $\rho$ và $v$ thay đổi trên một đầu, hãy hiểu $\rho v$ là giá trị trung bình.) Tích này là khối lượng đi qua trong một đơn vị thời gian, $\dot{m}$, như nhau ở mọi mặt cắt. Khối lượng riêng của chất lỏng hầu như không đổi, nên tốc độ phải tăng ở chỗ ống hẹp, như dưới ngón tay của bạn. Với chất lỏng, phương trình liên tục trở thành $\nabla\cdot\mathbf{v} = 0$.

::: figure fig:ith-pipe {fig=f3-08-pipe width=0.9}
Một ống thu hẹp từ đường kính \qty{5.0}{cm} xuống \qty{3.5}{cm}, với các đường dòng của một chất khí. Mặt dùng cho định luật gồm hai mặt cắt và thành ống giữa chúng (màu nhấn). Các đường dòng dồn sát nhau ở phần hẹp, nơi tốc độ lớn hơn. Các con số là của @ex:ith-pipe: cùng \qty{0.1414}{kg/s} qua mỗi mặt cắt.
:::

::: example ex:ith-pipe (Không khí qua một ống hẹp)
Không khí chảy trong một ống có đường kính $d_1 = \qty{0.050}{m}$ với tốc độ $v_1 = \qty{60}{m/s}$ và khối lượng riêng $\rho_1 = \qty{1.20}{kg/m^3}$. Ống thu hẹp lại còn $d_2 = \qty{0.035}{m}$, ở đó một cảm biến đo được khối lượng riêng $\rho_2 = \qty{1.134}{kg/m^3}$. Tìm khối lượng khí đi qua trong một đơn vị thời gian. Sau đó tìm tốc độ ở phần hẹp, trước hết như với một chất lỏng, rồi với khối lượng riêng mà cảm biến đo được.

*Ước lượng.* Diện tích tỉ lệ với bình phương đường kính, và $(5/3{,}5)^2$ vào khoảng 2, nên tốc độ tăng khoảng gấp đôi.

*Khối lượng trên một đơn vị thời gian.* Diện tích thứ nhất là $A_1 = \pi d_1^2/4 = \qty{1.9635e-3}{m^2}$, và
$$ \dot{m} = \rho_1 v_1 A_1 = \qty{0.1414}{kg/s} . $$

*Như với một chất lỏng.* Với cùng khối lượng riêng ở hai đầu, @eq:ith-pipe cho $v_\text{liq} = v_1 (d_1/d_2)^2 = \qty{122.4}{m/s}$.

*Với khối lượng riêng của cảm biến.* Diện tích thứ hai là $A_2 = \pi d_2^2/4 = \qty{9.621e-4}{m^2}$. Theo @eq:ith-pipe,
$$ v_2 = \frac{\dot{m}}{\rho_2 A_2} = \qty{129.6}{m/s} . $$

*Kiểm tra.* Không khí chảy nhanh hơn ở phần hẹp có áp suất thấp hơn và loãng hơn 5,5 %. Vì thế tốc độ phải lớn hơn $1{,}20/1{,}134$ lần, tức là khoảng 6 %. Về đơn vị: $(\mathrm{kg/s})/((\mathrm{kg/m^3})\,\mathrm{m^2})$ là $\mathrm{m/s}$.
:::

Ở \qty{130}{m/s}, hơn một phần ba tốc độ âm thanh, quy tắc cho chất lỏng sai khoảng 6 %. Quanh một chiếc ô tô chạy \qty{30}{m/s}, khối lượng riêng thay đổi chưa tới 1 %, nên ở đó bạn có thể coi không khí như một chất lỏng, với $\nabla\cdot\mathbf{v} = 0$. Gần tốc độ âm thanh, bạn cần phương trình đầy đủ.

## Điện tích tại một nút

Với một dòng điện không đổi, @eq:ith-charge-continuity cho $\nabla\cdot\mathbf{J} = 0$, và dòng điện ra khỏi mọi mặt kín bằng không. Hãy vẽ một mặt kín nhỏ quanh chỗ nối của các dây dẫn, như trong @fig:ith-node-charge. Các dòng điện đi qua mặt này, tính dương theo chiều đi ra, có tổng bằng không. Đây là quy tắc nút của Kirchhoff: phương trình liên tục cho một mặt cắt qua các dây dẫn.

Với tụ điện thì khác. Một mặt kín quanh một bản tụ, như trong hình (b), có dòng điện đi vào mà không có dòng nào đi ra. Điện tích bên trong tăng với tốc độ bằng cường độ dòng điện, và trạng thái này không còn ổn định.

::: figure fig:ith-node-charge {fig=f3-08-node-charge width=0.8}
(a) Một mặt kín (nét đứt) quanh một nút nối ba dây dẫn. Một dòng điện \qty{2.0}{A} đi vào và \qty{1.2}{A} đi ra trên một dây, nên ở trạng thái ổn định \qty{0.8}{A} đi ra trên dây thứ ba (màu nhấn). (b) Một mặt kín quanh một bản của một tụ điện. Dòng điện đi vào qua dây dẫn và không có dòng nào rời đi, nên điện tích bên trong tăng lên.
:::

## Phương trình che giấu điều gì

Phương trình liên tục cần một đại lượng bảo toàn, chỉ chuyển từ chỗ này sang chỗ khác mà không bao giờ sinh ra hay mất đi: khối lượng, điện tích hay năng lượng. Nhiệt không thuộc loại này, vì dòng điện trong dây dẫn tạo ra nhiệt từ một dạng năng lượng khác, và phản ứng trong một viên pin cũng vậy. Với một đại lượng được tạo ra với tốc độ $s$ trên một đơn vị thể tích, vế phải của @eq:ith-continuity là $s$ thay vì số không. Với các nguyên tử của một nguyên tố phóng xạ, vừa chuyển động vừa phân rã, $s$ âm. Với năng lượng trong một vật rắn đứng yên, mật độ dòng là mật độ dòng nhiệt $\mathbf{q} = -\lambda\nabla T$ của định luật Fourier trong Chương 5. Giả sử $\lambda$ và nhiệt dung trên một đơn vị thể tích không đổi. Khi đó tốc độ thay đổi của nhiệt độ gắn với divergence của gradient nhiệt độ. Đây là phương trình truyền nhiệt. [@feynman1964, Chapter 3] suy ra nó theo cách này, và F4 giải nó.

Dạng vi phân cũng cần một khối lượng riêng và một vận tốc trơn. Qua một sóng xung kích, chẳng hạn ở phía trước một vụ nổ hay một máy bay phản lực bay nhanh hơn âm thanh, khối lượng riêng nhảy vọt trong một lớp mỏng. Ở đó các đạo hàm không xác định. Nhưng dạng tích phân @eq:ith-mass-integral vẫn đúng với một hộp nằm vắt qua sóng xung kích, và từ bước nhảy của tốc độ ta tính được bước nhảy của khối lượng riêng. Đây là một lí do để các chương trình tính dòng không khí quanh máy bay phản lực dùng dạng tích phân cho từng ô một.

::: check chk:ith-continuity
1. Một con sông rộng \qty{20}{m} chảy với tốc độ \qty{1.5}{m/s}. Ở hạ lưu nó mở rộng ra \qty{50}{m} với cùng độ sâu. Tìm tốc độ của nó ở đó, và cho biết bạn dùng định luật nào.
2. Một dòng chảy của một chất lỏng trong một mặt phẳng có vận tốc $\mathbf{v} = k(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, với một hằng số $k$. Chứng tỏ rằng nó tuân theo phương trình liên tục cho một chất lỏng. Dòng chảy $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ có tuân theo phương trình đó không?
:::
