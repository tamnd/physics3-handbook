---
title: Entropy là một phép đếm
source: content/T1-thermal-physics/14-statistics/02-stt-boltzmann-entropy.md
source_hash: "1a964dbb"
translator: agent
reviewed_by: ""
---

Đặt một hòn đá nóng sát vào một hòn đá lạnh, và nhiệt truyền từ hòn nóng sang hòn lạnh cho tới khi hai hòn ấm như nhau. Chương 7 biến điều này thành một định luật, và Chương 8 cho nó một đại lượng, là entropy, thứ phải tăng lên. Cả hai chương đều không nói được vì sao. Giờ thì các đồng xu đã cho ta một lí do thuộc kiểu mới: mọi thứ đi về nơi có nhiều cách. Nếu đó là ý nghĩa của nguyên lí thứ hai, thì entropy phải là một số đo của số cách. Số đo nào?

## Từ số cách tới entropy

Đặt hai hệ cạnh nhau. Entropy của chúng cộng vào nhau, $S = S_1 + S_2$, giống như thể tích và năng lượng. Số trạng thái vi mô thì không. Mỗi trạng thái vi mô của hệ thứ nhất có thể đi với mọi trạng thái vi mô của hệ thứ hai, nên các số ấy nhân với nhau, $\Omega = \Omega_1\Omega_2$. Hai đồng xu và ba đồng xu cho $4 \times 8 = 32$ cách, chứ không phải 12. Vậy entropy phải là một hàm biến tích thành tổng. Đó chính là việc của lôgarit.

::: definition def:stt-boltzmann-entropy (Entropy Boltzmann)
**Entropy Boltzmann** của một trạng thái vĩ mô có số trạng thái vi mô $\Omega$ là
$$ S = k_\mathrm{B} \ln \Omega , $$ {#eq:stt-boltzmann}
trong đó $k_\mathrm{B} = \qty{1.381e-23}{J/K}$ là hằng số Boltzmann.
:::

Đây có phải chính là entropy mà Clausius tìm ra từ nhiệt không? Hãy thử nó trên một trường hợp mà bạn đã biết đáp số. Cho một chất khí có $N$ phân tử tăng thể tích gấp đôi ở nhiệt độ không đổi. Bây giờ mỗi phân tử có số chỗ nhiều gấp đôi. Với một phân tử, số cách tăng gấp đôi. Với hai phân tử, nó tăng gấp bốn, và với cả $N$ phân tử, nó tăng gấp $2^N$ lần. Vậy
$$ \Delta S = k_\mathrm{B} \ln 2^N = N k_\mathrm{B} \ln 2 = nR \ln 2 , $$ {#eq:stt-doubling}
vì $Nk_\mathrm{B} = nR$. Với một mol, đó là \qty{5.76}{J/K}, đúng con số mà @ex:ent-doubling tìm ra từ một nhiệt lượng và một nhiệt độ. Trong phép đếm này không có nhiệt, và cũng không có nhiệt độ. Sự trùng khớp ấy còn định luôn hằng số. Đặt bất kì số nào khác trước lôgarit thì hai entropy sẽ không khớp nhau.

Định nghĩa mới làm được một điều mà định nghĩa cũ không làm được. Clausius chỉ tìm được độ biến thiên của entropy. Công thức Boltzmann thì có số không: khi một hệ có một trạng thái vi mô duy nhất, $\Omega = 1$ và $S = 0$. Điều này cho không độ tuyệt đối ý nghĩa của nó. Khi một vật lạnh đi, nó có ít năng lượng hơn để chia, nên có ít cách chia hơn. Ở không độ tuyệt đối, nó nằm trong trạng thái có năng lượng thấp nhất, và nếu chỉ có một trạng thái như thế thì chẳng còn gì để đếm. Đó là *nguyên lí thứ ba của nhiệt động lực học*.

Những con số này lớn cỡ nào? Với 100 đồng xu, $\ln 2^{100} = 69{,}3$, nên entropy là \qty{9.6e-22}{J/K}. Chừng ấy chẳng là gì. Bây giờ cho một jun nhiệt truyền vào một cốc nước ở \qty{300}{K}. Entropy tăng \qty{3.3e-3}{J/K}, nên $\ln\Omega$ tăng $2{,}4 \times 10^{20}$. Số cách được nhân lên $e^{2{,}4 \times 10^{20}}$ lần. Hằng số Boltzmann nhỏ là vì ta sống giữa những con số như vậy.

## Chia năng lượng trong một chất rắn

Vị trí không phải là thứ duy nhất để đếm. Các phân tử còn chia nhau năng lượng. Hệ đơn giản nhất cho thấy điều này là một chất rắn.

Trong tinh thể, mỗi nguyên tử bị giữ ở chỗ của nó, và nó có thể dao động quanh chỗ ấy như thể treo trên những lò xo. Vật dao động như vậy là một dao động tử. Vật lí lượng tử nói rằng một dao động tử không thể có năng lượng tuỳ thích. Nó nhận năng lượng theo từng bậc bằng nhau $\varepsilon$, gọi là lượng tử. Tập Q1 kể chuyện người ta tìm ra điều này thế nào. Ở đây ta chỉ cần quy tắc ấy, và nó làm cho năng lượng dễ đếm như đồng xu. Mô hình coi chất rắn là $N$ dao động tử như nhau cùng chia $q$ lượng tử gọi là *chất rắn Einstein*. Năng lượng của nó là $U = q\varepsilon$.

::: derivation der:stt-einstein (Số trạng thái vi mô của chất rắn Einstein)
Viết mỗi trạng thái vi mô thành một hàng kí hiệu. Đặt một chấm cho mỗi lượng tử, và một vạch ở chỗ một dao động tử kết thúc và dao động tử kế tiếp bắt đầu. Với ba dao động tử, hai chấm, một vạch, không chấm nào, một vạch rồi một chấm nghĩa là chúng giữ 2, 0 và 1 lượng tử (@fig:stt-einstein-ten). Với $N$ dao động tử có $q$ chấm và $N - 1$ vạch. Mỗi thứ tự của các kí hiệu này là một trạng thái vi mô, và mỗi trạng thái vi mô là một thứ tự như thế. Vậy ta chọn xem $q$ chỗ nào trong $q + N - 1$ chỗ có chấm:
$$ \Omega(N, q) = \frac{(q + N - 1)!}{q!\,(N - 1)!} . $$ {#eq:stt-einstein}
:::

::: lean der:stt-einstein
Lean kiểm tra phép suy ra này bằng cách đếm, với mọi $N \ge 1$ và $q$. Một trạng thái vi mô là một dãy $N$ số tự nhiên có tổng $q$. Lean cũng kiểm tra @der:stt-temperature tại đỉnh của entropy, và @der:stt-solid với dạng gần đúng $1 + N/q$ là giả thiết.
:::

::: figure fig:stt-einstein-ten {fig=t1-14-einstein-ten width=0.85}
Ba dao động tử chia nhau ba lượng tử theo mười cách. Mỗi ô là một trạng thái vi mô, mỗi cột trong ô là một dao động tử, và mỗi chấm là một lượng tử. Bên dưới: cũng những trạng thái vi mô ấy, viết bằng chấm và vạch.
:::

::: example ex:stt-three-three (Ba dao động tử và ba lượng tử)
Tìm số trạng thái vi mô và entropy của một chất rắn Einstein có 3 dao động tử và 3 lượng tử.

*Giải.* Theo @eq:stt-einstein, $\Omega = 5!/(3!\,2!) = 120/12 = 10$. Entropy là $S = k_\mathrm{B}\ln 10 = 1{,}381 \times 10^{-23} \times 2{,}303 = \qty{3.18e-23}{J/K}$.

*Kiểm tra.* Phân loại mười trạng thái vi mô ở @fig:stt-einstein-ten. Cả ba lượng tử trong một dao động tử: 3 cách. Hai ở một cái và một ở cái khác: 6 cách. Mỗi cái một lượng tử: 1 cách. Tổng là 10.
:::

## Hai chất rắn chạm nhau

Bây giờ cho hai chất rắn chạm nhau. Chất rắn A có $N_\mathrm{A}$ dao động tử, chất rắn B có $N_\mathrm{B}$, và cả hai cùng giữ $q$ lượng tử có thể đi từ bên này sang bên kia. Khi A có $q_\mathrm{A}$ lượng tử thì B có phần còn lại. Số cách của phép chia này là tích $\Omega_\mathrm{A}\Omega_\mathrm{B}$.

Hãy bắt đầu nhỏ, với ba dao động tử mỗi bên và sáu lượng tử. Nếu A không giữ gì, có $1 \times 28 = 28$ cách. Nếu mỗi bên giữ ba, có $10 \times 10 = 100$ cách. Tất cả các phép chia cộng lại có 462 cách. Vậy phép chia đều có xác suất 22 %, còn phép chia để A trống không có 6 %. Trong một chất rắn nhỏ như thế, năng lượng sóng sánh qua lại. Thỉnh thoảng bạn sẽ thấy nó nằm trọn trong B.

@fig:stt-two-solids cho thấy điều xảy ra với một cặp lớn hơn, có 60 và 40 dao động tử và 100 lượng tử. Một đỉnh nhọn đứng ở $q_\mathrm{A} = 60$. Ở đó, mỗi bên có một lượng tử cho mỗi dao động tử. Nếu lúc đầu trao hết năng lượng cho B thì xác suất của trạng thái ấy chỉ khoảng $10^{-24}$. Các lượng tử lang thang từ dao động tử này sang dao động tử khác, và chẳng bao lâu cặp ấy ở gần đỉnh và cứ ở đó. Bạn sẽ nói rằng nhiệt đã truyền từ B sang A cho tới khi hai bên ấm như nhau.

::: figure fig:stt-two-solids {fig=t1-14-two-solids width=1 interactive=stt-einstein}
Hai chất rắn Einstein chia nhau năng lượng. Các cột cho xác suất để chất rắn A giữ $q_\mathrm{A}$ lượng tử. (a) Mỗi bên ba dao động tử, với 6 lượng tử. (b) 60 dao động tử ở A và 40 ở B, với 100 lượng tử.
:::

Một hạt cát có hơn $10^{18}$ nguyên tử, và đỉnh của nó hẹp hơn mọi nét bút vẽ được. Đó là nguyên lí thứ hai tác động lên năng lượng. Entropy toàn phần $S = k_\mathrm{B}\ln(\Omega_\mathrm{A}\Omega_\mathrm{B})$ tăng cho tới khi đạt giá trị lớn nhất, vì gần như mọi cách đều nằm ở đó.

## Nhiệt độ từ một độ dốc

Ở đỉnh, hai chất rắn có cùng nhiệt độ. Vậy phép đếm phải biết nhiệt độ là gì.

::: derivation der:stt-temperature (Nhiệt độ từ phép đếm)
Cho hai hệ A và B chia nhau năng lượng $U = U_\mathrm{A} + U_\mathrm{B}$. Chuyển một phần nhỏ năng lượng $\mathrm{d}U$ từ B sang A. Entropy toàn phần thay đổi một lượng
$$ \mathrm{d}S = \frac{\partial S_\mathrm{A}}{\partial U_\mathrm{A}}\,\mathrm{d}U - \frac{\partial S_\mathrm{B}}{\partial U_\mathrm{B}}\,\mathrm{d}U . $$
Ở đỉnh, $\mathrm{d}S = 0$, nên hai độ dốc bằng nhau. Hai vật ở trạng thái cân bằng có chung nhiệt độ, và chúng có chung độ dốc. Vậy độ dốc phải là một hàm của nhiệt độ. Hàm nào thì suy ra từ @eq:ent-fundamental, $\mathrm{d}U = T\,\mathrm{d}S - p\,\mathrm{d}V$. Ở thể tích không đổi, $\mathrm{d}S = \mathrm{d}U/T$, nên
$$ \frac{1}{T} = \left(\frac{\partial S}{\partial U}\right)_V . $$ {#eq:stt-temperature}
:::

Đây là một cách mới để đọc nhiệt kế. $1/T$ cho biết một vật được thêm bao nhiêu cách khi bạn cho nó một chút năng lượng. Vật lạnh là kẻ nghèo. Một món quà nhỏ cho nó thêm nhiều cách, và độ dốc của nó lớn. Vật nóng có thừa năng lượng, và thêm hay bớt một chút hầu như chẳng đáng kể với nó. Khi năng lượng đi từ nóng sang lạnh, vật lạnh được thêm nhiều cách hơn số cách mà vật nóng mất đi. Vì thế nhiệt truyền theo chiều này (@fig:stt-slopes).

::: figure fig:stt-slopes {fig=t1-14-slopes width=0.9}
Entropy của hai chất rắn ở @fig:stt-two-solids (b) và tổng của chúng, theo đơn vị $k_\mathrm{B}$, theo số lượng tử trong A. Ở $q_\mathrm{A} = 20$, đường của A dốc còn đường của B thoải, nên A là chất rắn lạnh hơn, và năng lượng đi vào nó. Ở đỉnh của tổng, hai độ dốc triệt tiêu nhau.
:::

## Phép đếm nói gì về nhiệt dung

Thêm một bước nữa, phép đếm đưa ra một dự đoán mà nhiệt lượng kế thử được.

::: derivation der:stt-solid (Nhiệt độ của chất rắn Einstein)
Cho một chất rắn Einstein thêm một lượng tử. Theo @eq:stt-einstein, số trạng thái vi mô của nó được nhân với
$$ \frac{\Omega(N, q + 1)}{\Omega(N, q)} = \frac{q + N}{q + 1} \approx 1 + \frac{N}{q} , $$
khi $q$ lớn. Vậy $S$ tăng $k_\mathrm{B}\ln(1 + N/q)$ trong khi $U$ tăng $\varepsilon$, và @eq:stt-temperature cho
$$ \frac{1}{T} = \frac{k_\mathrm{B}}{\varepsilon}\ln\left(1 + \frac{N}{q}\right) , \qquad \frac{q}{N} = \frac{1}{e^{\varepsilon/(k_\mathrm{B}T)} - 1} . $$ {#eq:stt-solid}
Dạng thứ hai là dạng thứ nhất giải theo $q/N$, số lượng tử trung bình trong một dao động tử.
:::

Trong một chất rắn ấm, mỗi dao động tử có nhiều lượng tử. Khi đó $N/q$ nhỏ, $\ln(1 + N/q) \approx N/q$, và $U = q\varepsilon = Nk_\mathrm{B}T$. Bậc $\varepsilon$ đã biến mất khỏi công thức. Một nguyên tử có thể dao động theo ba phương, nên nó được tính là ba dao động tử, và một mol có $U = 3RT$. Nhiệt dung của nó là $3R = \qty{24.9}{J/(mol.K)}$. Đó là định luật Dulong và Petit (@law:cal-dulong-petit), mà Chương 4 chỉ có thể rút ra từ số liệu của mười ba nguyên tố. Ta đã có nó nhờ đếm.

Khi lạnh, $k_\mathrm{B}T$ nhỏ hơn một bậc, và phần lớn dao động tử không có lượng tử nào. Khi đó chất rắn gần như không nhận nhiệt vào được, và nhiệt dung của nó giảm về không. Đó chính là đoạn tụt xuống của đồng ở @fig:cal-cold-solids, mà Chương 4 chỉ nói được rằng vật lí cổ điển không có lí do nào cho nó. Lí do đây: năng lượng đến theo từng bậc, và khi lạnh thì bậc đầu tiên quá cao. Einstein tìm ra điều này năm 1907 [@einstein1907].

::: check chk:stt-boltzmann-entropy
1. Hệ 1 có 5 trạng thái vi mô và hệ 2 có 8. Cả hai cùng nhau có bao nhiêu? Chứng tỏ rằng entropy của chúng cộng vào nhau.
2. Tìm số trạng thái vi mô của một chất rắn Einstein có 2 dao động tử và 4 lượng tử, và liệt kê các trạng thái ấy.
3. Một chất khí giãn ra tới thể tích gấp ba ở nhiệt độ không đổi. Số trạng thái vi mô của nó tăng gấp bao nhiêu lần?
4. Từ một jun, vật A được thêm $5 \times 10^{20}$ vào $\ln\Omega$, còn vật B được thêm $2 \times 10^{20}$. Vật nào lạnh hơn? Nhiệt truyền theo chiều nào?
5. Ở @fig:stt-two-solids (b), đỉnh sẽ nằm ở đâu nếu cặp ấy có 200 lượng tử?
:::
