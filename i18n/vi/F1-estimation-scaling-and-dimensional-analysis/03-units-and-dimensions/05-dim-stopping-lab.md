---
title: "Thực hành: quãng đường dừng xe của Bộ luật Giao thông Đường bộ Anh"
source: content/F1-estimation-scaling-and-dimensional-analysis/03-units-and-dimensions/05-dim-stopping-lab.md
source_hash: "eef3eeb6"
translator: agent:f1
reviewed_by: ""
---

Bộ luật Giao thông Đường bộ Anh (Highway Code) in các quãng đường dừng xe điển hình của một ô tô ở sáu tốc độ, theo mét và theo foot [@dft-highway-code]. Tập Chuyển động và các định luật Newton (S14), Chương 3, rút ra hai phần từ chuyển động của xe. Quãng đường phản xạ là $v t_\text{r}$, với thời gian phản xạ $t_\text{r}$, và quãng đường phanh là $v^{2}/(2 a_\text{b})$, với gia tốc hãm $a_\text{b}$. Bài thực hành này không dùng phép suy ra đó. Nó chỉ hỏi các đơn vị và cách biến đổi theo tỉ lệ của bảng nói lên điều gì.

| Tốc độ (mph) | 20 | 30 | 40 | 50 | 60 | 70 |
| --- | --- | --- | --- | --- | --- | --- |
| Tốc độ $v$ (m/s) | 8,94 | 13,41 | 17,88 | 22,35 | 26,82 | 31,29 |
| Quãng đường phản xạ (m) | 6 | 9 | 12 | 15 | 18 | 21 |
| Quãng đường phanh (m) | 6 | 14 | 24 | 38 | 55 | 75 |
| Quãng đường dừng xe $d$ (m) | 12 | 23 | 36 | 53 | 73 | 96 |
| Quãng đường dừng xe (ft) | 40 | 75 | 118 | 175 | 240 | 315 |

::: lab lab:dim-stopping (Các đơn vị bên trong một quy tắc kinh nghiệm) {kind=data data=highway-code-stopping}
*Mục tiêu.* Tìm cách mỗi phần của quãng đường dừng xe biến đổi theo tốc độ. Kiểm tra quy tắc $d = v + v^{2}/20$, tính bằng foot và dặm mỗi giờ, với bảng, và tìm đơn vị cùng ý nghĩa của hai hằng số của nó.

*Dữ liệu.* Bảng trên, lấy từ `highway-code-stopping`, bộ dữ liệu này chép lại sơ đồ của điều 126 của Bộ luật Giao thông Đường bộ Anh [@dft-highway-code]. Các quãng đường là giá trị điển hình cho một ô tô, làm tròn đến mét và foot nguyên. Bản quyền Crown, theo Giấy phép Chính phủ Mở (Open Government Licence) v3.0.

*Các bước.*

1. Đổi mỗi tốc độ sang m/s bằng chuỗi của @ex:dim-70-mph.
2. Chia mỗi quãng đường phản xạ cho tốc độ của nó. Hãy nói các tỉ số đó cho biết điều gì.
3. Vẽ quãng đường phanh theo tốc độ trên các trục log-log, và tìm độ dốc của đường thẳng tốt nhất.
4. Tính $v + v^{2}/20$ cho mỗi tốc độ theo mph, và so sánh nó với quãng đường dừng xe theo foot.
5. Tìm đơn vị của số 1 và số 20 của quy tắc, và viết mỗi hằng số theo đơn vị SI.
6. Viết quy tắc theo mét và mét trên giây.
:::

## Hai phần

Quãng đường phản xạ chia cho tốc độ là 0,671 s ở cả sáu hàng. Quãng đường phản xạ tỉ lệ thuận với tốc độ, và hằng số tỉ lệ là một thời gian, thời gian phản xạ của người lái.

Quãng đường phanh tăng nhanh hơn. Trên các trục log-log sáu điểm nằm trên một đường thẳng (@fig:dim-lab-loglog). Một phép khớp bình phương tối thiểu với các lôgarit cho độ dốc $2.008 \pm 0.014$, với độ bất định lấy từ độ tản mát của các điểm quanh đường thẳng. Quãng đường phanh tỉ lệ với bình phương tốc độ. Một xe ở 60 mph cần quãng đường phanh khoảng 4 lần quãng đường của một xe ở 30 mph, 55 m so với 14 m.

::: figure fig:dim-lab-loglog {fig=f1-03-lab-loglog width=0.8}
Quãng đường phản xạ và quãng đường phanh của Bộ luật Giao thông Đường bộ Anh theo tốc độ, trên các trục log-log. Các quãng đường phản xạ nằm trên một đường độ dốc 1 và các quãng đường phanh nằm trên một đường độ dốc 2.
:::

Hai độ dốc không phụ thuộc vào đơn vị. Một phép đổi từ mét sang foot dời mỗi đường thẳng lên hay xuống trên đồ thị và giữ nguyên độ dốc của nó. Một số mũ của một định luật tỉ lệ là một số không thứ nguyên, và Chương 9 khớp các số mũ như vậy với dữ liệu.

## Quy tắc theo foot

Quy tắc $d = v + v^{2}/20$ cho 40, 75, 120, 175, 240 và 315 foot ở sáu tốc độ. Năm trong số đó là các con số của bảng. Ở 40 mph bảng có 118 foot, chính là 36 m của nó viết theo foot. Quy tắc và bảng khớp nhau trong phạm vi 2 foot (@fig:dim-lab-rule).

::: figure fig:dim-lab-rule {fig=f1-03-lab-rule width=0.8 interactive=dim-rule-units}
Các quãng đường dừng xe của Bộ luật Giao thông Đường bộ Anh theo foot, vẽ theo tốc độ tính bằng dặm mỗi giờ, cùng đường cong của quy tắc $d = v + v^{2}/20$ và số hạng đầu $v$ của nó, nét đứt. Khoảng cách giữa đường nét đứt và đường cong là phần phanh.
:::

::: example ex:dim-rule-constants (Các hằng số của quy tắc)
Hãy tìm đơn vị của hai hằng số của $d = v + v^{2}/20$, với $d$ theo foot và $v$ theo mph, và viết mỗi hằng số theo đơn vị SI.

*Hằng số thứ nhất.* Số hạng $1 \times v$ là một quãng đường theo foot, nên số 1 có đơn vị ft/mph. Theo đơn vị SI,
$$ 1\ \frac{\mathrm{ft}}{\mathrm{mph}} = \frac{0.3048\ \mathrm{m}}{0.44704\ \mathrm{m/s}} = 0.682\ \mathrm{s} . $$
Đó là một thời gian: thời gian phản xạ $t_\text{r}$ mà quy tắc giả định.

*Hằng số thứ hai.* Số hạng $v^{2}/20$ tính bằng foot, nên $1/20$ có đơn vị ft/mph². Theo đơn vị SI,
$$ 0.05\ \frac{\mathrm{ft}}{\mathrm{mph}^{2}} = \frac{0.05 \times 0.3048\ \mathrm{m}}{(0.44704\ \mathrm{m/s})^{2}} = 0.07626\ \mathrm{s^{2}/m} . $$
Thứ nguyên của nó là $\mathsf{T}^{2}\mathsf{L}^{-1}$, nghịch đảo của một gia tốc. Đặt nó bằng $1/(2 a_\text{b})$: $a_\text{b} = 1/(2 \times 0.07626\ \mathrm{s^{2}/m}) = 6.56\ \mathrm{m/s^{2}}$.

*Kiểm tra.* Quy tắc theo đơn vị SI là $d = (0.682\ \mathrm{s})\, v + v^{2}/(13.1\ \mathrm{m/s^{2}})$, và mỗi số hạng là một độ dài. Ở 31,29 m/s nó cho $21.3 + 74.7 = 96.0$ m, và bảng có 96 m.
:::

Thời gian phản xạ của quy tắc, 0,682 s, lớn hơn 0,671 s của cột mét 1,6 %. Cột mét làm tròn 20 foot, tức 6,10 m, thành 6 m, và tỉ số mang theo phép làm tròn đó.

## Lời giải cho dự đoán

Khi đưa $v = 100$ km/h vào quy tắc như thể đó là mph, quy tắc cho $100 + 100^{2}/20 = 600$ foot, tức 183 m. Quy tắc đúng cho 100 km/h là cùng một vật lí với các đơn vị khác. 100 km/h là 27,8 m/s, và dạng SI cho 77,8 m. Các đơn vị sai làm câu trả lời lớn gấp 2,4 lần. Một quy tắc có đơn vị ẩn chỉ đúng trong chính các đơn vị của nó.

*Bài thực hành cho thấy gì.* Hai con số của một quy tắc kinh nghiệm là một thời gian và một gia tốc được ngụy trang. Các đơn vị biến chúng trở lại thành vật lí, và các số mũ 1 và 2 đúng trong mọi đơn vị.
