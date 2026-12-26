---
title: Bài tập
source: content/R1-special-relativity/01-the-problem/exercises.md
source_hash: "8a6f8803"
translator: agent
reviewed_by: ""
---

## Nguyên lí tương đối

::: exercise exr:gal-predict-check {level=1 kind=computation}
Hãy xem lại câu trả lời bạn đã viết cho @fig:gal-predict. (a) Tốc độ của quả bóng so với mặt đường mà bạn tìm có phải là \qty{50}{m/s} không? (b) Bạn cho ánh sáng của đèn pha tốc độ bao nhiêu so với mặt đường? Theo quy tắc Galilei của @eq:gal-velocity, tốc độ đó vượt $c$ bao nhiêu phần $10^8$? (c) Câu trả lời của bạn cho ánh sáng có phụ thuộc vào môi trường mà ánh sáng đi qua không? Hãy cho biết @sec:gal-light-speed thêm vào điều gì.
:::

::: exercise exr:gal-pendulum-plane {level=1 kind=computation}
Con lắc dài \qty{0.50}{m} treo trong khoang máy bay. (a) Hãy tìm chu kì của nó trên mặt đất, với $g = \const{g}$. (b) Hãy tìm chu kì của nó trên máy bay khi bay bằng, với tốc độ \qty{250}{m/s} trên đường bay thẳng, nằm ngang. (c) Trong lúc chạy đà cất cánh, máy bay tăng tốc với gia tốc \qty{2.5}{m/s^2}. Khi đó con lắc đứng yên trong khoang lệch khỏi phương thẳng đứng một góc bao nhiêu?
:::

::: exercise exr:gal-earth-frame {level=2 kind=estimation}
Phòng thí nghiệm trên Trái Đất không hoàn toàn là hệ quy chiếu quán tính. (a) Hãy tìm gia tốc của Trái Đất hướng về Mặt Trời, từ tốc độ \qty{29.8}{km/s} và khoảng cách $\const{au}$ của nó. (b) Hãy tìm gia tốc của một điểm trên xích đạo hướng về trục Trái Đất, biết Trái Đất quay một vòng trong \qty{86164}{s} với bán kính $\const{R_E_mean}$. (c) Hãy cho cả hai dưới dạng phần của $g$. Vì sao thí nghiệm trên mặt bàn có thể coi hệ quy chiếu của mình là quán tính?
:::

## Phép biến đổi Galilei

::: exercise exr:gal-two-boosts {level=2 kind=derivation}
Hệ $S'$ chuyển động với tốc độ $v_1$ dọc trục $x$ của $S$, và hệ $S''$ chuyển động với tốc độ $v_2$ dọc trục $x'$ của $S'$. Cả ba gốc trùng nhau tại thời điểm không. Hãy dùng @eq:gal-transformation hai lần để tìm $x''$ và $t''$ theo $x$ và $t$. Hãy chứng tỏ rằng kết quả là phép biến đổi Galilei với tốc độ $v_1 + v_2$.
:::

::: exercise exr:gal-events {level=1 kind=computation}
Hai lần lóe sáng xảy ra trong hệ $S$ tại $x = 0$, $t = 0$ và tại $x = \qty{900}{m}$, $t = \qty{3.0}{s}$. (a) Hãy tìm tọa độ của chúng trong hệ $S'$ chuyển động với $v = \qty{300}{m/s}$. (b) Hai lần lóe sáng có gì đặc biệt trong $S'$? (c) Có hệ quy chiếu nào trong đó hai lần lóe sáng xảy ra cùng lúc không? Hãy giải thích bằng @eq:gal-transformation.
:::

::: exercise exr:gal-elastic {level=2 kind=computation}
Đĩa \qty{0.20}{kg} trượt với tốc độ \qty{3.0}{m/s} trên bàn đệm khí và va chạm trực diện với đĩa cùng khối lượng đang đứng yên. Va chạm là đàn hồi, nên đĩa thứ nhất dừng lại và đĩa thứ hai chạy tiếp với tốc độ \qty{3.0}{m/s}. (a) Hãy kiểm tra động lượng và động năng trước và sau va chạm trong hệ quy chiếu của mặt bàn. (b) Làm lại như vậy trong hệ chuyển động với vận tốc \qty{1.5}{m/s} dọc đường va chạm. (c) Trong hệ nào hai đĩa chỉ đơn giản đổi vận tốc cho nhau với dấu ngược lại? Hệ đó được gọi là gì trong M1?
:::

## Ánh sáng và ête

::: exercise exr:gal-cabin-sound {level=1 kind=computation}
Trong khoang máy bay đang bay bằng với tốc độ \qty{250}{m/s}, một hành khách ở phía trước vỗ tay; một hành khách ngồi sau \qty{30}{m} nghe thấy. (a) Âm thanh đi với tốc độ \qty{343}{m/s} so với cái gì? (b) Tiếng vỗ tay mất bao lâu để tới hành khách phía sau? (c) Nó mất bao lâu để tới hành khách ngồi trước \qty{30}{m}? Hãy giải thích các câu trả lời bằng nguyên lí tương đối.
:::

::: exercise exr:gal-wave-back {level=2 kind=derivation}
Thay $E_y = f(x' + (c + v)t')$ vào @eq:gal-wave-moving và chứng tỏ rằng đó là một nghiệm, với mọi hàm $f$. Sau đó chứng tỏ rằng $E_y = f(x' - ct')$ không phải là nghiệm trừ khi $v = 0$.
:::

::: exercise exr:gal-maxwell-spread {level=1 kind=data}
Bốn tốc độ trên @fig:gal-maxwell là 310 740 000; 314 858 000; 298 000 000 và 308 000 000 mét trên giây. (a) Hãy tìm độ chênh của mỗi tốc độ so với giá trị $c$ ngày nay, tính theo phần trăm. (b) Hãy tìm trung bình của ba giá trị quang học và độ tản mạn của chúng. (c) Maxwell có đúng khi cho rằng giá trị điện khớp với chúng không?
:::

## Gió ête

::: exercise exr:gal-swimmer {level=1 kind=computation}
@fig:gal-exr-swimmer cho thấy một người bơi với tốc độ \qty{1.25}{m/s} so với nước của dòng sông rộng \qty{60}{m} chảy với tốc độ \qty{0.75}{m/s}. (a) Chị phải bơi theo hướng nào để sang thẳng điểm đối diện? (b) Chị mất bao lâu để bơi sang rồi quay về? (c) Chị sẽ mất bao lâu để bơi ngược dòng \qty{60}{m} dọc bờ rồi quay về? Chuyến nào ngắn hơn, và ngắn hơn bao nhiêu phần?
:::

::: figure fig:gal-exr-swimmer {fig=r1-01-exr-swimmer width=0.8}
Dòng sông rộng \qty{60}{m} chảy sang phải với tốc độ \qty{0.75}{m/s}, cho @exr:gal-swimmer. Người bơi ở A bơi với tốc độ \qty{1.25}{m/s} so với nước. Đường 1 đi thẳng sang B rồi quay về; đường 2 đi ngược dòng \qty{60}{m} dọc bờ tới C rồi quay về.
:::

::: exercise exr:gal-unequal-arms {level=3 kind=derivation}
Hai nhánh của một giao thoa kế thật không thể làm bằng nhau tới một phần bước sóng. Cho nhánh dọc theo gió ête có chiều dài $L_1$ và nhánh vuông góc với gió có chiều dài $L_2$ (@fig:gal-exr-arms). (a) Với @eq:gal-times-small, hãy tìm $t_\parallel - t_\perp$ tới bậc $\beta^2$. (b) Xoay dụng cụ $90^\circ$, để nhánh dài $L_2$ nằm dọc theo gió. Hãy tìm hiệu mới. (c) Hãy chứng tỏ rằng độ thay đổi của hiệu là $(L_1 + L_2)\beta^2/c$, nên phép xoay vẫn cho thấy gió. Vì sao chiều dài không bằng nhau không làm hỏng phép thử?
:::

::: figure fig:gal-exr-arms {fig=r1-01-exr-arms width=0.8}
Giao thoa kế có hai nhánh không bằng nhau, cho @exr:gal-unequal-arms. Nhánh dài $L_1$ nằm dọc theo gió ête $v$ và nhánh dài $L_2$ vuông góc với gió. Phép xoay $90^\circ$ đổi chỗ hai hướng.
:::

::: exercise exr:gal-beta-series {level=2 kind=computation}
(a) Hãy tìm hiệu chính xác $1/(1 - \beta^2) - 1/\sqrt{1 - \beta^2}$ với $\beta = 0{,}1$ và với $\beta = 10^{-4}$, và so sánh mỗi giá trị với $\beta^2/2$. (b) Máy tính của bạn có thể cho kết quả bằng không với $\beta = 10^{-4}$. Vì sao? (c) Hãy chứng tỏ rằng số hạng tiếp theo của chuỗi là $\tfrac58 \beta^4$, và kiểm tra nó với kết quả cho $\beta = 0{,}1$.
:::

## Câu trả lời năm 1887

::: exercise exr:gal-swing-sodium {level=1 kind=computation}
Michelson và Morley tìm thấy các vân của họ lần đầu với ánh sáng vàng của natri, bước sóng \qty{589}{nm}. (a) Hãy tìm biên độ dao động của @eq:gal-swing cho các nhánh dài \qty{11}{m} ở $\beta = 10^{-4}$. (b) Con vít của kính ngắm đọc được tới một phần năm mươi của một vân. Biên độ ứng với bao nhiêu vạch của con vít? (c) Vì sao việc chọn ánh sáng hầu như không thay đổi phép thử?
:::

::: exercise exr:gal-seasons {level=2 kind=estimation}
Giả sử Mặt Trời chuyển động qua ête với tốc độ \qty{20}{km/s}, trong mặt phẳng quỹ đạo của Trái Đất (@fig:gal-exr-seasons). (a) Hãy tìm tốc độ lớn nhất và nhỏ nhất của Trái Đất qua ête trong năm. (b) Hãy tìm biên độ dao động của @eq:gal-swing ở mỗi tốc độ, cho các nhánh dài \qty{11}{m} và ánh sáng \qty{550}{nm}. (c) Michelson và Morley chỉ xoay khối đá vào tháng 7. Ête có thể trốn khỏi họ nhờ sự tình cờ này không? Các số đọc ba tháng một lần sẽ thêm được gì?
:::

::: figure fig:gal-exr-seasons {fig=r1-01-exr-seasons width=0.8}
Quỹ đạo của Trái Đất nhìn từ trên xuống, cho @exr:gal-seasons, không theo tỉ lệ. Mặt Trời chuyển động qua ête với tốc độ \qty{20}{km/s} sang phải. Trái Đất chuyển động quanh Mặt Trời với tốc độ \qty{29.8}{km/s}. Ở A vận tốc quỹ đạo của nó cùng chiều chuyển động của Mặt Trời, và nửa năm sau, ở B, thì ngược chiều.
:::

::: exercise exr:gal-mm-data {level=2 kind=data}
Bộ dữ liệu `data/E3/michelson-morley-1887` chứa sáu loạt số đọc năm 1887, tính bằng vạch của con vít ở 17 dấu của một vòng xoay. (a) Lấy loạt buổi trưa ngày 8 tháng 7. Loại bỏ độ trôi thẳng bằng một đường thẳng qua số đọc đầu và số đọc cuối. Rồi đổi ra vân, 0,02 vân cho mỗi vạch. (b) Khớp $p\cos 2\varphi + q\sin 2\varphi$ với 16 giá trị còn lại, bằng bình phương tối thiểu hoặc bằng một bảng tính, và tìm biên độ $\sqrt{p^2 + q^2}$. (c) So sánh nó với 0,20 vân của @eq:gal-swing ở $\beta = 10^{-4}$, và với độ tản mát của các số đọc quanh đường khớp của bạn.
:::

## Những lối thoát

::: exercise exr:gal-rain {level=1 kind=computation}
Mưa rơi thẳng đứng với tốc độ \qty{8.0}{m/s}, và một người đi xe đạp với tốc độ \qty{5.0}{m/s} (@fig:gal-exr-rain). (a) Mưa đến với người đi xe dưới góc bao nhiêu so với phương thẳng đứng? (b) Các giọt mưa đập vào người ấy với tốc độ bao nhiêu? (c) Đại lượng nào của @eq:gal-aberration đóng vai \qty{8.0}{m/s}, và đại lượng nào đóng vai \qty{5.0}{m/s}?
:::

::: figure fig:gal-exr-rain {fig=r1-01-exr-rain width=0.8}
Mưa rơi thẳng đứng với tốc độ \qty{8.0}{m/s} lên một người đi xe đạp sang phải với tốc độ \qty{5.0}{m/s}, cho @exr:gal-rain. So với người đi xe, mưa đến xiên từ phía trước, dưới góc $\alpha$ so với phương thẳng đứng.
:::

::: exercise exr:gal-double-fold {level=3 kind=derivation}
Một ngôi sao chuyển động trên một đường tròn với tốc độ $\beta c$ và chu kì $P$. Vận tốc của nó về phía chúng ta là $\beta c\cos(2\pi t/P)$. Theo quy tắc của Ritz, ánh sáng của nó đi về phía chúng ta với tốc độ $c(1 + \beta\cos(2\pi t/P))$ trên quãng đường $D$. (a) Hãy chứng tỏ rằng, tới bậc nhất của $\beta$, ánh sáng phát ra ở thời điểm $t$ tới nơi ở $t + D/c - (D/c)\beta\cos(2\pi t/P)$. (b) Các ảnh tới sai thứ tự khi thời điểm tới giảm trong lúc $t$ tăng. Hãy chứng tỏ rằng điều này xảy ra khi $(D/c)\beta > P/(2\pi)$. (c) Một ngôi sao có $\beta = 10^{-4}$ và $P = \qty{10}{d}$. Hãy tìm khoảng cách, tính bằng năm ánh sáng, mà xa hơn nó các quỹ đạo của sao bị xáo trộn. (d) Nhiều ngôi sao như vậy ở xa hơn thế nhiều. Quỹ đạo của chúng nói gì về quy tắc của Ritz?
:::

::: exercise exr:gal-contraction-earth {level=1 kind=computation}
Theo sự co của FitzGerald và Lorentz, đường kính \qty{12742}{km} của Trái Đất sẽ co bao nhiêu dọc theo chuyển động với tốc độ \qty{29.8}{km/s}? Vì sao không ai trên Trái Đất đo được điều đó?
:::

::: exercise exr:gal-kennedy {level=2 kind=computation}
Trong dụng cụ của Kennedy và Thorndike, hai nhánh chênh nhau $L_1 - L_2 = \qty{16}{cm}$, và ánh sáng của thủy ngân có bước sóng \qty{546.1}{nm}. (a) Lấy sự co nhưng không có đồng hồ chạy chậm. Từ @eq:gal-t-perp, hãy chứng tỏ rằng hiệu của hai chuyến đi và về là $2(L_1 - L_2)/(c\sqrt{1 - \beta^2})$. Hãy chứng tỏ rằng một thay đổi của $\beta$ làm các vân dịch đi khoảng $(L_1 - L_2)(\beta_A^2 - \beta_B^2)/\lambda$. (b) Hãy tìm độ dịch ấy nếu tốc độ của Trái Đất qua ête thay đổi từ \qty{20}{km/s} tới \qty{40}{km/s} trong nửa năm.
:::

## Bài thực hành với dây cáp

::: exercise exr:gal-lab-unknown {level=2 kind=data}
Bài thực hành của @sec:gal-cable-lab được chạy với một dây cáp chưa biết, hệ số vận tốc 0,66, thay cho dây dài. @fig:gal-exr-counts cho thấy số đếm của \num{10000} sườn xung, sau khi trừ điểm không. (a) Hãy tìm số đếm trung bình và độ trễ. (b) Hãy tìm chiều dài của dây cáp chưa biết, với dây ngắn \qty{1}{m} ở đầu vào kia. (c) Số đếm gây ra sai số bao nhiêu cho chiều dài, nếu độ tản mát của từng lần chạy là nửa lần đếm?
:::

::: figure fig:gal-exr-counts {fig=r1-01-exr-counts width=0.8}
Số đọc mô phỏng, không phải phép đo, cho @exr:gal-lab-unknown. Số đếm của \num{10000} sườn xung theo bước \qty{8}{ns}, sau khi trừ điểm không. Có 25 lần đếm trong 4000 lần chạy và 26 lần đếm trong 6000 lần chạy.
:::

::: exercise exr:gal-dither {level=2 kind=derivation}
Một độ trễ là $n + f$ lần đếm, với $n$ là số nguyên và $0 \le f < 1$. Sườn xung bắt đầu ở một chỗ ngẫu nhiên bên trong một lần đếm, phân bố đều. (a) Hãy chứng tỏ rằng bo mạch đọc $n + 1$ lần đếm với xác suất $f$ và $n$ lần đếm với xác suất $1 - f$. (b) Hãy chứng tỏ rằng số đọc trung bình là $n + f$, đúng bằng độ trễ thật. (c) Hãy chứng tỏ rằng độ tản mát của từng số đọc là $\sqrt{f(1 - f)}$ lần đếm, lớn nhất khi $f = 0{,}5$. (d) Vì sao một sườn xung khóa theo tinh thể thạch anh của bo mạch không giúp được như vậy?
:::

::: exercise exr:gal-echo {level=3 kind=context}
Bài thực hành dùng hai dây cáp. Với một dây cáp và một chân, bo mạch có thể đo thời gian của một tiếng vọng thay vào đó. Để hở đầu xa của dây cáp, và sườn xung quay về đầu gần sau một chuyến đi về. (a) Hãy giải thích vì sao cần điện trở nối tiếp \qty{50}{\ohm} để có một tiếng vọng sạch. (b) Với \qty{50}{m} dây RG-58, chuyến đi về mất bao nhiêu lần đếm? (c) Hãy thiết kế chương trình và các bước của bài thực hành với tiếng vọng. Hãy nói nó loại bỏ những sai số nào và thêm những sai số nào.
:::
