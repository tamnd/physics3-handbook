---
title: "Thực hành: điện tích trên một quả bóng bay"
source: content/E1-electricity-and-magnetism/01-charge/07-chg-balloon-lab.md
source_hash: "19a1ecbc"
translator: agent
reviewed_by: ""
---

Một quả bóng bay đã cọ xát mang bao nhiêu điện tích? Bạn có thể đo nó ở nhà với hai quả bóng bay, một sợi chỉ, một cây thước và một cái cân nhà bếp. Ý tưởng giống như cân của Coulomb, nhưng trọng lực thay cho sợi dây xoắn. @fig:chg-balloon-setup cho thấy cách bố trí.

::: figure fig:chg-balloon-setup {fig=e1-01-balloon-setup width=1 interactive=balloon-lab alt="Two equal balloons hang from one point on a shelf by threads of length L. After both are rubbed, they push each other apart, and each thread makes an angle theta with the vertical. The distance between the centres of the balloons is d. A ruler is held behind the balloons at the height of their centres, and a phone takes a photo from the front."}
Cách bố trí. Hai quả bóng bay giống nhau treo vào cùng một điểm. Sau khi cọ xát, mỗi sợi chỉ hợp với phương thẳng đứng một góc $\theta$, và hai tâm cách nhau một khoảng $d$. Một tấm ảnh chụp có cây thước nằm trong mặt phẳng của hai quả bóng cho ta $d$.
:::

::: lab lab:chg-balloon (Điện tích trên một quả bóng bay) {kind=home kit=kitchen}
*Dụng cụ.* Hai quả bóng bay tròn giống nhau, đường kính khoảng $25\ \mathrm{cm}$ khi thổi căng; chỉ mảnh và bền; băng dính; một cây thước hoặc một thước dây; một cái cân nhà bếp đọc được đến $0{,}1\ \mathrm{g}$ hoặc chính xác hơn. Bạn cũng cần camera của điện thoại và một chiếc áo len hoặc mái tóc khô. Hãy làm vào một ngày khô ráo: không khí ẩm làm điện tích thoát đi chỉ trong vài giây.

*Các bước.*

1. Thổi hai quả bóng bay to bằng nhau rồi buộc lại. Cân từng quả. Cân chỉ trọng lượng của lớp cao su trừ đi lực đẩy Archimedes của không khí; đó chính là lực hướng xuống mà bạn cần.
2. Buộc một sợi chỉ vào mỗi quả bóng và dán hai đầu tự do vào cùng một điểm dưới một cái kệ, sao cho hai quả bóng treo cạnh nhau và chạm nhau. Đo $L$, khoảng cách từ điểm treo đến tâm của mỗi quả bóng.
3. Cọ toàn bộ bề mặt của mỗi quả bóng bằng len, với số lần cọ như nhau cho cả hai quả. Để chúng treo tự do. Chúng đẩy nhau ra xa rồi đứng yên.
4. Giữ cây thước phía sau hai quả bóng, trong mặt phẳng của chúng, và chụp ảnh từ khoảng cách ít nhất $2\ \mathrm{m}$, ở độ cao của hai tâm. Đọc $d$, khoảng cách giữa hai tâm, trên tấm ảnh.
5. Lặp lại bước 3 và bước 4 năm lần. Giữa các lần đo, làm hai quả bóng mất điện tích bằng cách dùng bàn tay ẩm chạm lên khắp bề mặt của chúng.

::: safety
Bóng bay và các mảnh vỡ của chúng có thể làm trẻ nhỏ bị hóc: giữ chúng xa trẻ nhỏ và nhặt hết mọi mảnh của quả bóng bị nổ. Một số người bị dị ứng với latex; nếu cần, hãy dùng bóng bay làm từ vật liệu khác. Hãy đứng trên sàn, không đứng lên ghế, để với tới cái kệ.
:::
:::

## Phân tích

Mỗi quả bóng đứng yên, nên ba lực tác dụng lên nó có tổng bằng không, @fig:chg-balloon-fbd. Thành phần thẳng đứng của lực căng giữ trọng lượng, $T\cos\theta = mg$. Thành phần nằm ngang cân bằng với lực đẩy điện, $T\sin\theta = F$. Chia phương trình thứ hai cho phương trình thứ nhất:

::: figure fig:chg-balloon-fbd {fig=e1-01-balloon-fbd width=1 alt="Left: the free-body diagram of the right balloon, with the tension T along the thread at angle theta to the vertical, the weight mg straight down, and the electric force F horizontal to the right. Right: the three forces drawn tip to tail form a closed right triangle, with mg vertical, F horizontal and T as the hypotenuse, and the angle theta between T and the vertical."}
(a) Các lực tác dụng lên quả bóng bên phải: lực căng $T$ của sợi chỉ, trọng lượng $mg$ và lực đẩy Coulomb $F$ của quả bóng kia. (b) Khi đứng yên, ba lực có tổng bằng không, nên chúng tạo thành một tam giác khép kín, và $\tan\theta = F/(mg)$.
:::

$$
F = mg \tan\theta.
$$ {#eq:chg-balloon-force}

Hình học cho ta góc: hai sợi chỉ dài $L$ và khoảng cách $d$ tạo thành một tam giác với $\sin\theta = d/(2L)$. Coi hai quả bóng như hai điện tích điểm $q$ đặt tại tâm. Khi đó $F = k q^2 / d^2$ theo @eq:chg-coulomb-magnitude, và

$$
q = d \sqrt{\frac{mg\tan\theta}{k}}.
$$ {#eq:chg-balloon-charge}

::: example ex:chg-balloon-data (Dữ liệu: một lần đo)
Trong một lần đo, mỗi quả bóng có $m = 3{,}0\ \mathrm{g}$, các sợi chỉ dài $L = 1{,}00\ \mathrm{m}$, và hai tâm cách nhau $d = 0{,}40\ \mathrm{m}$. Tìm $q$.

Trước hết $\sin\theta = 0{,}40/2{,}00 = 0{,}20$, nên $\theta = 11{,}5^\circ$ và $\tan\theta = 0{,}204$. Lực đẩy là $F = mg\tan\theta = (3{,}0 \times 10^{-3}\ \mathrm{kg})(9{,}81\ \mathrm{m/s^2})(0{,}204) = 6{,}0 \times 10^{-3}\ \mathrm{N}$. Khi đó

$$
q = 0.40\ \mathrm{m} \times \sqrt{\frac{6.0 \times 10^{-3}\ \mathrm{N}}{8.99 \times 10^{9}\ \mathrm{N\,m^2/C^2}}} = 3.3 \times 10^{-7}\ \mathrm{C},
$$

tức là một phần ba microcoulomb trên mỗi quả bóng, hay khoảng $2 \times 10^{12}$ electron thừa.
:::

## Độ bất định

Con số này tốt đến đâu? Trước hết là các đại lượng đo. Với góc nhỏ, $\tan\theta \approx d/(2L)$, và @eq:chg-balloon-charge trở thành $q \approx \sqrt{mg/(2kL)}\, d^{3/2}$. Vậy sai số tương đối của $d$ được tính gấp rưỡi, còn sai số tương đối của $m$ và $L$ chỉ được tính một nửa:

$$
\frac{\delta q}{q} = \sqrt{\left(\frac{3}{2}\frac{\delta d}{d}\right)^2 + \left(\frac{1}{2}\frac{\delta m}{m}\right)^2 + \left(\frac{1}{2}\frac{\delta L}{L}\right)^2}.
$$ {#eq:chg-balloon-error}

Với $\delta d = 1\ \mathrm{cm}$, $\delta m = 0{,}1\ \mathrm{g}$ và $\delta L = 1\ \mathrm{cm}$, ba số hạng lần lượt là 3,8 phần trăm, 1,7 phần trăm và 0,5 phần trăm, và $\delta q / q$ vào khoảng 4 phần trăm.

Mô hình là một nguồn sai số lớn hơn. Điện tích không nằm ở tâm mỗi quả bóng: nó nằm trên phần cao su đã cọ xát. Hai điện tích đẩy nhau về hai phía xa, nên khoảng cách thật giữa các điện tích lớn hơn $d$. Mỗi quả bóng cũng làm quả kia phân cực một chút (@sec:chg-conductors), và điện tích thoát đi trong lúc đo. Độ phân tán của năm lần đo cho thấy việc cọ xát thay đổi bao nhiêu từ lần này sang lần khác. Gộp lại, các yếu tố này giới hạn độ chính xác của kết quả ở khoảng 20 phần trăm. Hãy báo cáo $q$ là giá trị trung bình của các lần đo, kèm độ bất định lớn hơn trong hai độ bất định.

## Kiểm tra bằng không khí

$0{,}33\ \mu\mathrm{C}$ có hợp lí không? Không khí thôi là vật cách điện khi điện tích trên một bề mặt quá dày đặc: tia lửa điện phóng ra. Với không khí khô, điều này xảy ra ở gần $2{,}7 \times 10^{-5}\ \mathrm{C/m^2}$ (Chương 4 giải thích con số này). Một quả bóng bán kính $12\ \mathrm{cm}$ có diện tích bề mặt $4\pi r^2 = 0{,}18\ \mathrm{m^2}$, nên nó giữ được nhiều nhất khoảng $4{,}9\ \mu\mathrm{C}$. Điện tích đo được bằng 7 phần trăm giới hạn đó, và chỉ phần đã cọ xát của quả bóng giữ nó, nên điện tích ở phía đã cọ xát dày đặc hơn mức trung bình nhưng vẫn dưới giới hạn. Kết quả vượt qua phép kiểm tra.

::: check chk:chg-balloon-lab
1. Trong @ex:chg-balloon-data, hai quả bóng nhận điện tích gấp đôi. $d$ có tăng gấp đôi không? Dùng $q \approx \sqrt{mg/(2kL)}\, d^{3/2}$.
2. Vì sao số chỉ của cân với một quả bóng đã thổi căng cho đúng lực hướng xuống, mặc dù không khí bên trong quả bóng có trọng lượng?
:::
