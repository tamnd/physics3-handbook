---
title: Họ hàng của hiđrô
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/08-hyd-relatives.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Có nhiều nguyên tử gồm hai hạt và một lực hút. Ion He⁺ là một ví dụ, hiđrô nặng là một ví dụ khác. Trong positronium, proton được thay bằng một positron. Trong hiđrô muon, electron được thay bằng một muon. Cuốn Q1 đã tính các mức của tất cả chúng bằng mô hình Bohr. Bây giờ bạn có hàm sóng. Có cần hàm sóng mới cho từng nguyên tử không?

## Một bức hình cho tất cả

Không, bạn không cần hàm nào mới. Trong @eq:hyd-unitless không có khối lượng, cũng không có điện tích. Mọi thứ thuộc riêng về một nguyên tử nằm cả trong hai đơn vị. Nếu hạt nhân có điện tích $Ze$ thì lực hút mạnh gấp $Z$ lần, và $e^2$ thành $Ze^2$ trong @eq:hyd-units. Vậy
$$ a = \frac{m_\mathrm{e}}{\mu}\,\frac{a_0}{Z} , \qquad E_\mathrm{R} = Z^2\,\frac{\mu}{m_\mathrm{e}} \times \qty{13.606}{eV} . $$ {#eq:hyd-scales}
Mô hình Bohr đã cho đúng các thừa số này (@eq:bhr-ions). Nhưng bây giờ chúng không chỉ đúng cho các bán kính. Cả đám mây co lại hay nở ra, cùng với mọi nút và cái đỉnh nhọn của nó, @fig:hyd-same-cloud. Ở nguyên tử nào trong số này, electron hoặc muon cũng nằm bên trong độ dài $a$ trong 32 trên 100 phép đo. Ở nguyên tử nào thì 2s cũng có mặt cầu trống tại $2a$.

::: figure fig:hyd-same-cloud {fig=q2-08-same-cloud width=1}
Bốn nguyên tử ở trạng thái cơ bản. Mỗi ô vẽ theo thang riêng, và vạch ngang cho biết thang ấy. Nhìn các đám mây thì không phân biệt được chúng.
:::

| Nguyên tử | Hai hạt | $a$ (pm) | $E_\mathrm{R}$ (eV) |
| --- | --- | --- | --- |
| hiđrô | proton, electron | 52.947 | 13.598 |
| đơteri | hạt nhân đơteri, electron | 52.932 | 13.602 |
| ion He⁺ | hạt nhân heli, electron | 26.462 | 54.415 |
| positronium | positron, electron | 105.84 | 6.803 |
| hiđrô muon | proton, muon | 0.2847 | 2528 |

: Hai đơn vị cho năm nguyên tử, theo @eq:hyd-scales. {#tbl:hyd-scales}

Có một điều cần cẩn thận. Trong hình, vị trí $\rho = 0$ là nơi có hạt kia. Trong positronium, không hạt nào trong hai hạt đứng yên ở tâm nguyên tử. Cả hai chuyển động quanh điểm chính giữa chúng, và mỗi hạt có một đám mây to bằng một nửa (@ex:hyd-proton-moves).

::: example ex:hyd-muon (Một muon ở trong proton)
Muon nặng gấp 207 lần electron. Khả năng gặp nó ở bên trong proton lớn đến đâu so với electron? Vì sao người ta tạo ra những nguyên tử như thế?

*Thang.* Theo @tbl:hyd-scales, đơn vị $a$ co từ 52,95 xuống $\qty{0.2847}{pm}$, tức là 186 lần.

*Khả năng.* Trong @ex:hyd-ground-state, khả năng ấy là $\frac43(r_\mathrm{p}/a)^3$, với bán kính proton $r_\mathrm{p} = \qty{0.84}{fm}$. Với muon thì là
$$ \tfrac43 \times \left(\frac{0.84}{284.7}\right)^3 = 3.4 \times 10^{-8} . $$
Với electron thì là $5{,}3 \times 10^{-15}$. Tỉ số là $186^3 = 6{,}4 \times 10^6$.

*Để làm gì.* Bên trong proton, lực hút yếu hơn so với $1/r$, và điều này nâng các mức s lên một chút. Với electron, độ dời ấy rất nhỏ. Muon chịu ảnh hưởng nhiều hơn hàng triệu lần. Năm 2010, người ta đo kích thước của proton bằng cách này, và kết quả nhỏ hơn dự kiến [@pohl2010]. Chương 11 kể lại chuyện đó.
:::

## Kích thước nhân năng lượng

Hãy nhân hai đơn vị với nhau, khối lượng sẽ mất đi:
$$ E_\mathrm{R}\,a = \frac{Z\,e^2}{8\pi\varepsilon_0} = Z \times \qty{0.720}{eV.nm} . $$ {#eq:hyd-size-energy}
Năng lượng liên kết của mức $n$ là $E_\mathrm{R}/n^2$, còn kích thước đám mây tỉ lệ với $n^2a$. Vậy tích này cũng như nhau ở mọi mức. Đây là một quy tắc đáng nhớ: cái gì được giữ lại bởi lực hút của hai điện tích $e$ thì kích thước nhân với năng lượng liên kết vào khoảng $\qty{0.7}{eV.nm}$. Nguyên tử to là nguyên tử yếu.

::: figure fig:hyd-relatives {fig=q2-08-relatives width=1}
Kích thước $n^2a$ và năng lượng liên kết của các nguyên tử gồm hai hạt. Cả hai trục tăng theo từng thừa số mười. Mọi cặp điện tích $+e$ và $-e$ trong chân không nằm trên một đường thẳng. He⁺ có điện tích $2e$ nên nằm cao gấp đôi. Trong tinh thể đồng oxit, lực hút yếu hơn, và các cặp nằm dưới đường ấy.
:::

::: example ex:hyd-giant (Chỗ cho một nguyên tử khổng lồ)
Trong một số tinh vân, các nguyên tử hiđrô rơi từ mức $n = 110$ xuống $n = 109$. Kính thiên văn vô tuyến đã bắt được sóng của chúng từ năm 1965, ở $\qty{5009}{MHz}$ [@hoglund1965]. Cuốn Q1 đã tìm kích thước của chúng bằng các đường tròn của Bohr. Vì sao không gặp những nguyên tử như thế trong một bình khí hiđrô?

*Kích thước.* $110^2\,a = 12\,100 \times \qty{52.95}{pm} = \qty{0.64}{\micro m}$. Quả cầu có bán kính này có thể tích $\qty{1.1e-18}{m^3}$.

*Hàng xóm ở trong phòng.* Một mét khối khí ở nhiệt độ phòng và áp suất thường chứa $2{,}5 \times 10^{25}$ phân tử. Vậy bên trong đám mây của riêng nguyên tử này sẽ có 27 triệu phân tử.

*Năng lượng liên kết.* $\qty{13.6}{eV}/12\,100 = \qty{1.1}{meV}$. Năng lượng nhiệt $k_\mathrm{B}T$ ở trong phòng là $\qty{25}{meV}$. Một cú va chạm là đủ để giải phóng electron.

*Hàng xóm ở trong tinh vân.* Với $10^4$ nguyên tử trong một xentimét khối, nguyên tử gần nhất cách đó chừng nửa milimét. Khoảng này gấp 700 lần kích thước của nguyên tử khổng lồ. Vậy nó có đủ chỗ, và có đủ thời gian để phát ánh sáng của mình.
:::

Định luật ấy cũng đúng ở những nơi mà không ai nghĩ đến chuyện đi tìm nguyên tử. Khi ánh sáng chiếu vào một tinh thể đồng oxit, một electron có thể rời chỗ của nó. Chỗ trống để lại xử sự như một điện tích dương. Hai bên hút nhau và làm thành một cặp, với một dãy mức $1/n^2$. Cặp như thế gọi là exciton. Các điện tích của tinh thể làm lực hút yếu đi. Vậy cặp này to hơn nguyên tử hiđrô, và năng lượng liên kết chỉ vào khoảng một phần mười electronvôn. Năm 2014, người ta thấy các mức của nó đến tận $n = 25$ [@kazimierczuk2014]. Một cặp như thế rộng hơn hai micrômét. Đó là một mẩu cơ học lượng tử to bằng một tế bào sống cỡ nhỏ.

## Điều mà thang không nói được

Một bức hình dùng được cho tất cả chừng nào lực hút còn theo $1/r$ và mọi tốc độ còn nhỏ. Tốc độ trung bình ở trạng thái cơ bản là $Z\alpha c$. Với He⁺, đó là 1,5 phần trăm tốc độ ánh sáng. Với urani chỉ còn một electron thì sẽ là 67 phần trăm. Ở đó động năng của Newton không còn đúng, và các mức không theo @eq:hyd-scales nữa. Dấu hiệu đầu tiên của điều này đã thấy được ở hiđrô, nếu bạn nhìn đủ kĩ. Mục 10 sẽ làm việc đó.

::: check chk:hyd-relatives
1. Ion Li²⁺ có một electron và $Z = 3$. $a$ và năng lượng để giải phóng electron bằng bao nhiêu? Hãy lấy $\mu = m_\mathrm{e}$.
2. Trong năm nguyên tử ở @tbl:hyd-scales, nguyên tử nào có mật độ tại hạt nhân lớn nhất, và vì sao?
3. Một cặp điện tích $\pm e$ trong chân không có năng lượng liên kết $\qty{0.01}{eV}$. Nó to chừng nào?
:::
