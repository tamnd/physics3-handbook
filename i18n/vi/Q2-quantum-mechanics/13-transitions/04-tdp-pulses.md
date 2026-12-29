---
title: Xung và đồng hồ
source: content/Q2-quantum-mechanics/13-transitions/04-tdp-pulses.md
source_hash: "d8edcfa6"
translator: agent
reviewed_by: ""
---

Nằm vào một máy chụp cộng hưởng từ ở bệnh viện, bạn nghe thấy tiếng gõ và tiếng rền. Cái bạn không nghe thấy là chính cú đẩy. Nhiều lần mỗi giây, một cuộn dây quanh bạn phát ra một sóng vô tuyến ngắn ở $\qty{63.9}{MHz}$. Nó làm các proton trong nước của cơ thể bạn nghiêng đi một góc mà ai đó đã chọn. Mục này nói về việc chọn góc.

## Góc của một cú đẩy

Tại cộng hưởng, hệ quy chiếu quay thật đơn giản. Từ trường mạnh biến mất, và mũi tên quay quanh từ trường yếu với tần số góc $\Omega$. Nếu cú đẩy kéo dài trong thời gian $t$, nó quay mũi tên một góc
$$ \theta = \Omega\,t , \qquad P_2 = \sin^2\frac{\theta}{2} . $$ {#eq:tdp-angle}
Một cú đẩy có độ dài chọn sẵn gọi là một *xung*, và người ta gọi tên nó theo góc, @fig:tdp-pulses.

::: figure fig:tdp-pulses {fig=q2-13-pulses width=1 interactive=tdp-pulses}
Ba xung tại cộng hưởng, trong hệ quy chiếu quay. Mũi tên xuất phát từ cực trên và quay quanh từ trường yếu. (a) Một nửa xung, $\theta = 90°$. Hai trạng thái có xác suất bằng nhau. (b) Một xung lật trạng thái, $\theta = 180°$. (c) Một xung $360°$. Mũi tên trở về chỗ cũ.
:::

*Xung $180°$* lật trạng thái. Thời gian của nó là $\pi/\Omega$.

*Xung $90°$* để mũi tên lại trên xích đạo. Mỗi trạng thái có xác suất $\frac12$. Giả sử mọi hạt nhân đều xuất phát từ trạng thái 1. Khi ấy đây không phải là một hỗn hợp gồm những hạt nhân chỉ lên và những hạt nhân chỉ xuống. Mỗi hạt nhân chỉ sang ngang, cùng một hướng với mọi hạt nhân khác. Trong vật chất thông thường, chỉ một số dư nhỏ của các hạt nhân khởi đầu như vậy, và @ex:tdp-scanner đếm số dư ấy.

*Xung $360°$* không làm gì mà bạn nhìn thấy được trong $P_2$. Vậy hãy nghĩ lại câu hỏi thứ hai ở đầu chương. Từ trường đã lật hạt nhân. Từ trường gấp đôi trong cùng thời gian cho $360°$, và hạt nhân lại như lúc đầu.

## Một nam châm biết phát sóng

Các proton làm gì sau một xung $90°$? Cú đẩy đã tắt, và mũi tên nằm trên xích đạo. Trong phòng thí nghiệm, nó chạy quanh từ trường mạnh 63,9 triệu vòng mỗi giây. Lúc này nhiều proton chạy cùng nhau, đều bước. Chúng là một nam châm nhỏ đang quay, và một nam châm quay tạo ra điện áp trong cuộn dây. Felix Bloch và Edward Purcell cùng hai nhóm của họ đã cho thấy điều này vào năm 1946 [@bloch1946; @purcell1946]. Tín hiệu đến từ vật chất thông thường: parafin ở một phòng thí nghiệm, nước ở phòng thí nghiệm kia.

Máy chụp thêm vào một mẹo. Nó làm từ trường mạnh ở bên này cơ thể bạn hơi mạnh hơn ở bên kia. Khi ấy mỗi chỗ trả lời bằng tần số của riêng mình, và máy tính xếp các tần số thành một bức ảnh.

::: example ex:tdp-scanner (Một xung cho cái đầu của bạn)
Một máy chụp có từ trường $\qty{1.5}{T}$. Xung của nó có từ trường quay $\qty{10}{\micro T}$. (a) Tần số là bao nhiêu? (b) Một xung $90°$ kéo dài bao lâu? (c) Trước khi có xung, trong một triệu proton, số proton ở trạng thái dưới nhiều hơn số ở trạng thái trên bao nhiêu?

*(a)* $\qty{42.58}{MHz/T} \times \qty{1.5}{T} = \qty{63.9}{MHz}$.

*(b)* $\Omega/2\pi = \qty{426}{Hz}$, như trong @ex:tdp-proton. Một phần tư chu kì mất $\qty{0.59}{ms}$.

*(c)* Hai mức cách nhau $hf = \qty{4.23e-26}{J}$. Nhiệt của cơ thể có $k_\mathrm{B}T = \qty{4.28e-21}{J}$ ở $\qty{310}{K}$. Theo quy tắc Boltzmann, hiệu của hai phần là $hf/(2k_\mathrm{B}T) = 4{,}9 \times 10^{-6}$. Vậy trong một triệu proton có 5 proton làm nên tín hiệu, còn tất cả những proton khác triệt tiêu nhau. Một nam châm mạnh có ích vì nó làm con số này lớn lên.
:::

## Hai nửa xung và một khoảng chờ

Muốn tìm đúng một tần số, bạn phải đẩy lâu. Nhưng khó mà giữ một cú đẩy như nhau trên cả một quãng đường dài. Năm 1950, Norman Ramsey tìm ra một cách hay hơn [@ramsey1950]. Cho một xung $90°$ ngắn. Rồi chờ một thời gian dài $T$, không đẩy gì cả. Rồi cho xung $90°$ thứ hai.

::: figure fig:tdp-ramsey {fig=q2-13-ramsey width=1}
Cách làm của Ramsey, trong hệ quy chiếu quay. (a) Xung thứ nhất đưa mũi tên tới xích đạo. (b) Trong lúc chờ, nó chạy dọc xích đạo một góc $\delta T$. (c) Xung thứ hai. Nếu mũi tên chưa dời chỗ, nó đi xuống cực dưới. Nếu nó đã dời đi $180°$, nó trở lên trên.
:::

@fig:tdp-ramsey cho thấy điều gì xảy ra. Trong lúc chờ, nguyên tử là một chiếc kim chạy với $\omega_0$. Nguồn phát cú đẩy có chiếc kim của riêng nó, và chiếc kim ấy chạy với $\omega$. Xung thứ hai so sánh hai chiếc kim. Nếu chúng vẫn trùng nhau, hai xung cộng lại thành $180°$. Nếu chúng lệch nhau nửa vòng, xung thứ hai xoá đi việc của xung thứ nhất.

::: derivation der:tdp-ramsey (Các vân)
*Xung thứ nhất.* Phép quay $90°$ quanh $x$ đưa trạng thái 1 tới $b_1 = 1/\sqrt2$, $b_2 = -i/\sqrt2$. Ta coi xung ngắn đến mức $\delta$ không đáng kể trong lúc có xung.

*Khoảng chờ.* Khi không có cú đẩy, trong bảng số chỉ còn đường chéo, với $\pm\frac12\hbar\delta$. Vậy $b_1$ nhận thừa số $e^{-i\delta T/2}$, và $b_2$ nhận $e^{+i\delta T/2}$.

*Xung thứ hai.* Cũng phép quay ấy cho $b_2^\text{new} = (b_2 - i\,b_1)/\sqrt2$. Thế hai giá trị vào:
$$ b_2^\text{new} = -\frac{i}{2}\bigl(e^{i\delta T/2} + e^{-i\delta T/2}\bigr) = -i\cos\frac{\delta T}{2} . $$
:::

$$ P_2 = \cos^2\frac{\delta T}{2} . $$ {#eq:tdp-ramsey}

Nếu bạn vặn núm tần số, $P_2$ lên rồi xuống, @fig:tdp-fringes. Đây là những *vân*, như ở hai khe của Chương 1. Ở đó, một electron có hai con đường tới một chỗ. Ở đây, một nguyên tử có hai con đường tới trạng thái 2: nó đổi trạng thái trong xung thứ nhất hoặc trong xung thứ hai. Hai con đường cộng lại bằng biên độ. Một vân rộng
$$ \Delta f = \frac{1}{T} $$ {#eq:tdp-fringe}
tính từ đỉnh này tới đỉnh kế tiếp. Các xung có thể ngắn và thô. Chỉ có khoảng chờ là phải dài và yên tĩnh.

::: figure fig:tdp-fringes {fig=q2-13-fringes width=1}
Xác suất của trạng thái 2 sau hai nửa xung, theo độ lệch tần số, tính bằng @eq:tdp-push. (a) Toàn bộ hình. Độ rộng của nó do các xung ngắn mà có. (b) Phần giữa, với khoảng chờ dài gấp 10 lần và gấp 20 lần độ dài của một xung.
:::

## Một chiếc đồng hồ làm bằng nguyên tử

Bây giờ hãy lật ngược ý tưởng. Hãy cho nguồn phát cú đẩy là một chiếc đồng hồ có thể chạy hơi sai. Hãy để các nguyên tử kiểm tra nó. Nếu $P_2$ ở đỉnh của vân giữa, nguồn có đúng tần số của nguyên tử. Nếu $P_2$ tụt xuống, một mạch điện đẩy nguồn trở lại. Đó là **đồng hồ nguyên tử**.

Louis Essen và Jack Parry làm ra chiếc tốt đầu tiên vào năm 1955, với một chùm xesi [@essen1955]. Hai mức là hai cách ghép spin của hạt nhân với spin của electron ngoài cùng. Mọi nguyên tử xesi trên thế giới đều có hai mức ấy cách nhau như nhau. Từ năm 1967, đó là định nghĩa của giây: 9 192 631 770 chu kì của cú đẩy này là một giây, chính xác [@bipm2019].

::: figure fig:tdp-clock {fig=q2-13-clock width=1}
Một đồng hồ có vòi phun nguyên tử xesi. (a) Một đám nguyên tử lạnh được tung lên cao. Nó đi qua vi sóng lúc đi lên và một lần nữa lúc rơi xuống. Đó là hai nửa xung. (b) Vân giữa, với khoảng chờ nửa giây.
:::

::: example ex:tdp-clock (Một vòi phun nguyên tử)
Các nguyên tử xesi lạnh bay lên qua một hộp có vi sóng. Chúng lên cao hơn hộp $\qty{0.31}{m}$ rồi rơi trở lại qua hộp, @fig:tdp-clock. (a) Khoảng chờ dài bao lâu? (b) So với tần số, một vân rộng bao nhiêu? (c) Một chiếc đồng hồ được phép sai chưa tới một giây trong 300 triệu năm. Nó phải tìm điểm giữa của vân chính xác đến đâu?

*(a)* Lên rồi xuống mất $T = 2\sqrt{2h/g} = \qty{0.50}{s}$.

*(b)* Các đỉnh cách nhau $1/T = \qty{2.0}{Hz}$, và một vân rộng $\qty{1.0}{Hz}$ ở nửa chiều cao. Đó là $1{,}1 \times 10^{-10}$ của $\qty{9.19}{GHz}$.

*(c)* 300 triệu năm là $\qty{9.5e15}{s}$. Một giây trong đó là phần $1{,}1 \times 10^{-16}$. Đồng hồ phải tìm điểm giữa chính xác tới một phần triệu độ rộng của vân. Muốn vậy cần nhiều nguyên tử và lấy trung bình thật lâu. Nguyên tử chậm hơn thì còn có ích hơn. Nhưng trong một vòi phun, khoảng chờ một giây cần độ cao $\qty{1.2}{m}$.
:::

::: check chk:tdp-pulses
1. Một xung $90°$ kéo dài $\qty{8}{\micro s}$. Với cùng từ trường ấy, xung $180°$ kéo dài bao lâu? So với từ trường ban đầu, từ trường phải mạnh gấp mấy để lật trạng thái trong $\qty{8}{\micro s}$?
2. Tại cộng hưởng, hai nửa xung nối tiếp nhau ngay, không có khoảng chờ. $P_2$ bằng bao nhiêu? Nếu khoảng chờ cho $\delta T = 180°$ thì nó bằng bao nhiêu?
3. Một đồng hồ dùng khoảng chờ $\qty{10}{ms}$ (một chùm nguyên tử). Các vân cách nhau bao xa?
:::
