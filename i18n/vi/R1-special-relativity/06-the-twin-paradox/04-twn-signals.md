---
title: "Mỗi người thấy gì: các tín hiệu của từng năm"
source: content/R1-special-relativity/06-the-twin-paradox/04-twn-signals.md
source_hash: "42dfb547"
translator: agent
reviewed_by: ""
---

Các đường cùng thời điểm là thứ ta vẽ ra, không phải thứ ta nhìn thấy. Không người nào có thể nhìn đồng hồ của người kia "lúc này", vì ánh sáng cần thời gian để vượt qua khoảng cách giữa hai người. Điều mỗi người làm được là quan sát. Cho mỗi người gửi một tín hiệu vô tuyến vào mỗi sinh nhật theo đồng hồ của mình, tức là mỗi năm thời gian riêng của mình một lần. Mỗi người đếm các tín hiệu tới nơi. Các số đếm không cần chọn hệ quy chiếu nào, và chúng giải quyết nghịch lí lần thứ ba.

## Nhịp của các tín hiệu

::: derivation der:twn-signal-rate (Khoảng thời gian giữa hai tín hiệu)
Xét một nguồn và một máy thu, mỗi cái đứng yên trong một hệ quy chiếu quán tính, rời xa nhau với tốc độ $\beta c$. Nguồn gửi một tín hiệu sau mỗi khoảng $T$ theo đồng hồ của nó. Ta làm việc trong hệ quy chiếu của máy thu. Ở đó đồng hồ của nguồn chạy chậm (@eq:tdl-dilation), nên nguồn gửi các tín hiệu cách nhau $\gamma T$.

Trong khoảng thời gian ấy, nguồn đi xa thêm $\beta c \cdot \gamma T$. Tín hiệu sau phải đi xa hơn chừng ấy, nên nó cần thêm thời gian $\beta\gamma T$. Vì vậy các tín hiệu tới nơi cách nhau

$$
T_{\text{nhận}} = \gamma T + \beta\gamma T = \gamma\,(1 + \beta)\,T .
$$

Với $\gamma = 1/\sqrt{(1 - \beta)(1 + \beta)}$, thừa số này bằng

$$
\gamma\,(1 + \beta) = \frac{1 + \beta}{\sqrt{(1 - \beta)(1 + \beta)}} = \sqrt{\frac{1 + \beta}{1 - \beta}} .
$$

Khi hai vật tiến lại gần nhau, mỗi tín hiệu phải đi ít hơn một quãng ứng với $\beta\gamma T$, và các bước như trên cho $\gamma\,(1 - \beta) = \sqrt{(1 - \beta)/(1 + \beta)}$. Đặt

$$
\kappa = \sqrt{\frac{1 + \beta}{1 - \beta}} ,
$$ {#eq:twn-signal-rate}

thì các tín hiệu tới nơi cách nhau $\kappa T$ khi hai vật rời xa nhau, và cách nhau $T/\kappa$ khi chúng tiến lại gần nhau.
:::

Kết quả chỉ phụ thuộc vào tốc độ mà hai vật rời xa hay tiến lại gần nhau. Theo tiên đề thứ nhất, kết quả như nhau dù vật nào đóng vai máy thu. Ở $0{,}8c$, $\kappa = \sqrt{1{,}8/0{,}2} = 3$. Một người rời xa với tốc độ $0{,}8c$ được thấy già thêm một năm trong mỗi ba năm, còn một người tiến lại gần được thấy già thêm ba năm trong mỗi một năm. Chương 10 gặp lại chính thừa số này trong hiệu ứng Doppler của ánh sáng.

## Các số đếm

::: example ex:twn-signals (Các tín hiệu của từng năm)
*Bài toán.* Hai người của @ex:twn-ages gửi cho nhau một tín hiệu vào mỗi sinh nhật theo đồng hồ của mình. Trong chuyến đi, mỗi người nhận được bao nhiêu tín hiệu, và vào lúc nào?

*Lời giải.* Trước hết là người du hành. Trên chặng đi, Trái Đất rời xa với tốc độ $0{,}8c$, nên các tín hiệu từ nhà tới nơi cách nhau 3 năm theo đồng hồ của người du hành. Trong 3 năm của chặng ấy có một tín hiệu tới nơi, đó là tín hiệu của năm đầu tiên ở nhà, và nó tới người du hành đúng lúc quay đầu. Trên chặng về, Trái Đất tiến lại gần, và các tín hiệu tới nơi cách nhau $1/3$ năm. Trong 3 năm, như thế là thêm 9 tín hiệu. Người du hành nhận được $1 + 9 = 10$ tín hiệu và thấy người ở nhà già thêm 10 năm.

Bây giờ là người ở nhà. Các tín hiệu của người du hành tới nơi cách nhau 3 năm trong lúc người du hành rời xa. Tín hiệu cuối cùng trong số đó, gửi lúc quay đầu, còn phải vượt qua 4 năm ánh sáng. Điểm quay đầu ở $ct = 5$ năm, nên tín hiệu này tới Trái Đất tại $ct = 5 + 4 = 9$ năm. Cho tới lúc ấy, người ở nhà nhận được $9/3 = 3$ tín hiệu. Trong năm cuối cùng, người du hành tiến lại gần, các tín hiệu tới nơi cách nhau $1/3$ năm, và có thêm 3 tín hiệu. Người ở nhà nhận được $3 + 3 = 6$ tín hiệu và thấy người du hành già thêm 6 năm.

*Kiểm tra.* Mỗi người đếm các năm của người kia và được đúng số chỉ trên đồng hồ của người kia: 10 năm ở nhà và 6 năm cho người du hành.
:::

@fig:twn-signals vẽ các tín hiệu thành những tia sáng trên giản đồ của Trái Đất.

::: figure fig:twn-signals {fig=r1-06-signals width=1 interactive=twn-signals}
Các tín hiệu của từng năm trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. (a) Các tín hiệu từ nhà, gửi vào mỗi năm của đồng hồ ở nhà, chạy theo những đường nghiêng $45^\circ$ tới người du hành. Một tín hiệu tới nơi trên chặng đi, đúng lúc quay đầu, và chín tín hiệu còn lại tới trên chặng về. (b) Các tín hiệu của người du hành, gửi vào mỗi năm của đồng hồ người du hành, chạy về Trái Đất. Ba tín hiệu tới nơi trước 9 năm ở nhà, và ba tín hiệu tới trong năm cuối cùng.
:::

Hai số đếm không phải là ảnh qua gương của nhau. Người du hành thấy nhịp chậm trong 3 năm và nhịp nhanh trong 3 năm. Sự chuyển nhịp đến ở nửa thời gian của người du hành, vì người du hành quay đầu ở đó. Người ở nhà thấy nhịp chậm trong 9 năm và nhịp nhanh trong 1 năm. Sự chuyển nhịp chỉ đến khi ánh sáng từ điểm quay đầu tới nơi. Người quay đầu thấy sự thay đổi ngay lập tức. Người ở lại thấy nó muộn, nên dành phần lớn chuyến đi để nhìn những năm chậm của người kia.

::: derivation der:twn-signal-counts (Các số đếm cho mọi chuyến đi)
Cho ngôi sao ở khoảng cách $D$ và chuyến đi diễn ra với tốc độ $\beta c$ cả hai chiều, để mỗi chặng có thời gian riêng $\tau_{\text{chặng}} = D/(\beta\gamma)$ (@eq:twn-trip). Trước hết, ta có

$$
\kappa + \frac{1}{\kappa} = \frac{(1 + \beta) + (1 - \beta)}{\sqrt{(1 - \beta)(1 + \beta)}} = 2\gamma .
$$

Người du hành nhận được $\tau_{\text{chặng}}/\kappa$ tín hiệu trên đường đi và $\tau_{\text{chặng}}\,\kappa$ tín hiệu trên đường về. Tổng là $\tau_{\text{chặng}}\,(\kappa + 1/\kappa) = 2\gamma\,\tau_{\text{chặng}} = 2D/\beta$, đúng bằng thời gian ở nhà.

Người ở nhà thấy nhịp chậm cho tới khi ánh sáng từ điểm quay đầu tới nơi, tại $D/\beta + D$, và thấy nhịp nhanh trong quãng còn lại $D/\beta - D$. Vì $(1 + \beta)/\kappa = \sqrt{(1 + \beta)(1 - \beta)} = 1/\gamma$, phần thứ nhất cho

$$
\frac{D\,(1 + \beta)}{\beta \kappa} = \frac{D}{\beta\gamma} = \tau_{\text{chặng}} .
$$

Vì $(1 - \beta)\,\kappa = 1/\gamma$ cũng đúng, phần thứ hai cho $D\,(1 - \beta)\,\kappa/\beta = \tau_{\text{chặng}}$. Người ở nhà nhận được $2\tau_{\text{chặng}}$ tín hiệu, đúng bằng thời gian riêng của người du hành.
:::

## Không có bước nhảy

Các tín hiệu tới từng cái một, theo đúng thứ tự chúng được gửi đi. Không có gì nhảy cả. Lúc quay đầu, người du hành thấy đồng hồ ở nhà từ đó trở đi chạy nhanh hơn, nhưng số chỉ mà người du hành nhìn thấy không đổi lúc quay đầu. Nó là 1 năm, theo tín hiệu đầu tiên, cả một thoáng trước lúc quay đầu lẫn một thoáng sau đó. 6,4 năm của @sec:twn-not-symmetric không bị bỏ qua. Người du hành nhìn thấy chúng, cùng với các năm khác ở nhà, trong 3 năm của chặng về.

Bước nhảy chỉ xuất hiện khi người du hành tính xem đồng hồ ở nhà chỉ bao nhiêu "lúc này". Muốn vậy, người du hành lấy số chỉ nhìn thấy rồi cộng thêm thời gian mà tín hiệu đã cần để đi tới, tính trong hệ quy chiếu của chặng. Xét tín hiệu của năm đầu tiên ở nhà, tín hiệu tới nơi đúng lúc quay đầu.

- Trong hệ quy chiếu lúc đi $S'$, sự kiện $(x, ct) = (0, 1)$ nằm ở $x' = -4/3$ và $ct' = 5/3$ (@eq:lrt-boost). Tín hiệu vượt qua $4/3$ năm ánh sáng để tới người du hành ở $x' = 0$, $ct' = 3$, trong $4/3$ năm. Trong $S'$, đồng hồ ở nhà chuyển động với tốc độ $0{,}8c$, nên trong khoảng thời gian ấy nó chạy thêm $0{,}6 \times 4/3 = 0{,}8$ năm. Đối với $S'$, đồng hồ ở nhà chỉ $1 + 0{,}8 = 1{,}8$ năm "lúc này".
- Trong hệ quy chiếu lúc về $S''$, chuyển động với vận tốc $-0{,}8c$, cùng sự kiện ấy nằm ở $x'' = 4/3$ và $ct'' = 5/3$. Điểm quay đầu ở $x'' = \tfrac{5}{3}(4 + 0{,}8 \times 5) = 13{,}33$ và $ct'' = \tfrac{5}{3}(5 + 0{,}8 \times 4) = 13{,}67$. Tín hiệu cần 12 năm, và trong thời gian ấy đồng hồ ở nhà chạy thêm $0{,}6 \times 12 = 7{,}2$ năm. Đối với $S''$, nó chỉ $1 + 7{,}2 = 8{,}2$ năm "lúc này".

Cùng một tín hiệu và một số chỉ cho 1,8 năm trong hệ quy chiếu này và 8,2 năm trong hệ quy chiếu kia. Đó là hai đầu của bước nhảy trong @fig:twn-jump. Bước nhảy đến từ việc đổi hệ quy chiếu trong phép tính, chứ không đến từ các tín hiệu.

::: check chk:twn-signals
1. Tìm $\kappa$ cho $0{,}6c$. Một người rời xa với tốc độ $0{,}6c$ và gửi tín hiệu mỗi năm một lần. Các tín hiệu tới nơi bao lâu một lần?
2. Trong @ex:twn-signals, tín hiệu nào từ nhà tới người du hành đúng lúc gặp lại?
3. Người du hành của @fig:twn-signals dừng lại ở ngôi sao thay vì quay đầu. Khi người du hành đứng yên ở đó, các tín hiệu từ nhà tới nơi bao lâu một lần?
4. Vì sao người ở nhà thấy sự thay đổi nhịp muộn hơn người du hành?
:::
