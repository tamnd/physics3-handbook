---
title: Ràng buộc
source: content/F4-mathematical-methods-for-physics-ii/13-variations/04-var-constraints.md
source_hash: "3c300241"
translator: agent
reviewed_by: ""
---

Một sợi xích dài \qty{2.0}{m} treo trên hai cái đinh cách nhau \qty{1.5}{m}. Nó nằm yên ở chỗ thế năng nhỏ nhất, nhưng không phải nhỏ nhất trong mọi đường cong nối hai cái đinh. Một đường cong dài hơn có thể võng thấp hơn và có thế năng nhỏ hơn. Sợi xích không thể theo đường ấy, vì chiều dài của nó cố định. Sợi xích làm dừng một phiếm hàm trong khi một phiếm hàm thứ hai giữ giá trị không đổi. Mục này chỉ ra cách xử lí bài toán như vậy, trước hết với hàm thông thường, sau đó với phiếm hàm.

## Nhân tử cho hàm số

Một lon nước ngọt chứa \qty{330}{mL}. Bán kính $r$ và chiều cao $h$ nào tốn ít kim loại nhất? Diện tích kim loại là $A = 2\pi r^2 + 2\pi rh$, còn thể tích $V = \pi r^2 h$ phải giữ ở \qty{330}{cm^3}.

Hãy hình dung mặt phẳng $(r, h)$ (@fig:var-multiplier). Các lon có đúng thể tích ấy nằm trên một đường cong, $V(r, h) = \qty{330}{cm^3}$. Các đường mức của $A$ phủ khắp mặt phẳng. Đi dọc đường thể tích: chỗ nào một đường mức của $A$ cắt qua nó thì một bước dọc đường cong sẽ làm $A$ thay đổi, nên chỗ đó không phải tốt nhất. Tại điểm tốt nhất, đường mức của $A$ chỉ tiếp xúc với đường cong. Hai đường tiếp xúc nhau có pháp tuyến song song, và pháp tuyến chính là gradient. Vậy có một số $\lambda$ sao cho

$$ \nabla A = \lambda\,\nabla V , \qquad V(r, h) = V_0 . $$ {#eq:var-multiplier-function}

Số $\lambda$ là *nhân tử Lagrange*. Ta có ba phương trình cho ba ẩn $r$, $h$ và $\lambda$. Với cái lon, các thành phần của gradient cho $4\pi r + 2\pi h = 2\pi\lambda rh$ và $2\pi r = \lambda\pi r^2$. Phương trình thứ hai cho $\lambda = 2/r$, rồi phương trình thứ nhất cho $h = 2r$. Lon tốt nhất có chiều cao bằng đường kính.

::: figure fig:var-multiplier {fig=f4-13-multiplier width=0.8}
Lon nước tốt nhất. Các đường mức của diện tích kim loại $A$, tính bằng \unit{cm^2}, trong mặt phẳng bán kính $r$ và chiều cao $h$. Đường cong đánh dấu các lon chứa \qty{330}{cm^3}. Một đường mức tiếp xúc với nó tại $r = \qty{3.74}{cm}$, $h = \qty{7.49}{cm}$, nơi diện tích bằng \qty{264}{cm^2}; ở đó hai gradient song song (mũi tên). Hai trục có tỉ lệ khác nhau, nên các mũi tên được vẽ vuông góc với các đường cong trên trang giấy, và chỉ hướng chung của chúng là có ý nghĩa. Chấm tại $r = \qty{3.3}{cm}$ là lon có bề rộng thường gặp.
:::

Với $V = \qty{330}{cm^3}$, điều kiện $2\pi r^3 = V$ cho $r = \qty{3.74}{cm}$, $h = \qty{7.49}{cm}$ và $A = 6\pi r^2 = \qty{264}{cm^2}$. Lon có bán kính thường gặp, \qty{3.3}{cm}, phải cao \qty{9.65}{cm} mới chứa được bằng ấy. Nó cần \qty{268}{cm^2}, chỉ nhiều hơn $1{,}5$ phần trăm. Gần điểm tốt nhất, diện tích chỉ thay đổi ở bậc hai, như gần mọi điểm dừng. Lon thật còn cao hơn nữa, vì hai đáy làm bằng kim loại dày hơn thân lon.

Nhân tử có ý nghĩa riêng. Cho thể tích tăng thêm $\mathrm{d}V$. Diện tích tốt nhất tăng $\mathrm{d}A = \nabla A\cdot\mathrm{d}\mathbf{r} = \lambda\,\nabla V\cdot\mathrm{d}\mathbf{r} = \lambda\,\mathrm{d}V$. Vậy $\lambda$ là tốc độ thay đổi của giá trị tốt nhất theo ràng buộc. Với cái lon, $\lambda = 2/r = \qty{0.53}{cm^{-1}}$: mỗi mililít thêm vào tốn \qty{0.53}{cm^2} kim loại. Chứng minh rằng @eq:var-multiplier-function đúng mỗi khi $\nabla V \neq 0$ thuộc về Math 3.0 (math3:N2).

## Nhân tử cho phiếm hàm

Bây giờ cho phiếm hàm $J[y] = \int F(x, y, y')\,\mathrm{d}x$ dừng trong số các đường làm cho một phiếm hàm thứ hai có giá trị cố định, $K[y] = \int G(x, y, y')\,\mathrm{d}x = K_0$. Một thay đổi $\varepsilon\eta$ duy nhất không đủ, vì nó thường làm $K$ thay đổi. Hãy dùng hai thay đổi cùng lúc:

$$ y_{\varepsilon} = y + \varepsilon_1\eta_1 + \varepsilon_2\eta_2 , $$

với cả hai $\eta$ bằng không ở hai đầu. Khi đó $J$ và $K$ trở thành hàm thông thường của $\varepsilon_1$ và $\varepsilon_2$. Đường $y$ là điểm tốt nhất tại $\varepsilon_1 = \varepsilon_2 = 0$ trên đường cong $K = K_0$. Quy tắc cho hàm số cho một số $\lambda$ với $\partial J/\partial\varepsilon_i = \lambda\,\partial K/\partial\varepsilon_i$, $i = 1, 2$. Theo @eq:var-first-variation, mỗi đạo hàm là một tích phân với $\eta_i$:

$$ \int \Bigl[\Bigl(\frac{\partial F}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial F}{\partial y'}\Bigr) - \lambda\Bigl(\frac{\partial G}{\partial y} - \frac{\mathrm{d}}{\mathrm{d}x}\frac{\partial G}{\partial y'}\Bigr)\Bigr]\,\eta_i\,\mathrm{d}x = 0 . $$

Giữ cố định $\eta_2$, chọn nó là một thay đổi thực sự làm $K$ đổi theo. Khi đó $\eta_2$ quyết định $\lambda$, và phương trình với $i = 1$ đúng với mọi $\eta_1$. Biểu thức trong ngoặc phải bằng không tại mọi $x$, như ở @sec:var-euler-lagrange. Đây là phương trình Euler-Lagrange của $F - \lambda G$:

$$ J - \lambda K \ \text{dừng, với} \ K[y] = K_0 . $$ {#eq:var-multiplier}

Với ràng buộc lên cả một tích phân, $\lambda$ là một số cho cả đường đi, không phải hàm của $x$. Các bước trên chỉ hỏng khi mọi thay đổi đều không làm $K$ thay đổi ở bậc nhất, tức là khi chính $y$ là đường đi dừng của $K$. Sợi xích kéo căng thẳng giữa hai cái đinh là trường hợp như vậy. Đường thẳng là đường ngắn nhất, và không có độ uốn nào làm chiều dài của nó thay đổi ở bậc nhất.

## Sợi xích treo

Cho sợi xích có khối lượng $\mu$ trên một đơn vị dài, treo ở độ cao $z(x)$, với $x$ tính từ giữa. Thế năng của nó là @eq:var-chain-energy, còn chiều dài là $\int\sqrt{1 + z'^2}\,\mathrm{d}x = \ell$. Theo @eq:var-multiplier,

$$ F - \lambda G = (\mu g z - \lambda)\sqrt{1 + z'^2} = \mu g\,Z\sqrt{1 + Z'^2} , \qquad Z = z - \frac{\lambda}{\mu g} . $$

Nhân tử chỉ dời mức mà từ đó ta đo độ cao. Biểu thức dưới dấu tích phân không chứa $x$, nên lối tắt @eq:var-first-integral-x cho $Z\sqrt{1 + Z'^2} - Z Z'^2/\sqrt{1 + Z'^2} = Z/\sqrt{1 + Z'^2} = a$, một hằng số. Khi đó $Z' = \sqrt{Z^2/a^2 - 1}$, và sợi xích là đường cong của câu hỏi thứ tư trong @chk:var-ready,

$$ Z = a\cosh\frac{x}{a} , $$ {#eq:var-catenary}

tức *đường dây xích*. Hằng số $a$ là bán kính cong tại điểm thấp nhất. Chiều dài và hai cái đinh quyết định $a$; sau đó độ cao của hai cái đinh cho $\lambda$. Ý nghĩa của $a$ và $\lambda$ đối với lực căng trong sợi xích được trình bày ở M3, Chương 3.

::: example ex:var-chain (Sợi xích giữa hai cái đinh)
*Bài toán.* Một sợi xích dài \qty{2.0}{m} treo trên hai cái đinh cùng độ cao, cách nhau \qty{1.5}{m}. Tìm hằng số $a$, độ võng và góc của sợi xích tại hai cái đinh. So sánh với một parabol cùng chiều dài.

*Ước lượng.* Nếu sợi xích là hai đoạn thẳng, mỗi đoạn dài \qty{1.0}{m} trên khoảng ngang \qty{0.75}{m}, nó sẽ võng $\sqrt{1{,}0^2 - 0{,}75^2} = \qty{0.66}{m}$. Một đường cong cùng chiều dài võng ít hơn.

*Lời giải.* Chiều dài của @eq:var-catenary từ $x = -0{,}75$ đến $0{,}75$, tính bằng mét, là $2a\sinh(0{,}75/a) = 2{,}0$. Đặt $u = 0{,}75/a$: phương trình thành $\sinh u = \tfrac43 u$, không có nghiệm dạng đóng. Vế trái nhỏ hơn tại $u = 1$ ($1{,}175 < 1{,}333$) và lớn hơn tại $u = 2$ ($3{,}63 > 2{,}67$). Chia đôi khoảng nhiều lần cho $u = 1{,}3512$, nên $a = \qty{0.555}{m}$. Độ võng là

$$ a\cosh u - a = 0.555\times(2.063 - 1)\ \unit{m} = \qty{0.589}{m} . $$

Độ dốc tại mỗi cái đinh là $\sinh u = 1{,}802$, ứng với góc $61{,}0^\circ$ so với phương ngang. Parabol $z = kx^2$ cùng chiều dài cần $k = \qty{1.066}{m^{-1}}$, cũng tìm bằng cách chia đôi khoảng. Nó võng \qty{0.600}{m} và rời hai cái đinh dưới góc $58{,}0^\circ$.

*Kiểm tra.* Độ võng \qty{0.589}{m} nhỏ hơn \qty{0.66}{m} của hai đoạn thẳng. Thay số trở lại: $2\times 0{,}555\times\sinh 1{,}3512 = 2{,}000$. Parabol sai \qty{1.1}{cm} ở giữa và $3^\circ$ tại hai cái đinh, đủ để nhận ra trên một bức ảnh.
:::

@fig:var-chain vẽ cả hai đường. Parabol thoải hơn gần hai cái đinh và võng thấp hơn ở giữa. Galileo cho rằng sợi xích treo gần như một parabol [@galileo1638], và với sợi xích võng ít thì hai đường trùng nhau: khi $x/a$ nhỏ, $a\cosh(x/a) \approx a + x^2/(2a)$.

::: figure fig:var-chain {fig=f4-13-chain width=0.8 interactive=var-chain}
Sợi xích của @ex:var-chain vẽ đúng tỉ lệ. Đường dây xích $a\cosh(x/a)$ với $a = \qty{0.555}{m}$ treo giữa hai cái đinh cách nhau \qty{1.5}{m} và võng \qty{0.589}{m}. Parabol cùng chiều dài (nét đứt) võng \qty{0.600}{m}. Trong hình động, hãy đặt chiều dài sợi xích, khoảng cách giữa hai cái đinh và độ cao của một cái đinh.
:::

## Bài toán đẳng chu

Thắt một vòng chỉ dài \qty{20}{cm}, đặt nó lên màng xà phòng căng trong khung dây, rồi chọc vỡ phần màng bên trong vòng bằng một cây kim khô. Màng bên ngoài kéo sợi chỉ ra mọi phía, và vòng chỉ bật thành hình tròn. Màng co lại tới diện tích nhỏ nhất có thể, nên lỗ bên trong vòng chiếm diện tích lớn nhất mà một vòng chỉ dài như thế bao được. Đường cong kín nào với chiều dài cho trước bao được diện tích lớn nhất? Đó là *bài toán đẳng chu*, theo tiếng Hy Lạp nghĩa là chu vi bằng nhau.

Coi một đoạn của vòng chỉ là đồ thị $y(x)$, với lỗ nằm bên dưới. Diện tích dưới đoạn ấy là $\int y\,\mathrm{d}x$, còn chiều dài là $\int\sqrt{1 + y'^2}\,\mathrm{d}x$. Theo @eq:var-multiplier, ta làm cho $\int(y - \lambda\sqrt{1 + y'^2})\,\mathrm{d}x$ dừng. Ở đây $\partial F/\partial y = 1$ và $\partial F/\partial y' = -\lambda y'/\sqrt{1 + y'^2}$, nên phương trình Euler-Lagrange là

$$ 1 + \lambda\,\frac{\mathrm{d}}{\mathrm{d}x}\frac{y'}{\sqrt{1 + y'^2}} = 1 + \lambda\,\frac{y''}{(1 + y'^2)^{3/2}} = 0 . $$

Phân số $y''/(1 + y'^2)^{3/2}$ là độ cong của đồ thị. Phương trình nói rằng độ cong bằng $-1/\lambda$ tại mọi điểm: mỗi đoạn của vòng chỉ cong như đường tròn bán kính $\lambda$. Đường cong kín có độ cong như nhau ở mọi nơi là đường tròn. Vòng chỉ \qty{20}{cm} có bán kính $r = \qty{20}{cm}/2\pi = \qty{3.18}{cm}$ và bao diện tích $\pi r^2 = \qty{31.8}{cm^2}$. Cũng sợi chỉ ấy xếp thành hình vuông chỉ bao được \qty{25}{cm^2}.

Nhân tử một lần nữa là tốc độ thay đổi của giá trị tốt nhất theo ràng buộc. Với đường tròn $A = \ell^2/4\pi$, nên $\mathrm{d}A/\mathrm{d}\ell = \ell/2\pi = r = \lambda$, chính là bán kính. Màng xà phòng biến tốc độ này thành một lực. Màng có hai mặt, mỗi mặt có sức căng mặt ngoài $\gamma$, nên năng lượng của màng bằng $2\gamma$ nhân diện tích. Kéo dài sợi chỉ thêm $\mathrm{d}\ell$ sẽ bớt đi $\lambda\,\mathrm{d}\ell$ diện tích màng và giải phóng năng lượng $2\gamma\lambda\,\mathrm{d}\ell$. Đó là công của lực căng trong sợi chỉ, nên lực căng bằng $2\gamma\lambda = 2\gamma r$. Với $\gamma = \qty{0.025}{N/m}$ của nước xà phòng, vòng chỉ căng với lực $2\times\qty{0.025}{N/m}\times\qty{0.0318}{m} = \qty{1.6}{mN}$ (@fig:var-loop).

::: figure fig:var-loop {fig=f4-13-loop width=1}
Vòng chỉ trên màng xà phòng. (a) Trước khi phần màng bên trong bị chọc vỡ, vòng chỉ nằm chùng. (b) Sau đó, màng bên ngoài kéo nó thành đường tròn bán kính \qty{3.18}{cm}, diện tích lớn nhất với chiều dài \qty{20}{cm}. Các mũi tên chỉ lực kéo của màng, $2\gamma$ trên mỗi đơn vị dài. (c) Diện tích mà vòng chỉ \qty{20}{cm} bao được khi xếp thành hình vuông, lục giác đều và đường tròn.
:::

::: check chk:var-constraints
1. Dùng nhân tử, tìm điểm trên đường thẳng $x + 2y = 5$ gần gốc tọa độ nhất. Chứng tỏ rằng $\lambda$ là tốc độ thay đổi của giá trị nhỏ nhất của $x^2 + y^2$ theo số $5$.
2. Chứng tỏ rằng $Z = a\cosh(x/a)$ thỏa mãn $Z/\sqrt{1 + Z'^2} = a$.
3. Vì sao nhân tử của sợi xích là một số chứ không phải hàm của $x$?
:::
