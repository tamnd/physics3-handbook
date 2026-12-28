---
title: Bài tập
source: content/Q2-quantum-mechanics/04-the-harmonic-oscillator/exercises.md
source_hash: "014aa5b0"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương. Các số cần dùng: $\qty{1}{u} = \qty{1.6605e-27}{kg}$, $\hbar^2/m_\mathrm{e} = \qty{0.0762}{eV.nm^2}$, và $k_\mathrm{B} \times \qty{300}{K} = \qty{0.02585}{eV}$. Số sóng $\qty{1000}{cm^{-1}}$ ứng với photon $\qty{0.1240}{eV}$.

## Cực tiểu là một lò xo

::: exercise exr:qho-gases (Ba chất khí, ba liên kết) {level=1 kind=computation}
Dao động nhỏ của ba phân tử có các số sóng 2359 với $\mathrm{N_2}$, 1580 với $\mathrm{O_2}$ và $\qty{917}{cm^{-1}}$ với $\mathrm{F_2}$. Mỗi nguyên tử có khối lượng lần lượt là 14,003; 15,995 và $\qty{18.998}{u}$. (a) Tìm độ cứng của ba liên kết. (b) Các nhà hoá học vẽ ba vạch giữa hai nguyên tử của $\mathrm{N_2}$, hai vạch ở $\mathrm{O_2}$ và một vạch ở $\mathrm{F_2}$. Các con số có hợp với cách vẽ ấy không? (c) Bạn có thấy được các dao động này trong ánh sáng hồng ngoại đã đi qua khí không?
:::

::: exercise exr:qho-read (Đọc lò xo từ một đường cong) {level=2 kind=data}
@fig:qho-ex-well vẽ thế năng của hiđrô clorua ở gần độ dài liên kết. Các khối lượng là 1,008 và $\qty{34.969}{u}$. (a) Đọc $U$ tại $x = \qty{-10}{pm}$ và tại $x = \qty{10}{pm}$. Vì sao chúng không bằng nhau? (b) Lấy trung bình của hai giá trị rồi tìm độ cứng. Vì sao trung bình tốt hơn từng giá trị? (c) Tìm số sóng của dao động nhỏ. Giá trị đo được là $\qty{2991}{cm^{-1}}$. (d) Dùng $\pm\qty{5}{pm}$ thì kết quả có tốt hơn không?
:::

::: figure fig:qho-ex-well {fig=q2-04-ex-well width=0.85}
Thế năng của hiđrô clorua ở gần cực tiểu, dùng cho @exr:qho-read.
:::

::: exercise exr:qho-morse (Một công thức cho cả cái giếng) {level=2 kind=derivation}
Một mô hình tốt cho giếng của phân tử là $U = D\,\bigl(1 - e^{-bx}\bigr)^2$, với độ sâu $D$ và một hằng số $b$. (a) $U$ bằng bao nhiêu tại $x = 0$ và ở xa? (b) Khai triển hàm mũ với $x$ nhỏ. Chứng minh rằng $k = 2Db^2$. (c) Chứng minh rằng số hạng tiếp theo bằng $-bx$ nhân với số hạng thứ nhất. (d) Cacbon monoxit có $k = \qty{1902}{N/m}$ và $D = \qty{11.2}{eV}$. Tìm $b$, và tìm $x$ mà tại đó parabol sai 10 %.
:::

## Phương trình không còn đơn vị

::: exercise exr:qho-ion (Một ion trong bẫy) {level=1 kind=computation}
Một ion canxi $\qty{40.0}{u}$ dao động trong một bẫy điện với $\omega/2\pi = \qty{1.0}{MHz}$. (a) Tìm $x_0$ và độ tản mạn $\Delta x$ của trạng thái thấp nhất. (b) Tìm $\hbar\omega$ theo electronvôn. (c) Ở nhiệt độ nào thì $k_\mathrm{B}T$ bằng $\hbar\omega$? (d) Bạn muốn độ tản mạn còn một nửa. Phải đổi tần số của bẫy thế nào?
:::

::: exercise exr:qho-field (Lò xo bị kéo) {level=2 kind=derivation}
Một lực không đổi $F$ kéo một hạt trên lò xo, nên thế năng của hạt là $\frac12m\omega^2x^2 - Fx$. (a) Viết nó lại thành một parabol có đáy ở vị trí mới $d$ và ở một độ cao mới. (b) Các mức là gì, và các hàm sóng là gì? Bây giờ hạt hấp thụ ánh sáng nào? (c) @fig:qho-ex-field vẽ một ví dụ. Đọc $d$ và độ dịch của các mức, rồi tìm $F$ theo đơn vị $\hbar\omega/x_0$. (d) Một điện trường lạc $\qty{1.0}{V/m}$ tác dụng lên ion của @exr:qho-ion. Nó làm ion dịch đi bao xa? So với $x_0$.
:::

::: figure fig:qho-ex-field {fig=q2-04-ex-field width=0.85}
Thế năng và ba mức thấp nhất, khi không có lực (đường đứt nét) và khi có một lực không đổi (đường liền), dùng cho @exr:qho-field.
:::

::: exercise exr:qho-quartic (Cái bát có đáy phẳng) {level=3 kind=derivation}
Một hạt có thế năng $U = \beta x^4$. Ở gần cực tiểu không có parabol nào. (a) Lấy một hàm Gauss có độ tản mạn $s$. Trung bình của $x^4$ ở trạng thái ấy là $3s^4$. Viết năng lượng trung bình của nó. (b) Tìm $s$ cho năng lượng trung bình thấp nhất, và tìm năng lượng ấy. (c) Đo năng lượng theo $(\hbar^2/2m)^{2/3}\beta^{1/3}$. Mức thấp nhất chính xác là 1,060. Giá trị của bạn tốt đến đâu? Nó quá cao hay quá thấp, và có thể ngược lại không? (d) Làm như thế với lò xo. Vì sao ở đó kết quả là chính xác?
:::

## Một chuỗi bắt buộc phải kết thúc

::: exercise exr:qho-by-hand (Hai trạng thái tính bằng tay) {level=1 kind=computation}
Dùng @eq:qho-recursion. (a) Tìm đa thức $g$ với $\varepsilon = \frac72$, bắt đầu từ $a_1 = 1$. (b) Tìm nó với $\varepsilon = \frac92$, bắt đầu từ $a_0 = 1$. (c) So cả hai với @tbl:qho-hermite. (d) Các nút ở đâu?
:::

::: exercise exr:qho-shots (Quá thấp hay quá cao) {level=2 kind=data}
@fig:qho-ex-shots vẽ ba nghiệm của @eq:qho-unitless với ba năng lượng nằm sát nhau. Cả ba bắt đầu ở độ cao 1 với độ dốc 0. Hình chỉ vẽ nửa bên phải. (a) Đường nào thuộc về một mức? (b) Cả trạng thái ấy có bao nhiêu nút? Tìm năng lượng của nó. (c) Trong hai đường còn lại, đường nào có quá ít năng lượng? Nêu lí do mà không dùng công thức. (d) Với đường cong ở hình (c), $\varepsilon$ nằm giữa hai giá trị nào?
:::

::: figure fig:qho-ex-shots {fig=q2-04-ex-shots width=1}
Ba lần thử với ba năng lượng, dùng cho @exr:qho-shots.
:::

::: exercise exr:qho-half (Lò xo có một bức vách) {level=2 kind=derivation}
Một vách cứng đứng tại $x = 0$. Với $x > 0$, hạt chịu tác dụng của lò xo, $U = \frac12m\omega^2x^2$. (a) Những trạng thái nào của cả lò xo cũng là nghiệm của bài toán này? (b) Viết ra các mức. Các bậc lớn bao nhiêu? (c) Bạn phải đổi gì trong hệ số chuẩn hoá? (d) Một quả bóng nảy lại từ vách và chỉ dao động ở một phía. Tìm tần số của nó, và so với bậc năng lượng.
:::

::: exercise exr:qho-power (Từ góc nhọn đến chiếc hộp) {level=3 kind=derivation}
Một hạt chuyển động trong $U = C|x|^p$ với $p > 0$. (a) Khoảng cách tới điểm quay lui và động lượng lớn nhất tăng theo $E$ thế nào? (b) Đếm số nửa bước sóng như ở @sec:qho-series. Chứng minh rằng các mức cao tăng theo $E \propto n^{2p/(p + 2)}$. (c) Thử lại với lò xo và với hộp, tức là trường hợp $p$ lớn vô hạn. (d) Với $p$ nào thì các bậc thấp dần? Các bậc của phân tử thấp dần. Điều đó nói gì về hình dạng cái giếng của nó?
:::

## Các trạng thái và chiếc lò xo

::: exercise exr:qho-peaks (Nên tìm ở đâu) {level=1 kind=computation}
(a) Hạt ở trạng thái $n = 1$ thường được tìm thấy nhất ở những chỗ nào? Các điểm quay lui của nó ở đâu? (b) Trả lời như thế với $n = 2$. Các bướu ngoài của mật độ cao hơn bướu giữa bao nhiêu? (c) Khi $n$ lớn, bướu ngoài cùng nằm sát điểm quay lui. Vì sao nó không bao giờ nằm ở phía ngoài?
:::

::: exercise exr:qho-density (Trạng thái nào đây?) {level=2 kind=data}
@fig:qho-ex-density vẽ mật độ của một ion canxi $\qty{40.0}{u}$ trong bẫy. (a) Đó là trạng thái nào? (b) Các nút của $H_3$ ở tại $\xi = 0$ và $\pm\sqrt{3/2}$. Tìm $x_0$ từ đồ thị. (c) Tìm tần số của bẫy. (d) Tìm năng lượng của ion theo electronvôn, và các điểm quay lui của nó. (e) Một ion thứ hai trong cùng cái bẫy có mật độ với một bướu. Từ giữa đến chỗ mật độ còn $1/e$, bướu ấy rộng bao nhiêu?
:::

::: figure fig:qho-ex-density {fig=q2-04-ex-density width=0.85}
Mật độ của một ion trong bẫy, dùng cho @exr:qho-density.
:::

::: exercise exr:qho-tail (Lại ra ngoài điểm quay lui) {level=2 kind=derivation}
Hạt ở trạng thái $n = 1$. (a) Chứng minh rằng $\psi_1^2\,\mathrm{d}x = \frac{2}{\sqrt\pi}\,\xi^2e^{-\xi^2}\,\mathrm{d}\xi$. (b) Tích phân từng phần, và chứng minh rằng xác suất tìm thấy nó ở ngoài hai điểm quay lui là $1 - \operatorname{erf}\sqrt3 + 2\sqrt{3/\pi}\;e^{-3}$. (c) Tìm con số ấy, với $\operatorname{erf}\sqrt3 = 0{,}98569$. (d) Nó nhỏ hơn so với $n = 0$. Thế nhưng trong hai hạt, hạt nào được tìm thấy ở xa điểm giữa hơn?
:::

::: exercise exr:qho-sum (Dao động nhỏ nhất) {level=2 kind=derivation}
Một hạt bắt đầu ở $\Psi = (\psi_0 + \psi_1)/\sqrt2$. (a) Chứng minh rằng $\psi_1 = \sqrt2\,\xi\,\psi_0$. (b) Chứng minh rằng vị trí trung bình là $\langle x\rangle = \frac{x_0}{\sqrt2}\cos\omega t$. (c) Tìm năng lượng trung bình. Một quả bóng có năng lượng này sẽ dao động ra xa bao nhiêu? (d) Bây giờ lấy $(\psi_0 + \psi_2)/\sqrt2$. Vị trí trung bình của nó có dao động không? Mật độ của nó làm gì, và mấy lần trong một chu kì của quả bóng?
:::

::: exercise exr:qho-warm (Khí ấm) {level=1 kind=computation}
Trong một chất khí ấm, từ một mức lên mức tiếp theo, số phân tử giảm theo thừa số $e^{-\Delta E/(k_\mathrm{B}T)}$. (a) Tìm thừa số này ở $\qty{300}{K}$ cho cacbon monoxit, có bậc $\qty{2143}{cm^{-1}}$. (b) Ở nhiệt độ nào nó lên đến 1 %? (c) Iot có bậc $\qty{214}{cm^{-1}}$. Tìm thừa số của nó ở $\qty{300}{K}$, và phần số phân tử ở trạng thái thấp nhất. (d) Trong hai chất khí, chất nào có nhiều hơn một dải kiểu như @fig:qho-opening?
:::

## Chiếc thang

::: exercise exr:qho-rungs (Tự tay bước lên bước xuống) {level=1 kind=computation}
Chỉ dùng @eq:qho-roots. (a) $\hat{a}\,\psi_9$ và $\hat{a}^\dagger\psi_{15}$ là gì? (b) $\hat{a}\,\hat{a}\,\psi_3$ và $\hat{a}\,\hat{a}\,\hat{a}\,\psi_2$ là gì? (c) $\hat{a}^\dagger\hat{a}\,\psi_4$ và $\hat{a}\,\hat{a}^\dagger\,\psi_4$ là gì? Hiệu của chúng có khớp với @eq:qho-order không? (d) Một hạt trên lò xo có năng lượng $\frac{27}{2}\hbar\omega$. Nó ở trên mức thấp nhất bao nhiêu bậc, và $\hat{a}$ nhân trạng thái của nó với thừa số nào?
:::

::: exercise exr:qho-order (Thứ tự có ý nghĩa) {level=2 kind=derivation}
(a) Chứng tỏ rằng $\hat{H} = \hbar\omega\,(\hat{a}\,\hat{a}^\dagger - \frac12)$. Vì sao bây giờ trước $\frac12$ lại là dấu trừ? Hãy thử công thức này với $\psi_0$. (b) Nhân $(\hat{a} + \hat{a}^\dagger)(\hat{a} + \hat{a}^\dagger)$ ra, và để ý đến thứ tự. (c) Những số hạng nào của (b) cho một giá trị kì vọng khác không trong $\psi_n$? Hãy tìm lại $\langle x^2\rangle$. (d) Chứng tỏ rằng $\hat{a}\,(\hat{a}^\dagger)^2 - (\hat{a}^\dagger)^2\,\hat{a} = 2\hat{a}^\dagger$.
:::

## Giá trị kì vọng và ánh sáng

::: exercise exr:qho-shake (Liên kết rung mạnh đến đâu) {level=1 kind=computation}
Hiđrô, $\mathrm{H_2}$, có khối lượng rút gọn $\qty{0.504}{u}$, và dao động nhỏ của nó có số sóng $\qty{4401}{cm^{-1}}$. Liên kết của nó dài $\qty{74.1}{pm}$. (a) Tìm $x_0$. (b) Tìm độ tản mạn của độ dài liên kết ở trạng thái thấp nhất và ở trạng thái $n = 1$. Đó là bao nhiêu phần của liên kết? (c) Tìm độ tản mạn của tốc độ tương đối giữa hai nguyên tử ở trạng thái thấp nhất. (d) So sánh với cacbon monoxit. Sự khác biệt chủ yếu do lò xo mềm hơn hay do khối lượng nhỏ hơn?
:::

::: exercise exr:qho-crooked (Một lực đẩy không thẳng) {level=2 kind=derivation}
Ở một phân tử thật, điện tích ở hai đầu không tăng đều theo $x$. Khi đó ánh sáng đẩy theo $x + cx^2$, với $c$ nhỏ. (a) Viết $x^2\,\psi_0$ thành một tổng các trạng thái. (b) Từ trạng thái thấp nhất, điều này cho phép thêm bước nào? (c) Độ mạnh của một bước tỉ lệ với bình phương thừa số của nó. Chứng tỏ rằng bước mới yếu hơn bước từ 0 lên 1, và tỉ số của hai độ mạnh vào khoảng $c^2x_0^2$. (d) $cx_0$ phải lớn bao nhiêu thì bước mới yếu hơn 130 lần? Với cacbon monoxit thật, câu chuyện chưa hết ở đó. Còn điều gì nữa làm cho dải từ 0 lên 2 xuất hiện được?
:::

## Trạng thái biết dao động

::: exercise exr:qho-weights (Đọc dao động từ các bậc) {level=2 kind=data}
Một ion canxi có $x_0 = \qty{15.9}{nm}$ đang ở trạng thái thấp nhất. Rồi cái bẫy của nó bất chợt bị dời sang bên một đoạn $d$, nhanh đến mức ion chưa kịp làm gì. @fig:qho-ex-weights cho thấy một phép đo tìm thấy mỗi mức thường xuyên đến đâu. (a) So sánh cột $n = 0$ với cột $n = 1$, và tìm $\bar{n}$ từ @eq:qho-poisson. (b) Kiểm tra giá trị ấy bằng các cột 2 và 3. (c) Cái bẫy đã bị dời đi bao xa? (d) Các cột thay đổi thế nào nếu nó bị dời xa gấp đôi?
:::

::: figure fig:qho-ex-weights {fig=q2-04-ex-weights width=0.85}
Xác suất của các mức của một ion, dùng cho @exr:qho-weights.
:::

::: exercise exr:qho-breathing (Bó sóng biết thở) {level=3 kind=derivation}
Trên một lò xo, một bó sóng xuất phát từ trạng thái nghỉ, với tâm ở $x = 0$. Hàm sóng của nó là một hàm Gauss thực có độ tản mạn $s$. (a) Viết nó thành một tổng các trạng thái. Chứng tỏ rằng $\langle x^2\rangle$ chỉ có thể gồm một hằng số và các số hạng dao động với $2\omega$. (b) Lúc đầu hàm sóng là thực. Chứng tỏ rằng khi đó $\langle x^2\rangle = A + B\cos2\omega t$. (c) Tìm $A$ từ năng lượng và $B$ từ lúc đầu, rồi suy ra @eq:qho-breathing. (d) Công thức trở thành gì nếu lò xo bị bỏ đi, tức là $\omega$ tiến đến không? (e) Một ion có $x_0 = \qty{15.9}{nm}$ xuất phát với một nửa độ tản mạn của trạng thái thấp nhất. Nó rộng nhất là bao nhiêu, và vào lúc nào?
:::

## Phân tử thật

::: exercise exr:qho-oxygen (Phân tử nặng còn lại) {level=1 kind=computation}
Cứ 500 phân tử cacbon monoxit thì có một phân tử mà nguyên tử oxi có khối lượng $\qty{17.999}{u}$ chứ không phải $\qty{15.995}{u}$. (a) Tìm khối lượng rút gọn và thừa số $\rho$ của tần số. (b) Đoán bậc thứ nhất như trong @ex:qho-isotope. (c) Trong hai thay đổi, cái nào làm dải lệch nhiều hơn: thêm một neutron vào cacbon, hay thêm hai neutron vào oxi? Nêu lí do.
:::

::: exercise exr:qho-chloride (Hai dải của hiđrô clorua) {level=2 kind=computation}
Hiđrô clorua nhận ánh sáng hồng ngoại ở $\qty{2886}{cm^{-1}}$ và, yếu hơn nhiều, ở $\qty{5668}{cm^{-1}}$. Đó là các bước từ 0 lên 1 và từ 0 lên 2 [@huber1979]. (a) Từ hai con số này, tìm $\chi\,\hbar\omega$ viết theo số sóng. (b) Tìm $\hbar\omega$ và $\chi$. (c) Đoán độ sâu của giếng bằng @eq:qho-depth. (d) Giá trị đo được là $\qty{4.62}{eV}$. Với cacbon monoxit, mô hình tốt hơn nhiều. Ở mỗi trường hợp, số liệu trải ra trên phần nào của chiếc thang?
:::

::: exercise exr:qho-area (Diện tích dưới các bậc) {level=3 kind=derivation}
Hãy vẽ các bậc của một phân tử theo $n + 1$, như trong @fig:qho-morse. (a) Vì sao tổng của mọi bậc là năng lượng đưa phân tử từ trạng thái thấp nhất đến chỗ hết của chiếc thang? (b) Lấy đường thẳng của @eq:qho-shrink. Chứng tỏ rằng tam giác ở dưới nó có diện tích $\hbar\omega/(4\chi)$. (c) Tổng của các bậc nhỏ hơn tam giác một chút. Ở bên trái thiếu dải nào, và năng lượng của dải ấy có nghĩa gì? (d) Với hiđrô, công thức cho $\qty{4.95}{eV}$, còn độ sâu đo được là $\qty{4.75}{eV}$. Điều này cho bạn biết gì về các bậc trên cao của phân tử thật?
:::
