---
title: "Thực hành: trường ở nơi bạn đứng"
source: content/F3-mathematical-methods-for-physics-i/09-curvilinear/07-crv-wmm-lab.md
source_hash: "e59e4b39"
translator: agent
reviewed_by: ""
---

Mô hình cho sẵn một con số về từ trường ngay trước cửa nhà bạn, và chiếc điện thoại của bạn kiểm tra được con số đó. Từ kế trong điện thoại đo trường theo các trục của máy: $x$ sang phải màn hình, $y$ lên phía trên màn hình và $z$ đi ra khỏi màn hình. Đặt điện thoại nằm phẳng, đầu trên hướng về phía bắc từ, thì số đọc theo $y$ là $H$ và theo $z$ là $-Z$. Nhưng trong điện thoại cũng có sắt và dòng điện. Chúng cộng vào mỗi số đọc một độ lệch vài micrôtesla, và độ lệch này quay theo máy. Nhờ vậy ta khử được nó. Xoay điện thoại nửa vòng quanh phương thẳng đứng thì $H$ đổi dấu trong số đọc, còn độ lệch giữ nguyên. Lật úp điện thoại thì đến lượt $Z$ đổi dấu. @fig:crv-lab-setup cho thấy ba vị trí. Cuối cùng, bạn so sánh kết quả với mô hình của @sec:crv-earth-field.

::: figure fig:crv-lab-setup {fig=f3-09-lab-setup width=1}
Ba vị trí của điện thoại. (a) Nhìn từ trên xuống: A nằm ngửa với đầu trên hướng về phía bắc từ, B nằm ngửa với đầu trên hướng về phía nam. (b) Nhìn từ bên cạnh: trường $\mathbf{B}$ với các phần $H$ và $Z$ và góc từ khuynh $I$, và điện thoại nằm ngửa (A) và nằm úp với đầu trên hướng về phía bắc (C), cùng trục $z$ của nó.
:::

::: lab lab:crv-field-here (Trường ở nơi bạn đứng) {kind=home kit=phone}
*Mục tiêu.* Đo phần nằm ngang $H$, phần hướng xuống $Z$ và góc từ khuynh $I$ của từ trường tại hai chỗ cách nhau \qty{2}{m}, mỗi đại lượng kèm theo độ bất định. So sánh các kết quả với Mô hình Từ trường Thế giới tại nơi và thời điểm bạn đo.

*Dụng cụ.* Một chiếc điện thoại có từ kế và ứng dụng miễn phí phyphox [@staacks2018], hoặc một ứng dụng khác hiện ba thành phần của trường. Một chiếc ghế hay một chiếc hộp bằng gỗ hoặc nhựa có mặt trên phẳng, một quyển sách để kê thăng bằng điện thoại, băng dính giấy và một chiếc bút. Vĩ độ và kinh độ của nơi bạn đứng, lấy từ một bản đồ.

*Các bước.*

1. Tính $X$, $Y$ và $Z$ của mô hình tại nơi và thời điểm bạn đo, từ các hệ số của `wmm2025`. Bạn có thể dùng hàm `geodetic` của chương trình `fetch.py` trong bộ dữ liệu, hoặc chương trình của chính bạn trong @exr:crv-dip-go. Ghi lại $H$, $Z$ và $I$.
2. Hiệu chỉnh la bàn: mở "Magnetometer" trong phyphox và đưa điện thoại vẽ hình số tám trong không khí vài lần, vừa đưa vừa lật máy.
3. Ra ngoài trời, tránh xa ô tô, và đứng cách thép, cốt thép trong sàn bê tông, loa và máy tính xách tay ít nhất \qty{1}{m}. Đặt ghế ở đó, rồi kê điện thoại trên quyển sách cho thăng bằng. Kiểm tra bằng một ứng dụng thước thủy, hoặc bằng một viên bi: viên bi phải nằm yên.
4. Tìm hướng bắc từ: với điện thoại nằm ngửa, xoay máy quanh phương thẳng đứng tới khi $B_y$ lớn nhất và $B_x$ gần bằng không. Dán hai dải băng dính dọc theo cạnh trái và cạnh phải của máy, để lần sau đặt lại đúng chỗ.
5. Vị trí A: nằm ngửa, đầu trên hướng về phía bắc, giữa hai dải băng dính. Ghi các giá trị trung bình của $B_x$, $B_y$ và $B_z$ trong \qty{5}{s}.
6. Vị trí B: nằm ngửa, xoay nửa vòng, đầu trên hướng về phía nam. Ghi các giá trị trung bình.
7. Vị trí C: lật úp điện thoại quanh trục dài của nó, để đầu trên vẫn hướng về phía bắc. Ghi các giá trị trung bình.
8. Nhấc điện thoại lên và làm lại A, B và C, tổng cộng ba lần.
9. Dời ghế đi \qty{2}{m} và làm lại các bước 3 đến 8.

::: safety
Chọn một chỗ xa xe cộ: bãi đỗ xe hay lề đường vừa làm sai số đọc, vừa nguy hiểm cho bạn. Đừng để điện thoại trên mặt đất ở nơi người ta đi bộ hay đi xe đạp. Vào ngày nóng, để điện thoại tránh nắng giữa các lần đọc, vì một chiếc điện thoại nóng sẽ tự tắt.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ mô hình tại Hà Nội vào đầu năm 2027, với $H = \qty{38.79}{\mu T}$, $Z = \qty{24.17}{\mu T}$ và $I = 31{,}93^\circ$ (@ex:crv-field-hanoi). Trường của sắt ở gần được cộng thêm, \qty{0.9}{\mu T} vào $H$ và \qty{-1.1}{\mu T} vào $Z$ tại chỗ 1, và \qty{0.1}{\mu T} và \qty{-0.1}{\mu T} tại chỗ 2. Mỗi số đọc có một độ lệch của điện thoại là $(2{,}1; -3{,}7; 4{,}4)$ tính bằng \unit{\mu T}, một góc xoay ngẫu nhiên quanh phương thẳng đứng cỡ $4^\circ$, một góc nghiêng ngẫu nhiên cỡ $1^\circ$, và nhiễu cỡ \qty{0.1}{\mu T}. Sau đó số đọc được làm tròn tới \qty{0.1}{\mu T}. Bạn hãy tự đo và dùng số liệu của chính mình.

Mỗi vị trí cho giá trị trung bình của ba số đọc của nó, cùng sai số chuẩn của giá trị trung bình, tính bằng \unit{\mu T}:

| Chỗ | $B_y$ ở A | $B_y$ ở B | $B_z$ ở A | $B_z$ ở C |
| --- | --- | --- | --- | --- |
| 1 | $35{,}73 \pm 0{,}09$ | $-43{,}20 \pm 0{,}36$ | $-19{,}03 \pm 0{,}13$ | $27{,}37 \pm 0{,}34$ |
| 2 | $34{,}97 \pm 0{,}35$ | $-42{,}60 \pm 0{,}31$ | $-19{,}63 \pm 0{,}38$ | $28{,}70 \pm 0{,}35$ |

*Các phần.* Ở A điện thoại đọc $H + o_y$ dọc theo $y$ và ở B nó đọc $-H + o_y$, với cùng độ lệch $o_y$. Vậy $H = (B_{y,\mathrm{A}} - B_{y,\mathrm{B}})/2$ và $o_y = (B_{y,\mathrm{A}} + B_{y,\mathrm{B}})/2$, và tương tự $Z = (B_{z,\mathrm{C}} - B_{z,\mathrm{A}})/2$. Tại chỗ 1, $H = (35{,}733 + 43{,}200)/2 = \qty{39.47}{\mu T}$ và $Z = (27{,}367 + 19{,}033)/2 = \qty{23.20}{\mu T}$, với các độ lệch $o_y = \qty{-3.73}{\mu T}$ và $o_z = \qty{4.17}{\mu T}$. Chỗ 2 cho các độ lệch \qty{-3.82}{\mu T} và \qty{4.53}{\mu T}. Độ lệch ở hai chỗ khớp nhau trong phạm vi sai số của các số đọc, đúng như mong đợi: độ lệch là của điện thoại, không phải của nơi đo.

*Các sai số.* Hai giá trị trung bình dùng cho mỗi phần độc lập với nhau. Vì thế sai số của $H$ bằng một nửa căn bậc hai của tổng bình phương hai sai số, $\sqrt{0{,}088^2 + 0{,}361^2}/2 = \qty{0.19}{\mu T}$, và $Z$ cũng tính như vậy. Sai số của $I = \arctan(Z/H)$ suy ra từ các đạo hàm riêng, $\sigma_I = \sqrt{H^2\sigma_Z^2 + Z^2\sigma_H^2}/(H^2 + Z^2)$ tính bằng radian, bằng $0{,}0040$ hay $0{,}23^\circ$ tại chỗ 1.

| | $H$ (\unit{\mu T}) | $Z$ (\unit{\mu T}) | $I$ |
| --- | --- | --- | --- |
| chỗ 1 | $39{,}47 \pm 0{,}19$ | $23{,}20 \pm 0{,}18$ | $30{,}45^\circ \pm 0{,}23^\circ$ |
| chỗ 2 | $38{,}78 \pm 0{,}23$ | $24{,}17 \pm 0{,}26$ | $31{,}93^\circ \pm 0{,}32^\circ$ |
| mô hình | $38{,}79$ | $24{,}17$ | $31{,}93^\circ$ |

::: figure fig:crv-lab-results {fig=f3-09-lab-results width=0.8}
Phần hướng xuống $Z$ theo phần nằm ngang $H$ từ các số đọc mô phỏng của @lab:crv-field-here, kèm theo sai số. Chỗ 2 là chấm đặc, chỗ 1 là chấm rỗng. Dấu chữ thập là Mô hình Từ trường Thế giới tại Hà Nội vào đầu năm 2027, và đường nét đứt là góc từ khuynh của mô hình, $31{,}93^\circ$.
:::

*Bài thực hành cho thấy gì.* Chỗ 2 khớp với mô hình trong phạm vi sai số ở cả ba con số. Chỗ 1 thì không: $H$ cao hơn \qty{0.68}{\mu T}, gấp 3,6 lần sai số của nó, $Z$ thấp hơn \qty{0.97}{\mu T}, gấp 5,4 lần sai số của nó, và $I$ thấp hơn $1{,}48^\circ$ (@fig:crv-lab-results). Xoay điện thoại khử được độ lệch của chính máy, nhưng không khử được một trường gắn với nơi đo. Vậy ở chỗ 1 có một vật nào đó sinh ra trường riêng, khoảng \qty{1.2}{\mu T}: ở đây là sắt ở gần. Đá trong vỏ Trái Đất không giải thích được điều này. Đá làm trường thay đổi tới vài trăm nanôtesla, phần mà mô hình bỏ qua [@chulliat2025], nhưng hai chỗ cách nhau \qty{2}{m} thì chịu ảnh hưởng của cùng một vùng đá. Đó là lí do của bước 9: khi hai chỗ không khớp nhau, ít nhất một chỗ có sắt ở gần.

Sai số chủ yếu là do điện thoại bị nghiêng. Nghiêng $1^\circ$ đã đưa \qty{0.42}{\mu T} của $Z$ vào $B_y$. Xoay lệch $4^\circ$ quanh phương thẳng đứng chỉ làm $B_y$ thay đổi $H(1 - \cos 4^\circ) = \qty{0.09}{\mu T}$. Lí do là bạn xoay máy tới chỗ $B_y$ lớn nhất, mà ở gần một cực đại thì xoay lệch một chút hầu như không làm thay đổi gì. Vậy hãy cẩn thận nhất ở việc kê máy cho thăng bằng.
