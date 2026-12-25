---
title: Bài tập
source: content/R1-special-relativity/02-the-two-postulates/exercises.md
source_hash: "2113c127"
translator: agent
reviewed_by: ""
---

## Các tiên đề

::: exercise exr:pst-predict-check {level=1 kind=computation}
Xem lại câu trả lời bạn đã viết cho dự đoán về @fig:pst-opening. (a) Bạn có nói rằng với người trên sân ga, ánh sáng tới cửa sau trước không? (b) Bạn có nghĩ rằng hành khách sẽ đồng ý không? (c) Câu trả lời của bạn có dùng quy tắc $u' = u - v$ cho ánh sáng không? Hãy tìm các tốc độ mà quy tắc ấy cho trên sân ga với ánh sáng đi về phía trước và về phía sau, khi $v = 0{,}6c$. Nó vi phạm tiên đề nào?
:::

::: exercise exr:pst-binary {level=2 kind=estimation}
Năm 1913 de Sitter dùng sao đôi để phản bác ý tưởng tốc độ ánh sáng phụ thuộc vào nguồn. Một ngôi sao trong hệ sao đôi chuyển động với tốc độ \qty{30}{km/s} về phía chúng ta ở một phần quỹ đạo và ra xa chúng ta ở phần khác. Hệ sao ở cách 1000 năm ánh sáng. (a) Giả sử ánh sáng đi với tốc độ $c + v$ khi ngôi sao tiến lại và $c - v$ khi nó lùi ra. Tìm hiệu thời gian mà hai luồng sáng đi tới chúng ta, tính bằng ngày. Dùng $2Dv/c^2$ cho khoảng cách $D$. (b) Nhiều ngôi sao như thế có quỹ đạo dài vài ngày. Chúng ta sẽ thấy gì? (c) Các quỹ đạo trông như quỹ đạo bình thường. Hiệu thời gian nhỏ hơn một phần mười ngày đặt giới hạn nào cho $k$ trong tốc độ $c + kv$?
:::

::: exercise exr:pst-rod-current {level=2 kind=computation}
Thanh của @ex:pst-rod trượt trên hai thanh ray nối với nhau qua một điện trở \qty{0.40}{\ohm}, và phần còn lại của mạch không có điện trở. (a) Tìm cường độ dòng điện, và công suất mà điện trở biến thành nhiệt. (b) Dòng điện trong thanh chịu một lực từ $I\ell B$ ngược chiều chuyển động. Tìm lực đẩy giữ cho thanh chuyển động đều, và công suất của lực đẩy ấy. (c) Một hành khách trên thanh dùng điện trường $E = vB$ thay cho lực từ. Tìm suất điện động và cường độ dòng điện mà chị tính được. Hai hệ quy chiếu có khớp nhau không?
:::

## Đồng hồ và hệ quy chiếu

::: exercise exr:pst-gps-clock {level=1 kind=computation}
Máy thu định vị vệ tinh tìm khoảng cách tới một vệ tinh bằng cách nhân thời gian tín hiệu đi với $c$. (a) Sai số \qty{1}{ns} về thời gian cho sai số khoảng cách bao nhiêu? (b) Máy thu có đồng hồ thạch anh có thể lệch \qty{1}{ms}. Độ lệch ấy cho sai số bao nhiêu? (c) Vì sao máy thu cần vệ tinh thứ tư để tìm ba tọa độ?
:::

::: exercise exr:pst-moon {level=1 kind=computation}
Một xung laser gửi tới tấm gương trên Mặt Trăng trở về sau \qty{2.56}{s}. (a) Tấm gương ở cách bao xa? (b) Một nhà du hành trên Mặt Trăng bật đèn lóe sáng, và một kính thiên văn trên Trái Đất thấy chớp sáng lúc 22:00:00.00. Trong hệ quy chiếu của Trái Đất, chớp sáng xảy ra lúc mấy giờ? (c) Một người trên Mặt Trăng, với đồng hồ chỉnh theo quy tắc Einstein, có đồng ý không?
:::

## Chỉnh đồng hồ

::: exercise exr:pst-three-clocks {level=2 kind=computation}
Ba đồng hồ A, B và C đứng trên một đường thẳng, B cách A \qty{300}{m} và C cách A \qty{600}{m}, cùng về một phía. Ánh sáng đi mỗi \qty{300}{m} mất \qty{1.0}{\micro s}. (a) A gửi chớp sáng lúc $t_1 = 0$. B phản xạ nó lúc $t_2 = \qty{3.5}{\micro s}$ theo mặt đồng hồ của B, và chớp sáng trở về lúc $t_4 = \qty{2.0}{\micro s}$. Tìm độ lệch của B. (b) Sau đó A gửi chớp sáng lúc $t_1 = \qty{10.0}{\micro s}$, C phản xạ nó lúc $t_2 = \qty{9.0}{\micro s}$, và chớp sáng trở về lúc $t_4 = \qty{14.0}{\micro s}$. Tìm độ lệch của C. (c) Bây giờ B gửi chớp sáng tới C lúc \qty{20.0}{\micro s} theo mặt đồng hồ của B. Hãy dự đoán số đọc của C và của B, và tìm độ lệch của C so với B theo quy tắc Einstein. (d) Chứng tỏ rằng độ lệch ấy là hiệu của các độ lệch ở (a) và (b).
:::

::: exercise exr:pst-ntp-path {level=1 kind=computation}
Một máy tính và một máy chủ thời gian trao đổi gói tin như trong @ex:pst-ntp. Các số đọc là $t_1 = \qty{0}{ms}$, $t_2 = \qty{40.0}{ms}$, $t_3 = \qty{40.5}{ms}$ và $t_4 = \qty{30.5}{ms}$. (a) Tìm độ lệch và thời gian trễ trên một chiều theo @eq:pst-ntp. (b) Thực ra gói tin đi mất \qty{20.0}{ms} và về mất \qty{10.0}{ms}. Tìm độ lệch thật, và sai số của quy tắc. (c) Chứng tỏ rằng sai số bằng nửa hiệu thời gian của hai chuyến đi.
:::

::: exercise exr:pst-one-way {level=3 kind=derivation}
Thay quy tắc Einstein bằng $t_2 = t_1 + \varepsilon (t_4 - t_1)$, với $\varepsilon$ là một số nằm giữa 0 và 1; quy tắc Einstein ứng với $\varepsilon = 1/2$. (a) Chứng tỏ rằng với các đồng hồ chỉnh theo cách này, ánh sáng đi từ A tới B với tốc độ $c/(2\varepsilon)$ và từ B về A với tốc độ $c/(2(1 - \varepsilon))$. (b) Chứng tỏ rằng chuyến đi và về của ánh sáng từ A tới B, đo trên đồng hồ A, vẫn mất $2L/c$ với khoảng cách $L$. (c) Vì sao không thí nghiệm nào với một đồng hồ tìm được $\varepsilon$?
:::

## Tính tương đối của sự đồng thời

::: exercise exr:pst-fast-coach {level=1 kind=computation}
Một toa tàu dài \qty{30}{m} đo trên sân ga chuyển động với tốc độ $0{,}8c$, và ngọn đèn ở giữa toa lóe sáng. (a) Theo các đồng hồ của sân ga, ánh sáng tới mỗi cửa lúc nào? (b) Ánh sáng tới cửa nào trước, và trước bao lâu? (c) Kiểm tra câu trả lời bằng $Lv/(c^2 - v^2)$.
:::

::: exercise exr:pst-plane-lightning {level=1 kind=computation}
Hai tia sét đánh xuống mặt đất cách nhau \qty{10}{km}, cùng một lúc theo các đồng hồ dưới mặt đất. Một máy bay bay với tốc độ \qty{250}{m/s} dọc theo đường từ tia sét thứ nhất tới tia sét thứ hai. (a) Trong hệ quy chiếu của máy bay, tia sét nào xảy ra trước? (b) Trước bao nhiêu pico giây, tới bậc nhất theo $v/c$? (c) Phi hành đoàn có phát hiện được điều đó bằng các đồng hồ khớp nhau tới \qty{1}{ns} không?
:::

::: exercise exr:pst-equator {level=2 kind=estimation}
Các đồng hồ đứng ở nhiều điểm quanh xích đạo. Mỗi đồng hồ được chỉnh theo đồng hồ bên cạnh ở phía tây theo quy tắc Einstein, trong hệ quy chiếu quay cùng Trái Đất. Coi hệ ấy như một hệ quy chiếu quán tính chuyển động với tốc độ của mặt đất, như thể xích đạo là một đường thẳng. (a) Xích đạo dài \qty{40074}{km} và quay hết một vòng trong \qty{86164}{s}. Tìm tốc độ của mặt đất. (b) Dùng @eq:pst-lag để tìm độ trễ tích lại trên cả xích đạo, trong hệ quy chiếu gắn với trục Trái Đất. (c) Sau một vòng trọn vẹn, đồng hồ cuối cùng được chỉnh theo đồng hồ đầu tiên. Hai đồng hồ ấy lệch nhau bao nhiêu? Đây là hiệu ứng Sagnac, mà đồng hồ của các hệ định vị vệ tinh phải hiệu chỉnh.
:::

## Đồng hồ ánh sáng

::: exercise exr:pst-clock-08 {level=1 kind=computation}
Đồng hồ ánh sáng của @ex:pst-light-clock, với hai gương cách nhau \qty{0.15}{m}, đi trong toa tàu chạy với tốc độ $0{,}8c$. (a) Tìm $\gamma$ và nhịp của đồng hồ trên sân ga. (b) Trong một nhịp đồng hồ đi được bao xa, và mỗi cạnh xiên của đường đi của ánh sáng dài bao nhiêu? (c) Kiểm tra rằng ánh sáng đi hết mỗi cạnh xiên với tốc độ $c$.
:::

::: exercise exr:pst-gamma-speeds {level=1 kind=computation}
Ở tốc độ bằng bao nhiêu phần của $c$ thì hệ số Lorentz bằng (a) $1{,}01$, (b) 2, (c) 10? (d) Tốc độ nào trong ba tốc độ ấy làm các đồng hồ của một vật chạy chậm đi một phần trăm?
:::

::: exercise exr:pst-airliner {level=2 kind=estimation}
Máy bay chở khách bay với tốc độ \qty{250}{m/s} trong \qty{10}{h}. Bỏ qua sự quay của Trái Đất và ảnh hưởng của độ cao. (a) Dùng @eq:pst-gamma-small để tìm đồng hồ trên máy bay chỉ ít hơn đồng hồ dưới mặt đất bao nhiêu. (b) Các bo mạch của @sec:pst-two-clocks-lab, đếm theo bước \qty{8}{ns}, có thấy được hiệu ấy không? (c) Đồng hồ xêsi giữ giờ chính xác tới khoảng một phần $10^{13}$ trong một ngày. Nó có thấy được không?
:::

::: exercise exr:pst-clock-along {level=3 kind=derivation}
Xoay đồng hồ ánh sáng của @sec:pst-light-clock để ánh sáng của nó chạy dọc theo chuyển động của toa tàu. Trước hết giả sử chiều dài $L$ của nó trên sân ga bằng trong toa tàu. (a) Chứng tỏ rằng theo các đồng hồ của sân ga, mỗi lượt đi và về của ánh sáng mất $\gamma^2 T_0$. (b) Đồng hồ ánh sáng dựng đứng bên cạnh mất $\gamma T_0$. Vì sao trên sân ga hai đồng hồ phải chạy cùng nhịp? (c) Trên sân ga, đồng hồ đặt dọc theo chuyển động phải có chiều dài bao nhiêu để cả hai cùng mất $\gamma T_0$?
:::

## Bài thực hành

::: exercise exr:pst-lab-drift {level=2 kind=computation}
Trong bài thực hành của @sec:pst-two-clocks-lab, mỗi lần đếm là \qty{8}{ns}. Hai cuộc trao đổi cách nhau \qty{0.50}{s} theo đồng hồ của A cho các độ lệch $5\,351\,258{,}5$ và $5\,352\,033{,}5$ lần đếm. (a) Tìm hiệu tần số của hai tinh thể, tính theo phần triệu. (b) Dự đoán độ lệch tại một lần bấm nút \qty{0.80}{s} sau cuộc trao đổi thứ nhất. (c) Hai số đếm tại lần bấm ấy chênh nhau $5\,352\,499$. Quy tắc có đúng không?
:::

::: exercise exr:pst-lab-cables {level=2 kind=computation}
Bo A gửi qua \qty{30}{m} cáp mạng, trong đó tín hiệu đi với tốc độ $0{,}70c$. Bo B trả lời qua \qty{50}{m} cáp đồng trục, trong đó tín hiệu đi với tốc độ $0{,}66c$. (a) Tìm hai thời gian trễ. (b) Tìm thời gian trễ trên một chiều mà @eq:pst-ntp cho. (c) Độ lệch mà quy tắc tìm được sai bao nhiêu, tính theo nanô giây và theo lần đếm \qty{8}{ns}? Nó lớn quá hay nhỏ quá?
:::
