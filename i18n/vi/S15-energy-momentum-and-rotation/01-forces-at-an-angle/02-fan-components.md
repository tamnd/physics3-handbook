---
title: Các thành phần của lực
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/02-fan-components.md
source_hash: "8642fe8c"
translator: agent
reviewed_by: ""
---

Sợi dây kéo xe trượt tuyết xiên góc làm hai việc: nó kéo xe về phía trước và nâng đầu xe lên một chút. Ở @sec:tdm-pythagoras, bạn tách vận tốc thành các thành phần vuông góc bằng cách đếm ô trên lưới. Giờ thì sin và côsin cho các thành phần ấy từ độ lớn và góc của lực, không cần hình vẽ theo tỉ lệ.

## Lực và hai thành phần của nó

Hãy vẽ các trục trước, $x$ hướng sang phải và $y$ hướng lên, @fig:fan-components. Lực có độ lớn $F$ tác dụng theo góc $\theta$, tính từ chiều dương của trục $x$ và quay về phía chiều dương của trục $y$. Từ đầu mũi tên lực, kẻ đường thẳng vuông góc tới mỗi trục. Lúc này lực là cạnh huyền của một tam giác vuông. Cạnh theo $x$ là cạnh kề của $\theta$, còn cạnh theo $y$ là cạnh đối của $\theta$. Mỗi cạnh này là một **thành phần** của lực. Đó là một số có dấu, như các thành phần của vận tốc. Theo @eq:fan-ratios, $F_x / F = \cos\theta$ và $F_y / F = \sin\theta$, nên
$$ F_x = F\cos\theta , \qquad F_y = F\sin\theta . $$ {#eq:fan-components}

Quy tắc này đúng khi $\theta$ được tính từ chiều dương của trục $x$. Nếu lấy góc tính từ phương thẳng đứng, sin và côsin đổi chỗ cho nhau. Vì vậy hãy luôn hỏi thành phần nào nằm kề góc mà bạn biết: thành phần đó nhận côsin.

::: figure fig:fan-components {fig=s15-01-components width=0.9 interactive=fan-components}
Lực $F$ hợp với chiều dương của trục $x$ góc $\theta$, vẽ bằng nét liền. Các thành phần $F_x$ và $F_y$ của nó vẽ bằng nét đứt. Các thành phần thay thế lực, không tác dụng cùng với lực. Hãy nhìn xem thành phần nào nằm kề góc.
:::

Hai thành phần cùng nhau có tác dụng giống hệt lực. Chúng thay thế lực, chứ không phải là hai lực nữa tác dụng cùng với lực. Ta vẽ chúng bằng mũi tên nét đứt. Trong tổng các lực, hãy tính hoặc lực, hoặc hai thành phần của nó, không bao giờ tính cả ba. Trong phiên bản chuyển động của @fig:fan-components, hai thanh trượt đặt độ lớn và góc của lực. Các thành phần, $\cos\theta$, $\sin\theta$ và phép kiểm tra của @eq:fan-size thay đổi theo.

::: example ex:fan-pull (Lực kéo của dây kéo xe trượt tuyết)
Em bé kéo xe trượt tuyết bằng sợi dây hợp với mặt tuyết phẳng góc \qty{30}{°}, với lực kéo \qty{120}{N}. Tìm thành phần hướng về phía trước và thành phần hướng lên của lực kéo.

Dữ kiện: $F = \qty{120}{N}$; $\theta = \qty{30}{°}$.

Ước lượng: theo chiếc ê ke, $\cos\qty{30}{°}$ nhỏ hơn 0,9 một chút và $\sin\qty{30}{°}$ bằng một nửa. Vậy thành phần hướng về phía trước lớn hơn \qty{100}{N} một chút, và thành phần hướng lên khoảng \qty{60}{N}.

Chọn $x$ hướng về phía trước dọc theo mặt tuyết và $y$ hướng lên. Khi đó @eq:fan-components cho
$$ F_x = F\cos\theta = \qty{103.9}{N} , \qquad F_y = F\sin\theta = \qty{60.0}{N} . $$
Thành phần hướng về phía trước bằng 0,866 lực kéo, nên nó lớn hơn một nửa lực kéo. Thành phần hướng lên bằng một nửa lực kéo.

Đơn vị: sin và côsin không có đơn vị, nên mỗi thành phần tính bằng niutơn.

Kiểm tra: $\sqrt{F_x^2 + F_y^2} = \qty{120}{N}$, đúng bằng lực kéo. Trên giấy kẻ ô, mỗi ô ứng với \qty{20}{N}, mũi tên của dây dài 6 ô, @fig:fan-ex-pull. Các thành phần của nó dài 5,2 ô theo chiều ngang và 3,0 ô theo chiều đứng. Sợi dây nằm dọc mặt tuyết, ở góc \qty{0}{°}, sẽ dồn toàn bộ lực kéo về phía trước và không có phần nào hướng lên.
:::

::: figure fig:fan-ex-pull {fig=s15-01-ex-pull width=0.9}
Lực kéo của dây ở @ex:fan-pull vẽ đúng tỉ lệ trên giấy kẻ ô. Thành phần hướng về phía trước và thành phần hướng lên được vẽ nét đứt. Hãy đếm số ô dọc theo mỗi thành phần.
:::

## Dấu theo bốn hướng

Thành phần ra sao khi lực hướng sang trái hoặc hướng xuống? Nó mang dấu âm. Như ở @sec:tdm-pythagoras, thành phần dương khi cùng chiều trục và âm khi ngược chiều trục, @fig:fan-quadrants. Có hai cách để có dấu đúng. Cách thứ nhất: đo $\theta$ quay trọn từ chiều dương của trục $x$, tới \qty{360}{°}, và máy tính tự cho dấu: $\cos\qty{120}{°} = -0{,}5$. Cách thứ hai: dùng góc nhọn giữa lực và trục $x$ để tính độ lớn các thành phần, rồi lấy dấu từ hình vẽ. Cả hai cách cho cùng các thành phần.

::: figure fig:fan-quadrants {fig=s15-01-quadrants width=0.9}
Bốn lực cùng độ lớn, mỗi lực hợp với trục $x$ cùng một góc nhọn, kèm dấu của các thành phần. Hãy nhìn lực hướng xuống về bên trái: cả hai thành phần của nó đều âm.
:::

## Trở lại độ lớn và góc

Nếu bạn biết các thành phần và muốn tìm lực thì sao? Điều này xảy ra khi hai người cùng kéo một cái hộp theo hai cạnh của nó. Các thành phần là hai cạnh ngắn của một tam giác vuông, còn lực là cạnh huyền. Định lí Pythagoras cho độ lớn, như ở @eq:tdm-pythagoras, còn tang cho góc:
$$ F = \sqrt{F_x^2 + F_y^2} , \qquad \tan\theta = \frac{F_y}{F_x} . $$ {#eq:fan-size-angle}
Rồi phím $\tan^{-1}$ cho $\theta$ khi $F_x$ dương. Với lực hướng sang trái, phím này cho góc ở phía sai, nên hãy đọc hướng từ hình vẽ.

::: derivation der:fan-components (Các thành phần dựng lại lực)
Lực có độ lớn $F$ hợp với chiều dương của trục $x$ góc $\theta$, với các thành phần $F_x = F\cos\theta$ và $F_y = F\sin\theta$ của @eq:fan-components. Bình phương từng thành phần rồi cộng lại:
$$ F_x^2 + F_y^2 = F^2\cos^2\theta + F^2\sin^2\theta = F^2\left(\cos^2\theta + \sin^2\theta\right) . $$
Theo @eq:fan-sin2-cos2, biểu thức trong ngoặc bằng 1, nên
$$ F_x^2 + F_y^2 = F^2 . $$ {#eq:fan-size}
:::

Phép bình phương xóa mất dấu, nên kết quả này cũng đúng với lực hướng sang trái hoặc hướng xuống. Đây là phép kiểm tra bạn dùng được mỗi lần: bình phương hai thành phần, cộng lại, và bạn phải được bình phương của lực. Không thành phần nào lớn hơn lực, và một thành phần bằng lực khi thành phần kia bằng không.

::: example ex:fan-size (Tìm lực từ các thành phần)
Lực có các thành phần $F_x = \qty{30}{N}$ và $F_y = \qty{40}{N}$. Tìm độ lớn của lực và góc của nó tính từ chiều dương của trục $x$.

Dữ kiện: $F_x = \qty{30}{N}$; $F_y = \qty{40}{N}$.

Ước lượng: $F_y$ lớn hơn $F_x$, nên lực hướng gần trục $y$ hơn trục $x$, và góc lớn hơn \qty{45}{°}. Độ lớn lớn hơn \qty{40}{N}, và nhỏ hơn $\qty{30}{N} + \qty{40}{N}$.

Theo @eq:fan-size-angle,
$$ F = \sqrt{F_x^2 + F_y^2} = \qty{50}{N} , \qquad \tan\theta = \frac{F_y}{F_x} = 1.333 . $$
Ở chế độ độ, phím $\tan^{-1}$ đổi 1,333 thành $\theta = \qty{53.13}{°}$, nên lực có độ lớn \qty{50}{N} và hợp với trục $x$ góc \qty{53.1}{°}.

Đơn vị: căn bậc hai của niutơn bình phương tính bằng niutơn, còn tỉ số của hai lực không có đơn vị.

Kiểm tra: tam giác này có các cạnh 3, 4 và 5 như ở @ex:fan-345, lớn gấp mười lần, với $\theta$ ở góc nhọn còn lại. Vậy $\theta = \qty{90}{°} - \qty{36.87}{°} = \qty{53.13}{°}$. Nếu $F_y$ tiến tới không, độ lớn sẽ tiến tới \qty{30}{N} và góc tiến tới không, @fig:fan-ex-size.
:::

::: figure fig:fan-ex-size {fig=s15-01-ex-size width=0.6}
Lực ở @ex:fan-size, vẽ nét liền, với hai thành phần vẽ nét đứt và góc của lực tính từ trục $x$. Hãy nhìn các đường chấm: cùng với hai thành phần, chúng tạo thành một hình chữ nhật.
:::

## Cộng các lực theo thành phần

Khi hai hay nhiều lực tác dụng lên một vật, các thành phần làm phép cộng trở nên dễ. Mỗi lực là tổng các thành phần của nó, và các vectơ cộng được theo thứ tự bất kì. Vậy các thành phần $x$ cộng lại thành thành phần $x$ của hợp lực, và các thành phần $y$ cộng lại thành thành phần $y$ của hợp lực:
$$ F_{\text{net},x} = F_{1x} + F_{2x} + \dots , \qquad F_{\text{net},y} = F_{1y} + F_{2y} + \dots $$ {#eq:fan-sum}
Rồi @eq:fan-size-angle cho độ lớn và góc của hợp lực. Một cái bảng giúp giữ các bước tính gọn gàng.

::: example ex:fan-two-forces (Hai sợi dây kéo một cái hộp)
Hai sợi dây buộc vào cùng một cái móc trên cái hộp đặt trên sàn, @fig:fan-two-forces. Nhìn từ trên xuống, dây 1 kéo với lực \qty{50}{N} theo chiều dương của trục $x$. Dây 2 kéo với lực \qty{30}{N} hợp với dây 1 góc \qty{120}{°}. Tìm một lực duy nhất có cùng tác dụng như hai lực kéo.

Dữ kiện: $F_1 = \qty{50}{N}$ ở góc \qty{0}{°}; $F_2 = \qty{30}{N}$ ở góc \qty{120}{°}.

Ước lượng: hai lực kéo hợp với nhau góc lớn hơn góc vuông, nên chúng chống lại nhau một phần. Hợp lực nhỏ hơn \qty{50}{N}, và lớn hơn $\qty{50}{N} - \qty{30}{N}$.

Ghi từng lực vào bảng theo @eq:fan-components, rồi cộng các cột.

| lực | thành phần $x$ (N) | thành phần $y$ (N) |
| --- | --- | --- |
| $F_1$ | $50\cos\qty{0}{°} = 50{,}0$ | $50\sin\qty{0}{°} = 0$ |
| $F_2$ | $30\cos\qty{120}{°} = -15{,}0$ | $30\sin\qty{120}{°} = 26{,}0$ |
| tổng | 35,0 | 26,0 |

Vậy $F_{\text{net},x} = \qty{35.0}{N}$ và $F_{\text{net},y} = \qty{25.98}{N}$. Theo @eq:fan-size-angle,
$$ F_\text{net} = \sqrt{F_{\text{net},x}^2 + F_{\text{net},y}^2} = \qty{43.6}{N} , \qquad \tan\theta = \frac{F_{\text{net},y}}{F_{\text{net},x}} = 0.742 . $$
Phím $\tan^{-1}$ đổi 0,742 thành \qty{36.6}{°}. Hai sợi dây tác dụng như một sợi dây kéo với lực \qty{43.6}{N} hợp với dây 1 góc \qty{36.6}{°}.

Đơn vị: mỗi ô của bảng tính bằng niutơn, và hợp lực cũng vậy.

Kiểm tra: hợp lực nhỏ hơn \qty{50}{N}, đúng như ước lượng, và nó hướng vào giữa hai sợi dây, gần dây mạnh hơn. Nếu dây 2 kéo cùng hướng với dây 1, tổng sẽ là \qty{80}{N}; nếu nó kéo thẳng ngược lại, tổng là \qty{20}{N}.
:::

::: figure fig:fan-two-forces {fig=s15-01-two-forces width=1}
(a) Cái hộp trên sàn nhìn từ trên xuống, với lực kéo của hai sợi dây từ cái móc. (b) Cùng hai lực kéo ấy vẽ nối đầu với đuôi, với các thành phần của dây 2 vẽ nét đứt. Hợp lực đi từ gốc của lực kéo thứ nhất tới đầu của lực kéo thứ hai. Hãy nhìn thành phần theo $x$ của dây 2: nó hướng ngược lại.
:::

## Cân bằng theo hai phương

Vật đứng yên, hoặc chuyển động với vận tốc không đổi, không chịu hợp lực nào (@sec:inr-equilibrium). Với các thành phần, một điều kiện này trở thành hai, mỗi điều kiện cho một trục:
$$ F_{\text{net},x} = 0 , \qquad F_{\text{net},y} = 0 . $$ {#eq:fan-balance}
Hai phương trình có thể cho hai ẩn, chẳng hạn lực căng của hai sợi dây. Ở @sec:spr-tension, bạn tìm các lực căng như vậy từ độ cao và khoảng ngang của mỗi sợi dây. Giờ chỉ cần góc của sợi dây là đủ.

::: example ex:fan-picture (Bức tranh treo bằng hai sợi dây)
Bức tranh \qty{2.0}{kg} treo đứng yên vào một cái đinh bằng hai sợi dây buộc ở hai góc trên của tranh. Mỗi sợi dây đi lên tới đinh, hợp với phương ngang góc \qty{20}{°}, @fig:fan-picture. Tìm lực căng của mỗi sợi dây.

Dữ kiện: $m = \qty{2.0}{kg}$; $g = \const{g}$; $\theta = \qty{20}{°}$.

Ước lượng: $\sin\qty{20}{°}$ khoảng một phần ba, nên thành phần hướng lên của mỗi lực kéo khoảng một phần ba lực kéo. Hai sợi dây chia nhau trọng lượng khoảng \qty{20}{N}, nên mỗi dây kéo với lực khoảng $3 \times \qty{10}{N} = \qty{30}{N}$.

Ba lực tác dụng lên bức tranh: trọng lượng $F_g = m g = \qty{19.62}{N}$ hướng xuống và hai lực căng, mỗi lực dọc theo sợi dây của nó. Chọn $x$ hướng sang phải và $y$ hướng lên. Theo $x$, dây bên trái kéo sang phải với $F_{T,1}\cos\theta$, còn dây bên phải kéo sang trái với $F_{T,2}\cos\theta$. Theo @eq:fan-balance, hai lực này triệt tiêu nhau, nên hai lực căng bằng nhau, $F_{T,1} = F_{T,2} = F_T$. Theo $y$, hai thành phần hướng lên giữ trọng lượng, $2 F_T \sin\theta = F_g$, nên
$$ F_T = \frac{F_g}{2\sin\theta} = \qty{28.7}{N} . $$
Thành phần nằm ngang của mỗi lực kéo là $F_T\cos\theta = \qty{27.0}{N}$, và hai thành phần nằm ngang triệt tiêu nhau.

Đơn vị: lực chia cho sin, vốn không có đơn vị, tính bằng niutơn.

Kiểm tra: vì sao mỗi lực căng lớn hơn một nửa trọng lượng, \qty{9.81}{N}? Mỗi sợi dây giữ một nửa trọng lượng bằng thành phần hướng lên, và chỉ $\sin\qty{20}{°} = 0{,}342$ lực kéo hướng lên. Phần lớn lực kéo hướng sang ngang, và hai lực kéo sang ngang triệt tiêu nhau. Nếu dây treo thẳng đứng, ở góc \qty{90}{°}, mỗi dây chỉ kéo với một nửa trọng lượng. Dây càng thoải càng kéo mạnh, như ở @eq:spr-two-ropes, trong đó $h/L$ là sin của góc của sợi dây.
:::

::: figure fig:fan-picture {fig=s15-01-picture width=1}
(a) Bức tranh treo vào một cái đinh bằng hai sợi dây, với góc giữa mỗi sợi dây và phương ngang. (b) Giản đồ lực của bức tranh: trọng lượng và hai lực căng, với các thành phần của mỗi lực căng vẽ nét đứt. Hãy nhìn thành phần hướng lên của mỗi lực căng: nó dài bằng một nửa trọng lượng.
:::

Các thành phần biến một bài toán theo hai phương thành hai bài toán trên một đường thẳng, loại bài bạn đã giải ở Tập S14. Mục tiếp theo dùng chúng trên mặt dốc, nơi hai trục là dọc theo mặt dốc và vuông góc với mặt dốc.

::: check chk:fan-components
1. Lực \qty{50}{N} hợp với chiều dương của trục $x$ góc \qty{60}{°}. Tìm $F_x$ và $F_y$.
2. Lực có $F_x = \qty{-6.0}{N}$ và $F_y = \qty{8.0}{N}$. Tìm độ lớn của lực, và cho biết nó hướng về phía nào.
3. Một bạn học sinh vẽ lực và hai thành phần của nó thành ba mũi tên nét liền trên cùng một giản đồ lực. Bạn ấy sai ở đâu?
4. Hai lực \qty{20}{N} tác dụng lên một vật, một lực theo chiều dương của trục $x$ và một lực theo chiều dương của trục $y$. Tìm độ lớn và góc của hợp lực.
5. Cái đèn trọng lượng \qty{10}{N} treo bằng hai sợi dây, mỗi dây hợp với phương ngang góc \qty{30}{°}. Tìm lực căng của mỗi sợi dây.
:::
