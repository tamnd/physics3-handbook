---
title: Chồng chất và giao thoa
source: content/M2-oscillations-and-waves/12-interference/index.md
source_hash: "ea0928c7"
translator: agent:m1ch13
reviewed_by: ""
---

::: figure fig:itf-opening {fig=m2-12-opening width=1}
(a) Hai hòn đá rơi xuống mặt nước yên lặng cùng một lúc, cách nhau hai bước sóng. Các vòng tròn mảnh là các đỉnh của hai hệ gợn sóng tại một thời điểm. Hình được tính toán, không phải ảnh chụp. Hãy nhìn dọc theo các đường cong đứt nét: ở đó một đỉnh sóng của hệ này luôn gặp một hõm sóng của hệ kia, và mặt nước đứng yên. (b) Biên độ của mặt nước dọc theo đường nét đứt màu xám, tính theo biên độ của một hệ gợn sóng. Ở đó hai hệ được coi là bằng nhau.
:::

Thả hai hòn đá xuống một mặt ao yên lặng cùng một lúc. Mỗi hòn đá tạo ra những vòng gợn sóng, và hai hệ vòng sóng chẳng bao lâu thì cắt nhau. Ở chỗ chúng cắt nhau, mặt nước không cho thấy hai hệ vòng riêng rẽ. Nó cho thấy những đường tỏa ra từ khoảng giữa hai hòn đá. Dọc theo một số đường, mặt nước dao động lên xuống mạnh hơn khi chỉ có một hòn đá. Dọc theo các đường nằm xen giữa chúng, mặt nước gần như không dao động. @fig:itf-opening cho thấy các đỉnh sóng tại một thời điểm và các đường nước đứng yên.

Với âm thanh cũng vậy. Khi hai loa phát cùng một âm đều, trong phòng có những chỗ âm to và những chỗ âm nhỏ. Đi ngang qua phòng, bạn nghe âm nhỏ dần rồi to trở lại, dù cả hai loa vẫn phát liên tục. Kĩ sư âm thanh thử sân khấu bằng một âm đơn sẽ nghe thấy điều này, rồi dời loa hoặc đổi âm. Tai nghe chống ồn dùng chính hiệu ứng này một cách có chủ ý: một loa nhỏ trong mỗi chụp tai phát lại tiếng ồn bên ngoài với dấu ngược lại, và hai âm triệt tiêu nhau ở tai.

Mọi hiện tượng trên đều tuân theo một quy tắc: nguyên lí chồng chất. Khi hai sóng gặp nhau trong một môi trường tuân theo một phương trình sóng tuyến tính, độ dịch chuyển tại mỗi điểm bằng tổng của hai độ dịch chuyển. Tổng của hai sóng có thể lớn hơn từng sóng, mà cũng có thể bằng không. Chương này tìm xem mỗi trường hợp xảy ra ở đâu. Câu trả lời phụ thuộc vào một độ dài duy nhất: hiệu khoảng cách từ điểm đang xét tới hai nguồn.

Mục 12.1 cộng sóng của hai nguồn và tìm các chỗ âm to và các chỗ âm nhỏ. Mục 12.2 hỏi khi nào hình ảnh giao thoa đứng yên, và giải thích vì sao hai cây vĩ cầm hay hai ngọn đèn không tạo ra các đường âm nhỏ. Mục 12.3 cộng sóng của nhiều nguồn trên một đường thẳng, cho ra các chùm hẹp của cột loa và của ăng ten radar. Mục 12.4 coi một khe hở trên tường như một dãy nhiều nguồn, và giải thích vì sao âm thanh vòng qua cửa ra vào và vì sao một sóng tỏa rộng ra sau khi đi qua một lỗ hẹp. Trong bài thực hành, một điện thoại cho hai loa phát cùng một âm. Bạn tìm các chỗ âm nhỏ trước hai loa, và vị trí của chúng cho tốc độ âm.

## Mục tiêu

Sau chương này, bạn có thể:

- tìm các chỗ âm to và các chỗ âm nhỏ của hai nguồn từ hiệu đường đi: hai loa cách nhau \qty{1.00}{m} cùng phát \qty{680}{Hz} đồng pha có các hướng âm nhỏ ở \qty{14.6}{°} và \qty{49.2}{°} về mỗi phía của đường trung trực nối hai loa;
- tính cường độ của hai nguồn bằng nhau và đồng pha, $4I_1\cos^2(\pi\Delta/\lambda)$, và chỉ ra rằng giá trị trung bình của nó qua nhiều chỗ âm to và nhỏ là $2I_1$, nên không có năng lượng nào bị mất;
- nhận biết khi nào hai nguồn cho một hình ảnh giao thoa đứng yên: hai cây vĩ cầm lệch nhau \qty{1}{Hz} cho một hình ảnh trôi ngang qua phòng mỗi giây một lần, và tai nghe thấy tổng cường độ của chúng;
- tính hình ảnh giao thoa của $N$ nguồn trên một đường thẳng và độ rộng chùm của nó: tám loa cách nhau \qty{0.20}{m} ở \qty{1.00}{kHz} có cực tiểu đầu tiên ở \qty{12.4}{°}, và một độ trễ \qty{292}{\mu s} từ loa này sang loa kế tiếp làm chùm quay tới \qty{30}{°};
- giải thích vì sao sóng tỏa rộng sau một khe bằng cách dựng hình của Huygens, với cực tiểu đầu tiên ở $\sin\theta = \lambda/a$: một cửa ra vào rộng \qty{0.90}{m} đưa âm \qty{200}{Hz} vào khắp căn phòng phía sau, nhưng đưa âm \qty{5.0}{kHz} thành một chùm có cực tiểu đầu tiên ở \qty{4.4}{°};
- vẽ bản đồ các chỗ âm nhỏ giữa hai điện thoại phát cùng một âm, và so sánh chúng với quy tắc hiệu đường đi.

## Bạn đã sẵn sàng chưa?

1. Một âm \qty{1.00}{kHz} truyền trong không khí với tốc độ \qty{343}{m/s}. Tìm bước sóng của nó. Chương 7 trình bày sóng chạy.
2. Viết $\cos\omega t + \cos(\omega t - \pi/2)$ thành một hàm cos duy nhất $A\cos(\omega t - \varphi)$. @eq:sho-sum cộng hai dao động cùng tần số bằng biên độ phức.
3. Một loa nhỏ cho cường độ \qty{0.010}{W/m^2} ở \qty{2.0}{m}. Tìm cường độ ở \qty{4.0}{m} bằng định luật nghịch đảo bình phương @eq:wsp-inverse-square.
4. Cho $z = i$. Tìm $1 + z + z^2 + z^3$. Vẽ bốn số này thành các mũi tên nối đuôi nhau trong mặt phẳng phức. Đọc math3:S23 về tổng các lũy thừa của một số phức.

Các đáp số là \qty{0.343}{m}; $\sqrt{2}\cos(\omega t - \pi/4)$; \qty{0.0025}{W/m^2}; 0, vì bốn mũi tên khép lại thành một hình vuông.

## Dự đoán

::: figure fig:itf-predict-loudness {fig=m2-12-predict-loudness width=1}
(a) Một loa phát một âm đều đặn, và một máy đo âm ở $P$ chỉ cường độ $I_1$. (b) Một loa thứ hai giống hệt phát cùng âm đó, đồng pha với loa thứ nhất. Bây giờ các máy đo ở $P$ và $Q$ chỉ bao nhiêu?
:::

Hãy nhìn @fig:itf-predict-loudness. Một loa phát một âm đều đặn \qty{1.00}{kHz}. Một máy đo âm ở $P$, cách loa \qty{3.00}{m} về phía trước, chỉ cường độ $I_1$. Bây giờ một loa thứ hai giống hệt phát cùng âm đó, đồng pha với loa thứ nhất, và hai loa cách nhau \qty{0.50}{m}. $P$ cách điểm chính giữa hai loa \qty{3.00}{m} về phía trước. Một máy đo thứ hai $Q$ lệch sang một bên của $P$ một đoạn \qty{1.10}{m}. Máy đo ở $P$ chỉ bao nhiêu: $I_1$, $2I_1$, $4I_1$ hay một giá trị khác? Máy đo ở $Q$ chỉ nhiều hơn $I_1$ hay ít hơn? Hãy viết câu trả lời và một lí do trước khi đọc tiếp. Mục 12.1 sẽ cho câu trả lời.
