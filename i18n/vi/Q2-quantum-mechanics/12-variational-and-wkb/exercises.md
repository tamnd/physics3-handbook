---
title: Bài tập
source: content/Q2-quantum-mechanics/12-variational-and-wkb/exercises.md
source_hash: "54ee89ae"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, bài tập mức 2 nối hai hay ba ý. Bài tập mức 3 cần một cách làm do bạn tự nghĩ ra. Lời giải ở cuối chương. Mọi hình của bài tập đều là hình tính được. Với một electron, hãy dùng $\hbar^2/2m = \qty{0.0381}{eV.nm^2}$. Khi $E - U$ tính bằng electronvôn, số sóng là $\qty{5.123}{nm^{-1}} \times \sqrt{E - U}$.

## Các lời đoán

::: exercise exr:vwk-trapezoid (Một cái hộp và những mái bằng) {level=2 kind=derivation}
@fig:vwk-ex-well cho thấy ba lời đoán cho trạng thái cơ bản của một cái hộp có chiều dài $L$. Mỗi lời đoán tăng đều trên độ rộng $wL$ ở cả hai vách, và bằng phẳng ở giữa. (a) Lời đoán nào có năng lượng trung bình cao nhất? Hãy trả lời từ hình vẽ, bằng một câu. (b) Hãy chứng tỏ rằng năng lượng trung bình là
$$ \langle E\rangle = \frac{\hbar^2}{2mL^2}\,\frac{2}{w\,(1 - \frac43w)} . $$
(c) $w$ nào tốt nhất, và năng lượng của nó cao hơn giá trị đúng bao nhiêu phần trăm? (d) Cái lều với $w = \frac12$ có năng lượng $1{,}216\,E_1$. Giá trị $w$ nào khác cho cùng năng lượng ấy?
:::

::: figure fig:vwk-ex-well {fig=q2-12-ex-well width=0.9}
Ba lời đoán cho một cái hộp, với $w = 0{,}10$, 0,25 và 0,50. Tất cả đều đã chuẩn hoá. Dùng cho @exr:vwk-trapezoid.
:::

::: exercise exr:vwk-spring (Một cái lều cho lò xo) {level=2 kind=derivation}
Lấy lời đoán $\phi = e^{-\kappa|x|}$ cho trạng thái cơ bản của dao động tử ở Chương 4. (a) Hãy chứng tỏ rằng động năng là $\hbar^2\kappa^2/2m$. (b) Hãy chứng tỏ rằng $\langle x^2\rangle = 1/(2\kappa^2)$, rồi tìm năng lượng trung bình. (c) Tìm $\kappa$ tốt nhất và năng lượng thấp nhất. So nó với $\frac12\hbar\omega$. (d) Lời đoán này kém ở những chỗ nào? (e) Họ hàm $e^{-ax^2}$ sẽ cho năng lượng nào, và vì sao bạn không cần tính?
:::

::: exercise exr:vwk-odd (Mức thứ hai) {level=2 kind=computation}
Bạn tìm mức thứ hai của một cái hộp có chiều dài $L$. Lời đoán là $\phi = x(L - x)(L - 2x)$. (a) Vì sao năng lượng của nó không thể nằm dưới $E_2$? (b) Tính năng lượng trung bình của nó, và so với $E_2$. (c) Một người bạn lấy $\phi = x^2(L - x)$ cho mức thứ hai, rồi thêm các số tự do để làm cho năng lượng thấp nhất có thể. Bạn ấy tìm được mức nào?
:::

::: exercise exr:vwk-share (Sai bao nhiêu?) {level=1 kind=computation}
Hàm Gauss tốt nhất cho hiđrô có năng lượng $-\qty{11.55}{eV}$. Hai mức thấp nhất với $l = 0$ là $-13{,}61$ và $-\qty{3.40}{eV}$. (a) Theo @eq:vwk-share, phần sai của lời đoán lớn nhất có thể là bao nhiêu? (b) Một tích phân với trạng thái chính xác cho biết phần thật của trạng thái cơ bản, 0,957. Tìm năng lượng trung bình $E_\chi$ của phần sai. (c) Năng lượng này dương. Với electron, điều đó có nghĩa gì?
:::

## Nguyên tử và phân tử

::: exercise exr:vwk-ions (Bảy ion có hai electron) {level=2 kind=data}
Lấy heli, không bớt gì mà chỉ thêm proton: Li⁺, Be²⁺ và cứ thế cho đến O⁶⁺ đều có hai electron. @fig:vwk-ex-ions cho thấy @eq:vwk-best-charge lệch khỏi năng lượng đo được bao nhiêu. (a) Năng lượng đo được của heli và của O⁶⁺ là $-79{,}0$ và $-\qty{1610.7}{eV}$. Tính năng lượng của O⁶⁺ theo công thức, và sai số phần trăm của cả hai. (b) Từ heli đến oxi, năng lượng tăng lên 20 lần, nhưng các sai số đầu tiên gần như bằng nhau. Hãy giải thích bằng bậc hai của Chương 11: lực đẩy và khoảng cách giữa các mức thay đổi thế nào theo $Z$? (c) Từ cacbon trở đi, sai số rốt cuộc vẫn tăng. Các electron ở gần một hạt nhân có điện tích $Z$ chuyển động với tốc độ bằng $Z/137$ tốc độ ánh sáng. Điều gì đã bị bỏ qua?
:::

::: figure fig:vwk-ex-ions {fig=q2-12-ex-ions width=0.85}
Công thức với một điện tích tự do cho năng lượng cao hơn thực tế chừng này electronvôn, với các ion có hai electron và điện tích hạt nhân $Z$. Tính từ các năng lượng ion hoá trong bảng của NIST [@kramida2026]. Dùng cho @exr:vwk-ions.
:::

::: exercise exr:vwk-sun (Vì sao ánh sáng Mặt Trời bắt đầu từ chỗ ấy) {level=1 kind=computation}
Cần $\qty{0.754}{eV}$ để tách electron thứ hai ra khỏi ion H⁻. (a) Ánh sáng có bước sóng dài nhất bao nhiêu còn làm được điều này? (b) Ánh sáng lục có bước sóng $\qty{550}{nm}$. Electron được giải phóng nhận bao nhiêu động năng? (c) Lời đoán với hai điện tích cho $\qty{0.36}{eV}$. Từ đó suy ra giới hạn nào? Với ánh sáng nhìn thấy, lời đoán có đưa bạn đến một câu trả lời sai không?
:::

::: exercise exr:vwk-count (Đếm electron trong các orbital) {level=1 kind=data}
Bảng này cho ba phân tử [@huber1979].

| Phân tử | Độ dài (nm) | Năng lượng để phá vỡ (eV) |
| --- | --- | --- |
| $\mathrm{H_2^+}$ | 0.106 | 2.65 |
| $\mathrm{H_2}$ | 0.074 | 4.48 |
| $\mathrm{He_2^+}$ | 0.108 | 2.36 |

(a) Mỗi phân tử có bao nhiêu electron trong $\psi_+$ và trong $\psi_-$? (b) Lấy số electron trong $\psi_+$ trừ đi số electron trong $\psi_-$. Thứ tự của các liên kết có theo hiệu này không? (c) $\mathrm{H_2}$ có số electron liên kết gấp đôi $\mathrm{H_2^+}$, nhưng liên kết của nó không bền gấp đôi. Vì sao? (d) Bạn chờ đợi điều gì ở ion $\mathrm{H_2^-}$?
:::

::: exercise exr:vwk-stretch (Số tự do mà mọi lời đoán đều có) {level=3 kind=derivation}
Lấy một lời đoán bất kì cho một nguyên tử, với năng lượng trung bình $T$ của chuyển động và $U$ của mọi số hạng điện. Bây giờ hãy làm nó co lại: chia mọi độ dài của nó cho một số $s$. (a) Hãy chứng tỏ rằng động năng trở thành $s^2T$ và năng lượng điện trở thành $sU$. (b) Tìm $s$ tốt nhất và năng lượng thấp nhất. (c) Hãy chứng tỏ rằng sau bước này, năng lượng điện bằng đúng $-2$ lần động năng. Vậy điều này đúng với mọi lời đoán đã được co giãn theo cách tốt nhất, kể cả một lời đoán kém. (d) Thử lại với lời đoán đầu tiên cho heli, $\zeta = 2$. Nó có $T = \qty{108.8}{eV}$ và $U = -\qty{183.7}{eV}$. (e) Làm như thế với hàng thứ nhất dành cho $\psi_+$ trong @tbl:vwk-bond-parts. Điều gì xảy ra với khoảng cách giữa hai proton?
:::

## Những sóng có bước sóng thay đổi

::: exercise exr:vwk-read-wave (Đọc một sóng) {level=2 kind=data}
@fig:vwk-ex-wave cho thấy phần thực của sóng của một electron có $E = \qty{10.0}{eV}$ đang chạy sang phải. (a) Electron nhanh ở đâu, và chậm ở đâu? Hãy dùng hai dấu hiệu khác nhau. (b) Đo bước sóng ở gần đầu trái và ở gần đầu phải. Hãy đo vài sóng một lượt. Tìm động năng ở cả hai nơi, rồi tìm thế năng. (c) Độ cao của sóng phải tăng lên bao nhiêu lần? So với hình. (d) Thế năng thay đổi trong khoảng từ 3 đến $\qty{5}{nm}$. Kiểm tra @eq:vwk-slow ở đó, và cho biết có nhiều electron quay lại không.
:::

::: figure fig:vwk-ex-wave {fig=q2-12-ex-wave width=1}
Phần thực của một sóng tại một thời điểm. Dùng cho @exr:vwk-read-wave.
:::

::: exercise exr:vwk-ladders (Ba cái thang, ba thung lũng) {level=2 kind=data}
Một hạt nằm trong thung lũng $U = c\,|x|^k$ với $k$ dương. (a) Dùng @eq:vwk-rule, hãy chứng tỏ rằng các mức của nó tuân theo
$$ E_n \propto \left(n - \tfrac12\right)^{2k/(k + 2)} . $$
(b) @fig:vwk-ex-ladders cho các mức đầu tiên của ba thung lũng, với $k = 1$, 2 và 4. Cái thang nào thuộc về thung lũng nào? (c) Kiểm tra số mũ bằng các mức 3 và 5 của mỗi thang. (d) Bạn được gì khi $k$ rất lớn? Đó là thung lũng nào? (e) Thay $k = -1$ và so với hiđrô. Điều gì đúng, và điều gì không?
:::

::: figure fig:vwk-ex-ladders {fig=q2-12-ex-ladders width=0.9}
Các mức đầu tiên của ba thung lũng, tính từ đáy. Dùng cho @exr:vwk-ladders.
:::

::: exercise exr:vwk-average (Một số hạng nhỏ trong WKB) {level=3 kind=derivation}
Thêm một số hạng nhỏ và trơn tru $H'(x)$ vào một thung lũng có hai bức tường mềm. (a) Số bướu vẫn như cũ, nên tích phân trong @eq:vwk-rule cũng phải như cũ. Hãy chứng tỏ rằng mức dời đi
$$ \Delta E = \frac1T\oint H'\,\mathrm{d}t , $$
tức là trung bình của $H'$ theo *thời gian* của một chu kì $T$. (b) So điều này với bậc một của Chương 11 (@thm:ptb-first). Sóng WKB có mật độ như thế nào? (c) Áp dụng cho lò xo có số hạng nhỏ của @eq:ptb-quartic. Bạn cần trung bình của $\cos^4$ trong một chu kì, bằng $\frac38$. Hãy chứng tỏ rằng $\Delta E = \frac32\,b\,\hbar\omega\,(n + \frac12)^2$, nếu bạn đếm $n$ từ 0. (d) So kết quả này với @eq:ptb-quartic-first khi $n = 0$, 2 và 10.
:::

## Neutron trên gương

::: exercise exr:vwk-moon (Một neutron trên Mặt Trăng) {level=1 kind=computation}
Trên Mặt Trăng, $g$ là $\qty{1.62}{m/s^2}$. (a) Theo @eq:vwk-heights, lần nảy thấp nhất của một neutron ở đó cao bao nhiêu? (b) Tìm năng lượng của nó. (c) Ở đâu dễ thấy các mức hơn, trên Mặt Trăng hay trên Trái Đất? Hãy nghĩ đến cái khe và đến độ nhoè của năng lượng.
:::

::: exercise exr:vwk-room (Một khe chứa được bao nhiêu trạng thái?) {level=1 kind=estimation}
Dùng $h_n = \qty{16.5}{\micro m} \times (n - \frac14)^{2/3}$. (a) Có bao nhiêu trạng thái của neutron có độ cao dưới $\qty{30}{\micro m}$, khe rộng nhất của bài thực hành? (b) Bao nhiêu với một khe $\qty{1.0}{mm}$? (c) Bao nhiêu ở dưới $\qty{1}{m}$? (d) Ở $\qty{1}{m}$, độ cao của hai trạng thái kề nhau cách nhau bao nhiêu? Vì sao không ai nhận ra các mức của một neutron rơi từ trên bàn xuống?
:::

::: exercise exr:vwk-weigh (Cân một neutron bằng một âm) {level=2 kind=data}
Ở Grenoble, người ta đo được các bước nhảy từ mức 1 lên 3 và từ 1 lên 4 ở $464{,}8 \pm 1{,}3$ và $649{,}8 \pm \qty{1.8}{Hz}$ [@cronenberg2018]. (a) Hãy chứng tỏ rằng mọi tần số này tăng theo $g$ như $g^{2/3}$. (b) Với $g = \qty{9.805}{m/s^2}$, các mức chính xác cho 462,9 và $\qty{647.1}{Hz}$. Tìm $g$ từ mỗi âm trong hai âm đo được, kèm theo sai số. (c) Với cùng $g$ ấy, quy tắc WKB cho 465,0 và $\qty{649.4}{Hz}$. Dùng nó, bạn sẽ tìm được $g$ nào? (d) Kết quả ở câu (c) nằm gần hơn với $g$ thật của nơi ấy. Có phải vì thế mà ở đây WKB là lí thuyết tốt hơn không?
:::

::: exercise exr:vwk-which-state (Đây là trạng thái nào?) {level=2 kind=data}
@fig:vwk-ex-neutron cho biết có thể gặp một neutron ở đâu trên một tấm gương ở Trái Đất. (a) Đó là mức nào? (b) Tính độ cao $h_n$ của nó theo quy tắc, và đánh dấu nó trong hình. (c) Tìm tốc độ ở gương và bước sóng ở đó. So với khoảng cách giữa những điểm không đầu tiên trong hình. (d) Vì sao càng lên cao, các bướu càng rộng và càng cao?
:::

::: figure fig:vwk-ex-neutron {fig=q2-12-ex-neutron width=0.9}
Mật độ của một neutron trên gương theo độ cao. Dùng cho @exr:vwk-which-state.
:::

## Những quả đồi

::: exercise exr:vwk-hills (Xếp hạng ba quả đồi) {level=2 kind=data}
Các electron có $\qty{1.0}{eV}$ gặp ba quả đồi của @fig:vwk-ex-hills. Cả ba đều cao $\qty{3.0}{eV}$, và ở năng lượng của electron, cả ba đều rộng $\qty{0.80}{nm}$. (a) Hãy xếp hạng các tốc độ truyền qua trước khi tính bất cứ thứ gì. (b) Tính $G$ cho mỗi quả đồi. Với một sườn dốc thẳng, tích phân của căn bậc hai bằng $\frac23$ độ rộng nhân với giá trị lớn nhất. (c) Tìm các thừa số đứng trước và ba tốc độ truyền qua. (d) Máy tính tìm được $3{,}3 \times 10^{-5}$, $7{,}8 \times 10^{-4}$ và $5{,}6 \times 10^{-4}$. Quy tắc kém nhất với quả đồi nào, và vì sao?
:::

::: figure fig:vwk-ex-hills {fig=q2-12-ex-hills width=1}
Ba quả đồi. Đường đỏ là năng lượng của các electron. Dùng cho @exr:vwk-hills.
:::

::: exercise exr:vwk-tip (Dòng điện từ một mũi nhọn) {level=2 kind=computation}
Ở Chương 3, một điện trường mạnh kéo electron ra khỏi kim loại (@eq:tnl-field). Trong kim loại, những electron nhanh nhất có $\qty{7.0}{eV}$ tính từ đáy, và còn thiếu $\phi = \qty{4.5}{eV}$ để ra ngoài. (a) Bề mặt là loại mép nào, và đầu xa của rào thế là loại mép nào? Tìm thừa số đứng trước. (b) Tính $T$ trong điện trường 4,0 và $\qty{5.0}{V/nm}$. (c) Có người quên thừa số đứng trước, rồi suy ra điện trường từ một giá trị $T$ đo được ở gần $\qty{4}{V/nm}$. Sai số của điện trường lớn bao nhiêu? (d) Điều này nói gì về giá trị của thừa số đứng trước?
:::

::: exercise exr:vwk-nuclei (Một thừa số cho năm hạt nhân) {level=1 kind=data}
Năm hạt nhân của @tbl:tnl-alpha có thừa số $s$ của mép trong như sau: 1,40 với thori 232, 1,42 với urani 238 và 1,52 với radi 226. Poloni 210 có 1,59 và poloni 212 có 1,88. (a) Chia mỗi chu kì bán rã tính được cho $s$ của nó. Với những hạt nhân nào thì kết quả tốt lên? (b) Các chu kì bán rã đo được chênh nhau bao nhiêu bậc luỹ thừa của mười? $s$ chênh nhau bao nhiêu lần? (c) Vì sao quy tắc của Chương 3 chạy tốt như thế mà không cần thừa số này?
:::
