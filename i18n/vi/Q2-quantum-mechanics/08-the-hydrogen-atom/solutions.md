---
title: Lời giải
source: content/Q2-quantum-mechanics/08-the-hydrogen-atom/solutions.md
source_hash: "f223da05"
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

::: answer chk:hyd-orbitals
1. Một đường tròn, vì $n - l - 1 = 1$, và một đường thẳng, vì $l = 1$. Đường thẳng ấy nằm ngang, tại $z = 0$.
2. Mặt của 2s giấu việc $\psi$ đổi dấu ở $r = 2a$. Bên trong nó có một mặt cầu trống, còn 1s thì không có.
3. Electron không phải là một quả bóng lúc nào cũng ở một trong hai nửa. Trạng thái có cả hai nửa cùng một lúc, và phép đo gặp electron ở một nửa. Không có gì phải bay qua cả.
:::

::: answer chk:hyd-means
1. $E_3 = -\qty{1.51}{eV}$. Vậy động năng là $+\qty{1.51}{eV}$, và thế năng là $-\qty{3.02}{eV}$.
2. Nhanh lên. Động năng tăng từ 1,51 lên $\qty{3.40}{eV}$. Photon nhận cũng chừng ấy, $\qty{1.89}{eV}$.
3. Trạng thái 2s. Trong $1/r^2$, các vị trí gần proton có trọng lượng còn lớn hơn trong $1/r$. Ở đó 2s có một cái bướu nhỏ thứ hai, còn 2p hầu như không có gì.
:::

::: answer chk:hyd-relatives
1. $a = \qty{52.9}{pm}/3 = \qty{17.6}{pm}$, và $9 \times \qty{13.6}{eV} = \qty{122}{eV}$.
2. Ở hiđrô muon. Mật độ tại hạt nhân là $1/\pi a^3$, và ở đó $a$ nhỏ nhất.
3. Kích thước nhân năng lượng là $\qty{0.72}{eV.nm}$. Vậy kích thước vào khoảng $\qty{72}{nm}$.
:::

::: answer chk:hyd-momentum
1. Đám mây trong không gian nhỏ đi một nửa, nên đám mây động lượng rộng gấp đôi. Độ lớn dễ gặp nhất của động lượng là $2 \times 0{,}58\,\hbar/a_0$.
2. @fig:hyd-point-shell. Ở đó $|\psi|^2$ lớn nhất tại proton, còn $|u|^2$ bằng không.
3. $p_0 = \sqrt{800/13{,}6}\;\hbar/a = 7{,}67\,\hbar/a$, và $\sin 5° = 0{,}0872$. Vậy $q = 0{,}67$.
:::

::: answer chk:hyd-lab
1. Nếu không hiệu chỉnh, $1/\lambda$ quá lớn 280 phần triệu. Vạch đóng góp phần lớn của $T_2$, 84 phần trăm với $n = 5$ và 92 phần trăm với $n = 7$. Vậy $T_2$ quá lớn chừng 230 đến 260 phần triệu.
2. Độ lệch giảm gần như $1/n^3$. Từ $\qty{0.22}{cm^{-1}}$ với $n = 2$, độ lệch với $n = 7$ là $0{,}22 \times 8/343 = \qty{0.005}{cm^{-1}}$. Số này nhỏ hơn nhiều so với sai số của các vạch hiđrô.
3. Nguyên nhân không nằm trong hạt nhân. Nó phải là thứ mà cả hai nguyên tử cùng có: electron và chuyển động của nó.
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

## Các bức hình

::: answer exr:hyd-read-cuts
(a) 4f, 3p, 2s, 4d. (b) 2s, rồi 3p, rồi 4d và 4f cùng nhau. (c) 2s. (d) Trạng thái 3p dọc theo $x$.
:::

::: solution exr:hyd-read-cuts
(a) Đếm các đường thẳng để có $l$ và các đường tròn để có $n - l - 1$. Ở (a) có ba đường thẳng và không có đường tròn, nên $l = 3$ và $n = 4$: 4f. Ở (b) có một đường thẳng và một đường tròn: $l = 1$, $n = 3$, 3p. Ở (c) không có đường thẳng và có một đường tròn: 2s. Ở (d) có hai đường thẳng và một đường tròn: $l = 2$, $n = 4$, 4d.

(b) Năng lượng chỉ phụ thuộc $n$. Vậy 2s thấp nhất, kế đến là 3p, còn 4d và 4f có cùng năng lượng.

(c) Chỉ ở 2s. Ở ba obitan kia, có một đường mà trên đó $\psi$ bằng không đi qua proton.

(d) Đó là một trạng thái 3p có quả tạ chỉ dọc theo $x$. Nó có cùng năng lượng. Nói theo $m_l$ thì nó là tổng của $m_l = 1$ và $m_l = -1$ (@eq:agm-real).
:::

::: answer exr:hyd-home-dots
(b) Chừng 16 trên 50. (c) Chừng 1,5.
:::

::: solution exr:hyd-home-dots
(b) Theo @eq:hyd-share, tỉ lệ là 0,323, nên bạn chờ đợi 16 trên 50. Đây là phép đếm các sự kiện ngẫu nhiên. Hai phần ba số người làm thử sẽ được từ 13 đến 19.

(c) Khoảng cách trung bình là $1{,}5a$. Từng khoảng cách tản quanh đó $0{,}87a$, nên trung bình của 50 khoảng cách tản $0{,}87a/\sqrt{50} = 0{,}12a$. Kết quả từ 1,4 đến 1,6 là bình thường.

(d) Mỗi chấm là một phép đo trên một nguyên tử mới. Các nguyên tử không biết gì về nhau, nên các kết quả độc lập. Nếu bạn dùng lại các số cũ, bạn sẽ vẽ một nguyên tử hai lần.

*Vì sao cách làm này đúng?* Mỗi $-\frac12\ln w$ là một độ dài ngẫu nhiên có mật độ $2e^{-2\rho}$. Tổng của ba độ dài như thế có mật độ $4\rho^2e^{-2\rho}$. Đó là @eq:hyd-shell. Và một $c = \cos\theta$ ngẫu nhiên giữa $-1$ và 1 cho mọi hướng cùng một khả năng (@sec:agm-angles).
:::

## Giá trị trung bình

::: answer exr:hyd-mean-check
(a) $\frac14$. (b) $\frac1{12}$. (c) $\qty{2.27}{eV}$ và $\qty{1.13}{eV}$. (d) $-\qty{5.44}{eV}$ thay vì $-\qty{6.80}{eV}$.
:::

::: solution exr:hyd-mean-check
Ta có $u^2 = \frac1{24}\rho^4e^{-\rho}$, và $\int_0^\infty\rho^ke^{-\rho}\,\mathrm{d}\rho = k!$.

(a) $\langle1/\rho\rangle = 3!/24 = \frac14$. Đó là $1/n^2$.

(b) $\langle1/\rho^2\rangle = 2!/24 = \frac1{12}$. Công thức cho $2/(8 \times 3) = \frac1{12}$.

(c) Đi quanh: $l(l + 1)\langle1/\rho^2\rangle = \frac16$ của $\qty{13.6}{eV}$, tức là $\qty{2.27}{eV}$. Toàn bộ động năng là $\frac14$ của $\qty{13.6}{eV}$, tức là $\qty{3.40}{eV}$. Vậy còn lại $\qty{1.13}{eV}$ cho chuyển động ra vào.

(d) $-\frac25 \times \qty{13.6}{eV} = -\qty{5.44}{eV}$. Trung bình đúng là $-\frac24 \times \qty{13.6}{eV} = -\qty{6.80}{eV}$. Cách làm sai để mất một phần năm.
:::

::: answer exr:hyd-other-balance
(b) Hai phần bằng nhau. (c) Một phần ba. (d) Năng lượng toàn phần sẽ bằng không.
:::

::: solution exr:hyd-other-balance
(a) Nếu kéo giãn đám mây $b$ lần thì trung bình của $r^s$ tăng $b^s$ lần. Vậy $E(b) = \langle T\rangle/b^2 + b^s\langle U\rangle$. Lập luận về phép kéo giãn nhỏ không phụ thuộc dạng của $U$. Độ dốc tại $b = 1$ là $-2\langle T\rangle + s\langle U\rangle$, và nó phải bằng không.

(b) Với dao động tử, $s = 2$. Vậy $\langle T\rangle = \langle U\rangle$, và mỗi phần là một nửa năng lượng. Điều này khớp với Chương 4.

(c) Lực không đổi nghĩa là $U$ tăng tỉ lệ với $r$, nên $s = 1$ và $\langle U\rangle = 2\langle T\rangle$. Một phần ba năng lượng là động năng. Ở đây không tính các khối lượng nghỉ.

(d) Khi ấy $\langle T\rangle = -\langle U\rangle$, và năng lượng toàn phần bằng không. Vậy không thể có trạng thái liên kết nào có năng lượng xác định dưới mức không. Trong @exr:hyd-other-pulls bạn đã thấy lí do: với $s = -2$, hai số hạng tăng theo cùng một cách khi đám mây co lại, và không có kích thước nào là tốt nhất.
:::

## Họ hàng

::: answer exr:hyd-exciton
(a) 0,38. (b) $\qty{1.04}{nm}$. (c) $\qty{0.65}{\micro m}$. (d) $\qty{0.15}{meV}$.
:::

::: solution exr:hyd-exciton
(a) Lực hút yếu hơn nghĩa là $e^2/7{,}5$ thay cho $e^2$. Năng lượng tỉ lệ với $\mu e^4$, nên $\qty{0.092}{eV} = \qty{13.6}{eV} \times (\mu/m_\mathrm{e})/7{,}5^2$. Từ đó $\mu = 0{,}38\,m_\mathrm{e}$.

(b) Độ dài tỉ lệ với $1/(\mu e^2)$, nên $a = \qty{52.9}{pm} \times 7{,}5/0{,}38 = \qty{1.04}{nm}$.

(c) $625 \times \qty{1.04}{nm} = \qty{650}{nm}$. Theo @eq:hyd-mean-r, khoảng cách trung bình của một trạng thái s lớn hơn số này một nửa, chừng $\qty{1}{\micro m}$. Vậy cả đám mây rộng chừng $\qty{2}{\micro m}$.

(d) $\qty{0.092}{eV}/625 = \qty{0.15}{meV}$. Ở $\qty{1}{K}$, năng lượng nhiệt $k_\mathrm{B}T$ là $\qty{0.09}{meV}$. Ở nhiệt độ cao hơn, các dao động của tinh thể sẽ xé cặp này ra.
:::

::: hint exr:hyd-tritium
Ngay sau khi phân rã, hàm sóng vẫn như cũ. Chỉ có các năng lượng đã đổi. Vậy hãy viết hàm cũ thành tổng của các trạng thái mới, và tìm biên độ của trạng thái thấp nhất bằng một tích phân theo không gian. Với câu (d), hãy dùng việc động năng chỉ phụ thuộc hàm sóng.
:::

::: answer exr:hyd-tritium
(b) 0,702. (d) $13{,}6 - \qty{54.4}{eV}$.
:::

::: solution exr:hyd-tritium
(a) Trước: $\psi = e^{-r/a}/\sqrt{\pi a^3}$. Trạng thái cơ bản của He⁺ có độ dài $a/2$: $\psi' = \sqrt{8/\pi a^3}\;e^{-2r/a}$.

(b) Biên độ là
$$ \int\psi'\,\psi\,\mathrm{d}V = \frac{\sqrt8}{\pi a^3}\int_0^\infty 4\pi r^2\,e^{-3r/a}\,\mathrm{d}r = 4\sqrt8 \times \frac{2}{27} = 0.838 . $$
Bình phương của nó là 0,702. Vậy 70 trên 100 ion mới ở trạng thái cơ bản.

(c) Khi ấy electron ở một trạng thái cao hơn của He⁺, hoặc nó được tự do. Chỉ có thể là các trạng thái có $l = 0$, vì trước đó hàm sóng tròn đều và bây giờ vẫn thế. Sau đó, các ion bị kích thích phát ra ánh sáng.

(d) Động năng trung bình thuộc về hàm sóng, nên nó vẫn là $+\qty{13.6}{eV}$. Điện tích hạt nhân đã tăng gấp đôi, nên thế năng trung bình đi từ $-27{,}2$ xuống $-\qty{54.4}{eV}$. Tổng là $-\qty{40.8}{eV}$. Trạng thái cơ bản của He⁺ có $-\qty{54.4}{eV}$. Trung bình nằm cao hơn vì 30 trên 100 ion không ở trạng thái này. Nói cách khác, đám mây cũ quá rộng đối với hạt nhân mới.
:::

## Động lượng

::: answer exr:hyd-momentum-size
(a) Còn $\frac1{16}$. (b) Ở $0{,}5$ và ở $3$. (c) $2a_0$ và $\frac13a_0$. (d) Li²⁺.
:::

::: solution exr:hyd-momentum-size
(a) $1/(1 + q^2)^4$ bằng $\frac1{16} = 0{,}063$ tại $q = 1$.

(b) Tìm độ cao 0,063 trên hai đường cong kia. Một đường xuống đến đó ở $0{,}5\,\hbar/a_0$, đường còn lại ở $3\,\hbar/a_0$.

(c) Đường cong nào cũng xuống đến độ cao này ở $p = \hbar/a$. Vậy $a = \hbar/p$, tức là $2a_0$ và $\frac13a_0$.

(d) Positronium có $a = 2a_0$. Ion có $a = a_0/Z$, nên $Z = 3$. Đó là Li²⁺. Nguyên tử càng nhỏ thì đường cong của nó càng rộng.
:::

::: answer exr:hyd-fast-electrons
(b) Trong 2 trên $10^5$ phép đo. (d) Proton.
:::

::: solution exr:hyd-fast-electrons
(a) Với $q$ lớn, có thể bỏ số 1 trong $1 + q^2$, và $P_q \approx \frac{32}{\pi}q^{-6}$. Tích phân từ $Q$ đến vô cùng là $\frac{32}{5\pi Q^5}$.

(b) $\qty{2.2e7}{m/s}$ là mười lần tốc độ của Bohr, nên $Q = 10$. Khả năng là $\frac{32}{5\pi} \times 10^{-5} = 2 \times 10^{-5}$.

(c) Từ phép đo. Trạng thái có năng lượng xác định thì không có động lượng xác định. Ai đo động lượng thì làm trạng thái thay đổi, và máy đo trả phần chênh lệch. Trong Mục 9, đó là electron nhanh của chùm tia. Dù vậy, động năng trung bình vẫn là $\qty{13.6}{eV}$, vì những kết quả như thế rất hiếm.

(d) Động lượng lớn cần sóng ngắn, và chỉ ở gần chỗ gãy tại proton thì hàm sóng mới có những đoạn ngắn. Với $p = 10\,\hbar/a$, vùng ấy có kích thước chừng $\hbar/p = a/10$.
:::

## Các mức

::: answer exr:hyd-lab-mistakes
(a) (a) là $R_\infty$, (b) là số sai, (c) là không khí. (b) $+243$ và $-450$ phần triệu. (d) 8.
:::

::: solution exr:hyd-lab-mistakes
(a) Bước sóng trong không khí ngắn hơn trong chân không. Vậy $1/\lambda$ và $T_2$ ra quá lớn, và mọi độ lệch đều dương: đồ thị (c). $R_\infty$ lớn hơn $R_\mathrm{H}$, nên mức tính được quá sâu, và các độ lệch đều âm: đồ thị (a). Một số $n$ sai chỉ làm hỏng một vạch: đồ thị (b).

(b) *Không khí.* $10^7/434{,}0472 = 23038{,}97$, và cùng với $R_\mathrm{H}/25 = 4387{,}10$, tổng là $\qty{27426.07}{cm^{-1}}$. Mức đúng phải là 27419,40. Độ lệch là 6,68, tức là 243 phần triệu.

*Hằng số sai.* $10^7/434{,}1692 = 23032{,}49$, và cùng với $R_\infty/25 = 4389{,}49$, tổng là $\qty{27421.99}{cm^{-1}}$. Ở đây $R_\infty/4 = 27434{,}33$. Độ lệch là $-12{,}34$, tức là $-450$ phần triệu.

(c) Lỗi này tác động đến hai số hạng của $T_2 = 1/\lambda + R/n^2$ theo hai cách khác nhau. Với không khí, chỉ số hạng thứ nhất sai, và phần của nó trong $T_2$ tăng theo $n$. Với $R_\infty$, con số sai trong $R/n^2$ che bớt một phần của lỗi. Phần này nhỏ dần khi $n$ tăng.

(d) $10^7/389{,}0166 = \qty{25705.84}{cm^{-1}}$. Mức $n = 2$ nằm ở 27419,40, nên mức trên nằm ở 1713,56. Khi ấy $n^2 = 109677{,}58/1713{,}56 = 64{,}0$ và $n = 8$. Một vạch có độ lệch 13 000 phần triệu giữa các độ lệch chừng 8 thì không phải là một phát minh. Đó là một chỗ nhầm.
:::
