---
title: Nón ánh sáng và thứ tự của các sự kiện
source: content/R1-special-relativity/05-spacetime-diagrams/05-std-causality.md
source_hash: "0b936519"
translator: agent
reviewed_by: ""
---

Con tàu của @fig:std-opening thấy vụ nổ của ngôi sao xảy ra trước chuyến khởi hành của nó, còn Trái Đất thấy vụ nổ xảy ra sau. @sec:std-interval đã chia các cặp sự kiện thành ba loại theo dấu của khoảng không thời gian. Mục này cho thấy loại của một cặp quyết định thứ tự của nó có thể đổi hay không. Sau đó mục này thử quy tắc ấy trên một câu đố: một cây sào dài hơn nhà kho mà vẫn nằm vừa trong đó.

## Nón ánh sáng

Cho một ngọn đèn lóe sáng tại sự kiện $O$, ở gốc tọa độ. Ánh sáng của nó lan ra thành một mặt cầu bán kính $ct$. Trên một giản đồ với $x$ và $y$ theo phương ngang và $ct$ theo phương đứng, các đường tròn ánh sáng ở từng thời điểm chồng lên nhau thành một hình nón có đỉnh tại $O$. Trước lần lóe sáng, ánh sáng hội tụ về $O$ từ mọi phía tạo thành một hình nón thứ hai ở phía dưới.

::: definition def:std-light-cone (Nón ánh sáng)
**Nón ánh sáng** của một sự kiện $O$ là tập hợp các sự kiện mà một tia sáng qua $O$ tới được hoặc xuất phát từ đó. Nó gồm hai phần: nón của ánh sáng rời $O$ và nón của ánh sáng tới $O$.
:::

Nón ánh sáng chia mọi sự kiện thành ba phần (@fig:std-cone). Các sự kiện bên trong nón trên tạo với $O$ những cặp kiểu thời gian và xảy ra sau $O$ trong $S$. Chúng là *tương lai* của $O$. Các sự kiện bên trong nón dưới là *quá khứ* của nó. Các sự kiện bên ngoài cả hai nón tạo với $O$ những cặp kiểu không gian. Chúng là *nơi khác* của $O$. Theo tiên đề thứ hai, nón ánh sáng như nhau đối với mọi người quan sát. Phần bên trong và phần bên ngoài nón cũng như nhau, vì mỗi phần được xác định bởi dấu của khoảng không thời gian, mà @der:std-interval đã cho thấy là như nhau trong mọi hệ quy chiếu. Việc tương lai và quá khứ không đổi chỗ cho nhau được chứng tỏ ở dưới. Trên một giản đồ chỉ có một phương của không gian, nón ánh sáng trở thành hình chữ V của hai tia sáng qua $O$ cùng với ảnh đối xứng của nó ở phía dưới.

::: figure fig:std-cone {fig=r1-05-cone width=1 interactive=std-cone}
Nón ánh sáng của sự kiện $O$. (a) Với hai phương của không gian theo phương ngang và $ct$ theo phương đứng, ánh sáng của một lần lóe sáng tại $O$ lấp đầy nón trên, còn ánh sáng tới $O$ lấp đầy nón dưới. Tương lai của $O$ nằm bên trong nón trên, quá khứ của nó nằm bên trong nón dưới, và nơi khác của nó nằm bên ngoài cả hai nón. (b) Cũng như vậy với một phương của không gian, tính bằng mét. Sự kiện $A$ tại $x = \qty{1}{m}$, $ct = \qty{2}{m}$ nằm trong tương lai của $O$, còn sự kiện $B$ tại $x = \qty{2}{m}$, $ct = \qty{1}{m}$ nằm trong nơi khác của nó.
:::

## Thứ tự của hai sự kiện

Trong @ex:std-star, vụ nổ $E$ xảy ra sau chuyến khởi hành $O$ trong một số hệ quy chiếu và trước nó trong những hệ quy chiếu khác. Cặp sự kiện này có $s^2 = -16$; nó thuộc kiểu không gian. Thứ tự của một cặp sự kiện trong một hệ quy chiếu $S'$ là dấu của $\Delta t'$, và @eq:lrt-differences cho biết dấu đó.

::: derivation der:std-order (Những cặp nào giữ nguyên thứ tự)
Cho sự kiện thứ hai xảy ra sau sự kiện thứ nhất trong $S$, tức $\Delta t > 0$. Cho $S'$ chuyển động với tốc độ $\beta c$ dọc theo trục $x$, với $|\beta| < 1$. Theo @eq:lrt-differences,

$$
c\,\Delta t' = \gamma\,(c\,\Delta t - \beta\,\Delta x) .
$$

*Một cặp kiểu thời gian hoặc kiểu ánh sáng.* Khi đó $|\Delta x| \leq c\,\Delta t$. Vì $|\beta| < 1$ nên $|\beta\,\Delta x| < c\,\Delta t$. Vậy biểu thức trong ngoặc dương, và $\Delta t' > 0$ trong mọi hệ quy chiếu. Thứ tự là như nhau đối với tất cả.

*Một cặp kiểu không gian.* Khi đó $|\Delta x| > c\,\Delta t$. Biểu thức trong ngoặc bằng không tại $\beta = c\,\Delta t/\Delta x$, một tốc độ nhỏ hơn $c$, và đổi dấu tại đó. Trong các hệ quy chiếu chuyển động nhanh hơn thế theo chiều của $\Delta x$, sự kiện thứ hai xảy ra trước.
:::

@fig:std-order cho thấy cả hai trường hợp trên giản đồ của Trái Đất. Vụ nổ $E$ nằm trong nơi khác của $O$. Trục $x'$ của một hệ quy chiếu ngóc lên khi hệ quy chiếu đó chuyển động nhanh hơn về phía ngôi sao, và ở $0{,}6c$ nó đi qua $E$. Trên tốc độ đó, $E$ xảy ra trước $O$. Một sự kiện thứ hai $L$, tại $x = 3$ năm ánh sáng và $ct = 5$ năm, nằm trong tương lai của $O$, với $s^2 = 25 - 9 = +16$. Muốn đặt $L$ trước $O$, trục $x'$ phải đi phía trên $L$. Điều đó không thể xảy ra, vì trục $x'$ không bao giờ dốc bằng tia sáng.

::: figure fig:std-order {fig=r1-05-order width=0.8 interactive=std-order}
Thứ tự của hai cặp sự kiện trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. Vụ nổ $E$ tại $x = 5$, $ct = 3$ nằm trong nơi khác của chuyến khởi hành $O$. Sự kiện $L$ tại $x = 3$, $ct = 5$ nằm trong tương lai của nó. Các đường qua $O$ là các trục $x'$ của những hệ quy chiếu chuyển động về phía ngôi sao với tốc độ $0{,}3c$, $0{,}6c$ và $0{,}8c$. $E$ nằm phía trên trục thứ nhất, nằm đúng trên trục thứ hai và nằm phía dưới trục thứ ba, nên thứ tự của nó với $O$ thay đổi. $L$ nằm phía trên cả ba trục, và phía trên trục $x'$ của mọi hệ quy chiếu.
:::

Kết quả xảy ra sau nguyên nhân của nó, trong mọi hệ quy chiếu. Một tín hiệu hay một vật mang nguyên nhân đi nhanh nhất là bằng $c$, nên nó chỉ tới được những sự kiện trong tương lai của nguyên nhân, hoặc trên nón ánh sáng của nguyên nhân. Những cặp như vậy thuộc kiểu thời gian hoặc kiểu ánh sáng, và theo @der:std-order thứ tự của chúng như nhau trong mọi hệ quy chiếu. Quy tắc này là **tính nhân quả** trong thuyết tương đối: một sự kiện chỉ có thể tác động tới những sự kiện ở bên trong hoặc trên nón ánh sáng tương lai của nó. Nơi khác của nó nằm ngoài tầm với, và thứ tự của một cặp kiểu không gian không mang thông điệp nào. Vậy con tàu của @fig:std-opening có thể thấy vụ nổ xảy ra trước, mà không có gì sai cả. Không điều gì xảy ra lúc khởi hành có thể tới được ngôi sao trước lúc vụ nổ xảy ra, như tia sáng trong @fig:std-star đã cho thấy.

## Một tín hiệu nhanh hơn ánh sáng

Giả sử một tín hiệu có thể đi với tốc độ $u$ lớn hơn $c$. Nó sẽ nối hai sự kiện của một cặp kiểu không gian, với $\Delta x = u\,\Delta t$. Trong một hệ quy chiếu chuyển động với tốc độ $\beta c$, @eq:lrt-differences cho $\Delta t' = \gamma\,\Delta t\,(1 - \beta u/c)$. Trong mọi hệ quy chiếu có $\beta > c/u$, tín hiệu tới nơi trước khi được phát đi. Riêng điều đó đã lạ, nhưng chưa phải là nghịch lí. Hai tín hiệu như thế thì là nghịch lí.

Xét trường hợp cực đoan, một tín hiệu tới nơi đúng lúc nó được phát đi trong hệ quy chiếu của bên phát (@fig:std-ftl). Một con tàu rời Trái Đất với tốc độ $0{,}6c$. Lúc 5 năm theo các đồng hồ của Trái Đất, Trái Đất phát một tín hiệu như vậy dọc theo đường cùng thời điểm của mình. Tín hiệu tới tàu tại $x = 3$ năm ánh sáng, $ct = 5$ năm, khi đồng hồ của tàu chỉ $5/1{,}25 = 4$ năm. Tàu trả lời ngay, bằng một tín hiệu tới nơi đúng lúc được phát đi trong hệ quy chiếu của tàu. Lời trả lời chạy dọc theo đường cùng thời điểm của tàu, $ct - 0{,}6x = 5 - 1{,}8 = 3{,}2$ năm. Nó tới Trái Đất tại $ct = 3{,}2$ năm, 1,8 năm trước khi Trái Đất phát tín hiệu thứ nhất. Khi đó Trái Đất có thể quyết định không phát tín hiệu ấy nữa. Vì hai hệ quy chiếu tốt như nhau, quy tắc cho phép Trái Đất phát một tín hiệu như vậy cũng cho phép tàu phát một tín hiệu như vậy. Vậy một tín hiệu nhanh hơn ánh sáng, trong bất kì hệ quy chiếu nào, sẽ cho phép một sự kiện thay đổi quá khứ của chính nó. Thuyết tương đối cấm nó vì lí do này.

::: figure fig:std-ftl {fig=r1-05-ftl width=0.8}
Hai tín hiệu nhanh hơn ánh sáng trên giản đồ của Trái Đất, tính bằng năm và năm ánh sáng. Trái Đất phát lúc 5 năm một tín hiệu tới nơi ngay lập tức trong hệ quy chiếu của nó, dọc theo đường nằm ngang, và tới tàu tại $x = 3$, $ct = 5$. Con tàu, chuyển động với tốc độ $0{,}6c$, trả lời bằng một tín hiệu tới nơi ngay lập tức trong hệ quy chiếu của chính nó, dọc theo đường cùng thời điểm của nó. Lời trả lời tới Trái Đất lúc 3,2 năm, trước khi tín hiệu thứ nhất được phát đi.
:::

## Nhà kho và cây sào

Một người chạy mang một cây sào dài \qty{10}{m} về phía một nhà kho dài \qty{6}{m}, nhanh tới mức cây sào co lại bằng chiều dài của nhà kho. Nhà kho có một cửa ở mỗi đầu. Đối với người nông dân, có một lúc cả cây sào nằm trọn bên trong, và có thể đóng cả hai cửa khi sào ở trong. Đối với người chạy, nhà kho co lại còn ngắn hơn \qty{6}{m}, và một cây sào dài \qty{10}{m} không thể nằm vừa trong đó. Cả hai khẳng định đều suy ra từ sự co độ dài, và tính tương đối của sự đồng thời làm chúng khớp với nhau.

::: example ex:std-barn (Cây sào trong nhà kho)
*Bài toán.* Một cây sào dài \qty{10}{m} trong hệ quy chiếu của chính nó. Một nhà kho đứng yên trong $S$, kéo dài từ cửa trước tại $x = 0$ tới cửa sau tại $x = \qty{6}{m}$. Cây sào chuyển động theo chiều $+x$ và đi vào qua cửa trước. (a) Ở tốc độ nào thì cây sào dài \qty{6}{m} trong $S$? (b) Ở tốc độ đó, người nông dân đóng cả hai cửa tại $ct = 0$, khi đầu sau của cây sào đi qua cửa trước, rồi mở chúng ra ngay. Tìm thời điểm của hai lần đóng cửa trong hệ quy chiếu $S'$ của cây sào. (c) Mô tả quá trình cây sào đi qua nhà kho trong $S'$.

*Lời giải.* (a) Trong $S$, cây sào dài $\qty{10}{m}/\gamma$, nên $\gamma = 10/6 = 5/3$ và $\beta = 0{,}8$.

(b) Cửa trước đóng tại sự kiện $F$, $x = 0$ và $ct = 0$. Cửa sau đóng tại sự kiện $B$, $x = \qty{6}{m}$ và $ct = 0$. Lấy $F$ làm gốc của cả hai hệ quy chiếu. Khi đó $F$ có $ct' = 0$ trong $S'$. Với $B$, @eq:lrt-boost cho

$$
ct'_B = \tfrac{5}{3}\,(0 - 0.8 \times 6) = \qty{-8}{m} , \qquad x'_B = \tfrac{5}{3}\,(6 - 0.8 \times 0) = \qty{10}{m} .
$$

Trong $S'$, cửa sau đóng trước, sớm hơn \qty{8}{m} thời gian ánh sáng, tức \qty{26.7}{ns}.

(c) Trong $S'$, cây sào đứng yên từ $x' = 0$ tới $x' = \qty{10}{m}$, còn nhà kho dài \qty{3.6}{m} chuyển động về phía $-x'$ với tốc độ $0{,}8c$. Tại $ct' = \qty{-8}{m}$, cửa sau tới đầu trước của cây sào ở $x' = \qty{10}{m}$, đóng lại rồi mở ra ngay. Đầu trước đi ra ngoài qua cửa đó. Nhà kho đi tiếp thêm $0{,}8 \times 8 = \qty{6.4}{m}$, và tại $ct' = 0$ cửa trước của nó tới đầu sau của cây sào ở $x' = 0$ và đóng lại phía sau đầu ấy. Không có lúc nào trong $S'$ mà cả cây sào nằm trọn bên trong.

*Kiểm tra.* Hai lần đóng cửa tạo thành một cặp kiểu không gian, với $s^2 = 0 - 6^2 = \qty{-36}{m^2}$ trong $S$ và $8^2 - 10^2 = \qty{-36}{m^2}$ trong $S'$. Vậy thứ tự của chúng có thể khác nhau tùy hệ quy chiếu, và ở đây nó khác nhau thật.
:::

Hai cách kể khớp nhau ở mọi sự kiện: mỗi cửa đóng ở đâu, mỗi đầu của cây sào ở đâu vào lúc đó, và không có gì va vào gì. Chúng chỉ khác nhau ở chỗ lần đóng cửa nào xảy ra trước, một câu hỏi về một cặp kiểu không gian (@fig:std-barn).

::: figure fig:std-barn {fig=r1-05-barn width=1 interactive=std-barn}
Cây sào và nhà kho của @ex:std-barn, tính bằng mét. (a) Trong hệ quy chiếu của nhà kho, các cửa là những đường thẳng đứng tại $x = 0$ và $x = \qty{6}{m}$. Cây sào chuyển động với tốc độ $0{,}8c$ và chiếm dải tô màu, rộng \qty{6}{m}. Các cửa đóng tại $F$ và $B$, cùng tại $ct = 0$, khi cây sào ở bên trong. (b) Trong hệ quy chiếu của cây sào, cây sào đứng yên từ $x' = 0$ tới $x' = \qty{10}{m}$, còn nhà kho chuyển động sang trái. Cửa sau đóng tại $B$, lúc $ct' = \qty{-8}{m}$, khi đầu trước của cây sào đi qua nó, và cửa trước đóng tại $F$, lúc $ct' = 0$, phía sau đầu sau của cây sào.
:::

Giả sử cửa sau vẫn đóng. Trong $S$, đầu trước của cây sào va vào nó tại $B$. Phần còn lại của cây sào không thể biết về cú va trước khi một tín hiệu từ $B$ tới được nó, và không tín hiệu nào nhanh hơn ánh sáng. Vậy đầu sau vẫn tiếp tục chuyển động sau khi đầu trước đã dừng, và cây sào bị nén lại. Trong thuyết tương đối không có vật nào rắn tuyệt đối, vì một vật rắn tuyệt đối sẽ truyền tin về một cú đẩy từ đầu này sang đầu kia ngay lập tức.

::: check chk:std-causality
1. Một sự kiện $P$ có $x = \qty{3}{m}$ và $ct = \qty{-5}{m}$ trên giản đồ của $S$. $P$ nằm trong tương lai, quá khứ hay nơi khác của $O$? Thứ tự của nó với $O$ có thể đổi không?
2. Trong $S$, hai sự kiện có $\Delta x = \qty{8}{m}$ và $c\,\Delta t = \qty{2}{m}$. Một hệ quy chiếu chuyển động theo chiều $+x$ với tốc độ trên bao nhiêu thì thấy chúng theo thứ tự ngược lại?
3. Một cây sào dài \qty{10}{m} đi qua nhà kho của @ex:std-barn với tốc độ $0{,}6c$. Trong $S$ nó dài bao nhiêu? Nó có nằm vừa không?
4. Một tín hiệu đi với tốc độ $3c$ trong $S$. Một hệ quy chiếu chuyển động với tốc độ trên bao nhiêu thì thấy tín hiệu tới nơi trước khi được phát đi?
:::
