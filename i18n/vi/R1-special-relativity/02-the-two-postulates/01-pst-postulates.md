---
title: Hai tiên đề
source: content/R1-special-relativity/02-the-two-postulates/01-pst-postulates.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Chương 1 để lại cho vật lí hai quy tắc không thể cùng đúng. Cơ học Newton giữ nguyên dạng qua phép biến đổi Galilei, còn các phương trình Maxwell thì không. Hoặc nguyên lí tương đối không đúng với ánh sáng, hoặc phép biến đổi Galilei sai. Nên bỏ điều nào? Mục này đi theo lựa chọn của Einstein năm 1905, cùng những lí do mà ông đưa ra.

## Nam châm và cuộn dây

Bài báo "Về điện động lực học của các vật chuyển động" của Einstein không mở đầu bằng ête [@einstein1905d]. Nó mở đầu bằng một nam châm và một cuộn dây. Đưa nam châm lại gần cuộn dây thì có dòng điện chạy trong cuộn dây. Giữ nam châm đứng yên và đưa cuộn dây lại gần nó với cùng tốc độ thì cũng có dòng điện ấy (@fig:pst-magnet-coil). Dòng điện chỉ phụ thuộc vào chuyển động của vật này so với vật kia.

::: figure fig:pst-magnet-coil {fig=r1-02-magnet-coil width=1}
Hai trường hợp trong bài báo năm 1905 của Einstein [@einstein1905d]. (a) Nam châm chuyển động lại gần cuộn dây với tốc độ $v$, cuộn dây đứng yên. (b) Cuộn dây chuyển động lại gần nam châm với tốc độ $v$, nam châm đứng yên. Đồng hồ đo trên cuộn dây chỉ cùng một dòng điện trong cả hai trường hợp.
:::

Lí thuyết thời ấy kể hai trường hợp bằng hai lời khác nhau. Trong trường hợp (a), nam châm chuyển động làm từ trường tại cuộn dây thay đổi. Từ trường biến thiên sinh ra điện trường, và điện trường ấy đẩy các điện tích chạy quanh dây. Trong trường hợp (b), từ trường tại cuộn dây không đổi, và không có điện trường nào. Các điện tích trong dây chuyển động cùng cuộn dây qua từ trường, và lực từ $q\mathbf{v}\times\mathbf{B}$ đẩy chúng dọc theo dây. Một cách kể dùng điện trường, cách kia dùng lực từ. Thế nhưng hai cách cho đúng cùng một dòng điện.

::: example ex:pst-rod (Thanh kim loại trong từ trường, nhìn từ hai hệ quy chiếu)
*Bài toán.* Một thanh kim loại dài \qty{0.20}{m} trượt với tốc độ \qty{2.0}{m/s} trong từ trường \qty{0.50}{T}, như ở E1, Chương 10. Từ trường vuông góc với thanh và với vận tốc của thanh. Tìm suất điện động giữa hai đầu thanh, trước hết trong hệ quy chiếu của nam châm, rồi trong hệ quy chiếu của thanh.

*Lời giải.* Trong hệ của nam châm, thanh chuyển động, và mỗi điện tích trong thanh chịu lực từ $qvB$ dọc theo thanh. Lấy công của lực ấy trên một điện tích đi hết chiều dài $\ell$ của thanh, rồi chia cho điện tích. Đó là suất điện động của @eq:far-motional:

$$
\mathcal{E} = vB\ell = 2{,}0 \times 0{,}50 \times 0{,}20 = \qty{0.20}{V} .
$$

Trong hệ của thanh, các điện tích đứng yên, nên lực từ tác dụng lên chúng bằng không. Thế nhưng thanh vẫn đẩy được dòng điện chạy quanh mạch. Nếu vật lí như nhau trong cả hai hệ, thì trong hệ này có điện trường dọc theo thanh, độ lớn $E = vB = \qty{1.0}{V/m}$. Trên chiều dài của thanh, nó cho $E\ell = \qty{0.20}{V}$, đúng giá trị cũ.

*Kiểm tra.* Tesla là vôn giây trên mét vuông. Vậy $vB$ có đơn vị (m/s)(V s/m²), tức là V/m, đúng đơn vị của điện trường. E1, Chương 13, đã tìm ra cùng hệ thức $E = vB$ cho các trường của sóng ánh sáng (@eq:emw-step-faraday).
:::

Vậy cái mà hệ này gọi là lực từ, hệ kia gọi là điện trường. Với Einstein, đây là sự bất đối xứng của lí thuyết, không phải của tự nhiên. Tự nhiên chỉ cho thấy chuyển động tương đối. Thêm vào đó là thất bại của mọi cố gắng tìm chuyển động của Trái Đất qua ête, và ông rút ra kết luận. Không có hệ quy chiếu đứng yên tuyệt đối, trong điện từ học và quang học cũng như trong cơ học.

## Nguyên lí tương đối cho toàn bộ vật lí

Chương 1 đã phát biểu nguyên lí tương đối cho cơ học (@def:gal-relativity). Einstein mở rộng nó cho mọi định luật vật lí. Không thí nghiệm nào, dù loại gì, trong một phòng thí nghiệm kín có thể cho biết phòng đứng yên hay chuyển động với vận tốc không đổi. Thí nghiệm có thể dùng lò xo và quả bóng, hoặc ánh sáng, nam châm và đồng hồ. Gió ête của Chương 1 lẽ ra là một thí nghiệm như thế, và nguyên lí nói rằng nó phải thất bại.

Nguyên lí mở rộng là một khẳng định mạnh. Nó nói rằng các phương trình Maxwell, với cùng các hằng số, đúng trong hệ quy chiếu của Trái Đất, của máy bay, hay của một proton nhanh. Khi đó mỗi hệ ấy tìm ra cùng một tốc độ ánh sáng, $c = 1/\sqrt{\mu_0\varepsilon_0}$, theo @eq:emw-c. Einstein biến hệ quả này thành một tiên đề thứ hai riêng, và phát biểu nó mà không nhắc gì tới ête.

## Một tốc độ ánh sáng duy nhất

Tiên đề thứ hai nói rằng ánh sáng trong chân không đi với tốc độ $c$, dù vật phát ra nó chuyển động thế nào. Với âm thanh, phần này chẳng có gì lạ. Âm thanh đi với tốc độ của nó so với không khí, dù chiếc còi chuyển động thế nào. Điều lạ đến cùng nguyên lí tương đối. Khi đó tốc độ $c$ đúng trong mọi hệ quy chiếu quán tính, chứ không chỉ trong hệ của một môi trường nào đó. Ngọn đèn trên một toa tàu nhanh phát ánh sáng với tốc độ $c$ so với toa, và cũng ánh sáng ấy đi với tốc độ $c$ so với sân ga.

Quy tắc $u' = u - v$ của @eq:gal-velocity cấm đúng điều này. Vì thế hai tiên đề trông như mâu thuẫn với nhau. Thật ra không: các mục sau cho thấy chúng chỉ mâu thuẫn với phép biến đổi Galilei và quy tắc $t' = t$ của nó.

Tốc độ ánh sáng có thể phụ thuộc vào tốc độ của nguồn không? Sau năm 1905, một số nhà vật lí đề xuất đúng như thế, tốc độ $c + kv$ cho nguồn chuyển động với tốc độ $v$ về phía người quan sát. Khi đó gió ête sẽ tự triệt tiêu, vì ánh sáng luôn đi với tốc độ $c$ so với ngọn đèn của nó. Quy tắc Galilei là $k = 1$, còn tiên đề của Einstein là $k = 0$.

::: example ex:pst-pions (Ánh sáng từ nguồn có tốc độ gần bằng tốc độ ánh sáng)
*Bài toán.* Năm 1964, Alväger và các đồng nghiệp ở CERN tạo ra các pion trung hòa chuyển động với tốc độ $0{,}99975c$. Mỗi pion phân rã thành hai photon, và họ đo thời gian bay của các photon phát về phía trước [@alvager1964]. Trên quãng đường \qty{30}{m}, các photon ấy mất bao lâu nếu $k = 1$, và bao lâu nếu $k = 0$?

*Lời giải.* Với $k = 1$, các photon đi với tốc độ $c + 0{,}99975c = 1{,}99975c$, và thời gian là

$$
\frac{\qty{30}{m}}{1{,}99975 \times \qty{2.998e8}{m/s}} = \qty{50.0}{ns} .
$$

Với $k = 0$, chúng đi với tốc độ $c$, và thời gian là $30/c = \qty{100.1}{ns}$, lâu gấp đôi.

*Kiểm tra.* Thí nghiệm tìm được tốc độ $(2{,}9977 \pm 0{,}0004) \times 10^{8}$ m/s cho các photon, bằng $c$ trong phạm vi sai số. Điều đó cho $k = (-3 \pm 13) \times 10^{-5}$ [@alvager1964]. Nguồn có tốc độ gần bằng tốc độ ánh sáng vẫn phát ánh sáng với tốc độ $c$, chứ không phải gần $2c$.
:::

Giờ có thể phát biểu cả hai tiên đề cùng nhau.

::: definition def:pst-postulates (Các tiên đề của thuyết tương đối hẹp)
Hai **tiên đề Einstein** của thuyết tương đối hẹp:

1. Nguyên lí tương đối: các định luật vật lí có cùng dạng trong mọi hệ quy chiếu quán tính. Không thí nghiệm nào trong một phòng thí nghiệm kín có thể cho biết phòng đứng yên hay chuyển động với vận tốc không đổi.
2. Tính bất biến của tốc độ ánh sáng: trong mọi hệ quy chiếu quán tính, ánh sáng trong chân không đi với tốc độ $c$, dù nguồn của nó chuyển động thế nào.
:::

Einstein thêm một nhận xét mà người đọc sau này hay bỏ qua. Ête giờ là thừa [@einstein1905d]. Không thí nghiệm nào cần một hệ quy chiếu đứng yên tuyệt đối, và lí thuyết không có hệ nào như thế. Sóng ánh sáng không cần môi trường, và các trường của E1 là những thực thể vật lí tự thân.

## Mét từ tốc độ ánh sáng

Ngày nay tiên đề thứ hai đã nằm sẵn trong các đơn vị đo. Năm 1983, Hội nghị toàn thể về Cân đo định nghĩa lại mét. Đó là quãng đường ánh sáng đi trong chân không trong $1/299\,792\,458$ giây [@cgpm1983]. Từ đó tốc độ ánh sáng có giá trị chính xác $c = \const{c}$, theo định nghĩa.

@fig:pst-metre cho ba định nghĩa. Thanh mét năm 1889 phải được so với các bản sao của nó qua kính hiển vi, bằng mắt. Vạch krypton năm 1960 cho phép mọi phòng thí nghiệm tốt tự làm ra mét của mình. Tới năm 1983, người ta đã đếm được dao động của các laser có tần số ổn định so với đồng hồ. Tần số và bước sóng của laser cho tốc độ của nó, nên tốc độ ánh sáng được biết chính xác hơn cả mét cũ. Hội nghị bèn cố định $c$ và để mét suy ra từ giây.

::: figure fig:pst-metre {fig=r1-02-metre width=1}
Ba định nghĩa của mét từ năm 1889 [@cgpm1983]. Năm 1889, khoảng cách giữa hai vạch trên một thanh platin iriđi giữ gần Paris. Năm 1960, 1 650 763,73 bước sóng của ánh sáng màu da cam của krypton-86, mỗi bước sóng \qty{605.78}{nm}. Từ năm 1983, quãng đường ánh sáng đi trong chân không trong $1/299\,792\,458$ giây.
:::

Định nghĩa này dựa trên tiên đề thứ hai. Nếu ánh sáng đi với tốc độ khác nhau trong các hệ khác nhau, mét làm ở phòng thí nghiệm này sẽ khác mét làm ở phòng thí nghiệm kia. Mọi phòng thí nghiệm trên Trái Đất đều chuyển động, và vận tốc của Trái Đất thay đổi trong năm. Thế nhưng các mét làm bằng ánh sáng đều khớp nhau, ở mọi nơi và trong mọi mùa.

::: example ex:pst-light-ns (Ánh sáng đi được bao xa trong một nano giây)
*Bài toán.* Ánh sáng đi được bao xa trong \qty{1}{ns}? Một bộ vi xử lí chạy ở \qty{3.0}{GHz}. Tín hiệu trong dây dẫn của chip đi với tốc độ bằng nửa tốc độ ánh sáng. Trong một nhịp đồng hồ, nó đi được bao xa?

*Lời giải.* Trong \qty{1}{ns}, ánh sáng đi được $\const{c} \times 10^{-9}$ s, tức là \qty{0.2998}{m}, khoảng \qty{30}{cm}. Một nhịp ở \qty{3.0}{GHz} kéo dài $1/(3{,}0 \times 10^{9}) = \qty{0.33}{ns}$. Với tốc độ $c/2$, tín hiệu đi được \qty{0.15}{m} mỗi nano giây, nên trong một nhịp nó đi được $0{,}15 \times 0{,}33 = \qty{0.050}{m}$, năm xentimét.

*Kiểm tra.* Một chip rộng vài xentimét đã gần tới giới hạn mà tín hiệu có thể đi qua nó trong một nhịp. Đó là một lí do khiến các chip nhanh có kích thước nhỏ.
:::

::: check chk:pst-postulates
1. Trong @ex:pst-rod, cho thanh chuyển động với tốc độ \qty{4.0}{m/s}. Tìm suất điện động trong hệ của nam châm, cùng điện trường và suất điện động trong hệ của thanh.
2. Một con tàu vũ trụ bay ra xa Trái Đất với tốc độ $0{,}5c$ và chiếu tia laser về phía trước. Theo các tiên đề, ánh sáng đi qua một phao đứng yên so với Trái Đất với tốc độ bao nhiêu? Theo quy tắc Galilei thì sao?
3. Vạch krypton có bước sóng \qty{605.78}{nm}. Bao nhiêu bước sóng vừa trong \qty{1}{mm}?
4. Vì sao ngày nay không phòng thí nghiệm nào có thể đo tốc độ ánh sáng bằng mét trên giây và tìm ra giá trị mới? Thay vào đó, một phép đo cẩn thận thời gian bay của ánh sáng đo cái gì?
:::
