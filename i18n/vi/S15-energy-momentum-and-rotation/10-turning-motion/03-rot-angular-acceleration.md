---
title: Gia tốc góc
source: content/S15-energy-momentum-and-rotation/10-turning-motion/03-rot-angular-acceleration.md
source_hash: "43b98883"
translator: agent
reviewed_by: ""
---

Tắt quạt bàn, cánh quạt không dừng ngay. Chúng quay chậm dần trong vài giây, và còn quay thêm nhiều vòng nữa rồi mới dừng hẳn. Cánh quạt quay thêm bao nhiêu vòng? Các phương trình của chuyển động thẳng ở Tập S14 sẽ cho câu trả lời. Chỉ cần thay mỗi đại lượng bằng đại lượng tương ứng của chuyển động quay.

## Quay nhanh dần và chậm dần

Bánh xe quay nhanh dần hoặc chậm dần có vận tốc góc thay đổi. **Gia tốc góc** $\alpha$ (chữ cái Hi Lạp alpha) là độ biến thiên vận tốc góc chia cho thời gian biến thiên [@urone2022, Section 10.1]:
$$ \alpha = \frac{\Delta\omega}{\Delta t} . $$ {#eq:rot-alpha}
Đơn vị của gia tốc góc là radian trên giây bình phương, rad/s². Hãy so sánh với @eq:acc-definition, $a = \Delta v/\Delta t$, ở @sec:acc-changing-velocity. Bánh xe tăng từ \qty{2.0}{rad/s} lên \qty{5.0}{rad/s} trong \qty{1.5}{s} có $\alpha = \qty{2.0}{rad/s^2}$. Vận tốc góc của bánh xe tăng thêm \qty{2.0}{rad/s} sau mỗi giây. Gia tốc góc không đổi cộng thêm cùng một lượng sau mỗi giây, như gia tốc không đổi làm với vận tốc.

Dấu của $\alpha$ theo quy tắc dấu ở @sec:rot-angular-velocity. Khi $\alpha$ cùng dấu với $\omega$, vật quay nhanh dần. Khi hai dấu khác nhau, vật quay chậm dần. Quạt quay ngược chiều kim đồng hồ có $\omega > 0$, nên khi quạt chậm dần, $\alpha < 0$. Bánh xe quay cùng chiều kim đồng hồ có $\omega < 0$. Khi bánh xe chậm dần từ $-\qty{10}{rad/s}$ tới $-\qty{5}{rad/s}$, độ biến thiên là $\Delta\omega = +\qty{5}{rad/s}$, nên gia tốc góc của bánh xe dương.

Trên đồ thị của $\omega$ theo thời gian, $\alpha$ là độ dốc. Cũng như vậy, gia tốc là độ dốc của đồ thị vận tốc theo thời gian, như @sec:acc-velocity-graphs đã cho thấy. Gia tốc góc không đổi cho một đường thẳng, và đường càng dốc thì vận tốc góc thay đổi càng nhanh. Điều gì làm vật quay nhanh dần hoặc chậm dần? Đó là mômen lực tổng, và Chương 11 cho biết một mômen lực cho trước gây ra gia tốc góc bao nhiêu.

## Bốn phương trình khi vận tốc góc thay đổi đều

Khi $\alpha$ không đổi, chuyển động quay tuân theo cùng các quy tắc như chuyển động thẳng có gia tốc không đổi. @sec:acc-equations đã xây dựng bốn phương trình từ hai điều: định nghĩa của gia tốc, và đồ thị vận tốc theo thời gian là đường thẳng. Cả hai điều đều đúng ở đây, với $\Delta\theta$ thay cho $\Delta x$, $\omega$ thay cho $v$ và $\alpha$ thay cho $a$, @tbl:rot-twins. Vậy bốn phương trình được chuyển sang, mỗi phương trình đặt cạnh phương trình tương ứng ở Tập S14 [@ling2016, Section 10.2]:
$$ \omega = \omega_0 + \alpha t \qquad (v = v_0 + at) , $$ {#eq:rot-omega-t}
$$ \Delta\theta = \frac{1}{2}(\omega_0 + \omega)\,t \qquad \left(\Delta x = \frac{1}{2}(v_0 + v)\,t\right) , $$ {#eq:rot-theta-mean}
$$ \Delta\theta = \omega_0 t + \frac{1}{2}\alpha t^2 \qquad \left(\Delta x = v_0 t + \frac{1}{2}at^2\right) , $$ {#eq:rot-theta-t}
$$ \omega^2 = \omega_0^2 + 2\alpha\,\Delta\theta \qquad (v^2 = v_0^2 + 2a\,\Delta x) . $$ {#eq:rot-omega2}
Các phương trình tương ứng là @eq:acc-v, @eq:acc-x-mean, @eq:acc-x và @eq:acc-v2. Ở đây $\omega_0$ là vận tốc góc lúc đầu, còn $\omega$ là vận tốc góc sau thời gian $t$. Quy tắc chọn phương trình vẫn như cũ: hãy dùng phương trình bỏ ra đại lượng mà bạn không biết và không cần tìm. Chuyển động quay có một điều mà chuyển động thẳng không có: vật quay trở lại vị trí cũ hết lần này tới lần khác. Các phương trình vẫn đúng, vì độ dịch chuyển góc tiếp tục tăng khi vượt quá một vòng, như ở @sec:rot-angle. Hãy chia độ dịch chuyển góc cho $2\pi$ để đếm số vòng.

| chuyển động trên một đường thẳng | chuyển động quay quanh một trục cố định |
| --- | --- |
| độ dịch chuyển $\Delta x$, tính bằng m | độ dịch chuyển góc $\Delta\theta$, tính bằng rad |
| vận tốc $v$, tính bằng m/s | vận tốc góc $\omega$, tính bằng rad/s |
| gia tốc $a$, tính bằng m/s² | gia tốc góc $\alpha$, tính bằng rad/s² |
| thời gian $t$, tính bằng s | thời gian $t$, tính bằng s |

: Mỗi đại lượng của chuyển động thẳng và đại lượng tương ứng của chuyển động quay. Thời gian như nhau ở cả hai. {#tbl:rot-twins}

::: example ex:rot-fan (Quạt quay chậm dần)
Nhìn từ phía trước, quạt bàn quay ngược chiều kim đồng hồ ở 1200 rpm. Sau khi tắt, quạt chậm dần đều và dừng lại sau \qty{8.0}{s}. Tìm gia tốc góc của quạt và số vòng quạt quay được trước khi dừng.

Dữ kiện: 1200 vòng trong \qty{60}{s}; $\omega = 0$ tại $t = \qty{8.0}{s}$.

Ước lượng: 20 vòng mỗi giây vào khoảng \qty{125}{rad/s}, và quạt mất hết vận tốc góc này trong \qty{8}{s}, tức khoảng \qty{16}{rad/s} mỗi giây. Trung bình quạt quay với một nửa tốc độ góc ban đầu, 10 vòng mỗi giây, nên quay được khoảng 80 vòng.

*Lúc đầu.* 1200 rpm là 1200 vòng trong \qty{60}{s}, nên $f = \qty{20.0}{Hz}$. Theo @eq:rot-period, $\omega_0 = 2\pi f = \qty{125.7}{rad/s}$.

*Gia tốc góc.* Theo @eq:rot-omega-t với $\omega = 0$,
$$ \alpha = \frac{\omega - \omega_0}{t} = \frac{0 - \qty{125.7}{rad/s}}{\qty{8.0}{s}} = -\qty{15.7}{rad/s^2} . $$
Dấu trừ cho thấy chuyển động quay ngược chiều kim đồng hồ của quạt đang chậm dần.

*Góc quay.* @eq:rot-theta-mean không chứa $\alpha$, nên không cần đến giá trị đã làm tròn của $\alpha$:
$$ \Delta\theta = \frac{1}{2}(\omega_0 + \omega)\,t = \frac{1}{2} \times (\qty{125.7}{rad/s} + 0) \times \qty{8.0}{s} = \qty{502.8}{rad} , $$
hay \qty{503}{rad} với ba chữ số có nghĩa. Một vòng là $2\pi$ rad, nên quạt quay được $502{,}8/2\pi = 80{,}0$ vòng.

Đơn vị: $(\mathrm{rad/s})/\mathrm{s} = \mathrm{rad/s^2}$; $\mathrm{rad/s} \times \mathrm{s} = \mathrm{rad}$.

Kiểm tra: @eq:rot-theta-t cũng cho $\qty{125.7}{rad/s} \times \qty{8.0}{s} - \frac{1}{2} \times \qty{15.7}{rad/s^2} \times (\qty{8.0}{s})^2 = \qty{503}{rad}$. Nếu không chậm dần, quạt sẽ quay được \qty{1005}{rad} trong \qty{8.0}{s}, gấp đôi. Khi dừng đều từ tốc độ góc ban đầu, quạt chỉ quay được một nửa góc đó.
:::

::: figure fig:rot-slowdown {fig=s15-10-slowdown width=0.7 interactive=rot-slowdown}
Vận tốc góc của quạt ở @ex:rot-fan theo thời gian, từ 125,7 rad/s lúc tắt tới không tại 8,0 s. Hãy nhìn độ dốc không đổi, và diện tích tô màu dưới đường thẳng, chính là góc quay.
:::

Diện tích dưới đường thẳng ở @fig:rot-slowdown là một tam giác, và diện tích đó là góc quay. Quạt quay được 60 vòng trong \qty{4.0}{s} đầu, nhưng chỉ 20 vòng trong \qty{4.0}{s} cuối, vì gần cuối quạt quay chậm. Trong hình động, bạn có thể đặt tốc độ góc ban đầu và thời gian dừng. Hãy quan sát độ dốc và diện tích thay đổi.

## Gia tốc tiếp tuyến

Điểm nào trên cánh quạt chậm lại nhanh nhất? Tại mỗi thời điểm, một điểm cách trục quay một khoảng $r$ có tốc độ $v = \omega r$, theo @eq:rot-speed. Khi vận tốc góc thay đổi một lượng $\Delta\omega$, tốc độ của điểm thay đổi một lượng $\Delta v = r\,\Delta\omega$. Chia cho thời gian $\Delta t$, ta được độ biến thiên tốc độ trong mỗi giây:
$$ a_t = \alpha r . $$ {#eq:rot-tangential}
Đại lượng $a_t$ này là gia tốc tiếp tuyến của điểm, hướng theo tiếp tuyến của đường tròn mà điểm vạch ra, @fig:rot-blade. Những điểm ở xa trục quay nhanh dần hoặc chậm dần nhiều nhất. Mọi điểm của cánh quạt có chung một gia tốc góc, cũng như có chung một vận tốc góc. Một điểm gần bầu quạt, cách trục \qty{0.05}{m}, có gia tốc tiếp tuyến chỉ bằng một phần tư so với điểm cách trục \qty{0.20}{m}.

::: example ex:rot-blade (Đầu cánh quạt)
Một điểm trên cánh của quạt ở @ex:rot-fan cách trục \qty{0.20}{m}. Tìm gia tốc tiếp tuyến của điểm đó khi quạt chậm dần.

Dữ kiện: $\alpha = -\qty{15.7}{rad/s^2}$; $r = \qty{0.20}{m}$.

Ước lượng: $16 \times 0{,}2$ vào khoảng 3, nên độ lớn vào khoảng \qty{3}{m/s^2}.

*Gia tốc tiếp tuyến.* Theo @eq:rot-tangential,
$$ a_t = \alpha r = -\qty{15.7}{rad/s^2} \times \qty{0.20}{m} = -\qty{3.14}{m/s^2} , $$
hay \qty{3.1}{m/s^2} về độ lớn. Dấu trừ cho thấy gia tốc ngược chiều chuyển động của điểm, và điểm đang chậm dần.

Đơn vị: $\mathrm{rad/s^2} \times \mathrm{m} = \mathrm{m/s^2}$.

Kiểm tra: lúc đầu điểm có tốc độ $v_0 = \omega_0 r = \qty{125.7}{rad/s} \times \qty{0.20}{m} = \qty{25.1}{m/s}$. Điểm mất hết tốc độ này trong \qty{8.0}{s}, và $\qty{25.1}{m/s}/\qty{8.0}{s} = \qty{3.14}{m/s^2}$. Một điểm tại trục, với $r = 0$, không có gia tốc tiếp tuyến.
:::

::: figure fig:rot-blade {fig=s15-10-blade width=0.5}
Cánh quạt nhìn từ phía trước khi quạt chậm dần. Tại một điểm cách trục 0,20 m, vận tốc hướng theo tiếp tuyến, còn gia tốc tiếp tuyến hướng theo chiều ngược lại.
:::

Góc, vận tốc góc và gia tốc góc giờ đây mô tả được mọi chuyển động quay quanh một trục cố định. Math 3.0 trình bày độ dốc của đồ thị ở math3:S14, Chương 2. Chương 11 đưa vào mômen quán tính, đại lượng nối mômen lực tổng với gia tốc góc mà nó gây ra. Ở trình độ đại học, Tập M1 trình bày chuyển động quay ở Chương 2 và Chương 8.

::: check chk:rot-angular-acceleration
1. Bánh xe quay nhanh dần đều từ \qty{2.0}{rad/s} lên \qty{8.0}{rad/s} trong \qty{3.0}{s}. Tìm gia tốc góc của bánh xe.
2. Tìm gia tốc tiếp tuyến của một điểm cách trục \qty{0.25}{m} trên bánh xe ở câu 1.
3. Đĩa bắt đầu quay từ trạng thái đứng yên với gia tốc góc \qty{4.0}{rad/s^2}. Tìm vận tốc góc của đĩa sau \qty{5.0}{s} và góc đĩa quay được trong thời gian đó.
4. Bánh xe đang quay với tốc độ góc \qty{30}{rad/s} thì chậm dần đều tới khi dừng, trong lúc đó quay được \qty{60}{rad}. Hãy chọn một phương trình, rồi tìm gia tốc góc.
5. Nhìn từ phía trước, bánh xe quay cùng chiều kim đồng hồ và nhanh dần. Cho biết dấu của vận tốc góc và của gia tốc góc.
:::
