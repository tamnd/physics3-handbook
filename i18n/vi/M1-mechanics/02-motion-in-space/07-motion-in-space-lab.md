---
title: Thí nghiệm
source: content/M1-mechanics/02-motion-in-space/07-motion-in-space-lab.md
source_hash: "bfa8c085"
translator: agent:m1ch02
reviewed_by: ""
---

Chỉ cần một rổ quay rau và một chiếc điện thoại là bạn kiểm tra được gia tốc của chuyển động tròn. Bạn đặt điện thoại vào rổ, quay chậm, rồi xem hệ thức $a = \omega^2 r$ của @der:centripetal-acceleration có đúng không. Đây là thí nghiệm thứ hai của chương. Trong thí nghiệm thứ nhất, @lab:galileo-ramp ở @sec:galileo-folio, một viên bi rời mặt bàn và bạn so sánh parabol với các con số của Galilei.

::: lab lab:salad-spinner (Một chiếc điện thoại trong rổ quay rau) {kind=home kit=phone}
*Mục tiêu.* Đo gia tốc của một chiếc điện thoại quay trên một đường tròn, ở nhiều tốc độ quay. Kiểm tra $a = \omega^2 r$, và từ số liệu tìm khoảng cách $r$ từ cảm biến gia tốc đến trục.

*Dụng cụ.* Một rổ quay rau có nắp và một rổ bên trong bán kính khoảng $\qty{11}{cm}$, quay bằng tay cầm, dây kéo hoặc nút bấm. Một chiếc điện thoại trong vỏ mềm, có cài phyphox [@staacks2018] với thí nghiệm "Centripetal acceleration". Một chiếc khăn nhỏ hoặc một miếng vải mềm. Một cây thước. Một chiếc điện thoại thứ hai hoặc một máy tính trong cùng mạng không dây, để truy cập phyphox từ xa.

*Bố trí.* @fig:salad-spinner-setup cho thấy cách bố trí.

1. Đặt rổ quay trên bàn, lên một miếng vải ẩm để nó không trượt.
2. Dựng đứng điện thoại trong rổ, trên một cạnh dài, với mặt lưng áp vào thành rổ.
3. Chèn vải quanh điện thoại để nó không thể trượt hay đổ. Điện thoại phải ở yên một chỗ trong rổ, vì phương pháp này cần bán kính không đổi.
4. Dùng thước đo khoảng cách $r_\text{ruler}$ từ trục của rổ đến giữa điện thoại. Đóng nắp.

::: figure fig:salad-spinner-setup {fig=m1-02-salad-spinner-setup width=1}
Bố trí thí nghiệm, không theo tỉ lệ. (a) Nhìn từ trên: điện thoại đứng trên cạnh của nó, áp vào thành rổ, được chèn bằng vải. Cảm biến (chấm) nằm ở đâu đó bên trong điện thoại, cách trục một khoảng $r$. (b) Nhìn từ bên: nắp đóng, và tay cầm trên nắp làm quay rổ.
:::

*Cách làm.*

1. Trong phyphox, mở thí nghiệm "Centripetal acceleration", và bật truy cập từ xa. Bắt đầu và dừng việc ghi từ chiếc điện thoại thứ hai, để bạn không phải mở nắp. Bắt đầu ghi khi rổ đang đứng yên.
2. Quay tay cầm từ từ cho đến khi rổ quay khoảng 3 vòng mỗi giây, không hơn. Sau đó buông tay, và để rổ tự chậm dần.
3. Dừng ghi khi rổ dừng. phyphox cho độ lớn của gia tốc $a$ (không kể $g$) và tốc độ quay $\omega$ của con quay hồi chuyển, mỗi giá trị là trung bình trên $\qty{0.5}{s}$.
4. Làm lại hai lần nữa, và so sánh ba lần đo.

*Phân tích.*

1. Xuất số liệu. Lấy mười điểm trải đều trong lúc rổ chậm dần, từ tốc độ quay lớn nhất đến khoảng $\qty{6}{rad/s}$.
2. Với mỗi điểm, lấy độ tản mát của $a$ trên vài điểm lân cận làm độ bất định của nó.
3. Vẽ $a$ theo $\omega^2$. Theo @der:centripetal-acceleration, các điểm nằm trên một đường thẳng qua gốc tọa độ, với hệ số góc $r$.
4. Khớp một đường thẳng $a = r\,\omega^2 + c$, có trọng số theo các vạch sai số. Hệ số tự do $c$ có bằng không trong phạm vi độ bất định của nó không? So sánh hệ số góc với $r_\text{ruler}$.

Rổ chậm dần, nên gia tốc cũng có một phần nhỏ dọc theo chuyển động, $r\,\mathrm{d}\omega/\mathrm{d}t$, theo @eq:circular-acceleration. Với một rổ mất khoảng $\qty{20}{s}$ để chậm từ 18 xuống $\qty{6}{rad/s}$, phần này nhỏ hơn $\qty{0.1}{m/s^2}$, nhỏ hơn các vạch sai số.

*Một bản ghi mẫu.* Bảng cho mười điểm của một lần rổ chậm dần. Đây không phải là số liệu đo thật: nó được tính từ một mô hình của một lần đo như vậy. Trong mô hình, cảm biến ở cách trục $\qty{0.083}{m}$, và mỗi giá trị của $a$ có một sai số ngẫu nhiên với độ bất định $\sigma_a$ ở cột cuối. Thước cho $r_\text{ruler} = \qty{0.078}{m}$ đến giữa điện thoại.

| $\omega$ (rad/s) | $\omega^2$ (rad²/s²) | $a$ (m/s²) | $\sigma_a$ (m/s²) |
| --- | --- | --- | --- |
| 17,6 | 309,8 | 24,96 | 0,66 |
| 16,1 | 259,2 | 22,84 | 0,58 |
| 14,7 | 216,1 | 17,84 | 0,51 |
| 13,4 | 179,6 | 15,97 | 0,45 |
| 12,2 | 148,8 | 12,21 | 0,40 |
| 11,0 | 121,0 | 10,61 | 0,35 |
| 9,9 | 98,0 | 8,33 | 0,31 |
| 8,8 | 77,4 | 6,29 | 0,28 |
| 7,7 | 59,3 | 4,82 | 0,25 |
| 6,6 | 43,6 | 3,69 | 0,22 |

@fig:spinner-a-vs-omega vẽ bảng này. Phép khớp có trọng số cho hệ số góc $r = \qty{0.0848(16)}{m}$ và hệ số tự do $c = \qty{-0.06(20)}{m/s^2}$, bằng không trong phạm vi độ bất định của nó. Chi bình phương là 13,2 với 8 bậc tự do, nên các điểm tản mát vào cỡ mà các vạch sai số của chúng cho phép. Các điểm nằm trên một đường thẳng qua gốc tọa độ, như $a = \omega^2 r$ dự đoán. Hệ số góc lớn hơn $r_\text{ruler}$ một khoảng $\qty{7}{mm}$: cảm biến không nằm ở giữa điện thoại. Phép khớp xác định vị trí cảm biến với sai số khoảng $\qty{2}{mm}$, tốt hơn khi bạn dùng thước đo từ bên ngoài điện thoại. Hệ số góc cũng phù hợp với $\qty{0.083}{m}$ của mô hình, trong khoảng một độ bất định.

::: figure fig:spinner-a-vs-omega {fig=m1-02-spinner-a-vs-omega width=1}
(a) Gia tốc $a$ của bản ghi mẫu mô phỏng theo $\omega^2$, với các vạch sai số bằng một độ bất định chuẩn, và đường khớp có trọng số, hệ số góc $r = \qty{0.0848}{m}$. (b) Các phần dư quanh đường khớp. Chúng tản mát quanh không, không có độ cong: $a$ tăng theo $\omega^2$.
:::

*Bản ghi của bạn.* Vẽ đồ thị cho các lần đo của chính bạn. Ba lần đo có cho cùng một hệ số góc không? Nếu các điểm ở phía trên cong ra khỏi đường thẳng, cảm biến có thể đã chạm tới giới hạn đo của nó: một số điện thoại không đo được quá khoảng $\qty{30}{m/s^2}$. Hãy bỏ những điểm đó. Nếu các điểm tản mát nhiều hơn hẳn so với bản mẫu, điện thoại có thể đã dịch chuyển trong rổ: hãy chèn nó chặt hơn. @exr:spinner-limit dùng hệ số góc của bạn.

::: safety
Dùng rổ quay có nắp, và giữ nắp đóng khi rổ quay. Đặt điện thoại trong vỏ mềm và chèn chặt bằng vải. Quay chậm: không quá 3 vòng mỗi giây, thấp hơn nhiều so với 10 vòng mỗi giây của @ex:salad-spinner-rim. Không đưa ngón tay vào rổ cho đến khi rổ dừng hẳn. Nếu rổ rung hoặc điện thoại dịch chuyển, hãy dừng ngay.
:::
:::
