---
title: "Thí nghiệm: một kính quang phổ bằng đĩa DVD"
source: content/A1-astronomy/05-spectra/06-spc-dvd-lab.md
source_hash: "51a72ecb"
translator: agent:m1ch12
reviewed_by: ""
---

Bạn có thể tự mình thấy các vạch của chương này không? Một cái hộp, một mảnh đĩa DVD và một chiếc điện thoại đủ làm thành kính quang phổ cho thấy các vạch sáng của @sec:spc-lines và các vạch tối của @sec:spc-sun-lines. Q1 làm một chiếc trong đó ánh sáng chiếu vuông góc vào đĩa DVD còn camera xoay đi $\qty{50}{°}$ (@lab:cri-phone-spectrometer). Thí nghiệm này thì đặt nghiêng đĩa DVD, để điện thoại có thể nhìn thẳng vào nó. Trước hết bạn hiệu chuẩn các điểm ảnh trên các vạch thuỷ ngân của đèn huỳnh quang. Sau đó bạn đọc vạch của đèn đường natri, đỉnh phổ của đèn LED trắng và các vạch tối của bầu trời.

## Đĩa DVD đặt nghiêng

Đĩa DVD phải đặt nghiêng vì cách nó tách ánh sáng thành các màu. Đĩa DVD lưu dữ liệu dọc theo một đường xoắn ốc có các vòng cách nhau $d = \qty{740}{nm}$, như ở Q1. Vì thế một mảnh nhỏ của đĩa hoạt động như cách tử có 1351 vạch trên một milimét (@sec:spc-prism-grating). Ánh sáng chiếu vuông góc vào đĩa sẽ đi ra dưới những góc lớn. Theo @eq:spc-grating với $m = 1$, vạch lục của thuỷ ngân ở $\qty{546.1}{nm}$ đi ra ở $\qty{47.6}{°}$, còn ánh sáng đỏ $\qty{700}{nm}$ ở $\qty{71.1}{°}$. Camera nhìn thẳng vào đĩa DVD sẽ không thấy chút ánh sáng nào trong số đó.

Vậy hãy cho ánh sáng của khe tới dưới góc $\alpha$ so với pháp tuyến của đĩa DVD, @fig:spc-lab-setup. Khi đó phương trình cách tử có thêm một số hạng.

::: derivation der:spc-lab-oblique (Cách tử đặt nghiêng)
Lấy hai vạch kề nhau của cách tử, cách nhau $d$, và gọi A là vạch gần khe hơn. Ánh sáng của khe tới A trước, sớm hơn vạch bên cạnh một quãng đường $d\sin\alpha$. Ánh sáng đi ra dưới góc $\theta$ so với pháp tuyến, nghiêng về phía ánh sáng tới, có đường đi từ A ngắn hơn nữa, thêm $d\sin\theta$. Sóng của mọi vạch cộng lại khi toàn bộ độ sớm này bằng một số nguyên $m$ lần bước sóng:
$$ d\,(\sin\alpha + \sin\theta) = m\lambda . $$ {#eq:spc-lab-oblique}
Một góc $\theta$ ở phía bên kia pháp tuyến được tính là âm. Với $\alpha = 0$, đây là @eq:spc-grating.
:::

Độ nghiêng làm thay đổi điều đó. Ở bậc một, bước sóng $\lambda = d\sin\alpha$ giờ đi ra dọc theo pháp tuyến. Với $\alpha = \qty{45}{°}$ bước sóng này là $\qty{523.3}{nm}$, một màu lục, và các bước sóng lân cận đi ra dưới những góc nhỏ. Theo @eq:spc-lab-oblique, vạch tím của thuỷ ngân ở $\qty{404.7}{nm}$ đi ra ở $\theta = \qty{-9.2}{°}$, vạch lục ở $\qty{1.8}{°}$ và ánh sáng đỏ $\qty{700}{nm}$ ở $\qty{13.8}{°}$. Điện thoại mô hình của thí nghiệm ở Chương 6 nhìn được $\qty{33.7}{°}$ về mỗi phía của trục. Nhờ vậy cả quang phổ nhìn thấy nằm vừa ở giữa ảnh. Ở bậc không, $m = 0$, ánh sáng đi thẳng qua đĩa DVD ở $\theta = -\alpha$.

::: figure fig:spc-lab-setup {fig=a1-05-lab-setup width=0.9}
Kính quang phổ bằng đĩa DVD nhìn từ trên xuống, hình vẽ không theo tỉ lệ. Ánh sáng của khe đi dọc theo ống và gặp mảnh DVD dưới góc $\alpha = \qty{45}{°}$ so với pháp tuyến của nó. Bậc một đi ra dưới góc $\theta$, @eq:spc-lab-oblique, vẽ đúng góc từ $\qty{405}{nm}$ đến $\qty{700}{nm}$, vào camera của điện thoại, vốn nhìn dọc theo pháp tuyến. Bậc không không tới điện thoại.
:::

Liệu một bậc khác có làm hỏng ảnh không? Độ nghiêng cũng tạo chỗ cho bậc hai, nơi $d\,(\sin\alpha + \sin\theta) = 2\lambda$. Vì $\sin\theta$ không quá 1, bậc này chỉ có với các bước sóng dưới $d\,(\sin\alpha + 1)/2 = \qty{631.6}{nm}$. Trong ảnh, bậc hai chỉ chứa ánh sáng tím và lam dưới $\qty{466.9}{nm}$, và phần đó nằm ngoài đầu đỏ của bậc một. Bậc không, ở $\qty{-45}{°}$, không vào ảnh, nên trong ảnh không có hai bậc nào chồng lên nhau.

## Từ điểm ảnh đến bước sóng

Ảnh ghi lại các hướng chứ không ghi bước sóng, nên ta cần mối liên hệ giữa hai thứ đó. Như trong thí nghiệm ở Chương 6, ánh sáng đi dưới góc $\theta$ so với trục camera rơi vào điểm ảnh
$$ x = x_0 + f\tan\theta , $$ {#eq:spc-lab-pixel}
đếm dọc theo một hàng của ảnh, trong đó $x_0$ là điểm ảnh của trục và $f$ là tiêu cự của camera tính bằng điểm ảnh. Gần giữa ảnh $\theta$ nhỏ, nên $\sin\theta$ gần bằng $\tan\theta$. Khi đó bậc một của @eq:spc-lab-oblique trở thành một đường thẳng, $\lambda \approx d\sin\alpha + (d/f)(x - x_0)$.

Hệ số góc $d/f$ là bước tăng của bước sóng từ một điểm ảnh sang điểm ảnh kế tiếp. Với đĩa DVD và điện thoại mô hình, có $f = 3000$ điểm ảnh, bước này bằng $\qty{0.2467}{nm}$ trên một điểm ảnh, và khoảng từ $\qty{400}{nm}$ đến $\qty{700}{nm}$ trải trên 1245 điểm ảnh. Nhưng các bước không đều nhau: càng ra xa, chúng càng nhỏ lại. Một góc quay nhỏ $\Delta\theta$ dời vạch đi $f\,\Delta\theta/\cos^2\theta$ điểm ảnh và dời bước sóng đi $d\cos\theta\,\Delta\theta$. Vậy mỗi điểm ảnh ứng với $(d/f)\cos^3\theta$. Ở $\qty{700}{nm}$, nơi $\theta = \qty{13.8}{°}$, giá trị này là $\qty{0.2259}{nm}$, ít hơn 8 phần trăm so với ở giữa.

Vì vậy đường thẳng qua các vạch thuỷ ngân chỉ là một mô hình của phép hiệu chuẩn, không phải định luật chính xác. Trong mô hình của thí nghiệm này, nó tốt đến khoảng $\qty{0.5}{nm}$ giữa $\qty{405}{nm}$ và $\qty{579}{nm}$, và kém hơn ra ngoài khoảng đó. Nhưng nó có một cái lợi: bạn không cần biết $d$, $\alpha$, $f$ hay $x_0$, vì các vạch thuỷ ngân đã xác định đường thẳng.

Hai vạch phải cách nhau bao xa thì mới hiện thành hai? Mỗi vạch trên ảnh là ảnh của khe (@sec:spc-prism-grating). Khe rộng $\qty{0.3}{mm}$ đặt cách đĩa DVD $\qty{15}{cm}$ chắn một góc $\qty{0.002}{rad}$. Với một bước sóng cho trước, @eq:spc-lab-oblique biến một thay đổi nhỏ của $\alpha$ thành một thay đổi của $\theta$ nhỏ hơn theo thừa số $\cos\alpha/\cos\theta$. Vì vậy gần giữa ảnh, ảnh của khe rộng 4,2 điểm ảnh, khoảng $\qty{1.0}{nm}$. Cặp vạch vàng của thuỷ ngân cách nhau $\qty{2.11}{nm}$, tức 8,6 điểm ảnh, nên hiện thành hai vạch. Còn các vạch D của natri cách nhau $\qty{0.60}{nm}$, chỉ 2,5 điểm ảnh, nên nhập thành một. Độ phân giải khoảng $\qty{1}{nm}$ này phù hợp với máy quang phổ của Q1.

::: example ex:spc-lab-sodium (Một đèn natri từ hai vạch)
Một bức ảnh đầu tiên cho thấy vạch tím của thuỷ ngân, $\qty{404.6565}{nm}$ trong không khí, ở điểm ảnh 1512 và vạch lục, $\qty{546.0750}{nm}$, ở điểm ảnh 2091 [@kramida2026]. Một đèn đường natri áp suất thấp cho một vạch vàng ở điểm ảnh 2268. Mỗi điểm ảnh được đọc với sai số 1 điểm ảnh. Coi phép hiệu chuẩn là thẳng. Bước sóng của vạch vàng là bao nhiêu?

Bước tăng của bước sóng cho mỗi điểm ảnh là
$$ k = \frac{\qty{546.0750}{nm} - \qty{404.6565}{nm}}{2091 - 1512} = \frac{\qty{141.4185}{nm}}{579} = \qty{0.244246}{nm} $$
trên một điểm ảnh, và vạch vàng nằm xa hơn vạch tím $2268 - 1512 = 756$ điểm ảnh:
$$ \lambda = \qty{404.6565}{nm} + \qty{0.244246}{nm} \times 756 = \qty{589.31}{nm} . $$
Một sai số một điểm ảnh khi đọc vạch vàng làm $\lambda$ dời đi $k = \qty{0.244}{nm}$. Ở vạch tím nó làm $\lambda$ dời đi $k \times (2268 - 2091)/579 = \qty{0.075}{nm}$, và ở vạch lục $k \times 756/579 = \qty{0.319}{nm}$. Các sai số này độc lập, nên chúng cộng theo căn của tổng bình phương thành $\qty{0.41}{nm}$, và $\lambda = \qty{589.31}{nm} \pm \qty{0.41}{nm}$.

NIST cho các vạch D của natri ở $\qty{588.995}{nm}$ và $\qty{589.592}{nm}$ trong không khí [@kramida2026]. Kết quả nằm giữa chúng, cách cả hai trong phạm vi độ bất định của nó. Kính quang phổ cho thấy một vạch, vì hai vạch gần nhau hơn độ phân giải khoảng $\qty{1}{nm}$ của nó.
:::

## Thí nghiệm

::: lab lab:spc-dvd-spectroscope (Một kính quang phổ bằng đĩa DVD) {kind=home kit=phone}
*Mục tiêu.* Làm một kính quang phổ từ một cái hộp, một mảnh đĩa DVD và một chiếc điện thoại, và hiệu chuẩn các điểm ảnh của nó trên năm vạch của thuỷ ngân. Rồi đo vạch của một đèn đường natri, đỉnh lam của một đèn LED trắng và các vạch tối của bầu trời.

*Dụng cụ.* Một điện thoại. Một đĩa DVD ghi được mà bạn không còn cần, hoặc một cách tử truyền qua có 500 hoặc 1000 vạch trên một milimét. Một cái hộp hoặc một cái ống dài khoảng $\qty{15}{cm}$, bìa đen, một dao rọc giấy, kéo, băng dính và một ê ke $\qty{45}{°}$. Một đèn huỳnh quang compact hoặc một bóng đèn tuýp huỳnh quang trong máng đèn của nó. Một đèn LED trắng, một đèn đường natri và bầu trời xanh. Một trình sửa ảnh cho thấy vị trí của con trỏ theo điểm ảnh.

*Lắp đặt.*

1. Làm một cách tử trong suốt rộng khoảng $\qty{2}{cm}$ từ đĩa DVD như Q1 làm: tách hai lớp nhựa và bóc màng chất nhuộm hoặc kim loại ra bằng băng dính (@lab:cri-phone-spectrometer).
2. Dùng ê ke cắt một đầu hộp nghiêng $\qty{45}{°}$ so với chiều dài của nó. Dán cách tử lên một lỗ ở đầu nghiêng này, với các rãnh song song với khe. Các rãnh chạy theo các vòng tròn của đĩa.
3. Ở đầu kia, dán hai mảnh bìa đen lên một lỗ, với hai mép thẳng cách nhau khoảng $\qty{0.3}{mm}$, bằng độ dày ba tờ giấy. Đây là khe, cách cách tử $\qty{15}{cm}$.
4. Giữ camera của điện thoại áp sát vào cách tử, để nó nhìn dọc theo pháp tuyến của đĩa DVD, @fig:spc-lab-setup, và dán điện thoại vào hộp để nó không dịch chuyển giữa các bức ảnh.
5. Tắt đèn flash và HDR, đặt mức thu phóng 1×, và khoá tiêu điểm và độ phơi sáng, trên phần lớn điện thoại bằng cách chạm và giữ trên màn hình.

*Các bước.*

1. Giữ khe cách đèn huỳnh quang khoảng $\qty{0.5}{m}$. Quang phổ nằm ngang qua giữa ảnh: một dải màu có một vạch tím mờ, một vạch lam, một vạch lục sáng và một cặp vạch vàng sát nhau, @fig:spc-lab-mercury. Chụp ba bức ảnh.
2. Chọn một hàng điểm ảnh đi qua giữa các vạch, và đọc điểm ảnh tại đỉnh của mỗi vạch. Dùng cùng một hàng trong mọi bức ảnh.
3. Không xê dịch điện thoại trên hộp, chụp một đèn đường natri vào ban đêm từ vỉa hè, một đèn LED trắng, và bầu trời xanh ở xa Mặt Trời.
4. Cuối cùng chụp lại đèn huỳnh quang. Nếu các vạch của nó dời đi hơn một điểm ảnh thì điện thoại đã dịch chuyển, và phép hiệu chuẩn của bước 2 không còn đúng.

*Xử lí số liệu.*

1. Tìm điểm ảnh trung bình $\bar{x}$ và bước sóng trung bình $\bar{\lambda}$ của năm vạch thuỷ ngân, và khớp đường thẳng
$$ \lambda = \bar{\lambda} + k\,(x - \bar{x}) , $$ {#eq:spc-lab-line}
bằng phương pháp bình phương tối thiểu, với một bảng tính hoặc một máy tính bỏ túi. Các phần dư là các bước sóng trừ đi đường thẳng. Độ lệch chuẩn $s$ của chúng là căn bậc hai của tổng bình phương của chúng chia cho $5 - 2 = 3$, vì đường thẳng có hai tham số, và hệ số góc có độ bất định $\sigma_k = s/\sqrt{\sum (x - \bar{x})^2}$, với tổng lấy trên năm vạch.
2. Khi đó một vạch ở điểm ảnh $x$, đọc với sai số $\sigma_x$, có độ bất định $\sigma_\lambda$ với
$$ \sigma_\lambda^2 = \frac{s^2}{5} + (x - \bar{x})^2\,\sigma_k^2 + k^2\sigma_x^2 . $$ {#eq:spc-lab-sigma}
Số hạng thứ nhất là độ bất định của đường thẳng tại điểm trung bình của nó, số hạng thứ hai là của hệ số góc, và số hạng thứ ba là của phép đọc. @eq:spc-lab-sigma đúng khi năm phép đọc có các sai số độc lập cùng độ lớn và phép hiệu chuẩn là thẳng. Khi viết quanh điểm trung bình, $\bar{\lambda}$ và $k$ không tương quan, nên công thức không cần số hạng hiệp phương sai.
3. So sánh các bước sóng với bước sóng của NIST, trong không khí, và cho biết mỗi giá trị có phù hợp trong phạm vi độ bất định của nó không.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng đến từ một đĩa DVD mô hình với $d = \qty{740}{nm}$ ở $\alpha = \qty{45}{°}$ trước điện thoại mô hình, với các vạch rộng 4 điểm ảnh và một sai số đọc ngẫu nhiên 1 điểm ảnh. Điện thoại và cái hộp của bạn khác, nên các số của bạn cũng sẽ khác.

| vạch của thuỷ ngân, trong không khí (nm) | 404,6565 | 435,8335 | 546,0750 | 576,9610 | 579,0670 |
| --- | --- | --- | --- | --- | --- |
| điểm ảnh $x$ | 1512 | 1643 | 2091 | 2220 | 2228 |
| phần dư (nm) | 0,32 | $-0{,}48$ | 0,40 | $-0{,}20$ | $-0{,}04$ |

::: figure fig:spc-lab-mercury {fig=a1-05-lab-mercury width=1}
Một hàng mô phỏng của ảnh một đèn huỳnh quang, không phải một phép đo: độ sáng theo điểm ảnh $x$, với hàng ảnh vẽ thành một dải màu phía trên. Năm vạch của thuỷ ngân mang bước sóng trong không khí tính bằng nanômét [@kramida2026] và điểm ảnh của chúng trong bản ghi mẫu. Các đỉnh rộng hơn đến từ bột huỳnh quang của đèn, như ở Q1.
:::

Phép khớp cho $\bar{x} = 1938{,}8$, $\bar{\lambda} = \qty{508.519}{nm}$ và $k = \qty{0.24410}{nm}$ trên một điểm ảnh, @fig:spc-lab-fit. Năm phần dư có tổng bình phương $\qty{0.538}{nm^2}$, nên $s = \sqrt{\qty{0.538}{nm^2}/3} = \qty{0.423}{nm}$, và $s/\sqrt{5} = \qty{0.189}{nm}$. Với $\sum (x - \bar{x})^2 = 455531$, $\sigma_k = 0{,}423/675 = \qty{0.000627}{nm}$ trên một điểm ảnh.

::: figure fig:spc-lab-fit {fig=a1-05-lab-fit width=1}
Phép hiệu chuẩn của bản ghi mẫu, từ các số đọc mô phỏng. (a) Bước sóng của năm vạch thuỷ ngân theo điểm ảnh của chúng, với đường thẳng của @eq:spc-lab-line đi qua điểm trung bình (vòng tròn rỗng). (b) Các phần dư, mỗi phần dư có một thanh bằng $k$ nhân với sai số đọc 1 điểm ảnh, và các đường nét đứt ở $\pm s = \pm\qty{0.42}{nm}$.
:::

Đèn natri áp suất thấp cho một vạch ở điểm ảnh 2268, cách $\bar{x}$ là $329{,}2$ điểm ảnh. Theo @eq:spc-lab-line nó nằm ở $\qty{508.519}{nm} + \qty{0.24410}{nm} \times 329{,}2 = \qty{588.88}{nm}$. Theo @eq:spc-lab-sigma, với $\sigma_x = 1$ điểm ảnh,
$$ \sigma_\lambda^2 = (\qty{0.189}{nm})^2 + (329.2 \times \qty{0.000627}{nm})^2 + (\qty{0.244}{nm})^2 = \qty{0.138}{nm^2} , $$
nên $\lambda = \qty{588.88}{nm} \pm \qty{0.37}{nm}$. Giá trị này phù hợp với D2 ở $\qty{588.995}{nm}$, và hai vạch D nhập vào nó. Đường thẳng được viết quanh điểm trung bình để tránh số hạng hiệp phương sai. Nếu viết với tung độ gốc tại điểm ảnh 0, cùng đường thẳng đó có tung độ gốc cách số liệu 1939 điểm ảnh. Tung độ gốc ấy tương quan với hệ số góc theo hệ số tương quan $-0{,}988$, nên cần đến số hạng hiệp phương sai. Thiếu số hạng này, độ bất định do phép khớp ở vạch natri sẽ ra $\qty{1.88}{nm}$ thay vì $\qty{0.28}{nm}$.

Các nguồn sáng khác của bản ghi mẫu, với độ bất định của @eq:spc-lab-sigma:

| nguồn sáng | điểm ảnh $x$ | $\lambda$ (nm) | so với (nm) | hiệu (nm) |
| --- | --- | --- | --- | --- |
| LED trắng, đỉnh lam | 1710 | $452{,}67 \pm 0{,}34$ | $452{,}2 \pm 0{,}6$, Q1 | $+0{,}5$ |
| bầu trời, F | 1850 | $486{,}84 \pm 0{,}31$ | 486,135, H$\beta$ | $+0{,}71$ |
| bầu trời, b | 1974 | $517{,}11 \pm 0{,}31$ | 517,268, b2 của magiê | $-0{,}16$ |
| bầu trời, D | 2268 | $588{,}88 \pm 0{,}37$ | 588,995, D2 của natri | $-0{,}12$ |
| bầu trời, C | 2549 | $657{,}47 \pm 0{,}49$ | 656,279, H$\alpha$ | $+1{,}19$ |

Đỉnh lam của LED phù hợp với Q1, và các chỗ lõm b và D phù hợp với NIST [@kramida2026]. Nhưng F và C cao hơn 2,3 và 2,4 độ lệch chuẩn. Vì sao? Phép hiệu chuẩn thật thì cong, còn đường khớp thì thẳng. Trong mô hình của thí nghiệm này, đường thẳng đọc dài hơn $\qty{0.51}{nm}$ ở $\qty{486}{nm}$, và dài hơn $\qty{1.32}{nm}$ ở $\qty{656}{nm}$, ngoài vạch thuỷ ngân cuối cùng. Trừ đi phần cong ấy, F và C chỉ lệch $\qty{0.20}{nm}$ và $\qty{-0.14}{nm}$, tức là phù hợp.

Quang phổ của mỗi đèn cho thấy đèn tạo ra ánh sáng như thế nào, @fig:spc-lab-lamps. Đèn natri áp suất thấp có màu vàng thuần, vì gần như toàn bộ ánh sáng của nó nằm trong các vạch D. Đèn natri áp suất cao thì khác: nó cho một dải rộng có khoảng tối ở $\qty{589}{nm}$. Áp suất làm các vạch D rộng ra, và natri lạnh hơn ở gần thành đèn hấp thụ phần giữa của chúng, theo định luật thứ ba của Kirchhoff (@sec:spc-lines). Phần lớn ánh sáng đi ra ở cánh đỏ [@nijdam2022]. Đèn LED trắng cho một đỉnh lam hẹp từ chip và một dải rộng từ bột huỳnh quang. Đèn đường bằng LED trắng cũng cho quang phổ như thế, không có vạch natri.

::: figure fig:spc-lab-lamps {fig=a1-05-lab-lamps width=1}
Các quang phổ mô phỏng như điện thoại mô hình ghi lại, không phải phép đo, mỗi quang phổ chia cho đỉnh của chính nó. (a) Một đèn natri áp suất thấp với một vạch ở $\qty{589}{nm}$, và một mô hình đèn áp suất cao [@nijdam2022], nét đứt. (b) Một đèn LED trắng. (c) Bầu trời xanh: atlas của Mặt Trời [@kurucz2005] nhân với một vật đen ở $\qty{5772}{K}$ và với $\lambda^{-4}$ cho sự tán xạ bởi không khí, làm trơn đến $\qty{1}{nm}$, với các chỗ lõm F, b, D và C.
:::

*Bản ghi của bạn.* Lập các bảng như vậy từ ảnh của bạn. Ghi điểm ảnh của các vạch thuỷ ngân, và phép khớp với $\bar{x}$, $\bar{\lambda}$, $k$, $s$ và $\sigma_k$. Ghi bước sóng của mỗi nguồn sáng cùng độ bất định của nó và giá trị bạn so sánh.

*Những gì phương pháp không làm được.* Mỗi vạch rộng khoảng $\qty{1}{nm}$, nên kính quang phổ không tách được các vạch D, cũng không đo được độ dịch Doppler của một ngôi sao (@exr:spc-lab-doppler). Đường thẳng lệch khỏi phép hiệu chuẩn thật khoảng $\qty{0.5}{nm}$ giữa các vạch thuỷ ngân, và lệch nhiều hơn ra ngoài chúng. Muốn làm tốt hơn, hãy khớp @eq:spc-lab-oblique và @eq:spc-lab-pixel với $\alpha$, $f$ và $x_0$ là các ẩn. Camera có độ nhạy riêng, làm dời đỉnh của một dải rộng nhưng không dời tâm của một vạch hẹp. Bầu trời chỉ cho thấy các vạch tối mạnh nhất của Mặt Trời, không cho thấy các dải A và B của oxi trong không khí. Các dải này nằm ở đầu đỏ, nơi camera ghi được ít (@sec:spc-sun-lines).

::: safety
Đừng bao giờ hướng kính quang phổ hay điện thoại về phía Mặt Trời, và đừng bao giờ nhìn Mặt Trời qua nó. Hướng nó về bầu trời xanh ở xa Mặt Trời. Chỉ dùng đèn huỳnh quang trong máng đèn của nó, và đừng mở hay làm vỡ nó, vì nó chứa một lượng nhỏ thuỷ ngân. Nếu một đèn bị vỡ, hãy mở cửa sổ, ra khỏi phòng trong 15 phút, và gom các mảnh vỡ bằng bìa cứng và băng dính, không dùng máy hút bụi. Mép của mảnh DVD đã cắt sắc: hãy cắt nó trên một tấm ván, xa tay bạn. Vào ban đêm, đọc đèn đường từ vỉa hè, xa dòng xe, và đi cùng một người khác.
:::
:::

::: check chk:spc-lab
1. Vì sao vạch lục của thuỷ ngân ở đây rơi gần giữa ảnh, trong khi camera của Q1 phải xoay $\qty{50}{°}$?
2. Trong bản ghi mẫu, một vạch nằm ở điểm ảnh 2400. Bước sóng và độ bất định của nó là bao nhiêu?
3. Hai vạch cách nhau $\qty{0.4}{nm}$. Kính quang phổ bằng đĩa DVD có cho thấy chúng thành hai vạch không?
:::
