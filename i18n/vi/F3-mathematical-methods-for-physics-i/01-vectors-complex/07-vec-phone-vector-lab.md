---
title: "Thực hành: điện thoại làm dụng cụ đo vectơ"
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/07-vec-phone-vector-lab.md
source_hash: "88b5b76b"
translator: agent
reviewed_by: ""
---

Gia tốc kế của một điện thoại cho ba con số, các thành phần của một vectơ theo các trục của điện thoại (@sec:vec-dot-product). Khi đứng yên, vectơ đó là lực đỡ của giá đỡ trên một đơn vị khối lượng, $-\mathbf{g}$, có độ dài $g$ và hướng lên. Bài thực hành này dùng vectơ đó để kiểm tra hai ý của chương. Thứ nhất, độ dài của một vectơ không phụ thuộc vào các trục: ở mọi vị trí của điện thoại, $\sqrt{a_x^2 + a_y^2 + a_z^2}$ phải cho cùng một giá trị $g$. Thứ hai, tích vô hướng cho góc giữa hai phương: góc giữa hai số đọc phải bằng góc mà bạn đã nghiêng điện thoại, như một thước đo góc đo được (@fig:vec-lab-setup). Bài thực hành cũng kiểm tra chính điện thoại. Một gia tốc kế thật có một độ lệch nhỏ và một sai số tỉ lệ nhỏ trên mỗi trục, và các độ dài cho thấy chúng.

::: figure fig:vec-lab-setup {fig=f3-01-lab-setup width=1}
Năm vị trí của điện thoại, nhìn từ bên cạnh. P1: nằm phẳng, màn hình hướng lên. P2: đứng trên cạnh trái. P3: đứng trên cạnh dưới, màn hình hướng về phía bạn. P4 và P5: đứng trên cạnh dưới, ngả lưng vào một cuốn sách ở góc $\alpha$ so với mặt bàn, gần $30^\circ$ và gần $60^\circ$. Một thước đo góc đo $\alpha$. Mũi tên trong mỗi hình vẽ là số đọc, luôn hướng lên.
:::

::: lab lab:vec-phone-vectors (Điện thoại làm dụng cụ đo vectơ) {kind=home kit=phone}
*Mục tiêu.* Đọc vectơ $-\mathbf{g}$ bằng gia tốc kế của một điện thoại ở năm vị trí. Kiểm tra rằng độ dài của nó như nhau ở mọi vị trí với sai số 1 phần trăm, và rằng góc giữa hai vị trí tính từ @eq:vec-angle khớp với thước đo góc với sai số khoảng $1^\circ$.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí phyphox [@staacks2018]. Một thước đo góc. Một mặt bàn chắc và nằm ngang. Một cuốn sách dày và một cuốn sách thứ hai hoặc một cái hộp để chặn, để giữ điện thoại ở tư thế nghiêng. Một ống thủy nhỏ giúp ích, nhưng một cốc nước cũng dùng được: mặt nước nằm ngang.

*Các bước.*

1. Tháo điện thoại ra khỏi ốp dày, để nó nằm phẳng trên lưng và đứng được trên các cạnh. Kiểm tra bằng ống thủy, hoặc bằng phyphox ở vị trí P1, rằng mặt bàn nằm ngang: $a_x$ và $a_y$ phải nhỏ hơn \qty{0.1}{m/s^2}.
2. Mở "Acceleration with g" (gia tốc có g) trong phyphox. Ghi nhận các trục: $x$ hướng sang phải màn hình, $y$ hướng lên dọc màn hình, $z$ hướng ra khỏi màn hình.
3. Đặt điện thoại ở vị trí P1 (@fig:vec-lab-setup). Bắt đầu đo, không chạm tay vào điện thoại và mặt bàn, và dừng sau khoảng \qty{10}{s}. Đọc giá trị trung bình của mỗi thành phần. Phyphox hiện nó trong chế độ xem "Simple" (đơn giản); hoặc xuất dữ liệu và tự tính các giá trị trung bình.
4. Lặp lại bước 3 ở P2 và P3. Giữ điện thoại đứng thẳng bằng một cuốn sách ở mỗi bên, để nó không chạm vào tay bạn.
5. Với P4, đặt điện thoại đứng trên cạnh dưới với lưng tựa vào mép một cuốn sách, để màn hình hướng lên chếch một góc. Đo góc $\alpha$ giữa lưng điện thoại và mặt bàn bằng thước đo góc, chính xác đến nửa độ. Nhắm khoảng $30^\circ$. Rồi lấy số đọc như ở bước 3.
6. Với P5, dịch cuốn sách để $\alpha$ gần $60^\circ$, đo $\alpha$, và lấy số đọc.
7. Với mỗi vị trí, tính độ dài $\sqrt{a_x^2 + a_y^2 + a_z^2}$. Với các cặp P1 và P4, P1 và P5, P3 và P4, P3 và P5, và P4 và P5, tính góc giữa các số đọc bằng @eq:vec-angle. Tìm góc mà thước đo góc cho đối với mỗi cặp: chẳng hạn, giữa P1 và P4 nó là $\alpha_4$, và giữa P3 và P4 nó là $90^\circ - \alpha_4$.

::: safety
Làm việc trên một mặt bàn có một tấm vải mềm gần mép bàn, để điện thoại không rơi xuống sàn khi nó trượt khỏi tư thế nghiêng. Không dựng điện thoại đứng trên cạnh trên một cái giá cao.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho $g = \const{g}$ với một điện thoại có độ lệch vài phần trăm $\mathrm{m/s^2}$ và sai số tỉ lệ vài phần mười phần trăm trên mỗi trục, như các điện thoại thật. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

Năm số đọc mô phỏng, mỗi số là giá trị trung bình của \qty{10}{s} dữ liệu, như sau:

| Vị trí | $\alpha$ (thước đo góc) | $a_x$ (m/s²) | $a_y$ (m/s²) | $a_z$ (m/s²) | độ dài (m/s²) |
| --- | --- | --- | --- | --- | --- |
| P1 | nằm phẳng | 0,03 | -0,05 | 9,93 | 9,93 |
| P2 | trên cạnh trái | 9,86 | -0,05 | 0,08 | 9,86 |
| P3 | trên cạnh dưới | 0,03 | 9,74 | 0,08 | 9,74 |
| P4 | $30{,}5^\circ$ | 0,03 | 4,92 | 8,57 | 9,88 |
| P5 | $59{,}5^\circ$ | 0,02 | 8,38 | 5,10 | 9,81 |

*Các độ dài.* Năm độ dài nằm giữa 9,74 và \qty{9.93}{m/s^2}, với giá trị trung bình \qty{9.84}{m/s^2} (@fig:vec-lab-results a). Mỗi độ dài nằm trong khoảng 1,1 phần trăm quanh giá trị trung bình, và giá trị trung bình nằm trong khoảng 0,4 phần trăm quanh $g$ của mô phỏng. Độ phân tán không phải là nhiễu: nhiễu của một giá trị trung bình trong \qty{10}{s} nhỏ hơn \qty{0.01}{m/s^2}. Nó đến từ các trục. Số đọc dọc theo $z$ (P1) lớn hơn $g$ 1,2 phần trăm, và số đọc dọc theo $y$ (P3) nhỏ hơn nó 0,7 phần trăm. Một dụng cụ đo vectơ có sai số tỉ lệ khác nhau giữa các trục cho các độ dài khác nhau của cùng một vectơ theo các phương khác nhau. @exr:vec-lab-calibrate cho thấy cách tìm độ lệch và tỉ lệ của một trục từ hai số đọc, với điện thoại đặt ngửa và đặt úp.

*Các góc.* Theo @eq:vec-angle, các số đọc của P1 và P4 cho
$$ \cos\theta = \frac{(0.03)(0.03) + (-0.05)(4.92) + (9.93)(8.57)}{(9.93)(9.88)} = 0.8649 , \qquad \theta = 30.1^\circ . $$
Thước đo góc cho $30{,}5^\circ$. Bảng dưới đây cho năm cặp. Các góc tính từ tích vô hướng khớp với thước đo góc với sai lệch khoảng $0{,}5^\circ$, trong phạm vi độ bất định khoảng $1^\circ$ của một thước đo góc đặt áp vào điện thoại (@fig:vec-lab-results b).

| Cặp | Thước đo góc | Tích vô hướng |
| --- | --- | --- |
| P1, P4 | $30{,}5^\circ$ | $30{,}1^\circ$ |
| P1, P5 | $59{,}5^\circ$ | $59{,}0^\circ$ |
| P3, P4 | $59{,}5^\circ$ | $59{,}7^\circ$ |
| P3, P5 | $30{,}5^\circ$ | $30{,}9^\circ$ |
| P4, P5 | $29{,}0^\circ$ | $28{,}8^\circ$ |

::: figure fig:vec-lab-results {fig=f3-01-lab-results width=1}
Số đọc mô phỏng của @lab:vec-phone-vectors. (a) Độ dài của số đọc ở năm vị trí, với dải $\pm 1$ phần trăm quanh giá trị trung bình. Các thanh nhiễu nhỏ hơn các chấm. (b) Góc giữa hai số đọc tính từ tích vô hướng theo góc từ thước đo góc, cho năm cặp, với đường các góc bằng nhau. Các thanh nằm ngang là $\pm 1^\circ$.
:::

*Bài thực hành cho thấy gì.* Độ dài của một vectơ là một tính chất của mũi tên, không phải của các trục: trong phạm vi độ chính xác của điện thoại, năm độ dài khớp nhau. Tích vô hướng biến sáu thành phần thành một góc mà thước đo góc xác nhận. Và phương pháp này tìm ra giới hạn của dụng cụ: một sai số tỉ lệ khoảng 1 phần trăm, đủ cho bài thực hành này nhưng không đủ cho một phép đo $g$ chính xác hơn 1 phần trăm. Một phép đo $g$ chính xác đến 0,1 phần trăm cần một con lắc và một đồng hồ, như trong Chương 11 của M1, hoặc một phép hiệu chuẩn cho từng trục.
