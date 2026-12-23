---
title: "Năng lượng tự do"
source: content/T1-thermal-physics/10-free-energies/index.md
source_hash: "ae6f0e7f"
translator: agent
reviewed_by: ""
---

::: figure fig:fre-opening {fig=t1-10-opening width=1}
Một viên pin kiềm AA bổ dọc, và năng lượng của phản ứng trong pin. Tới lúc pin kiệt, khoảng \qty{3}{g} kẽm của nó đã biến thành oxit. Phản ứng có \qty{13}{kJ} để cho đi. Bóng đèn nhận được \qty{11}{kJ} dưới dạng công điện, còn \qty{2}{kJ} làm pin ấm lên.
:::

Trong một chuyến cắm trại, chiếc đèn pin mỗi tối một mờ, rồi đêm cuối cùng thì tắt hẳn. Bạn tháo viên pin ra và ước lượng nó trên tay. Nó vẫn nặng như ngày mới mua. Không có gì rò ra ngoài, và electron nào rời đầu này cũng đã quay về ở đầu kia. Vậy mà rõ ràng có thứ gì đó đã dùng hết, vì một viên pin mới nặng đúng như thế làm đèn sáng ngay.

Thứ đã thay đổi là chất ở bên trong (@fig:fre-opening). Ở giữa viên pin mới là một khối gel chứa bột kẽm, quanh nó là một ống mangan đioxit màu đen. Trong lúc đèn sáng, kẽm lấy oxi của ống màu đen và biến thành kẽm oxit. Một nhà hoá học có thể cho chính hai loại bột ấy phản ứng trong một bình thép kín, không dây dẫn, không bóng đèn. Bình nóng lên và nhận trọn \qty{13}{kJ} dưới dạng nhiệt, không có công nào được sinh ra. Trong đèn pin, \qty{11}{kJ} trong số \qty{13}{kJ} ấy đến bóng đèn dưới dạng công.

Các chất lúc đầu giống nhau, lúc cuối cũng giống nhau. Năng lượng cũng bằng nhau. Một con đường chỉ dẫn tới hơi ấm, con đường kia thắp sáng căn lều của bạn. Vậy ta lấy được bao nhiêu phần năng lượng của một phản ứng dưới dạng công? Nguyên lí thứ nhất không trả lời được, vì nó coi nhiệt và công như nhau và chỉ đòi tổng phải đúng.

Nửa còn thiếu đã có ở Chương 8. Entropy sinh ra chút nào là mất công chút ấy, nên con đường tốt nhất là con đường không sinh ra entropy. Quanh ta gần như lúc nào cũng có một căn phòng với nhiệt độ không đổi, và không khí với áp suất không đổi. Trong một thế giới như vậy, cả quy tắc gói gọn vào một con số cho mỗi trạng thái. Công lấy được chính là phần giảm của con số ấy. Nó được gọi là năng lượng tự do. Năng lượng Helmholtz $F$ dùng khi nhiệt độ không đổi. Năng lượng Gibbs $G$ dùng khi cả nhiệt độ lẫn áp suất không đổi.

Chính các con số này trả lời một câu hỏi thứ hai. Năng lượng tự do giảm khi một việc tự nó xảy ra, và khi nó thấp nhất thì không còn gì xảy ra nữa. Vì thế nhà hoá học nhìn vào $G$ để biết một phản ứng có chạy được không, còn nhà địa chất nhìn vào nó để biết khoáng vật nào bền ở độ sâu nào.

Chương này bắt đầu với ba chiếc bình trong một căn phòng, và hỏi mỗi bình cho được bao nhiêu công. Từ câu trả lời ta có $F$, rồi $G$, rồi cả một gia đình bốn năng lượng đi cùng nhau. Các mục cuối trở lại với viên pin. Bạn tìm điện áp của pin từ một bảng năng lượng và so sánh pin nhiên liệu với động cơ. Sau đó bạn đếm số jun của một viên pin AA ngay ở nhà. Chương này dùng công của chất khí ở Chương 3, entanpi ở Chương 4 và công bị mất ở Chương 8.

## Mục tiêu

Học xong chương này, bạn có thể:

- tìm công lớn nhất mà một hệ sinh được trong căn phòng có nhiệt độ không đổi, và phần mà không khí bên ngoài lấy mất;
- định nghĩa năng lượng Helmholtz và năng lượng Gibbs, và nói được mỗi đại lượng đi với những biến nào;
- dùng $F$ cho công ở nhiệt độ không đổi, và dùng $G$ cho công ở nhiệt độ và áp suất không đổi;
- tìm trạng thái cân bằng như điểm thấp nhất của một năng lượng tự do;
- đổi một biến lấy một độ dốc bằng phép biến đổi Legendre;
- tìm điện áp của pin từ năng lượng Gibbs của phản ứng, và đo năng lượng của một viên pin AA.

## Bạn đã sẵn sàng chưa?

Hãy làm thử các câu này trước. Nếu sai câu nào, hãy đọc lại @sec:hwk-pv-work, @sec:cal-cp-cv, hoặc @sec:ent-changes và @sec:ent-increase.

::: check chk:fre-ready
1. Một mol khí lí tưởng nở từ từ tới thể tích gấp đôi ở nhiệt độ không đổi \qty{298}{K}. Tìm nhiệt lượng nó nhận, độ biến thiên nội năng và độ biến thiên entropy của nó.
2. Một quá trình trong căn phòng ở \qty{300}{K} sinh ra \qty{2.0}{J/K} entropy. Bao nhiêu công bị mất?
3. Một pit-tông đi ra và đẩy \qty{0.50}{L} không khí ở \qty{100}{kPa} ra chỗ khác. Không khí lấy mất bao nhiêu công?
4. Viết $\mathrm{d}U$ của một chất khí theo $T$, $S$, $p$ và $V$. Entanpi $H$ được định nghĩa thế nào?
5. Cho $f(x, y) = x^2y$. Tìm $\partial f/\partial x$ khi giữ $y$ và $\partial f/\partial y$ khi giữ $x$.
:::

## Dự đoán

Ba chiếc bình đặt trong một căn phòng ở \qty{20}{°C} (@fig:fre-predict). Bình (a) đựng \qty{1}{kg} nước ở \qty{40}{°C}. Bình (b) là một bình thép chứa \qty{10}{L} không khí, áp suất gấp 200 lần trong phòng, nhiệt độ bằng nhiệt độ phòng. Bình (c) cũng là bình thép ấy, nhưng đã được bơm hút sạch. Bạn được dùng máy móc nào tuỳ thích, chỉ không được dùng thêm gì ngoài căn phòng xung quanh. Hãy xếp ba bình theo công mà bạn lấy được từ mỗi bình. Bình rỗng có cho được chút công nào không? Hãy viết ra thứ tự và lí do của bạn. @sec:fre-available-work cho câu trả lời.

::: figure fig:fre-predict {fig=t1-10-predict width=1}
Ba chiếc bình trong căn phòng ở \qty{20}{°C}. (a) Một kilôgam nước ở \qty{40}{°C}. (b) Một bình \qty{10}{L} đầy không khí ở \qty{20}{°C} và \qty{200}{bar}. (c) Cũng bình ấy, bên trong không có gì.
:::
