---
title: "Thực hành: chu kì của dao động biên độ lớn"
source: content/F3-mathematical-methods-for-physics-i/02-series/07-ser-pendulum-lab.md
source_hash: "f4dfad95"
translator: agent
reviewed_by: ""
---

@sec:ser-pendulum đã dự đoán chu kì con lắc tăng theo biên độ như thế nào: 0,19 phần trăm tại $10^\circ$, 7,3 phần trăm tại $60^\circ$, và còn tăng nữa khi biên độ lớn hơn. Trong bài thực hành này, bạn kiểm tra dự đoán bằng một đai ốc buộc vào sợi chỉ và chế độ quay chậm của điện thoại. Bạn cũng so sánh chuỗi với chu kì chính xác: ở biên độ nhỏ, hiệu chỉnh đầu tiên là đủ, còn ở biên độ lớn thì không. Cuối cùng, từ chu kì ở các biên độ nhỏ, đã hiệu chỉnh theo biên độ, bạn tìm ra $g$. @fig:ser-lab-setup vẽ cách bố trí.

::: figure fig:ser-lab-setup {fig=f3-02-lab-setup width=1}
Cách bố trí. Sợi chỉ treo ở một điểm cố định, kẹp giữa hai đồng xu hoặc trong kẹp phơi quần áo ở mép kệ, đầu dưới buộc một đai ốc nặng. Thước đo góc gắn sau điểm treo để đo góc thả $\theta_0$. Chiều dài $L$ đo từ điểm treo đến tâm đai ốc. Điện thoại đặt trên giá, quay chậm quanh điểm thấp nhất của dao động.
:::

::: lab lab:ser-big-swing (Một dao động lớn) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì của một con lắc ở năm biên độ từ $10^\circ$ đến $80^\circ$, mỗi chu kì chính xác đến khoảng 0,1 phần trăm. So sánh các chu kì với chuỗi @eq:ser-period-series và với chu kì chính xác, và tìm $g$ từ các biên độ nhỏ.

*Dụng cụ.* Một đai ốc nặng hoặc một quả chì câu cá từ 20 đến \qty{50}{g}. Chỉ chắc hoặc dây câu không giãn, dài khoảng \qty{1}{m}. Hai đồng xu và băng dính, hoặc một cái kẹp phơi quần áo, để làm một điểm treo cố định. Một thước đo góc, một thước cuộn, và một điện thoại quay chậm được 240 khung hình mỗi giây, đặt trên giá hoặc dựa vào một cuốn sách. Nếu điện thoại không quay chậm được, hãy dùng đồng hồ bấm giờ âm thanh (Acoustic Stopwatch) của phyphox [@staacks2018]. Gõ bút chì lên bàn khi đai ốc đi qua điểm thấp nhất, một lần để bắt đầu và một lần để dừng. Khi đó, vì phản xạ của bạn, thời gian chỉ chính xác đến khoảng \qty{0.05}{s}, nên hãy đo mười chu kì thay vì ba.

*Các bước.*

1. Cố định sợi chỉ ở điểm treo, sao cho nó gập tại một điểm và không trượt (@fig:ser-lab-setup). Buộc đai ốc vào đầu dưới. Đo $L$ từ điểm treo đến tâm của đai ốc, chính xác đến \qty{2}{mm}. Cố gắng để $L$ vào khoảng \qty{0.9}{m}.
2. Gắn thước đo góc phía sau điểm treo, với vạch không trùng với sợi chỉ khi đứng yên.
3. Đặt điện thoại cách điểm thấp nhất khoảng \qty{1}{m} về phía trước, sao cho đai ốc đi qua giữa khung hình.
4. Bắt đầu quay video chậm. Giữ đai ốc với sợi chỉ căng thẳng ở $10^\circ$, và thả nó ra mà không đẩy. Để nó dao động ít nhất bốn chu kì, rồi dừng video.
5. Lặp lại bước 4 năm lần ở mỗi biên độ: $10^\circ$, $20^\circ$, $40^\circ$, $60^\circ$ và $80^\circ$.
6. Trong mỗi video, xem từng khung hình. Ghi lại khung hình mà đai ốc đi qua điểm thấp nhất, đang chuyển động sang phải, trong dao động đầu tiên. Rồi ghi lại khung hình tương ứng sau đó ba chu kì. Thời gian của ba chu kì bằng số khung hình ở giữa chia cho 240.
7. Với mỗi biên độ, tính giá trị trung bình của năm lần đo, chu kì $T$ bằng giá trị trung bình chia cho 3, và độ bất định chuẩn của $T$ bằng độ lệch chuẩn của các thời gian chia cho $3\sqrt{5}$.

Chỉ đo ba chu kì, vì lực cản không khí làm biên độ giảm. Chu kì đo được ứng với một biên độ nhỏ hơn góc thả một chút, và đo càng lâu thì biên độ giảm càng nhiều. Hãy bấm giờ khi đai ốc qua điểm thấp nhất, đừng bấm ở điểm quay lui: ở điểm thấp nhất, đai ốc chuyển động nhanh nhất, nên khung hình rõ nét.

::: safety
Tại $80^\circ$, đai ốc đi qua điểm thấp nhất với tốc độ gần \qty{4}{m/s}. Dọn trống chỗ con lắc dao động, và đừng để mặt người, cửa sổ, màn hình hay đồ thủy tinh nằm trong mặt phẳng dao động. Kiểm tra nút buộc và điểm treo trước mỗi dao động lớn. Chỉ thả đai ốc, đừng ném, và đứng sang một bên, tránh đường đi của đai ốc.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong mục này là số đọc mô phỏng, không phải kết quả đo thật. Chúng được tính từ chu kì chính xác, @eq:ser-period-agm, với $L = \qty{0.900}{m}$ và $g = \const{g}$. Mỗi lần đo ba chu kì có sai số ngẫu nhiên \qty{0.010}{s} và được làm tròn theo khung hình của video 240 khung hình mỗi giây. Hãy tự đo và dùng số liệu của chính bạn.

| $\theta_0$ | năm lần đo ba chu kì (s) | $T$ (s) |
| --- | --- | --- |
| $10^\circ$ | 5,721; 5,733; 5,733; 5,717; 5,717 | $1{,}9081 \pm 0{,}0012$ |
| $20^\circ$ | 5,746; 5,758; 5,754; 5,763; 5,733 | $1{,}9169 \pm 0{,}0017$ |
| $40^\circ$ | 5,904; 5,888; 5,896; 5,888; 5,883 | $1{,}9639 \pm 0{,}0012$ |
| $60^\circ$ | 6,133; 6,138; 6,125; 6,125; 6,133 | $2{,}0436 \pm 0{,}0008$ |
| $80^\circ$ | 6,487; 6,479; 6,500; 6,487; 6,475 | $2{,}1619 \pm 0{,}0014$ |

Các độ bất định bằng 0,04 đến 0,09 phần trăm của chu kì, nhỏ hơn hiệu ứng ở mọi biên độ. Ngay cả tại $10^\circ$, chu kì cũng dài hơn $T_0$ 0,19 phần trăm, gấp ba lần độ bất định chuẩn.

*Chu kì dao động nhỏ.* Theo chuỗi, ở các biên độ nhỏ $T = T_0 + B\theta_0^2$, một đường thẳng theo $\theta_0^2$, với $B = T_0/16$. Khớp đường thẳng có trọng số với ba biên độ nhỏ nhất, $\theta_0$ tính bằng radian, ta được
$$ T_0 = \qty{1.9036(11)}{s} , \qquad B = \qty{0.1233(36)}{s} , $$
với $\chi^2 = 1{,}3$ cho một bậc tự do. Tỉ số $B/T_0 = 0{,}0648 \pm 0{,}0019$ khớp với $1/16 = 0{,}0625$ trong phạm vi độ bất định. Vậy số liệu xác nhận hiệu chỉnh đầu tiên, và nhờ phép khớp, $T_0$ không còn chịu ảnh hưởng của biên độ. Khi đó $g = 4\pi^2 L/T_0^2 = \qty{9.805(25)}{m/s^2}$, trong đó độ bất định gồm phần do \qty{2}{mm} của $L$ và phần do $T_0$. Nếu lấy luôn chu kì tại $10^\circ$ làm $T_0$, bạn được $g = \qty{9.76}{m/s^2}$, thấp hơn 0,5 phần trăm, tức khoảng hai lần độ bất định.

*Các biên độ lớn.* Với $T_0 = \qty{1.9036}{s}$, bảng so sánh mỗi chu kì với chuỗi và với chu kì chính xác (@fig:ser-lab-results).

| $\theta_0$ | $T$ đo được (s) | $T_0(1 + \theta_0^2/16)$ | thêm $11\theta_0^4/3072$ | chính xác |
| --- | --- | --- | --- | --- |
| $10^\circ$ | $1{,}9081 \pm 0{,}0012$ | 1,9072 | 1,9072 | 1,9072 |
| $20^\circ$ | $1{,}9169 \pm 0{,}0017$ | 1,9181 | 1,9182 | 1,9182 |
| $40^\circ$ | $1{,}9639 \pm 0{,}0012$ | 1,9616 | 1,9632 | 1,9633 |
| $60^\circ$ | $2{,}0436 \pm 0{,}0008$ | 2,0341 | 2,0423 | 2,0429 |
| $80^\circ$ | $2{,}1619 \pm 0{,}0014$ | 2,1355 | 2,1615 | 2,1653 |

Tại $60^\circ$, nếu chỉ dùng hiệu chỉnh đầu tiên thì thiếu \qty{0.0095}{s}, khoảng mười hai lần độ bất định của phép đo thời gian. Tại $80^\circ$ thì thiếu \qty{0.026}{s}. Chu kì chính xác và chuỗi đến hiệu chỉnh thứ hai đều nằm trong khoảng 0,2 phần trăm quanh số liệu. Phép đo thời gian không phải là nguồn bất định duy nhất. Đọc thước đo góc bằng mắt, góc thả có độ bất định khoảng $2^\circ$. Qua hệ số góc của đường cong chính xác, điều đó thành độ bất định của chu kì: \qty{0.0015}{s} tại $10^\circ$, \qty{0.006}{s} tại $40^\circ$ và \qty{0.015}{s} tại $80^\circ$. Ở các biên độ lớn, chính góc thả, chứ không phải đồng hồ, giới hạn độ chính xác của phép kiểm tra. Tại $80^\circ$, chu kì đo được thấp hơn chu kì chính xác \qty{0.0034}{s}, hơn hai lần độ bất định của phép đo thời gian nhưng nằm gọn trong dải của góc.

::: figure fig:ser-lab-results {fig=f3-02-lab-results width=1}
Số đọc mô phỏng của @lab:ser-big-swing. (a) Chu kì $T$ theo biên độ $\theta_0$, với các thanh sai số, chu kì chính xác (nét liền), và chuỗi đến $\theta_0^2$ (nét đứt), cả hai với $T_0 = \qty{1.9036}{s}$ từ phép khớp (đường màu nhấn). (b) Chu kì đo được trừ chu kì chính xác, với các thanh sai số của phép đo thời gian, và dải màu xám ứng với độ bất định $\pm 2^\circ$ của góc thả.
:::

*Bài thực hành cho thấy gì.* Con lắc không phải là chiếc đồng hồ hoàn hảo: chu kì tăng theo biên độ, và chỉ với điện thoại bạn đã nhận ra điều đó ngay tại $10^\circ$. Số hạng đầu tiên của chuỗi mô tả tốt số liệu đến $40^\circ$. Từ $60^\circ$ trở lên thì không đủ nữa, phải có số hạng thứ hai, đúng như @sec:ser-pendulum dự đoán. Chuỗi còn giúp đo $g$ tốt hơn: phép khớp theo $\theta_0^2$ loại bỏ độ lệch 0,4 phần trăm mà quy tắc góc nhỏ để lại. Trong @exr:ser-lab-g, bạn sẽ tự làm phép khớp, và tìm $g$ từ một biên độ lớn bằng chu kì chính xác.
