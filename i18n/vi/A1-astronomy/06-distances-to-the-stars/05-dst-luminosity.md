---
title: Độ sáng thật của một ngôi sao
source: content/A1-astronomy/06-distances-to-the-stars/05-dst-luminosity.md
source_hash: "3648dba4"
translator: agent:m1ch12
reviewed_by: ""
---

Sao Thiên Lang là ngôi sao sáng nhất của bầu trời đêm, với $m_V = -1{,}46$. Rigel, trong chòm Lạp Hộ, có $m_V = 0{,}18$ trong danh mục Hipparcos [@esa1997] và trông mờ hơn 1,6 cấp sao. Thế nhưng Rigel ở xa hơn khoảng 100 lần. Nếu đưa về khoảng cách của sao Thiên Lang, nó sẽ sáng hơn sao Thiên Lang hơn 8 cấp sao. Một cấp sao biểu kiến trộn lẫn hai điều, ánh sáng mà ngôi sao phát ra và khoảng cách của nó. Thị sai cho khoảng cách, nên có thể tách hai điều đó ra.

## Cấp sao tuyệt đối

Để so sánh ánh sáng của các ngôi sao, hãy đặt tất cả chúng ở cùng một khoảng cách, và các nhà thiên văn chọn 10 parsec. **Cấp sao tuyệt đối** $M_X$ của một ngôi sao trong dải $X$ là cấp sao biểu kiến $m_X$ mà nó sẽ có ở $\qty{10}{pc}$. Ở đây ta coi như không có gì giữa nó và chúng ta làm mờ ánh sáng của nó. Nó thuộc về ngôi sao, giống như độ trưng ở @sec:tel-flux-and-luminosity, và không phụ thuộc vào chỗ chúng ta đứng.

Khoảng cách 10 parsec là một quy ước. Khoảng cách cố định nào cũng được, nhưng 10 pc cho các cấp sao tuyệt đối cùng khoảng với các cấp sao biểu kiến của những ngôi sao chúng ta thấy. Giống như $m_X$, cấp sao tuyệt đối chạy ngược: ngôi sao có $M_X$ nhỏ hơn phát ra nhiều ánh sáng hơn trong dải $X$.

## Môđun khoảng cách

::: derivation der:dst-distance-modulus (Cấp sao biểu kiến và cấp sao tuyệt đối)
Một ngôi sao phát ra công suất $L_X$ trong dải $X$, đều theo mọi hướng, và không có gì trên đường đi hấp thụ hay tán xạ ánh sáng của nó. Theo @eq:tel-inverse-square, thông lượng của nó ở khoảng cách $d$ là $F_X = L_X / (4\pi d^2)$, và ở $\qty{10}{pc}$ thì sẽ là $F_{X,10} = L_X / (4\pi (\qty{10}{pc})^2)$. Cấp sao của hai thông lượng này là $m_X$ và $M_X$. Theo @eq:tel-magnitude-difference,
$$ m_X - M_X = -2.5 \log_{10} \frac{F_X}{F_{X,10}} = -2.5 \log_{10} \left( \frac{\qty{10}{pc}}{d} \right)^2 , $$
và độ trưng triệt tiêu. Vì $-2{,}5 \times 2 = -5$ và lôgarit của một nghịch đảo đổi dấu,
$$ m_X - M_X = 5 \log_{10} \frac{d}{\qty{10}{pc}} . $$ {#eq:dst-distance-modulus}
:::

Hiệu $m_X - M_X$ là **môđun khoảng cách** của một ngôi sao. Nó chỉ phụ thuộc vào khoảng cách: $-5$ ở 1 pc, 0 ở 10 pc, 5 ở 100 pc và 10 ở 1000 pc. @fig:dst-modulus vẽ nó trên thang lôgarit của khoảng cách. Trên thang này nó là một đường thẳng đi lên 5 cấp sao cho mỗi lần khoảng cách tăng 10 lần.

::: figure fig:dst-modulus {fig=a1-06-modulus width=0.8}
Môđun khoảng cách $m_V - M_V$ của @eq:dst-distance-modulus theo khoảng cách trên thang lôgarit, từ 1 pc đến 10 kpc. Sáu ngôi sao nằm trên đường thẳng ở khoảng cách của chúng tính từ thị sai: Proxima Centauri [@reyle2021], và sao Thiên Lang, Vega, Aldebaran, Betelgeuse và Deneb [@vanleeuwen2007]. Các thanh trải các khoảng cách ứng với thị sai cộng và trừ sai số chuẩn của nó.
:::

@eq:dst-distance-modulus chỉ đúng trong không gian không làm mờ gì, điều kiện của @eq:tel-inverse-square. Bụi giữa các sao làm mờ và làm đỏ ánh sáng của chúng. Gần mặt phẳng của Thiên Hà, bụi lấy đi khoảng 1 cấp sao trong dải $V$ cho mỗi kiloparsec đường đi [@carroll2007, Section 12.1]. Với độ suy giảm $A_X$ cấp sao trên đường đi, ngôi sao trông mờ hơn $A_X$, và $m_X - M_X = 5 \log_{10}(d/\qty{10}{pc}) + A_X$. Các sao của mục này đều ở trong vòng vài trăm parsec, nên bài lấy $A_X = 0$. Chương 10 trở lại với bụi.

Thị sai cho khoảng cách, và cùng với nó là cấp sao tuyệt đối. Theo @eq:dst-parsec, một ngôi sao có thị sai $\varpi$ tính bằng giây cung ở khoảng cách $d = 1/\varpi$ parsec (@sec:dst-parsec). Thay điều này vào @eq:dst-distance-modulus khi không có bụi: $5 \log_{10}(d/\qty{10}{pc}) = -5 \log_{10} \varpi - 5$, và
$$ M_X = m_X + 5 + 5 \log_{10} \varpi . $$
Ở đây $\varpi$ tính bằng giây cung. Một thị sai đo với sai số chuẩn $\sigma_\varpi$ cho $M_X$ với sai số chuẩn $(5/\ln 10)\, \sigma_\varpi / \varpi = 2{,}17\, \sigma_\varpi/\varpi$ cấp sao. Quy tắc này đúng khi $\sigma_\varpi/\varpi$ nhỏ, chẳng hạn dưới 0,1, nhưng với sai số lớn hơn, chính $1/\varpi$ bị lệch, @sec:dst-gaia.

::: example ex:dst-sirius (Cấp sao tuyệt đối của sao Thiên Lang)
Sao Thiên Lang A có $m_V = -1{,}46$ và thị sai $\varpi = \qty{0.37921}{″} \pm \qty{0.00158}{″}$ [@reyle2021]. Tìm khoảng cách, môđun khoảng cách và cấp sao tuyệt đối của nó, cùng độ bất định do thị sai.

Theo @eq:dst-parsec, $d = \qty{1}{pc}/0{,}37921 = \qty{2.637}{pc}$, tức 8,60 năm ánh sáng. Theo @eq:dst-distance-modulus,
$$ m_V - M_V = 5 \log_{10} 0.2637 = -2.894 , $$
nên $M_V = -1{,}46 + 2{,}894 = 1{,}43$. Sai số tương đối của thị sai là $0{,}00158/0{,}37921 = 0{,}0042$, nên sai số của $M_V$ là $2{,}17 \times 0{,}0042 = 0{,}009$, và $M_V = 1{,}43 \pm 0{,}01$. Sao Thiên Lang gần hơn 10 pc, nên môđun của nó âm. Dời ra 10 pc, nó sẽ mờ đi 2,89 cấp sao, còn $m_V = 1{,}43$, vẫn là một sao sáng.
:::

## Mặt Trời ở mười parsec

Mặt Trời là ngôi sao mà ta biết khoảng cách rõ nhất. Cấp sao biểu kiến của nó ở 1 au và @eq:dst-distance-modulus cho cấp sao tuyệt đối của nó, và cùng với đó là một thước đo cho mọi ngôi sao khác.

::: example ex:dst-sun-absolute (Cấp sao tuyệt đối của Mặt Trời)
Mặt Trời có $m_V = -26{,}76$ ở 1 au (@sec:tel-magnitudes). Một parsec bằng đúng $648000/\pi$ au, theo định nghĩa của IAU [@mamajek2015]. Tìm cấp sao tuyệt đối của Mặt Trời trong dải $V$.

Một au bằng $\pi/648000 = 1/206265$ parsec, nên $d/\qty{10}{pc} = 4{,}848 \times 10^{-7}$. Theo @eq:dst-distance-modulus,
$$ m_V - M_V = 5 \log_{10} \left( 4.848 \times 10^{-7} \right) = -31.572 , $$
và $M_{V,\odot} = -26{,}76 + 31{,}572 = 4{,}81$. Nhìn từ 10 pc, Mặt Trời sẽ là một ngôi sao cấp 4,8. Mắt vẫn thấy nó trên bầu trời tối, nơi giới hạn của mắt vào khoảng cấp 6 [@fraknoi2022].
:::

IAU cho Mặt Trời cấp sao tuyệt đối 4,74 trên mọi bước sóng, tức cấp sao toàn phần [@mamajek2015]. Con số đó tính toàn bộ ánh sáng của Mặt Trời, không phải dải $V$, nên nó khác $M_{V,\odot} = 4{,}81$. Một cấp sao chỉ đầy đủ khi đi cùng dải của nó, @sec:tel-magnitudes.

## Độ trưng từ cấp sao và thị sai

Cấp sao tuyệt đối là một số đo ánh sáng mà ngôi sao phát ra. Hai ngôi sao ở cùng khoảng cách 10 pc có tỉ số thông lượng bằng tỉ số độ trưng của chúng, theo @eq:tel-inverse-square. Khi đó @eq:tel-flux-ratio, với các cấp sao tuyệt đối thay cho các cấp sao biểu kiến, cho độ trưng trong dải $X$ so với độ trưng của Mặt Trời:
$$ \frac{L_X}{L_{X,\odot}} = 10^{-0.4 (M_X - M_{X,\odot})} . $$ {#eq:dst-absolute-luminosity}
Hai vế thuộc về cùng một dải. $L_X$ là công suất mà ngôi sao phát ra trong dải $X$, không phải toàn bộ độ trưng của nó. Vì thế một sao đỏ với một sao xanh có cùng $M_V$ khác nhau về tổng công suất. Chương 8 thêm ánh sáng của các dải khác. Mỗi $M_X$ cũng mang điều kiện của @eq:dst-distance-modulus: không có bụi, hoặc một $A_X$ đã biết.

::: example ex:dst-procyon (Độ trưng của Procyon)
Procyon A có $m_V = 0{,}37$ và $\varpi = \qty{0.28456}{″} \pm \qty{0.00126}{″}$ [@reyle2021]. Tìm công suất nó phát ra trong dải $V$, và so sánh với công suất của Mặt Trời, theo hai cách. Lấy điểm không $F_{V,0} = \qty{3.24e-9}{W/m^2}$ và thông lượng của Mặt Trời trong dải $V$ ở 1 au, $\qty{164}{W/m^2}$ (@sec:tel-magnitudes).

Từ thông lượng. Theo @eq:tel-zero-point, thông lượng của Procyon trong dải $V$ là $F_V = \qty{3.24e-9}{W/m^2} \times 10^{-0{,}4 \times 0{,}37} = \qty{2.30e-9}{W/m^2}$. Khoảng cách của nó là $d = \qty{1}{pc}/0{,}28456 = \qty{3.514}{pc}$, tức $3{,}514 \times 648000/\pi = 7{,}248 \times 10^5$ au, bằng $7{,}248 \times 10^5 \times \const[4]{au} = \qty{1.084e17}{m}$. Theo @eq:tel-luminosity,
$$ L_V = 4\pi d^2 F_V = 4\pi \times (\qty{1.084e17}{m})^2 \times \qty{2.30e-9}{W/m^2} = \qty{3.40e26}{W} . $$
Cùng quy tắc đó cho Mặt Trời cho $L_{V,\odot} = 4\pi \times (\const[4]{au})^2 \times \qty{164}{W/m^2} = \qty{4.61e25}{W}$. Tỉ số là 7,4.

<!-- phb:allow N002 the check reads log_10 as the natural log in the modulus of Procyon -->
Từ cấp sao tuyệt đối. Theo @eq:dst-distance-modulus, $M_V = 0{,}37 - 5 \log_{10} 0{,}3514 = 0{,}37 + 2{,}27 = 2{,}64$. Theo @eq:dst-absolute-luminosity,
$$ \frac{L_V}{L_{V,\odot}} = 10^{-0.4 (2.64 - 4.81)} = 10^{0.868} = 7.4 . $$
Hai cách khớp nhau: Procyon phát ra ánh sáng trong dải $V$ gấp 7,4 lần Mặt Trời. Độ trưng tỉ lệ với $d^2$, nên sai số 0,44 phần trăm của thị sai cho sai số 0,9 phần trăm của $L_V$.
:::

## Các sao gần nhất và các sao sáng nhất

Mẫu 10 parsec đếm mọi ngôi sao, sao lùn trắng và sao lùn nâu đã biết trong vòng 10 pc quanh Mặt Trời. Mẫu dùng thị sai của Gaia [@reyle2021], và phiên bản năm 2023 của nó liệt kê 477 thiên thể, trong 354 hệ. Trong 261 thiên thể có cấp sao $V$ trong mẫu, chỉ 50 có cấp 6 hoặc sáng hơn.

@fig:dst-neighbourhood vẽ 72 thiên thể của mẫu trong vòng 5 pc, đúng tỉ lệ, nhìn từ phía trên mặt phẳng của Thiên Hà. Phần lớn là sao lùn M, những ngôi sao nhỏ và lạnh, quá mờ đối với mắt. Chỉ mười ngôi là sao loại A đến K, như Mặt Trời hoặc nóng hơn. Trong toàn mẫu, sao M chiếm khoảng 61 phần trăm số sao và sao lùn nâu [@reyle2021].

::: figure fig:dst-neighbourhood {fig=a1-06-neighbourhood width=0.8 interactive=dst-neighbourhood}
72 ngôi sao, sao lùn trắng và sao lùn nâu trong vòng 5 pc quanh Mặt Trời, đúng tỉ lệ, nhìn từ cực bắc của Thiên Hà [@reyle2021]. Mỗi thiên thể nằm ở khoảng cách tính từ thị sai, theo kinh độ thiên hà của nó, và độ cao của nó trên hoặc dưới mặt phẳng bị bỏ qua. Tâm Thiên Hà ở bên phải. Các vòng tròn đánh dấu 1 đến 5 pc.
:::

@fig:dst-absolute-apparent đặt cấp sao tuyệt đối đối diện cấp sao biểu kiến cho hai nhóm sao. 20 ngôi sao và sao lùn trắng gần nhất có $V$ đã biết nằm giữa các đường 1 pc và 10 pc. Cấp sao tuyệt đối của chúng chạy từ 1,43 của sao Thiên Lang A đến 15,56 của Proxima Centauri và 16,60 của Wolf 359. Chỉ ba trong số đó, sao Thiên Lang A, Procyon A và Alpha Centauri A, phát ra nhiều ánh sáng trong dải $V$ hơn Mặt Trời.

::: figure fig:dst-absolute-apparent {fig=a1-06-absolute-apparent width=0.8}
Cấp sao tuyệt đối theo cấp sao biểu kiến trong dải $V$, các sao sáng hơn ở phía trên. Chấm đặc: 20 ngôi sao và sao lùn trắng gần nhất có cấp sao $V$ [@reyle2021]. Vòng rỗng: 22 ngôi sao trên bầu trời có $m_V$ từ 1,5 trở xuống, với thị sai của Hipparcos [@vanleeuwen2007; @esa1997]. Mỗi đường xiên chứa các sao ở cùng một khoảng cách, theo @eq:dst-distance-modulus. Đường đứt nét đánh dấu Mặt Trời, $M_V = 4{,}81$. Các thanh trải các cấp sao tuyệt đối ứng với thị sai cộng và trừ sai số chuẩn của nó.
:::

22 ngôi sao sáng nhất của bầu trời kể mặt kia của câu chuyện. Cấp sao biểu kiến của chúng trong danh mục Hipparcos nằm giữa $-1{,}44$ và 1,50. Thế nhưng cấp sao tuyệt đối của chúng chạy từ 4,4 của Alpha Centauri đến $-6{,}9$ của Rigel và Deneb. Chỉ sáu ngôi nằm trong vòng 10 pc, và sáu ngôi ở xa hơn 100 pc. Deneb, ở 433 pc, phát ra ánh sáng trong dải $V$ gấp khoảng 50000 lần Mặt Trời. Proxima phát ra ít hơn khoảng 20000 lần.

Từ Rigel với $M_V = -6{,}93$ đến Wolf 359 với 16,60 là 23,53 cấp sao, một hệ số $10^{0{,}4 \times 23{,}53} = 2{,}6 \times 10^9$ về ánh sáng. Các sao sáng trên bầu trời của chúng ta là vài ngôi sao khổng lồ hiếm hoi nhìn từ xa, và vài ngôi sao bình thường tình cờ ở gần. Những ngôi sao phổ biến thì mờ và gần, và mắt chúng ta không thấy ngôi nào trong số đó. Chương 8 sắp xếp các sao theo cấp sao tuyệt đối và màu của chúng.

::: check chk:dst-luminosity
1. Một ngôi sao có $m_V = 7{,}0$ và $M_V = 2{,}0$. Nó ở cách bao xa?
2. Hai ngôi sao có cùng cấp sao tuyệt đối. Một ngôi ở 5 pc và ngôi kia ở 50 pc. Ngôi nào trông sáng hơn, và sáng hơn bao nhiêu cấp sao?
3. Một ngôi sao có $M_V = -0{,}2$. Nó phát ra ánh sáng trong dải $V$ gấp bao nhiêu lần Mặt Trời?
4. Bụi giữa chúng ta và một ngôi sao làm nó mờ đi $A_V = 1{,}0$ cấp sao, nhưng ta quên mất bụi. Ta tìm ra khoảng cách của nó quá lớn hay quá nhỏ?
:::
