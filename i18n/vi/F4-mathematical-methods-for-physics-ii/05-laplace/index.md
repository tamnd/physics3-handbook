---
title: Biến đổi Laplace
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/index.md
source_hash: "56528475"
translator: agent
reviewed_by: ""
---

Đóng khóa để đặt \qty{5.0}{V} lên điện trở, cuộn cảm và tụ điện mắc nối tiếp (@fig:lpl-opening). Điện áp trên tụ không leo thẳng lên \qty{5.0}{V}. Sau chừng một mili giây nó vượt lên \qty{6.75}{V}, rồi vọt xuống dưới và dao động ở \qty{477}{Hz} cho tới khi ổn định. Làm sao một công thức cho được tất cả, lúc đầu, tiếng ngân và lúc cuối? Chương này tìm công thức ấy bằng đại số thay cho giải tích, và đọc nó từ hai điểm trên một mặt phẳng.

::: figure fig:lpl-opening {fig=f4-05-opening width=1}
(a) Nguồn \qty{5.0}{V}, khóa đóng tại $t = 0$, cùng $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$ mắc nối tiếp. (b) Điện áp $v_C$ trên tụ, đứng yên trước khi khóa đóng. Nó đạt đỉnh \qty{6.75}{V} lúc \qty{1.05}{ms} và dao động quanh \qty{5}{V} (nét đứt). (c) Hai cực của biến đổi, tại $-1000 \pm 3000i$ trên giây. Khoảng cách sang trái trục đứng là tốc độ tắt dần, còn độ cao là tần số góc của dao động.
:::

Vì sao phải quan tâm đến một mạch điện? Phương trình mạch có đạo hàm bậc hai, đạo hàm bậc nhất và ẩn, đều với hệ số hằng. Cùng phương trình ấy mô tả vật nặng trên lò xo có lực cản, chiếc xe trên các lò xo và kim của đồng hồ đo. Phương trình có đạo hàm bậc nhất mà không có bậc hai mô tả nhiệt kế nhúng vào nước nóng và tụ điện nạp qua điện trở. Trong mỗi trường hợp, F3 giải phương trình bằng cách đoán $e^{st}$, rồi khớp các hằng số với giá trị ban đầu. Biến đổi Laplace (math3:N4) làm cả hai bước cùng lúc. Nó biến phương trình, kể cả các giá trị ban đầu, thành đại số của một phân thức theo biến mới $s$.

Phân thức ấy nói nhiều hơn bản thân công thức. Mẫu số triệt tiêu tại vài điểm của mặt phẳng phức $s$, gọi là các cực. Mỗi cực là một thành phần của chuyển động. Điểm trên trục thực là sự tắt dần, còn cặp điểm phía trên và phía dưới trục là dao động. Cực ở nửa trái mặt phẳng thì tắt đi, cực ở nửa phải thì lớn dần. Vì thế hai dấu chéo trong @fig:lpl-opening chứa tốc độ tắt dần và tần số dao động. Kĩ sư thiết kế mạch điện hay vòng điều khiển bằng cách dời các cực.

Trước hết, chương định nghĩa phép biến đổi như diện tích dưới tín hiệu có trọng số $e^{-st}$, và lập bảng các biến đổi (@sec:lpl-transform). Đạo hàm trở thành phép nhân với $s$, kèm giá trị ban đầu như số hạng thêm, nên phương trình vi phân trở thành đại số (@sec:lpl-derivatives). Phân thức đơn giản đưa đáp số trở về thời gian, từng cực một (@sec:lpl-partial-fractions). Tỉ số giữa đầu ra và đầu vào của hệ đứng yên là hàm truyền. Các cực của hàm truyền quyết định hệ có ổn định hay không (@sec:lpl-transfer). Nửa sau của chương xét độ trễ, xung và mạch điện trong mặt phẳng $s$. Chương kết thúc bằng dao động của mạch thật, đo bằng Arduino.

Math 3.0 cho các chứng minh. Phép biến đổi và cách dùng nó cho phương trình tuyến tính có trong math3:N4, còn mối liên hệ với biến đổi Fourier có trong math3:N8. Ở đây mỗi quy tắc đi kèm mạch điện hay đường cong tuân theo nó, còn mỗi phương pháp kết thúc bằng con số bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- tính biến đổi Laplace của các hàm thường gặp trong vật lí, nói mỗi biến đổi tồn tại ở đâu, và dùng bảng;
- biến phương trình vi phân tuyến tính hệ số hằng cùng các giá trị ban đầu thành đại số, rồi lấy nghịch đảo đáp số bằng phân thức đơn giản;
- đọc hàm truyền của hệ: các cực là các mode, tính ổn định, đáp ứng xung và đáp ứng bậc thang;
- dùng quy tắc dịch và quy tắc tích chập cho đầu vào trễ và đầu vào dạng xung;
- viết mạch điện trong mặt phẳng $s$ và tìm đáp ứng bậc thang cho ba kiểu tắt dần;
- đo đáp ứng bậc thang của mạch RLC bằng Arduino và so với phép biến đổi.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ đã gặp. Phương trình của mạch RC lấy từ F3, Chương 12, còn nghiệm của phương trình bậc hai từ F3, Chương 13. Tích phân từng phần lấy từ F3, Chương 3. Thặng dư lấy từ Chương 2, còn biến đổi của sự tắt dần từ Chương 3. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:lpl-ready
1. Tụ \qty{1.0}{\mu F} nạp qua \qty{10}{k\Omega} từ \qty{0}{V} về phía \qty{5.0}{V}. Hằng số thời gian bằng bao nhiêu, và điện áp sau một hằng số thời gian là bao nhiêu? (F3, Chương 12, Phương trình tuyến tính)
2. Tìm nghiệm của phương trình đặc trưng của $\ddot{x} + 2\dot{x} + 10x = 0$. Chúng mô tả chuyển động gì? (F3, Chương 13, Hệ số hằng)
3. Tính $\int_0^\infty t\,e^{-2t}\,\mathrm{d}t$ bằng tích phân từng phần. (F3, Chương 3, Phép đổi biến và tích phân từng phần)
4. Thặng dư của $1/\bigl((z + 1)(z + 3)\bigr)$ tại $z = -1$ bằng bao nhiêu? (Chương 2, Cực điểm và thặng dư)
5. Biến đổi Fourier của $f(t) = e^{-\gamma t}$ với $t > 0$ và $f(t) = 0$ với $t < 0$ là gì? (Chương 3, Xung và vạch)
:::

## Dự đoán

::: figure fig:lpl-predict {fig=f4-05-predict width=1}
(a) Ba cặp cực, tính theo đơn vị $\mathrm{ms^{-1}}$, cùng cách gốc tọa độ $\sqrt{10}$. A nằm tại $-1 \pm 3i$, B tại $-3 \pm i$ và C tại $-0{,}25 \pm 3{,}15i$. (b) Đáp ứng bậc thang của ba hệ, mỗi đáp ứng đều ổn định ở $1$, vẽ theo thứ tự xáo trộn thành các đường 1, 2 và 3.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho câu hỏi về @fig:lpl-predict. Cặp cực nào cho đường nào? Đặc điểm nào của cặp cực quyết định đường cong vượt quá bao xa, và đặc điểm nào quyết định nó dao động bao lâu? @exr:lpl-predict-check trả lời cả hai câu hỏi.
