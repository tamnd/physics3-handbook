---
title: Các vạch của Mặt Trời
source: content/A1-astronomy/05-spectra/04-spc-sun-lines.md
source_hash: "06fd11c7"
translator: agent:m1ch12
reviewed_by: ""
---

Mặt Trời được làm từ gì? Không ai lấy được mẫu của Mặt Trời, nhưng ánh sáng của nó mang theo câu trả lời. Trải ánh sáng ấy ra bằng một kính quang phổ tốt, ta thấy hàng nghìn vạch tối cắt ngang dải màu liên tục. Theo định luật thứ ba của Kirchhoff (@sec:spc-lines), chúng tạo thành quang phổ hấp thụ. Khí ở các lớp ngoài nguội hơn các lớp bên dưới, nên nó lấy đi đúng những bước sóng của các nguyên tử trong nó. Vì thế các vạch cho ta biết ở đó có những nguyên tử nào. Mục này theo các vạch từ lúc chúng được tìm ra, qua một nguyên tố mới, đến thành phần của Mặt Trời. Đừng bao giờ nhìn vào Mặt Trời, bằng mắt thường hay qua bất kì dụng cụ nào: các quang phổ ở đây lấy từ một atlas quang phổ làm bằng kính thiên văn.

## Các vạch Fraunhofer

Năm 1802, William Wollaston nhìn ánh sáng Mặt Trời qua một khe hẹp và một lăng kính. Ông thấy vài vạch tối cắt ngang quang phổ và cho rằng đó là ranh giới giữa các màu [@wollaston1802]. Năm 1814, Joseph Fraunhofer, thợ làm thấu kính ở München, tìm lại các vạch ấy với lăng kính tốt hơn và một kính thiên văn nhỏ. Ông vẽ bản đồ hơn 500 vạch, và đặt cho những vạch mạnh nhất các chữ cái từ A đến H, đi từ đỏ sang tím [@fraunhofer1817]. Người làm thấu kính cần những mốc màu cố định, và các vạch cho ông đúng những mốc đó. Nhờ chúng, ông đo được mỗi loại thuỷ tinh làm lệch từng màu nhiều hay ít.

Ngày nay, mỗi vạch tối trong quang phổ Mặt Trời được gọi là **vạch Fraunhofer**. @fig:spc-fraunhofer-solar cho thấy phần nhìn thấy của quang phổ lấy từ một atlas hiện đại, đo ở Kitt Peak với năng suất phân giải hơn 300 000 [@kurucz2005]. Các chữ cái của Fraunhofer vẫn đánh dấu những vạch mạnh nhất, và giờ ta biết mỗi vạch từ đâu mà có. C, F và h là các vạch Balmer H$\alpha$, H$\beta$ và H$\delta$ của hiđrô. D là natri, E là sắt, b là magie, còn H và K là canxi đã mất một electron, Ca II [@kramida2026].

::: figure fig:spc-fraunhofer-solar {fig=a1-05-fraunhofer-solar width=1}
Quang phổ của Mặt Trời nhìn như một ngôi sao, từ $\qty{380}{nm}$ đến $\qty{700}{nm}$ trên hai hàng, lấy từ atlas Kitt Peak [@kurucz2005]. Thông lượng được chia cho phổ nền liên tục, để mức không có vạch là 1. Thông lượng cũng được lấy trung bình trên từng bước $\qty{0.05}{nm}$, nên các vạch hẹp nhất trông nông hơn thực tế. Bước sóng tính trong không khí. Các chữ cái đánh dấu những vạch mạnh nhất, đặt ở bước sóng của chúng trong Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Dải B do oxi trong không khí của Trái Đất gây ra.
:::

Nhưng không phải vạch tối nào cũng đến từ Mặt Trời. Ánh sáng Mặt Trời phải đi qua không khí của Trái Đất rồi mới tới kính quang phổ trên mặt đất. Trên đường đi, oxi và hơi nước trong không khí thêm vào các vạch của riêng chúng. Các vạch A và B của Fraunhofer chính là những dải như thế, do oxi trong không khí gây ra. Atlas đã chia để loại đi phần lớn các vạch của không khí, nhưng dải B vẫn còn lại [@kurucz2005].

Vạch tối cũng không đen hẳn. Ở lõi các vạch D, H và K, thông lượng xuống dưới 0,08 của phổ nền liên tục, còn ở H$\alpha$ chỉ xuống đến 0,18 [@kurucz2005]. Vậy sao các vạch trông lại tối? Các nguyên tử ở lớp ngoài hấp thụ photon của vạch mình, rồi phát chúng ra lại theo mọi hướng. Vì thế ít photon hơn tiếp tục đi về phía Trái Đất, và vạch trông tối bên cạnh những vùng sáng hai bên.

## Các vạch D của natri

Làm sao ta biết vạch D là của natri? Một kính quang phổ tốt cho thấy D thật ra là cặp vạch sát nhau, D1 ở $\qty{589.592}{nm}$ và D2 ở $\qty{588.995}{nm}$ trong không khí [@kramida2026]. Đó là các vạch vàng của natri trong ngọn lửa Bunsen. Đó cũng là các vạch mà Kirchhoff đã làm tối thêm bằng ngọn lửa của ông. Vậy trong Mặt Trời có natri. Lập luận như thế cho từng vạch, người ta tìm thấy trong Mặt Trời cả sắt, magie, canxi và nhiều nguyên tố khác có trên Trái Đất.

::: example ex:spc-sodium-photon (Năng lượng của một photon của vạch D)
Tìm năng lượng của một photon của vạch D2 của natri, $\lambda_\mathrm{air} = \qty{588.995}{nm}$, theo jun và theo electronvôn.

@eq:spc-photon-energy cần bước sóng trong chân không. Không khí ở bước sóng này có chiết suất 1,000277, nên bước sóng trong chân không dài hơn theo đúng hệ số này:
$$ \lambda_\mathrm{vac} = 1.000277 \times \qty{588.995}{nm} = \qty{589.158}{nm} . $$
Khi đó
$$ E = \frac{hc}{\lambda_\mathrm{vac}} = \frac{\const[4]{h} \times \const[4]{c}}{\qty{589.158e-9}{m}} = \qty{3.372e-19}{J} . $$
Một electronvôn là $\qty{1.602e-19}{J}$, nên $E = \qty{2.10}{eV}$. Vạch D1 cũng cho $\qty{2.10}{eV}$: các mức trên của hai vạch chỉ chênh nhau $\qty{0.002}{eV}$.
:::

## Heli

Các vạch của Mặt Trời còn cho thấy một nguyên tố mà khi đó chưa ai tìm thấy trên Trái Đất. Ngày 18 tháng 8 năm 1868, một lần nhật thực toàn phần đi qua Ấn Độ. Ở Guntoor, Jules Janssen hướng kính quang phổ vào các tai lửa, những đám mây khí đỏ ở mép Mặt Trời hiện ra lúc nhật thực. Ông thấy các vạch sáng, tức quang phổ phát xạ của một khí loãng nóng. Hôm sau, ông nhận ra mình có thể thấy chúng mà không cần nhật thực [@launay2021]. Ở Anh, Norman Lockyer tự mình tìm ra cùng phương pháp ấy. Ngày 20 tháng 10 năm 1868, ông thấy các vạch sáng của một tai lửa giữa ban ngày [@lockyer1868].

Một trong các vạch sáng có màu vàng. Nó nằm gần các vạch D nhưng không trùng với vạch nào trong hai vạch ấy. Người ta đặt tên nó là D3, và bước sóng của nó là $\qty{587.562}{nm}$ trong không khí [@kramida2026]. Nguyên tố nào cho vạch này? Không nguyên tố nào đã biết trên Trái Đất có vạch ở đó. Vì thế Lockyer đi đến ý nghĩ rằng vạch này thuộc về một nguyên tố chưa tìm thấy trên Trái Đất. Cái tên heli, từ chữ Hy Lạp *helios* nghĩa là Mặt Trời, dần được dùng [@jensen2004]. Chính chất khí ấy xuất hiện năm 1895, khi William Ramsay giải phóng nó từ khoáng vật cleveit. Quang phổ của nó có vạch D3 (@fig:spc-sodium-helium): heli đã có mặt trên Trái Đất [@ramsay1895].

::: figure fig:spc-sodium-helium {fig=a1-05-sodium-helium width=1}
Vạch heli năm 1868 bên cạnh các vạch D của natri. Trên: quang phổ của Mặt Trời từ $\qty{587}{nm}$ đến $\qty{590}{nm}$ trong không khí, lấy từ atlas Kitt Peak, theo từng bước $\qty{0.01}{nm}$ [@kurucz2005]. Các vạch D2 và D1 của natri tối, với lõi thấp hơn nhiều so với phổ nền liên tục. Ở chỗ của D3 (nét đứt), thông lượng của đĩa Mặt Trời vẫn ở gần mức phổ nền liên tục. Dưới: các vạch sáng đo trong phòng thí nghiệm, D2 và D1 của natri, và heli ở $\qty{587.562}{nm}$ [@kramida2026], vạch mà Janssen và Lockyer thấy sáng trong các tai lửa.
:::

Nhưng vì sao heli được tìm thấy qua các vạch sáng của tai lửa, chứ không qua các vạch tối của đĩa Mặt Trời? @fig:spc-sodium-helium cho thấy lí do. Trên đĩa Mặt Trời, thông lượng ở D3 vẫn trên 0,95 của phổ nền liên tục, nên ở đó không có vạch tối nào. Mức dưới của D3 nằm cao hơn trạng thái cơ bản của heli khoảng $\qty{21}{eV}$ [@kramida2026]. Ở các lớp ngoài của Mặt Trời, khoảng $\qty{5800}{K}$, gần như không nguyên tử heli nào được kích thích lên cao như thế. Do đó gần như không nguyên tử nào hấp thụ được D3. Khí của các tai lửa nóng hơn, và ở đó vạch hiện ra.

## Mặt Trời được làm từ gì

Các vạch cho biết những nguyên tố nào có trong khí của Mặt Trời. Nhưng mỗi nguyên tố có bao nhiêu? Câu hỏi này khó hơn, vì vạch mạnh chưa chắc đã có nhiều nguyên tử. Độ sâu của vạch phụ thuộc vào số nguyên tử, nhưng cũng phụ thuộc vào nhiệt độ và mật độ. Hai đại lượng này quyết định có bao nhiêu nguyên tử nằm ở mức dưới của vạch. Heli là trường hợp cực đoan. Vì vậy các nhà thiên văn tính mô hình các lớp ngoài của Mặt Trời, rồi khớp các vạch của mô hình với các vạch đo được, từng vạch một.

Các nhà thiên văn cho câu trả lời dưới dạng tỉ lệ khối lượng. Tỉ lệ khối lượng của một nguyên tố là phần khối lượng của vật do nguyên tố đó đóng góp. Họ viết $X$ cho hiđrô, $Y$ cho heli và $Z$ cho tất cả các nguyên tố nặng hơn gộp lại, sao cho $X + Y + Z = 1$. Với các lớp ngoài của Mặt Trời ngày nay, Asplund, Amarsi và Grevesse cho $X = 0{,}7438$, $Y = 0{,}2423$ và $Z = 0{,}0139$ [@asplund2021]. Heli không có vạch trong ánh sáng của đĩa, nên $Y$ lấy từ nhật chấn học, ngành nghiên cứu các sóng âm đi xuyên qua Mặt Trời [@asplund2021]. @fig:spc-sun-makeup cho thấy mười nguyên tố chiếm phần lớn nhất.

::: figure fig:spc-sun-makeup {fig=a1-05-sun-makeup width=0.8}
Thành phần theo khối lượng của các lớp ngoài của Mặt Trời, với mười nguyên tố có tỉ lệ khối lượng lớn nhất, theo thang logarit [@asplund2021]. Hiđrô và heli là các tỉ lệ khối lượng $X$ và $Y$ của bài báo. Với các nguyên tố khác, tỉ lệ khối lượng được tính từ độ phổ biến theo số nguyên tử của chúng. Các thanh sai số là độ bất định của bài báo. Mười nguyên tố gộp lại chiếm 99,97 phần trăm khối lượng.
:::

Gần ba phần tư khối lượng là hiđrô, và gần một phần tư là heli. Oxi đứng thứ ba với 0,6 phần trăm khối lượng, sau đó đến cacbon, neon và sắt. Mọi nguyên tố không phải hiđrô hay heli gộp lại chỉ chiếm 1,4 phần trăm. Các giá trị này đúng cho các lớp ngoài. Trong lõi, Mặt Trời biến hiđrô thành heli, nên lõi chứa nhiều heli hơn bề mặt.

::: check chk:spc-sun-lines
1. Những nguyên tố nào cho các vạch Fraunhofer C, F và D?
2. Vì sao dải B không cho ta biết gì về khí của Mặt Trời?
3. Một photon của vạch D2 mang $\qty{2.10}{eV}$. Tìm năng lượng của một photon của vạch heli D3, ở $\qty{587.562}{nm}$ trong không khí.
4. Vì sao heli có tên của nó khoảng 27 năm trước khi có người tìm thấy nó trên Trái Đất?
5. Phần khối lượng của Mặt Trời không phải hiđrô cũng không phải heli là bao nhiêu? Nguyên tố nào chiếm phần lớn nhất trong đó?
:::
