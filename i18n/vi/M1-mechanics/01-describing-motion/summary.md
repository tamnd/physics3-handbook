---
title: Tóm tắt
source: content/M1-mechanics/01-describing-motion/summary.md
source_hash: "a378ad0b"
translator: agent:m1ch01
reviewed_by: ""
---

- **Vị trí và độ dịch chuyển.** Vị trí $x(t)$ của một chất điểm là tọa độ của nó trên một trục có gốc và chiều dương, trong một hệ quy chiếu. Độ dịch chuyển $\Delta x = x_2 - x_1$ không phụ thuộc vào gốc tọa độ. Quãng đường đi được là tổng độ lớn của mọi độ dịch chuyển, và nó không bao giờ nhỏ hơn $\lvert \Delta x \rvert$. Đơn vị: m.
- **Vận tốc.** Vận tốc trung bình là $\bar v = \Delta x / \Delta t$, hệ số góc của một cát tuyến của đồ thị $x$-$t$. Vận tốc tức thời là giới hạn $v = \mathrm{d}x/\mathrm{d}t$, hệ số góc của tiếp tuyến. Dấu của nó cho biết chiều chuyển động; tốc độ là $\lvert v \rvert$. Đơn vị: m/s.
- **Gia tốc.** Gia tốc là $a = \mathrm{d}v/\mathrm{d}t = \mathrm{d}^2x/\mathrm{d}t^2$, hệ số góc của tiếp tuyến với đồ thị $v$-$t$. Tốc độ tăng khi $v$ và $a$ cùng dấu, và giảm khi chúng trái dấu. Đơn vị: $\mathrm{m/s^2}$.
- **Chuyển động suy ra từ gia tốc.** $v(t) = v(0) + \int_0^t a\,\mathrm{d}t'$ và $x(t) = x(0) + \int_0^t v\,\mathrm{d}t'$. Độ dịch chuyển là diện tích dưới đồ thị $v$-$t$, trong đó phần diện tích nằm dưới trục được lấy dấu âm. Bản ghi gia tốc không cho được hai giá trị ban đầu, nên bạn phải biết chúng từ một nguồn khác.
- **Gia tốc không đổi.** $v = v_0 + a t$, $x = x_0 + v_0 t + \tfrac12 a t^2$ và $v^2 = v_0^2 + 2a(x - x_0)$. Các công thức này chỉ đúng khi $a$ không đổi.
- **Rơi tự do.** Với trục $y$ hướng lên, $a_y = -g$ đối với mọi vật, miễn là lực cản của không khí nhỏ so với trọng lượng. Gần mặt đất, $g$ nằm trong khoảng từ $9{,}78$ đến $\qty{9.83}{m/s^2}$. Một vật rơi từ trạng thái nghỉ qua độ cao $h$ mất thời gian $\sqrt{2h/g}$ và đạt tốc độ $\sqrt{2gh}$ ở cuối. Tại điểm cao nhất của một cú ném, $v = 0$ và $a = -g$.
- **Quy luật ở phần mở đầu.** Các khoảng cách trên @fig:opening-strobe dài thêm $g\,\Delta t^2 = \qty{2.45}{cm}$ sau mỗi lần đèn chớp, vì sai phân bậc hai của $d = \tfrac12 g t^2$ bằng $g$ (@sec:rate-of-change-of-velocity). Các khoảng cách dài thêm đều nhau nghĩa là gia tốc không đổi.
- **Thứ nguyên và ước lượng.** Mọi số hạng của một phương trình có cùng thứ nguyên. Thứ nguyên cho dạng của một kết quả, chẳng hạn $t = C\sqrt{h/g}$, nhưng không cho con số $C$. Một ước lượng dùng các số tròn làm số liệu đầu vào, nêu rõ chúng, và cho kết quả với một hoặc hai chữ số có nghĩa.
- **Độ bất định.** Giá trị đo nào cũng có độ bất định chuẩn, viết với một hoặc hai chữ số có nghĩa, như $g = 9{,}8 \pm 0{,}4\ \mathrm{m/s^2}$. Với một tích các lũy thừa, ta cộng bình phương của các độ bất định tương đối rồi lấy căn, sau khi nhân mỗi độ bất định với số mũ của nó. Chẳng hạn với $g = 2H/t^2$ thì $\delta g/g = \sqrt{(\delta H/H)^2 + (2\,\delta t/t)^2}$.
- **Số liệu từ cảm biến.** Đạo hàm của số liệu lấy mẫu làm nhiễu lớn lên, theo $1/\Delta t$ đối với vận tốc và theo $1/\Delta t^2$ đối với gia tốc. Quy tắc hình thang lấy tích phân các mẫu, và nhiễu ngẫu nhiên triệt tiêu một phần trong tổng. Một độ lệch không đổi $\delta a$ gây ra sai số vị trí $\tfrac12\,\delta a\,t^2$, tăng lên không giới hạn.
- **Điện thoại đo gì.** Gia tốc kế cho $R = g + a$ theo một trục hướng lên: $\qty{9.8}{m/s^2}$ khi đứng yên và bằng không khi rơi tự do. Gia tốc là $a = R - R_0$, với $R_0$ là số đọc khi đứng yên. Trong thang máy, gia tốc kế và khí áp kế cho cùng một độ cao khi bạn đặt vận tốc bằng không ở mỗi lần dừng.
- **Những sai lầm thường gặp.** Gia tốc có thể ngược chiều chuyển động. Vận tốc bằng không không có nghĩa là gia tốc bằng không, và gia tốc âm không có nghĩa là vật chậm lại. Đồ thị $x$-$t$ không phải là hình vẽ của đường đi. Hai vật ở cùng một chỗ có thể có tốc độ khác nhau.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Đơn vị |
| --- | --- | --- |
| $x$, $y$ | vị trí trên một trục | m |
| $\Delta x$ | độ dịch chuyển | m |
| $t$, $\Delta t$ | thời điểm; khoảng thời gian hoặc khoảng lấy mẫu | s |
| $v$ | vận tốc (thành phần trên trục) | m/s |
| $\bar v$ | vận tốc trung bình | m/s |
| $\lvert v \rvert$ | tốc độ | m/s |
| $a$ | gia tốc (thành phần trên trục) | $\mathrm{m/s^2}$ |
| $\bar a$ | gia tốc trung bình | $\mathrm{m/s^2}$ |
| $\dot x$, $\ddot x$ | $\mathrm{d}x/\mathrm{d}t$ và $\mathrm{d}^2x/\mathrm{d}t^2$ | m/s, $\mathrm{m/s^2}$ |
| $v_0$, $x_0$ | vận tốc và vị trí tại $t = 0$ | m/s, m |
| $g$ | gia tốc rơi tự do (số dương) | $\mathrm{m/s^2}$ |
| $h$, $H$ | độ cao của một lần rơi | m |
| $\sigma_x$ | độ lệch chuẩn của một vị trí đo được | m |
| $\delta g$ | độ bất định chuẩn của $g$ | $\mathrm{m/s^2}$ |
| $\delta a$ | độ lệch của một cảm biến gia tốc | $\mathrm{m/s^2}$ |
| $f$ | tần số lấy mẫu | Hz |
| $R$, $R_0$ | số đọc của gia tốc kế điện thoại; giá trị khi đứng yên | $\mathrm{m/s^2}$ |
