---
title: Sóng trong hai và ba chiều
source: content/M2-oscillations-and-waves/11-waves-in-space/index.md
source_hash: "567fa6aa"
translator: agent:m1ch13
reviewed_by: ""
---

::: figure fig:wsp-opening {fig=m2-11-opening width=1}
(a) Hình Chladni của một tấm kim loại hình vuông được giữ ở tâm và được kéo vĩ ở một cạnh, tại bốn tần số tăng dần từ $f_1$ tới $f_4$. Cát rời khỏi những phần chuyển động và tụ lại trên những đường đứng yên. Các hình này được tính từ một mô hình đơn giản của tấm, không phải từ một bức ảnh. (b) Tần số mà một người nghe nhận được từ còi một ô tô $\qty{400}{Hz}$, theo thời gian. Ô tô đi qua với tốc độ $\qty{30}{m/s}$ trên một con đường thẳng cách người nghe $\qty{10}{m}$, và âm truyền với tốc độ $\qty{343}{m/s}$. Đường cong được tính, không đo; $t = 0$ là lúc người nghe nhận được âm phát ra từ điểm gần nhất. Hãy nhìn hình dạng của nó: tần số gần như không đổi khi xe tới và khi xe đi, còn chỗ tụt xuống chỉ kéo dài khoảng một giây.
:::

Giữ chặt một tấm kim loại mỏng ở tâm, rắc cát lên trên, rồi kéo một cây vĩ violon dọc theo một cạnh. Tấm kim loại cất tiếng, cát nhảy khỏi một số chỗ và tụ lại dọc theo những đường. Nếu bạn kéo vĩ ở chỗ khác, hoặc ấn ngón tay lên một điểm khác của cạnh, tấm kim loại phát ra một nốt cao hơn với một hình mịn hơn. @fig:wsp-opening (a) cho thấy bốn hình như vậy. Ernst Chladni đã trình diễn chúng cho khán giả khắp châu Âu và công bố chúng năm 1787 [@chladni1787]. Các đường cát là những chỗ tấm kim loại không chuyển động. Mỗi hình ứng với một tần số, và mỗi tần số có hình riêng của nó.

Một dây đàn guitar cũng có những chỗ không chuyển động, các nút của sóng dừng trên nó (Chương 8). Trên một sợi dây, các nút là những điểm, và các tần số là bội nguyên của tần số thấp nhất: $f_1$, $2f_1$, $3f_1$ và cứ thế. Các họa âm này cho dây đàn một cao độ rõ ràng. Một tấm kim loại, một mặt trống hay một màng xà phòng thì trải ra theo hai chiều. Các nút của nó là những đường, và các tần số của nó tuân theo một quy luật khác. Một cái trống khi bị đánh chỉ kêu "thùng" hay "bùm", chứ không cho một nốt mà bạn có thể hát theo. Chương này cho thấy vì sao.

Sóng trong ba chiều có thêm một điều bất ngờ nữa. Hãy đứng bên lề đường và nghe một ô tô vừa bấm còi vừa chạy qua. Tiếng còi nghe cao khi xe tới và trầm hẳn đi sau khi xe đi qua, như @fig:wsp-opening (b) cho thấy. Còi xe không thay đổi. Chính chuyển động của nguồn làm thay đổi tần số mà bạn nghe được. Đây là hiệu ứng Doppler. Cũng nhờ hiệu ứng này, súng bắn tốc độ của cảnh sát đo được tốc độ của một ô tô, và các nhà thiên văn đo được tốc độ của một ngôi sao.

Mục 11.1 viết phương trình sóng của một màng căng và tìm các mode của một hình chữ nhật. Mục 11.2 làm như vậy với một hình tròn, tức là cái trống, rồi so sánh các tần số của nó với các tần số của một sợi dây. Mục 11.3 đi tới ba chiều: sóng phẳng, sóng cầu và định luật nghịch đảo bình phương của cường độ. Mục 11.4 suy ra độ dịch Doppler và nón sóng xung kích của một vật nhanh hơn âm thanh. Trong bài thực hành, bạn quay một chiếc điện thoại trên một sợi dây và đo độ dịch Doppler của âm nó phát ra.

## Mục tiêu

Sau chương này bạn có thể:

- viết phương trình sóng của một màng căng, $\sigma\,\partial^2 z/\partial t^2 = S\nabla^2 z$, và tìm các mode của một màng hình chữ nhật bằng phương pháp tách biến: một màng \qty{0.40}{m} nhân \qty{0.30}{m} với lực căng \qty{2000}{N/m} có mode thấp nhất ở \qty{157}{Hz};
- tìm các mode của một màng tròn từ một bảng các nghiệm của hàm Bessel, và giải thích vì sao các mode của một cái trống không phải là bội nguyên của mode thấp nhất: âm bội thứ nhất bằng 1,593 lần âm cơ bản, không phải 2 lần;
- mô tả sóng phẳng và sóng cầu, và suy ra định luật nghịch đảo bình phương của cường độ từ năng lượng đi qua mỗi mặt cầu: một loa \qty{1}{W} cho \qty{0.0796}{W/m^2} ở cách \qty{1}{m} và nhỏ hơn 100 lần ở cách \qty{10}{m};
- suy ra độ dịch Doppler cho một nguồn chuyển động và cho một người quan sát chuyển động, và nón sóng xung kích ở tốc độ lớn hơn tốc độ âm: còi \qty{400}{Hz} trên một ô tô chạy \qty{30}{m/s} nghe thành \qty{438}{Hz} khi xe tới và \qty{368}{Hz} khi xe đi, và một máy bay phản lực bay với tốc độ gấp đôi tốc độ âm kéo theo một nón có nửa góc ở đỉnh \qty{30}{°};
- đo độ dịch Doppler của một chiếc điện thoại mà bạn quay trên một sợi dây, và so sánh tốc độ suy ra từ nó với tốc độ suy ra từ chu kì quay.

## Bạn đã sẵn sàng chưa?

1. Một dây đàn guitar dài \qty{0.65}{m} được giữ chặt ở hai đầu, và sóng truyền trên nó với tốc độ \qty{260}{m/s}. Tìm tần số của ba sóng dừng thấp nhất của nó. Chương 8 có sóng dừng trên một sợi dây.
2. Chứng tỏ rằng $y = A\sin(kx)\cos(\omega t)$ là nghiệm của phương trình sóng $\partial^2 y/\partial t^2 = v^2\,\partial^2 y/\partial x^2$ khi $\omega = vk$. Chương 6 có phương trình sóng.
3. Cho $f(x, y) = \sin(2x)\sin(3y)$. Tìm $\partial^2 f/\partial x^2 + \partial^2 f/\partial y^2$ và viết nó thành một bội của $f$. Đọc math3:N2 về đạo hàm riêng.
4. Một âm \qty{400}{Hz} truyền trong không khí với tốc độ \qty{343}{m/s}. Bước sóng của nó là bao nhiêu? Chương 7 có sóng chạy.

Các đáp số là \qty{200}{Hz}, \qty{400}{Hz} và \qty{600}{Hz}; cả hai vế đều bằng $-\omega^2 y = -v^2k^2 y$; $-13f$; \qty{0.858}{m}.

## Dự đoán

::: figure fig:wsp-predict-overtones {fig=m2-11-predict-overtones width=0.8}
Tần số các mode của một sợi dây giữ chặt ở hai đầu, với mode thấp nhất ở \qty{100}{Hz}, và tần số thấp nhất của một mặt trống được lên dây ở \qty{100}{Hz}. Tần số tiếp theo của trống nằm ở đâu?
:::

Hãy nhìn @fig:wsp-predict-overtones. Một sợi dây giữ chặt ở hai đầu có mode thấp nhất ở \qty{100}{Hz}. Các mode tiếp theo của nó ở \qty{200}{Hz}, \qty{300}{Hz} và \qty{400}{Hz}. Một mặt trống tròn được lên dây sao cho mode thấp nhất của nó cũng ở \qty{100}{Hz}. Tần số tiếp theo của trống ở \qty{200}{Hz}, cao hơn \qty{200}{Hz}, hay thấp hơn? Hãy viết ra câu trả lời của bạn và một lí do trước khi đọc tiếp. Mục 11.2 cho câu trả lời.
