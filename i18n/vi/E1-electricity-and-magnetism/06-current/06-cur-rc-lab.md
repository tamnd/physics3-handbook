---
title: "Thí nghiệm: sự phóng điện của tụ điện"
source: content/E1-electricity-and-magnetism/06-current/06-cur-rc-lab.md
source_hash: "c237c2ec"
translator: agent
reviewed_by: ""
---

Tụ điện của bài thí nghiệm này mất phần lớn hiệu điện thế trong hai giây. Như vậy là quá nhanh để ghi tay từ một đồng hồ đo, nhưng lại chậm đối với một bo mạch vi điều khiển. Một chân của bo mạch nạp điện cho tụ điện qua điện trở rồi cho nó phóng điện, và một lối vào tương tự ghi lại hiệu điện thế nhiều lần trong mỗi giây. Đồ thị của logarit hiệu điện thế theo thời gian là một đường thẳng, và hệ số góc của nó cho $RC$.

::: lab lab:cur-rc-discharge (Hằng số thời gian của một mạch RC) {kind=home kit=maker}
*Mục tiêu.* Ghi lại sự phóng điện của một tụ điện qua một điện trở, kiểm tra rằng nó theo hàm mũ, và đo hằng số thời gian của nó và điện dung.

*Dụng cụ.* Bo mạch vi điều khiển của bộ dụng cụ chế tạo (một Arduino Uno hoặc một bo mạch tương thích) với cáp USB của nó và một máy tính. Một bảng mạch cắm và các dây nối. Một điện trở $\qty{10}{kΩ}$. Một tụ điện hóa $\qty{100}{\mu F}$ chịu được ít nhất $\qty{10}{V}$. Đồng hồ vạn năng của bộ dụng cụ chế tạo. Chương trình cho bo mạch là sketch `labs/E1/rc-discharge/rc-discharge.ino` của cuốn sách này. Thí nghiệm này không có phiên bản cho bộ dụng cụ điện thoại; bản ghi mẫu dưới đây có thể dùng thay.

*Lắp đặt.* @fig:cur-rc-lab cho thấy mạch điện.

1. Đo điện trở bằng đồng hồ vạn năng ở thang đo Ω, và ghi lại $R$.
2. Tìm chân âm của tụ điện: đó là chân ngắn hơn, và bên cạnh nó có một vạch kẻ với các dấu trừ trên vỏ tụ. Cắm tụ điện vào bảng mạch cắm, và nối chân âm của nó với một chân ghi GND trên bo mạch.
3. Nối điện trở từ chân 7 của bo mạch tới chân dương của tụ điện.
4. Nối chân dương của tụ điện với lối vào tương tự A0.
5. Nối bo mạch với máy tính, nạp sketch, và mở màn hình serial ở tốc độ 115200 baud.

::: figure fig:cur-rc-lab {fig=e1-06-rc-lab width=1}
Mạch điện của thí nghiệm. Chân 7 của bo mạch cho $\qty{5}{V}$ hoặc $\qty{0}{V}$. Qua điện trở $R = \qty{10}{kΩ}$, nó nạp điện hoặc phóng điện cho tụ điện $C = \qty{100}{\mu F}$, có chân âm nối với GND. Lối vào A0 đo hiệu điện thế của tụ điện. Vạch kẻ trên vỏ tụ điện đánh dấu chân âm của nó.
:::

*Cách làm.* Sketch làm các bước dưới đây một lần mỗi khi bạn nhấn nút reset của bo mạch.

1. Nó đặt chân 7 ở $\qty{5}{V}$ và chờ $\qty{10}{s}$, khoảng mười hằng số thời gian, để tụ điện được nạp đầy.
2. Nó đặt chân 7 ở $\qty{0}{V}$. Bây giờ tụ điện phóng điện qua $R$ vào chân đó.
3. Cứ mỗi $\qty{50}{ms}$ trong $\qty{5}{s}$, nó đọc A0 và gửi thời gian tính bằng giây và số đọc tới máy tính, mỗi số đọc một dòng.

Chép các dòng từ màn hình serial vào một bảng tính. Số đọc $N$ là một số nguyên từ 0 đến 1023, và hiệu điện thế là $V = N \times \qty{5.00}{V}/1023$. Làm ba lần đo.

*Phân tích.*

1. Vẽ đồ thị $V$ theo $t$. Nó có giống @eq:cur-rc-discharge không?
2. Vẽ đồ thị $\ln(V/\qty{1}{V})$ theo $t$, với các số đọc có $N \ge 50$. Một số đọc nhỏ có sai số tương đối lớn, vì một bậc của lối vào là $\qty{4.9}{mV}$: tại $N = 50$ nó bằng 2 % số đọc.
3. Khớp một đường thẳng. Theo @eq:cur-rc-discharge, hệ số góc của nó là $-1/RC$. Tìm $RC$, và điện dung $C = RC/R$ với $R$ bạn đã đo.
4. Hệ số tỉ lệ $\qty{5.00}{V}/1023$ không chính xác, vì lối vào so sánh hiệu điện thế với nguồn cấp của bo mạch, nguồn này thường thấp hơn $\qty{5}{V}$ một chút. Vì sao sai số này không làm thay đổi hệ số góc của đường thẳng?

*Một bản ghi mẫu.* Bảng dưới đây cho một phần của một bản ghi. Bản ghi được tính từ @eq:cur-rc-discharge với $RC = \qty{1.07}{s}$, rồi mỗi số đọc được làm tròn tới một số nguyên, có thêm một sai số ngẫu nhiên khoảng một bậc.

| $t$ (s) | 0,0 | 0,5 | 1,0 | 1,5 | 2,0 | 2,5 | 3,0 | 3,5 | 4,0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $N$ | 1023 | 641 | 402 | 251 | 157 | 100 | 62 | 41 | 24 |
| $V$ (V) | 5,000 | 3,133 | 1,965 | 1,227 | 0,767 | 0,489 | 0,303 | 0,200 | 0,117 |
| $\ln(V/\qty{1}{V})$ | 1,609 | 1,142 | 0,675 | 0,204 | -0,265 | -0,716 | -1,194 | -1,607 | -2,143 |

Hiệu điện thế giảm đi gần cùng một hệ số, 1,6, sau mỗi nửa giây, nên sự phóng điện theo hàm mũ. Một đường thẳng qua 66 số đọc có $N \ge 50$, từ $t = 0$ đến $t = \qty{3.25}{s}$, có hệ số góc $\qty{-0.934}{1/s}$, nên $RC = \qty{1.071}{s}$, với độ bất định thống kê $\qty{0.001}{s}$ (@fig:cur-rc-lab-fit). Với $R = \qty{9.98}{kΩ}$ đo bằng đồng hồ vạn năng, $C = \qty{1.071}{s}/\qty{9.98e3}{Ω} = \qty{107}{\mu F}$. Một tụ điện hóa $\qty{100}{\mu F}$ có thể khác giá trị ghi trên vỏ tới 20 %, nên đây là một kết quả bình thường. Đồng hồ của bo mạch chính xác tới khoảng 0,5 %, và sai số này lớn hơn sai số thống kê.

::: figure fig:cur-rc-lab-fit {fig=e1-06-rc-lab-fit width=1}
Bản ghi mẫu của @lab:cur-rc-discharge. (a) Hiệu điện thế của tụ điện theo thời gian, cứ mỗi $\qty{50}{ms}$. (b) Logarit của hiệu điện thế, cứ mỗi $\qty{100}{ms}$, và đường thẳng khớp với các số đọc có $N \ge 50$, có hệ số góc $-1/RC = \qty{-0.934}{1/s}$. Các chấm rỗng, có $N < 50$, không được đưa vào phép khớp; ở đó một bậc của lối vào là một phần lớn của số đọc.
:::

*Bản ghi của bạn.* Lập bảng và vẽ hai đồ thị cho các lần đo của bạn, và cho $RC$ và $C$. Ba lần đo có phù hợp với nhau không? Sau đó sửa sketch để chân 7 chuyển trạng thái mỗi $\qty{1}{s}$, một sóng vuông có $T_\mathrm{p} = 2RC$, và xem $V$ trên serial plotter. So sánh nó với @fig:cur-rc-square(b). Cuối cùng, mắc thêm một tụ điện $\qty{100}{\mu F}$ thứ hai song song với tụ thứ nhất, và dự đoán hằng số thời gian mới trước khi bạn đo nó.

::: safety
Chỉ dùng nguồn USB của bo mạch, ở $\qty{5}{V}$. Mắc tụ điện đúng chiều: một tụ điện hóa bị mắc ngược chiều có thể nóng lên, phồng lên và nổ. Không bao giờ nối một tụ điện của thí nghiệm này với điện lưới hoặc với một nguồn có hiệu điện thế cao hơn giá trị ghi trên vỏ của nó. Chỉ thay đổi cách nối dây khi đã rút cáp USB.
:::
:::
