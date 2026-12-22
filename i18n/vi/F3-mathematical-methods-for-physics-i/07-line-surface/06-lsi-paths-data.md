---
title: Đường đi từ dữ liệu
source: content/F3-mathematical-methods-for-physics-i/07-line-surface/06-lsi-paths-data.md
source_hash: "d64ad31d"
translator: agent
reviewed_by: ""
---

Một đường đi thật đến dưới dạng một danh sách các điểm, không phải một công thức. Một chiếc điện thoại hay một chiếc đồng hồ trong một chuyến đi bộ ghi lại một điểm định vị của vị trí của nó sau mỗi vài giây, và một khí áp kế cho độ cao. Các tích phân đường của chương này trở thành các tổng trên các bước giữa các điểm định vị, như trong @eq:lsi-work-sum. Ở đây chúng ta đi bộ lên Núi Bà Đen và tính chiều dài của đường đi và công của trọng lực. Chúng ta cũng thấy nhiễu của các điểm định vị thay đổi hai kết quả theo những cách khác nhau.

## Một chuyến đi bộ mô phỏng trên một ngọn núi thật

Chuyến đi bộ là mô phỏng, trên các độ cao thật. Bản đồ là lưới độ cao SRTM của Núi Bà Đen từ @sec:grd-maps [@farr2007; @nasajpl2013; @tilezen2026]. Một tuyến đường chạy từ đồng bằng ở phía đông nam lên tới đỉnh, là một đường cong trơn qua tám điểm của một lối đi thật trên núi. Một người đi bộ di chuyển dọc theo nó với tốc độ \qty{0.50}{m/s} trên bản đồ, và vị trí thật được lấy sau mỗi \qty{10}{s}, tổng cộng 597 điểm. Để tạo dữ liệu của một chiếc điện thoại, chương trình cộng vào mỗi điểm thật một sai số GPS mô phỏng có độ lớn \qty{3.0}{m} thay đổi chậm, trong khoảng \qty{60}{s}. Nó cũng cho một độ cao khí áp kế mô phỏng: độ cao của bản đồ tại điểm thật cộng với một nhiễu \qty{0.3}{m}, đặt bằng độ cao bản đồ ở điểm xuất phát. Mọi số đọc của mục này là số đọc mô phỏng, không phải phép đo của một chuyến đi bộ thật. @fig:lsi-srtm-track cho thấy tuyến đường và các độ cao.

::: figure fig:lsi-srtm-track {fig=f3-07-srtm-track width=1}
Một chuyến đi bộ mô phỏng lên Núi Bà Đen. (a) Các độ cao SRTM dưới dạng tô bóng xám, với các đường đồng mức cách nhau \qty{100}{m}, tính bằng km từ đỉnh, và tuyến đường của chuyến đi (màu nhấn) từ điểm xuất phát trên đồng bằng tới đỉnh. (b) Độ cao theo quãng đường dọc theo tuyến: từ bản đồ tại các điểm thật (đường xám) và từ khí áp kế mô phỏng (các chấm, cứ mười điểm định vị một chấm). Độ cao đi từ \qty{36.9}{m} tới \qty{969}{m} trên \qty{2.98}{km}.
:::

## Chiều dài của một vết đường đi

Chiều dài của một đường đi là tích phân đường của chiều dài mỗi bước, $\int_C \lvert \mathrm{d}\boldsymbol{\ell} \rvert$. Với một danh sách các điểm $\mathbf{r}_0, \mathbf{r}_1, \ldots, \mathbf{r}_n$, nó trở thành tổng của các bước thẳng,
$$ L \approx \sum_{i=1}^{n} \lvert \mathbf{r}_i - \mathbf{r}_{i-1} \rvert . $$ {#eq:lsi-track-length}
Trên bản đồ, các điểm thật của chuyến đi cho \qty{2.98}{km}. Với các độ cao, các bước dài hơn một chút, và chiều dài dọc theo mặt đất là \qty{3.20}{km}. Các điểm định vị GPS cho \qty{3.14}{km} trên bản đồ, nhiều hơn 5,2 phần trăm so với các điểm thật. @fig:lsi-track-error cho thấy vì sao.

::: figure fig:lsi-track-error {fig=f3-07-track-error width=1}
Sai số của một vết đường đi GPS. (a) Một đoạn của chuyến đi, dài \qty{300}{s}: tuyến đường thật với các điểm của nó (màu xám) và các điểm định vị GPS mô phỏng (màu nhấn, nối lại). Các điểm định vị lệch vài mét sang mỗi bên của tuyến đường. (b) Chiều dài tới thời điểm đó theo thời gian, từ các điểm thật và từ các điểm định vị: \qty{2.98}{km} và \qty{3.14}{km} ở cuối.
:::

Các sai số không bù trừ nhau. Một bước có chiều dài thật $\Delta s$ dọc theo tuyến đường trở thành một bước có sai số $\boldsymbol{\delta}$, hiệu của các sai số của hai điểm định vị của nó. Phần của $\boldsymbol{\delta}$ dọc theo tuyến đường, $\delta_\parallel$, thay đổi chiều dài của bước một lượng bằng độ lớn của chính nó, và trung bình của nó bằng không. Phần vuông góc với tuyến đường, $\delta_\perp$, làm bước dài thêm $\sqrt{\Delta s^2 + \delta_\perp^2} - \Delta s \approx \delta_\perp^2/(2\Delta s)$, theo @eq:ser-binomial, và lượng này không bao giờ âm. Với $\sigma_\delta$ là độ lệch chuẩn của mỗi phần của $\boldsymbol{\delta}$, bước trung bình dài thêm
$$ \frac{\Delta L}{L} \approx \frac{\sigma_\delta^2}{2\,\Delta s^2} . $$ {#eq:lsi-length-bias}
Trong mô phỏng, hai điểm định vị cách nhau \qty{10}{s} có các sai số gần nhau, và $\sigma_\delta = \qty{1.66}{m}$. Với $\Delta s = \qty{5.0}{m}$, @eq:lsi-length-bias cho 5,5 phần trăm, gần với 5,2 phần trăm của tổng. Thêm điểm định vị không giúp được. Các điểm định vị sau mỗi giây cho các bước ngắn hơn và một sai số lớn hơn, theo @eq:lsi-length-bias. Một chiếc đồng hồ làm trơn các điểm định vị của nó trước khi cộng các bước cho một chiều dài tốt hơn.

## Công của trọng lực dọc theo một vết đường đi

Công của trọng lực là một tích phân đường của một trường có thế. Vậy nó chỉ cần hai đầu, theo @eq:lsi-work-potential, và tổng của các bước thu gọn lại:
$$ W = -mg \sum_{i=1}^{n} (h_i - h_{i-1}) = -mg\,(h_n - h_0) . $$ {#eq:lsi-track-work}
Mỗi nhiễu của một độ cao xuất hiện hai lần, một lần với mỗi dấu, và bù trừ, trừ ở hai đầu. Điều này ngược với chiều dài, nơi mỗi nhiễu cộng thêm vào.

::: example ex:lsi-track-work (Công của việc leo núi)
Với chuyến đi bộ mô phỏng, tìm công của trọng lực lên một người đi bộ \qty{70}{kg}, từ các độ cao bản đồ và từ khí áp kế mô phỏng. Sau đó so sánh tổng độ cao leo, tổng của độ tăng của các bước đi lên, từ hai nguồn.

*Ước lượng.* Độ tăng vào khoảng \qty{900}{m}, nên $W \approx -\qty{700}{N} \times \qty{900}{m} \approx \qty{-630}{kJ}$.

*Công.* Bản đồ cho độ tăng $\qty{969}{m} - \qty{36.9}{m} = \qty{932.1}{m}$, và theo @eq:lsi-track-work, với $g = \const{g}$, $W = -(\qty{70}{kg})(\const{g})(\qty{932.1}{m}) = \qty{-640.1}{kJ}$. Khí áp kế cho độ tăng \qty{931.6}{m} và công \qty{-639.7}{kJ}. Hai giá trị khác nhau 0,05 phần trăm.

*Độ cao leo.* Tuyến đường đi xuống ở vài chỗ, nên tổng độ cao leo thật là \qty{946.2}{m}, với \qty{14.1}{m} đi xuống. Khí áp kế cho tổng độ cao leo \qty{957.2}{m} và \qty{25.6}{m} đi xuống. Nhiễu của nó cộng thêm \qty{11}{m} vào mỗi giá trị, và hiệu của chúng, độ tăng ròng, vẫn giữ nguyên.

*Kiểm tra.* Một tổng chỉ của các bước dương, như tổng độ cao leo, đưa nhiễu đi lên và không bao giờ đi xuống, như chiều dài. Độ tăng ròng, một tích phân đường của một gradient, thì không.
:::

Các ứng dụng báo tổng độ cao leo, và nó phụ thuộc vào nhiễu và vào tần suất của các số đọc theo cùng cách như chiều dài. Công của trọng lực, độ giảm của thế năng, đến từ hai đầu, và nhiễu của các bước giữa chúng bù trừ nhau.

::: check chk:lsi-paths-data
1. Ba điểm định vị của một chuyến đi bộ là $(0, 0)$, $(\qty{30}{m}, \qty{40}{m})$ và $(\qty{60}{m}, \qty{80}{m})$. Tìm chiều dài của vết đường đi.
2. Một khí áp kế đọc \qty{12.0}{m}, \qty{12.4}{m}, \qty{12.1}{m} và \qty{12.5}{m} tại bốn điểm định vị. Tìm độ tăng ròng và tổng độ cao leo.
3. Vì sao một vết đường đi nhiều nhiễu hơn cho một chiều dài lớn hơn nhưng cùng một công của trọng lực?
:::
