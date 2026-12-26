---
title: Những lối thoát
source: content/R1-special-relativity/01-the-problem/06-gal-ways-out.md
source_hash: "1c58cf68"
translator: agent
reviewed_by: ""
---

Các số đọc năm 1887 đẩy các nhà vật lí vào thế khó. Ánh sáng là sóng, và sóng cần một môi trường. Thế nhưng Trái Đất không cho thấy gió nào xuyên qua môi trường ấy. Làm sao cứu được ête? Từ năm 1887 tới năm 1905, người ta thử ba lối thoát, và lối nào cũng giải thích được các số đọc của khối đá xoay [@french1968]. Nhưng lối nào cũng thất bại trước một phép thử khác. Mục này xét lần lượt từng lối.

## Ête bị Trái Đất kéo theo

Một quả bóng bay trong không khí kéo theo một lớp không khí mỏng. Có lẽ Trái Đất cũng kéo theo ête gần bề mặt của nó như vậy. Khi đó ête trong tầng hầm ở Cleveland chuyển động cùng khối đá, không có gió nào để tìm, và kết quả không có độ dịch suy ra ngay.

Các ngôi sao loại bỏ khả năng này. Năm 1728, James Bradley thấy rằng mỗi ngôi sao vạch một hình elip nhỏ trên bầu trời trong một năm [@bradley1729]. Đó không phải thị sai mà ông tìm, vốn phụ thuộc vào khoảng cách tới ngôi sao. Mọi ngôi sao đều nghiêng như nhau, khoảng 20 giây cung theo chiều chuyển động của Trái Đất. Sự dịch này là **quang sai của ánh sao**.

Mưa cho thấy nó từ đâu ra. Mưa rơi thẳng đứng, và bạn đi bộ trong mưa. So với bạn, các giọt mưa đến xiên từ phía trước, và bạn nghiêng ô về phía trước. Cũng như vậy, kính thiên văn phải nghiêng về phía trước để đón ánh sáng của một ngôi sao (@fig:gal-aberration). Nó chuyển động ngang qua ánh sáng trong khi ánh sáng chạy dọc ống kính. Với ánh sáng rơi vuông góc với chuyển động, góc nghiêng $\alpha$ thỏa mãn

$$
\tan\alpha = \frac{v}{c} = \beta .
$$ {#eq:gal-aberration}

::: figure fig:gal-aberration {fig=r1-01-aberration width=1}
Quang sai của ánh sao. (a) Mưa rơi thẳng đứng với tốc độ $r$ xuống một người đi bộ sang phải với tốc độ $w$. So với người ấy, các giọt mưa đến xiên từ phía trước, và chiếc ô nghiêng về phía trước. (b) Ánh sáng từ một ngôi sao trên đỉnh đầu rơi với tốc độ $c$, còn kính thiên văn chuyển động sang phải với tốc độ $v$ của Trái Đất. Để giữ ánh sáng trên trục ống kính, kính thiên văn nghiêng về phía trước một góc $\alpha$, với $\tan\alpha = v/c$. Góc được vẽ lớn hơn nhiều so với thực tế.
:::

Góc nghiêng cần kính thiên văn chuyển động xuyên qua ánh sáng khi ánh sáng đi dọc ống kính. Một ête chuyển động cùng Trái Đất sẽ mang ánh sáng đi cùng kính thiên văn, như một chiếc xe đóng kín mang theo không khí bên trong. Khi đó ánh sáng sẽ đi thẳng xuống ống kính, không có góc nghiêng nào. Bradley đã thấy góc nghiêng, nên ête gần mặt đất không chuyển động cùng Trái Đất. Ête phải đứng yên để có quang sai và chuyển động cùng Trái Đất để giải thích khối đá. Nó không thể làm cả hai.

::: example ex:gal-aberration (Góc nghiêng của kính thiên văn)
*Bài toán.* Trái Đất quay quanh Mặt Trời với tốc độ \qty{29.8}{km/s}. Hãy tìm góc quang sai của một ngôi sao có ánh sáng rơi vuông góc với chuyển động, tính bằng giây cung.

*Lời giải.* Theo @eq:gal-aberration, $\tan\alpha = \beta = 0{,}994 \times 10^{-4}$. Với góc nhỏ như vậy, tang bằng chính góc tính bằng radian, nên $\alpha = 0{,}994 \times 10^{-4}$ rad. Một radian bằng $206\,265$ giây cung, nên góc ấy là $0{,}994 \times 10^{-4} \times 206\,265$, tức 20,5 giây cung.

*Kiểm tra.* Nửa năm sau Trái Đất chuyển động theo chiều ngược lại, và ngôi sao nghiêng cùng góc ấy về phía bên kia. Cả dao động là 41 giây cung. Bradley đo được khoảng 20 giây cung cho nửa dao động [@bradley1729].
:::

## Ánh sáng giữ tốc độ của nguồn

Lối thoát thứ hai giữ quy tắc Galilei và bỏ ête. Giả sử ánh sáng rời nguồn với tốc độ $c$ so với nguồn, như quả bóng rời tay người ném. Trên khối đá xoay, ngọn đèn và các gương chuyển động cùng nhau. Khi đó ánh sáng có tốc độ $c$ so với cả dụng cụ, theo mọi hướng, và không có dao động nào. Walther Ritz xây dựng một lí thuyết kiểu này năm 1908 [@french1968].

Các sao đôi kiểm tra ý tưởng ấy. Trong một cặp sao gần nhau, mỗi ngôi sao chuyển động về phía ta trong nửa quỹ đạo và ra xa trong nửa kia. Theo quy tắc của Ritz, ánh sáng từ ngôi sao đang tiến lại đi với tốc độ $c + v$, còn ánh sáng từ ngôi sao đang lùi xa đi với tốc độ $c - v$. Qua một khoảng cách lớn $D$, hai ánh sáng tới vào những thời điểm khác nhau. Hiệu thời gian là

$$
\frac{D}{c - v} - \frac{D}{c + v} \approx \frac{2D}{c}\,\beta .
$$ {#eq:gal-double-star}

Quy đồng mẫu số chung $c^2 - v^2$, hai phân số cho $2Dv/(c^2 - v^2)$. Vì $v^2$ rất nhỏ so với $c^2$, kết quả là $2Dv/c^2 = (2D/c)\beta$. Với một ngôi sao cách \num{1000} năm ánh sáng và $\beta = 3 \times 10^{-4}$, hiệu ấy là 0,6 năm. Nhiều cặp sao như vậy quay một vòng trong vài ngày. Ánh sáng nhanh từ một phần quỹ đạo khi đó sẽ vượt ánh sáng chậm từ những phần trước. Người quan sát ở xa sẽ thấy ngôi sao ở nhiều chỗ cùng lúc, hoặc chuyển động lùi (@fig:gal-double-star).

::: figure fig:gal-double-star {fig=r1-01-double-star width=0.85}
Lúc ánh sáng của một sao đôi tới nơi nếu ánh sáng giữ tốc độ của nguồn. Thời điểm tới được vẽ theo thời điểm phát, qua hai vòng quỹ đạo của ngôi sao. Mỗi đường ứng với một khoảng cách lớn hơn, cho bởi độ trễ $(D/c)\beta$ tính bằng đơn vị chu kì. Với độ trễ nhỏ, đường cong đi lên đều, và quỹ đạo trông bình thường. Với độ trễ lớn, đường cong gấp lại: ánh sáng phát sau tới trước, và một thời điểm nhận ánh sáng từ nhiều phần của quỹ đạo. Các sao đôi thật cho thấy quỹ đạo đều đặn.
:::

Năm 1913, Willem de Sitter không thấy quỹ đạo rối loạn nào như thế trong các sao đôi [@desitter1913]. Những công trình sau đó dùng tia X của các sao đôi, và đặt sự phụ thuộc vào tốc độ của nguồn dưới hai phần $10^9$ [@brecher1977]. Chương 2 thêm một phép thử trên mặt đất, với các nguồn chuyển động gần bằng tốc độ ánh sáng (@ex:pst-pions).

## Nhánh chuyển động ngắn lại

Lối thoát thứ ba giữ cả ête lẫn gió ête. Năm 1889 George FitzGerald, và năm 1892 Hendrik Lorentz, đề xuất rằng một vật chuyển động xuyên qua ête bị ngắn lại theo chiều chuyển động. Các lực giữ các nguyên tử của nó với nhau là lực điện, và chúng có thể thay đổi theo chuyển động. Giả sử nhánh dọc theo gió co từ $L$ xuống

$$
L_\parallel = L\sqrt{1 - \beta^2} .
$$ {#eq:gal-contraction}

Thay $L_\parallel$ cho $L$ trong @eq:gal-t-parallel. Chuyến đi và về dọc theo gió mất $(2L/c)\sqrt{1 - \beta^2}/(1 - \beta^2) = (2L/c)/\sqrt{1 - \beta^2}$, đúng bằng $t_\perp$ của @eq:gal-t-perp. Khi đó hai nhánh cho thời gian bằng nhau ở mọi góc, và dao động biến mất. Ở tốc độ của Trái Đất, nhánh \qty{11}{m} sẽ co đi $L\beta^2/2 = \qty{55}{nm}$, vì $\sqrt{1 - \beta^2} \approx 1 - \beta^2/2$ khi $\beta$ nhỏ. Đó là một phần mười bước sóng. Không thước nào thấy được điều đó, vì thước cũng co cùng nhánh.

Sự co giải thích mọi dụng cụ xoay có hai nhánh bằng nhau. Roy Kennedy và Edward Thorndike thử với hai nhánh dài khác nhau [@kennedy1932]. Hai nhánh của họ chênh nhau khoảng \qty{16}{cm}. Khi có sự co, một nhánh dài $L_1$ cần $(2L_1/c)/\sqrt{1 - \beta^2}$ cho chuyến đi và về ở mọi góc. Với một nhánh dài $L_2$ cũng vậy, chỉ cần thay $L_1$ bằng $L_2$. Nếu sự co là thay đổi duy nhất, hai chuyến đi và về vẫn khác nhau $2(L_1 - L_2)/(c\sqrt{1 - \beta^2})$. Hiệu đó phụ thuộc vào tốc độ của Trái Đất xuyên qua ête, vốn thay đổi theo sự quay của Trái Đất và theo năm. Vậy hệ vân phải trôi chậm theo các tháng. Kennedy và Thorndike giữ dụng cụ ở nhiệt độ ổn định và theo dõi nó trong nhiều tháng. Hệ vân không trôi, và tốc độ đo được là $10 \pm 10$ km/s.

Sự co cần một bạn đồng hành. Kennedy và Thorndike cho thấy đồng hồ chuyển động cũng phải chạy chậm hơn, cùng thừa số $\sqrt{1 - \beta^2}$. Tới năm 1904, Lorentz và Henri Poincaré đã viết ra các quy tắc cho cả hai thay đổi. Họ vẫn coi chúng là tác động của ête lên thước và đồng hồ, sắp đặt sao cho ête luôn ẩn mình.

## Bước đi của Einstein

Mỗi lối thoát giữ ête và thêm một giả thuyết mới để giấu nó. Năm 1905, Albert Einstein đi theo hướng ngược lại [@einstein1905d]. Ông coi việc không tìm thấy gió ête là một định luật của tự nhiên. Không thí nghiệm nào, dù loại gì, tìm được tốc độ của một phòng thí nghiệm chuyển động đều. Ánh sáng đi với tốc độ $c$ trong mọi phòng thí nghiệm như vậy. Sự co và đồng hồ chạy chậm khi đó không còn là giả thuyết thêm vào. Chúng suy ra từ hai phát biểu này, và chúng thuộc về không gian và thời gian, không thuộc về ête. Chương 2 bắt đầu từ hai phát biểu của Einstein.

::: check chk:gal-ways-out
1. Vì sao một ête bị Trái Đất kéo theo giải thích được các số đọc năm 1887?
2. Quang sai của ánh sao cho thấy gì về chuyển động của ête gần mặt đất?
3. Một sao đôi cách 100 năm ánh sáng, với $\beta = 2 \times 10^{-4}$. Theo quy tắc của Ritz, hãy tìm hiệu thời điểm tới của ánh sáng từ hai nửa quỹ đạo của nó.
4. Vì sao sự co của FitzGerald và Lorentz không giải thích được kết quả của Kennedy và Thorndike?
:::
