---
title: Parsec
source: content/A1-astronomy/06-distances-to-the-stars/02-dst-parsec.md
source_hash: "e0c2c203"
translator: agent:m1ch12
reviewed_by: ""
---

Bessel đặt 61 Cygni ở cách 657 700 au. Một con số lớn như vậy theo đơn vị thiên văn cho thấy đơn vị này quá nhỏ đối với các sao. Các nhà thiên văn dùng một đơn vị tạo ra từ chính thị sai, đó là parsec. Mục này định nghĩa nó, liên hệ nó với mét và năm ánh sáng, và dùng nó để đo sao gần nhất và vùng không gian quanh Mặt Trời.

## Một đơn vị từ một góc

Khoảng cách mà ở đó đường đáy $\qty{1}{au}$, vuông góc với đường ngắm, chắn một góc $\qty{1}{″}$ là một **parsec**, viết là pc. Cái tên ghép các âm tiết đầu của "parallax" (thị sai) và "second" (giây cung). Một sao ở cách một parsec có thị sai $\qty{1}{″}$, @fig:dst-parsec. Một giây cung là $\pi/648000$ radian, nên @eq:dst-au cho
$$ \qty{1}{pc} = \frac{648000}{\pi} \unit{au} = \qty{206264.8}{au} . $$ {#eq:dst-parsec}
Hiệp hội Thiên văn Quốc tế đã lấy điều này làm định nghĩa năm 2015 [@mamajek2015]. Parsec giờ là chính xác theo đơn vị thiên văn, và do đó cũng chính xác theo mét, vì đơn vị thiên văn là chính xác.

::: figure fig:dst-parsec {fig=a1-06-parsec-triangle width=0.8}
Parsec. Trong tam giác vuông của Mặt Trời, Trái Đất và một sao, cạnh từ Mặt Trời đến Trái Đất dài $\qty{1}{au}$, và góc ở sao là $\qty{1}{″}$. Khi đó cạnh từ Mặt Trời đến sao là một parsec, $\qty{206265}{au}$. Không theo tỉ lệ: nếu vẽ theo tỉ lệ với $\qty{1}{au}$ là $\qty{1}{mm}$, sao sẽ ở cách $\qty{206}{m}$.
:::

Một sao ở 2 pc có thị sai bằng một nửa, $\qty{0.5}{″}$, và một sao ở 10 pc có $\qty{0.1}{″}$. Thị sai và khoảng cách tỉ lệ nghịch, nên với khoảng cách theo parsec và thị sai theo giây cung
<!-- phb:allow U003 the distance is in parsecs and the parallax in arcseconds -->
$$ d = \frac{1}{\varpi} . $$ {#eq:dst-parallax}
Quy tắc này đúng với các góc nhỏ của @eq:dst-au, điều mà mọi sao đều thỏa: sai số là $\varpi^2/3$, nhỏ hơn $10^{-11}$ với mọi sao. Giới hạn của @eq:dst-parallax nằm ở chỗ khác, ở độ bất định của thị sai đo được (@sec:dst-gaia).

Gaia đo thị sai theo phần nghìn giây cung, tức mili giây cung, viết là mas. Thị sai 1 mas ứng với khoảng cách 1000 pc, một kiloparsec. Với thị sai theo mas, khoảng cách theo parsec bằng 1000 chia cho thị sai.

## Parsec, mét và năm ánh sáng

Đơn vị thiên văn là $\const[full]{au}$, nên
$$ \qty{1}{pc} = \qty{206264.8}{au} \times \const[full]{au} = \qty{3.0857e16}{m} . $$
Sách cho công chúng nêu khoảng cách đến các sao theo năm ánh sáng. Quãng đường ánh sáng đi trong chân không trong một năm Julius gồm 365,25 ngày là một **năm ánh sáng**, viết là ly. Năm Julius có $365{,}25 \times \qty{86400}{s} = \qty{3.15576e7}{s}$, nên
$$ \qty{1}{ly} = \const[full]{c} \times \qty{3.15576e7}{s} = \qty{9.4607e15}{m} . $$
Tỉ số của hai giá trị cho $\qty{1}{pc} = \qty{3.2616}{ly}$, và $\qty{1}{ly} = \qty{63241}{au} = \qty{0.3066}{pc}$. Các nhà thiên văn chuộng parsec vì nó đến thẳng từ thị sai. Năm ánh sáng cho biết ánh sáng đã bao nhiêu tuổi: ta thấy một sao ở 10 ly như nó cách đây 10 năm.

## Proxima Centauri

Sao có thị sai lớn nhất là Proxima Centauri, một sao đỏ trên bầu trời phía nam. Cấp sao của nó trong dải $G$ của Gaia là 8,98 [@vallenari2023], quá mờ để mắt thường thấy (@sec:tel-light-gathering). Gaia DR3 cho thị sai của nó là 768,07 mas, với độ bất định chuẩn 0,05 mas [@vallenari2023].

::: example ex:dst-proxima (Proxima Centauri ở xa bao nhiêu?)
Tìm khoảng cách đến Proxima Centauri từ thị sai của nó trong Gaia DR3, $\varpi = \qty{0.76807}{″}$, theo parsec, năm ánh sáng và đơn vị thiên văn. Ánh sáng của nó mất bao lâu để đến chúng ta?

Theo @eq:dst-parallax,
$$ d = \frac{1}{0.76807} \unit{pc} = \qty{1.3020}{pc} . $$
Theo năm ánh sáng, $d = 1{,}3020 \times \qty{3.2616}{ly} = \qty{4.247}{ly}$, và theo đơn vị thiên văn, $d = 1{,}3020 \times \qty{206264.8}{au} = \qty{2.686e5}{au}$. Ánh sáng mất 4,25 năm để đi hết khoảng cách đó: ta thấy Proxima như nó cách đây 4,25 năm.

Độ bất định tương đối của thị sai là $0{,}05/768{,}07 = 6{,}5 \times 10^{-5}$. Với một độ bất định tương đối nhỏ, khoảng cách có cùng độ bất định tương đối, nên $d = \qty{1.3020}{pc}$ chính xác hơn một phần mười nghìn.
:::

Một mô hình theo tỉ lệ cho thấy không gian giữa các sao trống trải đến mức nào. Thu nhỏ $\qty{1}{au}$ thành $\qty{1}{m}$. Mặt Trời thành một hạt cườm rộng $\qty{9.3}{mm}$, và Trái Đất đi quanh nó ở khoảng cách $\qty{1}{m}$. Khi đó Proxima Centauri, sao gần nhất, ở cách $\qty{269}{km}$.

## Kích thước của vùng lân cận

Có bao nhiêu sao ở gần Mặt Trời? Năm 2021, Reylé và các cộng sự đã liệt kê mọi vật thể đã biết trong vòng 10 pc [@reyle2021]. Họ tìm được 540 vật thể trong 339 hệ. Theo cách đếm của họ, 375 là sao, trong đó 20 là sao lùn trắng, 85 là sao lùn nâu, quá nhỏ để đốt hiđrô, và 77 là hành tinh. @fig:dst-census xếp các vật thể theo loại quang phổ. Chừng 61 phần trăm số sao và sao lùn nâu là sao lùn đỏ, nhỏ, lạnh và mờ như Proxima [@reyle2021].

::: figure fig:dst-census {fig=a1-06-census width=1}
Các vật thể trong vòng 10 pc quanh Mặt Trời, theo cuộc điều tra của Reylé và các cộng sự [@reyle2021]. (a) 540 vật thể theo loại quang phổ. Có 68 vật thuộc các loại từ A đến K, 249 thuộc loại M, 85 thuộc các loại lạnh L, T và Y, 20 sao lùn trắng, 41 vật chưa có loại và 77 hành tinh. (b) 339 hệ theo số sao và sao lùn nâu trong hệ: 246 hệ đơn, 69 hệ đôi, 19 hệ ba, 3 hệ bốn và 2 hệ năm.
:::

Hình cầu bán kính 10 pc có thể tích $\frac{4}{3}\pi \times (\qty{10}{pc})^3 = \qty{4189}{pc^3}$. Với 375 sao trong đó, mỗi sao có chừng $\qty{11}{pc^3}$ cho riêng mình, một hình lập phương cạnh $\qty{2.2}{pc}$. Vậy các sao gần Mặt Trời cách nhau chừng 2 pc, và Mặt Trời với láng giềng gần nhất ở 1,30 pc là một trường hợp điển hình (@exr:dst-neighbourhood). Nhiều sao gần Mặt Trời có bạn đồng hành. Trong 339 hệ, 93 hệ chứa hai sao hay sao lùn nâu trở lên, và 217 trong số 463 vật thể không phải hành tinh sống trong các hệ đó.

Cuộc điều tra chỉ với tới 10 pc, khoảng cách mà ánh sáng đi hết trong 33 năm. Gaia đi xa hơn nhiều. @sec:dst-gaia cho thấy nó đã đo thị sai của hơn một tỉ sao như thế nào, và độ bất định tăng theo khoảng cách ra sao.

::: check chk:dst-parsec
1. Một sao có thị sai $\qty{0.050}{″}$. Tìm khoảng cách đến nó theo parsec và theo năm ánh sáng.
2. Gaia cho một sao thị sai 2,5 mas. Nó ở xa bao nhiêu, theo parsec?
3. Vì sao parsec bằng đúng $648000/\pi$ đơn vị thiên văn, chứ không phải đúng 206 265?
4. Một sao ở cách $\qty{2.64}{pc}$. Ánh sáng của nó mất bao lâu để đến chúng ta?
:::
