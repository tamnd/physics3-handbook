---
title: "Thực hành: một quả bóng trên máng nghiêng"
source: content/S14-motion-and-newtons-laws/03-acceleration-on-a-line/06-acc-ramp-lab.md
source_hash: "6cc2f42e"
translator: agent
reviewed_by: ""
---

Một quả bóng rơi tự do tăng tốc quá nhanh để bấm giờ bằng tay. Một quả bóng lăn xuống một máng nghiêng thoải tăng tốc chậm, và chuyển động của nó kéo dài vài giây. Trong bài thực hành này, bạn bấm giờ một quả bóng lăn từ trạng thái đứng yên qua năm quãng đường trên một tấm ván dài. Nếu gia tốc $a$ không đổi, phương trình $\Delta x = v_0 t + \tfrac12 a t^2$ của @sec:acc-equations, với $v_0 = 0$, cho
$$ \Delta x = \tfrac12 a t^2. $$
Vậy đồ thị của $\Delta x$ theo $t^2$ là một đường thẳng đi qua gốc, và độ dốc của nó là $a/2$. Đường thẳng là một phép thử xem gia tốc có không đổi hay không, và độ dốc cho giá trị của gia tốc.

## Bài thực hành

::: lab lab:acc-ramp (Gia tốc của một quả bóng trên máng nghiêng) {kind=home kit=phone}
*Mục tiêu.* Bấm giờ một quả bóng lăn từ trạng thái đứng yên xuống một tấm ván qua năm quãng đường, vẽ quãng đường theo bình phương của thời gian, và tìm gia tốc cùng một độ bất định từ độ dốc.

*Dụng cụ.* Một tấm ván hoặc một tấm kệ thẳng và nhẵn dài khoảng \qty{2}{m}. Sách để kê một đầu lên. Một quả bóng cứng, như một quả bóng gôn hoặc một viên bi lớn. Một thước dây, băng dính giấy và một cây thước kẻ. Một điện thoại có đồng hồ bấm giờ. Một hộp giày để đón quả bóng. Nên có một người bạn giúp.

*Lắp đặt.* @fig:acc-ramp-setup cho thấy cách lắp đặt. Hãy đặt tấm ván trên sàn và kê một đầu lên cao khoảng \qty{10}{cm} bằng sách. Hãy đánh dấu một vạch xuất phát bằng băng dính gần đầu trên. Hãy đánh dấu các quãng đường \qty{0.30}{m}, \qty{0.60}{m}, \qty{0.90}{m}, \qty{1.20}{m} và \qty{1.50}{m} tính từ vạch xuất phát. Hãy đặt cái hộp ở chân tấm ván. Hãy lăn quả bóng một lần và kiểm tra rằng nó chạy thẳng xuống. Nếu nó lăn ra khỏi mép, hãy cho nó lăn trong một rãnh, như nếp gấp của một dải bìa dài.

::: figure fig:acc-ramp-setup {fig=s14-03-ramp-setup width=1}
Cách lắp đặt của bài thực hành, nhìn từ bên cạnh. Một tấm ván tựa trên một chồng sách, với các vạch băng dính ở các quãng đường tính từ vạch xuất phát. Quả bóng xuất phát từ trạng thái đứng yên ở vạch, và một cái hộp ở chân ván đón nó. Hình vẽ không theo tỉ lệ: độ dốc của tấm ván trong bài thực hành nhỏ hơn nhiều.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn: nếu quả bóng mất \qty{1.2}{s} để lăn \qty{0.30}{m}, nó mất bao lâu để lăn \qty{1.20}{m}?
2. Hãy giữ cây thước kẻ ngang qua tấm ván, sát phía trước quả bóng ở vạch xuất phát. Hãy nhấc nhanh cây thước lên, để quả bóng xuất phát từ trạng thái đứng yên, và bấm đồng hồ cùng lúc đó.
3. Hãy dừng đồng hồ khi mặt trước của quả bóng đi qua vạch \qty{0.30}{m}. Hãy nhìn vạch từ bên cạnh, ở độ cao của tấm ván.
4. Hãy làm ba lần chạy tới mỗi vạch trong năm vạch, và ghi các thời gian vào một bảng.
5. Hãy tìm thời gian trung bình và một nửa khoảng biến thiên cho mỗi vạch, như ở Chương 1. Ba số đọc chỉ cho một khoảng biến thiên thô, nên hãy dùng nửa khoảng biến thiên lớn nhất của năm bộ số làm độ bất định $\delta t$ của mọi giá trị trung bình.
6. Hãy tính $t^2$ cho mỗi thời gian trung bình. Độ bất định của nó là $2t\,\delta t$, bằng một nửa hiệu giữa $(t + \delta t)^2$ và $(t - \delta t)^2$.
7. Hãy vẽ $\Delta x$ theo $t^2$, với các thanh sai số nằm ngang. Hãy kẻ một đường thẳng qua các thanh sai số, hoặc khớp một đường xu hướng, và tìm độ dốc của nó. Hãy kẻ đường dốc nhất và đường ít dốc nhất vẫn còn đi qua tất cả các thanh sai số, và tìm độ dốc của chúng. Gia tốc bằng hai lần độ dốc, và độ bất định của nó là hiệu của hai độ dốc giới hạn.

::: safety
Chỉ nghiêng tấm ván một chút: vài cuốn sách là đủ, và quả bóng không được bay ra khỏi đầu ván. Hãy đón quả bóng bằng cái hộp ở chân tấm ván, để nó không lăn ra sàn, chỗ ai đó có thể giẫm lên. Hãy giữ sàn quanh tấm ván không có túi và dây cáp. Hãy nhặt các viên bi ngay sau bài thực hành, vì một viên bi trên sàn dễ làm người trượt ngã, và một trẻ nhỏ có thể nuốt nó.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả gì. Nó dùng một gia tốc thật \qty{0.40}{m/s^2} và các thời gian bấm tay phân tán khoảng \qty{0.05}{s}. Các số đọc của chính bạn sẽ khác. Bảng cho ba thời gian ứng với mỗi quãng đường, giá trị trung bình của chúng, một nửa khoảng biến thiên của chúng, và bình phương của giá trị trung bình. Các giá trị trung bình giữ thêm một chữ số so với các thời gian, để bình phương của chúng không mang thêm sai số làm tròn.

| $\Delta x$ (m) | 0,30 | 0,60 | 0,90 | 1,20 | 1,50 |
| --- | --- | --- | --- | --- | --- |
| thời gian lần một (s) | 1,22 | 1,75 | 2,12 | 2,42 | 2,73 |
| thời gian lần hai (s) | 1,17 | 1,69 | 2,15 | 2,48 | 2,75 |
| thời gian lần ba (s) | 1,27 | 1,72 | 2,11 | 2,43 | 2,73 |
| $t$ trung bình (s) | 1,220 | 1,720 | 2,127 | 2,443 | 2,737 |
| nửa khoảng biến thiên (s) | 0,05 | 0,03 | 0,02 | 0,03 | 0,01 |
| $t^2$ (s²) | 1,49 | 2,96 | 4,52 | 5,97 | 7,49 |
| độ bất định của $t^2$ (s²) | 0,12 | 0,17 | 0,21 | 0,24 | 0,27 |

Nửa khoảng biến thiên lớn nhất là \qty{0.05}{s}, nên mỗi thời gian trung bình có độ bất định $\delta t = \qty{0.05}{s}$. @fig:acc-ramp-graph vẽ các kết quả.

::: figure fig:acc-ramp-graph {fig=s14-03-ramp-graph width=1}
Quãng đường quả bóng lăn được theo thời gian (số đọc mô phỏng, từ một gia tốc thật \qty{0.40}{m/s^2} với các thời gian bấm tay phân tán khoảng \qty{0.05}{s}). (a) Quãng đường theo thời gian trung bình, với các thanh sai số \qty{0.05}{s}: các điểm nằm trên một đường cong. (b) Quãng đường theo bình phương của thời gian trung bình: các điểm nằm trên một đường thẳng. Đường liền là đường xu hướng, có độ dốc \qty{0.200}{m/s^2}. Các đường nét đứt là đường dốc nhất và đường ít dốc nhất đi qua tất cả các thanh sai số.
:::

Ở hình (a) của @fig:acc-ramp-graph, các điểm nằm trên một đường cong ngày càng dốc: quả bóng đi mỗi đoạn \qty{0.30}{m} trong thời gian ngắn hơn đoạn trước, nên nó tăng tốc. Ở hình (b), các điểm nằm trên một đường thẳng đi sát gốc. Đường xu hướng có độ dốc \qty{0.1998}{m/s^2} và cắt trục $\Delta x$ tại \qty{0.004}{m}, bằng không trong phạm vi các thanh sai số. Độ dốc là $a/2$, nên $a = 2 \times \qty{0.1998}{m/s^2} = \qty{0.400}{m/s^2}$.

Đường dốc nhất đi qua tất cả các thanh sai số chạm đầu phải của thanh tại \qty{0.30}{m}, ở \qty{1.610}{s^2}, và chạm đầu trái của thanh tại \qty{1.50}{m}, ở \qty{7.216}{s^2}. Độ dốc của nó là $\qty{1.20}{m} / \qty{5.606}{s^2} = \qty{0.214}{m/s^2}$. Đường ít dốc nhất chạm đầu trái của thanh tại \qty{0.30}{m}, ở \qty{1.366}{s^2}, và chạm đầu phải của thanh tại \qty{1.50}{m}, ở \qty{7.763}{s^2}. Độ dốc của nó là $\qty{1.20}{m} / \qty{6.397}{s^2} = \qty{0.188}{m/s^2}$. Một nửa hiệu của hai độ dốc là \qty{0.013}{m/s^2}, là độ bất định của $a/2$. Độ bất định của $a$ gấp đôi giá trị đó, \qty{0.026}{m/s^2}, nên kết quả là
$$ a = \qty{0.40}{m/s^2} \pm \qty{0.03}{m/s^2}. $$

## Bài thực hành cho thấy điều gì

Đường thẳng của $\Delta x$ theo $t^2$ cho thấy quãng đường tính từ trạng thái đứng yên tăng theo bình phương của thời gian, nên gia tốc của quả bóng không đổi. Khoảng của kết quả, từ \qty{0.37}{m/s^2} tới \qty{0.43}{m/s^2}, chứa giá trị thật của mô phỏng, \qty{0.40}{m/s^2}. Độ bất định khoảng 7 phần trăm, và nó đến từ các thời gian bấm tay. Một video của lần chạy, đọc từng khung hình như ở Chương 2, cho các thời gian chính xác hơn.

Quả bóng lăn, nên nó cũng quay. Một phần tác dụng của độ dốc đi vào chuyển động quay, nên một quả bóng lăn tăng tốc chậm hơn một khối trượt xuống cùng con dốc mà không có ma sát. Bài thực hành này chỉ đo gia tốc của quả bóng lăn; M1 Mechanics, ở Chương 8 của nó, tìm xem hai gia tốc khác nhau thế nào. Một tấm ván dốc hơn cho gia tốc lớn hơn, và Chương 4 đi theo ý này tới phương thẳng đứng, nơi quả bóng rơi tự do.

## Các số lẻ của Galileo

Galileo đã làm thí nghiệm này khoảng bốn trăm năm trước, và ông mô tả nó trong Ngày thứ ba của cuốn *Hai khoa học mới* năm 1638 [@galilei1914]. Rãnh của ông dài khoảng 12 cubit, khoét trong một tấm ván và lót bằng giấy da, và quả bóng của ông bằng đồng thiếc cứng, nhẵn và rất tròn. Ông kê một đầu tấm ván lên cao một hoặc hai cubit. Để đo thời gian, ông cho nước chảy từ một bình lớn qua một ống nhỏ vào một cái cốc trong khi quả bóng lăn, và ông cân lượng nước trên một cái cân chính xác. Ông thấy quả bóng lăn một phần tư rãnh trong đúng một nửa thời gian lăn cả rãnh. Sau một trăm lần lặp lại, ông viết rằng "các quãng đường đã đi tỉ lệ với nhau như bình phương của các thời gian", và điều này đúng với mọi độ dốc mà ông đã thử.

Galileo cũng đưa ra một dạng thứ hai của quy luật. Hãy cho quả bóng xuất phát từ trạng thái đứng yên và chia thời gian thành các phần bằng nhau. Khi đó các quãng đường mà quả bóng lăn được trong phần thứ nhất, thứ hai, thứ ba và thứ tư tỉ lệ như các số lẻ 1, 3, 5 và 7 [@galilei1914]. @fig:acc-galileo-strips cho thấy vì sao, bằng diện tích dưới đồ thị vận tốc - thời gian của @sec:acc-area. Từ trạng thái đứng yên với gia tốc không đổi, đồ thị là một đường thẳng đi qua gốc. Một lưới cắt tam giác dưới nó thành các tam giác nhỏ bằng nhau. Dải của khoảng thời gian bằng nhau thứ nhất chứa 1 tam giác, dải thứ hai chứa 3, dải thứ ba chứa 5 và dải thứ tư chứa 7. Các tổng, 1, 4, 9 và 16, là bình phương của các thời gian.

::: figure fig:acc-galileo-strips {fig=s14-03-galileo-strips width=1}
Các số lẻ của Galileo cho một quả bóng xuất phát từ trạng thái đứng yên với gia tốc không đổi [@galilei1914]. (a) Các vị trí của quả bóng sau 0, 1, 2, 3 và 4 khoảng thời gian bằng nhau. Các quãng đường trong bốn khoảng thời gian là 1, 3, 5 và 7 đơn vị, và các quãng đường tính từ điểm xuất phát là 1, 4, 9 và 16 đơn vị. (b) Đồ thị vận tốc - thời gian của cùng chuyển động đó. Một lưới cắt tam giác dưới đồ thị thành 16 tam giác nhỏ bằng nhau, và các dải của bốn khoảng thời gian bằng nhau chứa 1, 3, 5 và 7 tam giác trong số đó.
:::

::: check chk:acc-ramp-lab
1. Một quả bóng lăn từ trạng thái đứng yên với gia tốc không đổi và đi được \qty{0.40}{m} trong \qty{1.0}{s} đầu tiên. Nó lăn được bao xa trong \qty{2.0}{s} đầu tiên? Bao xa trong riêng giây thứ hai?
2. Vì sao bài thực hành vẽ $\Delta x$ theo $t^2$ mà không theo $t$?
3. Trong một lần chạy thứ hai, độ dốc của $\Delta x$ theo $t^2$ là \qty{0.15}{m/s^2}. Hãy tìm gia tốc.
:::
