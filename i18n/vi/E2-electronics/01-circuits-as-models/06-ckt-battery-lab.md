---
title: "Thực hành: mô hình Thévenin của một cục pin và của một chiếc hộp"
source: content/E2-electronics/01-circuits-as-models/06-ckt-battery-lab.md
source_hash: "1fb0bb7e"
translator: agent
reviewed_by: ""
---

Phần mở đầu của chương này cho thấy một cục pin 9 V có số chỉ nằm trên một đường thẳng khi tải tăng dần. Những số chỉ đó là mô phỏng. Trong bài thực hành này, bạn tự đo chúng với một cục pin, một đồng hồ vạn năng và năm điện trở. Bạn khớp đường thẳng để tìm $\mathcal{E}$ và $r$, xem mô hình đúng được bao lâu, rồi tìm mạch tương đương của một chiếc hộp do một người bạn đóng kín mà không cần mở nó ra.

::: lab lab:ckt-battery-thevenin (Mạch tương đương Thévenin của một cục pin và của một chiếc hộp kín) {kind=home kit=maker}
*Mục tiêu.* Đo hiệu điện thế giữa hai cực của một cục pin 9 V với năm tải, kiểm tra xem các điểm có nằm trên một đường thẳng không, và tìm suất điện động cùng điện trở trong. Sau đó tìm mạch tương đương Thévenin của một chiếc hộp kín từ hai tải, và kiểm tra nó bằng tải thứ ba.

*Dụng cụ.* Một cục pin kiềm 9 V còn mới và một đầu kẹp pin có hai dây. Đồng hồ vạn năng trong bộ dụng cụ. Các điện trở $\qty{1.0}{kΩ}$ và $\qty{470}{Ω}$ loại $\qty{0.25}{W}$, và các điện trở $\qty{220}{Ω}$, $\qty{100}{Ω}$ và $\qty{47}{Ω}$ loại $\qty{2}{W}$. Một bảng cắm, dây nối, và một nút bấm chịu được từ $\qty{0.5}{A}$ trở lên để đóng tải: với tải $\qty{47}{Ω}$, dòng điện lên gần $\qty{0.2}{A}$, trong khi các nút bấm nhỏ bán kèm bảng cắm thường chỉ chịu được khoảng $\qty{50}{mA}$. Cũng có thể dùng một dây nối, cắm vào rồi rút ra bằng tay. Một chiếc đồng hồ có kim giây. Cho phần đo chiếc hộp: một chiếc hộp do một người bạn làm, gồm một cục pin 9 V thứ hai và hai đến bốn điện trở từ $\qty{1}{kΩ}$ trở lên, đóng kín trong một hộp nhỏ, chỉ để hai cực ra ngoài.

*Lắp đặt.* @fig:ckt-lab-setup cho thấy mạch điện.

1. Khi chưa nối pin, đo từng điện trở bằng thang ôm của đồng hồ và ghi lại giá trị. Một điện trở ghi $\qty{47}{Ω}$ với dung sai 5 % có thể có giá trị bất kì từ $\qty{44.7}{Ω}$ đến $\qty{49.4}{Ω}$, và sai lệch này đi thẳng vào $r$.
2. Lắp đầu kẹp vào pin và cắm hai dây của nó vào hai hàng của bảng cắm. Nối đồng hồ, ở thang điện áp một chiều, qua hai hàng này. Để nguyên nó ở đó suốt bài thực hành.
3. Cắm điện trở tải từ hàng dương sang một hàng trống, và chỉ nối hàng đó với hàng âm bằng nút bấm hoặc dây nối trong lúc đọc số.

::: figure fig:ckt-lab-setup {fig=e2-01-lab-setup width=1}
Cách lắp đặt của @lab:ckt-battery-thevenin. (a) Mạch điện: cục pin, một vôn kế mắc qua hai cực của nó, và một tải $R$ đóng bằng nút bấm. (b) Chiếc hộp: chiếc hộp kín của người bạn thay cho cục pin, đồng hồ mắc qua hai cực của nó, và mỗi lần một tải.
:::

*Cách làm.*

1. Đọc hiệu điện thế khi không có tải. Sau đó, với từng tải từ $\qty{1.0}{kΩ}$ xuống $\qty{47}{Ω}$, nhấn nút, chờ hai giây cho số chỉ ổn định, ghi lại $V$, rồi thả nút. Mỗi tải chỉ nối tối đa mười giây.
2. Cuối cùng, đọc lại hiệu điện thế khi không có tải. Nếu nó thay đổi hơn $\qty{0.05}{V}$, cục pin đã nóng lên hoặc đã mệt; chờ vài phút rồi đo lại cả loạt.
3. Nối tải $\qty{220}{Ω}$ trong mười phút, theo đồng hồ. Tháo ra, chờ một phút, rồi đo lại toàn bộ loạt số chỉ.

*Phân tích.*

1. Với mỗi tải, tìm dòng điện $I = V/R$, dùng giá trị $R$ bạn đã đo.
2. Vẽ $V$ theo $I$ cho loạt thứ nhất. Các điểm có nằm trên một đường thẳng không?
3. Khớp một đường thẳng bằng phương pháp bình phương tối thiểu. Theo @eq:cur-terminal, tung độ gốc của nó là $\mathcal{E}$ và hệ số góc của nó là $-r$.
4. Thang đo của đồng hồ chính xác đến 0,5 %, khoảng $\qty{0.05}{V}$ ở $\qty{9}{V}$, gấp năm lần bước của chữ số cuối. Chứng tỏ rằng một sai số thang của đồng hồ, tức cùng một hệ số cho mọi số chỉ, không làm thay đổi $r$. Gợi ý: với mỗi tải, $r = R(V_\mathrm{oc} - V)/V$.
5. Khớp loạt thứ hai theo cùng cách, rồi so sánh $\mathcal{E}$ và $r$ trước và sau mười phút.

*Một bản ghi mẫu.* Bảng dưới đây được mô phỏng từ mô hình ở @fig:ckt-real-source, $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$, cho một cục pin mới, và từ $\mathcal{E} = \qty{9.28}{V}$ và $r = \qty{4.3}{Ω}$ sau mười phút nối với $\qty{220}{Ω}$. Mỗi số chỉ được làm tròn đến bước của đồng hồ ở thang $\qty{60.00}{V}$. Các điện trở được lấy đúng giá trị ghi trên chúng.

| $R$ ($\Omega$) | hở | 1000 | 470 | 220 | 100 | 47 |
| --- | --- | --- | --- | --- | --- | --- |
| $V$ (V), pin mới | 9,40 | 9,36 | 9,32 | 9,23 | 9,04 | 8,66 |
| $I$ (mA), pin mới | 0 | 9,36 | 19,83 | 41,95 | 90,40 | 184,26 |
| $V$ (V), sau mười phút | 9,28 | 9,24 | 9,20 | 9,10 | 8,90 | 8,50 |
| $I$ (mA), sau mười phút | 0 | 9,24 | 19,57 | 41,36 | 89,00 | 180,85 |

Sáu điểm của mỗi loạt nằm trên một đường thẳng, lệch không quá một bước của đồng hồ (@fig:ckt-lab-readings(a)). Phép khớp cho cục pin mới cho $\mathcal{E} = \qty{9.399}{V}$ và $r = (4{,}01 \pm 0{,}01)\ \Omega$, còn sau mười phút là $\mathcal{E} = \qty{9.281}{V}$ và $r = (4{,}31 \pm 0{,}02)\ \Omega$. Độ bất định đến từ độ tản mạn của các điểm quanh đường thẳng, mà ở đây do việc làm tròn đến $\qty{0.01}{V}$ quyết định. Phần lớn thông tin về $r$ đến từ các tải nặng: tải $\qty{1.0}{kΩ}$ chỉ làm số chỉ giảm bốn bước của đồng hồ.

Trong mười phút, cục pin cho dòng $\qty{42}{mA}$, tức một điện lượng $\qty{7}{mA\,h}$, khoảng 1 % dung lượng của nó theo @fig:ckt-capacity. Thế mà trong bản ghi mô phỏng, suất điện động của nó giảm $\qty{0.12}{V}$ và $r$ tăng 8 %. Một cục pin kiềm thật quả có thay đổi như vậy sau một thời gian cấp dòng đều, vì các chất gần điện cực bị dùng hết nhanh hơn tốc độ chất mới đến bù, và nó hồi phục được một phần sau vài phút hay vài giờ. Cục pin của bạn có thể thay đổi nhiều hơn hay ít hơn bản ghi này. Mô hình $\mathcal{E}$ và $r$ đúng trong vài giây của một loạt số chỉ, không phải trong suốt đời của cục pin.

::: figure fig:ckt-lab-readings {fig=e2-01-lab-readings width=1}
Bản ghi mô phỏng của @lab:ckt-battery-thevenin. (a) Hiệu điện thế giữa hai cực của cục pin theo dòng điện, khi pin mới (chấm đặc) và sau mười phút nối với $\qty{220}{Ω}$ (chấm rỗng), cùng các đường thẳng khớp với từng loạt: $\mathcal{E} = \qty{9.40}{V}$ và $r = \qty{4.0}{Ω}$, rồi $\mathcal{E} = \qty{9.28}{V}$ và $r = \qty{4.3}{Ω}$. (b) Chiếc hộp kín: các số chỉ với $\qty{1.0}{kΩ}$ và $\qty{470}{Ω}$ xác định đường của nó, và đường này dự đoán $\qty{1.56}{V}$ với $\qty{220}{Ω}$; số chỉ thứ ba nằm trên đường.
:::

*Chiếc hộp.* Nhờ một người bạn làm một chiếc hộp gồm một cục pin 9 V và hai đến bốn điện trở từ $\qty{1}{kΩ}$ trở lên, rồi đóng kín lại, chỉ để hai cực ra ngoài. Với các điện trở lớn như vậy, không phần tử nào bên trong nhận quá khoảng mười miliampe. Đọc số chỉ của hộp khi để hở, và với các tải $\qty{1.0}{kΩ}$ và $\qty{470}{Ω}$. Tìm $V_\mathrm{Th}$ và $R_\mathrm{Th}$ từ hai tải, như ở @ex:ckt-two-readings, và dự đoán số chỉ với $\qty{220}{Ω}$ trước khi nối nó vào. Sau đó nối vào và so sánh.

Trong bản ghi mô phỏng, chiếc hộp là cục pin của bản ghi mẫu với $\qty{1.0}{kΩ}$ ở trên và $\qty{2.2}{kΩ}$ ở dưới, đo trên điện trở $\qty{2.2}{kΩ}$. Nó chỉ $\qty{3.821}{V}$ với $\qty{1.0}{kΩ}$ và $\qty{2.617}{V}$ với $\qty{470}{Ω}$, ở thang $\qty{6.000}{V}$. Các dòng điện là $\qty{3.821}{mA}$ và $\qty{5.568}{mA}$, nên $R_\mathrm{Th} = (3{,}821 - 2{,}617)\ \mathrm{V}/(5{,}568 - 3{,}821)\ \mathrm{mA} = \qty{689}{Ω}$ và $V_\mathrm{Th} = \qty{3.821}{V} + \qty{689}{Ω} \times \qty{3.821}{mA} = \qty{6.454}{V}$. Dự đoán cho $\qty{220}{Ω}$ là $\qty{6.454}{V} \times 220/909 = \qty{1.562}{V}$, và hộp chỉ $\qty{1.561}{V}$ (@fig:ckt-lab-readings(b)). Chỉ mở hộp sau khi bạn đã viết dự đoán của mình ra giấy.

*Bản ghi của bạn.* Lập bảng và vẽ đồ thị cho cục pin của bạn, cho $\mathcal{E}$ và $r$ cùng độ bất định của chúng, và cho biết chúng đã thay đổi bao nhiêu trong mười phút. Để cục pin nghỉ một giờ rồi đọc lại số chỉ khi để hở. Với chiếc hộp, cho $V_\mathrm{Th}$ và $R_\mathrm{Th}$, dự đoán của bạn và số chỉ với tải thứ ba. Sau đó mở hộp, vẽ mạch điện bên trong, và tìm mạch tương đương Thévenin của nó trên giấy bằng các phương pháp ở @sec:ckt-thevenin. Cuối cùng, thử nối tải $\qty{47}{Ω}$ vào hộp trong một giây. Điểm đó có còn nằm trên đường không?

::: safety
Chỉ dùng pin từ $\qty{9}{V}$ trở xuống, không bao giờ dùng điện lưới hay một bộ nguồn cắm vào điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Không bao giờ nối một dây dẫn thẳng qua hai cực của pin: dòng điện khi đó lớn hơn một ampe, cả pin lẫn dây đều nóng lên. Tải $\qty{47}{Ω}$ lấy $\qty{1.6}{W}$ từ một cục pin mới, và tải $\qty{220}{Ω}$ lấy $\qty{0.4}{W}$ trong mười phút, nên cả hai đều là loại $\qty{2}{W}$; dù vậy chúng vẫn ấm lên. Mỗi lần đọc, chỉ nối tải $\qty{47}{Ω}$ tối đa mười giây, chỉ cầm các điện trở qua bảng cắm, và để chúng nguội giữa các lần đọc.
:::
:::
