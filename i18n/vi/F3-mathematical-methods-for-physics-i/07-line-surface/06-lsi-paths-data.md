---
title: Đường đi từ dữ liệu
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/06-lsi-paths-data.md
source_hash: "71dd55fd"
translator: agent
reviewed_by: ""
---

Đồng hồ thường báo rằng bạn đã đi xa hơn quãng đường đo trên bản đồ, và đồng hồ không hề hỏng. Một đường đi thật là một danh sách các điểm, không phải một công thức. Cứ vài giây, đồng hồ ghi lại một điểm định vị, còn khí áp kế cho độ cao. Các tích phân đường của chương này trở thành các tổng trên các bước giữa các điểm định vị, như trong @eq:lsi-work-sum. Trong mục này, chúng ta đi bộ lên Núi Bà Đen, tính chiều dài đường đi và công của trọng lực. Nhiễu của các điểm định vị làm sai chiều dài, nhưng hầu như không ảnh hưởng đến công.

## Một chuyến đi bộ mô phỏng trên một ngọn núi thật

Chuyến đi bộ là mô phỏng, nhưng ngọn núi là thật. Bản đồ là lưới độ cao SRTM của Núi Bà Đen trong @sec:grd-maps [@farr2007; @nasajpl2013; @tilezen2026]. Một tuyến đường chạy từ đồng bằng ở phía đông nam lên tới đỉnh, là một đường cong trơn qua tám điểm của một lối đi thật trên núi. Một người đi bộ theo tuyến này với tốc độ \qty{0.50}{m/s} trên bản đồ, và vị trí thật được lấy sau mỗi \qty{10}{s}, tổng cộng 597 điểm. Sau đó chương trình tạo ra dữ liệu của một chiếc điện thoại. Nó cộng vào mỗi điểm thật một sai số GPS mô phỏng cỡ \qty{3.0}{m}, thay đổi chậm trong khoảng \qty{60}{s}. Khí áp kế mô phỏng cho độ cao trên bản đồ tại điểm thật cộng với nhiễu \qty{0.3}{m}, và được chỉnh bằng độ cao bản đồ ở điểm xuất phát. Mọi số đọc trong mục này là số đọc mô phỏng, không phải kết quả đo trong một chuyến đi bộ thật. @fig:lsi-srtm-track cho thấy tuyến đường và các độ cao.

::: figure fig:lsi-srtm-track {fig=f3-07-srtm-track width=1}
Một chuyến đi bộ mô phỏng lên Núi Bà Đen. (a) Độ cao SRTM vẽ bằng các sắc xám, với các đường đồng mức cách nhau \qty{100}{m}, tọa độ tính bằng km từ đỉnh, và tuyến đường của chuyến đi (màu nhấn) từ điểm xuất phát trên đồng bằng tới đỉnh. (b) Độ cao theo quãng đường dọc theo tuyến: từ bản đồ tại các điểm thật (đường xám) và từ khí áp kế mô phỏng (các chấm, cứ mười điểm định vị một chấm). Độ cao tăng từ \qty{36.9}{m} tới \qty{969}{m} trên \qty{2.98}{km}.
:::

## Chiều dài của một vết đường đi

Chiều dài của một đường đi là tích phân đường của chiều dài mỗi bước, $\int_C \lvert \mathrm{d}\boldsymbol{\ell} \rvert$. Với một danh sách các điểm $\mathbf{r}_0, \mathbf{r}_1, \ldots, \mathbf{r}_n$, nó trở thành tổng của các bước thẳng,
$$ L \approx \sum_{i=1}^{n} \lvert \mathbf{r}_i - \mathbf{r}_{i-1} \rvert . $$ {#eq:lsi-track-length}
Trên bản đồ, các điểm thật của chuyến đi cho \qty{2.98}{km}. Vì đường dốc, các bước dài hơn một chút, và chiều dài dọc theo mặt đất là \qty{3.20}{km}. Chúng ta so sánh các chiều dài trên bản đồ. Ở đó, các điểm định vị GPS cho \qty{3.14}{km}, lớn hơn 5,2 phần trăm so với các điểm thật. @fig:lsi-track-error cho thấy vì sao.

::: figure fig:lsi-track-error {fig=f3-07-track-error width=1}
Sai số của một vết đường đi GPS. (a) Một đoạn của chuyến đi, dài \qty{300}{s}: tuyến đường thật với các điểm của nó (màu xám) và các điểm định vị GPS mô phỏng (màu nhấn, nối lại). Các điểm định vị lệch vài mét sang hai bên tuyến đường. (b) Chiều dài đã đi theo thời gian, từ các điểm thật và từ các điểm định vị: \qty{2.98}{km} và \qty{3.14}{km} ở cuối.
:::

Có thể bạn nghĩ rằng các sai số triệt tiêu nhau, vì các điểm định vị lệch sang trái cũng nhiều như lệch sang phải. Nhưng không phải vậy. Một bước lệch sang bên làm vết đường đi dài thêm, dù lệch về bên nào. Cho một bước có chiều dài thật $\Delta s$ dọc theo tuyến đường, và gọi $\boldsymbol{\delta}$ là sai số của bước, bằng hiệu các sai số của hai điểm định vị ở hai đầu. Thành phần dọc theo tuyến đường, $\delta_\parallel$, làm bước dài hơn hoặc ngắn hơn, và có trung bình bằng không. Thành phần vuông góc với tuyến đường, $\delta_\perp$, làm bước dài thêm $\sqrt{\Delta s^2 + \delta_\perp^2} - \Delta s \approx \delta_\perp^2/(2\Delta s)$, theo @eq:ser-binomial, và lượng này không bao giờ âm. Với $\sigma_\delta$ là độ lệch chuẩn của mỗi thành phần của $\boldsymbol{\delta}$, trung bình mỗi bước dài thêm
$$ \frac{\Delta L}{L} \approx \frac{\sigma_\delta^2}{2\,\Delta s^2} . $$ {#eq:lsi-length-bias}
Trong mô phỏng, hai điểm định vị cách nhau \qty{10}{s} có các sai số gần bằng nhau, và $\sigma_\delta = \qty{1.66}{m}$. Với $\Delta s = \qty{5.0}{m}$, @eq:lsi-length-bias cho 5,5 phần trăm, gần với 5,2 phần trăm tìm được từ tổng. Thêm điểm định vị chỉ làm kết quả tệ hơn: nếu mỗi giây có một điểm, các bước $\Delta s$ ngắn hơn và sai số lớn hơn. Đồng hồ nào làm trơn các điểm định vị trước khi cộng các bước thì cho chiều dài tốt hơn.

## Công của trọng lực dọc theo một vết đường đi

Với công của trọng lực, cũng nhiễu đó gần như vô hại. Trọng lực có thế năng, nên theo @eq:lsi-work-potential công chỉ phụ thuộc vào hai đầu. Bạn có thể thấy điều này trong tổng trên các bước:
$$ W = -mg \sum_{i=1}^{n} (h_i - h_{i-1}) = -mg\,(h_n - h_0) . $$ {#eq:lsi-track-work}
Mỗi độ cao ở giữa xuất hiện hai lần, một lần với dấu cộng và một lần với dấu trừ, nên nhiễu của nó cũng mất theo. Chỉ còn lại nhiễu của độ cao đầu tiên và độ cao cuối cùng. Với chiều dài thì khác: bước nào cũng góp thêm nhiễu của mình.

::: example ex:lsi-track-work (Công của việc leo núi)
Với chuyến đi bộ mô phỏng, tìm công của trọng lực lên một người đi bộ \qty{70}{kg}, từ các độ cao bản đồ và từ khí áp kế mô phỏng. Sau đó so sánh tổng độ cao leo từ hai nguồn. Tổng độ cao leo là tổng các độ lên cao của những bước đi lên.

*Ước lượng.* Độ lên cao vào khoảng \qty{900}{m}, nên $W \approx -\qty{700}{N} \times \qty{900}{m} \approx \qty{-630}{kJ}$.

*Công.* Bản đồ cho độ lên cao $\qty{969}{m} - \qty{36.9}{m} = \qty{932.1}{m}$, và theo @eq:lsi-track-work, với $g = \const{g}$, $W = -(\qty{70}{kg})(\const{g})(\qty{932.1}{m}) = \qty{-640.1}{kJ}$. Khí áp kế cho độ lên cao \qty{931.6}{m} và công \qty{-639.7}{kJ}. Hai giá trị khác nhau 0,05 phần trăm.

*Độ cao leo.* Tuyến đường đi xuống ở vài chỗ, nên tổng độ cao leo thật là \qty{946.2}{m}, với \qty{14.1}{m} đi xuống. Khí áp kế cho tổng độ cao leo \qty{957.2}{m} và \qty{25.6}{m} đi xuống. Nhiễu cộng thêm \qty{11}{m} vào mỗi giá trị, còn hiệu của hai giá trị, tức độ lên cao ròng, vẫn giữ nguyên.

*Kiểm tra.* Tổng độ cao leo chỉ tính các bước đi lên, nên nhiễu làm nó lớn hơn, giống như với chiều dài. Độ lên cao ròng là tích phân đường của một gradient, và trong đó nhiễu triệt tiêu.
:::

Ứng dụng trên điện thoại báo cho bạn tổng độ cao leo. Giống như chiều dài, giá trị này phụ thuộc vào nhiễu và vào việc ứng dụng đọc độ cao thường xuyên đến đâu. Vì vậy hai ứng dụng có thể cho hai tổng độ cao leo khác nhau cho cùng một chuyến đi, mà vẫn thống nhất về công của trọng lực.

::: check chk:lsi-paths-data
1. Ba điểm định vị của một chuyến đi bộ là $(0, 0)$, $(\qty{30}{m}, \qty{40}{m})$ và $(\qty{60}{m}, \qty{80}{m})$. Tìm chiều dài của vết đường đi.
2. Một khí áp kế chỉ \qty{12.0}{m}, \qty{12.4}{m}, \qty{12.1}{m} và \qty{12.5}{m} tại bốn điểm định vị. Tìm độ lên cao ròng và tổng độ cao leo.
3. Vì sao một vết đường đi nhiều nhiễu hơn cho chiều dài lớn hơn, nhưng công của trọng lực vẫn như cũ?
:::
