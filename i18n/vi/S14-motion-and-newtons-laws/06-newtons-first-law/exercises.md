---
title: Bài tập
source: content/S14-motion-and-newtons-laws/06-newtons-first-law/exercises.md
source_hash: "6568d2a0"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị và với số chữ số có nghĩa mà dữ liệu cho phép. Hãy lấy $g = \const{g}$ trừ khi bài cho một giá trị khác, và bỏ qua không khí trừ khi bài nói khác. Hãy làm việc trong hệ quy chiếu gắn với mặt đất, một hệ quy chiếu quán tính tốt, trừ khi bài nêu một hệ quy chiếu khác. Hãy vẽ mỗi lực thành một mũi tên bắt đầu từ vật mà lực tác dụng lên, và gọi tên nó bằng vật tác dụng lực đó.

## Lực và hợp lực

::: exercise exr:inr-which-forces (Những lực nào tác dụng lên xe đẩy siêu thị?) {level=1 kind=context}
Một cô bé đẩy một xe đẩy siêu thị dọc theo một sàn nhà bằng phẳng. Đây là một danh sách các lực. (a) Lực đẩy của hai bàn tay cô bé lên xe đẩy. (b) Lực đẩy của xe đẩy lên hai bàn tay cô bé. (c) Trọng lượng của xe đẩy. (d) Trọng lượng của cô bé. (e) Lực đẩy hướng lên của sàn nhà lên các bánh của xe đẩy. (f) Lực đẩy hướng lên của sàn nhà lên đôi giày của cô bé. (g) Lực kéo của xe đẩy lên Trái Đất. (h) Lực cản lăn của sàn nhà lên các bánh xe. Những lực nào trong số này tác dụng lên xe đẩy? Với mỗi lực mà bạn loại ra, hãy gọi tên vật mà nó tác dụng lên.
:::

::: exercise exr:inr-wardrobe (Chuyển một cái tủ quần áo) {level=1 kind=computation}
Hai người bạn chuyển một cái tủ quần áo dọc theo một sàn nhà bằng phẳng, @fig:inr-exr-wardrobe. Một người kéo một sợi dây đai với \qty{140}{N} về phía trước, và người kia đẩy từ phía sau với \qty{190}{N} về phía trước. Sàn nhà cọ vào cái tủ với một lực ma sát \qty{300}{N} hướng về phía sau (số liệu giả định). Chọn chiều về phía trước là chiều dương. (a) Tìm hợp lực dọc theo sàn nhà bằng @eq:inr-net-line. (b) Người bạn ở phía sau buông tay, trong khi cái tủ vẫn trượt và lực ma sát vẫn như cũ. Bây giờ hãy tìm hợp lực. (c) Lực đẩy nào từ phía sau cho hợp lực bằng không? Khi đó cái tủ làm gì, theo @law:inr-first-law? (d) Hãy gọi tên hai lực tác dụng lên cái tủ theo phương lên và xuống. Vì sao chúng không có mặt trong (a)?
:::

::: figure fig:inr-exr-wardrobe {fig=s14-06-exr-wardrobe width=0.9}
Hai người bạn chuyển một cái tủ quần áo dọc theo một sàn nhà bằng phẳng (tình huống giả định, @exr:inr-wardrobe). (a) Cảnh nhìn từ bên cạnh. (b) Ba lực tác dụng lên cái tủ dọc theo sàn nhà, vẽ theo tỉ lệ từ tâm của nó.
:::

::: exercise exr:inr-barge (Một sà lan trong gió ngang) {level=2 kind=computation}
Một tàu kéo kéo một sà lan dọc theo một con kênh thẳng chạy theo hướng đông, @fig:inr-exr-barge. Dây kéo kéo sà lan với \qty{1200}{N} về phía đông, và gió đẩy nó với \qty{500}{N} về phía bắc (số liệu giả định). Bỏ qua các lực theo phương lên và xuống. (a) Hãy vẽ hai lực nối đầu với đuôi theo tỉ lệ \qty{1}{cm} ứng với \qty{200}{N}. Hãy đo chiều dài của tổng của chúng, và đọc hướng của nó tính từ hướng đông bằng một thước đo góc. (b) Tìm độ lớn của tổng bằng @eq:inr-net-right, và cho hướng của nó bằng tỉ số của các thành phần. (c) Sà lan chuyển động dọc theo con kênh với một vận tốc không đổi. Nước là vật duy nhất khác đẩy lên nó trong mặt phẳng của hình vẽ. Tìm độ lớn và hướng của lực đẩy của nước.
:::

::: figure fig:inr-exr-barge {fig=s14-06-exr-barge width=0.9}
Một sà lan được kéo dọc theo một con kênh, nhìn từ trên xuống, với lực kéo của dây kéo và lực đẩy của gió tác dụng lên nó (tình huống giả định, @exr:inr-barge).
:::

## Quán tính và định luật 1 Newton

::: exercise exr:inr-galileo-slopes (Máng nghiêng thứ hai của Galileo) {level=1 kind=computation}
Ở @fig:inr-galileo-ramps một quả bóng lăn xuống một máng nghiêng rồi lăn lên một máng nghiêng thứ hai, và nó lên tới độ cao mà từ đó nó đã xuất phát. Một quả bóng xuất phát ở độ cao \qty{0.30}{m} so với chân máng. Bỏ qua lực ma sát và không khí. (a) Máng thứ hai lên \qty{1}{cm} ứng với mỗi \qty{4}{cm} dọc theo máng. Quả bóng lăn được bao xa dọc theo máng trước khi dừng lại? (b) Làm lại (a) với các máng lên \qty{1}{cm} ứng với mỗi \qty{20}{cm} và ứng với mỗi \qty{1000}{cm} dọc theo máng. (c) Quả bóng làm gì trên một máng thứ hai hoàn toàn không dốc lên? Điều này dẫn tới định luật nào? (d) Một quả bóng thật trên máng của (a) chỉ lên tới \qty{0.27}{m}. Nó lăn được bao xa dọc theo máng? Vì sao nó không lên tới \qty{0.30}{m}?
:::

::: exercise exr:inr-tablecloth (Trò rút khăn trải bàn) {level=2 kind=computation}
Một cái đĩa ăn đặt trên một tấm khăn trải bàn, cách mép bàn \qty{30}{cm}. Một người bồi bàn giật mạnh và nhanh tấm khăn ra qua mép bàn đó, @fig:inr-exr-tablecloth. Trong khi tấm khăn trượt dưới cái đĩa, trong \qty{0.10}{s}, lực ma sát của tấm khăn làm cái đĩa nhanh thêm \qty{3.0}{m/s} trong mỗi giây về phía mép bàn. Sau khi tấm khăn đã rút ra, lực ma sát của mặt bàn làm cái đĩa chậm đi \qty{4.0}{m/s} trong mỗi giây (số liệu giả định). (a) Tìm tốc độ của cái đĩa khi tấm khăn rời khỏi nó, và quãng đường mà cái đĩa đã đi được. (b) Sau đó cái đĩa trượt trên mặt bàn được bao xa trước khi dừng lại? Tổng cộng nó đi được bao xa? (c) Cái đĩa có rơi khỏi bàn không? (d) Vì sao phải giật nhanh? (e) Một tấm khăn bằng lụa trơn hay bằng len nhám thì tốt hơn? Hãy giải thích bằng các lực tác dụng lên cái đĩa.
:::

::: figure fig:inr-exr-tablecloth {fig=s14-06-exr-tablecloth width=0.9}
Trò rút khăn trải bàn nhìn từ bên cạnh (tình huống giả định, @exr:inr-tablecloth). (a) Trước khi giật. (b) Trong khi tấm khăn trượt ra dưới cái đĩa.
:::

::: exercise exr:inr-coin-toss (Ba hình vẽ của một đồng xu được tung lên) {level=2 kind=context}
Một đồng xu được tung thẳng đứng lên. Ba học sinh vẽ các lực tác dụng lên đồng xu khi nó vẫn đang đi lên, sau khi nó đã rời khỏi tay, @fig:inr-exr-coin-toss. Hình (a) có trọng lượng hướng xuống và một mũi tên dài hơn hướng lên, ghi là "lực tung". Hình (b) có hai mũi tên dài bằng nhau, hướng lên và hướng xuống. Hình (c) chỉ có trọng lượng. Hãy trả lời các câu hỏi sau. (i) Với mũi tên hướng lên của các hình (a) và (b), hãy thử gọi tên vật tác dụng lực đó. (ii) Trong hình (b), hợp lực bằng không. Khi đó @law:inr-first-law nói rằng đồng xu làm gì? Một đồng xu thật có làm như vậy không? (iii) Trong hình (a), hợp lực hướng lên, và trong hình (c), nó hướng xuống. Đồng xu đi lên càng lúc càng chậm. Hình nào đúng? (iv) Hãy vẽ các lực tác dụng lên đồng xu ở điểm cao nhất của đường bay và trên đường rơi xuống. (v) Bây giờ hãy tính cả không khí. Lực cản của không khí lên đồng xu hướng theo chiều nào trên đường đi lên, và trên đường rơi xuống?
:::

::: figure fig:inr-exr-coin-toss {fig=s14-06-exr-coin-toss width=0.9}
Ba hình vẽ các lực tác dụng lên một đồng xu đang đi lên sau một lần tung, như ba học sinh đã vẽ (@exr:inr-coin-toss). Mũi tên rỗng bên cạnh mỗi đồng xu là vận tốc của nó.
:::

## Các hệ quy chiếu

::: exercise exr:inr-train-toy (Một ô tô đồ chơi trong đoàn tàu) {level=2 kind=data}
Một đoàn tàu chuyển động dọc theo một đường ray thẳng và bằng phẳng. Một ô tô đồ chơi có các bánh nhẹ và quay tự do đứng trên sàn của một toa tàu, và một điện thoại gắn chặt vào toa tàu quay video nó, @fig:inr-exr-train-toy. Điện thoại cho vị trí $x'$ của món đồ chơi so với toa tàu, với chiều dương hướng về phía đầu tàu. Tại $t = 0$; 0,5; 1,0; 1,5; 2,0; 2,5 và \qty{3.0}{s}, $x'$ lần lượt là 0; 0; 0; $-0{,}05$; $-0{,}20$; $-0{,}45$ và \qty{-0.80}{m} (số liệu giả định). (a) Cho tới $t = \qty{1.0}{s}$, món đồ chơi đứng yên so với toa tàu. Điều này cho bạn biết gì về toa tàu như một hệ quy chiếu trong khoảng thời gian này? Bạn có thể biết đoàn tàu có chuyển động hay không không? (b) Sau \qty{1.0}{s}, món đồ chơi lăn về phía cuối toa, ngày càng nhanh hơn. Hãy giải thích điều này từ hệ quy chiếu gắn với đường ray. Đoàn tàu tăng tốc hay chậm lại? (c) So với toa tàu, món đồ chơi bắt đầu từ trạng thái đứng yên tại $t = \qty{1.0}{s}$ với một gia tốc không đổi. Hãy dùng số đọc tại \qty{3.0}{s} và @eq:acc-x để tìm gia tốc này, và kiểm tra nó bằng số đọc tại \qty{2.0}{s}. (d) Gia tốc của đoàn tàu so với đường ray là bao nhiêu?
:::

::: figure fig:inr-exr-train-toy {fig=s14-06-exr-train-toy width=0.9}
(a) Một ô tô đồ chơi trên sàn của một toa tàu, nhìn từ bên cạnh, với trục $x'$ gắn với toa tàu. (b) Vị trí $x'$ của món đồ chơi theo thời gian (tình huống giả định, @exr:inr-train-toy).
:::

::: exercise exr:inr-pen-car (Một cây bút rơi trong một ô tô đang phanh) {level=2 kind=estimation}
Một hành khách trong một ô tô cầm một cây bút ở phía trên sàn xe và buông nó ra trong khi ô tô phanh mạnh trên một con đường thẳng và bằng phẳng. (a) Hãy giải thích từ hệ quy chiếu gắn với mặt đường vì sao cây bút không rơi xuống ngay dưới bàn tay. Nó rơi xuống phía trước hay phía sau điểm đó? (b) Hãy ước lượng chỗ cây bút rơi xuống cách điểm nằm dưới bàn tay bao xa. Hãy chọn và nêu rõ độ cao của bàn tay so với sàn xe và độ hãm của ô tô, tính bằng mét trên giây trong mỗi giây. (c) Chứng tỏ rằng khoảng cách của (b) bằng độ cao nhân với độ hãm rồi chia cho $g$, khi ô tô vẫn còn chuyển động lúc cây bút chạm sàn. (d) So sánh với một cây bút được thả trong một ô tô chuyển động với vận tốc không đổi.
:::

::: exercise exr:inr-cabin-test (Một phép thử trong một khoang kín) {level=3 kind=context}
Bạn ở trong một khoang kín của một con tàu lớn, không có cửa sổ. (a) Hãy lập kế hoạch cho một phép thử cho biết khoang tàu có phải là một hệ quy chiếu quán tính hay không. Hãy nói bạn quan sát gì, và kết quả nào cho thấy khoang tàu không phải là hệ quy chiếu quán tính. (b) Con tàu đi với một vận tốc không đổi trên một mặt biển lặng. Một phép thử bên trong khoang có thể phân biệt điều này với một con tàu đứng yên không? Hãy giải thích bằng quy tắc của @sec:inr-frames. (c) Trong phép thử của bạn, một vật có hợp lực tác dụng lên nó bằng không bắt đầu từ trạng thái đứng yên và trôi đi \qty{1}{cm} trong \qty{2.0}{s} (số liệu giả định). Điều này cho thấy khoang tàu có gia tốc bao nhiêu, nếu gia tốc là không đổi? (d) Vì sao một ô tô đồ chơi trên sàn là một vật kém cho phép thử này, khi gia tốc của khoang tàu nhỏ như trong (c)? Hãy dùng các kết quả của @sec:inr-coasting-lab.
:::

## Cân bằng

::: exercise exr:inr-tug-of-war (Một trận kéo co đứng yên) {level=1 kind=computation}
Hai đội kéo một sợi dây, @fig:inr-exr-tug-of-war. Bốn người của đội bên trái kéo với \qty{260}{N}, \qty{310}{N}, \qty{240}{N} và \qty{190}{N}. Hai người của đội bên phải kéo với \qty{350}{N} và \qty{330}{N}, và lực kéo của người thứ ba thì chưa biết (số liệu giả định). Sợi dây đứng yên. Bỏ qua trọng lượng của sợi dây. (a) Tìm lực kéo của người thứ ba của đội bên phải. (b) Người kéo với \qty{190}{N} buông tay. Tìm hợp lực tác dụng lên sợi dây ngay sau đó, trước khi có ai thay đổi lực kéo. Sợi dây bắt đầu chuyển động về phía nào? (c) Một khán giả nói: "Sợi dây đứng yên, nên không có lực nào tác dụng lên nó." Hãy sửa lại câu này.
:::

::: figure fig:inr-exr-tug-of-war {fig=s14-06-exr-tug-of-war width=0.9}
Một trận kéo co nhìn từ trên xuống, với lực kéo của mỗi người lên sợi dây (tình huống giả định, @exr:inr-tug-of-war). Lực kéo của một người của đội bên phải thì chưa biết.
:::

::: exercise exr:inr-lamp (Một ngọn đèn treo trên hai sợi dây) {level=2 kind=computation}
Một ngọn đèn có khối lượng \qty{2.0}{kg} treo đứng yên trên hai sợi dây, @fig:inr-exr-lamp. Hai sợi dây được buộc vào trần nhà và gặp nhau ở ngọn đèn theo một góc vuông. Chúng hợp với phương thẳng đứng các góc bằng nhau, nên các lực kéo của chúng lên ngọn đèn có cùng độ lớn. Bỏ qua khối lượng của các sợi dây. (a) Tìm trọng lượng của ngọn đèn. (b) Các lực kéo của hai sợi dây cộng lại thành một lực. Hãy cho độ lớn và hướng của nó. (c) Dùng @eq:inr-net-right để tìm độ lớn của lực kéo của mỗi sợi dây. (d) Kiểm tra (c) bằng một hình vẽ theo tỉ lệ \qty{1}{cm} ứng với \qty{5}{N}. (e) Cộng độ lớn của hai lực kéo. Vì sao tổng này lớn hơn trọng lượng?
:::

::: figure fig:inr-exr-lamp {fig=s14-06-exr-lamp width=0.9}
Một ngọn đèn treo đứng yên trên hai sợi dây gặp nhau theo một góc vuông (tình huống giả định, @exr:inr-lamp). (a) Ngọn đèn và các sợi dây. (b) Các lực tác dụng lên ngọn đèn, vẽ từ điểm mà các sợi dây gặp nhau.
:::

::: exercise exr:inr-crate (Một thùng hàng trên hai sợi dây) {level=2 kind=computation}
Hai sợi dây kéo một thùng hàng có khối lượng \qty{60}{kg} trên một sàn nhà bằng phẳng, @fig:inr-exr-crate. Nhìn từ trên xuống, một sợi kéo với \qty{150}{N} về phía đông và sợi kia với \qty{80}{N} về phía bắc (số liệu giả định). Thùng hàng chuyển động với một vận tốc không đổi. (a) Tìm độ lớn của tổng hai lực kéo. (b) Sàn nhà cọ vào thùng hàng, và lực ma sát này là lực duy nhất khác tác dụng lên thùng hàng trong mặt phẳng của sàn nhà. Tìm độ lớn của nó, và cho hướng của nó bằng một tỉ số. (c) Lực ma sát của sàn nhà lên một thùng hàng đang trượt hướng ngược với chuyển động của thùng hàng. Thùng hàng chuyển động theo hướng nào? (d) Tìm các lực tác dụng lên thùng hàng theo phương lên và xuống.
:::

::: figure fig:inr-exr-crate {fig=s14-06-exr-crate width=0.9}
Một thùng hàng được hai sợi dây kéo trên một sàn nhà bằng phẳng, nhìn từ trên xuống (tình huống giả định, @exr:inr-crate).
:::

::: exercise exr:inr-three-forces (Ba lực cân bằng) {level=2 kind=derivation}
Ba lực tác dụng lên một vật đứng yên, như lên cái vòng của @fig:inr-ring, và không có lực nào khác tác dụng lên nó trong mặt phẳng của hình vẽ. (a) Chứng tỏ rằng bất kì lực nào trong ba lực cũng cân bằng với tổng của hai lực kia: nó có cùng độ lớn và hướng ngược lại. (b) Khi được vẽ nối đầu với đuôi, ba lực khép kín thành một tam giác. Dùng điều này để chứng tỏ rằng độ lớn của mỗi lực nhiều nhất bằng tổng độ lớn của hai lực kia. (c) Hai lực kế kéo cái vòng với \qty{0.9}{N} về phía đông và \qty{1.2}{N} về phía bắc. Tìm độ lớn của lực kéo của lực kế thứ ba, và cho hướng của nó bằng một tỉ số. (d) Ba lực kéo \qty{1.0}{N}, \qty{2.0}{N} và \qty{4.0}{N} có thể giữ một cái vòng đứng yên không? Hãy giải thích.
:::

## Bài thực hành và số liệu

::: exercise exr:inr-lab-fourth (Một bề mặt thứ tư) {level=1 kind=data}
Một học sinh làm lại bài thực hành của @sec:inr-coasting-lab trên một bề mặt thứ tư, một sàn vinyl. Ba gia tốc của cô là \qty{-0.168}{m/s^2}, \qty{-0.183}{m/s^2} và \qty{-0.161}{m/s^2} (số đọc mô phỏng, như trong mục đó). (a) Tìm giá trị trung bình và một nửa khoảng biến thiên của ba gia tốc của cô. (b) Sàn vinyl nằm ở đâu trong thứ tự của mục đó, từ nhám tới nhẵn? (c) Mục đó lấy nửa khoảng biến thiên lớn nhất của mọi bề mặt làm độ bất định của mỗi giá trị trung bình. Nửa khoảng biến thiên của cô có làm thay đổi độ bất định này không? (d) Các hiệu giữa sàn vinyl và hai bề mặt kề nó trong thứ tự có phải là có thật không? Hãy so sánh chúng với độ bất định.
:::

::: exercise exr:inr-air-track (Một con trượt trên máng đệm khí) {level=2 kind=data}
Một con trượt chuyển động theo quán tính dọc theo một máng đệm khí nằm ngang. Không khí thổi ra từ các lỗ nhỏ trên máng, nên con trượt nổi trên một lớp không khí mỏng. Một cảm biến chuyển động đọc vận tốc của con trượt sau mỗi \qty{0.25}{s}, @fig:inr-exr-air-track. Từ $t = 0$ tới \qty{2.0}{s}, các số đọc là 0,451; 0,446; 0,449; 0,443; 0,440; 0,438; 0,431; 0,429 và \qty{0.429}{m/s} (số đọc mô phỏng). Mỗi số đọc có độ bất định \qty{0.003}{m/s}. (a) Tìm gia tốc từ số đọc đầu tiên và số đọc cuối cùng. (b) Một đường thẳng khớp với cả chín số đọc có độ dốc \qty{-0.0120}{m/s^2}. Hãy đặt một cây thước dọc theo các chấm của đồ thị, và kiểm tra rằng độ dốc này là hợp lí. Vì sao độ dốc của đường khớp tốt hơn (a)? (c) Hãy so sánh nó với gia tốc trung bình của xe đẩy trên mặt bàn nhẵn ở @sec:inr-coasting-lab. Nó nhỏ hơn bao nhiêu lần? (d) Hãy kể tên hai nguyên nhân vẫn có thể làm con trượt chậm lại. Hãy nói bạn sẽ kiểm tra một trong hai nguyên nhân đó như thế nào. (e) Xe đẩy và con trượt cùng nhau ủng hộ @law:inr-first-law như thế nào?
:::

::: figure fig:inr-exr-air-track {fig=s14-06-exr-air-track width=0.9}
Vận tốc của một con trượt trên một máng đệm khí nằm ngang theo thời gian, với các thanh sai số (số đọc mô phỏng, @exr:inr-air-track).
:::

::: exercise exr:inr-voyager-drop (Vì sao độ giảm nhỏ dần) {level=3 kind=data}
Bốn hàng của số liệu Voyager 1 ở @fig:inr-voyager-speed cho khoảng cách $r$ của tàu thăm dò tới Mặt Trời và tốc độ $v$ của nó so với Mặt Trời vào ngày đầu tiên của năm [@horizons2026].

| năm | 1990 | 1995 | 2020 | 2025 |
| --- | --- | --- | --- | --- |
| $r$ (au) | 39,921 | 58,086 | 147,876 | 165,696 |
| $v$ (km/s) | 17,896 | 17,502 | 16,958 | 16,921 |

(a) Tìm độ giảm trung bình của tốc độ trong mỗi năm từ 1990 đến 1995, và từ 2020 đến 2025. Độ giảm thứ hai nhỏ hơn bao nhiêu lần? (b) Lấy giá trị trung bình của khoảng cách đầu tiên và khoảng cách cuối cùng của mỗi giai đoạn. Khoảng cách trung bình thứ hai lớn hơn bao nhiêu lần? (c) Độ giảm của tốc độ trong mỗi năm cho thấy Mặt Trời kéo ngược tàu thăm dò mạnh đến đâu. Quy tắc nào khớp tốt nhất với hai tỉ số của bạn: lực kéo như nhau ở mọi khoảng cách, nó giảm theo $1/r$, hay nó giảm theo $1/r^2$? (d) Từ 1990 đến 2025, tàu thăm dò đi từ \qty{39.921}{au} tới \qty{165.696}{au} tính từ Mặt Trời trong 12 784 ngày, gần như thẳng ra phía ngoài. Tìm tốc độ trung bình của nó theo km/s, với 1 au bằng \const{au}. Kiểm tra rằng nó nằm giữa các tốc độ của bảng.
:::
