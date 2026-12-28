---
title: Độ nhanh và tên lửa có gia tốc
source: content/R1-special-relativity/04-the-lorentz-transformation/05-lrt-rapidity.md
source_hash: "212c57c4"
translator: agent
reviewed_by: ""
---

Các tốc độ không cộng được với nhau, thế mà hai phép chuyển hệ dọc theo một đường thẳng lại cho một phép chuyển hệ. Các phép quay trong mặt phẳng cũng có tính chất tương tự. Độ dốc của hai phép quay không cộng được, nhưng góc của chúng thì cộng được. Liệu có một góc của phép chuyển hệ, tức một con số cộng được khi các phép chuyển hệ nối tiếp nhau? Mục này tìm ra con số ấy, rồi dùng nó để theo dõi một tên lửa tăng tốc suốt một năm.

## Một đại lượng cộng được

Lấy hai phép chuyển hệ dọc theo một đường thẳng, với tốc độ $\beta_1 c$ và $\beta_2 c$, gộp thành phép chuyển hệ $\beta c$ của @eq:lrt-two-boosts. Ta tìm một hàm của $\beta$ mà các giá trị của nó cộng được. Các thừa số của @eq:lrt-add-limit gợi ý một hàm như thế. Chúng cho $1 - \beta$, và khi đổi dấu thì cho $1 + \beta$. Chia hai biểu thức cho nhau:

$$
\frac{1 + \beta}{1 - \beta} = \frac{1 + \beta_1}{1 - \beta_1} \times \frac{1 + \beta_2}{1 - \beta_2} .
$$

Hai mẫu số $1 + \beta_1\beta_2$ triệt tiêu, và tỉ số của phép chuyển hệ gộp bằng tích các tỉ số của hai phép chuyển hệ thành phần. Lôgarit biến một tích thành một tổng.

::: definition def:lrt-rapidity (Độ nhanh)
**Độ nhanh** của một phép chuyển hệ với tốc độ $\beta c$ là

$$
\phi = \frac12 \ln\frac{1 + \beta}{1 - \beta} = \operatorname{artanh}\beta .
$$ {#eq:lrt-rapidity}

Dấu của nó là dấu của $\beta$, và nó không có đơn vị.
:::

Hàm $\operatorname{artanh}$ là hàm ngược của hàm tang hypebolic trong math3:N1, $\tanh\phi = (e^\phi - e^{-\phi})/(e^\phi + e^{-\phi})$. Để kiểm tra, hãy giải @eq:lrt-rapidity theo $\beta$: từ $e^{2\phi}(1 - \beta) = 1 + \beta$ suy ra $\beta = (e^{2\phi} - 1)/(e^{2\phi} + 1) = \tanh\phi$.

::: derivation der:lrt-rapidity-sum (Các độ nhanh cộng được)
Lấy một nửa lôgarit của hai vế của tỉ số ở trên. Vế trái là độ nhanh $\phi$ của phép chuyển hệ gộp. Theo @eq:lrt-rapidity, vế phải là một tổng:

$$
\phi = \phi_1 + \phi_2 .
$$ {#eq:lrt-rapidity-sum}
:::

Quy tắc này mở rộng cho bao nhiêu phép chuyển hệ dọc theo một đường thẳng cũng được. Cộng các độ nhanh của chúng lại, và tốc độ của kết quả là tang hypebolic của tổng. Thứ tự không quan trọng.

## Độ nhanh và tốc độ

Ở các tốc độ nhỏ, độ nhanh gần bằng tốc độ tính theo đơn vị $c$. Chuỗi của lôgarit cho $\phi = \beta + \beta^3/3 + \dots$, nên ở $0{,}1c$ độ nhanh bằng $0{,}1003$. Khi ấy cộng các độ nhanh cũng là cộng các tốc độ, và quy tắc Galilei trở lại.

Ở các tốc độ lớn, hai đại lượng tách xa nhau (@fig:lrt-rapidity). Độ nhanh bằng 0,549 ở $0{,}5c$; 1,472 ở $0{,}9c$; 2,647 ở $0{,}99c$ và 3,800 ở $0{,}999c$. Nó tăng không giới hạn khi $\beta$ tiến tới 1. Mỗi phép chuyển hệ thêm vào một lượng độ nhanh cố định, nhưng tốc độ chỉ nhích dần về phía $c$ và không bao giờ đạt tới.

Hệ số Lorentz có dạng đơn giản khi viết theo độ nhanh. Vì $1 - \tanh^2\phi = 1/\cosh^2\phi$, với $\cosh\phi = (e^\phi + e^{-\phi})/2$, nên

$$
\gamma = \cosh\phi , \qquad \beta\gamma = \sinh\phi .
$$

Ma trận của @eq:lrt-matrix trở thành

$$
\Lambda = \begin{pmatrix} \cosh\phi & -\sinh\phi \\ -\sinh\phi & \cosh\phi \end{pmatrix} .
$$

Nó trông giống ma trận của một phép quay một góc, với các hàm hypebolic thay cho côsin và sin. Hai phép quay trong mặt phẳng cộng góc của chúng. Hai phép chuyển hệ dọc theo một đường thẳng cộng độ nhanh của chúng, và các công thức của $\cosh(\phi_1 + \phi_2)$ và $\sinh(\phi_1 + \phi_2)$ cho ngay tích của @der:lrt-two-boosts chỉ trong một dòng.

Các hệ số của tia sáng trong @eq:lrt-light-rays là hàm mũ của độ nhanh: $\gamma(1 - \beta) = \cosh\phi - \sinh\phi = e^{-\phi}$ và $\gamma(1 + \beta) = e^{\phi}$. Ở $0{,}6c$ chúng bằng 0,5 và 2, nên độ nhanh của $0{,}6c$ là $\ln 2 = 0{,}693$.

::: example ex:lrt-three-boosts (Ba phép chuyển hệ bằng nửa tốc độ ánh sáng)
*Bài toán.* Một hệ quy chiếu chuyển động với tốc độ $0{,}5c$ dọc theo $S$, một hệ thứ hai chuyển động với tốc độ $0{,}5c$ dọc theo hệ thứ nhất, và một hệ thứ ba chuyển động với tốc độ $0{,}5c$ dọc theo hệ thứ hai. Hệ thứ ba chuyển động nhanh đến đâu dọc theo $S$?

*Lời giải.* Theo @eq:lrt-rapidity, mỗi phép chuyển hệ có độ nhanh $\phi_1 = \tfrac12 \ln 3 = 0{,}5493$. Theo @eq:lrt-rapidity-sum, ba phép chuyển hệ gộp lại cho $\phi = 3 \times 0{,}5493 = 1{,}648$. Khi đó $e^{2\phi} = 27$, và

$$
\beta = \frac{e^{2\phi} - 1}{e^{2\phi} + 1} = \frac{26}{28} = 0.9286 .
$$

Hệ thứ ba chuyển động với tốc độ $0{,}929c$. Quy tắc Galilei sẽ cho $1{,}5c$.

*Kiểm tra.* Hai phép chuyển hệ $0{,}5c$ cho $0{,}8c$ (@ex:lrt-two-halves). Thêm một phép nữa, theo @eq:lrt-two-boosts, cho $(0{,}8 + 0{,}5)/(1 + 0{,}4) = 1{,}3/1{,}4 = 0{,}9286$.
:::

::: figure fig:lrt-rapidity {fig=r1-04-rapidity width=1 interactive=lrt-rapidity}
Độ nhanh và tốc độ. (a) Độ nhanh $\phi$ theo tốc độ $\beta$. Gần không, đường cong bám theo đường thẳng $\phi = \beta$ (nét đứt); gần $\beta = 1$, nó tăng không giới hạn. (b) Tốc độ sau $N$ phép chuyển hệ, mỗi phép $0{,}5c$. Các độ nhanh cộng lại, và tốc độ tiến gần $c$ nhưng không bao giờ đạt tới. Tổng Galilei (nét đứt) vượt $c$ sau hai phép chuyển hệ.
:::

## Một tên lửa có gia tốc không đổi

Một phi hành đoàn muốn cảm thấy trọng lượng bình thường của mình suốt chuyến đi. Khi đó một gia tốc kế trên tàu phải chỉ $g = \qty{9.81}{m/s^2}$ ở mọi thời điểm. Số chỉ như thế chính là gia tốc riêng đã gặp ở M1, Chương 13 (@sec:linear-acceleration). Đó là gia tốc trong hệ quy chiếu quán tính mà tên lửa đứng yên ở thời điểm ấy. Trong hệ quy chiếu của Trái Đất, gia tốc không thể giữ mãi bằng $g$, vì tốc độ phải luôn nhỏ hơn $c$. Độ nhanh cho chuyển động ấy chỉ trong vài dòng (@fig:lrt-rocket).

::: derivation der:lrt-rocket (Tên lửa có gia tốc riêng không đổi)
Cho tên lửa xuất phát từ trạng thái nghỉ tại gốc của $S$ ở thời điểm không. Gọi $g$ là gia tốc riêng của nó, giờ là một hằng số bất kì, và $\tau$ là thời gian trên đồng hồ của chính nó. Lấy một hệ quy chiếu mà tên lửa đứng yên ở thời điểm $\tau$. Trong khoảng thời gian ngắn $d\tau$ tiếp theo, tên lửa thu thêm tốc độ $g\,d\tau$ trong hệ quy chiếu ấy. Tốc độ này nhỏ, nên độ nhanh của nó là $g\,d\tau/c$.

Các hệ quy chiếu nằm dọc theo một đường thẳng, nên theo @eq:lrt-rapidity-sum các độ nhanh cộng được. Mỗi khoảng $d\tau$ thêm vào $g\,d\tau/c$, và độ nhanh của tên lửa trong $S$ tăng đều:

$$
\phi = \frac{g\tau}{c} .
$$

Tốc độ và hệ số Lorentz của nó suy ra từ các hàm hypebolic:

$$
\beta = \tanh\frac{g\tau}{c} , \qquad \gamma = \cosh\frac{g\tau}{c} .
$$

Đồng hồ của tên lửa chạy theo nhịp của một đồng hồ có tốc độ của thời điểm ấy, nên trong $S$ ta có $dt = \gamma\,d\tau$. Quãng đường trong $S$ tăng thêm $dx = v\,dt = c\beta\gamma\,d\tau = c\sinh(g\tau/c)\,d\tau$. Đạo hàm của $\sinh$ là $\cosh$, và đạo hàm của $\cosh$ là $\sinh$, nên các tích phân tính từ không là

$$
t = \frac{c}{g}\sinh\frac{g\tau}{c} , \qquad x = \frac{c^2}{g}\left(\cosh\frac{g\tau}{c} - 1\right) .
$$ {#eq:lrt-rocket}
:::

Bước $dt = \gamma\,d\tau$ dùng giả thuyết đồng hồ của @mis:tdl-acceleration: nhịp của một đồng hồ phụ thuộc vào tốc độ của nó, không phụ thuộc vào gia tốc. Các muon của @sec:tdl-storage-ring kiểm chứng giả thuyết ấy ở $10^{18}\,g$.

Vì $\cosh^2 - \sinh^2 = 1$, hai dòng của @eq:lrt-rocket cho $(x + c^2/g)^2 - c^2t^2 = c^4/g^2$. Đường đi là một hypebol trong mặt phẳng $x$ và $ct$, và chuyển động này được gọi là chuyển động hypebol. Sau thời gian dài, đường đi tiến gần đường thẳng $x = ct - c^2/g$. Nó chạy song song với một tia sáng nhưng luôn ở phía sau tia ấy.

::: example ex:lrt-rocket-year (Một năm với gia tốc $g$)
*Bài toán.* Một tên lửa xuất phát từ trạng thái nghỉ và giữ gia tốc riêng $g = \qty{9.81}{m/s^2}$ trong một năm theo đồng hồ của chính nó. Hãy tìm tốc độ của nó, thời gian trên Trái Đất và khoảng cách tới Trái Đất lúc kết thúc.

*Lời giải.* Thời gian $c/g = 2{,}998 \times 10^8/9{,}81 = \qty{3.056e7}{s}$ bằng 0,9684 năm. Một năm của phi hành đoàn là \qty{3.1558e7}{s}, nên $g\tau/c = 3{,}1558/3{,}0561 = 1{,}0326$. Theo @der:lrt-rocket, tốc độ là $\beta = \tanh 1{,}0326 = 0{,}775$, và $\gamma = \cosh 1{,}0326 = 1{,}582$. Theo @eq:lrt-rocket, thời gian trên Trái Đất là $t = 0{,}9684 \times \sinh 1{,}0326 = 0{,}9684 \times 1{,}2262 = 1{,}187$ năm. Khoảng cách $c^2/g$ bằng $c$ nhân với 0,9684 năm, tức 0,9684 năm ánh sáng. Vậy $x = 0{,}9684 \times (1{,}5822 - 1) = 0{,}564$ năm ánh sáng.

*Kiểm tra.* Quy tắc của Newton cho tốc độ $g\tau = 9{,}81 \times 3{,}156 \times 10^7 = \qty{3.096e8}{m/s}$, lớn hơn $c$. Một năm của phi hành đoàn ngắn hơn 1,19 năm trên Trái Đất, đúng như sự giãn thời gian đòi hỏi.
:::

::: figure fig:lrt-rocket {fig=r1-04-rocket width=1}
Một tên lửa có gia tốc riêng $g$, trong hai năm theo đồng hồ của chính nó. (a) Đường đi của nó trong hệ quy chiếu của Trái Đất, với $ct$ và $x$ tính bằng năm ánh sáng. Nó tiến gần đường thẳng của một tia sáng (nét đứt) xuất phát ở sau điểm khởi hành $0{,}968$ năm ánh sáng. (b) Tốc độ của nó theo thời gian của chính nó, tính bằng năm. Quy tắc của Newton (nét đứt) vượt $c$ trước khi hết năm thứ nhất.
:::

::: check chk:lrt-rapidity
1. Hãy tìm độ nhanh của $0{,}8c$ dưới dạng $\ln$ của một số nguyên.
2. Hai phép chuyển hệ dọc theo một đường thẳng, mỗi phép có độ nhanh bằng 1. Phép chuyển hệ gộp có tốc độ bao nhiêu?
3. Vì sao độ nhanh của $0{,}01c$ gần như đúng bằng 0,01?
4. Hãy tìm tốc độ của tên lửa trong @ex:lrt-rocket-year sau nửa năm theo đồng hồ của chính nó.
:::
