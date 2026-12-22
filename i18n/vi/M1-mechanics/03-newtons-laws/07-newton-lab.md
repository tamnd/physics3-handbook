---
title: Thí nghiệm
source: content/M1-mechanics/03-newtons-laws/07-newton-lab.md
source_hash: "7087c5ad"
translator: agent:m1ch03
reviewed_by: ""
---

Bạn có thể kiểm tra hai định luật Newton ngay trên bàn bếp, với một chiếc xe đồ chơi, một điện thoại và vài chai nước. Trong thí nghiệm thứ nhất của mục này, một túi đựng các chai nhỏ treo ở đầu sợi dây và kéo chiếc xe, còn điện thoại đặt trên xe ghi lại gia tốc. Bạn kiểm tra định luật 1 với xe không có túi, và kiểm tra định luật 2 với sáu lực kéo khác nhau. Trong thí nghiệm thứ hai, bạn dùng số liệu của một cuộc đua thật: bạn khớp mô hình vận động viên chạy nước rút của @sec:equations-of-motion với thời gian từng chặng của ba người giành huy chương ở chung kết \qty{100}{m} tại Berlin năm 2009. Hãy viết báo cáo của mỗi thí nghiệm như Chương 1 đã làm: nêu giá trị, độ bất định, một bước kiểm tra quy luật của số liệu, và một phép so sánh với một giá trị độc lập.

::: lab lab:cart-second-law (Xe được kéo bởi một túi treo) {kind=home kit=phone}
Mục tiêu là tìm khối lượng của một chiếc xe từ gia tốc của nó, bằng @eq:second-law, rồi so sánh với khối lượng đo bằng cân nhà bếp.

Bạn cần một điện thoại có phyphox và một xe đồ chơi hoặc một ván trượt, bánh quay trơn và chở được điện thoại. Bạn cũng cần một mặt bàn nhẵn nằm ngang, một tấm ván dài khoảng \qty{1}{m}, một sợi dây dài khoảng \qty{1.5}{m} và một ống chỉ lồng vào cây bút chì làm ròng rọc. Để làm vật nặng và để đo, bạn cần sáu chai nước nhỏ mỗi chai \qty{50}{g}, một túi nhẹ để treo chúng, băng dính, một cái gối, một cân nhà bếp và một thước.

::: safety
Vặn chặt nắp mỗi chai, và giữ nước xa điện thoại. Dán điện thoại vào xe để nó không trượt ra. Đặt một vật chắn mềm trên bàn, ví dụ một khăn gấp, cách mép bàn \qty{0.30}{m}, để xe dừng trước khi tới mép. Đặt gối trên sàn dưới túi, và để chân xa chỗ đó. Không đứng lên ghế để có quãng rơi dài hơn.
:::

@fig:newton-cart-setup cho thấy cách bố trí. Sợi dây đi từ xe qua ống chỉ ở mép bàn xuống túi. Trong khi túi rơi, các lực đúng như trong giản đồ lực của hình: dây kéo xe về phía trước với lực căng $\mathbf{F}_T$, ma sát $\mathbf{F}_f$ kéo xe về phía sau, và $\mathbf{F}_N$ cân bằng với $\mathbf{F}_g$. Túi có trọng lượng $m_h\mathbf{g}$ hướng xuống và $\mathbf{F}_T$ hướng lên. Viết định luật 2 cho xe và cho túi, rồi cộng hai phương trình. Lực căng triệt tiêu, như ở @sec:free-body-diagrams, và
$$ a = \frac{m_h g - F_f}{M}, $$ {#eq:lab-cart}
trong đó $M$ là tổng khối lượng chuyển động: xe, điện thoại, các chai trên xe, túi và các chai trong túi. Nếu bạn chuyển một chai từ xe vào túi, lực kéo $m_h g$ tăng còn $M$ không đổi. Vì vậy đồ thị của $a$ theo $m_h g$ là một đường thẳng có hệ số góc $1/M$ và tung độ gốc $-F_f/M$.

::: figure fig:newton-cart-setup {fig=m1-03-cart-lab-setup width=1}
(a) Xe với điện thoại và các chai, sợi dây vắt qua ống chỉ, và túi phía trên gối. (b) Giản đồ lực của xe và của túi trong khi túi rơi. Các mũi tên của xe không cùng tỉ lệ với các mũi tên của túi.
:::

Trước hết, kiểm tra định luật 1 (phần A). Tháo túi khỏi dây. Đặt tấm ván lên bàn và đặt xe lên ván, với cả sáu chai trên xe. Đẩy nhẹ xe một cái và quan sát. Trên ván nằm ngang, xe chậm dần vì ma sát tác dụng lên nó. Kê một quyển sách mỏng hoặc vài đồng xu dưới đầu xa của ván, rồi thử lại. Thay đổi độ cao cho tới khi xe giữ nguyên tốc độ trên cả tấm ván. Khi đó thành phần của trọng lượng dọc theo ván cân bằng với ma sát, hợp lực bằng không, và tốc độ không đổi, đúng như @law:newton-first. Đo độ cao $h$ của đầu được kê và chiều dài $L$ của ván. Khi đó $F_f = M_c g h / L$, với $M_c$ là khối lượng của xe cùng vật chở trên nó.

Sau đó kiểm tra định luật 2 (phần B), trên mặt bàn nằm ngang, không dùng ván. Cân xe cùng điện thoại, tất cả các chai và túi, rồi chỉnh bằng băng dính hoặc đồng xu cho đúng $M = \qty{1.200}{kg}$. Làm các bước sau:

1. Mở thí nghiệm "Acceleration with g" của phyphox. Đặt điện thoại nằm phẳng trên xe, với trục $x$ của nó dọc theo sợi dây.
2. Bỏ một chai vào túi và năm chai trên xe. Kéo xe lùi lại cho tới khi túi cao hơn gối \qty{0.70}{m}. Khi đó xe phải cách vật chắn hơn \qty{0.70}{m}. Bắt đầu ghi, chờ \qty{0.5}{s}, rồi thả tay.
3. Dừng ghi sau khi xe chạm vật chắn. Làm ba lần.
4. Chuyển thêm một chai từ xe vào túi và làm lại, cho tới khi trong túi có sáu chai.

@fig:cart-acceleration-record cho thấy một bản ghi mô phỏng. Lấy trung bình của \qty{0.5}{s} đầu làm độ lệch của cảm biến, rồi trừ nó đi. Sau đó lấy trung bình số đọc trong một khoảng bắt đầu \qty{0.2}{s} sau lúc thả và kết thúc \qty{0.1}{s} trước khi túi chạm gối. Lúc bắt đầu chuyển động không êm, và sau khi túi chạm gối thì dây chùng. Lấy trung bình của ba lần làm $a$, và lấy độ phân tán của ba lần làm độ bất định của nó. Số liệu mô phỏng dưới đây dùng \qty{0.03}{m/s^2}.

::: figure fig:cart-acceleration-record {fig=m1-03-cart-acceleration-record width=0.9}
Một bản ghi mô phỏng của gia tốc $a_x$ của xe khi có 3 chai (\qty{150}{g}) trong túi. Khi đứng yên, số đọc gần \qty{0.05}{m/s^2}, là độ lệch của cảm biến. Trong khi túi rơi, nó gần \qty{1.24}{m/s^2}, và sau khi túi chạm gối, nó nhỏ và âm. Khoảng được tô màu cho giá trị trung bình. Chỗ trũng ở \qty{1.9}{s} là lúc xe chạm vật chắn.
:::

@fig:cart-a-vs-force cho thấy sáu kết quả của một bộ số liệu mô phỏng. Khớp một đường thẳng bằng phương pháp bình phương tối thiểu có trọng số cho hệ số góc $\qty{0.828}{kg^-1} \pm \qty{0.015}{kg^-1}$ và tung độ gốc $\qty{-0.075}{m/s^2} \pm \qty{0.028}{m/s^2}$. Vậy tổng khối lượng là $M = \qty{1.207}{kg} \pm \qty{0.021}{kg}$ và lực ma sát là $F_f = \qty{0.09}{N} \pm \qty{0.03}{N}$. Cân cho \qty{1.200}{kg}. Hiệu là \qty{0.007}{kg}, bằng một phần ba độ bất định. Tổng bình phương các phần dư, mỗi phần dư chia cho \qty{0.03}{m/s^2}, là 5,8 với 4 bậc tự do. Các phần dư ở (b) phân tán ở cả hai phía của số không và không có quy luật nào, nên một đường thẳng mô tả được số liệu. Định luật 2 đúng cho xe này trong phạm vi 2 phần trăm.

::: figure fig:cart-a-vs-force {fig=m1-03-cart-a-vs-force width=1}
(a) Gia tốc của xe theo lực kéo $m_h g$ với 1 đến 6 chai trong túi, một bộ số liệu mô phỏng có thanh sai số \qty{0.03}{m/s^2}, và đường thẳng khớp. (b) Các phần dư, tức số liệu trừ đường thẳng.
:::

Mô hình bỏ qua hai hiệu ứng có độ lớn cỡ độ bất định này. Thứ nhất, ma sát ở bánh xe tăng theo tải trên bánh, và tải giảm khi bạn chuyển chai vào túi. Nếu $F_f = \mu_r (M - m_h) g$, thì @eq:lab-cart trở thành $a = (1 + \mu_r)\,m_h g/M - \mu_r g$, và hệ số góc cho $M/(1 + \mu_r)$. Với $\mu_r \approx 0{,}01$, khối lượng khớp được thấp hơn 1 phần trăm. Thứ hai, ống chỉ cũng quay, và khi quay nó có tác dụng như một khối lượng nhỏ thêm vào. Với một ống chỉ vài gam, nó thêm khoảng \qty{5}{g}, tức 0,4 phần trăm của $M$, và khối lượng khớp được cao hơn. Chương 8 xét hiệu ứng này.

Hãy nêu $M$ và $F_f$ cùng độ bất định của chúng, và trả lời các câu hỏi sau. $M$ từ phép khớp và $M$ từ cân có trùng nhau trong phạm vi độ bất định không? $F_f$ từ phép khớp có trùng với $F_f$ từ phần A không? Tung độ gốc của đường thẳng có âm như @eq:lab-cart nói không? Thay đổi nào của cách bố trí làm độ bất định của $M$ nhỏ hơn: làm nhiều lần hơn, cho rơi xa hơn hay dùng chai nặng hơn?
:::

::: lab lab:sprinter-splits (Ba vận động viên trong một cuộc đua) {kind=data data=berlin-2009-100m}
Mục tiêu là khớp mô hình vận động viên chạy nước rút với thời gian từng chặng của ba người chạy trong một cuộc đua, và tìm chỗ mô hình không còn đúng.

Bộ dữ liệu `berlin-2009-100m` cho thời gian tại mỗi mốc \qty{10}{m} của chung kết \qty{100}{m} Giải vô địch thế giới ở Berlin, ngày 16 tháng 8 năm 2009, của ba người giành huy chương, đo bằng laser [@graubner2011]. Nó cũng cho thời gian phản xạ, tốc độ cực đại đo bằng laser, và thời gian từng chặng \qty{20}{m} của cả tám người vào chung kết, đo từ video. Mỗi thời gian có độ bất định \qty{0.02}{s}.

Làm các bước sau:

1. Đọc tệp `splits_10m.csv`, và trừ thời gian phản xạ của mỗi người khỏi mỗi thời gian của người đó.
2. Khớp $x(t)$ của @mod:sprinter với mười điểm của mỗi người bằng phương pháp bình phương tối thiểu, với $v_\text{max}$ và $\tau$ là các tham số. Một bảng tính có bộ giải làm được việc này, và một chương trình ngắn cũng vậy.
3. Vẽ các phần dư cùng thanh sai số, và tính tổng bình phương các phần dư chia cho $(\qty{0.02}{s})^2$.
4. So sánh $v_\text{max}$ của mỗi người với tốc độ cực đại đo bằng laser.

Chúng tôi tìm được các giá trị sau:

| Người chạy | $v_\text{max}$ (m/s) | $\tau$ (s) | $v_\text{max}/\tau$ (m/s²) | Tổng bình phương | Tốc độ cực đại laser (m/s) |
|---|---|---|---|---|---|
| Bolt | $12{,}21 \pm 0{,}05$ | $1{,}24 \pm 0{,}02$ | $9{,}88 \pm 0{,}14$ | 3,4 | 12,34 tại \qty{68}{m} |
| Gay | $12{,}07 \pm 0{,}05$ | $1{,}27 \pm 0{,}02$ | $9{,}54 \pm 0{,}13$ | 3,9 | 12,20 tại \qty{55}{m} |
| Powell | $11{,}77 \pm 0{,}04$ | $1{,}18 \pm 0{,}02$ | $9{,}95 \pm 0{,}14$ | 7,7 | 11,99 tại \qty{54}{m} |

Mỗi phép khớp có 8 bậc tự do, nên mỗi tổng nằm trong khoảng mà sai số của các thời gian cho phép. Độ bất định của $v_\text{max}$ và của $\tau$ không độc lập: với mỗi người, hệ số tương quan của chúng là 0,94. @fig:medallists-fit cho thấy các phần dư. Cả ba người cho cùng một quy luật. Mỗi người tới mốc \qty{10}{m} trước mô hình, tới các mốc từ 30 đến \qty{50}{m} sau mô hình, và lại tới các mốc gần 70 đến \qty{90}{m} trước mô hình. Quy luật này đến từ mô hình, không đến từ người chạy. Một vận động viên thật tăng tốc nhanh hơn mô hình lúc đầu, rồi đạt tốc độ cực đại đột ngột hơn. Với mỗi người, $v_\text{max}$ của mô hình thấp hơn tốc độ cực đại đo bằng laser từ 1 đến 2 phần trăm, vì mô hình không có đỉnh.

::: figure fig:medallists-fit {fig=m1-03-medallists-fit width=1}
Các phần dư của phép khớp mô hình vận động viên chạy nước rút với thời gian từng chặng \qty{10}{m} của Bolt, Gay và Powell, Berlin 2009 [@graubner2011], với thanh sai số \qty{0.02}{s}. Bên phải là $v_\text{max}$ và $\tau$ khớp được của mỗi người.
:::

Powell có tổng lớn nhất, và phần dư cuối của anh là \qty{+0.03}{s}. Anh chạy \qty{10}{m} cuối trong \qty{0.89}{s}, còn Bolt trong \qty{0.84}{s}. Powell chậm lại gần cuối, và mô hình không cho được điều đó, vì trong mô hình không có lực nào tăng lên ở cuối cuộc đua. Gay xuất phát chậm hơn Powell một chút, với $v_\text{max}/\tau$ nhỏ hơn, nhưng anh giữ tốc độ tốt hơn và vượt Powell sau mốc \qty{30}{m}.

Hãy trả lời các câu hỏi sau. Người nào có lực trên mỗi kilôgam lớn nhất lúc xuất phát, và người nào có tốc độ cực đại lớn nhất? Hiệu của $v_\text{max}$ giữa Bolt và Gay có lớn hơn độ bất định của nó không? Chỉ khớp mô hình với \qty{60}{m} đầu của Powell, rồi dự đoán thời gian của anh tại 70, 80, 90 và \qty{100}{m}. Sai số tại \qty{100}{m} lớn bao nhiêu? Để mở rộng, hãy khớp mô hình với thời gian từng chặng \qty{20}{m} từ video của cả tám người trong `splits_20m.csv`. Người có $v_\text{max}/\tau$ lớn nhất có thắng không?
:::
