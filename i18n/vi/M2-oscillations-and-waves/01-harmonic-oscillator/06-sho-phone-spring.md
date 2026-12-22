---
title: "Thực hành: điện thoại trên một lò xo"
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/06-sho-phone-spring.md
source_hash: "b04ed8a8"
translator: agent:m1ch10
reviewed_by: ""
---

Lò xo lấy từ đồ chơi hiếm khi ghi độ cứng, và nó còn có khối lượng riêng mà @eq:sho bỏ qua. Trong bài thực hành này, bạn dùng điện thoại để kiểm tra phương trình đó và đo cả hai đại lượng. Trong phần thứ nhất, bạn treo điện thoại trong một cái túi vào một lò xo, thêm nước vào túi theo từng bước, và đo chu kì ở mỗi tải. Vẽ bình phương của chu kì theo tải, bạn được một đường thẳng, và đường thẳng này cho độ cứng của lò xo. Chỗ nó cắt trục cho biết phần khối lượng của lò xo chuyển động cùng với tải. Trong phần thứ hai, dây chun thay cho lò xo, và phương pháp đó cho thấy dây chun không tuyến tính. Chương 11 của M1 đã đo $g$ bằng một con lắc điện thoại trong @lab:phone-pendulum-g. Cách đo thời gian ở đây cũng như vậy, nên bài thực hành này không nhắc lại các lời khuyên của nó. @fig:sho-lab-setup cho thấy cách bố trí. Các bảng và đồ thị của mục này là số đọc mô phỏng, không phải một phép đo.

::: figure fig:sho-lab-setup {fig=m2-01-lab-setup width=1}
(a) Cách bố trí, đúng tỉ lệ. Lò xo treo vào một cái móc dưới một cái giá, điện thoại nằm trong một túi zip trên một cái kẹp ở đầu dưới của lò xo, và một túi nước treo dưới túi zip. Một thước dây treo từ cái giá bên cạnh lò xo. (b) Một lò xo dài $\ell$ tại thời điểm đầu dưới của nó chuyển động với tốc độ $v$. Các thanh cho biết tốc độ của từng phần của lò xo.
:::

## Khối lượng của lò xo

@eq:sho giả thiết rằng toàn bộ khối lượng chuyển động nằm ở vật ở đầu lò xo. Một lò xo thật có khối lượng riêng của nó $m_\mathrm{s}$, và các vòng của nó cũng chuyển động. Chúng không chuyển động cùng tốc độ với tải: vòng trên cùng đứng yên, còn vòng dưới cùng chuyển động cùng với tải. Khi lò xo nhẹ so với tải, tại mỗi thời điểm nó giãn đều dọc theo chiều dài, như @fig:sho-lab-setup (b) cho thấy.

::: derivation der:sho-spring-mass (Khối lượng hiệu dụng của một lò xo)
Cho lò xo có chiều dài $\ell$ và khối lượng $m_\mathrm{s}$, phân bố đều, và cho đầu dưới của nó chuyển động với tốc độ $v$. Một phần nhỏ ở khoảng cách $s$ từ đầu trên cố định có khối lượng $(m_\mathrm{s}/\ell)\,\mathrm{d}s$ và, vì lò xo giãn đều, có tốc độ $(s/\ell)v$. Động năng của lò xo là
$$ K_\mathrm{s} = \int_0^\ell \frac12\,\frac{m_\mathrm{s}}{\ell}\left(\frac{s}{\ell}\,v\right)^2 \mathrm{d}s = \frac12\,\frac{m_\mathrm{s}}{\ell^3}\,v^2\,\frac{\ell^3}{3} = \frac12\,\frac{m_\mathrm{s}}{3}\,v^2 . $$
Khi đó năng lượng của tải và lò xo là $\tfrac12 (m + m_\mathrm{s}/3)\dot{x}^2 + \tfrac12 kx^2$, tính từ vị trí cân bằng như trong @der:sho-hanging. Trọng lượng của lò xo làm dời vị trí cân bằng, như trọng lượng của tải, và không làm thay đổi chuyển động quanh vị trí đó. Năng lượng không đổi, nên đạo hàm theo thời gian của nó bằng không: $(m + m_\mathrm{s}/3)\ddot{x} + kx = 0$. Đây là @eq:sho với khối lượng $m + m_\mathrm{eff}$ thay cho $m$, trong đó
$$ m_\mathrm{eff} = \frac{m_\mathrm{s}}{3} . $$ {#eq:sho-spring-mass}
:::

::: lean der:sho-spring-mass
Lean kiểm tra tích phân của phép suy ra này với $\ell \ne 0$ và mọi $m_\mathrm{s}$ và $v$. Với tích phân của Mathlib, nó chỉ ra rằng $\int_0^\ell \tfrac12 (m_\mathrm{s}/\ell)((s/\ell)v)^2\,\mathrm{d}s = \tfrac12 (m_\mathrm{s}/3) v^2$. Bước từ năng lượng tới phương trình chuyển động không có trong Lean.
:::

Chu kì là $T = 2\pi\sqrt{(m + m_\mathrm{eff})/k}$. Bình phương nó:
$$ T^2 = \frac{4\pi^2}{k}\,m + \frac{4\pi^2}{k}\,m_\mathrm{eff} . $$ {#eq:sho-lab-line}
Vẽ $T^2$ theo khối lượng treo $m$. Nếu lò xo tuân theo định luật Hooke, các điểm nằm trên một đường thẳng. Hệ số góc là $4\pi^2/k$, và đường thẳng gặp trục $T^2 = 0$ tại $m = -m_\mathrm{eff}$. Phương pháp này không cần biết trước giá trị của $m_\mathrm{eff}$, và cũng không cần biết phần nào của tải là điện thoại. Phần ghi chú trình bày lí thuyết chính xác; với lò xo của bài thực hành này, nó làm @eq:sho-spring-mass thay đổi chưa đến 2 phần trăm.

::: lab lab:sho-phone-spring (Điện thoại trên một lò xo) {kind=home kit=phone}
*Mục tiêu.* Đo chu kì của một điện thoại treo vào lò xo với sáu tải khác nhau. Từ một đường thẳng qua $T^2$ theo $m$, tìm độ cứng của lò xo với sai số khoảng 1 phần trăm và [khối lượng hiệu dụng]{.idx key="lò xo!khối lượng hiệu dụng của"} của lò xo. So sánh độ cứng với giá trị tìm được từ độ giãn khi cân bằng.

*Dụng cụ.* Một điện thoại có ứng dụng miễn phí [phyphox]{.idx} [@staacks2018]. Một lò xo thép mềm giãn từ 5 đến \qty{20}{cm} dưới trọng lượng của điện thoại, chẳng hạn một lò xo của đồ chơi hoặc mua ở cửa hàng kim khí. Một túi zip vừa điện thoại, một túi zip thứ hai để đựng nước, một cái kẹp chắc hoặc một cái móc bằng dây thép uốn, và băng dính. Một [cân nhà bếp]{.idx} đọc đến \qty{1}{g}. Một thước dây. Một cái móc hoặc một cái vít chắc dưới một cái giá hoặc trên khung cửa, và một cái gối trên sàn bên dưới.

*Các bước.*

1. Cân lò xo trên cân nhà bếp. Khối lượng của nó là $m_\mathrm{s}$.
2. Treo lò xo vào móc và dán thước dây bên cạnh nó, với số không ở móc. Đọc vị trí đầu dưới của lò xo khi không có tải.
3. Cho điện thoại vào túi zip của nó, và dán túi nước rỗng bên dưới. Cân điện thoại, hai cái túi và cái kẹp cùng nhau. Đây là tải thứ nhất $m$.
4. Mở "Spring" (lò xo) trong phyphox; nó tìm chu kì từ gia tốc. Nếu phiên bản của bạn không có thí nghiệm này, hãy dùng "Acceleration with g" và đo thời gian của 20 dao động trên bản ghi. Bắt đầu đo và treo điện thoại vào lò xo.
5. Khi điện thoại đứng yên, đọc vị trí mới của đầu dưới lò xo. Độ giãn là hiệu so với bước 2.
6. Kéo điện thoại xuống khoảng \qty{1}{cm} rồi thả ra. Một dao động lớn hơn làm các túi nảy lên và lắc sang hai bên. Đọc chu kì sau 20 dao động, và đọc ba lần.
7. Tháo điện thoại xuống, rót khoảng \qty{50}{g} nước vào túi nước, đóng túi lại sao cho không còn không khí bên trong, và cân lại tải. Lặp lại các bước 4 đến 6.
8. Lặp lại bước 7 cho đến khi tải gấp khoảng hai lần tải thứ nhất, hoặc cho đến khi lò xo giãn gấp hai lần độ giãn đầu tiên. Không kéo giãn nó thêm nữa.

::: safety
Kiểm tra rằng cái móc và cái kẹp giữ được hơn hai lần tải lớn nhất trước khi bạn treo điện thoại. Để cái gối bên dưới điện thoại. Không kéo giãn lò xo quá mức: một lò xo không trở lại chiều dài ban đầu là đã hỏng, và độ cứng của nó đã thay đổi. Giữ túi nước luôn đóng và cách xa cổng sạc của điện thoại.
:::
:::

## Phân tích chu kì

*Số đọc mô phỏng.* Các số đọc trong các bảng của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính từ @eq:sho-lab-line và định luật Hooke, có thêm sai số ngẫu nhiên. Hãy tự đo và dùng số liệu của chính bạn.

Trong lần chạy mô phỏng, lò xo có khối lượng $m_\mathrm{s} = \qty{45}{g}$. Mỗi chu kì có một sai số ngẫu nhiên \qty{2}{ms}, và mỗi độ giãn một sai số \qty{1}{mm}. Sáu tải cho các số đọc mô phỏng sau:

| $m$ (kg) | $T$ (s) | độ giãn (cm) |
| --- | --- | --- |
| 0,205 | 0,603 | 8,4 |
| 0,255 | 0,665 | 10,4 |
| 0,306 | 0,726 | 12,6 |
| 0,355 | 0,781 | 14,5 |
| 0,404 | 0,833 | 16,6 |
| 0,455 | 0,876 | 18,4 |

Hàng thứ nhất là điện thoại của @fig:sho-opening. @fig:sho-lab-fit (a) cho thấy $T^2$ theo $m$. Một sai số \qty{2}{ms} của $T$ cho sai số $2T \times \qty{2}{ms}$ của $T^2$, giữa \qty{2.4e-3}{s^2} và \qty{3.5e-3}{s^2}. Đường thẳng khớp nhất có hệ số góc \qty{1.636}{s^2/kg}, với sai số chuẩn \qty{0.019}{s^2/kg}, và tung độ gốc \qty{0.0275}{s^2}, với sai số chuẩn \qty{0.0063}{s^2}. Theo @eq:sho-lab-line,
$$ k = \frac{4\pi^2}{\qty{1.636}{s^2/kg}} = \qty{24.13}{N/m} , \qquad m_\mathrm{eff} = \frac{\qty{0.0275}{s^2}}{\qty{1.636}{s^2/kg}} = \qty{16.8}{g} . $$
Hai sai số chuẩn cho $k = (24{,}13 \pm 0{,}27)$ N/m và $m_\mathrm{eff} = (16{,}8 \pm 3{,}9)$ g. @eq:sho-spring-mass dự đoán $m_\mathrm{s}/3 = \qty{15}{g}$, nằm trong khoảng này.

::: figure fig:sho-lab-fit {fig=m2-01-lab-fit width=1}
Số đọc mô phỏng của bài thực hành, không phải một phép đo. (a) Bình phương chu kì theo khối lượng treo, với đường thẳng khớp nhất, kéo dài về đến điểm nó gặp trục khối lượng. (b) Các phần dư, hiệu giữa các điểm và đường thẳng, với cùng các thanh sai số.
:::

Một đường thẳng có thể khớp tốt với sáu điểm mà vẫn là một mô hình sai. Các [phần dư]{.idx key="phần dư"} trong @fig:sho-lab-fit (b) kiểm tra điều này. Chúng nằm ở cả hai phía của số không, không theo quy luật nào, và phần dư lớn nhất khoảng 1,6 lần thanh sai số của nó. Nếu lò xo cứng hơn hoặc mềm hơn khi giãn ra, các phần dư sẽ tạo thành một đường cong: âm ở hai đầu và dương ở giữa, hoặc ngược lại. Trong phần thứ hai của bài thực hành, bạn sẽ thấy một đường cong như vậy rất rõ.

## Tĩnh và động

Độ giãn khi cân bằng cho một giá trị thứ hai của $k$. Khi cân bằng $kx = mg$, nên đồ thị của độ giãn theo $m$ là một đường thẳng với hệ số góc $g/k$. Các độ giãn mô phỏng cho hệ số góc \qty{0.404}{m/kg}, với sai số chuẩn \qty{0.005}{m/kg}, nên $k = \const{g}/(\qty{0.404}{m/kg}) = \qty{24.3}{N/m}$, với sai số chuẩn \qty{0.3}{N/m}. Hai phương pháp khớp nhau trong phạm vi sai số của chúng. Chúng không đo cùng một thứ. [Phương pháp tĩnh]{.idx key="độ cứng!phương pháp tĩnh"} so sánh lực với độ giãn. [Phương pháp động]{.idx key="độ cứng!phương pháp động"} so sánh lực với gia tốc, thông qua chu kì. Vì hai kết quả phù hợp với nhau, ta kiểm tra được cùng lúc định luật Hooke và định luật 2 Newton.

Mỗi phương pháp có điểm yếu riêng. Phương pháp tĩnh cần độ giãn, và một thước dây bên cạnh lò xo khó đọc chính xác hơn \qty{1}{mm}: đó là hơn 1 phần trăm của độ giãn nhỏ nhất. Phương pháp động không cần đo độ dài nào cả, và điện thoại cho chu kì chính xác đến vài mili giây. Mặt khác, phương pháp tĩnh không cần hiệu chỉnh khối lượng của lò xo, vì trọng lượng của lò xo có mặt cả khi không có tải và với mọi tải.

## Độ bất định

Hệ số góc cho $k$ với sai số 1,1 phần trăm. Sai số của khối lượng chỉ góp thêm rất ít: cân nhà bếp đọc đến \qty{1}{g}, tức là 0,5 phần trăm của tải nhỏ nhất và ít hơn với các tải khác. Một [sai số hệ thống]{.idx key="sai số!hệ thống"} của cân làm thay đổi mọi tải theo cùng một tỉ lệ và làm thay đổi $k$ theo tỉ lệ đó. Tung độ gốc khó đo hơn. Nó là hiệu nhỏ giữa $T^2$ và một phép ngoại suy dài, nên $m_\mathrm{eff}$ có sai số 23 phần trăm. Để đo nó tốt hơn, hãy thêm các tải nhẹ hơn, gần trục hơn, hoặc dùng một lò xo nặng hơn. Nếu bạn bỏ qua $m_\mathrm{eff}$ và chia $4\pi^2 m$ cho $T^2$ với một tải, sai số của $k$ bằng tỉ số $m_\mathrm{eff}/m$, tức là 8 phần trăm với hàng thứ nhất.

::: lab lab:sho-band (Một dây chun thay cho lò xo) {kind=home kit=phone}
*Mục tiêu.* Lặp lại phần thứ nhất với một dây chun và xem một lực kéo về không tuyến tính làm thay đổi các kết quả như thế nào.

*Dụng cụ.* Dụng cụ của phần thứ nhất, và hai hoặc ba dây chun dài móc nối thành một chuỗi dài khoảng \qty{15}{cm}.

*Các bước.*

1. Treo chuỗi dây chun vào móc thay cho lò xo, và đọc vị trí đầu dưới của nó khi không có tải.
2. Treo tải thứ nhất, chờ một phút, và đọc độ giãn. [Cao su bị rão]{.idx key="sự rão của cao su"}: độ giãn của nó tăng chậm trong một thời gian sau khi treo tải.
3. Đo chu kì như trong các bước 4 đến 6 của phần thứ nhất, với dao động khoảng \qty{1}{cm}.
4. Thêm nước theo cùng các bước như trong phần thứ nhất, và lặp lại. Chỉ đi lên, tới các tải lớn hơn. Cao su không trở lại theo cùng một đường cong khi bỏ tải ra.

::: safety
Dây chun có thể đứt và bật ngược lại. Hãy đeo kính, và giữ mặt cách xa dây chun khi bạn thêm tải. Dùng một dây chun mới, không có vết nứt.
:::
:::

## Phân tích dây chun

Dây chun mô phỏng có một lực tăng nhanh hơn độ giãn, $F = (\qty{15}{N/m})x + (\qty{400}{N/m^3})x^3$, và khối lượng riêng của nó được bỏ qua. Một dây chun thật có thể uốn theo chiều ngược lại trong một phần của khoảng giãn. Phương pháp dưới đây dùng được cho cả hai trường hợp. Với cùng các tải như lò xo, các số đọc mô phỏng như sau:

| $m$ (kg) | độ giãn (cm) | $T$ (s) |
| --- | --- | --- |
| 0,205 | 10,3 | 0,538 |
| 0,255 | 12,1 | 0,557 |
| 0,306 | 13,3 | 0,573 |
| 0,355 | 14,8 | 0,587 |
| 0,404 | 15,7 | 0,592 |
| 0,455 | 17,0 | 0,605 |

@fig:sho-lab-band so sánh dây chun với lò xo. Lực tác dụng lên dây chun theo độ giãn của nó là một đường cong, không phải một đường thẳng. Chu kì của dây chun hầu như không đổi trong khi tải tăng hơn gấp đôi, từ \qty{0.538}{s} đến \qty{0.605}{s}. Một lò xo sẽ cho một chu kì tăng theo $\sqrt{m + m_\mathrm{eff}}$, như lò xo của phần thứ nhất.

::: figure fig:sho-lab-band {fig=m2-01-lab-band width=1}
Số đọc mô phỏng của dây chun, với lò xo của phần thứ nhất để so sánh. Không phải một phép đo. (a) Trọng lượng của tải theo độ giãn khi cân bằng. (b) Chu kì theo khối lượng treo. Đường cong qua các điểm của lò xo là $T = 2\pi\sqrt{(m + m_\mathrm{eff})/k}$ với các giá trị của phép khớp.
:::

Lí do nằm trong @sec:sho-restoring-force. Một dao động nhỏ quanh vị trí cân bằng phụ thuộc vào độ dốc của đường cong lực tại đó, $\mathrm{d}F/\mathrm{d}x$, chứ không phải vào tỉ số $F/x$. Tải càng nặng càng kéo dây chun đến phần dốc hơn của đường cong. Vì vậy khối lượng tăng thì độ cứng tại chỗ cũng tăng, và hai hiệu ứng gần như bù trừ nhau. Từ hàng thứ nhất, chu kì cho $4\pi^2 m/T^2 = \qty{28.0}{N/m}$. Tỉ số của lực và độ giãn là $mg/x = \qty{19.5}{N/m}$, nhỏ hơn nhiều. Đồ thị của $T^2$ theo $m$ đối với dây chun không phải là một đường thẳng, và một hệ số góc qua nó không cho một hằng số của dây chun, vì dây chun không có một độ cứng duy nhất.

::: check chk:sho-phone-spring
1. Trong lần chạy mô phỏng, tại sao sai số của $m_\mathrm{eff}$ lớn hơn nhiều so với sai số của $k$, tính theo tỉ lệ?
2. Một bạn đọc dùng một lò xo có cùng độ cứng và khối lượng \qty{120}{g}, với cùng các tải. Đường thẳng của @fig:sho-lab-fit thay đổi như thế nào?
3. Tại sao phương pháp tĩnh không cần hiệu chỉnh khối lượng của lò xo?
:::
