---
title: Ánh sáng và kính thiên văn
source: content/A1-astronomy/04-light-and-telescopes/index.md
source_hash: "540e9543"
translator: agent:m1ch12
reviewed_by: ""
---

::: figure fig:tel-opening {fig=a1-04-opening width=1}
Mô hình gương chính của Kính thiên văn Cực lớn (ELT), với các kích thước do ESO đưa ra [@eso2026m1]. (a) Cả tấm gương, rộng 39 m và ghép từ 798 mảnh lục giác, bên cạnh một người cao 1,75 m vẽ cùng tỉ lệ. (b) Bảy mảnh gần mép, mỗi mảnh rộng 1,45 m từ góc này đến góc đối diện, và cùng người đó với tỉ lệ gấp bốn lần ở (a). Cách xếp các mảnh là một mô hình, không phải bản vẽ của ESO.
:::

Đài Thiên văn Nam châu Âu (ESO) đang xây Kính thiên văn Cực lớn, gọi tắt là ELT. Gương chính của nó rộng 39 m, nhưng không phải một khối thủy tinh. Nó ghép từ 798 mảnh lục giác, mỗi mảnh rộng 1,45 m từ góc này đến góc đối diện. Mỗi mảnh dày chừng 5 cm, với khe hở 4 mm giữa chúng [@eso2026m1]. @fig:tel-opening vẽ tấm gương bên cạnh một người cao 1,75 m, và một mảnh gần rộng bằng chiều cao của người đó.

Mỗi mảnh có diện tích $\qty{1.37}{m^2}$, nên 798 mảnh cộng lại có diện tích chừng $\qty{1090}{m^2}$. Con ngươi của mắt bạn lúc ban đêm rộng chừng 7 mm, tức diện tích $\qty{3.85e-5}{m^2}$. Gương của ELT lớn hơn chừng 28 triệu lần. ESO nói rằng nó gom được nhiều ánh sáng hơn mắt hàng chục triệu lần. Vậy câu hỏi của chương này là: vì sao lại xây một tấm gương lớn hơn? Gương lớn hơn gom được nhiều ánh sáng hơn, nên nó thấy được những vật mờ hơn. Nó cũng cho ảnh sắc nét hơn, nên nó thấy được chi tiết nhỏ hơn. Nhưng để nói mờ hơn bao nhiêu và nhỏ hơn bao nhiêu, trước hết ta cần một số đo của ánh sáng.

@sec:tel-flux-and-luminosity đo ánh sáng bằng công suất trên mỗi mét vuông, tức thông lượng. Rồi nó nối thông lượng với công suất của nguồn qua định luật nghịch đảo bình phương. @sec:tel-magnitudes chuyển thông lượng thành cấp sao của các nhà thiên văn, một thang đo bắt đầu từ mắt thường. @sec:tel-light-gathering và @sec:tel-resolution trả lời câu hỏi cho kính thiên văn, và @sec:tel-across-spectrum đi ra ngoài ánh sáng nhìn thấy. Trong bài thực hành ở @sec:tel-dark-sky-lab, bạn đo xem bầu trời nơi bạn tối đến mức nào.

## Mục tiêu

Sau chương này, bạn có thể:

- liên hệ thông lượng, độ trưng và khoảng cách qua định luật nghịch đảo bình phương, và tính thông lượng của Mặt Trời ở mỗi hành tinh;
- dùng thang cấp sao như một lôgarit của thông lượng, theo cả hai chiều, và cộng ánh sáng của hai sao;
- giải thích vì sao ánh sáng mà một kính thiên văn gom được tăng theo bình phương khẩu độ của nó, và tìm sao mờ nhất mà mắt hay một kính thiên văn thấy được;
- tính giới hạn nhiễu xạ của một kính thiên văn, và giải thích vì sao không khí giới hạn phần lớn kính thiên văn trên mặt đất ở chừng một giây cung;
- nói những dải ánh sáng nào đến được mặt đất, và vì sao kính thiên văn tia X và hồng ngoại xa nằm ngoài không gian;
- đo độ sáng của bầu trời lúc chạng vạng bằng một điện thoại, và cấp sao giới hạn của bầu trời nơi bạn bằng cách đếm sao.

## Bạn đã sẵn sàng chưa?

Chương này dùng diện tích mặt cầu, lôgarit và các quy tắc của nó. Nó cũng dùng tốc độ, tần số và bước sóng của một sóng, và định luật nghịch đảo bình phương của M2. Hãy thử làm các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi đó.

::: check chk:tel-ready
1. Một mặt cầu có bán kính $\qty{2.0}{m}$. Tìm diện tích của nó. Diện tích tăng bao nhiêu lần khi bán kính tăng gấp đôi? (math3:S16)
2. Tìm $\log_{10} 1000$, $\log_{10} 0{,}01$ và $\log_{10} 2$. (math3:S18)
3. Viết $\log_{10}(ab)$, $\log_{10}(a/b)$ và $\log_{10}(a^n)$ theo $\log_{10} a$ và $\log_{10} b$. Nếu $\log_{10} x = 0{,}4$ thì $x$ bằng bao nhiêu? (math3:S18)
4. Một sóng ánh sáng có tần số $\qty{5.0e14}{Hz}$ và đi với tốc độ $c = \const[3]{c}$. Tìm bước sóng của nó theo nanômét. (M2, @eq:weq-omega-vk)
5. Một loa nhỏ phát ra $\qty{1.0}{W}$ âm thanh đều theo mọi hướng. Tìm cường độ âm ở cách loa $\qty{2.0}{m}$. (M2, @eq:wsp-inverse-square)
6. Vào tháng 1, Trái Đất cách Mặt Trời $\qty{0.983}{au}$, và vào tháng 7 là $\qty{1.017}{au}$. Vào tháng 1, Trái Đất nhận được ánh sáng Mặt Trời nhiều gấp bao nhiêu lần so với tháng 7? (@sec:sky-sun-year)
:::

## Dự đoán

Mang một đèn nhỏ, chẳng hạn một bóng LED trần, vào một căn phòng tối. Mở cảm biến ánh sáng của phyphox trên một điện thoại, và đặt điện thoại trên sàn hướng về đèn, @fig:tel-predict. Ở cách đèn $\qty{1.00}{m}$, điện thoại đọc được $\qty{100}{lx}$. Lux là đơn vị của ánh sáng rơi trên một bề mặt, theo cách mắt cảm nhận nó.

::: figure fig:tel-predict {fig=a1-04-predict width=0.8}
Một đèn nhỏ trong phòng tối, và một điện thoại hướng về đèn ở 1, 2 và 3 m. Ở 1 m, cảm biến ánh sáng đọc 100 lx; hai số đọc còn lại để bạn điền. Đèn và các điện thoại được vẽ lớn hơn thực tế, nên hình không theo tỉ lệ, nhưng các khoảng cách dọc theo sàn thì theo tỉ lệ.
:::

Trước khi đọc tiếp, hãy viết ra các câu trả lời của bạn. Điện thoại đọc được bao nhiêu ở $\qty{2.00}{m}$ và ở $\qty{3.00}{m}$? Nó sẽ đọc được bao nhiêu nếu ánh sáng giảm theo một trên khoảng cách? Tường trắng sẽ làm tăng hay giảm các số đọc ở xa đèn? @sec:tel-flux-and-luminosity trả lời các câu hỏi đó.
