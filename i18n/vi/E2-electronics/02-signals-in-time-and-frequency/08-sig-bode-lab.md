---
title: "Thực hành: đồ thị Bode của hai bộ lọc"
source: content/E2-electronics/02-signals-in-time-and-frequency/08-sig-bode-lab.md
source_hash: "7b081690"
translator: agent
reviewed_by: ""
---

Các bộ lọc của chương này cho đến giờ được vẽ từ phương trình của chúng. Trong bài thực hành này, bạn lắp hai bộ lọc trên bảng cắm và đo hệ số khuếch đại cùng độ lệch pha của chúng ở từng tần số, dùng card âm thanh của @sec:sig-sound-card vừa làm nguồn vừa làm dụng cụ đo. Một kênh của card đọc tín hiệu vào của bộ lọc, kênh kia đọc tín hiệu ra, nên đáp ứng riêng của card, như nhau trên hai kênh, bị triệt tiêu khi lấy tỉ số. Trước khi lắp bất cứ thứ gì, bạn làm thử bài thực hành một lần trong đầu với các con số thật, vì card không phải là nguồn lí tưởng và vôn kế lí tưởng mà các phương trình giả định.

::: lab lab:sig-bode (Đồ thị Bode của một bộ lọc thông thấp RC và một bộ lọc thông dải RLC) {kind=home kit=maker}
*Mục tiêu.* Đo hệ số khuếch đại và độ lệch pha của một bộ lọc thông thấp RC và của một bộ lọc thông dải RLC từ $\qty{100}{Hz}$ đến $\qty{20}{kHz}$, vẽ chúng thành đồ thị Bode, và so sánh với các mô hình ở @sec:sig-frequency-response và @sec:sig-second-order, có tính đến tải của card và điện trở của cuộn cảm.

*Dụng cụ.* Một máy tính có card âm thanh với đầu vào line hai kênh, hoặc một card âm thanh USB có đầu vào như vậy. Một dây cáp có giắc cắm stereo 3,5 mm cho đầu ra và một dây cho đầu vào, mỗi dây nối vào một bảng chia chân hoặc cắt ra rồi hàn vào chân cắm, để đầu giắc (kênh trái), vòng giữa (kênh phải) và thân giắc (đất) đưa được ra bảng cắm. Một bảng cắm và dây nối. Các điện trở $\qty{1.0}{kΩ}$, $\qty{100}{Ω}$ và $\qty{10}{kΩ}$; một tụ màng $\qty{100}{nF}$; một cuộn cảm $\qty{10}{mH}$ loại dùng cho âm thanh hay mạch nguồn, không phải loại cuộn cảm tí hon dùng cho vô tuyến. Đồng hồ vạn năng trong bộ dụng cụ. Một chương trình phát được hàm sin ở một tần số đặt trước và ghi được hai kênh, như một phần mềm biên tập âm thanh miễn phí, và một cách tìm biên độ và pha của hàm sin trong một bản ghi: một bảng tính hoặc một chương trình ngắn.

*Trước khi lắp: làm thử bài thực hành trong đầu.* Đi qua từng bước với các con số của card của bạn. Các con số ở đây là của @ex:sig-calibration: toàn thang $\qty{1.05}{V}$, điện trở vào $\qty{20}{kΩ}$, một bộ lọc thông cao ở $\qty{8}{Hz}$ trên mỗi kênh, $48000$ mẫu mỗi giây, và một đầu ra có điện trở Thévenin đến $\qty{100}{Ω}$.

1. *Tải của đầu vào.* Kênh phải mắc qua đầu ra của bộ lọc, nên $\qty{20}{kΩ}$ của nó song song với tụ điện. Khi đó bộ lọc thông thấp ở @ex:sig-corner, gồm $\qty{10}{kΩ}$ và $\qty{10}{nF}$, có $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$: hệ số khuếch đại ở tần số thấp là $2/3$, tức $-3{,}5$ dB, và tần số gãy tăng thêm một nửa, lên $\qty{2.39}{kHz}$. Đó đã là một bộ lọc khác. Với $\qty{1.0}{kΩ}$ và $\qty{100}{nF}$, tần số gãy vẫn là $\qty{1.59}{kHz}$, nhưng tải chỉ gây ra $R/R_\mathrm{in} = 5$ phần trăm: hệ số khuếch đại ở tần số thấp là $-0{,}42$ dB và tần số gãy là $\qty{1.67}{kHz}$. Hãy lắp bộ lọc này, và giữ tải trong mô hình. Mắc qua $\qty{100}{Ω}$ của bộ lọc thông dải, cùng đầu vào ấy chỉ làm điện trở thay đổi $0{,}5$ phần trăm, có thể bỏ qua.
2. *Nguồn.* Kênh trái đọc hiệu điện thế ở đầu vào của bộ lọc, không phải hiệu điện thế mà card định cấp. Vì vậy điện trở Thévenin của đầu ra, vốn cộng thêm vào các điện trở của bộ lọc, bị triệt tiêu khi lấy tỉ số. Nó chỉ có ý nghĩa với dòng điện: tại tâm, bộ lọc thông dải có tổng trở khoảng $\qty{130}{Ω}$, và với $\qty{0.5}{V}$ trên nó, card cấp $\qty{4}{mA}$, mức mà một đầu ra tai nghe cấp được dễ dàng.
3. *Xén đỉnh.* Đặt mức sao cho tín hiệu vào của bộ lọc có biên độ $\qty{0.5}{V}$, bằng nửa toàn thang. Cả hai bộ lọc đều thụ động và có hệ số khuếch đại dưới 1, nên kênh phải cũng ở dưới $\qty{0.5}{V}$. Đừng lấy tín hiệu ra của mạch RLC trên tụ điện mà không cân nhắc lại: tại tâm, hiệu điện thế đó bằng $Q$ lần tín hiệu vào, khoảng $\qty{1.6}{V}$ với $Q = 3{,}16$, và vẫn còn $\qty{1.2}{V}$ khi điện trở của cuộn cảm hạ $Q$ xuống khoảng $2{,}4$, nên nó sẽ bị xén đỉnh.
4. *Dải tần.* Với $48000$ mẫu mỗi giây và một bộ lọc thông thấp gần $\qty{20}{kHz}$ trước bộ chuyển đổi, hãy giữ các tần số không vượt quá $\qty{20}{kHz}$. Bộ lọc thông cao của mỗi kênh làm mất $0{,}6$ dB ở $\qty{20}{Hz}$ và chưa tới $0{,}03$ dB ở $\qty{100}{Hz}$, tần số thấp nhất trong các kế hoạch đo ở dưới. Nó tác động như nhau lên cả hai kênh, nên tỉ số loại bỏ được nó trong chừng mực hai kênh giống nhau. Bước 5 của phần hiệu chuẩn đo xem chúng giống nhau đến đâu.
5. *Tín hiệu nhỏ nhất.* Ở $\qty{20}{kHz}$, bộ lọc thông thấp cho khoảng $-22$ dB, tức $\qty{40}{mV}$ với tín hiệu vào $\qty{0.5}{V}$, vẫn lớn gấp nghìn lần nhiễu của một card. Bộ lọc thông dải cho khoảng $-24$ dB ở $\qty{1}{kHz}$, cũng ổn.
6. *Điểm đất.* Cả hai bộ lọc đều có tín hiệu ra lấy trên một linh kiện có đầu dưới nối với đất của card: tụ điện của bộ lọc thông thấp, và điện trở của bộ lọc thông dải, vì thế điện trở này phải đứng cuối chuỗi, sau cuộn cảm và tụ điện (@fig:sig-lab-setup).

*Lắp đặt.*

1. Hiệu chuẩn card như ở @sec:sig-sound-card: toàn thang, điện trở vào, và mức giống nhau của hai kênh. Ghi các con số lại.
2. Đo điện trở của cuộn cảm bằng thang ôm của đồng hồ vạn năng. Một cuộn cảm $\qty{10}{mH}$ cỡ này có điện trở vài chục ôm. Đo cả hai điện trở.
3. Lắp bộ lọc thông thấp như ở @fig:sig-lab-setup(a): đầu ra trái của card nối với đầu vào trái và với điện trở, điện trở nối với tụ điện, tụ điện nối xuống đất, và đầu vào phải nối vào điểm chung của điện trở và tụ điện. Nối đất của hai giắc cắm với nhau.

::: figure fig:sig-lab-setup {fig=e2-02-lab-setup width=1}
Cách lắp đặt của @lab:sig-bode. (a) Bộ lọc thông thấp: đầu ra của card cấp tín hiệu cho $\qty{1.0}{kΩ}$ và $\qty{100}{nF}$; đầu vào trái đọc tín hiệu vào của bộ lọc và đầu vào phải đọc hiệu điện thế trên tụ điện. (b) Bộ lọc thông dải: đầu ra cấp tín hiệu cho cuộn cảm $\qty{10}{mH}$, có điện trở riêng $R_\mathrm{coil}$, tụ điện $\qty{100}{nF}$ và điện trở $\qty{100}{Ω}$ nối xuống đất; đầu vào phải đọc hiệu điện thế trên điện trở. Mọi điểm đất đều là điểm đất chung của card.
:::

*Cách làm.*

1. Với mỗi tần số trong kế hoạch, phát một hàm sin trong một giây và ghi cả hai kênh. Kế hoạch cho bộ lọc thông thấp: $100$, $200$, $500$ Hz, $1$, $1{,}59$, $2$, $5$, $10$ và $20$ kHz, thêm vài điểm gần tần số gãy nếu muốn. Cho bộ lọc thông dải: $1$, $2$, $3$, $4$, $4{,}5$, $5$, $5{,}5$, $6$, $7$, $10$ và $20$ kHz.
2. Xem từng bản ghi trước khi dùng. Nếu một trong hai kênh có đỉnh phẳng hay có các con số bằng $\pm1$, hãy hạ mức xuống và ghi lại.
3. Từ nửa giây ở giữa của mỗi kênh, tìm biên độ và pha của hàm sin ở tần số đã phát. Khớp $a\cos\omega t + b\sin\omega t$ với các mẫu bằng phương pháp bình phương tối thiểu: biên độ là $\sqrt{a^2 + b^2}$, và pha là góc của số phức $a - \mathrm{i}b$. Phép khớp dùng mọi mẫu chứ không chỉ các đỉnh, nên nó ít bị nhiễu làm sai lệch hơn nhiều so với việc đọc các đỉnh bằng mắt.
4. Hệ số khuếch đại là tỉ số hai biên độ, kênh phải chia kênh trái, và độ lệch pha là pha của kênh phải trừ pha của kênh trái. Hiệu chỉnh cả hai theo mức giống nhau của hai kênh đo được khi hiệu chuẩn.
5. Lắp bộ lọc thông dải, @fig:sig-lab-setup(b), và làm lại.

*Phân tích.*

1. Với mỗi bộ lọc, vẽ hệ số khuếch đại tính theo đêxiben và độ lệch pha tính theo độ theo tần số trên trục logarit.
2. Trên mỗi đồ thị, vẽ mô hình lí tưởng, không có tải và cuộn cảm không có điện trở, và mô hình có cả hai: $H = 1/(1 + R/R_\mathrm{in} + \mathrm{i}\omega RC)$ cho bộ lọc thông thấp, và cho bộ lọc thông dải là $H = R'/(R' + R_\mathrm{coil} + \mathrm{i}\omega L + 1/(\mathrm{i}\omega C))$, trong đó $R'$ là $R$ mắc song song với $R_\mathrm{in}$.
3. Từ bộ lọc thông thấp, đọc tần số gãy, nơi độ lệch pha bằng $-45^\circ$, và hệ số khuếch đại ở tần số thấp. Từ bộ lọc thông dải, đọc tâm, nơi độ lệch pha bằng $0^\circ$, hệ số khuếch đại ở đó, và hai tần số tại đó hệ số khuếch đại thấp hơn nó $3$ dB.
4. Từ hệ số khuếch đại của bộ lọc thông dải tại tâm, tìm $R' + R_\mathrm{coil}$, rồi so sánh $R_\mathrm{coil}$ với số chỉ của đồng hồ vạn năng.

*Một bản ghi mẫu.* Bảng dưới đây được mô phỏng từ các mô hình có tải, với các linh kiện đúng giá trị ghi trên chúng, $R_\mathrm{in} = \qty{20}{kΩ}$ và một cuộn cảm có $R_\mathrm{coil} = \qty{30}{Ω}$, rồi thêm vào những sai lệch nhỏ để thay cho độ tản mạn của một bản ghi thật. Bản ghi của bạn sẽ khác, và tìm ra vì sao khác cũng là một phần của bài thực hành.

| $f$ (kHz) | 0,1 | 0,2 | 0,5 | 1 | 1,59 | 2 | 5 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| thông thấp, hệ số khuếch đại (dB) | $-0{,}4$ | $-0{,}5$ | $-0{,}8$ | $-1{,}7$ | $-3{,}2$ | $-4{,}3$ | $-10{,}4$ | $-16{,}1$ | $-22{,}0$ |
| thông thấp, độ lệch pha ($^\circ$) | $-3$ | $-7$ | $-16$ | $-31$ | $-43$ | $-50$ | $-72$ | $-80$ | $-86$ |

| $f$ (kHz) | 1 | 2 | 3 | 4 | 4,5 | 5 | 5,5 | 6 | 7 | 10 | 20 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| thông dải, hệ số khuếch đại (dB) | $-23{,}7$ | $-16{,}8$ | $-11{,}3$ | $-5{,}8$ | $-3{,}5$ | $-2{,}3$ | $-3{,}0$ | $-4{,}7$ | $-8{,}0$ | $-13{,}8$ | $-21{,}5$ |
| thông dải, độ lệch pha ($^\circ$) | $86$ | $79$ | $70$ | $48$ | $29$ | $2$ | $-24$ | $-41$ | $-59$ | $-74$ | $-84$ |

@fig:sig-lab-bode vẽ bản ghi này. Ở tần số thấp, bộ lọc thông thấp nằm dưới mô hình lí tưởng $0{,}4$ dB, và đi qua $-45^\circ$ ở gần $\qty{1.67}{kHz}$ chứ không phải $\qty{1.59}{kHz}$: đó là tải của kênh phải, đúng như bước 1 đã dự đoán. Khi đưa tải vào mô hình, các điểm nằm trên đường cong. Trên khoảng $\qty{5}{kHz}$, hai mô hình trùng nhau, vì ở đó tụ điện nhận phần lớn dòng điện và tải hầu như không còn ảnh hưởng.

Bộ lọc thông dải có tâm ở $\qty{5.0}{kHz}$, nơi độ lệch pha đi qua không, như mô hình lí tưởng nói. Nhưng đỉnh của nó là $-2{,}3$ dB chứ không phải $0$ dB, và đỉnh rộng hơn. Từ $10^{-2{,}3/20} = 0{,}767 = R'/(R' + R_\mathrm{coil})$ với $R' = \qty{99.5}{Ω}$, ta được $R' + R_\mathrm{coil} = \qty{130}{Ω}$ và $R_\mathrm{coil} = \qty{30}{Ω}$, đúng giá trị mà đồng hồ vạn năng cho. Điện trở của cuộn cảm mắc nối tiếp với điện trở, nên nó hạ thấp đỉnh và hạ $Q$, từ $3{,}16$ xuống $316/130 = 2{,}4$, và bề rộng dải thông tăng từ $\qty{1.6}{kHz}$ lên $\qty{2.1}{kHz}$. Ở $\qty{5}{kHz}$, một cuộn cảm thật có thể tiêu hao nhiều hơn số chỉ của nó ở thang ôm, vì lõi và dây của nó có những hao phí tăng theo tần số; nếu đỉnh của bạn thấp hơn mức mà $R_\mathrm{coil}$ dự đoán, đó nhiều khả năng là nguyên nhân.

::: figure fig:sig-lab-bode {fig=e2-02-lab-bode width=1}
Bản ghi mô phỏng của @lab:sig-bode. (a) Hệ số khuếch đại của bộ lọc thông thấp (chấm đặc) và của bộ lọc thông dải (chấm rỗng), cùng các mô hình có tính đến tải của card và điện trở của cuộn cảm (nét liền) và các mô hình lí tưởng (nét đứt). (b) Các độ lệch pha, với cùng các mô hình đó. Ở tần số thấp, bộ lọc thông thấp nằm dưới mô hình lí tưởng của nó $0{,}4$ dB; bộ lọc thông dải có đỉnh ở $-2{,}3$ dB chứ không phải $0$ dB, do $\qty{30}{Ω}$ của cuộn cảm.
:::

*Bản ghi của bạn.* Lập hai bảng và vẽ hai đồ thị Bode cho các bộ lọc của bạn, mỗi đồ thị có cả hai mô hình. Cho tần số gãy của bộ lọc thông thấp, và tâm, đỉnh và bề rộng của bộ lọc thông dải, mỗi giá trị kèm giá trị của mô hình bên cạnh. Cho biết tải, cuộn cảm và dung sai của các linh kiện giải thích được những chênh lệch nào, và phần còn lại lớn đến đâu. Cuối cùng, phát một sóng vuông $\qty{1}{kHz}$ vào mỗi bộ lọc và ghi cả hai kênh. So sánh tín hiệu ra của bộ lọc thông thấp với @fig:sig-square-filters(a), và cho biết bộ lọc thông dải biến đổi thế nào một sóng vuông có hoạ âm bậc ba nằm dưới dải thông của nó và hoạ âm bậc năm nằm ngay tâm.

::: safety
Chỉ dùng pin từ $\qty{9}{V}$ trở xuống, không bao giờ dùng điện lưới hay một bộ nguồn cắm vào điện lưới: đây là quy tắc cho mọi bài thực hành của tập này. Trong bài thực hành này, nguồn duy nhất là đầu ra của card âm thanh, khoảng $\qty{1}{V}$, thấp hơn nhiều so với giới hạn đó. Mối nguy ở đây là cho card, không phải cho bạn. Không bao giờ nối đầu vào của card với bất kì nguồn nào khác, với mạch của một bài thực hành khác, hay với bất cứ thứ gì nối với điện lưới. Nếu máy tính là máy xách tay đang cắm sạc, đất của nó có thể được nối với dây đất của điện lưới qua bộ sạc; điều này không gây hại gì trong bài thực hành này, nhưng là thêm một lí do để không bao giờ nối card với bất cứ thứ gì khác.
:::
:::
