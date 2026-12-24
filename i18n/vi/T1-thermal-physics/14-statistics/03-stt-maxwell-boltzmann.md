---
title: Tốc độ của các phân tử
source: content/T1-thermal-physics/14-statistics/03-stt-maxwell-boltzmann.md
source_hash: "a28272d8"
translator: agent
reviewed_by: ""
---

Các phân tử nitơ trong phòng bạn có tốc độ căn quân phương \qty{517}{m/s} (@ex:gas-rms-nitrogen). Đó là một con số duy nhất cho chừng $10^{27}$ phân tử. Bao nhiêu trong số chúng chậm tới mức bạn chạy vượt được? Có phân tử nào rời được Trái Đất không? Giá trị trung bình không cho biết điều đó. Ta cần biết các tốc độ trải ra thế nào, và phép đếm ở mục trước cho ta câu trả lời.

## Cho tất cả cùng một tốc độ

Giả sử bạn có thể cho một chất khí bắt đầu với mọi phân tử có cùng tốc độ, mỗi phân tử bay theo một hướng riêng. Các va chạm sẽ làm gì với nó? Máy tính thử được điều này. @fig:stt-hits cho 2000 phân tử bắt đầu với tốc độ 1. Sau đó các cặp được bốc thăm và va vào nhau. Mỗi va chạm giữ nguyên năng lượng và động lượng của cặp, rồi hất hai phân tử theo một hướng mới, như hai viên bi cứng.

::: figure fig:stt-hits {fig=t1-14-hits width=1 interactive=stt-speeds}
Tốc độ của 2000 phân tử trong máy tính. Tất cả bắt đầu với tốc độ 1, và các cặp bốc thăm va vào nhau. Các cột đếm số phân tử trong mỗi khoảng tốc độ rộng 0,2. (a) Sau trung bình một va chạm cho mỗi phân tử. (b) Sau tám va chạm. Đường cong là @eq:stt-maxwell-boltzmann.
:::

Sau một va chạm cho mỗi phân tử, tốc độ duy nhất kia đã bắt đầu vỡ ra. Vài phân tử bị đâm từ phía sau và chạy nhanh. Vài phân tử đâm thẳng mặt một phân tử khác và gần như đứng yên. Sau tám va chạm, các cột có một dạng mới, và dạng này ở lại. Các phân tử không hề yên ổn. Mỗi phân tử vẫn đổi tốc độ sau từng va chạm. Nhưng số phân tử trong mỗi cột hầu như không đổi nữa, vì số đi vào và số đi ra xấp xỉ bằng nhau.

Trong không khí, một phân tử bị va vài lần trong mỗi nanô giây. Vậy chất khí quên ngay lúc khởi đầu của nó, và những gì còn lại chỉ phụ thuộc vào nhiệt độ. Đường cong ấy có dạng gì?

## Giá của năng lượng

Hãy lấy một phân tử và coi tất cả những phân tử khác là môi trường của nó. Chúng là một kho năng lượng ở nhiệt độ $T$, lớn tới mức một phân tử không bao giờ làm đổi được nhiệt độ của kho.

::: derivation der:stt-factor (Thừa số Boltzmann)
Cho cả chất khí có năng lượng $U$. Giả sử phân tử của ta ở một trạng thái vi mô cho trước, với năng lượng $E$. Khi đó phần còn lại có $U - E$. Phân tử có một cách để ở đúng trạng thái của nó, còn phần còn lại có $\Omega_\mathrm{rest}(U - E)$ cách. Mọi trạng thái vi mô của cả hệ có xác suất như nhau, nên xác suất gặp phân tử trong trạng thái này tỉ lệ với $\Omega_\mathrm{rest}(U - E)$.

Entropy của phần còn lại cho biết số ấy lớn bao nhiêu. Theo @eq:stt-temperature, lấy đi năng lượng nhỏ $E$ làm entropy của nó giảm $E/T$. Với $\Omega = e^{S/k_\mathrm{B}}$,
$$ \Omega_\mathrm{rest}(U - E) = \Omega_\mathrm{rest}(U)\,e^{-E/(k_\mathrm{B}T)} . $$
Thừa số thứ nhất như nhau với mọi trạng thái của phân tử. Vậy xác suất của một trạng thái vi mô giảm theo năng lượng của nó như
$$ P \propto e^{-E/(k_\mathrm{B}T)} . $$ {#eq:stt-factor}
:::

Đó là *thừa số Boltzmann*. Nó là một bảng giá. Một phân tử có thể có năng lượng bao nhiêu tuỳ ý, nhưng cứ mỗi lượng $k_\mathrm{B}T$ mà nó lấy, số cách của phần còn lại bị nhân với $1/e = 0{,}37$. Không có gì kéo phân tử xuống. Năng lượng cao thì hiếm, vì nó đắt đối với tất cả những phân tử khác. Ở \qty{300}{K}, đơn vị của bảng giá này là $k_\mathrm{B}T = \qty{0.026}{eV}$.

## Phân bố

::: derivation der:stt-maxwell-boltzmann (Từ thừa số tới các tốc độ)
Năng lượng của một phân tử đang bay là $\tfrac12 mv^2$. Vẽ vận tốc của nó thành một điểm trong một không gian có các trục $v_x$, $v_y$ và $v_z$ (@fig:stt-shell). Những ô bằng nhau trong không gian này chứa số trạng thái vi mô bằng nhau. Vậy các điểm nằm dày nhất ở gốc, và mật độ của chúng giảm như $e^{-mv^2/(2k_\mathrm{B}T)}$ theo mọi hướng.

Nhưng ta hỏi về tốc độ chứ không hỏi về vận tốc. Tất cả các vận tốc có tốc độ từ $v$ tới $v + \mathrm{d}v$ lấp đầy một vỏ cầu mỏng bán kính $v$. Thể tích của vỏ là $4\pi v^2\,\mathrm{d}v$. Tỉ lệ phân tử nằm trong vỏ này bằng mật độ nhân với thể tích,
$$ f(v)\,\mathrm{d}v = C\,4\pi v^2\,e^{-mv^2/(2k_\mathrm{B}T)}\,\mathrm{d}v . $$
Mọi tỉ lệ cộng lại bằng 1, và điều này định ra hằng số. Tích phân Gauss (math3:N2) cho $C = \left(m/(2\pi k_\mathrm{B}T)\right)^{3/2}$.
:::

::: lean der:stt-maxwell-boltzmann
Lean kiểm tra hằng số trong phép suy ra này. Bằng tích phân Gauss của Mathlib, tổng mọi phần bằng 1 khi và chỉ khi $C$ có giá trị trong @eq:stt-maxwell-boltzmann. Lean cũng kiểm tra @der:stt-factor cho một vật lớn ở $T$ không đổi. Ba tốc độ của @der:stt-three-speeds được tính từ chính các tích phân đó.
:::

::: figure fig:stt-shell {fig=t1-14-shell width=1}
(a) Vận tốc của 600 phân tử, vẽ thành điểm và nhìn trong mặt phẳng $v_x$, $v_y$. Vành tròn chứa mọi vận tốc có gần cùng một tốc độ. (b) Đỉnh từ đâu ra. Thể tích của vỏ tăng như $v^2$, thừa số Boltzmann giảm, và tích của chúng có một đỉnh. Tốc độ tính theo đơn vị $v_\mathrm{p} = \sqrt{2k_\mathrm{B}T/m}$.
:::

::: definition def:stt-maxwell-boltzmann (Phân bố Maxwell-Boltzmann)
Trong một chất khí cân bằng ở nhiệt độ $T$, tỉ lệ các phân tử có tốc độ từ $v$ tới $v + \mathrm{d}v$ là $f(v)\,\mathrm{d}v$, với
$$ f(v) = 4\pi \left(\frac{m}{2\pi k_\mathrm{B}T}\right)^{3/2} v^2\,e^{-mv^2/(2k_\mathrm{B}T)} . $$ {#eq:stt-maxwell-boltzmann}
Đó là **phân bố Maxwell-Boltzmann** của các tốc độ. Đơn vị của $f$ là \unit{s/m}.
:::

Maxwell tìm ra nó năm 1860, từ rất lâu trước khi có ai thử được nó [@maxwell1860]. Tập F3 đi tới cùng công thức ấy từ ba phân bố chuẩn, mỗi phương một phân bố. Hai thừa số chứa $v$ kéo về hai phía. Có ít cách để chậm, vì một vỏ nhỏ thì chật chội. Có ít cách để nhanh, vì tốc độ thì đắt. Đỉnh nằm ở giữa.

Đường cong này đúng cho mọi chất khí tuân theo cơ học cổ điển, loãng hay đặc, và đúng cả cho chất lỏng. Lực giữa các phân tử thay đổi chỗ ở của chúng, nhưng không thay đổi việc chúng chạy nhanh bao nhiêu. Nó không còn đúng với những hạt nhẹ ở nhiệt độ rất thấp, nơi vật lí lượng tử lên tiếng.

Đun nóng chất khí, và đường cong thấp xuống, rộng ra (@fig:stt-temperatures). Diện tích bên dưới vẫn bằng 1, vì phân tử nào cũng phải có một tốc độ nào đó.

::: figure fig:stt-temperatures {fig=t1-14-temperatures width=0.9}
Phân bố tốc độ trong khí nitơ ở 100, 300 và \qty{1000}{K}. Diện tích dưới mỗi đường đều bằng 1. Các chấm đánh dấu tốc độ dễ gặp nhất: 244, 422 và \qty{770}{m/s}.
:::

## Ba tốc độ

Đường cong nghiêng về một bên, nên có không chỉ một tốc độ tiêu biểu.

::: derivation der:stt-three-speeds (Tốc độ dễ gặp nhất, tốc độ trung bình và tốc độ căn quân phương)
*Dễ gặp nhất.* Ở đỉnh, độ dốc của $v^2e^{-av^2}$ bằng không, với $a = m/(2k_\mathrm{B}T)$. Độ dốc ấy là $2v(1 - av^2)e^{-av^2}$, nên $v = 1/\sqrt a$.

*Trung bình.* Giá trị trung bình là $\int_0^\infty v f(v)\,\mathrm{d}v = 4\pi(a/\pi)^{3/2}\int_0^\infty v^3e^{-av^2}\,\mathrm{d}v$. Tích phân cuối bằng $1/(2a^2)$, tính từng phần sau khi đặt $w = v^2$. Khi đó giá trị trung bình là $2/\sqrt{\pi a}$.

*Căn quân phương.* Từ @eq:gas-mean-energy ta đã có $\overline{v^2} = 3k_\mathrm{B}T/m$. Gộp lại,
$$ v_\mathrm{p} = \sqrt{\frac{2k_\mathrm{B}T}{m}} , \qquad \bar{v} = \sqrt{\frac{8k_\mathrm{B}T}{\pi m}} , \qquad v_\mathrm{rms} = \sqrt{\frac{3k_\mathrm{B}T}{m}} . $$ {#eq:stt-three-speeds}
:::

Chúng có tỉ số cố định $1 : 1{,}128 : 1{,}225$, với mọi chất khí và mọi nhiệt độ. Số ít phân tử nhanh kéo giá trị trung bình lên quá đỉnh, và phép bình phương còn tính chúng nặng hơn nữa. Tốc độ trung bình thấp hơn $v_\mathrm{rms}$ 8 %, như Chương 2 đã hứa.

::: example ex:stt-nitrogen (Nitơ ở 300 K)
Tìm ba tốc độ của nitơ, $M = \qty{28.01}{g/mol}$, ở \qty{300}{K}.

*Giải.* Với $k_\mathrm{B}/m = R/M$,
$$ v_\mathrm{p} = \sqrt{\frac{2 \times 8.314 \times 300}{0.02801}} = \qty{422}{m/s} . $$
Khi đó $\bar{v} = 1{,}128 \times 422 = \qty{476}{m/s}$ và $v_\mathrm{rms} = 1{,}225 \times 422 = \qty{517}{m/s}$.

*Kiểm tra.* Giá trị cuối đúng là kết quả của @ex:gas-rms-nitrogen. Ở @fig:stt-temperatures, đỉnh của đường ở giữa nằm tại \qty{422}{m/s}.
:::

## Bao nhiêu phân tử nhanh hơn?

Tỉ lệ các phân tử nhanh hơn một tốc độ $v$ là diện tích dưới đường cong ở bên phải $v$. Nó chỉ phụ thuộc vào tỉ số $u = v/v_\mathrm{p}$:
$$ F(u) = \operatorname{erfc}(u) + \frac{2u}{\sqrt\pi}\,e^{-u^2} . $$ {#eq:stt-tail}
Ở đây $\operatorname{erfc}$ là một trừ đi hàm sai số, mà chương trình tính toán nào cũng có. @exr:stt-tail-derive dẫn ra công thức này. Bảng sau cho những gì ta cần.

| $v/v_\mathrm{p}$ | 0,5 | 1 | 1,5 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| tỉ lệ nhanh hơn | 0,919 | 0,572 | 0,212 | 0,046 | $4{,}4 \times 10^{-4}$ | $5{,}2 \times 10^{-7}$ | $8{,}0 \times 10^{-11}$ |

Hơn một nửa số phân tử nhanh hơn tốc độ dễ gặp nhất. Khoảng một phần 20 nhanh gấp đôi. Rồi các con số tụt xuống, càng lúc càng nhanh, vì bình phương của tốc độ đứng trong số mũ (@fig:stt-tail).

::: figure fig:stt-tail {fig=t1-14-tail width=1}
(a) Tốc độ của hiđrô và nitơ ở \qty{390}{K}, gần giữa trưa trên Mặt Trăng. Đường đứt nét là tốc độ thoát của Mặt Trăng. (b) Tỉ lệ các phân tử nhanh hơn một tốc độ, theo thang luỹ thừa của mười. Các chấm là hiđrô và nitơ trên Mặt Trăng, và nguyên tử hiđrô ở rất cao trên Trái Đất.
:::

::: example ex:stt-moon (Hiđrô trên Mặt Trăng)
Xích đạo của Mặt Trăng lên tới khoảng \qty{390}{K} gần giữa trưa [@williams2017moon], và tốc độ thoát là \qty{2.38}{km/s} (@ex:escape-earth-moon). Bao nhiêu phần phân tử hiđrô ở đó đủ nhanh để thoát đi? Với phân tử nitơ thì bao nhiêu phần?

*Giải.* Với hiđrô, $M = \qty{2.016}{g/mol}$, ta có $v_\mathrm{p} = \sqrt{2 \times 8{,}314 \times 390/0{,}002016} = \qty{1794}{m/s}$. Vậy $u = 2380/1794 = 1{,}33$, và @eq:stt-tail cho $F = 0{,}32$. Với nitơ, $v_\mathrm{p} = \qty{481}{m/s}$ và $u = 4{,}95$, cho $F = 1{,}3 \times 10^{-10}$.

*Kiểm tra.* Cả hai khớp với bảng: 1,33 nằm giữa 1 và 1,5, còn 4,95 ngay dưới 5.
:::

Cứ ba phân tử hiđrô thì một phân tử đủ nhanh để ra đi, và lần nảy kế tiếp khỏi mặt đất nóng lại tạo ra một phần ba mới. Mặt Trăng không giữ được hiđrô. Với nitơ, tỉ lệ ấy nhỏ xíu, nhưng không bằng không, và mỗi lần nảy cho phân tử một tốc độ mới và một cơ hội mới. Nhiệt cũng không phải kẻ trộm duy nhất. Ánh sáng Mặt Trời làm vỡ các phân tử, và luồng gió hạt từ Mặt Trời cuốn chúng đi.

Bây giờ tới lời hứa của Chương 2. Ở rất cao trên Trái Đất, chất khí có nhiệt độ khoảng \qty{1000}{K}, và muốn thoát đi phải có \qty{11.2}{km/s}. Ở đó, nguyên tử hiđrô có $v_\mathrm{p} = \qty{4.06}{km/s}$, nên $u = 2{,}76$. Tỉ lệ là 0,0016, tức một nguyên tử trong 600, và hiđrô cứ thế rò đi. Phân tử nitơ có $u = 14{,}5$ và tỉ lệ cỡ $10^{-91}$. Trái Đất không có đủ phân tử để có lấy một phân tử nhanh như thế. Tốc độ tiêu biểu của hai chất khí chỉ khác nhau 5 lần. Ở phần đuôi của đường cong, chừng ấy khác biệt quyết định ra đi hay ở lại mãi.

Cũng phần đuôi ấy chi phối nhiều chuyện quanh bạn. Một vũng nước khô đi ở nhiệt độ thấp hơn điểm sôi rất nhiều, vì có một số ít phân tử đủ nhanh để rời nó. Chúng mang năng lượng đi theo, nên vũng nước lạnh đi. Nhiều phản ứng hoá học cần một cú va mạnh hơn cú va trung bình rất nhiều. Đun nóng chất khí thêm \qty{10}{K} từ \qty{300}{K}, và mọi tốc độ tăng chưa tới 2 %. Nhưng số phân tử nhanh hơn $4v_\mathrm{p}$ tăng 65 %.

::: check chk:stt-maxwell-boltzmann
1. Tìm tốc độ dễ gặp nhất và tốc độ trung bình của ôxi, $M = \qty{32.00}{g/mol}$, ở \qty{300}{K}.
2. Vì sao $f(v)$ bằng không ở $v = 0$, dù thừa số Boltzmann lớn nhất ở đó?
3. Nhiệt độ của một chất khí tăng từ 300 lên \qty{1200}{K}. Vị trí, chiều cao và diện tích của đường cong thay đổi thế nào?
4. Bao nhiêu phần phân tử nitơ ở \qty{300}{K} nhanh hơn \qty{844}{m/s}? Và bao nhiêu phần chậm hơn \qty{211}{m/s}?
5. Hiđrô và nitơ có cùng nhiệt độ. Đường cong của khí nào có đỉnh cao hơn, và vì sao?
:::
