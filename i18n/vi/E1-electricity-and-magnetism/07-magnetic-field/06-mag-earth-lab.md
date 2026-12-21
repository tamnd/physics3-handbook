---
title: "Thực hành: đo từ trường của Trái Đất bằng điện thoại"
source: content/E1-electricity-and-magnetism/07-magnetic-field/06-mag-earth-lab.md
source_hash: "74754241"
translator: agent
reviewed_by: ""
---

Một chiếc la bàn cho biết hướng của phần nằm ngang của từ trường Trái Đất, nhưng không cho biết độ lớn của nó, và cũng không cho biết phần hướng xuống. [Cảm biến từ]{.idx key="điện thoại!cảm biến từ của"} của một chiếc điện thoại đo cả ba phần của $\mathbf{B}$. Trong bài thực hành này, bạn đo từ trường của Trái Đất tại nơi bạn ở: phần nằm ngang $H$, phần hướng xuống $Z$, độ lớn $B$, và **góc từ khuynh** $\delta$, là góc của từ trường dưới phương nằm ngang. Sau đó bạn so sánh chúng với mô hình từ trường của Trái Đất.

## Cảm biến và độ lệch của nó

Điện thoại đo ba thành phần của $\mathbf{B}$ dọc theo các trục của chính nó (@fig:mag-phone-axes): $x$ sang phải dọc theo màn hình, $y$ lên trên dọc theo màn hình, và $z$ hướng ra khỏi màn hình. Ứng dụng [phyphox]{.idx} [@staacks2018] hiển thị chúng theo đơn vị micrôtesla và xuất chúng ra thành một bảng. Từ trường mà cảm biến đo được là từ trường của Trái Đất cộng với từ trường của chính chiếc điện thoại: các nam châm của loa, phần thép của vỏ máy và các dòng điện bên trong máy. Từ trường thứ hai này quay cùng với điện thoại, nên trong hệ quy chiếu của điện thoại nó là một độ lệch không đổi $\mathbf{B}_0$. Phương pháp của bài thực hành này tách hai từ trường đó ra. Khi điện thoại nằm phẳng và quay quanh một trục thẳng đứng, từ trường của Trái Đất quay trong hệ quy chiếu của điện thoại, còn độ lệch thì không (@fig:mag-phone-offset). Khi đó các điểm $(B_x, B_y)$ nằm trên một đường tròn có tâm tại độ lệch và có bán kính $H$ (@fig:mag-lab-circle).

::: figure fig:mag-phone-axes {fig=e1-07-phone-axes width=0.95}
(a) Các trục của cảm biến trong một chiếc điện thoại: $x$ sang phải dọc theo màn hình, $y$ lên trên dọc theo màn hình, và $z$ hướng ra khỏi màn hình. (b) Từ trường của Trái Đất tại một nơi ở nửa bắc của Trái Đất, nhìn từ phía đông. Nó hướng về phía bắc và chúc xuống, dưới phương nằm ngang một góc từ khuynh $\delta$. Phần nằm ngang của nó là $H$ và phần hướng xuống của nó là $Z$.
:::

::: figure fig:mag-phone-offset {fig=e1-07-phone-offset width=0.9}
Vì sao các điểm nằm trên một đường tròn, với từ trường mô hình tại Hà Nội và độ lệch của @fig:mag-lab-circle. (a) Nhìn từ trên xuống, điện thoại nằm phẳng và quay ngược chiều kim đồng hồ theo bốn bước $90^\circ$. Phần nằm ngang $H$ của từ trường Trái Đất lần nào cũng hướng về phía bắc. (b) Trong hệ quy chiếu của điện thoại, từ trường của Trái Đất quay theo chiều kim đồng hồ, còn độ lệch $\mathbf{B}_0$ giữ nguyên. Cảm biến đo tổng của $\mathbf{B}_0$ và từ trường của Trái Đất, vẽ thành $\mathbf{B}$ cho vị trí 1, nên bốn số đo nằm trên đường tròn bán kính $H$ có tâm tại $\mathbf{B}_0$.
:::

## Bài thực hành

::: lab lab:mag-earth-field (Đo từ trường của Trái Đất bằng điện thoại) {kind=home kit=phone}
*Mục tiêu.* Đo $H$, $Z$, $B$ và góc từ khuynh $\delta$ của từ trường Trái Đất tại nhà bạn, và so sánh chúng với mô hình [IGRF-14]{.idx} [@beggan2026].

*Dụng cụ.* Một chiếc điện thoại có cảm biến từ và ứng dụng miễn phí phyphox; một mặt bàn bằng gỗ hoặc bằng nhựa, hoặc sàn nhà; một quyển sách hoặc một tờ giấy để đánh dấu chỗ đặt điện thoại; một máy tính có bảng tính, hoặc chỉ cần chiếc điện thoại.

*Các bước.*

1. Tìm một chỗ cách thép và các thiết bị điện ít nhất $\qty{1}{m}$: lò sưởi, đồ đạc bằng thép, khung giường, loa, máy tính, dây cáp có dòng điện lớn. Tốt nhất là ở ngoài trời, trên một chiếc ghế dài bằng gỗ. Tháo điện thoại ra khỏi mọi ốp lưng có nam châm hoặc có tấm kim loại.
2. Trong phyphox, mở thí nghiệm "Magnetometer". Đặt điện thoại nằm phẳng, màn hình hướng lên, và vẽ đường viền của nó trên tờ giấy để bạn có thể đặt nó lại đúng chỗ cũ.
3. Bắt đầu ghi. Quay điện thoại thật chậm quanh một trục thẳng đứng, giữ nó nằm phẳng và trong đường viền tốt nhất có thể, đủ hai vòng trong khoảng $\qty{30}{s}$. Dừng ghi và xuất số liệu.
4. Đặt điện thoại lại với màn hình hướng lên và ghi trong $\qty{10}{s}$ mà không di chuyển nó. Ghi lại giá trị trung bình của $B_z$; gọi nó là $B_{z,\mathrm{up}}$.
5. Lật úp điện thoại, màn hình hướng xuống, tại đúng chỗ đó, và ghi lại trong $\qty{10}{s}$. Ghi lại giá trị trung bình của $B_z$; gọi nó là $B_{z,\mathrm{down}}$.
6. Lặp lại các bước 2 đến 5 tại hai chỗ khác, cách nhau ít nhất $\qty{1}{m}$.

::: safety
Để các nam châm mạnh, như nam châm neodymium, cách điện thoại ít nhất $\qty{30}{cm}$: một nam châm mạnh có thể làm nhiễm từ các bộ phận của điện thoại và làm thay đổi độ lệch của nó. Các nam châm nhỏ mà mạnh có thể kẹp vào da và có thể vỡ thành những mảnh sắc. Để chúng xa trẻ nhỏ: hai nam châm bị nuốt vào có thể hút nhau qua thành ruột và phải mổ mới lấy ra được. Để nam châm mạnh xa những người mang [máy tạo nhịp tim]{.idx}. Ở ngoài trời, hãy chọn một chỗ an toàn, xa xe cộ.
:::
:::

::: figure fig:mag-lab-circle {fig=e1-07-lab-circle width=0.95}
Một ví dụ tính toán về số liệu của bài thực hành, tạo ra từ mô hình từ trường tại Hà Nội, $H = \qty{38.8}{\mu T}$ và $Z = \qty{24.1}{\mu T}$, với một độ lệch và một độ tản mát ngẫu nhiên $\qty{0.5}{\mu T}$ giống như của một chiếc điện thoại. Đây không phải là một phép đo. (a) Các điểm $(B_x, B_y)$ của hai vòng quay nằm trên một đường tròn. Tâm của nó, dấu chữ thập, là độ lệch của điện thoại, và bán kính của nó là $H$. (b) $B_z$ theo thời gian. Điện thoại nằm với màn hình hướng lên, rồi với màn hình hướng xuống. Hai mức là $B_{0z} - Z$ và $B_{0z} + Z$.
:::

## Phân tích

*Phần nằm ngang.* Trong số liệu của bước 3, tìm giá trị lớn nhất và nhỏ nhất của $B_x$ và của $B_y$. Tâm của đường tròn nằm tại các điểm giữa của chúng, và bán kính của nó bằng một nửa khoảng biến thiên của chúng:
$$ H \approx \frac{B_{x,\max} - B_{x,\min}}{2} \approx \frac{B_{y,\max} - B_{y,\min}}{2} . $$
Hai giá trị này phải khớp nhau trong khoảng $\qty{1}{\mu T}$. Nếu chúng không khớp, điện thoại đã không nằm phẳng, hoặc nó đã đến gần một vật bằng thép. Đồ thị của $B_y$ theo $B_x$ cho thấy ngay điều này: các điểm phải nằm trên một đường tròn, như trong hình (a) của @fig:mag-lab-circle. Một phương pháp tốt hơn là khớp một đường tròn với tất cả các điểm (@exr:mag-circle-fit).

*Phần hướng xuống.* Khi điện thoại nằm với màn hình hướng lên, trục $z$ của nó hướng lên, và nó đo được $B_{0z} - Z$, trong đó $Z$ là phần hướng xuống của từ trường Trái Đất và $B_{0z}$ là độ lệch. Khi điện thoại nằm với màn hình hướng xuống, trục $z$ của nó hướng xuống, và nó đo được $B_{0z} + Z$ (@fig:mag-phone-flip). Vậy
$$ Z = \frac{B_{z,\mathrm{down}} - B_{z,\mathrm{up}}}{2} , \qquad B_{0z} = \frac{B_{z,\mathrm{down}} + B_{z,\mathrm{up}}}{2} . $$
Ở nửa bắc của Trái Đất, $Z$ dương: từ trường hướng xuống. Ở nửa nam, nó âm.

::: figure fig:mag-phone-flip {fig=e1-07-phone-flip width=0.9}
Vì sao lật điện thoại lại thì tách được $Z$ khỏi độ lệch, với các số của @ex:mag-lab-analysis. Điện thoại được nhìn từ bên cạnh, màn hình là đường đậm, và các mũi tên là phần thẳng đứng của các từ trường, vẽ theo tỉ lệ. Phần hướng xuống $Z$ của từ trường Trái Đất hướng xuống trong cả hai ô. Độ lệch quay cùng với điện thoại và ngược chiều trục $z$ của nó. (a) Màn hình ngửa, hai mũi tên cùng chiều, và $B_z = B_{0z} - Z = \qty{-54.1}{\mu T}$. (b) Màn hình úp, hai mũi tên ngược chiều, và $B_z = B_{0z} + Z = \qty{-5.9}{\mu T}$.
:::

*Độ lớn và góc từ khuynh.* Độ lớn của từ trường và góc từ khuynh là
$$ B = \sqrt{H^2 + Z^2} , \qquad \tan\delta = \frac{Z}{H} . $$ {#eq:mag-dip}

*Độ bất định.* Lấy giá trị trung bình của ba chỗ đo, và lấy một nửa khoảng biến thiên của ba giá trị làm độ bất định. Thép trong tường và sàn của một tòa nhà có thể làm từ trường thay đổi vài micrôtesla, nên độ chênh lệch giữa các chỗ đo thường lớn hơn nhiễu của cảm biến. Hãy tính $B$ và $\delta$ tại mỗi chỗ đo từ $H$ và $Z$ của chính chỗ đó, rồi mới lấy giá trị trung bình và một nửa khoảng biến thiên của chúng. Làm như vậy sẽ giữ được mối liên hệ giữa các sai số của $H$ và $Z$, vì chúng đến từ cùng một cảm biến. Độ chênh lệch giữa các chỗ đo không cho thấy những sai số như nhau ở mọi chỗ đo. Một sai số về thang đo của cảm biến, như nhau trên cả ba trục, làm $H$, $Z$ và $B$ thay đổi theo cùng một tỉ lệ, nhưng không làm thay đổi $\delta$, vì $\tan\delta = Z/H$. Một mặt bàn nghiêng $1^\circ$ có thể làm $\delta$ thay đổi tới $1^\circ$, nên hãy kiểm tra mặt bàn bằng một thước thủy hoặc bằng thí nghiệm "Inclination" của phyphox.

::: example ex:mag-lab-analysis (Một phép phân tích với các số liệu của @fig:mag-lab-circle)
Số liệu tính toán của @fig:mag-lab-circle có $B_x$ từ $\qty{-13.1}{\mu T}$ đến $\qty{66.0}{\mu T}$ và $B_y$ từ $\qty{-47.8}{\mu T}$ đến $\qty{31.5}{\mu T}$, và hai mức của $B_z$ là $B_{z,\mathrm{up}} = \qty{-54.1}{\mu T}$ và $B_{z,\mathrm{down}} = \qty{-5.9}{\mu T}$. Tìm $H$, $Z$, $B$, $\delta$ và độ lệch.

Từ $B_x$, $H = (\qty{66.0}{\mu T} + \qty{13.1}{\mu T})/2 = \qty{39.55}{\mu T}$, và từ $B_y$, $H = (\qty{31.5}{\mu T} + \qty{47.8}{\mu T})/2 = \qty{39.65}{\mu T}$, nên $H = \qty{39.6}{\mu T}$. Độ lệch có $B_{0x} = (\qty{66.0}{\mu T} - \qty{13.1}{\mu T})/2 = \qty{26.5}{\mu T}$ và $B_{0y} = (\qty{31.5}{\mu T} - \qty{47.8}{\mu T})/2 = \qty{-8.2}{\mu T}$, lớn ngang từ trường của Trái Đất. Khi đó $Z = (\qty{-5.9}{\mu T} + \qty{54.1}{\mu T})/2 = \qty{24.1}{\mu T}$ và $B_{0z} = (\qty{-5.9}{\mu T} - \qty{54.1}{\mu T})/2 = \qty{-30.0}{\mu T}$. Theo @eq:mag-dip, $B = \sqrt{(\qty{39.6}{\mu T})^2 + (\qty{24.1}{\mu T})^2} = \qty{46.4}{\mu T}$ và $\delta = \arctan(24{,}1/39{,}6) = 31{,}3^\circ$.

Tại Hà Nội, mô hình (`data/E1/igrf-site`) cho $H$ bằng $\qty{38.79}{\mu T}$, $Z$ bằng $\qty{24.11}{\mu T}$, $B$ bằng $\qty{45.68}{\mu T}$ và $\delta$ bằng $31{,}86^\circ$. Độ tản mát của các điểm đẩy các giá trị cực trị ra xa hơn một chút, nên $H$ lớn hơn khoảng $\qty{0.8}{\mu T}$, và $\delta$ nhỏ hơn nửa độ. Phép khớp một đường tròn với tất cả 600 điểm (@exr:mag-circle-fit) dùng mọi điểm chứ không chỉ bốn điểm cực trị, và nó cho $H$ bằng $\qty{38.8}{\mu T}$.
:::

## So sánh

Tìm các giá trị của mô hình cho nơi bạn ở trong bảng `data/E1/igrf-site/extract/sites.csv`, có 14 thành phố, hoặc trong công cụ tính trực tuyến của NOAA National Centers for Environmental Information, dùng cùng mô hình đó. Một phép đo cẩn thận ở ngoài trời khớp với mô hình trong khoảng $\qty{1}{\mu T}$ và $1^\circ$. Ở trong nhà, độ chênh lệch thường lớn hơn, vì thép của tòa nhà. Mô hình cho từ trường chính của Trái Đất, sinh ra bởi các dòng điện trong sắt lỏng ở lõi của nó. Mô hình bỏ qua từ trường của các loại đá có từ tính trong vỏ Trái Đất và của các dòng điện ở trên cao phía trên Trái Đất, các từ trường này cộng lại chỉ vài trăm nanôtesla ở hầu hết mọi nơi. Một độ chênh lệch lớn hơn nhiều so với mức này là từ trường của một vật nào đó ở gần bạn.

Góc từ khuynh phụ thuộc vào vĩ độ. Gần [xích đạo từ]{.idx}, từ trường nằm ngang, $\delta \approx 0$. Gần các cực từ, nó hướng gần như thẳng xuống hoặc thẳng lên. Ở Hà Nội, góc này vào khoảng $32^\circ$, ở London vào khoảng $67^\circ$. Một nam châm đặt tại tâm Trái Đất, tức là một lưỡng cực từ, sẽ cho một góc từ khuynh chỉ phụ thuộc vào vĩ độ từ $\lambda_\mathrm{m}$, là vĩ độ đo từ xích đạo của lưỡng cực (@fig:mag-igrf-dip). Mười bốn thành phố của bảng nằm gần đường cong này, nhưng một số thành phố cách nó hơn $10^\circ$. Từ trường của Trái Đất phần lớn là từ trường của một lưỡng cực, nhưng không chỉ là từ trường của một lưỡng cực: dòng chảy của sắt lỏng trong lõi thêm vào các từ trường có kích thước nhỏ hơn. Cũng dòng chảy đó làm từ trường thay đổi chậm từ năm này sang năm khác, nên mô hình được làm mới năm năm một lần. @exr:mag-igrf-dip tìm đường cong của lưỡng cực và so sánh nó với bảng.

::: figure fig:mag-igrf-dip {fig=e1-07-igrf-dip width=0.75}
Góc từ khuynh $\delta$ của mô hình từ trường IGRF-14 tại 14 thành phố của bảng `data/E1/igrf-site`, theo vĩ độ từ $\lambda_\mathrm{m}$ của mỗi thành phố. Đường cong nét đứt là góc từ khuynh của từ trường của một lưỡng cực đặt tại tâm Trái Đất. Các thành phố nằm gần đường cong, nhưng cách nó tới $14^\circ$, ở Nairobi.
:::

## Phép đo thứ hai: từ trường của một nam châm

Một cảm biến Hall gắn trên một bảng mạch nhỏ đo được các từ trường từ khoảng $\qty{1}{mT}$ đến $\qty{100}{mT}$, là các từ trường ở gần một nam châm. Một cảm biến thông dụng, SS49E, có ba chân: chân nguồn $\qty{5}{V}$, chân nối đất, và một chân ra có điện áp khoảng $\qty{2.5}{V}$ khi từ trường bằng không. Một từ trường $B$ vuông góc với mặt của cảm biến làm điện áp ra thay đổi một lượng $\Delta V = S_\mathrm{H}B$, trong đó độ nhạy $S_\mathrm{H}$ vào khoảng $\qty{14}{mV/mT}$. Dấu của $\Delta V$ cho biết chiều của từ trường. Từ trường của Trái Đất cho ít hơn $\qty{1}{mV}$. Một bo mạch Arduino đọc điện áp ra theo từng bậc $\qty{4.9}{mV}$, quá thô đối với các từ trường yếu, nên tốt hơn là dùng một đồng hồ vạn năng hiển thị được từng bậc $\qty{1}{mV}$ ở mức $\qty{2.5}{V}$. Một đồng hồ đơn giản ở thang $\qty{20}{V}$ chỉ hiển thị từng bậc $\qty{10}{mV}$.

Dán cố định cảm biến lên một cây thước bằng băng dính, và đặt một nam châm hình đĩa nhỏ lên thước, trên trục của cảm biến. Ghi lại điện áp ra $V_0$ khi nam châm ở xa hơn $\qty{30}{cm}$. Sau đó đọc điện áp ra $V$ khi nam châm ở các khoảng cách $z$ từ $\qty{15}{mm}$ đến $\qty{60}{mm}$, theo từng bước $\qty{5}{mm}$, và tính $\Delta V = V - V_0$. Để điện thoại ở xa, như khung an toàn của bài thực hành đã nói. @fig:mag-hall-sensor cho thấy kết quả của một phép đo như vậy, được tính cho một đĩa nam châm neodymium có đường kính $\qty{10}{mm}$ và dày $\qty{3}{mm}$.

::: figure fig:mag-hall-sensor {fig=e1-07-hall-sensor width=0.95}
Một ví dụ tính toán về phép đo bằng cảm biến Hall, với một độ tản mát ngẫu nhiên giống như của một đồng hồ vạn năng và một độ bất định $\qty{0.5}{mm}$ của khoảng cách. Đây không phải là một phép đo. (a) Độ thay đổi $\Delta V$ của điện áp ra theo khoảng cách $z$ tính từ mặt của nam châm, trên các trục logarit. Đường cong liền là từ trường của đĩa. Ở xa nam châm, các điểm trở nên song song với đường nét đứt, là đường giảm theo $1/z^3$ như từ trường của một lưỡng cực. (b) $\Delta V$ theo từ trường $B_\mathrm{model}$ mà mô hình của đĩa cho tại mỗi khoảng cách. Các điểm nằm trên một đường thẳng đi qua gốc, và hệ số góc của nó là độ nhạy của cảm biến.
:::

Số liệu cho thấy hai điều. Thứ nhất, từ trường giảm nhanh theo khoảng cách: từ $\qty{15}{mm}$ đến $\qty{60}{mm}$, nó giảm khoảng 46 lần. Ở xa nam châm, nó giảm gần như theo $1/z^3$, như từ trường của một lưỡng cực. Khi khoảng cách tăng gấp đôi, từ $\qty{30}{mm}$ lên $\qty{60}{mm}$, từ trường giảm 7,3 lần, gần với con số $2^3 = 8$ của một định luật $1/z^3$ thuần tuý. Chương 8 cho thấy vì sao. Thứ hai, ở gần nam châm, độ bất định của khoảng cách quan trọng hơn nhiễu của đồng hồ đo, vì ở đó từ trường thay đổi nhanh. Phép khớp trong hình (b) gán cho mỗi điểm một trọng số theo độ bất định của nó và cho $S_\mathrm{H} = \qty{13.3(4)}{mV/mT}$, nằm trong khoảng từ $\qty{10}{mV/mT}$ đến $\qty{17.5}{mV/mT}$ mà bảng thông số kĩ thuật cho. Đây chỉ là phần ngẫu nhiên của độ bất định. Từ trường của mô hình tỉ lệ với cảm ứng từ dư $B_\mathrm{r}$ của nam châm, một số đo độ mạnh của vật liệu làm nam châm (Chương 9). Với loại N42 thông dụng, $B_\mathrm{r}$ nằm trong khoảng từ $\qty{1.28}{T}$ đến $\qty{1.32}{T}$, và điều này thêm vào khoảng $\qty{0.2}{mV/mT}$. Điểm gốc của $z$ quan trọng hơn. Phần tử Hall nằm bên trong vỏ của cảm biến, và một sai số $\qty{0.5}{mm}$ ở mọi khoảng cách làm $S_\mathrm{H}$ thay đổi khoảng $\qty{0.8}{mV/mT}$. Gộp lại, ba phần này cho khoảng $\qty{0.9}{mV/mT}$. Khi đã biết $S_\mathrm{H}$, cảm biến là một máy đo từ trường đã được hiệu chuẩn.
