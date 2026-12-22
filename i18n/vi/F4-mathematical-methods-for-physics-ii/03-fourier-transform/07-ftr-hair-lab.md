---
title: "Thực hành: bề rộng sợi tóc"
source: content/F4-mathematical-methods-for-physics-ii/03-fourier-transform/07-ftr-hair-lab.md
source_hash: "32d98345"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã hỏi hàng vết sau sợi tóc có thể cho ta biết gì. Một câu trả lời là bề rộng sợi tóc. Bài thực hành này đo bề rộng ấy từ khoảng cách giữa các vết tối, chỉ với bút laser, thước dây và tờ giấy. Theo @eq:ftr-slit và nguyên lí Babinet của @sec:ftr-diffraction, các vết tối nằm tại
$$ y_n = n\,\frac{\lambda L}{d} , \qquad n = \pm 1, \pm 2, \dots , $$ {#eq:ftr-hair-spots}
nếu bức tường ở trong trường xa và các góc nhỏ. Độ dốc của $y_n$ theo $n$ cho $d$, còn khoảng cách $L$ thứ hai kiểm tra chính quy tắc này.

## Bài thực hành

::: lab lab:ftr-hair (Bề rộng sợi tóc từ hình nhiễu xạ) {kind=home kit=optics}
*Mục tiêu.* Đo vị trí các vết tối sau sợi tóc ở hai khoảng cách tới tường. Tìm bề rộng sợi tóc từ độ dốc của đường thẳng, và kiểm tra rằng khoảng cách giữa các vết tăng tỉ lệ với $L$.

*Dụng cụ.* Bút laser đỏ cấp 2, dưới \qty{1}{mW}, có ghi bước sóng trên nhãn. Một sợi tóc. Tấm bìa có lỗ rộng khoảng \qty{5}{mm} và băng dính. Sách hoặc kẹp để giữ yên bút laser và tấm bìa. Tờ giấy trắng dán lên tường, bút chì nhọn và thước kẻ có vạch milimét. Thước dây.

*Lắp đặt.* Dán sợi tóc căng thẳng ngang qua lỗ trên tấm bìa. Cố định bút laser sao cho chùm tia cắt sợi tóc vuông góc và chiếu thẳng góc lên tường, như hình (a) của @fig:ftr-opening. Đặt tấm bìa cách tờ giấy \qty{1.500}{m}, đo từ sợi tóc tới tường.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán: nếu các vết tối cách nhau \qty{13.5}{mm} ở \qty{1.5}{m}, thì ở \qty{2.5}{m} chúng cách nhau bao nhiêu?
2. Làm tối phòng. Đánh dấu điểm giữa của mỗi vết tối trên giấy, sáu vết ở mỗi bên tâm.
3. Gỡ tờ giấy xuống và đo từng dấu tính từ giữa vết sáng, chính xác tới \qty{1}{mm}, ghi dấu cho hai phía.
4. Dời tấm bìa tới cách tường \qty{2.500}{m}, rồi lặp lại bước 2 và 3 trên tờ giấy mới.
5. Với mỗi khoảng cách, khớp đường thẳng $y_n = a + bn$ bằng bình phương tối thiểu, như trong F2. Tìm độ bất định chuẩn của độ dốc $b$ từ độ tản của các điểm quanh đường thẳng.
6. Tính $d = \lambda L/b$ cho mỗi khoảng cách. Lấy độ bất định của $\lambda$ từ nhãn, hoặc \qty{10}{nm} nếu nhãn không ghi, và độ bất định của $L$ là \qty{5}{mm}.
7. So sánh tỉ số hai độ dốc với tỉ số hai khoảng cách.

::: safety
Bút laser cấp 2 chỉ an toàn khi lỡ nhìn thoáng qua, vì mắt sẽ chớp. Không bao giờ nhìn vào chùm tia hay ánh phản xạ từ gương, kính hoặc đồng hồ. Không bao giờ chiếu vào người, con vật hay xe cộ. Để đồ vật bóng loáng tránh xa đường đi của chùm tia. Trẻ em làm bài này cùng người lớn, và người lớn cầm bút laser.
:::
:::

## Kết quả

Các số đọc trong mục này là số mô phỏng: máy tính tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả ra sao. Máy dùng sợi tóc rộng \qty{72}{\mu m} và bước sóng \qty{650}{nm}. Mỗi dấu tản \qty{0.6}{mm}, tâm bị xác định lệch \qty{0.8}{mm}, và mỗi số đọc được làm tròn tới \qty{1}{mm}.

| $n$ | $-6$ | $-5$ | $-4$ | $-3$ | $-2$ | $-1$ | $1$ | $2$ | $3$ | $4$ | $5$ | $6$ |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $y_n$ ở \qty{1.500}{m} (mm) | $-81$ | $-67$ | $-54$ | $-40$ | $-27$ | $-13$ | 15 | 28 | 42 | 55 | 69 | 82 |
| $y_n$ ở \qty{2.500}{m} (mm) | $-136$ | $-112$ | $-89$ | $-67$ | $-45$ | $-23$ | 23 | 46 | 69 | 91 | 114 | 136 |

Phép khớp cho độ dốc $b = \qty{13.615}{mm}$ với độ bất định chuẩn \qty{0.027}{mm} ở \qty{1.500}{m}, và $b = \qty{22.626}{mm}$ với \qty{0.044}{mm} ở \qty{2.500}{m} (@fig:ftr-hair-lab). Các điểm tản quanh đường thẳng \qty{0.36}{mm} và \qty{0.59}{mm}, còn tung độ gốc là \qty{0.75}{mm} và \qty{0.58}{mm}.

::: figure fig:ftr-hair-lab {fig=f4-03-hair-lab width=1}
Các số đọc mô phỏng của bài thực hành. (a) Vị trí $y_n$ của các vết tối theo $n$, ở \qty{1.500}{m} (mực, vòng tròn rỗng) và ở \qty{2.500}{m} (màu nhấn, chấm), cùng các đường khớp. (b) Phần dư $y_n - a - bn$ tính bằng milimét, với cùng kí hiệu; dải xám là sai số làm tròn $\pm\qty{0.5}{mm}$.
:::

Ở \qty{2.500}{m},
$$ d = \frac{\lambda L}{b} = \frac{\qty{650e-9}{m} \times \qty{2.500}{m}}{\qty{22.626e-3}{m}} = \qty{71.82}{\mu m} . $$
Các độ bất định chuẩn tương đối là $0{,}0019$ từ độ dốc, $0{,}0020$ từ $L$ và $0{,}0154$ từ $\lambda$. Cộng theo bình phương, chúng cho $0{,}0156$, nên $d = \qty{71.8}{\mu m}$ với độ bất định chuẩn \qty{1.1}{\mu m}. Ở \qty{1.500}{m}, cùng các bước ấy cho \qty{71.6}{\mu m}, cũng với \qty{1.1}{\mu m}.

## Bài thực hành cho thấy gì

Tỉ số hai độ dốc, $22{,}626/13{,}615 = 1{,}6618$, lệch $0{,}29\,\%$ so với tỉ số hai khoảng cách, $2{,}500/1{,}500 = 1{,}6667$. Bước sóng triệt tiêu trong tỉ số, nên độ bất định chỉ đến từ độ dốc và khoảng cách: tổng cộng $0{,}48\,\%$. Khoảng cách giữa các vết tăng tỉ lệ với $L$ trong phạm vi độ bất định, đúng như trường xa @eq:ftr-fraunhofer cho biết. Bức tường ở \qty{1.5}{m} xa gấp chừng 190 lần $d^2/\lambda = \qty{7.9}{mm}$, nên cả hai khoảng cách đều đủ xa.

Bề rộng sợi tóc được biết tới $1{,}6\,\%$, và gần như toàn bộ phần ấy đến từ bước sóng ghi trên nhãn. Bút laser \qty{650}{nm} có thể lệch \qty{10}{nm}, và hình nhiễu xạ không cho biết điều đó. Bước sóng đo bằng cách tử có khoảng cách khe đã biết sẽ hạ độ bất định xuống mức của phép khớp và của $L$, gần $0{,}3\,\%$. Tung độ gốc cho thấy mắt đặt tâm ở đâu, lệch chưa tới một milimét, và phép khớp không bị ảnh hưởng.

Hai hiệu ứng có thể làm lệch kết quả. Hiệu ứng thứ nhất là bức tường không vuông góc với chùm tia. Giả sử tường bị xoay một góc $\alpha$ quanh một đường dọc theo sợi tóc. Tia ở góc $\theta$ khi đó gặp tường ở khoảng cách $y = L\sin\theta/\cos(\theta - \alpha)$ tính từ tâm, đo dọc theo tường. Với $\theta$ nhỏ, $y \approx L\theta/\cos\alpha$, nên độ dốc tăng theo thừa số $1/\cos\alpha$ và bề rộng tính ra nhỏ đi theo thừa số $\cos\alpha$, tức $1\,\%$ khi $\alpha = 8^\circ$. Số hạng kế tiếp làm các vết ở một bên cách xa nhau hơn bên kia, và phần dư uốn thành đường cong. Sợi tóc nghiêng thì không gây hại như thế. Sợi tóc tròn cho bóng rộng $d$ ở mọi góc nghiêng, và hàng vết chỉ uốn thành một đường cong thoải. Hiệu ứng thứ hai là hình dạng sợi tóc: nó không phải dải phẳng mà là hình trụ, và một ít ánh sáng đi xuyên qua nó. Phần ánh sáng ấy thêm một hình mờ riêng, quan trọng nhất ở góc lớn. Ở các góc nhỏ của bài thực hành này, mô hình dải phẳng là đủ tốt.

::: check chk:ftr-hair-lab
1. Vì sao bề rộng sợi tóc không phụ thuộc vào chỗ ta đặt tâm của hình?
2. Bút laser có bước sóng \qty{635}{nm} chứ không phải \qty{650}{nm}. Bề rộng sợi tóc thay đổi thế nào?
3. Các vết tối của cùng sợi tóc ấy cách nhau bao nhiêu ở \qty{4.0}{m}?
:::
