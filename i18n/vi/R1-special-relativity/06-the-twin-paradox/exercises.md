---
title: Bài tập
source: content/R1-special-relativity/06-the-twin-paradox/exercises.md
source_hash: "7b353658"
translator: agent
reviewed_by: ""
---

## Thời gian riêng

::: exercise exr:twn-taxi {level=1 kind=estimation}
Một tài xế taxi lái xe 8 giờ mỗi ngày, 250 ngày mỗi năm, trong 40 năm, với tốc độ trung bình \qty{15}{m/s}. Bỏ qua lực hấp dẫn và chuyển động quay của Trái Đất, vì chúng tác động như nhau lên người tài xế và lên một đồng hồ ở nhà. (a) Dùng $\sqrt{1 - v^2/c^2} \approx 1 - v^2/2c^2$ để tìm xem sau 40 năm, đồng hồ của người tài xế chỉ ít hơn bao nhiêu so với một đồng hồ ở nhà. (b) Người tài xế có trẻ hơn một lượng mà ai đó có thể nhận ra không?
:::

::: exercise exr:twn-pieces {level=1 kind=computation}
Một đường vũ trụ trong hệ quy chiếu $S$ đi từ sự kiện $(x, ct) = (0, 0)$ tới $(2, 4)$, rồi tới $(2, 6)$, rồi tới $(0, 9)$, tính bằng năm ánh sáng và năm (@fig:twn-exr-pieces). (a) Tìm tốc độ trên mỗi đoạn theo đơn vị $c$. (b) Tìm thời gian riêng của mỗi đoạn và của cả đường vũ trụ. (c) So sánh nó với thời gian riêng của đường vũ trụ thẳng từ $(0, 0)$ tới $(0, 9)$.
:::

::: figure fig:twn-exr-pieces {fig=r1-06-exr-pieces width=0.6}
Đường vũ trụ của @exr:twn-pieces trên giản đồ của $S$, tính bằng năm và năm ánh sáng. Nó gồm ba đoạn thẳng, với các góc tại $(2, 4)$ và $(2, 6)$. Đường vũ trụ thẳng từ $(0, 0)$ tới $(0, 9)$ chạy dọc trục thời gian.
:::

::: exercise exr:twn-probe-sum {level=2 kind=computation}
Xét tàu thăm dò của @ex:twn-probe. (a) Chia 5 năm của nó thành tám đoạn, mỗi đoạn 0,625 năm, và cộng thời gian riêng với nhịp ở giữa mỗi đoạn. (b) So sánh tổng với bốn đoạn và tổng với tám đoạn với tích phân, 4,398 năm. Khi số đoạn tăng gấp đôi, sai số giảm đi bao nhiêu lần? (c) Cả hai tổng đều lớn hơn tích phân. Dùng hình dạng của đường cong trong @fig:twn-proper-area để giải thích vì sao.
:::

::: exercise exr:twn-two-legs {level=3 kind=derivation}
Hai sự kiện $A$ và $B$ tạo thành một cặp thuộc kiểu thời gian. Dùng hệ quy chiếu trong đó $A$ là $(0, 0)$ và $B$ là $(0, T)$, với $x$ và $ct$ cùng một đơn vị. Một đường vũ trụ đi thẳng từ $A$ tới một sự kiện $P = (x, u)$ rồi đi thẳng tiếp tới $B$, với $|x| < u$ và $|x| < T - u$. (a) Chứng tỏ rằng thời gian riêng của nó là $\sqrt{u^2 - x^2} + \sqrt{(T - u)^2 - x^2}$, và giá trị này nhỏ hơn $T$ trừ khi $x = 0$. (b) Chứng tỏ rằng có thể chọn $P$ để thời gian riêng nhỏ tùy ý. (c) Vì sao không đường vũ trụ nào từ $A$ tới $B$ có thời gian riêng nhỏ nhất lớn hơn không?
:::

## Chuyến đi

::: exercise exr:twn-proxima {level=1 kind=context}
Proxima Centauri, ngôi sao gần Mặt Trời nhất, cách 4,24 năm ánh sáng. Một người trong cặp song sinh bay tới đó với tốc độ $0{,}6c$ rồi quay về, và quay đầu tức thời. Coi ngôi sao đứng yên trong hệ quy chiếu của Trái Đất. (a) Theo các đồng hồ của Trái Đất, chuyến đi mất bao lâu? (b) Theo đồng hồ của người du hành? (c) Lúc gặp lại, hai người chênh nhau bao nhiêu tuổi?
:::

::: exercise exr:twn-one-year {level=2 kind=estimation}
Một người muốn bay tới một ngôi sao cách 4 năm ánh sáng rồi quay về trong một năm theo đồng hồ của chính mình. (a) Chuyến đi phải có tốc độ bao nhiêu? (b) Người ở nhà chờ bao lâu? (c) Tốc độ ấy kém $c$ bao nhiêu?
:::

::: exercise exr:twn-real-trip {level=2 kind=computation}
Một con tàu bay tới một ngôi sao cách 4 năm ánh sáng rồi quay về, với bốn giai đoạn trong đó tốc độ của nó thay đổi đều trong hệ quy chiếu của Trái Đất. Mỗi giai đoạn kéo dài 1,00 năm của Trái Đất. Con tàu tăng tốc từ trạng thái đứng yên tới $0{,}8c$, bay đều với tốc độ $0{,}8c$, rồi giảm tốc tới đứng yên tại ngôi sao. Sau đó nó tăng tốc tới $0{,}8c$ về phía Trái Đất, bay đều, rồi giảm tốc tới đứng yên tại Trái Đất. (a) Con tàu đi được bao xa trong mỗi giai đoạn thay đổi tốc độ, và mỗi lần bay đều kéo dài bao lâu? (b) Tìm thời gian của cả chuyến đi ở nhà. (c) Dùng @ex:twn-probe để tìm thời gian trên đồng hồ của con tàu. (d) Bao nhiêu phần trong chênh lệch giữa hai đồng hồ đến từ bốn giai đoạn thay đổi tốc độ?
:::

## Vì sao hai người khác nhau

::: exercise exr:twn-jump-speeds {level=1 kind=computation}
Một người bay tới một ngôi sao cách 4 năm ánh sáng rồi quay về. Với các chuyến đi ở tốc độ $0{,}6c$, $0{,}9c$ và $0{,}99c$, hãy tìm (a) các số chỉ chậm của đồng hồ ở nhà mà người du hành đếm được trên hai chặng, và (b) bước nhảy lúc quay đầu. (c) Kiểm tra rằng trong mỗi trường hợp, hai phần ấy cộng lại bằng thời gian ở nhà.
:::

::: exercise exr:twn-inbound-frame {level=2 kind=computation}
Hãy tính chuyến đi của @fig:twn-trip trong hệ quy chiếu $S''$ của chặng về, chuyển động với vận tốc $-0{,}8c$ trong hệ quy chiếu của Trái Đất. (a) Tìm các sự kiện khởi hành, quay đầu và gặp lại trong $S''$. (b) Tìm vận tốc của người du hành trong $S''$ trên chặng đi. (c) Tìm số chỉ của cả hai đồng hồ lúc gặp lại.
:::

::: exercise exr:twn-circle {level=3 kind=derivation}
Một người du hành bay quanh một đường tròn bán kính $R$ với tốc độ không đổi $v$ trong một hệ quy chiếu quán tính $S$, rồi trở về với người còn lại của cặp song sinh, đang đứng yên tại điểm xuất phát. (a) Chứng tỏ rằng một vòng mất $2\pi R/v$ ở nhà và $(2\pi R/v)\sqrt{1 - v^2/c^2}$ trên đồng hồ của người du hành. (b) Tìm cả hai thời gian với $R = 1$ năm ánh sáng và $v = 0{,}6c$. (c) Ở mỗi thời điểm, người du hành thấy người ở nhà chuyển động với tốc độ $0{,}6c$, nên người du hành chờ đợi đồng hồ ở nhà chạy chậm. Thế nhưng lúc gặp lại nó lại chỉ nhiều hơn. Bước nào trong lập luận của người du hành sai?
:::

## Các tín hiệu

::: exercise exr:twn-signals-slow {level=1 kind=computation}
Hai người trong cặp song sinh gửi cho nhau một tín hiệu mỗi năm một lần theo đồng hồ của chính mình. Một người bay với tốc độ $0{,}6c$ tới một ngôi sao cách 3 năm ánh sáng rồi bay về, và quay đầu tức thời. (a) Tìm $\kappa$ của @eq:twn-signal-rate. (b) Mỗi người nhận được bao nhiêu tín hiệu trên mỗi chặng của chuyến đi, và tổng cộng bao nhiêu? (c) Kiểm tra rằng các tổng ấy bằng số tuổi của hai người lúc gặp lại.
:::

::: exercise exr:twn-signals-stop {level=3 kind=derivation}
Người du hành của @ex:twn-signals bay với tốc độ $0{,}8c$ tới ngôi sao cách 4 năm ánh sáng, nghỉ ở đó 2 năm rồi bay về với tốc độ $0{,}8c$. Cả hai người gửi một tín hiệu vào mỗi ngày sinh nhật theo đồng hồ của chính mình. (a) Tìm số tuổi của hai người lúc gặp lại. (b) Đếm số tín hiệu mà người du hành nhận được trên đường đi, trong lúc nghỉ và trên đường về. (c) Đếm số tín hiệu mà người ở nhà nhận được, và cho biết nhịp thay đổi vào những lúc nào. (d) Giải thích vì sao thời gian nghỉ cộng thêm 2 vào số đếm của mỗi người.
:::

## Những đồng hồ thật

::: exercise exr:twn-hk-data {level=2 kind=data}
*Dữ liệu.* Bộ dữ liệu `hafele-keating-1972` chứa thời gian nhanh thêm của bốn đồng hồ được mang bay năm 1971 [@hafele1972b]. Về phía đông, chúng là $-57$, $-74$, $-55$ và $-51$ ns, còn về phía tây là 277, 284, 266 và 266 ns. (a) Tìm giá trị trung bình của mỗi chuyến. (b) Trừ đi tác dụng dự đoán của hấp dẫn, 144 ns về phía đông và 179 ns về phía tây, để tìm tác dụng đo được của tốc độ. So sánh nó với các giá trị dự đoán $-184 \pm 18$ và $96 \pm 10$ ns. (c) Đồng hồ nào nằm xa giá trị trung bình của chuyến bay của nó nhất, và xa bao nhiêu?
:::

::: exercise exr:twn-sky-west {level=1 kind=computation}
Một máy bay bay về phía tây dọc theo xích đạo với tốc độ \qty{465.1}{m/s} so với mặt đất, đúng bằng tốc độ mà mặt đất chuyển động về phía đông trong hệ quy chiếu của tâm Trái Đất. Bỏ qua hấp dẫn. (a) Tốc độ của máy bay trong hệ quy chiếu của tâm là bao nhiêu? (b) Một vòng mất $2\pi R/v$, với $R = \qty{6378}{km}$. Sau một vòng, đồng hồ được mang bay nhanh thêm bao nhiêu so với đồng hồ trên mặt đất?
:::

::: exercise exr:twn-station {level=2 kind=estimation}
Trạm Vũ trụ Quốc tế bay quanh Trái Đất với tốc độ khoảng \qty{7.66}{km/s}, ở độ cao \qty{400}{km}. Hấp dẫn làm các đồng hồ của trạm nhanh thêm $4{,}1 \times 10^{-11}$ của mỗi giây so với các đồng hồ trên mặt đất (Chương 12). Bỏ qua chuyển động của mặt đất. (a) Tìm phần chậm đi của mỗi giây do tốc độ. (b) Một nhà du hành vũ trụ ở trên trạm sáu tháng, tức \qty{1.58e7}{s}. Khi trở về, nhà du hành trẻ hơn người song sinh ở lại mặt đất bao nhiêu?
:::

::: exercise exr:twn-pilot {level=1 kind=context}
Một phi công bay 900 giờ mỗi năm trong 30 năm, với tốc độ \qty{250}{m/s} ở độ cao \qty{11}{km}. Các chuyến bay về phía đông và về phía tây nhiều như nhau, nên trung bình các số hạng đến từ sự quay của Trái Đất triệt tiêu nhau. (a) Tìm nhịp mà đồng hồ của phi công chậm đi do tốc độ, và nhịp mà nó nhanh thêm do độ cao. (b) Sau 30 năm, phi công già hơn hay trẻ hơn người song sinh ở lại mặt đất, và chênh lệch bao nhiêu?
:::

## Thực hành

::: exercise exr:twn-lab-floor {level=1 kind=estimation}
Bạn đạp xe một vòng trên đường bằng phẳng với tốc độ \qty{5.0}{m/s} trong một giờ rồi về nhà. Người song sinh của bạn ở suốt giờ ấy trong một căn hộ cao \qty{6.0}{m} so với mặt đường. (a) Đồng hồ của bạn chậm đi bao nhiêu do tốc độ? (b) Đồng hồ của người song sinh nhanh thêm bao nhiêu do độ cao, so với một đồng hồ dưới mặt đường? (c) Cuối giờ, đồng hồ của ai chỉ nhiều hơn, và nhiều hơn bao nhiêu?
:::

::: exercise exr:twn-lab-noise {level=2 kind=estimation}
Các tốc độ trong bản ghi của @lab:twn-trip phân tán quanh tốc độ thật $v_0$ với các sai số $e$ ngẫu nhiên từ hàng này sang hàng khác, có trung bình bằng không và độ phân tán $\sigma = \qty{0.3}{m/s}$. (a) Chứng tỏ rằng trung bình của $v^2$ trên nhiều hàng là $v_0^2 + \sigma^2$. (b) Với một chuyến đi bộ ở tốc độ \qty{1.4}{m/s}, độ phân tán làm độ chậm đi do tốc độ tăng thêm bao nhiêu phần? (c) Các độ cao phân tán \qty{5}{m} một cách ngẫu nhiên từ hàng này sang hàng khác. Vì sao điều này ít ảnh hưởng tới phần nhanh thêm do độ cao hơn một sai số \qty{5}{m} trong độ cao của cửa nhà?
:::
