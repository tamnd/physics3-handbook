---
title: Chậm hơn trong vật chất
source: content/E3-optics/01-what-light-is/05-lit-matter.md
source_hash: "d07cd23b"
translator: agent
reviewed_by: ""
---

Năm 1850, Foucault thấy rằng ánh sáng đi chậm hơn trong nước so với trong không khí (@sec:lit-waves). Sóng điện từ của @sec:lit-em-wave chỉ chuyển động với tốc độ $c$ trong chân không. Trong thủy tinh, nước hay không khí, nó làm các electron của vật liệu dao động, và các electron phát ra các sóng của riêng chúng. Tổng của tất cả các sóng này là một sóng chuyển động chậm hơn. Mục này đưa ra con số đo sự chậm đi đó, và ba hệ quả của nó.

## Chiết suất

::: definition def:lit-refractive-index (Chiết suất)
**Chiết suất** $n$ của một vật liệu trong suốt là tỉ số giữa tốc độ ánh sáng trong chân không và tốc độ $v$ của ánh sáng trong vật liệu đó:
$$ n = \frac{c}{v} . $$ {#eq:lit-index}
:::

Chiết suất không có đơn vị. Nó bằng 1 với chân không, và lớn hơn 1 với mọi vật liệu trong suốt thông thường. Bảng dưới đây cho một số giá trị với ánh sáng vàng. Chiết suất của không khí gần 1 đến mức, trong phần lớn công việc, ánh sáng trong không khí chuyển động với tốc độ $c$. Chương 2 cho thấy chiết suất cũng quy định một tia sáng bị bẻ cong bao nhiêu tại một mặt phân cách, và Chương 13 cho thấy nó thay đổi một chút theo bước sóng (@sec:lim-dispersion).

Bảng cho chiết suất với ánh sáng vàng \qty{589}{nm}, ở khoảng \qty{20}{°C}, và tốc độ ánh sáng trong mỗi vật liệu [@haynes2016; @hecht2017].

| Vật liệu | $n$ | $v$ ($10^8\ \mathrm{m/s}$) |
| --- | --- | --- |
| Không khí, ở 1 atm và \qty{0}{°C} | 1,000293 | 2,997 |
| Nước | 1,333 | 2,249 |
| Etanol | 1,361 | 2,203 |
| Thủy tinh thạch anh (thủy tinh của sợi quang) | 1,458 | 2,056 |
| Thủy tinh crown (N-BK7) | 1,517 | 1,976 |
| Kim cương | 2,417 | 1,240 |

## Bước sóng trong vật chất

Khi ánh sáng đi từ không khí vào nước, các sóng ở hai phía của mặt phân cách phải khớp nhau tại mặt phân cách ở mọi thời điểm. Vì vậy tần số không thay đổi. Tốc độ giảm xuống $c/n$, và bước sóng, tức tốc độ chia cho tần số (@eq:lit-nu-lambda), giảm đi cùng hệ số đó:
$$ \nu_n = \nu , \qquad \lambda_n = \frac{v}{\nu} = \frac{\lambda}{n} , $$ {#eq:lit-lambda-n}
trong đó $\lambda$ là bước sóng trong chân không. M2 tìm ra cùng quy tắc này cho một sóng đi từ một sợi dây sang một sợi dây thứ hai. @fig:lit-into-water cho thấy sóng của ánh sáng đỏ khi nó đi vào nước.

::: figure fig:lit-into-water {fig=e3-01-into-water width=1}
Ánh sáng đỏ đi vào nước theo phương vuông góc với mặt nước. Phía trên mặt nước, bước sóng là \qty{650}{nm}. Phía dưới, sóng chuyển động với tốc độ $c/n$ và bước sóng của nó giảm xuống $\lambda/n = \qty{488}{nm}$, với $n = 1{,}331$ cho ánh sáng đỏ. Tần số, \qty{461}{THz}, như nhau ở cả hai phía, và màu cũng vậy.
:::

::: example ex:lit-red-in-water (Ánh sáng đỏ trong nước)
Ánh sáng đỏ có bước sóng \qty{650}{nm} trong không khí đi vào nước, nơi $n = 1{,}331$ với ánh sáng này. Tìm tốc độ, tần số và bước sóng của nó trong nước.

*Ước lượng.* Chiết suất khoảng $4/3$, nên tốc độ và bước sóng giảm còn khoảng ba phần tư: khoảng \qty{2.2e8}{m/s} và \qty{490}{nm}.

*Lời giải.* Tốc độ là $v = c/n = \qty{2.998e8}{m/s}/1{,}331 = \qty{2.25e8}{m/s}$. Tần số bằng tần số trong không khí, $\nu = c/\lambda = \qty{4.61e14}{Hz}$, như trong @ex:lit-frequency. Bước sóng là $\lambda_n = \lambda/n = \qty{650}{nm}/1{,}331 = \qty{488}{nm}$.

*Kiểm tra.* Tốc độ chia cho tần số, $\qty{2.25e8}{m/s}/\qty{4.61e14}{Hz}$, bằng \qty{488}{nm}, cùng bước sóng đó. Một bước sóng \qty{488}{nm} trong không khí có màu lam, nhưng ánh sáng trong nước không có màu lam: @sec:lit-misconceptions giải thích vì sao.
:::

## Quang lộ

Ánh sáng cần thời gian $n d/c$ để đi một khoảng cách $d$ trong một vật liệu có chiết suất $n$. Đó là thời gian nó cần để đi một khoảng cách $nd$ trong chân không. Với một đường đi qua nhiều vật liệu, hoặc qua một vật liệu có chiết suất thay đổi dọc theo đường đi, các thời gian cộng lại.

::: definition def:lit-optical-path (Quang lộ)
**Quang lộ** của một đường đi là tổng độ dài của các phần của nó, mỗi độ dài nhân với chiết suất dọc theo phần đó:
$$ L_\mathrm{opt} = \sum_i n_i d_i = \int n\,\mathrm{d}s , \qquad t = \frac{L_\mathrm{opt}}{c} . $$ {#eq:lit-optical-path}
Thời gian $t$ là thời gian ánh sáng cần để đi hết đường đi đó.
:::

Quang lộ cũng đếm số sóng trên đường đi. Một độ dài $d$ trong vật liệu chứa $d/\lambda_n = n d/\lambda$ bước sóng, nên số sóng trên một đường đi là $L_\mathrm{opt}/\lambda$. Hai đường đi có cùng độ dài tính bằng mét có thể chứa số sóng khác nhau. Đây là cơ sở của giao thoa trong Chương 7, và của nguyên lí Fermat về thời gian ngắn nhất trong Chương 2.

Một tấm thủy tinh dày \qty{1.0}{mm} có quang lộ $1{,}517 \times \qty{1.0}{mm} = \qty{1.517}{mm}$ (@fig:lit-optical-path). Một tấm mỏng chỉ làm thời gian của ánh sáng thay đổi vài picô giây, nhưng làm số sóng thay đổi hàng trăm. Một sợi quang là một sợi mảnh bằng thủy tinh thạch anh, với chiết suất khoảng 1,47 cho ánh sáng truyền trong nó. Một tín hiệu cần $1{,}47 \times \qty{1000}{m}/c = \qty{4.9}{\micro s}$ cho mỗi kilômét sợi quang, so với \qty{3.3}{\micro s} trong chân không. Vì vậy một sợi quang vượt Đại Tây Dương, dài khoảng \qty{6000}{km}, làm một tin nhắn chậm thêm khoảng \qty{10}{ms}.
::: figure fig:lit-optical-path {fig=e3-01-optical-path width=1}
Hai xung ánh sáng ngắn cùng rời phía bên trái. Xung phía dưới đi qua một tấm thủy tinh dày \qty{1.0}{mm} với $n = 1{,}517$. Nó cần \qty{5.06}{ps} để qua tấm thủy tinh, so với \qty{3.34}{ps} cho cùng độ dài đó trong không khí, nên nó tới muộn hơn \qty{1.72}{ps}. Quang lộ của nó dài hơn \qty{0.517}{mm}, tức 795 bước sóng của ánh sáng đỏ. Các xung được vẽ ngắn hơn các xung thực.
:::


## Chiết suất và hằng số điện môi

Lí thuyết của Maxwell cho một giá trị của chiết suất. Trong một vật liệu có hằng số điện môi $\kappa$ của E1, thừa số $\varepsilon_0$ trong phương trình sóng trở thành $\kappa\varepsilon_0$. Khi đó sóng chuyển động với tốc độ $c/\sqrt{\kappa}$, nếu vật liệu không có từ tính, và
$$ n = \sqrt{\kappa} . $$ {#eq:lit-maxwell-index}

Với không khí, @eq:lit-maxwell-index đúng rất tốt. Hằng số điện môi của không khí ở \qty{0}{°C} và 1 atm là 1,00059, và căn bậc hai của nó là 1,000295, so với chiết suất 1,000293. Với các chất lỏng, @fig:lit-n-kappa so sánh chiết suất với ánh sáng vàng và căn bậc hai của hằng số điện môi đo ở tần số thấp. Với các chất lỏng có phân tử không có lưỡng cực điện, như benzen, hai giá trị khớp nhau trong phạm vi vài phần trăm. Với các chất lỏng phân cực, chúng hoàn toàn không khớp. Nước có $\sqrt{\kappa} = 8{,}9$ nhưng $n = 1{,}333$.

::: figure fig:lit-n-kappa {fig=e3-01-n-kappa width=0.9}
Chiết suất $n$ với ánh sáng vàng ở \qty{20}{°C} [@haynes2016] theo căn bậc hai của hằng số điện môi $\kappa$ ở tần số thấp và \qty{25}{°C} [@maryott1951], cho mười một chất lỏng. Đường thẳng là $n = \sqrt{\kappa}$. Ba chất lỏng không có lưỡng cực nằm gần đường thẳng. Các chất lỏng phân cực nằm xa về bên phải của nó, và nước nằm xa nhất.
:::

Nguyên nhân là tần số. E1 đo $\kappa$ trong một tụ điện, nơi trường thay đổi chậm hoặc không thay đổi. Trong một trường chậm, các lưỡng cực của phân tử nước quay theo trường, và chúng cho giá trị $\kappa$ lớn. Ánh sáng đổi trường của nó $10^{15}$ lần trong mỗi giây, và các phân tử quá nặng để quay nhanh như vậy. Chỉ các electron theo kịp, và chúng cho chiết suất. Vì vậy chiết suất phụ thuộc vào tần số của ánh sáng. Chương 13 xây dựng sự phụ thuộc này từ một mô hình các electron gắn trên lò xo (@sec:lim-lorentz), và cho thấy nó tạo ra các màu của một lăng kính như thế nào (@sec:lim-dispersion).

::: check chk:lit-matter
1. Tìm tốc độ ánh sáng trong kim cương, với $n = 2{,}417$.
2. Ánh sáng lục có bước sóng \qty{532}{nm} trong chân không. Tìm tần số và bước sóng của nó trong thủy tinh có $n = 1{,}52$.
3. Một đường đi gồm \qty{2.0}{cm} nước ($n = 1{,}333$) và \qty{3.0}{cm} không khí. Tìm quang lộ của nó và thời gian ánh sáng cần để đi hết nó.
4. Vì sao chiết suất của nước khác căn bậc hai của hằng số điện môi của nó?
:::
