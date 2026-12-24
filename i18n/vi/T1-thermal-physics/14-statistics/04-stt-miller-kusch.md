---
title: Đo các tốc độ
source: content/T1-thermal-physics/14-statistics/04-stt-miller-kusch.md
source_hash: "16015f20"
translator: agent
reviewed_by: ""
---

Maxwell chưa bao giờ nhìn thấy một phân tử, và thời ấy không ai đo được tốc độ của một phân tử. Suốt sáu mươi năm, người ta tin đường cong của ông nhờ những gì suy ra được từ nó. Muốn thử nó một cách trực tiếp, bạn phải phân loại các nguyên tử theo tốc độ rồi đếm chúng. Những phép thử đầu tiên có từ năm 1920 và còn thô [@stern1920]. Năm 1955, R. C. Miller và P. Kusch làm việc đó ở Đại học Columbia tại New York, và các điểm đo của họ hầu như không để lại chỗ cho nghi ngờ.

## Phân loại nguyên tử theo tốc độ

Nung một mẩu kim loại nhỏ trong một cái lò kín cho tới khi nó toả ra một làn hơi loãng. Các nguyên tử của hơi bay lung tung trong lò, ở nhiệt độ của lò. Khoét một khe hẹp trên thành lò, và đặt tất cả vào chân không. Một số ít nguyên tử đi ra qua khe rồi bay thẳng, vì chúng chẳng có gì để va vào. Khe thứ hai chỉ giữ lại những nguyên tử đi theo một hướng. Đó là một *chùm* nguyên tử (@fig:stt-selector).

Bây giờ đặt một cái trống chắn đường của chùm. Nó là một hình trụ đặc, có trục nằm dọc theo chùm. Trên mặt trống có những rãnh chạy từ đầu này tới đầu kia. Không rãnh nào thẳng. Mỗi rãnh quấn quanh trống một chút. Khi trống đứng yên, không nguyên tử nào lọt qua, vì nguyên tử bay thẳng và chẳng mấy chốc đụng vào thành rãnh. Khi trống quay, thành rãnh lùi ra khỏi đường đi của nguyên tử. Với đúng một tốc độ, nó lùi vừa kịp.

::: figure fig:stt-selector {fig=t1-14-selector width=1 interactive=stt-helix}
Một cái trống phân loại nguyên tử theo tốc độ, hình không theo tỉ lệ. (a) Các nguyên tử rời lò, qua một khe và tới các rãnh của trống đang quay. Máy đếm đếm những nguyên tử lọt qua được. (b) Một rãnh, trải phẳng, dưới mắt một người quay cùng với trống. Nguyên tử có đúng tốc độ $v_0$ đi dọc chính giữa rãnh. Một nguyên tử chậm hơn và một nguyên tử nhanh hơn đụng vào thành.
:::

::: derivation der:stt-selector (Tốc độ lọt qua)
Trống có chiều dài $L$ và quay với tốc độ góc $\omega$. Từ đầu này tới đầu kia, một rãnh quấn quanh trục một góc $\varphi$.

Một nguyên tử có tốc độ $v$ bay dọc trống trong thời gian $L/v$. Trong thời gian ấy, trống quay được $\omega L/v$. Nguyên tử ở lại chính giữa rãnh nếu trống quay được đúng góc mà rãnh quấn, $\omega L/v_0 = \varphi$. Vậy
$$ v_0 = \frac{\omega L}{\varphi} . $$ {#eq:stt-selector}
Rãnh nào cũng có bề rộng. Nó cho một nguyên tử lọt qua nếu trống quay được một góc bất kì từ $\varphi - \delta$ tới $\varphi + \delta$, với $\delta$ nhỏ. Khi đó các tốc độ lọt qua là
$$ \frac{\omega L}{\varphi + \delta} < v < \frac{\omega L}{\varphi - \delta} , $$
tức một dải có bề rộng $2(\delta/\varphi)\,v_0$. Dải này rộng ra tỉ lệ với $v_0$.
:::

Quay trống nhanh hơn, và nó cho những nguyên tử nhanh hơn lọt qua. Đặt nó ở hết tốc độ quay này tới tốc độ quay khác, đếm ở mỗi mức, và bạn có phân bố của các tốc độ. Không cần chiếc đồng hồ nào bấm giờ được cho từng nguyên tử.

::: example ex:stt-rotor (Trống phải quay nhanh tới mức nào?)
Một cái trống do ta tự thiết kế có $L = \qty{0.200}{m}$ và $\varphi = 5{,}0°$. Nó phải quay nhanh bao nhiêu để cho nguyên tử có tốc độ \qty{400}{m/s} lọt qua?

*Giải.* Tính theo radian, $\varphi = 0{,}0873$. Từ @eq:stt-selector,
$$ \omega = \frac{v_0\varphi}{L} = \frac{400 \times 0.0873}{0.200} = \qty{175}{rad/s} . $$
Đó là 27,8 vòng trong một giây, hay 1670 vòng trong một phút. Một động cơ nhỏ làm được việc này.

*Kiểm tra.* Nguyên tử đi hết trống trong $0{,}200/400 = \qty{0.50}{ms}$. Trong thời gian ấy trống quay được $27{,}8 \times 0{,}00050 = 0{,}0139$ vòng, và đó là $5{,}0°$.
:::

## Máy đếm phải thấy gì

Ta dễ muốn đặt các số đếm lên đường cong của @eq:stt-maxwell-boltzmann. Chúng sẽ không khớp. Chùm nguyên tử không phải là một mẫu công bằng của chất khí, và cái trống cũng không đối xử với mọi tốc độ như nhau.

::: derivation der:stt-beam (Cường độ phía sau trống)
*Khe.* Trong mỗi giây, những nguyên tử ở đủ gần khe sẽ tới được khe. Trong một giây, nguyên tử nhanh đi được xa hơn, nên nó có thể tới từ chỗ xa hơn. Vì thế số nguyên tử có tốc độ $v$ rời lò trong một giây tỉ lệ với $v f(v)$.

*Rãnh.* Theo @der:stt-selector, dải tốc độ lọt qua có bề rộng tỉ lệ với $v$. Điều này cho thêm một thừa số $v$ nữa.

Cùng với $v^2$ đã có sẵn trong $f(v)$, cường độ khi trống đặt ở $v$ là
$$ I \propto v \cdot v \cdot f(v) \propto v^4 e^{-v^2/v_\mathrm{p}^2} . $$
Độ dốc của nó bằng không khi $4/v = 2v/v_\mathrm{p}^2$, nên đỉnh nằm ở $v_\mathrm{m} = \sqrt2\,v_\mathrm{p}$. Gọi $I_\mathrm{m}$ là cường độ ở đỉnh. Khi đó
$$ \frac{I}{I_\mathrm{m}} = \left(\frac{v}{v_\mathrm{m}}\right)^4 e^{2(1 - v^2/v_\mathrm{m}^2)} , \qquad v_\mathrm{m} = \sqrt{\frac{4k_\mathrm{B}T}{m}} . $$ {#eq:stt-beam}
:::

::: lean der:stt-beam
Lean kiểm tra phép suy ra này cho phân bố @eq:stt-maxwell-boltzmann. Với hai thừa số $v$ là giả thiết, nó chỉ ra rằng cường độ lớn nhất tại $v_\mathrm{m}$ và tìm ra đường cong $I/I_\mathrm{m}$. Lean cũng kiểm tra @der:stt-selector, với bề rộng chính xác của dải tốc độ.
:::

::: figure fig:stt-beam-law {fig=t1-14-beam-law width=0.9}
Từ chất khí tới máy đếm. Đường liền nét là phân bố của các tốc độ trong lò. Đường đứt nét là chùm phía sau khe, có thêm một thừa số $v$. Đường chấm gạch là những gì một cái trống quay cho lọt qua, có thêm hai thừa số. Cả ba được vẽ cùng một chiều cao. Tốc độ tính theo đơn vị $v_\mathrm{p}$, và các đỉnh nằm ở 1; 1,22 và 1,41.
:::

@fig:stt-beam-law cho thấy sự khác nhau. Máy đếm thấy đỉnh nằm ở một tốc độ cao hơn 41 % so với tốc độ dễ gặp nhất trong lò. Ai quên mất hai thừa số ấy sẽ tưởng lò nóng gấp đôi thực tế.

::: example ex:stt-potassium-beam (Kali ở 450 K)
Một cái lò ở \qty{450}{K} chứa kali, $M = \qty{39.10}{g/mol}$. Cái trống của @ex:stt-rotor phải quay nhanh bao nhiêu để cho nhiều nguyên tử lọt qua nhất?

*Giải.* Tốc độ dễ gặp nhất trong lò là $v_\mathrm{p} = \sqrt{2 \times 8{,}314 \times 450/0{,}03910} = \qty{437}{m/s}$. Đỉnh phía sau trống nằm ở $v_\mathrm{m} = \sqrt2 \times 437 = \qty{619}{m/s}$. Trống cho \qty{400}{m/s} lọt qua khi quay 1667 vòng trong một phút, nên nó cần $1667 \times 619/400 = 2580$ vòng trong một phút.

*Kiểm tra.* @eq:stt-beam cho $v_\mathrm{m} = \sqrt{4 \times 8{,}314 \times 450/0{,}03910} = \qty{619}{m/s}$, cùng một kết quả.
:::

## Phép thử

::: experiment xp:stt-miller-kusch (Tốc độ của nguyên tử kali và tali)
Miller và Kusch cho các nguyên tử kali và tali đi từ lò qua một cái trống quay có rãnh xoắn [@miller1955]. Họ đo cường độ ở mỗi tốc độ quay. Khi vẽ theo $v/v_\mathrm{m}$, các điểm của cả hai kim loại nằm trên đường cong của @eq:stt-beam [@grandinetti2025, p. 26].
:::

::: figure fig:stt-miller-kusch {fig=t1-14-miller-kusch width=1}
Các phép đo của Miller và Kusch. (a) Kali, ba lần đo. (b) Tali, hai lần đo. Đường liền nét là @eq:stt-beam với đỉnh đặt bằng 20. Đường đứt nét có $v^3$ thay cho $v^4$, và đường chấm có $v^2$. Cả hai có đỉnh ở cùng một chỗ. Các điểm được đọc từ hình vẽ trong một bài giảng [@grandinetti2025, p. 26], không phải từ bài báo.
:::

@fig:stt-miller-kusch có 134 điểm của năm lần đo. Bảng sau lấy vài điểm của lần tốt nhất, lần 57, với kali.

| $v/v_\mathrm{m}$ | đo được | định luật với $v^4$ | với $v^3$ | với $v^2$ |
| --- | --- | --- | --- | --- |
| 0,334 | 1,4 | 1,5 | 2,8 | 5,4 |
| 0,477 | 4,8 | 4,9 | 6,9 | 9,9 |
| 0,654 | 11,5 | 11,5 | 13,2 | 15,2 |
| 0,798 | 16,6 | 16,8 | 17,5 | 18,3 |
| 1,002 | 19,9 | 20,0 | 20,0 | 20,0 |
| 1,302 | 14,1 | 14,3 | 15,6 | 16,9 |
| 1,565 | 6,7 | 6,6 | 8,7 | 11,5 |

Cả 29 điểm của lần đo này lệch khỏi định luật không quá 0,2, tức 1 % của đỉnh. Các định luật với $v^3$ và $v^2$ lệch nhiều hơn hẳn. Vậy các điểm xác nhận đường cong, và xác nhận cả cách ta đếm các thừa số $v$.

Một nguyên tử tali nặng gấp 5,2 lần một nguyên tử kali, và nó là một kim loại khác. Thế mà các điểm của nó nằm trên cùng một đường cong. Chỉ có tỉ số $T/m$ quyết định thang của các tốc độ, đúng như @eq:stt-maxwell-boltzmann nói.

Không phải lần đo nào cũng tốt như vậy. Ở lần 31, các điểm bên trái đỉnh nằm dưới đường cong, còn các điểm bên phải nằm trên nó. Chỗ lệch nhiều nhất là 1,7. Trông như thể mọi tốc độ của lần này đều lớn hơn thực tế vài phần trăm. Chia chúng cho 1,04 thì độ lệch điển hình giảm từ 1,0 xuống 0,4. Các lần 60, 99 và 97 cũng có dấu vết của kiểu lệch ấy. Chính các tác giả cũng lưu ý rằng có dư một ít nguyên tử nhanh [@miller1955]. Một hình vẽ không cho biết sai lệch ấy từ đâu ra. Thang của các tốc độ dựa vào nhiệt độ của lò và góc $\varphi$, nên đó là hai chỗ cần xem lại.

::: check chk:stt-miller-kusch
1. Cái trống của @ex:stt-rotor quay 3000 vòng trong một phút. Nó cho tốc độ nào lọt qua?
2. Vì sao không nguyên tử nào lọt qua khi trống đứng yên?
3. Lò nóng lên từ 450 tới \qty{500}{K}. Tốc độ quay tốt nhất thay đổi theo thừa số nào?
4. Nêu hai lí do khiến máy đếm không thấy $f(v)$.
5. Tali có $M = \qty{204.4}{g/mol}$. Với một cái lò ở \qty{900}{K}, đỉnh phía sau trống nằm ở tốc độ nào?
:::
