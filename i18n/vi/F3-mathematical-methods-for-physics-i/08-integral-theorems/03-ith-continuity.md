---
title: Phương trình liên tục
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/03-ith-continuity.md
source_hash: "5b66b54c"
translator: agent
reviewed_by: ""
---

Nước trong một ống mềm, không khí trong một ống dẫn và điện tích trong một dây dẫn có một điểm chung: không thứ nào tự sinh ra từ hư không hay tự biến mất. Nếu lượng chất trong một miền tăng lên, thì nó đã đi vào qua mặt bao của miền. Sự cân đối sổ sách này là một định luật ở dạng tích phân. Định lí divergence biến nó thành một định luật tại từng điểm, phương trình liên tục, đúng với mọi đại lượng bảo toàn có dòng chảy.

## Dòng chảy ra khỏi một miền

Cho một chất lưu có khối lượng riêng $\rho(\mathbf{r}, t)$, tức là khối lượng trên một đơn vị thể tích, và vận tốc $\mathbf{v}(\mathbf{r}, t)$. Trong một thời gian ngắn $\mathrm{d}t$, chất lưu đi qua một mảnh nhỏ có diện tích $\mathrm{d}A$ lấp đầy một hình lăng trụ xiên có thể tích $\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$, như Chương 7 đã tìm ra cho thông lượng của một dòng chảy. Khối lượng của nó là $\rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A\,\mathrm{d}t$. Vậy vectơ $\rho\mathbf{v}$ là mật độ dòng khối lượng: khối lượng trên một đơn vị thời gian và trên một đơn vị diện tích đi qua một mặt vuông góc với dòng chảy. Đơn vị của nó là $\mathrm{kg/(m^2\,s)}$.

Lấy một miền $V$ cố định trong không gian, với mặt kín $S$, như trong @fig:ith-fluid-box. Khối lượng rời khỏi miền trong một đơn vị thời gian là thông lượng của $\rho\mathbf{v}$ ra khỏi $S$. Nếu khối lượng không được tạo ra hay mất đi trong miền, đây là tốc độ giảm của khối lượng bên trong:
$$ \frac{\mathrm{d}}{\mathrm{d}t} \int_V \rho\,\mathrm{d}V = -\oint_S \rho\,\mathbf{v}\cdot\hat{\mathbf{n}}\,\mathrm{d}A . $$ {#eq:ith-mass-integral}
Đây là định luật bảo toàn khối lượng ở dạng tích phân. Nó nói về một miền có kích thước và hình dạng bất kì. Dấu trừ cho biết một dòng chảy ra, với thông lượng dương, làm khối lượng bên trong giảm.

::: figure fig:ith-fluid-box {fig=f3-08-fluid-box width=0.8}
Một miền cố định trong không gian (cái hộp) trong một dòng khí, vẽ bằng các mũi tên của $\rho\mathbf{v}$. Khối lượng rời đi qua mặt phải nhiều hơn khối lượng đi vào qua mặt trái, nên thông lượng ra khỏi hộp dương (màu nhấn) và khối lượng bên trong giảm. Độ đậm của màu tô trong hộp chỉ khối lượng riêng, nhạt hơn ở thời điểm sau.
:::

## Định luật tại một điểm

Miền cố định, nên đạo hàm theo thời gian có thể đưa vào trong tích phân ở vế trái của @eq:ith-mass-integral, dưới dạng một đạo hàm riêng. Định lí divergence biến vế phải thành một tích phân trên $V$. Khi đó cả hai vế là các tích phân trên cùng một miền:
$$ \int_V \left( \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) \right) \mathrm{d}V = 0 . $$
Đẳng thức này đúng với mọi miền, nên, như trong @sec:ith-gauss-law, hàm dưới dấu tích phân bằng không tại mọi điểm mà nó liên tục:
$$ \frac{\partial \rho}{\partial t} + \nabla\cdot(\rho\mathbf{v}) = 0 . $$ {#eq:ith-continuity}
Đây là **phương trình liên tục**: tại mỗi điểm, khối lượng riêng giảm với tốc độ bằng tốc độ mà mật độ dòng khối lượng tỏa ra từ điểm đó. Một divergence dương của $\rho\mathbf{v}$ có nghĩa là khối lượng rời khỏi một hộp nhỏ nhiều hơn khối lượng đi vào, nên khối lượng riêng trong hộp giảm.

Các bước tương tự đúng với mọi đại lượng bảo toàn: bạn cần mật độ của nó và mật độ dòng của nó. Với điện tích, mật độ là $\rho_q$ và mật độ dòng là mật độ dòng điện $\mathbf{J}$, tức là dòng điện trên một đơn vị diện tích. Điện tích trong một miền chỉ thay đổi do dòng điện qua mặt bao của miền, nên
$$ \frac{\partial \rho_q}{\partial t} + \nabla\cdot\mathbf{J} = 0 . $$ {#eq:ith-charge-continuity}
E1 đã tìm ra cùng phương trình này cho điện tích trong @eq:mxw-continuity, từ các phương trình Maxwell. Ở đây nó đến từ sự cân đối sổ sách của một miền và từ định lí divergence, hoàn toàn không cần điện từ học.

## Dòng chảy ổn định

Trong một dòng chảy ổn định, không có gì thay đổi theo thời gian tại một điểm cho trước, nên $\partial\rho/\partial t = 0$ và phương trình liên tục trở thành $\nabla\cdot(\rho\mathbf{v}) = 0$. Khi đó thông lượng của $\rho\mathbf{v}$ ra khỏi mọi mặt kín bằng không. Hãy lấy mặt bao của một đoạn ống, như trong @fig:ith-pipe: hai đầu ống và thành ống. Không có chất lưu nào đi qua thành ống, nên khối lượng đi vào qua đầu thứ nhất sẽ đi ra qua đầu thứ hai:
$$ \rho_1 v_1 A_1 = \rho_2 v_2 A_2 , $$ {#eq:ith-pipe}
với $A$ là diện tích của mỗi đầu và $v$ là tốc độ ở đó, vuông góc với đầu ống. Dạng này coi khối lượng riêng và tốc độ là như nhau trên mỗi đầu; nếu không thì $\rho v$ là giá trị trung bình của nó trên đầu ống. Tích này là khối lượng trên một đơn vị thời gian, $\dot{m}$, như nhau qua mọi mặt cắt của ống. Một chất lỏng hầu như không thay đổi khối lượng riêng, nên với một chất lỏng $\rho$ như nhau ở hai đầu, và tốc độ lớn hơn ở chỗ ống hẹp. Với một chất lỏng, phương trình liên tục trở thành $\nabla\cdot\mathbf{v} = 0$: dòng chảy của một chất lỏng không có divergence.

::: figure fig:ith-pipe {fig=f3-08-pipe width=0.9}
Một ống thu hẹp từ đường kính \qty{5.0}{cm} xuống \qty{3.5}{cm}, với các đường dòng của một chất khí. Mặt dùng cho định luật gồm hai mặt cắt và thành ống giữa chúng (màu nhấn). Các đường dòng dồn sát nhau ở phần hẹp, nơi tốc độ lớn hơn. Các con số là của @ex:ith-pipe: cùng \qty{0.1414}{kg/s} qua mỗi mặt cắt.
:::

::: example ex:ith-pipe (Không khí qua một ống hẹp)
Không khí chảy trong một ống có đường kính $d_1 = \qty{0.050}{m}$ với tốc độ $v_1 = \qty{60}{m/s}$ và khối lượng riêng $\rho_1 = \qty{1.20}{kg/m^3}$. Ống thu hẹp lại còn $d_2 = \qty{0.035}{m}$, ở đó một cảm biến đọc được khối lượng riêng $\rho_2 = \qty{1.134}{kg/m^3}$. Tìm khối lượng trên một đơn vị thời gian, và tốc độ ở phần hẹp, trước hết như với một chất lỏng và sau đó với khối lượng riêng mà cảm biến đọc được.

*Ước lượng.* Diện tích tỉ lệ với bình phương đường kính, và $(5/3{,}5)^2$ vào khoảng 2, nên tốc độ tăng khoảng gấp đôi, lên gần \qty{120}{m/s}.

*Khối lượng trên một đơn vị thời gian.* Diện tích thứ nhất là $A_1 = \pi d_1^2/4 = \qty{1.9635e-3}{m^2}$, và
$$ \dot{m} = \rho_1 v_1 A_1 = \qty{0.1414}{kg/s} . $$

*Như với một chất lỏng.* Với cùng khối lượng riêng ở hai đầu, @eq:ith-pipe cho tốc độ $v_\text{liq} = v_1 (d_1/d_2)^2 = \qty{122.4}{m/s}$ ở phần hẹp.

*Với khối lượng riêng của cảm biến.* Diện tích thứ hai là $A_2 = \pi d_2^2/4 = \qty{9.621e-4}{m^2}$. Theo @eq:ith-pipe,
$$ v_2 = \frac{\dot{m}}{\rho_2 A_2} = \qty{129.6}{m/s} . $$

*Kiểm tra.* Không khí ở phần hẹp chảy nhanh hơn, nên áp suất của nó thấp hơn, và không khí ở áp suất thấp hơn thì kém đặc hơn: khối lượng riêng giảm 5,5 %. Khi đó cùng khối lượng cần một tốc độ lớn hơn theo thừa số $1{,}20/1{,}134$, khoảng 6 %. Về đơn vị: $(\mathrm{kg/s})/((\mathrm{kg/m^3})\,\mathrm{m^2})$ là $\mathrm{m/s}$.
:::

Trong ví dụ, không khí đạt \qty{130}{m/s} ở phần hẹp, hơn một phần ba tốc độ âm thanh, và quy tắc cho chất lỏng sai khoảng 6 %. Trong không khí quanh một chiếc ô tô trên đường, ở \qty{30}{m/s}, khối lượng riêng thay đổi chưa tới 1 %, và dòng không khí tuân theo $\nabla\cdot\mathbf{v} = 0$ với độ chính xác đó. Gần tốc độ âm thanh, khối lượng riêng thay đổi hàng chục phần trăm, và bạn cần phương trình đầy đủ.

## Điện tích tại một nút

Với một dòng điện không đổi, @eq:ith-charge-continuity cho $\nabla\cdot\mathbf{J} = 0$, và dòng điện ra khỏi mọi mặt kín bằng không. Hãy đặt một mặt kín nhỏ quanh một nút nối các dây dẫn, như trong @fig:ith-node-charge. Các dòng điện trong các dây cắt qua mặt cộng lại bằng không, khi tính dương với chiều đi ra khỏi mặt. Đây là quy tắc nút của Kirchhoff. Nó là phương trình liên tục cho điện tích, với một mặt cắt qua các dây dẫn.

::: figure fig:ith-node-charge {fig=f3-08-node-charge width=0.8}
(a) Một mặt kín (nét đứt) quanh một nút nối ba dây dẫn. Một dòng điện \qty{2.0}{A} đi vào và \qty{1.2}{A} đi ra trên một dây, nên ở trạng thái ổn định \qty{0.8}{A} đi ra trên dây thứ ba (màu nhấn). (b) Một mặt kín quanh một bản của một tụ điện. Dòng điện đi vào qua dây dẫn và không có dòng điện nào rời khỏi bản, nên điện tích bên trong mặt tăng lên.
:::

::: example ex:ith-node (Một nút và một bản tụ điện)
Một dòng điện $I_1 = \qty{2.0}{A}$ chạy vào một nút, và $I_2 = \qty{1.2}{A}$ chạy ra trên một dây thứ hai. (a) Tìm dòng điện trên dây thứ ba ở trạng thái ổn định. (b) Dây thứ ba nối tới một bản của một tụ điện, và không có dòng điện nào rời khỏi bản. Tìm điện tích mà bản nhận thêm trong thời gian $t = \qty{5.0e-3}{s}$.

*Ước lượng.* Hai con số chênh nhau ít hơn \qty{1}{A} một chút, và một dòng điện \qty{1}{A} chuyển \qty{1}{C} mỗi giây.

*Nút.* Lấy một mặt kín quanh nút. Ở trạng thái ổn định, không có điện tích nào tích tụ bên trong, nên dòng điện ra bằng không: $I_3 = I_1 - I_2 = \qty{0.8}{A}$, đi ra khỏi nút trên dây thứ ba.

*Bản tụ điện.* Lấy một mặt kín quanh bản tụ điện. Dòng điện $I_3$ đi vào, và không có dòng điện nào đi ra, nên theo dạng tích phân, điện tích bên trong tăng với tốc độ $I_3$. Trong thời gian $t$, bản nhận thêm $Q = I_3 t = \qty{4.0e-3}{C}$.

*Kiểm tra.* Điện tích trên bản tăng thêm $I_3$ mỗi giây, nên bản không ở trạng thái ổn định. Về đơn vị: một ampe nhân một giây là một culông.
:::

## Phương trình che giấu điều gì

Phương trình liên tục cần một đại lượng bảo toàn: một đại lượng không được tạo ra hay mất đi, mà chỉ được chuyển đi. Khối lượng, điện tích và năng lượng thuộc loại này. Nhiệt thì không, vì một dòng điện trong một dây dẫn hay một phản ứng trong một pin tạo ra nhiệt từ các dạng năng lượng khác. Với một đại lượng được tạo ra với tốc độ $s$ trên một đơn vị thể tích, vế phải của @eq:ith-continuity trở thành $s$ thay vì không. Điều tương tự đúng với các nguyên tử của một nguyên tố phóng xạ, chúng phân rã trong khi chuyển động. Với năng lượng trong một vật rắn đứng yên, mật độ dòng là mật độ dòng nhiệt $\mathbf{q} = -\lambda\nabla T$ của định luật Fourier trong Chương 5. Hãy lấy một vật mà độ dẫn nhiệt $\lambda$ và nhiệt dung trên một đơn vị thể tích như nhau ở mọi nơi. Khi đó phương trình liên tục cho năng lượng của nó, không có nguồn, nối tốc độ thay đổi của nhiệt độ tại một điểm với divergence của gradient của nhiệt độ. Đó là phương trình truyền nhiệt, mà F4 giải; [@feynman1964, Chapter 3] suy ra nó theo cách này.

Dạng vi phân cũng cần một khối lượng riêng trơn và một vận tốc trơn. Qua một sóng xung kích, như mặt đầu của luồng nổ của một vụ nổ hay sóng xung kích phía trước một máy bay phản lực bay nhanh hơn âm thanh, khối lượng riêng nhảy vọt trong một lớp mỏng. Ở đó các đạo hàm không xác định, nhưng dạng tích phân @eq:ith-mass-integral vẫn đúng với một hộp nằm vắt qua sóng xung kích. Nó cho bước nhảy của khối lượng riêng từ bước nhảy của tốc độ. Đây là một lí do để các chương trình tính dòng không khí quanh một máy bay phản lực dùng dạng tích phân, từng ô một, chứ không dùng dạng vi phân.

::: check chk:ith-continuity
1. Một con sông rộng \qty{20}{m} chảy với tốc độ \qty{1.5}{m/s}. Ở hạ lưu nó mở rộng ra \qty{50}{m} với cùng độ sâu. Tìm tốc độ của nó ở đó, và cho biết bạn dùng định luật nào.
2. Một dòng chảy của một chất lỏng trong một mặt phẳng có vận tốc $\mathbf{v} = k(x\,\hat{\mathbf{x}} - y\,\hat{\mathbf{y}})$, với một hằng số $k$. Chứng tỏ rằng nó tuân theo phương trình liên tục cho một chất lỏng. Dòng chảy $\mathbf{v} = k(x\,\hat{\mathbf{x}} + y\,\hat{\mathbf{y}})$ có tuân theo phương trình đó không?
:::
