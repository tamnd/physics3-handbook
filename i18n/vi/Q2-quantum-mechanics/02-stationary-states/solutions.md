---
title: Lời giải
source: content/Q2-quantum-mechanics/02-stationary-states/solutions.md
source_hash: "71cb0f96"
translator: agent
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:sst-one-energy
1. Một vòng quay mất $h/E = \qty{4.14}{fs}/2{,}0 = \qty{2.1}{fs}$. Vị trí của các electron không cho bạn biết gì về nó. Mật độ của chúng như nhau ở mọi thời điểm, vì pha ấy là chung cho mọi chỗ.
2. $E_1$ tăng 4 lần, vì nó tỉ lệ với $1/a^2$. Chu kì $h/E_1$ còn một phần tư.
3. Phần đầu đúng: mật độ đứng yên. Nhưng động năng không bằng không. Trong hộp, nó là toàn bộ năng lượng $E$. Động lượng trung bình bằng không vì hai hướng có xác suất như nhau, và như thế không phải là nằm nghỉ.
:::

::: answer chk:sst-many-states
1. Các bình phương phải có tổng bằng 1, nên $|c_2|^2 = 1 - 0{,}64 = 0{,}36$ và $|c_2| = 0{,}6$. Pha của nó thì chưa biết: $0{,}6$; $-0{,}6$ và $0{,}6i$ đều có thể.
2. Khởi đầu chính là $\psi_3$. Vậy $c_3 = 1$, và mọi biên độ khác bằng không.
3. Các năng lượng mới là $n^2E_1/9$, nên $E_1$ ứng với $n = 3$. Ba nửa sóng có độ dài cũ vừa khít hộp mới.
:::

::: answer chk:sst-motion
1. Các kết quả có thể có là $E_1 = \qty{0.376}{eV}$, với xác suất 0,36, và $E_3 = \qty{3.384}{eV}$, với xác suất 0,64. Trung bình là $0{,}36 \times 0{,}376 + 0{,}64 \times 3{,}384 = \qty{2.30}{eV}$.
2. Hiệu của hai năng lượng là $8E_1 = \qty{3.008}{eV}$. Chu kì là $h/(8E_1) = \qty{1.37}{fs}$.
3. Số hạng thứ ba của @eq:sst-beat đổi dấu. Khi đó electron bắt đầu ở bên phải thay vì bên trái. Chuyển động vẫn như cũ, chỉ muộn hơn nửa chu kì.
:::

::: answer chk:sst-finite-well
1. $2z_0/\pi = 3{,}82$, nên $N = 1 + 3 = 4$. Các trạng thái luân phiên và bắt đầu bằng một trạng thái chẵn, nên trạng thái thứ tư là lẻ.
2. $z_0$ tỉ lệ với $a\sqrt{U_0}$. Bề rộng gấp đôi và độ sâu còn một phần tư thì $z_0$ không đổi, nên số trạng thái vẫn như cũ. Mọi năng lượng đều nhỏ đi bốn lần.
3. Với $n = 3$, vế phải là $4{,}712 - \arcsin(z/4{,}050)$. Từ 3,5 bạn được 3,669, rồi 3,579, rồi 3,629. Các giá trị nhảy lên trên rồi xuống dưới kết quả 3,611 và tiến dần đến nó. Một trạng thái ở gần miệng giếng cần nhiều bước hơn một trạng thái ở sâu.
:::

::: answer chk:sst-shape
1. Trạng thái số $n$ có $n - 1$ nút, nên đây là trạng thái số 5. Trạng thái thấp nhất là chẵn, và các trạng thái luân phiên chẵn lẻ, nên trạng thái số 5 cũng chẵn.
2. Nơi $U > E$, đường cong uốn ra xa trục. Ở phía dưới trục, điều đó có nghĩa là nó uốn xuống.
3. Bướu của nó ở bên có đáy thấp hơn. Ở đó $E - U$ lớn hơn, và đường cong uốn mạnh hơn. Phía trên phần đáy cao, trạng thái thấp nhất có ít hoặc không có động năng, và nó giảm dần như một cái đuôi.
:::

## Trạng thái có một năng lượng

::: answer exr:sst-scale
(a) $a = \sqrt{\qty{0.376}{eV.nm^2}/\qty{1.0}{eV}} = \qty{0.61}{nm}$. (b) Với cùng năng lượng, bề rộng tỉ lệ với $1/\sqrt{m}$, nên nó nhỏ hơn $\sqrt{1836} = 42{,}8$ lần: $\qty{0.0143}{nm}$. (c) Hộp của electron rộng khoảng hai hoặc ba nguyên tử, nên electron trong chất rắn có các mức cách nhau vài electronvôn. Hộp của proton hẹp hơn nhiều so với khoảng trống giữa hai nguyên tử. Trong một khoảng trống cỡ nguyên tử, các mức của proton nằm sát nhau hơn các mức của electron 1836 lần.
:::

::: solution exr:sst-scale
Ở câu (c), bạn có thể thay số vào câu cuối. Trong một hộp $\qty{0.25}{nm}$, electron có $E_1 = 0{,}376/0{,}25^2 = \qty{6.0}{eV}$, còn proton có $6{,}0/1836 = \qty{3.3}{meV}$. Chuyển động nhiệt ở nhiệt độ phòng có năng lượng khoảng $\qty{25}{meV}$. Nó có thể đưa proton lên các mức tiếp theo, ở 13 và $\qty{30}{meV}$, nhưng không thể đưa electron lên.
:::

::: answer exr:sst-floor
(a) $-\frac{\hbar^2}{2m}\psi_n'' + (U + W)\psi_n = E_n\psi_n + W\psi_n$. Vậy $\psi_n$ thoả mãn phương trình với năng lượng $E_n + W$. (b) Nó đổi từ $h/E_n$ thành $h/(E_n + W)$. (c) Mọi số hạng của tổng có thêm cùng một thừa số $e^{-iWt/\hbar}$. Thừa số này đứng trước cả $\Psi$, và môđun của nó bằng 1. Vậy $|\Psi|^2$ không đổi. (d) Không thể đo được. Tốc độ ấy phụ thuộc vào mốc năng lượng, mà mốc thì được chọn tuỳ ý. Chỉ đo được hiệu của hai tốc độ quay.
:::

::: solution exr:sst-floor
Bạn cũng thấy được câu (c) trong @eq:sst-beat. Ở đó chỉ có $E_2 - E_1$, mà $(E_2 + W) - (E_1 + W)$ vẫn là hiệu ấy. Một $W$ âm còn có thể làm cho $E_1 + W$ bằng không. Khi đó đồng hồ của trạng thái này đứng hẳn lại, mà trên đời không có gì khác thay đổi.
:::

::: answer exr:sst-push
(a) Khi vách dịch ra một đoạn $\mathrm{d}a$, electron thực hiện công $F\,\mathrm{d}a$, và năng lượng của nó giảm đi một lượng bằng công ấy. Vậy $F = -\mathrm{d}E_1/\mathrm{d}a$. Vì $E_1 \propto 1/a^2$, lực này là $2E_1/a = \qty{1.2e-10}{N}$. (b) Mỗi lần va chạm làm động lượng thay đổi $2mv$, và cứ sau thời gian $2a/v$ lại có một lần va chạm. Lực trung bình là $mv^2/a = 2K/a$. (c) $E_1$ còn một phần tư, nên phần mất đi là $\tfrac34 \times \qty{0.376}{eV} = \qty{0.28}{eV}$. (d) Ở đó, vách đã đi mất trước khi hàm sóng kịp thay đổi. Mật độ tại vách bằng không, nên trong lúc vách nhảy không có gì đẩy nó, và không có công nào được thực hiện.
:::

::: solution exr:sst-push
Kiểm tra câu (c) bằng lực: $\int_a^{2a} (2E_1a^2/a'^3)\,\mathrm{d}a' = E_1a^2\left(\frac{1}{a^2} - \frac{1}{4a^2}\right) = \tfrac34E_1$, trong đó $a'$ là bề rộng trong lúc vách chuyển động. "Chậm" nghĩa là vách cần thời gian dài hơn nhiều so với một vòng quay của đồng hồ, $\qty{11}{fs}$. Theo nghĩa này, mọi chuyển động mà máy móc làm ra được đều là chậm.
:::

## Dựng một trạng thái bất kì từ các trạng thái của hộp

::: answer exr:sst-mix
(a) Rồi: $0{,}36 + 0{,}64 = 1$. Thừa số $i$ có môđun bằng 1. (b) 0,36; 0,64 và 0. (c) $0{,}36 \times 0{,}376 + 0{,}64 \times 1{,}504 = \qty{1.10}{eV}$. (d) Không câu nào. Một pha chung cho cả trạng thái không làm thay đổi xác suất nào.
:::

::: solution exr:sst-mix
Năng lượng trung bình ở câu (c) không phải là một kết quả có thể đo được. Nếu bạn đo 1000 electron, khoảng 360 electron cho $\qty{0.376}{eV}$ và khoảng 640 electron cho $\qty{1.504}{eV}$. Một thừa số $i$ chỉ đứng trước một số hạng, như trong $0{,}8i\,\psi_2$, lại là chuyện khác. Đó là một pha tương đối, và nó quyết định electron ở đâu lúc $t = 0$, như @exr:sst-phase-start cho thấy.
:::

::: answer exr:sst-half-box
(a) Bình phương của độ cao nhân với $a/2$ phải bằng 1, nên độ cao là $\sqrt{2/a}$. (b) $c_n = \frac{2}{a}\int_0^{a/2}\sin\frac{n\pi x}{a}\,\mathrm{d}x$, và tích phân này cho công thức đã nêu. (c) 0,405; 0,405; 0,045 và 0. (d) Với mọi $n$ lẻ, nó là $4/\pi^2 = 0{,}405$. Vậy mỗi số hạng lẻ góp cùng một lượng $0{,}405\,E_1$ vào năng lượng trung bình, và tổng không có giới hạn. (e) Hai bước nhảy, tại $x = 0$ và tại $x = a/2$. Một sườn dốc vô hạn cần những sóng ngắn đến bao nhiêu cũng chưa đủ.
:::

::: solution exr:sst-half-box
Cosin trong công thức nhận các giá trị 0, $-1$, 0, 1 rồi lặp lại. Vậy $c_n$ là $2/(n\pi)$ với $n$ lẻ, $4/(n\pi)$ với $n = 2, 6, 10, \dots$, và 0 với $n = 4, 8, 12, \dots$ Tám bình phương đầu tiên cộng lại được 0,925. Phần còn lại trải ra trên vô số trạng thái có năng lượng cao. Trong một khởi đầu thật, các sườn có một bề rộng $s$ nào đó. Khi đó các biên độ giảm nhanh kể từ lúc nửa sóng $a/n$ ngắn hơn $s$, và năng lượng trung bình là hữu hạn.
:::

::: answer exr:sst-orthogonal
(a) Đạo hàm của dấu ngoặc là $\psi_m\psi_n'' - \psi_m''\psi_n$. Thay @eq:sst-curvature vào cho cả hai. Các số hạng chứa $U$ triệt tiêu, và còn lại $\frac{2m}{\hbar^2}(E_m - E_n)\psi_m\psi_n$. (b) Đó là dấu ngoặc tại $+\infty$ trừ dấu ngoặc tại $-\infty$. Các trạng thái liên kết và độ dốc của chúng tiến đến không ở đó, nên nó bằng không. (c) $(E_m - E_n)\int\psi_m\psi_n\,\mathrm{d}x = 0$, nên độ chồng phủ bằng không. (d) Không chỗ nào cả. Thế năng triệt tiêu ở câu (a), nên kết quả đúng với mọi giếng.
:::

::: solution exr:sst-orthogonal
Với hộp có vách cứng, hãy lấy tích phân từ vách này đến vách kia. Cả hai hàm bằng không tại các vách, nên dấu ngoặc ở đó cũng bằng không, dù độ dốc thì khác không. Chữ $m$ vừa là khối lượng ở phía trước, vừa là một số dùng làm chỉ số. Đến cuối, khối lượng không còn ảnh hưởng gì.
:::

## Chuyển động từ những trạng thái đứng yên

::: answer exr:sst-narrow
(a) Mọi năng lượng tăng 4 lần, nên chu kì còn một phần tư: $\qty{0.92}{fs}$. (b) Lệch $0{,}18a = \qty{0.090}{nm}$ về mỗi phía. (c) Độ lệch còn một nửa và nhịp nhanh gấp bốn, nên tốc độ tăng gấp đôi, thành $\qty{6.2e5}{m/s}$. (d) Bước sóng là $cT = \qty{275}{nm}$. Đó là tia tử ngoại, mắt không nhìn thấy.
:::

::: solution exr:sst-narrow
Câu (c) khớp với năng lượng thấp nhất: động năng gấp bốn thì tốc độ gấp đôi. Ở câu (d), bạn cũng có thể chia $\qty{1.10}{\micro m}$ của hộp rộng cho 4. Nếu hộp rộng hơn $\qty{0.50}{nm}$ một chút, ánh sáng của dao động đi vào vùng nhìn thấy. Bề rộng $\qty{0.70}{nm}$ cho $\qty{540}{nm}$, là màu lục.
:::

::: answer exr:sst-phase-start
(a) Tích của hai số hạng bây giờ có thêm thừa số $i$. Với $\omega = (E_2 - E_1)/\hbar$, nó là $\tfrac12\psi_1\psi_2\left(ie^{-i\omega t} - ie^{i\omega t}\right) = \psi_1\psi_2\sin\omega t$. (b) Sin bằng không, nên vị trí trung bình ở chính giữa. Sau đó sin tăng, và mật độ tăng ở bên trái: electron chuyển động sang trái. (c) $\langle x \rangle = \frac{a}{2} - \frac{16a}{9\pi^2}\sin\omega t$. Vận tốc lúc $t = 0$ là $\qty{-3.1e5}{m/s}$, và $\langle p \rangle = m\,\mathrm{d}\langle x \rangle/\mathrm{d}t = \qty{-2.8e-25}{kg m/s}$. (d) Các năng lượng và xác suất của chúng vẫn như thế. Pha tương đối cho bạn biết electron đang ở điểm nào của dao động.
:::

::: solution exr:sst-phase-start
Con lắc cũng vậy. Năng lượng của nó cho biết nó lắc xa đến đâu. Chỉ có pha mới cho biết lúc này nó đang ở cuối đường đi hay đang qua điểm giữa, và theo hướng nào. Electron ở xa nhất về bên trái sau một phần tư chu kì, $\qty{0.92}{fs}$.
:::

::: answer exr:sst-odd-pair
(a) $E_3 - E_1 = 8E_1$, nên $T = h/(8E_1) = \qty{1.37}{fs}$. (b) Ở chính giữa, $\psi_1 = \sqrt{2/a}$ và $\psi_3 = -\sqrt{2/a}$. Mật độ là $\frac12\,\frac{2}{a} + \frac12\,\frac{2}{a} - \frac{2}{a}\cos\frac{2\pi t}{T}$. (c) Soi trong một tấm gương đặt ở giữa, cả hai trạng thái vẫn như cũ, và mọi tổng của chúng cũng thế. Hai nửa của mật độ luôn bằng nhau. (d) Không. Tâm của điện tích đứng yên. Một ăng-ten thuộc loại đơn giản này cần một điện tích có tâm dao động.
:::

::: solution exr:sst-odd-pair
Lúc đầu, mật độ ở chính giữa bằng không, và electron ở trong hai bướu gần hai vách. Nửa chu kì sau, mật độ ở chính giữa là $4/a$, gấp đôi mật độ lớn nhất của trạng thái thấp nhất. Electron chạy vào giữa từ cả hai phía, rồi lại chạy ra. Câu (d) là quy tắc chọn lọc đầu tiên của bạn. Một electron trong hộp không đổi từ $\psi_3$ sang $\psi_1$ nhờ ánh sáng của một ăng-ten đơn giản. Chương 13 nghiên cứu những quy tắc như thế.
:::

::: hint exr:sst-mirror
Tìm thừa số $e^{-iE_nt/\hbar}$ tại hai thời điểm, với $n$ chẵn và với $n$ lẻ. Rồi so $\psi_n(a - x)$ với $\psi_n(x)$. Với câu (b), hãy viết khởi đầu thành một phần có $n$ lẻ và một phần có $n$ chẵn. Mỗi phần bằng một nửa tổng hoặc một nửa hiệu của $\Psi(x,0)$ và $\Psi(a - x,0)$.
:::

::: answer exr:sst-mirror
(a) Ở nửa thời gian, thừa số là $e^{-i\pi n^2} = (-1)^n$, và $\psi_n(a - x) = (-1)^{n+1}\psi_n(x)$. Vậy mỗi số hạng là $-c_n\psi_n(a - x)$. (b) Ở một phần tư thời gian, thừa số là 1 với $n$ chẵn và $-i$ với $n$ lẻ. Phần có $n$ lẻ là $\tfrac12[\Psi(x,0) + \Psi(a - x,0)]$, phần có $n$ chẵn là $\tfrac12[\Psi(x,0) - \Psi(a - x,0)]$. Nhân mỗi phần với thừa số của nó rồi cộng lại. (c) Ở chỗ ban đầu và ở ảnh gương của chỗ ấy, mỗi nơi với xác suất $1/2$. Hai phần không thêm số hạng thứ ba nào vào mật độ, vì chúng không chồng lên nhau. (d) Một. Phép đo nào cũng tìm thấy một electron, ở một trong hai chỗ.
:::

## Tự tay giải giếng hữu hạn

::: answer exr:sst-read-circle
(a) Đường tròn gặp các trục tại $z_0 = 5{,}0$. Theo @eq:sst-circle, $U_0 = \frac{4z_0^2\hbar^2}{2ma^2} = 4 \times 25 \times \qty{0.106}{eV} = \qty{10.6}{eV}$. (b) Có bốn giao điểm, và $1 + \lfloor 3{,}18 \rfloor = 4$. (c) $z_1 = 1{,}31$ cho $E_1 = U_0(1{,}31/5{,}0)^2 = \qty{0.73}{eV}$, và $z_4 = 4{,}91$ cho $E_4 = \qty{10.2}{eV}$. (d) Trạng thái thứ năm cần $z_0 = 2\pi = 6{,}28$, nên độ sâu phải lớn gấp $(6{,}28/5{,}0)^2 = 1{,}58$ lần: $\qty{16.7}{eV}$, tức là thêm $\qty{6.1}{eV}$.
:::

::: solution exr:sst-read-circle
Đơn vị tự nhiên là $\varepsilon_0 = \hbar^2/(2ma^2) = 0{,}0381/0{,}60^2 = \qty{0.106}{eV}$. Trạng thái cao nhất chỉ nằm thấp hơn miệng giếng $\qty{0.4}{eV}$, nên đuôi của nó dài. Một sai số nhỏ của $z_4$ không ảnh hưởng nhiều đến bản thân $E_4$, nhưng ảnh hưởng nhiều đến khoảng cách này.
:::

::: answer exr:sst-single
(a) Trạng thái thứ hai xuất hiện tại $z_0 = \pi/2$. Dưới giá trị ấy, $\frac{a}{2\hbar}\sqrt{2mU_0} < \frac{\pi}{2}$, và từ đó $a < \pi\hbar/\sqrt{2mU_0}$. (b) $\qty{0.19}{nm}$ và $\qty{0.61}{nm}$. (c) $E_1 = \frac{\pi^2\hbar^2}{2ma^2}$. Thay $a^2 = \pi^2\hbar^2/(2mU_0)$ vào, bạn được $U_0$.
:::

::: solution exr:sst-single
Câu (c) là một quy tắc dễ nhớ: giếng có chỗ cho trạng thái thứ hai kể từ khi nửa bước sóng ứng với năng lượng $U_0$ vừa lọt vào giếng. Vì lí do ấy, bề rộng ứng với $\qty{1.0}{eV}$ chính là bề rộng trong @exr:sst-scale.
:::

::: answer exr:sst-tail
(a) Một bên cho $\cos^2 z\int_0^\infty e^{-2\kappa s}\,\mathrm{d}s = \cos^2 z/(2\kappa)$. (b) $\int_{-a/2}^{a/2}\cos^2 kx\,\mathrm{d}x = \frac{a}{2} + \frac{\sin ka}{2k}$, và $\sin 2z = 2\sin z\cos z$. (c) Với $k = \kappa\cos z/\sin z$, số hạng thứ hai là $\sin^2 z/\kappa$. Cộng với $\cos^2 z/\kappa$, nó cho $1/\kappa$. (d) $P_\mathrm{out} = \frac{\cos^2 z/\kappa}{a/2 + 1/\kappa} = \frac{\cos^2 z}{\kappa a/2 + 1} = \frac{E/U_0}{1 + \zeta}$.
:::

::: solution exr:sst-tail
Trong câu (d), $\cos^2 z = z^2/z_0^2 = E/U_0$ lấy từ dòng ở ngay trên @eq:sst-iterate. Các trạng thái lẻ cho cùng công thức ấy, chỉ đổi chỗ sin và cosin. Toàn bộ diện tích $a/2 + 1/\kappa$ là diện tích của một nửa sóng, hoặc của vài nửa sóng, trong một hộp rộng $a + 2/\kappa$. Đó là cơ sở của cách ước lượng nhanh trong bài.
:::

::: hint exr:sst-deuteron
Một giếng đầy đủ rộng $2R$ có $z = kR$ và $\zeta = \kappa R$. Những trạng thái nào của nó bằng không ở chính giữa? Với câu (c), năng lượng liên kết cho bạn ngay $\kappa$. Rồi hãy tìm $z$ trên nhánh $\zeta = -z\cot z$, lớn hơn $\pi/2$ một chút.
:::

::: answer exr:sst-deuteron
(a) Các trạng thái lẻ, vì chúng bằng không ở chính giữa. (b) Nhánh lẻ đầu tiên bắt đầu tại $\pi/2$, nên $z_0 = \frac{R}{\hbar}\sqrt{2mU_0} > \frac{\pi}{2}$, và $U_0 > \frac{\pi^2\hbar^2}{8mR^2} = \qty{23}{MeV}$. (c) $\kappa = \sqrt{2mB}/\hbar$ cho $1/\kappa = \qty{4.3}{fm}$ và $\zeta = 0{,}486$. Nghiệm của $-z\cot z = 0{,}486$ là $z = 1{,}83$. Khi đó $U_0 = \frac{\hbar^2}{2mR^2}(z^2 + \zeta^2) = \qty{34}{MeV}$. (d) Đuôi dài $\qty{4.3}{fm}$, gấp hai lần tầm tác dụng của lực. Hơn một nửa thời gian, hai hạt ở ngoài tầm của chính lực giữ chúng.
:::

## Đọc hàm sóng từ thế năng

::: answer exr:sst-sketches
Hình (c) đúng. Nó có hai nút, và các sóng ở bên phải dài hơn và cao hơn, nơi electron chậm hơn. Trong hình (a), mọi sóng dài bằng nhau và cao bằng nhau, như thể đáy bằng phẳng. Hình (b) có ba nút, nên nó là trạng thái thứ tư. Trong hình (d), sóng dài nằm ở bên trái, nơi electron chạy nhanh.
:::

::: solution exr:sst-sketches
Trước hết hãy đếm số nút. Như thế đã loại được hình (b) mà chưa cần đến vật lí. Rồi so sánh hai nửa. Tại bậc, đường cong phải đi tiếp mà không có bước nhảy và không có góc nhọn, và cả bốn hình đều theo đúng điều này. Chúng chỉ khác nhau ở chỗ độ uốn thay đổi.
:::

::: answer exr:sst-neutron
(a) $E/(mg) = 1{,}41/0{,}1025 = \qty{13.8}{\micro m}$. (b) Cả hai bắt đầu từ không tại tấm kính với một góc nhọn, và kết thúc bằng một cái đuôi ở phía trên điểm quay lui. Trạng thái thấp nhất có một bướu và không có nút. Trạng thái thứ hai có một nút và vươn cao hơn. Bướu trên của nó dài hơn và cao hơn. (c) $v = \sqrt{2E/m} = \qty{1.64e-2}{m/s}$, chưa đến hai xentimét mỗi giây, và $\lambda = h/(mv) = \qty{24}{\micro m}$. (d) Không trạng thái nào vừa với khe. Trạng thái thấp nhất trải từ tấm kính lên đến khoảng $\qty{14}{\micro m}$, và đuôi của nó còn lên cao hơn. Nếu trần thấp hơn mức này, neutron nào cũng chạm vào trần và bị nuốt mất.
:::

::: solution exr:sst-neutron
Một quả bóng có thể nảy cao một milimét hoặc một phần nghìn của nó, nên khe nào cũng sẽ có vài quả bóng đi qua. Khe không cho neutron nào qua là dấu hiệu của một trạng thái thấp nhất. Năng lượng của trạng thái này khoảng một phần triệu của một phần triệu electronvôn. Các năng lượng này đến từ những không điểm của một hàm mà Chương 12 sẽ giới thiệu.
:::
