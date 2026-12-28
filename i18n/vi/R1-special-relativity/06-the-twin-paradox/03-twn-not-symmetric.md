---
title: "Vì sao hai người khác nhau: lúc quay đầu và các đường cùng thời điểm"
source: content/R1-special-relativity/06-the-twin-paradox/03-twn-not-symmetric.md
source_hash: "6ae52053"
translator: agent
reviewed_by: ""
---

Câu chuyện vẫn còn phía của người du hành chưa được kể. Trên chặng đi, người du hành đứng yên trong hệ quy chiếu $S'$ và thấy đồng hồ ở nhà chạy chậm theo tỉ lệ 0,6. Trên chặng về, người du hành đứng yên trong một hệ quy chiếu khác, $S''$, và lại thấy đồng hồ ở nhà chạy chậm theo tỉ lệ 0,6. Qua 6 năm của người du hành, như thế là $0{,}6 \times 6 = 3{,}6$ năm ở nhà, chứ không phải 10. Mục này tìm ra 6,4 năm còn thiếu.

## Hai người không ở vào vị thế như nhau

Người ở nhà luôn ở trong một hệ quy chiếu quán tính. Người du hành thì không. Người du hành dùng hệ quy chiếu $S'$ trong 3 năm và hệ quy chiếu $S''$ trong 3 năm, và chuyển từ hệ này sang hệ kia tại ngôi sao. Sự chuyển hệ ấy có thể cảm nhận được. Trong lúc quay đầu, người du hành bị ép vào ghế, và một quả bóng trên sàn tàu lăn đi, trong khi ở nhà không có gì như thế xảy ra. Trên giản đồ, đường vũ trụ ở nhà là đường thẳng, còn đường vũ trụ của người du hành gãy khúc. Không cách chọn hệ quy chiếu nào làm một đường vũ trụ gãy khúc thành thẳng. Thời gian riêng dọc theo mỗi đường vũ trụ như nhau trong mọi hệ quy chiếu, nên mọi hệ quy chiếu đều phải thấy người du hành trẻ hơn lúc gặp lại.

Lập luận của người du hành đúng trên từng chặng. Điều nó bỏ sót là lúc quay đầu, khi quan niệm của người du hành về "lúc này ở nhà" thay đổi.

## Các đường cùng thời điểm

Mỗi hệ quy chiếu có những đường cùng thời điểm của riêng nó. Với $S'$, chuyển động với tốc độ $0{,}8c$, chúng song song với trục $x'$ của nó, $ct = 0{,}8x$ (@eq:std-axes). Năm thứ $k$ của người du hành trên chặng đi là sự kiện $(4k/3, 5k/3)$, với $k$ tới 3. Đường cùng thời điểm của $S'$ qua sự kiện ấy là

$$
ct - \frac{5k}{3} = 0.8\left(x - \frac{4k}{3}\right) .
$$

Tại $x = 0$, ta được $ct = 5k/3 - 3{,}2k/3 = 0{,}6k$. Đối với người du hành, đồng hồ ở nhà chỉ 0,6, 1,2 và 1,8 năm vào cuối ba năm đầu. Đây là đồng hồ chạy chậm mà người du hành chờ đợi.

Trên chặng về, người du hành chuyển động với vận tốc $-0{,}8c$, và các đường cùng thời điểm của $S''$ song song với $ct = -0{,}8x$. Năm thứ $k$ của người du hành, với $k$ từ 3 tới 6, là sự kiện $x = 4 - \tfrac{4}{3}(k - 3)$, $ct = 5 + \tfrac{5}{3}(k - 3)$. Đường qua sự kiện ấy tới $x = 0$ tại

$$
ct = 5 + \tfrac{5}{3}(k - 3) + 0.8\left(4 - \tfrac{4}{3}(k - 3)\right) = 8.2 + 0.6\,(k - 3) .
$$

Đồng hồ ở nhà chỉ 8,2 năm lúc quay đầu, và 8,8, 9,4 và 10 năm vào cuối ba năm tiếp theo. Một lần nữa nó chạy chậm theo tỉ lệ 0,6.

Tại điểm quay đầu, hai đường gặp nhau ở sự kiện $(4, 5)$ và tới Trái Đất vào hai thời điểm khác nhau (@fig:twn-jump). Cho tới lúc quay đầu, người du hành gọi số chỉ 1,8 năm là "lúc này ở nhà". Từ lúc quay đầu trở đi, người du hành gọi số chỉ 8,2 năm là "lúc này ở nhà". 6,4 năm còn thiếu nằm giữa hai số chỉ ấy.

::: figure fig:twn-jump {fig=r1-06-jump width=0.7}
Các đường cùng thời điểm của người du hành trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. Các đường đứt nét nối mỗi năm của người du hành với sự kiện ở nhà xảy ra cùng lúc trong hệ quy chiếu của chặng ấy. Trên đường đi, chúng tới Trái Đất tại 0,6, 1,2 và 1,8 năm, và trên đường về tại 8,2, 8,8 và 9,4 năm. Tại điểm quay đầu, đường này quét từ 1,8 lên 8,2 năm, và 6,4 năm ở giữa không thuộc chặng nào.
:::

::: derivation der:twn-jump (Các năm ở nhà, do người du hành đếm)
Gọi khoảng cách tới ngôi sao là $D$, tính bằng năm ánh sáng, và cho chuyến đi diễn ra với tốc độ $\beta c$ cả hai chiều. Điểm quay đầu là sự kiện $(D, D/\beta)$. Đường cùng thời điểm của hệ quy chiếu lúc đi qua sự kiện ấy có hệ số góc $\beta$. Nó tới $x = 0$ tại

$$
ct = \frac{D}{\beta} - \beta D = \frac{D}{\beta}\left(1 - \beta^2\right) .
$$

Đây là số chỉ ở nhà mà người du hành gọi là "lúc này" vào cuối chặng đi. Đường của hệ quy chiếu lúc về có hệ số góc $-\beta$, nên nó tới $x = 0$ tại $ct = D/\beta + \beta D$. Bước nhảy lúc quay đầu là hiệu của hai số ấy,

$$
\Delta t_{\text{nhảy}} = \left(\frac{D}{\beta} + \beta D\right) - \left(\frac{D}{\beta} - \beta D\right) = 2\beta D .
$$ {#eq:twn-jump}

Trên mỗi chặng, người du hành thấy đồng hồ ở nhà chạy chậm, nên các số chỉ chậm trên hai chặng cộng lại được $2D(1 - \beta^2)/\beta$. Thêm bước nhảy,

$$
\frac{2D}{\beta}\left(1 - \beta^2\right) + 2\beta D = \frac{2D}{\beta} - 2\beta D + 2\beta D = \frac{2D}{\beta} ,
$$

đúng là thời gian ở nhà của @eq:twn-trip. Với $D = 4$ và $\beta = 0{,}8$, các số chỉ chậm cho 3,6 năm và bước nhảy cho 6,4 năm, tổng cộng 10 năm.
:::

Không có gì xảy ra với đồng hồ ở nhà trong lúc quay đầu. Nó vẫn chạy với nhịp đều đặn của mình, như người ở nhà thấy. Cái nhảy là tập hợp các sự kiện ở nhà mà người du hành gọi là "lúc này". Một đường cùng thời điểm là một cách chọn những sự kiện ở xa để ghép với hiện tại của người du hành, và cách chọn ấy thay đổi khi người du hành đổi hệ quy chiếu. Một giản đồ cho thấy bước nhảy, nhưng không dụng cụ nào trên tàu cho thấy nó. Một đồng hồ ở nhà gửi số chỉ của mình bằng sóng vô tuyến không hề cho thấy bước nhảy nào, như các tín hiệu ở phần sau của chương này sẽ chỉ ra.

## Cả chuyến đi trong một hệ quy chiếu

Mọi hệ quy chiếu quán tính đều cho cùng những số tuổi, và hệ quy chiếu của chặng đi cũng tốt như hệ quy chiếu của Trái Đất. Nó chỉ làm phép tính dài hơn. @fig:twn-outbound vẽ chuyến đi trong hệ quy chiếu ấy.

::: example ex:twn-outbound (Chuyến đi trong hệ quy chiếu của chặng đi)
*Bài toán.* Hãy tính chuyến đi trong hệ quy chiếu $S'$ của chặng đi, theo năm và năm ánh sáng. Tìm sự kiện gặp lại và số chỉ của cả hai đồng hồ tại đó.

*Lời giải.* Trong $S'$, Trái Đất chuyển động với vận tốc $-0{,}8c$ dọc theo $x' = -0{,}8\,ct'$, còn người du hành đứng yên tại $x' = 0$. Theo @eq:lrt-boost, với $\gamma = 5/3$, điểm quay đầu $(x, ct) = (4, 5)$ nằm tại $ct' = \tfrac{5}{3}(5 - 0{,}8 \times 4) = 3$ và $x' = \tfrac{5}{3}(4 - 0{,}8 \times 5) = 0$. Người du hành đứng yên trong 3 năm, như ở @ex:twn-ages.

Sau lúc quay đầu, người du hành chuyển động với vận tốc $-0{,}8c$ trong $S$. Theo @eq:lrt-add, vận tốc của người ấy trong $S'$ là

$$
\frac{-0.8 - 0.8}{1 + 0.64}\,c = -0.97561\,c , \qquad \gamma = \frac{1}{\sqrt{1 - 0.97561^2}} = 4.556 .
$$

Người du hành rời $x' = 0$ tại $ct' = 3$ dọc theo $x' = -0{,}97561\,(ct' - 3)$, và gặp Trái Đất nơi $-0{,}8\,ct' = -0{,}97561\,(ct' - 3)$. Từ đó $0{,}17561\,ct' = 2{,}9268$, nên $ct' = 16{,}67$ và $x' = -0{,}8\,ct' = -13{,}33$. Theo @eq:lrt-boost, sự kiện gặp lại $(0, 10)$ nằm tại $ct' = \tfrac{5}{3} \times 10 = 16{,}67$ và $x' = \tfrac{5}{3}(0 - 0{,}8 \times 10) = -13{,}33$, đúng là sự kiện ấy.

Đồng hồ ở nhà chuyển động với tốc độ $0{,}8c$ trong $S'$ suốt 16,67 năm, nên nó chỉ $16{,}67 \times 0{,}6 = 10{,}00$ năm. Đồng hồ của người du hành chỉ 3 năm lúc quay đầu, rồi chuyển động với tốc độ $0{,}97561c$ trong $16{,}67 - 3 = 13{,}67$ năm. Phần này cộng thêm $13{,}67/4{,}556 = 3{,}000$ năm, nên đồng hồ của người du hành chỉ 6 năm.

*Kiểm tra.* Trong $S'$, đồng hồ ở nhà luôn chạy chậm, đúng như người du hành nói. Thế nhưng trên đường về, đồng hồ của người du hành còn chạy chậm hơn nữa, theo hệ số 4,556, vì nó chuyển động với tốc độ $0{,}976c$ để đuổi kịp Trái Đất. Hai số tuổi là 10 và 6 năm, như trong $S$.
:::

::: figure fig:twn-outbound {fig=r1-06-outbound width=0.7}
Chuyến đi của @ex:twn-outbound trên giản đồ của hệ quy chiếu lúc đi $S'$, tính bằng năm và năm ánh sáng. Người du hành đứng yên tại $x' = 0$ trong 3 năm, cho tới khi ngôi sao tới nơi. Sau đó người du hành đuổi theo Trái Đất với tốc độ $0{,}976c$ và gặp nó tại $x' = -13{,}33$ năm ánh sáng, $ct' = 16{,}67$ năm. Đường vũ trụ của Trái Đất là đường thẳng, còn đường vũ trụ của người du hành gãy khúc, như trên giản đồ của Trái Đất.
:::

::: check chk:twn-not-symmetric
1. Một người bay với tốc độ $0{,}6c$ tới một ngôi sao cách 3 năm ánh sáng rồi quay về. Bước nhảy lúc quay đầu lớn bao nhiêu? Kiểm tra rằng các số chỉ chậm và bước nhảy cộng lại bằng thời gian ở nhà.
2. Ai trong hai người có thể biết, mà không cần nhìn ra ngoài, rằng hệ quy chiếu của chính mình đã thay đổi?
3. Trong @ex:twn-outbound, trên chặng về, đồng hồ nào chạy chậm hơn, đồng hồ ở nhà hay đồng hồ của người du hành? Chậm hơn bao nhiêu?
4. Người du hành của @fig:twn-jump dừng lại tại ngôi sao và ở lại đó. Sau khi người du hành đã dừng, đồng hồ ở nhà chỉ bao nhiêu "lúc này" đối với người du hành?
:::
