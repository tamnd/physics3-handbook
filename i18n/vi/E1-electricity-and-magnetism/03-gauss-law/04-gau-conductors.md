---
title: Vật dẫn và định luật Gauss
source: content/E1-electricity-and-magnetism/03-gauss-law/04-gau-conductors.md
source_hash: "818fce3a"
translator: agent:e1ch03
reviewed_by: ""
---

Năm 1836, Michael Faraday đứng trong một chiếc hộp lớn có vách kim loại, trong khi tia lửa điện phóng ra từ mặt ngoài hộp. Các dụng cụ của ông ở bên trong không cho thấy gì. Để giải thích điều này, ta cần định luật Gauss và một tính chất của kim loại: một số electron của nó có thể chuyển động tự do trong toàn bộ vật (@sec:chg-conductors). Từ đó ta còn biết điện tích của một vật dẫn nằm ở đâu, và nó tạo ra điện trường nào ở mặt vật. Trong mục này, vật dẫn luôn ở trạng thái [cân bằng tĩnh điện]{.idx}: các điện tích của nó đã ngừng chuyển động. Trong kim loại, điều này xảy ra trong thời gian ngắn hơn nhiều so với một micrô giây.

## Điện trường bên trong bằng không

Giả sử có điện trường tại một điểm bên trong kim loại. Điện trường đẩy các electron tự do tại điểm đó, nên chúng chuyển động. Như vậy khi còn điện trường bên trong, các điện tích chưa đứng yên. Khi chúng đứng yên, điện trường trong kim loại bằng không tại mọi điểm:
$$ \mathbf{E} = 0 \quad \text{trong vật liệu của một vật dẫn ở trạng thái cân bằng.} $$ {#eq:gau-conductor-zero}
Số không này là một tổng: điện trường từ bên ngoài cộng điện trường của các điện tích đã dịch chuyển. @fig:gau-conductor-sphere cho thấy điều này với một quả cầu kim loại trong một điện trường đều. Các electron tự do chuyển động ngược chiều điện trường sang phía trái, và để lại phía phải mang điện dương. Chúng dừng lại khi điện trường của các điện tích mặt này triệt tiêu điện trường từ bên ngoài tại mọi điểm trong kim loại. Các điện tích vẫn ở trong kim loại; chỉ có điện trường của chúng triệt tiêu nhau (@mis:gau-conductor-empty).

::: figure fig:gau-conductor-sphere {fig=e1-03-conductor-sphere width=1}
Một quả cầu kim loại bán kính $R$ trong một điện trường đều $\mathbf{E}_0$. (a) Các đường sức, tính từ điện trường đều và điện trường của các điện tích mặt. Các đường kết thúc trên điện tích âm của nửa trái và lại bắt đầu trên điện tích dương của nửa phải. Chúng gặp mặt cầu theo góc vuông. Bên trong không có điện trường. (b) Điện tích trên một đơn vị diện tích của quả cầu theo góc $\theta$ so với hướng của $\mathbf{E}_0$. Nó bằng $\sigma = 3\varepsilon_0 E_0\cos\theta$.
:::

## Điện tích nằm trên mặt

::: derivation der:gau-conductor-charge (Điện tích của một vật dẫn nằm ở mặt của nó)
Lấy một mặt kín nằm hoàn toàn trong vật liệu của một vật dẫn, như mặt nét đứt $S$ của @fig:gau-conductor-surface (a). Điện trường bằng không tại mọi điểm của $S$, nên thông lượng qua $S$ bằng không. Theo định luật Gauss, điện tích bao bởi $S$ bằng không. Điều này đúng với mọi mặt như vậy, kể cả một mặt gần mặt ngoài của kim loại bao nhiêu tùy ý. Vậy vật liệu của một vật dẫn có điện tích tổng bằng không, và toàn bộ điện tích của vật dẫn nằm ở mặt của nó.
:::

Trong một kim loại, "mặt" là một lớp dày khoảng một nguyên tử. Vật dẫn vẫn có thể có điện tích bên trong, là các electron và hạt nhân của các nguyên tử của nó, nhưng trong mỗi thể tích nhỏ của kim loại chúng triệt tiêu nhau.

## Điện trường tại mặt vật dẫn

Ngay bên ngoài mặt, điện trường không thể có thành phần dọc theo mặt. Thành phần đó sẽ đẩy các điện tích mặt dọc theo mặt, mà chúng đang đứng yên. Vậy điện trường ngay bên ngoài một vật dẫn vuông góc với mặt của nó, như các đường sức của @fig:gau-conductor-sphere cho thấy.

::: derivation der:gau-conductor-surface (Điện trường tại mặt của một vật dẫn)
Lấy một hộp dẹt nhỏ cắt ngang mặt, có một mặt đáy diện tích $A$ trong không khí ngay bên ngoài và mặt đáy kia trong kim loại, @fig:gau-conductor-surface (b). Trong kim loại điện trường bằng không, nên mặt đáy ở đó không có thông lượng. Mặt bên cũng vậy, vì nó ngắn, và điện trường bên ngoài nằm dọc theo nó. Chỉ mặt đáy ngoài có thông lượng, bằng $EA$, với $E$ là thành phần pháp tuyến của điện trường. Hộp dẹt bao điện tích $\sigma A$, nên $EA = \sigma A/\varepsilon_0$:
$$ E = \frac{\sigma}{\varepsilon_0} . $$ {#eq:gau-conductor-surface}
Điện trường hướng ra khỏi mặt ở chỗ $\sigma$ dương, và hướng vào mặt ở chỗ $\sigma$ âm.
:::

::: lean der:gau-conductor-surface
Lean kiểm tra bước cuối của phép suy ra này với $\varepsilon_0 \ne 0$ và $A \ne 0$: từ $EA = \sigma A/\varepsilon_0$ nó chỉ ra @eq:gau-conductor-surface. Thông lượng $EA$ qua hộp dẹt là giả thiết trong Lean.
:::

So sánh kết quả này với điện trường $\sigma/(2\varepsilon_0)$ của một mặt phẳng tích điện, @eq:gau-plane. Với cùng điện tích trên một đơn vị diện tích, điện trường tại một vật dẫn lớn gấp đôi. Với một mặt phẳng, mỗi phía nhận một nửa thông lượng. Một vật dẫn không có điện trường bên trong, nên toàn bộ thông lượng đi ra ngoài. Các điện tích khác của vật dẫn cộng thêm vào điện trường của mảnh gần đó ở bên ngoài, và triệt tiêu nó ở bên trong. Ta đã dùng quy tắc này cho mặt đất trong @est:gau-earth-charge. @fig:gau-patch-rest tách điện trường tại mặt vật dẫn thành hai phần này.

::: figure fig:gau-patch-rest {fig=e1-03-patch-rest width=1}
Vì sao điện trường tại một vật dẫn bằng $\sigma/\varepsilon_0$. (a) Một mặt phẳng tích điện cho điện trường $\sigma/(2\varepsilon_0)$ ở mỗi phía, hướng ra xa mặt phẳng. (b) Ngay trên và ngay dưới mặt của một vật dẫn, mảnh gần đó tác dụng như một mặt phẳng. Các điện tích còn lại cho $\sigma/(2\varepsilon_0)$ hướng ra ngoài ở cả hai phía của mảnh. Tổng là $\sigma/\varepsilon_0$ ở bên ngoài và bằng không trong kim loại.
:::

Quy tắc này có tính cục bộ: điện trường tại một điểm của mặt được xác định bởi điện tích trên một đơn vị diện tích tại điểm đó. Nhưng nó không cho ta biết điện tích phân bố trên mặt như thế nào. Điều đó phụ thuộc vào hình dạng của vật dẫn, và cần giải toàn bộ bài toán. @fig:gau-conductor-surface (a) cho thấy lời giải với một thanh dài có tiết diện bầu dục, từ một chương trình tìm các điện tích làm cho điện trường trong kim loại bằng không. Điện tích dồn ở hai đầu nhọn, nơi mặt cong nhiều nhất. Ở đó nó dày gấp 2,3 lần so với ở hai mặt phẳng, và theo @eq:gau-conductor-surface điện trường mạnh gấp 2,3 lần. Đây là lí do tia lửa điện phóng ra từ các đầu nhọn của kim loại, như Chương 5 giải thích.

::: figure fig:gau-conductor-surface {fig=e1-03-conductor-surface width=1}
(a) Mặt cắt của một thanh kim loại dài tích điện. Mỗi dấu cộng ứng với cùng một điện tích, và mỗi dấu là điểm bắt đầu của một đường sức. Máy tính tìm phân bố điện tích làm cho điện trường trong kim loại bằng không. Nó dồn ở hai đầu nhọn, nơi nó dày gấp 2,3 lần so với ở hai mặt phẳng. Đường cong nét đứt $S$ là một mặt Gauss trong kim loại. (b) Một hộp dẹt cắt ngang mặt cho $E = \sigma/\varepsilon_0$.
:::

::: example ex:gau-sphere-in-field (Điện tích trên một quả cầu kim loại trong điện trường)
Một quả cầu kim loại bán kính $R = \qty{0.10}{m}$, có điện tích tổng bằng không, nằm trong một điện trường đều $E_0 = \qty{1.0e4}{N/C}$. Điện trường ngay bên ngoài, tính trong @fig:gau-conductor-sphere, vuông góc với mặt và có độ lớn $3E_0\cos\theta$. Tìm điện tích trên một đơn vị diện tích lớn nhất trên quả cầu, và điện tích tổng trên nửa quả cầu nơi điện tích dương.

*Ước lượng.* Điện trường tại mặt cỡ vài lần $10^4$ tính bằng N/C, nên $\sigma = \varepsilon_0 E$ khoảng $10^{-11} \times 3 \times 10^4 = 3 \times 10^{-7}$ tính bằng C/m². Nửa quả cầu có diện tích $2\pi R^2 = \qty{0.06}{m^2}$, nên điện tích của nó nhiều nhất là $2 \times 10^{-8}$ tính bằng C.

*Lời giải.* Theo @eq:gau-conductor-surface, điện tích trên một đơn vị diện tích bằng $\varepsilon_0$ nhân $3E_0\cos\theta$. Nó lớn nhất ở chỗ điện trường từ bên ngoài rời quả cầu, nơi $\cos\theta$ bằng 1:
$$ \sigma_\text{max} = 3\varepsilon_0 E_0 = \qty{2.66e-7}{C/m^2} . $$
Để tìm điện tích tổng, cộng các vành. Vành giữa $\theta$ và $\theta + \mathrm{d}\theta$ có diện tích $2\pi R^2\sin\theta\,\mathrm{d}\theta$, và tích phân của $\cos\theta\sin\theta$ từ 0 đến $\pi/2$ bằng $1/2$. Vậy
$$ Q_+ = 3\pi\varepsilon_0 E_0 R^2 = \qty{8.34e-9}{C} . $$
Nửa kia mang $-Q_+$, và điện tích tổng bằng không.

*Kiểm tra.* $Q_+$ bằng $\sigma_\text{max}$ nhân $\pi R^2$, diện tích bóng của quả cầu trong điện trường. Điều này đúng: $\cos\theta\,\mathrm{d}A$ là bóng của mảnh $\mathrm{d}A$. Đáp số nhỏ hơn ước lượng, vì $\cos\theta$ nhỏ hơn 1 trên phần lớn nửa quả cầu.
:::

Không khí dẫn điện khi điện trường trong nó lớn hơn khoảng $\qty{3e6}{N/C}$. Ở chỗ $\cos\theta = \pm 1$, điện trường tại mặt bằng $3E_0$, nên quả cầu gây ra tia lửa điện trong một điện trường bên ngoài $\qty{1e6}{N/C}$, yếu hơn ba lần so với điện trường mà không khí chịu được khi không có quả cầu.

## Một hốc trong vật dẫn

Bây giờ khoét một [lỗ]{.idx key="vật dẫn!hốc rỗng trong"} trong kim loại, không có điện tích trong lỗ. Lấy một mặt Gauss trong kim loại bao quanh lỗ. Điện trường trên mặt đó bằng không, nên thành lỗ có điện tích tổng bằng không. Định luật Gauss cho phép có điện tích dương trên một phần của thành và điện tích âm bằng thế trên một phần khác, với các đường sức đi ngang qua lỗ từ phần này sang phần kia. Nhưng điều này không thể xảy ra. Điện thế của Chương 4 giảm dọc theo một đường sức (@sec:pot-equipotentials), và toàn bộ vật dẫn có cùng một điện thế, vì điện trường trong kim loại bằng không. Vậy một đường sức không thể bắt đầu và kết thúc trên cùng một vật dẫn. @fig:gau-empty-cavity vẽ một đường sức như vậy, cùng một đường quay về qua kim loại. Vậy trong một lỗ rỗng của vật dẫn, điện trường bằng không, dù bên ngoài có những điện tích nào. Cavendish và sau đó Williams, Faller và Hill đã dùng kết quả này để kiểm tra định luật (@xp:gau-williams).

::: figure fig:gau-empty-cavity {fig=e1-03-empty-cavity width=1}
Một lỗ rỗng trong một vật dẫn. (a) Điện trường trên mặt Gauss $S$ trong kim loại bằng không, nên thành lỗ có điện tích tổng bằng không. Định luật Gauss vẫn cho phép có điện tích dương trên một phần của thành và điện tích âm trên một phần khác. (b) Một đường sức ngang qua lỗ từ điện tích dương đến điện tích âm, và một đường quay về qua kim loại. Điện thế giảm dọc theo đường sức và không đổi dọc theo đường đi trong kim loại, nên vòng đi không thể trở về cùng điện thế. Không có đường sức nào như vậy.
:::

Bây giờ đặt một điện tích $q$ vào lỗ, @fig:gau-cavity. Một mặt Gauss trong kim loại bao quanh lỗ có thông lượng bằng không, nên nó bao điện tích bằng không: thành lỗ mang $-q$. Nếu vật dẫn có điện tích tổng bằng không, mặt ngoài của nó mang $+q$. Điện tích trên thành lỗ dồn về phía gần $q$, và nó thay đổi khi $q$ di chuyển. Điện tích trên mặt ngoài thì không. Điện tích $q$ và điện tích của thành lỗ cùng nhau cho điện trường bằng không ở mọi chỗ trong kim loại và bên ngoài nó. Vậy điện tích trên mặt ngoài phân bố như khi không có lỗ. Nếu không có điện tích nào khác ở gần, nó phân bố đều quanh một vật dẫn tròn. Bên ngoài, điện trường là điện trường của $+q$ phân bố trên mặt ngoài, như nhau với mọi vị trí của $q$ trong lỗ.

::: figure fig:gau-cavity {fig=e1-03-cavity width=0.8}
Mặt cắt của một thanh kim loại dài có một lỗ lệch khỏi trục của thanh, và một dây dài tích điện $q$ trong lỗ. Thanh có điện tích tổng bằng không. Trong lỗ, 16 đường sức đi từ dây đến thành lỗ, nơi điện tích âm dồn về phía gần dây. Trong kim loại không có điện trường. Bên ngoài, điện tích dương phân bố đều quanh thanh, và 16 đường rời thanh như từ một dây nằm trên trục của thanh. Điện trường trong lỗ được tính chính xác bằng một điện tích ảnh, một phương pháp của Chương 5.
:::

## Lồng Faraday

Vậy một hộp kim loại kín là một [tấm chắn]{.idx key="che chắn"}. Các điện tích bên ngoài hộp làm dịch chuyển các điện tích trên mặt ngoài của nó, và các điện tích này triệt tiêu điện trường của các điện tích bên ngoài trong kim loại và trong khoảng không bên trong. Chiếc hộp mà [Faraday]{.idx key="Faraday, Michael"} dựng năm 1836 là một hình lập phương cạnh 12 foot, khoảng \qty{3.7}{m}, phủ dây đồng và giấy kim loại. Ông đứng bên trong với các điện nghiệm. Những tia lửa điện lớn phóng ra từ mặt ngoài của hộp, và ở bên trong ông không thấy dấu hiệu nào của chúng. Ngày nay một hộp kim loại kín được gọi là **lồng Faraday**. Thân kim loại của ô tô là một lồng như vậy: khi sét đánh vào một chiếc ô tô, dòng điện đi vòng qua những người bên trong, qua thân kim loại xuống đất.

Lồng không nhất thiết phải kín hoàn toàn. Một hộp làm bằng dây có các lỗ hở, và một phần điện trường đi vào qua các lỗ. @fig:gau-faraday-cage cho thấy một lồng gồm các dây dài song song trong một điện trường vuông góc với chúng, tính với điện tích trên mỗi dây làm cho tất cả các dây thành một vật dẫn. Với 12 dây bán kính bằng $0{,}02$ lần bán kính của lồng, điện trường tại tâm bằng $0{,}19$ điện trường bên ngoài. Nhiều dây hơn và dây dày hơn che chắn tốt hơn. [Chapman]{.idx key="Chapman, S. J."}, [Hewett]{.idx key="Hewett, D. P."} và [Trefethen]{.idx key="Trefethen, L. N."} đã nghiên cứu chi tiết những chiếc lồng như vậy [@chapman2015]. Họ chỉ ra rằng khả năng che chắn của một lồng dây tăng theo số dây chậm hơn nhiều so với điều một số sách nói.

::: figure fig:gau-faraday-cage {fig=e1-03-faraday-cage width=1}
Một lồng gồm các dây dài song song nhìn từ đầu, trong một điện trường đều $\mathbf{E}_0$ vuông góc với chúng. Các dây được nối với nhau và có điện tích tổng bằng không; máy tính tìm điện tích của mỗi dây. (a) Các đường sức với 12 dây. Phần lớn các đường kết thúc trên các dây của nửa trái, và các đường mới bắt đầu trên các dây của nửa phải. Một vài đường đi qua lồng. (b) Điện trường tại tâm, chia cho $E_0$, theo số dây $n$, với dây có bán kính $r_w$ bằng 0,005 và 0,02 lần bán kính của lồng. Chấm là chiếc lồng của (a).
:::

Điện trường của sóng vô tuyến đổi hướng hàng triệu hoặc hàng tỉ lần mỗi giây, nhưng một hộp kim loại cũng chặn được nó, nếu các lỗ của hộp nhỏ hơn nhiều so với bước sóng. Cửa lò vi sóng có một lưới kim loại với các lỗ cỡ vài milimét. Sóng trong lò có bước sóng \qty{12}{cm}, nên lưới giữ chúng ở bên trong, và bạn vẫn nhìn qua được.

## Thùng đá

Năm 1843, Faraday thả một quả cầu kim loại tích điện treo trên một sợi tơ vào một [thùng đá]{.idx key="thí nghiệm thùng đá"} bằng kim loại. Thùng đặt trên một vật cách điện và có một dây nối đến một điện nghiệm [@faraday1843]. Khi quả cầu đi vào, các lá của điện nghiệm xòe ra. Khi quả cầu đã ở sâu bên trong, các lá giữ nguyên góc dù quả cầu treo ở đâu, và chúng vẫn giữ góc đó khi quả cầu chạm đáy. Sau đó quả cầu được lấy ra không còn điện tích.

Định luật Gauss giải thích tất cả những điều này. Lấy một mặt Gauss nằm trong kim loại của thành và đáy thùng, và khép kín nó ngang qua miệng thùng, @fig:gau-ice-pail (a). Khi quả cầu ở sâu bên trong, điện trường tại miệng nhỏ, nên thông lượng qua $S$ gần bằng không. Khi đó $S$ bao điện tích gần bằng không: thành trong mang $-q$. Thùng có điện tích tổng bằng không, nên thành ngoài của nó mang $+q$, và điện nghiệm chỉ $q$. Số chỉ không phụ thuộc vào vị trí của quả cầu. Khi quả cầu chạm đáy, điện tích $q$ của nó và điện tích $-q$ của thành trong triệt tiêu nhau. Điện tích bên ngoài vẫn còn, và số chỉ cũng vậy.

::: figure fig:gau-ice-pail {fig=e1-03-ice-pail width=1}
Thùng đá của Faraday. (a) Một quả cầu tích điện $q$ trong một thùng kim loại đặt trên vật cách điện, có dây nối đến một điện nghiệm. Thành trong mang $-q$ và thành ngoài mang $+q$. Mặt Gauss nét đứt $S$ chạy trong kim loại và khép lại ngang miệng thùng. (b) Điện tích ở mặt ngoài của một thùng bán kính $a$ và chiều cao $3a$, chia cho $q$, theo độ sâu $d$ của quả cầu dưới miệng. Nó được tính với các điện tích trên thùng làm cho thùng thành một vật dẫn. Tại miệng tỉ số bằng 0,84; dưới miệng một bán kính nó bằng 0,98, và thấp hơn nữa nó bằng 1.
:::

Thế nào là "ở sâu bên trong"? @fig:gau-ice-pail (b) cho câu trả lời với một thùng cao gấp ba lần bán kính của nó. Khi quả cầu ở ngang miệng, mặt ngoài chỉ có 84 phần trăm của $q$, vì một số đường sức từ quả cầu đi ra qua miệng. Dưới miệng một bán kính, tỉ số bằng 98 phần trăm, và thấp hơn nữa nó bằng 1. Như vậy chiếc thùng đo điện tích của một vật mà không cần chạm vào nó, và không cần một mô hình về hình dạng của vật. Các dụng cụ ngày nay đo điện tích của một chùm hạt, gọi là [cốc Faraday]{.idx}, dùng cùng ý tưởng này. @sec:gau-ice-pail-lab làm một chiếc thùng từ một hộp thiếc.

::: check chk:gau-conductors
1. Một quả cầu kim loại mang điện tích $Q$. Điện tích nằm ở đâu? Điện trường tại tâm của nó bằng bao nhiêu?
2. Ngay bên ngoài một vật dẫn, điện trường bằng \qty{500}{N/C} và hướng vào mặt. Điện tích trên một đơn vị diện tích ở đó bằng bao nhiêu?
3. Một hộp kim loại trung hòa chứa một điện tích \qty{+2}{nC}, treo trên một sợi chỉ và không chạm vào thành. Có bao nhiêu điện tích trên mặt trong của hộp, và bao nhiêu trên mặt ngoài?
4. Vì sao một lồng dây che chắn kém hơn một hộp kim loại kín?
:::
