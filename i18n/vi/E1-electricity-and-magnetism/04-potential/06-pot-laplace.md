---
title: Phương trình Poisson và phương trình Laplace
source: content/E1-electricity-and-magnetism/04-potential/06-pot-laplace.md
source_hash: "8ad2741c"
translator: agent
reviewed_by: ""
---

Cho tới giờ ta xuất phát từ các điện tích và cộng điện thế của chúng lại. Trong một thiết bị thật, ta thường biết một điều khác. Hai cực của một pin giữ hai điện cực ở \qty{9}{V} và \qty{0}{V}, như trong @fig:pot-opening, nhưng không ai cho ta biết các điện tích trên điện cực nằm ở đâu. Trong mục này, ta biến định luật Gauss thành một phương trình cho chính $V$. Sau đó ta giải nó trên một lưới bằng một quy tắc đơn giản mà máy tính lặp lại nhiều lần.

## Các phương trình

Định luật Gauss dạng vi phân, @eq:gau-differential, nói rằng $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$, với $\rho$ là điện tích trên một đơn vị thể tích tại điểm đó. Theo @eq:pot-gradient, điện trường là $\mathbf{E} = -\nabla V$. Thay biểu thức thứ hai vào biểu thức thứ nhất. Divergence của một gradient là tổng các đạo hàm bậc hai, nên:

::: derivation der:pot-poisson (Phương trình Poisson)
Theo các thành phần, $\mathbf{E} = -(\partial V/\partial x, \partial V/\partial y, \partial V/\partial z)$. Divergence cộng đạo hàm của mỗi thành phần theo trục của chính nó:
$$ \nabla\cdot\mathbf{E} = -\left(\frac{\partial^2 V}{\partial x^2} + \frac{\partial^2 V}{\partial y^2} + \frac{\partial^2 V}{\partial z^2}\right) = \frac{\rho}{\varepsilon_0} . $$
Tổng trong ngoặc được viết là $\nabla^2 V$, và $\nabla^2$ được gọi là [toán tử Laplace]{.idx}. Vậy
$$ \nabla^2 V = -\frac{\rho}{\varepsilon_0} . $$ {#eq:pot-poisson}
:::

::: lean der:pot-poisson
Lean kiểm tra phép suy ra này cho mọi hàm $V$ của $x$, $y$ và $z$, với các đạo hàm riêng của Mathlib theo mỗi trục. Với $\mathbf{E} = -(\partial V/\partial x, \partial V/\partial y, \partial V/\partial z)$, nó chỉ ra rằng $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ đúng khi và chỉ khi @eq:pot-poisson đúng. Định luật Gauss ở dạng @eq:gau-differential là giả thiết ở đây.
:::

Đây là **phương trình Poisson**. Nó liên hệ các đạo hàm bậc hai của điện thế tại một điểm với điện tích tại chính điểm đó. Còn bản thân điện thế thì phụ thuộc vào mọi điện tích. Trong khoảng không giữa các vật dẫn điện, và trong không khí quanh một vật tích điện, không có điện tích, và phương trình trở thành
$$ \nabla^2 V = 0 . $$ {#eq:pot-laplace}
Đây là **phương trình Laplace**. Phần lớn các bài toán về vật dẫn điện là bài toán cho phương trình Laplace: điện thế đã biết trên các vật dẫn, và ta muốn tìm nó trong khoảng trống giữa chúng.

Ta có thể kiểm tra @eq:pot-poisson trên quả cầu tích điện của @eq:pot-ball. Bên trong quả cầu, $V = kQ(3R^2 - r^2)/(2R^3)$, và $r^2 = x^2 + y^2 + z^2$. Mỗi số hạng $x^2$, $y^2$ và $z^2$ có đạo hàm bậc hai bằng 2 theo trục của nó, nên $\nabla^2 r^2 = 6$ và $\nabla^2 V = -6kQ/(2R^3) = -3kQ/R^3$. Điện tích trên một đơn vị thể tích là $\rho = Q/(\tfrac43\pi R^3)$, nên $\rho/\varepsilon_0 = 3Q/(4\pi\varepsilon_0R^3) = 3kQ/R^3$. Hai vế bằng nhau. Bên ngoài quả cầu, $V = kQ/r$ thoả mãn phương trình Laplace, như @exr:pot-laplace-check yêu cầu bạn chứng tỏ.

## Trung bình của các điểm lân cận

Phương trình Laplace có một ý nghĩa dễ hiểu. Xét một bài toán không thay đổi theo $z$, như với các vật dẫn dài, hay với lớp nước mỏng trong khay của @fig:pot-opening. Đặt một lưới vuông có bước $h$ lên mặt phẳng. Gần một nút lưới, khai triển Taylor theo $x$ cho
$$ V(x+h) + V(x-h) = 2V(x) + h^2\,\frac{\partial^2 V}{\partial x^2} + \ldots , $$
trong đó dấu ba chấm là các số hạng bậc $h^4$. Điều tương tự đúng theo $y$. Cộng hai biểu thức lại, và tổng các đạo hàm bậc hai bằng không theo @eq:pot-laplace. Vậy bốn điểm lân cận $V_1$ tới $V_4$ của một nút có trung bình, sai khác các số hạng bậc $h^4$,
$$ V_0 = \frac{V_1 + V_2 + V_3 + V_4}{4} . $$ {#eq:pot-mean-value}
Trong khoảng không, điện thế tại mỗi điểm là trung bình của các điện thế quanh nó. Điều đó cũng đúng với trung bình trên một đường tròn quanh điểm, với mọi bán kính mà đường tròn vẫn nằm trong khoảng không. Nếu điện thế thay đổi theo cả ba trục, điều đó đúng với trung bình trên một mặt cầu quanh điểm. @fig:pot-mean-value kiểm tra điều này trên khay.

::: figure fig:pot-mean-value {fig=e1-04-mean-value width=1}
(a) Một nút của lưới vuông có bước $h$ và bốn điểm lân cận của nó. Nơi không có điện tích, $V_0$ là trung bình của $V_1$ tới $V_4$, @eq:pot-mean-value. (b) Điện thế tính được của khay trong @fig:pot-opening trên một đường tròn bán kính \qty{2}{cm}, theo góc $\theta$ quanh đường tròn. Tâm đường tròn nằm cách tâm của điện cực $+$ \qty{5}{cm} về bên phải và \qty{4}{cm} lên trên. Điện thế thay đổi khoảng \qty{2.5}{V} quanh đường tròn, nhưng trung bình của nó (nét đứt) bằng điện thế tại tâm (chấm) tới \qty{0.01}{V}.
:::

Quy tắc này có một hệ quả mạnh. Một giá trị trung bình không thể lớn hơn mọi giá trị mà nó là trung bình. Vậy trong khoảng không, điện thế không có cực đại và không có cực tiểu: giá trị cao nhất và thấp nhất của $V$ nằm trên các vật dẫn hoặc trên biên của vùng. Với một điện tích $q$, thế năng là $qV$, nên trong một vùng không có điện tích nào khác, nó cũng không có cực tiểu. Một điện tích không thể nằm yên ở cân bằng bền trong một điện trường tĩnh trong khoảng không. Đẩy nó đi, và theo ít nhất một hướng, lực sẽ đẩy nó ra xa hơn. Đây là [định lí Earnshaw]{.idx}, và đó là lí do các [bẫy cho từng ion riêng lẻ]{.idx key="bẫy ion"} dùng những điện trường thay đổi theo thời gian, hoặc từ trường.

Hệ quả thứ hai là điện thế trên biên của một vùng xác định điện thế bên trong nó, nếu các điện tích bên trong vùng đã cho trước. Xét hai nghiệm có cùng các điện tích bên trong và cùng giá trị trên biên. Hiệu của chúng không có điện tích, nên nó thoả mãn phương trình Laplace, và nó bằng không trên biên. Nó không có cực đại hay cực tiểu bên trong, nên nó bằng không ở mọi chỗ. Chương 5 dùng [tính duy nhất]{.idx key="định lí duy nhất"} này cho phương pháp ảnh điện (@sec:cap-images).

## Phương pháp hồi phục

@eq:pot-mean-value cho ta một cách tính $V$. Cố định điện thế trên các vật dẫn và trên biên. Đoán điện thế tại các nút tự do, chẳng hạn bằng không. Rồi thay giá trị tại mỗi nút tự do bằng trung bình của bốn điểm lân cận, và làm lại nhiều lần. Mỗi lần đi qua cả lưới là một lượt quét. Các giá trị dần ổn định, và khi chúng thôi thay đổi, mỗi nút tự do là trung bình của các điểm lân cận: lưới thoả mãn phương trình Laplace. Cách làm này được gọi là [phương pháp hồi phục]{.idx} (relaxation). Nó không cần công thức nào cho điện trường, cũng không cần biết các điện tích nằm ở đâu. Năm 1911, [Lewis Fry Richardson]{.idx key="Richardson, Lewis Fry"} đã dùng nó, với các lượt quét làm bằng tay, để tìm ứng suất trong một con đập [@richardson1911].

::: example ex:pot-relax-hand (Hồi phục bằng tay)
Một hộp vuông có $3 \times 3$ nút tự do bên trong. Cạnh trên của hộp ở $V_\text{top} = \qty{100}{V}$ và ba cạnh kia ở \qty{0}{V}. Bắt đầu với \qty{0}{V} tại mọi nút tự do, và trong mỗi lượt quét, tính mọi giá trị mới từ các giá trị cũ. @fig:pot-relax-steps cho thấy các lưới.

Trong lượt quét đầu tiên, mỗi nút của hàng trên có điểm lân cận \qty{100}{V} ở phía trên và \qty{0}{V} ở ba phía kia, nên nó nhận $\qty{100}{V}/4 = \qty{25}{V}$. Các nút khác vẫn ở \qty{0}{V}. Trong lượt quét thứ hai, nút giữa của hàng trên nhận $(100 + 25 + 25 + 0)/4 = 37{,}5$, tính bằng vôn, và các nút góc của hàng trên nhận $(100 + 25 + 0 + 0)/4 = 31{,}25$. Hàng giữa nhận $25/4 = 6{,}25$.

Các giá trị tiếp tục tăng, mỗi lúc một chậm hơn. Sau 13 lượt quét, mọi nút cách giá trị cuối cùng của nó chưa tới \qty{0.5}{V}, và sau 19 lượt quét thì chưa tới \qty{0.05}{V}. Các giá trị cuối cùng là $300/7 = 42{,}86$, $1475/28 = 52{,}68$ và $42{,}86$ ở hàng trên, $18{,}75$, $25$ và $18{,}75$ ở hàng giữa, và $7{,}14$, $9{,}82$ và $7{,}14$ ở hàng dưới. Kiểm tra nút giữa: $(52{,}68 + 18{,}75 + 18{,}75 + 9{,}82)/4 = 25{,}00$.

Giá trị ở nút giữa có lí do của nó. Lần lượt đặt mỗi cạnh trong bốn cạnh ở \qty{100}{V}, các cạnh kia ở \qty{0}{V}. Bốn lưới cộng lại thành lưới có cả bốn cạnh ở \qty{100}{V}, lưới này có \qty{100}{V} tại mọi nút. Do đối xứng, bốn bài toán cho nút giữa cùng một giá trị, nên mỗi bài toán cho nó \qty{25}{V}. @fig:pot-four-sides cho thấy bốn lưới và tổng của chúng.
:::

::: figure fig:pot-relax-steps {fig=e1-04-relax-steps width=1 interactive=relaxation}
Hồi phục bằng tay, @ex:pot-relax-hand. Cạnh trên của hộp ở \qty{100}{V} và các cạnh kia ở \qty{0}{V}; $3 \times 3$ nút tự do bắt đầu ở \qty{0}{V}. Mỗi lượt quét thay mỗi giá trị tự do bằng trung bình của bốn điểm lân cận từ lượt quét trước. (a) Lúc bắt đầu. (b) Sau một lượt quét. (c) Sau hai lượt quét. (d) Sau nhiều lượt quét, nghiệm: mỗi giá trị tự do là trung bình của các điểm lân cận, và nút giữa ở \qty{25}{V}, một phần tư của \qty{100}{V}. Độ đậm của mỗi nút cho thấy giá trị của nó.
:::

::: figure fig:pot-four-sides {fig=e1-04-four-sides width=1}
Vì sao nút giữa của @fig:pot-relax-steps ở \qty{25}{V}. Mỗi lưới là nghiệm khi một cạnh ở \qty{100}{V} (tô màu) và ba cạnh kia ở \qty{0}{V}. Bốn lưới là cùng một nghiệm được quay một phần tư vòng, nên chúng cho nút giữa (viền màu) cùng một giá trị. Tổng của chúng có cả bốn cạnh ở \qty{100}{V}, và nghiệm của nó bằng \qty{100}{V} tại mọi nút, nên mỗi lưới cho nút giữa \qty{25}{V}.
:::

Hai thay đổi làm phương pháp hồi phục nhanh hơn nhiều. Thứ nhất, dùng mỗi giá trị mới ngay khi nó được tính, trong cùng lượt quét. Đây là [phương pháp Gauss-Seidel]{.idx}. Trên lưới của @ex:pot-relax-hand, nó đạt tới \qty{0.05}{V} sau 10 lượt quét thay vì 19. Thứ hai, đưa mỗi giá trị vượt qua trung bình: đặt
$$ V_\text{new} = V_\text{old} + \omega\,(\bar V - V_\text{old}) , $$
trong đó $\bar V$ là trung bình của bốn điểm lân cận và hệ số $\omega$ nằm giữa 1 và 2. Đây là phương pháp [hồi phục quá mức liên tiếp]{.idx} (successive over-relaxation). Các giá trị bò dần về phía nghiệm, nên một bước đi hơi quá một chút sẽ tiết kiệm được nhiều bước.

@fig:pot-relax-converge cho thấy hiệu quả trên một lưới lớn hơn, $39 \times 39$ nút tự do, với cùng điều kiện biên. Để đưa thay đổi lớn nhất trong một lượt quét xuống dưới một phần triệu của \qty{100}{V}, Gauss-Seidel ($\omega = 1$) cần 1269 lượt quét. Với $\omega = 1{,}854$, nó cần 90, ít hơn mười bốn lần. Hệ số tốt nhất cho một hình vuông $N \times N$ nút tự do là $2/(1 + \sin(\pi/(N+1)))$ [@young1954], bằng $1{,}854$ với $N = 39$. Một hệ số quá gần 2 làm các giá trị dao động vượt qua nghiệm, và số lượt quét lại tăng lên.

::: figure fig:pot-relax-converge {fig=e1-04-relax-converge width=1}
Hồi phục quá mức trên một hộp vuông $39 \times 39$ nút tự do, cạnh trên ở \qty{100}{V}, các cạnh kia ở \qty{0}{V}. (a) Số lượt quét cho tới khi không giá trị nào thay đổi quá $10^{-6}$ của \qty{100}{V}, theo hệ số $\omega$. Gauss-Seidel ($\omega = 1$) cần 1269 lượt quét; hệ số tốt nhất, 1,854, cần 90. (b) Thay đổi lớn nhất trong một lượt quét theo số lượt quét, trên thang logarit, với $\omega = 1$ (xám) và $\omega = 1{,}854$ (màu).
:::

::: simulation sim:pot-laplace (Hồi phục cho các vật dẫn ở điện thế cố định) {sim=laplace}
Chương trình `sims/E1/laplace` giải phương trình Laplace trên một lưới vuông trong một hộp nối đất bằng phương pháp hồi phục quá mức, với hệ số tốt nhất cho hộp. Các nút nằm trong một vật dẫn giữ điện thế của nó. Chương trình tìm điện tích trên mỗi vật dẫn từ định luật Gauss trên lưới, và vạch các đường đẳng thế và các đường sức điện cho các hình. Nó tự kiểm tra trên hai hình trụ đồng trục, nơi điện thế đúng đã biết. Đặt điện thế đúng tại các nút bên trong hình trụ trong và bên ngoài hình trụ ngoài. Khi đó, với 20 ô ngang qua hộp, sai số lớn nhất là $4{,}2 \times 10^{-3}$ của điện áp, và với 320 ô thì là $1{,}0 \times 10^{-5}$. Sai số giảm như $h^2$, như khai triển Taylor ở trên dự đoán. Nếu các hình trụ được vẽ thành những bậc thang gồm các ô nguyên, hình dạng bậc thang thêm một sai số chỉ giảm như $h$. Đổi bước lưới bằng cờ `-h` và số đường sức điện bằng `-lines`. Chương 5 dùng cùng chương trình này cho một tụ điện.
:::

## Điện trường tại một mũi nhọn

Chương 5 cho thấy vì sao điện tích trên một vật dẫn dồn về các mũi nhọn của nó (@sec:cap-conductors). Phương pháp hồi phục cho thấy dồn nhiều tới mức nào. @fig:pot-sharp-point là kết quả của `sims/E1/laplace` cho một vật dẫn dài có một mũi nhọn. Mặt cắt của nó là một đường tròn bán kính $R$ với hai sườn thẳng gặp nhau tại một mũi $45^\circ$, cách tâm $2{,}6R$. Nó được giữ ở điện thế $V$ bên trong một hộp vuông nối đất có cạnh $12R$, và lưới có bước $0{,}025R$.

Các đường sức điện bắt đầu cách nhau những bước thông lượng bằng nhau, nên nơi chúng dày đặc, điện trường mạnh. Trong 26 đường, 14 đường rời khỏi hai sườn và mũi, vốn chỉ là một phần nhỏ của bề mặt. Dọc theo một đường đẳng thế sát bề mặt, điện trường là $1{,}74\,V/R$ tại mũi và $0{,}49\,V/R$ ở mặt lưng tròn, nhỏ hơn 3,6 lần trên lưới này. Trên hai sườn phẳng, nó yếu hơn so với ở mặt lưng.

Thông lượng của $\mathbf{E}$ qua đường đẳng thế đó là $3{,}91\,\varepsilon_0V$ trên mỗi đơn vị chiều dài của vật dẫn. Theo định luật Gauss, nó bằng $Q/\varepsilon_0$, và điện tích mà lưới tìm được trên vật dẫn là $3{,}92\,\varepsilon_0V$. Đây là một phép kiểm tra cho toàn bộ phép tính.

Giá trị tại mũi cần được xem xét cẩn thận. Tại một mũi nhọn thật sự, không có bán kính nào cả, điện trường không có giới hạn trên. Trên lưới, mũi nhọn tới mức bằng bước lưới, nên giá trị tại mũi tăng khi bước lưới nhỏ đi: nó là $1{,}14\,V/R$ với bước $0{,}05R$ và $1{,}74\,V/R$ với bước $0{,}025R$. Con số cho thấy xu hướng, không phải một giới hạn. Một mũi thật có một bán kính cong, và bán kính đó quyết định điện trường.

::: figure fig:pot-sharp-point {fig=e1-04-sharp-point width=1}
Một vật dẫn có một mũi nhọn ở điện thế $V$, tính bằng `sims/E1/laplace` trên một lưới có bước $0{,}025R$. Nó là một đường tròn bán kính $R$ với hai sườn gặp nhau tại một mũi $45^\circ$, cách tâm $2{,}6R$, trong một hộp nối đất có cạnh $12R$. (a) Các đường sức điện bắt đầu cách nhau những bước thông lượng bằng nhau: 14 trong 26 đường rời khỏi hai sườn và mũi, và chúng dày đặc ở mũi. Các đường đẳng thế nét đứt, $0{,}3V$ tới $0{,}9V$, theo hình dạng của vật dẫn khi ở gần nó và trở nên tròn khi ở xa hơn. (b) Độ lớn của điện trường dọc theo đường đẳng thế $0{,}95V$, theo độ dài cung $s$ tính từ mũi. Nó là $1{,}74\,V/R$ tại mũi và $0{,}49\,V/R$ ở mặt lưng tròn, nhỏ hơn 3,6 lần, và trên hai sườn thì yếu hơn so với ở mặt lưng. Đường nét đứt là giá trị trung bình, $0{,}43\,V/R$.
:::

## Phóng điện vầng quang

Gần một mũi nhọn, điện trường đạt tới điện trường đánh thủng của không khí ở một điện áp thấp. Coi đầu một cây kim bán kính \qty{0.1}{mm} như một quả cầu nhỏ. Theo @eq:pot-sphere-limit, điện trường của nó đạt tới $E_\mathrm{b}$ ở $\qty{3e6}{V/m} \times \qty{1e-4}{m} = \qty{300}{V}$. Ngưỡng thực tế cao hơn. Gần một quả cầu nhỏ, một electron phải nhận năng lượng của nó trong một lớp mỏng có điện trường mạnh, nên điện trường ngưỡng tăng khi bán kính giảm. Điện trường bề mặt mà ở đó một quả cầu trong không khí còn giữ được vầng quang nhìn thấy được khớp với [định luật Peek]{.idx}, $E_\mathrm{c} = \qty{2.97e6}{V/m} \times (1 + 0{,}485/\sqrt{r/\mathrm{cm}})$, với bán kính từ \qty{1.5}{mm} tới \qty{12}{mm} [@riba2018]. Một quả cầu bán kính \qty{1.5}{mm} cần khoảng \qty{6.7e6}{V/m}, hơn hai lần $E_\mathrm{b}$. Kéo xuống tới \qty{0.1}{mm}, dưới miền đã đo, công thức khớp cho \qty{1.7e7}{V/m}, khoảng sáu lần $E_\mathrm{b}$, tức là \qty{1.7}{kV} trên một quả cầu đứng riêng. @fig:pot-peek cho thấy công thức khớp và điện áp. Một cây kim còn có một thân dài, thân này cũng nhận điện tích và làm giảm điện trường ở mũi với cùng một điện áp. Vì vậy một cây kim bắt đầu phát sáng ở vài kilôvôn. Con số đó vẫn thấp hơn nhiều so với hàng trăm kilôvôn của một máy phát Van de Graaff ở trường học.

::: figure fig:pot-peek {fig=e1-04-peek width=1}
Định luật Peek cho một quả cầu trong không khí. (a) Điện trường bề mặt $E_\mathrm{c}$ ở đó vầng quang xuất hiện, nét liền trên miền bán kính đã đo từ \qty{1.5}{mm} tới \qty{12}{mm} và nét đứt bên ngoài miền đó. Nó bằng \qty{6.7e6}{V/m} tại \qty{1.5}{mm} và \qty{1.7e7}{V/m} tại \qty{0.1}{mm}, cao hơn nhiều so với $E_\mathrm{b}$ (nét đứt). (b) Điện áp $E_\mathrm{c}r$ của một quả cầu đứng riêng khi vầng quang bắt đầu, so với $E_\mathrm{b}r$ của @eq:pot-sphere-limit: \qty{1.7}{kV} so với \qty{300}{V} tại \qty{0.1}{mm}.
:::

Trong điện trường mạnh gần mũi, một electron tự do nhận đủ năng lượng giữa hai lần va chạm để đánh bật electron ra khỏi các phân tử không khí. Không khí gần mũi phát sáng mờ và dẫn điện, và điện tích rò vào không khí thành một dòng ion đều đặn. Ánh sáng này là **phóng điện vầng quang**. Điện trường giảm nhanh khi ra xa mũi, nên ánh sáng chỉ nằm trong một lớp mỏng quanh mũi và không phát triển thành một tia lửa điện vượt qua khe. Các thuỷ thủ thấy nó trên cột buồm của tàu trong cơn bão và gọi nó là [lửa thánh Elmo]{.idx}.

Vì lí do này, vòm của một máy điện áp cao là một quả cầu lớn và trơn nhẵn (@sec:cap-conductors). Một chỗ lồi hay một hạt bụi trên vòm làm điện trường gần nó vượt quá $E_\mathrm{b}$, và vòm rò điện tích ở đó bằng phóng điện vầng quang. Một máy phát Van de Graaff cũng cố ý dùng phóng điện vầng quang: những chiếc lược có các mũi nhọn phun điện tích lên dây đai của nó và lấy điện tích ra lại.

::: check chk:pot-laplace
1. Bốn điểm lân cận của một nút trong khoảng không ở \qty{2.0}{V}, \qty{3.0}{V}, \qty{5.0}{V} và \qty{6.0}{V}. Điện thế tại nút bằng bao nhiêu?
2. Vì sao điện thế trong một vùng không có điện tích không thể có cực tiểu bên trong vùng?
3. Hồi phục quá mức với $\omega = 1{,}854$ cần 90 lượt quét trên một lưới mà Gauss-Seidel cần 1269. Điều gì xảy ra nếu $\omega$ gần bằng 2?
4. Vì sao một cây kim tích điện mất điện tích trong không khí nhanh hơn một quả cầu tích điện ở cùng điện thế?
:::
