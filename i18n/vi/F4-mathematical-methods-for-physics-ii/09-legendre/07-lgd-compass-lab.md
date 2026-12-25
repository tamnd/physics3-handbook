---
title: "Thực hành: từ trường tại nhà so với IGRF"
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/07-lgd-compass-lab.md
source_hash: "9bdb89ba"
translator: agent
reviewed_by: ""
---

Điện thoại có một con chip từ kế đo từ trường theo ba trục, và ứng dụng la bàn được xây trên con chip ấy. Vì vậy điện thoại có thể kiểm tra @eq:lgd-igrf ngay tại chỗ bạn ở. Ví dụ ở đây là Hà Nội: mô hình cho từ trường \qty{45.7}{\mu T}, còn riêng lưỡng cực cho \qty{31.4}{\mu T}. Hai số này thấp hơn các giá trị ở @sec:lgd-earth \qty{0.1}{\mu T}, vì bài thực hành đặt thành phố trên Trái Đất dẹt thật, còn các bản đồ đặt nó trên một mặt cầu. Điện thoại đo chính xác tới cỡ một micrôtesla thì phân biệt được hai giá trị này.

## Mô hình tại chỗ đo

Hà Nội nằm ở \qty{21.03}{°} vĩ bắc, \qty{105.85}{°} kinh đông. Với một ngày cuối năm 2026, các hệ số của năm 2025 thay đổi bằng tốc độ biến đổi của chúng nhân với $1{,}9$ năm. Khi đó @eq:lgd-igrf tới bậc 13 cho, tại thời điểm 2026,9,
$$ X = \qty{38.77}{\mu T} , \qquad Y = \qty{-1.17}{\mu T} , \qquad Z = \qty{24.17}{\mu T} , $$ {#eq:lgd-lab-model}
nên $H = \qty{38.79}{\mu T}$, $F = \qty{45.70}{\mu T}$, $D = \qty{-1.73}{°}$ và $I = \qty{31.93}{°}$. Các giá trị này tính trên hình dạng dẹt thật của Trái Đất, ở độ cao của thành phố. Trên mặt cầu $r = a$ của các bản đồ, $Z$ sẽ lớn hơn \qty{0.35}{\mu T}. Phần lớn chênh lệch đến từ vĩ độ. Góc tại tâm Trái Đất nhỏ hơn vĩ độ trên bản đồ \qty{0.13}{°}, và ở đây $Z$ tăng nhanh theo vĩ độ.

Điện thoại đo từ trường theo các trục của chính nó (@fig:lgd-lab-setup). Cầm điện thoại thẳng đứng trước mặt. Khi đó $x$ chỉ về mép phải màn hình, $y$ chỉ lên mép trên, và $z$ chỉ ra khỏi màn hình về phía bạn. Khi nằm phẳng, màn hình ngửa lên và mép trên hướng bắc, điện thoại đọc được $(Y, X, -Z)$. Con chip còn cộng thêm một độ lệch riêng. Nam châm và các chi tiết thép trong máy, cùng phép hiệu chuẩn của hệ thống, để lại vài micrôtesla trên mỗi trục. Độ lệch này di chuyển theo điện thoại.

Ba tư thế khử được độ lệch. Ở A, điện thoại nằm ngửa với mép trên hướng bắc. Ở B, nó được xoay nửa vòng tại chỗ, mép trên hướng nam. Số đo $x$ và $y$ đổi dấu, còn độ lệch giữ nguyên. Ở C, nó nằm úp với mép trên hướng bắc, nên $x$ và $z$ đổi dấu. Khi đó
$$ X = \tfrac{1}{2}(y_\mathrm{A} - y_\mathrm{B}) , \qquad Y = \tfrac{1}{2}(x_\mathrm{A} - x_\mathrm{B}) , \qquad Z = \tfrac{1}{2}(z_\mathrm{C} - z_\mathrm{A}) , $$ {#eq:lgd-lab-flips}
và các nửa tổng cho độ lệch.

## Bài thực hành

::: lab lab:lgd-home-field (Từ trường tại nhà so với mô hình) {kind=home kit=phone}
*Mục tiêu.* Đo ba thành phần của từ trường Trái Đất tại một chỗ bằng điện thoại, sau khi khử độ lệch của con chip. So sánh $F$, $H$, $Z$ và $I$ với @eq:lgd-lab-model, hoặc với mô hình tại chỗ bạn ở.

*Dụng cụ.* Một điện thoại có phyphox [@staacks2018] hoặc ứng dụng khác hiện và ghi được ba số đọc của từ kế theo micrôtesla. Một ghế đẩu gỗ hoặc bàn nhựa, một tấm ván phẳng cứng dài chừng \qty{30}{cm}, và một cây thước hoặc quyển sách có cạnh thẳng. Một bản đồ trên điện thoại hay máy tính có vẽ một con phố hoặc bức tường thẳng gần bạn.

*Lắp đặt.* Làm ngoài trời, trong công viên hay sân, cách ô tô, xe máy, cổng sắt và cột đèn ít nhất \qty{5}{m}. Sàn và tường bê tông cốt thép, bàn thép và lò sưởi làm cong từ trường trong nhà tới vài micrôtesla. Tháo điện thoại khỏi mọi ốp lưng có nam châm, tấm kim loại hay chân đế. Đặt tấm ván lên ghế, và dán thước dọc một cạnh ván làm thanh chặn (@fig:lgd-lab-setup). Xoay tấm ván tới khi thanh chặn nằm theo hướng bắc nam. Hãy căn nó theo một con phố hay bức tường thẳng mà bạn đọc được hướng trên bản đồ; cách này chính xác tới chừng \qty{2}{°}. Đừng dùng la bàn của điện thoại, vì nó đọc chính từ kế mà bạn muốn kiểm tra.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn. Từ trường tại chỗ bạn ở sẽ gần mô hình hơn hay gần lưỡng cực của @ex:lgd-earth-dipole hơn?
2. Đặt điện thoại lên tấm ván, cạnh dài áp vào thanh chặn. Nếu camera lồi ra ở mặt sau, hãy kê điện thoại lên một tấm bìa khoét lỗ cho camera. Dùng gia tốc kế kiểm tra rằng thành phần trọng lực dọc $x$ và $y$ đều dưới \qty{0.17}{m/s^2}. Như thế độ nghiêng dưới \qty{1}{°}.
3. Tư thế A: màn hình ngửa, mép trên hướng bắc. Ghi trong \qty{10}{s}, tay để xa máy, và ghi lại trung bình của $x$, $y$ và $z$.
4. Tư thế B: xoay điện thoại nửa vòng, vẫn áp vào thanh chặn, màn hình ngửa và mép trên hướng nam. Ghi và chép lại các trung bình.
5. Tư thế C: lật điện thoại quanh cạnh dài, màn hình úp và mép trên hướng bắc, vẫn áp vào thanh chặn. Ghi và chép lại các trung bình.
6. Dời tấm ván sang một bên \qty{30}{cm} và đo lại tư thế A. Nếu số đọc đổi quá \qty{0.5}{\mu T}, có vật gì gần đó làm cong từ trường: hãy dời xa nó hơn.
7. Tính $X$, $Y$ và $Z$ bằng @eq:lgd-lab-flips, rồi từ đó tính $H$, $F$, $D$ và $I$.

::: safety
Chọn chỗ tránh xa xe cộ, và đừng đứng giữa đường để ngắm tấm ván.
:::
:::

::: figure fig:lgd-lab-setup {fig=f4-09-lab-setup width=1}
Cách bố trí bài thực hành, nhìn từ trên xuống. (a) Điện thoại nằm phẳng trên tấm ván, với cây thước làm thanh chặn dọc đường bắc nam. Các trục của nó là $x$ về mép phải, $y$ lên mép trên và $z$ ra khỏi màn hình. (b) Ba tư thế: A màn hình ngửa với mép trên hướng bắc, B xoay nửa vòng, C lật úp. Các dấu cho biết số đọc nào đổi giữa các tư thế.
:::

## Kết quả

Trang này không có bộ dữ liệu đo thật. Các số đọc dưới đây là một mẫu dựng từ mô hình, với độ lệch của con chip là $(3{,}0; -1{,}5; 4{,}7)$ tính bằng micrôtesla. Chúng cũng mang một độ nghiêng và một nhiễu cỡ như một lần đo thật gặp phải. Lần đo thật sẽ cho số của riêng nó.

| Tư thế | $x$ ($\unit{\mu T}$) | $y$ ($\unit{\mu T}$) | $z$ ($\unit{\mu T}$) |
| --- | --- | --- | --- |
| A, màn hình ngửa, mép trên hướng bắc | 2,0 | 36,7 | -20,2 |
| B, màn hình ngửa, mép trên hướng nam | 4,0 | -39,7 | -20,0 |
| C, màn hình úp, mép trên hướng bắc | 4,2 | 36,5 | 29,6 |

@eq:lgd-lab-flips cho $X = \qty{38.2}{\mu T}$, $Y = \qty{-1.0}{\mu T}$ và $Z = \qty{24.9}{\mu T}$. Vậy $H = \qty{38.21}{\mu T}$, $F = \qty{45.61}{\mu T}$, $I = \qty{33.09}{°}$ và $D = \qty{-1.5}{°}$. Các nửa tổng trả lại độ lệch $(3{,}0; -1{,}5; 4{,}7)$. Số đo của C theo $x$ và $y$, $4{,}2$ và $36{,}5$, kiểm tra hai tư thế kia: chúng phải bằng $-Y + 3{,}0 = 4{,}0$ và $X - 1{,}5 = 36{,}7$.

Độ lớn khớp với mô hình tới \qty{0.09}{\mu T}, tức \qty{0.2}{\%} (@fig:lgd-lab-result). Các thành phần khớp kém hơn: $H$ thấp \qty{0.58}{\mu T} và $Z$ cao \qty{0.73}{\mu T}, nên độ từ khuynh cao \qty{1.2}{°}. Riêng lưỡng cực sẽ cho $F = \qty{31.4}{\mu T}$ và $I = \qty{22.5}{°}$, vượt xa các chênh lệch này.

::: figure fig:lgd-lab-result {fig=f4-09-lab-result width=0.8}
Từ trường tại Hà Nội tính từ các số đọc mẫu của bài thực hành, không phải từ một phép đo, so với mô hình. Với $H$, $Z$ và $F$, chấm là mẫu đo, kèm thanh sai số \qty{0.7}{\mu T}. Dấu màu nhấn là IGRF-14 tới bậc 13 tại thời điểm 2026,9, còn dấu rỗng là riêng lưỡng cực. Điện thoại nhận ra các bậc cao: lưỡng cực lệch $F$ tới \qty{14.3}{\mu T}.
:::

## Bài thực hành cho thấy gì

Vì sao $F$ khớp tốt hơn các thành phần của nó? Tấm ván nghiêng thì hệ trục của điện thoại quay theo, và phép quay giữ nguyên độ dài của vectơ. Do đó độ nghiêng \qty{1}{°} dịch $H$ và $Z$ tới $F\sin\qty{1}{°} = \qty{0.8}{\mu T}$ theo hai chiều ngược nhau, nhưng không đổi $F$. Mẫu đo có đúng dạng này: $H$ thấp và $Z$ cao, còn $F$ đúng. Đường hướng bắc hoàn toàn không đi vào $H$, $Z$ hay $F$. Nó chỉ đi vào $D$, và ở đó sai \qty{2}{°} trong đường ngắm là sai \qty{2}{°} trong $D$. Mô hình cho $D$ bằng \qty{-1.73}{°}, nằm trong sai số ấy, nên cách bố trí này không đo được độ lệch từ của Hà Nội.

Các phép lật không khử được mọi thứ. Chúng khử độ lệch quay theo điện thoại, nhưng không khử sai số thang đo của con chip. Thang lệch \qty{1}{\%} làm $F$ dịch \qty{0.46}{\mu T}, và chỉ một từ trường đã biết mới tìm ra nó. Hệ thống cũng có thể đổi phép hiệu chuẩn trong lúc điện thoại xoay, nên số đọc nào nhảy giữa các tư thế thì nên đo lại. Mặt đất góp thêm từ trường nhỏ của riêng nó. Đá và ống chôn dưới đất cho vài trăm nanôtesla ở hầu hết mọi nơi, từ những bậc cao hơn 13 nhiều. Điện thoại chính xác tới một micrôtesla kiểm tra được mô hình tới bậc 13. Nó cho thấy rõ từ trường Trái Đất không phải là một lưỡng cực.

::: check chk:lgd-compass-lab
1. Ở tư thế A một điện thoại đọc $y = \qty{30.0}{\mu T}$, ở B nó đọc $y = \qty{-34.0}{\mu T}$. Tìm $X$ và độ lệch theo $y$.
2. Vì sao tấm ván nghiêng làm đổi $H$ và $Z$ nhưng không đổi $F$?
3. Vì sao không được dùng ứng dụng la bàn để ngắm tấm ván?
:::
