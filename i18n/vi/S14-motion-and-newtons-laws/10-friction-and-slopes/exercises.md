---
title: Bài tập
source: content/S14-motion-and-newtons-laws/10-friction-and-slopes/exercises.md
source_hash: "efa01a4d"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Bỏ qua không khí trừ khi bài nói khác. Khi bài nêu tên hai bề mặt mà không cho hệ số ma sát, hãy lấy nó từ bảng ở @sec:frc-friction. Mỗi mặt dốc được cho bởi chiều dài $L$, chiều cao $h$ và cạnh đáy $d$, như ở @sec:frc-slope-parts. Vẽ mỗi lực thành mũi tên bắt đầu từ vật chịu lực, và gọi tên lực theo vật tác dụng nó.

## Lực ma sát trên sàn nằm ngang

::: exercise exr:frc-ice (Giày trên gỗ và trên băng) {level=1 kind=computation}
Cậu bé khối lượng \qty{50}{kg} đi giày thường, đứng yên. Một người bạn đẩy vào lưng cậu bằng lực đẩy nằm ngang. Cậu giữ người cứng và không bước chân. Bỏ qua khả năng cậu bị ngã. (a) Tìm lực đẩy lớn nhất mà cậu chịu được mà không bị trượt, trên sàn gỗ và trên mặt băng. (b) Trên mặt băng, người bạn đẩy với \qty{30}{N}. Tìm độ lớn và hướng của lực ma sát lên giày. (c) Người bạn đẩy với \qty{60}{N} trên mặt băng và giữ nguyên lực đẩy này. Tìm gia tốc của cậu bé. (d) Người đi bộ dùng giày đẩy mặt đất về phía sau, và lực ma sát của mặt đất đẩy người đó tới trước (@sec:trd-walking). Tìm gia tốc tới trước lớn nhất mà lực ma sát có thể cho người đi bộ, trên gỗ và trên băng. Giải thích vì sao những bước đầu tiên trên băng rất khó.
:::

::: exercise exr:frc-probe (Lực ma sát và vật nặng) {level=2 kind=data}
Học sinh dùng cảm biến lực đẩy khối gỗ dọc theo mặt bàn gỗ nằm ngang, @fig:frc-exr-probe. Cảm biến có đầu phẳng và đo lực đẩy của nó lên khối gỗ. Cô đọc lực đẩy lớn nhất mà khối gỗ vẫn đứng yên. Rồi cô đọc lực đẩy giữ cho khối gỗ chuyển động với tốc độ đều. Cô đặt thêm vật nặng lên khối gỗ và làm lại. Bảng cho các số đọc của cô (số liệu giả định), với $m$ là khối lượng của khối gỗ cùng vật nặng.

| $m$ (kg) | 0,50 | 1,00 | 1,50 | 2,00 |
| --- | --- | --- | --- | --- |
| lực đẩy lớn nhất khi đứng yên (N) | 2,6 | 4,8 | 7,5 | 9,9 |
| lực đẩy khi trượt đều (N) | 1,4 | 3,0 | 4,4 | 5,8 |

(a) Tìm phản lực pháp tuyến lên khối gỗ với mỗi giá trị của $m$. (b) Tìm $\mu_s$ và $\mu_k$ với mỗi giá trị của $m$. (c) Viết $\mu_s$ và $\mu_k$, mỗi hệ số kèm độ bất định, như ở @sec:msr-how-sure. (d) Các số đọc có khớp với mô hình của @eq:frc-static và @eq:frc-kinetic không? So sánh kết quả của bạn với bảng ở @sec:frc-friction. (e) Cô dựng khối gỗ trên mặt hẹp, với tổng khối lượng \qty{1.00}{kg}. Các lực đẩy là \qty{4.9}{N} khi đứng yên và \qty{2.9}{N} khi trượt đều. Diện tích tiếp xúc có làm lực ma sát thay đổi không?
:::

::: figure fig:frc-exr-probe {fig=s14-10-exr-probe width=0.9}
Cảm biến lực đẩy khối gỗ dọc theo mặt bàn nằm ngang (tình huống giả định, @exr:frc-probe). (a) Khối gỗ đặt trên mặt lớn, có vật nặng ở trên. (b) Khối gỗ đặt trên mặt hẹp. Hãy so sánh hai diện tích tiếp xúc.
:::

::: exercise exr:frc-broom (Đẩy xuống hay kéo lên?) {level=2 kind=computation}
Cái thùng \qty{15}{kg} đặt trên sàn nằm ngang, với $\mu_s = 0{,}40$ và $\mu_k = 0{,}30$. (a) Người lao công dùng cây chổi đẩy thùng, @fig:frc-exr-broom (a). Cây chổi đẩy \qty{50}{N} dọc theo sàn và \qty{30}{N} hướng xuống. Tìm phản lực pháp tuyến và lực ma sát nghỉ cực đại. Thùng có chuyển động không? Tìm lực ma sát lên thùng. (b) Sau đó người lao công kéo tay nắm cứng ở mặt trước của thùng, @fig:frc-exr-broom (b). Tay nắm kéo \qty{50}{N} dọc theo sàn và \qty{30}{N} hướng lên. Tìm phản lực pháp tuyến, và chứng tỏ rằng thùng trượt. Tìm gia tốc của thùng. (c) Giải thích vì sao lực kéo hơi chếch lên làm thùng nặng chuyển động dễ hơn lực đẩy hơi chếch xuống.
:::

::: figure fig:frc-exr-broom {fig=s14-10-exr-broom width=1}
Cái thùng trên sàn nằm ngang (tình huống giả định, @exr:frc-broom). (a) Cây chổi đẩy thùng. (b) Người lao công kéo tay nắm cứng của thùng. Mỗi mũi tên vẽ một thành phần của lực đẩy hay lực kéo. Hãy tự vẽ trọng lượng, phản lực pháp tuyến và lực ma sát.
:::

## Trọng lượng trên mặt dốc

::: exercise exr:frc-wheelchair (Đường dốc cho xe lăn) {level=1 kind=computation}
Một đường dốc mới dẫn tới cửa thư viện. Nó lên cao \qty{0.50}{m} trên cạnh đáy \qty{6.0}{m}, @fig:frc-exr-ramp. Xe lăn và người ngồi trên xe có tổng khối lượng \qty{100}{kg}. (a) Tìm chiều dài $L$ của đường dốc. (b) Tìm thành phần của trọng lượng dọc theo đường dốc và thành phần vuông góc với đường dốc. (c) Kiểm tra hai thành phần ở (b) bằng định lí Pythagoras. (d) Một người giúp đẩy xe lăn lên dốc với tốc độ đều, dọc theo đường dốc. Bánh xe lăn tự do, nên bỏ qua mọi lực ma sát. Tìm lực đẩy. (e) Một đường dốc cũ ở cùng cửa đó lên cao \qty{0.50}{m} trên cạnh đáy chỉ \qty{3.0}{m}. Tìm lực đẩy trên đường dốc đó, và so sánh với (d).
:::

::: figure fig:frc-exr-ramp {fig=s14-10-exr-ramp width=1}
Đường dốc tới cửa thư viện (tình huống giả định, @exr:frc-wheelchair). Chiều cao và cạnh đáy đã được cho. Hãy tự tìm chiều dài dọc theo đường dốc.
:::

## Vật trên mặt dốc

::: exercise exr:frc-parked-car (Ô tô đỗ trên dốc) {level=2 kind=context}
Ô tô \qty{1200}{kg} đỗ trên một con phố thẳng, @fig:frc-exr-parked-car. Cứ đi ngang \qty{5.0}{m} thì con phố lên cao \qty{1.0}{m}. Phanh tay khóa các bánh xe. (a) Lấy $h = \qty{1.0}{m}$ và $d = \qty{5.0}{m}$, rồi tìm $L$. Sau đó tìm thành phần của trọng lượng ô tô dọc theo con phố và thành phần vuông góc với con phố. (b) Gọi tên loại lực ma sát của mặt phố lên lốp xe. Tìm độ lớn và hướng của nó. (c) Tìm $\mu_s$ nhỏ nhất giữa lốp xe và mặt phố để giữ ô tô đứng yên. (d) Một xe tải nhỏ nặng hơn đỗ trên cùng con phố. Nó có cần $\mu_s$ lớn hơn không? (e) Vào mùa đông, băng phủ con phố, và $\mu_s = 0{,}15$ (tình huống giả định). Ô tô có đứng yên không?
:::

::: figure fig:frc-exr-parked-car {fig=s14-10-exr-parked-car width=1}
Ô tô đỗ trên con phố thẳng (tình huống giả định, @exr:frc-parked-car). Tam giác cho thấy con phố lên cao bao nhiêu khi đi ngang \qty{5.0}{m}. Hãy tự vẽ các lực tác dụng lên ô tô.
:::

::: exercise exr:frc-slide (Bấm giờ cầu trượt ở sân chơi) {level=2 kind=context}
Một cầu trượt thẳng ở sân chơi dài \qty{3.4}{m}. Đỉnh của nó cao hơn chân \qty{1.6}{m}, và cạnh đáy là \qty{3.0}{m}, @fig:frc-exr-slide. Một phụ huynh quay video em bé bắt đầu trượt từ trạng thái đứng yên ở đỉnh. Em bé tới chân cầu trượt sau \qty{1.70}{s} (tình huống giả định). Coi gia tốc không đổi. (a) Dùng @eq:acc-x để tìm gia tốc của em bé dọc theo cầu trượt. (b) Tìm tốc độ của em bé ở chân cầu trượt. (c) Tìm $\mu_k$ giữa quần áo và cầu trượt. (d) Tìm gia tốc khi hoàn toàn không có ma sát, và so sánh với (a). (e) Sau đó em bé ngồi trên bao tải đã đánh sáp, với $\mu_k = 0{,}10$ (tình huống giả định). Tìm thời gian trượt tới chân cầu trượt và tốc độ ở đó.
:::

::: figure fig:frc-exr-slide {fig=s14-10-exr-slide width=1}
Cầu trượt thẳng ở sân chơi (tình huống giả định, @exr:frc-slide). Em bé bắt đầu trượt từ trạng thái đứng yên ở đỉnh. Hãy nhìn ba cạnh của tam giác: cầu trượt, chiều cao và cạnh đáy của nó.
:::

::: exercise exr:frc-van (Đẩy thùng theo tấm ván lên xe tải) {level=2 kind=context}
Người công nhân chuyển thùng gỗ \qty{50}{kg} lên xe tải nhỏ. Tấm ván gỗ dài \qty{2.0}{m} dẫn từ mặt đường lên sàn xe, cao hơn \qty{0.80}{m}, @fig:frc-exr-van. Lấy các hệ số ma sát của gỗ trên gỗ. (a) Tìm lực đẩy dọc theo tấm ván làm thùng đi lên với tốc độ đều. (b) Thùng đang đi lên với \qty{0.50}{m/s} thì người công nhân buông tay. Tìm gia tốc hãm của thùng và quãng đường nó đi được trước khi dừng. Sau đó thùng có đứng yên không? (c) Lát sau, người công nhân đưa thùng xuống theo tấm ván với tốc độ đều. Tìm độ lớn và hướng của lực đẩy của người công nhân lên thùng.
:::

::: figure fig:frc-exr-van {fig=s14-10-exr-van width=1}
Tấm ván từ mặt đường lên sàn xe tải nhỏ (tình huống giả định, @exr:frc-van). Bàn tay đẩy thùng đi lên dọc theo tấm ván. Hãy tự vẽ trọng lượng, phản lực pháp tuyến và lực ma sát tác dụng lên thùng.
:::

## Lực ma sát trên mặt đường

::: exercise exr:frc-bike (Xe đạp phanh) {level=1 kind=computation}
Người đi xe đạp chạy với \qty{9.0}{m/s} trên đường khô nằm ngang. Cô phanh bằng cả hai phanh, và các bánh xe vẫn lăn. Cô dừng lại sau \qty{7.5}{m}. Coi gia tốc hãm không đổi. (a) Tìm gia tốc hãm của cô. (b) Tìm hệ số ma sát nghỉ nhỏ nhất giữa lốp xe và mặt đường cho phép cô dừng như vậy. (c) Trên đường ướt, hệ số ma sát là 0,30 (tình huống giả định). Tìm quãng đường phanh ngắn nhất từ cùng tốc độ. (d) Tìm thời gian dừng xe ở (a) và ở (c).
:::

::: exercise exr:frc-skid (Vết trượt) {level=2 kind=context}
Sau một vụ tai nạn trên đường bê tông khô nằm ngang, cảnh sát đo vết trượt của một ô tô. Các bánh bị bó cứng để lại vết dài \qty{32}{m} (tình huống giả định), và ô tô dừng ở cuối vết, @fig:frc-exr-skid. Tốc độ tối đa cho phép trên con đường là \qty{50}{km/h}. Lấy các hệ số ma sát của cao su trên bê tông khô. (a) Tìm gia tốc hãm của ô tô khi nó trượt. (b) Tìm tốc độ của nó ở đầu vết trượt, tính bằng m/s và bằng km/h. Ô tô có chạy quá tốc độ cho phép không? (c) Bảng chỉ cho mỗi hệ số ma sát tới một chữ số. Làm lại (b) với $\mu_k = 0{,}6$ và với $\mu_k = 0{,}8$. Câu trả lời của bạn cho câu hỏi ở (b) có thay đổi không? (d) Cảnh sát không biết khối lượng của ô tô. Giải thích vì sao họ không cần nó. (e) Giả sử ô tô có ABS hoạt động tốt, nên các bánh xe lăn ở giới hạn của ma sát nghỉ. Tìm quãng đường phanh của nó từ cùng tốc độ.
:::

::: figure fig:frc-exr-skid {fig=s14-10-exr-skid width=1}
Vết trượt trên đường nằm ngang (tình huống giả định, @exr:frc-skid). Ô tô dừng ở cuối vết trượt. Các bánh xe bị bó cứng ở chỗ vết trượt bắt đầu.
:::

::: exercise exr:frc-downhill (Phanh khi xuống dốc) {level=3 kind=derivation}
Ô tô phanh gấp khi đang đi xuống một con dốc thẳng, @fig:frc-exr-downhill. Các bánh xe lăn ở giới hạn của ma sát nghỉ, như khi có ABS. (a) Vẽ giản đồ lực của ô tô. Chứng tỏ rằng gia tốc hãm của nó là $a = g(\mu_s d - h)/L$. (b) Cứ đi ngang \qty{10}{m} thì con dốc xuống thấp \qty{1.0}{m}, và $\mu_s = 0{,}70$ (tình huống giả định). Tìm quãng đường phanh từ \qty{20}{m/s}. So sánh với quãng đường phanh trên đường nằm ngang với cùng loại lốp. (c) Chứng tỏ rằng ô tô hoàn toàn không thể chậm lại khi $h/d \ge \mu_s$. (d) Băng phủ cùng con dốc đó, với $\mu_s = 0{,}10$. Điều gì xảy ra khi người lái phanh?
:::

::: figure fig:frc-exr-downhill {fig=s14-10-exr-downhill width=1}
Ô tô phanh khi đi xuống một con dốc thẳng (tình huống giả định, @exr:frc-downhill). Tam giác cho thấy con dốc xuống thấp bao nhiêu khi đi ngang \qty{10}{m}. Hãy tự vẽ các lực tác dụng lên ô tô.
:::

::: exercise exr:frc-drive (Dẫn động hai bánh và bốn bánh) {level=3 kind=estimation}
Động cơ của ô tô \qty{1500}{kg} chỉ dẫn động các bánh sau. Khi ô tô tăng tốc, các bánh sau mang 55 % trọng lượng của nó (tình huống giả định). Các bánh trước lăn tự do. Động cơ đủ mạnh để đưa lực ma sát lên lốp của các bánh chủ động tới giới hạn của ma sát nghỉ. Lấy $\mu_s = 1{,}0$ với cao su trên bê tông khô, và coi mỗi gia tốc là không đổi. (a) Dọc theo mặt đường, mặt đường đẩy các lốp sau theo hướng nào? Lực ma sát lên các lốp trước lớn khoảng bao nhiêu? (b) Ước lượng lực lớn nhất hướng tới trước tác dụng lên ô tô, gia tốc của nó và thời gian ngắn nhất từ lúc đứng yên tới \qty{100}{km/h}. (c) Một ô tô cùng khối lượng dẫn động cả bốn bánh. Ước lượng thời gian ngắn nhất của nó. (d) Làm lại (b) và (c) với đường ướt có $\mu_s = 0{,}5$. (e) Giải thích vì sao không ô tô nào dùng lốp thường đi đường có thể đạt \qty{100}{km/h} nhanh hơn nhiều so với ở (c).
:::

## Bài thực hành

::: exercise exr:frc-lab-phone (Điện thoại trên tấm kệ) {level=2 kind=data}
Học sinh làm bài thực hành ở @sec:frc-tilt-lab với điện thoại có ốp cao su trên tấm kệ gỗ, @fig:frc-exr-lab-phone. Tấm kệ có $L = \qty{0.800}{m}$. Ở mỗi lần trượt, cô chỉ đọc độ cao $h$, rồi tìm $d$ từ $L^2 = h^2 + d^2$. Năm số đọc $h$ của cô là 0,374, 0,381, 0,366, 0,386 và \qty{0.377}{m} (số liệu giả định). (a) Tìm $d$ và $h/d$ ở mỗi lần trượt. (b) Viết $\mu_s$ kèm độ bất định, như ở @ex:frc-lab-mu. (c) Giáo viên thấy cô đã đọc độ cao của mặt trên tấm kệ, không phải của mặt dưới. Ở các độ nghiêng này, điều đó cộng thêm \qty{16}{mm} vào mỗi số đọc $h$. Hãy sửa năm số đọc, và tìm lại $\mu_s$. (d) Sai số ở (c) là ngẫu nhiên hay hệ thống? Làm thêm mười lần trượt có cho thấy nó không? (e) Quyển sách của bài thực hành có $\mu_s = 0{,}35 \pm 0{,}02$ trên gỗ. Quyển sách và điện thoại nằm cạnh nhau trên một tấm ván cùng loại gỗ với tấm kệ. Tấm ván được nghiêng tới $h/d = 0{,}40$. Vật nào trượt?
:::

::: figure fig:frc-exr-lab-phone {fig=s14-10-exr-lab-phone width=0.9}
Đầu trên của tấm kệ lúc điện thoại trượt (tình huống giả định, @exr:frc-lab-phone). Thước dựng đứng trên mặt bàn. Hãy so sánh độ cao của mặt trên với độ cao của mặt dưới.
:::

## Các quan niệm sai

::: exercise exr:frc-claims (Bốn lời khẳng định sai) {level=1 kind=context}
Mỗi lời khẳng định dưới đây đều sai. Với mỗi lời khẳng định, hãy nói chỗ sai và nêu ý đúng. Hãy chỉ ra khung ở @sec:frc-misconceptions hay mục giải quyết nó. (a) "Vận động viên chạy nước rút tăng tốc lúc xuất phát cảm thấy lực ma sát của đường chạy hướng ra sau, ngược hướng chuyển động của cô." (b) "Ô tô \qty{1200}{kg} đỗ trên phố nằm ngang, phanh tay đã kéo. Với $\mu_s = 1{,}0$, mặt đường giữ nó bằng lực ma sát $\mu_s m g = \qty{11.8}{kN}$." (c) "Chất đầy sách vào va li, và nó trượt xuống tấm ván dốc ở độ nghiêng nhỏ hơn so với khi va li rỗng." (d) "Ô tô dừng trong quãng đường ngắn nhất khi người lái làm bánh xe bó cứng, vì khi đó lốp bám đường chặt nhất."
:::
