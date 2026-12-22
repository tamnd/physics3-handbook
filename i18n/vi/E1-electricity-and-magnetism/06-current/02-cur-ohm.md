---
title: Định luật Ohm và điện trở suất
source: content/E1-electricity-and-magnetism/06-current/02-cur-ohm.md
source_hash: "6162e325"
translator: agent
reviewed_by: ""
---

Một bộ pin giữ một hiệu điện thế $V$ giữa hai đầu một dây dẫn, và một dòng điện $I$ chạy qua dây. Nếu tăng $V$ lên gấp đôi thì $I$ thay đổi thế nào? Câu trả lời phụ thuộc vào vật liệu, nhưng với một kim loại ở nhiệt độ không đổi thì nó đơn giản: dòng điện cũng tăng gấp đôi. Trong mục này ta tìm ra định luật đó, gán cho mỗi vật liệu một con số, giải thích định luật bằng một mô hình của các electron trong kim loại, và xem nó không còn đúng ở đâu.

## Các phép đo của Ohm

Năm 1826, Georg Simon Ohm, một giáo viên toán và vật lí ở Cologne, thực hiện những phép đo cẩn thận đầu tiên về dòng điện theo chiều dài của dây dẫn [@ohm1826]. Các bộ pin thời đó, những chồng đĩa kẽm và đồng ngâm trong axit, không cho một dòng điện ổn định. Vì vậy ông dùng một cặp nhiệt điện, một thanh bitmut nối với đồng, một mối hàn nhúng trong nước sôi và mối hàn kia trong nước đá. Một cặp nhiệt điện cho một điện áp nhỏ, và điện áp này giữ ổn định chừng nào hai nhiệt độ còn giữ nguyên.

::: experiment xp:cur-ohm (Các dây dẫn của Ohm)
Ohm lần lượt mắc tám dây đồng có chiều dài $x$ khác nhau vào giữa hai đầu cặp nhiệt điện của mình [@ohm1826]. Phía trên mỗi dây, ông treo một kim nam châm vào một sợi dây xoắn mảnh. Dòng điện trong dây làm kim quay đi, và Ohm vặn đầu sợi dây xoắn ngược lại cho đến khi kim trở về vị trí ban đầu. Góc $X$ của đầu dây xoắn đo lực của dòng điện tác dụng lên kim, và lực này tỉ lệ với dòng điện (Chương 7 và Chương 8 cho biết vì sao). Cả tám số đọc đều khớp với một công thức,
$$ X = \frac{a}{b + x} , $$
với hai hằng số $a$ và $b$. Khi ông thay đổi nhiệt độ của các mối hàn, $a$ thay đổi nhưng $b$ giữ nguyên. Năm sau, ông trình bày lí thuyết trong một cuốn sách [@ohm1827].
:::

Theo cách nói ngày nay, $a$ tỉ lệ với điện áp của cặp nhiệt điện, $x$ tỉ lệ với điện trở của dây cần đo, và $b$ tỉ lệ với điện trở của cặp nhiệt điện và phần còn lại của mạch. Dòng điện bằng điện áp chia cho điện trở toàn phần. Dây dài hơn cho dòng điện nhỏ hơn, và điện áp lớn hơn cho dòng điện lớn hơn theo cùng tỉ lệ.

## Điện trở và định luật Ohm

::: definition def:cur-resistance (Điện trở)
Một hiệu điện thế $V$ giữa hai đầu một vật đẩy dòng điện $I$ chạy qua vật. **Điện trở** của vật là
$$ R = \frac{V}{I} . $$ {#eq:cur-resistance}
Đơn vị của nó là ôm, $\qty{1}{Ω} = \qty{1}{V/A}$.
:::

Định nghĩa này đúng cho mọi vật, nhưng nó chỉ hữu ích khi $R$ không thay đổi theo $V$. Với nhiều vật liệu, điều đó đúng.

::: law law:cur-ohm (Định luật Ohm) {evidence=xp:cur-ohm lean="none: an empirical law of materials; the evidence is the measurements of this section, and it fails for many parts"}
Với một kim loại ở nhiệt độ không đổi, dòng điện tỉ lệ với hiệu điện thế. Điện trở $R$ không phụ thuộc vào $V$ hay $I$, và
$$ V = IR . $$ {#eq:cur-ohm}
:::

**Định luật Ohm** không phải là một định luật của tự nhiên theo nghĩa như định luật bảo toàn điện tích. Nó là một tính chất của một số vật liệu, trong một số điều kiện. Một linh kiện tuân theo định luật này được gọi là linh kiện ohmic, và đồ thị của $I$ theo $V$ của nó là một đường thẳng đi qua gốc toạ độ. @fig:cur-iv-curves cho thấy một đường như vậy, cùng hai linh kiện không tuân theo định luật. Dây tóc của bóng đèn nóng lên khi dòng điện tăng, và vonfram nóng có điện trở lớn hơn vonfram nguội. Một điôt phát quang (LED) được làm từ hai lớp chất bán dẫn; nó gần như không cho dòng điện đi qua khi điện áp còn dưới một ngưỡng, và hoàn toàn không cho dòng điện đi theo chiều ngược lại. Với cả hai linh kiện này, $V/I$ vẫn cho một điện trở tại mỗi điểm, nhưng điện trở đó không phải là hằng số.

::: figure fig:cur-iv-curves {fig=e1-06-iv-curves width=1}
Dòng điện theo điện áp của ba linh kiện. (a) Một điện trở $\qty{20}{Ω}$: một đường thẳng đi qua gốc toạ độ. (b) Một bóng đèn ghi $\qty{6}{V}$, $\qty{0.3}{A}$, theo một mô hình dây tóc vonfram của nó: dây tóc nguội có điện trở gần $\qty{1.3}{Ω}$, còn dây tóc nóng có điện trở $\qty{20}{Ω}$, nên đường cong lúc đầu dốc rồi uốn cong xuống. Đường nét đứt là điện trở của (a). (c) Một LED đỏ, theo một mô hình đơn giản của điôt: gần như không có dòng điện dưới $\qty{1.6}{V}$, sau đó dòng điện tăng nhanh.
:::

## Điện trở suất

Hai dây đồng cùng chiều dài có thể có điện trở chênh nhau rất nhiều lần, nếu một dây to và dây kia mảnh. Để có một con số cho chính đồng, ta xét điện trường và mật độ dòng điện tại một điểm.

::: definition def:cur-resistivity (Độ dẫn điện và điện trở suất)
Trong một vật liệu ohmic, mật độ dòng điện tại mỗi điểm tỉ lệ với điện trường tại điểm đó:
$$ \mathbf{J} = \sigma\mathbf{E} . $$ {#eq:cur-ohm-local}
Hằng số $\sigma$ là **độ dẫn điện** của vật liệu, tính bằng simen trên mét, $\qty{1}{S/m} = \qty{1}{A/(V m)}$. Nghịch đảo của nó, $\rho = 1/\sigma$, là **điện trở suất**, tính bằng ôm mét, $\mathrm{Ω\,m}$.
:::

Đây là định luật Ohm tại một điểm. Nó đúng trong một vật liệu có độ dẫn điện như nhau theo mọi hướng, như kim loại hay nước muối. Điện trở suất phụ thuộc vào vật liệu và nhiệt độ của nó, nhưng không phụ thuộc vào hình dạng. Trong chương này, $\rho$ là điện trở suất, không phải mật độ điện tích.

::: derivation der:cur-wire-resistance (Điện trở của một dây dẫn đồng chất)
Một dây dẫn có chiều dài $L$ và tiết diện $A$ có hiệu điện thế $V$ giữa hai đầu, như trên @fig:cur-wire-resistance(a). Khi dòng điện không đổi, điện trường đều dọc theo dây và có độ lớn $E = V/L$. Mật độ dòng điện như nhau trên toàn tiết diện, $J = I/A$. Theo @eq:cur-ohm-local,
$$ \frac{I}{A} = \frac{1}{\rho}\,\frac{V}{L} , \qquad\text{nên}\qquad R = \frac{V}{I} = \frac{\rho L}{A} . $$ {#eq:cur-wire-resistance}
:::

::: figure fig:cur-wire-resistance {fig=e1-06-wire-resistance width=1}
(a) Một dây dẫn có chiều dài $L$ và tiết diện $A$, điện thế ở một đầu là $V$ và ở đầu kia là $0$. Bên trong dây, điện trường $\mathbf{E}$ là đều. (b) Hai dây như vậy nối tiếp nhau cần $2V$ để có cùng dòng điện: điện trở tăng gấp đôi. (c) Hai dây đặt cạnh nhau tải $2I$ với cùng $V$: điện trở giảm một nửa.
:::

@fig:cur-wire-resistance(b) và (c) cho thấy kết quả mà không cần đại số. Một dây dài gấp đôi là hai dây nối tiếp nhau, và mỗi dây cần điện áp $V$ để có dòng điện $I$. Một dây có tiết diện gấp đôi là hai dây đặt cạnh nhau, và mỗi dây tải dòng điện $I$. Vậy $R$ tăng tỉ lệ với $L$ và giảm tỉ lệ nghịch với $A$.

Bảng sau cho điện trở suất của ba kim loại ở gần nhiệt độ phòng, lấy từ các bảng tham chiếu của bộ số liệu `resistivity-nist` [@matula1979; @desai1984a; @desai1984b].

| Kim loại | $\rho$ ở $\qty{293}{K}$ ($10^{-8}\ \mathrm{Ω\,m}$) | Độ bất định |
| --- | --- | --- |
| đồng | 1,678 | 0,5 % |
| nhôm | 2,65 | 1 % |
| vonfram | 5,28 | 3 % |

Trong ba kim loại, đồng dẫn điện tốt nhất, và phần lớn dây điện làm bằng đồng. Điện trở suất của nhôm lớn hơn 60 %, nhưng nhôm nhẹ hơn nhiều, nên các đường dây dài của lưới điện dùng nhôm.

::: example ex:cur-copper-heat (Một dây đồng, khi nguội và khi ấm)
Một dây đồng dài $\qty{10}{m}$ và có tiết diện $A = \qty{1.0}{mm^2}$. (a) Tìm điện trở của nó ở $\qty{20}{°C}$. (b) Tìm điện trường trong dây khi nó tải dòng điện $\qty{1.0}{A}$. (c) Trong một động cơ nóng, dây đạt tới $\qty{80}{°C}$. Dùng hệ số nhiệt điện trở $\alpha = \qty{4.0e-3}{1/K}$ của @eq:cur-alpha để tìm điện trở của dây khi đó.

(a) Theo @eq:cur-wire-resistance,
$$ R = \frac{\rho L}{A} = \frac{\qty{1.68e-8}{Ω m} \times \qty{10}{m}}{\qty{1.0e-6}{m^2}} = \qty{0.168}{Ω} . $$
(b) Điện trường là $E = V/L = IR/L = \qty{1.0}{A} \times \qty{0.168}{Ω}/\qty{10}{m} = \qty{0.017}{V/m}$, một điện trường nhỏ. Hãy so sánh với điện trường $\qty{3e6}{V/m}$ gây ra tia lửa điện trong không khí.

(c) Nhiệt độ tăng thêm $\qty{60}{K}$, nên điện trở suất tăng theo thừa số $1 + \alpha\,\Delta T = 1 + \qty{4.0e-3}{1/K} \times \qty{60}{K} = 1{,}24$, và $R = 1{,}24 \times \qty{0.168}{Ω} = \qty{0.208}{Ω}$. Bảng của Matula cho $\qty{2.08e-8}{Ω m}$ ở $\qty{80}{°C}$, và giá trị này dẫn tới cùng điện trở đó [@matula1979]. Một động cơ ấm lấy dòng điện nhỏ hơn một động cơ nguội, và nhiệt kế điện trở dùng chính sự thay đổi này để đo nhiệt độ.
:::

## Các electron va chạm: mô hình Drude

Vì sao dòng điện lại tỉ lệ với điện trường? Một electron tự do trong điện trường chịu một lực không đổi, nên lẽ ra nó phải nhanh lên mãi, và dòng điện phải tăng theo thời gian. Năm 1900, Paul Drude đưa ra một mô hình đơn giản gỡ bỏ được khó khăn này [@drude1900].

::: model mod:cur-drude (Mô hình Drude của kim loại)
Các electron tự do của kim loại chuyển động như các hạt của một chất khí, giữa các ion cố định. Giữa hai lần va chạm, electron chuyển động tự do, chỉ chịu lực của điện trường đặt vào, $-e\mathbf{E}$. Thỉnh thoảng nó va chạm, và sau mỗi lần va chạm nó bay đi theo một hướng ngẫu nhiên, không còn nhớ vận tốc trước đó. Thời gian trung bình giữa hai lần va chạm là $\tau$, và nó không phụ thuộc vào điện trường.
:::

@fig:cur-drude cho thấy ý tưởng này. Khi không có điện trường, đường đi của một electron ngoằn ngoèo, và tính trung bình thì nó không đi đến đâu cả. Khi có điện trường, mỗi chặng bay tự do bị uốn một chút về phía ngược với điện trường, và đường đi trôi dần. @fig:cur-drude-velocity theo dõi vận tốc của một electron dọc theo điện trường. Giữa hai lần va chạm, vận tốc thay đổi với tốc độ $-eE/m$. Ở mỗi lần va chạm, nó nhảy tới một giá trị ngẫu nhiên mới.

::: figure fig:cur-drude {fig=e1-06-drude width=1 interactive=drift}
Mô hình Drude. (a) Khi không có điện trường, một electron bay thẳng giữa các lần va chạm với ion và rời mỗi lần va chạm theo một hướng ngẫu nhiên. Đường đi của nó ngoằn ngoèo và tính trung bình thì không đi đến đâu. (b) Với điện trường $\mathbf{E}$ hướng sang phải, cũng những chặng bay ngẫu nhiên ấy mỗi chặng lệch một chút sang trái, và đường đi trôi sang trái, ngược chiều điện trường. Độ trôi được vẽ lớn hơn thực tế rất nhiều: trong một dây dẫn thật, nó vào khoảng $10^{-10}$ lần tốc độ ngẫu nhiên (@fig:cur-speeds).
:::

::: figure fig:cur-drude-velocity {fig=e1-06-drude-velocity width=1}
Vận tốc $v_x$ của một electron dọc theo điện trường trong mô hình Drude, theo thời gian. Giữa hai lần va chạm, nó giảm theo những đoạn thẳng có hệ số góc $-eE/m$. Ở mỗi lần va chạm, nó nhảy tới một giá trị ngẫu nhiên mới, có trung bình bằng không. Thời gian giữa các lần va chạm là ngẫu nhiên, với trung bình $\tau$. Trung bình của $v_x$ trong một thời gian dài là vận tốc trôi $-eE\tau/m$ (nét đứt).
:::

::: derivation der:cur-drude (Độ dẫn điện trong mô hình Drude)
Xét một electron tại một thời điểm, và gọi $t_0$ là thời gian kể từ lần va chạm gần nhất của nó. Vận tốc của nó bằng vận tốc ngay sau lần va chạm đó cộng với độ thay đổi mà điện trường gây ra từ đó đến nay:
$$ \mathbf{v} = \mathbf{v}_0 - \frac{e\mathbf{E}}{m}t_0 . $$
Bây giờ lấy trung bình trên tất cả các electron. Hướng của $\mathbf{v}_0$ là ngẫu nhiên, nên trung bình của $\mathbf{v}_0$ bằng không. Trung bình của $t_0$ là $\tau$: với các va chạm xảy ra ngẫu nhiên, thời gian trung bình tính ngược về lần va chạm gần nhất bằng thời gian trung bình giữa hai lần va chạm. Vậy vận tốc trung bình, tức vận tốc trôi, là
$$ \mathbf{v}_\mathrm{d} = -\frac{e\tau}{m}\mathbf{E} . $$ {#eq:cur-drude-drift}
Theo @eq:cur-drift với $q = -e$, mật độ dòng điện là $\mathbf{J} = -ne\mathbf{v}_\mathrm{d} = (ne^2\tau/m)\,\mathbf{E}$. Đây chính là @eq:cur-ohm-local với
$$ \sigma = \frac{ne^2\tau}{m} . $$ {#eq:cur-drude-sigma}
:::

Vận tốc trôi tỉ lệ với điện trường, nên mô hình cho ta định luật Ohm. Có được điều đó là nhờ các va chạm chặn đà tăng của vận tốc: sau mỗi lần va chạm, electron bắt đầu lại từ đầu và không còn nhớ gì. Một giọt mưa đang rơi có tốc độ giới hạn cũng vì một lí do tương tự, như M1, Chương 4, đã chỉ ra. Định luật đúng chừng nào $\tau$ không thay đổi theo điện trường. Trong kim loại, chuyển động trôi chậm hơn chuyển động ngẫu nhiên hơn một tỉ lần (@fig:cur-speeds), nên điện trường không làm thay đổi chuyển động ngẫu nhiên hay thời gian giữa các lần va chạm, và $\tau$ giữ nguyên.

::: estimate est:cur-drude-time (Thời gian giữa hai lần va chạm trong đồng)
@eq:cur-drude-sigma cho $\tau = m/(ne^2\rho)$. Với đồng ở nhiệt độ phòng, lấy $n = \qty{8.47e28}{m^-3}$ từ @ex:cur-drift-copper,
$$ \tau = \frac{\const[4]{m_e}}{\qty{8.47e28}{m^-3} \times (\const[4]{e})^2 \times \qty{1.68e-8}{Ω m}} = \qty{2.5e-14}{s} . $$
Một electron va chạm khoảng $4 \times 10^{13}$ lần mỗi giây. Trong thời gian $\tau$, tốc độ ngẫu nhiên cổ điển $\qty{1.2e5}{m/s}$ đưa nó đi được quãng đường $\ell = v\tau = \qty{3.0}{nm}$, tức quãng đường tự do trung bình. Các nguyên tử đồng cách nhau khoảng $\qty{0.23}{nm}$, nên giữa hai lần va chạm electron đi qua khoảng 13 nguyên tử.
:::

Mô hình cho đúng cỡ của $\tau$, và với Drude, một quãng đường tự do trung bình dài vài nguyên tử trông có vẻ hợp lí. Nhưng mô hình sai ở hai điểm.

Thứ nhất là nhiệt độ. Trong một chất khí cổ điển, tốc độ ngẫu nhiên tăng theo $\sqrt{T}$. Nếu các electron va vào các ion thì quãng đường tự do trung bình không phụ thuộc vào $T$, nên $\tau = \ell/v$ giảm theo $1/\sqrt{T}$, và điện trở suất phải tăng theo $\sqrt{T}$. Số liệu trên @fig:cur-resistivity-copper cho thấy trên khoảng $\qty{150}{K}$, điện trở suất của đồng tăng gần như tỉ lệ với $T$, chứ không phải với $\sqrt{T}$.

Thứ hai là quãng đường tự do trung bình. Vật lí lượng tử cho các electron tốc độ Fermi, khoảng $\qty{1.6e6}{m/s}$, và tốc độ này không phụ thuộc vào nhiệt độ. Với tốc độ đó, $\ell = \qty{1.6e6}{m/s} \times \qty{2.5e-14}{s} = \qty{40}{nm}$, khoảng 170 nguyên tử. Các electron không va vào mọi ion. Vật lí lượng tử chỉ ra rằng một sóng electron đi qua một mạng ion hoàn hảo và đứng yên mà không có va chạm nào. Nó chỉ bị tán xạ bởi dao động của các ion, mà số dao động tăng theo $T$, và bởi các khuyết tật và nguyên tử lạ. Điều này giải thích đường thẳng trên @fig:cur-resistivity-copper. Các tập về vật lí lượng tử sẽ trình bày vấn đề này. Mô hình Drude vẫn hữu ích: nó cho đúng dạng của định luật Ohm, và @eq:cur-drude-sigma với một giá trị $\tau$ đo được là điểm xuất phát của lí thuyết kim loại [@ashcroft1976].

## Điện trở suất và nhiệt độ

@fig:cur-resistivity-copper cho điện trở suất của đồng từ $\qty{1}{K}$ đến nhiệt độ nóng chảy, theo bảng tham chiếu của Matula [@matula1979]. Gần nhiệt độ phòng, đường cong gần với một đường thẳng. Trong một khoảng vài chục kelvin, ta viết
$$ \rho(T) = \rho_0\,[1 + \alpha\,(T - T_0)] , $$ {#eq:cur-alpha}
trong đó $\rho_0$ là điện trở suất ở một nhiệt độ tham chiếu $T_0$, thường là $\qty{293}{K}$ ($\qty{20}{°C}$), và $\alpha$ là hệ số nhiệt của điện trở suất. Làm khớp có trọng số một đường thẳng với năm giá trị của bảng từ $\qty{250}{K}$ đến $\qty{350}{K}$, ta được $\alpha = \qty{4.0e-3}{1/K}$ cho đồng. Điện trở suất của đồng tăng 0,4 % cho mỗi kelvin.

::: figure fig:cur-resistivity-copper {fig=e1-06-resistivity-copper width=1}
Điện trở suất của đồng theo nhiệt độ, theo các giá trị tham chiếu của Matula [@matula1979], cùng độ bất định của chúng. (a) Thang tuyến tính, từ $\qty{0}{K}$ đến nhiệt độ nóng chảy. Trên khoảng $\qty{150}{K}$, đường cong gần với một đường thẳng. Đường nét đứt là đường làm khớp gần nhiệt độ phòng cho giá trị $\alpha$. (b) Thang logarit, từ $\qty{1}{K}$. Dưới khoảng $\qty{10}{K}$, điện trở suất thôi giảm, dừng ở giá trị dư $\qty{2.0e-11}{Ω m}$ của mẫu này. Ở giữa, nó giảm rất dốc.
:::

Thang logarit của @fig:cur-resistivity-copper(b) cho thấy điều gì xảy ra khi đồng bị làm lạnh. Dao động của các ion tắt dần, và điện trở suất giảm nhanh, gần như theo $T^5$ trong khoảng từ $\qty{20}{K}$ đến $\qty{40}{K}$. Dưới $\qty{10}{K}$ chỉ còn lại các khuyết tật và nguyên tử lạ, và điện trở suất dừng ở một giá trị dư. Tỉ số giữa điện trở suất ở nhiệt độ phòng và giá trị dư đo độ tinh khiết của một mẫu. Với đồng trong bảng, tỉ số này vào khoảng 840.

## Điện trở bằng không

Điện trở suất của một kim loại tinh khiết có giảm về không ở độ không tuyệt đối hay không? Năm 1911, Heike Kamerlingh Onnes ở Leiden đặt ra câu hỏi này. Ba năm trước đó, lần đầu tiên ông đã hoá lỏng được heli, nên ông có thể làm lạnh kim loại xuống $\qty{4}{K}$ và thấp hơn. Ông chọn thuỷ ngân, vì có thể làm cho nó có độ tinh khiết cao. Ông thấy một điều mới: ở khoảng $\qty{4.2}{K}$, điện trở của thuỷ ngân không dừng lại ở một giá trị nào, mà giảm đột ngột hơn mười nghìn lần, xuống một giá trị mà các dụng cụ của ông không đo được [@kamerlinghonnes1911; @kamerlinghonnes1912]. @fig:cur-onnes cho thấy số liệu của ông.

::: figure fig:cur-onnes {fig=e1-06-onnes width=1}
Điện trở của thuỷ ngân gần $\qty{4.2}{K}$. (a) Sáu điểm trên hình của Thông báo 124c [@kamerlinghonnes1912]: khoảng $\qty{0.12}{Ω}$ trên $\qty{4.22}{K}$, và nhỏ hơn $\qty{1e-5}{Ω}$ (vẽ ở giá trị không) dưới $\qty{4.21}{K}$. Đường nét đứt chỉ nối hai nhóm điểm. (b) Các giá trị trong bài của Thông báo 122b [@kamerlinghonnes1911] cho một sợi thuỷ ngân khác, tính theo phần của điện trở của nó ở $\qty{0}{°C}$, trên thang logarit. Ở $\qty{3}{K}$ và $\qty{1.5}{K}$, bài chỉ cho một giới hạn trên.
:::

Đây là **hiện tượng siêu dẫn**. Một chất siêu dẫn tải dòng điện mà hoàn toàn không có điện trở: một dòng điện trong một vòng kín bằng dây siêu dẫn chạy suốt nhiều năm mà không cần pin. Nhiều kim loại và hợp chất trở thành siêu dẫn ở nhiệt độ thấp. Nam châm của các máy chụp cộng hưởng từ (MRI) trong bệnh viện và của các máy gia tốc hạt dùng dây làm từ hợp kim siêu dẫn được làm lạnh bằng heli lỏng. Mô hình Drude không giải thích được điều này. Lời giải thích chỉ đến vào năm 1957, từ vật lí lượng tử.

::: lab lab:cur-resistivity-data (Điện trở suất của ba kim loại) {kind=data data=resistivity-nist}
*Mục tiêu.* Tìm hệ số nhiệt $\alpha$ của đồng, nhôm và vonfram từ số liệu tham chiếu, và kiểm tra xem @eq:cur-alpha còn đúng đến đâu khi đi xa nhiệt độ phòng.

*Bối cảnh.* Trong những năm 1970 và 1980, Trung tâm Phân tích và Tổng hợp Thông tin và Dữ liệu Số (CINDAS) ở Đại học Purdue đã thu thập mọi phép đo điện trở suất của các kim loại đã được công bố, và đưa ra các giá trị khuyến nghị cùng độ bất định. Các bảng này được in trong *Journal of Physical and Chemical Reference Data* của Viện Tiêu chuẩn và Công nghệ Quốc gia Hoa Kỳ (NIST) và Viện Vật lí Hoa Kỳ.

*Số liệu.* Bộ số liệu `resistivity-nist` (trong `data/E1/resistivity-nist/`) có ba bảng: đồng từ $\qty{1}{K}$ đến $\qty{1357.6}{K}$ (39 hàng) [@matula1979], vonfram từ $\qty{100}{K}$ đến $\qty{3600}{K}$ (26 hàng) [@desai1984a], và nhôm từ $\qty{100}{K}$ đến $\qty{900}{K}$ (13 hàng) [@desai1984b]. Mỗi hàng cho nhiệt độ, điện trở suất tính bằng $10^{-8}\ \mathrm{Ω\,m}$ và độ bất định của nó tính bằng phần trăm. Bảng của đồng là cho đồng có độ tinh khiết cao. Ba hàng là:

| Kim loại | $T$ (K) | $\rho$ ($10^{-8}\ \mathrm{Ω\,m}$) | Độ bất định |
| --- | --- | --- | --- |
| đồng | 293 | 1,678 | 0,5 % |
| nhôm | 293 | 2,65 | 1 % |
| vonfram | 2600 | 79,0 | 3 % |

*Phân tích.*

1. Với mỗi kim loại, vẽ đồ thị $\rho$ theo $T$ trên thang tuyến tính, có thanh sai số.
2. Với mỗi kim loại, làm khớp một đường thẳng với các hàng từ $\qty{250}{K}$ đến $\qty{350}{K}$, có trọng số theo độ bất định. Chia hệ số góc cho giá trị của đường thẳng ở $\qty{293}{K}$ để được $\alpha$.
3. Kéo dài mỗi đường thẳng tới $\rho = 0$. Nó chạm không ở nhiệt độ nào? Vì sao đó không phải là $\qty{0}{K}$?
4. Dùng @eq:cur-alpha với giá trị $\alpha$ của bạn để dự đoán điện trở suất của đồng ở $\qty{1000}{K}$ và của vonfram ở $\qty{2600}{K}$. So sánh với các bảng.
5. Với đồng, vẽ đồ thị $\log\rho$ theo $\log T$. Tìm hệ số góc trong khoảng từ $\qty{20}{K}$ đến $\qty{40}{K}$ sau khi trừ đi giá trị dư $\qty{2.0e-11}{Ω m}$.

*Kết quả.* Các đường làm khớp cho $\alpha = \qty{4.0e-3}{1/K}$ với đồng, $\qty{4.4e-3}{1/K}$ với nhôm và $\qty{4.3e-3}{1/K}$ với vonfram. Ba giá trị này gần nhau, và đều lớn hơn một chút so với $1/\qty{293}{K} = \qty{3.4e-3}{1/K}$, giá trị ứng với một điện trở suất tỉ lệ đúng với $T$. Đường thẳng của đồng chạm không ở gần $\qty{45}{K}$, chứ không phải ở $\qty{0}{K}$: dưới khoảng $\qty{150}{K}$, đường cong thật uốn xa khỏi đường thẳng. Với đồng ở $\qty{1000}{K}$, đường thẳng cho $\qty{6.4e-8}{Ω m}$, còn bảng cho $\qty{6.86e-8}{Ω m}$, lớn hơn 7 %. Với vonfram ở $\qty{2600}{K}$, đường thẳng cho $\qty{58e-8}{Ω m}$, còn bảng cho $\qty{79e-8}{Ω m}$: đường thẳng thấp hơn 27 %. Vậy @eq:cur-alpha chỉ tốt ở gần nhiệt độ phòng. Tỉ số giữa các giá trị của vonfram ở $\qty{2600}{K}$ và $\qty{293}{K}$ là 15. Một bóng đèn có điện trở $\qty{20}{Ω}$ khi nóng có dây tóc khoảng $\qty{1.3}{Ω}$ khi nguội, và ngay lúc bật, nó lấy dòng điện gấp 15 lần dòng điện bình thường. Đó là lí do bóng đèn thường hỏng đúng lúc được bật. Hệ số góc log-log của đồng trong khoảng từ $\qty{20}{K}$ đến $\qty{40}{K}$ là 4,8, gần với định luật $T^5$ mà lí thuyết lượng tử về dao động của các ion đưa ra.

*Điều còn ngờ.* Đây là các giá trị khuyến nghị, không phải các phép đo riêng lẻ. Mỗi giá trị lấy từ một đường cong trơn đi qua số liệu của nhiều phòng thí nghiệm, và độ bất định của nó là đánh giá của các tác giả. Dưới khoảng $\qty{100}{K}$, điện trở suất phụ thuộc vào độ tinh khiết của mẫu, nên các giá trị thấp trong bảng của đồng chỉ đúng cho đồng có độ tinh khiết cao. Một sợi dây mua ở cửa hàng có giá trị dư lớn hơn mười hay một trăm lần.
:::

::: check chk:cur-ohm
1. Một dây dẫn có điện trở $\qty{4.0}{Ω}$. Bạn kéo dài nó gấp đôi, và thể tích của nó giữ nguyên. Điện trở mới của nó là bao nhiêu?
2. Một điện trở tải dòng điện $\qty{0.25}{A}$ khi hiệu điện thế giữa hai đầu nó là $\qty{5.0}{V}$. Nếu nó là ohmic, nó tải dòng điện bao nhiêu khi hiệu điện thế giữa hai đầu là $\qty{12}{V}$?
3. Trong mô hình Drude, độ dẫn điện thay đổi thế nào nếu thời gian trung bình giữa hai lần va chạm tăng gấp đôi?
:::
