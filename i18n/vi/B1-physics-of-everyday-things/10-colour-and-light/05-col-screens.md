---
title: Màn hình và sơn
source: content/B1-physics-of-everyday-things/10-colour-and-light/05-col-screens.md
source_hash: "20b887a0"
translator: agent
reviewed_by: ""
---

Nhỏ một giọt nước nhỏ lên màn hình của một chiếc điện thoại đang hiện một trang trắng. Giọt nước làm việc như một chiếc kính lúp. Dưới nó, màu trắng vỡ ra thành những chấm nhỏ xíu màu đỏ, lục và lam, xếp thành hàng. Không có chấm trắng nào, cũng không có chấm vàng nào. Thế mà trang ấy trông trắng ngay trước đó, và một bông hoa vàng trên cùng màn hình trông vàng.

## Ba ánh sáng tạo ra mọi màu

Mỗi chấm của màn hình là một ngọn đèn nhỏ phát ánh sáng một màu. Một bộ gồm một chấm đỏ, một chấm lục và một chấm lam tạo thành một điểm ảnh, như @fig:col-pixel cho thấy. Các chấm quá nhỏ để mắt phân biệt được, nên ánh sáng của chúng rơi vào cùng vài tế bào nón. Các tế bào nón cộng ba ánh sáng lại. Đây là **trộn màu cộng**: màu ta thấy đến từ tổng các ánh sáng.

::: figure fig:col-pixel {fig=b1-10-pixel width=0.9}
Một mảng nhỏ của màn hình điện thoại, phóng to nhiều lần. Mỗi điểm ảnh chứa một chấm đỏ, một chấm lục và một chấm lam, mỗi chấm sáng riêng. Chấm sáng được vẽ tô kín, còn chấm tắt được vẽ bằng đường viền. Hình (a) cho thấy màu trắng, với cả ba chấm đều sáng. Hình (b) cho thấy màu vàng, chỉ có chấm đỏ và chấm lục sáng. Các điểm ảnh cách nhau $\qty{55}{µm}$, như trên một màn hình có 460 điểm ảnh mỗi inch. Hình dạng các chấm khác nhau giữa các hãng màn hình.
:::

Vì sao ba ánh sáng là đủ? Mắt chỉ báo về ba con số, đáp ứng của tế bào nón L, M và S (@sec:col-light-and-colour). Một màn hình đặt được ba ánh sáng thì đặt được ba con số đó, trong một giới hạn nào đó. Để hiện màu vàng, nó thắp chấm đỏ và chấm lục. Chúng kích thích tế bào nón L và M như một vạch vàng đơn, và đó là cặp đồng màu của @ex:col-metamer. Cả ba chấm ở công suất tối đa trông trắng, và khi không chấm nào sáng thì trông đen. Không có ánh sáng $\qty{580}{nm}$ nào rời màn hình, thế mà bạn thấy màu vàng.

::: example ex:col-pixel (Gần bao nhiêu thì thấy các điểm ảnh)
Một màn hình điện thoại có 460 điểm ảnh mỗi inch, tức $\qty{25.4}{mm}$. Một mắt tinh phân biệt được hai điểm khi chúng cách nhau ít nhất một phút góc, tức $1/60$ độ. Từ khoảng cách gần bao nhiêu thì mắt ấy thấy được từng điểm ảnh riêng?

*Ước lượng.* Một điểm ảnh rộng khoảng $\qty{0.05}{mm}$. Một phút góc vào khoảng $3 \times 10^{-4}$ radian, nên khoảng cách vào khoảng $0{,}05/(3 \times 10^{-4})$, gần $\qty{170}{mm}$.

*Lời giải.* Các điểm ảnh cách nhau $\qty{25.4}{mm}/460 = \qty{0.0552}{mm}$. Một phút góc bằng $(1/60) \times \pi/180 = 2{,}909 \times 10^{-4}$ radian. Với một góc nhỏ, khoảng cách bằng kích thước chia cho góc:
$$ L = \frac{\qty{0.0552}{mm}}{2.909 \times 10^{-4}} = \qty{190}{mm} . $$

*Kiểm tra.* Ta cầm điện thoại cách mắt khoảng $\qty{300}{mm}$, xa hơn $\qty{190}{mm}$. Vậy các điểm ảnh hòa vào nhau và trang trông mịn, đúng như ta thấy. Giọt nước ở phần mở đầu, về hiệu quả, đưa mắt lại đủ gần để thấy chúng.
:::

## Những màu một màn hình hiện được

Không phải màu nào cũng tạo được từ ba ánh sáng cố định. Để thấy vì sao, CIE vẽ mọi màu trên một biểu đồ, từ ba đường cong tế bào nón của @fig:col-cones [@stockman2023]. Nó trộn các đường cong thành ba đường mới, $\bar x$, $\bar y$ và $\bar z$. Mỗi ánh sáng nhận hai con số, $x$ và $y$, là phần của nó trong hai đường đầu. Độ sáng bị loại ra, nên mỗi màu là một điểm. Các vạch thuần của phổ nằm trên một mép cong hình móng ngựa, như @fig:col-gamut cho thấy. Mọi ánh sáng thật nằm bên trong mép đó, và màu trắng nằm gần giữa.

::: figure fig:col-gamut {fig=b1-10-gamut width=0.8 interactive=col-mixing}
Biểu đồ màu, tính từ các đường cong tế bào nón của bộ dữ liệu `cone-fundamentals` theo các công thức của CIE. Mép cong chứa các vạch thuần từ $\qty{390}{nm}$ đến $\qty{700}{nm}$, đánh dấu cách nhau vài chục nanômét. Đường thẳng ở dưới cùng nối màu tím với màu đỏ. Tam giác nối ba vạch thuần, ở $\qty{630}{nm}$, $\qty{530}{nm}$ và $\qty{465}{nm}$, và chứa mọi màu mà một màn hình có ba ánh sáng đó hiện được. Điểm W là màu trắng, công suất bằng nhau ở mọi bước sóng. Trong hình động, các thanh trượt đặt công suất của ba ánh sáng. Các đĩa sáng cho thấy hỗn hợp trên chính màn hình của bạn, và một chấm đánh dấu điểm của nó trên biểu đồ.
:::

Hỗn hợp của hai ánh sáng nằm trên đoạn thẳng nối hai điểm của chúng, gần ánh sáng mạnh hơn. Hỗn hợp của ba ánh sáng nằm trong tam giác của chúng. Vậy một màn hình có đèn đỏ, lục và lam chỉ hiện được các màu bên trong tam giác của nó. Ngay cả với ba vạch thuần, ở $\qty{630}{nm}$, $\qty{530}{nm}$ và $\qty{465}{nm}$, tam giác phủ khoảng hai phần ba diện tích của biểu đồ. Các màu lam lục đậm gần $\qty{500}{nm}$ nằm ngoài nó. Các chấm của một màn hình thật cho những dải màu, không phải vạch thuần. Vậy các điểm của chúng nằm bên trong mép, và tam giác còn nhỏ hơn nữa. Vì thế ảnh của một con công hay một con chim bói cá trên màn hình không bao giờ rực rỡ bằng chính con chim.

## Sơn lấy bớt màu đi

Sơn làm việc theo cách ngược lại. Màn hình tạo ra ánh sáng, còn sơn chỉ trả lại một phần ánh sáng rơi lên nó. Một quả táo đỏ hấp thụ phần lớn ánh sáng lam và lục của ánh sáng ban ngày và gửi lại màu đỏ. Mỗi chất màu lấy bớt một số màu đi, nên cách này gọi là **trộn màu trừ**.

Chiếc máy in văn phòng cho thấy điều đó rõ nhất. Nó dùng mực lục lam, hồng sẫm và vàng trên giấy trắng. Mỗi loại mực là một bộ lọc lấy đi khoảng một phần ba phổ, như @fig:col-mixing cho thấy. Mực lục lam lấy đi màu đỏ, mực hồng sẫm lấy đi màu lục, và mực vàng lấy đi màu lam. Trộn mực vàng với mực lục lam, và chỉ còn lại phần mà cả hai cho qua. Mực vàng cho qua lục và đỏ, mực lục lam cho qua lam và lục, nên hỗn hợp trả lại màu lục. Cả ba loại mực cùng nhau lấy đi gần hết mọi thứ, và tờ giấy trông đen.

::: figure fig:col-mixing {fig=b1-10-mixing width=1}
(a) Trộn màu cộng: ba đĩa ánh sáng đỏ, lục và lam chồng lên nhau trên một bức tường tối. Chỗ hai đĩa chồng nhau cho màu vàng, lục lam và hồng sẫm, và chỗ cả ba chồng nhau cho màu trắng. (b) Trộn màu trừ: ba đĩa mực vàng, lục lam và hồng sẫm chồng lên nhau trên giấy trắng. Chỗ hai đĩa chồng nhau để lại màu đỏ, lục và lam, và chỗ cả ba chồng nhau để lại màu đen. Các sắc xám chỉ gợi ý màu, và các chữ gọi tên chúng.
:::

::: example ex:col-yellow-cyan (Mực vàng và mực lục lam)
Coi các loại mực là những bộ lọc hoàn hảo. Mực vàng cho qua mọi ánh sáng từ $\qty{500}{nm}$ trở lên và không cho qua gì bên dưới. Mực lục lam cho qua mọi ánh sáng dưới $\qty{600}{nm}$ và không cho qua gì bên trên. Ánh sáng có công suất bằng nhau ở mỗi bước sóng rơi lên tờ giấy in cả hai loại mực. Mắt thấy màu gì?

*Ước lượng.* Chỉ dải từ $\qty{500}{nm}$ đến $\qty{600}{nm}$ đi qua được cả hai bộ lọc. Dải đó nằm gần đỉnh của tế bào nón M và L và xa tế bào nón S, nên màu phải là màu lục.

*Lời giải.* Cộng các hàng của bộ dữ liệu `cone-fundamentals` từ $\qty{500}{nm}$ đến $\qty{595}{nm}$. Chia tổng của mỗi tế bào nón cho tổng của nó trên cả bảng, ứng với ánh sáng trắng. Tế bào nón L nhận 0,689 đáp ứng của nó với màu trắng, tế bào nón M nhận 0,806 và tế bào nón S nhận 0,034. Đáp ứng M lớn nhất và đáp ứng S gần như bằng không. Theo @fig:col-cones, kiểu đáp ứng đó là màu lục.

*Kiểm tra.* Màu trắng cho mỗi tế bào nón giá trị 1. Hỗn hợp cho mỗi tế bào nón ít hơn, như một bộ lọc phải làm, và cho S ít nhất, như phần ước lượng đã nói. Màu ấy tối hơn tờ giấy trắng, như mọi bản in.
:::

Một loại mực thật không cắt gọn như mô hình, và hai loại sơn thật thường lấy đi nhiều hơn mỗi loại tự lấy. Vì thế sơn đã trộn thường trông tối và xỉn hơn các màu tạo ra nó.

Một chiếc lá xanh là một bộ lọc cùng loại. Chất diệp lục của nó hấp thụ mạnh ánh sáng lam và đỏ và dùng năng lượng của chúng để lớn lên. Nó hấp thụ ít ánh sáng lục hơn, nên một phần ánh sáng lục quay về mắt. Chiếc lá cũng gửi lại phần lớn hồng ngoại bên ngoài đầu đỏ, thứ ta không thấy được. Các máy ảnh trên vệ tinh dùng bước nhảy từ đỏ tối sang hồng ngoại sáng để lập bản đồ nơi cây cối mọc.

::: check chk:col-screens
1. Một màn hình thắp chấm lục và chấm lam của mọi điểm ảnh ở công suất tối đa, còn chấm đỏ thì không thắp. Bạn thấy màu gì?
2. Vì sao không màn hình nào hiện được một màu lam lục thuần của phổ gần $\qty{500}{nm}$ với ba ánh sáng ở $\qty{630}{nm}$, $\qty{530}{nm}$ và $\qty{465}{nm}$?
3. Hai loại nào trong ba loại mực lục lam, hồng sẫm và vàng cho màu đỏ khi in chồng lên nhau?
:::
