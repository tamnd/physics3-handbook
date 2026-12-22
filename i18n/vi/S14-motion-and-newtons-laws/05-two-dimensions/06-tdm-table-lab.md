---
title: "Thực hành: một quả bóng rời khỏi mặt bàn"
source: content/S14-motion-and-newtons-laws/05-two-dimensions/06-tdm-table-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Bài thực hành này trả lời câu hỏi của chương bằng một phép đo. Một viên bi lăn xuống một cái máng ngắn, chạy dọc mặt bàn và rời khỏi mép bàn. Bạn đo tốc độ ném của nó từ một video, dự đoán điểm chạm sàn bằng @eq:tdm-range, và kiểm tra dự đoán trên giấy than. Giống như trong tờ ghi chép của Galileo, bạn thay đổi độ cao xuất phát trên máng.

Viên bi rời mép bàn theo phương ngang với tốc độ $v$. Tâm của nó ở cao hơn mặt bàn một bán kính lúc bắt đầu rơi và cao hơn sàn một bán kính lúc kết thúc. Vậy tâm viên bi rơi qua độ cao $H$ của mặt bàn so với sàn, và tầm xa dự đoán là
$$ R = v \sqrt{\frac{2H}{g}} . $$
Hệ thức này đúng cho một cú ném ngang xuống một sàn phẳng, khi bỏ qua không khí.

## Bài thực hành

::: lab lab:tdm-table-launch (Một viên bi rời khỏi mặt bàn chạm sàn ở đâu) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ ném của một viên bi bằng Tracker với bốn độ cao xuất phát trên một cái máng, dự đoán mỗi khoảng cách chạm sàn bằng @eq:tdm-range, và so sánh dự đoán với khoảng cách chạm sàn đo được.

*Dụng cụ.* Một viên bi. Một cây thước có rãnh, hoặc hai cây thước dán cạnh nhau, làm máng. Vài cuốn sách để kê cao một đầu máng. Một cái bàn có mép thẳng. Một điện thoại quay được 60 khung hình mỗi giây, đặt trên một chồng sách. Một máy tính có Tracker. Một thước dây. Một tờ giấy trắng, một tờ giấy than và băng dính, hoặc phấn bôi lên viên bi. Một sợi chỉ buộc một vật nặng nhỏ, như một chiếc chìa khóa, làm dây dọi.

*Lắp đặt.* @fig:tdm-lab-setup cho thấy cách lắp đặt. Hãy kê cao một đầu máng bằng sách và để đầu thấp của nó tựa trên mặt bàn, cách mép bàn khoảng \qty{20}{cm}, để viên bi lăn đoạn cuối trên mặt bàn phẳng. Hãy đánh dấu các điểm xuất phát trên máng ở các độ cao $h$ = 2, 4, 6 và 8 cm so với mặt bàn. Hãy đặt một cây thước thứ hai trên bàn dọc theo đường đi của viên bi, gần mép bàn, để làm tỉ lệ cho video. Hãy đặt điện thoại bên cạnh bàn, ngang với mặt bàn, để nó quay \qty{15}{cm} cuối của đường đi từ bên cạnh. Hãy đo độ cao $H$ của mặt bàn so với sàn. Hãy treo dây dọi từ mép bàn, ở chỗ viên bi rời khỏi mép, và đánh dấu điểm nằm dưới nó trên sàn. Hãy dán tờ giấy trắng xuống sàn phía trước điểm này, với tờ giấy than ở trên.

::: figure fig:tdm-lab-setup {fig=s14-05-lab-setup width=1}
Cách lắp đặt của bài thực hành (không theo tỉ lệ). Viên bi xuất phát ở độ cao $h$ trên máng, lăn lên mặt bàn và rời mép bàn theo phương ngang. Điện thoại quay đoạn cuối của đường đi bên cạnh một cây thước. Viên bi rơi qua độ cao $H$ và để lại vết trên tờ giấy trên sàn, ở tầm xa $R$ tính từ điểm nằm dưới mép bàn.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn: nếu viên bi chạm sàn cách điểm nằm dưới mép bàn \qty{20}{cm} khi nó xuất phát ở \qty{2}{cm}, thì nó chạm sàn ở đâu khi nó xuất phát ở \qty{8}{cm}?
2. Hãy bắt đầu quay video. Hãy thả viên bi từ trạng thái đứng yên ở vạch thấp nhất, không đẩy.
3. Hãy bắt viên bi sau khi nó chạm sàn, và đánh số vết của nó trên tờ giấy.
4. Hãy làm ba lần chạy từ mỗi vạch trong bốn vạch.
5. Trong Tracker, hãy đặt tỉ lệ bằng cây thước trên bàn. Hãy đánh dấu viên bi trong mỗi khung hình của \qty{10}{cm} cuối của nó trên mặt bàn, và đọc tốc độ của nó từ độ dốc của đồ thị $x$ theo $t$, tới \qty{0.01}{m/s}.
6. Hãy đo tầm xa của mỗi lần chạy từ điểm nằm dưới mép bàn tới giữa vết, tới \qty{1}{mm}.
7. Với mỗi độ cao xuất phát, hãy tìm giá trị trung bình và một nửa khoảng biến thiên của ba tốc độ, và làm tương tự cho ba khoảng cách chạm sàn. Hãy dùng nửa khoảng biến thiên lớn nhất của mỗi loại làm độ bất định của loại đó, như trong bài thực hành của Chương 3.
8. Hãy tìm tầm xa dự đoán $R = v\sqrt{2H/g}$ từ mỗi tốc độ trung bình. Độ bất định của nó bằng độ bất định của tốc độ nhân với $\sqrt{2H/g}$.
9. Hãy vẽ tầm xa dự đoán và tầm xa đo được theo độ cao xuất phát $h$, với các thanh sai số.

::: safety
Viên bi rơi xuống sàn bên cạnh bàn. Hãy giữ sàn trống, và bắt hoặc nhặt viên bi sau mỗi lần chạy, để không ai giẫm lên nó và trượt ngã. Hãy để viên bi tránh xa trẻ nhỏ, vì các em có thể nuốt phải nó.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả gì. Nó dùng một cái bàn cao \qty{0.762}{m} và các tốc độ ném thật bằng 0,53; 0,75; 0,92 và \qty{1.06}{m/s}. Tốc độ phân tán khoảng \qty{0.01}{m/s} từ lần chạy này sang lần chạy khác và trong mỗi số đọc của Tracker, và mỗi vết chạm sàn phân tán khoảng \qty{3}{mm}.

Thời gian rơi của tâm viên bi là $\sqrt{2 \times \qty{0.762}{m} / \const{g}} = \qty{0.394}{s}$, như nhau cho mọi lần chạy.

| độ cao xuất phát $h$ (cm) | 2,0 | 4,0 | 6,0 | 8,0 |
| --- | --- | --- | --- | --- |
| các tốc độ (m/s) | 0,53; 0,52; 0,53 | 0,76; 0,72; 0,75 | 0,93; 0,94; 0,92 | 1,04; 1,07; 1,08 |
| tốc độ trung bình $v$ (m/s) | 0,527 | 0,743 | 0,930 | 1,063 |
| nửa khoảng biến thiên của $v$ (m/s) | 0,005 | 0,020 | 0,010 | 0,020 |
| $R$ dự đoán (cm) | 20,76 | 29,30 | 36,66 | 41,91 |
| các tầm xa (cm) | 21,6; 20,2; 21,3 | 28,7; 29,3; 29,2 | 36,5; 36,4; 35,9 | 41,7; 41,8; 41,9 |
| $R$ đo được trung bình (cm) | 21,03 | 29,07 | 36,27 | 41,80 |
| nửa khoảng biến thiên của $R$ (cm) | 0,70 | 0,30 | 0,30 | 0,10 |

Nửa khoảng biến thiên lớn nhất của các tốc độ là \qty{0.020}{m/s}, nên mỗi tầm xa dự đoán có độ bất định $\qty{0.020}{m/s} \times \qty{0.3941}{s} = \qty{0.79}{cm}$. Nửa khoảng biến thiên lớn nhất của các khoảng cách chạm sàn là \qty{0.70}{cm}, và đây là độ bất định của mỗi tầm xa đo được. Một sai số \qty{2}{mm} của $H$ làm thời gian rơi thay đổi khoảng 0,1 phần trăm. @fig:tdm-lab-graph vẽ hai bộ tầm xa.

::: figure fig:tdm-lab-graph {fig=s14-05-lab-graph width=1}
Tầm xa của một viên bi được ném ngang từ một cái bàn cao \qty{0.762}{m} theo độ cao xuất phát trên máng. Các số đọc là số đọc mô phỏng, với độ phân tán khoảng \qty{0.01}{m/s} ở các tốc độ và khoảng \qty{3}{mm} ở các vết chạm sàn. Vòng tròn rỗng: dự đoán từ tốc độ đo được, với các thanh sai số \qty{0.79}{cm}. Chấm: đo được, với các thanh sai số \qty{0.70}{cm}, vẽ lệch sang phải một chút.
:::

## Bài thực hành cho thấy điều gì

Tầm xa đo được trừ đi tầm xa dự đoán là $+0{,}27$; $-0{,}23$; $-0{,}39$ và $-0{,}11$ cm với bốn độ cao xuất phát. Mỗi hiệu nhỏ hơn tổng của hai độ bất định, \qty{1.5}{cm}, nên ở mỗi độ cao phép đo phù hợp với dự đoán. Với một cú ném ngang xuống một sàn phẳng, khi bỏ qua không khí, quy tắc $R = v\sqrt{2H/g}$ dự đoán chỗ viên bi chạm sàn với sai lệch dưới \qty{1}{cm} trên các tầm xa từ \qty{20}{cm} tới \qty{42}{cm}.

Bảng cũng cho thấy kết quả của Galileo. Từ độ cao xuất phát thấp nhất tới cao nhất, độ cao xuất phát tăng bốn lần, và tốc độ trung bình và tầm xa đều tăng khoảng hai lần: $\qty{1.063}{m/s} / \qty{0.527}{m/s} = 2{,}02$, và $\qty{41.80}{cm} / \qty{21.03}{cm} = 1{,}99$. Tốc độ tăng theo $\sqrt{h}$, như ở @sec:tdm-horizontal-launch, và tầm xa tăng theo tốc độ.

Ba hiệu ứng có thể đẩy mọi tầm xa về cùng một phía. Chúng là sai số hệ thống, và chạy thêm nhiều lần không loại bỏ được chúng. Nếu mép bàn bị bo tròn, viên bi có thể rời mép khi đang đi xuống một chút, và nó chạm sàn gần hơn. Nếu bạn đo từ chân bàn, không phải từ điểm nằm dưới mép bàn, mọi tầm xa đều lệch cùng một khoảng. Nếu viên bi chậm dần trên mặt bàn, một tốc độ đo ở xa mép bàn là quá lớn. Vì vậy hãy đo tốc độ trong \qty{10}{cm} cuối, và đo tầm xa từ dấu của dây dọi.

::: check chk:tdm-table-lab
1. Vì sao thời gian rơi như nhau cho cả mười hai lần chạy?
2. Một viên bi rời cái bàn của bài thực hành với tốc độ \qty{0.80}{m/s}. Hãy dự đoán tầm xa của nó.
3. Một học sinh đo mọi tầm xa từ chân bàn, lùi vào \qty{4}{cm} so với mép bàn. Điều này làm các tầm xa đo được thay đổi thế nào?
:::
