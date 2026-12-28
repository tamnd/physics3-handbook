---
title: Sợi xích và cái lon
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/04-bsl-chain-cylinder.md
source_hash: "6950619e"
translator: agent
reviewed_by: ""
---

Chương 8 đã tìm các mode của sợi xích treo bằng cách cộng một chuỗi từng số hạng. Chuỗi ấy chính là $J_0$, nên giờ chỉ cần một bảng không điểm là giải xong sợi xích. Vì sao sợi xích lại dao động như một mặt trống? Và một lon thực phẩm phải nằm trong lò hơi bao lâu thì tâm của nó mới nóng? Mục này trả lời cả hai câu bằng $J_0$ và các không điểm của nó.

## Lại là sợi xích treo

Sợi xích của @eq:stl-chain-modes có nghiệm $X = S(\lambda x)$, và @sec:bsl-functions đã chứng tỏ $S(z) = J_0(2\sqrt{z})$. Với $\lambda = \omega^2/g$, điều kiện ở đầu trên $X(L) = 0$ thành $2\omega\sqrt{L/g} = j_{0,k}$. Vậy
$$ \omega_k = \frac{j_{0,k}}{2}\sqrt{\frac{g}{L}} , \qquad X_k(x) = J_0\!\left(j_{0,k}\sqrt{\frac{x}{L}}\right) . $$ {#eq:bsl-chain}
Với sợi xích dài \qty{80}{cm}, tần số thấp nhất là $f_1 = (2{,}4048/4\pi)\sqrt{9{,}81/0{,}80} = \qty{0.670}{Hz}$, như trong @ex:stl-chain. Điểm đứng yên của mode 2 nằm ở nơi $j_{0,1} = j_{0,2}\sqrt{x/L}$, tại $x = (2{,}4048/5{,}5201)^2L = 0{,}190\,L$, tức cao hơn đầu dưới \qty{15.2}{cm}.

Tỉ số $f_2/f_1 = 5{,}5201/2{,}4048 = 2{,}295$ là tỉ số giữa hai mode $(0, 2)$ và $(0, 1)$ của trống. Đó không phải chuyện tình cờ. Đặt $x = Lr^2/a^2$ vào @eq:stl-chain. Khi đó $x\,\partial_x = \tfrac{1}{2}r\,\partial_r$, và phương trình của sợi xích trở thành
$$ \frac{\partial^2 u}{\partial t^2} = \frac{ga^2}{4L}\,\frac{1}{r}\frac{\partial}{\partial r}\Bigl(r\,\frac{\partial u}{\partial r}\Bigr) , $$
tức phương trình sóng của một mặt trống tròn có chuyển động không phụ thuộc góc. Sợi xích là một mặt trống nhìn dọc theo một bán kính, với độ cao trên sợi xích tăng theo bình phương khoảng cách tới tâm (@fig:bsl-chain). Chân sợi xích là tâm mặt trống, còn cái móc là vành. Gần chân, sợi xích chùng và cong nhiều nhất. Căn bậc hai trong @eq:bsl-chain kéo giãn đoạn ấy ra, nên khi vẽ theo $r$, chân sợi xích phẳng như tâm của mặt trống.

::: figure fig:bsl-chain {fig=f4-10-chain width=1}
Sợi xích treo như một mặt trống. (a) Mode 1 (màu nhấn) và mode 2 (nét đứt) của một sợi xích dài \qty{80}{cm}, với độ cao tính từ đầu dưới vẽ theo chiều dọc và độ lệch sang ngang. Mode 2 đứng yên tại \qty{15.2}{cm} (chấm). (b) Cũng hai hình dạng ấy theo $r/a = \sqrt{x/L}$: đó là phần theo bán kính $J_0(2{,}4048\,r/a)$ và $J_0(5{,}5201\,r/a)$ của hai mode $(0, 1)$ và $(0, 2)$ của trống, với điểm đứng yên tại $r/a = 0{,}436$.
:::

## Nhiệt trong một hình trụ dài

Phương trình nhiệt trong hình trụ cũng tách biến theo cùng cách. Xét một hình trụ dài hơn bề rộng nhiều, để nhiệt chỉ truyền ra ngoài theo $r$. Gọi $\theta$ là mức nó thấp hơn nhiệt độ bề mặt. Khi đó $\theta_t = D\nabla^2\theta$ với $\theta = 0$ tại $r = a$. Các mode là $J_0(j_{0,k}r/a)$, và mode $k$ nhỏ dần theo $e^{-Dj_{0,k}^2t/a^2}$, theo @eq:bsl-helmholtz với $k^2 = \lambda/D$.

Giả sử lúc đầu cả hình trụ ở cùng một nhiệt độ, thấp hơn bề mặt một lượng $\theta_0$. Các hệ số suy ra từ @eq:bsl-orthogonality. Tích phân ở tử số là $\int_0^a\theta_0J_0(j r/a)\,r\,\mathrm{d}r = \theta_0(a^2/j)J_1(j)$, theo quy tắc $(xJ_1)' = xJ_0$ của @eq:bsl-derivatives. Mẫu số là $\tfrac{1}{2}a^2J_1(j)^2$. Tỉ số của chúng cho
$$ \frac{\theta(r, t)}{\theta_0} = \sum_{k=1}^{\infty}\frac{2}{j_{0,k}J_1(j_{0,k})}\,J_0\!\left(\frac{j_{0,k}\,r}{a}\right)e^{-Dj_{0,k}^2t/a^2} . $$ {#eq:bsl-cylinder-heat}
Ba hệ số đầu là $1{,}602$, $-1{,}065$ và $0{,}851$. Các số mũ $j_{0,k}^2$ là $5{,}78$, $30{,}5$ và $74{,}9$, nên mode thứ hai tắt nhanh gấp năm lần mode thứ nhất. Ít lâu sau lúc đầu, chỉ còn lại mode thứ nhất, như với thanh ở Chương 7.

::: example ex:bsl-can (Làm nóng một lon trong lò hơi)
Một lon rộng \qty{7.4}{cm} được rót đầy một loại thực phẩm nghiền sệt ở \qty{70}{°C}. Thực phẩm này chỉ truyền nhiệt bằng dẫn nhiệt, với $D = \qty{1.5e-7}{m^2/s}$. Lon được đưa vào nồi tiệt trùng, một lò hơi nước ở \qty{121}{°C}. Hơi nước ngưng tụ trên vỏ kim loại và giữ bề mặt ở \qty{121}{°C}. Coi lon là một hình trụ dài. Sau bao lâu tâm lon đạt \qty{115}{°C}?

*Ước lượng.* Thang thời gian là $a^2/D = (0{,}037)^2/(1{,}5\times10^{-7}) = \qty{9130}{s}$, khoảng hai tiếng rưỡi. Mode thấp nhất nhỏ dần với hằng số thời gian $a^2/(Dj_{0,1}^2) = \qty{1580}{s}$, khoảng \qty{26}{min}. Tâm lon phải thu hẹp phần lớn khoảng chênh \qty{51}{°C}, xuống còn \qty{6}{°C}, việc này mất vài hằng số thời gian. Đáp số cỡ một giờ.

*Lời giải.* Tại tâm $J_0(0) = 1$. Giữ mode thứ nhất:
$$ \frac{6}{51} = 1.602\,e^{-5.783\,Dt/a^2} , \qquad \frac{Dt}{a^2} = \frac{\ln(1.602 \times 51/6)}{5.783} = 0.452 . $$
Vậy $t = 0{,}452 \times \qty{9130}{s} = \qty{4120}{s}$, tức \qty{69}{min}.

*Kiểm tra.* Tại $Dt/a^2 = 0{,}452$, mode thứ hai là $1{,}065\,e^{-30{,}5 \times 0{,}452} = 1{,}1\times10^{-6}$, quá nhỏ để làm đổi đáp số. Tổng của ba mươi mode cũng cho \qty{68.7}{min}. Đáp số là vài hằng số thời gian, đúng như ước lượng.
:::

Tâm là nơi nóng lên sau cùng, nên nó định ra thời gian lon nằm trong nồi tiệt trùng (@fig:bsl-can). Người làm đồ hộp đo nhiệt độ ấy bằng một cặp nhiệt điện đặt ở tâm một lon thử, và giữ lon trong nồi cho tới khi tâm đã nóng đủ lâu. Lon thật không dài: một lon rộng \qty{7.4}{cm} cao khoảng \qty{11}{cm}, và hai đầu của nó cũng làm nóng nó. @exr:bsl-finite-can thêm hai đầu vào và tìm được thời gian ngắn hơn vài phút.

::: figure fig:bsl-can {fig=f4-10-can width=1 interactive=bsl-can}
Lon của @ex:bsl-can nóng lên trong nồi tiệt trùng ở \qty{121}{°C}. (a) Nhiệt độ dọc một đường kính của lon tại \qty{5}{min}, \qty{20}{min}, \qty{40}{min} và \qty{69}{min} (màu nhấn), tính theo @eq:bsl-cylinder-heat với ba mươi mode. Mép lon luôn ở \qty{121}{°C}; tâm lon chậm hơn. (b) Nhiệt độ ở tâm theo thời gian (màu nhấn), cùng với chỉ riêng mode thứ nhất (nét đứt). Sau \qty{30}{min}, hai đường lệch nhau chưa tới \qty{0.2}{°C}, và tâm đạt \qty{115}{°C} lúc \qty{69}{min} (chấm). Trong hình động, cho thời gian chạy từ \qty{1}{min} tới \qty{100}{min} và đọc nhiệt độ ở tâm và ở nửa đường ra mép.
:::

::: check chk:bsl-chain-cylinder
1. Một sợi xích dài \qty{1.20}{m}. Tìm hai tần số thấp nhất của nó.
2. Lon của @ex:bsl-can được thay bằng một lon rộng gấp đôi, đựng cùng loại thực phẩm nghiền. Tâm của nó mất bao lâu để đạt \qty{115}{°C}?
3. Vì sao mode thứ nhất của @eq:bsl-cylinder-heat bắt đầu với hệ số lớn hơn $1$, trong khi khoảng chênh ban đầu là $\theta_0$ ở mọi nơi?
:::
