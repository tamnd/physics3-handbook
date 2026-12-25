---
title: Con lắc
source: content/S15-energy-momentum-and-rotation/04-energy-is-conserved/03-cen-pendulum.md
source_hash: "f2d1fc18"
translator: agent
reviewed_by: ""
---

Treo quả nặng vào sợi dây buộc trên giá đỡ chắc chắn, kéo quả nặng sang một bên rồi thả tay. Quả nặng đi xuống, nhanh dần, rồi lên bên kia gần tới độ cao lúc xuất phát. Rồi quả nặng đi ngược lại. Con lắc là chỗ đơn giản nhất để xem động năng và thế năng đổi chỗ cho nhau, hết lần này tới lần khác.

## Năng lượng trong một lần dao động

Lấy hệ là quả nặng và Trái Đất, với sợi dây buộc vào giá đỡ không chuyển động. Hai lực tác dụng lên quả nặng: trọng lượng và lực căng của sợi dây. Lực căng kéo dọc theo sợi dây, về phía điểm treo. Quả nặng chuyển động trên đường tròn quanh điểm đó, nên chuyển động của nó luôn vuông góc với sợi dây. Vậy lực căng không thực hiện công, giống như phản lực pháp tuyến của đường ray nhẵn. Khi lực cản nhỏ, chỉ trọng lực thực hiện công, và cơ năng giữ nguyên.

::: figure fig:cen-pendulum {fig=s15-04-pendulum width=1 interactive=cen-pendulum}
Con lắc được thả từ trạng thái đứng yên ở A. Con lắc đi qua B, điểm thấp nhất, rồi lên tới C ở phía bên kia, không có lực cản. Đường nét đứt nối A và C ở độ cao thả, phía trên mức không ở B. Các cột cho biết các năng lượng ở A, B và C. Hãy so sánh các cột ở A với các cột ở C.
:::

Đặt mức không ở điểm thấp nhất B, @fig:cen-pendulum. Ở A, quả nặng đứng yên ở điểm cao nhất, nên toàn bộ năng lượng là $U_g$. Ở B, quả nặng không có thế năng và chuyển động nhanh nhất. Ở C, quả nặng đã lên lại độ cao của A, và dừng lại trong chốc lát trước khi đi ngược lại. Khi không có lực cản, quả nặng sẽ dao động giữa A và C mãi mãi.

Trong hình động của @fig:cen-pendulum, một thanh trượt thêm lực ma sát vào. Các dao động tắt dần, và cột $E_\text{th}$ cao dần, như @sec:cen-friction giải thích.

## Độ cao từ góc

Con lắc thường được thả ở góc $\theta$ so với phương thẳng đứng, thay vì ở một độ cao đo được. Gọi chiều dài sợi dây là $L$. Khi sợi dây hợp góc $\theta$ với phương thẳng đứng, quả nặng ở dưới điểm treo một khoảng $L\cos\theta$ theo phương thẳng đứng. Điều này suy ra từ côsin ở @eq:fan-ratios. Ở điểm thấp nhất, khoảng cách đó là $L$. Vậy độ cao thả so với điểm thấp nhất là
$$ h = L - L\cos\theta = L(1 - \cos\theta) . $$ {#eq:cen-pendulum-height}

::: example ex:cen-pendulum (Tốc độ của quả nặng ở điểm thấp nhất)
Quả nặng \qty{0.20}{kg} treo trên sợi dây dài \qty{1.00}{m}. Bạn kéo quả nặng sang bên tới khi sợi dây hợp với phương thẳng đứng góc \qty{30}{°}, rồi thả từ trạng thái đứng yên, @fig:cen-ex-pendulum. Lực cản quá nhỏ, không cần tính. Tìm tốc độ của quả nặng ở điểm thấp nhất.

Dữ kiện: $m = \qty{0.20}{kg}$; $L = \qty{1.00}{m}$; $\theta = \qty{30}{°}$; $v_1 = 0$; $g = \const{g}$.

Ước lượng: $\cos\qty{30}{°} \approx 0{,}87$, nên $h \approx \qty{0.13}{m}$. Với $g \approx \qty{10}{m/s^2}$, $v^2 \approx 2 \times 10 \times 0{,}13 = 2{,}6$ trong đơn vị SI, nên $v \approx \qty{1.6}{m/s}$.

*Độ cao.* Theo @eq:cen-pendulum-height,
$$ h = L(1 - \cos\theta) = \qty{1.00}{m} \times (1 - \cos\qty{30}{°}) = \qty{0.13397}{m} . $$

*Các năng lượng.* Hệ là quả nặng và Trái Đất, với mức không ở điểm thấp nhất. Thời điểm 1 là lúc thả, và thời điểm 2 là lúc quả nặng ở điểm thấp nhất. Lúc thả, $K_1 = 0$ và $U_1 = m g h = \qty{0.20}{kg} \times \const{g} \times \qty{0.13397}{m} = \qty{0.263}{J}$. Ở điểm thấp nhất, $U_2 = 0$, nên $K_2 = U_1$.

*Tốc độ.* Từ $\frac{1}{2} m v_2^2 = m g h$,
$$ v_2 = \sqrt{2 g h} = \sqrt{2 \times \const{g} \times \qty{0.13397}{m}} = \qty{1.6213}{m/s} \approx \qty{1.62}{m/s} . $$

Đơn vị: căn bậc hai của $\mathrm{m/s^2}$ nhân $\mathrm{m}$ là $\mathrm{m/s}$.

Kiểm tra: với $\theta = 0$, quả nặng treo yên, $h = 0$ và $v_2 = 0$. Với $\theta = \qty{90}{°}$, sợi dây lúc đầu nằm ngang, $h = L$, và $v_2 = \sqrt{2 g L} = \qty{4.43}{m/s}$, tức tốc độ sau khi rơi \qty{1.00}{m}. Khối lượng của quả nặng bị triệt tiêu.
:::

::: figure fig:cen-ex-pendulum {fig=s15-04-ex-pendulum width=0.6}
Con lắc của @ex:cen-pendulum lúc thả, ở góc $\theta$ so với phương thẳng đứng, và ở điểm thấp nhất, vẽ nét đứt. Lúc thả, quả nặng ở dưới giá đỡ một khoảng $L\cos\theta$, nên ở trên điểm thấp nhất một khoảng $h$.
:::

## Con lắc có đinh của Galileo

Galileo đã kiểm tra sự đi lên này bằng một cái đinh trên tường, @fig:cen-galileo [@galileo1638, Third Day, pp. 169 to 172]. Ông treo quả cầu chì nặng một hoặc hai ounce vào sợi dây mảnh dài bốn đến sáu feet, từ cái đinh A. Ông kẻ một đường nằm ngang CD trên tường. Thả từ C, quả cầu đi qua B, điểm thấp nhất, rồi lên gần tới D. Ông cho rằng phần hụt nhỏ đó là do không khí và sợi dây.

Điều gì xảy ra nếu một cái đinh vướng vào sợi dây trên đường đi lên? Galileo đóng cái đinh thứ hai ở E, trên đường AB. Khi quả cầu đi qua B, sợi dây vướng vào E, và quả cầu chuyển động trên một cung ngắn hơn, BG. Quả cầu vẫn lên tới đường CD. Khi đóng đinh thấp hơn, ở F, quả cầu chuyển động trên cung BI và lại dừng trên CD. Nếu đinh thấp tới mức phần dây còn lại không với tới CD, sợi dây tự quấn quanh đinh.

::: figure fig:cen-galileo {fig=s15-04-galileo width=0.6}
Con lắc có đinh của Galileo, vẽ lại theo hình của ông. Quả cầu, thả từ C, đi qua B. Cái đinh ở E hoặc ở F vướng sợi dây, và quả cầu đi lên trên một cung ngắn hơn. Mỗi cung đều kết thúc trên đường nằm ngang CD.
:::

Galileo dùng thí nghiệm này để ủng hộ một quy tắc của ông. Vật rơi qua cùng một độ cao thì được cùng một tốc độ, dù đi theo đường nào. Theo ngôn ngữ năng lượng, quả cầu tới B với tốc độ của vật rơi từ đường CD. Sau B, quả cầu đi lên cho tới khi toàn bộ động năng lại là thế năng, ở cùng độ cao đó. Hình dạng của cung không làm thay đổi độ cao đó. Cũng vậy, hình dạng cầu trượt không làm thay đổi tốc độ ở chân.

::: check chk:cen-pendulum
1. Vì sao lực căng của sợi dây không thực hiện công lên quả nặng đang dao động?
2. Quả nặng được thả từ trạng thái đứng yên ở độ cao \qty{0.20}{m} so với điểm thấp nhất. Tìm tốc độ của quả nặng ở điểm thấp nhất, không có lực cản.
3. Con lắc dài \qty{2.0}{m} được thả ở góc \qty{60}{°} so với phương thẳng đứng. Tìm độ cao thả so với điểm thấp nhất.
4. Trong thí nghiệm của Galileo, cái đinh vướng sợi dây ở dưới điểm treo. Quả cầu lên cao tới đâu ở phía bên kia?
5. Các dao động của con lắc thật nhỏ dần. Cơ năng của con lắc đi đâu?
:::
