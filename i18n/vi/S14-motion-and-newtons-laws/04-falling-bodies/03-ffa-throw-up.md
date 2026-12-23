---
title: Lên và xuống
source: content/S14-motion-and-newtons-laws/04-falling-bodies/03-ffa-throw-up.md
source_hash: "6de506fd"
translator: agent
reviewed_by: ""
---

Một quả bóng ném thẳng đứng lên chậm dần, dừng lại trong một khoảnh khắc ở điểm cao nhất, rồi rơi trở xuống. Khi đã rời tay, nó rơi tự do, @sec:ffa-galileo. Vì vậy nó có cùng một gia tốc khi đi lên, ở điểm cao nhất và khi đi xuống.

## Cú ném viết bằng phương trình

Ném một quả bóng thẳng đứng lên từ tay bạn với tốc độ $v_0$. Đặt gốc tọa độ ở tay, cho trục $y$ hướng lên, và bắt đầu tính giờ khi quả bóng rời tay. Khi đó vận tốc ban đầu là $+v_0$, và $a_y = -g$ trong suốt chuyến bay, khi lực cản của không khí không đáng kể. @eq:acc-v và @eq:acc-x cho
$$ v_y = v_0 - g t , $$ {#eq:ffa-throw-v}
$$ y = v_0 t - \frac{1}{2} g t^2 . $$ {#eq:ffa-throw-y}
Các phương trình này đúng cho đến khi quả bóng chạm đất hoặc có người bắt nó. Chúng không đúng khi tay còn đang đẩy quả bóng, vì lúc đó có một lực khác ngoài trọng lực tác dụng lên nó.

@fig:ffa-throw cho thấy một quả bóng ném lên với \qty{12}{m/s}, tại các thời điểm cách đều nhau \qty{0.306}{s}. Sau mỗi bước, vận tốc giảm $g \times \qty{0.306}{s} = \qty{3}{m/s}$. Nó đi từ 12 xuống 9, 6, 3 và \qty{0}{m/s} khi đi lên, rồi đến $-3$, $-6$, $-9$ và \qty{-12}{m/s} khi đi xuống. Các mũi tên vận tốc ngắn dần khi quả bóng đi lên, và dài dần khi nó rơi xuống, còn mũi tên gia tốc thì như nhau ở mọi điểm.

::: figure fig:ffa-throw {fig=s14-04-throw width=0.9 interactive=ffa-throw}
Một quả bóng ném thẳng đứng lên với \qty{12}{m/s}, tại các thời điểm cách đều nhau \qty{0.306}{s}, với trục $y$ hướng lên và gốc tọa độ ở tay. Đường đi lên và đường đi xuống được vẽ cạnh nhau cho dễ phân biệt; thật ra quả bóng chuyển động trên một đường thẳng đứng. Các con số là vận tốc $v_y$ tính bằng mét trên giây. Các mũi tên mảnh chỉ gia tốc, như nhau ở mọi điểm và ở điểm cao nhất.
:::

## Điểm cao nhất

Ở điểm cao nhất, quả bóng dừng lại trong một khoảnh khắc, nên tại đó $v_y = 0$. Thay $v_y = 0$ vào @eq:ffa-throw-v: quả bóng lên đến điểm cao nhất lúc $t = v_0/g$. Gia tốc ở đó cũng bằng không chăng? Không: nó bằng $g$ hướng xuống, như ở mọi điểm khác. Nếu gia tốc ở điểm cao nhất bằng không, vận tốc sẽ giữ nguyên bằng không, và quả bóng sẽ treo lơ lửng trên không. Vận tốc chỉ bằng không ở đó trong một khoảnh khắc, còn sự thay đổi của vận tốc vẫn tiếp diễn đều như trước.

@fig:ffa-throw-graphs cho thấy điều này trên đồ thị. Đồ thị vận tốc theo thời gian là một đường thẳng duy nhất có độ dốc $-g$. Nó cắt trục thời gian tại điểm cao nhất và tiếp tục với cùng độ dốc ở phía dưới trục. Đồ thị vị trí theo thời gian là một parabol có đỉnh là điểm cao nhất, nơi tiếp tuyến của nó nằm ngang.

::: figure fig:ffa-throw-graphs {fig=s14-04-throw-graphs width=1}
Quả bóng của @fig:ffa-throw. (a) Vị trí $y$ theo thời gian, một parabol có đỉnh tại \qty{1.22}{s}. (b) Vận tốc $v_y$ theo thời gian, một đường thẳng duy nhất có độ dốc $-g$, cắt giá trị không tại điểm cao nhất. Các chấm là các thời điểm của @fig:ffa-throw.
:::

Để tìm độ cao của điểm cao nhất, dùng @eq:acc-v2, phương trình không chứa thời gian. Thay vào đó $v = 0$, $a = -g$ và độ dịch chuyển $\Delta y = h$ từ tay lên đến điểm cao nhất: $0 = v_0^2 - 2gh$. Vậy độ cao cực đại so với điểm ném là
$$ h = \frac{v_0^2}{2g} . $$ {#eq:ffa-max-height}
Độ cao tăng theo bình phương của tốc độ ném, @fig:ffa-max-height. Tốc độ gấp đôi cho độ cao gấp bốn: một cú ném với \qty{12}{m/s} lên cao gấp bốn lần một cú ném với \qty{6}{m/s}. Đồ thị là một parabol đi qua gốc tọa độ (math3:S15, Chương 9). Phương trình này đúng cho một cú ném thẳng đứng lên khi lực cản của không khí không đáng kể. Một cú ném xiên với cùng tốc độ lên đến độ cao nhỏ hơn, như Chương 5 sẽ cho thấy.

::: figure fig:ffa-max-height {fig=s14-04-max-height width=0.9}
Độ cao cực đại $h$ của một quả bóng ném thẳng đứng lên, theo tốc độ ném $v_0$, khi không có không khí. Hai điểm được đánh dấu cho thấy tốc độ ném gấp đôi, \qty{12}{m/s} thay vì \qty{6}{m/s}, cho độ cao gấp bốn.
:::

## Đi lên và đi xuống như nhau

Quả bóng ở trên không bao lâu? Thay $y = 0$ vào @eq:ffa-throw-y: $t\,(v_0 - \frac{1}{2} g t) = 0$. Một nghiệm là $t = 0$, lúc ném. Nghiệm kia là lúc quả bóng trở lại tay, nên thời gian bay là
$$ t = \frac{2 v_0}{g} . $$ {#eq:ffa-time-in-air}
Thời gian này gấp đôi thời gian lên đến điểm cao nhất, nên đường đi lên và đường đi xuống mất cùng một khoảng thời gian. Thay thời gian này vào @eq:ffa-throw-v: quả bóng trở lại với $v_y = v_0 - 2v_0 = -v_0$, cùng tốc độ như lúc ném, nhưng hướng xuống.

Điều này cũng đúng ở mọi độ cao. Parabol ở hình (a) của @fig:ffa-throw-graphs đối xứng qua thời điểm ở điểm cao nhất. Vì vậy quả bóng đi qua mỗi độ cao hai lần, vào các thời điểm cách đều trước và sau điểm cao nhất, và với cùng tốc độ cả hai lần. Chỉ dấu của $v_y$ thay đổi. @fig:ffa-throw cho thấy điều này: ở cùng một độ cao, các mũi tên ở hai bên dài bằng nhau. Đường đi xuống là một lần thả rơi từ trạng thái đứng yên ở điểm cao nhất, như ở @sec:ffa-g, còn đường đi lên là lần thả rơi đó chạy ngược lại.

::: example ex:ffa-throw-12 (Quả bóng ném lên với 12 m/s)
Bạn ném một quả bóng thẳng đứng lên với $v_0 = \qty{12}{m/s}$ và bắt nó ở cùng độ cao. Nó lên cao bao nhiêu so với tay bạn, và thời gian bay là bao lâu? Lực cản của không khí không đáng kể.

Đặt gốc tọa độ ở tay, với trục $y$ hướng lên, nên $a_y = -g$. @eq:ffa-max-height cho độ cao của điểm cao nhất so với tay:
$$ h = \frac{v_0^2}{2g} = \frac{(\qty{12}{m/s})^2}{2 \times \const{g}} = \qty{7.3}{m} . $$
@eq:ffa-time-in-air cho thời gian bay:
$$ t = \frac{2 v_0}{g} = \frac{2 \times \qty{12}{m/s}}{\const{g}} = \qty{2.4}{s} . $$

Kiểm tra: thời gian lên đến điểm cao nhất là $v_0/g = \qty{1.22}{s}$, bằng một nửa thời gian bay. @eq:ffa-throw-y tại thời điểm đó cho $y = \qty{12}{m/s} \times \qty{1.223}{s} - \frac{1}{2} \times \const{g} \times (\qty{1.223}{s})^2 = \qty{7.3}{m}$, cùng độ cao đó. Đỉnh của parabol trong @fig:ffa-throw-graphs nằm ở \qty{7.3}{m} và \qty{1.2}{s}.
:::

Ném với \qty{12}{m/s} là một cú ném mạnh, và quả bóng lên cao hơn một ngôi nhà hai tầng. Thời gian bay tăng tỉ lệ với tốc độ ném, nhưng độ cao tăng theo bình phương của nó. Vì vậy một người tung hứng muốn thời gian giữa lúc ném và lúc bắt gấp đôi thì phải ném nhanh gấp đôi. Khi đó các quả bóng lên cao gấp bốn lần.

::: check chk:ffa-throw-up
1. Một quả bóng được ném thẳng đứng lên. Với trục $y$ hướng lên, cho biết dấu của $v_y$ và $a_y$ khi đi lên, ở điểm cao nhất, và khi đi xuống.
2. Một quả bóng ném lên đạt độ cao \qty{5.0}{m}. Phải ném nó với tốc độ bao nhiêu để nó đạt độ cao \qty{20}{m}?
3. Một quả bóng được ném lên với \qty{8.0}{m/s} và được bắt ở cùng độ cao. Vận tốc của nó khi được bắt là bao nhiêu?
:::
