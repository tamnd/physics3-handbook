---
title: Ném xiên góc
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/05-fan-launch-angle.md
source_hash: "1c529f27"
translator: agent
reviewed_by: ""
---

Thủ môn đá quả bóng lên xa phía trên sân. Cú đá thấp sớm chạm đất, còn cú đá quá dốc lại rơi xuống gần khung thành. Ở đâu đó giữa hai cú đá này là cú đá xa nhất. Ở Tập S14, quả bóng được ném ngang (@sec:tdm-horizontal-launch). Ở đây quả bóng rời mặt đất nằm ngang theo một góc xiên. Ta tìm xem nó bay bao lâu, lên cao bao nhiêu và đi xa bao nhiêu. Như ở Tập S14, ta bỏ qua không khí cho tới phần cuối của mục.

## Hai thành phần của vận tốc ném

**Góc ném** $\theta$ là góc giữa vận tốc ném và mặt đất nằm ngang. Quả bóng lăn trên mặt đất có $\theta = 0$, còn quả bóng ném thẳng lên có $\theta = 90^\circ$. Vận tốc ném là một vectơ, nên nó được tách thành các thành phần giống như lực (@sec:fan-components). Với trục $x$ nằm ngang và trục $y$ hướng lên, @fig:fan-launch-parts,

$$ v_{0x} = v_0 \cos\theta , \qquad v_{0y} = v_0 \sin\theta . $$ {#eq:fan-launch-parts}

::: figure fig:fan-launch-parts {fig=s15-01-launch-parts width=0.9}
Quả bóng rời mặt đất nằm ngang với tốc độ $v_0$ và góc ném $\theta$. Các mũi tên nét đứt là hai thành phần của vận tốc ném, $v_{0x}$ theo phương ngang và $v_{0y}$ hướng lên. Quả bóng chỉ có một vận tốc: hai thành phần thay thế vận tốc đó trong phép tính, chứ không tồn tại thêm bên cạnh nó.
:::

Hai chuyển động độc lập với nhau (@sec:tdm-independent). Theo phương ngang, không có gì đẩy quả bóng, nên vận tốc theo phương ngang của nó giữ bằng $v_{0x}$ suốt chuyến bay. Theo phương thẳng đứng, quả bóng chuyển động như quả bóng được ném thẳng lên với $v_{0y}$ (@sec:ffa-throw-up). Ta đặt gốc tọa độ tại điểm ném. Khi đó @eq:tdm-x theo phương ngang và @eq:acc-x theo phương thẳng đứng, với $a = -g$, cho

$$ x = v_0 \cos\theta \, t , \qquad y = v_0 \sin\theta \, t - \frac{1}{2} g t^2 . $$ {#eq:fan-launch-xy}

## Thời gian bay và độ cao cực đại

Quả bóng ở trên không bao lâu? **Thời gian bay** là khoảng thời gian từ lúc ném tới lúc chạm đất. Trên mặt đất nằm ngang, quả bóng chạm đất khi $y$ lại bằng không. Khi đó $t\,(v_0 \sin\theta - \frac{1}{2} g t) = 0$, nên hoặc $t = 0$, tức là lúc ném, hoặc

$$ t = \frac{2 v_0 \sin\theta}{g} = \frac{2 v_{0y}}{g} . $$ {#eq:fan-flight-time}

Vận tốc theo phương thẳng đứng là $v_y = v_{0y} - g t$, nên nó bằng không ở nửa thời gian bay. Lúc đó quả bóng ở độ cao cực đại $H$. Với $v_y = 0$ và $a = -g$, @eq:acc-v2 cho $0 = v_{0y}^2 - 2 g H$, nên

$$ H = \frac{v_{0y}^2}{2g} = \frac{v_0^2 \sin^2\theta}{2g} . $$ {#eq:fan-height}

Ở đỉnh, vận tốc theo phương thẳng đứng bằng không, nhưng vận tốc theo phương ngang vẫn là $v_{0x}$. Vậy ở đó quả bóng có tốc độ nhỏ nhất, chứ tốc độ không bằng không. Cả hai kết quả chỉ dùng thành phần thẳng đứng của vận tốc ném. Chuyển động theo phương ngang không làm thay đổi thời gian bay hay độ cao mà quả bóng đạt tới.

## Tầm xa

Tầm xa là khoảng cách theo phương ngang từ điểm ném tới điểm chạm đất, như ở @sec:tdm-horizontal-launch. Trên mặt đất nằm ngang, quả bóng chạm đất ở cùng độ cao với điểm ném, và tầm xa suy ra từ thời gian bay.

::: derivation der:fan-range (Tầm xa của cú ném trên mặt đất nằm ngang)
Quả bóng rời một điểm trên mặt đất nằm ngang với tốc độ $v_0 > 0$ và góc ném $\theta$, với $0 < \theta < 90^\circ$. Bỏ qua không khí, và $g > 0$. Theo @eq:fan-launch-xy,
$$ x = v_0 \cos\theta \, t , \qquad y = v_0 \sin\theta \, t - \frac{1}{2} g t^2 . $$
Quả bóng chạm đất khi $y = 0$ với $t > 0$, tức là ở $t = 2 v_0 \sin\theta / g$, theo @eq:fan-flight-time. Ở thời điểm này $x = R$:
$$ R = v_0 \cos\theta \cdot \frac{2 v_0 \sin\theta}{g} = \frac{v_0^2 \cdot 2 \sin\theta \cos\theta}{g} . $$
Với mọi góc, $2 \sin\theta \cos\theta = \sin 2\theta$ (math3:S19, Chương 10). Vậy
$$ R = \frac{v_0^2 \sin 2\theta}{g} . $$ {#eq:fan-range}
:::

Quy tắc này chỉ đúng với bốn điều kiện. Mặt đất nằm ngang, và quả bóng chạm đất ở cùng độ cao với điểm ném. Không khí được bỏ qua, và $\theta$ nằm giữa 0 và \qty{90}{°}. Tầm xa tăng theo $v_0^2$, nên tốc độ ném gấp đôi cho tầm xa gấp bốn. Ở một tốc độ cho trước, tầm xa chỉ phụ thuộc vào góc qua $\sin 2\theta$.

::: example ex:fan-kick (Cú đá ở góc 30 độ)
Quả bóng được đá từ mặt đất nằm ngang với tốc độ \qty{20}{m/s}, hợp với mặt đất góc \qty{30}{°}, @fig:fan-ex-kick. (a) Tìm thời gian bay, độ cao cực đại và tầm xa của nó, khi bỏ qua không khí. (b) Tìm góc ném kia cho cùng tầm xa với cùng tốc độ.

Dữ kiện: $v_0 = \qty{20}{m/s}$; $\theta = \qty{30}{°}$; $g = \const{g}$.

Ước lượng: lấy $g$ khoảng \qty{10}{m/s^2}, thành phần thẳng đứng bằng một nửa \qty{20}{m/s}. Vậy quả bóng đi lên trong khoảng \qty{1}{s} và bay khoảng \qty{2}{s}. Trong thời gian đó nó đi theo phương ngang ít hơn $2 \times \qty{20}{m}$ một chút, khoảng \qty{35}{m}.

*Các thành phần:* theo @eq:fan-launch-parts,
$$ v_{0x} = v_0 \cos\theta = \qty{17.32}{m/s} , $$
$$ v_{0y} = v_0 \sin\theta = \qty{10.00}{m/s} . $$
*Thời gian bay:* theo @eq:fan-flight-time,
$$ t = \frac{2 v_{0y}}{g} = \qty{2.039}{s} \approx \qty{2.04}{s} . $$
*Độ cao cực đại:* theo @eq:fan-height, ở nửa thời gian này,
$$ H = \frac{v_{0y}^2}{2g} = \qty{5.097}{m} \approx \qty{5.10}{m} . $$
*Tầm xa:* theo @eq:fan-range,
$$ R = \frac{v_0^2 \sin 2\theta}{g} = \qty{35.31}{m} \approx \qty{35.3}{m} . $$
Quả bóng đi theo phương ngang với $v_{0x}$ suốt chuyến bay, nên cũng có $R = v_{0x} t = \qty{35.3}{m}$.

(b) Tầm xa chỉ phụ thuộc vào $\sin 2\theta = \sin 60^\circ$. Góc $180^\circ - 60^\circ = 120^\circ$ có cùng sin, nên $2\theta = 120^\circ$ cho cùng tầm xa, ứng với góc ném \qty{60}{°}. Ở \qty{60}{°}, quả bóng bay \qty{3.53}{s} và lên cao \qty{15.3}{m}, cao gấp ba, nhưng nó chạm đất ở cùng điểm.

Đơn vị: $(\mathrm{m/s})^2 / (\mathrm{m/s^2}) = \mathrm{m}$ với $H$ và $R$, còn $(\mathrm{m/s}) / (\mathrm{m/s^2}) = \mathrm{s}$ với $t$.

Kiểm tra: khi $\theta$ tiến tới 0, cả ba kết quả đều tiến tới 0, vì quả bóng lăn trên mặt đất thì không bay. Quả bóng đá thẳng lên sẽ lên cao $v_0^2/(2g) = \qty{20.4}{m}$. Ở \qty{30}{°}, độ cao bằng $\sin^2 30^\circ = 0{,}25$ giá trị này, tức là \qty{5.10}{m}.
:::

::: figure fig:fan-ex-kick {fig=s15-01-ex-kick width=1}
Cú đá ở @ex:fan-kick với \qty{20}{m/s} và \qty{30}{°}, bỏ qua không khí, vẽ đúng tỉ lệ. Các đường nét đứt đánh dấu độ cao cực đại $H$ ở nửa thời gian bay, và tầm xa $R$. Hãy nhìn mũi tên ở đỉnh: ở đó vận tốc nằm ngang, không bằng không.
:::

## Góc nào cho cú ném xa nhất?

Giữ tốc độ không đổi và chỉ thay đổi góc. @fig:fan-paths vẽ năm đường bay với tốc độ \qty{20}{m/s}. Đường bay thấp đi theo phương ngang nhanh nhưng sớm rơi xuống. Đường bay cao ở trên không lâu nhưng đi theo phương ngang chậm. Tầm xa lớn nhất ở giữa hai trường hợp này, tại \qty{45}{°}, nơi $\sin 2\theta = \sin 90^\circ = 1$. Ở đó $R = v_0^2/g$, bằng \qty{40.8}{m} với \qty{20}{m/s}.

::: figure fig:fan-paths {fig=s15-01-paths width=1 interactive=fan-launch}
Đường bay của quả bóng ném từ mặt đất nằm ngang với \qty{20}{m/s} ở năm góc ném, bỏ qua không khí. Hãy nhìn các cặp \qty{15}{°} và \qty{75}{°}, \qty{30}{°} và \qty{60}{°}: hai đường bay của mỗi cặp chạm đất ở cùng một điểm. Đường bay ở \qty{45}{°} đi xa nhất.
:::

Hai góc có tổng bằng \qty{90}{°} cho cùng tầm xa. Với các góc $\theta$ và $90^\circ - \theta$, các góc gấp đôi là $2\theta$ và $180^\circ - 2\theta$, và hai góc này có cùng sin (math3:S19, Chương 10). Vậy \qty{15}{°} và \qty{75}{°} đều chạm đất cách \qty{20.4}{m}, còn \qty{30}{°} và \qty{60}{°} đều chạm đất cách \qty{35.3}{m}. Đường bay dốc hơn của mỗi cặp ở trên không lâu hơn và lên cao hơn. Trong phiên bản chuyển động của @fig:fan-paths, một thanh trượt đặt góc ném, và thời gian bay, độ cao và tầm xa thay đổi theo.

## Bảng tầm xa của Galileo

Quy tắc của góc \qty{45}{°} từ đâu mà có? Galileo đã chứng minh nó năm 1638, từ hình học của parabol. Trong Ngày thứ Tư của *Hai khoa học mới*, ông chỉ ra rằng một tốc độ ném cho tầm xa lớn nhất ở \qty{45}{°} [@galilei1914, p. 275]. Ở trang sau, Sagredo nói rằng các pháo thủ đã biết điều này từ thực tế. Salviati nói thêm rằng các góc lớn hơn và nhỏ hơn \qty{45}{°} một lượng bằng nhau cho tầm xa bằng nhau [@galilei1914, p. 276].

Sau đó Galileo tính tầm xa cho từng độ nguyên, nhờ một bảng tang, và in kết quả thành bảng [@galilei1914, pp. 282-285]. Ông đặt tầm xa lớn nhất, ở \qty{45}{°}, bằng 10000. Mỗi hàng cho hai góc có tổng bằng \qty{90}{°}, như \qty{50}{°} và \qty{40}{°}, với một số chung cho cả hai. Mỗi số ứng với nửa đường bay, từ lúc ném tới đỉnh, nên cả tầm xa gấp đôi số đó. Các số tỉ lệ thuận với tầm xa, nên theo cách viết của ta, mỗi số phải bằng $10000 \sin 2\theta$.

::: figure fig:fan-galileo {fig=s15-01-galileo width=1}
(a) Các số trong bảng năm 1638 của Galileo theo góc ném (các chấm), cùng đường cong $10000 \sin 2\theta$. (b) Mỗi số trong bảng trừ đi $10000 \sin 2\theta$, làm tròn tới số nguyên. Hãy nhìn thang đo của (b): không hiệu nào lớn hơn 3 phần 10000.
:::

@fig:fan-galileo so sánh hai thứ này. Trong 45 số, 28 số khớp đúng với $10000 \sin 2\theta$ làm tròn tới số nguyên, và không số nào lệch quá 3. Hiệu lớn nhất tính theo tỉ lệ là 0,12 %, ở \qty{3}{°} và \qty{87}{°}. Bộ dữ liệu `galileo-1638-range-table` chứa bảng này, kèm số trang trong sách. Galileo không đo các số này. Ông tính chúng từ lí thuyết của mình, nên bảng cho thấy hình học của ông và lượng giác của ta cho cùng một quy tắc. Đó không phải là phép thử với các phát bắn thật, nơi không khí có ảnh hưởng.

## Những cú ném thật

Vì sao vận động viên ném ở góc nhỏ hơn \qty{45}{°}? Quy tắc trên bỏ qua hai điều, và cả hai đều có lợi cho góc thấp hơn. Điều thứ nhất là không khí (@sec:drg-air-pushes). Lực cản lấy đi tốc độ theo phương ngang suốt chuyến bay, nên chuyến bay dài và cao mất nhiều nhất. Đường bay thấp hơn ở trên không ít thời gian hơn và giữ được nhiều tốc độ theo phương ngang hơn.

::: figure fig:fan-drag {fig=s15-01-drag width=0.9}
Hình phác họa, không phải số đo. Đường bay có lực cản (nét liền) nằm bên cạnh đường bay của cùng cú ném khi không có không khí (nét đứt). Hãy nhìn đường bay có lực cản: nó thấp hơn, ngắn hơn, và rơi xuống dốc hơn lúc đi lên.
:::

@fig:fan-drag phác họa tác dụng của lực cản lên đường bay. Tập M1 Cơ học, Chương 2, giải chuyển động có lực cản theo từng bước. Kết quả là góc tốt nhất giảm khi lực cản tăng. Với quả bóng golf ném với \qty{20}{m/s}, góc tốt nhất khoảng \qty{43}{°}, còn với quả bóng bàn thì khoảng \qty{35}{°}.

Điều thứ hai là độ cao của điểm ném. Quả tạ rời tay ở độ cao khoảng \qty{2}{m} so với mặt đất, nên nó rơi xuống nhiều hơn quãng nó đã đi lên. Nó ở trên không lâu hơn, nên đường bay thoải hơn có lợi. Tốc độ theo phương ngang lớn hơn được dùng trong thời gian thêm này. Bảng dưới đây cho tầm xa của quả tạ ném với \qty{14}{m/s} từ độ cao \qty{2.0}{m} so với mặt đất nằm ngang. Không khí được bỏ qua. Mỗi tầm xa có được khi giải $y = -\qty{2.0}{m}$ trong @eq:fan-launch-xy để tìm $t$.

| góc ném | \qty{35}{°} | \qty{40}{°} | \qty{42}{°} | \qty{45}{°} | \qty{50}{°} |
| --- | --- | --- | --- | --- | --- |
| tầm xa (m) | 21,3 | 21,8 | 21,9 | 21,8 | 21,2 |

Góc tốt nhất ở gần \qty{42}{°}, nhỏ hơn \qty{45}{°}, nhưng tầm xa thay đổi ít ở gần góc tốt nhất. Quả tạ đẩy cao hơn hay thấp hơn vài độ chỉ mất vài xentimét. Đỉnh bằng của đường cong ở @fig:fan-galileo cho thấy cùng điều đó với cú ném từ mặt đất.

::: check chk:fan-launch-angle
1. Quả bóng được ném với \qty{10}{m/s}, hợp với mặt đất nằm ngang góc \qty{30}{°}. Tìm $v_{0x}$ và $v_{0y}$.
2. Tìm thời gian bay và tầm xa của quả bóng ở câu 1, bỏ qua không khí.
3. Quả bóng được ném ở góc \qty{20}{°}. Góc ném nào khác cho cùng tầm xa với cùng tốc độ?
4. Vận tốc của quả bóng ở đỉnh đường bay bằng bao nhiêu, nếu nó được ném với $v_0$ và $\theta$?
5. Nêu hai lí do vì sao cú ném thật thường đi xa nhất ở góc nhỏ hơn \qty{45}{°}.
:::
