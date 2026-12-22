---
title: "Thực hành: một cái thước biết hát"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/06-scl-ruler-lab.md
source_hash: "ecab9435"
translator: agent:f1
reviewed_by: ""
---

Một cây thước có kiểm tra được định luật tỉ lệ không? Đặt thước nằm phẳng trên bàn, chìa một phần ra ngoài mép, rồi gảy đầu tự do. Thước rung và kêu vo vo trầm, phần tự do càng ngắn thì nốt càng cao. Thước là thanh có bề dày không đổi, nên theo @eq:scl-beam tần số phải giảm theo $L^{-2}$ với chiều dài tự do $L$. Bài thực hành này kiểm tra số mũ ấy.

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
Quyển sách phải giữ thước thật chắc. Giữ mặt bạn và mặt người khác tránh xa đường đi của đầu tự do. Không uốn thước quá 1 cm. Thước có đầu sắc hoặc bị gãy có thể làm đứt tay: hãy dùng thước có đầu nhẵn.
:::
:::

::: figure fig:scl-lab-setup {fig=f1-07-lab-setup width=0.8}
Cách bố trí của @lab:scl-singing-ruler. Một quyển sách giữ thước trên bàn, và chiều dài tự do $L$ chìa ra ngoài mép. Điện thoại ghi âm thanh. Không theo tỉ lệ.
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong mục này là mô phỏng, không phải đo thật, nên hãy dùng số đọc của chính bạn. Chúng được tính từ @eq:scl-beam cho thước dày 0,80 mm, với độ phân tán ngẫu nhiên 1 %. Chiều dài trong công thức lớn hơn chiều dài tự do 4 mm, vì lí do nêu ở phần sau.

| $L$ (cm) | Năm số đọc (Hz) | $\bar f$ (Hz) |
| --- | --- | --- |
| 5,0 | 221,3; 218,9; 224,0; 220,2; 222,6 | 221,4 ± 0,9 |
| 6,0 | 158,4; 157,0; 160,1; 156,2; 158,9 | 158,1 ± 0,7 |
| 7,0 | 118,0; 119,6; 117,2; 118,9; 120,1 | 118,8 ± 0,5 |
| 8,0 | 91,8; 92,9; 91,1; 93,4; 92,0 | 92,2 ± 0,4 |
| 10,0 | 60,4; 59,6; 61,0; 60,0; 59,3 | 60,1 ± 0,3 |

Mỗi độ bất định là độ bất định chuẩn của trung bình năm số đọc. Khớp bình phương tối thiểu năm điểm $\log \bar f$ theo $\log L$ cho độ dốc $-1.881 \pm 0.011$ (@fig:scl-lab-loglog). Giá trị này cao hơn $-2$ tới 11 độ bất định chuẩn, nên hẳn còn thiếu điều gì đó.

::: figure fig:scl-lab-loglog {fig=f1-07-lab-loglog width=0.8}
Tần số của @lab:scl-singing-ruler theo chiều dài tự do, trên các trục logarit, với các thanh bằng một độ bất định chuẩn và đường thẳng của phép khớp. Các số đọc là mô phỏng. Đường nét đứt có độ dốc $-2$ của @eq:scl-beam.
:::

*Điều kiện.* @eq:scl-beam đúng với thanh được giữ cứng tại điểm bắt đầu chiều dài tự do. Bàn và sách không giữ thước cứng như vậy. Thước hơi uốn dưới quyển sách, phía sau mép bàn, nên nó rung như thể dài hơn một chút, với chiều dài $L + \delta$. Phần dài thêm $\delta$ như nhau ở mọi $L$. Vì thế nó ảnh hưởng nhiều nhất ở các chiều dài ngắn, và làm đường khớp bớt dốc.

*Một phép kiểm tra điều kiện.* Làm sao tìm $\delta$? Nếu $f = C/(L+\delta)^{2}$ thì $1/\sqrt{f} = (L + \delta)/\sqrt{C}$, là đường thẳng theo $L$. Đường khớp $1/\sqrt{\bar f}$ theo $L$ cắt trục tại $L = -\delta$, cho $\delta = \qty{4.3}{mm} \pm \qty{0.2}{mm}$. Độ dốc và tung độ gốc đến từ cùng các điểm, nên độ bất định dùng hiệp phương sai của chúng. Thay $L$ bằng $L + \delta$, phép khớp trên trục logarit cho độ dốc $-1.998 \pm 0.004$, cách $-2$ là 0,5 độ bất định chuẩn. Nhưng phép khớp tìm $\delta$ đã giả định số mũ $-2$, nên đây chỉ là phép kiểm tra tính nhất quán.

*Bài thực hành cho thấy gì.* Định luật $f \propto L^{-2}$ đúng với thanh có kẹp cứng. Kẹp thật thêm vào một đoạn ngắn cố định, mà đoạn này làm số mũ khớp được thay đổi nhiều hơn hẳn độ phân tán của số đọc. Khớp đoạn dài thêm sẽ kiểm tra điều kiện này, và với đoạn đó định luật đúng.
