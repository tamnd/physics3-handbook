---
title: Các mode của trống
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/03-bsl-drum.md
source_hash: "65604d9e"
translator: agent
reviewed_by: ""
---

Hai đầu dây đàn định ra các tần số của dây. Mặt trống chỉ có một vành tròn, và vành ấy làm cùng việc đó. Mục này tìm tần số của một mặt trống lí tưởng, vẽ các đường nút của nó, và hỏi một cú gõ làm những mode nào ngân lên. Cuối mục là những gì trống thật làm khác đi. M2, Chương 11 lấy các không điểm của trống từ một bảng; ở đây chúng đến từ @sec:bsl-functions.

## Vành chọn tần số

Phần theo góc là $\cos n\varphi$ hoặc $\sin n\varphi$, còn phần theo bán kính phải hữu hạn ở tâm, nên nó là $J_n(kr)$. Vành $r = a$ được giữ đứng yên, nên $J_n(ka) = 0$. Vậy $ka$ phải là một không điểm của $J_n$, $ka = j_{n,k}$. Với $k = \omega/c$, các mode của mặt trống là
$$ u_{n,k} = J_n\!\left(\frac{j_{n,k}\,r}{a}\right)\bigl(A\cos n\varphi + B\sin n\varphi\bigr)\cos\omega_{n,k}t , \qquad \omega_{n,k} = \frac{j_{n,k}\,c}{a} . $$ {#eq:bsl-drum-modes}
Mỗi nghiệm này là một **mode của màng**: cả mặt trống dao động với một tần số, hình dạng giữ nguyên, chỉ độ cao thay đổi theo thời gian. Tần số là $f_{n,k} = j_{n,k}c/(2\pi a)$. Mặt trống lớn hơn hay chùng hơn thì trầm hơn, như dây dài hơn hay chùng hơn. Tỉ số giữa các tần số không phụ thuộc $a$ hay $c$. Đó là tỉ số giữa các không điểm, $1$, $1{,}593$, $2{,}136$, $2{,}295$ và cứ thế, những con số lạ của @fig:bsl-opening.

Với $n \ge 1$, mỗi tần số ứng với hai mode, một với $\cos n\varphi$ và một với $\sin n\varphi$. Mode thứ hai là mode thứ nhất xoay đi nửa góc giữa hai đường kính nút kề nhau. Trên một mặt trống hoàn hảo, hai mode có cùng tần số. Trên mặt trống thật, một chút không đều tách cặp ấy thành hai tần số sát nhau, và tiếng trống bị phách.

::: example ex:bsl-drum-frequencies (Tần số của một mặt trống)
Mặt trống của @ex:bsl-head-tension có $S = \qty{2.0e3}{N/m}$, $\sigma = \qty{0.26}{kg/m^2}$ và bán kính $a = \qty{15}{cm}$. Tìm tần số của sáu mode đầu.

*Ước lượng.* Một dây dài bằng đường kính, có sóng chạy cùng tốc độ, có $f = c/(4a) = \qty{146}{Hz}$. Mặt trống được giữ khắp xung quanh, nên cứng hơn, và tần số thấp nhất của nó hẳn phải cao hơn.

*Lời giải.* Tốc độ sóng là $c = \sqrt{S/\sigma} = \qty{87.7}{m/s}$, nên $c/(2\pi a) = \qty{93.06}{Hz}$. Nhân với các không điểm của @tbl:bsl-zeros:

| mode $(n, k)$ | (0,1) | (1,1) | (2,1) | (0,2) | (3,1) | (1,2) |
| --- | --- | --- | --- | --- | --- | --- |
| $j_{n,k}$ | 2,4048 | 3,8317 | 5,1356 | 5,5201 | 6,3802 | 7,0156 |
| $f$ (Hz) | 224 | 357 | 478 | 514 | 594 | 653 |

: Sáu mode đầu của mặt trống trong @ex:bsl-drum-frequencies. {#tbl:bsl-drum}

*Kiểm tra.* Tần số thấp nhất là \qty{224}{Hz}, cao hơn \qty{146}{Hz} của dây, đúng như ước lượng. Tỉ số $f_{1,1}/f_{0,1} = 357/224 = 1{,}59$ khớp với $3{,}8317/2{,}4048 = 1{,}593$.
:::

## Đường nút

Một mode đứng yên dọc các đường nút của nó, nơi $u_{n,k} = 0$ ở mọi thời điểm. Thừa số $\cos n\varphi$ bằng không trên $n$ đường kính, chia mặt trống thành $2n$ múi bằng nhau. Thừa số $J_n(j_{n,k}r/a)$ bằng không ở nơi $j_{n,k}r/a$ là một trong các không điểm trước đó $j_{n,1}, \dots, j_{n,k-1}$. Điều này cho $k - 1$ đường tròn bên trong vành. Vậy mode $(n, k)$ có $n$ đường kính nút và $k - 1$ đường tròn nút (@fig:bsl-drum-mode). Mode $(0, 2)$ có một đường tròn, tại $r = (2{,}4048/5{,}5201)\,a = 0{,}436\,a$. Trên mặt trống của @ex:bsl-drum-frequencies, đường tròn ấy cách tâm \qty{6.5}{cm}. Sát mỗi đường nút, hai bên mặt trống chuyển động ngược chiều nhau.

::: figure fig:bsl-drum-mode {fig=f4-10-drum-mode width=1 interactive=bsl-drum}
Mode của màng $(1, 2)$ trên một mặt trống. (a) Mặt trống nhìn xiên ở đỉnh dao động, vành giữ phẳng. Một nửa nhô lên, nửa kia lõm xuống, và mỗi nửa lại đổi dấu ở đường tròn nút. (b) Hình dạng dọc đường kính $\varphi = 0$, $J_1(7{,}0156\,r/a)$, với không điểm tại $r = 0{,}546\,a$ (chấm). Trong hình động, chọn $n$ từ $0$ tới $3$ và $k$ từ $1$ tới $3$, rồi cho thời gian chạy qua một chu kì. Các số đọc cho tỉ số tần số so với tần số thấp nhất, tần số trên mặt trống của @ex:bsl-drum-frequencies, và số đường kính nút cùng số đường tròn nút.
:::

Cát rắc trên một tấm đang rung sẽ dồn về các đường nút, nơi tấm không hất nó đi. Trên mặt trống được loa kích rung cũng vậy. Khi đó mỗi tần số của @tbl:bsl-drum vẽ ra một hình riêng gồm các đường kính và đường tròn.

## Gõ vào đâu

Dùi chạm mặt trống tại một điểm $\mathbf{r}_0$ trong một khoảnh khắc. Ngay sau cú gõ mặt trống vẫn phẳng, nhưng điểm bị gõ đang chuyển động. Viết vận tốc ban đầu ấy thành tổng các mode, như Chương 8 đã viết một hình dạng ban đầu. Theo @eq:bsl-orthogonality, phần của mode $\psi$ là $\psi(\mathbf{r}_0)$ chia cho $\int\psi^2\,\mathrm{d}A$. Một mode khởi động tỉ lệ với độ cao của chính nó tại điểm bị gõ. Năng lượng nó nhận được là
$$ E_{n,k} \propto \frac{\psi_{n,k}(\mathbf{r}_0)^2}{\int\psi_{n,k}^2\,\mathrm{d}A} , \qquad \psi_{n,k} = J_n\!\left(\frac{j_{n,k}\,r}{a}\right)\cos n\varphi . $$ {#eq:bsl-strike}
Quy tắc rút ra khá gọn. Gõ đúng lên một đường nút của mode nào thì mode ấy hoàn toàn không ngân.

Tại tâm, mọi $J_n$ với $n \ge 1$ đều bằng không, nên gõ ở đó chỉ nuôi các mode có $n = 0$. Trong sáu mode của @fig:bsl-opening, chỉ $(0, 1)$ và $(0, 2)$ ngân, và tiếng trống là một tiếng thụp đục. Gõ ở giữa tâm và vành thì cả sáu mode đều ngân, nhưng $(0, 2)$ chỉ ngân yếu, vì đường tròn nút của nó ở $0{,}436\,a$ đi qua gần đó (@fig:bsl-strike). Các mode có $n \ge 1$ xoay sao cho điểm bị gõ nằm trên một đỉnh của $\cos n\varphi$. Các mode đôi của chúng, với $\sin n\varphi$, có một đường kính nút đi qua điểm ấy nên im lặng.

::: figure fig:bsl-strike {fig=f4-10-strike width=1}
Năng lượng mà một cú gõ gọn truyền cho sáu mode của @fig:bsl-opening, theo @eq:bsl-strike, chia cho năng lượng của mode $(0, 1)$. (a) Gõ ở tâm: chỉ $(0, 1)$ và $(0, 2)$ ngân, với $(0, 2)$ ở mức $2{,}33$. (b) Gõ ở giữa tâm và vành: $(1, 1)$ $2{,}50$, $(2, 1)$ $2{,}16$, $(0, 2)$ $0{,}15$, $(3, 1)$ $1{,}57$ và $(1, 2)$ $0{,}24$. Các hình nhỏ cho biết dùi gõ vào đâu.
:::

Cú gõ lí tưởng cho các mode cao năng lượng bằng hoặc hơn mode thấp nhất. Dùi thật có đầu bọc nỉ rộng vài xentimét, và chạm mặt trống trong vài mili giây. Cả hai điều đó làm cú gõ êm đi, nên nó nuôi các mode có bước sóng ngắn và tần số cao ít hơn mức @eq:bsl-strike nói.

## Trống thật

Các tỉ số $1{,}593$, $2{,}136$ và $2{,}295$ cách xa $2$, $3$ và $4$, nên một mặt trống lí tưởng không có cao độ rõ. Trống định âm (timpani) thì có. Mặt trống của nó nằm trên một cái nồi kín, và khi chuyển động nó đẩy không khí ở cả hai phía. Không khí ấy cộng thêm vào khối lượng của mặt trống, và cộng nhiều nhất cho các mode thấp, vì sóng dài của chúng kéo theo lớp không khí dày nhất. Các mode $(1, 1)$, $(2, 1)$ và $(3, 1)$ của một mặt trống tự do có tỉ số $1 : 1{,}340 : 1{,}665$. Khi chịu tải của không khí, chúng dịch tới gần $2 : 3 : 4$, và tai nghe ra một cao độ [@fletcher1998]. Mode $(0, 1)$ đẩy không khí như một pít-tông và phát năng lượng của nó thành âm thanh nhanh, nên nó tắt trong chưa đầy một giây. Người chơi gõ vào mặt trống ở chỗ cách vành khoảng một phần tư bán kính. Theo @eq:bsl-strike, ở đó mode $(0, 1)$ nhận một phần nhỏ, còn các mode $(1, 1)$, $(2, 1)$ và $(3, 1)$, những mode mang cao độ, nhận gấp bốn tới tám lần.

::: check chk:bsl-drum
1. Lực căng $S$ của mặt trống trong @ex:bsl-drum-frequencies phải thay đổi bao nhiêu để nâng tần số thấp nhất từ \qty{224}{Hz} lên \qty{262}{Hz}?
2. Mode $(2, 3)$ có bao nhiêu đường kính nút và bao nhiêu đường tròn nút? Các đường tròn ấy ở bán kính nào?
3. Một mặt trống bị gõ đúng lên đường tròn nút của mode $(0, 2)$. Trong sáu mode của @fig:bsl-opening, những mode nào im lặng?
:::
