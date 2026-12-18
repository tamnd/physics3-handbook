---
title: Điện trường của một điện tích
source: content/E1-electricity-and-magnetism/02-electric-field/01-efl-field.md
source_hash: "17443498"
translator: agent:e1ch02
reviewed_by: ""
---

Định luật Coulomb cho lực giữa hai điện tích từ độ lớn của chúng và khoảng cách giữa chúng. Khi bạn dịch chuyển một điện tích, lực tác dụng lên điện tích kia thay đổi. Định luật không nói gì về những gì ở giữa hai điện tích. Faraday không tin rằng một điện tích tác dụng được tại một chỗ mà nó không có mặt. Ông hình dung không gian xung quanh một điện tích chứa đầy những đường có thể kéo và đẩy, và các điện tích ở đầu các đường chịu lực kéo đó. Dạng hiện đại của hình ảnh này là điện trường. Điện trường tách lực thành hai bước: các điện tích tạo ra điện trường trong không gian xung quanh chúng, và điện trường tại một chỗ đẩy lên điện tích đặt tại chỗ đó.

## Lực trên một đơn vị điện tích

Làm thế nào để tìm điện trường tại một điểm P? Bạn đặt một điện tích nhỏ $q_0$ tại P, giữ nó ở đó và đo lực $\mathbf{F}$ tác dụng lên nó. Điện tích $q_0$ là một **điện tích thử**: một điện tích nhỏ đến mức nó không làm dịch chuyển các điện tích tạo ra điện trường. Khi bạn tăng $q_0$ lên gấp đôi, theo định luật Coulomb mỗi lực tác dụng lên nó tăng gấp đôi, nên $\mathbf{F}$ tăng gấp đôi. Tỉ số $\mathbf{F}/q_0$ không phụ thuộc vào điện tích thử. Tỉ số đó chỉ phụ thuộc vào các điện tích khác và vào vị trí P.

::: definition def:efl-field (Điện trường)
**Điện trường** tại một điểm là lực tác dụng lên một điện tích thử $q_0$ đặt tại điểm đó, chia cho $q_0$:
$$ \mathbf{E} = \frac{\mathbf{F}}{q_0} . $$ {#eq:efl-field}
Đơn vị SI của điện trường là niutơn trên culông, N/C. Một điện tích $q$ đặt tại điểm có điện trường $\mathbf{E}$ chịu lực
$$ \mathbf{F} = q\mathbf{E} . $$ {#eq:efl-force}
:::

Điện trường là một vectơ tại mỗi điểm của không gian. Nó hướng theo lực tác dụng lên một điện tích dương. Một điện tích âm chịu lực ngược chiều điện trường (@fig:efl-test-charge). Ở Chương 4, bạn gặp một tên thứ hai cho cùng đơn vị này, vôn trên mét: $1\ \mathrm{N/C} = 1\ \mathrm{V/m}$.

::: figure fig:efl-test-charge {fig=e1-02-test-charge width=0.8 interactive=test-charge-drag}
Điện trường tại P hướng ra xa điện tích nguồn dương $Q$. (a) Một điện tích thử dương tại P chịu lực $\mathbf{F} = q_0\mathbf{E}$ cùng chiều điện trường. (b) Một điện tích thử âm chịu lực ngược chiều điện trường. Điện trường tại P như nhau trong cả hai trường hợp: nó thuộc về điểm P, không thuộc về điện tích thử.
:::

Vì sao điện tích thử phải nhỏ? Một điện tích thật có độ lớn hữu hạn đẩy lên các điện tích tạo ra điện trường. Trên một quả cầu kim loại, các điện tích di chuyển được, và chúng di chuyển nhiều hơn khi bạn đưa một điện tích thử lớn hơn lại gần. Khi đó lực đo được phụ thuộc vào $q_0$ theo một cách không phải là tỉ lệ đơn giản. Định nghĩa lấy giới hạn của điện tích thử nhỏ: điện trường là điện trường mà các điện tích nguồn tạo ra khi không có gì làm nhiễu chúng. Với các điện tích điểm được giữ cố định, như trong chương này, độ lớn của $q_0$ không quan trọng.

## Điện trường của một điện tích điểm

Đặt một điện tích điểm $q$ tại gốc tọa độ và một điện tích thử $q_0$ tại vị trí $\mathbf{r}$, ở khoảng cách $r$. Định luật Coulomb cho lực $\mathbf{F} = k q q_0 \hat{\mathbf{r}}/r^2$, trong đó $\hat{\mathbf{r}} = \mathbf{r}/r$ là vectơ đơn vị hướng từ $q$ về phía điện tích thử, và $k = 1/(4\pi\varepsilon_0) = 8{,}99 \times 10^9\ \mathrm{N\,m^2/C^2}$. Chia cho $q_0$:
$$ \mathbf{E} = \frac{k q}{r^2}\,\hat{\mathbf{r}} = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\,\hat{\mathbf{r}} . $$ {#eq:efl-point}

Điện trường của một điện tích dương hướng thẳng ra xa nó, và điện trường của một điện tích âm hướng thẳng về phía nó. Độ lớn của điện trường giảm theo $1/r^2$: ở khoảng cách gấp đôi, điện trường yếu đi bốn lần. @fig:efl-point-field-grid vẽ điện trường bằng các mũi tên trên một lưới điểm.

::: figure fig:efl-point-field-grid {fig=e1-02-point-field-grid width=0.8}
Điện trường của (a) một điện tích điểm dương và (b) một điện tích điểm âm, biểu diễn bằng các mũi tên trên một lưới. Mỗi mũi tên bắt đầu tại điểm lưới của nó. Độ dài mũi tên tỉ lệ với độ lớn của điện trường, trừ ở gần điện tích, nơi các mũi tên bị cắt bớt đến một độ dài lớn nhất. Các mũi tên hướng ra xa $+q$ và hướng về phía $-q$, và chúng ngắn lại theo $1/r^2$.
:::

::: example ex:efl-proton (Điện trường của prôtôn tại bán kính Bohr)
Trong nguyên tử hiđrô, êlectron cách prôtôn khoảng $a_0 = 5{,}29 \times 10^{-11}\ \mathrm{m}$. Prôtôn tạo ra điện trường bao nhiêu ở khoảng cách đó, và tác dụng lực bao nhiêu lên êlectron?

Prôtôn có điện tích $e = 1{,}602 \times 10^{-19}\ \mathrm{C}$. Theo @eq:efl-point,
$$ E = \frac{k e}{a_0^2} = \frac{8.99 \times 10^9 \times 1.602 \times 10^{-19}}{(5.29 \times 10^{-11})^2}\ \mathrm{N/C} = 5.14 \times 10^{11}\ \mathrm{N/C} . $$
Điện trường hướng ra xa prôtôn. Êlectron có điện tích $-e$, nên theo @eq:efl-force lực tác dụng lên nó hướng về phía prôtôn, với độ lớn $eE = 8{,}24 \times 10^{-8}\ \mathrm{N}$. Đây chính là lực của định luật Coulomb giữa hai hạt: điện trường cho cùng một câu trả lời qua hai bước.
:::

## Nguyên lí chồng chất

Chương 1 đã chỉ ra rằng lực của nhiều điện tích tác dụng lên một điện tích thử là tổng vectơ của các lực do từng điện tích riêng lẻ tác dụng. Chia mỗi lực cho $q_0$: điện trường của nhiều điện tích là tổng vectơ của các điện trường của chúng. Với các điện tích điểm $q_i$ ở các khoảng cách $r_i$ đến điểm P,
$$ \mathbf{E} = \sum_i \frac{k q_i}{r_i^2}\,\hat{\mathbf{r}}_i , $$ {#eq:efl-superposition}
trong đó $\hat{\mathbf{r}}_i$ là vectơ đơn vị hướng từ điện tích $q_i$ về phía P. @fig:efl-superposition cộng hai điện trường tại một điểm theo quy tắc hình bình hành. Khi tính toán, bạn cộng các thành phần: $E_x$ là tổng các thành phần $x$ của các điện trường, và $E_y$ là tổng các thành phần $y$.

::: figure fig:efl-superposition {fig=e1-02-superposition width=0.8}
Tại P, điện trường $\mathbf{E}_1$ của điện tích dương $q_1$ hướng ra xa $q_1$, và điện trường $\mathbf{E}_2$ của điện tích âm $q_2$ hướng về phía $q_2$. Điện trường tổng $\mathbf{E}$ là tổng vectơ của chúng, tức đường chéo của hình bình hành.
:::

::: example ex:efl-midway (Điện trường tại trung điểm của hai điện tích trái dấu)
Một điện tích $+5{,}0\ \mathrm{nC}$ và một điện tích $-5{,}0\ \mathrm{nC}$ cách nhau 10 cm, như trên @fig:efl-predict. Tìm điện trường tại trung điểm M.

Mỗi điện tích cách M 5,0 cm, nên mỗi điện trường có độ lớn
$$ E_1 = E_2 = \frac{k q}{r^2} = \frac{8.99 \times 10^9 \times 5.0 \times 10^{-9}}{0.050^2}\ \mathrm{N/C} = 1.80 \times 10^4\ \mathrm{N/C} . $$
Điện trường của điện tích dương hướng ra xa nó, tức về phía điện tích âm. Điện trường của điện tích âm hướng về phía điện tích âm. Hai điện trường cùng hướng, nên chúng cộng vào nhau: $E = 3{,}6 \times 10^4\ \mathrm{N/C}$, hướng về phía điện tích âm. Điện trường tại M không bằng không. Hai điện tích trái dấu, nên điện trường của chúng tại M cùng hướng; hai điện tích cùng dấu thì sẽ cho điện trường bằng không. @fig:efl-midway cho thấy hai điện trường tại M, và điện trường tại các điểm khác trên trục.
:::

::: figure fig:efl-midway {fig=e1-02-midway width=0.8}
Trên: tại trung điểm của $+5{,}0\ \mathrm{nC}$ và $-5{,}0\ \mathrm{nC}$, cả hai điện trường đều hướng về phía điện tích âm (@ex:efl-midway). Dưới: thành phần $E_x$ của điện trường dọc theo đường thẳng qua hai điện tích. Giữa hai điện tích, nó dương, và giá trị nhỏ nhất của nó, $3{,}6 \times 10^4\ \mathrm{N/C}$, nằm tại trung điểm. Ở ngoài hai điện tích, nó âm.
:::

::: check chk:efl-field
1. Một điện tích $-2{,}0\ \mathrm{nC}$ nằm tại một điểm có điện trường $3{,}0 \times 10^4\ \mathrm{N/C}$ hướng về phía đông. Tìm lực tác dụng lên nó.
2. Ở cách một điện tích $1{,}0\ \mathrm{nC}$ bao xa thì điện trường bằng $100\ \mathrm{N/C}$?
3. Bạn tăng gấp đôi khoảng cách đến một điện tích điểm và tăng gấp đôi điện tích của nó. Điện trường thay đổi theo hệ số nào?
4. Hai điện tích $+5{,}0\ \mathrm{nC}$ cách nhau 10 cm. Điện trường tại trung điểm của chúng bằng bao nhiêu?
:::

## Điện trường mạnh đến đâu?

@fig:efl-field-ladder đặt một số điện trường lên cùng một thang. Điện trường cách một điện tích 1 nC một khoảng 1 m là 9,0 N/C. Vào một ngày đẹp trời, không khí gần mặt đất có điện trường khoảng 100 N/C, hướng xuống dưới [@feynman1964, Chapter 9]. Điện trường của prôtôn tại chỗ êlectron trong nguyên tử hiđrô là $5 \times 10^{11}\ \mathrm{N/C}$, và tại bề mặt một hạt nhân urani điện trường vào khoảng $2 \times 10^{21}\ \mathrm{N/C}$. Các điện trường trải dài trên hơn hai mươi lũy thừa của mười.

::: figure fig:efl-field-ladder {fig=e1-02-field-ladder width=1}
Các điện trường trên một thang lũy thừa của mười. Điện trường cách 1 nC một khoảng 1 m, điện trường của prôtôn trong nguyên tử hiđrô và điện trường tại bề mặt hạt nhân urani được tính bằng @eq:efl-point; điện trường của khí quyển lúc trời quang và điện trường mà tại đó không khí bị đánh thủng là các giá trị đo được.
:::

Một giá trị trên thang giới hạn các điện trường mà bạn có thể tạo ra trong không khí. Không khí là một chất cách điện tốt vì nó hầu như không có điện tích tự do. Luôn có một vài êlectron tự do, do các tia vũ trụ và sự phóng xạ tự nhiên của mặt đất tạo ra. Điện trường làm một êlectron như vậy tăng tốc giữa các lần nó va chạm với các phân tử không khí. Trên khoảng $3 \times 10^6\ \mathrm{N/C}$ trong không khí khô ở mực nước biển [@purcell2013], một êlectron thu đủ năng lượng giữa hai lần va chạm để bứt một êlectron ra khỏi một phân tử. Bây giờ có hai êlectron tự do, rồi bốn, rồi tám. Không khí trở thành chất dẫn điện, và các điện tích chạy qua nó thành một tia lửa điện. Đây là hiện tượng **đánh thủng điện môi**: một chất cách điện dẫn điện vì điện trường trong nó quá mạnh. Ánh sáng của tia lửa điện phát ra từ các phân tử bị các êlectron va vào.

::: estimate est:efl-spark (Cần bao nhiêu điện tích để tạo ra tia lửa điện?)
Vào một ngày khô, bạn đi qua một tấm thảm rồi chạm vào tay nắm cửa bằng kim loại. Một tia lửa điện phóng ra từ khớp ngón tay của bạn khi nó cách tay nắm vài milimét. Với một mô hình thô, hãy coi khớp ngón tay là một quả cầu bán kính $R = 1\ \mathrm{cm}$ mang điện tích $Q$. Chương 3 chỉ ra rằng ở bên ngoài một quả cầu nhiễm điện, điện trường là điện trường của một điện tích điểm đặt tại tâm quả cầu, nên tại bề mặt $E = kQ/R^2$. Không khí bị đánh thủng khi $E$ đạt $3 \times 10^6\ \mathrm{N/C}$, ứng với điện tích
$$ Q = \frac{E R^2}{k} = \frac{3 \times 10^6 \times (0.01)^2}{8.99 \times 10^9}\ \mathrm{C} \approx 3 \times 10^{-8}\ \mathrm{C} , $$
khoảng 30 nC, tức $2 \times 10^{11}$ êlectron thừa. Với cùng một điện tích, điện trường tại bề mặt tăng theo $1/R^2$: một mũi nhọn bán kính 1 mm chỉ cần một phần trăm điện tích này. Tay nắm cửa làm điện trường trong khe hở nhỏ còn mạnh hơn nữa, vì nó hút các điện tích trái dấu về phía gần của nó. Đó là lí do tia lửa điện phóng ra từ chỗ nhô của khớp ngón tay khi nó đến gần tay nắm, và lí do các cột thu lôi có đầu nhọn. Chương 4 hoàn thành ước lượng này với hiệu điện thế của cơ thể bạn.
:::

## Điện trường mang tin tức

Cho đến đây, điện trường là một cách để tính lực qua hai bước. Nếu các điện tích không bao giờ chuyển động, bạn không mất gì khi bỏ điện trường đi và dùng định luật Coulomb. Khi một điện tích chuyển động, hai hình ảnh khác nhau. Định luật Coulomb, áp dụng tại mỗi thời điểm, nói rằng lực tác dụng lên một điện tích ở xa thay đổi ngay tại thời điểm nguồn chuyển động. Không có phép đo nào phù hợp với điều đó. Sự thay đổi truyền ra từ nguồn với tốc độ ánh sáng $c = 3{,}00 \times 10^8\ \mathrm{m/s}$.

@fig:efl-news cho thấy điều đó diễn ra như thế nào. Một điện tích nằm yên tại A, và tại thời điểm $t = 0$ nó bắt đầu chuyển động sang phải. Tại một thời điểm $t$ sau đó, tin tức về sự khởi động đã đến được các điểm nằm trong khoảng cách $ct$ tính từ A. Bên ngoài vòng tròn đó, điện trường vẫn là điện trường của một điện tích nằm yên tại A. Bên trong vòng tròn, điện trường hướng ra xa vị trí hiện tại B của điện tích. Trong lớp vỏ mỏng ở giữa, các đường sức điện bị bẻ gấp để nối hai hình dạng với nhau. Chỗ gấp khúc này truyền ra ngoài với tốc độ $c$. Ở Chương 13, bạn thấy rằng một chỗ gấp khúc truyền đi như vậy là ánh sáng, và nó mang năng lượng và động lượng từ điện tích đến các điện tích ở xa. Một điện trường mang năng lượng thì không chỉ là một quy tắc để tính lực: nó là một thực thể vật lí, tồn tại tại mỗi điểm dù có điện tích thử ở đó hay không.

::: figure fig:efl-news {fig=e1-02-news width=1}
Một điện tích nằm yên tại A bắt đầu chuyển động tại $t = 0$, và bây giờ ở B. Bên ngoài vòng tròn nét đứt bán kính $ct$ tâm A, tin tức về sự khởi động chưa đến, và các đường sức điện vẫn hướng ra xa A. Bên trong, chúng hướng ra xa B. Trong lớp vỏ mỏng giữa hai vòng tròn, mỗi đường bị bẻ gấp để nối hai phần của nó, và chỗ gấp khúc này truyền ra ngoài với tốc độ ánh sáng. Hình vẽ ứng với tốc độ $v = c/4$ để các chỗ gấp khúc hiện rõ; hình giữ góc của mỗi đường, điều này đúng với các tốc độ nhỏ hơn nhiều so với $c$ [@purcell2013, Chapter 5].
:::
