---
title: "Thực hành: một nam châm và hai nam châm"
source: content/E4-electrodynamics/02-multipoles/07-mpl-magnet-lab.md
source_hash: "8c0df900"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã hỏi từ trường của hai đĩa hướng ngược chiều nhau giảm theo khoảng cách như thế nào. Bài thực hành này đo điều đó. Điện thoại có một từ kế đọc được ba thành phần của từ trường, và ở cách vài xentimét, từ trường của một nam châm đĩa lớn gấp mười lần từ trường của Trái Đất. Một đĩa nằm phẳng là một lưỡng cực, và trong mặt phẳng chứa tâm của nó, từ trường giảm theo $1/r^3$ (@eq:mpl-dipole-field). Hai đĩa đặt cạnh nhau, một cái cực bắc hướng lên và một cái cực nam hướng lên, không có mômen lưỡng cực, và từ trường của chúng giảm theo $1/r^4$, đó là từ trường của một tứ cực. Bài thực hành đo cả hai độ dốc, mômen của một đĩa, và khoảng cách giữa hai lưỡng cực của cặp (@fig:mpl-lab).

::: lab lab:mpl-magnet-quadrupole (Một nam châm và hai nam châm) {kind=home kit=maker}
*Mục tiêu.* Đo thành phần thẳng đứng của từ trường trong mặt phẳng của các nam châm, từ 3 tới \qty{15}{cm}, với một nam châm đĩa và với hai đĩa hướng ngược chiều nhau. Tìm độ dốc của mỗi trường hợp trên đồ thị log-log, mômen $m$ của một đĩa, và tích $ms$ của cặp.

*Dụng cụ.* Một điện thoại có từ kế và một ứng dụng hiển thị số đọc thô của nó theo micrôtesla, chẳng hạn phyphox [@staacks2018]. Hai nam châm đĩa neodymi đường kính \qty{10}{mm}, dày \qty{3}{mm}. Một cái kẹp phơi quần áo bằng nhựa hoặc một cái kẹp, một cây thước \qty{30}{cm}, băng dính giấy, một tờ giấy. Một cái bàn gỗ hoặc nhựa, không có thép bên trong hay bên dưới trong phạm vi nửa mét xung quanh. Tuỳ chọn: một cảm biến Hall tuyến tính nối với Arduino, cho phần mở rộng.

*Các bước.*

1. Dọn chìa khoá, dụng cụ và các nam châm khác ra khỏi bàn. Mở ứng dụng và đặt điện thoại nằm phẳng. Cầm một đĩa cách một cạnh của điện thoại \qty{3}{cm} và trượt nó chậm dọc theo cạnh ấy. Thành phần thẳng đứng $B_z$ đạt cực đại khi đĩa ở ngang vị trí cảm biến. Làm tương tự dọc theo cạnh thứ hai, rồi đánh dấu vị trí cảm biến trên màn hình bằng một mẩu băng dính. Ở hầu hết điện thoại, cảm biến nằm gần đầu trên.
2. Dán băng dính cố định điện thoại xuống bàn để nó không xê dịch được. Các nam châm sẽ nằm trên đường thẳng đi qua cảm biến, song song với mép trên và ra ngoài cạnh bên của điện thoại. Dán cây thước xuống bàn ngay bên ngoài mép trên, song song với đường đó, với vạch số không ngang với dấu. Dán tờ giấy bên cạnh thước và vạch các dấu trên đường đó tại $r = 3$, 4, 5, 6, 7, 8, 10, 12 và \qty{15}{cm}.
3. Mang cả hai nam châm ra xa hơn một mét, và ghi số đọc $B_{z0}$ trong mười giây. Đây là từ trường của Trái Đất cộng với độ lệch cảm biến, và nó được trừ đi khỏi mọi số đọc.
4. Đặt một đĩa nằm phẳng trên đường thẳng, cực bắc hướng lên, tâm của nó trùng với dấu ở \qty{15}{cm}. Ghi $B_z$ trong năm giây và ghi lại giá trị trung bình. Lần lượt dời đĩa tới từng dấu, từ ngoài vào trong. Sau đó mang nó ra xa và ghi lại $B_{z0}$. Nếu giá trị này đã thay đổi hơn \qty{0.5}{\micro T}, hãy đo lại cả loạt.
5. Để hai đĩa tự hút sập vào nhau, nằm cạnh nhau, một cái cực bắc hướng lên và một cái cực nam hướng lên. Chúng chạm nhau, và hai tâm cách nhau \qty{1}{cm}. Giữ chúng trong cái kẹp để chúng không lật được, rồi đặt chúng lên đường thẳng sao cho đường thẳng đi qua cả hai tâm. Lấy $r$ là khoảng cách từ trung điểm của cặp tới cảm biến, và lặp lại bước 4.
6. Trừ $B_{z0}$ khỏi mỗi số đọc. Vẽ $|B_z|$ theo $r$ trên các trục log-log cho một đĩa và cho cặp, và khớp một đường thẳng cho mỗi trường hợp.
7. Mở rộng: đặt một cảm biến Hall tuyến tính trên đường thẳng, con chip của nó ngang độ cao tâm các đĩa. Lặp lại bước 4 cho một đĩa ở 1,5, 2, 2,5 và \qty{3}{cm}. Lấy trung bình 100 số đọc ở mỗi điểm. Ở gần, các số đọc vượt lên trên đường lưỡng cực.

::: safety
Hai đĩa neodymi hút nhau sập lại từ cách vài xentimét với lực từ một niutơn trở lên (@ex:mpl-snap), và chúng kẹp vào da. Hãy tách chúng bằng cách trượt, không bao giờ kéo thẳng hai mép đang chạm nhau ra xa nhau, và để chúng cách xa nhau khi không dùng. Để chúng xa tầm tay trẻ nhỏ: hai nam châm bị nuốt vào có thể hút nhau qua thành ruột, và khi đó phải phẫu thuật. Để chúng cách máy tạo nhịp tim hay các thiết bị cấy ghép khác ít nhất \qty{15}{cm}, và để xa thẻ ngân hàng và đồng hồ cơ. Không đặt nam châm lên điện thoại: nó có thể làm từ hoá các bộ phận của điện thoại và làm la bàn của máy chỉ sai cho tới khi la bàn được hiệu chuẩn lại.
:::
:::

::: figure fig:mpl-lab {fig=e4-02-lab width=1}
(a) Bố trí nhìn từ trên xuống. Điện thoại được dán nằm phẳng, có dấu ở vị trí cảm biến gần mép trên. Cây thước nằm ngay bên ngoài mép ấy với vạch số không ngang với dấu, còn cặp đĩa nằm trên đường thẳng đi qua cảm biến, bên cạnh thước, với trung điểm ở khoảng cách $r$. Một đĩa có cực bắc hướng lên (màu nhấn), đĩa kia có cực nam hướng lên (màu mực). (b) Các số đọc mô phỏng $|B_z|$ theo $r$ trên các trục log-log cho một đĩa (chấm màu mực) và cho cặp (chấm màu nhấn), với các đường khớp có độ dốc $-3{,}00$ và $-4{,}03$. Đường màu xám là từ trường của Trái Đất, \qty{45.8}{\micro T}, để so sánh.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ từ trường chính xác của hai đĩa được từ hoá đều với $\mu_0M = \qty{1.30}{T}$, tại một cảm biến nằm cao hơn tâm các đĩa \qty{2.5}{mm}. Mô phỏng thêm một sai số ngẫu nhiên \qty{0.3}{mm} vào vị trí của mỗi đĩa và \qty{0.3}{\micro T} vào mỗi số đọc, và $B_{z0}$ đã được trừ đi. Hãy tự làm và dùng số liệu của chính bạn.

| $r$ (\unit{cm}) | một đĩa (\unit{\micro T}) | cặp (\unit{\micro T}) |
| --- | --- | --- |
| 3 | 923,2 | 992,6 |
| 4 | 387,5 | 300,8 |
| 5 | 192,0 | 119,1 |
| 6 | 111,1 | 57,5 |
| 7 | 71,4 | 31,8 |
| 8 | 48,3 | 17,8 |
| 10 | 24,3 | 7,4 |
| 12 | 13,8 | 3,5 |
| 15 | 7,0 | 1,2 |

Ở \qty{3}{cm} cặp đĩa cho số đọc lớn hơn một đĩa, còn ở \qty{15}{cm} nó chỉ bằng một phần sáu. Cặp đĩa không có mômen lưỡng cực, nhưng ở gần nó không hề yếu hơn một nam châm.

*Phép khớp.* Mỗi điểm có một độ bất định do \qty{0.3}{\micro T} của số đọc và do \qty{0.3}{mm} của vị trí. Phần thứ hai bằng $3 \times 0{,}03/r$ số đọc với một đĩa và $4 \times 0{,}03/r$ với cặp, với $r$ tính bằng xentimét. Các đường bình phương tối thiểu có trọng số của $\ln|B_z|$ theo $\ln r$ từ 5 tới \qty{15}{cm} [@taylor1997] có độ dốc
$$ \text{one disc:}\quad -2.998(24) ; \qquad \text{pair:}\quad -4.027(51) . $$
Khi tính cả các điểm ở 3 và \qty{4}{cm}, độ dốc là $-3{,}012(17)$ và $-4{,}06(3)$. Ở \qty{3}{cm} một đĩa vẫn là một lưỡng cực, nhưng cặp đĩa chưa phải là một tứ cực thuần tuý.

*Các mômen.* Khi cố định độ dốc ở $-3$, @eq:mpl-dipole-field trong mặt phẳng của đĩa cho $|B_z| = \mu_0m/4\pi r^3$, và phép khớp từ 5 tới \qty{15}{cm} cho $m = \qty{0.2431(15)}{A.m^2}$. Với một đĩa có thể tích \qty{2.36e-7}{m^3}, giá trị đó ứng với $\mu_0M = \qty{1.30}{T}$, một giá trị bình thường với loại nam châm này. Cặp đĩa là hai lưỡng cực $\pm m$ cách nhau $s$. Trong mặt phẳng, dọc theo đường thẳng đi qua cả hai, hai từ trường $\mu_0m/4\pi(r \mp s/2)^3$ ngược dấu nhau, và hiệu của chúng là
$$ |B_z| = \frac{3\mu_0ms}{4\pi r^4}\left(1 + \frac{5}{6}\,\frac{s^2}{r^2} + \cdots\right) . $$ {#eq:mpl-lab-pair}
Khớp số hạng đầu với độ dốc cố định ở $-4$ cho $ms = \qty{2.49(3)e-3}{A.m^3}$, và kết hợp với mômen của một đĩa cho $s = \qty{1.02(1)}{cm}$. Phép khớp ấy bỏ qua số hạng tiếp theo của @eq:mpl-lab-pair, bằng 3,3 % ở \qty{5}{cm}. Khi tính cả số hạng đó, phép khớp cho $ms = \qty{2.44(3)e-3}{A.m^3}$ và $s = \qty{1.00(1)}{cm}$. Hai đĩa chạm nhau, nên tâm của chúng cách nhau \qty{1.0}{cm}.

*Bài thực hành cho thấy gì.* Từ 3 tới \qty{15}{cm}, một đĩa là một lưỡng cực, còn cặp đĩa là một tứ cực. Như @sec:mpl-expansion đã nói, mômen dẫn đầu quyết định luỹ thừa, và độ dốc chuyển từ $-3$ sang $-4$ khi mômen lưỡng cực bị triệt tiêu. Với $m$ đo được và $s = \qty{1.0}{cm}$, số hạng đầu của @eq:mpl-lab-pair cho 116,7, 7,29 và \qty{1.44}{\micro T} ở 5, 10 và \qty{15}{cm}, so với các số đọc 119,1, 7,4 và 1,2. Ở \qty{3}{cm} nó cho \qty{900}{\micro T}, còn cặp đĩa cho số đọc 992,6, cao hơn 10 %. Số hạng tiếp theo của @eq:mpl-lab-pair, $\tfrac{5}{6}(s/r)^2$, bằng 9,3 % ở \qty{3}{cm}: các mômen bậc cao của cặp đĩa hiện ra ở gần và tắt nhanh. Ở \qty{6.3}{cm} cặp đĩa tạo ra \qty{45.8}{\micro T}, bằng từ trường của Trái Đất ở Hà Nội. Một đĩa làm được điều đó ở \qty{8.1}{cm}. Một cặp có tầm với ngắn. Đó là lí do một nam châm tủ lạnh dẻo được từ hoá thành những dải hẹp ngược dấu nhau: nó bám chặt vào cửa tủ mà hầu như không hút một cái ghim ở cách một xentimét. Trong phần mở rộng, từ trường chính xác của một đĩa ở ngang độ cao tâm của nó bằng 1,113 lần từ trường lưỡng cực ở \qty{1.5}{cm}. Nó bằng 1,062 lần ở \qty{2}{cm} và 1,027 lần ở \qty{3}{cm}. Ở đó kích thước của đĩa, \qty{1}{cm}, không còn nhỏ so với khoảng cách (@sec:mpl-magnetic). Ở \qty{1.5}{cm} phần vượt là \qty{0.8}{mT}, bằng hai bước của Arduino với một cảm biến \qty{14}{mV/mT}, nên cần lấy trung bình nhiều số đọc mới thấy được.
