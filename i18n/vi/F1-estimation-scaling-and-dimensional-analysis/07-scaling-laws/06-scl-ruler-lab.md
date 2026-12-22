---
title: "Thực hành: một cái thước biết hát"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/06-scl-ruler-lab.md
source_hash: "56836422"
translator: agent:f1
reviewed_by: ""
---

Giữ một cái thước nằm phẳng trên bàn với một phần của nó chìa ra ngoài mép, và gảy đầu tự do. Nó dao động và phát ra một tiếng vo vo trầm. Phần tự do càng ngắn thì nốt càng cao. Theo @eq:scl-beam, cái thước là một thanh có một bề dày, và tần số của nó phải giảm theo $L^{-2}$ với chiều dài tự do $L$. Bài thực hành này kiểm tra số mũ.

::: lab lab:scl-singing-ruler (Một cái thước biết hát) {kind=home kit=phone}
*Mục tiêu.* Đo tần số thấp nhất của một cái thước thép ở năm chiều dài tự do từ 5 cm đến 10 cm. Tìm số mũ của $L$ từ một phép khớp trên các trục logarit, và so sánh nó với $-2$.

*Dụng cụ.* Một cái thước thép 30 cm, loại mỏng và phẳng. Một cái bàn có mép chắc và vuông. Một quyển sách nặng. Một điện thoại có ứng dụng hiện phổ của âm thanh, chẳng hạn phyphox (Audio Spectrum). Một cái thước thứ hai để đo chiều dài tự do.

*Các bước.*

1. Đặt cái thước nằm phẳng trên bàn, vuông góc với mép bàn. Đặt quyển sách lên thước, với cạnh của sách trùng với mép bàn (@fig:scl-lab-setup).
2. Đẩy thước ra cho đến khi chiều dài tự do, từ mép bàn đến đầu thước, là 5,0 cm. Dùng một tay ấn quyển sách xuống.
3. Đặt điện thoại trên bàn, gần thước và ngoài đường đi của nó. Bắt đầu đo phổ. Trong phyphox, chọn số mẫu lớn nhất, để các bước tần số nhỏ.
4. Gảy đầu tự do xuống khoảng 5 mm rồi thả ra. Đọc tần số của đỉnh cao nhất. Gảy năm lần.
5. Lặp lại ở 6,0 cm, 7,0 cm, 8,0 cm và 10,0 cm.
6. Tìm trung bình $\bar f$ của năm số đọc ở mỗi chiều dài và độ bất định chuẩn của nó. Vẽ $\log \bar f$ theo $\log L$, khớp một đường thẳng, và tìm độ dốc của nó.

::: safety
Quyển sách phải giữ thước chắc chắn. Giữ mặt của bạn, và mặt của người khác, ngoài đường đi của đầu tự do, và không uốn thước quá 1 cm. Một cái thước có đầu sắc hoặc bị gãy có thể làm đứt tay: hãy dùng thước có đầu nhẵn.
:::
:::

::: figure fig:scl-lab-setup {fig=f1-07-lab-setup width=0.8}
Cách bố trí của @lab:scl-singing-ruler. Một quyển sách giữ thước trên bàn, và chiều dài tự do $L$ chìa ra ngoài mép. Điện thoại ghi âm thanh. Không theo tỉ lệ.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là mô phỏng, không phải đo thật. Hãy dùng số đọc của chính bạn. Chúng được tính từ @eq:scl-beam cho một cái thước dày 0,80 mm, với một độ phân tán ngẫu nhiên 1 %. Chiều dài trong phép tính lớn hơn chiều dài tự do 4 mm, như phần sau giải thích.

| $L$ (cm) | Năm số đọc (Hz) | $\bar f$ (Hz) |
| --- | --- | --- |
| 5,0 | 221,3; 218,9; 224,0; 220,2; 222,6 | 221,4 ± 0,9 |
| 6,0 | 158,4; 157,0; 160,1; 156,2; 158,9 | 158,1 ± 0,7 |
| 7,0 | 118,0; 119,6; 117,2; 118,9; 120,1 | 118,8 ± 0,5 |
| 8,0 | 91,8; 92,9; 91,1; 93,4; 92,0 | 92,2 ± 0,4 |
| 10,0 | 60,4; 59,6; 61,0; 60,0; 59,3 | 60,1 ± 0,3 |

Mỗi độ bất định là độ bất định chuẩn của trung bình năm số đọc. Phép khớp bình phương tối thiểu với năm điểm của $\log \bar f$ theo $\log L$ cho độ dốc $-1.881 \pm 0.011$ (@fig:scl-lab-loglog). Giá trị đó cao hơn $-2$ tới 11 độ bất định chuẩn.

::: figure fig:scl-lab-loglog {fig=f1-07-lab-loglog width=0.8}
Tần số của @lab:scl-singing-ruler theo chiều dài tự do, trên các trục logarit, với các thanh bằng một độ bất định chuẩn và đường thẳng của phép khớp. Các số đọc là mô phỏng. Đường nét đứt có độ dốc $-2$ của @eq:scl-beam.
:::

*Điều kiện.* @eq:scl-beam đúng với một thanh được giữ cứng tại điểm mà chiều dài tự do của nó bắt đầu. Một cái bàn và một quyển sách không giữ nó cứng. Thước uốn một chút dưới quyển sách và phía sau mép bàn, nên nó dao động như thể nó dài hơn một chút, với chiều dài $L + \delta$. Chiều dài thêm $\delta$ như nhau ở mọi $L$, nên nó quan trọng nhất với các chiều dài ngắn, và nó làm độ dốc bớt dốc.

*Một phép kiểm tra điều kiện.* Nếu $f = C/(L+\delta)^{2}$, thì $1/\sqrt{f} = (L + \delta)/\sqrt{C}$, một đường thẳng theo $L$. Đường khớp của $1/\sqrt{\bar f}$ theo $L$ cắt trục tại $L = -\delta$, và nó cho $\delta = \qty{4.3}{mm} \pm \qty{0.2}{mm}$. Độ bất định dùng hiệp phương sai của độ dốc và tung độ gốc của phép khớp, vì hai đại lượng này đến từ cùng các điểm. Với $L + \delta$ thay cho $L$, phép khớp trên các trục logarit cho độ dốc $-1.998 \pm 0.004$, cách $-2$ là 0,5 độ bất định chuẩn. Đây chỉ là một phép kiểm tra tính nhất quán, vì phép khớp cho $\delta$ đã giả định số mũ $-2$.

*Bài thực hành cho thấy gì.* Định luật $f \propto L^{-2}$ đúng với một thanh có kẹp cứng. Một kẹp thật thêm vào một chiều dài nhỏ và cố định. Chiều dài đó làm thay đổi số mũ khớp được nhiều hơn nhiều so với độ phân tán của các số đọc. Một phép khớp chiều dài thêm kiểm tra điều kiện, và khi đó định luật đúng.
