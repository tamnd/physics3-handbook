---
title: Bài tập
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/exercises.md
source_hash: "3beae339"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị, với số chữ số có nghĩa mà dữ liệu cho phép. Trên Trái Đất lấy $g = \const{g}$. Coi mỗi dây, dây treo và lò xo là nhẹ, và mỗi ròng rọc là nhẹ và trơn, trừ khi bài nói khác. Chỉ dùng định luật Hooke, @law:spr-hooke, dưới giới hạn tỉ lệ. Vẽ mỗi lực thành mũi tên bắt đầu từ vật chịu lực, và gọi tên lực theo vật tác dụng nó.

## Định luật Hooke

::: exercise exr:spr-scale-design (Làm lực kế) {level=1 kind=computation}
Mai làm lực kế từ một lò xo, một cái ống và một thang đo bằng giấy. Với vật treo \qty{0.100}{kg}, lò xo dài \qty{11.9}{cm}, còn với \qty{0.300}{kg}, nó dài \qty{21.7}{cm} (tình huống giả định). (a) Tìm độ cứng và chiều dài tự nhiên của lò xo. (b) Cô đánh dấu vạch 0 ở chỗ kim chỉ khi không có vật treo. Tìm khoảng cách giữa các vạch chia \qty{1}{N}, khoảng cách giữa các vạch chia \qty{0.1}{N}, và chiều dài của thang đo từ 0 tới \qty{3.0}{N}. (c) Túi táo kéo kim chỉ xuống dưới vạch 0 một đoạn \qty{8.4}{cm}. Tìm lực tác dụng lên móc và khối lượng của táo. (d) Giới hạn tỉ lệ của lò xo là \qty{3.6}{N} (tình huống giả định). Lực kế của cô có cân được túi \qty{0.50}{kg} không? (e) Cô treo lò xo thứ hai cùng loại bên cạnh lò xo thứ nhất, và cả hai lò xo cùng giữ móc. Tìm độ cứng mới, khoảng cách mới giữa các vạch chia \qty{1}{N}, và lực lớn nhất mà cặp lò xo đo được.
:::

::: exercise exr:spr-table (Lò xo bị kéo quá giới hạn) {level=2 kind=data}
Học sinh lần lượt treo từ một tới bảy quả nặng \qty{100}{g} vào lò xo. Sau mỗi lần treo thêm, cô đo chiều dài của lò xo (tình huống giả định).

| số quả nặng \qty{100}{g} | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| lực $F$ (N) | 0 | 0,981 | 1,962 | 2,943 | 3,924 | 4,905 | 5,886 | 6,867 |
| chiều dài (cm) | 15,0 | 18,3 | 21,5 | 24,8 | 28,1 | 31,4 | 35,4 | 41,4 |

Sau khi bỏ cả bảy quả nặng ra, lò xo dài \qty{16.2}{cm}. (a) Tìm độ giãn ứng với mỗi vật treo. @fig:spr-exr-table vẽ lực theo độ giãn. (b) Kẻ đường thẳng tốt nhất qua các điểm đầu, và tìm độ cứng từ độ dốc của nó. (c) Giới hạn tỉ lệ nằm giữa hai vật treo nào? Nêu lí do. (d) Tìm chiều dài của lò xo dưới vật treo \qty{0.250}{kg}. (e) Chiều dài \qty{16.2}{cm} lúc cuối cho bạn biết gì? Giải thích vì sao lò xo không còn dùng làm lực kế được với thang đo đã làm trước phép thử.
:::

::: figure fig:spr-exr-table {fig=s14-12-exr-table width=0.9}
Lực tác dụng lên lò xo theo độ giãn của nó, từ các số đọc trong bảng (tình huống giả định, @exr:spr-table). Hãy tự kẻ đường thẳng tốt nhất qua các điểm đầu. Rồi tìm các chấm rời khỏi đường đó.
:::

## Hai lò xo

::: exercise exr:spr-unequal (Hai lò xo không giống nhau) {level=2 kind=computation}
Lò xo 1 có $k_1 = \qty{50}{N/m}$ và lò xo 2 có $k_2 = \qty{150}{N/m}$, @fig:spr-exr-unequal. Một vật \qty{0.600}{kg} treo đứng yên dưới chúng. (a) Hai lò xo mắc nối tiếp, lò xo 1 ở trên lò xo 2. Tìm lực tác dụng lên mỗi lò xo và độ giãn của mỗi lò xo. Tìm tổng độ giãn và độ cứng của cặp lò xo, rồi kiểm tra bằng @eq:spr-series. (b) Bây giờ hai lò xo mắc song song, cùng treo một thanh nhẹ. Vật treo ở điểm giữ cho thanh nằm ngang, nên hai lò xo có cùng độ giãn. Tìm độ giãn này, lực kéo của mỗi lò xo và độ cứng của cặp lò xo. Kiểm tra bằng @eq:spr-parallel. (c) Ở (b), lò xo nào mang phần lớn hơn của vật treo? Giải thích vì sao cặp mắc nối tiếp mềm hơn lò xo 1, còn cặp mắc song song cứng hơn lò xo 2.
:::

::: figure fig:spr-exr-unequal {fig=s14-12-exr-unequal width=0.9}
Hai lò xo của @exr:spr-unequal cùng vật treo, không theo tỉ lệ. (a) Mắc nối tiếp. (b) Mắc song song, dưới một thanh nằm ngang. Hãy tự vẽ các lực tác dụng lên vật treo và lên thanh.
:::

::: exercise exr:spr-bed (Nệm lò xo) {level=2 kind=context}
Một tấm nệm có 160 lò xo đặt cạnh nhau, mỗi lò xo có $k = \qty{250}{N/m}$ (tình huống giả định). Coi tải được chia đều cho các lò xo nằm dưới nó. (a) Một người đàn ông \qty{80}{kg} nằm thẳng trên nệm, và cả 160 lò xo chia nhau trọng lượng của ông. Tìm độ cứng của cả tấm nệm và độ lún của ông. (b) Một em bé \qty{25}{kg} đứng bằng một chân, và chỉ 10 lò xo mang trọng lượng của em. Chân em lún xuống bao nhiêu? Giải thích vì sao em lún sâu hơn người đàn ông, dù em nhẹ hơn. (c) Một lớp mút mềm nằm trên tấm nệm. Nó hoạt động như một lò xo \qty{20000}{N/m} mắc nối tiếp với các lò xo. Tìm độ cứng của lớp mút và các lò xo cùng nhau, và độ lún mới của người đàn ông ở (a). Lớp mút chiếm bao nhiêu trong độ lún này?
:::

## Dây và lực căng

::: exercise exr:spr-trolley (Kéo xe đẩy) {level=1 kind=computation}
Một công nhân dùng sợi dây nằm ngang kéo chiếc xe đẩy chở hàng \qty{40}{kg} dọc theo sàn nằm ngang. Sàn và các bánh xe cho một lực cản \qty{30}{N} ngược chiều chuyển động. (a) Tìm lực căng của dây khi xe chuyển động với tốc độ không đổi. (b) Cô kéo với \qty{70}{N}. Tìm gia tốc của xe. (c) Tìm lực căng cho gia tốc \qty{0.50}{m/s^2}. (d) Ở (b), một lực kế được nối vào dây gần tay cô, và một lực kế khác gần xe. Mỗi lực kế chỉ bao nhiêu? Hãy chỉ ra khung ở @sec:spr-misconceptions mà điều này giải quyết.
:::

::: exercise exr:spr-roof (Xô vữa) {level=1 kind=computation}
Một người thợ xây kéo xô vữa \qty{12}{kg} lên mái bằng, @fig:spr-exr-roof. Sợi dây chạy từ xô thẳng lên một ròng rọc ở mép mái. Từ ròng rọc, dây chạy nằm ngang tới tay người thợ. (a) Xô treo đứng yên. Tìm lực căng của dây và lực kéo của người thợ lên dây. (b) Tìm hai lực kéo của dây lên ròng rọc. Chúng vuông góc với nhau, nên hãy lấy độ lớn của chúng làm hai cạnh góc vuông của một tam giác vuông. Tìm độ lớn lực của giá đỡ lên ròng rọc. (c) Người thợ kéo xô lên với tốc độ không đổi. Tìm lực căng của dây. (d) Cô kéo với \qty{130}{N}. Tìm gia tốc của xô. (e) Ở (a), người thợ đứng yên trên mái. Tìm độ lớn và hướng của lực ma sát của mái lên chân cô.
:::

::: figure fig:spr-exr-roof {fig=s14-12-exr-roof width=0.9}
Người thợ xây trên mái bằng giữ xô vữa bằng sợi dây vắt qua ròng rọc ở mép mái (@exr:spr-roof). Hãy nhìn hai nhánh dây ở ròng rọc. Rồi tự vẽ các lực tác dụng lên ròng rọc.
:::

::: exercise exr:spr-teams (Kéo co khi đứng yên) {level=2 kind=context}
Hai đội kéo một sợi dây, và không có gì chuyển động, @fig:spr-exr-teams. Ở đội bên trái, Anh nắm dây ở đầu, Bình đứng sau cô và Chi ở cuối. Anh kéo dây với \qty{200}{N}, Bình với \qty{250}{N} và Chi với \qty{150}{N}. Đội bên phải có hai người, và người đứng đầu kéo với \qty{350}{N}. (a) Tìm lực kéo của người thứ hai ở đội bên phải. (b) Tìm lực căng của dây giữa hai đội, giữa Anh và Bình, và giữa Bình và Chi. (c) Tìm lực của mặt đất lên đội bên trái. (d) Đội bên phải buộc đầu dây của mình vào một cái cây rồi buông tay. Không có gì chuyển động. Tìm lực căng giữa đội bên trái và cái cây. (e) Một người bạn nói rằng sợi dây này phá vỡ quy tắc một lực căng dọc theo cả sợi dây nhẹ. Giải thích quy tắc đúng ở đâu.
:::

::: figure fig:spr-exr-teams {fig=s14-12-exr-teams width=1}
Trò kéo co khi đứng yên (@exr:spr-teams). Mỗi mũi tên trên dây là lực kéo của một bàn tay lên dây. Hãy nhìn các đoạn dây giữa các bàn tay.
:::

::: exercise exr:spr-slackline (Dây slackline) {level=2 kind=computation}
Dây slackline là một dải dẹt được buộc căng giữa hai cái cây. Một người đi dây \qty{60}{kg} đứng yên ở giữa dây, @fig:spr-exr-slackline. Mỗi nửa dây dài $L = \qty{5.00}{m}$, và điểm giữa võng xuống $h = \qty{0.50}{m}$ dưới hai đầu. (a) Vẽ giản đồ lực của người đi dây. Tìm lực căng của dây bằng @eq:spr-two-ropes. (b) Tìm khoảng ngang của mỗi nửa dây, và thành phần nằm ngang của lực kéo của dây lên mỗi cây. Dùng tam giác của dây, như ở @ex:spr-lamp. (c) Một người mới tập muốn lực căng chỉ bằng một nửa. Coi mỗi nửa dây vẫn dài \qty{5.00}{m}, rồi tìm độ võng mà anh cần. (d) Một người đi dây \qty{90}{kg} đứng ở giữa, và dây được kéo căng hơn để độ võng lại bằng \qty{0.50}{m}. Tìm lực căng. (e) Giải thích vì sao không lực kéo nào ở hai đầu làm được dây thẳng khi có người đứng trên đó.
:::

::: figure fig:spr-exr-slackline {fig=s14-12-exr-slackline width=1}
Người đi dây đứng ở giữa dây slackline buộc giữa hai cái cây (@exr:spr-slackline). Độ võng được vẽ lớn hơn thực tế. Hãy nhìn tam giác của mỗi nửa dây, với chiều dài, độ võng và khoảng ngang của nó.
:::

## Ứng suất và biến dạng tỉ đối

::: exercise exr:spr-two-wires (Hai dây thép, dây này dưới dây kia) {level=2 kind=derivation}
Dây A dài \qty{1.0}{m} và có đường kính \qty{0.50}{mm}. Dây B dài \qty{2.0}{m} và có đường kính \qty{1.00}{mm}. Cả hai đều bằng thép, với $E = \qty{200}{GPa}$. Dây A treo vào một cái móc, B treo ở đầu dưới của A, và một tải \qty{30}{N} treo dưới B. (a) Dùng @eq:spr-stretch để chứng tỏ rằng dây hoạt động như một lò xo có $k = EA/L$. Chứng tỏ rằng chiều dài gấp đôi làm độ cứng giảm một nửa, còn đường kính gấp đôi làm độ cứng tăng gấp bốn. Dây nào cứng hơn, và cứng hơn bao nhiêu lần? (b) Tìm ứng suất và biến dạng tỉ đối trong mỗi dây. (c) Tìm độ giãn của mỗi dây, tổng độ giãn và độ cứng của cặp dây. (d) Hai dây làm bằng loại thép bền nhất, với ứng suất làm đứt ở @sec:spr-materials. Tải tăng dần. Tìm xem dây nào đứt trước, và ở tải bao nhiêu.
:::

::: exercise exr:spr-lift-cable (Cáp thang máy an toàn tới đâu?) {level=3 kind=estimation}
Buồng thang máy \qty{900}{kg} chở tám người, mỗi người \qty{75}{kg}. Buồng treo trên bốn sợi cáp thép, mỗi sợi dài \qty{40}{m}. Coi mỗi sợi cáp là thép đặc có đường kính \qty{10}{mm}, với $E = \qty{200}{GPa}$. (a) Buồng thang đứng yên. Tìm ứng suất trong mỗi sợi cáp. Nó nhỏ hơn ứng suất làm đứt của các loại thép bền nhất ở @sec:spr-materials bao nhiêu lần? (b) Tìm biến dạng tỉ đối và độ giãn của mỗi sợi cáp. (c) Buồng thang dừng ở một tầng trong khi tám người bước vào. Tìm xem sàn buồng thang lún xuống dưới sàn tòa nhà bao nhiêu. (d) Buồng thang nhanh dần đi lên với gia tốc \qty{1.2}{m/s^2}. Tìm lực căng và ứng suất trong mỗi sợi cáp, và ứng suất tăng bao nhiêu phần trăm. (e) Cáp thật là sợi dây bện từ nhiều dây kim loại mảnh, có khe hở giữa chúng. Giải thích xem điều này làm đáp số của bạn ở (a) và (b) quá lớn hay quá nhỏ.
:::

## Bài thực hành

::: exercise exr:spr-lab-zero (Số đọc 0 lấy quá sớm) {level=2 kind=data}
Học sinh làm bài thực hành ở @sec:spr-wire-lab với một sợi dây ni lông khác (tình huống giả định). Dây dài $L = \qty{1.80}{m} \pm \qty{0.01}{m}$ và có đường kính $d = \qty{0.50}{mm} \pm \qty{0.01}{mm}$. Cậu đọc vị trí chấm trên thước lần đầu khi chưa treo xô vào dây. Sau đó cậu treo xô rỗng và lần lượt cho từng túi \qty{0.500}{kg} vào xô. Bảng cho mỗi số đọc trừ đi số đọc đầu tiên, và mỗi giá trị chắc chắn tới \qty{1}{mm}.

| số túi trong xô | 0 | 1 | 2 | 3 | 4 | 5 |
| --- | --- | --- | --- | --- | --- | --- |
| tải của các túi $F$ (N) | 0 | 4,905 | 9,810 | 14,715 | 19,620 | 24,525 |
| độ giãn (mm) | 5 | 17 | 30 | 43 | 55 | 67 |

(a) @fig:spr-exr-zero vẽ độ giãn theo tải của các túi. Kẻ đường thẳng tốt nhất bằng mắt. Nó cắt trục độ giãn ở đâu, và vì sao? (b) Tìm độ dốc của đường thẳng, rồi từ độ dốc và điểm ở (a), tìm khối lượng của xô. (c) Tìm suất Young của dây từ độ dốc. (d) Một người bạn kẻ đường thẳng từ gốc tọa độ qua điểm cuối. Tìm $E$ mà đường này cho, và nói xem nó quá lớn hay quá nhỏ. (e) Coi độ dốc chắc chắn tới 2 phần trăm. Tìm độ bất định phần trăm của $E$, và chỉ ra phép đo góp nhiều nhất vào độ bất định này.
:::

::: figure fig:spr-exr-zero {fig=s14-12-exr-zero width=0.9}
Độ giãn của dây ni lông theo tải của các túi, với thanh sai số \qty{1}{mm} (tình huống giả định, @exr:spr-lab-zero). Hãy tự kẻ đường thẳng tốt nhất. Hãy nhìn chỗ nó cắt trục độ giãn.
:::

::: exercise exr:spr-copper-lab (Bài thực hành với dây đồng) {level=3 kind=estimation}
Học sinh định làm bài thực hành ở @sec:spr-wire-lab với dây đồng thay cho dây ni lông. Dây dài \qty{2.00}{m} và có đường kính \qty{0.60}{mm}. Cô dùng cùng năm túi \qty{0.500}{kg}, và đồng có $E = \qty{110}{GPa}$. (a) Ước lượng độ giãn dưới năm túi. So sánh nó với độ giãn của dây ni lông cùng kích thước, với $E = \qty{5}{GPa}$ lấy từ bảng ở @sec:spr-materials. (b) Cô đọc vị trí chấm tới nửa milimét, như trong bài thực hành. Ước lượng độ bất định phần trăm của độ giãn lớn nhất. (c) Một người bạn nói: "Hãy lấy dây đồng đường kính \qty{0.30}{mm}." Tìm độ giãn và biến dạng tỉ đối dưới năm túi, và giải thích vì sao kế hoạch này thất bại. (d) Với hầu hết vật liệu, phần thẳng của đồ thị kéo dài tới biến dạng tỉ đối khoảng 0,001. Ước lượng dây đồng phải dài bao nhiêu để giãn \qty{20}{mm} trên phần thẳng. Đề xuất một cách khác để phòng thí nghiệm ở trường đo được độ giãn nhỏ.
:::

## Các quan niệm sai

::: exercise exr:spr-claims (Bốn lời khẳng định sai) {level=1 kind=context}
Mỗi lời khẳng định dưới đây đều sai. Với mỗi lời khẳng định, hãy nói chỗ sai và nêu ý đúng. Hãy chỉ ra khung ở @sec:spr-misconceptions hay mục giải quyết nó. (a) "Dây leo núi giãn hết cỡ ngay khi một người leo treo lên nó. Người leo thứ hai trên cùng sợi dây không làm nó giãn thêm." (b) "Tôi dùng sợi dây kéo xe trượt tuyết và làm nó nhanh dần. Vậy dây kéo tay tôi mạnh hơn kéo xe trượt." (c) "Thanh thép dày giãn ít hơn dây thép mảnh cùng chiều dài. Vậy thanh phải làm bằng loại thép cứng hơn." (d) "Dây của cột cờ vắt qua ròng rọc ở đỉnh cột. Vậy dây kéo lá cờ lên với lực gấp đôi lực kéo của tôi."
:::
