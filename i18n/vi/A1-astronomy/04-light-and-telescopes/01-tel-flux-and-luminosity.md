---
title: Thông lượng và độ trưng
source: content/A1-astronomy/04-light-and-telescopes/01-tel-flux-and-luminosity.md
source_hash: "9364c077"
translator: agent:m1ch12
reviewed_by: ""
---

Mọi điều ta biết về các sao đều đến với ta dưới dạng ánh sáng, nên ta phải đo nó. Bao nhiêu ánh sáng đến được đây, và ngôi sao phát ra bao nhiêu? Hai số đo đó là thông lượng và độ trưng, và khoảng cách nối chúng với nhau. Mối liên hệ đó là định luật nghịch đảo bình phương mà M2 đã tìm ra cho âm thanh của một cái loa.

## Ánh sáng là một sóng

Để đo ánh sáng, ta cần biết nó là gì. Ánh sáng là một sóng điện từ. Giống mọi sóng điều hòa của M2, nó có bước sóng $\lambda$ và tần số $\nu$, liên hệ với tốc độ của nó qua @eq:weq-omega-vk. Trong chân không, mọi ánh sáng đi cùng một tốc độ, $c = \const{c}$, nên
$$ c = \lambda \nu . $$ {#eq:tel-wave}
Các nhà thiên văn viết $\nu$ cho tần số ở chỗ M2 viết $f$. Mắt thấy các bước sóng từ chừng $\qty{400}{nm}$, màu tím, đến chừng $\qty{700}{nm}$, màu đỏ. Ánh sáng lục có bước sóng $\qty{550}{nm}$ có tần số $\nu = c/\lambda = \qty{5.45e14}{Hz}$.

Dải nhìn thấy là một lát mỏng của một phổ rộng hơn nhiều, @fig:tel-spectrum. Sóng ngắn hơn là ánh sáng tử ngoại, tia X và tia gamma; sóng dài hơn là ánh sáng hồng ngoại và sóng vô tuyến. Tất cả đều là cùng một loại sóng, và đều đi với tốc độ $c$ trong chân không. Chỉ bước sóng là khác, trải qua 18 bậc lũy thừa của mười trong hình, từ 0,01 pm đến 10 km.

::: figure fig:tel-spectrum {fig=a1-04-spectrum width=1}
Phổ điện từ trên thang lôgarit của bước sóng, từ 0,01 pm đến 10 km, với tần số $\nu = c/\lambda$ trên thang dọc phía trên. Ranh giới giữa các vùng là những giá trị tròn thường dùng. Tia gamma nằm dưới 0,01 nm; tia X đến 10 nm, tử ngoại đến 400 nm, ánh sáng nhìn thấy đến 700 nm và hồng ngoại đến 1 mm; sóng vô tuyến nằm xa hơn. Bên dưới, dải nhìn thấy được kéo giãn ra cùng tên các màu, mà ranh giới cũng là những giá trị tròn.
:::

Ranh giới giữa các vùng là những giá trị tròn do con người chọn, không phải những mép có sẵn trong tự nhiên. Tia gamma ngắn hơn chừng 0,01 nm, và tia X đến chừng 10 nm. Ánh sáng tử ngoại chạy từ đó đến 400 nm. Ánh sáng hồng ngoại chạy từ 700 nm đến chừng 1 mm, và sóng vô tuyến dài hơn nữa. Vậy một tia X 9 nm và một sóng tử ngoại 11 nm khác nhau rất ít. @sec:tel-across-spectrum cho thấy những vùng nào đi qua được không khí và những vùng nào cần một kính thiên văn ngoài không gian.

## Thông lượng

Cầm một tờ giấy vuông góc với ánh nắng. Mỗi mét vuông của nó nhận năng lượng với một tốc độ nào đó, và tốc độ này trên mỗi đơn vị diện tích là **thông lượng bức xạ**, gọi tắt là thông lượng:
$$ F = \frac{P}{A} , $$ {#eq:tel-flux}
tức công suất $P$ đi qua diện tích $A$ đặt vuông góc với ánh sáng. Đơn vị của nó là oát trên mét vuông, $\mathrm{W/m^2}$. M2 gọi cùng đại lượng này là cường độ $I$ của một sóng; các nhà thiên văn gọi nó là thông lượng. Trên lớp không khí, ở khoảng cách trung bình từ Trái Đất đến Mặt Trời, thông lượng của ánh sáng Mặt Trời là $F_\oplus = \qty{1361}{W/m^2}$. Các bức xạ kế trên vệ tinh đo được giá trị này [@kopp2011]. Ở trên đó, một tấm pin mặt trời $\qty{2.0}{m^2}$, đặt vuông góc với Mặt Trời, nhận được $\qty{2.7}{kW}$.

Điện thoại cũng đo ánh sáng, nhưng không theo oát. Cảm biến ánh sáng của nó đọc độ rọi theo lux, trong đó mỗi bước sóng được tính theo độ nhạy của mắt. Nhưng số đọc theo lux tỉ lệ với thông lượng khi màu của ánh sáng không đổi. Vậy tỉ số của hai số đọc là tỉ số của hai thông lượng, và phần Dự đoán chỉ dùng những tỉ số như vậy.

## Định luật nghịch đảo bình phương

Thông lượng thay đổi thế nào theo khoảng cách từ một nguồn? Câu trả lời cần một ý: công suất của nguồn không mất đi trên đường, nên nó trải ra trên những mặt cầu ngày càng lớn.

::: derivation der:tel-inverse-square (Thông lượng của một nguồn điểm)
Một nguồn nhỏ phát ra công suất $L$ đều theo mọi hướng, vào một không gian không hấp thụ gì. Vẽ một mặt cầu bán kính $r$ quanh nó, @fig:tel-spheres. Trong mỗi giây, toàn bộ công suất đi qua mặt cầu. Diện tích của mặt cầu là $4\pi r^2$, và ánh sáng như nhau ở mọi điểm của nó, nên thông lượng ở khoảng cách $r$ là
$$ F = \frac{L}{4\pi r^2} . $$ {#eq:tel-inverse-square}
Trong hình, một hình nón ánh sáng đi qua diện tích $A$ trên mặt cầu bán kính $r$. Trên mặt cầu bán kính $2r$, nó đi qua diện tích $4A$, vì mỗi cạnh của mảnh tăng gấp đôi. Cùng một công suất đi qua cả hai mảnh, nên thông lượng ở $2r$ bằng một phần tư thông lượng ở $r$.
:::

::: figure fig:tel-spheres {fig=a1-04-spheres width=0.8 interactive=tel-lamp}
Định luật nghịch đảo bình phương. Ánh sáng từ một nguồn điểm S đi qua hai mặt cầu quanh nó, bán kính $r$ và $2r$ (bên trái, nhìn từ bên cạnh). Hình nón phủ diện tích $A$ trên mặt cầu trong thì phủ $4A$ trên mặt cầu ngoài. Đó là vì mỗi cạnh của mảnh tăng gấp đôi (bên phải, nhìn thẳng mặt). Cùng một công suất trải ra trên diện tích lớn gấp bốn.
:::

Đây là định luật nghịch đảo bình phương của cường độ ở M2 (@eq:wsp-inverse-square), với $L$ thay cho $P$ và $F$ thay cho $I$. Nó đúng với ba điều kiện. Nguồn nhỏ so với $r$; nó sáng như nhau theo mọi hướng; và không có gì trên đường hấp thụ hay tán xạ ánh sáng. Một ngôi sao nhìn từ rất xa thỏa mãn tốt điều kiện thứ nhất. Một đèn pin không thỏa mãn điều kiện thứ hai (@exr:tel-torch). Bụi giữa các sao không thỏa mãn điều kiện thứ ba, và làm các sao ở xa mờ hơn mức định luật nghịch đảo bình phương dự đoán (Chương 10).

## Độ trưng

Thông lượng phụ thuộc vào khoảng cách cũng như vào ngôi sao, nên nó không mô tả bản thân ngôi sao. Cái thuộc về ngôi sao là tổng công suất mà nó phát ra dưới dạng ánh sáng, tức **độ trưng** $L$, tính bằng oát. @eq:tel-inverse-square chuyển đại lượng này thành đại lượng kia. Khi đã đo được thông lượng và khoảng cách, độ trưng là
$$ L = 4\pi r^2 F . $$ {#eq:tel-luminosity}
Với Mặt Trời, thông lượng ở khoảng cách trung bình $r = \const[4]{au}$ là $F_\oplus = \qty{1361}{W/m^2}$, nên
$$ L_\odot = 4\pi \times (\const[4]{au})^2 \times \qty{1361}{W/m^2} = \qty{3.83e26}{W} . $$
IAU lấy giá trị danh định $L_\odot = \qty{3.828e26}{W}$ [@prsa2016]. Vậy một thông lượng đo ở Trái Đất và một khoảng cách từ Chương 3 cho ta công suất của một ngôi sao. Chương 6 làm như vậy cho các sao khác, khi đã biết khoảng cách của chúng. Thông lượng của Mặt Trời ở 1 au thường được gọi là hằng số mặt trời, và Chương 7 quay lại với nó.

::: example ex:tel-sun-mars-neptune (Mặt Trời ở Sao Hỏa và ở Sao Hải Vương)
Sao Hỏa quay quanh Mặt Trời ở khoảng cách trung bình $a = \qty{1.524}{au}$, và Sao Hải Vương ở $a = \qty{30.07}{au}$ [@standish1992]. Tìm thông lượng của Mặt Trời ở mỗi hành tinh, và so sánh với $F_\oplus = \qty{1361}{W/m^2}$ ở 1 au.

Theo @eq:tel-inverse-square, thông lượng tỉ lệ với $1/r^2$, và độ trưng triệt tiêu trong tỉ số của hai thông lượng:
$$ F = F_\oplus \left( \frac{\qty{1}{au}}{r} \right)^2 . $$
Ở Sao Hỏa, $F = \qty{1361}{W/m^2} / 1{,}524^2 = \qty{586}{W/m^2}$, bằng 43 phần trăm thông lượng ở Trái Đất. Ở Sao Hải Vương, $F = \qty{1361}{W/m^2} / 30{,}07^2 = \qty{1.505}{W/m^2}$, chừng một phần chín trăm thông lượng ở Trái Đất. Những tấm pin mặt trời cho $\qty{400}{W}$ ở Trái Đất sẽ cho $\qty{172}{W}$ ở Sao Hỏa và $\qty{0.44}{W}$ ở Sao Hải Vương.
:::

@fig:tel-planet-flux cho thấy thông lượng ở cả tám hành tinh. Trên các trục lôgarit, định luật nghịch đảo bình phương là một đường thẳng có hệ số góc $-2$. Mỗi lần khoảng cách tăng 10 lần thì thông lượng giảm 100 lần. Từ Sao Thủy đến Sao Hải Vương, khoảng cách tăng chừng 78 lần, và thông lượng giảm chừng 6000 lần. Các vạch cho thấy thông lượng thay đổi thế nào dọc theo mỗi quỹ đạo; vạch của Sao Thủy dài nhất (@exr:tel-mercury). Trái Đất nhận được ánh sáng Mặt Trời vào tháng 1 nhiều hơn tháng 7 là 7 phần trăm, như Chương 1 đã tìm ra (@fig:sky-sun-distance).

::: figure fig:tel-planet-flux {fig=a1-04-planet-flux width=0.8}
Thông lượng của Mặt Trời ở tám hành tinh theo khoảng cách đến Mặt Trời, trên các trục lôgarit. Đường thẳng là @eq:tel-inverse-square đi qua $\qty{1361}{W/m^2}$ ở 1 au. Mỗi hành tinh nằm ở khoảng cách trung bình của nó, với một vạch từ điểm cận nhật đến điểm viễn nhật; các quỹ đạo lấy từ JPL [@standish1992].
:::

## Trở lại phần Dự đoán

Một đèn nhỏ trong phòng tối là một nguồn điểm, nên số đọc của điện thoại giảm theo $1/r^2$. Từ $\qty{100}{lx}$ ở 1 m, nó giảm còn $100/2^2 = 25$ lx ở 2 m và $100/3^2 = 11{,}1$ lx ở 3 m, @fig:tel-lamp-model. Nếu ánh sáng giảm theo $1/r$, điện thoại sẽ đọc 50 lx và 33 lx.

::: figure fig:tel-lamp-model {fig=a1-04-lamp-model width=0.8}
Mô hình các số đọc của phần Dự đoán, cho một đèn nhỏ trong phòng tối có tường đen. Đường liền giảm theo $1/r^2$, từ 100 lx ở 1 m xuống 25 lx ở 2 m và 11,1 lx ở 3 m. Đường nét đứt giảm theo $1/r$. Đây là mô hình, không phải số đo.
:::

Nhưng một căn phòng thật thêm ánh sáng vào, vì tường phản xạ một phần ánh sáng. Vậy các số đọc ở xa cao hơn mô hình, và tường trắng thêm nhiều hơn tường tối. Một đèn có chụp hay có gương phản xạ không sáng như nhau theo mọi hướng. Một đèn lớn ở gần điện thoại không phải là một điểm. Để kiểm tra định luật nghịch đảo bình phương ở nhà, hãy giữ điện thoại ở xa đèn ít nhất gấp mười lần bề rộng của đèn.

::: check chk:tel-flux-and-luminosity
1. Một hành tinh của một ngôi sao khác nhận được $\qty{100}{W/m^2}$ từ ngôi sao đó, và ngôi sao có độ trưng bằng Mặt Trời. Hành tinh cách ngôi sao của nó bao xa, theo đơn vị thiên văn?
2. Một ngôi sao giống Mặt Trời ở xa ta gấp một triệu lần Mặt Trời. Nó cho thông lượng bao nhiêu ở Trái Đất?
3. Một điện thoại đọc $\qty{40}{lx}$ ở cách một đèn nhỏ $\qty{1.5}{m}$ trong phòng tối. Nó đọc bao nhiêu ở $\qty{3.0}{m}$?
4. Một bóng đèn huỳnh quang dài $\qty{1.2}{m}$ treo cao $\qty{30}{cm}$ trên một cái bàn. Vì sao @eq:tel-inverse-square không đúng ở đó? Ở gần một bóng đèn dài, ánh sáng giảm theo khoảng cách như thế nào?
:::
