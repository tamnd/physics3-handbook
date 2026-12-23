---
title: "Ứng suất, biến dạng tỉ đối và suất Young"
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/04-spr-materials.md
source_hash: "4666d8ed"
translator: agent
reviewed_by: ""
---

Treo cùng một vật vào một dây thép mảnh và một dây thép dày có cùng chiều dài. Dây mảnh giãn nhiều hơn. Vậy hai dây có độ cứng khác nhau, dù cả hai đều bằng thép. Mục này tìm một con số thuộc về chính thép, dù dây to hay nhỏ.

## Dây dày và dây mảnh

Chương 9 đã đưa ra một mô hình vật rắn (@sec:wgt-normal, @fig:wgt-atoms). Trong đó, các nguyên tử được giữ tại chỗ bằng những lực giống như các lò xo nhỏ và cứng. Theo mô hình này, dây kim loại là một bó các chuỗi nguyên tử. Các chuỗi chạy dọc theo dây, nằm cạnh nhau. Mỗi chuỗi là một dãy lò xo mắc nối tiếp. @sec:spr-two-springs đã cho thấy điều này có nghĩa gì với chiều dài: dưới cùng một tải, dây dài gấp đôi thì giãn gấp đôi.

Độ dày thì tác động theo chiều ngược lại. Mọi chuỗi cùng chia nhau tải. Vì vậy dây có diện tích tiết diện gấp đôi thì có số chuỗi gấp đôi để mang tải. Mỗi chuỗi mang một nửa tải và giãn một nửa, như hai lò xo mắc song song. Vậy dây dày chỉ giãn bằng một nửa dây mảnh, @fig:spr-thick-thin.

::: figure fig:spr-thick-thin {fig=s14-12-thick-thin width=0.9}
Mô hình hai dây kim loại như những chuỗi nguyên tử nối với nhau bằng lò xo (không theo tỉ lệ). Hai dây có cùng vật liệu, chiều dài và vật treo. (a) Dây mảnh. (b) Dây có diện tích tiết diện gấp đôi. Các đường nét đứt đánh dấu đầu dưới của mỗi dây khi không có vật treo. Hãy so sánh độ giãn của hai dây.
:::

Vì vậy độ giãn $\Delta L$ của dây kim loại tăng tỉ lệ thuận với tải $F$ và với chiều dài $L$. Nó tỉ lệ nghịch với diện tích tiết diện $A$. Dây có đường kính gấp đôi thì có diện tích gấp bốn, nên chỉ giãn bằng một phần tư.

## Ứng suất và biến dạng tỉ đối

Để so sánh các dây có kích thước khác nhau, hãy chia để loại bỏ kích thước. Lực kéo dây chia cho diện tích tiết diện của dây gọi là **ứng suất** trong dây:

$$ \sigma = \frac{F}{A} . $$ {#eq:spr-stress}

Ứng suất là lực trên mỗi mét vuông của tiết diện. Đơn vị của nó là niutơn trên mét vuông, tức pascal ($\qty{1}{Pa} = \qty{1}{N/m^2}$), như với áp suất không khí ở @sec:wgt-lift-lab. Khi dây mảnh và dây dày chịu cùng ứng suất, mỗi chuỗi nguyên tử của chúng mang cùng một lực.

Độ giãn của dây chia cho chiều dài của dây khi không có vật treo gọi là **biến dạng tỉ đối** của dây:

$$ \varepsilon = \frac{\Delta L}{L} . $$ {#eq:spr-strain}

Nó là độ dài chia cho độ dài, nên không có đơn vị. Biến dạng tỉ đối 0,001 nghĩa là mỗi mét dây giãn thêm một milimét. Cả hai định nghĩa đều giả định dây có tiết diện đều, như nhau trên suốt chiều dài. Tải phải kéo dọc theo chiều dài của dây. Khi đó lực trải đều trên tiết diện, và mỗi đoạn dây giãn thêm cùng một phần chiều dài của nó. @fig:spr-wire ghi các đại lượng này trên một dây.

::: figure fig:spr-wire {fig=s14-12-wire width=0.5 interactive=spr-wire}
Dây kim loại có chiều dài $L$ và tiết diện $A$ treo dưới trần nhà. Một vật treo kéo đầu dưới của dây xuống. Đường nét đứt đánh dấu đầu dưới khi không có vật treo, và độ giãn được vẽ lớn hơn thực tế rất nhiều. Hãy tìm lực, diện tích, chiều dài và độ giãn mà ứng suất và biến dạng tỉ đối dùng tới.
:::

Hình động của @fig:spr-wire cho bạn chọn chiều dài, đường kính, vật liệu và tải, rồi cho thấy độ giãn.

## Suất Young

Hãy đo ứng suất và biến dạng tỉ đối của một dây dưới các tải ngày càng lớn. Dưới giới hạn tỉ lệ, biến dạng tỉ đối tăng tỉ lệ thuận với ứng suất. Độ giãn của lò xo cũng tăng như vậy theo lực (@law:spr-hooke). Khi đó tỉ số của ứng suất và biến dạng tỉ đối là một hằng số của vật liệu, gọi là **suất Young** $E$ (còn gọi là suất đàn hồi):

$$ E = \frac{\sigma}{\varepsilon} . $$ {#eq:spr-modulus}

Biến dạng tỉ đối không có đơn vị, nên $E$ có đơn vị của ứng suất, là pascal. Tỉ số này chỉ không đổi dưới giới hạn tỉ lệ, với dây, thanh hay cáp bị kéo dọc theo chiều dài. Suất Young phụ thuộc vào vật liệu, không phụ thuộc vào kích thước hay hình dạng của vật. Dây thép mảnh và dây thép dày có cùng $E$.

Bây giờ hãy ghép ba định nghĩa lại. Ứng suất là $F/A$ và biến dạng tỉ đối là $\Delta L/L$, nên $E = (F/A)/(\Delta L/L)$. Vậy độ giãn của dây là

$$ \Delta L = \frac{F L}{E A} , $$ {#eq:spr-stretch}

với dây có tiết diện đều, dưới giới hạn tỉ lệ của nó. Đây là mô hình của @fig:spr-thick-thin, nay có thêm con số: độ giãn tăng theo $F$ và $L$, và giảm khi $A$ tăng. Nó cũng là định luật Hooke cho dây kim loại, $F = k\,\Delta L$, với độ cứng $k = EA/L$. Dây ngắn và dày có độ cứng lớn, còn dây dài và mảnh có độ cứng nhỏ, dù cả hai có cùng $E$.

Bảng cho suất Young của sáu vật liệu. Một gigapascal là $\qty{1}{GPa} = \qty{1e9}{Pa}$.

| vật liệu | $E$ (GPa) |
| --- | --- |
| thép | 200 |
| đồng | 110 |
| nhôm | 70 |
| xương, khi kéo | 16 |
| ni lông | 5 |
| gân | 1 |

Giá trị của các kim loại và của xương lấy từ [@ling2016, Section 12.3], còn của ni lông và gân lấy từ [@urone2022, Section 5.3]. Các giá trị này đúng với mẫu vật điển hình, và chênh nhau vài phần trăm giữa các bảng. @fig:spr-moduli vẽ chúng thành các thanh trên thang lôga, như ở @sec:msr-powers-of-ten, vì thép cứng gấp 200 lần gân. Cao su có suất Young nhỏ hơn cả sáu vật liệu này rất nhiều. Nó có thể giãn rất dài trước khi thôi đàn hồi [@ling2016, Section 12.4].

::: figure fig:spr-moduli {fig=s14-12-moduli width=0.9}
Suất Young của sáu vật liệu trong bảng, vẽ thành các thanh trên thang lôga. Trên thang này, mỗi bước nhân suất Young lên 10 lần. Hãy so sánh các kim loại với các vật liệu của cơ thể.
:::

::: example ex:spr-steel-wire (Độ giãn của dây thép)
Một dây thép cứng, loại dùng làm dây đàn guitar, dài \qty{2.0}{m} và có đường kính \qty{0.50}{mm}. Một vật treo kéo dây với lực \qty{50}{N}. Hãy tìm ứng suất, biến dạng tỉ đối và độ giãn của dây, @fig:spr-wire.

Dữ kiện: $L = \qty{2.0}{m}$, đường kính $d = \qty{0.50}{mm}$, $F = \qty{50}{N}$, và $E = \qty{200}{GPa}$ lấy từ bảng.

Ước lượng: bán kính là \qty{0.25}{mm}, nên diện tích vào khoảng $3 \times (\qty{0.25e-3}{m})^2$, tức \qty{2e-7}{m^2}. Khi đó ứng suất vào khoảng $\qty{50}{N} / \qty{2e-7}{m^2} = \qty{2.5e8}{Pa}$. Chia cho $E$, ta được biến dạng tỉ đối gần 0,001 và độ giãn vài milimét.

Diện tích tiết diện là
$$ A = \pi \left( \frac{d}{2} \right)^2 = \pi \times (\qty{0.25e-3}{m})^2 = \qty{1.963e-7}{m^2} . $$

Theo @eq:spr-stress, ứng suất là
$$ \sigma = \frac{F}{A} = \frac{\qty{50}{N}}{\qty{1.963e-7}{m^2}} = \qty{2.546e8}{Pa} . $$

Theo @eq:spr-modulus, biến dạng tỉ đối là
$$ \varepsilon = \frac{\sigma}{E} = \frac{\qty{2.546e8}{Pa}}{\qty{2.00e11}{Pa}} = 0.001273 . $$

Theo @eq:spr-strain, độ giãn là
$$ \Delta L = \varepsilon L = 0.001273 \times \qty{2.0}{m} = \qty{2.546e-3}{m} . $$

@eq:spr-stretch cho cùng kết quả chỉ trong một bước. Làm tròn tới hai chữ số có nghĩa, như dữ kiện, ta được $\Delta L = \qty{2.5}{mm}$.

Đơn vị: trong $FL/(EA)$, đơn vị là $\mathrm{N\,m}$ chia cho $\mathrm{Pa\,m^2}$. Pascal nhân mét vuông là niutơn, nên đơn vị là mét.

Kiểm tra: kết quả gần với ước lượng. Ứng suất này vào khoảng một phần tám ứng suất làm đứt của các loại thép bền nhất, \qty{2.0e9}{Pa} [@ling2016, Section 12.4]. Ta coi thép cứng vẫn ở dưới giới hạn tỉ lệ ở ứng suất này, như @eq:spr-stretch đòi hỏi. Một bảng khác cho thép \qty{210}{GPa} [@urone2022, Section 5.3], và khi đó độ giãn là \qty{2.43}{mm}.
:::

## Cho tới khi đứt

Điều gì xảy ra với dây khi đã qua giới hạn tỉ lệ? Kéo một dây đồng ngày càng mạnh tới khi nó đứt, và vẽ đồ thị ứng suất theo biến dạng tỉ đối. @fig:spr-copper phác họa dạng của đồ thị này. Ở đây ứng suất là lực chia cho diện tích của dây trước khi kéo.

Lúc đầu đồ thị là đường thẳng đi qua gốc tọa độ, và độ dốc của nó là suất Young. Với hầu hết vật liệu, phần thẳng kéo dài tới biến dạng tỉ đối khoảng 0,001 [@urone2022, Section 5.3]. Qua giới hạn tỉ lệ, đồ thị uốn cong, như đồ thị của lò xo ở @sec:spr-hooke. Xa hơn một chút là giới hạn đàn hồi: tới giới hạn này, dây vẫn trở về chiều dài cũ khi bỏ tải ra.

Qua giới hạn đàn hồi, các lớp nguyên tử trong đồng trượt lên nhau, và dây bị giãn vĩnh viễn. Khi bỏ tải ra, đồ thị đi xuống theo một đường song song với phần thẳng đầu tiên, và dây giữ lại một biến dạng tỉ đối còn lại. Kéo tiếp thì ứng suất tăng chậm hơn, đạt một giá trị lớn nhất, và dây thắt lại ở một chỗ rồi đứt tại đó. Ứng suất lúc dây đứt là ứng suất làm đứt của vật liệu [@ling2016, Section 12.4]. Người thiết kế giữ ứng suất trong cáp thang máy thấp hơn giới hạn đàn hồi rất nhiều. Nhờ vậy cáp luôn trở về chiều dài cũ.

::: figure fig:spr-copper {fig=s14-12-copper width=0.9}
Ứng suất theo biến dạng tỉ đối của một dây đồng bị kéo tới khi đứt. Đồ thị chỉ là phác họa, không theo tỉ lệ: trên đồ thị thật, phần thẳng dốc hơn và ngắn hơn nhiều. Đường nét đứt cho thấy dây khi bỏ tải ra sau khi đã qua giới hạn đàn hồi. Hãy dõi theo đồ thị từ phần thẳng tới chỗ đứt.
:::

::: check chk:spr-materials
1. Hai dây đồng có cùng chiều dài, và dây này có đường kính gấp đôi dây kia. Hãy so sánh độ giãn của chúng dưới cùng một tải.
2. Một sợi cáp thép có tiết diện \qty{1.0e-4}{m^2} giữ một tải \qty{20}{kN}. Hãy tìm ứng suất trong cáp.
3. Một dây dài \qty{3.0}{m} giãn thêm \qty{1.5}{mm}. Hãy tìm biến dạng tỉ đối của dây.
4. Đồ thị ứng suất theo biến dạng tỉ đối là của vật liệu, còn đồ thị tải theo độ giãn là của một dây. Vì sao?
5. Một dây đồng cùng kích thước thay cho dây thép ở @ex:spr-steel-wire. Hãy tìm độ giãn của nó dưới cùng tải.
:::
