---
title: Đường đi nhanh nhất
source: content/E3-optics/02-reflection-refraction/03-rfr-least-time.md
source_hash: "d86f513e"
translator: agent
reviewed_by: ""
---

Định luật phản xạ và định luật Snell trông như hai quy tắc riêng rẽ. Có ý tưởng nào đứng sau cả hai không? Có: ánh sáng đi từ điểm này tới điểm kia theo đường mất ít thời gian nhất. Cả hai định luật đều suy ra từ đó. Cũng ý tưởng ấy cho biết ánh sáng đi thế nào ở nơi chiết suất thay đổi dần từ chỗ này sang chỗ khác. Lớp không khí nóng trên mặt đường là một ví dụ.

## Phản xạ và đường đi ngắn nhất

Ý tưởng này bắt đầu từ gương. Vào thế kỉ thứ nhất, Hero ở Alexandria xét tia sáng đi từ điểm $P$ tới điểm $Q$ qua một gương. Tia sáng đi theo đường ngắn nhất trong số các đường như vậy. Để thấy vì sao, hãy vẽ ảnh $P'$ của $P$ sau gương. Lấy một đường bất kì từ $P$ tới gương rồi tới $Q$. Nó dài bằng đường từ $P'$ tới cùng điểm đó trên gương rồi tới $Q$. Đường ngắn nhất từ $P'$ tới $Q$ là đường thẳng, và nó gặp gương tại điểm mà góc tới bằng góc phản xạ. Trong không khí, tốc độ ở đâu cũng như nhau, nên đường ngắn nhất cũng là đường nhanh nhất. Với hai vật liệu, điều đó không còn đúng.

## Người cứu hộ

Một nhân viên cứu hộ trên bãi biển thấy một người bơi gặp nạn, ở ngoài biển và xa hơn dọc bờ. Cô có nên chạy thẳng tới người đó không? Đường thẳng là đường ngắn nhất, nhưng cô chạy nhanh hơn bơi. Vì vậy cô tiết kiệm được thời gian nếu chạy xa hơn trên cát và bơi ít hơn. Nhưng nếu chạy quá xa, phần chạy thêm sẽ tốn nhiều hơn phần bơi tiết kiệm được. Điểm tốt nhất nằm đâu đó ở giữa.

::: example ex:rfr-lifeguard (Người cứu hộ)
Người cứu hộ cách mép nước \qty{20}{m}. Người bơi ở ngoài mép nước \qty{10}{m} và xa hơn \qty{30}{m} dọc bờ. Cô chạy với tốc độ \qty{6.0}{m/s} và bơi với tốc độ \qty{1.5}{m/s}. Cô nên xuống nước ở đâu, và tiết kiệm được bao nhiêu thời gian so với đường thẳng?

*Ước lượng.* Cô bơi chậm hơn chạy bốn lần. Vì vậy cô nên đi phần lớn quãng đường dọc bờ trên cát rồi bơi gần như thẳng ra. Cô xuống nước trước điểm đối diện người bơi vài mét.

*Lời giải.* Gọi $x$ là khoảng cách dọc bờ từ điểm đối diện người cứu hộ tới điểm cô xuống nước. Thời gian của cô là
$$ T(x) = \frac{\sqrt{a^2 + x^2}}{v_1} + \frac{\sqrt{b^2 + (D - x)^2}}{v_2} , $$ {#eq:rfr-lifeguard}
với $a = \qty{20}{m}$, $b = \qty{10}{m}$, $D = \qty{30}{m}$, $v_1 = \qty{6.0}{m/s}$ và $v_2 = \qty{1.5}{m/s}$. Đường thẳng gặp mép nước tại $x = 30 \times 20/30 = \qty{20}{m}$, và khi đó $T = 28{,}28/6{,}0 + 14{,}14/1{,}5 = \qty{14.14}{s}$. Thời gian ít nhất ứng với $x = \qty{27.9}{m}$ (@fig:rfr-time-curve), với $T = \qty{12.53}{s}$. Cô tiết kiệm được \qty{1.6}{s}, khoảng 11 phần trăm. Chạy tới điểm đối diện người bơi rồi bơi thẳng ra mất \qty{12.68}{s}, hơn thời gian ít nhất một chút.

*Kiểm tra.* Tại điểm tốt nhất, xét góc giữa mỗi đoạn đường của cô và pháp tuyến của mép nước. Góc này bằng $54{,}4^\circ$ trên cát và $11{,}7^\circ$ trong nước. Sin của chúng là $0{,}813$ và $0{,}203$, với tỉ số $4{,}0$, đúng bằng tỉ số hai tốc độ của cô.
:::

::: figure fig:rfr-lifeguard {fig=e3-02-lifeguard width=0.7}
Người cứu hộ $L$ và người bơi $S$. Đường thẳng (nét đứt) là đường ngắn nhất. Đường nhanh nhất (nét liền) chạy xa hơn trên cát, nơi cô di chuyển nhanh, và xuống nước tại $x = \qty{27.9}{m}$. Các góc của nó so với pháp tuyến của mép nước là $\theta_1 = 54{,}4^\circ$ và $\theta_2 = 11{,}7^\circ$.
:::

Điểm tốt nhất tuân theo một quy tắc mà ta đọc được từ đường cong. Đường cong thời gian ở @fig:rfr-time-curve nằm ngang tại điểm thấp nhất. Ở đó, thay đổi nhỏ của $x$ hầu như không làm thời gian thay đổi. Vì vậy ta cho đạo hàm của @eq:rfr-lifeguard bằng không:
$$ \frac{\mathrm{d}T}{\mathrm{d}x} = \frac{x}{v_1\sqrt{a^2 + x^2}} - \frac{D - x}{v_2\sqrt{b^2 + (D - x)^2}} = \frac{\sin\theta_1}{v_1} - \frac{\sin\theta_2}{v_2} = 0 . $$ {#eq:rfr-stationary}
Đây là @eq:rfr-huygens, điều kiện mà Huygens tìm ra từ các mặt sóng, và với $v = c/n$ nó chính là định luật Snell. Vậy tia sáng tuân theo định luật Snell thì đi theo đường nhanh nhất. Người cứu hộ tiết kiệm được nhiều thời gian nhất cũng tuân theo định luật Snell, với $1/v$ thay cho chiết suất.

::: figure fig:rfr-time-curve {fig=e3-02-time-curve width=0.75 interactive=rfr-least-time}
Thời gian $T$ của người cứu hộ theo điểm $x$ nơi cô xuống nước, @eq:rfr-lifeguard. Đường thẳng xuống nước tại $x = \qty{20}{m}$ và mất \qty{14.14}{s}. Thời gian ít nhất, \qty{12.53}{s}, ở $x = \qty{27.9}{m}$, nơi đường cong nằm ngang. Trong hình động, hãy dịch điểm cô xuống nước. Thời gian ít nhất ở nơi định luật Snell được thỏa mãn.
:::

## Nguyên lí thời gian ngắn nhất

Fermat phát biểu ý tưởng này cho ánh sáng năm 1662. Để dùng nó, ta cần thời gian dọc theo một đường bất kì. Trong vật liệu chiết suất $n$, tốc độ là $c/n$, nên thời gian bằng quang lộ của Chương 1 chia cho $c$ (@eq:lit-optical-path):
$$ T = \frac{1}{c}\int n\,\mathrm{d}s = \frac{L_\mathrm{opt}}{c} . $$ {#eq:rfr-time-path}

::: definition def:rfr-least-time (Nguyên lí thời gian ngắn nhất)
Nguyên lí thời gian ngắn nhất còn được gọi là **nguyên lí Fermat**. Theo nguyên lí này, ánh sáng đi từ điểm này tới điểm kia theo đường có thời gian dừng so với các đường lân cận. Vì thời gian bằng $L_\mathrm{opt}/c$, quang lộ $L_\mathrm{opt}$ cũng dừng. Một thay đổi nhỏ của đường đi chỉ làm thời gian thay đổi một lượng bậc hai theo thay đổi đó.
:::

Nguyên lí nói "dừng" chứ không nói "ngắn nhất" là có lí do. Trong phần lớn trường hợp, thời gian dừng là thời gian ngắn nhất, như với người cứu hộ. Nhưng với một số đường đi qua gương cong, nó lại là thời gian dài nhất. Dù thế nào, nguyên lí này cũng cho cả hai định luật của chương. Với một tốc độ, nó cho định luật phản xạ; với hai tốc độ, nó cho định luật Snell.

Nhưng làm sao ánh sáng biết đường nào nhanh nhất? Nó không cần biết, vì sóng thử mọi đường. Ánh sáng từ $P$ tới $Q$ theo mọi đường, và mỗi đường mang tới một sóng có pha $2\pi L_\mathrm{opt}/\lambda$. Gần đường dừng, pha của các đường lân cận gần như bằng nhau, và sóng của chúng cộng lại. Xa đường đó, pha thay đổi nhanh từ đường này sang đường khác, và các sóng triệt tiêu nhau. Feynman xây dựng quang học từ hình ảnh này [@feynman1963]. Tia sáng là tập hẹp các đường có sóng cộng lại với nhau. Đó cũng là lí do mô hình tia sáng không còn đúng với các lỗ mở cỡ bước sóng (@sec:lit-rays).

## Ảo ảnh và chiết suất biến thiên

Cho tới giờ, chiết suất chỉ thay đổi tại các mặt phân cách sắc nét. Chuyện gì xảy ra khi nó thay đổi đều theo độ cao, như trong không khí trên mặt đường nóng? Khi đó tia sáng cong dần. Để thấy nó cong thế nào, hãy chia không khí thành các lớp phẳng mỏng. Tại mỗi mặt phân cách, $n\sin\theta$ giữ nguyên, nên dọc cả tia sáng
$$ n(y)\cos\alpha = n_0\cos\alpha_0 , $$ {#eq:rfr-graded}
trong đó $\alpha = 90^\circ - \theta$ là góc của tia sáng phía trên hoặc phía dưới phương ngang. Chiết suất và góc tại điểm đầu của tia là $n_0$ và $\alpha_0$. Ở nơi $n$ giảm, $\cos\alpha$ tăng và tia quay dần về phương ngang. Vì vậy tia sáng luôn cong về phía chiết suất lớn hơn.

Không khí là một vật liệu có chiết suất biến thiên như thế. Chiết suất trừ một của nó tỉ lệ với khối lượng riêng, nên ở áp suất cố định, $n - 1$ giảm khi nhiệt độ tăng. Trên mặt đường dưới nắng, không khí sát lớp nhựa đường nóng, và $n$ nhỏ nhất ở mặt đường. Tia sáng từ bầu trời đi xuống dưới góc nhỏ bị cong lên trước khi tới mặt đường. Rồi nó đi lên tới mắt (@fig:rfr-mirage). Mắt thấy bầu trời ở dưới đường chân trời, trên mặt đường, và bộ não hiểu đó là nước. Đây là ảo ảnh dưới: ảnh nằm thấp hơn vật.

::: figure fig:rfr-mirage {fig=e3-02-mirage width=1}
Ảo ảnh trên mặt đường nóng. Không khí nóng nhất ở mặt đường, nên chiết suất nhỏ nhất ở đó. Tia sáng từ bầu trời đi xuống dưới góc nhỏ bị cong lên và tới mắt từ phía dưới đường chân trời. Mắt thấy bầu trời trên mặt đường, như thể nước đang phản chiếu nó. Các góc được vẽ lớn hơn thực tế khoảng 50 lần.
:::

::: example ex:rfr-mirage (Ảo ảnh ở xa bao nhiêu?)
Vào ngày nắng, mặt đường ở \qty{50}{°C}, còn không khí ở ngang tầm mắt, độ cao \qty{1.5}{m}, ở \qty{20}{°C}. Ở \qty{20}{°C} và áp suất thường, chiết suất của không khí là $1 + 2{,}73 \times 10^{-4}$. Tìm góc lớn nhất dưới phương ngang mà mắt còn thấy ảo ảnh, và khoảng cách tại đó ảo ảnh bắt đầu.

*Ước lượng.* Chiết suất chênh lệch vài phần $10^5$, nên góc là căn bậc hai của vài phần $10^5$, cỡ vài miliradian. Ở độ cao \qty{1.5}{m}, điều đó cho vài trăm mét.

*Lời giải.* $n - 1$ tỉ lệ với khối lượng riêng, mà khối lượng riêng tỉ lệ với $1/T$ ở áp suất cố định. Tại mặt đường,
$$ n_\mathrm{road} - 1 = 2.73 \times 10^{-4} \times \frac{293}{323} = 2.48 \times 10^{-4} , $$
nên chiết suất ở mắt lớn hơn một lượng $\Delta n = 2{,}5 \times 10^{-5}$. Tia rời mắt hướng xuống dưới góc $\alpha$ sẽ sượt qua mặt đường tại nơi góc của nó bằng không. Theo @eq:rfr-graded, $n_\mathrm{eye}\cos\alpha = n_\mathrm{road}$. Với góc nhỏ, $\cos\alpha \approx 1 - \alpha^2/2$, nên
$$ \alpha = \sqrt{\frac{2\Delta n}{n}} = \sqrt{5.1 \times 10^{-5}} = \qty{7.1e-3}{rad} = 0.41^\circ . $$
Các tia rời mắt dưới góc nhỏ hơn góc này sẽ quay lên trước khi tới mặt đường. Dọc theo chúng, mắt thấy bầu trời. Đường thẳng nghiêng $0{,}41^\circ$ dưới phương ngang từ độ cao \qty{1.5}{m} gặp mặt đường ở $1{,}5/0{,}0071 = \qty{210}{m}$. Ảo ảnh bắt đầu ở phía trước khoảng \qty{200}{m}.

*Kiểm tra.* Góc nhỏ hơn nửa độ. Vì thế ảo ảnh nằm trên một dải mỏng sát đường chân trời, còn mặt đường gần đó trông khô. Trong thực tế, không khí chỉ nóng nhất ở vài xentimét sát mặt đường. Vì vậy tia sáng cong chủ yếu ở gần mặt đường, và khoảng cách này chỉ là ước lượng.
:::

Cũng quy tắc ấy có thể giam ánh sáng. Sợi quang chiết suất biến thiên có chiết suất của thủy tinh lớn nhất trên trục. Tia rời xa trục bị cong trở lại về phía trục, và tia sáng đi theo đường lượn sóng dọc sợi quang. @sec:rfr-fibres dùng điều này.

::: check chk:rfr-least-time
1. Tia sáng đi từ $P$ tới gương rồi tới $Q$. Vì sao đường có hai góc bằng nhau là đường ngắn nhất?
2. Trong bài toán người cứu hộ, cô chạy và bơi với cùng tốc độ. Cô xuống nước ở đâu?
3. Tia sáng đi qua \qty{2.0}{cm} thủy tinh có $n = 1{,}50$ và \qty{3.0}{cm} nước có $n = 1{,}333$. Tìm quang lộ và thời gian.
4. Trên mặt biển lạnh, không khí sát mặt nước lạnh hơn. Tia sáng đi gần như nằm ngang bị cong về phía nào?
5. Vì sao nguyên lí nói "dừng" mà không nói "ngắn nhất"?
:::
