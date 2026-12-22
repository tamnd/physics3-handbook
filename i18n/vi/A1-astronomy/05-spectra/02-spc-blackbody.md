---
title: Ánh sáng của vật nóng
source: content/A1-astronomy/05-spectra/02-spc-blackbody.md
source_hash: "18e39476"
translator: agent:m1ch12
reviewed_by: ""
---

Màu của một ngôi sao cho ta biết điều gì? Mâm bếp điện, dây tóc bóng đèn, Mặt Trời và các ngôi sao đều phát sáng vì cùng một lí do: chúng nóng. Màu của ánh sáng cho biết chúng nóng đến đâu. Vậy ta đọc được nhiệt độ của vật nóng từ phổ của nó, trước hết từ đỉnh phổ, rồi từ tổng công suất. Cuối mục là nhiệt độ bề mặt Mặt Trời.

## Màu của bếp điện và của một ngôi sao

Hãy bật bếp điện trong căn bếp tối. Lúc đầu mâm bếp chưa phát ra ánh sáng nào mà mắt thấy được, nhưng tay bạn đã cảm thấy hơi ấm của nó dù chưa chạm vào: nó phát ra ánh sáng hồng ngoại. Ở khoảng $\qty{800}{K}$, mâm bếp đỏ sẫm lên, còn dây tóc bóng đèn ở $\qty{2800}{K}$ thì sáng trắng vàng. Vật nóng hơn sáng trắng, còn vật nóng hơn nữa thì sáng trắng xanh.

Các ngôi sao cũng trải đủ dải màu ấy. Trong chòm Lạp Hộ, Betelgeuse đỏ cam còn Rigel trắng xanh. Chương 4 đã đo sự khác biệt này bằng chỉ số màu: Betelgeuse có $B - V = 1{,}85$ và Rigel có $B - V = -0{,}03$ [@hoffleit1991]. Vậy Betelgeuse, giống như mâm bếp đỏ sẫm, là sao lạnh hơn. @fig:spc-colour-temperature cho thấy màu của vật phát sáng theo nhiệt độ. Màu của vật nóng đi theo chiều ngược với dấu trên vòi nước, nơi đỏ là nóng và xanh là lạnh, @sec:spc-misconceptions.

::: figure fig:spc-colour-temperature {fig=a1-05-colour-temperature width=1}
Màu ánh sáng của một vật đen theo nhiệt độ của nó, từ 1000 K đến 12 000 K. Các màu được tính từ định luật Planck và các hàm phối màu của mắt (CIE 1931), với độ sáng được đặt bằng nhau dọc theo dải. Các dấu chỉ dây tóc bóng đèn (2800 K), Betelgeuse (3650 K), Mặt Trời (5772 K) và Rigel (12 000 K). Màu in ra gần với màu thật, nhưng không chính xác.
:::

Hãy nhìn qua cách tử vào dây tóc bóng đèn, hoặc vào ánh nắng trên tờ giấy trắng. Các màu trải liền từ tím đến đỏ, không đứt quãng chỗ nào. Không bao giờ được nhìn vào chính Mặt Trời, kể cả qua cách tử. Phổ có ánh sáng ở mọi bước sóng trên một dải rộng, không đứt quãng và không có vạch sắc nét, gọi là **quang phổ liên tục**. Chất rắn nóng, chất lỏng nóng và chất khí đặc nóng cho quang phổ liên tục. Chất khí loãng thì cho các vạch, chủ đề của @sec:spc-lines.

## Vật đen

Muốn đọc nhiệt độ từ ánh sáng phát ra, ta cần một vật mà ánh sáng của nó không tùy vào chất làm nên nó. Bề mặt hấp thụ toàn bộ ánh sáng chiếu tới, ở mọi bước sóng, là một [[blackbody>]]. Không bề mặt thật nào làm được như vậy, nhưng muội than thì gần được, và lỗ nhỏ trên thành một lò nóng kín còn gần hơn nữa. Ánh sáng lọt vào lỗ phản xạ qua lại bên trong và bị hấp thụ trước khi tìm được đường ra. Tập Q1 cho thấy vì sao vật như vậy đặc biệt. Ánh sáng nó phát ra chỉ phụ thuộc vào nhiệt độ, không phụ thuộc vào gì khác: không vào chất liệu, hình dạng hay kích thước.

Vật đen chỉ đen khi còn lạnh. Nung nóng lên thì nó phát sáng, và ở $\qty{6000}{K}$ nó trắng chói. Điều này liên quan gì đến các ngôi sao? Bề mặt ngôi sao là chất khí đặc và nóng, hấp thụ gần như toàn bộ ánh sáng chiếu tới. Vì thế phổ của nó gần với phổ của vật đen.

Phổ của vật đen trông như thế nào? Max Planck tìm ra nó năm 1900 [@planck1901]. Tập Q1 rút ra phổ này từ ý tưởng lượng tử, [[planck-law>]], còn ở đây ta phát biểu và dùng nó. Xét một vật đen ở nhiệt độ $T$. Công suất mà nó phát ra trên một đơn vị diện tích bề mặt, trên một đơn vị bước sóng và trên một đơn vị góc khối là độ chói phổ
$$ B_\lambda(T) = \frac{2 h c^2}{\lambda^5} \, \frac{1}{e^{hc/(\lambda k_\mathrm{B} T)} - 1} , $$ {#eq:spc-planck}
với hằng số Planck $h = \const{h}$, tốc độ ánh sáng $c$ và hằng số Boltzmann $k_\mathrm{B} = \const{k_B}$. Một mặt phẳng phát ra $\pi B_\lambda$ trên một đơn vị diện tích và trên một đơn vị bước sóng vào nửa không gian phía trước nó. Đây là đại lượng của các đường cong dưới đây.

@fig:spc-planck-linear cho thấy các đường cong ở ba nhiệt độ. Mỗi đường tăng dốc từ gần như bằng không ở bước sóng ngắn, đạt đỉnh rồi giảm chậm vào vùng hồng ngoại. Khi vật nóng lên, có hai điều xảy ra: nó phát ra nhiều hơn ở mọi bước sóng, và đỉnh dịch về phía bước sóng ngắn hơn. Mức tăng rất nhanh. Ở đỉnh, vật ở $\qty{10000}{K}$ phát ra gấp $(10000/3000)^5 = 412$ lần vật ở $\qty{3000}{K}$ tại đỉnh của chính nó.

::: figure fig:spc-planck-linear {fig=a1-05-planck-linear width=1 interactive=spc-planck}
Công suất mà một mét vuông của vật đen phát ra trên mỗi nanômét bước sóng, $\pi B_\lambda$, ở 3000 K, 5800 K và 10 000 K, theo @eq:spc-planck, trên các trục tuyến tính. Vùng nhìn thấy được vẽ thành một dải màu dọc theo trục bước sóng. Các chấm đánh dấu các đỉnh, ở 966 nm, 500 nm và 290 nm. Đỉnh của đường 10 000 K cao gấp 412 lần đỉnh của đường 3000 K, và ở thang này đường 3000 K chỉ là một nét mảnh sát trục.
:::

Vì thế trên các trục tuyến tính, đường cong lạnh biến mất. Thang logarit trên cả hai trục cho thấy cả ba đường cùng lúc, @fig:spc-planck-log. Ở đó ba đường có cùng hình dạng, dịch sang trái và lên trên khi $T$ tăng, và không bao giờ cắt nhau. Về phía bước sóng dài, mỗi đường giảm theo $1/\lambda^4$, tức là một đường thẳng có hệ số góc $-4$.

::: figure fig:spc-planck-log {fig=a1-05-planck-log width=1}
Ba đường cong như ở @fig:spc-planck-linear, $\pi B_\lambda$ ở 3000 K, 5800 K và 10 000 K, trên thang logarit của cả bước sóng, từ 100 nm đến 100 µm, và công suất. Ba đường có cùng hình dạng, dịch về phía bước sóng ngắn hơn và lên trên khi nhiệt độ tăng, và chúng không bao giờ cắt nhau. Các chấm đánh dấu các đỉnh. Vùng ánh sáng nhìn thấy được tô bóng.
:::

Vậy vì sao vật lạnh trông màu cam còn vật nóng lại ngả xanh? Mắt chỉ thấy phần đường cong nằm trong vùng nhìn thấy. Ở $\qty{3000}{K}$, đường cong đi lên qua vùng này, nên màu đỏ trội hơn và ánh sáng trông màu cam. Ở $\qty{5800}{K}$, đường cong gần như phẳng qua vùng này, và ánh sáng trông trắng. Ở $\qty{10000}{K}$, nó đi xuống qua vùng này, và ánh sáng ngả xanh. Đó chính là dải màu của @fig:spc-colour-temperature.

## Định luật Wien

Nhiệt độ càng cao, đỉnh càng dịch về phía bước sóng ngắn. Có quy tắc nào cho biết nó dịch bao xa không? Năm 1893 Wilhelm Wien tìm ra một quy tắc: tích của bước sóng tại đỉnh với nhiệt độ là như nhau với mọi vật đen [@wien1893]. Định luật Planck cho giá trị của tích này.

::: derivation der:spc-wien (Đỉnh của đường cong Planck)
Đặt $x = hc/(\lambda k_\mathrm{B} T)$. Khi đó $1/\lambda^5 = (k_\mathrm{B} T x / hc)^5$, và @eq:spc-planck trở thành
$$ B_\lambda = \frac{2 k_\mathrm{B}^5 T^5}{h^4 c^3} \, \frac{x^5}{e^x - 1} . $$
Ở một $T$ cố định, đỉnh nằm ở chỗ $g(x) = x^5/(e^x - 1)$ lớn nhất. Đạo hàm của nó bằng không khi $5x^4(e^x - 1) = x^5 e^x$, tức là khi $x = 5(1 - e^{-x})$. Bắt đầu với $x = 5$ và thay mỗi giá trị trở lại vế phải: các giá trị dần ổn định ở $x = 4{,}965$. Vậy đỉnh nằm ở $hc/(\lambda_\mathrm{max} k_\mathrm{B} T) = 4{,}965$, và
$$ \lambda_\mathrm{max} T = \frac{hc}{4.965\,k_\mathrm{B}} = \const{b} . $$
:::

Kết quả là định luật dịch chuyển Wien, [[wien-displacement-law>]]:
$$ \lambda_\mathrm{max} T = b , \qquad b = \const{b} . $$ {#eq:spc-wien}
Với $b$ tính bằng mét kelvin, vật ở $\qty{1000}{K}$ có đỉnh ở $\qty{2.90}{\mu m}$, còn vật ở $\qty{10000}{K}$ có đỉnh ở $\qty{290}{nm}$. Vẽ theo $1/T$, đỉnh nằm trên một đường thẳng đi qua gốc tọa độ, với hệ số góc $b$, @fig:spc-wien-line. Định luật đúng cho vật đen, và $\lambda_\mathrm{max}$ là đỉnh của công suất trên một đơn vị bước sóng. Đồ thị theo đơn vị tần số có đỉnh ở chỗ khác, như Tập Q1 cho thấy.

::: figure fig:spc-wien-line {fig=a1-05-wien-line width=0.8}
Bước sóng của đỉnh, $\lambda_\mathrm{max}$, theo $1/T$ của một vật đen, từ @eq:spc-wien: một đường thẳng đi qua gốc tọa độ với hệ số góc $b$. Các chấm là dây tóc bóng đèn ở 2800 K, Betelgeuse ở 3650 K, Mặt Trời ở 5772 K và Rigel ở 12 000 K. Vùng ánh sáng nhìn thấy được tô bóng; đỉnh của Betelgeuse và của dây tóc nằm trong vùng hồng ngoại, còn đỉnh của Rigel nằm trong vùng tử ngoại.
:::

::: example ex:spc-sun-peak (Nhiệt độ của Mặt Trời từ đỉnh phổ)
Coi bề mặt Mặt Trời là một vật đen có đường cong đạt đỉnh ở $\lambda_\mathrm{max} = \qty{502}{nm}$. Tìm nhiệt độ của nó.

Theo @eq:spc-wien,
$$ T = \frac{b}{\lambda_\mathrm{max}} = \frac{\const{b}}{\qty{502e-9}{m}} = \qty{5.77e3}{K} . $$
Đỉnh nằm trong vùng lục, ở giữa vùng nhìn thấy. Thế nhưng Mặt Trời không có màu lục: đường cong của nó gần như phẳng qua vùng nhìn thấy, và hỗn hợp của mọi màu trông có màu trắng.
:::

::: example ex:spc-betelgeuse-rigel (Betelgeuse và Rigel)
Giả sử ánh sáng của Betelgeuse đạt đỉnh ở $\qty{0.80}{\mu m}$ và ánh sáng của Rigel ở $\qty{0.24}{\mu m}$. Đây là những giá trị tròn, được chọn cho khớp với các nhiệt độ mà những nghiên cứu chi tiết về phổ của hai sao cho ra. Tìm các nhiệt độ từ định luật Wien, và cho biết mỗi đỉnh nằm ở đâu.

Theo @eq:spc-wien, với Betelgeuse
$$ T = \frac{\const{b}}{\qty{0.80e-6}{m}} = \qty{3.6e3}{K} , $$
và với Rigel $T = \const{b}/\qty{0.24e-6}{m} = \qty{1.2e4}{K}$. Việc khớp phổ với các mô hình lớp ngoài của sao cho $\qty{3650}{K}$ với Betelgeuse [@levesque2005] và $\qty{12000}{K}$ với Rigel [@przybilla2006]. Đỉnh của Betelgeuse nằm trong vùng hồng ngoại gần, quá đầu đỏ của vùng nhìn thấy. Đỉnh của Rigel nằm trong vùng tử ngoại, mà không khí hấp thụ (@sec:tel-across-spectrum), nên chỉ đo được từ không gian.
:::

## Định luật Stefan-Boltzmann

Định luật Wien chỉ dùng vị trí của đỉnh, nhưng cả đường cong còn cho biết nhiều hơn. Diện tích dưới đường cong $\pi B_\lambda$ là tổng công suất mà một mét vuông bề mặt phát ra, ở mọi bước sóng. Trong @fig:spc-planck-linear, diện tích này tăng nhanh theo nhiệt độ. Nhanh đến mức nào? Năm 1879, từ các phép đo trên vật nóng, Josef Stefan tìm ra rằng công suất tăng theo lũy thừa bậc bốn của nhiệt độ tuyệt đối [@stefan1879]. Ludwig Boltzmann rút ra định luật này từ nhiệt động lực học năm 1884 [@boltzmann1884]. Diện tích dưới đường cong Planck cho đúng định luật đó, kèm theo cả hằng số, [[stefan-boltzmann-law>]]:
$$ M = \sigma T^4 , \qquad \sigma = \const{sigma} . $$ {#eq:spc-stefan}
Ở đây $M$ là công suất mà một mét vuông bề mặt của một vật đen ở nhiệt độ $T$ phát ra. Định luật đúng cho một vật đen. Một bề mặt thật phát ra ít hơn, một phần của $\sigma T^4$ mà Tập Q1 gọi là hệ số phát xạ của nó. @exr:spc-stefan-program kiểm tra định luật bằng cách cộng diện tích dưới đường cong với một chương trình ngắn.

Trên thang logarit, định luật là một đường thẳng có hệ số góc 4, @fig:spc-stefan. Nhiệt độ tăng gấp đôi thì công suất trên mỗi mét vuông tăng $2^4 = 16$ lần. Ngay cả vật ở nhiệt độ phòng, $\qty{300}{K}$, cũng phát ra $\qty{459}{W}$ từ mỗi mét vuông, toàn bộ trong vùng hồng ngoại. Ở đầu kia, mỗi mét vuông của Rigel phát ra gấp $(12000/3650)^4 = 117$ lần một mét vuông của Betelgeuse.

::: figure fig:spc-stefan {fig=a1-05-stefan width=0.8}
Công suất mà một mét vuông của vật đen phát ra, $M = \sigma T^4$ theo @eq:spc-stefan, theo nhiệt độ, trên thang logarit của cả hai. Đường thẳng có hệ số góc 4: nhiệt độ gấp mười lần cho công suất gấp $10^4$ lần. Các chấm đánh dấu một vật ở nhiệt độ phòng (300 K), một mâm bếp điện (800 K), một dây tóc bóng đèn (2800 K), Betelgeuse (3650 K), Mặt Trời (5772 K) và Rigel (12 000 K).
:::

::: example ex:spc-sun-power (Công suất của một mét vuông Mặt Trời)
Tìm công suất mà một mét vuông bề mặt Mặt Trời phát ra, coi nó là một vật đen ở $\qty{5772}{K}$. Nhân với diện tích bề mặt, với bán kính $R_\odot = \const{R_sun}$, và so sánh với độ trưng của Mặt Trời.

Theo @eq:spc-stefan,
$$ M = \sigma T^4 = \const{sigma} \times (\qty{5772}{K})^4 = \qty{6.294e7}{W/m^2} . $$
Mỗi mét vuông phát ra khoảng 63 megaoát. Bề mặt có diện tích $4\pi R_\odot^2 = \qty{6.082e18}{m^2}$, nên toàn bộ Mặt Trời phát ra $\qty{6.294e7}{W/m^2} \times \qty{6.082e18}{m^2} = \qty{3.828e26}{W}$. Đây là độ trưng của Mặt Trời ở Chương 4, $\qty{3.828e26}{W}$ [@prsa2016]. Hai giá trị khớp nhau đến bốn chữ số vì giá trị $\qty{5772}{K}$ được định nghĩa từ độ trưng và bán kính, như phần sau cho thấy.
:::

## Nhiệt độ bề mặt Mặt Trời

Mặt Trời có phải là vật đen không? Nó gần với vật đen, nhưng không hoàn toàn là vật đen. @fig:spc-sun-am0 đặt phổ đo được của ánh sáng Mặt Trời phía trên lớp không khí cạnh đường cong của một vật đen. Vật đen ấy ở $\qty{5772}{K}$, có kích thước bằng Mặt Trời và được nhìn từ $\qty{1}{au}$. Hai đường khớp nhau tốt trong vùng đỏ và vùng hồng ngoại. Nhưng trong vùng tử ngoại, Mặt Trời phát ra ít hơn, còn trong vùng lam thì nhiều hơn. Nhiều vạch tối cắt vào đường cong đo được, phần lớn ở vùng lam và tím, và @sec:spc-sun-lines sẽ đọc các vạch này.

::: figure fig:spc-sun-am0 {fig=a1-05-sun-am0 width=1}
Phổ của ánh sáng Mặt Trời phía trên lớp không khí ở 1 au, trên mỗi micrômét bước sóng, từ 0,2 µm đến 2,5 µm, theo bảng chuẩn ASTM E-490 [@astm2000]. Đường nét đứt là phổ của một vật đen ở 5772 K có bán kính bằng Mặt Trời, ở cùng khoảng cách. Vùng nhìn thấy được vẽ thành một dải màu dọc theo trục bước sóng. Đường đo được lởm chởm với các vạch tối và có điểm cao nhất ở 0,4505 µm. Đỉnh của vật đen ở 0,502 µm.
:::

Vậy đỉnh phổ có cho ta nhiệt độ của Mặt Trời không? Điểm cao nhất của phổ đo được nằm ở $\qty{0.4505}{\mu m}$ [@astm2000]. Định luật Wien đổi nó thành $\const{b}/\qty{0.4505e-6}{m} = \qty{6432}{K}$, cao hơn nhiều so với $\qty{5772}{K}$. Đỉnh rơi đúng vào chỗ mà các vạch tối và các lớp ở những độ sâu khác nhau của Mặt Trời làm biến dạng đường cong nhiều nhất. Với một ngôi sao thật, đỉnh phổ chỉ là nhiệt kế thô.

Tổng công suất là nhiệt kế tốt hơn. Phía trên lớp không khí, ánh sáng Mặt Trời mang $F = \qty{1361}{W/m^2}$ đến Trái Đất [@kopp2011], và từ đó Chương 4 đã tìm ra độ trưng của Mặt Trời (@eq:tel-luminosity). Chia độ trưng cho diện tích bề mặt Mặt Trời, ta được $M$. Khi đó @eq:spc-stefan cho $T = \qty{5772}{K}$, @exr:spc-sun-from-flux. Nhiệt độ của vật đen phát ra cùng công suất trên mỗi mét vuông như một ngôi sao là [[effective-temperature>]] của ngôi sao đó. Với Mặt Trời, giá trị này là $\qty{5772}{K}$, do IAU ấn định năm 2015 [@prsa2016].

::: check chk:spc-blackbody
1. Một vật nóng phát sáng đỏ sẫm, và một vật khác phát sáng trắng vàng. Vật nào nóng hơn?
2. Một vật đen có đỉnh ở $\qty{1.0}{\mu m}$. Tìm nhiệt độ của nó.
3. Nhiệt độ của một vật đen tăng gấp đôi. Công suất từ mỗi mét vuông tăng bao nhiêu lần, và bước sóng của đỉnh thay đổi bao nhiêu lần?
4. Một kính thiên văn trên mặt đất có đo được đỉnh phổ của Rigel không? Vì sao?
5. Vì sao nhiệt độ hiệu dụng của Mặt Trời được tìm từ tổng công suất của nó, chứ không từ điểm cao nhất của phổ đo được?
:::
