---
title: Phân rã ngẫu nhiên và số đếm Poisson
source: content/Q1-modern-physics/07-radioactivity/03-dcy-poisson.md
source_hash: "7cca4098"
translator: agent
reviewed_by: ""
---

Hãy đặt ống đếm Geiger gần một nguồn phóng xạ yếu và lắng nghe. Các tiếng lách cách đến vào những lúc không đều, có khi ba tiếng sát nhau rồi lặng đi một lúc lâu. Đếm trong mười giây được 38, lần sau được 45, lần sau nữa được 31. Nếu mỗi hạt nhân phân rã ngẫu nhiên theo định luật của @sec:dcy-decay-law, thì các số đếm như vậy phải tản mạn đến mức nào? F2 đã trả lời câu hỏi này bằng một quy tắc cho số đếm, đó là định luật Poisson (@sec:dis-poisson). Mục này suy ra định luật ấy từ sự phân rã của từng hạt nhân riêng lẻ. Sau đó mục này kiểm tra định luật trên các số đếm năm 1910 bằng một con số duy nhất, đại lượng $\chi^2$ của bảng.

## Từ từng phân rã đến số đếm

Theo dõi $n$ hạt nhân cùng loại trong khoảng thời gian ngắn $\Delta t$. Theo @thm:dcy-decay-law, mỗi hạt nhân phân rã trong khoảng thời gian đó với xác suất $p = 1 - e^{-\lambda\Delta t}$, và các hạt nhân phân rã độc lập với nhau. Khi đó số hạt nhân $k$ bị phân rã giống như số mặt sáu khi gieo $n$ con xúc xắc. Số này tuân theo phân bố nhị thức, với giá trị trung bình $np$ và phương sai $np(1 - p)$. Trong nguồn thật, $n$ rất lớn còn $p$ rất nhỏ, trong khi số phân rã trung bình $\mu = np$ chỉ cỡ vài đơn vị. Trong giới hạn đó, phân bố nhị thức trở nên đơn giản.

::: derivation der:dcy-poisson (Định luật Poisson suy từ phân bố nhị thức)
Xác suất nhị thức để có $k$ phân rã trong số $n$ hạt nhân là

$$
P_n(k) = \frac{n!}{k!\,(n - k)!}\,p^k(1 - p)^{n - k}.
$$ {#eq:dcy-binomial}

Đặt $p = \mu/n$ và giữ $\mu$, $k$ cố định khi $n$ tăng. Thừa số đầu tiên là $n(n - 1)\cdots(n - k + 1)/k!$, trong đó tử số là tích của $k$ thừa số gần bằng $n$, nên $n!\,p^k/(n - k)! \to \mu^k$. Thừa số $(1 - \mu/n)^{n}$ dần tới $e^{-\mu}$, còn $(1 - \mu/n)^{-k}$ dần tới 1. Vậy

$$
P(k) = \frac{\mu^k}{k!}\,e^{-\mu}.
$$ {#eq:dcy-poisson}

Giá trị trung bình của phân bố nhị thức, $np = \mu$, giữ nguyên. Còn phương sai $np(1 - p) = \mu(1 - \mu/n)$ dần tới $\mu$.
:::

::: theorem thm:dcy-poisson (Định luật Poisson cho số đếm) {lean="none: the limit of the binomial law and the mean and variance of the Poisson law are targets of the Lean list of Q1 that are not written yet"}
Giả sử có nhiều hạt nhân phân rã độc lập, mỗi hạt nhân có xác suất nhỏ để phân rã trong thời gian của một lần đếm. Giả sử thêm rằng số hạt nhân hầu như không đổi trong suốt các lần đếm, và máy dò không bỏ sót số đếm nào vì còn bận với số đếm trước. Khi đó số đếm $k$ trong mỗi khoảng thời gian tuân theo @eq:dcy-poisson, trong đó $\mu$ là số đếm trung bình. Phương sai của số đếm bằng $\mu$, nên độ lệch chuẩn là $\sqrt{\mu}$.
:::

Định luật vẫn đúng khi máy dò chỉ ghi được một phần các phân rã, chẳng hạn một phần mười. Khi đó máy dò phải chọn từng phân rã một cách độc lập, với cùng một xác suất, và $\mu$ là số đếm trung bình chứ không phải số phân rã trung bình. Định luật của số đếm, với độ tản mạn $\sqrt{\mu}$, là cốt lõi của **thống kê số đếm**. @fig:dcy-binom-poisson cho thấy phân bố nhị thức tiến tới định luật này nhanh như thế nào.

::: figure fig:dcy-binom-poisson {fig=q1-07-binom-poisson width=1}
Phân bố nhị thức của số phân rã $k$ với $n = 10$ và $n = 100$ hạt nhân, cả hai đều có giá trị trung bình $np = 3{,}87$, đặt cạnh định luật Poisson với $\mu = 3{,}87$. Với 100 hạt nhân, phân bố nhị thức khác định luật Poisson nhiều nhất 0,004 ở mỗi cột, còn với 10 hạt nhân thì khác tới 0,055.
:::

::: example ex:dcy-few-counts (Không đếm được hạt nào, một hạt, hai hạt)
Một nguồn cho trung bình 3,87 số đếm trong mỗi khoảng 7,5 s. Tìm xác suất để có 0, 1 và 2 số đếm trong một khoảng, và số khoảng như thế dự kiến có trong 2608 khoảng.

Thừa số $e^{-3{,}87} = 0{,}020858$, nên @eq:dcy-poisson cho $P(0) = 0{,}0209$, $P(1) = 3{,}87 \times 0{,}020858 = 0{,}0807$ và $P(2) = (3{,}87^2/2) \times 0{,}020858 = 0{,}1562$. Trong 2608 khoảng, số khoảng dự kiến lần lượt là 54,4; 210,5 và 407,4. Đó chính là các số lí thuyết mà Bateman công bố năm 1910: 54, 210 và 407 [@rutherford1910].
:::

## Số đếm năm 1910 và phép kiểm định khi bình phương

Năm 1910, Rutherford và Geiger đếm hạt alpha của một nguồn poloni trong 2608 khoảng thời gian, mỗi khoảng 7,5 s [@rutherford1910]. F2 so sánh bảng của họ với định luật Poisson theo từng lớp (@sec:dis-rutherford). Mỗi lớp phù hợp với định luật trong phạm vi khoảng 1,2 độ lệch chuẩn, trừ lớp $k = 8$ lệch tới $-2{,}8$. Vậy toàn bộ bảng có phù hợp với định luật không? Trong khoảng một chục lớp, có một lớp lệch xa như thế thì không hiếm, nên ta cần một con số duy nhất cho cả bảng.

Con số đó là đại lượng *khi bình phương* của bảng. Trong mỗi lớp $k$, ta so sánh số khoảng quan sát được $O_k$ với số khoảng dự kiến $E_k$:

$$
\chi^2 = \sum_k \frac{(O_k - E_k)^2}{E_k}.
$$ {#eq:dcy-chi2}

Mỗi số hạng là bình phương của một hiệu, tính theo đơn vị độ lệch chuẩn $\sqrt{E_k}$ của hiệu ấy, vì số khoảng trong mỗi lớp cũng là một số đếm. Nếu định luật đúng, trung bình mỗi số hạng cỡ 1, và $\chi^2$ xấp xỉ bằng số bậc tự do. Số bậc tự do bằng số lớp trừ 1, vì các lớp phải cộng lại bằng tổng số. Mỗi hằng số được khớp từ số liệu lại trừ đi thêm 1. Phép kiểm định cần $E_k$ cỡ 5 trở lên ở mỗi lớp, nên các lớp có $E_k$ nhỏ hơn được gộp lại.

::: experiment xp:dcy-rgb1910 (Bốn phần của một lần đếm dài, 1910)
Người quan sát đếm trong năm ngày, mỗi ngày khoảng 2000 chớp sáng [@rutherford1910]. Mỗi chớp sáng được ghi lên một băng giấy chạy, trên đó cứ nửa phút lại có một vạch đánh dấu. Mỗi ngày nguồn poloni được đưa lại gần màn hơn, để tốc độ đếm gần như không đổi trong khi poloni phân rã dần. Băng được đọc thành bốn phần, và bảng cho riêng từng phần. Bộ dữ liệu `rutherford1910-counts` chứa các số liệu này:

| Phần | I | II | III | IV | Tất cả |
| --- | --- | --- | --- | --- | --- |
| Số khoảng | 792 | 596 | 632 | 588 | 2608 |
| Số hạt | 3179 | 2334 | 2373 | 2211 | 10 097 |
| Trung bình mỗi khoảng | 4,01 | 3,92 | 3,75 | 3,76 | 3,87 |

:::

Gộp cả bốn phần lại, giá trị trung bình là $\mu = 10\,097/2608 = 3{,}8715$. Các lớp từ $k = 0$ đến $10$ có $E_k$ từ 11,3 đến 525,3. Các lớp từ $k = 11$ trở lên được gộp thành một lớp, với $O = 6$ và $E = 5{,}80$. Vậy có 12 lớp, và phép khớp dùng một hằng số là $\mu$. Số bậc tự do là $12 - 1 - 1 = 10$.

::: example ex:dcy-chi2-1910 (Khi bình phương của số liệu năm 1910)
Xét bảng năm 1910. Từ $k = 0$ đến $k \ge 11$, mười hai số hạng của @eq:dcy-chi2 là 0,13; 0,25; 1,42; 0,00; 1,09; 0,52; 1,42; 0,02; 7,78; 0,17; 0,15 và 0,01. Tìm $\chi^2$, và đánh giá mức độ khớp.

Tổng là $\chi^2 = 12{,}96$ với 10 bậc tự do. Nếu định luật đúng, $\chi^2$ có giá trị trung bình 10 và độ lệch chuẩn $\sqrt{2 \times 10} = 4{,}5$, nên 12,96 cao hơn giá trị trung bình chưa tới một độ lệch chuẩn. Xác suất để $\chi^2$ bằng 12,96 hoặc lớn hơn là 0,23. Riêng lớp $k = 8$ đóng góp 7,78 vào tổng, nhưng toàn bộ bảng vẫn phù hợp với định luật Poisson.
:::

Bốn phần của băng kiểm tra một điều khác, @fig:dcy-rgb1910. Giả sử cả năm ngày có chung một giá trị trung bình. Khi đó giá trị trung bình của mỗi phần sẽ tản mạn quanh 3,8715 với độ lệch chuẩn $\sqrt{3{,}8715/n}$ cho $n$ khoảng, tức từ 0,070 đến 0,081. Phần I nằm cao hơn $+2{,}0$ độ lệch chuẩn của nó, còn phần III nằm thấp hơn $-1{,}5$. Bốn số hạng cho $\chi^2 = 8{,}56$ với $4 - 1 = 3$ bậc tự do, ứng với xác suất chỉ 0,036. Vậy số đếm bên trong mỗi phần tuân theo định luật Poisson, nhưng chính tốc độ đếm lại thay đổi đôi chút từ phần này sang phần khác. Điều đó hợp với một nguồn được dịch chuyển bằng tay mỗi ngày một lần, và phép kiểm định phát hiện ra điều ấy chỉ từ các số đếm.

::: figure fig:dcy-rgb1910 {fig=q1-07-rgb1910 width=1}
Số đếm của Rutherford, Geiger và Bateman (1910) [@rutherford1910]. (a) Các số hạng của $\chi^2$ cho mười hai lớp; tổng của chúng là 12,96 với 10 bậc tự do. (b) Số đếm trung bình mỗi khoảng trong từng phần của bốn phần, với độ lệch chuẩn $\sqrt{3{,}8715/n}$, so với giá trị trung bình của cả bốn phần.
:::

## Sai số của một số đếm

Một số đếm $N$ là một lần rút ngẫu nhiên theo một định luật Poisson mà ta không biết giá trị trung bình. Ước lượng tốt nhất của giá trị trung bình ấy chính là $N$, và theo @thm:dcy-poisson, độ bất định chuẩn của ước lượng là $\sqrt{N}$, @eq:dis-sqrt-n. Độ bất định tương đối $1/\sqrt{N}$ chỉ giảm theo căn bậc hai của số đếm. Rutherford và Geiger đếm được 10 097 hạt, nên tổng của họ có độ bất định $\sqrt{10\,097} = 100$, tức 1,0 phần trăm. Khi đó số đếm trung bình mỗi khoảng là 3,872, với độ bất định chuẩn 0,039. Muốn giảm độ bất định đi một nửa, họ phải đếm lâu gấp bốn lần.

Độ bất định này không do máy đếm, cũng không do người quan sát. Nó nằm ngay trong các phân rã. Một máy đếm hoàn hảo, không có thời gian chết, vẫn cho độ tản mạn như vậy, vì bản thân số hạt nhân phân rã trong một khoảng thời gian là ngẫu nhiên.

## Giới hạn phân bố chuẩn

Khi giá trị trung bình lớn, định luật Poisson không còn lệch về một phía, @fig:dcy-normal-limit. Nó có dạng phân bố Gauss (@sec:dis-gaussian) với giá trị trung bình $\mu$ và độ lệch chuẩn $\sqrt{\mu}$. Số đếm là tổng của nhiều khả năng nhỏ độc lập, nên định lí giới hạn trung tâm áp dụng được (@sec:dis-clt). Ở $\mu = 3{,}87$, định luật vẫn còn lệch hẳn về một phía. Độ lệch chuẩn của nó là 1,97, và không số đếm nào có thể thấp hơn giá trị trung bình hai độ lệch chuẩn, vì như thế là dưới không. Thế nhưng có 4,4 phần trăm số đếm cao hơn giá trị trung bình quá hai độ lệch chuẩn, trong khi phân bố Gauss chỉ cho 2,3 phần trăm. Ở $\mu = 100$, xác suất để số đếm nằm từ 90 đến 110 là 0,7065, còn phân bố Gauss cho 0,7063 với cùng khoảng ấy. Vậy với số đếm cỡ 100 trở lên, bạn có thể dùng các quy tắc của phân bố Gauss. Khoảng 68 phần trăm số đếm nằm cách giá trị trung bình không quá $\sqrt{\mu}$, và khoảng 95 phần trăm không quá $2\sqrt{\mu}$.

::: figure fig:dcy-normal-limit {fig=q1-07-normal-limit width=1}
Định luật Poisson (các cột) và phân bố Gauss có cùng giá trị trung bình và độ lệch chuẩn (đường cong). (a) Với $\mu = 3{,}87$, định luật Poisson bị lệch, với đuôi dài hơn ở bên phải. (b) Với $\mu = 100$, hai bên khớp nhau rất sát.
:::

::: check chk:dcy-poisson
1. Một lần đếm được 400. Độ bất định chuẩn của số đếm này là bao nhiêu, và cần số đếm bằng bao nhiêu để có độ bất định tương đối 1 phần trăm?
2. Vì sao phương sai nhị thức $np(1 - p)$ trở thành $\mu$ trong giới hạn Poisson?
3. Một bảng số đếm gồm 15 lớp được so sánh với định luật Poisson có giá trị trung bình lấy từ chính bảng đó. $\chi^2$ có bao nhiêu bậc tự do?
:::
