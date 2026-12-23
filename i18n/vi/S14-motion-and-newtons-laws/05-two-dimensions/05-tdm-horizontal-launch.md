---
title: Ném ngang
source: content/S14-motion-and-newtons-laws/05-two-dimensions/05-tdm-horizontal-launch.md
source_hash: "7ee8c9eb"
translator: agent
reviewed_by: ""
---

Quả bóng lăn khỏi mặt bàn sẽ chạm sàn ở đâu? Quả bóng rời mép bàn với vận tốc theo phương ngang thực hiện một cú ném ngang. Ở đây điểm ném ở độ cao $h$ trên một sàn phẳng, và bỏ qua không khí. Tốc độ ném là $v$, nên $v_x = v$. Các trục là các trục của @sec:tdm-independent: $x$ theo phương ngang, $y$ hướng lên, gốc tọa độ ở điểm ném.

## Tầm xa

Thời gian bay đến từ chuyển động theo phương thẳng đứng, tức lần rơi từ trạng thái đứng yên qua độ cao $h$, nên @eq:ffa-fall-time cho $t = \sqrt{2h/g}$. Tốc độ ném không làm thay đổi thời gian này, nhưng trong thời gian đó quả bóng đi được quãng đường $vt$ theo phương ngang. **Tầm xa** $R$ là khoảng cách theo phương ngang từ điểm ném tới điểm chạm sàn. Nó được đo từ điểm trên sàn nằm ngay dưới mép bàn.

::: derivation der:tdm-horizontal-range (Tầm xa của một cú ném ngang)
Một quả bóng rời điểm ném theo phương ngang với tốc độ $v$, ở độ cao $h > 0$ trên một sàn phẳng, và không khí không đáng kể. Theo @eq:tdm-x và @eq:ffa-drop-y,
$$ x = vt , \qquad y = -\frac{1}{2} g t^2 . $$
Quả bóng tới sàn khi $y = -h$, nên $h = \frac{1}{2} g t^2$ và $t = \sqrt{2h/g}$, với $g > 0$. Tại thời điểm này $x = R$:
$$ R = v \sqrt{\frac{2h}{g}} . $$ {#eq:tdm-range}
:::

Quy tắc này chỉ đúng với bốn điều kiện. Cú ném là ném ngang, bỏ qua không khí, sàn phẳng, và $h$ được đo từ điểm ném xuống tới sàn. Tầm xa tỉ lệ với $v$, nên tốc độ gấp đôi cho tầm xa gấp đôi. Nó tăng theo $\sqrt{h}$, nên độ cao gấp bốn cho tầm xa gấp đôi, @fig:tdm-range-height.

::: figure fig:tdm-range-height {fig=s14-05-range-height width=0.9}
Tầm xa $R = v\sqrt{2h/g}$ của một cú ném ngang theo độ cao $h$, với ba tốc độ ném, khi không có không khí và sàn phẳng. Dấu chấm là quả bóng của @ex:tdm-table-ball.
:::

::: example ex:tdm-table-ball (Quả bóng rời mặt bàn chạm sàn ở đâu)
Một quả bóng lăn khỏi một cái bàn cao \qty{0.80}{m} với tốc độ \qty{1.5}{m/s}, theo phương ngang, như ở @fig:tdm-opening. Nó chạm sàn ở đâu? Sàn phẳng, và không khí không đáng kể.

Thời gian bay là
$$ t = \sqrt{\frac{2h}{g}} = \sqrt{\frac{2 \times \qty{0.80}{m}}{\const{g}}} = \qty{0.404}{s} . $$
Trong thời gian này quả bóng đi được theo phương ngang
$$ R = vt = \qty{1.5}{m/s} \times \qty{0.4039}{s} = \qty{0.61}{m} . $$
Quả bóng chạm sàn cách điểm trên sàn nằm dưới mép bàn \qty{0.61}{m}.

Kiểm tra: trong @fig:tdm-two-balls quả bóng B đã đi được \qty{60}{cm} theo phương ngang sau \qty{0.40}{s}, và nó chạm sàn ngay sau đó.
:::

Quy tắc này cũng dùng được theo chiều ngược lại: một tầm xa đo được cho tốc độ ném, $v = R / \sqrt{2h/g}$.

::: example ex:tdm-launch-speed (Tốc độ ném từ vết chạm sàn)
Một viên bi rời cùng cái bàn đó, cao \qty{0.80}{m}, theo phương ngang, và vết chạm sàn của nó cách điểm nằm dưới mép bàn \qty{0.45}{m}. Viên bi rời mặt bàn nhanh đến đâu?

Thời gian bay giống như ở @ex:tdm-table-ball, \qty{0.4039}{s}, nên
$$ v = \frac{R}{t} = \frac{\qty{0.45}{m}}{\qty{0.4039}{s}} = \qty{1.1}{m/s} . $$
Kiểm tra: một tầm xa \qty{0.45}{m} bằng 0,74 của \qty{0.61}{m}, và $0{,}74 \times \qty{1.5}{m/s} = \qty{1.1}{m/s}$.
:::

## Quỹ đạo

Quỹ đạo có hình dạng gì? Để tìm nó, hãy khử thời gian khỏi hai phương trình. Từ $x = vt$, $t = x/v$. Thay điều này vào $y = -\frac{1}{2} g t^2$:
$$ y = -\frac{g}{2v^2}\, x^2 . $$ {#eq:tdm-path}
Số $g/(2v^2)$ như nhau ở mọi điểm, nên quỹ đạo là một parabol có đỉnh ở điểm ném. @fig:tdm-parabola vẽ nó với một dấu chấm mỗi \qty{0.05}{s}, như trong ảnh hoạt nghiệm. Galileo đã chứng minh điều này trong Ngày thứ Tư của cuốn *Hai khoa học mới* [@galilei1914, p. 245]. Một quả bóng nhanh hơn cho một parabol rộng hơn, vì $v^2$ lớn hơn.

::: figure fig:tdm-parabola {fig=s14-05-parabola width=0.9 interactive=tdm-launch}
Quỹ đạo của quả bóng ở @ex:tdm-table-ball, vẽ theo tỉ lệ, với một dấu chấm mỗi \qty{0.05}{s}. Các dấu chấm cách đều nhau theo phương ngang và cách nhau xa hơn theo phương thẳng đứng ở mỗi bước. Quả bóng rơi \qty{0.80}{m} và chạm sàn cách \qty{0.61}{m} theo phương ngang.
:::

## Vận tốc khi chạm sàn

Hai thành phần của vận tốc khi chạm sàn đến từ hai chuyển động. Theo phương ngang, $v_x = v$, còn theo phương thẳng đứng, @eq:ffa-drop-v cho $v_y = -gt$. @eq:tdm-pythagoras cộng chúng, @fig:tdm-landing-velocity.

::: example ex:tdm-landing-velocity (Vận tốc khi chạm sàn)
Tìm vận tốc của quả bóng ở @ex:tdm-table-ball khi nó tới sàn.

Theo phương ngang, $v_x = \qty{1.5}{m/s}$, còn theo phương thẳng đứng, $v_y = -gt = -\const{g} \times \qty{0.4039}{s} = \qty{-3.96}{m/s}$. Tốc độ là
$$ v = \sqrt{v_x^2 + v_y^2} = \sqrt{(\qty{1.5}{m/s})^2 + (\qty{3.962}{m/s})^2} = \qty{4.24}{m/s} . $$
Hướng là sang ngang 1,5 ứng với xuống 3,96, hay khoảng sang ngang 1 ứng với xuống 2,6: về phía trước và chúi mạnh xuống dưới.

Kiểm tra: @eq:ffa-fall-speed cho $|v_y| = \sqrt{2gh} = \sqrt{2 \times \const{g} \times \qty{0.80}{m}} = \qty{3.96}{m/s}$.
:::

::: figure fig:tdm-landing-velocity {fig=s14-05-landing-velocity width=0.9}
Vận tốc của quả bóng ở @ex:tdm-table-ball tại sàn, theo tỉ lệ. Thành phần theo phương ngang là \qty{1.5}{m/s}, thành phần theo phương thẳng đứng là \qty{3.96}{m/s} hướng xuống; tổng của chúng, \qty{4.24}{m/s}, hướng dọc theo quỹ đạo.
:::

## Một cú ném với các thành phần cho trước

Cùng phương pháp đó dùng được cho một quả bóng bắt đầu chuyển động với cả một thành phần theo phương thẳng đứng. Hãy xét mỗi thành phần trên trục riêng của nó.

::: example ex:tdm-parts (Một quả bóng ném lên và về phía trước)
Một quả bóng rời mặt đất phẳng với $v_x = \qty{4.0}{m/s}$ và $v_y = \qty{3.0}{m/s}$ hướng lên (số liệu giả định). Nó bay trong bao lâu, nó lên cao bao nhiêu, và nó chạm đất cách bao xa?

Tốc độ ném là $\sqrt{4{,}0^2 + 3{,}0^2} = \qty{5.0}{m/s}$, theo hướng lên 3 ứng với sang ngang 4. Theo phương thẳng đứng, quả bóng là một quả bóng ném thẳng đứng lên với tốc độ \qty{3.0}{m/s}, như ở @sec:ffa-throw-up. Nó tới điểm cao nhất sau $\qty{3.0}{m/s} / g = \qty{0.306}{s}$, ở độ cao
$$ \frac{v_y^2}{2g} = \frac{(\qty{3.0}{m/s})^2}{2 \times \const{g}} = \qty{0.46}{m} , $$
và nó trở lại mặt đất sau hai lần thời gian đó, \qty{0.612}{s}. Theo phương ngang, nó chạm đất ở $\qty{4.0}{m/s} \times \qty{0.6116}{s} = \qty{2.4}{m}$.
:::

@eq:tdm-range không áp dụng được ở đây, vì cú ném không phải là ném ngang.

## Tờ 116v của Galileo

Vào khoảng năm 1608, theo niên đại mà Drake đưa ra, Galileo cho một quả bóng lăn xuống một mặt phẳng nghiêng từ một độ cao xuất phát $h$ trên mặt bàn. Rồi quả bóng chạy khỏi mặt bàn theo phương ngang [@drake1973; @naylor1976]. Ông ghi lại khoảng cách $d$ từ chân bàn tới điểm chạm sàn. Đơn vị độ dài của ông là punto, một đơn vị nhỏ do chính ông đặt ra. Drake đọc độ cao của cái bàn là 828 punti. Trang này là tờ 116v trong các ghi chép của ông về chuyển động. @fig:tdm-folio vẽ lại năm quỹ đạo từ các con số của ông.

| $h$ (punti) | 300 | 600 | 800 | 828 | 1000 |
| --- | --- | --- | --- | --- | --- |
| $d$ trên tờ ghi chép (punti) | 800 | 1172 | 1328 | 1340 | 1500 |
| $d$ dự đoán (punti) | 800 | 1131 | 1306 | 1329 | 1461 |
| chênh lệch (phần trăm) | 0 | +3,6 | +1,7 | +0,8 | +2,7 |
| $d/\sqrt{h}$ ($\sqrt{\text{punti}}$) | 46,2 | 47,8 | 47,0 | 46,6 | 47,4 |

Hàng thứ ba là một phép kiểm tra của cuốn sách này, không phải của Galileo. Nếu máng giữ cùng một độ dốc, quả bóng có cùng một gia tốc không đổi $a$ xuống dọc theo máng mỗi lần, và nó bắt đầu từ trạng thái đứng yên. Theo @eq:acc-v2, $v^2 = 2as$, trong đó $s$ là độ dài dọc theo máng, và $s$ tỉ lệ với $h$, nên $v$ tăng theo $\sqrt{h}$. Cái bàn là như nhau mỗi lần, nên thời gian rơi là như nhau, và theo @eq:tdm-range $d$ cũng tăng theo $\sqrt{h}$. Từ cột thứ nhất, $d = 800\sqrt{h/300}$ punti.

::: example ex:tdm-folio (Cột thứ hai của Galileo)
Dự đoán $d$ với $h = 600$ punti từ cột thứ nhất, và so sánh.

Độ cao gấp đôi cho khoảng cách gấp $\sqrt{2}$ lần: $800 \times \sqrt{2} = 1131$ punti. Tờ ghi chép cho 1172 punti, nhiều hơn 41 punti hay 3,6 phần trăm.
:::

Cả năm giá trị của $d/\sqrt{h}$ đều nằm trong khoảng 2 phần trăm quanh 47,0. Vậy các khoảng cách tăng theo căn bậc hai của độ cao, với sai lệch khoảng 2 phần trăm. Cột thứ nhất có tỉ số nhỏ nhất, nên mọi dự đoán từ nó đều ra hơi ngắn.

::: figure fig:tdm-folio {fig=s14-05-folio width=1}
Tờ 116v của Galileo được vẽ lại theo tỉ lệ từ các con số của nó, theo cách đọc của Drake [@drake1973]. Quả bóng rời một cái bàn cao 828 punti và chạm sàn tại các dấu chấm. Các hình tam giác bên dưới sàn là các điểm chạm sàn mà $d = 800\sqrt{h/300}$ punti dự đoán từ cột thứ nhất.
:::

::: check chk:tdm-horizontal-launch
1. Một quả bóng rời một cái bàn theo phương ngang. Thời gian bay của nó thay đổi thế nào nếu tốc độ ném tăng gấp đôi? Tầm xa của nó thay đổi thế nào?
2. Hai quả bóng rời hai cái bàn cao \qty{0.45}{m} và \qty{1.80}{m} với cùng một tốc độ theo phương ngang. Hãy so sánh tầm xa của chúng.
3. Vì sao @eq:tdm-range không cho tầm xa của một quả bóng ném xiên lên từ mặt đất?
:::
