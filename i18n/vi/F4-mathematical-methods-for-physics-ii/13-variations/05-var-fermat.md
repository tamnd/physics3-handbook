---
title: Ánh sáng đi theo đường nhanh nhất
source: content/F4-mathematical-methods-for-physics-ii/13-variations/05-var-fermat.md
source_hash: "d592f23d"
translator: agent
reviewed_by: ""
---

Ngọn đèn treo cao \qty{1.20}{m} trên mặt ao trong vườn. Viên sỏi nằm sâu \qty{0.80}{m} dưới nước, xa hơn \qty{1.50}{m} theo phương ngang. Bạn thấy viên sỏi vì ánh sáng từ ngọn đèn tới được nó. Ánh sáng đi thẳng trong không khí và đi thẳng trong nước, nhưng bị gãy ở chỗ băng qua mặt nước. Vì sao nó băng qua mặt nước ở chỗ này mà không ở chỗ khác? Câu trả lời là phiếm hàm lâu đời nhất của vật lí: thời gian ánh sáng đi hết đường đi.

## Thời gian đi của tia sáng

Trong môi trường chiết suất $n$, ánh sáng đi với tốc độ $c/n$. Đoạn $\mathrm{d}s$ của đường đi mất thời gian $n\,\mathrm{d}s/c$, nên cả đường đi mất
$$ T = \frac{1}{c}\int n\,\mathrm{d}s . $$ {#eq:var-light-time}
Đây là một phiếm hàm, giống thời gian của hạt trong @eq:var-time. Ở đó tốc độ tăng theo độ sâu như $\sqrt{2gy}$; ở đây tốc độ là $c/n$, và $n$ có thể thay đổi từ chỗ này sang chỗ khác.

Năm 1662, Fermat phát biểu rằng ánh sáng đi từ điểm này tới điểm kia theo đường có thời gian ngắn nhất [@fermat1891]. Dạng hiện đại nói dừng, chứ không nói ngắn nhất. Quy tắc sau gọi là **nguyên lí Fermat**: trong các đường có cùng hai đầu, đường đi của tia sáng làm @eq:var-light-time dừng. Trong một môi trường, thời gian bằng độ dài chia cho $c/n$, và đường đi dừng là đường thẳng của @sec:var-euler-lagrange. Trong hai môi trường, đường đi gồm hai đoạn thẳng nối nhau tại mặt phân cách.

Nguyên lí không nói rằng ánh sáng thử các đường rồi chọn lấy một. Tại mỗi điểm, ánh sáng tuân theo các quy luật của sóng, và đường đi tuân theo các quy luật ấy thì làm thời gian dừng. Cũng vậy, con lắc của @sec:var-action tuân theo định luật Newton tại mỗi thời điểm và làm tác dụng dừng. E3, Chương 2 giải thích sóng làm điều đó ra sao.

## Định luật Snell từ một con số

Khi tia sáng gồm hai đoạn thẳng, cả đường đi được xác định bởi một con số: điểm $x$ nơi nó gặp mặt nước (@fig:var-snell). Đặt ngọn đèn ở độ cao $a$ trên mặt nước, còn viên sỏi ở độ sâu $b$ dưới mặt nước và xa hơn một khoảng $D$. Thời gian là
$$ T(x) = \frac{n_1\sqrt{a^2 + x^2} + n_2\sqrt{b^2 + (D - x)^2}}{c} , $$
và phiếm hàm đã trở thành hàm của một biến. Đạo hàm của hàm này bằng không tại chỗ
$$ \frac{n_1x}{\sqrt{a^2 + x^2}} = \frac{n_2(D - x)}{\sqrt{b^2 + (D - x)^2}} , \qquad n_1\sin\theta_1 = n_2\sin\theta_2 , $$ {#eq:var-snell}
với $\theta_1$ và $\theta_2$ là góc của hai đoạn so với phương thẳng đứng. Đây là định luật khúc xạ Snell. Chiết suất lớn hơn làm tia sáng dốc hơn, gần phương thẳng đứng hơn. Nhờ vậy tia sáng đi quãng ngắn hơn trong môi trường chậm.

::: example ex:var-pebble (Tia sáng từ ngọn đèn tới viên sỏi)
*Bài toán.* Ngọn đèn ở độ cao $a = \qty{1.20}{m}$ trên mặt ao, viên sỏi ở độ sâu $b = \qty{0.80}{m}$ và xa $D = \qty{1.50}{m}$ theo phương ngang. Nước có $n_2 = 1{,}333$, không khí có $n_1 = 1{,}000$. Tìm chỗ tia sáng đi vào nước, hai góc của tia, và tia sáng nhanh hơn đường thẳng bao nhiêu.

*Ước lượng.* Đường thẳng từ ngọn đèn tới viên sỏi gặp mặt nước tại $x = Da/(a + b) = \qty{0.90}{m}$. Ánh sáng đi chậm hơn trong nước, nên tia sáng phải vào nước xa hơn, để quãng đường trong nước ngắn lại.

*Lời giải.* Chia đôi khoảng từ $x = 0$ đến $x = D$ theo dấu của $\mathrm{d}T/\mathrm{d}x$, ta được $x = \qty{1.047}{m}$. Đoạn trong không khí dài \qty{1.592}{m} và hợp với phương thẳng đứng góc $\theta_1 = 41{,}1^\circ$. Đoạn trong nước dài \qty{0.920}{m} và hợp góc $\theta_2 = 29{,}5^\circ$. Thời gian là
$$ T = \frac{1.592\ \unit{m} + 1.333\times 0.920\ \unit{m}}{\qty{2.998e8}{m/s}} = \qty{9.400}{ns} . $$
Đường thẳng mất \qty{9.450}{ns}, lâu hơn \qty{50}{ps}.

*Kiểm tra.* Ta có $n_1\sin\theta_1 = 0{,}657$ và $n_2\sin\theta_2 = 1{,}333\times 0{,}493 = 0{,}657$, nên định luật Snell được thỏa mãn. Tia sáng vào nước xa hơn đường thẳng \qty{15}{cm}, đúng như ước lượng. Dời điểm vào nước \qty{5}{cm} khỏi chỗ tốt nhất chỉ làm thời gian đổi \qty{6}{ps}. Đường đi thay đổi ở bậc nhất thì thời gian chỉ thay đổi ở bậc hai.
:::

::: figure fig:var-snell {fig=f4-13-snell width=1}
Tia sáng từ ngọn đèn tới viên sỏi dưới ao. (a) Ngọn đèn cao \qty{1.20}{m} trên mặt nước, viên sỏi sâu \qty{0.80}{m} và xa \qty{1.50}{m} theo phương ngang. Tia sáng (màu nhấn) vào nước tại \qty{1.047}{m}, hợp với phương thẳng đứng góc $41{,}1^\circ$ trong không khí và $29{,}5^\circ$ trong nước. Đường thẳng (nét đứt) gặp mặt nước tại \qty{0.90}{m}. (b) Thời gian $T$ theo điểm vào nước $x$, với giá trị \qty{9.40}{ns} tại điểm tốt nhất. Ở đó đường cong nằm phẳng; đường thẳng, chậm hơn \qty{50}{ps}, được đánh dấu trên hình.
:::

## Ánh sáng qua các lớp

Không khí trên mặt đường, hay nước có hòa tan muối, có chiết suất thay đổi theo độ cao $y$. Khi đó tia sáng cong liên tục. Mô tả tia sáng bằng độ cao $y(x)$, để $\mathrm{d}s = \sqrt{1 + y'^2}\,\mathrm{d}x$ và
$$ T[y] = \frac{1}{c}\int n(y)\sqrt{1 + y'^2}\,\mathrm{d}x . $$
Biểu thức dưới dấu tích phân không chứa $x$, nên tích phân đầu @eq:var-first-integral-x dùng được. Với $F = n\sqrt{1 + y'^2}$, nó cho $F - y'\,\partial F/\partial y' = n/\sqrt{1 + y'^2} = C$. Gọi $\alpha$ là góc của tia sáng so với phương ngang, hướng lên hay hướng xuống, để $\cos\alpha = 1/\sqrt{1 + y'^2}$:
$$ n(y)\cos\alpha = C . $$ {#eq:var-ray-layers}
Dọc theo cả tia sáng, tích của chiết suất với cosin góc nghiêng giữ nguyên. Tại chỗ chiết suất nhảy đột ngột từ $n_1$ sang $n_2$, góc so với phương thẳng đứng là $90^\circ - \alpha$, và @eq:var-ray-layers lại là định luật Snell. Nơi $n$ tăng, $\cos\alpha$ phải giảm, nên tia sáng quay khỏi phương ngang, về phía chiết suất lớn hơn.

Hạt trượt trên đường đoản thời chính là một tia sáng như vậy. Thời gian @eq:var-time của hạt là @eq:var-light-time với $n$ tỉ lệ với $1/\sqrt{y}$, tức môi trường càng sâu càng nhanh. Khi đó @eq:var-ray-layers nói rằng $\cos\alpha$ tăng như $\sqrt{y}$. Trên đường cycloid, theo @eq:var-brach-first thì $\cos^2\alpha = 1/(1 + y'^2) = y/2R$, và $\cos\alpha/\sqrt{y} = 1/\sqrt{2R}$ như nhau tại mọi điểm. Năm 1697, Johann Bernoulli đã giải bài toán của chính mình theo cách này [@bernoulli1697]. Ông chia quãng rơi thành nhiều lớp mỏng và cho hạt đổi hướng từ lớp này sang lớp kia theo định luật Snell (@fig:var-layers).

::: figure fig:var-layers {fig=f4-13-layers width=0.8}
Cách Johann Bernoulli tìm đường đoản thời. Quãng rơi được chia thành tám lớp, mỗi lớp có tốc độ $\sqrt{2gy}$ ứng với độ sâu ở giữa lớp, càng sâu càng nhanh. Tia sáng tuân theo định luật Snell tại mỗi mặt ranh giới (màu mực) ngả dần về phương ngang khi đi xuống. Nó nằm sát đường cycloid qua cùng hai đầu (màu nhấn). Góc $\theta$ so với phương thẳng đứng tăng dần qua từng lớp, với $\sin\theta/\sqrt{y}$ như nhau ở mọi lớp.
:::

## Ảo ảnh trên mặt đường nóng

Vào ngày nắng, mặt đường phía trước trông như ướt, và vũng nước ấy lùi xa dần khi bạn lái xe tới. Không khí ngay trên lớp nhựa đường nóng, nên khối lượng riêng và chiết suất ở đó thấp hơn ở lớp không khí phía trên. Lấy không khí sát mặt đường ở \qty{45}{°C}, còn không khí phía trên một lớp dày \qty{20}{cm} ở \qty{25}{°C}. Chiết suất của không khí ở \qty{0}{°C} là $1 + 2{,}93\times 10^{-4}$, và $n - 1$ tỉ lệ với khối lượng riêng, tức với $1/T$ ở áp suất cố định. Từ đó $n - 1 = 2{,}684\times 10^{-4}$ phía trên lớp và $2{,}516\times 10^{-4}$ ở mặt đường. Hiệu của chúng chỉ là $\Delta n = 1{,}69\times 10^{-5}$.

Cho $n^2$ tăng tỉ lệ với độ cao trong lớp, từ $n_\text{đường}^2$ ở mặt đường đến $n_\text{đỉnh}^2$ ở đỉnh lớp. Bình phương @eq:var-ray-layers thành $n^2 = C^2(1 + y'^2)$ rồi lấy $\mathrm{d}/\mathrm{d}x$ cả hai vế:
$$ \frac{\mathrm{d}(n^2)}{\mathrm{d}y}\,y' = 2C^2y'y'' , \qquad y'' = \frac{n_\text{đỉnh}^2 - n_\text{đường}^2}{2hC^2} \approx \frac{\Delta n}{h} . $$ {#eq:var-mirage-parabola}
Độ cong như nhau ở mọi chỗ trong lớp, nên mọi tia sáng trong đó là parabol, giống đường bay của quả bóng ném lên. Với mặt đường này, $y'' = \qty{8.4e-5}{m^{-1}}$, tức đường cong bán kính \qty{11.9}{km}.

Tia sáng sượt qua mặt đường rồi ngoặt lên tại đó sẽ gặp đỉnh lớp cách điểm thấp nhất \qty{68.9}{m}. Khi ấy độ dốc của tia là $\sqrt{2\Delta n} = \qty{5.81e-3}{rad}$, tức $0{,}333^\circ$. Mọi tia đi xuống thoải hơn đều ngoặt lên phía trên mặt đường và quay về bầu trời. Từ mắt ở độ cao \qty{1.5}{m}, tia hướng xuống dưới phương ngang $0{,}333^\circ$ tới lớp sau \qty{224}{m}. Vì thế vũng nước bắt đầu ở khoảng \qty{290}{m} phía trước (@fig:var-mirage). Thứ trông như nước là bầu trời, nhìn dọc theo những tia sáng đã ngoặt lại trong lớp. E3, Chương 2 gặp cùng ảo ảnh này bằng cách chia không khí thành nhiều lớp phẳng mỏng.

::: figure fig:var-mirage {fig=f4-13-mirage width=1}
Ảo ảnh trên mặt đường ở \qty{45}{°C}, dưới lớp không khí \qty{25}{°C}. (a) Chiết suất $n - 1$ theo độ cao: trong lớp nóng dày \qty{20}{cm} (tô màu) nhỏ hơn phía trên. (b) Các tia sáng từ mắt ở độ cao \qty{1.5}{m}, hướng xuống dưới phương ngang các góc $0{,}20^\circ$, $0{,}25^\circ$, $0{,}30^\circ$ và $0{,}40^\circ$. Trong lớp, mỗi tia là một parabol. Ba tia đầu ngoặt lên ở độ cao \qty{13}{cm}, \qty{9}{cm} và \qty{4}{cm} rồi đi lên lại; tia cuối chạm mặt đường. Chiều cao được phóng đại khoảng 100 lần so với chiều dài.
:::

::: check chk:var-fermat
1. Tia sáng trong nước gặp mặt nước dưới góc $40^\circ$ so với phương thẳng đứng. Tìm góc của tia khi ló ra không khí.
2. Dùng @eq:var-ray-layers để chứng tỏ rằng tia sáng trong nước không thể ló ra không khí nếu nó gặp mặt nước dưới góc lớn hơn $48{,}6^\circ$ so với phương thẳng đứng.
3. Trong @ex:var-pebble, thời gian đổi \qty{6}{ps} khi dời \qty{5}{cm}. Ước lượng độ thay đổi khi dời \qty{10}{cm} mà không dùng chương trình máy tính.
:::
