---
title: Tóm tắt
source: content/E2-electronics/02-signals-in-time-and-frequency/summary.md
source_hash: "76b5c6ef"
translator: agent
reviewed_by: ""
---

- Tín hiệu là một hiệu điện thế mang thông tin qua cách nó thay đổi. Một hàm sin $A\cos(\omega t + \varphi)$ có biên độ, tần số $f = \omega/(2\pi)$ và pha. Một độ trễ $t_\mathrm{d}$ làm hàm sin có pha $-\omega t_\mathrm{d}$, tăng theo tần số.
- Một tín hiệu tuần hoàn là tổng của các hàm sin có tần số bằng tần số của nó và bằng các bội nguyên của tần số đó, gọi là các hoạ âm. Sóng vuông chỉ có các hoạ âm lẻ, với biên độ giảm như $1/n$; các bước nhảy của nó cần đến các hoạ âm bậc cao. Phổ của một tín hiệu là danh sách các biên độ theo tần số.
- Trung bình bình phương của một tổng các hàm sin khác tần số, cộng với một phần không đổi, bằng tổng các trung bình bình phương của từng phần. Thành phần cơ bản của sóng vuông mang $8/\pi^2 = 0{,}811$ trung bình bình phương của nó.
- Một mạng tuyến tính biến một hàm sin thành một hàm sin cùng tần số. Đáp ứng tần số $H(\omega) = \hat{V}_\mathrm{out}/\hat{V}_\mathrm{in}$ của nó là một số phức ở mỗi tần số: độ lớn là hệ số khuếch đại, góc là độ lệch pha. Ta tìm nó từ các tổng trở của E1, như với một mạch chia điện áp gồm các điện trở.
- Bộ lọc thông thấp RC có $H = 1/(1 + \mathrm{i}\omega/\omega_\mathrm{c})$, với tần số gãy $f_\mathrm{c} = 1/(2\pi RC)$. Tại tần số gãy, hệ số khuếch đại là $1/\sqrt{2}$ và độ lệch pha là $-45^\circ$; ở xa phía trên, hệ số khuếch đại giảm như $f_\mathrm{c}/f$ và độ lệch pha dừng ở $-90^\circ$. Một hàm sin chậm đi ra muộn một khoảng $RC$.
- Bộ lọc thông cao RC, với tín hiệu ra lấy trên điện trở, là ảnh qua gương của nó: nó chặn hiệu điện thế không đổi, có $1/\sqrt{2}$ và $+45^\circ$ tại tần số gãy, và cho tần số cao đi qua. Một tụ ghép là một bộ lọc thông cao, và tần số gãy của nó phải nằm thấp hơn hẳn tần số thấp nhất cần giữ lại.
- Mọi kết quả này đúng khi không có gì nối vào đầu ra. Một tải làm thay đổi hệ số khuếch đại và tần số gãy, như một đồng hồ đo làm thay đổi một mạch chia điện áp.
- Hệ số khuếch đại tính theo đêxiben là $20\log_{10}\lvert H\rvert$. Hệ số 10 là $20$ dB, hệ số 2 là $6$ dB, và tần số gãy là điểm $-3$ dB. Số đêxiben của các tầng trong một chuỗi, khi không có hiệu ứng tải, được cộng lại.
- Đồ thị Bode vẽ hệ số khuếch đại tính theo đêxiben và độ lệch pha theo tần số trên trục logarit. Đường phác thẳng của bộ lọc thông thấp RC nằm ngang đến tần số gãy và giảm $20$ dB mỗi đêcac phía trên nó, và không bao giờ lệch quá $3{,}01$ dB. Mỗi thừa số $\omega$ ở mẫu số cho $20$ dB mỗi đêcac.
- Một sóng vuông ở tần số gãy của bộ lọc thông thấp vẫn giữ gần đủ biên độ dao động; các hàm sin và hằng số thời gian của E1 cho cùng một dạng sóng, với các góc bị bo tròn. Một bộ lọc không cắt gọn tại tần số gãy của nó.
- Mạch RLC nối tiếp cho một bộ lọc thông dải khi lấy tín hiệu trên $R$, với $H = 1/(1 + \mathrm{i}Q(x - 1/x))$: đỉnh ở $f_0$, bề rộng dải thông là $f_0/Q$, và độ dốc hai bên là $20$ dB mỗi đêcac. Lấy trên $C$, nó cho một bộ lọc thông thấp bậc hai, với hệ số khuếch đại $Q$ tại $f_0$ và độ dốc $40$ dB mỗi đêcac phía trên.
- Đáp ứng bậc thang của bộ lọc thông thấp RLC vọt lố và dao động khi $Q > 0{,}5$, với độ vọt lố $\mathrm{e}^{-\pi\gamma/\omega_\mathrm{d}}$, và tăng chậm không vọt lố khi $Q \le 0{,}5$. Một đỉnh cao trong đáp ứng tần số đi đôi với dao động kéo dài theo thời gian: dao động kéo dài chừng $Q$ chu kì.
- Đáp ứng bậc thang và đáp ứng tần số mô tả cùng một mạch. Thời gian tăng $t_\mathrm{r}$, từ 10 % đến 90 % của một bước nhảy, và tần số gãy của một bộ lọc thông thấp không có đỉnh thoả mãn $t_\mathrm{r}f_\mathrm{c} \approx 0{,}35$; với bộ lọc thông thấp RC, $t_\mathrm{r} = RC\ln 9$. Thời gian tăng của các tầng trong một chuỗi cộng lại gần đúng theo bình phương.
- Một sóng vuông đi qua bộ lọc thông thấp giữ được các mức của nó nhưng mất các sườn dựng đứng; đi qua bộ lọc thông cao thì nó giữ được các sườn, còn các đoạn đỉnh bị sụt, một lượng bằng $\pi f_\mathrm{L}/f$ của biên độ khi tần số gãy $f_\mathrm{L}$ nằm thấp hơn hẳn tần số $f$ của sóng.
- Mô hình mạch thông số tập trung, trong đó mỗi sợi dây là một nút, còn đúng khi mạch ngắn so với bước sóng, $\ell < \lambda/10 = v/(10f)$, hoặc, với các sườn, khi độ trễ dọc theo nó nhỏ hơn chừng $t_\mathrm{r}/3{,}5$. Một thay đổi truyền dọc theo cáp với tốc độ $v = 1/\sqrt{L'C'}$, khoảng hai phần ba $c$, và sợi cáp có tổng trở đặc tính $Z_0 = \sqrt{L'/C'}$. Ngay trong mô hình mạch thông số tập trung, một sợi dây vẫn là một điện trở và một độ tự cảm nhỏ.
- Card âm thanh là một máy phát và máy ghi hai kênh cho dải khoảng $\qty{20}{Hz}$ đến $\qty{20}{kHz}$. Đầu vào của nó là một bộ lọc thông cao với $f_\mathrm{L}$ cỡ vài héc, có điện trở vào từ $\qty{10}{kΩ}$ đến $\qty{50}{kΩ}$ và toàn thang gần $\qty{1}{V}$, vượt quá mức đó thì bị xén đỉnh; nó lấy mẫu chẳng hạn ở $\qty{48}{kHz}$ và chỉ ghi được các tần số dưới một nửa con số đó. Các con số của nó trở thành vôn sau khi hiệu chuẩn theo một đồng hồ vạn năng, và đầu vào của nó phải được giữ tránh xa điện lưới và các hiệu điện thế lớn.
- Đồ thị Bode được đo bằng cách đọc tín hiệu vào và tín hiệu ra của một bộ lọc trên hai kênh, rồi lấy tỉ số các biên độ và hiệu các pha, tìm được bằng cách khớp một hàm sin. Trước khi lắp mạch, hãy làm thử phép đo trong đầu với các số liệu thật: tải của đầu vào, điện trở của cuộn cảm và toàn thang làm thay đổi kết quả đọc được, và các mô hình phải tính đến chúng.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $H(\omega)$ | đáp ứng tần số của một mạng | @sec:sig-frequency-response |
| $\omega_\mathrm{c}$ | tần số góc gãy của một bộ lọc bậc một, $1/(RC)$ | @sec:sig-frequency-response |
| $f_\mathrm{c}$ | tần số gãy của một bộ lọc bậc một, $1/(2\pi RC)$ | @sec:sig-frequency-response |
| $G_\mathrm{dB}$ | hệ số khuếch đại tính theo đêxiben, $20\log_{10}\lvert H\rvert$ | @sec:sig-bode |
| $x$ | tỉ số của tần số và tần số cộng hưởng, $\omega/\omega_0$ | @sec:sig-second-order |
| $t_\mathrm{r}$ | thời gian tăng của một đáp ứng bậc thang, từ 10 % đến 90 % | @sec:sig-time-and-frequency |
| $f_\mathrm{L}$ | tần số gãy của một bộ lọc thông cao ở đầu dưới của một dải tần | @sec:sig-time-and-frequency |
| $\ell$ | chiều dài của một mạch hay một sợi cáp | @sec:sig-lumped |
| $L'$ | độ tự cảm của một sợi cáp trên mỗi mét | @sec:sig-lumped |
| $C'$ | điện dung của một sợi cáp trên mỗi mét | @sec:sig-lumped |
| $Z_0$ | tổng trở đặc tính của một sợi cáp | @sec:sig-lumped |
| $C_\mathrm{in}$ | tụ ghép của một đầu vào | @sec:sig-sound-card |
