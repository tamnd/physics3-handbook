---
title: "Thực hành: đo tiêu cự bằng đèn pin điện thoại"
source: content/E3-optics/03-lenses-mirrors/07-lns-torch-lab.md
source_hash: "6d85952d"
translator: agent
reviewed_by: ""
---

Bài thực hành này kiểm tra công thức thấu kính mỏng bằng hai thấu kính, đèn pin điện thoại và bìa trắng. Bạn đặt một hình sáng ở tám khoảng cách trước thấu kính yếu hơn, và mỗi lần tìm ảnh rõ nét trên bìa. Đường thẳng qua nghịch đảo của các khoảng cách cho tiêu cự. Sau đó bạn kiểm tra lại bằng một vật ở xa, và đo tiêu cự của hai thấu kính ghép sát. @fig:lns-lab-setup vẽ cách bố trí. Các bảng và đồ thị của mục này là số đọc mô phỏng, không phải phép đo.

::: figure fig:lns-lab-setup {fig=e3-03-lab-setup width=1}
Cách bố trí nhìn từ bên cạnh. Điện thoại dựng đứng trên chồng sách, đèn pin hướng về thấu kính. Một miếng giấy bạc có khoét hình mũi tên che đèn pin và làm vật. Thấu kính đứng thẳng trong một cái kẹp, và tấm bìa trắng trên giá thứ hai hứng ảnh. Thước đặt dọc mặt bàn cho khoảng cách vật $s_\mathrm{o}$, từ mũi tên tới giữa thấu kính. Thước cũng cho khoảng cách ảnh $s_\mathrm{i}$, từ giữa thấu kính tới tấm bìa. Hình vẽ không theo tỉ lệ.
:::

## Đường thẳng từ công thức thấu kính mỏng

Viết @eq:lns-thin-lens thành
$$ \frac{1}{s_\mathrm{i}} = \frac{1}{f} - \frac{1}{s_\mathrm{o}} . $$ {#eq:lns-lab-line}
Đồ thị $1/s_\mathrm{i}$ theo $1/s_\mathrm{o}$ là đường thẳng có hệ số góc $-1$. Nó cắt cả hai trục tại $1/f$. Đồ thị $s_\mathrm{i}$ theo $s_\mathrm{o}$ sẽ là một hyperbol, khó kiểm tra hình dạng bằng mắt. Đường thẳng còn kiểm tra công thức: nếu hệ số góc khác $-1$ thì công thức không đúng với thấu kính này.

::: lab lab:lns-torch-focal-length (Đo tiêu cự bằng đèn pin điện thoại) {kind=home kit=optics}
*Mục tiêu.* Tìm ảnh của mũi tên sáng ở tám khoảng cách vật từ \qty{150}{mm} tới \qty{700}{mm}. Tìm tiêu cự của thấu kính yếu hơn từ đường thẳng $1/s_\mathrm{i}$ theo $1/s_\mathrm{o}$, và tìm lại bằng một vật ở xa. Đo tiêu cự của hai thấu kính ghép sát và so sánh với @eq:lns-contact.

*Dụng cụ.* Hai thấu kính trong bộ dụng cụ, tiêu cự cỡ \qty{100}{mm} và \qty{25}{mm}. Điện thoại có đèn pin, một miếng giấy bạc nhà bếp và một cái ghim. Hai cái kẹp hoặc hai cục đất nặn để giữ thấu kính và tấm bìa đứng thẳng. Tấm bìa trắng, thước hoặc thước dây dài \qty{1}{m}, và một chồng sách.

*Các bước.*

1. Dùng ghim và mũi dao khoét một mũi tên cao khoảng \qty{10}{mm} trên giấy bạc. Dán giấy bạc lên đèn pin sao cho chỉ mũi tên phát sáng.
2. Đặt thước dọc mặt bàn. Dựng điện thoại đứng trên cạnh của nó, tựa vào chồng sách. Đặt mũi tên ở vạch không của thước, ngang tầm giữa thấu kính.
3. Đặt thấu kính yếu hơn ở $s_\mathrm{o} = \qty{150}{mm}$, đo tới giữa thủy tinh. Làm tối phòng.
4. Dời tấm bìa dọc thước cho tới khi ảnh mũi tên nét nhất. Dời bìa qua điểm nét về cả hai phía rồi lấy điểm giữa. Đọc $s_\mathrm{i}$ chính xác tới \qty{1}{mm}.
5. Làm như vậy ở $s_\mathrm{o} = 175$, 200, 250, 300, 400, 500 và \qty{700}{mm}. Ở mỗi bước, ghi lại ảnh cùng chiều hay ngược chiều, lớn hơn hay nhỏ hơn vật.
6. Với vật ở xa, mang thấu kính tới cửa sổ. Hứng ảnh của một ngôi nhà hay một cái cây cách ít nhất \qty{5}{m} lên tấm bìa, và đọc $s_\mathrm{i}$. Ghi lại khoảng cách tới vật.
7. Lặp lại bước 6 với thấu kính mạnh hơn, rồi với hai thấu kính ghép sát. Đọc các khoảng cách ngắn chính xác tới \qty{0.5}{mm}.

::: safety
Thấu kính hội tụ ánh nắng thành một điểm nóng có thể làm bỏng da và đốt cháy giấy. Không bao giờ nhìn Mặt Trời qua thấu kính, và không bao giờ hướng thấu kính về phía Mặt Trời. Làm bước 6 khi Mặt Trời ở sau lưng bạn hoặc khi trời nhiều mây. Cất thấu kính trong hộp, tránh ánh nắng khi không dùng, và không bao giờ để thấu kính trên bậu cửa sổ. Đèn pin điện thoại rất chói ở cự li gần. Không nhìn vào đèn từ gần, và giữ giấy bạc trên đèn suốt bài thực hành. Để chồng sách và dây sạc điện thoại cách xa mép bàn.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc trong các bảng của mục này là số đọc mô phỏng, không phải phép đo. Chúng được tính từ @eq:lns-thin-lens với $f = \qty{101.5}{mm}$, với sai số ngẫu nhiên 1,2 phần trăm ở mỗi khoảng cách ảnh, rồi làm tròn tới \qty{1}{mm}. Hãy tự làm và dùng số đo của chính bạn.

| $s_\mathrm{o}$ (mm) | 150 | 175 | 200 | 250 | 300 | 400 | 500 | 700 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $s_\mathrm{i}$ (mm) | 314 | 245 | 204 | 173 | 153 | 136 | 130 | 119 |
| $1/s_\mathrm{o}$ ($\mathrm{m}^{-1}$) | 6,667 | 5,714 | 5,000 | 4,000 | 3,333 | 2,500 | 2,000 | 1,429 |
| $1/s_\mathrm{i}$ ($\mathrm{m}^{-1}$) | 3,185 | 4,082 | 4,902 | 5,780 | 6,536 | 7,353 | 7,692 | 8,403 |
| tổng ($\mathrm{m}^{-1}$) | 9,851 | 9,796 | 9,902 | 9,780 | 9,869 | 9,853 | 9,692 | 9,832 |

Mọi ảnh đều là ảnh thật và ngược chiều. Ảnh lớn hơn mũi tên khi $s_\mathrm{o}$ dưới \qty{200}{mm}, bằng cỡ mũi tên ở \qty{200}{mm} và nhỏ hơn khi xa hơn, như @fig:lns-image-distance dự đoán.

Đường thẳng với hệ số góc tự do khớp tám điểm với hệ số góc $-0{,}989 \pm 0{,}014$ và tung độ gốc $9{,}78 \pm 0{,}06\ \mathrm{m}^{-1}$. Hệ số góc khớp với $-1$ trong phạm vi sai số, nên công thức thấu kính mỏng đúng trong khoảng này. Tung độ gốc cho $f = 1/(9{,}78\ \mathrm{m}^{-1}) = \qty{102.3}{mm}$, với sai số \qty{0.6}{mm}. @fig:lns-lab-record vẽ các điểm và đường thẳng.

::: figure fig:lns-lab-record {fig=e3-03-lab-record width=1}
Số đọc mô phỏng của bài thực hành, không phải phép đo. (a) $1/s_\mathrm{i}$ theo $1/s_\mathrm{o}$ ở tám khoảng cách vật, với đường thẳng khớp nhất. Hệ số góc của nó là $-0{,}989$, và nó cắt trục tung tại $1/f$. (b) Các phần dư, tức khoảng cách từ mỗi điểm tới đường thẳng, theo $1/s_\mathrm{o}$. Chúng phân tán quanh không, không có xu hướng.
:::

Khi cố định hệ số góc ở $-1$, mỗi cột cho một giá trị $1/f$ riêng, là tổng ở hàng cuối của bảng. Trung bình của tám tổng là $9{,}822\ \mathrm{m}^{-1}$, với sai số chuẩn $0{,}023\ \mathrm{m}^{-1}$. Vậy
$$ f = \qty{101.8}{mm} \pm \qty{0.2}{mm} . $$
Vật ở xa cho giá trị thứ ba. Một cái cây cách \qty{6.0}{m} cho ảnh ở $s_\mathrm{i} = \qty{103}{mm}$. Khi đó $1/f = 1/103 + 1/6000$, và $f = \qty{101.3}{mm}$. Sai số đọc \qty{1}{mm} làm giá trị này bất định cỡ \qty{1}{mm}, nên nó khớp với đường thẳng. Nếu coi vật ở xa vô cùng thì được \qty{103}{mm}, dài quá \qty{1.7}{mm}.

Thấu kính mạnh hơn cho ảnh của cùng cái cây ở \qty{26.0}{mm}, nên tiêu cự của nó là \qty{25.9}{mm}. Theo @eq:lns-contact, cặp thấu kính phải có $1/f = 1/101{,}8 + 1/25{,}9$, nên $f = \qty{20.6}{mm}$. Hai thấu kính ghép sát cho ảnh ở \qty{20.5}{mm}, ứng với $f = \qty{20.4}{mm}$, bằng giá trị dự đoán trong phạm vi sai số đọc \qty{0.5}{mm}.

## Độ bất định

Sai số lớn nhất là việc tìm điểm nét của ảnh. Ảnh gần như nét trên một đoạn vài milimét, và đoạn này dài hơn khi ảnh ở xa thấu kính. Vì thế bước 4 đọc cả hai đầu của vùng nét rồi lấy điểm giữa. Sai số thứ hai đến từ độ dày của thấu kính. Nói chặt chẽ, các khoảng cách phải tính từ các mặt phẳng chính của @sec:lns-matrices, không phải từ giữa thủy tinh. Với kính lúp dày \qty{4}{mm}, các mặt phẳng này nằm cách điểm giữa không quá khoảng \qty{1}{mm}. Với thấu kính mạnh hơn, dày hơn so với tiêu cự, sai số này chiếm phần lớn hơn của $f$. Vật không phải một điểm mà là mũi tên dài \qty{10}{mm}. Thấu kính đơn đưa các điểm ngoài trục tới tiêu điểm trên một mặt cong, nên hãy chỉnh bìa cho phần giữa mũi tên.

## Máy ảnh của bạn

Mỗi ảnh chụp bằng điện thoại lưu tiêu cự và số f trong dữ liệu EXIF. Phần lớn ứng dụng thư viện ảnh hiện dữ liệu này ở mục "chi tiết". Điện thoại có thể ghi tiêu cự \qty{4.25}{mm} kèm "tương đương 35 mm" là \qty{26}{mm}. Tiêu cự tương đương là tiêu cự cho cùng trường nhìn trên khung phim có đường chéo \qty{43.3}{mm}. Vậy đường chéo cảm biến là $43{,}3 \times 4{,}25/26 = \qty{7.1}{mm}$. Hãy đọc dữ liệu ảnh của chính bạn, tìm đường chéo cảm biến, và so sánh với kích thước nhà sản xuất công bố.

::: check chk:lns-torch-lab
1. Vì sao bài thực hành vẽ $1/s_\mathrm{i}$ theo $1/s_\mathrm{o}$, mà không vẽ $s_\mathrm{i}$ theo $s_\mathrm{o}$?
2. Đường thẳng khớp cắt trục hoành ở đâu, và điểm đó có nghĩa gì?
3. Số đọc nào trong bảng cho ảnh bằng cỡ mũi tên?
4. Vì sao ảnh của cái cây cách \qty{6}{m} không nằm đúng trong mặt phẳng tiêu?
5. Tìm đường chéo cảm biến của điện thoại có ảnh ghi $f = \qty{6.9}{mm}$ và tương đương 35 mm là \qty{24}{mm}.
:::
