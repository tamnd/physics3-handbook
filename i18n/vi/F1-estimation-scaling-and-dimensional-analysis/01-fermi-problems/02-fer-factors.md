---
title: Tách một bài toán thành các thừa số
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/02-fer-factors.md
source_hash: "8015879d"
translator: agent:f1
reviewed_by: ""
---

Bước thứ hai của một ước lượng là bước cần suy nghĩ. Một cách tách tốt biến một câu hỏi mà bạn không trả lời được thành các thừa số mà bạn trả lời được. Có hai quy tắc giúp bạn. Mỗi thừa số phải là một thứ bạn đã thấy, đã dùng hoặc đã đếm, ở một dạng mà bạn hình dung được. Và mỗi thừa số phải có một đơn vị, để các đơn vị của tích cho đơn vị của đáp số.

## Cây của một ước lượng

Hãy vẽ cách tách thành một cây. Gốc là đại lượng bạn muốn tìm. Bên dưới nó là các thừa số cho ra nó, và bên dưới mỗi thừa số là các thừa số cho ra thừa số đó, cho đến khi mỗi lá là một con số mà bạn đoán được. Hãy viết đơn vị lên mỗi ô. Một ô là tích của các ô bên dưới nó có đơn vị là tích các đơn vị của chúng. Nếu các đơn vị không khớp, một thừa số bị thiếu hoặc bị lộn ngược.

@fig:fer-tuner-tree của @sec:fer-first-estimate là một cây loại này. Các lá của nó là cỡ một hộ, tỉ lệ hộ có đàn piano, số lần lên dây của một đàn trong một năm và lượng việc của một thợ. Không lá nào là số thợ lên dây, và mỗi lá là một thứ bạn biết từ đời sống hằng ngày hoặc hình dung được.

Một lá là tốt khi bạn đặt được cận cho nó từ chính đời sống của mình. "Số đàn piano ở Chicago" là một lá kém: bạn chưa bao giờ thấy nó. "Tỉ lệ hộ có đàn piano" là một lá tốt. Hãy nghĩ đến nhà của các bạn bè, và đếm xem bao nhiêu nhà có đàn piano. Số đếm nhỏ, nhưng nó cho một cận. Mahajan gọi đây là quy tắc chia để trị [@mahajan2010, Chương 1]. Bạn tách một bài toán khó thành các bài toán dễ, và bạn dừng khi mỗi phần đều dễ.

## Khối lượng của không khí trong một phòng

::: example ex:fer-air (Không khí trong một lớp học)
Ước lượng khối lượng của không khí trong một lớp học, với khối lượng riêng của không khí $\rho = \qty{1.2}{kg/m^3}$ ở nhiệt độ phòng.

*Tách.* Khối lượng bằng thể tích nhân khối lượng riêng, và thể tích của một phòng bằng chiều dài nhân chiều rộng nhân chiều cao: $m = L W H \rho$.

*Đoán.* Một lớp học cho 30 học sinh dài 7 đến 10 m, rộng 6 đến 8 m, và cao 2,7 đến 3,3 m. Trung bình nhân của các cận là
$$ L = \sqrt{\qty{7}{m} \times \qty{10}{m}} = \qty{8.37}{m}, \quad W = \sqrt{\qty{6}{m} \times \qty{8}{m}} = \qty{6.93}{m}, \quad H = \sqrt{\qty{2.7}{m} \times \qty{3.3}{m}} = \qty{2.98}{m} . $$
*Nhân.* Thể tích là $V = L W H = \qty{173}{m^3}$, và khối lượng là
$$ m = V \rho = \qty{208}{kg} . $$
*Kiểm tra đơn vị.* $\mathrm{m} \times \mathrm{m} \times \mathrm{m} \times \mathrm{kg/m^3} = \mathrm{kg}$. Không khí trong phòng có khối lượng bằng khoảng ba người lớn. Ta không cảm thấy trọng lượng của nó, vì không khí ép lên mọi phía của mỗi vật trong phòng.
:::

@fig:fer-air-tree cho thấy cây này. Khối lượng riêng của không khí là một dữ kiện bạn tra cứu được, nên nó là một lá không có cận. Ba độ dài là các giá trị đoán. Căn phòng ở Câu 9 của @sec:f1-are-you-ready nhỏ hơn, với \qty{60}{kg} không khí. Đáp số của một bài toán Fermi phụ thuộc vào định nghĩa: một hội trường cho 300 sinh viên chứa lượng không khí gấp mười lần.

::: figure fig:fer-air-tree {fig=f1-01-air-tree width=0.8}
Cây của @ex:fer-air. Gốc, màu nhấn, là khối lượng của không khí. Thể tích là tích của ba độ dài, mỗi độ dài kèm hai cận và trung bình nhân; khối lượng riêng của không khí đã biết.
:::

## Hai cây cho một câu hỏi

Một câu hỏi có nhiều hơn một cây, và một cây thứ hai là cách kiểm tra tốt nhất cho cây thứ nhất. Nếu hai cây có các lá khác nhau cho các đáp số khớp nhau trong phạm vi độ bất định của chúng, cả hai có khả năng đều đúng. Nếu chúng không khớp, một cây có một lá sai, hoặc có một phần của câu hỏi mà nó không tính đến.

::: example ex:fer-city-water (Nước của một thành phố)
Ước lượng lượng nước mà một thành phố $P = 1.0 \times 10^{6}$ người dùng trong một ngày, bằng hai cây (@fig:fer-water-trees).

*Cây A, theo người dùng.* Mỗi người dùng nước ở nhà, và thành phố dùng thêm cho văn phòng, cửa hàng, nhà máy, công viên và nước rò rỉ khỏi đường ống. Một người dùng 100 đến 300 lít ở nhà trong một ngày: một lần tắm vòi sen 5 đến 10 phút tốn 40 đến 80 lít, và một lần xả bồn cầu tốn 6 đến 9 lít. Trung bình nhân là $u = \sqrt{\qty{100}{L} \times \qty{300}{L}} = \qty{173}{L}$ một ngày. Cả thành phố dùng gấp 1,5 đến 3 lần lượng các hộ dùng, với trung bình nhân $r = \sqrt{1.5 \times 3} = 2.12$. Vậy thành phố dùng
$$ Q_A = P u r = \qty{3.7e8}{L} $$
trong một ngày, tức $\qty{3.7e5}{m^3}$.

*Cây B, theo đường ống.* Nước vào thành phố qua 1 đến 4 ống lớn, với trung bình nhân $n = 2$. Mỗi ống có đường kính 1 đến 2 m, với trung bình nhân $d = \sqrt{\qty{1}{m} \times \qty{2}{m}} = \qty{1.41}{m}$, và nước chảy với tốc độ 1 đến 3 m/s, với trung bình nhân $v = \sqrt{\qty{1}{m/s} \times \qty{3}{m/s}} = \qty{1.73}{m/s}$. Tiết diện của một ống là $A = \pi d^2/4 = \qty{1.57}{m^2}$, và trong một ngày $\Delta t = \qty{86400}{s}$ các ống đưa vào
$$ Q_B = n A v \Delta t = \qty{4.7e5}{m^3} . $$
*So sánh.* Hai cây khớp nhau trong phạm vi một hệ số 1,3. Thành phố dùng khoảng $\qty{4e5}{m^3}$ nước trong một ngày, khoảng 400 lít cho mỗi người.
:::

::: figure fig:fer-water-trees {fig=f1-01-water-trees width=1}
Hai cây cho lượng nước của một thành phố một triệu người, từ @ex:fer-city-water. (a) Theo người dùng: lượng nước mỗi người dùng ở nhà, nhân với tỉ số giữa lượng nước của thành phố và lượng nước của các hộ. (b) Theo đường ống: số ống lớn, tiết diện của mỗi ống và tốc độ của nước. Hai gốc, màu nhấn, khớp nhau trong phạm vi một hệ số 1,3.
:::

Hai cây không có lá chung nào. Cây A không biết gì về đường ống, và cây B không biết gì về vòi sen. Đó là lí do sự khớp nhau của chúng có ý nghĩa. @sec:fer-checking so cả hai với lượng nước của New York, và bài thực hành của chương này đo lá thứ nhất của cây A ở nhà bạn.

Cây B có một bài học thứ hai. Đường kính $d$ đi vào tiết diện dưới dạng $d^2$, nên một giá trị đoán của $d$ sai một hệ số 1,4 làm tiết diện sai một hệ số 2. Một lá đi vào cây hai lần, hoặc với một lũy thừa, có trọng số lớn hơn một lá đi vào một lần. @sec:fer-errors-cancel cho con số cụ thể về điều này.

## Những lá nên tránh

Có những cách tách không giúp gì. Một cây có các lá khó như gốc chưa đưa bài toán đi đâu cả. "Số thợ lên dây bằng số đàn piano chia cho số đàn của một thợ" là một cách tách đúng, nhưng nó cần hai con số mà bạn không đoán được. Hãy xuống thêm một tầng cho đến khi mỗi lá là một thứ bạn biết.

Một lá che giấu một giả thiết cũng là một rủi ro. "Mỗi hộ có một đàn piano" là một lá có giá trị 1 và không có cận, và nó khác xa sự thật. Hãy viết mỗi lá kèm hai cận của nó, kể cả khi bạn cảm thấy chắc chắn, và bạn sẽ thấy ngay những lá như vậy.

::: estimate est:fer-heartbeats (Số nhịp tim của một đời người)
Tim người đập bao nhiêu lần trong một đời? Một trái tim lúc nghỉ đập 60 đến 100 lần một phút, với trung bình nhân $R = 77.5$ nhịp trên phút. Một đời người kéo dài 70 đến 85 năm, với trung bình nhân $T = 77.1$ năm. Một năm có $5.26 \times 10^{5}$ phút, nên tim đập
$$ N = R T \times 5.26 \times 10^{5} = 3.1 \times 10^{9} $$
lần trong một đời, khoảng ba tỉ lần. Các đơn vị: nhịp trên phút nhân năm nhân phút trên năm cho số nhịp.
:::

::: check chk:fer-factors
1. Vẽ một cây cho số chữ trong một cuốn sách 300 trang, với đơn vị của mỗi ô.
2. Một học sinh tách khối lượng của không khí trong một phòng thành $m = L W H/\rho$. Tìm lỗi sai từ các đơn vị.
3. Trong cây B của @ex:fer-city-water, một ống đường kính 1 m và một ống đường kính 2 m có tiết diện khác nhau bao nhiêu lần?
:::
