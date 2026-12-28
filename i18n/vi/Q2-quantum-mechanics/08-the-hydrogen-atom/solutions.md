---
title: Lời giải
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/solutions.md
source_hash: "f8057ab8"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:hyd-one-particle
1. Động năng tách thành một phần của khối tâm và một phần của khoảng cách (@eq:hyd-split). Lực hút chỉ phụ thuộc vào khoảng cách. Vậy hai phần không biết gì về nhau, và phần thứ hai là phương trình của một hạt.
2. Theo @eq:hyd-units, $a$ tỉ lệ với $\hbar^2$, nên nguyên tử lớn gấp 4 lần. Năng lượng tỉ lệ với $\hbar^2/a^2$, tức là với $1/\hbar^2$, nên nó còn một phần tư.
3. $\varepsilon = -\frac19$. Đáy bát phải nằm thấp hơn, nên $l(l + 1) < 9$. Điều này cho phép $l = 0$, 1 và 2, và loại bỏ 3 cùng mọi giá trị lớn hơn.
:::

::: answer chk:hyd-ends
1. $\kappa$ tỉ lệ với căn của năng lượng liên kết. Tỉ số hai năng lượng là 4, nên đuôi của trạng thái thứ hai dài gấp đôi.
2. Nó không có nút nào trên đường đi ra, mà trạng thái không có nút là trạng thái thấp nhất trong giếng của nó.
3. $1/b^2 = 2{,}25$ và $2/b = 3$. Tổng là $-0{,}75$ đơn vị, tức là $-\qty{10.2}{eV}$. Nó bị liên kết, nhưng đây không phải là trạng thái có năng lượng xác định.
:::

::: answer chk:hyd-series
1. $n - l - 1 = 2$ nút. Chuỗi có các luỹ thừa 0, 1 và 2.
2. Hệ số nhỏ thì chưa đủ. Chúng chỉ nhỏ dần theo kiểu các hệ số của $e^{2\kappa\rho}$, và ở xa thì hàm này thắng cái đuôi.
3. Với $n = 3$, số $l$ nhiều nhất là 2, mà f nghĩa là $l = 3$. Năng lượng ấy thuộc về 3s, 3p và 3d.
:::

::: answer chk:hyd-counting
1. $2 \times 25 = 50$ trạng thái. Với $l = 3$ thì có $2 \times 7 = 14$.
2. Không giếng nào. Cả ba lực đều hướng về tâm, và không hướng nào đặc biệt.
3. Nó không đúng hẳn là $1/r^2$. Có một hành tinh khác cũng kéo, hoặc ở gần tâm thì định luật của lực hơi khác đi.
:::

::: answer chk:hyd-radial
1. Hai số trả lời hai câu hỏi khác nhau. $|\psi|^2$ là xác suất cho mỗi đơn vị thể tích tại một điểm. $|u|^2$ là xác suất trong cả một lớp vỏ cho mỗi đơn vị độ dài, mà lớp vỏ có bán kính bằng không thì không có thể tích.
2. Với $l = 9$, nó là $\frac12(300 - 90)\,a = 105\,a$. Với $l = 0$, nó là $150\,a$, tức là xa gấp 1,43 lần.
3. 1s, rồi đến 2s. Cả hai có $l = 0$, nên không có quả đồi nào đứng trước proton.
:::

## Một hạt

::: answer exr:hyd-gravity
(b) $\qty{1.2e29}{m}$. (c) Lớn hơn một nghìn lần. (d) $\qty{2.6e-78}{eV}$.
:::

::: solution exr:hyd-gravity
(a) Tích $Gm_\mathrm{e}m_\mathrm{n}$, vì năng lượng của lực hút là $-Gm_\mathrm{e}m_\mathrm{n}/r$.

(b) $a = \hbar^2/(\mu\,Gm_\mathrm{e}m_\mathrm{n})$. Khối lượng $\mu$ gần bằng $m_\mathrm{e}$. Vậy
$$ a = \frac{(1.055 \times 10^{-34})^2}{6.67 \times 10^{-11} \times (9.11 \times 10^{-31})^2 \times 1.675 \times 10^{-27}}\;\mathrm{m} = \qty{1.2e29}{m} . $$

(c) Ánh sáng đã đi $1{,}3 \times 10^{10} \times \qty{9.5e15}{m} = \qty{1.2e26}{m}$. Nguyên tử sẽ lớn hơn quãng này một nghìn lần.

(d) $E_\mathrm{R} = Gm_\mathrm{e}m_\mathrm{n}/2a = \qty{4.2e-97}{J}$, tức là $\qty{2.6e-78}{eV}$. Tác động nào khác cũng mạnh hơn, nên không có nguyên tử nào như thế. Trong hiđrô, lực hút điện mạnh gấp $2 \times 10^{39}$ lần lực hấp dẫn. Ở đó bạn cứ yên tâm bỏ qua lực hấp dẫn.
:::

::: answer exr:hyd-shares
(b) 1/1837. (c) $\qty{7.4}{meV}$. (d) Mỗi hạt một nửa.
:::

::: solution exr:hyd-shares
(a) Cả nguyên tử không có động lượng, nên hai động lượng ngược chiều và lớn bằng nhau.

(b) Động năng là $p^2/2m$ với cùng một $p$. Vậy hai năng lượng có tỉ số $1/m_\mathrm{e}$ trên $1/m_\mathrm{p}$, và proton giữ phần $m_\mathrm{e}/(m_\mathrm{e} + m_\mathrm{p}) = 1/1837$.

(c) $\qty{13.6}{eV}/1837 = \qty{7.4}{meV}$. Tất cả phần còn lại thuộc về electron.

(d) Khối lượng bằng nhau thì mỗi hạt có một nửa.
:::

::: answer exr:hyd-whole-atom
(a) $\qty{0.18}{nm}$. (c) Không.
:::

::: solution exr:hyd-whole-atom
(a) Khối lượng là $M = \qty{1.674e-27}{kg}$. Vậy $\lambda = h/Mv = \qty{6.626e-34}{J.s}/(\qty{1.674e-27}{kg} \times \qty{2200}{m/s}) = \qty{0.18}{nm}$.

(b) Khoảng cách giữa hai nguyên tử cạnh nhau trong tinh thể là vài phần mười nanômét. Vậy các hàng nguyên tử trên bề mặt làm việc như một cách tử. Ngoài chùm phản xạ như từ gương, bạn chờ đợi những chùm ở các góc khác.

(c) Không. Thừa số của $X$ chỉ chứa $M$ chứ không chứa trạng thái bên trong. Nguyên tử bay như một sóng duy nhất, dù bên trong nó có chuyện gì.
:::

## Hai đầu

::: answer exr:hyd-kink
(a) $c = -1$. (d) Dốc gấp đôi. Nó cho biết điện tích của hạt nhân.
:::

::: solution exr:hyd-kink
(a) Với $u = \rho + c\rho^2$, đạo hàm bậc hai bắt đầu bằng $2c$. Ở vế kia, $-\frac2\rho\,u - \varepsilon u$ bắt đầu bằng $-2$. Số hạng chứa $\varepsilon$ có ít nhất một luỹ thừa của $\rho$. Vậy $2c = -2$ và $c = -1$.

(b) $\psi \propto u/\rho = 1 - \rho$ khi $\rho$ nhỏ. Năng lượng không xuất hiện. Trên bước nhỏ đầu tiên $\Delta\rho$, hàm giảm đi một phần bằng $\Delta\rho$.

(c) Với 2s, độ dốc tại không chia cho độ cao là $-\frac12$ từ dấu ngoặc và $-\frac12$ từ hàm mũ. Tổng là $-1$. Với 3s, nó là $-\frac23 - \frac13 = -1$.

(d) Lực hút lớn gấp đôi, $-4/\rho$ theo cùng đơn vị. Vậy $c = -2$, và chỗ gãy dốc gấp đôi. Trong một đám mây electron, mỗi hạt nhân tạo ra một chỗ gãy, và độ dốc ở đó cho biết điện tích của hạt nhân. Vậy các chỗ gãy cho biết hạt nhân nằm ở đâu và là của nguyên tố nào.
:::

::: answer exr:hyd-other-pulls
(a) A: $s = 1$. B: $s = \frac12$. C: $s = 3$. (b) A và B. (c) Với $s > 2$. (d) $b = s^{-1/(2-s)}$.
:::

::: solution exr:hyd-other-pulls
(a) Khi $b$ nhỏ, số mũ lớn hơn sẽ thắng. Với $s = 3$, ở đó lực hút thắng động năng, nên đường cong xuống âm vô cùng: đó là đường C. Với $s = 1$, giá trị thấp nhất là $-1$ tại $b = 1$: đường A. Với $s = \frac12$, tổng thấp nhất tại $b = 1{,}59$ với năng lượng $-1{,}19$, rồi ra xa thì tăng chậm: đường B.

(b) Trong các thế giới có $s = \frac12$ và $s = 1$. Ở đó có một kích thước tốt nhất.

(c) Với $s > 2$. Động năng tăng như $1/b^2$ và không theo kịp. Với $s = 2$ thì còn tuỳ lực hút mạnh đến đâu.

(d) Đạo hàm là $-2/b^3 + 2s/b^{s+1} = 0$, nên $b^{2 - s} = 1/s$ và $b = s^{-1/(2 - s)}$. Với $s = 1$, ta có $b = 1$. Với $s = \frac12$, ta có $2^{2/3} = 1{,}59$.
:::

::: hint exr:hyd-bell
Ba hướng như nhau chia đều động năng, và với một hướng thì bạn đã biết hình chuông từ dao động tử. Trong (b), bạn cần $\int_0^\infty\rho\,e^{-2\alpha\rho^2}\,\mathrm{d}\rho = 1/4\alpha$. Trong (c), hãy dùng $w = \sqrt\alpha$ làm biến.
:::

::: answer exr:hyd-bell
(c) $\alpha = 8/9\pi = 0{,}283$, $-\qty{11.5}{eV}$. (d) $\qty{2.1}{eV}$. (e) Không.
:::

::: solution exr:hyd-bell
(a) $\psi$ là tích của ba hình chuông $e^{-\alpha x^2}$. Với một hình chuông, trung bình của $-\partial^2/\partial x^2$ là $\alpha$. Bạn kiểm tra được bằng trạng thái thấp nhất của dao động tử, nơi $\alpha = \frac12$ và trung bình của $-\partial^2/\partial\xi^2$ là $\frac12$. Ba hướng cho $3\alpha$.

(b) Xác suất trong một lớp vỏ tỉ lệ với $\rho^2\,e^{-2\alpha\rho^2}$. Chuẩn là $\int\rho^2\,e^{-2\alpha\rho^2}\,\mathrm{d}\rho = \frac{1}{8\alpha}\sqrt{\frac{\pi}{2\alpha}}$. Trung bình của $1/\rho$ là $\frac{1}{4\alpha}$ chia cho số này, tức là $2\sqrt{2\alpha/\pi}$. Nhân với $-2$ thì được kết quả.

(c) Với $w = \sqrt\alpha$, năng lượng là $3w^2 - 4\sqrt{2/\pi}\,w$. Nó thấp nhất tại $w = \frac23\sqrt{2/\pi} = 0{,}532$, nên $\alpha = 8/9\pi = 0{,}283$. Ở đó năng lượng là $-8/3\pi = -0{,}849$, tức là $-\qty{11.5}{eV}$.

(d) Bạn lệch $\qty{2.1}{eV}$, hay 15 %. Hình chuông không có chỗ gãy ở proton, nên ở đó nó quá thấp. Còn ở xa thì nó giảm nhanh hơn $e^{-\rho}$ nhiều.

(e) Không. Trạng thái cơ bản là trạng thái thấp nhất. Mọi hàm khác là tổng của những trạng thái có năng lượng này hoặc cao hơn, nên năng lượng trung bình của nó không thể thấp hơn. Chương 12 biến điều này thành một phương pháp.
:::

## Chuỗi

::: answer exr:hyd-third-level
(b) 3s: 1,90 và 7,10. 3p: 6. (c) Dây xích không dừng lại.
:::

::: solution exr:hyd-third-level
(a) Với $l = 0$: $c_1 = 2\,(\frac13 - 1)/2 = -\frac23$, $c_2 = 2\,(\frac23 - 1)/6 \times c_1 = -\frac19 \times (-\frac23) = \frac{2}{27}$, và thừa số kế tiếp bằng không. Với $l = 1$: $c_1 = 2\,(\frac23 - 1)/4 = -\frac16$, rồi dây xích dừng. Với $l = 2$, thừa số đầu tiên đã bằng không. Vậy các chuỗi là $1 - \frac23\rho + \frac{2}{27}\rho^2$, $1 - \frac16\rho$ và 1.

(b) 3s: $\rho^2 - 9\rho + 13{,}5 = 0$ cho $\rho = 1{,}90$ và 7,10. 3p: $\rho = 6$.

(c) Thừa số đầu tiên là $2\,(\frac43 - 1)/8$, khác không, và các dấu ngoặc về sau còn lớn hơn. Dây xích không bao giờ dừng, và không có trạng thái nào.

(d) Chúng chính là các dấu ngoặc trong bảng.
:::

::: answer exr:hyd-which-energy
(a) 0, 1, 2, 2. (b) Dưới $-1$; giữa $-1$ và $-\frac14$; hai lần giữa $-\frac14$ và $-\frac19$. (c) Đường (d).
:::

::: solution exr:hyd-which-energy
(a) 0, 1, 2 và 2 nút.

(b) Mỗi lần năng lượng vượt qua một mức, đường cong có thêm một nút. Không có nút thì năng lượng ở dưới $-1$. Có một nút thì nó nằm giữa $-1$ và $-\frac14$. Có hai nút thì nó nằm giữa $-\frac14$ và $-\frac19$. Hai đường cuối đều thuộc loại này.

(c) Đường (d). Sau bướu cuối cùng, nó quay về gần sát trục, rồi mới chạy mất. Năng lượng càng gần một mức thì đường cong rời cái đuôi càng muộn. Bốn năng lượng là $-1{,}05$, $-0{,}6$, $-0{,}2$ và $-0{,}1112$, và số cuối cùng gần với $-\frac19 = -0{,}1111$.

(d) Có một nút thì chưa đủ. Đường cong phải quay về trục và ở lại đó. Đường (b) chạy mất ngay sau nút của nó, và nó thuộc về một năng lượng cách xa cả hai mức.
:::

::: answer exr:hyd-photons
(a) Không có gì. (b) Lên $n = 3$. (c) Electron được tự do với $\qty{2.4}{eV}$. (d) 102,6, 656,5 và $\qty{121.6}{nm}$. (e) $\qty{365}{nm}$, mắt không nhìn thấy.
:::

::: solution exr:hyd-photons
(a) Không có gì xảy ra. Bước lên $n = 2$ cần $\qty{10.2}{eV}$, và không có mức nào ở $\qty{10.0}{eV}$ phía trên trạng thái cơ bản.

(b) $13{,}598 \times \frac89 = \qty{12.09}{eV}$. Các nguyên tử lên $n = 3$. Một photon làm $l$ thay đổi một đơn vị, nên chúng lên 3p.

(c) Electron rời đi với động năng $16{,}0 - 13{,}6 = \qty{2.4}{eV}$.

(d) Từ 3 xuống 1: $\qty{102.6}{nm}$. Từ 3 xuống 2: $\qty{656.5}{nm}$, rồi sau đó từ 2 xuống 1: $\qty{121.6}{nm}$.

(e) $\qty{3.40}{eV}$ trở lên, tức là $\qty{365}{nm}$ trở xuống. Đó là vùng tử ngoại.
:::

## Đếm

::: answer exr:hyd-names
(a) 2s, 4d, 5g. (b) 1, 3, 5, 7. (c) 3, 2, 1, 0. (d) 60.
:::

::: solution exr:hyd-names
(a) Có 2s, 4d và 5g. 1p cần $n \ge 2$, còn 3f cần $n \ge 4$.

(b) Một 4s, ba 4p, năm 4d và bảy 4f. Tất cả là 16.

(c) $n - l - 1$: 3, 2, 1 và 0.

(d) $2 \times (1 + 4 + 9 + 16) = 60$.
:::

::: answer exr:hyd-next-levels
(a) 1,02 và $\qty{0.79}{eV}$. (b) $\qty{330}{nm}$. (c) Xuống 3p, $\qty{1141}{nm}$. (d) $\qty{1.522}{eV}$.
:::

::: solution exr:hyd-next-levels
(a) 5s: $13{,}606/3{,}65^2 = \qty{1.02}{eV}$ dưới giới hạn. 5p: $13{,}606/4{,}14^2 = \qty{0.79}{eV}$. Trong hình, các mức này ở $-1{,}02$ và $-\qty{0.79}{eV}$.

(b) $5{,}139 - 1{,}386 = \qty{3.753}{eV}$. Bước sóng là $1239{,}8/3{,}753 = \qty{330}{nm}$, ở vùng tử ngoại.

(c) 4s có $l = 0$, nên mức mới có $l = 1$. Mức p duy nhất nằm dưới nó là 3p. Photon có $3{,}035 - 1{,}948 = \qty{1.087}{eV}$, và bước sóng là $\qty{1141}{nm}$, ở vùng hồng ngoại.

(d) $\qty{1.522}{eV}$. Hiđrô có $\qty{1.511}{eV}$ với $n = 3$. Ở 3d, quả đồi giữ electron ở ngoài lõi, nên nó chỉ chịu điện tích $+e$ và không chịu gì khác.
:::

::: answer exr:hyd-room
(b) Khoảng 11. (c) Khoảng 79. (d) Các vạch cuối biến mất.
:::

::: solution exr:hyd-room
(a) Khoảng cách trung bình đến nguyên tử bên cạnh cỡ $N^{-1/3}$. Vậy $\frac32n^2a = \frac12N^{-1/3}$, và $n = \bigl(3aN^{1/3}\bigr)^{-1/2}$. Số này tỉ lệ với $N^{-1/6}$.

(b) $N^{-1/3} = \qty{21.5}{nm}$. Vậy $n^2 = 21{,}5/(3 \times 0{,}0529) = 136$, và $n$ vào khoảng 11,6. Các mức đến khoảng 11 còn có chỗ.

(c) $N^{-1/3} = \qty{1}{\micro m}$. Vậy $n^2 = 6300$ và $n = 79$.

(d) Các mức trên của những vạch cuối không còn chỗ nữa, nên các vạch ấy nhoè rộng ra rồi biến mất. Chất khí càng đặc thì dãy kết thúc càng sớm. Từ vạch cuối cùng còn nhìn thấy, bạn ước lượng được mật độ.
:::

::: hint exr:hyd-turning-ellipse
Năng lượng của hạt là động năng của chuyển động vào ra cộng với thế năng hiệu dụng. Muốn có khoảng cách theo thời gian thì không cần gì hơn. Góc tăng với tốc độ tỉ lệ với $L/\rho^2$.
:::

::: answer exr:hyd-turning-ellipse
(c) $390°$, nên nó quay tới $30°$ sau mỗi vòng. (d) 0,104.
:::

::: solution exr:hyd-turning-ellipse
(a) Thế năng hiệu dụng là $L^2/\rho^2 - \beta/\rho^2 - 2/\rho$, và nó chính là ${L'}^2/\rho^2 - 2/\rho$. Khoảng cách theo thời gian chỉ phụ thuộc vào năng lượng và vào thế năng này. Vậy nó giống hệt như với hạt có $L'$ và không có số hạng thêm.

(b) Hạt có $L'$ và không có số hạng thêm chạy trên một đường elip. Từ một điểm gần nhất đến điểm gần nhất kế tiếp, góc của nó tăng $360°$. Tốc độ tăng của góc này tỉ lệ với $L'/\rho^2$. Tốc độ tăng của góc thật tỉ lệ với $L/\rho^2$, với cùng $\rho$ ở mỗi thời điểm. Vậy góc thật lớn hơn theo thừa số $L/L'$.

(c) $L/L' = \sqrt{2/1{,}7} = 1{,}085$. Từ một điểm gần nhất đến điểm gần nhất kế tiếp, góc tăng $390°$. Đường elip quay tới $30°$ sau mỗi vòng.

(d) $\delta\,(3 - \delta) = 0{,}3$ cho $\delta = 0{,}104$.

(e) Cả hai cho thấy lực hút không thuần tuý là $1/r$: đường elip không khép kín, và các mức có $l$ khác nhau tách ra.
:::

## Khoảng cách

::: answer exr:hyd-two-p
(b) $4a$. (c) $5a$. (e) Từ $1{,}17a$ đến $6{,}83a$.
:::

::: solution exr:hyd-two-p
Ta cần $\int_0^\infty\rho^k\,e^{-\rho}\,\mathrm{d}\rho = k!$.

(a) $\frac{1}{24}\int\rho^4\,e^{-\rho}\,\mathrm{d}\rho = 24/24 = 1$.

(b) Đạo hàm của $\rho^4\,e^{-\rho}$ bằng không tại $\rho = 4$. Khoảng cách là $4a = \qty{0.21}{nm}$.

(c) $\frac{1}{24}\int\rho^5\,e^{-\rho}\,\mathrm{d}\rho = 120/24 = 5$. Công thức cho $\frac12(12 - 2) = 5$.

(d) Đường cong lên dốc rồi xuống thoải. Cái đuôi dài kéo giá trị trung bình ra phía ngoài.

(e) $2/\rho^2 - 2/\rho = -\frac14$ cho $\rho^2 - 8\rho + 8 = 0$. Vậy $\rho = 4 \pm \sqrt8$, tức là từ $1{,}17a$ đến $6{,}83a$.
:::

::: answer exr:hyd-whose-counts
(a) 2, 3, 3. (b) 2s, 3d, 3p. (c) (a). (d) Cột sát proton.
:::

::: solution exr:hyd-whose-counts
(a) Trong (a), các số đếm hết ở gần $15a$, và phần lớn nằm quanh $5a$. Đó là $n = 2$. Trong (b) và (c), chúng vươn quá $20a$, phần lớn nằm gần $10a$ đến $13a$. Đó là $n = 3$.

(b) Số khoảng trống là $n - l - 1$. Trong (a) có một khoảng trống, nên $l = 0$. Trong (b) không có, nên $l = 2$. Trong (c) có một, nên $l = 1$. Các trạng thái là 2s, 3d và 3p.

(c) Trong thí nghiệm (a).

(d) Cột sát proton. Ở 2s nó chứa vài lần đếm, ở 2p thì gần như không có. Tính đến $2a$, hai trạng thái có phần bằng nhau, 5,3 %, nên tổng mọi số đếm dưới $2a$ không giúp được gì.
:::

::: answer exr:hyd-visits
(b) $5{,}4 \times 10^{-15}$, $6{,}7 \times 10^{-16}$, $8{,}5 \times 10^{-27}$. (c) 2s, dời lên. (d) Với muon: nhiều gấp $186^3 = 6 \times 10^6$ lần.
:::

::: solution exr:hyd-visits
(a) Với 1s, $u^2 \approx 4\rho^2$, và tích phân từ 0 đến $\rho_0$ là $\frac43\rho_0^3$. Với 2s, $u^2 \approx \frac12\rho^2$, cho $\frac16\rho_0^3$. Với 2p, $u^2 \approx \frac{1}{24}\rho^4$, cho $\frac{1}{120}\rho_0^5$.

(b) $\rho_0 = \qty{0.84}{fm}/\qty{52.9}{pm} = 1{,}59 \times 10^{-5}$. Các xác suất là $5{,}4 \times 10^{-15}$, $6{,}7 \times 10^{-16}$ và $8{,}5 \times 10^{-27}$.

(c) Mức 2s. Electron của nó ở trong proton nhiều gấp $10^{11}$ lần. Ở đó lực hút yếu hơn phương trình giả thiết, nên mức dời lên một chút.

(d) Nguyên tử có muon. Đám mây của nó nhỏ hơn 186 lần, nên $\rho_0$ lớn hơn 186 lần. Xác suất tăng gấp $186^3$, tức là hơn sáu triệu lần.
:::
