---
title: "Thực hành: một đèn pin và định luật nghịch đảo bình phương"
source: content/E3-optics/01-what-light-is/07-lit-torch-lab.md
source_hash: "d85a11d0"
translator: agent
reviewed_by: ""
---

Bài thực hành này kiểm tra @eq:lit-inverse-square bằng đèn pin của một điện thoại và cảm biến ánh sáng của một điện thoại thứ hai. Bạn đọc độ rọi ở mười khoảng cách và ở sáu góc. Một đường thẳng qua các số đọc theo khoảng cách cho cường độ sáng của đèn pin, và nó cũng cho bạn biết ánh sáng dường như đi ra từ đâu. Các góc kiểm tra định luật cosin, và kiểm tra cả chính cảm biến. @fig:lit-lab-setup cho thấy cách bố trí. Các bảng và các đồ thị của mục này cho thấy số đọc mô phỏng, không phải phép đo.

::: figure fig:lit-lab-setup {fig=e3-01-lab-setup width=1}
(a) Cách bố trí nhìn từ bên cạnh. Điện thoại có đèn pin đứng trên các cuốn sách, với đèn LED ở ngang độ cao của cảm biến ánh sáng của điện thoại thứ hai. Điện thoại thứ hai quay về phía nó, ở khoảng cách $r$ dọc theo một thước dây. Ánh sáng dường như đi ra từ một điểm nằm sau mặt kính của đèn pin một đoạn $r_0$. (b) Nhìn từ trên xuống: trong phần đo góc, điện thoại cảm biến quay quanh cảm biến của nó một góc $\theta$ trên một thước đo góc in trên giấy. Hình vẽ không theo tỉ lệ.
:::

## Một đường thẳng từ định luật nghịch đảo bình phương

Ba hiệu ứng làm các số đọc lệch khỏi $I_\mathrm{v}/r^2$. Căn phòng không hoàn toàn tối, nên cảm biến đọc được một độ rọi nền $E_\mathrm{b}$ khi đèn pin tắt. Bạn đo $r$ từ mặt kính của đèn pin, nhưng ánh sáng dường như đi ra từ một điểm nằm sau mặt kính một đoạn $r_0$, bên trong thấu kính của đèn LED. Và ở khoảng cách ngắn, đèn pin không phải là một điểm. Bài thực hành giữ $r$ ít nhất bằng \qty{0.20}{m}, gấp hai mươi lần kích thước của đèn LED, để hiệu ứng thứ ba nhỏ. Với hai hiệu ứng đầu,
$$ E_\mathrm{v} = \frac{I_\mathrm{v}}{(r + r_0)^2} + E_\mathrm{b} . $$ {#eq:lit-lab-model}

Hãy trừ đi độ rọi nền và lấy nghịch đảo căn bậc hai của cả hai vế:
$$ y = \frac{1}{\sqrt{E_\mathrm{v} - E_\mathrm{b}}} = \frac{1}{\sqrt{I_\mathrm{v}}}\,r + \frac{r_0}{\sqrt{I_\mathrm{v}}} . $$ {#eq:lit-lab-line}
Đồ thị của $y$ theo $r$ là một đường thẳng. Độ dốc của nó cho cường độ sáng: $I_\mathrm{v}$ bằng một chia cho bình phương của độ dốc. Tỉ số giữa tung độ gốc và độ dốc cho $r_0$. Nếu ánh sáng không giảm theo nghịch đảo bình phương, các điểm sẽ nằm trên một đường cong.

::: lab lab:lit-torch-inverse-square (Một đèn pin và định luật nghịch đảo bình phương) {kind=home kit=phone}
*Mục tiêu.* Đo độ rọi của đèn pin điện thoại ở mười khoảng cách từ \qty{0.20}{m} tới \qty{1.50}{m}. Tìm cường độ sáng của nó chính xác tới vài phần trăm, và khoảng cách $r_0$ của điểm nguồn hiệu dụng của nó. Ở \qty{0.50}{m}, đo độ rọi ở sáu góc và so sánh với định luật cosin.

*Dụng cụ.* Hai điện thoại: một chiếc có đèn pin, và một chiếc có ứng dụng phyphox, ứng dụng này hiển thị số đọc của cảm biến ánh sáng tính bằng lux [@staacks2018]. Một đèn pin LED nhỏ có thể thay cho điện thoại thứ nhất. Một thước dây \qty{2}{m}, băng dính, hai chồng sách, một thước đo góc in trên giấy, và một cái bàn dài ít nhất \qty{1.6}{m} trong một căn phòng mà bạn có thể làm tối.

*Các bước.*

1. Hãy tìm cảm biến ánh sáng của điện thoại thứ hai. Mở cảm biến ánh sáng trong phyphox, hướng điện thoại về phía một ngọn đèn, và dùng một ngón tay che từng phần nhỏ ở phía trên màn hình. Số đọc giảm nhiều nhất khi bạn che cảm biến. Đánh dấu chỗ của nó bằng một mẩu băng dính nhỏ dán bên cạnh.
2. Hãy dán thước dây dọc theo mặt bàn. Đặt điện thoại có đèn pin đứng trên chồng sách của nó ở vạch không của thước, với mặt kính của đèn pin ở vạch không và đèn pin hướng dọc theo thước.
3. Hãy đặt điện thoại cảm biến đứng trên chồng sách của nó, quay về phía đèn pin, với cảm biến ở ngang độ cao của đèn LED và ở ngay trên thước. Dịch nó cho tới khi nó đọc được nhiều ánh sáng nhất, và đánh dấu đường này trên mặt bàn bằng băng dính. Giữ điện thoại trên đường này.
4. Hãy làm tối căn phòng. Khi đèn pin tắt, đọc cảm biến trong khoảng \qty{5}{s} và ghi lại giá trị trung bình. Đây là $E_\mathrm{b}$.
5. Hãy bật đèn pin. Đặt cảm biến ở $r = 0{,}20$; 0,25; 0,30; 0,40; 0,50; 0,60; 0,80; 1,00; 1,20 và \qty{1.50}{m}, đo từ mặt kính của đèn pin tới cảm biến. Ở mỗi khoảng cách, ghi lại giá trị trung bình của các số đọc trong khoảng \qty{5}{s}.
6. Ở $r = \qty{0.50}{m}$, hãy đặt thước đo góc dưới điện thoại cảm biến, với tâm của thước ở ngay dưới cảm biến. Quay điện thoại quanh cảm biến tới $\theta = 0$, 15, 30, 45, 60 và \qty{75}{°}, và ghi lại số đọc trung bình ở mỗi góc.
7. Hãy đọc lại khoảng cách thứ nhất. Nếu số đọc thay đổi hơn 2 phần trăm, đèn pin đã mờ đi khi nó nóng lên: hãy để nó nguội rồi làm lại lượt đo, nhanh hơn.

::: safety
Đèn LED của đèn pin điện thoại rất sáng. Đừng nhìn vào nó từ gần, và hướng nó dọc theo mặt bàn, tránh xa khuôn mặt. Tắt nó giữa các lượt đo, vì nó nóng lên. Bạn làm việc trong một căn phòng tối: trước hết hãy dọn túi và dây điện khỏi sàn, và để sẵn một ngọn đèn thứ hai trong tầm tay để bật lên khi bạn di chuyển. Giữ các điện thoại trên chồng sách, tránh xa mép bàn.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong các bảng của mục này là số đọc mô phỏng, không phải phép đo. Chúng được tính từ @eq:lit-lab-model với $I_\mathrm{v} = \qty{28.0}{cd}$, $r_0 = \qty{9}{mm}$ và $E_\mathrm{b} = \qty{0.8}{lx}$, với một sai số ngẫu nhiên bằng 2 phần trăm của tín hiệu cộng \qty{0.2}{lx}, rồi được làm tròn tới \qty{0.1}{lx}. Hãy tự làm các lượt đo và dùng các con số của chính bạn.

Độ rọi nền là $E_\mathrm{b} = \qty{0.8}{lx}$. Bảng cho các số đọc ở mười khoảng cách, và $y$ của @eq:lit-lab-line.

| $r$ (m) | 0,20 | 0,25 | 0,30 | 0,40 | 0,50 | 0,60 | 0,80 | 1,00 | 1,20 | 1,50 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 641,8 | 420,8 | 292,4 | 165,0 | 107,8 | 74,6 | 43,6 | 29,3 | 19,7 | 12,8 |
| $y$ ($\mathrm{lx^{-1/2}}$) | 0,0395 | 0,0488 | 0,0586 | 0,0780 | 0,0967 | 0,1164 | 0,1529 | 0,1873 | 0,2300 | 0,2887 |

Ở hàng thứ nhất, $y = 1/\sqrt{\qty{641.8}{lx} - \qty{0.8}{lx}} = \qty{0.0395}{lx^{-1/2}}$. Một sai số $\sigma_E$ của một số đọc gây ra sai số $\sigma_y = \tfrac{1}{2}\,y\,\sigma_E/(E_\mathrm{v} - E_\mathrm{b})$ của $y$, nên một số đọc có sai số 2 phần trăm cho $y$ với sai số 1 phần trăm. Các điểm ở xa, nơi phần sai số nền \qty{0.2}{lx} đáng kể hơn, có sai số lớn hơn. Đường thẳng khớp nhất, với mỗi điểm được gán trọng số $1/\sigma_y^2$, có độ dốc $0{,}18975$ với sai số chuẩn $0{,}00151$, tính bằng $\mathrm{lx^{-1/2}\,m^{-1}}$, và tung độ gốc $0{,}00158$ với sai số chuẩn $0{,}00052$, tính bằng $\mathrm{lx^{-1/2}}$. Vậy
$$ I_\mathrm{v} = \frac{1}{0.18975^2}\ \mathrm{cd} = \qty{27.8}{cd} , \qquad r_0 = \frac{0.00158}{0.18975}\ \mathrm{m} = \qty{8}{mm} , $$
với các sai số chuẩn \qty{0.4}{cd} và \qty{3}{mm}. Sai số tương đối của $I_\mathrm{v}$, 1,6 phần trăm, gấp hai lần sai số tương đối của độ dốc. Độ dốc có đơn vị $\mathrm{lx^{-1/2}\,m^{-1}}$, nên một chia cho bình phương của nó có đơn vị $\mathrm{lx\,m^2}$, chính là candela. @fig:lit-lab-record cho thấy các số đọc và đường khớp.

::: figure fig:lit-lab-record {fig=e3-01-lab-record width=1}
Số đọc mô phỏng của bài thực hành, không phải phép đo. (a) Độ rọi theo khoảng cách, trên các thang logarit, khi đã trừ độ rọi nền. Đường liền nét là @eq:lit-lab-model với $I_\mathrm{v}$ và $r_0$ đã khớp; đường nét đứt là hàm lũy thừa khớp nhất không có $r_0$, với số mũ $-1{,}97$. (b) $y$ theo $r$, với đường thẳng khớp nhất được kéo dài về $r = 0$, nơi tung độ gốc của nó cho $r_0$. (c) Tỉ số giữa số đọc ở góc $\theta$ và số đọc ở $\theta = 0$, khi đã trừ độ rọi nền, theo $\theta$, cùng với $\cos\theta$ (đường nét đứt).
:::

Đường thẳng đi qua cả mười điểm trong phạm vi sai số của chúng: tổng bình phương các phần dư, mỗi phần dư chia cho bình phương sai số của nó, bằng 4,1 với 8 bậc tự do. Định luật nghịch đảo bình phương đúng từ \qty{0.2}{m} tới \qty{1.5}{m}. Giá trị $I_\mathrm{v}$ đã khớp phù hợp với giá trị của mô hình, \qty{28.0}{cd}, trong phạm vi một sai số chuẩn, và $r_0$ cũng vậy.

Độ lệch $r_0$ có ý nghĩa. Một hàm lũy thừa khớp với cùng các số đọc mà không có độ lệch cho số mũ $-1{,}97$, không phải $-2$. Điều này trông như định luật nghịch đảo bình phương không còn đúng, nhưng đó chỉ là một gốc sai của $r$. Khi có độ lệch, số mũ là $-2{,}00$. Một điểm nguồn nằm bên trong đèn pin vài milimét là điều bạn có thể chờ đợi: ánh sáng đi ra từ một thấu kính nhỏ đặt trên đèn LED, và thấu kính dịch chuyển điểm mà các tia sáng dường như gặp nhau.

Bảng cho các số đọc ở sáu góc, tại $r = \qty{0.50}{m}$.

| $\theta$ (°) | 0 | 15 | 30 | 45 | 60 | 75 |
| --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 110,0 | 106,0 | 94,6 | 75,3 | 53,4 | 26,5 |
| tỉ số | 1,000 | 0,963 | 0,859 | 0,682 | 0,482 | 0,235 |
| $\cos\theta$ | 1,000 | 0,966 | 0,866 | 0,707 | 0,500 | 0,259 |

Tỉ số là $(E_\mathrm{v} - E_\mathrm{b})$ ở góc $\theta$ chia cho cùng đại lượng đó ở $\theta = 0$. Tới \qty{30}{°}, nó theo $\cos\theta$ với sai khác không quá 1 phần trăm. Ở \qty{45}{°} và \qty{60}{°} nó thấp hơn 4 phần trăm, và ở \qty{75}{°} nó thấp hơn 9 phần trăm. Ánh sáng như nhau ở mọi góc này, nên nguyên nhân nằm ở cảm biến. Ở các góc lớn, ô cửa sổ nhỏ của cảm biến và khung của điện thoại che bớt nó. Vì thế phần đo khoảng cách của bài thực hành giữ cảm biến quay về phía đèn pin, ở $\theta = 0$.

## Độ bất định

Phép khớp cho $I_\mathrm{v}$ chính xác tới 1,6 phần trăm, nhưng ba sai số hệ thống có thể lớn hơn. Hiệu chuẩn của cảm biến điện thoại chính xác tới khoảng 10 tới 20 phần trăm, và nó làm mọi số đọc thay đổi theo cùng một hệ số. Nó làm $I_\mathrm{v}$ thay đổi theo hệ số đó, nhưng không làm thay đổi $r_0$ hay số mũ. Để kiểm tra, hãy so sánh số đọc của hai điện thoại ở cùng một chỗ. Độ rọi nền có thể thay đổi trong lúc bạn làm, nếu một màn hình hay một cửa sổ chiếu sáng căn phòng. Hãy đọc lại nó ở cuối. Một sai số \qty{0.5}{lx} của $E_\mathrm{b}$ làm số đọc ở \qty{1.5}{m} thay đổi 4 phần trăm, nhưng làm số đọc ở \qty{0.2}{m} thay đổi chưa tới 0,1 phần trăm. Cuối cùng, đèn pin mờ đi khi nóng lên, điều mà bước 7 kiểm tra.

::: check chk:lit-torch-lab
1. Vì sao bài thực hành vẽ $1/\sqrt{E_\mathrm{v} - E_\mathrm{b}}$ theo $r$, mà không vẽ $E_\mathrm{v}$?
2. Cảm biến đọc cao hơn 15 phần trăm ở mọi khoảng cách. Các giá trị $I_\mathrm{v}$ và $r_0$ đã khớp thay đổi như thế nào?
3. Dùng các giá trị đã khớp để dự đoán số đọc ở $r = \qty{2.00}{m}$, kể cả độ rọi nền.
:::
