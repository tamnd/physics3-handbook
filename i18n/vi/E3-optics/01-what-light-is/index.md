---
title: Ánh sáng là gì
source: content/E3-optics/01-what-light-is/index.md
source_hash: "1428220d"
translator: agent
reviewed_by: ""
---

Chiếu một bút laser đỏ vào một bức tường cách 2 m, qua một khe hở 5 mm trên một tấm bìa. Vệt sáng trên tường rộng bằng khe hở, và chùm tia đi xuyên căn phòng theo một đường thẳng. Bây giờ hãy khoét trên tấm bìa một khe 0,10 mm, mảnh hơn một sợi tóc. Ánh sáng không tạo ra một vạch mảnh hơn. Nó loe ra thành một dải rộng 26 mm, với các dải mờ hơn ở hai bên (@fig:lit-opening). Một kính thiên văn gửi một xung của cùng loại ánh sáng đó tới một gương phản xạ trên Mặt Trăng, và xung quay trở lại sau 2,56 s.

::: figure fig:lit-opening {fig=e3-01-opening width=1}
(a) Chùm tia của một bút laser đỏ, 650 nm, qua một khe hở 5 mm (phía trên) và một khe 0,10 mm (phía dưới), và ánh sáng trên một bức tường cách 2,0 m; các đường cong cho thấy ánh sáng trải trên tường. Sau khe hở, vệt sáng rộng bằng khe hở. Sau khe hẹp, ánh sáng loe ra thành một dải có phần giữa sáng rộng 26 mm. Hình vẽ không theo tỉ lệ dọc theo chùm tia. (b) Một xung ánh sáng đi từ Trái Đất tới một gương phản xạ trên Mặt Trăng, cách 384 400 km, và trở về, trong 2,56 s.
:::

Hai sự thật này đặt ra các câu hỏi của chương. Ánh sáng là gì, mà nó đi theo đường thẳng qua một ô cửa nhưng lại loe ra sau một khe hẹp? Nó đi nhanh đến đâu, và người ta đã đo một tốc độ đi xuyên một căn phòng trong 10 ns như thế nào? Và bạn nên dùng hình ảnh nào về ánh sáng cho một bài toán cụ thể: tia sáng, sóng hay trường điện từ của E1?

Chương này xét các hình ảnh theo thứ tự mà người ta tìm ra chúng. Trước hết ánh sáng là một tập các tia sáng: các đường thẳng tạo ra bóng và ảnh của một máy ảnh lỗ kim (@sec:lit-rays). Sau đó ánh sáng có một tốc độ, mà các nhà thiên văn tìm ra từ các vệ tinh của Sao Mộc và các nhà vật lí đo trên mặt đất bằng một bánh xe răng cưa và một gương quay. Ngày nay nó là một con số được định nghĩa, và máy móc dùng nó để đo khoảng cách (@sec:lit-speed). Sau đó ánh sáng là một sóng, với bước sóng nhỏ hơn một micrômét. Sóng giải thích các vân ở mép của một cái bóng và sự loe ra sau một khe hẹp, và nó cho bạn biết khi nào các tia sáng là đủ (@sec:lit-waves). Nửa sau của chương nối sóng với trường điện từ của E1, làm nó chậm lại trong thủy tinh và nước, và đo xem một ngọn đèn cho bao nhiêu ánh sáng.

Bạn không cần toán học mới. Các tam giác đồng dạng cho máy ảnh lỗ kim, và một quãng đường chia cho một thời gian cho tốc độ. Các sóng của M2 cho bước sóng và tần số, và các trường của E1 cho tốc độ $c$.

## Mục tiêu

Sau chương này bạn có thể:

- dùng mô hình tia sáng để tìm bóng, bóng tối và bóng nửa tối, và ảnh của một máy ảnh lỗ kim, và nói khi nào mô hình không còn đúng;
- giải thích tốc độ ánh sáng đã được đo như thế nào bằng các vệ tinh của Sao Mộc, một bánh xe răng cưa và một gương quay, và tính mỗi kết quả từ các con số của nó;
- tính thời gian truyền sáng trên một khoảng cách, và độ chính xác về thời gian mà một cảm biến thời gian bay cần;
- nêu các bằng chứng cho thấy ánh sáng là một sóng, chuyển đổi giữa bước sóng và tần số của nó, và dùng tỉ số $\lambda/a$ để quyết định khi nào các tia sáng là đủ;
- nhắc lại rằng ánh sáng là một sóng điện từ, tính trường của ánh sáng Mặt Trời và của một bút laser, và giải thích vì sao một đầu thu đo độ rọi năng lượng;
- dùng chiết suất cho tốc độ, bước sóng và quang lộ trong vật chất;
- phân biệt độ rọi năng lượng với độ rọi, và đo định luật nghịch đảo bình phương bằng một điện thoại.

## Bạn đã sẵn sàng chưa?

Chương này dùng các sóng của M2, các Chương 6, 7 và 12, và các sóng điện từ của E1, Chương 13. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của M2 hoặc E1 mà câu hỏi nêu tên.

::: check chk:lit-ready
1. Một sóng có tần số \qty{5.0}{Hz} và bước sóng \qty{0.60}{m}. Tìm tốc độ và chu kì của nó. (M2, Chương 6, Sóng điều hòa)
2. Một sóng đi từ một sợi dây sang một sợi dây thứ hai, nơi nó truyền với tốc độ bằng một nửa. Tần số và bước sóng của nó thay đổi thế nào? (M2, Chương 7, Phản xạ và truyền qua)
3. Hai sóng từ hai nguồn cùng pha tới một điểm với hiệu đường đi $2{,}5\lambda$. Chúng tăng cường hay triệt tiêu nhau? (M2, Chương 12, Hai nguồn)
4. Một sóng âm có bước sóng \qty{0.20}{m} đi qua một ô cửa rộng \qty{0.80}{m}. Hướng im lặng thứ nhất ở góc khoảng bao nhiêu? (M2, Chương 12, Nhiễu xạ)
5. Tính $1/\sqrt{\varepsilon_0\mu_0}$ đến ba chữ số, và nêu tên đại lượng đó. (E1, Chương 13, Phương trình sóng)
:::

## Dự đoán

::: figure fig:lit-predict {fig=e3-01-predict width=0.8}
Một tấm bìa có một lỗ vuông cạnh 2 mm ở độ cao 2,0 m so với sàn, và Mặt Trời ở cao trên bầu trời. Nón ánh sáng đi ra từ lỗ được vẽ rộng hơn thực tế.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:lit-predict. Lỗ trên tấm bìa là hình vuông, cạnh 2 mm. Vệt nắng trên sàn có hình gì: hình vuông, hình tròn hay một hình khác? Nó rộng khoảng bao nhiêu: 2 mm, 2 cm hay 20 cm? @ex:lit-pinhole-sun cho câu trả lời. Đừng nhìn vào Mặt Trời để kiểm tra, dù chỉ trong một thoáng.
