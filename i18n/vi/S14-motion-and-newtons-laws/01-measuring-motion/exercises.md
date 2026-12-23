---
title: Bài tập
source: content/S14-motion-and-newtons-laws/01-measuring-motion/exercises.md
source_hash: "2fcf6aed"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị và với số chữ số có nghĩa mà dữ liệu cho phép. Với một loạt số đọc lặp lại, hãy dùng giá trị trung bình và một nửa khoảng biến thiên, như trong @sec:msr-how-sure. Bài tập mức 1 dùng một ý của chương, còn bài tập mức 2 nối hai ý trở lên. Bài tập mức 3 yêu cầu bạn lập kế hoạch hoặc đánh giá.

## Đơn vị và lũy thừa của 10

::: exercise exr:msr-convert (Đổi đơn vị) {level=1 kind=computation}
(a) Một ô tô chạy trên đường cao tốc với tốc độ \qty{120}{km/h}. Tìm tốc độ của nó theo m/s. (b) Một người đi xe đạp với tốc độ \qty{3.0}{m/s}. Tìm tốc độ của cô ấy theo km/h. (c) Một bộ phim dài \qty{1.5}{h}. Đó là bao nhiêu giây? Hãy viết đáp số bằng kí hiệu khoa học.
:::

::: exercise exr:msr-notation (Kí hiệu khoa học và tiền tố) {level=1 kind=computation}
Viết mỗi độ dài hoặc khoảng thời gian bằng kí hiệu khoa học, rồi viết với một tiền tố sao cho số nằm giữa 1 và 1000: (a) \qty{0.0045}{m}; (b) \qty{3800000}{m}; (c) \qty{0.00000052}{s}.
:::

::: exercise exr:msr-log-scale (Thời gian trên thang lôga) {level=1 kind=estimation}
@fig:msr-exr-log-scale cho thấy một trục thời gian theo thang lôga với năm dấu, từ P đến T. Hãy cho bậc độ lớn của mỗi khoảng thời gian dưới đây và gọi tên dấu gần nó nhất. (a) một nhịp tim, khoảng \qty{0.8}{s}; (b) một lần chạy 400 m của một học sinh, khoảng \qty{70}{s}; (c) một giấc ngủ đêm dài 8 giờ.
:::

::: figure fig:msr-exr-log-scale {fig=s14-01-exr-log-scale width=0.9}
Một trục thời gian theo thang lôga, với năm dấu P, Q, R, S và T tại các lũy thừa của 10 (@exr:msr-log-scale).
:::

::: exercise exr:msr-breaths (Số hơi thở trong một năm) {level=2 kind=estimation}
Khi nghỉ, một người thở khoảng 15 lần mỗi phút. Hãy ước lượng số hơi thở trong một năm, và cho bậc độ lớn của nó. Số liệu đầu vào nào kém chắc chắn nhất, và nó có thể làm thay đổi bậc độ lớn không?
:::

::: exercise exr:msr-gps (Một đồng hồ bị chậm) {level=2 kind=computation}
Một máy thu GPS tìm khoảng cách tới một vệ tinh từ thời gian mà tín hiệu đi hết, với tốc độ ánh sáng $c = \const{c}$. (a) Tín hiệu đi được bao xa trong \qty{1}{ns}? (b) Một sai lệch đồng hồ \qty{10}{ns} gây ra một sai lệch về khoảng cách. Sai lệch đó lớn bao nhiêu? (c) Vì sao các đồng hồ của GPS phải là đồng hồ nguyên tử, mà không phải đồng hồ thạch anh chậm khoảng \qty{0.5}{s} mỗi ngày?
:::

## Đọc số và lặp lại

::: exercise exr:msr-ruler (Một chiếc chìa khóa trên thước) {level=1 kind=computation}
@fig:msr-exr-ruler cho thấy một chiếc chìa khóa trên một cái thước có vạch chia mỗi milimét. Một đầu của chìa khóa ở vạch 2 cm. (a) Đọc vị trí của đầu kia, tới một nửa độ chia. (b) Tìm độ dài của chìa khóa cùng độ bất định của nó. Mỗi đầu có độ bất định của một lần đọc.
:::

::: figure fig:msr-exr-ruler {fig=s14-01-exr-ruler width=0.9}
Một chiếc chìa khóa trên một cái thước có vạch chia mỗi milimét và số ở mỗi xentimét (@exr:msr-ruler). Đầu bên trái của chìa khóa nằm trên vạch 2 cm.
:::

::: exercise exr:msr-speedometer (Đọc đồng hồ tốc độ) {level=1 kind=computation}
@fig:msr-exr-speedometer cho thấy đồng hồ tốc độ của một ô tô, với một vạch mỗi \qty{10}{km/h}. (a) Đọc tốc độ cùng độ bất định của nó. (b) Cho tốc độ theo m/s, cùng độ bất định của nó.
:::

::: figure fig:msr-exr-speedometer {fig=s14-01-exr-speedometer width=0.6}
Mặt đồng hồ tốc độ, với một vạch mỗi 10 km/h và kim ở giữa hai vạch (@exr:msr-speedometer).
:::

::: exercise exr:msr-sig-count (Bao nhiêu chữ số?) {level=1 kind=computation}
Mỗi giá trị sau có bao nhiêu chữ số có nghĩa? (a) \qty{0.0300}{m}; (b) \qty{1200.5}{s}; (c) \qty{4.0e-3}{kg}; (d) \qty{7}{m}.
:::

::: exercise exr:msr-pendulum (Mười dao động của con lắc) {level=2 kind=data}
Một học sinh đo thời gian 10 dao động của một con lắc bằng đồng hồ bấm giờ của điện thoại, sáu lần. Các số đọc là \qty{15.2}{s}, \qty{15.6}{s}, \qty{15.3}{s}, \qty{15.5}{s}, \qty{15.4}{s} và \qty{15.0}{s}. (a) Tìm giá trị trung bình, khoảng biến thiên và độ bất định, rồi viết kết quả cho 10 dao động. (b) Tìm thời gian của một dao động, cùng độ bất định của nó. (c) Vì sao đo thời gian 10 dao động thì tốt hơn đo một dao động?
:::

::: exercise exr:msr-two-classes (Hai lớp đo thời gian một sự kiện) {level=2 kind=data}
Mỗi lớp trong hai lớp đo thời gian cùng một lần rơi của một quả bóng mười lần bằng tay. @fig:msr-exr-two-classes cho thấy các thời gian dưới dạng hai biểu đồ chấm. Lớp A có các thời gian 2,41; 2,43; 2,44; 2,45; 2,45; 2,46; 2,46; 2,47; 2,48 và 2,51 s. Lớp B có 2,14; 2,20; 2,24; 2,28; 2,30; 2,32; 2,35; 2,38; 2,41 và 2,45 s. Đồng hồ bấm giờ âm thanh cho \qty{2.31}{s}. (a) Viết kết quả của mỗi lớp cùng độ bất định của nó. (b) Lớp nào chụm hơn? (c) Lớp nào chính xác hơn? (d) Hãy nêu một nguyên nhân có thể của kết quả lớp A.
:::

::: figure fig:msr-exr-two-classes {fig=s14-01-exr-two-classes width=0.9}
Biểu đồ chấm của các thời gian bấm tay cho cùng một lần rơi của hai lớp, A và B, mỗi lớp mười lần (số đọc giả định). Đường nét đứt là thời gian từ đồng hồ bấm giờ âm thanh (@exr:msr-two-classes).
:::

::: exercise exr:msr-paper (Độ dày của một tờ giấy) {level=3 kind=context}
Bạn có một cái thước có vạch chia mỗi milimét và một cuốn sách 400 trang, tức là 200 tờ giấy. (a) Giải thích vì sao bạn không thể đo độ dày của một tờ bằng cái thước. (b) Hãy lập kế hoạch cho một phép đo cho độ dày đó với hai chữ số có nghĩa, và nói bạn đo gì và bạn tìm kết quả thế nào. (c) Các trang của cuốn sách, không tính bìa, tạo thành một chồng dày \qty{19}{mm}. Tìm độ dày của một tờ cùng độ bất định của nó.
:::

## Tính toán và đồ thị

::: exercise exr:msr-cyclist (Một người đi xe đạp trên đường đua) {level=2 kind=computation}
Một người đi xe đạp đi được \qty{1.50}{km} trong 3 min 12 s. Tìm tốc độ trung bình của cô ấy theo m/s và theo km/h, mỗi giá trị với đúng số chữ số có nghĩa.
:::

::: exercise exr:msr-add (Cộng các độ dài) {level=2 kind=computation}
Một học sinh đi \qty{12.5}{m} dọc hành lang, đo bằng thước dây, rồi \qty{0.37}{m} qua một cửa ra vào, đo bằng thước kẻ. Sau đó em đi \qty{104}{m} qua một sân, đo bằng cách đếm bước. Tìm tổng độ dài với đúng số chữ số. Độ dài nào trong ba độ dài giới hạn kết quả?
:::

::: exercise exr:msr-walk (Một lần đi bộ trên đồ thị) {level=2 kind=data}
@fig:msr-exr-walk cho thấy vị trí của một người đi bộ mỗi \qty{2}{s}, với thanh sai số \qty{0.3}{m}. Các vị trí là 0,1; 2,9; 6,2; 8,8 và 12,1 m tại 0, 2, 4, 6 và 8 s. (a) Kẻ bằng mắt một đường thẳng qua các điểm. (b) Tìm độ dốc của nó, từ hai điểm cách xa nhau trên đường thẳng. (c) Độ dốc cho bạn biết gì về người đi bộ?
:::

::: figure fig:msr-exr-walk {fig=s14-01-exr-walk width=0.9}
Vị trí của một người đi bộ theo thời gian, mỗi 2 s, với thanh sai số 0,3 m (số đọc giả định cho @exr:msr-walk).
:::

::: exercise exr:msr-bolt-reaction (Bolt rời bàn đạp) {level=2 kind=data}
Dùng dữ liệu của trận chung kết ở Berlin [@graubner2011]. Thời gian phản xạ của tám vận động viên là \qty{0.146}{s}, \qty{0.144}{s}, \qty{0.134}{s}, \qty{0.129}{s}, \qty{0.119}{s}, \qty{0.123}{s}, \qty{0.165}{s} và \qty{0.149}{s}. (a) Tìm giá trị trung bình và khoảng biến thiên của chúng. (b) Thời gian chính thức của Bolt là \qty{9.58}{s} tính từ tiếng súng, và thời gian phản xạ của anh ấy là \qty{0.146}{s}. Anh ấy đã chạy trong bao lâu, từ cú đạp vào bàn đạp đến vạch đích? (c) Tìm tốc độ trung bình của anh ấy trong khoảng thời gian này, và so sánh nó với tốc độ trung bình tính từ tiếng súng.
:::

::: exercise exr:msr-outlier (Nên tin điểm nào?) {level=3 kind=data}
@fig:msr-exr-outlier cho thấy năm vị trí của một ô tô đồ chơi, đo mỗi giây với thanh sai số \qty{0.1}{m}. Các vị trí là 0,8; 1,6; 2,4; 3,9 và 4,0 m tại 1, 2, 3, 4 và 5 s. (a) Điểm nào lệch khỏi đường thẳng qua các điểm còn lại, và lệch bao nhiêu? (b) Tìm độ dốc của đường thẳng qua bốn điểm còn lại. (c) Một bạn cùng lớp nói: "Bỏ điểm đó đi, nó làm hỏng đồ thị." Bạn nên làm gì trước tiên, và khi nào bạn được bỏ nó đi?
:::

::: figure fig:msr-exr-outlier {fig=s14-01-exr-outlier width=0.9}
Vị trí của một ô tô đồ chơi mỗi giây, với thanh sai số 0,1 m (số đọc giả định cho @exr:msr-outlier). Một điểm nằm xa đường thẳng qua các điểm còn lại.
:::

::: exercise exr:msr-short-long (Một sự kiện ngắn và một sự kiện dài) {level=3 kind=context}
Trong bài thực hành ở @sec:msr-stopwatch-lab, độ bất định của một thời gian bấm tay là khoảng \qty{0.09}{s}. Giả sử nó như nhau với mọi sự kiện. (a) Tìm độ bất định theo phần trăm của thời gian, cho một lần rơi \qty{0.40}{s} và cho một lần chạy \qty{40}{s}. (b) Một học sinh muốn đo thời gian một dao động của một con lắc, khoảng \qty{1.5}{s}, với sai lệch không quá 1 phần trăm. Hãy lập kế hoạch để cô ấy làm việc đó bằng đồng hồ bấm giờ của điện thoại, bấm tay. (c) Vì sao đồng hồ bấm giờ âm thanh không giúp được với một con lắc?
:::

::: exercise exr:msr-split-speed (Một tốc độ chắc chắn đến đâu?) {level=3 kind=data}
Bolt qua mốc 60 m lúc \qty{6.29}{s} và mốc 70 m lúc \qty{7.10}{s}, mỗi thời gian có độ bất định \qty{0.02}{s}. Các vạch trên đường chạy được đặt với sai lệch khoảng \qty{0.01}{m}. (a) Tìm tốc độ trung bình của anh ấy giữa 60 m và 70 m. (b) Số liệu đầu vào nào giới hạn độ chụm của tốc độ này, quãng đường hay các thời gian? Hãy so sánh độ bất định của chúng theo phần trăm. (c) Tìm tốc độ lớn nhất và nhỏ nhất mà dữ liệu cho phép, rồi viết tốc độ cùng độ bất định của nó.
:::
