---
title: Mặt dốc
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/03-fan-slopes.md
source_hash: "e8ce0748"
translator: agent
reviewed_by: ""
---

Bản đồ khu trượt tuyết cho độ dốc của đường trượt bằng một góc, và bản thiết kế đường dốc cho xe lăn cũng vậy. Ở @sec:frc-slope-parts, bạn tách trọng lượng trên mặt dốc bằng các tỉ số $h/L$ và $d/L$. Giờ các tỉ số này đã có tên, nên chỉ cần góc của mặt dốc là đủ để tách trọng lượng. Mục này làm việc đó. Rồi nó tìm phản lực pháp tuyến, góc mà vật bắt đầu trượt, và gia tốc trên mặt dốc nhẵn.

## Trọng lượng dọc theo mặt dốc và vuông góc với mặt dốc

Xét vật trên mặt dốc phẳng, nghiêng góc $\theta$ so với sàn nằm ngang. Trọng lượng $F_g$ của vật hướng thẳng xuống. Hãy tách nó thành thành phần $F_\parallel$ hướng xuống dốc và thành phần $F_\perp$ hướng vào mặt dốc, @fig:fan-slope-weight. Theo @eq:frc-parts, hai thành phần này là $F_g h/L$ và $F_g d/L$. Rồi @eq:fan-slope-ratios đổi $h/L$ thành $\sin\theta$ và $d/L$ thành $\cos\theta$:

$$ F_\parallel = F_g \sin\theta , \qquad F_\perp = F_g \cos\theta . $$ {#eq:fan-slope-parts}

Ở đây $\theta$ là góc nghiêng của mặt dốc so với phương ngang, và $F_\perp$ hướng vào mặt dốc. Cùng góc ấy cũng nằm giữa trọng lượng và đường vuông góc với mặt dốc. Hãy quay sàn và một đường thẳng đứng dựng từ sàn đi một góc $\theta$. Sàn trở thành mặt dốc, còn đường thẳng đứng trở thành đường vuông góc với mặt dốc. Trọng lượng có phương thẳng đứng, nên nó hợp với đường vuông góc với mặt dốc góc $\theta$. Trong tam giác của trọng lượng, $F_\perp$ nằm kề $\theta$ và nhận côsin.

::: figure fig:fan-slope-weight {fig=s15-01-slope-weight width=0.9 interactive=fan-slope}
(a) Khối vật trên mặt dốc, với trọng lượng của nó. (b) Trọng lượng đặt tại một dấu chấm, vẽ với tỉ lệ lớn hơn. Thành phần hướng xuống dốc và thành phần hướng vào mặt dốc vẽ nét đứt. Hãy nhìn góc giữa trọng lượng và thành phần hướng vào mặt dốc: đó là góc của mặt dốc.
:::

Trong phiên bản chuyển động của @fig:fan-slope-weight, một thanh trượt làm nghiêng tấm ván, còn thanh trượt kia đặt $\mu_s$. Các thành phần của trọng lượng, phản lực pháp tuyến và lực ma sát nghỉ thay đổi theo, và khối vật trượt khi $\tan\theta > \mu_s$.

Nhiều học sinh gán côsin cho thành phần dọc theo mặt dốc, vì mặt dốc trông như cạnh dài nằm kề góc. Sàn nằm ngang cho thấy cái sai. Ở $\theta = \qty{0}{°}$, không có gì kéo vật dọc theo sàn, nên $F_\parallel$ phải bằng không, và chỉ có $\sin\qty{0}{°} = 0$ cho kết quả này. Trên bức tường, ở $\qty{90}{°}$, toàn bộ trọng lượng hướng dọc theo bức tường, và $\sin\qty{90}{°} = 1$. Hai thành phần cũng dựng lại được trọng lượng, như ở @der:fan-components, vì $\sin^2\theta + \cos^2\theta = 1$.

Quyển sách ở @ex:frc-book-parts nằm trên tấm ván dài \qty{1.0}{m}, đầu trên cao \qty{0.60}{m}. Vậy $\sin\theta = 0{,}60$, và phím $\sin^{-1}$ đổi giá trị này thành \qty{36.87}{°}. Với $F_g = \qty{19.62}{N}$, @eq:fan-slope-parts cho $F_\parallel = \qty{11.8}{N}$ và $F_\perp = \qty{15.7}{N}$, đúng các thành phần ở Tập S14.

## Phản lực pháp tuyến trên mặt dốc

Vật đứng yên trên mặt dốc không đi vào mặt dốc, cũng không rời khỏi mặt dốc. Vậy theo phương vuông góc với mặt dốc, các lực cân bằng nhau, như ở @eq:fan-balance. Tấm ván đẩy ra bằng phản lực pháp tuyến, còn trọng lượng ép vào bằng $F_\perp$. Nếu không có lực nào khác theo phương vuông góc với mặt dốc, hai lực này bằng nhau:

$$ F_N = F_g \cos\theta . $$ {#eq:fan-normal}

Vì vậy phản lực pháp tuyến trên mặt dốc nhỏ hơn trọng lượng $m g$, và nó giảm khi mặt dốc đứng hơn. Điều này cũng đúng với vật trượt dọc theo mặt dốc, vì vật cũng không chuyển động theo phương vuông góc với mặt dốc. Lực đẩy hay lực kéo xiên góc so với mặt dốc làm thay đổi phản lực pháp tuyến; @sec:fan-pulling-at-an-angle chỉ ra cách thay đổi.

## Góc mà vật bắt đầu trượt

Nâng đầu trên của tấm ván từ từ, có quyển sách nằm yên trên đó. Lực ma sát nghỉ giữ quyển sách, nên nó bằng $F_g\sin\theta$ và hướng lên dốc. Theo @eq:frc-static, giới hạn của nó là $\mu_s F_N = \mu_s F_g\cos\theta$. Khi $\theta$ tăng, lực ma sát cần có tăng lên, còn giới hạn của nó giảm đi. Quyển sách bắt đầu trượt khi hai giá trị này bằng nhau, $F_g\sin\theta = \mu_s F_g\cos\theta$. Chia hai vế cho $F_g\cos\theta$, và dùng $\tan\theta = \sin\theta/\cos\theta$:

$$ \tan\theta = \mu_s . $$ {#eq:fan-slip}

Điều này đúng khi vật nằm yên trên mặt dốc, không có gì đẩy vật, và mặt dốc nghiêng dần từ từ. Vật cũng phải trượt, không bị lật. Vì $\tan\theta = h/d$, đây chính là quy tắc $\mu_s = h/d$ của @eq:frc-slip. Vì sao quyển sách nặng bắt đầu trượt ở cùng góc với quyển sách nhẹ? Trọng lượng bị triệt tiêu khỏi @eq:fan-slip, nên chỉ hai bề mặt quyết định góc trượt.

::: example ex:fan-slip (Góc mà quyển sách bắt đầu trượt)
Quyển sách nằm trên tấm ván dài \qty{1.0}{m}, và giữa chúng có $\mu_s = 0{,}35$, @fig:fan-book-slip. Bạn nâng đầu trên của tấm ván từ từ. Quyển sách bắt đầu trượt ở góc nào, và khi đó đầu trên của tấm ván cao bao nhiêu?

Dữ kiện: $\mu_s = 0{,}35$; $L = \qty{1.0}{m}$.

Ước lượng: $\tan\qty{30}{°} = 0{,}577$, và với góc nhỏ, tang tăng gần như tỉ lệ thuận với góc. Vậy góc bằng khoảng $0{,}35/0{,}577$ của \qty{30}{°}, gần \qty{18}{°}.

Theo @eq:fan-slip, $\tan\theta = 0{,}35$. Ở chế độ độ, phím $\tan^{-1}$ đổi 0,35 thành \qty{19.29}{°}, nên quyển sách bắt đầu trượt ở khoảng \qty{19.3}{°}. Độ cao của đầu trên là
$$ h = L \sin\theta = \qty{0.330}{m} . $$

Đơn vị: $\mu_s$ và tang không có đơn vị, còn $h$ tính bằng mét, như $L$.

Kiểm tra: $d = L\cos\theta = \qty{0.944}{m}$, và $h/d = 0{,}350$, đúng bằng $\mu_s$, như @eq:frc-slip đòi hỏi. Với $\mu_s = 0$, quyển sách sẽ trượt ngay ở \qty{0}{°}, còn $\mu_s$ lớn hơn cho góc dốc hơn. Góc tìm được gần với ước lượng.
:::

::: figure fig:fan-book-slip {fig=s15-01-book-slip width=0.6}
Quyển sách ở @ex:fan-slip trên tấm ván, ở góc mà nó bắt đầu trượt. Hãy nhìn chồng sách dưới tấm ván: nó quyết định độ cao $h$ của đầu trên, và do đó quyết định góc $\theta$.
:::

## Trượt không ma sát

Vật tăng tốc nhanh đến mức nào khi không có lực ma sát cản lại? Trên mặt dốc nhẵn, chẳng hạn mặt băng ướt, lực duy nhất dọc theo mặt dốc là $F_g\sin\theta$. Định luật 2 Newton (@sec:snd-law) theo phương dọc mặt dốc cho $m a = m g\sin\theta$, và khối lượng bị triệt tiêu:

$$ a = g\sin\theta . $$ {#eq:fan-smooth}

Điều này đúng khi không có ma sát, và $a$ hướng xuống dốc. Vì $\sin\theta = h/L$, đây chính là $g h/L$ ở @sec:frc-on-a-slope.

::: example ex:fan-smooth (Khối vật trên mặt dốc nhẵn)
Khối vật \qty{2.0}{kg} trượt xuống mặt dốc nhẵn nghiêng \qty{30}{°}, không có ma sát, @fig:fan-smooth. Tìm gia tốc của khối vật và phản lực pháp tuyến tác dụng lên nó.

Dữ kiện: $m = \qty{2.0}{kg}$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Ước lượng: $\sin\qty{30}{°} = 0{,}5$, nên gia tốc bằng một nửa $g$, khoảng \qty{5}{m/s^2}. Trọng lượng khoảng \qty{20}{N}, và phản lực pháp tuyến nhỏ hơn một chút.

Chọn trục $x$ hướng xuống dốc và trục $y$ hướng ra khỏi mặt dốc. Trọng lượng là $F_g = m g = \qty{19.62}{N}$. Theo phương dọc mặt dốc, @eq:fan-smooth cho
$$ a = g\sin\theta = \qty{4.905}{m/s^2} \approx \qty{4.9}{m/s^2} . $$
Theo phương vuông góc với mặt dốc, khối vật không chuyển động, nên @eq:fan-normal cho
$$ F_N = F_g\cos\theta = \qty{16.99}{N} \approx \qty{17.0}{N} . $$

Đơn vị: $g$ tính bằng mét trên giây bình phương, và sin không có đơn vị, nên $a$ tính bằng mét trên giây bình phương. $F_N$ tính bằng niutơn, như $F_g$.

Kiểm tra: ở \qty{90}{°}, công thức cho $a = g$, tức là rơi tự do, còn ở \qty{0}{°} nó cho $a = 0$. Phản lực pháp tuyến nhỏ hơn trọng lượng \qty{19.62}{N}, đúng như phải thế trên mặt dốc.
:::

::: figure fig:fan-smooth {fig=s15-01-smooth width=1}
Khối vật ở @ex:fan-smooth. (a) Khối vật trên mặt dốc nhẵn, với gia tốc hướng xuống dốc. (b) Giản đồ lực, với các trục dọc theo mặt dốc và vuông góc với mặt dốc. Hãy nhìn phản lực pháp tuyến: nó dài bằng thành phần của trọng lượng hướng vào mặt dốc. Chỉ còn lại thành phần hướng xuống dốc.
:::

Mục tiếp theo trở lại với xe trượt tuyết ở đầu chương, nơi sợi dây cũng kéo xiên góc.

::: check chk:fan-slopes
1. Cái hộp trọng lượng \qty{50}{N} nằm yên trên mặt dốc nghiêng \qty{30}{°}. Tìm thành phần của trọng lượng dọc theo mặt dốc và thành phần vuông góc với mặt dốc.
2. Một bạn học sinh viết $F_\parallel = F_g\cos\theta$. Dùng sàn nằm ngang để chứng tỏ rằng công thức này sai.
3. Chiếc giày trên đường dốc có $\mu_s = 0{,}80$. Đường dốc nghiêng góc nào thì chiếc giày bắt đầu trượt?
4. Xe trượt tuyết trượt xuống mặt dốc băng nhẵn nghiêng \qty{10}{°}. Tìm gia tốc của xe.
5. Trên mặt dốc nghiêng góc nào thì phản lực pháp tuyến tác dụng lên vật bằng một nửa trọng lượng của vật?
:::
