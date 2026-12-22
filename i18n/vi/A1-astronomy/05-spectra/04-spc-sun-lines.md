---
title: Các vạch của Mặt Trời
source: content/A1-astronomy/05-spectra/04-spc-sun-lines.md
source_hash: "36e6be77"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy trải ánh sáng Mặt Trời bằng một kính quang phổ tốt, và dải màu liên tục bị cắt ngang bởi hàng nghìn vạch tối. Theo định luật thứ ba của Kirchhoff (@sec:spc-lines), chúng tạo thành một quang phổ hấp thụ. Khí của các lớp ngoài của Mặt Trời, nguội hơn các lớp bên dưới, lấy đi các bước sóng của chính các nguyên tử của nó. Mục này đọc các vạch đó: ai đã tìm ra chúng, chúng cho thấy những nguyên tố nào, chúng dẫn tới một nguyên tố mới ra sao, và Mặt Trời được làm từ gì. Đừng bao giờ nhìn vào Mặt Trời, bằng mắt thường hay qua bất kì dụng cụ nào: các quang phổ ở đây lấy từ một atlas quang phổ làm bằng kính thiên văn.

## Các vạch Fraunhofer

Năm 1802, William Wollaston nhìn ánh sáng Mặt Trời qua một khe hẹp và một lăng kính, và thấy vài vạch tối cắt ngang quang phổ. Ông cho rằng đó là ranh giới giữa các màu [@wollaston1802]. Joseph Fraunhofer, một thợ làm thấu kính ở München, tìm lại các vạch đó năm 1814 với một lăng kính tốt hơn và một kính thiên văn nhỏ. Ông lập bản đồ của hơn 500 vạch, và đặt cho những vạch mạnh nhất các chữ cái từ A đến H, từ đỏ đến tím [@fraunhofer1817]. Ông dùng các vạch làm những mốc màu cố định, để đo mỗi loại thuỷ tinh làm lệch mỗi màu nhiều đến đâu.

Mỗi vạch tối của quang phổ Mặt Trời là một **vạch Fraunhofer**. @fig:spc-fraunhofer-solar cho thấy phần nhìn thấy của quang phổ lấy từ một atlas hiện đại, đo ở Kitt Peak với năng suất phân giải hơn 300 000 [@kurucz2005]. Các chữ cái còn dùng đến nay đánh dấu những vạch mạnh nhất. C, F và h là các vạch Balmer H$\alpha$, H$\beta$ và H$\delta$ của hiđrô. D là natri, E là sắt, b là magie, còn H và K là canxi đã mất một electron, Ca II [@kramida2026].

::: figure fig:spc-fraunhofer-solar {fig=a1-05-fraunhofer-solar width=1}
Quang phổ của Mặt Trời nhìn như một ngôi sao, từ $\qty{380}{nm}$ đến $\qty{700}{nm}$ trên hai hàng, lấy từ atlas Kitt Peak [@kurucz2005]. Thông lượng được chia cho phổ nền liên tục, để 1 là mức không có vạch, và được lấy trung bình trên từng bước $\qty{0.05}{nm}$, điều này làm các vạch hẹp nhất trông nông hơn thực tế. Bước sóng tính trong không khí. Các chữ cái đánh dấu những vạch mạnh nhất, ở bước sóng của chúng trong Cơ sở dữ liệu Phổ nguyên tử của NIST [@kramida2026]. Dải B do oxi trong không khí của Trái Đất gây ra.
:::

Không phải vạch tối nào cũng đến từ Mặt Trời. Ánh sáng Mặt Trời đi qua không khí của Trái Đất trước khi tới một kính quang phổ trên mặt đất, và oxi cùng hơi nước trong không khí thêm vào các vạch của riêng chúng. Các vạch A và B của Fraunhofer là những dải của oxi trong không khí. Atlas đã dùng phép chia để loại đi phần lớn các vạch của không khí, nhưng dải B vẫn còn trong đó [@kurucz2005].

Một vạch tối không phải là màu đen. Ở lõi của các vạch D, H và K, thông lượng xuống dưới 0,08 của phổ nền liên tục, và ở H$\alpha$ xuống 0,18 [@kurucz2005]. Các nguyên tử của các lớp ngoài hấp thụ các photon của vạch của chúng, rồi phát chúng ra lại theo mọi hướng. Ít photon hơn tiếp tục đi về phía Trái Đất, và vạch trông tối so với các vùng sáng bên cạnh.

## Các vạch D của natri

Vạch D của Fraunhofer là một cặp vạch sát nhau, D1 ở $\qty{589.592}{nm}$ và D2 ở $\qty{588.995}{nm}$ trong không khí [@kramida2026]. Đó là các vạch vàng của natri trong ngọn lửa của Bunsen, và là các vạch mà Kirchhoff đã làm tối hơn bằng ngọn lửa của ông. Vậy trong Mặt Trời có natri. Cùng lập luận đó, áp dụng cho từng vạch một, cho thấy sắt, magie, canxi và nhiều nguyên tố khác của Trái Đất có trong Mặt Trời.

::: example ex:spc-sodium-photon (Năng lượng của một photon của vạch D)
Tìm năng lượng của một photon của vạch D2 của natri, $\lambda_\mathrm{air} = \qty{588.995}{nm}$, theo jun và theo electronvôn.

@eq:spc-photon-energy cần bước sóng trong chân không. Không khí ở bước sóng này có chiết suất 1,000277, nên bước sóng trong chân không dài hơn theo đúng hệ số này:
$$ \lambda_\mathrm{vac} = 1.000277 \times \qty{588.995}{nm} = \qty{589.158}{nm} . $$
Khi đó
$$ E = \frac{hc}{\lambda_\mathrm{vac}} = \frac{\const[4]{h} \times \const[4]{c}}{\qty{589.158e-9}{m}} = \qty{3.372e-19}{J} . $$
Một electronvôn là $\qty{1.602e-19}{J}$, nên $E = \qty{2.10}{eV}$. Vạch D1 cũng cho $\qty{2.10}{eV}$: các mức trên của hai vạch chỉ chênh nhau $\qty{0.002}{eV}$.
:::

## Heli

Ngày 18 tháng 8 năm 1868, một lần nhật thực toàn phần đi qua Ấn Độ. Ở Guntoor, Jules Janssen hướng một kính quang phổ vào các tai lửa, những đám mây khí đỏ hiện ra ở mép Mặt Trời trong lúc nhật thực. Ông thấy các vạch sáng, quang phổ phát xạ của một khí loãng nóng, và ngày hôm sau ông nhận ra rằng mình có thể thấy chúng mà không cần nhật thực [@launay2021]. Norman Lockyer ở Anh tự mình tìm ra cùng phương pháp đó. Ngày 20 tháng 10 năm 1868, ông thấy các vạch sáng của một tai lửa giữa ban ngày [@lockyer1868].

Một trong các vạch sáng có màu vàng, gần các vạch D nhưng không trùng với vạch nào trong hai vạch đó. Nó được đặt tên là D3, và bước sóng của nó là $\qty{587.562}{nm}$ trong không khí [@kramida2026]. Không nguyên tố nào đã biết trên Trái Đất cho một vạch ở đó. Lockyer đi đến ý nghĩ rằng vạch này thuộc về một nguyên tố chưa được tìm thấy trên Trái Đất, và cái tên heli, từ chữ Hi Lạp *helios*, Mặt Trời, dần được dùng [@jensen2004]. Năm 1895, William Ramsay giải phóng một chất khí từ khoáng vật cleveit, và quang phổ của nó cho thấy vạch D3: heli trên Trái Đất [@ramsay1895].

::: figure fig:spc-sodium-helium {fig=a1-05-sodium-helium width=1}
Vạch heli năm 1868 bên cạnh các vạch D của natri. Trên: quang phổ của Mặt Trời từ $\qty{587}{nm}$ đến $\qty{590}{nm}$ trong không khí, lấy từ atlas Kitt Peak, theo từng bước $\qty{0.01}{nm}$ [@kurucz2005]. Các vạch D2 và D1 của natri tối, với lõi thấp hơn nhiều so với phổ nền liên tục. Ở chỗ của D3 (nét đứt), thông lượng của đĩa Mặt Trời vẫn ở gần mức phổ nền liên tục. Dưới: các vạch sáng đo trong phòng thí nghiệm, D2 và D1 của natri, và heli ở $\qty{587.562}{nm}$ [@kramida2026], vạch mà Janssen và Lockyer thấy sáng trong các tai lửa.
:::

@fig:spc-sodium-helium cho thấy vì sao heli được tìm thấy trong các tai lửa chứ không phải trong các vạch tối. Trên đĩa Mặt Trời, thông lượng ở D3 vẫn trên 0,95 của phổ nền liên tục: ở đó không có vạch tối nào. Mức dưới của D3 nằm cao hơn trạng thái cơ bản của heli khoảng $\qty{21}{eV}$ [@kramida2026]. Trong các lớp ngoài của Mặt Trời, ở gần $\qty{5800}{K}$, gần như không có nguyên tử heli nào được kích thích lên cao như thế, nên gần như không có nguyên tử nào hấp thụ được D3. Khí của các tai lửa nóng hơn và cho vạch đó.

## Mặt Trời được làm từ gì

Các vạch cho thấy những nguyên tố nào có trong khí của Mặt Trời. Mỗi nguyên tố có bao nhiêu là một câu hỏi khó hơn. Độ sâu của một vạch phụ thuộc vào số nguyên tử, và cả vào nhiệt độ và mật độ, vốn quyết định có bao nhiêu nguyên tử ở mức dưới của vạch. Heli là trường hợp cực đoan. Các nhà thiên văn tính các mô hình của các lớp ngoài của Mặt Trời, và khớp các vạch của mô hình với các vạch đo được, từng vạch một.

Phần khối lượng của một vật do một nguyên tố đóng góp là tỉ lệ khối lượng của nguyên tố đó. Các nhà thiên văn viết $X$ cho hiđrô, $Y$ cho heli và $Z$ cho tất cả các nguyên tố nặng hơn gộp lại, sao cho $X + Y + Z = 1$. Với các lớp ngoài của Mặt Trời ngày nay, Asplund, Amarsi và Grevesse cho $X = 0{,}7438$, $Y = 0{,}2423$ và $Z = 0{,}0139$ [@asplund2021]. Heli không có vạch trong ánh sáng của đĩa, nên $Y$ lấy từ nhật chấn học, ngành nghiên cứu các sóng âm đi xuyên qua Mặt Trời [@asplund2021].

::: figure fig:spc-sun-makeup {fig=a1-05-sun-makeup width=0.8}
Thành phần theo khối lượng của các lớp ngoài của Mặt Trời, với mười nguyên tố có tỉ lệ khối lượng lớn nhất, theo thang logarit [@asplund2021]. Hiđrô và heli là các tỉ lệ khối lượng $X$ và $Y$ của bài báo. Với các nguyên tố khác, tỉ lệ khối lượng được tính từ độ phổ biến theo số nguyên tử của chúng. Các thanh sai số là độ bất định của bài báo. Mười nguyên tố gộp lại chiếm 99,97 phần trăm khối lượng.
:::

@fig:spc-sun-makeup cho thấy các nguyên tố có phần lớn nhất. Gần ba phần tư khối lượng là hiđrô, và gần một phần tư là heli. Oxi đứng thứ ba, với 0,6 phần trăm khối lượng, rồi đến cacbon, neon và sắt. Mọi thứ không phải hiđrô hay heli chiếm 1,4 phần trăm. Đây là các giá trị của các lớp ngoài. Trong lõi, Mặt Trời biến hiđrô thành heli, nên lõi chứa nhiều heli hơn bề mặt.

::: check chk:spc-sun-lines
1. Những nguyên tố nào cho các vạch Fraunhofer C, F và D?
2. Vì sao dải B không cho ta biết gì về khí của Mặt Trời?
3. Một photon của vạch D2 mang $\qty{2.10}{eV}$. Tìm năng lượng của một photon của vạch heli D3, ở $\qty{587.562}{nm}$ trong không khí.
4. Vì sao heli có tên của nó khoảng 27 năm trước khi có người tìm thấy nó trên Trái Đất?
5. Phần khối lượng của Mặt Trời không phải hiđrô cũng không phải heli là bao nhiêu? Nguyên tố nào chiếm phần lớn nhất trong đó?
:::
