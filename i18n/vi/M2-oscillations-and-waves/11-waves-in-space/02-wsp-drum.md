---
title: Cái trống
source: content/M2-oscillations-and-waves/11-waves-in-space/02-wsp-drum.md
source_hash: "ced01f77"
translator: agent:m1ch13
reviewed_by: ""
---

Hãy gõ vào giữa mặt trống, rồi gõ gần vành. Hai tiếng nghe khác nhau, dù vẫn là một cái trống: gõ vào mỗi chỗ thì các mode được kích thích theo một tỉ lệ khác. Phần lớn trống có mặt tròn. Một màng tròn có cùng phương trình sóng với một hình chữ nhật, @eq:wsp-membrane, nhưng nó được giữ theo một đường tròn, và điều đó làm thay đổi các mode. Các đường nút bây giờ là những đường tròn và những đường kính, còn các tần số được tính từ nghiệm của những hàm mới, các [hàm Bessel]{.idx}. Mục này tìm các mode đó, giải thích vì sao chúng không tạo thành một dãy họa âm, và cho thấy những người làm [trống tabla]{.idx} và [trống định âm]{.idx} đưa chúng về gần một dãy như vậy bằng cách nào.

## Màng tròn {#sec:wsp-circle}

Căng một màng trên một khung tròn bán kính $R$ và giữ chặt nó ở vành. Mô tả một điểm của màng bằng khoảng cách $r$ từ nó tới tâm và góc $\theta$ của nó tính từ một đường kính cố định. Vành là đường tròn $r = R$, và ở đó $z = 0$. Trong các tọa độ này, toán tử Laplace của @eq:wsp-membrane trở thành
$$ \nabla^2 z = \frac{\partial^2 z}{\partial r^2} + \frac{1}{r}\frac{\partial z}{\partial r} + \frac{1}{r^2}\frac{\partial^2 z}{\partial \theta^2}. $$ {#eq:wsp-polar-laplacian}
Quy tắc đạo hàm hàm hợp biến các đạo hàm theo $x$ và $y$ thành các đạo hàm theo $r$ và $\theta$ (math3:N2), giống như cách Mục 11.3 làm trong ba chiều cho một sóng cầu. Số hạng ở giữa là mới. Nó xuất hiện vì một đường tròn bán kính $r$ dài ra khi $r$ tăng.

Lại tách biến, lần này dưới dạng $z = F(r)\cos(m\theta)\cos\omega t$. Một vòng quay $2\pi$ đưa một điểm về lại chính nó, nên $\cos m\theta$ phải lặp lại sau $2\pi$, và $m$ phải là một số nguyên: $m = 0, 1, 2, \dots$. Thay $z$ này vào @eq:wsp-membrane cùng với @eq:wsp-polar-laplacian. Phần theo góc cho $-m^2/r^2$, và phần theo thời gian cho $-\omega^2/v^2$. Với $k = \omega/v$, phần theo bán kính phải thỏa mãn
$$ F'' + \frac{1}{r}F' + \left(k^2 - \frac{m^2}{r^2}\right)F = 0. $$ {#eq:wsp-bessel}
Đây là phương trình Bessel. Với mỗi $m$, nó có một nghiệm giữ giá trị hữu hạn ở tâm, hàm Bessel $J_m(kr)$. Nghiệm kia tăng không giới hạn tại $r = 0$, nơi màng vẫn liền, nên ta bỏ nó đi. Bạn không cần một công thức cho $J_m$. Hãy dùng nó như bạn vẫn dùng hàm sin: một hàm có giá trị tra trong bảng hoặc tính bằng máy. @fig:wsp-bessel cho thấy ba hàm đầu tiên. Chúng trông như những hàm côsin có độ cao giảm chậm theo $1/\sqrt{x}$, và mỗi hàm cắt trục hoành hết lần này tới lần khác.

::: figure fig:wsp-bessel {fig=m2-11-bessel width=0.9}
Các hàm Bessel $J_0$, $J_1$ và $J_2$, với các nghiệm của chúng được đánh dấu: $j_{mn}$ là nghiệm thứ $n$ của $J_m$, không tính $x = 0$. Hãy nhìn các khoảng cách giữa các nghiệm của một hàm. Lúc đầu chúng không bằng nhau, và chúng chỉ tiến tới $\pi$ khi $x$ lớn.
:::

Vành được giữ chặt, nên $J_m(kR) = 0$. Gọi $j_{mn}$ là nghiệm dương thứ $n$ của $J_m$. Khi đó $kR = j_{mn}$, và vì $\omega = vk$,
$$ \omega_{mn} = \frac{j_{mn}\,v}{R}, \qquad f_{mn} = \frac{j_{mn}\,v}{2\pi R}, \qquad v = \sqrt{\frac{S}{\sigma}}. $$ {#eq:wsp-drum-frequencies}
Các mode của màng tròn là $z_{mn} = A\,J_m(j_{mn}r/R)\cos(m\theta)\cos\omega_{mn}t$. Đây là bảng các nghiệm mà chương này dùng. Các giá trị được tính từ các hàm Bessel trên @fig:wsp-bessel, và một bảng các hàm toán học cho chúng với nhiều chữ số hơn [@olver2026]. [Lord Rayleigh]{.idx key="Rayleigh, Lord"} đã tìm ra các mode này của cái trống, và của hình chữ nhật ở Mục 11.1, trong cuốn sách về âm thanh của ông năm 1877 [@rayleigh1877, Chapter IX].

| Mode $(m, n)$ | (0, 1) | (1, 1) | (2, 1) | (0, 2) | (3, 1) | (1, 2) |
| --- | --- | --- | --- | --- | --- | --- |
| $j_{mn}$ | 2,405 | 3,832 | 5,136 | 5,520 | 6,380 | 7,016 |
| $f_{mn}/f_{01}$ | 1,000 | 1,593 | 2,136 | 2,295 | 2,653 | 2,917 |

## Đường tròn nút và đường kính nút {#sec:wsp-nodal-circles}

Các đường nút của một mode tròn có hai loại. Thừa số $\cos m\theta$ bằng không trên $m$ đường kính, các đường kính nút, cách đều nhau quanh đường tròn. Thừa số $J_m(j_{mn}r/R)$ bằng không tại nơi $j_{mn}r/R$ là một trong các nghiệm $j_{m1}, j_{m2}, \dots, j_{mn}$. Đó là $n$ đường tròn, các đường tròn nút, và đường cuối cùng chính là vành. Trong chương này, mode $(m, n)$ có $m$ đường kính nút và $n$ đường tròn nút, tính cả vành. Vì vậy mode thấp nhất (0, 1) không có đường nút nào bên trong vành, và cả mặt trống chuyển động lên xuống cùng nhau. Một số sách không tính vành. Khi đó họ gọi cùng mode này là (0, 0), nên hãy kiểm tra quy ước trước khi so sánh các bảng.

@fig:wsp-drum-modes cho thấy sáu mode thấp nhất. Đường tròn nút bên trong của mode (0, 2) có bán kính $(j_{01}/j_{02})R = 0{,}436R$. Bên trong nó mặt trống chuyển động theo một chiều, và trong vành khăn bên ngoài nó mặt trống chuyển động theo chiều ngược lại.

::: figure fig:wsp-drum-modes {fig=m2-11-drum-modes width=1}
Sáu mode thấp nhất của một màng tròn có vành cố định, nhìn từ trên xuống, theo thứ tự tần số. Mode $(m, n)$ có $m$ đường kính nút và $n$ đường tròn nút, tính cả vành; các đường nét đứt là các đường nút bên trong vành. Phần màu đỏ đi lên trong khi phần màu xám đi xuống. Phía trên mỗi đĩa là tần số của nó tính theo bội của tần số thấp nhất.
:::

Mỗi mode có $m \ge 1$ đều suy biến, như các mode (2, 1) và (1, 2) của hình vuông. Hình dạng với $\sin m\theta$ thay cho $\cos m\theta$ có cùng tần số, và nó là cùng hình đó xoay đi một nửa góc giữa hai đường kính nút cạnh nhau. Mọi tổ hợp của hai hình này là cùng hình đó xoay đi một góc nào đó. Vì vậy một mặt trống hoàn hảo không có hướng ưu tiên cho các đường kính nút của nó: chỗ dùi trống đánh vào quyết định chúng nằm ở đâu.

::: example ex:wsp-drum-lowest (Mode thấp nhất của một cái trống)
Một mặt trống đường kính $\qty{0.30}{m}$ được kéo căng tới $S = \qty{2000}{N/m}$. Tìm tần số của mode thấp nhất của nó.

*Dữ liệu.* Ta giả sử mặt trống bằng chất dẻo Mylar dày $\qty{0.25}{mm}$, với khối lượng riêng $\qty{1390}{kg/m^3}$. Khối lượng trên một đơn vị diện tích của nó bằng khối lượng riêng nhân độ dày, $\qty{0.35}{kg/m^2}$ lấy hai chữ số. Vậy ta dùng $\sigma = \qty{0.35}{kg/m^2}$ và $R = \qty{0.15}{m}$. Không khí gần mặt trống được bỏ qua.

*Lời giải.* Tốc độ sóng là
$$ v = \sqrt{S/\sigma} = \qty{75.6}{m/s}. $$
Mode thấp nhất là (0, 1), với $j_{01} = 2{,}405$. Theo @eq:wsp-drum-frequencies,
$$ f_{01} = \frac{j_{01}\,v}{2\pi R} = \qty{193}{Hz}. $$

*Kiểm tra.* Sóng phải vừa với mặt trống: một phần tư bước sóng xấp xỉ bằng bán kính, nên $\lambda \approx 4R = \qty{0.6}{m}$ và $f \approx v/(4R) = \qty{126}{Hz}$. Kết quả chính xác lớn hơn $j_{01}\cdot 4/(2\pi) = 1{,}53$ lần, vì mặt trống được giữ khắp vành, còn một sợi dây dài $2R$ chỉ được giữ ở hai đầu. Kết quả gần nốt G3 ở $\qty{196}{Hz}$. Một cái trống thật phát ra âm thấp hơn, vì không khí chuyển động cùng mặt trống làm tăng khối lượng của nó (xem trống định âm ở dưới).
:::

## Vì sao trống không có họa âm {#sec:wsp-no-harmonics}

Hãy đánh cái trống của @ex:wsp-drum-lowest. Nó không chỉ phát ra mode thấp nhất. Cú đánh kích thích nhiều mode cùng lúc, và tai nghe được tổng của chúng.

::: example ex:wsp-drum-ratio (Âm bội thứ nhất của một cái trống)
Tìm tỉ số giữa tần số của mode thứ hai và tần số của mode thứ nhất của một mặt trống, và so sánh với một sợi dây.

*Lời giải.* Hai mode thấp nhất là (0, 1) và (1, 1). Theo @eq:wsp-drum-frequencies, tỉ số của chúng là tỉ số của các nghiệm, $j_{01} = 2{,}405$ và $j_{11} = 3{,}832$:
$$ \frac{f_{11}}{f_{01}} = \frac{j_{11}}{j_{01}} = 1.593. $$
Với một sợi dây, tỉ số đúng bằng 2. Với cái trống của @ex:wsp-drum-lowest, mode thứ hai ở $1{,}593 \times \qty{193}{Hz} = \qty{307}{Hz}$, không phải ở $\qty{386}{Hz}$.

*Kiểm tra.* Đáp số không phụ thuộc vào $S$, $\sigma$ hay $R$: mọi mặt trống có vành cố định và lực căng đều đều có cùng tỉ số này. Trong âm nhạc, 1,593 nằm gần quãng sáu thứ, $2^{8/12} = 1{,}587$, chứ không gần quãng tám.
:::

Vậy cái trống của @fig:wsp-predict-overtones có mode tiếp theo ở $\qty{159}{Hz}$, thấp hơn $\qty{200}{Hz}$. @fig:wsp-drum-vs-string so sánh cái trống với một sợi dây. Một sợi dây giữ chặt ở hai đầu có $\sin kx = 0$ ở hai đầu, và các nghiệm của hàm sin cách đều nhau: $k L = \pi, 2\pi, 3\pi, \dots$. Vì vậy các tần số của nó là bội nguyên của tần số thấp nhất. Cái trống khác ở hai điểm. Thứ nhất, các nghiệm của một hàm Bessel lúc đầu không cách đều nhau: $j_{02}/j_{01} = 2{,}295$, không phải 2. Thứ hai, và quan trọng hơn, các mode có $m$ khác nhau ứng với những hàm khác nhau, và các nghiệm của chúng xen kẽ nhau. Trên khoảng ba lần tần số thấp nhất, các mode chen chúc nhau, và không có một tần số cơ bản chung nào khớp với chúng.

::: figure fig:wsp-drum-vs-string {fig=m2-11-drum-vs-string width=1}
Tần số của các mode tính theo bội của tần số thấp nhất, cho một sợi dây (trên) và cho một mặt trống tròn lí tưởng (dưới). Các số phía trên các vạch của trống là $m$ và $n$. Hãy nhìn các đường chấm của các số nguyên: các vạch của dây nằm trên chúng, còn các vạch của trống, sau vạch đầu tiên, thì không.
:::

Một âm có các tần số là bội nguyên của một tần số có cao độ rõ ràng, và tai nghe được tần số đó ngay cả khi nó yếu. Các mode của một mặt trống không có dạng này, nên một cái trống đơn giản cho một âm không có cao độ rõ ràng. Âm đó cũng tắt nhanh. Một mặt trống nhẹ và rộng, nên nó đẩy nhiều không khí, truyền năng lượng của nó cho âm thanh nhanh chóng, và ngừng dao động sau chưa đầy một giây.

## Trống tabla và trống định âm {#sec:wsp-tabla-timpani}

Từ lâu, các nhạc công Ấn Độ đã tìm ra cách khắc phục điều này. Chiếc trống bên tay phải của bộ tabla và trống mridanga có một miếng tròn màu đen ở giữa mặt trống. Miếng này là một hỗn hợp bột oxit sắt mịn với than, tinh bột và keo, được đắp thành nhiều lớp mỏng, dày nhất ở giữa. Năm 1934, [C. V. Raman]{.idx key="Raman, C. V."} đã đo các mode của những mặt trống như vậy [@raman1934]. Miếng đắp làm tăng khối lượng gần tâm, nên nó hạ nhiều nhất những mode làm tâm chuyển động nhiều. Ở một mặt trống làm tốt, chín mode thấp nhất nhập lại thành năm âm ở 1, 2, 3, 4 và 5 lần tần số thấp nhất. Mode (1, 1) dịch tới hai lần tần số thấp nhất, (2, 1) và (0, 2) cùng dịch tới ba lần, (3, 1) và (1, 2) tới bốn lần, và (4, 1), (2, 2) và (0, 3) tới năm lần. @fig:wsp-tabla-timpani (a) cho thấy các mode đã dời chỗ như thế nào. Đây là các họa âm, và trống tabla có một cao độ rõ ràng, ngân vang.

::: figure fig:wsp-tabla-timpani {fig=m2-11-tabla-timpani width=1}
Hai cách cho một cái trống một cao độ. (a) Chín mode thấp nhất của một mặt trống đều (trên) và của mặt trống có đắp của trống tabla, như Raman đã đo (dưới). Các đường nối mỗi mode với vị trí của nó ở mặt trống có đắp. (b) Các mode $(m, 1)$ của một màng lí tưởng (trên) và các mode đo được của một trống định âm (dưới), tính theo bội của mode (1, 1). Hãy nhìn các đường chấm: ở mặt trống có đắp và ở trống định âm, các mode nằm gần các đường này.
:::

Trống định âm của dàn nhạc giao hưởng làm theo một cách khác. Mặt trống được căng trên một thân trống lớn hình cái nồi bằng đồng hoặc sợi thủy tinh, và người chơi lên dây $S$ bằng một bàn đạp. Ở đây chính không khí làm các mode dời chỗ. Không khí bên ngoài chuyển động cùng mặt trống và làm tăng khối lượng nhiều nhất cho các mode thấp, nên nó hạ chúng nhiều nhất. Không khí trong nồi đẩy lại chủ yếu lên các mode làm thay đổi thể tích của nó, các mode đối xứng $(0, n)$. Các mode đo được (1, 1), (2, 1), (3, 1) và (4, 1) của một trống định âm có các tỉ số 1; 1,50; 1,98 và 2,44 [@fletcher1998]. Với một màng lí tưởng, chúng sẽ là 1; 1,340; 1,665 và 1,980. Các tỉ số đo được gần với $2 : 3 : 4 : 5$, là các họa âm của một tần số bằng một nửa tần số của mode (1, 1). Tai nghe được một nốt rõ ràng, gần tần số của mode (1, 1). Các mode đối xứng $(0, n)$ sẽ làm hỏng nốt đó. Người chơi đánh vào mặt trống ở khoảng một phần tư quãng đường từ vành tới tâm, nơi các mode đối xứng chuyển động ít hơn các mode $(m, 1)$, nên cú đánh kích thích chúng ít hơn. Chúng cũng truyền năng lượng cho không khí nhanh và tắt trước.

::: check chk:wsp-drum
1. Mode (2, 3) có bao nhiêu đường kính nút và bao nhiêu đường tròn nút bên trong vành?
2. Mode thấp nhất của một cái trống ở $\qty{120}{Hz}$. Mode (2, 1) của nó ở tần số nào?
3. Một người làm trống tăng gấp đôi bán kính của một mặt trống và giữ nguyên $S$ và $\sigma$. Điều gì xảy ra với mọi tần số?
4. Một tay trống đánh vào đúng tâm của một mặt trống. Cú đánh hoàn toàn không kích thích những mode nào, và vì sao?
:::
