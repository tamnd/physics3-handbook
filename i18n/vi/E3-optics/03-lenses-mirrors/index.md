---
title: Thấu kính và gương
source: content/E3-optics/03-lenses-mirrors/index.md
source_hash: "68c1bc6d"
translator: agent
reviewed_by: ""
---

Hãy hướng camera của điện thoại vào một căn phòng. Cả căn phòng, với người, cửa sổ và bức tường phía xa, hiện lên trên cảm biến rộng chừng \qty{6}{mm}. Vài milimét thủy tinh và nhựa cong đặt trước cảm biến làm được việc đó (@fig:lns-opening). Camera lỗ kim ở Chương 1 cũng tạo ảnh, nhưng lỗ của nó cho quá ít ánh sáng đi qua nên ảnh rất tối. Thấu kính nhận cả một hình nón rộng gồm các tia từ mỗi điểm trong phòng. Nó gom các tia ấy lại tại một điểm trên cảm biến.

::: figure fig:lns-opening {fig=e3-03-opening width=1}
Camera điện thoại, không theo tỉ lệ. Các tia từ đầu một người đứng cách \qty{3.0}{m} đi qua toàn bộ bề rộng thấu kính. Chúng gặp lại nhau tại một điểm trên cảm biến, cách thấu kính khoảng \qty{4.26}{mm}. Các tia từ bàn chân gặp nhau tại một điểm khác. Vì vậy ảnh của người trên cảm biến bị lộn ngược và cao khoảng \qty{2.5}{mm}.
:::

Làm sao một miếng thủy tinh cong gửi được mọi tia từ một điểm tới cùng một điểm khác? Chương này trả lời bằng định luật Snell của Chương 2 và một phép gần đúng. Các tia tạo ảnh đi gần trục của thấu kính, nên sin của góc gần bằng chính góc đó. Với gần đúng cận trục này, chỉ một mặt cầu đã tạo được ảnh (@sec:lns-surface). Hai mặt cầu đặt sát nhau làm thành thấu kính mỏng, và một phương trình cho vị trí ảnh với mọi thấu kính (@sec:lns-thin-lens). Với ba tia dễ vẽ, bạn vẽ được ảnh, tìm được độ lớn của ảnh và biết ảnh thật hay ảo (@sec:lns-images). Gương cầu cũng tuân theo cùng phương trình (@sec:lns-mirrors). Nửa sau của chương viết cả một hệ thấu kính thành tích các ma trận. Nó cho thấy vì sao rìa của tấm ảnh chụp bằng ống kính rẻ tiền bị nhòe và viền màu. Sau đó bạn đo tiêu cự của thấu kính bằng đèn pin của điện thoại.

Bạn cần định luật Snell và độ sâu biểu kiến ở Chương 2, tam giác đồng dạng, và các dạng góc nhỏ $\sin\theta \approx \tan\theta \approx \theta$.

## Mục tiêu

Sau chương này bạn có thể:

- tìm ảnh của một điểm qua một mặt cầu trong gần đúng cận trục;
- dùng công thức người làm thấu kính và công thức thấu kính mỏng, và tìm độ tụ của thấu kính theo điôp;
- vẽ các tia đặc biệt qua thấu kính hội tụ và phân kì, rồi tìm vị trí, độ lớn và tính chất của ảnh;
- làm như vậy với gương cầu lõm và gương cầu lồi;
- viết một hệ thấu kính thành tích các ma trận tia, và tìm tiêu cự và các mặt phẳng chính của hệ;
- mô tả quang sai cầu và sắc sai, và các cách làm chúng nhỏ đi;
- đo tiêu cự bằng đèn pin điện thoại và một tấm bìa, và kiểm tra công thức thấu kính mỏng.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Snell, định luật phản xạ và độ sâu biểu kiến ở Chương 2, và camera lỗ kim ở Chương 1. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc mục mà câu hỏi nêu tên.

::: check chk:lns-ready
1. Một tia đi từ không khí vào thủy tinh có $n = 1{,}52$ dưới góc $10{,}0^\circ$ so với pháp tuyến. Tìm góc trong thủy tinh, và so sánh với góc tính theo $\theta_2 \approx \theta_1/n$. (Chương 2, @sec:rfr-snell)
2. Một đồng xu nằm dưới mặt nước lặng \qty{30}{cm}. Nhìn thẳng từ trên xuống, đồng xu trông sâu bao nhiêu? (Chương 2, @sec:rfr-plates-prisms)
3. Một tia gặp gương phẳng dưới góc $25^\circ$ so với pháp tuyến. Tìm góc giữa tia tới và tia phản xạ. (Chương 2, @sec:rfr-reflection)
4. Một camera lỗ kim sâu \qty{0.10}{m}. Tìm chiều cao ảnh của một cái cây cao \qty{8.0}{m} ở cách \qty{40}{m}. Ảnh có cùng chiều với cây không? (Chương 1, @sec:lit-rays)
5. Giải $1/x + 1/40 = 1/30$ để tìm $x$. Tìm góc theo độ của một tia đi lên \qty{2.0}{mm} trên quãng \qty{100}{mm}, với $\tan\alpha \approx \alpha$.
:::

## Dự đoán

::: figure fig:lns-predict {fig=e3-03-predict width=0.75}
Thấu kính chiếu ảnh rõ nét của một ngọn đèn lên tấm bìa trắng. Ảnh bị lộn ngược. Một bàn tay che nửa trên của thấu kính.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:lns-predict. Thấu kính chiếu ảnh của ngọn đèn lên tấm bìa. Giờ bạn lấy tay che nửa trên của thấu kính. Nửa trên của ảnh mất đi, nửa dưới mất đi, hay cả ảnh vẫn còn? @ex:lns-half-lens cho câu trả lời.
