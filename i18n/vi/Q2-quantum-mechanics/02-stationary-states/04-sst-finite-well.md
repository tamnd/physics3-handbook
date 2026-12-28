---
title: Tự tay giải giếng hữu hạn
source: content/Q2-quantum-mechanics/02-stationary-states/04-sst-finite-well.md
source_hash: "d9e9175d"
translator: agent
reviewed_by: ""
---

Không có vách thật nào cao vô hạn. Vách quanh một electron trong kim loại hay trong một lớp tinh thể mỏng cao vài electronvôn, có khi chưa đến một. Mục này hạ các vách xuống. Có hai điều thay đổi. Sóng rò ra ngoài một chút, và chỉ còn lại một vài trạng thái. Bạn có thể tìm hết chúng bằng một đường tròn và một chiếc máy tính bỏ túi.

## Giếng và ba phần của nó

Lấy một giếng rộng $a$ và sâu $U_0$, @fig:sst-well-states. Đặt $x = 0$ ở chính giữa thì tiện hơn. Thế năng bằng 0 từ $-a/2$ đến $a/2$, và bằng $U_0$ ở mọi chỗ khác. Ta tính năng lượng từ đáy giếng.

Ta tìm các trạng thái có $0 < E < U_0$. Một quả bóng có năng lượng như thế không bao giờ ra khỏi giếng được. Các trạng thái này ở lại gần giếng, và chúng chuẩn hoá được. Trạng thái như vậy là một **trạng thái liên kết**. Ở phía trên $U_0$, hạt có thể ở bất kì đâu trên đường thẳng, năng lượng nào cũng được phép, và các sóng là của Chương 3.

Trong mỗi phần, thế năng là hằng số, và @eq:sst-tise dễ giải.

- Trong giếng, $\psi'' = -k^2\psi$ với $k = \sqrt{2mE}/\hbar$. Các nghiệm là $\cos kx$ và $\sin kx$.
- Ngoài giếng, $\psi'' = \kappa^2\psi$ với $\kappa = \sqrt{2m(U_0 - E)}/\hbar$. Các nghiệm là $e^{\kappa x}$ và $e^{-\kappa x}$. Ở bên phải chỉ $e^{-\kappa x}$ chuẩn hoá được, còn ở bên trái chỉ $e^{\kappa x}$.

Vậy ở ngoài giếng, sóng có một cái đuôi. Cứ qua một độ dài $1/\kappa$, nó giảm đi $e$ lần. Q1 đã gặp cái đuôi này ở Chương 13.

Tại các mép giếng, các phần phải khớp với nhau. Hàm $\psi$ phải liên tục, và độ dốc $\psi'$ của nó cũng vậy. Vì sao cả độ dốc? Theo @eq:sst-tise, trên một đoạn ngắn, độ dốc thay đổi một lượng bằng $2m(U - E)\psi/\hbar^2$ nhân với độ dài đoạn ấy. Khi $U$ hữu hạn, lượng này tiến đến không cùng với độ dài của đoạn. Hàm sóng chỉ có góc nhọn ở nơi thế năng nhảy lên vô hạn, như tại các vách của hộp.

## Khớp các phần với nhau

Soi trong một tấm gương đặt ở $x = 0$, giếng vẫn như cũ. @sec:sst-shape cho thấy khi đó mỗi trạng thái hoặc chẵn, như cosin, hoặc lẻ, như sin. Vậy ta chỉ cần khớp ở mép phải.

::: derivation der:sst-well (Điều kiện của trạng thái liên kết)
Xét các trạng thái chẵn trước. Trong giếng, $\psi = \cos kx$. Ngoài giếng, ở bên phải, $\psi = Ce^{-\kappa x}$. Tại $x = a/2$,
$$ \cos\frac{ka}{2} = Ce^{-\kappa a/2} , \qquad -k\sin\frac{ka}{2} = -\kappa Ce^{-\kappa a/2} . $$
Chia phương trình thứ hai cho phương trình thứ nhất thì $C$ mất đi: $k\tan(ka/2) = \kappa$. Bây giờ thay $k$ và $\kappa$ bằng hai số không có đơn vị,
$$ z = \frac{ka}{2} , \qquad \zeta = \frac{\kappa a}{2} . $$
Điều kiện trở thành $\zeta = z\tan z$. Với các trạng thái lẻ, trong giếng là $\sin kx$, các bước như trên cho $\zeta = -z\cot z$.

Hai số này còn có một hệ thức thứ hai. Từ định nghĩa của chúng,
$$ z^2 + \zeta^2 = \frac{a^2}{4}\,\frac{2m}{\hbar^2}\,(E + U_0 - E) . $$
Năng lượng triệt tiêu.
:::

Vậy mỗi trạng thái liên kết là một điểm $(z, \zeta)$ nằm trên hai đường cong. Đường thứ nhất là một đường tròn,
$$ z^2 + \zeta^2 = z_0^2 , \qquad z_0 = \frac{a}{2\hbar}\sqrt{2mU_0} . $$ {#eq:sst-circle}
Đường thứ hai là một trong các nhánh
$$ \zeta = z\tan z \quad \text{(chẵn)} , \qquad \zeta = -z\cot z \quad \text{(lẻ)} , \qquad \zeta > 0 . $$ {#eq:sst-branches}

Khối lượng, độ sâu và bề rộng chỉ có mặt trong bán kính $z_0$. Nó là độ sâu tính theo đơn vị tự nhiên: với $\varepsilon_0$ của @eq:sst-units, $z_0 = \tfrac12\sqrt{U_0/\varepsilon_0}$. Các nhánh thì như nhau cho mọi giếng trên đời. Bạn vẽ chúng một lần, và mỗi giếng mới là một đường tròn mới, như trong @fig:sst-circle.

::: figure fig:sst-circle {fig=q2-02-circle width=0.8 interactive=sst-well}
Cách dựng bằng đường tròn. Các nhánh liền nét thuộc về các trạng thái chẵn, các nhánh đứt nét thuộc về các trạng thái lẻ. Ba đường tròn là ba giếng rộng $\qty{0.5}{nm}$ của một electron, sâu 1, 10 và $\qty{20}{eV}$. Mỗi giao điểm (chấm) là một trạng thái liên kết.
:::

## Đếm trước khi giải

Hãy nhìn @fig:sst-circle. Trên trục, tại $z = 0, \pi/2, \pi, 3\pi/2, \dots$ lại bắt đầu một nhánh mới. Đường tròn cắt mỗi nhánh bắt đầu ở bên trong nó đúng một lần. Vậy số trạng thái liên kết bằng số điểm bắt đầu nằm trong bán kính:
$$ N = 1 + \left\lfloor \frac{2z_0}{\pi} \right\rfloor . $$ {#eq:sst-count}
Dấu ngoặc này nghĩa là "làm tròn xuống số nguyên". @fig:sst-count vẽ chiếc cầu thang ấy. Các trạng thái luân phiên nhau: trạng thái thấp nhất là chẵn, tiếp theo là lẻ, rồi lại chẵn.

Vậy là trước mọi tính toán, bạn đã biết có bao nhiêu trạng thái. Với một electron trong giếng rộng $\qty{0.5}{nm}$ và sâu $\qty{10}{eV}$, $z_0 = 4{,}05$. Khi đó $2z_0/\pi = 2{,}58$, và $N = 3$.

::: figure fig:sst-count {fig=q2-02-count width=0.8}
Số trạng thái liên kết theo $z_0$. Tại mỗi bội của $\pi/2$, một trạng thái mới xuất hiện. Các chấm là các giếng trong @fig:sst-circle.
:::

## Giải bằng máy tính bỏ túi

Các năng lượng có được từ các giao điểm, vì $E/U_0 = (z/z_0)^2$. Không có công thức cho bản thân giao điểm, nhưng một vòng lặp ngắn trên máy tính bỏ túi sẽ tìm ra nó.

Trên các nhánh chẵn, $\zeta = z\tan z$. Thay vào đường tròn: $z^2(1 + \tan^2 z) = z_0^2$, tức là $|\cos z| = z/z_0$. Cũng như thế, các nhánh lẻ cho $|\sin z| = z/z_0$. Cả hai gộp thành một công thức. Trên nhánh số $n$, bắt đầu tại $(n - 1)\pi/2$,
$$ z_n = \frac{n\pi}{2} - \arcsin\frac{z_n}{z_0} , \qquad n = 1, 2, \dots, N . $$ {#eq:sst-iterate}
Ẩn số có mặt ở cả hai vế. Đoán một giá trị, thay nó vào vế phải, và bạn được một giá trị tốt hơn ở vế trái. Lặp lại cho đến khi các chữ số không đổi nữa. Trong hộp có vách cao vô hạn, $z_n$ bằng $n\pi/2$. Số hạng arcsin là phần hiệu chỉnh do vách hữu hạn, và nó luôn làm năng lượng giảm đi.

::: example ex:sst-well (Ba trạng thái)
Một electron ở trong một giếng rộng $a = \qty{0.50}{nm}$ và sâu $U_0 = \qty{10.0}{eV}$. Tìm năng lượng thấp nhất của nó.

Với $m = \const{m_e}$,
$$ z_0 = \frac{a}{2\hbar}\sqrt{2mU_0} = 4.050 . $$
Đặt máy tính ở chế độ rađian, và bắt đầu với $z = 1{,}3$. Vế phải của @eq:sst-iterate với $n = 1$ cho 1,244. Thay số này vào, bạn được 1,259, rồi 1,255; 1,256; 1,256. Vậy $z_1 = 1{,}256$, và
$$ E_1 = U_0\left(\frac{z_1}{z_0}\right)^2 = \qty{0.961}{eV} . $$
Hai năng lượng kia tìm được cũng bằng cách ấy, với $n = 2$ và 3: $z_2 = 2{,}482$ và $z_3 = 3{,}611$. Chúng là $\qty{3.76}{eV}$ và $\qty{7.95}{eV}$. Một hộp rộng như thế có vách cao vô hạn thì cho 1,50; 6,02 và $\qty{13.5}{eV}$.
:::

::: figure fig:sst-well-states {fig=q2-02-well-states width=0.8}
Ba trạng thái liên kết của giếng trong @ex:sst-well. Mỗi trạng thái được vẽ với đường số không đặt ở độ cao bằng năng lượng của nó. Trạng thái càng cao thì đuôi ở ngoài giếng càng dài.
:::

## Bao nhiêu phần ở ngoài giếng?

Trong @fig:sst-well-states, các đuôi nằm ở vùng mà một quả bóng có năng lượng này không bao giờ đến được. Ta hãy tìm xác suất $P_\mathrm{out}$ để thấy electron ở đó. Các tích phân trong @exr:sst-tail cho một kết quả ngắn gọn:
$$ P_\mathrm{out} = \frac{E/U_0}{1 + \zeta} . $$ {#eq:sst-outside}
Với ba trạng thái của ví dụ trên, $P_\mathrm{out}$ là 0,02; 0,09 và 0,28. Trạng thái cao nhất có hơn một phần tư xác suất nằm ngoài giếng.

Cũng những tích phân ấy cho thấy một điều có ích. Trạng thái được chuẩn hoá như thể nó lấp đầy một hộp rộng hơn, thêm mỗi bên một độ dài đuôi $1/\kappa$. Từ đó ta có một cách ước lượng năng lượng thật nhanh: dùng công thức của hộp với bề rộng $a + 2/\kappa$. Với trạng thái thấp nhất, $1/\kappa = \qty{0.065}{nm}$. Hộp rộng hơn, $\qty{0.63}{nm}$, có năng lượng thấp nhất là $\qty{0.95}{eV}$, gần với giá trị đúng 0,961. Cách ước lượng này tốt cho các trạng thái nằm sâu trong giếng, và kém khi ở gần miệng giếng.

## Giếng nông vẫn giữ một trạng thái

Bây giờ hãy làm cho giếng nông dần. Đường tròn co lại. Hết trạng thái này đến trạng thái khác lên đến miệng giếng rồi mất. Nhưng nhánh đầu tiên bắt đầu ngay tại gốc, nên đường tròn nào cũng cắt nó, dù nhỏ đến đâu. Trạng thái thấp nhất không bao giờ mất. Đó là câu trả lời cho câu hỏi thứ tư ở đầu chương: không có độ sâu nào như vậy.

Tuy thế, trạng thái ấy đổi dáng. Khi $z_0$ nhỏ, giao điểm nằm gần $z = z_0$, và ở đó $\zeta \approx z\tan z \approx z_0^2$. Electron được giữ lại với năng lượng liên kết
$$ B = U_0 - E = U_0\,\frac{\zeta^2}{z_0^2} \approx z_0^2\,U_0 . $$ {#eq:sst-shallow}
Năng lượng liên kết giảm theo bình phương của độ sâu, và đuôi trở nên dài. @fig:sst-shallow vẽ trạng thái của ví dụ tiếp theo.

::: example ex:sst-shallow (Giếng sâu một phần mười electronvôn)
Giếng rộng $\qty{0.50}{nm}$ bây giờ có độ sâu $U_0 = \qty{0.100}{eV}$. Electron được giữ chặt đến mức nào?

$z_0$ của nó nhỏ hơn mười lần so với trong @ex:sst-well, vì độ sâu nhỏ hơn một trăm lần: $z_0 = 0{,}405$. Công thức @eq:sst-shallow cho
$$ B = z_0^2\,U_0 = \qty{0.0164}{eV} . $$
Giao điểm chính xác cho $\qty{0.0135}{eV}$. Đuôi dài $\qty{1.68}{nm}$, hơn ba lần bề rộng của giếng, và $P_\mathrm{out} = 0{,}75$. Electron bị giữ bởi một cái giếng mà chỉ một phần tư số lần ta tìm thấy nó ở trong.
:::

::: figure fig:sst-shallow {fig=q2-02-shallow width=0.8}
Mật độ của trạng thái trong @ex:sst-shallow. Giếng là dải màu xám. Ba phần tư diện tích nằm ngoài giếng.
:::

Kết quả này là của trường hợp một chiều. Một cái hố trong không gian ba chiều phải đủ sâu thì mới giữ được một thứ gì đó. @exr:sst-deuteron cho thấy vì sao, với hạt nhân đơn giản nhất, một hạt nhân chỉ vừa đủ liên kết.

::: check chk:sst-finite-well
1. Một giếng có $z_0 = 6$. Nó có bao nhiêu trạng thái liên kết, và trạng thái cao nhất là chẵn hay lẻ?
2. Bạn làm một giếng rộng gấp đôi và nông đi bốn lần. Số trạng thái liên kết thay đổi thế nào?
3. Với trạng thái thứ ba của @ex:sst-well, hãy bắt đầu vòng lặp @eq:sst-iterate tại $z = 3{,}5$ và làm ba bước.
:::
