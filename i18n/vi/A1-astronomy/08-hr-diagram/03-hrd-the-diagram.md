---
title: Biểu đồ Hertzsprung-Russell
source: content/A1-astronomy/08-hr-diagram/03-hrd-the-diagram.md
source_hash: "25fbef8d"
translator: agent:m1ch12
reviewed_by: ""
---

Giờ đây mỗi ngôi sao mang hai con số mà ta đo được mà không cần nhìn thấy đĩa của nó. Thị sai và cấp sao cho độ trưng của nó, như trong @ex:hrd-betelgeuse-luminosity, còn chỉ số màu hay phổ cho nhiệt độ bề mặt của nó. Hai con số cho mỗi ngôi sao gợi ý một đồ thị, mỗi trục một con số. Mục này vẽ đồ thị ấy và đọc nó: sao nào phổ biến, sao nào hiếm, và mỗi sao lớn đến đâu.

## Hai con số trên hai trục

Năm 1913, nhà thiên văn người Mỹ Henry Norris Russell vẽ độ trưng của các ngôi sao theo loại quang phổ của chúng. Nhà thiên văn người Đan Mạch Ejnar Hertzsprung đã làm một nghiên cứu tương tự vào năm 1911, một cách độc lập [@fraknoi2022, Section 18.4]. Cả hai tìm thấy cùng một khuôn mẫu, và Russell in đồ thị của ông trên tạp chí Nature năm 1914 [@russell1914].

**Biểu đồ Hertzsprung-Russell**, hay biểu đồ HR, là đồ thị độ trưng của các ngôi sao theo nhiệt độ bề mặt của chúng. Mỗi trục có thể mang nhiều dạng. Theo chiều dọc là độ trưng, cấp sao tuyệt đối $M_V$ hay $M_G$, hoặc cấp sao tuyệt đối toàn phần $M_\mathrm{bol}$. Theo chiều ngang là nhiệt độ hiệu dụng, loại quang phổ hoặc một chỉ số màu. Hai thói quen có từ đồ thị của Russell và vẫn còn giữ. Nhiệt độ tăng về bên trái, theo thứ tự O B A F G K M của @sec:hrd-spectral-classes. Các sao sáng nằm ở trên, nên thang cấp sao chạy xuống dưới, từ số lớn ở dưới đến số nhỏ ở trên.

@fig:hrd-russell là một biểu đồ theo cách của Russell, cấp sao tuyệt đối theo loại quang phổ, gộp hai nhóm sao. Các chấm đặc là các sao trong vòng $\qty{10}{pc}$ quanh Mặt Trời, tất cả các sao của một thể tích nhỏ [@reyle2021]. Các vòng tròn rỗng là các sao sáng nhất bầu trời, cùng các sao của chòm Lạp Hộ và chòm Bắc Đẩu, lấy từ Hipparcos [@vanleeuwen2007].

::: figure fig:hrd-russell {fig=a1-08-russell width=0.8}
Cấp sao tuyệt đối $M_V$ theo loại quang phổ, theo cách của Russell [@russell1914]. Chấm đặc: 237 sao trong vòng $\qty{10}{pc}$ quanh Mặt Trời [@reyle2021] có cấp sao $V$ và loại quang phổ từ O đến M. Vòng tròn rỗng: 34 sao sáng của bầu trời, của chòm Lạp Hộ và của chòm Bắc Đẩu, với loại quang phổ và thị sai của Hipparcos [@vanleeuwen2007]. $M_V$ được tính từ $V$ và thị sai, không hiệu chỉnh bụi. Đường liền là dãy chính của các sao lùn trung bình [@pecaut2013]. Ngôi sao sáng nhất trên đồ thị là Alnilam, với $M_V = -7{,}2$.
:::

Hai nhóm trông khác nhau. Trong 237 sao gần, 172 sao thuộc loại M, và tất cả các sao này đều mờ hơn $M_V = 8$. Trong cả 237 sao, 226 sao nằm trong khoảng 2 cấp quanh đường liền, nên các sao gần tạo thành một dải hẹp. Các sao sáng trải xa lên phía trên dải ấy. Sao sáng nhất, Alnilam ở thắt lưng chòm Lạp Hộ, phát ra ánh sáng trong $V$ khoảng 65 000 lần Mặt Trời.

Vì sao hai nhóm khác nhau? Các sao gần là một cuộc điều tra toàn bộ: mọi ngôi sao trong một quả cầu nhỏ, mờ hay không. Một sao sáng trên bầu trời là một mẫu khác. Một ngôi sao có độ trưng lớn trông sáng từ xa, nên nó lọt vào danh sách từ một thể tích khổng lồ. Vì vậy các sao sáng trên bầu trời phần lớn là những sao hiếm, có độ trưng lớn, nhìn thấy qua hàng trăm parsec. Muốn biết sao nào phổ biến, hãy đếm mọi ngôi sao trong một thể tích, còn muốn thấy những loại hiếm, hãy nhìn ra xa.

## Dãy chính và phần còn lại

@fig:hrd-gaia-100pc đếm các sao trong một thể tích lớn hơn một nghìn lần, quả cầu bán kính $\qty{100}{pc}$ quanh Mặt Trời. Gaia đo thị sai, cấp sao $G$ và chỉ số màu $G_\mathrm{BP} - G_\mathrm{RP}$ của từng ngôi sao (@sec:hrd-colour-temperature). Biểu đồ chứa 227 629 sao có số đo tốt [@vallenari2023; @babusiaux2018], nên nó cho thấy mật độ sao, chứ không phải từng chấm riêng. Ba nhóm nổi bật lên.

**Dãy chính** là dải của biểu đồ HR đi từ các sao nóng, có độ trưng lớn ở phía trên bên trái xuống các sao lạnh, mờ. Khoảng 94 phần trăm số sao của @fig:hrd-gaia-100pc nằm trên đó, trong đó có Mặt Trời. Một sao G2 V có $G_\mathrm{BP} - G_\mathrm{RP} = 0{,}82$ và $M_G = 4{,}64$ [@pecaut2013], ở giữa dải. Dãy chính có phải là con đường mà một ngôi sao đi theo khi già đi không? Không phải. Các sao trên đó khác nhau về khối lượng, từ các sao nhẹ ở phía dưới bên phải đến các sao nặng ở phía trên bên trái [@fraknoi2022, Section 18.4]. Phần còn lại của chương này cho thấy khối lượng quyết định vị trí như thế nào.

**Sao khổng lồ** là một ngôi sao có độ trưng lớn hơn nhiều so với một sao dãy chính cùng nhiệt độ, nên nó nằm phía trên dãy chính. Các sao khổng lồ của @fig:hrd-gaia-100pc nằm ở phía trên bên phải, lạnh và có độ trưng lớn, với một cụm dày gần $G_\mathrm{BP} - G_\mathrm{RP} = 1{,}2$ và $M_G = 0{,}5$. Chúng chiếm chưa tới 1 phần trăm số sao trong vòng $\qty{100}{pc}$. Các sao siêu khổng lồ, lớp độ trưng I của @sec:hrd-spectral-classes, còn nằm cao hơn nữa. Chúng hiếm đến mức quả cầu $\qty{100}{pc}$ gần như không có sao nào, nhưng Rigel và Betelgeuse trong @fig:hrd-russell là hai trong số đó.

Nhóm thứ ba nằm ở phía dưới bên trái, bên dưới dãy chính. Ở cùng cấp sao, chúng xanh hơn nhiều so với các sao dãy chính, tức là nóng hơn nhiều. Vậy mà trong dải $G$ chúng mờ hơn Mặt Trời khoảng một trăm đến mười nghìn lần. Đó là các sao lùn trắng, chiếm từ 5 đến 6 phần trăm số sao của hình. Chương 9 giải thích chúng là gì, còn ở đây ta chỉ hỏi chúng phải lớn đến đâu.

Các tỉ lệ này gần với tỉ lệ của một cuộc điều tra lớn hơn [@fraknoi2022, Section 18.4]. Nó cho 90 phần trăm số sao nằm trên dãy chính, khoảng 10 phần trăm là sao lùn trắng và dưới 1 phần trăm là sao khổng lồ. Các con số chính xác phụ thuộc vào chỗ vạch ranh giới giữa các nhóm và vào việc một cuộc khảo sát thấy được những sao mờ nào. Ngôi sao phổ biến gần Mặt Trời là một sao lùn dãy chính lạnh và mờ, chứ không phải một ngôi sao như Sirius hay Rigel.

## Các đường cùng bán kính

Biểu đồ còn cho biết kích thước của một ngôi sao. Theo @eq:str-luminosity-radius, $L = 4 \pi R^2 \sigma T_\mathrm{eff}^4$. Chia cho cùng định luật ấy viết cho Mặt Trời, các hằng số triệt tiêu:
$$ \frac{R}{R_\odot} = \sqrt{\frac{L}{L_\odot}} \left( \frac{T_\odot}{T_\mathrm{eff}} \right)^2 , $$ {#eq:hrd-radius}
với $T_\odot = \qty{5772}{K}$, nhiệt độ hiệu dụng của Mặt Trời (@eq:str-teff). Ở cùng một nhiệt độ, một ngôi sao có độ trưng lớn hơn một trăm lần thì lớn hơn mười lần. Ở cùng một độ trưng, một ngôi sao nóng gấp đôi thì nhỏ hơn bốn lần.

Lấy lôgarit của $L/L_\odot = (R/R_\odot)^2 (T_\mathrm{eff}/T_\odot)^4$:
$$ \log_{10} \frac{L}{L_\odot} = 2 \log_{10} \frac{R}{R_\odot} + 4 \log_{10} \frac{T_\mathrm{eff}}{T_\odot} . $$
Trên một biểu đồ $\log L$ theo $\log T_\mathrm{eff}$, mọi ngôi sao cùng một bán kính nằm trên một đường thẳng. Mỗi bước gấp 10 lần về bán kính đẩy đường ấy lên 2 đơn vị trong $\log L$. @fig:hrd-radius-lines vẽ các đường này từ $0{,}001$ đến $1000\,R_\odot$.

::: figure fig:hrd-radius-lines {fig=a1-08-radius-lines width=0.8 interactive=hrd-diagram}
Độ trưng theo nhiệt độ hiệu dụng, cả hai trên thang lôgarit, với nhiệt độ tăng về bên trái. Các đường xám nối các điểm cùng bán kính theo @eq:hrd-radius, từ $0{,}001$ đến $1000\,R_\odot$. Các chấm được nối là các sao lùn trung bình của dãy chính [@pecaut2013]. Các sao có tên là Mặt Trời, Sirius A và B [@bond2017], Rigel [@przybilla2006] và Betelgeuse, với độ trưng của @ex:hrd-betelgeuse-luminosity và nhiệt độ của [@levesque2005].
:::

Hình này xếp các sao theo kích thước chỉ bằng một cái nhìn. Dãy chính cắt các đường bán kính một cách chậm rãi: các sao của nó có bán kính từ khoảng một phần mười đến khoảng mười lần bán kính Mặt Trời. Các sao ở phía trên bên phải thì lớn, còn các sao ở phía dưới bên trái thì nhỏ, do đó có tên của các nhóm: sao khổng lồ và sao lùn.

::: example ex:hrd-betelgeuse-radius (Bán kính của Betelgeuse)
@ex:hrd-betelgeuse-luminosity cho Betelgeuse $L = 1{,}05 \times 10^5 L_\odot$, và phổ của nó cho $T_\mathrm{eff} = \qty{3650}{K}$ [@levesque2005]. Tìm bán kính của nó theo bán kính Mặt Trời và theo đơn vị thiên văn.

Theo @eq:hrd-radius,
$$ \frac{R}{R_\odot} = \sqrt{1.05 \times 10^5} \left( \frac{\qty{5772}{K}}{\qty{3650}{K}} \right)^2 = 324.0 \times 2.501 = 810 . $$
Với $R_\odot = \const{R_sun}$ và $\qty{1}{au} = \const{au}$, một bán kính Mặt Trời bằng $\qty{0.004651}{au}$, nên $R = 810 \times \qty{0.004651}{au} = \qty{3.77}{au}$. Đặt ở tâm Hệ Mặt Trời, Betelgeuse sẽ nuốt trọn quỹ đạo của Sao Thủy, Sao Kim, Trái Đất và Sao Hỏa.

Mô hình của Joyce và cộng sự, khớp với dao động và kích thước góc đo được, cho $764^{+116}_{-62}\,R_\odot$ [@joyce2020]. Giá trị của ta nằm trong khoảng ấy, và sai số của chính nó chủ yếu đến từ khoảng cách. Khoảng từ 153 đến $\qty{195}{pc}$ làm $L$ thay đổi theo $d^2$, nên $R$ thay đổi theo $d$: từ 740 đến $940\,R_\odot$.
:::

::: example ex:hrd-sirius-b-radius (Bán kính của Sirius B)
Sirius B, ngôi sao đồng hành mờ của Sirius, có $T_\mathrm{eff} = \qty{25369}{K}$ và $L = 0{,}02448\,L_\odot$ [@bond2017]. Tìm bán kính của nó theo bán kính Mặt Trời, theo kilômét và theo bán kính Trái Đất.

Theo @eq:hrd-radius,
$$ \frac{R}{R_\odot} = \sqrt{0.02448} \left( \frac{\qty{5772}{K}}{\qty{25369}{K}} \right)^2 = 0.1565 \times 0.05177 = 0.00810 . $$
Bond và cộng sự tìm được $0{,}008098\,R_\odot$ từ cùng dữ liệu [@bond2017]. Với $R_\odot = \const{R_sun}$, bán kính là $0{,}00810 \, R_\odot = \qty{5640}{km}$. Trái Đất có bán kính trung bình $\bar{R}_\oplus = \const{R_E_mean}$, nên Sirius B lớn bằng 0,88 lần Trái Đất.

Ngôi sao này nóng hơn Mặt Trời bốn lần, nên mỗi mét vuông của nó phát công suất lớn hơn $4{,}4^4 \approx 370$ lần. Vậy mà nó chỉ phát 2,4 phần trăm công suất của Mặt Trời, nên diện tích của nó phải nhỏ hơn khoảng 15 000 lần. Bond và cộng sự còn cân nó được $1{,}018\,M_\odot$ [@bond2017]: khối lượng của Mặt Trời trong một quả cầu cỡ Trái Đất.
:::

@fig:hrd-to-scale vẽ các ngôi sao này theo đúng tỉ lệ. Sirius B nhỏ hơn Trái Đất một chút. Sirius A, một sao dãy chính, rộng gấp 1,7 lần Mặt Trời. Betelgeuse sẽ vươn quá quỹ đạo của Sao Hỏa. Cùng một định luật, @eq:str-luminosity-radius, cho cả ba kích thước, và chỉ có vị trí của mỗi ngôi sao trên biểu đồ là khác nhau.

::: figure fig:hrd-to-scale {fig=a1-08-to-scale width=1}
Ba ngôi sao theo đúng tỉ lệ, mỗi ô có thước tỉ lệ riêng. (a) Sirius B, bán kính $0{,}008098\,R_\odot$ [@bond2017], bên cạnh Trái Đất. (b) Sirius A, bán kính $1{,}714\,R_\odot$ [@bond2017], bên cạnh Mặt Trời. (c) Betelgeuse, bán kính $764\,R_\odot$ [@joyce2020], với Mặt Trời là một chấm ở tâm, cùng quỹ đạo của Trái Đất, Sao Hỏa và Sao Mộc.
:::

::: check chk:hrd-the-diagram
1. Trên biểu đồ HR, bạn tìm một ngôi sao lạnh và có độ trưng lớn ở đâu? Một ngôi sao nóng và mờ ở đâu?
2. Vì sao phần lớn các sao sáng nhất trên bầu trời đêm là sao có độ trưng lớn, dù những sao như vậy hiếm?
3. Hai ngôi sao có cùng nhiệt độ, và một sao có độ trưng lớn hơn 400 lần. Bán kính của nó lớn hơn bao nhiêu lần?
4. Một ngôi sao có $T_\mathrm{eff} = \qty{11544}{K}$ và $L = 4 \times 10^{-4}\,L_\odot$. Tìm bán kính của nó. Nó nằm trong nhóm nào của biểu đồ?
:::
