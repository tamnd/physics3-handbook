---
title: Đa cực
source: content/E4-electrodynamics/02-multipoles/index.md
source_hash: "db585cd2"
translator: agent
reviewed_by: ""
---

Đặt một nam châm đĩa đường kính \qty{10}{mm}, dày \qty{3}{mm}, nằm phẳng trên bàn với cực bắc hướng lên, rồi đẩy một chiếc điện thoại dọc mặt bàn ra xa nó. Từ kế trong điện thoại đo thành phần thẳng đứng của từ trường. Sau khi trừ đi từ trường của Trái Đất, máy chỉ khoảng \qty{195}{\micro T} ở \qty{5}{cm}, \qty{24}{\micro T} ở \qty{10}{cm} và \qty{7}{\micro T} ở \qty{15}{cm}. Mỗi lần khoảng cách tăng gấp đôi, từ trường giảm còn một phần tám, theo $1/r^3$, đúng như trường của một lưỡng cực. Bây giờ đặt nam châm thứ hai cạnh nam châm thứ nhất, cực nam hướng lên, hai mép chạm nhau, để hai tâm cách nhau \qty{1}{cm}. Đặt cạnh nhau như thế, hai nam châm hút nhau và sập vào nhau, nên đừng để ngón tay vào khe giữa chúng, hãy dùng một cây thước giữ chúng tách ra, và dán băng dính cố định cả hai trước khi đưa điện thoại lại gần. Ở xa, hai lưỡng cực triệt tiêu nhau, vậy mà điện thoại vẫn chỉ \qty{7.4}{\micro T} ở \qty{10}{cm} và \qty{1.5}{\micro T} ở \qty{15}{cm}, một từ trường giảm còn một phần mười sáu khi khoảng cách tăng gấp đôi (@fig:mpl-opening). Khi các lưỡng cực đã triệt tiêu thì còn lại cái gì, và nó giảm nhanh đến mức nào?

::: figure fig:mpl-opening {fig=e4-02-opening width=1}
Thành phần thẳng đứng của từ trường trên mặt bàn, dọc đường thẳng qua tâm các nam châm, theo khoảng cách tới điểm giữa, vẽ trên thang logarit. Một nam châm đĩa có cực bắc hướng lên (màu mực) giảm với độ dốc $-3$. Hai nam châm đặt cạnh nhau, hai tâm cách nhau \qty{1}{cm}, một cái cực bắc hướng lên và một cái cực nam hướng lên (màu nhấn), giảm với độ dốc $-4$. Hình nhỏ: hai nam châm nhìn từ bên cạnh, với điện thoại nằm phẳng trên bàn. Ở gần hơn khoảng \qty{3}{cm}, cặp nam châm cho từ trường lớn hơn một nam châm; xa hơn thì nhỏ hơn, ở \qty{15}{cm} chỉ bằng 1/5. Các điểm được tính từ trường của các lưỡng cực \qty{0.244}{A.m^2} và làm tròn như điện thoại hiển thị, không phải số đo.
:::

Cái còn lại là số hạng tiếp theo của một chuỗi. Ở xa một hệ điện tích hay dòng điện bất kì, thế có thể viết thành tổng các số hạng, mỗi số hạng giảm theo khoảng cách nhanh hơn số hạng trước một bậc. Số hạng đầu là điện tích toàn phần, số hạng thứ hai là mômen lưỡng cực, số hạng thứ ba là mômen tứ cực, và cứ thế tiếp tục. Mỗi số hạng cần vài con số, và số hạng khác không đầu tiên quyết định trường ở xa. Nam châm không có điện tích, nên số hạng đầu của nó là lưỡng cực. Hai nam châm ngược chiều không có lưỡng cực, nên số hạng đầu của chúng là tứ cực. Trường của tứ cực giảm theo $1/r^4$, và độ lớn của nó bằng mômen lưỡng cực của một nam châm nhân với khoảng cách giữa hai nam châm. Ở \qty{15}{cm}, điều đó làm cho cặp nam châm chỉ bằng 1/5 một nam châm, đúng thừa số $3s/r$ với $s = \qty{1}{cm}$.

Chương này viết thế ở xa một phân bố điện tích thành chuỗi theo $1/r$, gọi tên các số hạng, rồi chỉ ra số hạng nào phụ thuộc vào vị trí gốc toạ độ (@sec:mpl-expansion). Chương tìm trường của một lưỡng cực, cùng mômen lực, năng lượng và lực tác dụng lên nó trong một điện trường. Sau đó chương tìm bước nhảy của thế qua một lớp lưỡng cực và các điện tích của một phân tử nước (@sec:mpl-dipole). Tứ cực là một tenxơ có năm con số. Các trục, trường và năng lượng của nó trong một gradien điện trường cho biết hình dạng của phân tử cacbon đioxit và của hạt nhân lutexi (@sec:mpl-quadrupole). Năm con số ấy cũng chính là các mômen ứng với hàm điều hoà cầu bậc 2, và các mômen cầu đưa chuỗi tới mọi bậc (@sec:mpl-spherical).

E1 đã định nghĩa mômen lưỡng cực, tìm trường của lưỡng cực trên trục và trên đường trung trực của nó, và mômen lực tác dụng lên nó trong điện trường đều. F4 đã khai triển nghịch đảo khoảng cách theo các đa thức Legendre, cho ra chuỗi của các điện tích nằm trên một trục (@sec:lgd-multipoles), và xây dựng các hàm điều hoà cầu (@sec:lgd-harmonics). Chương này dùng cả hai qua một mối nối, và dành các trang của mình cho các mômen dưới dạng tenxơ, cho tác dụng của chúng trong điện trường, và cho điều mà các mômen đo được nói về phân tử và hạt nhân. Math 3.0 có chuỗi Taylor nhiều biến ở math3:N2, tenxơ đối xứng và các trị riêng của chúng ở math3:N3, và các hàm điều hoà cầu ở math3:N23.

## Mục tiêu

Sau chương này bạn có thể:

- khai triển thế của một phân bố điện tích theo luỹ thừa của $1/r$, và gọi tên các số hạng đơn cực, lưỡng cực và tứ cực;
- tính mômen lưỡng cực và tenxơ tứ cực của một hệ điện tích, chứng minh rằng mômen khác không đầu tiên không phụ thuộc vào gốc toạ độ, và đọc ra số hạng dẫn đầu;
- tìm trường, mômen lực và năng lượng của một lưỡng cực và một tứ cực trong điện trường ngoài, và lực do gradien điện trường gây ra;
- viết các mômen cầu $q_{\ell m}$ và nối chúng với các mômen Descartes.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên E1 và F4. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:mpl-ready
1. Một điện tích $q$ đặt ở $z = d/2$ và một điện tích $-q$ ở $z = -d/2$. Ở xa, tại góc $\theta$ so với trục $z$, thế bằng bao nhiêu, và nó giảm theo khoảng cách như thế nào? (E1, @sec:pot-potential)
2. Một lưỡng cực $\mathbf{p}$ nằm trong điện trường đều $\mathbf{E}$, hợp với nó góc $\theta$. Mômen lực và năng lượng bằng bao nhiêu, và ở góc nào thì lưỡng cực đứng yên và bền? (E1, @sec:efl-dipole-in-field)
3. Viết ba đa thức Legendre đầu tiên. Các điện tích $q$, $-2q$ và $q$ nằm trên trục $z$ ở $z = d$, $0$ và $-d$. Luỹ thừa nào của $1/r$ dẫn đầu trong thế của chúng ở xa? (F4, @sec:lgd-multipoles)
4. Có bao nhiêu hàm điều hoà cầu bậc $\ell = 2$? Viết một hàm trong số đó thành đa thức theo $x$, $y$ và $z$ trên mặt cầu đơn vị. (F4, @sec:lgd-harmonics)
5. Tenxơ quán tính của một vật là $I_{ij} = \sum m\,(r^2\delta_{ij} - x_ix_j)$. Các trục chính của nó là gì, và vì sao một tenxơ đối xứng luôn có ba trục chính vuông góc với nhau? (F4, @sec:tns-inertia)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:mpl-predict. Hai nam châm của cặp có tâm cách nhau \qty{1}{cm}, và điện thoại chỉ \qty{1.45}{\micro T} ở \qty{15}{cm}. Bạn gỡ băng dính, chèn một dải bìa rộng \qty{1}{cm} vào giữa hai mép nam châm để hai tâm cách nhau \qty{2}{cm}, rồi dán cố định lại. Điện thoại vẫn đặt cách điểm giữa \qty{15}{cm}. Số đọc giảm một nửa, giữ nguyên, tăng gấp đôi, hay tăng gấp bốn? @sec:mpl-quadrupole trả lời câu hỏi này.

::: figure fig:mpl-predict {fig=e4-02-predict width=0.8}
Cặp nam châm nhìn từ trên xuống, một cái cực bắc hướng lên và một cái cực nam hướng lên, với điện thoại nằm trên đường thẳng qua hai tâm, cách điểm giữa \qty{15}{cm}. (a) Hai tâm cách nhau \qty{1}{cm}. (b) Hai tâm cách nhau \qty{2}{cm}.
:::
