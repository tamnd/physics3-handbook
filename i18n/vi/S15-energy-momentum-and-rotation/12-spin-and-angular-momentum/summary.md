---
title: Tóm tắt
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/summary.md
source_hash: "94333d95"
translator: agent
reviewed_by: ""
---

- Mômen động lượng. Vật quay quanh một trục cố định có mômen động lượng $L = I\omega$ (@sec:amo-angular-momentum, @eq:amo-l). Đơn vị của nó là kg m²/s. So với $p = m v$, $I$ thay cho khối lượng, còn $\omega$ thay cho tốc độ. Nhìn từ một phía đã nói rõ, chuyển động quay ngược chiều kim đồng hồ có $L$ dương.
- Một vật nhỏ. Vật nhỏ có $L = m v r_\perp$ đối với một trục, trong đó $r_\perp$ là khoảng cách từ trục tới đường thẳng mà vật đi theo (@eq:amo-point). Vật chuyển động thẳng đi ngang qua một điểm có mômen động lượng đối với điểm đó. Khi không có hợp lực, $L$ này giữ nguyên trên suốt đường thẳng. Vật chuyển động thẳng về phía điểm đó thì không có mômen động lượng đối với điểm đó.
- Mômen lực làm thay đổi $L$. Mômen lực tổng bằng tốc độ biến thiên của mômen động lượng, $\tau_\text{net} = \Delta L/\Delta t$ (@eq:amo-torque). Với $I$ không đổi, đây chính là $\tau_\text{net} = I\alpha$ ở Chương 11. Đĩa ở @ex:amo-disc có \qty{0.675}{kg m^2/s}, và mômen lực $-\qty{0.225}{N m}$ làm nó dừng lại trong \qty{3.0}{s}.
- Sự bảo toàn. Nếu mômen lực tổng hợp từ bên ngoài đối với một trục bằng không, mômen động lượng của hệ đối với trục đó không đổi. Khi đó $I_1\omega_1 = I_2\omega_2$ (@sec:amo-conservation, @eq:amo-conservation). Nội lực luôn đi thành từng cặp bằng nhau và ngược chiều, nên mômen của chúng cộng lại bằng không. Nội lực có thể làm thay đổi $I$, nhưng không thể làm thay đổi $L$.
- Vận động viên trượt băng, vận động viên nhảy cầu và con mèo. Vận động viên trượt băng khép tay làm $I$ giảm từ \qty{3.5}{kg m^2} xuống \qty{1.0}{kg m^2}. Khi đó vận động viên quay từ 1,00 lên 3,50 vòng mỗi giây (@ex:amo-skater). Vận động viên nhảy cầu ở tư thế bó gối làm $I$ chỉ còn khoảng 1/4, và quay nhanh gấp khoảng bốn lần. Con mèo rơi giữ $L = 0$ mà vẫn tiếp đất bằng bốn chân, vì nó xoay hai nửa thân theo hai chiều ngược nhau.
- Năng lượng của vòng xoay. Khi $L$ cố định, động năng quay là $K_\text{rot} = L^2/(2I)$ (@sec:amo-spin-energy, @eq:amo-krot). Khi $I$ giảm, $K_\text{rot}$ tăng lên gấp đúng $I_1/I_2$ lần. Vận động viên trượt băng nhận thêm \qty{173}{J}, từ \qty{69.1}{J} lên \qty{242}{J}. Lực kéo tay là nội lực và không gây ra mômen lực. Nhưng nó thực hiện công dương, và cơ bắp cung cấp năng lượng đó.
- Trái Đất đang quay. Trái Đất có $I = 0{,}3308\,M R^2 = \qty{8.02e37}{kg m^2}$ và $L = \qty{5.85e33}{kg m^2/s}$ (@sec:amo-earth). Thuỷ triều gây ra mômen lực ngược chiều sự tự quay của Trái Đất, và chuyển mômen động lượng sang quỹ đạo của Mặt Trăng. Mặt Trăng lùi ra xa \qty{38.3}{mm} mỗi năm.
- Độ dài ngày. Số liệu của IERS từ năm 1962 tới năm 2026 cho thấy những dao động vài mili giây qua nhiều thập kỉ. Chúng không cho thấy sự tăng chậm qua nhiều thế kỉ. Lõi, các đại dương và khí quyển trao đổi mômen động lượng với phần rắn của Trái Đất. Các ghi chép về nhật thực và nguyệt thực cho thấy trung bình mỗi thế kỉ ngày dài thêm \qty{1.8}{ms}.
- Định luật thứ hai của Kepler. Lực hút của Mặt Trời không có cánh tay đòn đối với Mặt Trời. Vậy mômen động lượng của hành tinh đối với Mặt Trời giữ nguyên. Do đó đoạn thẳng nối Mặt Trời với hành tinh quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau. Ở điểm gần nhất và điểm xa nhất, $v_1 r_1 = v_2 r_2$ (@eq:amo-kepler). Trái Đất chuyển động với tốc độ \qty{30.29}{km/s} vào tháng 1 và \qty{29.29}{km/s} vào tháng 7.
- Bài thực hành. Điện thoại trên đùi của một người ngồi trên ghế xoay đọc được vận tốc góc $\omega_z$ (@sec:amo-chair-lab). Khép tay làm tốc độ quay tăng gấp $\omega_\text{in}/\omega_\text{out}$ lần, nên $I$ giảm theo đúng tỉ lệ đó. Hai cánh tay cũng chuyển động, nên các lần đo có chai và không có chai cho $I = (B_\text{out} - k_\text{b} B_\text{in})/(k_\text{b} - k_0)$ (@eq:amo-chair-i). Các lần đo mô phỏng cho các tỉ số trung bình 1,50 và 1,40, và $I = \qty{4.5}{kg m^2}$, có thể ở bất kì đâu từ khoảng 3 đến \qty{9}{kg m^2}.
- Quan niệm sai. Vòng xoay không cần mômen lực để duy trì; mômen lực làm thay đổi $L$ (@sec:amo-misconceptions). Vật không cần là vật rắn mới giữ nguyên được mômen động lượng. Khi $L$ cố định, $K_\text{rot}$ thay đổi khi $I$ thay đổi. Vật chuyển động thẳng đi ngang qua một trục có mômen động lượng đối với trục đó.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $L$ | mômen động lượng của một vật đối với một trục, tính bằng kg m²/s | @sec:amo-angular-momentum |
| $I$ | mômen quán tính của vật đối với cùng trục đó, tính bằng kg m² | @sec:amo-angular-momentum |
| $\omega$ | vận tốc góc, tính bằng rad/s | @sec:amo-angular-momentum |
| $m$, $v$ | khối lượng của một vật nhỏ, tính bằng kg, và tốc độ của vật, tính bằng m/s | @sec:amo-angular-momentum |
| $r$, $r_\perp$ | khoảng cách từ vật nhỏ tới trục, và khoảng cách từ trục tới đường thẳng mà vật đi theo, tính bằng m | @sec:amo-angular-momentum |
| $\tau_\text{net}$ | mômen lực tổng của các ngoại lực đối với trục, tính bằng N m | @sec:amo-angular-momentum |
| $\Delta L$, $\Delta t$ | độ biến thiên của mômen động lượng, tính bằng kg m²/s, và thời gian biến thiên, tính bằng s | @sec:amo-angular-momentum |
| $\alpha$ | gia tốc góc, tính bằng rad/s² | @sec:amo-angular-momentum |
| $I_1$, $\omega_1$ | mômen quán tính và vận tốc góc trước khi vật thay đổi hình dạng | @sec:amo-conservation |
| $I_2$, $\omega_2$ | mômen quán tính và vận tốc góc sau khi vật thay đổi hình dạng | @sec:amo-conservation |
| $\ell$ | chiều dài của thanh mỏng, tính bằng m | @sec:amo-conservation |
| $K_\text{rot}$ | động năng quay, tính bằng J | @sec:amo-spin-energy |
| $M$, $R$ | khối lượng của Trái Đất, tính bằng kg, và bán kính trung bình của Trái Đất, tính bằng m | @sec:amo-earth |
| $r_1$, $v_1$ | khoảng cách tới Mặt Trời và tốc độ ở điểm gần nhất của quỹ đạo | @sec:amo-earth |
| $r_2$, $v_2$ | khoảng cách tới Mặt Trời và tốc độ ở điểm xa nhất của quỹ đạo | @sec:amo-earth |
| $\omega_z$ | số đọc của con quay hồi chuyển trong điện thoại quanh trục z của nó, tính bằng rad/s | @sec:amo-chair-lab |
| $\omega_\text{out}$, $\omega_\text{in}$ | các số đọc ngay trước và ngay sau khi khép tay, tính bằng rad/s | @sec:amo-chair-lab |
| $k_\text{b}$, $k_0$ | tỉ số trung bình $\omega_\text{in}/\omega_\text{out}$ của các lần đo có chai và của các lần đo không có chai | @sec:amo-chair-lab |
| $B_\text{out}$, $B_\text{in}$ | mômen quán tính $2mr^2$ của hai chai khi dang tay và khi khép tay, tính bằng kg m² | @sec:amo-chair-lab |
| $\Delta I$ | phần mômen quán tính thêm vào của hai cánh tay khi dang ra, tính bằng kg m² | @sec:amo-chair-lab |
