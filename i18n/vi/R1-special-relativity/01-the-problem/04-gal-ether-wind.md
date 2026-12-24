---
title: Ête lẽ ra phải làm gì
source: content/R1-special-relativity/01-the-problem/04-gal-ether-wind.md
source_hash: "fd56c7bb"
translator: agent
reviewed_by: ""
---

Nếu ánh sáng là sóng trong ête, thì phòng thí nghiệm trên Trái Đất đang chuyển động nằm trong một luồng gió ête. Gió ấy mạnh bao nhiêu, và nó làm gì với ánh sáng trong phòng thí nghiệm? Mục này tính câu trả lời chỉ bằng phép cộng vận tốc. Câu trả lời là một khoảng thời gian nhỏ tới mức chỉ sự giao thoa ánh sáng mới phát hiện được.

## Trái Đất trong ête

Trái Đất quay quanh Mặt Trời trên quỹ đạo gần tròn bán kính $r = \const{au}$, mỗi vòng mất một năm, $T = \qty{3.156e7}{s}$. Tốc độ của nó trên quỹ đạo là $v = 2\pi r/T = \qty{29.8}{km/s}$.

Giả sử ête đứng yên so với Mặt Trời. Khi đó Trái Đất chuyển động xuyên qua ête với tốc độ \qty{29.8}{km/s}, và trong hệ quy chiếu của phòng thí nghiệm trên Trái Đất, ête trôi qua với tốc độ ấy: đó là **gió ête**. Ngay cả khi ête chuyển động theo cách nào khác, vận tốc của Trái Đất so với ête vẫn thay đổi hai lần \qty{29.8}{km/s} trong nửa năm, khi Trái Đất sang phía bên kia quỹ đạo. Vậy vào một lúc nào đó trong năm, gió phải mạnh ít nhất chừng ấy. Sự quay của Trái Đất thêm vào chưa tới \qty{0.5}{km/s}, ở xích đạo.

Độ lớn của hiệu ứng lên ánh sáng phụ thuộc vào tốc độ gió tính theo đơn vị tốc độ ánh sáng. Ta gọi tỉ số đó là

$$
\beta = \frac{v}{c} .
$$ {#eq:gal-beta}

Với Trái Đất trên quỹ đạo, $\beta = (\qty{29.8}{km/s})/c = 0{,}994 \times 10^{-4}$, ta làm tròn thành $10^{-4}$. Gió bằng một phần vạn tốc độ ánh sáng: nhỏ, nhưng không vô vọng, nếu phép thử được làm tốt.

## Hai chiếc thuyền trên sông

Một cuộc đua trên sông cho thấy gió làm thay đổi chuyến đi và về như thế nào. Mỗi chiếc trong hai chiếc thuyền chạy với tốc độ \qty{2}{m/s} so với nước, và sông chảy với tốc độ \qty{1}{m/s} (@fig:gal-river). Một thuyền đi ngược dòng \qty{100}{m} rồi quay lại. Thuyền kia đi \qty{100}{m} ngang sông sang bờ bên kia rồi quay lại. Thuyền nào thắng?

::: figure fig:gal-river {fig=r1-01-river width=1 interactive=gal-river}
Hai chiếc thuyền trên dòng sông chảy sang phải với tốc độ \qty{1}{m/s}. Mỗi thuyền chạy với tốc độ \qty{2}{m/s} so với nước. (a) Thuyền đi dọc sông đi ngược dòng \qty{100}{m} với tốc độ \qty{1}{m/s} so với bờ và quay về với tốc độ \qty{3}{m/s}: \qty{133.3}{s}. (b) Thuyền đi ngang hướng mũi hơi chếch lên phía thượng nguồn, để đi thẳng ngang sông với tốc độ \qty{1.73}{m/s} mỗi chiều: \qty{115.5}{s}. Trong nước lặng, cả hai đều mất \qty{100}{s}. Trong hình động, hãy đặt tốc độ của dòng sông và xem hai thời gian.
:::

Thuyền đi dọc sông chạy với tốc độ $2 - 1 = \qty{1}{m/s}$ so với bờ khi ngược dòng, và $2 + 1 = \qty{3}{m/s}$ khi xuôi dòng. Nó mất $100/1 + 100/3 = \qty{133.3}{s}$.

Thuyền đi ngang phải hướng mũi hơi chếch lên phía thượng nguồn, nếu không dòng sông sẽ cuốn nó xuống. Vận tốc của nó so với nước, \qty{2}{m/s}, bằng tổng của vận tốc dòng sông, \qty{1}{m/s} xuôi dòng, và vận tốc của nó so với bờ, thẳng ngang sông. Ba vận tốc này tạo thành tam giác vuông, nên tốc độ thẳng ngang sông là $\sqrt{2^2 - 1^2} = \qty{1.73}{m/s}$, lúc về cũng vậy. Nó mất $200/1{,}73 = \qty{115.5}{s}$.

Thuyền đi ngang thắng. Trong nước lặng cả hai đều mất \qty{100}{s}, và dòng chảy làm cả hai chậm đi, nhưng thuyền đi dọc sông chậm hơn. Người trên bờ chỉ cần biết tốc độ của thuyền trong nước lặng là có thể bấm giờ hai chuyến đi và tìm ra tốc độ của dòng sông.

## Hai nhánh trong gió ête

Bây giờ cho ánh sáng thực hiện hai chuyến đi. Ngọn đèn gửi ánh sáng tới một gương cách $L$ dọc theo gió ête rồi quay về, và tới một gương cùng khoảng cách nhưng vuông góc với gió rồi quay về. Trong hệ quy chiếu của phòng thí nghiệm, ánh sáng đi với tốc độ $c$ so với ête, còn ête trôi qua với tốc độ $v$.

::: derivation der:gal-arms (Chuyến đi và về của ánh sáng dọc theo và vuông góc với gió ête)
*Dọc theo gió.* Theo @eq:gal-velocity, ngược gió ánh sáng đi với tốc độ $c - v$ so với phòng thí nghiệm, và xuôi gió với tốc độ $c + v$. Chuyến đi và về mất

$$
t_\parallel = \frac{L}{c - v} + \frac{L}{c + v} = \frac{2Lc}{c^2 - v^2} .
$$

Chia cả tử và mẫu cho $c^2$ và dùng $\beta = v/c$:

$$
t_\parallel = \frac{2L/c}{1 - \beta^2} .
$$ {#eq:gal-t-parallel}

*Vuông góc với gió.* Như với chiếc thuyền, ánh sáng quay về đúng ngọn đèn phải chếch hơi ngược vào gió. Vận tốc của nó so với ête, có độ lớn $c$, bằng tổng của vận tốc gió và vận tốc của nó theo chiều ngang phòng thí nghiệm. Tốc độ theo chiều ngang là $\sqrt{c^2 - v^2}$ mỗi chiều, và chuyến đi và về mất

$$
t_\perp = \frac{2L}{\sqrt{c^2 - v^2}} = \frac{2L/c}{\sqrt{1 - \beta^2}} .
$$ {#eq:gal-t-perp}
:::

Cả hai thời gian đều lớn hơn thời gian $2L/c$ mà ánh sáng cần khi không có gió, và chuyến đi dọc theo gió lâu nhất, như với các chiếc thuyền. @fig:gal-arms vẽ hai đường đi trong hệ quy chiếu của ête, nơi dụng cụ chuyển động còn ánh sáng đi với tốc độ $c$ theo mọi hướng. Michelson và Morley đã vẽ chúng theo cùng cách năm 1887.

::: figure fig:gal-arms {fig=r1-01-arms width=1 interactive=gal-ether-arms}
Hai nhánh của dụng cụ trong hệ quy chiếu của ête, nơi dụng cụ chuyển động sang phải với tốc độ $v$ còn ánh sáng đi với tốc độ $c$. Tốc độ được vẽ ở $v = 0{,}3c$ để thấy rõ hiệu ứng. (a) Dọc theo chuyển động, gương xa chạy ra xa ánh sáng lúc đi, còn đầu gần chạy về phía ánh sáng lúc về. (b) Vuông góc với chuyển động, ánh sáng đi xiên để gặp gương và đi xiên trở về. Chuyến đi và về dọc theo mất $t_\parallel = (2L/c)/(1 - \beta^2)$, chuyến vuông góc mất $t_\perp = (2L/c)/\sqrt{1 - \beta^2}$. Trong hình động, nhìn từ phòng thí nghiệm, hãy đặt tốc độ gió ête từ 0 tới $0{,}6c$ và xoay dụng cụ; hai thời gian và hiệu của chúng thay đổi theo, tính bằng đơn vị $2L/c$.
:::

## Vì sao chuyến đi và về chỉ cho bình phương

Hai thời gian khác $2L/c$ những thừa số phụ thuộc vào $\beta^2$, không phải vào $\beta$. Đó không phải chuyện ngẫu nhiên. Lúc đi ngược gió, ánh sáng mất thêm thời gian tỉ lệ với $\beta$, và lúc về nó lấy lại thời gian tỉ lệ với $\beta$. Hai số hạng bậc nhất triệt tiêu nhau, và phần còn lại là bậc hai. Tiếng vọng của @ex:gal-sound-wind cho thấy cùng điều đó.

Với $\beta$ nhỏ, chuỗi nhị thức của math3:N1, $1/(1 - x) \approx 1 + x$ và $1/\sqrt{1 - x} \approx 1 + x/2$, với $x = \beta^2$ cho

$$
t_\parallel \approx \frac{2L}{c} \left( 1 + \beta^2 \right), \qquad t_\perp \approx \frac{2L}{c} \left( 1 + \frac{\beta^2}{2} \right) .
$$ {#eq:gal-times-small}

Vậy hiệu của hai chuyến đi là

$$
t_\parallel - t_\perp \approx \frac{L}{c} \beta^2 .
$$ {#eq:gal-difference}

@fig:gal-beta-squared vẽ hiệu chính xác theo $\beta$. Ở tốc độ của Trái Đất, $\beta^2 = 10^{-8}$. Chuyến đi một chiều sẽ cho thay đổi $10^{-4}$, lớn hơn mười nghìn lần. Nhưng chuyến đi một chiều cần hai đồng hồ, mỗi đầu một chiếc, chỉnh khớp nhau tới mức sai lệch nhỏ hơn nhiều so với thời gian của chuyến đi. Ở thế kỉ mười chín không ai làm được điều đó, và Chương 2 cho thấy thậm chí "chỉnh khớp nhau" nghĩa là gì cũng chưa rõ. Chuyến đi và về chỉ cần một đồng hồ, đặt ở ngọn đèn, và nó trả giá cho điều đó bằng bình phương.

::: figure fig:gal-beta-squared {fig=r1-01-beta-squared width=0.8}
Hiệu của hai chuyến đi và về, tính bằng đơn vị $2L/c$, theo $\beta$, trên thang logarit. Đường liền là giá trị chính xác $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$; nó bám theo $\beta^2/2$, một đường thẳng hệ số góc 2. Đường nét đứt hệ số góc 1 là $\beta/2$, độ thay đổi mà chuyến đi một chiều trên quãng $L$ sẽ cho, tính cùng đơn vị. Ở tốc độ của Trái Đất, $\beta = 10^{-4}$, chuyến đi và về cho $5 \times 10^{-9}$, nhỏ hơn mười nghìn lần so với $5 \times 10^{-5}$ của chuyến đi một chiều.
:::

## Độ lớn của hiệu ứng

Hiệu một phần $10^8$ nhỏ đến mức nào? Một ví dụ với các con số của thí nghiệm năm 1887 cho thấy điều đó.

::: example ex:gal-ether-size (Các nhánh của Michelson và Morley)
*Bài toán.* Michelson và Morley gấp mỗi nhánh bằng các gương thành $L = \qty{11}{m}$. Lấy $\beta = 10^{-4}$. Hãy tìm thời gian của chuyến đi và về khi không có gió, và hiệu theo @eq:gal-difference. Hãy so sánh hiệu đó với chu kì của ánh sáng có bước sóng \qty{550}{nm}.

*Lời giải.* Khi không có gió, chuyến đi và về mất

$$
\frac{2L}{c} = \frac{\qty{22}{m}}{c} = \qty{73.4}{ns} .
$$

Hiệu bằng một nửa $\beta^2$ nhân với thời gian này:

$$
t_\parallel - t_\perp \approx \qty{73.4}{ns} \times \frac{10^{-8}}{2} = \qty{3.67e-16}{s} .
$$

Chu kì của ánh sáng bằng bước sóng chia cho tốc độ, $\qty{550e-9}{m} / c = \qty{1.83e-15}{s}$. Vậy hiệu bằng 0,20 chu kì.

*Kiểm tra.* Năm 1887 không đồng hồ nào đo được \qty{0.37}{fs}, và ngày nay cũng ít đồng hồ làm được. Nhưng hai chùm sáng gặp nhau sau hai chuyến đi tự so sánh độ trễ của chúng mà không tốn gì. Độ trễ một phần năm chu kì làm hệ vân giao thoa của chúng dịch đi một phần năm vân. Xoay dụng cụ $90^\circ$ thì hai nhánh đổi chỗ cho nhau, nên hệ vân phải dịch gấp đôi, 0,40 vân.
:::

Chính ánh sáng là đồng hồ. Hai chùm sáng rời ngọn đèn cùng pha và trở về lệch nhau một phần năm chu kì tạo nên một hệ dải sáng và dải tối, các vân giao thoa, dịch đi một phần năm vân. E3, Chương 7, giải thích cách giao thoa kế Michelson tách một chùm sáng thành hai, gửi chúng dọc theo hai nhánh rồi đưa chúng gặp lại nhau; R1 dùng kết quả và không trình bày lại dụng cụ. Độ dịch vân 0,40 vân khi xoay dụng cụ là dễ thấy. Michelson và Morley chế tạo dụng cụ để thấy nó năm 1887, và Phần còn lại của chương này kể họ đã tìm thấy gì.

::: check chk:gal-ether-wind
1. Thuyền chạy với tốc độ \qty{5}{m/s} so với nước trên dòng sông chảy với tốc độ \qty{3}{m/s}. Hãy tìm thời gian đi và về trên quãng \qty{200}{m} dọc sông và ngang sông.
2. Hãy tìm $t_\parallel$ và $t_\perp$ với $L = \qty{1.0}{m}$ và $\beta = 0{,}6$, tốc độ mà chỉ hình động cho phép.
3. Từ @eq:gal-times-small, hãy tìm hiệu của hai thời gian với $\beta = 0{,}01$, và so sánh với giá trị chính xác.
4. Dụng cụ đầu tiên của Michelson năm 1881 có các nhánh dài khoảng \qty{1.2}{m}. Khi xoay $90^\circ$, nó hứa hẹn độ dịch vân bao nhiêu, với ánh sáng \qty{550}{nm}?
:::
