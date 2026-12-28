---
title: Tóm tắt
source: content/S15-energy-momentum-and-rotation/10-turning-motion/summary.md
source_hash: "0e83a068"
translator: agent
reviewed_by: ""
---

- Radian. Số đo của góc theo radian bằng độ dài cung mà góc chắn trên đường tròn chia cho bán kính đường tròn, $\theta = s/r$ (@sec:rot-angle, @eq:rot-radian). Một vòng trọn vẹn là $2\pi$ rad, nên $2\pi\ \mathrm{rad} = \qty{360}{°}$ và một radian vào khoảng \qty{57.3}{°} (@eq:rot-turn). Một radian là góc chắn cung có độ dài bằng bán kính.
- Độ dài cung. Một điểm cách trục của vật đang quay một khoảng $r$ chuyển động trên cung $s = r\theta$ (@eq:rot-arc). Quy tắc này chỉ đúng khi $\theta$ đo bằng radian, và khi đó đơn vị rad mất đi trong tích. Khi cánh cửa quay một góc, tay nắm cửa đi xa hơn một điểm gần bản lề.
- Dấu. Hãy nói rõ phía mà từ đó bạn nhìn dọc theo trục quay. Nhìn từ phía đó, độ dịch chuyển góc $\Delta\theta$ ngược chiều kim đồng hồ là dương, còn cùng chiều kim đồng hồ là âm.
- Vận tốc góc. Vận tốc góc của vật bằng góc vật quay được chia cho thời gian, $\omega = \Delta\theta/\Delta t$, tính bằng rad/s (@sec:rot-angular-velocity, @eq:rot-omega). Vận tốc góc mang dấu của chiều quay. Mọi điểm của vật rắn quay được cùng một góc trong cùng một thời gian, nên cả vật có chung một vận tốc góc.
- Số vòng mỗi phút. Số rpm chia cho 60 cho tần số $f$ tính bằng héc, và chu kì là $T = 1/f$. Khi đó $\omega = 2\pi/T = 2\pi f$ (@eq:rot-period).
- Tốc độ của một điểm. Một điểm cách trục quay một khoảng $r$ chuyển động với tốc độ $v = \omega r$, trong đó $\omega$ tính bằng rad/s (@eq:rot-speed). Điểm ở xa trục quay chuyển động nhanh, còn trục quay thì đứng yên. Khi Trái Đất quay, mặt đất ở xích đạo chuyển động với tốc độ khoảng \qty{465}{m/s}.
- Gia tốc góc. Gia tốc góc bằng độ biến thiên vận tốc góc chia cho thời gian, $\alpha = \Delta\omega/\Delta t$, tính bằng rad/s² (@sec:rot-angular-acceleration, @eq:rot-alpha). Khi $\alpha$ và $\omega$ cùng dấu, vật quay nhanh dần. Khi hai dấu khác nhau, vật quay chậm dần.
- Gia tốc góc không đổi. Bốn phương trình ở @tbl:rot-twins chỉ đúng khi $\alpha$ không đổi: $\omega = \omega_0 + \alpha t$, $\Delta\theta = \frac{1}{2}(\omega_0 + \omega)t$, $\Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2$ và $\omega^2 = \omega_0^2 + 2\alpha\Delta\theta$ (@eq:rot-omega-t, @eq:rot-theta-mean, @eq:rot-theta-t, @eq:rot-omega2). Đó là các phương trình của chuyển động thẳng, với $\theta$, $\omega$ và $\alpha$ thay cho $x$, $v$ và $a$. Hãy chọn phương trình không chứa đại lượng mà bạn không biết và cũng không cần tìm.
- Gia tốc tiếp tuyến. Một điểm cách trục quay một khoảng $r$ tăng tốc dọc theo đường tròn của nó với gia tốc tiếp tuyến $a_t = \alpha r$ (@eq:rot-tangential). Quạt quay 1200 rpm, dừng đều trong \qty{8.0}{s}, có $\alpha = -\qty{15.7}{rad/s^2}$ và quay được 80 vòng trước khi dừng.
- Bài thực hành. Điện thoại đặt ngửa trên bàn xoay đọc được $\omega_z$, tức vận tốc góc của nó quanh trục hướng ra khỏi màn hình (@sec:rot-gyroscope-lab). Trên điện thoại Android, chuyển động quay ngược chiều kim đồng hồ khi nhìn từ trên xuống cho số đọc dương. Bàn xoay tự chậm dần cho đồ thị $\omega_z$ theo thời gian là một đường thẳng, và hệ số góc của đường thẳng là $\alpha$. Với số đọc mô phỏng, mâm xoay được buông ở \qty{4.20}{rad/s} chậm dần với \qty{-0.200}{rad/s^2} và dừng sau \qty{21.0}{s}. Diện tích dưới đường thẳng cho 7,02 vòng, còn số vòng đếm được là 7.
- Quan niệm sai. Các điểm của vật quay có chung một vận tốc góc, nhưng mỗi điểm có tốc độ riêng. Radian là một tỉ số, như nhau trên mọi đường tròn. Vận tốc góc, tính bằng rad/s, thuộc về cả vật, còn tốc độ, tính bằng m/s, thuộc về một điểm. Một điểm của vật quay đều vẫn có gia tốc, hướng vào tâm (@sec:rot-misconceptions).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\theta$, $\Delta\theta$ | một góc, và độ dịch chuyển góc của vật, tính bằng radian (rad) | @sec:rot-angle |
| $s$ | độ dài của một cung, tính bằng mét (m) | @sec:rot-angle |
| $r$ | bán kính đường tròn, hoặc khoảng cách từ một điểm tới trục quay, tính bằng m | @sec:rot-angle |
| $\omega$, $\omega_0$ | vận tốc góc, và giá trị của nó lúc đầu, tính bằng rad/s | @sec:rot-angular-velocity |
| $T$ | chu kì, thời gian quay một vòng, tính bằng giây (s) | @sec:rot-angular-velocity |
| $f$ | tần số, số vòng quay trong mỗi giây, tính bằng héc (Hz) | @sec:rot-angular-velocity |
| $v$ | tốc độ của một điểm trên vật đang quay, tính bằng m/s | @sec:rot-angular-velocity |
| $\alpha$ | gia tốc góc, tính bằng rad/s² | @sec:rot-angular-acceleration |
| $t$ | thời gian tính từ lúc đầu, tính bằng s | @sec:rot-angular-acceleration |
| $a_t$ | gia tốc tiếp tuyến của một điểm, tính bằng m/s² | @sec:rot-angular-acceleration |
| $\omega_z$ | số đọc của con quay hồi chuyển trong điện thoại: vận tốc góc của điện thoại quanh trục $z$ của chính nó, hướng ra khỏi màn hình, tính bằng rad/s | @sec:rot-gyroscope-lab |
