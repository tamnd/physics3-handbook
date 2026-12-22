---
title: "Thực hành: bảng tổng hợp của một con lắc điện thoại"
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/07-bdg-pendulum-lab.md
source_hash: "e8d34dbd"
translator: agent
reviewed_by: ""
---

Bài thực hành này xây dựng bảng tổng hợp đầy đủ đầu tiên của cuốn sách. Chiếc điện thoại của bạn dao động trên một sợi chỉ và tự bấm giờ. Bạn đo mọi đầu vào của @eq:bdg-pendulum-model và điền bảng của @sec:bdg-evaluating bằng các con số của chính mình. Kết quả là $g$ cùng với độ bất định chuẩn tổng hợp của nó, và một danh sách những gì giới hạn nó (@fig:bdg-lab-setup).

::: figure fig:bdg-lab-setup {fig=f2-05-lab-setup width=1}
Bố trí của bài thực hành. (a) Một cuốn sách nặng giữ sợi chỉ áp vào cạnh sắc của một kệ sách. Chiếc điện thoại trong túi zip treo bên dưới trên sợi chỉ và dao động trong một mặt phẳng, và một thước dây đo $\ell$ từ cạnh kệ đến đỉnh của túi. (b) Chiếc điện thoại trong túi nằm trên một chiếc bút chì tròn, với một dải băng dính đánh dấu đường thăng bằng. Một thước dây đo $d$ từ đỉnh của túi đến đường đó.
:::

::: lab lab:bdg-phone-pendulum (Bảng tổng hợp của một con lắc điện thoại) {kind=home kit=phone}
*Mục tiêu.* Đo $g$ bằng một con lắc điện thoại, tìm thành phần của mỗi đầu vào bằng cách thay đổi từng đầu vào một, và gọi tên đầu vào chiếm ưu thế.

*Dụng cụ.* Một chiếc điện thoại có ứng dụng ghi con quay hồi chuyển kèm dấu thời gian, như phyphox [@staacks2018]. Một túi zip. Sợi chỉ mảnh và bền, khoảng 1 m. Một thước dây thép cấp II. Một chiếc bút chì tròn và một dải băng dính. Một cuốn sách nặng và một kệ sách hoặc một chiếc bàn có cạnh sắc. Một máy tính có bảng tính hoặc một chương trình ngắn.

*Các bước.*

1. Cho điện thoại vào túi và ép hết không khí ra. Buộc hoặc dán sợi chỉ vào giữa mép trên của túi, để điện thoại treo với cạnh dài thẳng đứng.
2. Đặt túi nằm phẳng trên bút chì, với bút chì nằm ngang qua cạnh dài của điện thoại, và lăn nó cho đến khi điện thoại thăng bằng. Đánh dấu đường thăng bằng bằng dải băng dính. Đọc $d$ từ đỉnh của túi đến đường đó, và phán đoán đường đó có thể dịch bao xa mà điện thoại vẫn thăng bằng.
3. Giữ sợi chỉ dưới cuốn sách ở cạnh kệ, để điện thoại treo thấp hơn khoảng 0,7 m. Khi điện thoại treo yên, đọc $\ell$ từ cạnh kệ đến đỉnh của túi, ở mỗi đầu tới milimét gần nhất.
4. Đo cạnh dài và cạnh ngắn của điện thoại, $a$ và $b$.
5. Bắt đầu ghi con quay hồi chuyển. Kéo điện thoại sang một bên khoảng 10 cm, thả nó từ trạng thái đứng yên, và để nó dao động trong một mặt phẳng ít nhất 25 chu kì. Dừng dao động. Lặp lại để có năm lượt.
6. Với mỗi lượt, tìm thời điểm của các đỉnh vận tốc góc quanh trục dao động. Tìm chu kì từ đỉnh thứ nhất đến đỉnh thứ hai mươi mốt, chia cho 20. Đọc vận tốc góc đỉnh ở đầu và ở cuối hai mươi chu kì.
7. Tìm $\bar{T}$, $s$ và $s(\bar{T})$. Tìm $\theta_0$ từ $\omega_\mathrm{max} = 2\pi\theta_0/T$ và $u(\theta_0)$ từ sự tắt dần, như trong @sec:bdg-evaluating.
8. Điền bảng tổng hợp. Tính $g$ với mọi ước lượng, rồi bước mỗi đầu vào thêm $+u(x_i)$ và $-u(x_i)$, và tìm $u_\mathrm{c}(g)$ theo @eq:bdg-rss cùng tỉ phần của mỗi đầu vào.

::: safety
Treo điện thoại thấp phía trên một chiếc giường hoặc một chiếc gối, và giữ dao động nhỏ, để một nút buộc bị tuột không ném điện thoại qua phòng. Đặt cuốn sách sâu vào trong kệ, để nó không thể rơi.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một chiếc điện thoại 160 mm nhân 75 mm với $r_\mathrm{g}^2 = \qty{0.00245}{m^2}$, treo với $\ell = \qty{704.0}{mm}$ và $d = \qty{96.0}{mm}$ ở một nơi có $g = \qty{9.8100}{m/s^2}$. Mô phỏng coi không khí tác dụng với 1,4 lần lực đẩy Archimedes, đồng hồ chạy nhanh 30 ppm, và dao động tắt dần từ 0,13 rad xuống 0,11 rad. Mỗi chu kì mang sai số của việc tìm các đỉnh ở 100 Hz.

Năm lượt cho các chu kì 1,80000 s, 1,80042 s, 1,80007 s, 1,80008 s và 1,80056 s, và @fig:bdg-lab-results (b) vẽ chúng. Giá trị trung bình của chúng là 1,800226 s, với $s = \qty{0.248}{ms}$ và $s(\bar{T}) = \qty{0.1109}{ms}$, $\nu = 4$. Với đồng hồ, $u(T) = \qty{0.1225}{ms}$ như trong @sec:bdg-evaluating. Bút chì cho $d = \qty{96.0}{mm}$ với $u(d) = \qty{1.258}{mm}$ (@sec:bdg-dominant). Các đầu vào khác là các đầu vào của @sec:bdg-evaluating. Bảng tổng hợp đầy đủ:

| Đầu vào | Ước lượng $x_i$ | $u(x_i)$ | Loại | $\nu$ | $u_i(g)$ (m/s²) | Tỉ phần |
| --- | --- | --- | --- | --- | --- | --- |
| $\ell$ | 704,0 mm | 0,500 mm | B | lớn | +0,006081 | 10,6 % |
| $d$ | 96,0 mm | 1,258 mm | B | lớn | +0,015303 | 67,3 % |
| $T$ | 1,800226 s | 0,1225 ms | A và B | 4 cho độ tản | −0,001334 | 0,5 % |
| $\theta_0$ | 0,120 rad | 0,0058 rad | B | lớn | +0,001738 | 0,9 % |
| $r_\mathrm{g}^2$ | 0,002602 m² | 0,00052 m² | B | khoảng 8 | +0,007943 | 18,1 % |
| $C_\mathrm{b}$ | 1,000606 | 0,000303 | B | khoảng 8 | +0,002970 | 2,5 % |

Với cả sáu ước lượng, $g = \qty{9.8085}{m/s^2}$. Căn bậc hai của tổng các bình phương của cột áp chót là $u_\mathrm{c}(g) = \qty{0.0187}{m/s^2}$, một độ bất định chuẩn tương đối $1{,}9 \times 10^{-3}$. Kết quả là
$$ g = \qty{9.8085}{m/s^2} , \qquad u_\mathrm{c}(g) = \qty{0.0187}{m/s^2} , $$
hay $g$ = 9,808(19) m/s². Các bước xuống dưới cho cùng các thay đổi, sai khác trong phạm vi 5 phần trăm, nên mô hình gần tuyến tính (@sec:bdg-combining).

::: figure fig:bdg-lab-results {fig=f2-05-lab-results width=1}
Các số đọc mô phỏng của bài thực hành. (a) 6 s đầu tiên của vận tốc góc trong lượt 1, một sóng hình sin có biên độ gần 0,45 rad/s, lấy mẫu ở 100 Hz, với các đỉnh được đánh dấu. (b) Các chu kì của năm lượt, mỗi chu kì lấy từ hai mươi chu kì, với giá trị trung bình 1,800226 s là một đường thẳng và dải $\pm s(\bar{T})$ được tô màu. (c) Bảng tổng hợp dưới dạng các cột thành phần của $g$, với tỉ phần của mỗi cột, và $u_\mathrm{c} = \qty{0.0187}{m/s^2}$.
:::

## Bảng tổng hợp nói gì

Mô phỏng biết giá trị thực, 9,8100 m/s². Kết quả cách nó 0,0015 m/s², bằng 0,08 lần $u_\mathrm{c}$. Một chiếc điện thoại thật không cho giá trị thực nào để so sánh, và Chương 13 so sánh kết quả của bạn với một mô hình trọng trường của Trái Đất. Các hiệu chính là quan trọng: thiếu chúng, $4\pi^2 L/T^2$ cho 9,7453 m/s², thấp hơn giá trị đã hiệu chính 3,4 lần $u_\mathrm{c}$.

Kết quả trượt mục tiêu 1 phần 1000 hai lần. Bảng tổng hợp nói vì sao và cần làm gì. Khối tâm vẫn chiếm hai phần ba phương sai, và bán kính quán tính chiếm phần lớn phần còn lại (@sec:bdg-dominant). Một phép bấm giờ tốt hơn sẽ không lợi được gì: chu kì chỉ chiếm nửa phần trăm.

Bảng tổng hợp đã giả thiết rằng cả sáu đầu vào đều độc lập. Có một giả thiết đáng ngờ. $\ell$ và $d$ được đọc trên cùng một thước dây, nên chúng có chung mọi sai số do cấp của thước. Nếu sai số đó hoàn toàn chung, $u(L)$ sẽ tăng từ 1,354 mm lên 1,414 mm, và $u_\mathrm{c}(g)$ tăng khoảng 3,5 phần trăm. Chương 7 kiểm tra điều này bằng một hiệp phương sai. Các phán đoán về $r_\mathrm{g}^2$ và $C_\mathrm{b}$ là các điểm yếu khác, và Chương 12 quay lại cả hai.
