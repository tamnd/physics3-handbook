---
title: Hai vật và định luật 3
source: content/M1-mechanics/12-orbits/05-kepler-third-law.md
source_hash: "a1ec0a76"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy xem một vận động viên ném tạ xích quay người trước khi ném. Quả tạ bay vòng quanh chị, nhưng chị không đứng yên ở tâm. Chị ngả người ra sau và di chuyển trên một vòng tròn nhỏ của riêng mình, vì sợi dây kéo chị mạnh đúng như nó kéo quả tạ. Mặt Trăng cũng kéo Trái Đất như vậy. Cho đến giờ ta đã bỏ qua điều này: trong mô hình của @mod:kepler-problem, vật ở tâm đứng yên. Mô hình để lại hai sai lệch nhỏ ở Mục 12.1. Mặt Trăng cho 27,45 ngày so với 27,32 ngày đo được, và các hành tinh khổng lồ lệch khỏi định luật 3 đến hai phần nghìn. Mục này cho cả hai vật chuyển động. Bài toán hai vật trở thành bài toán Kepler với một thay đổi duy nhất: $GM$ trở thành $G(M + m)$.

## Hai vật trở thành một {#sec:two-bodies}

Xét hai vật có khối lượng $m_1$ và $m_2$ ở các vị trí $\mathbf{r}_1$ và $\mathbf{r}_2$ trong một hệ quy chiếu quán tính, như trên @fig:two-body. Chỉ có lực hấp dẫn giữa chúng tác dụng. Viết $M = m_1 + m_2$ cho tổng khối lượng, và định nghĩa khối tâm và vị trí tương đối:
$$ \mathbf{R} = \frac{m_1\mathbf{r}_1 + m_2\mathbf{r}_2}{M}, \qquad \mathbf{r} = \mathbf{r}_2 - \mathbf{r}_1. $$ {#eq:two-body-coordinates}
Vectơ $\mathbf{r}$ hướng từ vật 1 đến vật 2.

::: figure fig:two-body {fig=m1-12-two-body width=0.8 alt="Hai chấm, vật 1 (lớn hơn) và vật 2, với các mũi tên từ gốc O đến mỗi vật, ghi r1 và r2. Một mũi tên r đi từ vật 1 đến vật 2. Khối tâm C nằm trên đường nối hai vật, gần vật 1 hơn, với mũi tên R từ O. Hai mũi tên ngắn cho các lực: lực lên vật 1 hướng về vật 2, và lực lên vật 2 hướng về vật 1."}
Các vectơ của bài toán hai vật, vẽ với $m_1 = 2m_2$. Các vị trí $\mathbf{r}_1$ và $\mathbf{r}_2$ được đo từ gốc $O$ của một hệ quy chiếu quán tính. Vị trí tương đối $\mathbf{r}$ đi từ vật 1 đến vật 2. Khối tâm $C$, tại $\mathbf{R}$, nằm trên đường nối hai vật, cách vật 1 một khoảng $(m_2/M)\,r$. Lực $\mathbf{F}_{12}$ lên vật 1 và lực $\mathbf{F}_{21}$ lên vật 2 bằng nhau và ngược chiều.
:::

::: derivation der:orbit-two-body (Hai vật quy về một)
Lực lên vật 2 là $\mathbf{F}_{21} = -Gm_1m_2\,\mathbf{r}/r^3$, hướng về vật 1, và lực lên vật 1 là $\mathbf{F}_{12} = -\mathbf{F}_{21}$. Cộng hai phương trình chuyển động $m_1\ddot{\mathbf{r}}_1 = \mathbf{F}_{12}$ và $m_2\ddot{\mathbf{r}}_2 = \mathbf{F}_{21}$. Các lực triệt tiêu nhau, nên $M\ddot{\mathbf{R}} = 0$: khối tâm chuyển động thẳng đều, như ở Chương 5. Bây giờ chia mỗi phương trình cho khối lượng của nó rồi trừ đi:
$$ \ddot{\mathbf{r}} = \ddot{\mathbf{r}}_2 - \ddot{\mathbf{r}}_1 = -\frac{Gm_1}{r^3}\,\mathbf{r} - \frac{Gm_2}{r^3}\,\mathbf{r} = -\frac{G(m_1 + m_2)}{r^3}\,\mathbf{r}. $$ {#eq:two-body-relative}
Đây là @eq:kepler-force chia cho $m$, với $GM$ được thay bằng $G(m_1 + m_2)$.
:::

Vậy vị trí tương đối tuân theo bài toán Kepler với tổng hai khối lượng ở tâm. Mọi kết quả của Mục 12.2 đến 12.4 đúng cho $\mathbf{r}$ với một thay đổi này. Quỹ đạo tương đối là một đường conic có vật 1 ở một tiêu điểm, và $\mathbf{r}$ quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau. Nhân @eq:two-body-relative với khối lượng rút gọn $\mu = m_1m_2/M$, mà Chương 7 đã gặp trong va chạm:
$$ \mu\,\ddot{\mathbf{r}} = -\frac{Gm_1m_2}{r^3}\,\mathbf{r}. $$
Hãy đọc nó như phương trình của một vật duy nhất khối lượng $\mu$, bị kéo về một tâm cố định bằng đúng lực giữa hai vật. Năng lượng và động lượng góc của chuyển động quanh khối tâm là $\tfrac12\mu\dot{\mathbf{r}}^2 - Gm_1m_2/r$ và $\mu\,\mathbf{r} \times \dot{\mathbf{r}}$. Khi $m_2 \ll m_1$, $\mu$ gần bằng $m_2$ và $M$ gần bằng $m_1$, và ta trở về mô hình của @mod:kepler-problem.

Để trở lại hai vật thật, hãy giải @eq:two-body-coordinates để tìm vị trí của chúng:
$$ \mathbf{r}_1 = \mathbf{R} - \frac{m_2}{M}\,\mathbf{r}, \qquad \mathbf{r}_2 = \mathbf{R} + \frac{m_1}{M}\,\mathbf{r}. $$ {#eq:two-body-positions}
Trong hệ quy chiếu khối tâm, $\mathbf{R}$ cố định. Khi đó mỗi vật chuyển động trên một bản sao của quỹ đạo tương đối, thu nhỏ theo hệ số $m_2/M$ hoặc $m_1/M$, và quỹ đạo của vật 1 bị quay $180^\circ$. Hai quỹ đạo có cùng hình dạng và cùng chu kì, với một tiêu điểm tại $C$. Hai vật luôn ở hai phía đối nhau của $C$, trên một đường thẳng đi qua nó. @fig:reduced-mass-two-bodies cho thấy điều này.

::: figure fig:reduced-mass-two-bodies {fig=m1-12-reduced-mass-two-bodies width=1.0 alt="Hai hình. Bên trái: một elip nhỏ và một elip lớn hơn cùng hình dạng, có chung điểm C, nằm ở hai phía đối nhau; các cặp chấm nối bằng những đoạn thẳng qua C cho vị trí của hai vật ở cùng một thời điểm. Bên phải: một elip, tổng của hai elip kia, với một chấm cố định tại tiêu điểm và một vật chuyển động có khối lượng mu."}
Hai vật với $m_1 = 2m_2$ trên các quỹ đạo có $e = 0{,}5$. (a) Trong hệ quy chiếu khối tâm $C$, mỗi vật chuyển động trên một elip có một tiêu điểm tại $C$. Quỹ đạo của vật 2 lớn gấp đôi quỹ đạo của vật 1. Các đoạn mảnh nối ba cặp vị trí ở cùng một thời điểm; mỗi đoạn đi qua $C$. (b) Vị trí tương đối $\mathbf{r}$ chuyển động trên một elip cùng hình dạng, có kích thước bằng tổng hai kích thước kia. Đó là quỹ đạo của một vật khối lượng $\mu$ quanh một tâm cố định với $GM$, trong đó $M = m_1 + m_2$.
:::

## Khối tâm ở đâu {#sec:barycentre}

Các nhà thiên văn gọi khối tâm của một hệ thiên thể là [khối tâm chung]{.idx} của hệ. Với Trái Đất và Mặt Trăng, tỉ số khối lượng là $m_\text{Moon}/M_\oplus = 0{,}012\,300$ [@pitjeva2009]. Theo @eq:two-body-positions, tâm Trái Đất cách khối tâm chung một khoảng $a\,m_\text{Moon}/M$, bằng $4671\ \mathrm{km}$ với $a = 384\,400\ \mathrm{km}$. Điểm này nằm trong lòng Trái Đất, ở ba phần tư đường từ tâm ra bề mặt. Trái Đất lắc quanh điểm này mỗi tháng một lần. Với Mặt Trời và Sao Mộc, khoảng cách đó là $1{,}07$ bán kính Mặt Trời, ngay bên ngoài bề mặt của nó. @fig:barycentre vẽ cả hai trường hợp đúng tỉ lệ.

::: figure fig:barycentre {fig=m1-12-barycentre width=1.0 alt="Hai hình. Bên trái: một đường tròn cho Trái Đất, với một dấu chữ thập ở tâm và một chấm rỗng nhỏ ở khoảng ba phần tư quãng đường tới bề mặt: khối tâm của Trái Đất và Mặt Trăng. Bên phải: một đường tròn cho Mặt Trời, với khối tâm của Mặt Trời và Sao Mộc nằm hơi ra ngoài mép của nó."}
Khối tâm chung $C$ của hai cặp, đúng tỉ lệ. (a) Trái Đất và Mặt Trăng: $C$ cách tâm Trái Đất $4671\ \mathrm{km}$, nằm bên trong Trái Đất. (b) Mặt Trời và Sao Mộc: $C$ cách tâm Mặt Trời 1,07 bán kính Mặt Trời, ngay bên ngoài bề mặt. Các đường nét đứt chỉ về phía vật nhỏ hơn, nằm xa ngoài hình vẽ.
:::

Hành tinh của một ngôi sao khác thường quá mờ để nhìn thấy, nhưng ngôi sao của nó lắc quanh khối tâm chung của hai thiên thể. Ngôi sao tiến lại gần ta rồi lùi ra xa với chu kì của hành tinh, và độ dịch Doppler của ánh sáng cho thấy chuyển động này. Chính Mặt Trời của ta cũng chuyển động với tốc độ khoảng $12{,}5\ \mathrm{m/s}$ quanh khối tâm chung của Mặt Trời và Sao Mộc. Năm 1995, một sự lắc như vậy đã cho thấy hành tinh đầu tiên quanh một ngôi sao giống Mặt Trời [@mayor1995].

## Định luật 3 với hai khối lượng {#sec:third-law-masses}

Quỹ đạo tương đối là một elip với $G(m_1 + m_2)$ ở tâm lực. Đi hết một vòng mất bao lâu? Bán kính quét diện tích với tốc độ không đổi, nên hãy chia diện tích của elip cho tốc độ này.

::: derivation der:kepler-third-law (Định luật 3 Kepler)
Viết $h = \lvert \mathbf{r} \times \dot{\mathbf{r}} \rvert$ cho động lượng góc của quỹ đạo tương đối trên một đơn vị khối lượng rút gọn, và $GM$ cho $G(m_1 + m_2)$. Theo @eq:areal-velocity, bán kính quét diện tích với tốc độ không đổi $h/2$. Trong một chu kì $T$ nó quét hết elip, có diện tích $\pi ab$. Vậy $T = 2\pi ab/h$. Theo @eq:orbit, tham số tiêu là $p = h^2/(GM)$, và theo @eq:ellipse-polar và @eq:semi-minor-axis, $b^2 = a^2(1 - e^2) = ap$. Khi đó
$$ T^2 = \frac{4\pi^2a^2b^2}{h^2} = \frac{4\pi^2a^3p}{GM\,p}, $$
và $p$ triệt tiêu:
$$ T^2 = \frac{4\pi^2a^3}{G(m_1 + m_2)}. $$ {#eq:kepler-third-law}
:::

::: lean der:kepler-third-law
Lean kiểm tra phần đại số của phép suy ra này. Nó xét một elip với $h \ne 0$ và $0 \le e < 1$, với $p = h^2/(GM)$, $a = p/(1 - e^2)$ và $b = p/\sqrt{1 - e^2}$, trong đó $GM$ là kí hiệu cho $G(m_1 + m_2)$. Nếu bán kính quét diện tích $\pi ab$ trong thời gian $T$ với tốc độ $h/2$ của định luật 2, thì $T^2 = 4\pi^2a^3/(GM)$. Diện tích $\pi ab$ của elip là một giả thiết của phát biểu, không phải một kết quả mà Lean chứng minh ở đây.
:::

@eq:kepler-third-law là định luật 3 Kepler cho các elip, với $a$ thay cho bán kính của @eq:kepler-third-circular. Hãy để ý điều không có trong công thức: chu kì chỉ phụ thuộc vào $a$, không phụ thuộc vào $e$. Một đường tròn và một elip dài hẹp có cùng $a$ thì đi hết trong cùng một thời gian. @fig:same-period vẽ một cặp như vậy. Điều mới là tổng các khối lượng. Với một hành tinh, $T^2/a^3 = 4\pi^2/(GM_\odot(1 + m/M_\odot))$, nên tỉ số $4\pi^2a^3/(T^2GM_\odot)$ của @fig:t2-a3-planets bằng $1 + m/M_\odot$ chứ không bằng 1.

::: figure fig:same-period {fig=m1-12-same-period width=1.0 alt="Hai hình. Bên trái: một đường tròn và một elip dài và hẹp quanh cùng tiêu điểm F, có cùng bán trục lớn a. Mười hai chấm trên mỗi quỹ đạo đánh dấu những bước thời gian bằng nhau; trên elip, chúng xa nhau ở gần F và dồn lại ở đầu xa. Bên phải: diện tích quét được từ F theo thời gian; hai đường thẳng từ không, đường của đường tròn dốc hơn và đạt pi a bình phương, đường của elip đạt pi a b, cả hai tại cùng thời điểm T."}
Một đường tròn và một elip với $e = 0{,}8$ có cùng $a$ và cùng tiêu điểm $F$. (a) Các chấm đánh dấu từng phần mười hai của chu kì trên mỗi quỹ đạo, bắt đầu từ điểm bên phải. Hai quỹ đạo cắt nhau tại hai đầu mút của trục nhỏ của elip, nơi $r = a$. (b) Diện tích quét được từ $F$ tăng với tốc độ không đổi $h/2$. Elip có diện tích nhỏ hơn, $\pi ab = 0{,}6\,\pi a^2$. Nó cũng có $h$ nhỏ hơn, theo cùng hệ số $\sqrt{1 - e^2} = 0{,}6$. Vậy cả hai quỹ đạo đi hết trong cùng thời gian $T = 2\pi ab/h$.
:::

Trước hết, hãy thử với Mặt Trăng. Với $m_\text{Moon}/M_\oplus = 0{,}0123$, chu kì của Mục 12.1 giảm theo hệ số $1/\sqrt{1{,}0123}$, từ 27,45 ngày xuống 27,28 ngày. Chu kì đo được là 27,32 ngày, nên khoảng chênh giảm từ 0,5 phần trăm xuống 0,15 phần trăm. Phần còn lại chủ yếu do Mặt Trời, vốn kéo Trái Đất và Mặt Trăng với những lực khác nhau.

Sau đó, hãy thử với các hành tinh. Trên @fig:t2-a3-planets (b), các điểm rỗng cho $1 + m/M_\odot$, với $m$ là khối lượng của hành tinh và của các hành tinh bên trong quỹ đạo của nó. Với Sao Thổ, Sao Thiên Vương và Sao Hải Vương, số liệu khớp với các điểm này trong phạm vi một hoặc hai thanh sai số. Với Sao Mộc, số liệu cho $1 + (0{,}60 \pm 0{,}06) \times 10^{-3}$, trong khi điểm rỗng của nó ở $1 + 0{,}96 \times 10^{-3}$. Dấu và cỡ độ lớn phù hợp, nhưng số liệu thấp hơn quá một phần ba. Định luật hai vật bỏ qua các hành tinh khác, mà Sao Thổ kéo Sao Mộc với lực bằng tới 6 phần vạn lực kéo của Mặt Trời. Một mô hình máy tính của Mặt Trời, Sao Mộc và Sao Thổ, bắt đầu từ các vị trí của Horizons và đo theo cùng cách, cho giá trị của số liệu là 0,60. Khi bỏ Sao Thổ ra, cùng mô hình đó cho điểm rỗng. Vậy lực kéo của Sao Thổ gây ra khoảng chênh, theo hai cách. Thứ nhất, lực kéo trung bình của Sao Thổ, trải đều quanh quỹ đạo của nó, hướng ra ngoài và bớt đi một chút lực kéo của Mặt Trời. Điều này làm giá trị giảm khoảng 0,05 phần nghìn ở mọi lúc. Thứ hai, phần còn lại của khoảng chênh là do cách đo $a$. Sao Thổ làm hình dạng quỹ đạo của Sao Mộc thay đổi chậm, và nửa tổng của khoảng cách nhỏ nhất và lớn nhất khi đó không phải là $a$ của định luật ở độ chính xác này. Trong mô hình, mỗi khoảng 1000 năm từ năm 1525 đến năm 11525 cho một giá trị giữa 0,57 và 0,93 phần nghìn.

## Cân Mặt Trời, các hành tinh và các ngôi sao {#sec:weighing}

Bạn không thể đặt Mặt Trời lên cân, nhưng @eq:kepler-third-law biến một chu kì và một kích thước thành một khối lượng. Nó cho $G(m_1 + m_2)$, nên bạn cân cả cặp, không phải một vật. Khi một khối lượng lớn hơn nhiều, bạn cân được khối lượng đó.

Trước hết là Mặt Trời. Trái Đất đi quanh Mặt Trời trong $T = 365{,}256\ \mathrm{d}$ với $a = 1\ \mathrm{au}$. Vậy $G(M_\odot + M_\oplus) = 4\pi^2a^3/T^2 = 1{,}327\,13 \times 10^{20}\ \mathrm{m^3/s^2}$. Trái Đất chỉ thêm vào 3 phần triệu, nên đây là $GM_\odot$. Để có khối lượng, ta chia cho $G = \const[6]{G}$ và được $M_\odot = 1{,}988\,4 \times 10^{30}\ \mathrm{kg}$. Từ các quỹ đạo, ta biết tích $GM_\odot$ đến mười chữ số. Khối lượng thì ta chỉ biết đến năm chữ số, vì $G$ rất khó đo.

Tiếp theo là Sao Mộc, từ các vệ tinh của nó. Callisto, vệ tinh lớn ở ngoài cùng, có $a = 1{,}882\,75 \times 10^6\ \mathrm{km}$ và $T = 16{,}6890\ \mathrm{d}$ trong số liệu Horizons. Định luật cho $GM = 1{,}267\,21 \times 10^{17}\ \mathrm{m^3/s^2}$, nên Sao Mộc có $1{,}898\,6 \times 10^{27}\ \mathrm{kg}$, gấp 318 lần khối lượng Trái Đất. Ganymede cho cùng giá trị đến 4 phần triệu. Nhưng Io, vệ tinh lớn ở gần nhất, cho một giá trị lớn hơn 4 phần vạn. Lí do là hình dạng của Sao Mộc: nó tự quay một vòng trong 10 giờ và phình ra ở xích đạo. Ở gần hành tinh, chỗ phình thêm một chút vào lực hút của một chất điểm, và Io chịu ảnh hưởng này nhiều nhất. Tàu vũ trụ Juno đã đo chỗ phình qua con số $J_2 = 0{,}014\,697$ [@iess2018]. Với một vệ tinh trong mặt phẳng xích đạo, chỗ phình làm lực hút lớn thêm một phần $\tfrac32 J_2 (R/a)^2$, với $R = 71\,492\ \mathrm{km}$ là bán kính của Sao Mộc. Phần này là 6,3 phần vạn với Io và 0,3 phần vạn với Callisto. Giá trị từ Io còn chứa khối lượng của Io, 0,5 phần vạn. Giá trị từ Callisto còn chứa khối lượng của Callisto và lực hút của ba vệ tinh ở bên trong quỹ đạo của nó, 2,4 phần vạn. Bỏ các phần này đi thì cả hai vệ tinh đều cho $GM$ của Sao Mộc theo số liệu Juno đến 4 phần triệu, và Sao Mộc không kể các vệ tinh có $1{,}898\,1 \times 10^{27}\ \mathrm{kg}$. @fig:jupiter-moons vẽ các phần này cho Io và Callisto.

::: figure fig:jupiter-moons {fig=m1-12-jupiter-moons width=1.0 alt="Một biểu đồ gồm hai nhóm ba hàng, cho Io và cho Callisto, trên một thang tính bằng phần vạn. Với Io, một thanh từ không đến 6,77 cho giá trị từ định luật 3; một mũi tên bớt đi 6,33 cho chỗ phình của Sao Mộc, và một mũi tên ngắn bớt đi 0,47 cho khối lượng của Io, kết thúc gần không. Với Callisto, một thanh đến 2,73; một mũi tên bớt đi 0,32 cho chỗ phình và một mũi tên bớt đi 2,39 cho các vệ tinh, kết thúc gần không."}
Cân Sao Mộc bằng Io và bằng Callisto, từ số liệu Horizons. Thang đo cho $4\pi^2a^3/(T^2GM_\mathrm{J}) - 1$ tính bằng phần vạn, trong đó $GM_\mathrm{J}$ là giá trị của Sao Mộc không kể các vệ tinh theo số liệu Juno. Mỗi thanh là giá trị của định luật 3 cho một vệ tinh. Các mũi tên bớt đi những phần không phải là khối lượng của Sao Mộc: chỗ phình của Sao Mộc, khối lượng của chính vệ tinh đó, và với Callisto là lực hút của ba vệ tinh bên trong quỹ đạo của nó. Với cả hai vệ tinh, các mũi tên kết thúc cách không trong phạm vi 4 phần triệu.
:::

Với [các sao đôi]{.idx key="sao đôi"}, ta đi thêm được một bước và tìm ra cả hai khối lượng. Hai ngôi sao đi quanh khối tâm chung của chúng, và kính thiên văn có thể theo dõi cả hai. Chu kì và kích thước của quỹ đạo tương đối cho tổng các khối lượng theo @eq:kepler-third-law. Kích thước của hai quỹ đạo quanh $C$ cho tỉ số các khối lượng, vì theo @eq:two-body-positions chúng tỉ lệ theo $m_2 : m_1$. Hai điều này cùng nhau cho từng khối lượng. Phần lớn những gì ta biết về khối lượng của các ngôi sao là nhờ những cặp như vậy.

::: example ex:binary-masses (Cân một sao đôi)
Một sao đôi có quỹ đạo tương đối với $a = 20\ \mathrm{au}$ và chu kì $T = \qty{50}{yr}$. Ngôi sao sáng hơn chuyển động trên một elip quanh khối tâm chung, lớn bằng một nửa elip của ngôi sao mờ hơn. Tìm hai khối lượng theo đơn vị khối lượng Mặt Trời.

Đo $a$ bằng đơn vị thiên văn và $T$ bằng năm. Với Trái Đất quanh Mặt Trời, $a = 1$ và $T = 1$, nên $4\pi^2/(GM_\odot) = 1$ trong các đơn vị này, và @eq:kepler-third-law có dạng
$$ \frac{m_1 + m_2}{M_\odot} = \frac{a^3}{T^2}. $$
Điều này cho $(m_1 + m_2)/M_\odot = 20^3/50^2 = 3{,}2$, nên $m_1 + m_2 = 3{,}2\,M_\odot$. Ngôi sao sáng hơn có quỹ đạo nhỏ hơn, nên nó nặng hơn, với $m_1/m_2 = 2$. Khi đó $m_1 = 2{,}13\,M_\odot$ và $m_2 = 1{,}07\,M_\odot$.
:::

::: check chk:orbit-third-law
1. Hai ngôi sao có khối lượng bằng nhau đi quanh nhau. Khối tâm chung ở đâu? Quỹ đạo của chúng so với nhau thế nào?
2. Sao Diêm Vương và vệ tinh Charon của nó có tỉ số khối lượng 0,12, và khoảng cách giữa chúng là $19\,600\ \mathrm{km}$. Khối tâm chung cách tâm Sao Diêm Vương bao xa? Bán kính Sao Diêm Vương là $1188\ \mathrm{km}$. Khối tâm chung có nằm trong Sao Diêm Vương không?
3. Một hành tinh có khối lượng bằng $1/1000$ khối lượng ngôi sao của nó. Chu kì của nó khác bao nhiêu so với chu kì mà định luật với ngôi sao đứng yên dự đoán?
4. Vì sao định luật 3 cho $GM$ của một hành tinh với nhiều chữ số hơn hẳn khối lượng $M$ của nó?
:::
