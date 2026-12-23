---
title: Giọt và độ dài mao dẫn
source: content/F1-estimation-scaling-and-dimensional-analysis/11-physics-estimates/01-phe-capillary.md
source_hash: "a74145ab"
translator: agent:f1
reviewed_by: ""
---

Một giọt nước nhỏ trên mặt bàn phủ sáp là một hạt tròn. Một giọt lớn là một vũng dẹt dày vài milimét, dù bạn đổ thêm bao nhiêu nước. Giữa hai dạng đó là một độ dài của chất lỏng, do sự cân bằng giữa mặt ngoài và trọng lượng của nó quyết định. Mục này tìm độ dài đó và dùng nó cho giọt, vũng nước, côn trùng và giọt rơi từ ống nhỏ giọt.

## Một lực trên mỗi độ dài của mép

Mặt ngoài của chất lỏng kéo dọc theo chính nó. Hãy tưởng tượng cắt mặt ngoài theo một đường có độ dài $L$. Mặt ngoài ở một bên kéo bên kia với một lực
$$ F = \gamma L , $$ {#eq:phe-tension-force}
vuông góc với đường cắt và dọc theo mặt ngoài. Lực này trên một đơn vị độ dài là [[surface-tension>]] $\gamma$, tính bằng $\unit{N/m}$. Với nước ở 20 °C, nó bằng $\qty{0.0728}{N/m}$, và khi có nước rửa bát trong nước, nó giảm xuống khoảng $\qty{0.03}{N/m}$. Cùng con số đó cũng là năng lượng trên một đơn vị diện tích của mặt ngoài, tính bằng $\unit{J/m^2}$, vì $\unit{N/m} = \unit{J/m^2}$. M5 Cơ học chất lưu trình bày đầy đủ mặt ngoài cùng độ cong của nó. Ở đây bạn chỉ cần @eq:phe-tension-force.

## Mặt ngoài và trọng lượng

Một giọt có kích thước $L$ có trọng lượng vào khoảng $\rho g L^{3}$, còn mặt ngoài của nó kéo với lực vào khoảng $\gamma L$. Mặt ngoài thắng với giọt nhỏ, còn trọng lượng thắng với giọt lớn, vì $L^{3}$ tăng nhanh hơn $L$. Tỉ số của hai lực là **số Bond**,
$$ \mathrm{Bo} = \frac{\rho g L^{2}}{\gamma} . $$ {#eq:phe-bond}
Nó là một nhóm thuộc loại mà Chương 5 đã tìm, không có đơn vị. Nó bằng 1 ở [[capillary-length>]],
$$ \ell_\mathrm{c} = \sqrt{\frac{\gamma}{\rho g}} . $$ {#eq:phe-capillary-length}
Với nước $\ell_\mathrm{c} = \qty{2.7}{mm}$, và với thủy ngân là 1,9 mm, như B1 đã tìm. Với độ dài này, số Bond bằng $(L/\ell_\mathrm{c})^{2}$. Một giọt 1 mm có $\mathrm{Bo} = 0.13$, và một giọt 1 cm có $\mathrm{Bo} = 13$.

@fig:phe-drops cho thấy sự thay đổi của hình dạng. Mỗi giọt được thu phóng về một bề rộng, nên chỉ hình dạng của nó thay đổi. Ở $\mathrm{Bo} = 0.03$, mặt ngoài giữ giọt thành một phần của mặt cầu. Ở $\mathrm{Bo} = 54$, đỉnh giọt phẳng, và chỉ có mép, rộng khoảng $\ell_\mathrm{c}$, là cong. @fig:phe-height cho độ cao theo nửa bề rộng. Một giọt nhỏ cao lên theo bề rộng của nó. Một vũng rộng dừng ở bề dày vào khoảng $2\ell_\mathrm{c}\sin(\theta/2)$, tức là 4,3 mm trên sáp [@degennes2004].

::: figure fig:phe-drops {fig=f1-11-drops width=1 interactive=phe-drop-shape}
Các giọt nước trên sáp, với góc tiếp xúc 105°, từ phương trình Young-Laplace. Nửa bề rộng của chúng là 0,5 mm, 2 mm, 5 mm và 20 mm, và mỗi giọt được thu phóng về cùng một bề rộng. Số Bond của mỗi nửa bề rộng ghi dưới giọt. Giọt nhỏ nhất là một phần của mặt cầu, còn giọt lớn nhất là một vũng dẹt.
:::

::: figure fig:phe-height {fig=f1-11-height width=0.8}
Độ cao của một giọt nước trên sáp theo nửa bề rộng của nó, trên các trục logarit, từ cùng các nghiệm đó. Đường nét đứt là một phần của mặt cầu, còn đường chấm là bề dày của một vũng rộng, 4,3 mm. Đường cong chuyển từ đường này sang đường kia gần độ dài mao dẫn, 2,7 mm. Một giọt rộng cao hơn vũng một chút, và hạ dần về nó. Bốn điểm là các giọt của @fig:phe-drops.
:::

## Côn trùng trên mặt nước

Một con nhện nước đứng trên mặt nước. Chân của nó ấn những vết lõm nhỏ vào mặt nước, và mặt nước kéo lên ở mỗi bên của mỗi chân. Khi tất cả các chân tiếp xúc trên một độ dài $L$, lực của mặt ngoài có thể lớn tới $2\gamma L$. @fig:phe-skater cho thấy một mặt cắt ngang qua một chân.

::: figure fig:phe-skater {fig=f1-11-skater width=0.8}
Một chân của con nhện nước trên mặt nước, trong một mặt cắt ngang qua chân. Chân ấn một vết lõm vào mặt nước. Ở mỗi bên, mặt ngoài kéo với lực $\gamma$ trên mỗi độ dài dọc theo chân. Các thành phần hướng lên của hai lực kéo đỡ trọng lượng.
:::

::: example ex:phe-skater (Một con nhện nước trên mặt nước)
Một con nhện nước có khối lượng 10 mg, và chân của nó chạm mặt nước trên tổng độ dài 4 cm. Mặt nước có đỡ được nó không?

*Dữ liệu vào.* $m = \qty{1e-5}{kg}$, $L = \qty{0.04}{m}$, $\gamma = \qty{0.0728}{N/m}$, $g = \qty{9.8}{m/s^2}$. Đây là các giá trị tròn cho một ước lượng.

*Các lực.* Trọng lượng là $mg = \qty{9.8e-5}{N}$. Mặt ngoài có thể cho tối đa $2\gamma L = \qty{5.8e-3}{N}$.

*Tỉ số.* $2\gamma L/(mg) = 59$, nên mặt nước đỡ con nhện nước với nhiều dư thừa.

*Kiểm tra.* Trọng lượng tăng theo lập phương của kích thước, còn lực tăng theo kích thước. Một con vật dài gấp 10 lần, có cùng hình dạng, có tỉ số nhỏ hơn 100 lần, vào khoảng 0,6, và nó chìm. Với một người, tỉ số vào khoảng $10^{-4}$.
:::

## Giọt rơi từ ống nhỏ giọt

Một giọt lớn dần ở đầu ống nhỏ giọt cho đến khi trọng lượng của nó lớn hơn lực kéo của mặt ngoài quanh đầu ống. Với đầu ống có bán kính $r$, mặt ngoài kéo lên dọc theo độ dài $2\pi r$, nên giọt rơi khi
$$ m g = 2\pi r \gamma . $$ {#eq:phe-tate}
Đây là **định luật Tate** [@tate1864]. Tate đã cân các giọt từ các ống có bề rộng khác nhau, và thấy rằng trọng lượng của chúng tỉ lệ với bề rộng của ống. @fig:phe-dropper cho thấy hai lực tác dụng lên giọt.

::: figure fig:phe-dropper {fig=f1-11-dropper width=0.8}
Một giọt treo ở đầu một ống nhỏ giọt có bán kính $r$. Mặt ngoài kéo lên quanh đầu ống với lực $\gamma$ trên mỗi độ dài, tổng cộng $2\pi r\gamma$, còn trọng lượng $mg$ kéo xuống. Giọt rơi khi trọng lượng lớn hơn.
:::

::: example ex:phe-tate (Khối lượng của một giọt từ ống nhỏ giọt)
Hãy tìm khối lượng của một giọt nước rơi từ một đầu ống có bán kính 1 mm, và bán kính của nó khi là một quả cầu.

*Dữ liệu vào.* $r = \qty{1e-3}{m}$, $\gamma = \qty{0.0728}{N/m}$, $g = \const{g}$, $\rho = \qty{998}{kg/m^3}$.

*Khối lượng.* Theo @eq:phe-tate, $m = 2\pi r\gamma/g = \qty{4.7e-5}{kg}$, tức là 0,047 g, khoảng 50 mg.

*Kích thước.* Thể tích là $m/\rho = \qty{4.7e-8}{m^3}$, và một quả cầu có thể tích này có bán kính $(3V/(4\pi))^{1/3} = \qty{2.2}{mm}$.

*Kiểm tra.* Bán kính của giọt gần bằng $\ell_\mathrm{c}$. Đó không phải là tình cờ: @eq:phe-tate cho $V = 2\pi r \ell_\mathrm{c}^{2}$, nên một giọt từ đầu ống hẹp nhỏ hơn $\ell_\mathrm{c}$ một chút và lớn lên theo $r^{1/3}$. Nước xà phòng, với $\gamma = \qty{0.03}{N/m}$, cho các giọt có khối lượng bằng 0,41 lần khối lượng này.
:::

Các giọt thật nhẹ hơn mức @eq:phe-tate cho, thường nhẹ hơn một phần ba hoặc nhiều hơn. Khi cổ giọt đứt, một phần của giọt treo ở lại trên đầu ống. Định luật cho đúng bậc độ lớn và đúng các tỉ số. Hai chất lỏng từ cùng một đầu ống cho các giọt theo tỉ số của sức căng mặt ngoài của chúng, miễn là khối lượng riêng của chúng gần nhau. Bài thí nghiệm ở cuối chương này kiểm tra điều đó.

::: check chk:phe-capillary
1. Hãy tìm số Bond của một hạt mưa có bán kính 1 mm và của một vũng nước rộng 10 cm.
2. Trên Mặt Trăng, $g$ bằng một phần sáu của chúng ta. Hãy tìm độ dài mao dẫn của nước ở đó.
3. Theo định luật Tate, khối lượng của một giọt thay đổi theo hệ số nào khi bán kính đầu ống giảm một nửa?
:::
