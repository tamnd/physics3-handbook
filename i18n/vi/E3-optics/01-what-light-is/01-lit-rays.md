---
title: Ánh sáng như các tia
source: content/E3-optics/01-what-light-is/01-lit-rays.md
source_hash: "cfb73a3f"
translator: agent
reviewed_by: ""
---

Ánh sáng từ một ngọn đèn nhỏ tạo ra những cái bóng sắc nét. Chùm sáng của một đèn pin trong bụi và chùm nắng xuyên qua một khe hở giữa các đám mây đều thẳng. Một người thợ mộc kiểm tra một tấm ván có thẳng không bằng cách nhìn dọc theo mép của nó. Những sự thật này cho ta hình ảnh lâu đời nhất về ánh sáng, cũng là hình ảnh đơn giản nhất: ánh sáng đi từ một nguồn theo các đường thẳng.

## Tia sáng và bóng

Trong **mô hình tia sáng** của ánh sáng, mỗi điểm của một nguồn phát ánh sáng dọc theo các đường thẳng theo mọi hướng, và mỗi đường là một [tia sáng]{.idx}. Một tia sáng đi tiếp cho đến khi gặp vật chất. Ở đó nó có thể dừng lại, quay ngược lại hoặc bị bẻ cong, và Chương 2 cho các quy tắc của việc này. Một tia sáng không chịu ảnh hưởng của các tia khác: hai chùm sáng cắt nhau đi xuyên qua nhau và đi ra như khi chúng đi vào. Mô hình này không có bước sóng và không có tốc độ. Nó chỉ cho bạn biết ánh sáng đi đến đâu.

Bóng là phép thử đầu tiên. Một quả cầu đặt giữa một nguồn điểm và một màn chắn chặn các tia sáng gặp nó. Các tia sáng sượt qua quả cầu là tiếp tuyến với nó, và chúng đánh dấu mép của một cái bóng có ranh giới sắc nét (@fig:lit-shadows a). Bóng là một hình nón có đỉnh ở nguồn, nên kích thước của nó trên màn tăng theo khoảng cách tới màn, theo tỉ số của các khoảng cách.

::: figure fig:lit-shadows {fig=e3-01-shadows width=1}
Bóng của một quả cầu trên một màn chắn. (a) Một nguồn điểm: các tia sáng sượt qua quả cầu giới hạn một cái bóng có mép sắc nét. (b) Một nguồn rộng: trong vùng [bóng tối]{.idx} không thấy điểm nào của nguồn, và trong vùng [bóng nửa tối]{.idx} thấy được một phần của nguồn. Các tia sáng từ mép trên và mép dưới của nguồn xác định hai ranh giới. Bóng tối nhỏ hơn và bóng nửa tối lớn hơn bóng của một nguồn điểm.
:::

Một nguồn thật có kích thước. Mỗi điểm của nó tạo ra một cái bóng sắc nét riêng, và các bóng này hơi lệch nhau. Ở chỗ tất cả chúng chồng lên nhau, không có ánh sáng nào tới: đó là bóng tối. Bao quanh nó là bóng nửa tối, nơi một số điểm của nguồn bị che và các điểm khác thì không, và ánh sáng tăng dần từ không đến đầy đủ (@fig:lit-shadows b). Độ rộng của bóng nửa tối bằng góc của nguồn, nhìn từ mép của vật, nhân với khoảng cách từ mép đó tới màn.

Mặt Trời là một nguồn rộng. Đường kính của nó là \qty{1.392e9}{m} và khoảng cách của nó là \qty{1.496e11}{m}, nên từ Trái Đất đĩa của nó chiếm góc
$$ \alpha_\odot = \frac{1.392 \times 10^9\ \mathrm{m}}{1.496 \times 10^{11}\ \mathrm{m}} = 9.30 \times 10^{-3}\ \mathrm{rad} , $$ {#eq:lit-sun-angle}
tức là lớn hơn nửa độ một chút. Bóng của một cây cột cao \qty{4}{m} có phần đỉnh bị nhòe, với một bóng nửa tối rộng $4 \times 9{,}30 = \qty{37}{mm}$. Bóng của một cây bút chì cầm cao một mét trên mặt bàn hoàn toàn không có bóng tối. Trong @exr:lit-penumbra bạn đảo ngược lập luận và đo góc của Mặt Trời từ một cái bóng.

## Máy ảnh lỗ kim

Hãy khoét một lỗ nhỏ trên một thành của một chiếc hộp tối, và đặt một màn chắn ở thành đối diện. Mỗi điểm của một vật ở bên ngoài gửi một chùm hẹp các tia sáng qua lỗ, và chùm đó tạo ra một vệt nhỏ trên màn. Các vệt của tất cả các điểm hợp lại tạo thành ảnh của vật, lộn ngược và đảo trái phải (@fig:lit-pinhole). Đây là **máy ảnh lỗ kim**, buồng tối (camera obscura) của các họa sĩ, và nó không có thấu kính.

::: figure fig:lit-pinhole {fig=e3-01-pinhole width=0.85}
Máy ảnh lỗ kim. Tia sáng từ đỉnh của một vật có chiều cao $h$ ở khoảng cách $d$ đi qua lỗ và gặp màn ở khoảng cách $d'$ phía sau lỗ, bên dưới trục. Hai tam giác có đỉnh tại lỗ là đồng dạng, nên ảnh có chiều cao $h' = h\,d'/d$ và bị lộn ngược.
:::

Tia sáng từ đỉnh của vật và tia sáng từ chân của nó cắt nhau tại lỗ. Hai tam giác mà chúng tạo ra với vật và với ảnh là đồng dạng, nên
$$ \frac{h'}{h} = \frac{d'}{d} . $$ {#eq:lit-pinhole}
Một cái cây cao \qty{10}{m} ở cách \qty{50}{m}, trong một chiếc hộp sâu \qty{0.20}{m}, cho một ảnh cao \qty{40}{mm}. Ảnh sắc nét ở mọi khoảng cách tới lỗ, vì một lỗ kim không có tiêu điểm. Một chiếc hộp dài hơn cho ảnh lớn hơn, nhưng cùng một lượng ánh sáng trải trên một diện tích lớn hơn, nên ảnh tối hơn.

::: example ex:lit-pinhole-sun (Ảnh của Mặt Trời trong một máy ảnh lỗ kim)
Một chiếc hộp sâu \qty{1.0}{m} và có một lỗ tròn \qty{1.0}{mm}. Ảnh của Mặt Trời trên thành sau lớn đến đâu? Sau đó hãy trả lời câu hỏi của @fig:lit-predict: một lỗ vuông \qty{2}{mm} ở độ cao \qty{2.0}{m} so với sàn.

*Ước lượng.* Mặt Trời chiếm khoảng nửa độ, tức $1/100$ radian. Ở \qty{1}{m} góc đó ứng với khoảng \qty{1}{cm}, và một lỗ \qty{1}{mm} thêm vào một chút.

*Lời giải.* Theo @eq:lit-pinhole, với $h/d = \alpha_\odot$, ảnh có đường kính $d'\alpha_\odot = 1{,}0 \times 9{,}30 \times 10^{-3} = \qty{9.3}{mm}$. Mỗi điểm của đĩa Mặt Trời tạo ra một vệt có kích thước bằng lỗ, nên vệt sáng có đường kính bằng đường kính của ảnh cộng với khoảng độ rộng của lỗ: $9{,}3 + 1{,}0 \approx \qty{10.3}{mm}$. Với tấm bìa của @fig:lit-predict, ảnh của Mặt Trời ở \qty{2.0}{m} rộng $2{,}0 \times 9{,}30 = \qty{18.6}{mm}$, và lỗ thêm \qty{2}{mm}: vệt sáng rộng khoảng \qty{20.6}{mm}. Nó có hình tròn, vì ảnh tròn của Mặt Trời rộng gấp chín lần lỗ vuông, và chỉ một viền hẹp ở mép của nó cho thấy hình vuông. Nếu Mặt Trời không ở ngay trên đỉnh đầu, vệt sáng trên sàn là một hình elip, dài hơn theo hướng của Mặt Trời.

*Kiểm tra.* Đơn vị: mét nhân radian cho mét. Hình dạng: một vệt lớn hơn lỗ rất nhiều có hình dạng của nguồn, không phải của lỗ.
:::

Điều tương tự xảy ra dưới một tán cây. Các khe hở giữa các lá là những lỗ nhỏ, và các vệt sáng tròn trên mặt đất là ảnh của Mặt Trời, không phải ảnh của các khe hở. Trong một lần nhật thực một phần, các vệt sáng có hình lưỡi liềm.

## Giới hạn của mô hình tia sáng

Một lỗ nhỏ hơn cho một ảnh sắc nét hơn, vì mỗi điểm của vật tạo ra một vệt nhỏ hơn. Vậy một lỗ \qty{0.1}{mm} lẽ ra phải tốt hơn một lỗ \qty{1}{mm}. Nhưng không phải vậy. Dưới khoảng một milimét, ảnh càng nhòe hơn khi lỗ càng nhỏ đi, và mô hình tia sáng không giải thích được điều này.

Nguyên nhân là bản chất sóng của ánh sáng, chủ đề của @sec:lit-waves. Ánh sáng đi qua một lỗ có độ rộng $a$ loe ra một góc khoảng $\lambda/a$, trong đó $\lambda$ là bước sóng của nó. Với một lỗ tròn, vệt sáng của một điểm ở khoảng cách $d'$ có một đĩa trung tâm đường kính $2{,}44\lambda d'/a$, một kết quả của Chương 10. Độ nhòe của ảnh xấp xỉ bằng tổng của vệt hình học và vệt nhiễu xạ:
$$ b(a) = a + \frac{2.44\,\lambda d'}{a} . $$ {#eq:lit-pinhole-blur}
Số hạng thứ nhất tăng theo lỗ và số hạng thứ hai giảm theo lỗ, nên có một lỗ tốt nhất (@fig:lit-pinhole-blur). Tổng nhỏ nhất khi hai số hạng bằng nhau, tại $a^* = \sqrt{2{,}44\,\lambda d'}$, và ở đó $b = 2a^*$. Với $d' = \qty{1.0}{m}$ và ánh sáng lục \qty{550}{nm}, $a^* = \qty{1.16}{mm}$ và độ nhòe là \qty{2.32}{mm}. Bạn chứng minh quy tắc này trong @exr:lit-best-pinhole.

::: figure fig:lit-pinhole-blur {fig=e3-01-pinhole-blur width=0.75 interactive=lit-pinhole}
Độ nhòe $b$ của một máy ảnh lỗ kim với $d' = \qty{1.0}{m}$ và $\lambda = \qty{550}{nm}$ theo độ rộng $a$ của lỗ. Vệt hình học tăng theo $a$ (đường thẳng nét đứt), và vệt nhiễu xạ giảm theo $1/a$ (đường cong nét đứt). Tổng của chúng, @eq:lit-pinhole-blur, nhỏ nhất, \qty{2.32}{mm}, khi $a = \qty{1.16}{mm}$. Trong hình động, hãy thay đổi lỗ và khoảng cách, và xem ảnh của Mặt Trời nét dần rồi nhòe đi.
:::

Vậy mô hình tia sáng đúng khi các lỗ và các vật lớn so với bước sóng của ánh sáng, và không còn đúng khi chúng không lớn như vậy. Bước sóng ánh sáng nhỏ hơn một micrômét, nên mô hình đúng cho cửa sổ, thấu kính và phần lớn máy ảnh. Nó không còn đúng cho khe hẹp, lỗ nhỏ, sợi tóc và các rãnh của một đĩa quang. Lỗ tốt nhất của một máy ảnh lỗ kim là nơi hai hình ảnh về ánh sáng gặp nhau.

::: check chk:lit-rays
1. Một ngọn đèn cách tường \qty{2.0}{m} chiếu bóng của một bàn tay đặt cách đèn \qty{0.50}{m}. Ngọn đèn nhỏ. Bóng lớn hơn bàn tay bao nhiêu lần?
2. Vì sao một ngọn đèn nhỏ cho bóng sắc nét hơn một bóng đèn mờ lớn ở cùng khoảng cách?
3. Một máy ảnh lỗ kim sâu \qty{0.30}{m} chụp một người cao \qty{1.8}{m} ở cách \qty{6.0}{m}. Ảnh cao bao nhiêu, và nó quay chiều nào?
4. Mặt Trăng chiếm một góc gần bằng góc của Mặt Trời. Ảnh của nó trong một máy ảnh lỗ kim sâu \qty{2.0}{m} rộng bao nhiêu?
5. Vì sao các vệt sáng tròn dưới một tán cây không có hình dạng của các khe hở giữa các lá?
:::
