---
title: Động cơ thật và nhà máy điện
source: content/T1-thermal-physics/06-engines/05-eng-real.md
source_hash: "5296c9da"
translator: agent
reviewed_by: ""
---

Các nhà máy điện thật tới gần giới hạn Carnot đến đâu? Các nhà máy điện than ở @ex:eng-steam-limit đạt khoảng một nửa giới hạn ấy. Mục này xem xét các nhà máy điện của cả một nước, tìm ra một giới hạn thứ hai khớp với chúng hơn, và chỉ ra cách nhà máy điện khí đạt gần một nửa.

## Hiệu suất của các nhà máy điện trong một nước

Mỗi năm, Cơ quan Thông tin Năng lượng Hoa Kì (EIA) công bố *suất tiêu hao nhiệt* của các nhà máy điện nước này [@eia2025]. Đó là nhiệt lượng của nhiên liệu, tính bằng Btu, mà nhà máy đốt cho mỗi kilôoát giờ điện năng nó phát ra. Một kilôoát giờ bằng 3412,14 Btu, nên hiệu suất bằng 3412,14 chia cho suất tiêu hao nhiệt. EIA tính nhiệt lượng của nhiên liệu khi hơi nước trong khói đã ngưng lại, nên con số này có thể lớn hơn tới một phần mười so với nhiệt lượng mà nhà máy dùng được.

| Loại nhà máy | Suất tiêu hao nhiệt (Btu mỗi kW.h) | Hiệu suất |
| --- | --- | --- |
| Than, tuabin hơi | 10040 | 0,340 |
| Khí thiên nhiên, tuabin hơi | 10293 | 0,332 |
| Khí thiên nhiên, tuabin khí | 10975 | 0,311 |
| Khí thiên nhiên, động cơ đốt trong | 8853 | 0,385 |
| Khí thiên nhiên, chu trình hỗn hợp | 7535 | 0,453 |
| Hạt nhân, tuabin hơi | 10443 | 0,327 |

Bảng cho giá trị trung bình của mỗi loại nhà máy năm 2025, lấy từ các lần thử ở đầy tải [@eia2025]. @fig:eng-stations a cho thấy các con số này hầu như không đổi từ 2015 đến 2025. Nhà máy tuabin hơi, dù đốt nhiên liệu gì, đều ở gần một phần ba. Các nhà máy điện khí chu trình hỗn hợp nổi bật ở gần 0,45, và tăng từ 0,446 lên 0,453 trong mười năm ấy.

::: figure fig:eng-stations {fig=t1-06-stations width=1}
(a) Hiệu suất của các nhà máy điện Hoa Kì từ 2015 đến 2025, tính từ suất tiêu hao nhiệt đo khi thử [@eia2025]. Gồm nhà máy điện khí chu trình hỗn hợp, nhà máy tuabin hơi chạy than và chạy hạt nhân, và tuabin khí. (b) Ba nhà máy ở @tbl:eng-ca: giới hạn Carnot, hiệu suất ở công suất lớn nhất $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$, và hiệu suất đo được [@curzon1975].
:::

Vì sao nhà máy điện hạt nhân kém hơn nhà máy điện than? Hơi nước của chúng nguội hơn. Nước trong phần lớn lò phản ứng phải giữ ở thể lỏng dưới áp suất cao, và điều đó giữ hơi nước ở gần \qty{300}{°C}, so với khoảng \qty{550}{°C} ở nhà máy điện than (@tbl:eng-ca). Theo @eq:eng-carnot, $T_\mathrm{h}$ thấp hơn cho giới hạn Carnot thấp hơn, và nhà máy thật giảm theo giới hạn của nó.

## Giới hạn cho động cơ phải sinh công suất

Động cơ Carnot nhận nhiệt khi khí của nó ở đúng nhiệt độ của nguồn nóng. Khi không có độ chênh nhiệt độ, nhiệt chảy chậm vô cùng. Vậy động cơ Carnot cho hiệu suất cao ở công suất bằng không, và chẳng ai chế tạo nó. Nhà máy thật phải để nhiệt chảy nhanh qua một độ chênh nhiệt độ, và độ chênh ấy làm giảm hiệu suất.

Xét thái cực ngược lại. Nếu khí của động cơ ở nhiệt độ của nguồn lạnh, nhiệt sẽ chảy vào nhanh, nhưng động cơ chạy giữa hai nhiệt độ bằng nhau và không sinh công. Giữa hai thái cực có một công suất lớn nhất. Năm 1975, Curzon và Ahlborn xét một động cơ lí tưởng bên trong, có nhiệt chảy vào và chảy ra với tốc độ tỉ lệ với độ chênh nhiệt độ. Hai ông tìm ra hiệu suất của nó ở điểm ấy [@curzon1975]:
$$ \eta_\mathrm{CA} = 1 - \sqrt{\frac{T_\mathrm{c}}{T_\mathrm{h}}} . $$ {#eq:eng-ca}
@exr:eng-ca-derive dẫn bạn qua phép suy ra công thức này. Cũng như hiệu suất Carnot, kết quả chỉ phụ thuộc vào hai nhiệt độ.

| Nhà máy | $T_\mathrm{c}$ | $T_\mathrm{h}$ | $\eta_\mathrm{C}$ | $\eta_\mathrm{CA}$ | Đo được |
| --- | --- | --- | --- | --- | --- |
| West Thurrock, than (Anh) | \qty{25}{°C} | \qty{565}{°C} | 0,644 | 0,404 | 0,36 |
| CANDU, hạt nhân (Canada) | \qty{25}{°C} | \qty{300}{°C} | 0,480 | 0,279 | 0,30 |
| Larderello, địa nhiệt (Ý) | \qty{80}{°C} | \qty{250}{°C} | 0,325 | 0,178 | 0,16 |

: Ba nhà máy điện của thập niên 1970: nhiệt độ và hiệu suất của chúng, theo bài báo của Curzon và Ahlborn [@curzon1975]. Hai giới hạn tính từ @eq:eng-carnot và @eq:eng-ca, với nhiệt độ tính bằng kelvin. {#tbl:eng-ca}

Các hiệu suất đo được nằm thấp hơn nhiều so với giới hạn Carnot và gần với $\eta_\mathrm{CA}$ (@fig:eng-stations b). Mô hình rất đơn giản, và nhà máy thật không được thiết kế chỉ để đạt công suất lớn nhất, nên việc khớp sát một phần là nhờ may mắn. Thế nhưng bài học vẫn đúng. Động cơ phải cung cấp công suất thì không thể có hiệu suất Carnot, và căn bậc hai cho một ước đoán khá tốt về hiệu suất nó đạt được.

::: example ex:eng-ca (Hiệu suất của nhà máy ở công suất lớn nhất)
Tìm hiệu suất Curzon-Ahlborn của nhà máy ở @ex:eng-steam-limit, với hơi nước ở \qty{820}{K} và nước sông ở \qty{290}{K}.

*Giải.* Theo @eq:eng-ca, $\eta_\mathrm{CA} = 1 - \sqrt{290/820} = 1 - \sqrt{0{,}354} = 1 - 0{,}595 = 0{,}405$.

*Kiểm tra.* Giới hạn Carnot là 0,646. Các nhà máy điện than ở Hoa Kì đạt 0,34 [@eia2025], thấp hơn $\eta_\mathrm{CA}$ một chút, giống như West Thurrock và Larderello ở @tbl:eng-ca.
:::

## Chu trình hỗn hợp

Tuabin khí đốt nhiên liệu ở nhiệt độ cao hơn nhiều so với mức nồi hơi chịu được. Nó nén không khí, đốt khí đốt trong đó và để khí nóng đẩy các cánh tuabin. Khí ra khỏi tuabin vẫn còn nóng vài trăm độ C. Vì thế tuabin khí chạy riêng phí nhiều nhiệt lượng, và bảng chỉ cho nó 0,311.

Chu trình hỗn hợp tận dụng khí xả nóng ấy. Khí xả tạo hơi nước cho một động cơ thứ hai là tuabin hơi, và tuabin hơi nhả nhiệt vào sông hay không khí. Gọi hiệu suất của tuabin khí là $\eta_1$. Nó biến $\eta_1 Q_\mathrm{h}$ thành công và chuyển $(1 - \eta_1)Q_\mathrm{h}$ sang chu trình hơi nước. Chu trình ấy biến một phần $\eta_2$ của nhiệt lượng này thành công. Hai công cộng lại, nên hiệu suất của cả cặp là
$$ \eta = \eta_1 + \eta_2\,(1 - \eta_1) . $$ {#eq:eng-combined}
Tuabin khí với $\eta_1 = 0{,}35$ và chu trình hơi nước với $\eta_2 = 0{,}30$ cho $0{,}35 + 0{,}30 \times 0{,}65 = 0{,}545$, cao hơn từng cái. Cặp này chạy giữa ngọn lửa của tuabin khí và nước lạnh của chu trình hơi nước, nên giới hạn Carnot của nó cao hơn giới hạn của từng động cơ riêng lẻ. Giá trị trung bình 0,453 của EIA thấp hơn, vì nó gồm cả những nhà máy cũ, và tính cả phần nhiệt của hơi nước trong khói mà không nhà máy nào dùng được.

::: check chk:eng-real
1. Một nhà máy có suất tiêu hao nhiệt 9000 Btu cho mỗi kilôoát giờ. Tìm hiệu suất của nó.
2. Tìm hiệu suất Carnot và hiệu suất Curzon-Ahlborn giữa \qty{900}{K} và \qty{300}{K}.
3. Tuabin khí với $\eta_1 = 0{,}40$ cấp nhiệt cho chu trình hơi nước với $\eta_2 = 0{,}35$. Tìm hiệu suất của cả cặp.
4. Vì sao động cơ Carnot không sinh công suất?
:::
