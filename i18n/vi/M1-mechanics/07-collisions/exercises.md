---
title: Bài tập
source: content/M1-mechanics/07-collisions/exercises.md
source_hash: "e3d8d470"
translator: agent:m1ch07
reviewed_by: ""
---

Lấy $g = \const{g}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Trừ khi bài tập nói khác, các vật chuyển động trên một đường thẳng, và không có ngoại lực nào tác dụng lên chúng trong lúc va chạm.

## Va chạm trên một đường thẳng

::: exercise exr:sticky-wagons {level=1 kind=computation}
Một toa xe lửa \qty{20}{t} lăn với tốc độ \qty{2.0}{m/s} vào một toa \qty{30}{t} đang đứng yên, như @fig:exr-sticky-wagons cho thấy. Các khớp nối móc chặt vào nhau và hai toa cùng chuyển động tiếp. (a) Hai toa chuyển động với tốc độ bao nhiêu? (b) Việc móc nối biến bao nhiêu động năng thành các dạng năng lượng khác? (c) Năng lượng đó đi đâu? (d) Bây giờ toa \qty{30}{t} lăn với tốc độ \qty{2.0}{m/s} vào toa \qty{20}{t} đang đứng yên. Lúc này việc móc nối biến bao nhiêu động năng thành các dạng năng lượng khác? Hãy giải thích kết quả bằng khối lượng rút gọn.
:::

::: figure fig:exr-sticky-wagons {fig=m1-07-exr-sticky-wagons width=1}
Một toa \qty{20}{t} chạy với tốc độ \qty{2.0}{m/s} lăn về phía một toa \qty{30}{t} đang đứng yên. Các khớp nối móc chặt vào nhau khi hai toa chạm nhau (@exr:sticky-wagons).
:::

::: exercise exr:puck-boards {level=1 kind=computation}
Một đĩa khúc côn cầu trên băng \qty{0.17}{kg} trượt với tốc độ \qty{8.0}{m/s} thẳng vào thành chắn ở mép sân băng. Hệ số phục hồi của đĩa với thành chắn là 0,70, và thời gian tiếp xúc là \qty{5.0}{ms}. (a) Đĩa trượt ngược lại với tốc độ bao nhiêu? (b) Tìm xung lượng của thành chắn tác dụng lên đĩa và lực trung bình. (c) Đĩa mất bao nhiêu phần động năng của nó?
:::

::: exercise exr:three-ball-cradle {level=2 kind=computation}
Ba quả cầu thép treo thành một hàng trên các sợi dây, như trong @fig:exr-three-ball-cradle. Hai quả cầu A và B có khối lượng \qty{0.10}{kg}, còn quả cầu C có khối lượng \qty{0.20}{kg}. Giữa chúng có những khe hở nhỏ. Quả cầu A đập vào quả cầu B với tốc độ \qty{2.0}{m/s}. Mọi va chạm đều đàn hồi, và mỗi va chạm kết thúc trước khi va chạm tiếp theo bắt đầu. (a) Theo dõi lần lượt từng va chạm cho đến khi không còn quả cầu nào đập vào quả cầu khác. Các vận tốc cuối cùng bằng bao nhiêu? (b) Kiểm tra rằng động lượng và động năng lúc cuối bằng động lượng và động năng lúc đầu.
:::

::: figure fig:exr-three-ball-cradle {fig=m1-07-exr-three-ball-cradle width=1}
Ba quả cầu treo trên dây với những khe hở nhỏ: A và B có khối lượng \qty{0.10}{kg}, C có khối lượng \qty{0.20}{kg}. Quả cầu A chuyển động về phía B với tốc độ \qty{2.0}{m/s} (@exr:three-ball-cradle).
:::

::: exercise exr:elastic-from-cm-frame {level=2 kind=derivation}
Xuất phát từ @eq:elastic-cm, với $v_\mathrm{cm} = (m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$. Từ đó hãy suy ra @eq:elastic-1d. Sau đó chứng tỏ rằng @eq:elastic-cm cũng cho @eq:relative-velocity-reverses chỉ trong một dòng.
:::

::: exercise exr:largest-energy-transfer {level=3 kind=derivation}
Một vật khối lượng $m_1$ đập vào một vật khối lượng $m_2$ đang đứng yên trong một va chạm đàn hồi trên một đường thẳng. (a) Chứng tỏ rằng vật 2 nhận được phần $4q/(1 + q)^2$ động năng của vật 1, trong đó $q = m_2/m_1$. (b) Với $q$ bằng bao nhiêu thì phần đó lớn nhất? (c) Trong một lò phản ứng hạt nhân, các neutron nhanh phải mất năng lượng của chúng qua các va chạm với hạt nhân của một chất làm chậm. Hãy so sánh hydrogen ($q \approx 1$), carbon ($q \approx 12$) và chì ($q \approx 207$) khi dùng làm chất làm chậm, với các va chạm trực diện.
:::

::: exercise exr:stacked-balls {level=3 kind=computation}
Bạn giữ một quả bóng quần vợt \qty{58}{g} đặt trên một quả bóng rổ \qty{600}{g} và thả cả hai cùng lúc từ độ cao $h$, như @fig:exr-stacked-balls cho thấy. Quả bóng rổ chạm sàn trước và nảy lên. Sau đó, gần như ở cùng chỗ đó, nó gặp quả bóng quần vợt, lúc này vẫn đang chuyển động đi xuống. Coi cả hai va chạm là đàn hồi, và coi hai quả bóng là chất điểm. (a) Trong giới hạn quả bóng quần vợt có khối lượng không đáng kể, chứng tỏ rằng nó rời quả bóng rổ với tốc độ gấp ba tốc độ lúc nó tới, và lên đến độ cao $9h$. (b) Với các khối lượng thực, nó lên cao bao nhiêu? (c) Hãy thử làm việc này, ở ngoài trời. Vì sao quả bóng thật lên thấp hơn nhiều?
:::

::: figure fig:exr-stacked-balls {fig=m1-07-exr-stacked-balls width=1}
Một quả bóng quần vợt đặt trên một quả bóng rổ, được thả từ độ cao $h$. Quả bóng rổ nảy lên từ sàn, rồi quả bóng quần vợt nảy lên từ quả bóng rổ (@exr:stacked-balls).
:::

::: exercise exr:car-crash-calories {level=1 kind=estimation}
Một ô tô \qty{1500}{kg} đâm vào một rào chắn cứng với tốc độ \qty{50}{km/h} và dừng lại. (a) Vụ đâm biến bao nhiêu động năng thành các dạng năng lượng khác? Hãy ghi kết quả theo kilôjun và theo calo thực phẩm (kilocalo, \qty{1}{kcal} = \qty{4184}{J}) như trên nhãn thực phẩm. (b) Vụ đâm kéo dài khoảng \qty{0.1}{s}. Công suất trung bình của vụ đâm bằng bao nhiêu? (c) Vì sao một lượng năng lượng nhỏ như thế, tính theo thực phẩm, lại gây ra nhiều thiệt hại đến vậy?
:::

::: exercise exr:head-on-truck {level=2 kind=context}
Một xe tải \qty{3000}{kg} và một ô tô \qty{1000}{kg} va chạm trực diện, mỗi xe chạy với tốc độ \qty{50}{km/h}, và dính vào nhau. (a) Vận tốc của chúng sau va chạm bằng bao nhiêu? (b) Vận tốc của mỗi xe thay đổi bao nhiêu? (c) Những người trong ô tô và trong xe tải được giữ bằng dây an toàn và chuyển động cùng với xe của mình. Hãy so sánh điều họ cảm thấy. (d) Dùng khối lượng rút gọn để tìm động năng mà va chạm biến thành các dạng năng lượng khác.
:::

## Sự phục hồi và các lần nảy

::: exercise exr:e-two-heights {level=1 kind=computation}
Một quả bóng được thả từ độ cao \qty{1.50}{m} nảy lên đến \qty{1.20}{m}. Bỏ qua không khí. (a) Hệ số phục hồi của nó trên sàn này bằng bao nhiêu? (b) Ở lần nảy thứ hai, nó nảy lên cao bao nhiêu? (c) Ở mỗi lần nảy, nó mất bao nhiêu phần động năng của nó?
:::

::: exercise exr:click-times {level=2 kind=data}
Một điện thoại đặt trên sàn lát gạch ghi lại các tiếng gõ của một quả bóng nảy sau khi được thả. Ứng dụng cho các thời điểm của bảy tiếng gõ đầu tiên, tính bằng giây, kể từ tiếng thứ nhất: 0,000; 0,521; 0,969; 1,354; 1,686; 1,971 và 2,215. @fig:exr-click-times cho thấy các thời điểm đó. (a) Tìm sáu khoảng thời gian giữa các tiếng gõ và năm tỉ số của các khoảng thời gian kề nhau. (b) Tìm $e$ bằng giá trị trung bình an toàn hơn của @lab:bounce-restitution, chỉ dùng khoảng thời gian đầu tiên và khoảng thời gian cuối cùng giữa các tiếng gõ. Mỗi thời điểm tiếng gõ có độ bất định khoảng \qty{1}{ms}. Độ bất định của $e$ bằng bao nhiêu? (c) Quả bóng được thả từ độ cao bao nhiêu? (d) Nếu mô hình đúng đến cùng, quả bóng đứng yên sau tiếng gõ đầu tiên bao lâu?
:::

::: figure fig:exr-click-times {fig=m1-07-exr-click-times width=1}
Bản ghi của một điện thoại: âm thanh của một quả bóng nảy theo thời gian, với bảy tiếng gõ được đánh dấu và thời điểm của chúng tính bằng giây (@exr:click-times).
:::

## Hệ quy chiếu khối tâm

::: exercise exr:reduced-mass-equal {level=1 kind=derivation}
(a) Chứng tỏ rằng khối lượng rút gọn của hai khối lượng bằng nhau $m$ là $m/2$. (b) Chứng tỏ rằng $\mu$ luôn nhỏ hơn cả $m_1$ lẫn $m_2$. (c) Chứng tỏ rằng $\mu \to m_1$ khi $m_2 \to \infty$, và giải thích vì sao khối lượng rút gọn của một quả bóng và Trái Đất là khối lượng của quả bóng.
:::

::: exercise exr:deuterium-line {level=2 kind=context}
Năng lượng của các trạng thái của nguyên tử hydrogen tỉ lệ với khối lượng rút gọn của electron và hạt nhân (Tập Q1). Hạt nhân của hydrogen thường là một proton, có khối lượng $\const[6]{m_p}$. Hạt nhân của hydrogen nặng, deuterium, có khối lượng $\qty{3.34358e-27}{kg}$. Electron có khối lượng $\const[6]{m_e}$. (a) Tìm khối lượng rút gọn của mỗi nguyên tử, tính theo phần của khối lượng electron. (b) Vạch đỏ của hydrogen thường có bước sóng \qty{656.28}{nm}, và bước sóng tỉ lệ nghịch với năng lượng. Vạch đỏ của deuterium nằm ở đâu? (c) Năm 1932, Harold Urey và các đồng nghiệp đã tìm ra deuterium nhờ một vạch mờ nằm cạnh vạch đỏ của hydrogen. Vì sao họ cần một máy quang phổ có thể tách hai vạch cách nhau \qty{0.2}{nm}?
:::

## Va chạm trong mặt phẳng

::: exercise exr:puck-wall-angle {level=2 kind=computation}
Một đĩa khúc côn cầu trên băng $\qty{0.17}{kg}$ trượt với tốc độ $\qty{8.0}{m/s}$ vào thành chắn thẳng của sân băng, theo góc $40^\circ$ so với thành chắn, như @fig:exr-puck-wall-angle cho thấy. Thành chắn nhẵn, nên nó chỉ đẩy đĩa theo phương vuông góc với chính nó. Hệ số phục hồi đối với thành phần vận tốc vuông góc với thành chắn là 0,70. (a) Tìm tốc độ của đĩa sau lần nảy và góc giữa đường đi của nó và thành chắn. (b) Tìm xung lượng của thành chắn tác dụng lên đĩa. (c) Đĩa mất bao nhiêu phần động năng của nó? So sánh với @exr:puck-boards.
:::

::: figure fig:exr-puck-wall-angle {fig=m1-07-exr-puck-wall-angle width=1}
Một đĩa trượt vào thành chắn theo góc $40^\circ$ và rời đi theo một góc nhỏ hơn. Thành phần vận tốc dọc theo thành chắn không đổi, còn thành phần vuông góc với thành chắn đổi chiều và nhân với $e$ (@exr:puck-wall-angle).
:::

::: exercise exr:pucks-90 {level=2 kind=computation}
Trên một bàn đệm khí, một đĩa trượt với tốc độ $\qty{4.0}{m/s}$ đập vào một đĩa cùng khối lượng đang đứng yên. Sau va chạm, đĩa thứ nhất chuyển động theo góc $30^\circ$ so với đường đi ban đầu của nó, và đĩa thứ hai theo góc $45^\circ$ về phía bên kia, như @fig:exr-pucks-90 cho thấy. (a) Tìm tốc độ của cả hai đĩa. (b) Va chạm có đàn hồi không? Bao nhiêu phần động năng bị mất? (c) Không cần tính toán, làm sao bạn có thể biết điều đó chỉ từ hai góc?
:::

::: figure fig:exr-pucks-90 {fig=m1-07-exr-pucks-90 width=1}
Một đĩa đập vào một đĩa cùng khối lượng đang đứng yên trên một bàn đệm khí. Sau va chạm, hai đường đi hợp với đường đi ban đầu các góc $30^\circ$ và $45^\circ$, ở hai phía đối nhau (@exr:pucks-90).
:::

::: exercise exr:alpha-on-proton {level=1 kind=computation}
Một hạt alpha đập vào một proton đứng yên trong một va chạm đàn hồi. Hạt alpha nặng hơn proton 3,97 lần. (a) Hạt alpha có thể bị lệch đi một góc lớn nhất bằng bao nhiêu? (b) Proton có thể chuyển động ra theo phương vuông góc với đường đi của hạt alpha không?
:::

## Va chạm thực tế

::: exercise exr:ballistic-pendulum-energy {level=1 kind=computation}
Một viên đạn $\qty{5.0}{g}$ đập vào khối gỗ của một con lắc đạn đạo, nặng $\qty{1.50}{kg}$, và nằm lại trong đó. Khối gỗ đung đưa lên cao $\qty{8.0}{cm}$. (a) Viên đạn đã bay nhanh đến đâu? (b) Bao nhiêu động năng bị biến thành các dạng khác trong va chạm? (c) Một viên đạn thứ hai cùng loại, với cùng tốc độ, xuyên qua một khối gỗ giống hệt nặng $\qty{1.50}{kg}$ và ra khỏi khối gỗ với tốc độ $\qty{100}{m/s}$. Khối gỗ này đung đưa lên cao bao nhiêu? Lúc này bao nhiêu phần động năng của viên đạn bị biến thành các dạng khác?
:::

::: exercise exr:phone-drop {level=1 kind=context}
Một điện thoại $\qty{0.20}{kg}$ tuột khỏi tay ở độ cao $\qty{1.20}{m}$ so với sàn lát gạch. Nó nảy lên với $e = 0{,}30$. (a) Nó chạm sàn với tốc độ bao nhiêu, và nảy lên cao bao nhiêu? (b) Tìm xung lượng của sàn tác dụng lên điện thoại. (c) Không có ốp, sự tiếp xúc kéo dài khoảng $\qty{1.0}{ms}$. Một ốp mềm làm nó kéo dài $\qty{5.0}{ms}$. Tìm lực trung bình trong mỗi trường hợp và so sánh với trọng lượng của điện thoại. (d) Vì sao một ốp mềm bảo vệ được điện thoại, dù xung lượng gần như như nhau?
:::

::: exercise exr:gravity-assist-head-on {level=3 kind=derivation}
Một tàu thăm dò chuyển động với tốc độ $v$ so với Mặt Trời, thẳng về phía một hành tinh đang chuyển động với tốc độ $U$ theo chiều ngược lại. (a) Dùng hệ quy chiếu gắn với hành tinh để chứng tỏ rằng nếu hành tinh làm tàu bật thẳng trở lại, tàu rời đi với tốc độ $v + 2U$. (b) Với Sao Mộc, $U = \qty{13.06}{km/s}$, và một tàu có $v = \qty{10.0}{km/s}$, hãy tìm tốc độ này. (c) Thật ra một hành tinh không thể làm một tàu bật thẳng trở lại. Trên một hypebol với tốc độ $u$ ở xa hành tinh, đường đi quay một góc $\delta$ với $\sin(\delta/2) = 1/\varepsilon$, trong đó tâm sai là $\varepsilon = 1 + r_\mathrm{p}u^2/(GM)$ và $r_\mathrm{p}$ là khoảng cách gần nhất (Chương 12). Với Sao Mộc, $GM = \qty{1.26687e17}{m^3/s^2}$ và bán kính là $\qty{71492}{km}$. Tìm góc quay lớn nhất, cho một lần bay sượt qua các đám mây, và tốc độ của tàu so với Mặt Trời sau đó.
:::

## Thí nghiệm

::: exercise exr:golf-bounce-prediction {level=1 kind=data}
Trong @lab:bounce-restitution, quả bóng golf có $e = 0{,}873 \pm 0{,}003$ ở tốc độ va chạm $\qty{3.82}{m/s}$. (a) Bạn thả quả bóng từ $\qty{0.75}{m}$. Nó chạm sàn với tốc độ bao nhiêu? Giá trị $e$ của bài thí nghiệm có đúng cho lần thả này không? (b) Dự đoán độ cao của lần nảy đầu tiên, cùng với độ bất định của nó. (c) Bạn phải thả quả bóng từ độ cao nào để nó nảy lên tới $\qty{1.00}{m}$, nếu $e$ không đổi? Vì sao quả bóng thật sẽ nảy thấp hơn một chút?
:::

::: exercise exr:dart-density {level=2 kind=data}
Trong @lab:dart, độ biến thiên tốc độ quỹ đạo của Dimorphos là $\Delta v = \qty{2.71}{mm/s}$, và nếu không có vật chất bắn ra, với khối lượng riêng $\qty{2400}{kg/m^3}$, nó sẽ là $\Delta v_0 = \qty{0.769}{mm/s}$. Khối lượng riêng của Dimorphos chưa được đo. (a) Tìm $\beta$ trong mô hình đơn giản của bài thí nghiệm với các khối lượng riêng $\qty{1500}{kg/m^3}$ và $\qty{3300}{kg/m^3}$, và so sánh với các giá trị 2,2 và 4,9 của @cheng2023. (b) Với khối lượng riêng nào thì $\beta$ bằng 1, tức hoàn toàn không có cú đẩy của vật chất bắn ra? Khối lượng riêng đó có hợp lí cho một vật bằng đá không?
:::
