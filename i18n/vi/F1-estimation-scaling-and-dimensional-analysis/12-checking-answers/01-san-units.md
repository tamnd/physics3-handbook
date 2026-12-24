---
title: Phép kiểm tra đơn vị
source: content/F1-estimation-scaling-and-dimensional-analysis/12-checking-answers/01-san-units.md
source_hash: "5bd19517"
translator: agent:f1
reviewed_by: ""
---

Chương 3 kiểm tra một phương trình bằng thứ nguyên của nó: mỗi số hạng phải có cùng thứ nguyên, nếu không phương trình sai (@sec:dim-homogeneity). **Phép kiểm tra đơn vị** đi thêm một bước. Nó hỏi đơn vị của mỗi con số trong mỗi dòng của một phép tính, không chỉ thứ nguyên của nó. Một pound-lực giây và một niutơn giây đều là xung lượng, với thứ nguyên $\mathsf{M}\mathsf{L}\mathsf{T}^{-1}$. Một con số theo đơn vị này mà đọc theo đơn vị kia thì qua được phép kiểm tra thứ nguyên mà vẫn sai một hệ số 4,45. Mục này trình bày hai lỗi như vậy và thói quen bắt được chúng.

## Một con số không có đơn vị

Các động cơ đẩy của tàu Mars Climate Orbiter thỉnh thoảng được đốt, để giảm tải cho các bánh xe giữ hướng của tàu. Mỗi lần đốt cho tàu một cú đẩy nhỏ, và các nhà dẫn đường cần xung lượng của nó để dự đoán quỹ đạo. Một chương trình ở mặt đất, tên là Small Forces, tính xung lượng của mỗi lần đốt và ghi nó vào một tệp. Giao diện giữa các chương trình nói rằng tệp chứa niutơn giây. Chương trình lại ghi pound-lực giây. Phần mềm dẫn đường đọc các con số theo niutơn giây, và vì thế nó coi mỗi cú đẩy nhỏ hơn thực tế 4,45 lần [@mcomib1999].

Tệp chứa các con số mà không có đơn vị, và cả hai chương trình đều chạy đúng như đã viết. @fig:san-chain cho thấy chuỗi và bước mà hệ số bị mất. Mỗi cú đẩy nhỏ, và sai số của mỗi cú đẩy cũng nhỏ. Nhưng các nhà dẫn đường cộng các cú đẩy của nhiều tháng, và sai số của quỹ đạo tăng lên sau mỗi cú. Vào ngày cuối, điểm thấp nhất dự đoán là 110 km, còn điểm thật là 57 km (@fig:san-opening).

::: figure fig:san-chain {fig=f1-12-chain width=1}
Chuỗi xung lượng của một lần đốt động cơ đẩy của tàu Mars Climate Orbiter, theo báo cáo của hội đồng [@mcomib1999]. Chương trình Small Forces ghi mỗi xung lượng theo pound-lực giây vào một tệp không có đơn vị. Giao diện đòi niutơn giây, và phần mềm dẫn đường đọc tệp theo cách đó. Bước mà hệ số 4,45 bị mất có màu nhấn.
:::

Một pound-lực là trọng lượng của một khối lượng một pound ở gia tốc trọng trường chuẩn, $\qty{0.45359237}{kg} \times \const{g_n} = \qty{4.448}{N}$. Vậy $1\ \mathrm{lbf\,s} = \qty{4.448}{N.s}$, và một con số theo pound-lực giây mà đọc theo niutơn giây thì nhỏ đi đúng hệ số này.

::: example ex:san-impulse (Một cú đẩy nhỏ đọc sai đơn vị)
Một động cơ đẩy cho một con tàu 600 kg một xung lượng $1.00\ \mathrm{lbf\,s}$. Phần mềm dẫn đường đọc con số theo niutơn giây. Tìm độ thay đổi tốc độ mà phần mềm chờ đợi và độ thay đổi thật. Sau 30 ngày, vị trí dự đoán và vị trí thật cách nhau bao xa, nếu không có gì khác thay đổi?

*Độ thay đổi thật.* $J = 1.00\ \mathrm{lbf\,s} \times \qty{4.448}{N.s}/(1\ \mathrm{lbf\,s}) = \qty{4.448}{N.s}$, nên $\Delta v = J/m = \qty{4.448}{N.s}/\qty{600}{kg} = \qty{7.41}{mm/s}$.

*Độ thay đổi mà phần mềm chờ đợi.* $\qty{1.00}{N.s}/\qty{600}{kg} = \qty{1.67}{mm/s}$. Hiệu số là $\qty{5.75}{mm/s}$.

*Sau 30 ngày.* 30 ngày là $\qty{2.59e6}{s}$, nên hai vị trí trôi xa nhau $\qty{5.75e-3}{m/s} \times \qty{2.59e6}{s} = \qty{14.9}{km}$.

*Kiểm tra.* Đơn vị: mét trên giây nhân giây là mét. Một cú đẩy vài milimét mỗi giây, sai trong một tháng, làm con tàu lệch đi hàng kilômét. Tàu đã bay chín tháng, từ tháng 12 năm 1998 đến tháng 9 năm 1999 [@mcomib1999], và nhiều cú đẩy như vậy cộng dồn lại.
:::

Quỹ đạo thật do lực hấp dẫn quyết định, và độ trôi không tăng đúng tỉ lệ với thời gian. Nhưng @ex:san-impulse cho bậc độ lớn: một sai số nhỏ không bao giờ được sửa sẽ trở thành một sai số lớn.

## Kilôgam và pound nhiên liệu

Ngày 23 tháng 7 năm 1983, một chiếc Boeing 767 của Air Canada rời Montreal đi Edmonton, có dừng ở Ottawa. Đồng hồ nhiên liệu của nó không hoạt động, nên tổ bay và thợ máy đo nhiên liệu trong các bình bằng que nhúng, cho kết quả theo lít. Chiếc 767 mới có trong đội bay, và nó tính nhiên liệu theo kilôgam. Phần lớn các máy bay khác của hãng tính theo pound. Tổ bay phải đổi lít ra kilôgam, tìm lượng nhiên liệu cần đổ thêm, rồi đổi lượng đó lại ra lít cho xe chở nhiên liệu [@lockwood1985]. @fig:san-gimli cho thấy họ tìm ra gì và trong bình thực sự có gì.

::: example ex:san-gimli (Nhiên liệu của Gimli Glider)
Que nhúng cho 7682 L trong các bình. Kế hoạch bay đòi ít nhất 22 300 kg nhiên liệu. Tổ bay được báo rằng nhiên liệu có "tỉ trọng" 1,77. Hãy làm lại phép tính của họ với đơn vị.

*Điều đã làm.* $7682 \times 1.77 = 13\,597$. Số này được coi là số kilôgam trên máy bay. Cần đổ thêm $22\,300 - 13\,597 = 8703$ kilôgam, và đã đổ thêm $8703/1.77 = 4916$ lít [@lockwood1985].

*Với đơn vị.* Hệ số 1,77 là khối lượng của một lít nhiên liệu tính bằng pound, $1.77\ \mathrm{lb/L}$. Vậy
$$ 7682\ \mathrm{L} \times 1.77\ \frac{\mathrm{lb}}{\mathrm{L}} = 13\,597\ \mathrm{lb} . $$
Dòng tiếp theo, $22\,300\ \mathrm{kg} - 13\,597\ \mathrm{lb}$, lấy kilôgam trừ pound. Phép kiểm tra đơn vị dừng ở đây. Hãy đổi trước, với $2.2\ \mathrm{lb} = 1\ \mathrm{kg}$ như trong báo cáo: $13\,597\ \mathrm{lb} = 6180$ kg trên máy bay. Mỗi lít nhiên liệu có $1.77/2.2 = 0.805$ kg. Máy bay cần thêm $16\,120$ kg, tức $16\,120/0.805 = 20\,036$ L.

*Trong bình thực sự có gì.* $7682 + 4916 = 12\,598$ L, tức $12\,598 \times 0.805 = \qty{10140}{kg}$. Đó là 0,45 của 22 300 kg trong kế hoạch, và $0.45 = 1/2.2$.

*Kiểm tra.* Tổ bay làm đúng từng phép tính. 22 300 "kg" trên máy bay của họ là 22 300 lb, nên sai số là tỉ số của hai đơn vị, 2,2.
:::

::: figure fig:san-gimli {fig=f1-12-gimli width=0.8}
Nhiên liệu của chiếc Boeing 767 của Air Canada khi nó rời Montreal ngày 23 tháng 7 năm 1983, theo báo cáo của hội đồng điều tra [@lockwood1985]. Cột thứ nhất là mức tối thiểu của kế hoạch bay, 22 300 kg. Cột thứ hai là nhiên liệu trên máy bay như tổ bay đã tính, theo pound. Cột thứ ba là cùng lượng nhiên liệu đó theo kilôgam, 10 140 kg.
:::

Ở Ottawa tổ bay đo và tính lại, với cùng hệ số, và lỗi vẫn còn. Trên Red Lake, Ontario, khoảng nửa đường tới Edmonton, cả hai động cơ tắt. Cơ trưởng lượn chiếc máy bay tới một căn cứ không quân bỏ hoang ở Gimli, Manitoba, và hạ cánh ở đó. Không ai thiệt mạng [@lockwood1985].

## Đổi đơn vị ngay từ đầu

Hai lỗi có cùng dạng. Một con số đi từ người này hay chương trình này sang người khác hay chương trình khác, và đơn vị của nó bị bỏ lại. Thói quen bắt được chúng có ba phần.

- Viết mọi con số cùng với đơn vị của nó, trong mọi dòng, và để các đơn vị triệt tiêu khi các con số nhân với nhau.
- Đổi mọi dữ liệu vào ra một hệ, hệ SI, trước khi phép tính bắt đầu. Khi đó một tổng của pound và kilôgam không bao giờ xuất hiện.
- Kiểm tra đơn vị của kết quả trước khi nhìn con số của nó.

Phần thứ ba làm nhanh. Nếu một tốc độ ra đơn vị $\mathrm{m^{2}/s}$, hay một khối lượng ra kg·m, thì có một bước sai, và bạn biết điều đó trước khi kiểm tra các phép tính số. Một đơn vị đúng không chứng minh rằng kết quả đúng. Đơn vị lbf s của con tàu có thứ nguyên đúng và đơn vị sai. Hai mục tiếp theo cho các phép kiểm tra thuộc loại khác.

::: check chk:san-units
1. Viết 50 lbf s theo niutơn giây.
2. Một ô tô dùng 7,0 L xăng cho mỗi 100 km, và một người lái xe viết mức tiêu thụ của nó là $7.0/100 = 0.070$. Hãy cho con số này đơn vị của nó, và nói một người đọc muốn có km/L sẽ hiểu sai điều gì.
3. Vì sao lỗi của tàu Mars Climate Orbiter qua được phép kiểm tra thứ nguyên của Chương 3?
:::
