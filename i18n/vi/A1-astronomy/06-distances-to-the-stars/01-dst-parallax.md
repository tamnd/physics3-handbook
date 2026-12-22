---
title: Thị sai
source: content/A1-astronomy/06-distances-to-the-stars/01-dst-parallax.md
source_hash: "8dabca0f"
translator: agent:m1ch12
reviewed_by: ""
---

Hãy giơ ngón tay cái ra cách một sải tay và nhìn nó, trước bằng một mắt, rồi bằng mắt kia. Ngón tay nhảy qua lại trên bức tường phía sau. Bước nhảy này, nhìn từ hai đầu của một đường đáy, đo được một khoảng cách mà không cần đi đến đầu bên kia. Mục này áp dụng cùng ý tưởng đó cho các sao. Ở đó đường đáy là quỹ đạo của Trái Đất, các góc nhỏ hơn một giây cung, và phép đo đầu tiên đã phải mất hai nghìn năm thử.

## Ngón tay cái trên nền bức tường

Duỗi thẳng một tay, giơ ngón cái lên, và đặt nó thẳng hàng với một vết trên bức tường ở xa. Nhắm mắt phải: mắt trái thấy ngón cái ở một bên vết. Giờ mở mắt phải và nhắm mắt trái: ngón cái nhảy sang bên kia. Mỗi mắt nhìn dọc theo đường thẳng riêng của nó qua ngón cái, và hai đường này chạm tường ở hai chỗ, @fig:dst-thumb.

::: figure fig:dst-thumb {fig=a1-06-thumb width=0.8}
Ngón cái ở cách một sải tay trên nền một bức tường ở xa, nhìn từ trên xuống. Mỗi mắt thấy ngón cái dọc theo đường thẳng riêng của nó, và hai đường gặp tường ở hai chỗ, nên ngón cái nhảy khi bạn đổi mắt. Hai đường cắt nhau tại ngón cái dưới góc $\theta$. Đường đáy $b$ là khoảng cách giữa hai mắt, và $d$ là khoảng cách từ mắt đến ngón cái. Không theo tỉ lệ: hai mắt được vẽ xa nhau hơn thực tế.
:::

Hai đường cắt nhau tại ngón cái dưới góc $\theta$. Đưa ngón cái lại gần thì bước nhảy lớn lên; đưa ra xa thì bước nhảy nhỏ đi. Sự thay đổi hướng của một vật, nhìn từ hai đầu của một đường đáy, là **thị sai** của nó. Góc $\theta$ là thị sai của ngón cái với đường đáy $b$ giữa hai mắt.

Đường đáy và đường đến ngón cái tạo thành cùng một hình như đường kính của Mặt Trăng và đường đến Mặt Trăng trong Chương 2. Vậy quy tắc góc nhỏ @eq:ems-small-angle vẫn đúng, với đường đáy thay cho đường kính:
$$ \theta = \frac{b}{d} , $$ {#eq:dst-small-angle}
với $\theta$ tính theo radian. Góc chính xác là $2\arctan(b/2d)$, và @eq:dst-small-angle cho giá trị lớn hơn nó một phần $\theta^2/12$. Đường đáy dài gấp đôi cho góc gấp đôi, và khoảng cách lớn gấp đôi cho góc bằng một nửa. Vậy một góc đo được và một đường đáy đã biết cho ta khoảng cách, $d = b/\theta$.

::: example ex:dst-thumb (Thị sai của ngón tay cái)
Con ngươi của hai mắt bạn cách nhau $b = \qty{6.4}{cm}$, và ngón cái của bạn cách mắt $d = \qty{60}{cm}$. Tìm thị sai của ngón cái. Ở khoảng cách nào một vật chỉ dịch đi một phút cung?

Theo @eq:dst-small-angle,
$$ \theta = \frac{b}{d} = \frac{\qty{6.4}{cm}}{\qty{60}{cm}} = \qty{0.107}{rad} = \qty{6.11}{°} . $$
Góc chính xác là $2\arctan(b/2d) = \qty{6.106}{°}$, nhỏ hơn chừng $\theta^2/12$, tức 0,1 phần trăm. Ngay cả ở $\qty{6}{°}$, quy tắc góc nhỏ vẫn đúng đến một phần nghìn.

Một phút cung bằng $\pi/10\,800$ radian, $\theta_1 = \qty{2.909e-4}{rad}$. Vật dịch đi chừng ấy ở khoảng cách
$$ d_1 = \frac{b}{\theta_1} = \frac{\qty{0.064}{m}}{\qty{2.909e-4}{rad}} = \qty{220}{m} . $$
Xa hơn vài trăm mét, hai mắt thấy cùng một hướng, và não đánh giá khoảng cách bằng những dấu hiệu khác.
:::

Đường đáy dài hơn thì với xa hơn. Người đo đạc tìm khoảng cách đến một đỉnh núi ở xa từ hai điểm cách nhau một kilômét. Chương 2 đã tìm khoảng cách đến Mặt Trăng với một đường đáy dài bằng bán kính Trái Đất (@sec:ems-moon-and-sun-distance). Với các sao, ngay cả Trái Đất cũng quá nhỏ. Đường đáy phải là quỹ đạo của Trái Đất.

## Thị sai của một sao

Trong sáu tháng, Trái Đất đi sang phía bên kia Mặt Trời, cách chỗ cũ $\qty{2}{au}$. Một sao gần khi đó nằm ở chỗ khác giữa các sao xa phía sau nó, @fig:dst-parallax-triangle. Các nhà thiên văn đo thị sai của một sao trên đường đáy từ Mặt Trời đến Trái Đất, $b = \qty{1}{au}$, lấy vuông góc với đường từ Mặt Trời đến sao. Góc mà đường đáy này chắn, nhìn từ sao, là thị sai $\varpi$ của sao. Trong tam giác vuông của Mặt Trời, Trái Đất và sao,
$$ \tan\varpi = \frac{b}{d} , $$ {#eq:dst-tan}
trong đó $d$ là khoảng cách từ Mặt Trời đến sao. Nhìn từ hai đầu của một đường kính quỹ đạo, cách nhau sáu tháng, sao dịch đi $2\varpi$ so với các sao xa.

::: figure fig:dst-parallax-triangle {fig=a1-06-parallax-triangle width=1}
Thị sai của một sao. Đường đáy $b = \qty{1}{au}$ chạy từ Mặt Trời đến Trái Đất, vuông góc với đường từ Mặt Trời đến sao ở khoảng cách $d$. Nhìn từ sao, đường đáy chắn góc $\varpi$, tức thị sai. Nhìn từ Trái Đất ở đỉnh trên và đỉnh dưới của quỹ đạo, cách nhau sáu tháng, sao gần nằm ở hai chỗ giữa các sao xa, cách nhau $2\varpi$. Không theo tỉ lệ: hình vẽ cho $\varpi$ chừng $\qty{7}{°}$, còn thị sai lớn nhất của mọi sao nhỏ hơn $\qty{1}{″}$.
:::

Chữ $\varpi$ là một dạng của chữ Hi Lạp $\pi$. Các sách cũ viết $\pi$ cho thị sai, như Chương 2 làm với Mặt Trăng. Sách này giữ $\pi$ cho số 3,14159 và viết $\varpi$ cho thị sai của một sao.

Các sao xa cũng có thị sai, nhưng nhỏ hơn nhiều. Một sự dịch chuyển đo so với chúng là hiệu của hai thị sai, tức thị sai tương đối. Với những phép đo đầu tiên, hiệu này nhỏ. Gaia đo chính thị sai (@sec:dst-gaia).

Mọi thị sai của sao đều là góc nhỏ, nên @eq:dst-tan trở thành $\varpi = b/d$, với $\varpi$ theo radian. Góc nhỏ làm cho tang hơi nhỏ đi, một phần $\varpi^2/3$. Sai số chỉ đạt 1 phần trăm ở $\qty{9.9}{°}$. Với thị sai $\qty{1}{″}$, tức $\qty{4.848e-6}{rad}$, sai số là $8 \times 10^{-12}$, thấp hơn rất xa mọi phép đo. Vậy với mọi sao, khoảng cách là
$$ d = \frac{\qty{1}{au}}{\varpi} , $$ {#eq:dst-au}
với $\varpi$ theo radian. @sec:dst-parsec biến điều này thành đơn vị mà các nhà thiên văn dùng.

## Một năm trên bầu trời

Giữa hai tấm ảnh cách nhau sáu tháng, sao dịch đi $2\varpi$. Trong cả năm, nó đi trên một đường khép kín, và mỗi năm lại về chỗ xuất phát. Thị sai đẩy sao về phía Mặt Trời một chút trên bầu trời. Vậy đường đi chép lại quỹ đạo của Trái Đất, như sao nhìn thấy nó.

Hình dạng của đường đi tùy vào vị trí của sao. Hãy cho vị trí của một sao bằng hoàng kinh, đo dọc theo hoàng đạo như với Mặt Trời ở Chương 1 (@sec:sky-sun-year), và hoàng vĩ $\beta$, góc của nó tính từ hoàng đạo. Một sao ở cực hoàng đạo, $\beta = \qty{90}{°}$, nhìn quỹ đạo từ trên xuống. Nó thấy quỹ đạo là một đường tròn, và nó vạch một đường tròn bán kính $\varpi$. Một sao trên hoàng đạo thấy quỹ đạo từ cạnh bên, và nó đi tới đi lui trên một đoạn thẳng có nửa độ dài $\varpi$. Ở giữa hai trường hợp, đường đi là một elip, @fig:dst-parallax-ellipse. Bán trục của nó dọc theo hoàng đạo là $\varpi$, và bán trục vuông góc với hoàng đạo là $\varpi \sin\beta$.

::: figure fig:dst-parallax-ellipse {fig=a1-06-parallax-ellipse width=1 interactive=dst-parallax}
Đường đi của một sao gần so với các sao xa trong một năm, theo đơn vị thị sai $\varpi$ của nó, với ba giá trị hoàng vĩ $\beta$. Hướng đông ở bên trái và cực bắc hoàng đạo ở trên. Sao nằm ở hoàng kinh mà Mặt Trời đi qua vào khoảng 21 tháng 12, và các chấm là vị trí của nó vào ngày 21 mỗi tháng. Ở cực hoàng đạo, đường đi là đường tròn bán kính $\varpi$. Ở $\beta = \qty{30}{°}$, nó là một elip có chiều cao bằng nửa chiều rộng, và trên hoàng đạo nó là một đoạn thẳng.
:::

Trục dài của elip cho thị sai, bất kể hoàng vĩ của sao. Trục ngắn không cho khoảng cách mới, nhưng là một phép kiểm tra: tỉ số của nó với trục dài phải bằng $\sin\beta$.

Giờ hãy nhìn lại phần Dự đoán. Trên hai tấm ảnh, một sao đã dịch chuyển còn bốn mươi sao kia thì không. Đó là sao gần nhất trong vùng ảnh. Giữa tháng 1 và tháng 7, Trái Đất đã đi qua nửa quỹ đạo, và sao gần dịch đi đến $2\varpi$ so với các sao xa. Tháng 1 năm sau, nó trở lại chỗ cũ. Các sao xa cũng dịch chuyển, nhưng quá ít để thấy trên ảnh.

Còn một hiệu ứng nữa có thể làm sao dịch chuyển: chuyển động riêng của nó trong không gian, mà @sec:dst-motions sẽ đo. Chuyển động riêng mang sao đi tiếp theo cùng một hướng năm này qua năm khác, còn thị sai đưa nó trở về mỗi năm. Ba tấm ảnh, vào tháng 1, tháng 7 và tháng 1 năm sau, phân biệt được hai hiệu ứng.

## Vì sao người Hi Lạp không thấy thị sai

Người Hi Lạp biết lập luận này. Khoảng năm 280 TCN, Aristarchus ở Samos đặt Mặt Trời ở tâm và cho Trái Đất đi quanh nó. Archimedes kể lại rằng Aristarchus coi các sao ở xa đến mức quỹ đạo của Trái Đất chỉ như một điểm so với khoảng cách đến chúng [@heath1913]. Nếu Trái Đất chuyển động, các sao phải dịch đi trong năm. Không ai thấy sự dịch chuyển nào. Có hai lối ra: Trái Đất đứng yên, hoặc các sao ở quá xa để thấy được sự dịch chuyển. Aristarchus chọn lối thứ hai; Ptolemy và phần lớn các nhà thiên văn sau ông chọn lối thứ nhất.

Các sao phải ở xa đến đâu để giấu được thị sai? Hipparchus và Ptolemy đo vị trí các sao chính xác đến chừng $\qty{1}{°}$ [@hog2011]. Theo @eq:dst-tan, không có thị sai lớn đến $\qty{1}{°}$ nghĩa là các sao ở xa hơn $\qty{57}{au}$. Tycho Brahe, vào khoảng năm 1590, đo chính xác đến chừng $\qty{1}{′}$ mà không cần kính thiên văn [@hog2011]. Ông cũng không thấy thị sai, nên các sao ở xa hơn $\qty{3400}{au}$. Tycho lấy việc không có thị sai làm một trong những lí do để giữ Trái Đất đứng yên [@hirshfeld2001].

Sao gần nhất ở cách chừng $\qty{270000}{au}$, và thị sai của nó là $\qty{0.77}{″}$. Con số đó nhỏ hơn chừng 4700 lần so với $\qty{1}{°}$ của Ptolemy, và nhỏ hơn 78 lần so với $\qty{1}{′}$ của Tycho. Không mắt nào thấy được nó. Người Hi Lạp đã đúng khi họ không thể thấy thị sai. Họ không biết các sao ở xa ngoài tầm với của họ đến mức nào.

## Bradley tìm ra quang sai

Kính thiên văn nâng cao độ chính xác của vị trí các sao. Năm 1725, James Bradley bắt đầu tìm thị sai của $\gamma$ Draconis, một sao đi qua gần thiên đỉnh ở London. Một kính thiên văn cố định hướng gần thiên đỉnh chịu ít nhất sự khúc xạ của ánh sáng trong không khí. Trong một năm, sao dịch lên phía bắc và xuống phía nam chừng $\qty{40}{″}$, một sự dịch chuyển lớn. Nhưng thời điểm lại sai với một thị sai. Sao ở xa nhất về phía nam vào tháng 3 và xa nhất về phía bắc vào tháng 9, lệch một phần tư năm so với các cực trị của thị sai [@bradley1729].

Bradley tìm ra nguyên nhân năm 1728. Ánh sáng đến từ sao với tốc độ $c$, và kính thiên văn đi ngang qua đường đi của nó cùng Trái Đất với tốc độ $v$. Mưa rơi thẳng đứng, nhưng người đi bộ phải nghiêng ô về phía trước. Cũng vậy, kính thiên văn phải nghiêng về phía trước, theo chiều chuyển động của Trái Đất, một góc $v/c$ theo radian. Sự dịch chuyển này là quang sai của ánh sáng. Với tốc độ của Trái Đất trên quỹ đạo từ Chương 1 (@ex:sky-orbit-speed), sự dịch chuyển lớn nhất là
$$ \kappa = \frac{v}{c} = \frac{\qty{29.78}{km/s}}{\const[4]{c}} = \qty{9.934e-5}{rad} = \qty{20.49}{″} , $$ {#eq:dst-aberration}
gọi là hằng số quang sai. Trong năm, sao đi trên một elip có bán trục $\kappa$, cùng hình dạng với elip thị sai của nó, @fig:dst-aberration.

::: figure fig:dst-aberration {fig=a1-06-aberration width=0.8}
Sự dịch chuyển theo hướng vuông góc với hoàng đạo trong một năm của một sao gần cực hoàng đạo, ở hoàng vĩ $\qty{75}{°}$ và gần hoàng kinh của $\gamma$ Draconis. (a) Quang sai của ánh sáng, với hằng số quang sai $\kappa = \qty{20.49}{″}$: sao ở xa nhất về phía nam vào khoảng 20 tháng 3 và xa nhất về phía bắc vào khoảng 22 tháng 9. (b) Thị sai, vẽ với $\varpi = \qty{0.768}{″}$, lớn nhất trong mọi sao: các cực trị của nó rơi vào khoảng 21 tháng 6 và 21 tháng 12. Các đường đứt nét đánh dấu các cực trị; hai đường cong lệch nhau một phần tư năm, và hai thang đo khác nhau 27 lần.
:::

Hai hiệu ứng khác nhau ở ba điểm. Quang sai đẩy sao về phía điểm mà Trái Đất đang hướng tới, cách Mặt Trời $\qty{90}{°}$. Thị sai đẩy nó về phía Mặt Trời. Vậy các cực trị của hai hiệu ứng lệch nhau một phần tư năm. Quang sai của mọi sao có cùng độ lớn $\kappa$, bất kể khoảng cách, nên nó không cho biết gì về khoảng cách. Và nó lớn: gấp 27 lần thị sai lớn nhất của mọi sao.

Bradley đo chính xác đến chừng $\qty{1}{″}$ [@hog2011], và sau khi trừ đi quang sai, ông không thấy thị sai nào còn lại. Theo @eq:dst-au, điều này đặt $\gamma$ Draconis ở xa hơn chừng $\qty{200000}{au}$. Cuộc tìm kiếm thị sai đã tìm ra một điều khác: bằng chứng trực tiếp đầu tiên rằng Trái Đất đi quanh Mặt Trời.

## Bessel và 61 Cygni

Hai ý tưởng đã đưa thị sai vào tầm với. Ý thứ nhất là đo một sao gần so với các sao mờ ở gần nó trên bầu trời. Quang sai, sự khúc xạ của ánh sáng trong không khí và sự quay chậm của trục Trái Đất làm tất cả chúng dịch đi như nhau. Khi đó các góc giữa chúng chỉ thay đổi theo hiệu các thị sai của chúng. Ý thứ hai là chọn một sao có khả năng ở gần. Một sao gần đi ngang bầu trời nhanh hơn một sao xa có cùng tốc độ trong không gian. Vì thế các nhà thiên văn tìm thị sai ở những sao có chuyển động riêng lớn [@hog2011].

Friedrich Wilhelm Bessel chọn 61 Cygni, một sao mờ trong chòm Thiên Nga có chuyển động riêng lớn [@hirshfeld2001]. Ở Königsberg, ông có một kính đo góc nhật (heliometer) của xưởng Fraunhofer. Vật kính của nó được cắt làm hai nửa trượt qua nhau, và độ trượt đo góc giữa hai sao. Từ tháng 8 năm 1837 đến tháng 10 năm 1838, Bessel đo các góc từ 61 Cygni đến hai sao mờ, sao a ở cách $\qty{8}{′}$ và sao b ở cách $\qty{12}{′}$ [@bessel1838].

Từ sao a, ông tìm được thị sai $\qty{0.3690}{″}$, và từ sao b là $\qty{0.2605}{″}$. Mỗi giá trị có sai số trung bình chừng $\qty{0.028}{″}$, theo cách nói ngày nay là độ bất định chuẩn. Gộp lại, chúng cho $\varpi = \qty{0.3136}{″}$ với sai số trung bình $\qty{0.0202}{″}$ [@bessel1838; @hog2011]. @fig:dst-bessel đặt các giá trị này cạnh giá trị của Gaia.

::: example ex:dst-bessel-distance (Khoảng cách đến 61 Cygni năm 1838)
Bessel tìm được $\varpi = \qty{0.3136}{″}$ cho 61 Cygni. Tìm khoảng cách theo đơn vị thiên văn, và thời gian ánh sáng đi hết khoảng cách đó.

Thị sai $\varpi = \qty{0.3136}{″}$ bằng $0{,}3136/206\,265 = 1{,}5204 \times 10^{-6}$ radian. Theo @eq:dst-au,
$$ d = \frac{\qty{1}{au}}{\varpi} = \frac{\qty{1}{au}}{1.5204 \times 10^{-6}} = \qty{6.577e5}{au} . $$
Bessel đưa ra 657 700 au [@bessel1838]. Ánh sáng đi hết $\qty{1}{au}$ trong $\qty{499.0}{s}$, nên nó đi hết khoảng cách này trong $6{,}577 \times 10^5 \times \qty{499.0}{s} = \qty{3.282e8}{s}$, tức 10,4 năm. Ánh sáng mà Bessel thấy đã rời 61 Cygni chừng mười năm trước đó.
:::

::: figure fig:dst-bessel {fig=a1-06-bessel-61cyg width=0.8}
Thị sai của 61 Cygni theo giây cung, với các thanh sai số bằng một độ bất định chuẩn. Các giá trị năm 1838 của Bessel từ mỗi sao so sánh và từ cả hai [@bessel1838], và giá trị năm 1840 của ông [@hog2011], vẽ bằng màu nhấn. Bên dưới là thị sai của hai sao của 61 Cygni, A và B, trong Gaia DR3 [@vallenari2023]; các thanh sai số của chúng nhỏ hơn nhiều so với các chấm. Đường đứt nét đánh dấu trung bình của hai giá trị Gaia.
:::

Gaia DR3 cho $\qty{0.28599}{″}$ với 61 Cygni A và $\qty{0.28601}{″}$ với sao đồng hành B [@vallenari2023]. Giá trị của Bessel lớn hơn $\qty{0.028}{″}$, bằng 1,4 lần độ bất định của ông. Theo tiêu chuẩn ngày nay, đó là một sự phù hợp khá tốt. Hai sao so sánh của ông cho kết quả lệch nhau nhiều hơn mức độ bất định của chúng cho phép, dấu hiệu của những sai số mà ông không biết. Hai năm sau, Bessel đưa ra $\qty{0.3483}{″} \pm \qty{0.0141}{″}$, và giá trị đó cách Gaia 4,4 lần độ bất định của nó [@hog2011]. Thêm dữ liệu mà có một sai số ẩn có thể dẫn xa khỏi sự thật.

Trong vòng hai năm sau Bessel, Thomas Henderson đưa ra thị sai của $\alpha$ Centauri và Friedrich Georg Wilhelm Struve đưa ra thị sai của Vega [@hog2011]. Sau hai nghìn năm tìm kiếm, ba thị sai đến gần như cùng lúc. Chúng đặt các sao gần nhất ở cách hàng trăm nghìn đơn vị thiên văn.

::: check chk:dst-parallax
1. Bạn cầm một cây bút chì cách mắt $\qty{30}{cm}$, và hai mắt bạn cách nhau $\qty{6.4}{cm}$. Tìm thị sai của nó theo độ.
2. Một sao có thị sai $\qty{0.10}{″}$. Nó ở xa bao nhiêu, theo đơn vị thiên văn?
3. Hai sao có cùng thị sai. Một sao nằm trên hoàng đạo và sao kia ở cực hoàng đạo. Mô tả đường đi của mỗi sao trong một năm.
4. Vì sao quang sai của ánh sáng không cho biết khoảng cách đến một sao?
5. Bessel đo 61 Cygni so với các sao cách nó $\qty{8}{′}$ và $\qty{12}{′}$, chứ không so với các sao cách $\qty{10}{°}$. Vì sao?
:::
