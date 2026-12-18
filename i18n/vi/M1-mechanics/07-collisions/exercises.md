---
title: Bài tập
source: content/M1-mechanics/07-collisions/exercises.md
source_hash: "4cdffad2"
translator: agent:m1ch07
reviewed_by: ""
---

Lấy $g = \const[3]{g_n}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Trừ khi bài tập nói khác, các vật chuyển động trên một đường thẳng, và không có ngoại lực nào tác dụng lên chúng trong lúc va chạm.

## Va chạm trên một đường thẳng

::: exercise exr:sticky-wagons {level=1 kind=computation}
Một toa xe lửa 20 t lăn với tốc độ 2,0 m/s vào một toa 30 t đang đứng yên, như @fig:exr-sticky-wagons cho thấy. Các khớp nối móc chặt vào nhau và hai toa cùng chuyển động tiếp. (a) Hai toa chuyển động với tốc độ bao nhiêu? (b) Việc móc nối biến bao nhiêu động năng thành các dạng năng lượng khác? (c) Năng lượng đó đi đâu?
:::

::: figure fig:exr-sticky-wagons {fig=m1-07-exr-sticky-wagons width=1}
Một toa 20 t chạy với tốc độ 2,0 m/s lăn về phía một toa 30 t đang đứng yên. Các khớp nối móc chặt vào nhau khi hai toa chạm nhau (@exr:sticky-wagons).
:::

::: exercise exr:puck-boards {level=1 kind=computation}
Một đĩa khúc côn cầu trên băng 0,17 kg trượt với tốc độ 8,0 m/s thẳng vào thành chắn ở mép sân băng. Hệ số phục hồi của đĩa với thành chắn là 0,70, và thời gian tiếp xúc là 5,0 ms. (a) Đĩa trượt ngược lại với tốc độ bao nhiêu? (b) Tìm xung lượng của thành chắn tác dụng lên đĩa và lực trung bình. (c) Đĩa mất bao nhiêu phần động năng của nó?
:::

::: exercise exr:three-ball-cradle {level=2 kind=computation}
Ba quả cầu thép treo thành một hàng trên các sợi dây, như trong @fig:exr-three-ball-cradle. Hai quả cầu A và B có khối lượng 0,10 kg, còn quả cầu C có khối lượng 0,20 kg. Giữa chúng có những khe hở nhỏ. Quả cầu A đập vào quả cầu B với tốc độ 2,0 m/s. Mọi va chạm đều đàn hồi, và mỗi va chạm kết thúc trước khi va chạm tiếp theo bắt đầu. (a) Theo dõi lần lượt từng va chạm cho đến khi không còn quả cầu nào đập vào quả cầu khác. Các vận tốc cuối cùng bằng bao nhiêu? (b) Kiểm tra rằng động lượng và động năng lúc cuối bằng động lượng và động năng lúc đầu.
:::

::: figure fig:exr-three-ball-cradle {fig=m1-07-exr-three-ball-cradle width=1}
Ba quả cầu treo trên dây với những khe hở nhỏ: A và B có khối lượng 0,10 kg, C có khối lượng 0,20 kg. Quả cầu A chuyển động về phía B với tốc độ 2,0 m/s (@exr:three-ball-cradle).
:::

::: exercise exr:elastic-from-cm-frame {level=2 kind=derivation}
Xuất phát từ @eq:elastic-cm, với $v_\mathrm{cm} = (m_1 v_{1\mathrm{i}} + m_2 v_{2\mathrm{i}})/(m_1 + m_2)$. Từ đó hãy suy ra @eq:elastic-1d. Sau đó chứng tỏ rằng @eq:elastic-cm cũng cho @eq:relative-velocity-reverses chỉ trong một dòng.
:::

::: exercise exr:largest-energy-transfer {level=3 kind=derivation}
Một vật khối lượng $m_1$ đập vào một vật khối lượng $m_2$ đang đứng yên trong một va chạm đàn hồi trên một đường thẳng. (a) Chứng tỏ rằng vật 2 nhận được phần $4q/(1 + q)^2$ động năng của vật 1, trong đó $q = m_2/m_1$. (b) Với $q$ bằng bao nhiêu thì phần đó lớn nhất? (c) Trong một lò phản ứng hạt nhân, các neutron nhanh phải mất năng lượng của chúng qua các va chạm với hạt nhân của một chất làm chậm. Hãy so sánh hydrogen ($q \approx 1$), carbon ($q \approx 12$) và chì ($q \approx 207$) khi dùng làm chất làm chậm, với các va chạm trực diện.
:::

::: exercise exr:stacked-balls {level=3 kind=computation}
Bạn giữ một quả bóng tennis 58 g đặt trên một quả bóng rổ 600 g và thả cả hai cùng lúc từ độ cao $h$, như @fig:exr-stacked-balls cho thấy. Quả bóng rổ chạm sàn trước và nảy lên. Sau đó, gần như ở cùng chỗ đó, nó gặp quả bóng tennis, lúc này vẫn đang chuyển động đi xuống. Coi cả hai va chạm là đàn hồi, và coi hai quả bóng là chất điểm. (a) Trong giới hạn quả bóng tennis có khối lượng không đáng kể, chứng tỏ rằng nó rời quả bóng rổ với tốc độ gấp ba tốc độ lúc nó tới, và lên đến độ cao $9h$. (b) Với các khối lượng thực, nó lên cao bao nhiêu? (c) Hãy thử làm việc này, ở ngoài trời. Vì sao quả bóng thật lên thấp hơn nhiều?
:::

::: figure fig:exr-stacked-balls {fig=m1-07-exr-stacked-balls width=1}
Một quả bóng tennis đặt trên một quả bóng rổ, được thả từ độ cao $h$. Quả bóng rổ nảy lên từ sàn, rồi quả bóng tennis nảy lên từ quả bóng rổ (@exr:stacked-balls).
:::

::: exercise exr:car-crash-calories {level=1 kind=estimation}
Một ô tô 1500 kg đâm vào một rào chắn cứng với tốc độ 50 km/h và dừng lại. (a) Vụ đâm biến bao nhiêu động năng thành các dạng năng lượng khác? Hãy ghi kết quả theo kilojoule và theo calo thực phẩm (kilocalo, 1 kcal = 4184 J) như trên nhãn thực phẩm. (b) Vụ đâm kéo dài khoảng 0,1 s. Công suất trung bình của vụ đâm bằng bao nhiêu? (c) Vì sao một lượng năng lượng nhỏ như thế, tính theo thực phẩm, lại gây ra nhiều thiệt hại đến vậy?
:::

::: exercise exr:head-on-truck {level=2 kind=context}
Một xe tải 3000 kg và một ô tô 1000 kg va chạm trực diện, mỗi xe chạy với tốc độ 50 km/h, và dính vào nhau. (a) Vận tốc của chúng sau va chạm bằng bao nhiêu? (b) Vận tốc của mỗi xe thay đổi bao nhiêu? (c) Những người trong ô tô và trong xe tải được giữ bằng dây an toàn và chuyển động cùng với xe của mình. Hãy so sánh điều họ cảm thấy. (d) Dùng khối lượng rút gọn để tìm động năng mà va chạm biến thành các dạng năng lượng khác.
:::

## Sự phục hồi và các lần nảy

::: exercise exr:e-two-heights {level=1 kind=computation}
Một quả bóng được thả từ độ cao 1,50 m nảy lên đến 1,20 m. Bỏ qua không khí. (a) Hệ số phục hồi của nó trên sàn này bằng bao nhiêu? (b) Ở lần nảy thứ hai, nó nảy lên cao bao nhiêu? (c) Ở mỗi lần nảy, nó mất bao nhiêu phần động năng của nó?
:::

::: exercise exr:click-times {level=2 kind=data}
Một điện thoại đặt trên sàn lát gạch ghi lại các tiếng gõ của một quả bóng nảy sau khi được thả. Ứng dụng cho các thời điểm của bảy tiếng gõ đầu tiên, tính bằng giây, kể từ tiếng thứ nhất: 0,000; 0,521; 0,969; 1,354; 1,686; 1,971 và 2,215. @fig:exr-click-times cho thấy các thời điểm đó. (a) Tìm sáu khoảng thời gian giữa các tiếng gõ và năm tỉ số của các khoảng thời gian kề nhau. (b) Tìm $e$, cùng với độ bất định chuẩn của giá trị trung bình của nó. (c) Quả bóng được thả từ độ cao bao nhiêu? (d) Nếu mô hình đúng đến cùng, quả bóng đứng yên sau tiếng gõ đầu tiên bao lâu?
:::

::: figure fig:exr-click-times {fig=m1-07-exr-click-times width=1}
Bản ghi của một điện thoại: âm thanh của một quả bóng nảy theo thời gian, với bảy tiếng gõ được đánh dấu và thời điểm của chúng tính bằng giây (@exr:click-times).
:::

## Hệ quy chiếu khối tâm

::: exercise exr:reduced-mass-equal {level=1 kind=derivation}
(a) Chứng tỏ rằng khối lượng rút gọn của hai khối lượng bằng nhau $m$ là $m/2$. (b) Chứng tỏ rằng $\mu$ luôn nhỏ hơn cả $m_1$ lẫn $m_2$. (c) Chứng tỏ rằng $\mu \to m_1$ khi $m_2 \to \infty$, và giải thích vì sao khối lượng rút gọn của một quả bóng và Trái Đất là khối lượng của quả bóng.
:::

::: exercise exr:deuterium-line {level=2 kind=context}
Năng lượng của các trạng thái của nguyên tử hydrogen tỉ lệ với khối lượng rút gọn của electron và hạt nhân (Tập Q1). Hạt nhân của hydrogen thường là một proton, có khối lượng $\const[6]{m_p}$. Hạt nhân của hydrogen nặng, deuterium, có khối lượng $3{,}34358 \times 10^{-27}\,\mathrm{kg}$. Electron có khối lượng $\const[6]{m_e}$. (a) Tìm khối lượng rút gọn của mỗi nguyên tử, tính theo phần của khối lượng electron. (b) Vạch đỏ của hydrogen thường có bước sóng 656,28 nm, và bước sóng tỉ lệ nghịch với năng lượng. Vạch đỏ của deuterium nằm ở đâu? (c) Năm 1932, Harold Urey và các đồng nghiệp đã tìm ra deuterium nhờ một vạch mờ nằm cạnh vạch đỏ của hydrogen. Vì sao họ cần một máy quang phổ có thể tách hai vạch cách nhau 0,2 nm?
:::
