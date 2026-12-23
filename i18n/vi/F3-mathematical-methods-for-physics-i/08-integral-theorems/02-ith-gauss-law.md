---
title: Định luật Gauss ở hai dạng
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/02-ith-gauss-law.md
source_hash: "c7b94350"
translator: agent
reviewed_by: ""
---

Giả sử trên bàn có một chiếc hộp khóa kín, và bạn có một máy đo điện trường. Hãy rà máy khắp mặt ngoài của hộp và cộng thông lượng qua các mặt. Thế là bạn biết điện tích bên trong mà không cần mở hộp. Đó là định luật Gauss: thông lượng điện trường ra khỏi một mặt kín bằng điện tích bên trong chia cho $\varepsilon_0$.

E1 đã nêu định luật này như một kết quả có sẵn. Ở đây ta suy ra nó từ định lí divergence và trường của một điện tích điểm. Sau đó, cũng nhờ định lí này, ta chuyển định luật thành một phát biểu cho từng điểm của không gian, rồi quay ngược lại. Với trọng trường, các bước vẫn như vậy.

## Mọi mặt bao quanh một điện tích

Một điện tích điểm $q$ ở gốc tọa độ có trường
$$ \mathbf{E} = \frac{q}{4\pi\varepsilon_0}\,\frac{\hat{\mathbf{r}}}{r^2} . $$ {#eq:ith-point-field}
Trên một mặt cầu bán kính $R$ quanh điện tích, trường hướng thẳng ra ngoài, với độ lớn $q/(4\pi\varepsilon_0 R^2)$. Diện tích mặt cầu là $4\pi R^2$. Vậy thông lượng ra ngoài bằng $q/\varepsilon_0$, dù bán kính là bao nhiêu.

Bây giờ lấy một mặt kín $S$ bất kì bao quanh điện tích, như hình lập phương B của @fig:ith-predict, và một mặt cầu nhỏ quanh điện tích nằm trong $S$. Trong miền giữa hai mặt, trường trơn và có divergence bằng không, như @sec:ith-gauss-theorem đã tìm ra với $\hat{\mathbf{r}}/r^2$. Vậy theo định lí divergence, thông lượng tổng ra khỏi miền này bằng không. Biên của miền gồm hai phần. Trên $S$, pháp tuyến của miền hướng ra ngoài, còn trên mặt cầu nhỏ nó hướng vào trong, về phía điện tích. Vậy thông lượng đi vào miền qua mặt cầu nhỏ sẽ đi ra qua $S$, và cả hai đều bằng $q/\varepsilon_0$.

Do đó mọi mặt kín bao quanh điện tích đều có thông lượng $q/\varepsilon_0$, và mặt cầu A cùng hình lập phương B của @fig:ith-predict có cùng thông lượng. Các phần xa của hình lập phương nằm trong trường yếu hơn và nghiêng so với trường, nhưng diện tích của chúng lớn hơn, đủ bù cho cả hai điều đó.

Bạn cũng có thể thấy trực tiếp vì sao hình dạng không quan trọng (@fig:ith-any-surface). Từ điện tích, vẽ một hình nón mảnh có góc khối $\mathrm{d}\Omega$. Nó cắt $S$ theo một mảnh nhỏ có diện tích $\mathrm{d}A$ ở khoảng cách $r$, có pháp tuyến hợp với $\hat{\mathbf{r}}$ một góc $\alpha$. Góc khối của mảnh là
$$ \mathrm{d}\Omega = \frac{\cos\alpha\,\mathrm{d}A}{r^2} , $$ {#eq:ith-solid-angle}
và thông lượng của trường qua mảnh là $E \cos\alpha\,\mathrm{d}A = (q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$. Khoảng cách và độ nghiêng không còn trong công thức: các hình nón có cùng góc khối mang cùng một thông lượng, dù mặt $S$ cắt chúng ở đâu. Các hình nón lấp đầy một góc khối $4\pi$, nên tổng bằng $q/\varepsilon_0$, như trong @sec:gau-law.

::: figure fig:ith-any-surface {fig=f3-08-any-surface width=0.8 interactive=any-surface}
Mặt cắt của một mặt kín có hình dạng kì lạ bao quanh một điện tích điểm $q$, với một hình nón mảnh từ điện tích (màu nhấn) cắt mặt kín theo một mảnh. Mảnh này ở khoảng cách $r$, nghiêng một góc $\alpha$ so với phương xuyên tâm, và có thông lượng $(q/4\pi\varepsilon_0)\,\mathrm{d}\Omega$ với mọi vị trí của hình nón. Nếu bạn đổi hình dạng của mặt hay xoay hình nón, thông lượng qua mảnh và thông lượng tổng, $q/\varepsilon_0$, vẫn không đổi.
:::

## Điện tích ở bên ngoài

Nếu điện tích ở bên ngoài mặt kín, trường ở bên trong trơn và có divergence bằng không, nên theo định lí divergence, thông lượng ra ngoài bằng không. Các hình nón cũng nói như vậy. Một hình nón gặp mặt kín thì đi vào bao nhiêu lần sẽ đi ra bấy nhiêu lần: trong @fig:ith-charge-outside, mỗi chiều một lần. Các mảnh có cùng độ lớn thông lượng nhưng ngược dấu. Vậy củ khoai tây C của @fig:ith-predict có thông lượng bằng không, dù các đường sức xuyên qua nó.

::: figure fig:ith-charge-outside {fig=f3-08-charge-outside width=0.8}
Một mặt kín với một điện tích điểm ở bên ngoài. Mỗi hình nón từ điện tích gặp mặt kín này thì gặp nó hai lần: ở một mảnh gần, nơi trường đi vào (thông lượng âm), và ở một mảnh xa, nơi trường đi ra (thông lượng dương, màu nhấn). Mảnh xa lớn hơn, trường ở đó yếu hơn, và hai thông lượng triệt tiêu nhau.
:::

Trường của nhiều điện tích cộng lại với nhau, và thông lượng của chúng cũng vậy. Một điện tích $q$ bên trong $S$ đóng góp $q/\varepsilon_0$, còn một điện tích bên ngoài không đóng góp gì. Vậy với mọi mặt kín $S$,
$$ \oint_S \mathbf{E}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = \frac{Q_\text{enc}}{\varepsilon_0} , $$ {#eq:ith-gauss-integral}
với $Q_\text{enc}$ là điện tích bên trong $S$, như trong @eq:gau-law. Một định luật liên hệ một tích phân trên một mặt, hay quanh một vòng, với một lượng ở bên trong gọi là **dạng tích phân của một định luật**.

## Từ mặt kín đến từng điểm

Bây giờ cho điện tích phân bố trong không gian với mật độ điện tích $\rho_q$. (Như trong phần còn lại của cuốn sách, $\rho$ vẫn là khối lượng trên một đơn vị thể tích.) Điện tích bên trong $S$ là tích phân của $\rho_q$ trên miền $V$ bên trong, và định lí divergence biến vế trái của @eq:ith-gauss-integral thành một tích phân trên cùng miền đó:
$$ \int_V \nabla\cdot\mathbf{E}\,\mathrm{d}V = \int_V \frac{\rho_q}{\varepsilon_0}\,\mathrm{d}V . $$
Nói chung, hai tích phân bằng nhau chưa có nghĩa là hai hàm dưới dấu tích phân bằng nhau. Nhưng đẳng thức này đúng với mọi miền $V$, và như vậy mạnh hơn nhiều. Giả sử tại một điểm $P$ nào đó, hàm bên trái lớn hơn hàm bên phải. Cả hai đều liên tục, nên hàm bên trái sẽ lớn hơn trong cả một quả cầu nhỏ quanh $P$, và các tích phân trên quả cầu đó sẽ khác nhau. Vậy hai hàm dưới dấu tích phân bằng nhau tại mọi điểm:
$$ \nabla\cdot\mathbf{E} = \frac{\rho_q}{\varepsilon_0} . $$ {#eq:ith-gauss-differential}

Đây là định luật Gauss tại một điểm: divergence của trường bằng mật độ điện tích ở đó, chia cho $\varepsilon_0$. Một định luật liên hệ các đạo hàm của một trường tại một điểm với một nguồn tại cùng điểm đó gọi là **dạng vi phân của một định luật**. Một hộp nhỏ, như trong @fig:ith-small-box, chứa điện tích $\rho_q\,\Delta V$, nên theo dạng tích phân, thông lượng ra khỏi hộp là $\rho_q\,\Delta V/\varepsilon_0$, còn theo @eq:ith-box-flux thì đó là $(\nabla\cdot\mathbf{E})\,\Delta V$.

::: figure fig:ith-small-box {fig=f3-08-small-box width=0.7}
Một hộp nhỏ trong một miền có điện tích. Trường (các mũi tên) ở phía xa của hộp mạnh hơn một chút so với ở phía gần, và hiệu đó, cộng trên các mặt, là thông lượng ra khỏi hộp (màu nhấn), $(\nabla\cdot\mathbf{E})\,\Delta V$. Theo định luật Gauss, nó bằng điện tích trong hộp chia cho $\varepsilon_0$, nên divergence bằng $\rho_q/\varepsilon_0$.
:::

Đường quay về ngắn hơn: lấy tích phân @eq:ith-gauss-differential trên một miền $V$ bất kì và dùng định lí divergence ở vế trái, bạn được @eq:ith-gauss-integral. Vậy với một trường trơn, hai dạng nói cùng một điều, nhưng mỗi dạng hợp với một loại việc. Với dạng tích phân, bạn tìm được trường của một vật có tính đối xứng chỉ trong một dòng. Với dạng vi phân, bạn tìm được điện tích từ một trường đã biết, và đây là dạng có mặt trong các phương trình Maxwell ở E1. Các chương trình tính trường trên một lưới cũng dùng dạng này. @fig:ith-ball-field cho thấy cả hai dạng với quả cầu của ví dụ tiếp theo.

::: figure fig:ith-ball-field {fig=f3-08-ball-field width=0.8}
Trường của một quả cầu bán kính \qty{0.10}{m} có điện tích \qty{5.0}{nC} phân bố đều trong nó. Độ lớn của trường tăng tỉ lệ với $r$ bên trong quả cầu và giảm theo $1/r^2$ bên ngoài, với giá trị lớn nhất \qty{4494}{N/C} ở bề mặt (màu nhấn). Các chấm đánh dấu ba giá trị của @ex:ith-ball. Đường nét đứt là $\nabla\cdot\mathbf{E}$ theo đơn vị $\rho_q/\varepsilon_0$: bằng 1 bên trong quả cầu và bằng 0 bên ngoài.
:::

::: example ex:ith-ball (Trường của một quả cầu tích điện)
Một quả cầu bán kính $R = \qty{0.10}{m}$ chứa điện tích $Q = \qty{5.0e-9}{C}$, phân bố đều. Dùng $\varepsilon_0 = \const{epsilon_0}$. Bằng dạng tích phân, tìm trường tại $r_1 = \qty{0.050}{m}$ và $r_2 = \qty{0.20}{m}$ tính từ tâm và ở bề mặt. Sau đó kiểm tra dạng vi phân bên trong.

*Ước lượng.* Ở bên ngoài, quả cầu tác dụng như một điện tích điểm: ở \qty{0.20}{m}, $\qty{9e9}{N.m^2/C^2} \times \qty{5e-9}{C}/(\qty{0.2}{m})^2$ vào khoảng \qty{1100}{N/C}.

*Dạng tích phân.* Theo tính đối xứng, trường hướng xuyên tâm, nên thông lượng ra khỏi một mặt cầu bán kính $r$ là $4\pi r^2 E(r)$. Khi ở trong quả cầu, mặt cầu này chứa phần $(r/R)^3$ của điện tích; khi ở ngoài, nó chứa toàn bộ điện tích. Vậy trường bên trong là $Q r/(4\pi\varepsilon_0 R^3)$, và trường bên ngoài là $Q/(4\pi\varepsilon_0 r^2)$. Từ đó
$$ E_1 = \frac{Q r_1}{4\pi\varepsilon_0 R^3} = \qty{2247}{N/C} , \qquad E_R = \frac{Q}{4\pi\varepsilon_0 R^2} = \qty{4494}{N/C} , \qquad E_2 = \frac{Q}{4\pi\varepsilon_0 r_2^2} = \qty{1123}{N/C} . $$

*Dạng vi phân.* Bên trong, trường là $Q\mathbf{r}/(4\pi\varepsilon_0 R^3)$, và divergence của $\mathbf{r}$ bằng 3. Vậy divergence của trường là $3Q/(4\pi\varepsilon_0 R^3) = \qty{1.348e5}{V/m^2}$. Mật độ điện tích là
$$ \rho_q = \frac{Q}{\tfrac{4}{3}\pi R^3} = \qty{1.194e-6}{C/m^3} , \qquad \frac{\rho_q}{\varepsilon_0} = \qty{1.348e5}{V/m^2} , $$
cùng giá trị, như @eq:ith-gauss-differential nói. Bên ngoài, $\mathbf{E}$ là trường của một điện tích điểm, với divergence bằng không và không có điện tích.

*Kiểm tra.* Ở bề mặt, hai công thức của $E$ cho cùng một giá trị, \qty{4494}{N/C}, nên trường không có bước nhảy. Về đơn vị: $\mathrm{V/m}$ chia cho $\mathrm{m}$ là $\mathrm{V/m^2}$, và $(\mathrm{C/m^3})/(\mathrm{C/(V\,m)})$ là $\mathrm{V/m^2}$.
:::

## Trọng trường

Trọng trường của một khối lượng điểm $M$, $\mathbf{g} = -GM\,\hat{\mathbf{r}}/r^2$, là @eq:ith-point-field với $q/(4\pi\varepsilon_0)$ được thay bằng $-GM$. Vậy mọi bước ở trên lại đúng, và
$$ \oint_S \mathbf{g}\cdot\hat{\mathbf{n}}\,\mathrm{d}A = -4\pi G M_\text{enc} , \qquad \nabla\cdot\mathbf{g} = -4\pi G \rho , $$ {#eq:ith-gauss-gravity}
với $M_\text{enc}$ là khối lượng bên trong $S$ và $\rho$ là khối lượng riêng. Dấu trừ cho biết khối lượng hút: trường hướng vào trong, và thông lượng ra ngoài là số âm. Dạng tích phân là @eq:gau-gravity.

Với một vật có đối xứng cầu, dạng tích phân cho $g(r) = G M(r)/r^2$, với $M(r)$ là khối lượng bên trong bán kính $r$. Với $M(r)$ của Chương 4 cho mô hình PREM của Trái Đất [@dziewonski1981], công thức này cho gia tốc trọng trường ở mỗi độ sâu. Xuống một giếng thật sâu, bạn sẽ không thấy trọng lực yếu dần đi: suốt từ mặt đất đến nhân, gia tốc trọng trường vẫn gần bằng giá trị ở mặt đất (@fig:ith-earth-gravity).

::: figure fig:ith-earth-gravity {fig=f3-08-earth-gravity width=0.8}
Gia tốc trọng trường bên trong Trái Đất theo khoảng cách $r$ từ tâm. Đường thẳng là một Trái Đất đồng chất, với $g = GM r/R^3$. Đường cong (màu nhấn) là $G M(r)/r^2$ với khối lượng riêng của PREM, từ số liệu của Chương 4. Nó tăng từ tâm đến \qty{10.69}{m/s^2} ở mặt ngoài của nhân, tại \qty{3480}{km}, và giảm xuống giá trị nhỏ nhất \qty{9.94}{m/s^2} ở gần \qty{4880}{km}. Sau đó nó lại tăng lên \qty{10.02}{m/s^2} ở gần \qty{5700}{km}, và kết thúc ở \qty{9.82}{m/s^2} tại bề mặt.
:::

::: example ex:ith-earth-gravity (Trọng trường bên trong Trái Đất)
Dùng $GM = \const{GM_E}$, $R = \const{R_E_mean}$ và $G = \const{G}$. Với một Trái Đất đồng chất, tìm $g$ ở bề mặt, ở nửa bán kính, $r_1 = \qty{3.1855e6}{m}$, và tại mặt ngoài của nhân, $r_2 = \qty{3.48e6}{m}$. Sau đó tìm $g$ tại mặt ngoài của nhân theo PREM, mô hình đặt khối lượng $M_c = \qty{1.940e24}{kg}$ bên trong $r_2$.

*Ước lượng.* Ở bề mặt $g$ gần \qty{9.8}{m/s^2}. Trong một Trái Đất đồng chất, $g$ tăng theo $r$, nên ở nửa bán kính nó chỉ bằng một nửa.

*Trái Đất đồng chất.* Theo @eq:ith-gauss-gravity trên một mặt cầu bán kính $r$, $4\pi r^2 g = 4\pi G M (r/R)^3$, nên bên trong $g = GM r/R^3$. Từ đó
$$ g_0 = \frac{GM}{R^2} = \qty{9.820}{m/s^2} , \qquad g_1 = \frac{GM r_1}{R^3} = \qty{4.910}{m/s^2} , \qquad g_2 = \frac{GM r_2}{R^3} = \qty{5.364}{m/s^2} . $$

*PREM.* Cùng định luật đó với khối lượng của PREM cho $g_c = G M_c/r_2^2 = \qty{10.69}{m/s^2}$.

*Kiểm tra.* Tính trung bình, nhân bằng sắt đặc hơn đá của lớp manti khoảng hai lần rưỡi, nên một phần ba khối lượng nằm trong một phần sáu thể tích. Điều đó làm gia tốc trọng trường ở mặt ngoài của nhân tăng gấp đôi. Về đơn vị: $(\mathrm{m^3/s^2})/\mathrm{m^2}$ là $\mathrm{m/s^2}$.
:::

## Hai dạng che giấu điều gì

Dạng tích phân đúng với mọi điện tích, trơn hay không: các điện tích điểm, các tấm và các dây tích điện. Dạng vi phân cần các đạo hàm liên tục: tại một điện tích điểm divergence không xác định, và tại một tấm tích điện trường có bước nhảy. Vật lí vượt qua khó khăn này bằng một giới hạn: điện tích điểm là một quả cầu nhỏ dần, như ở @sec:ith-gauss-theorem, và tấm tích điện là một bản mỏng dần. Trong giới hạn, divergence bằng không ở mọi nơi trừ trên điện tích, nơi toàn bộ thông lượng bắt đầu.

Chỉ riêng định luật Gauss cũng chưa xác định được trường. Tại mỗi điểm nó cho một con số, trong khi trường có ba thành phần. Với quả cầu và Trái Đất, tính đối xứng cho ta phần còn lại. Một hình lập phương tích điện ít đối xứng hơn: từ định luật Gauss ta vẫn biết thông lượng ra khỏi mỗi mặt kín bao quanh nó, nhưng không biết trường. Một định luật thứ hai, về rôta, xác định phần còn lại khi trường tiến tới không ở rất xa. Đó là nội dung của @sec:ith-faraday-ampere.

::: check chk:ith-gauss-law
1. Một điện tích điểm $q$ nằm ở tâm của một hình lập phương. Tìm thông lượng ra khỏi một mặt, không dùng tích phân. Sau đó dời điện tích tới gần một góc của hình lập phương, vẫn ở bên trong, và cho biết vì sao thông lượng ra khỏi toàn bộ hình lập phương không thay đổi.
2. Trường trong một miền là $\mathbf{E} = E_0 (x/a)^2\,\hat{\mathbf{x}}$, với các hằng số $E_0$ và $a$. Tìm mật độ điện tích tạo ra nó, và điện tích trong hình lập phương $0 \le x, y, z \le a$, theo hai cách.
3. Dùng @fig:ith-earth-gravity để cho biết một người ở đáy một mỏ sâu \qty{3}{km} dưới mặt đất nặng hơn hay nhẹ hơn so với ở bề mặt, trong Trái Đất thật và trong một Trái Đất đồng chất.
:::
