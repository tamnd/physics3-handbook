---
title: Giới hạn của cơ học Newton
source: content/M1-mechanics/13-accelerated-frames/07-limits.md
source_hash: "ef3f1012"
translator: agent:m1ch13
reviewed_by: ""
---

Bản đồ trên điện thoại của bạn hoạt động nhờ đồng hồ của các vệ tinh GPS, và các đồng hồ này đã được chỉnh cho chạy chậm đi trước khi phóng. Các định luật Newton không cho lí do nào để làm vậy. Trong tập này, ta đã dùng chúng cho ô tô, hành tinh, con lắc và tên lửa, và chúng phù hợp với mỗi phép đo trong phạm vi độ chính xác của nó. Nhưng chúng không chính xác tuyệt đối. Chúng sai với những vật chuyển động với tốc độ gần tốc độ ánh sáng $c$, với đồng hồ và quỹ đạo trong trường hấp dẫn mạnh, và với những vật nhỏ cỡ nguyên tử. Mục này chỉ ra mỗi chỗ sai bằng một con số, và cho biết sai số của cơ học Newton lớn đến đâu ở những nơi ta dùng nó.

## Tốc độ gần tốc độ ánh sáng {#sec:fast-electrons}

Trong cơ học Newton, động lượng của một vật là $m\mathbf{v}$, và một lực không đổi có thể đẩy một vật tới bất kì tốc độ nào. Thuyết tương đối hẹp, chủ đề của Tập R1, thay động lượng bằng

$$ \mathbf{p} = \gamma m\mathbf{v}, \qquad \gamma = \frac{1}{\sqrt{1 - v^2/c^2}}. $$ {#eq:lorentz-factor}

[Hệ số Lorentz]{.idx key="hệ số Lorentz"} $\gamma$ bằng 1 khi vật đứng yên và tăng không giới hạn khi $v$ tiến gần $c$. Vì thế không vật nào có khối lượng đạt tới $c$. Với một vật chậm, $\gamma - 1$ xấp xỉ $v^2/2c^2$, và động lượng của Newton là một phép gần đúng tốt.

::: example ex:momentum-correction (Hiệu chỉnh động lượng của một ô tô và của một electron)
Tìm $\gamma - 1$, phần mà động lượng theo thuyết tương đối lớn hơn $m v$, cho một ô tô với $v = \qty{30}{m/s}$ và cho một electron với $v = 0{,}1c$.

*Lời giải.* Với ô tô, $v/c = 1{,}0 \times 10^{-7}$, nên

$$ \gamma - 1 = \frac{v^2}{2c^2} = 5.0 \times 10^{-15}. $$

Với electron, $v^2/c^2 = 0{,}01$, và @eq:lorentz-factor cho $\gamma = 1/\sqrt{0{,}99} = 1{,}00504$. Động lượng của nó lớn hơn $m v$ 0,5 phần trăm.

*Kiểm tra.* Không đồng hồ tốc độ hay cái cân nào thấy được một phần $10^{15}$, nên với ô tô, động lượng của Newton là chính xác cho mọi mục đích. Ở $0{,}1c$, electron chuyển động với $\qty{3.0e7}{m/s}$, và phần hiệu chỉnh vẫn nhỏ. Nó tăng nhanh khi gần $c$. @fig:lorentz-correction vẽ $\gamma - 1$ theo tốc độ.
:::

::: figure fig:lorentz-correction {fig=m1-13-lorentz-correction width=1.0 alt="Hai đồ thị gamma trừ 1 theo tốc độ tính theo phần của tốc độ ánh sáng. Bên trái, cả hai trục theo thang logarit, tốc độ từ 10 mũ trừ 8 đến 1: gamma trừ 1 và v bình phương chia cho 2 c bình phương nằm trên cùng một đường thẳng, với các điểm cho một ô tô gần 10 mũ trừ 15, một vệ tinh GPS gần 10 mũ trừ 10, một electron ở 0,1 c và electron của một đèn hình tivi. Bên phải, trên thang tuyến tính từ 0 đến 1: đường cong liền của thuyết tương đối nằm gần đường cong nét đứt v bình phương chia cho 2 c bình phương đến khoảng 0,3, rồi uốn lên và tăng không giới hạn khi gần đường nét đứt tại 1. Các điểm đánh dấu đèn hình tivi và một electron của Bertozzi ở 0,86 c."}
Phần hiệu chỉnh $\gamma - 1$ cho động lượng của Newton theo tốc độ $v/c$. (a) Trên thang logarit, $\gamma - 1$ bằng $v^2/2c^2$ với các vật chậm: ô tô của @ex:momentum-correction, một vệ tinh GPS, electron ở $0{,}1c$ và electron của một đèn hình tivi. (b) Trên thang tuyến tính, đường cong của thuyết tương đối rời khỏi $v^2/2c^2$ khi tốc độ lớn hơn khoảng $0{,}3c$ và tăng không giới hạn khi gần $c$. Các điểm là đèn hình tivi, ở $0{,}302c$, và một electron của Bertozzi ở 0,5 MeV, ở $0{,}86c$.
:::

Electron dễ dàng đạt tới những tốc độ như vậy. Trong đèn hình của một chiếc tivi cũ, một hiệu điện thế 25 kV cho mỗi electron động năng 25 keV. Công thức $K = \tfrac12 m v^2$ của Newton khi đó cho $v = 0{,}313c$. Thuyết tương đối cho $\gamma = 1{,}0489$ và $v = 0{,}302c$, nên tốc độ theo Newton lớn quá 3,6 phần trăm. Năm 1964, William Bertozzi đo tốc độ của các electron từ một máy gia tốc bằng thời gian chúng bay qua 8,4 m [@bertozzi1964]. Ở 0,5 MeV, công thức của Newton cho $1{,}40c$, và ở 15 MeV nó cho $7{,}66c$. Các tốc độ đo được là khoảng $0{,}86c$ và gần bằng $c$, đúng như thuyết tương đối nói. @fig:electron-speed vẽ hai đường cong.

::: figure fig:electron-speed {fig=m1-13-electron-speed width=0.7}
Tốc độ của một electron theo động năng $K$ của nó, trên thang logarit từ 1 keV đến 100 MeV. Công thức $v = \sqrt{2K/m}$ của Newton tăng không giới hạn và vượt qua $c$ ở 255 keV. Công thức của thuyết tương đối uốn cong và luôn ở dưới $c$. Hai công thức khác nhau 1 phần trăm ở 6,8 keV. Các dấu chỉ 25 keV, các electron của một đèn hình tivi cũ, và 0,5 MeV và 15 MeV, hai mức năng lượng trong thí nghiệm của Bertozzi.
:::

## Đồng hồ trên quỹ đạo {#sec:gps-clocks}

Các vệ tinh của [Hệ thống Định vị Toàn cầu]{.idx} (GPS) mang [đồng hồ nguyên tử]{.idx}. Một máy thu tìm vị trí của nó từ các thời điểm tín hiệu của bốn vệ tinh trở lên tới nơi. Sai 1 ns về thời gian là sai 30 cm về khoảng cách, vì ánh sáng đi được 30 cm trong 1 ns. Cơ học Newton có một thời gian chung cho mọi đồng hồ. Thuyết tương đối có hai hiệu chỉnh cho nó.

Một đồng hồ chuyển động với tốc độ $v$ chạy chậm đi một phần $v^2/2c^2$ (Tập R1). Một đồng hồ ở cao hơn trong trường hấp dẫn của Trái Đất chạy nhanh hơn (Tập R2). Xét một đồng hồ cách tâm $r$ và một đồng hồ trên mặt đất cách tâm $R$. Đồng hồ ở cao hơn chạy nhanh thêm một phần $(GM_E/c^2)(1/R - 1/r)$. Hai phần đó là

$$ -\frac{v^2}{2c^2} ,\qquad \frac{GM_E}{c^2}\left(\frac{1}{R} - \frac{1}{r}\right). $$ {#eq:gps-rates}

::: example ex:gps-clocks (Các đồng hồ của GPS)
Một vệ tinh GPS chuyển động trên một đường tròn bán kính $r = \qty{26560}{km}$ với tốc độ $v = \qty{3874}{m/s}$. Mỗi ngày, đồng hồ của nó nhanh hay chậm bao nhiêu so với một đồng hồ trên mặt đất? Lấy $GM_E = \const{GM_E}$, nên với $G = \const[5]{G}$, khối lượng của Trái Đất là $M_E = \qty{5.9722e24}{kg}$. Lấy bán kính trung bình của Trái Đất $R = \const{R_E_mean}$, và bỏ qua sự quay của Trái Đất.

*Lời giải.* Tốc độ làm đồng hồ chậm đi, theo @eq:gps-rates,

$$ \frac{v^2}{2c^2} \times \qty{86400}{s} = \qty{7.21}{µs}. $$

Độ cao làm nó nhanh thêm

$$ \frac{GM_E}{c^2}\left(\frac{1}{R} - \frac{1}{r}\right) \times \qty{86400}{s} = \qty{45.72}{µs}. $$

Phần nhanh thêm tổng cộng là $45{,}72 - 7{,}21 = 38{,}51$, tức 38,5 µs mỗi ngày.

*Kiểm tra.* Trong 38,5 µs, ánh sáng đi được 11,5 km. Một máy thu dùng các đồng hồ có sai số này sẽ sai hàng kilômét chỉ trong một ngày. Mô hình đầy đủ của Ashby, có tính sự quay của Trái Đất và hình dẹt của nó, cho 38,6 µs mỗi ngày [@ashby2003]. Các đồng hồ của GPS được chỉnh trước khi phóng để chạy chậm đi 4,465 phần $10^{10}$, và điều đó khử phần chênh lệch.
:::

@fig:gps-clocks vẽ hai phần và tổng của chúng. Các hiệu chỉnh chỉ là những phần $10^{10}$, nhưng một hệ thống đo khoảng cách đến từng mét bằng tín hiệu đi với tốc độ ánh sáng cần đến chúng. Mỗi vị trí từ GPS phụ thuộc vào thuyết tương đối.

::: figure fig:gps-clocks {fig=m1-13-gps-clocks width=0.7}
Phần nhanh thêm mỗi ngày của một đồng hồ GPS so với một đồng hồ trên mặt đất, tính bằng micrô giây. Tốc độ của vệ tinh làm nó chậm đi 7,2 µs; độ cao của nó trong trường hấp dẫn của Trái Đất làm nó nhanh thêm 45,7 µs. Phần nhanh thêm tổng cộng là 38,5 µs mỗi ngày, thời gian ánh sáng đi qua 11,5 km.
:::

## Điểm cận nhật của Sao Thủy {#sec:mercury}

Theo Chương 12, một hành tinh chỉ chịu lực hút của Mặt Trời chuyển động trên một elip không quay. Các hành tinh khác cũng hút, nên elip của mỗi hành tinh quay chậm. Điểm của quỹ đạo gần Mặt Trời nhất, điểm cận nhật, chuyển động quanh Mặt Trời. Với [Sao Thủy]{.idx key="Sao Thủy!điểm cận nhật của"}, độ quay đo được là khoảng 575 giây cung mỗi thế kỉ so với các ngôi sao. Lực hấp dẫn Newton với lực hút của các hành tinh khác cho khoảng 532. Năm 1859, [Urbain Le Verrier]{.idx key="Le Verrier, Urbain"} nhận ra rằng phần chênh lệch không thể giải thích được. Ngày nay nó là 43 giây cung mỗi thế kỉ.

Thuyết tương đối rộng (Tập R2) giải thích được nó. Trong mỗi vòng, quỹ đạo quay một góc

$$ \Delta\phi = \frac{6\pi GM_\odot}{a(1 - e^2)c^2}, $$

với $a$ là bán trục lớn và $e$ là tâm sai của Chương 12. Với Sao Thủy, $a = \qty{5.791e10}{m}$ và $e = 0{,}2056$, nên $\Delta\phi = \qty{5.02e-7}{rad}$ trong mỗi vòng. Sao Thủy đi quanh Mặt Trời một vòng trong 87,97 ngày, 415,2 lần mỗi thế kỉ, nên quỹ đạo quay 43,0 giây cung mỗi thế kỉ. Các phép đo phù hợp với con số này đến vài phần nghìn [@will2014]. @fig:mercury-perihelion vẽ elip đang quay.

::: figure fig:mercury-perihelion {fig=m1-13-mercury-perihelion width=0.6}
Quỹ đạo của Sao Thủy quay chậm quanh Mặt Trời, và điểm cận nhật của nó dịch chuyển. Hình vẽ làm độ quay lớn hơn rất nhiều và elip dẹt hơn, để thấy được độ quay. Độ quay thêm thật sự theo thuyết tương đối rộng là 43 giây cung mỗi thế kỉ. Với tốc độ đó, một vòng đầy đủ mất khoảng 3 triệu năm.
:::

Trong hấp dẫn, con số nhỏ đo sai số của cơ học Newton là $GM/(rc^2)$, ở khoảng cách $r$ tới một vật khối lượng $M$. Nó bằng $2{,}5 \times 10^{-8}$ ở quỹ đạo Sao Thủy, $7{,}0 \times 10^{-10}$ ở bề mặt Trái Đất và $1{,}7 \times 10^{-10}$ ở quỹ đạo một vệ tinh GPS. Những con số này đặt độ lớn cho các hiệu chỉnh của mục này.

## Nguyên tử {#sec:atoms}

Cơ học Newton với lực điện có thể cho một nguyên tử hiđrô: một electron trên một quỹ đạo quanh một proton, như một hành tinh quanh Mặt Trời. Nhưng một electron chuyển động trên đường cong thì bức xạ ánh sáng (Tập E1). Nó sẽ mất năng lượng và xoắn ốc rơi vào proton trong khoảng $1{,}6 \times 10^{-11}$ s. Nguyên tử bền, nên mô hình này sai.

Cơ học lượng tử (Tập Q1) cho mỗi vật một bước sóng $h/(m v)$, với $h$ là hằng số Planck. Một electron trong nguyên tử hiđrô chuyển động với khoảng $v = \qty{2.19e6}{m/s}$, nên bước sóng của nó là $\qty{3.3e-10}{m}$, gấp ba lần đường kính của nguyên tử, $\qty{1.06e-10}{m}$. Không thể bỏ qua sóng, và khái niệm đường đi không còn dùng được. Với một ô tô 1000 kg chạy 30 m/s, bước sóng là $\qty{2.2e-38}{m}$, nhỏ hơn một proton rất nhiều. Với mọi vật ta nhìn thấy được, sóng không lộ ra.

## Cơ học Newton đúng ở đâu {#sec:newton-domain}

Cơ học Newton không sai. Nó là giới hạn của thuyết tương đối khi $v/c$ và $GM/(rc^2)$ nhỏ, và là giới hạn của [cơ học lượng tử]{.idx} khi bước sóng $h/(mv)$ nhỏ so với kích thước của chuyển động. Trong miền đó, sai số của nó nhỏ như những con số này. @fig:newton-domain-map vẽ miền đó trên một bản đồ tốc độ theo kích thước.

| Trường hợp | Con số nhỏ | Độ lớn |
| --- | --- | --- |
| Một ô tô chạy 30 m/s | $v^2/2c^2$ | $5{,}0 \times 10^{-15}$ |
| Một vệ tinh GPS | $GM_E/(rc^2)$ | $1{,}7 \times 10^{-10}$ |
| Sao Thủy | $GM_\odot/(rc^2)$ | $2{,}5 \times 10^{-8}$ |
| Một electron ở 25 keV | $\gamma - 1$ | $0{,}049$ |
| Một electron trong nguyên tử hiđrô | bước sóng / kích thước nguyên tử | khoảng 3 |

::: figure fig:newton-domain-map {fig=m1-13-newton-domain-map width=0.8}
Một bản đồ tốc độ của một vật theo kích thước của nó, cả hai trên thang logarit. Cơ học Newton đúng trong miền rộng ở phía dưới bên phải, xa tốc độ ánh sáng và xa kích thước nguyên tử. Cần thuyết tương đối khi gần $c$, ở phía trên, và cơ học lượng tử cho các vật nhỏ và chậm, ở bên trái. Biên lượng tử, với một vật có mật độ của nước, là nơi bước sóng $h/(mv)$ bằng kích thước. Đường nét đứt là cùng biên đó cho một electron, nơi bước sóng $h/(m_e v)$ của nó bằng kích thước; electron trong nguyên tử hiđrô nằm ở bên trái đường đó. Các điểm đánh dấu một ô tô, một vệ tinh GPS, Sao Thủy, các electron của một đèn hình tivi và một electron trong nguyên tử hiđrô.
:::

Một người thiết kế ô tô, một người xây cầu hay một người lập kế hoạch cho một chuyến bay lên Sao Hỏa không cần đến cơ học nào khác. Các tập sau đưa các định luật Newton đi xa hơn, và các tập R1, R2 và Q1 cho thấy điều gì thay thế chúng ở các giới hạn của chúng.

::: check chk:limits
1. Ở tốc độ nào, tính theo phần của $c$, thì $\gamma - 1 = 0{,}01$?
2. Nếu các đồng hồ của GPS không được hiệu chỉnh, chúng sẽ nhanh thêm bao nhiêu trong một tuần? Ánh sáng đi được bao xa trong thời gian đó?
3. Sao Thủy đi quanh Mặt Trời bao nhiêu lần trong một thế kỉ? Dùng điều đó để đổi $\qty{5.02e-7}{rad}$ mỗi vòng thành giây cung mỗi thế kỉ.
4. Một hạt bụi khối lượng $10^{-15}$ kg chuyển động với 1 mm/s. Tìm bước sóng $h/(mv)$ của nó. Cơ học Newton có đúng với nó không?
:::
