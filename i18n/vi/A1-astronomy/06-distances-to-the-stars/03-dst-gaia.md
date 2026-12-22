---
title: Một tỉ thị sai
source: content/A1-astronomy/06-distances-to-the-stars/03-dst-gaia.md
source_hash: "470d131d"
translator: agent:m1ch12
reviewed_by: ""
---

Bessel đo thị sai của một ngôi sao vào năm 1838 (@sec:dst-parallax). Sau ông, các thị sai lần lượt đến từ từng ngôi sao một, đo bằng kính thiên văn trên mặt đất. Gaia cho thị sai của 1,47 tỉ nguồn [@lindegren2021a]. Mục này cho thấy một tàu vũ trụ đo chúng thế nào, chúng tốt đến đâu, và làm sao đổi chúng thành khoảng cách mà không bị lệch.

## Hipparcos

Từ mặt đất, thị sai của một ngôi sao được đo so với các sao mờ hơn trong cùng một trường nhỏ. Những sao này ở xa hơn, nhưng chúng cũng có thị sai riêng, nên kết quả là một thị sai tương đối. Không khí cũng làm nhòe mỗi ảnh đến khoảng $\qty{1}{″}$ (@sec:tel-resolution), lớn hơn thị sai của bất kì ngôi sao nào.

Vệ tinh Hipparcos của ESA đo vị trí các ngôi sao từ không gian. Nó được phóng vào tháng 8 năm 1989 và làm việc đến tháng 3 năm 1993, và danh lục năm 1997 của nó chứa 118 218 ngôi sao [@esa2026hipparcos]. Độ bất định trung vị của các thị sai của nó vào khoảng 1 mas [@esa1997]. Hipparcos cho các thị sai tuyệt đối, không phải tương đối, vì nó đo góc giữa các ngôi sao cách xa nhau trên bầu trời [@prusti2016]. Cùng một lúc, chuyển động của Trái Đất trên quỹ đạo làm hai ngôi sao ở hai hướng khác nhau dịch đi những lượng khác nhau. Vì vậy góc giữa chúng, theo dõi trong một năm, cho thị sai của từng ngôi sao, chứ không chỉ hiệu của hai thị sai.

## Gaia quét bầu trời như thế nào

Gaia được phóng ngày 19 tháng 12 năm 2013 và làm việc gần điểm L2, cách Trái Đất khoảng $\qty{1.5e6}{km}$ về phía ngược với Mặt Trời [@prusti2016]. Nó có hai kính thiên văn với các trường nhìn cách nhau $\qty{106.5}{°}$, và nó tự quay một vòng trong 6 giờ, @fig:dst-gaia-scan. Hai trường quét một đường tròn lớn của bầu trời. Trục quay được giữ ở góc $\qty{45}{°}$ so với hướng của Mặt Trời, và nó quay quanh hướng đó một vòng trong 63 ngày [@prusti2016]. Qua nhiều tháng, các đường tròn lớn cắt qua mọi phần của bầu trời theo nhiều hướng.

::: figure fig:dst-gaia-scan {fig=a1-06-gaia-scan width=0.8}
Cách Gaia quét bầu trời, hình phác không theo tỉ lệ [@prusti2016]. Gaia tự quay một vòng trong 6 h quanh một trục giữ ở góc $\qty{45}{°}$ so với hướng của Mặt Trời. Hai trường nhìn của nó, cách nhau $\qty{106.5}{°}$, quét vòng quét, một đường tròn lớn của bầu trời. Trục quay quanh hướng của Mặt Trời một vòng trong 63 ngày (nét đứt), nên các vòng quét phủ toàn bộ bầu trời.
:::

Mỗi lần một ngôi sao đi qua một trường, Gaia đo vị trí của nó dọc theo vòng quét, cùng với các ngôi sao của trường kia ở cách đó $\qty{106.5}{°}$. Trong 5 năm của sứ mệnh theo kế hoạch, mỗi ngôi sao được đo khoảng 70 lần [@prusti2016]. Một phép khớp mọi phép đo của mọi ngôi sao cho năm con số đối với mỗi ngôi sao: hai cho vị trí, hai cho chuyển động riêng (@sec:dst-motions) và một cho thị sai.

## Một thị sai tốt đến đâu?

Gaia DR3, lần công bố dữ liệu thứ ba, dùng 34 tháng đo đạc. Nó cho vị trí, thị sai và chuyển động riêng của 1,468 tỉ trong số 1,812 tỉ nguồn của nó [@lindegren2021a]. @fig:dst-gaia-precision cho độ bất định trung vị của thị sai, $\sigma_\varpi$, theo cấp sao $G$ trong dải của Gaia (@fig:tel-passbands). Từ $G = 9$ đến 14, độ bất định ở gần 0,02 mas, nhỏ hơn 50 lần so với của Hipparcos. Các sao sáng nhất kém hơn, đến 0,07 mas ở $G = 5$. Các sao mờ hơn có độ bất định lớn hơn: 0,03 mas ở $G = 15$, 0,15 mas ở $G = 18$ và 0,7 mas ở $G = 20$.

Với các sao mờ, các photon đặt ra giới hạn. Tâm của một ảnh gồm $N$ photon có độ bất định giảm theo $1/\sqrt{N}$. Một ngôi sao mờ hơn 5 cấp gửi đến ít hơn 100 lần số photon (@eq:tel-magnitude-difference), nên độ bất định của nó tăng 10 lần. Đường nét đứt của @fig:dst-gaia-precision là mô hình này. Độ bất định đo được tăng nhanh hơn, 22 lần từ $G = 15$ đến 20, vì nhiễu không đến từ ngôi sao càng quan trọng khi ngôi sao gửi đến ít photon.

::: figure fig:dst-gaia-precision {fig=a1-06-gaia-precision width=0.8}
Độ bất định trung vị $\sigma_\varpi$ của thị sai trong Gaia DR3 theo cấp sao $G$, trong các khoảng rộng 0,5 cấp sao, tính từ một tập con ngẫu nhiên của danh lục [@vallenari2023]. Đường nét đứt là một mô hình trong đó photon của ngôi sao là nguồn nhiễu duy nhất, $\sigma_\varpi \propto 10^{0{,}2G}$, vẽ qua khoảng ở $G = 15$. Đường chấm chấm là độ bất định trung vị của Hipparcos, khoảng 1 mas [@esa1997].
:::

::: example ex:dst-gaia-g15 (Thị sai tốt xa nhất ở G = 15)
Một ngôi sao có $G = 15$ trong Gaia DR3 có độ bất định thị sai khoảng 0,031 mas, @fig:dst-gaia-precision. Thị sai nhỏ nhất mà Gaia đo được đến 10 phần trăm ở cấp sao này là bao nhiêu, và một ngôi sao như thế ở xa đến đâu?

Độ bất định tương đối từ 10 phần trăm trở xuống đòi hỏi $\sigma_\varpi/\varpi \le 0{,}10$, nên
$$ \varpi \ge \frac{\sigma_\varpi}{0.10} = \frac{0.031\ \mathrm{mas}}{0.10} = 0.31\ \mathrm{mas} . $$
Theo @eq:dst-parallax, với thị sai tính bằng giây cung, ngôi sao ở $d = 1/0{,}00031 = \qty{3230}{pc}$, khoảng $\qty{3.2}{kpc}$. Với các sao có $G = 15$, Gaia cho khoảng cách đến 10 phần trăm ra tới khoảng $\qty{3}{kpc}$. Các sao sáng hơn với tới xa hơn, các sao mờ hơn thì gần hơn.
:::

## Điểm không

Mọi thị sai của Gaia đều có một độ lệch nhỏ, *điểm không của thị sai*. Các chuẩn tinh ở xa đến mức thị sai thật của chúng bằng không, vậy mà thị sai trung vị của chúng trong DR3 là $-0{,}017$ mas, tức $-17$ µas [@lindegren2021b]. Độ lệch phụ thuộc vào cấp sao, màu và vị trí của ngôi sao trên bầu trời. Lindegren và các đồng nghiệp cho một công thức để tính nó [@lindegren2021b]. Thị sai đã hiệu chỉnh là $\varpi - Z$, trong đó $Z$ là điểm không mà công thức cho đối với ngôi sao. Với một ngôi sao ở $\qty{100}{pc}$, có thị sai 10 mas, độ lệch 0,017 mas là 0,2 phần trăm. Với một ngôi sao ở $\qty{5}{kpc}$, có thị sai 0,2 mas, nó là 8,5 phần trăm.

Các sai số của Gaia cũng có một phần chung cho các ngôi sao gần nhau trên bầu trời. Lindegren và các đồng nghiệp thấy rằng sai số thị sai của hai nguồn cách nhau một góc $\theta$ có hiệp phương sai gần bằng $142\,\mathrm{e}^{-\theta/16°}$ micrô giây cung bình phương [@lindegren2021a]. Thị sai trung bình của nhiều ngôi sao trong một vùng trời giữ lại phần chung này, dù lấy trung bình bao nhiêu ngôi sao. Vì vậy độ bất định của một thị sai trung bình có một mức sàn, mà @lab:dst-hyades tìm ra cho cụm Hyades.

## Từ thị sai đến khoảng cách

Với thị sai tính bằng giây cung, khoảng cách tính bằng parsec là $d = 1/\varpi$, @eq:dst-parallax. Một sai số nhỏ $\delta\varpi$ của thị sai cho sai số $\delta d = \delta\varpi/\varpi^2$ của khoảng cách, bằng độ dốc của $1/\varpi$ nhân với $\delta\varpi$. Chia cho $d = 1/\varpi$, ta được
$$ \frac{\delta d}{d} = \frac{\delta\varpi}{\varpi} : $$
khoảng cách có cùng sai số tương đối với thị sai. Quy tắc này đúng khi $\delta\varpi/\varpi$ nhỏ, vài phần trăm.

::: example ex:dst-ten-mas (Thị sai 10,0 mas)
Một ngôi sao có thị sai $\varpi = 10{,}0 \pm 0{,}2$ mas. Tìm khoảng cách của nó và độ bất định của khoảng cách.

Tính bằng giây cung, thị sai là $\qty{0.0100}{″}$, nên $d = 1/0{,}0100 = \qty{100.0}{pc}$. Sai số tương đối của thị sai là $0{,}2/10{,}0 = 0{,}02$, tức 2 phần trăm, đủ nhỏ cho quy tắc trên. Vậy $\delta d = 0{,}02 \times \qty{100.0}{pc} = \qty{2.0}{pc}$, và
$$ d = \qty{100.0}{pc} \pm \qty{2.0}{pc} . $$
:::

## Khi 1/ϖ không còn dùng được

Các sao mờ hơn và xa hơn có sai số tương đối lớn hơn. @fig:dst-inverse-bias là mô hình của một ngôi sao ở $\qty{1}{kpc}$, có thị sai thật 1 mas, đo với sai số 0,3 mas, tức 30 phần trăm. Các thị sai đo được tản ra theo một đường cong hình chuông đối xứng. Các khoảng cách $1/\varpi$ thì không. Một thị sai lớn hơn 0,3 mas cho $\qty{0.77}{kpc}$, nhưng một thị sai nhỏ hơn 0,3 mas cho $\qty{1.43}{kpc}$. Trong mô hình, đường cong của các khoảng cách có đỉnh ở $\qty{0.87}{kpc}$ và có một đuôi dài: 4,8 phần trăm các khoảng cách nằm xa hơn $\qty{2}{kpc}$. Trong 0,04 phần trăm các phép đo, thị sai âm và không cho khoảng cách nào cả.

::: figure fig:dst-inverse-bias {fig=a1-06-inverse-bias width=0.8 interactive=dst-inverse-bias}
Mô hình khoảng cách từ một thị sai có sai số 30 phần trăm: một ngôi sao ở $\qty{1}{kpc}$, có thị sai thật 1 mas, đo với sai số theo phân bố chuẩn 0,3 mas. (a) Phân bố của thị sai đo được; dải tô là một độ lệch chuẩn ở mỗi phía, từ 0,7 đến 1,3 mas. (b) Phân bố của khoảng cách $d = 1/\varpi$ mà các thị sai này cho. Cùng dải đó chạy từ $\qty{0.77}{kpc}$ đến $\qty{1.43}{kpc}$, không đối xứng quanh khoảng cách thật (nét đứt), và đỉnh ở $\qty{0.87}{kpc}$.
:::

Ngay cả với sai số nhỏ, $1/\varpi$ tính trung bình vẫn quá lớn. Viết thị sai đo được là $\varpi = \varpi_0(1 + \varepsilon)$, trong đó $\varpi_0$ là thị sai thật và $\varepsilon$ là một sai số ngẫu nhiên có trung bình 0 và độ lệch chuẩn $f = \sigma_\varpi/\varpi_0$. Với $\varepsilon$ nhỏ,
$$ \frac{1}{\varpi} = \frac{1}{\varpi_0} \frac{1}{1 + \varepsilon} \approx \frac{1}{\varpi_0}\left(1 - \varepsilon + \varepsilon^2\right) . $$
Trung bình của $\varepsilon$ là 0 và trung bình của $\varepsilon^2$ là $f^2$, nên trung bình của $1/\varpi$ vào khoảng $(1 + f^2)/\varpi_0$. Sai số tương đối 10 phần trăm làm khoảng cách tính trung bình lớn hơn 1 phần trăm. Ở 30 phần trăm, chuỗi không còn đúng, và đuôi dài của @fig:dst-inverse-bias chiếm ưu thế. Vì vậy thị sai, chứ không phải khoảng cách, là đại lượng đo được. Hãy lấy trung bình các thị sai, không phải các khoảng cách, và chỉ đổi thị sai trung bình thành khoảng cách ở bước cuối. Với một ngôi sao có sai số tương đối 30 phần trăm, $1/\varpi$ là một ước lượng kém cho khoảng cách của nó.

## Gaia DR3 và DR4

Gaia DR3 có cùng các vị trí, thị sai và chuyển động riêng như lần công bố sớm trước nó, và thêm vận tốc xuyên tâm của hơn 33 triệu ngôi sao [@vallenari2023]. Gaia DR4, công bố tháng 12 năm 2026, dùng 66 tháng đo đạc, gần gấp đôi 34 tháng của DR3 [@esa2026gaiarelease]. Nó chứa khoảng 2,8 tỉ nguồn [@esa2026gaiadr4]. Trong một mô hình mà các sai số ngẫu nhiên giảm theo nghịch đảo căn bậc hai của thời gian, như với các photon cộng dồn trong thời gian dài hơn, DR4 làm chúng nhỏ đi theo hệ số $\sqrt{34/66} = 0{,}72$. Các sai số chung và điểm không không giảm theo cách này. ESA dự kiến lần công bố cuối cùng, DR5, không sớm hơn cuối năm 2030 [@esa2026gaiarelease].

## Khoảng cách của cụm Hyades

Hyades là một cụm gồm hàng trăm ngôi sao trong chòm Kim Ngưu. Các thành viên của nó sinh ra cùng nhau, nên chúng ở gần nhau trong không gian và chuyển động cùng nhau. Cụm sao đủ gần để Gaia đo mỗi thị sai đến vài phần trăm hoặc tốt hơn, và đủ lớn để các ngôi sao trải ra theo chiều sâu. Thí nghiệm này tìm khoảng cách của cụm từ Gaia DR3.

::: lab lab:dst-hyades (Khoảng cách của cụm Hyades từ Gaia DR3) {kind=data data=gaia-dr3-hyades}
*Mục tiêu.* Tìm khoảng cách của cụm Hyades từ thị sai trung bình của các ngôi sao của nó, cùng độ bất định của trung bình và độ trải của cụm theo chiều sâu.

*Dữ liệu.* Bộ dữ liệu `gaia-dr3-hyades` chứa 515 ngôi sao mà Gaia Collaboration, Babusiaux và các cộng sự (2018) liệt kê là thành viên của cụm Hyades [@babusiaux2018], với các giá trị của chúng trong Gaia DR3 [@vallenari2023]. Trong số đó, 514 sao có thị sai, với độ bất định từ 0,015 đến 0,62 mas. Với 448 sao trong số đó, tệp còn chứa điểm không $Z$ theo công thức của Lindegren và các đồng nghiệp [@lindegren2021b]. Tập lệnh `fetch.py` tải lại các hàng đó từ kho lưu trữ của Gaia và đối chiếu chúng với tệp đã lưu.

*Phương pháp.* (1) Tính thị sai trung bình và độ lệch chuẩn $s$ của $N$ thị sai,
$$ \bar\varpi = \frac{1}{N}\sum_{i=1}^{N} \varpi_i , \qquad s = \sqrt{\frac{1}{N - 1}\sum_{i=1}^{N} (\varpi_i - \bar\varpi)^2} . $$
(2) Độ bất định của trung bình là $s/\sqrt{N}$. (3) Khoảng cách là $d = 1/\bar\varpi$, với sai số tương đối của $\bar\varpi$. (4) Hiệu chỉnh điểm không: trừ đi trung bình của $Z$ trên các ngôi sao có giá trị này. (5) Vẽ biểu đồ tần suất của các thị sai.

*Kết quả.* 514 thị sai cho $\bar\varpi = 21{,}210$ mas, $s = 2{,}444$ mas và $s/\sqrt{N} = 0{,}108$ mas, @fig:dst-hyades-hist. Vậy $d = 1000/21{,}210 = \qty{47.15}{pc}$, và $\delta d = \qty{47.15}{pc} \times 0{,}108/21{,}210 = \qty{0.24}{pc}$:
$$ d = \qty{47.15}{pc} \pm \qty{0.24}{pc} . $$
Độ lệch chuẩn là độ trải của cụm sao, không phải của các phép đo. Độ bất định trung vị của một thị sai là 0,031 mas, nhỏ hơn $s$ 80 lần. Vậy các ngôi sao trải ra theo chiều sâu $\qty{47.15}{pc} \times 2{,}444/21{,}210 = \qty{5.4}{pc}$ ở mỗi phía, một độ lệch chuẩn.

::: figure fig:dst-hyades-hist {fig=a1-06-hyades-hist width=1}
Thị sai của 514 thành viên của cụm Hyades có thị sai trong Gaia DR3 [@babusiaux2018; @vallenari2023], trong các khoảng 0,5 mas, mỗi số đếm có thanh sai số $\sqrt{N}$. Đường liền là trung bình, 21,21 mas, và dải hẹp quanh nó là độ bất định của trung bình, 0,11 mas ở mỗi phía. Các đường nét đứt cách trung bình một độ lệch chuẩn, 2,44 mas, ở mỗi phía: độ trải của cụm theo chiều sâu.
:::

Điểm không trung bình của 448 sao là $Z = -0{,}046$ mas. Trung bình đã hiệu chỉnh là $21{,}210 + 0{,}046 = 21{,}256$ mas, và $d = \qty{47.05}{pc} \pm \qty{0.24}{pc}$. Phép hiệu chỉnh dịch khoảng cách đi $\qty{0.10}{pc}$, chưa đến một nửa độ bất định của nó.

Các sai số chung của những ngôi sao gần nhau đặt ra một mức sàn. Với hiệp phương sai của Lindegren và các đồng nghiệp [@lindegren2021a], phần chung trong thị sai trung bình của 514 sao này là 0,009 mas. Nó cộng với phần ngẫu nhiên thành $\sqrt{0{,}108^2 + 0{,}009^2} = 0{,}108$ mas, nên ở đây nó không thay đổi gì. Dù vậy nó vẫn là một mức sàn. Thêm thành viên sẽ làm $s/\sqrt{N}$ nhỏ đi, nhưng không làm nhỏ phần chung, và độ bất định sẽ không bao giờ xuống dưới 0,009 mas.

Vì sao lấy trung bình của $\varpi$, mà không lấy trung bình của các khoảng cách $1/\varpi_i$? Trung bình của các khoảng cách là $\qty{47.77}{pc}$, lớn hơn $\qty{0.62}{pc}$. Sai số đo không gây ra điều này. Chúng nhiều nhất là 2,5 phần trăm của một thị sai, nên độ lệch $(1 + f^2)$ dưới 0,07 phần trăm. Chiều sâu của cụm sao gây ra nó: trung bình của $1/x$ trên các số trải rộng thì lớn hơn nghịch đảo của trung bình của chúng, ở đây theo hệ số $1 + (s/\bar\varpi)^2 = 1{,}013$. Ta lấy trung bình thị sai vì nó là đại lượng đo được. Sai số của nó đối xứng, và độ bất định của trung bình của nó là $s/\sqrt{N}$. Với một cụm sao xa có sai số lớn, trung bình của $1/\varpi_i$ sẽ gom đuôi dài của @fig:dst-inverse-bias từ mọi ngôi sao, và thêm sao cũng không loại bỏ được nó.

*So sánh.* Gaia DR2 cho thị sai trung bình $21{,}052 \pm 0{,}065$ mas của cụm Hyades [@babusiaux2018]. Trung bình của DR3 lớn hơn 0,158 mas, bằng 1,25 lần độ bất định kết hợp $\sqrt{0{,}108^2 + 0{,}065^2} = 0{,}126$ mas, nên hai giá trị phù hợp nhau. DR2 là một lời giải khác từ ít tháng dữ liệu hơn, với điểm không riêng của nó.

Với 45 ngôi sao, DR3 có lời giải sáu tham số, được dùng khi màu của ngôi sao không được biết rõ [@lindegren2021a]. Bỏ chúng đi, trung bình trở thành $21{,}232 \pm 0{,}114$ mas. Thay đổi này có lớn hơn mức bạn chờ đợi khi bỏ đi 45 ngôi sao của một cụm có $s = 2{,}444$ mas không?
:::

::: check chk:dst-gaia
1. Một ngôi sao có thị sai $\varpi = 4{,}0 \pm 0{,}4$ mas. Tìm khoảng cách của nó cùng độ bất định. Ở đây dùng $1/\varpi$ có an toàn không?
2. Gaia đo thị sai của một chuẩn tinh là $-0{,}02$ mas. Đây có phải là một lỗi không?
3. Vì sao thị sai trung bình của $10\,000$ ngôi sao của một cụm không có độ bất định nhỏ hơn 100 lần so với của một ngôi sao?
:::
