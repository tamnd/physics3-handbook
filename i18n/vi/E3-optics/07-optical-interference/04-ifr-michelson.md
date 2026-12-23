---
title: Giao thoa kế Michelson
source: content/E3-optics/07-optical-interference/04-ifr-michelson.md
source_hash: "5fc2274f"
translator: agent
reviewed_by: ""
---

Màng mỏng tách sóng thành hai chùm, nhưng cả hai chùm đều ở bên trong màng, và không ai dịch được một mặt của màng. Muốn đo độ dài bằng ánh sáng, ta cần hai chùm ở cách xa nhau, để có thể làm dài thêm một chùm tùy ý. Albert Michelson dựng dụng cụ như vậy năm 1881 [@michelson1887]. Một gương bán mạ đưa hai chùm theo hai nhánh vuông góc, và hai gương gửi chúng trở lại. Mục này tìm các vân mà hai chùm tạo ra, và cho thấy việc đếm vân đo một độ dài như thế nào.

## Hai nhánh

Ánh sáng từ nguồn S gặp bản chia chùm BS dưới góc $45^\circ$ (@fig:ifr-michelson (a)). BS là bản thủy tinh có lớp kim loại mỏng trên một mặt. Lớp này phản xạ khoảng một nửa biên độ và cho phần còn lại đi qua, nên BS tách sóng bằng cách chia biên độ, như màng mỏng. Một chùm đi tới gương M1 rồi trở lại, chùm kia đi tới gương M2 rồi trở lại. Ở BS mỗi chùm trở về lại tách ra, và một nửa của mỗi chùm đi tiếp tới màn, nơi hai chùm gặp nhau. Dụng cụ này là **giao thoa kế Michelson**.

::: figure fig:ifr-michelson {fig=e3-07-michelson width=1}
Giao thoa kế Michelson nhìn từ trên xuống, không theo tỉ lệ. (a) Bản chia chùm BS gửi một nửa ánh sáng từ S tới gương M1 và một nửa tới gương M2. Bản bù C là bản cùng loại thủy tinh với BS. Màn nhận hai chùm trở về. (b) Nhìn từ màn, M2 nằm ở ảnh M2′ của nó qua BS. Hai chùm phản xạ như thể từ M1 và M2′, hai gương tạo thành màng không khí có độ dày $d$.
:::

Chùm tới M1 đi qua thủy tinh của BS ba lần, còn chùm tới M2 chỉ đi qua một lần. Vì vậy bản thứ hai C cùng loại thủy tinh và cùng độ dày, gọi là bản bù, được đặt trong nhánh của M2 và không có lớp kim loại. Nhờ nó, cả hai chùm đi qua cùng một lượng thủy tinh, và chỉ độ dài của hai nhánh là khác nhau. Với ánh sáng đơn sắc thì không cần bản này, vì đường đi thêm cố định dịch mọi vân như nhau. Với ánh sáng trắng thì bản bù quan trọng, như cuối mục này cho thấy.

Bản chia chùm là gương, nên màn thấy M2 ở ảnh M2′ của nó (@fig:ifr-michelson (b)). Khi đó hai chùm hoạt động như thể chúng phản xạ từ M1 và từ M2′, gương này nằm sau gương kia. Gọi $d$ là khoảng cách giữa M1 và M2′. Hai gương đóng vai hai mặt của màng không khí có độ dày $d$. Màng này không có thủy tinh, và vít chỉnh độ dày của nó. Tia hợp với trục của hai nhánh góc $\theta$ có đường đi thêm của màng chiết suất 1 (@eq:ifr-film-path):
$$ \Delta L_\mathrm{opt} = 2d\cos\theta . $$ {#eq:ifr-michelson-path}

Hai chùm gặp BS theo cách khác nhau, và các lần phản xạ ở BS có thể thêm một pha cố định. Pha này dịch cả hình vân nhưng không đổi khoảng vân, nên ở đây ta bỏ qua nó.

## Vân tròn

Ánh sáng từ nguồn rộng, hoặc từ laser được thấu kính tiêu cự ngắn làm loe ra, tới màn dưới nhiều góc. Mỗi góc $\theta$ có hiệu đường đi $2d\cos\theta$, nên mọi tia cùng góc với trục tạo ra cùng một vân. Các chỗ sáng là những vòng tròn quanh trục, tại đó
$$ 2d\cos\theta = m\lambda , \qquad m = 0, 1, 2, \ldots $$ {#eq:ifr-rings}
Đây là vân cùng độ nghiêng, với bậc $m$ cao nhất ở tâm, nơi $\cos\theta = 1$ (@fig:ifr-rings).

::: figure fig:ifr-rings {fig=e3-07-rings width=1}
Vân tròn của ánh sáng \qty{632.8}{nm}, tính theo @eq:ifr-michelson-path và @eq:ifr-two-beam cho hai chùm bằng nhau. (a) Các vân tròn trên màn với $d = \qty{0.10}{mm}$ và (b) với $d = \qty{0.05}{mm}$, trên cùng một trường nhìn. Khi khoảng cách nhỏ hơn, vân tròn ít hơn và rộng hơn. (c) Độ rọi năng lượng từ tâm ra ngoài trong (a) và (b), theo góc $\theta$.
:::

Các vân tròn lớn cỡ nào? Cho tâm sáng, với bậc $m_0 = 2d/\lambda$. Vân sáng thứ $p$ tính từ tâm có bậc $m_0 - p$. Với góc nhỏ $\cos\theta \approx 1 - \theta^2/2$, và @eq:ifr-rings cho $d\theta^2 = p\lambda$, nên vân tròn nằm ở góc
$$ \theta_p = \sqrt{\frac{p\lambda}{d}} , \qquad p = 1, 2, 3, \ldots $$ {#eq:ifr-ring-angle}
Lấy $d$ gần \qty{0.10}{mm}, với tâm sáng, trong ánh sáng đỏ \qty{632.8}{nm}. Khi đó vân tròn thứ nhất ở góc $\theta_1 = 0{,}080$ rad, tức $4{,}6^\circ$. Càng ra xa, các vân tròn càng sít nhau, giống vân tròn Newton. Khi $d$ giảm, chúng rộng ra và ít đi. Ở $d = 0$ cả trường nhìn có cùng một độ sáng, vì khi đó mọi tia có cùng đường đi trong hai nhánh.

## Đếm vân

Cho M2′ nằm sau M1, khi nhìn từ màn như trong @fig:ifr-michelson (b). Giờ dịch M2 ra xa BS một khoảng nhỏ $x$. Màng giữa M1 và M2′ dày thêm $x$, và đường đi của chùm đó dài thêm $2x$, một lần đi và một lần về. Ở tâm các vân tròn, mỗi bước một bước sóng trong đường đi đưa bậc kế tiếp vào giữa. Vì vậy tâm chuyển từ sáng sang tối rồi lại sáng một lần với mỗi độ dịch $\lambda/2$. Mỗi lần màng dày thêm, một vân tròn mọc ra từ tâm, và mỗi lần màng mỏng đi, một vân tròn chìm vào tâm. Nếu có $N$ vân đi qua tâm, gương đã dịch
$$ x = N\,\frac{\lambda}{2} . $$ {#eq:ifr-count}
Như vậy việc đếm vân đo độ dài theo nửa bước sóng (@fig:ifr-count). Cách này cũng dùng được theo chiều ngược lại: độ dịch đã biết của gương và số vân đếm được cho ta bước sóng.

::: figure fig:ifr-count {fig=e3-07-count width=1 interactive=ifr-michelson}
Việc đếm vân, với ánh sáng \qty{632.8}{nm}. (a) Các vân tròn khi M2 đã dịch 0, $\lambda/8$, $\lambda/4$ và $3\lambda/8$. Tâm sáng mở rộng thành vân tròn mới, và tâm chuyển sang tối. (b) Độ rọi năng lượng ở tâm theo độ dịch $x$ của M2 từ 0 tới \qty{2}{\micro m}. Mỗi đỉnh cách đỉnh kế tiếp \qty{316.4}{nm}. Trong hình động, hãy kéo gương và xem các vân tròn chạy. Bộ đếm cho độ dịch theo nửa bước sóng.
:::

::: example ex:ifr-michelson-count (Độ dịch 10 µm)
Giao thoa kế Michelson được chiếu bằng laser heli-neon \qty{632.8}{nm}. Bao nhiêu vân đi qua tâm khi M2 dịch \qty{10.0}{\micro m}? Và việc đếm xác định độ dịch tốt đến đâu?

*Ước lượng.* Nửa bước sóng vào khoảng \qty{0.3}{\micro m}, và \qty{10}{\micro m} chứa khoảng 30 bước như vậy.

*Lời giải.* @eq:ifr-count cho
$$ N = \frac{2x}{\lambda} = \frac{2 \times \qty{10.0e-6}{m}}{\qty{632.8e-9}{m}} = 31{,}6 . $$
Vậy 31 vân trọn vẹn đi qua tâm, và tâm dừng ở 0,6 quãng tới vân kế tiếp. Nếu chỉ đếm vân trọn vẹn, mỗi lần đếm xác định độ dịch trong phạm vi nửa vân, tức \qty{0.16}{\micro m}.

*Kiểm tra.* Độ dịch bằng một phần năm mươi bề dày sợi tóc, và số vân đủ nhỏ để đếm bằng mắt. Độ dịch \qty{1}{mm} cho 3161 vân, nên các độ dịch dài cần cảm biến ánh sáng và bộ đếm.
:::

Việc đếm cho số nguyên lần nửa bước sóng, nhưng dụng cụ làm được tốt hơn nhiều. Cảm biến ánh sáng ở tâm đọc độ rọi năng lượng giữa sáng và tối, và theo @eq:ifr-two-beam số đọc này cho pha $\delta$ trong phạm vi một vân. Đọc pha tới một phần trăm vân thì xác định độ dịch tới \qty{3}{nm}, cỡ vài chục nguyên tử. Máy công cụ và các bàn dịch chuyển dùng để chế tạo chip máy tính đo độ dịch của chúng theo cách này.

Giao thoa kế Michelson lớn nhất là các máy dò sóng hấp dẫn. Mỗi nhánh của LIGO dài \qty{4}{km}, và ánh sáng chạy lên xuống mỗi nhánh nhiều lần, như Chương 9 giải thích. Năm 2015, sóng từ hai lỗ đen sáp nhập đã kéo dãn một nhánh và nén nhánh kia [@abbott2016]. Hiệu độ dài của hai nhánh thay đổi khoảng một phần $10^{21}$ độ dài của chúng. Đó là \qty{4e-18}{m}, nhỏ hơn một phần trăm bề rộng của proton. Máy dò hoạt động theo nguyên tắc của @fig:ifr-michelson, với các gương treo trên những sợi mảnh.

## Vân ánh sáng trắng

Làm sao tìm được vị trí hai nhánh bằng nhau? Ánh sáng đơn sắc cho cùng các vân tròn với mọi $d$ trong phạm vi độ dài kết hợp của nó, nên không phân biệt được. Ánh sáng trắng thì làm được. Độ dài kết hợp của nó chỉ khoảng một micrÃ´mÃ©t (@sec:ifr-two-beams), nên nó chỉ tạo vân ở chỗ $d$ cách không trong phạm vi khoảng một micrÃ´mÃ©t. Ở đó các vân có màu, với một vân tối hoặc sáng ở giữa, nơi đường đi bằng nhau với mọi màu.

Ở đây bản bù trở nên quan trọng. Thủy tinh có chiết suất khác nhau với mỗi màu, nên một đường đi qua thủy tinh là quang lộ khác nhau với mỗi màu. Không có C, hai nhánh chỉ bằng nhau với từng màu một, và vân ánh sáng trắng bị nhòe. Có C, cả hai chùm đi qua cùng một lượng thủy tinh, và một vị trí của M2 làm đường đi bằng nhau với mọi màu.

Michelson và Morley chỉnh dụng cụ của họ theo cách này năm 1887 [@michelson1887]. Trước hết họ tìm vân trong ánh sáng vàng của natri. Sau đó họ dịch một gương bằng vít tinh chỉnh cho tới khi các vân màu của ánh sáng trắng xuất hiện. Về sau Michelson dùng cùng phương pháp để đo mét chuẩn theo bước sóng. Trong các năm 1892 và 1893, ông tìm được mét chuẩn chứa $1\,553\,163{,}5$ bước sóng của ánh sáng đỏ của cadmi, trong không khí ở \qty{15}{°C} [@michelson1903].

::: check chk:ifr-michelson
1. Trong giao thoa kế Michelson chiếu bằng ánh sáng \qty{589}{nm}, 200 vân đi qua tâm khi M2 dịch chuyển. M2 đã dịch bao xa?
2. Tìm góc của vân tròn thứ nhất tính từ tâm sáng với $d = \qty{0.20}{mm}$ và $\lambda = \qty{632.8}{nm}$.
3. Khi bạn vặn vít, các vân tròn chìm vào tâm. Màng giữa M1 và M2′ đang dày thêm hay mỏng đi?
4. Giao thoa kế Michelson cho vân tốt với laser. Vì sao nó cần bản bù thì mới cho được vân ánh sáng trắng?
:::
