---
title: Ghi chú
source: content/B1-physics-of-everyday-things/03-bounces-and-collisions/notes.md
source_hash: "bd24167f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một quả bóng quay trở lại.** Quả bóng siêu nảy (superball) là một quả bóng nhỏ bằng cao su tổng hợp cứng, mất ít năng lượng trong một lần nảy. Năm 1969 Richard Garwin đưa ra mô hình của @sec:bnc-spin-and-angle, trong đó quả bóng không mất năng lượng và chiều trượt của đáy nó đảo ngược ở mỗi lần nảy [@garwin1969]. Mô hình của ông giải thích vì sao một quả bóng siêu nảy ném xuống gầm bàn lại quay về tay người ném.

**Các quả bóng xếp chồng.** Năm 1968 Walter Mellen công bố một ghi chú dài một trang với tiêu đề "Superball rebound projectiles" (Đạn bật ngược bằng bóng siêu nảy) [@mellen1968]. Ba năm sau, William Harter đo độ tăng tốc độ của một vật nhẹ đặt trên một quả bóng siêu nảy với nhiều tỉ số khối lượng, và so sánh nó với một lí thuyết đơn giản và một mô hình đầy đủ hơn [@harter1971]. Món đồ chơi bán với tên "Astro-Blaster" là một chồng bóng kiểu này xâu trên một cây que.
:::

## Nguồn và tài liệu đọc thêm

- **Các phép thử thả rơi.** Quy định của mỗi môn thể thao cho phép thử thả rơi quả bóng của môn đó: quần vợt [@itf2024], bóng bàn [@ittf2014t3], bóng rổ [@fiba2024] và bóng quần [@wsf2021squashball]. Phép thử quần vợt của @sec:bnc-measuring-e theo quy định năm 2024. Các quy định thỉnh thoảng thay đổi, nên hãy kiểm tra quy định hiện hành trước khi bạn thử một quả bóng. Kagan và Atkinson trình bày phép thử quả bóng chày, bắn vào một bức tường gỗ tần bì, và cho thấy $e$ giảm thế nào khi quả bóng bị ẩm [@kagan2004].
- **Bên trong một lần nảy.** Cross đo lực của một lần nảy bằng một cảm biến đặt dưới quả bóng, với nhiều loại bóng, và tìm ra các thời gian tiếp xúc được dẫn trong @sec:bnc-where-energy-goes [@cross1999]. Hertz đưa ra định luật tiếp xúc của hai vật đàn hồi năm 1882 [@hertz1882], và cuốn sách của Johnson về cơ học tiếp xúc trình bày đầy đủ định luật này [@johnson1985].
- **Quả bóng quần.** Lewis, Arnold và Griffiths thả và bóp các quả bóng quần ở nhiều nhiệt độ và với các lỗ khoan vào chúng [@lewis2011]. Bài báo của họ là nguồn cho nhận định rằng cao su, không phải không khí, quyết định độ nảy. Bekkedahl và Matheson đo nhiệt dung riêng của cao su tự nhiên [@bekkedahl1935].
- **Xoáy.** Bài báo của Garwin về quả bóng siêu nảy ngắn và dễ hiểu [@garwin1969]. Cross đo ma sát lên một quả bóng nảy theo một góc và thấy rằng quả bóng bám vào sàn và có thể rời đi với độ xoáy lớn hơn một quả bóng lăn [@cross2002]. Một bài báo sau đó xét một quả bóng đang xoáy chạm sàn gần phương pháp tuyến [@cross2005]. Mathavan và các cộng sự đo ma sát của một quả bóng bi-a snooker trên mặt nỉ [@mathavan2009].
- **Gậy và vợt.** Cross đo các mode của một cây gậy bóng chày và vùng mà người chơi cảm nhận là điểm ngọt [@cross1998]. Brody chỉ ra rằng một cây vợt quần vợt có nhiều điểm ngọt, mỗi điểm ứng với một định nghĩa [@brody1981]. Fletcher và Rossing trình bày các mode uốn của một thanh tự do [@fletcher1998].
- **Các chồng bóng.** Sapia, Bonanno và Bozzo dựng một chuỗi bóng va chạm từ hai món đồ chơi và đo cách năng lượng truyền dọc theo chuỗi [@sapia2023].

## Giới hạn của mô hình

- **Phép thử thả rơi không có không khí.** @eq:e-from-heights đòi hỏi không có lực cản trên đường rơi xuống và trên đường đi lên. Với một quả bóng bàn hay một quả bóng rổ, lực cản làm $e$ thay đổi nhiều hơn độ rộng của dải trong quy định; hãy dùng @eq:bnc-fall-drag và @eq:bnc-rise-drag, hai phương trình này cần một hệ số cản không đổi. Quy tắc sai số @eq:bnc-e-heights-unc cần các sai số độc lập của hai độ cao.
- **Lò xo và bộ giảm chấn.** Mô hình tuyến tính của @eq:bnc-spring-damper cần $\gamma < 2\omega_0$, và nó cho một thời gian tiếp xúc và một giá trị $e$ không phụ thuộc vào tốc độ. Lực của nó nhảy vọt lúc chạm và âm ở gần cuối, điều mà một quả bóng thật không làm. Hãy dùng nó cho bậc độ lớn của thời gian tiếp xúc và cho ý niệm về năng lượng mất đi, không dùng cho hình dạng của lực.
- **Định luật Hertz.** @eq:bnc-hertz đúng với hai vật đàn hồi nhẵn có chỗ tiếp xúc nhỏ hơn nhiều so với kích thước của chúng và không có mất mát. Nó khớp tốt với một viên bi thép trên một khối thép. Một quả bóng rỗng, như quả bóng quần vợt hay quả bóng quần, bị móp khi nén mạnh, và định luật không còn đúng ở đó.
- **Quy tắc lăn.** @eq:bnc-roll-speed cần một lần tiếp xúc ngắn, để trọng lực cho một xung lượng nhỏ, một quả bóng tròn cứng và một mặt sàn không chuyển động. Quả bóng phải lăn khi rời đi, điều mà @eq:bnc-roll-condition kiểm tra. Các quả bóng thật bám và biến dạng tại chỗ tiếp xúc, và khi đó quy tắc 5/7 đúng tới vài phần trăm. Quy tắc quả bóng siêu nảy của @eq:bnc-superball là một mô hình không mất mát và đảo ngược hoàn toàn chiều trượt; một quả bóng siêu nảy thật đạt ít hơn.
- **Tâm va chạm.** @eq:bnc-percussion coi cây gậy là cứng và bàn tay là một điểm quay cố định. Trong lần tiếp xúc ngắn của một cú đánh, cây gậy hoạt động gần như một vật tự do, và bàn tay ít ảnh hưởng tới quả bóng; chúng ảnh hưởng tới cảm giác của người chơi.
- **Chồng bóng.** @eq:bnc-stack cần quả bóng lớn rời sàn trước khi nó gặp quả bóng nhỏ, cùng một giá trị $e$ cho cả hai va chạm, các quả bóng thẳng hàng hoàn toàn và không có không khí. Một chồng bóng thật vi phạm mỗi điều kiện này một chút.
- **Bài thực hành.** @eq:bnc-e-first-interval cần một lần thả từ trạng thái đứng yên, không có không khí, và một chiếc điện thoại nghe thấy va chạm đầu tiên ngay lập tức. Bản ghi mẫu là mô phỏng, và các giá trị nó cho không phải là phép đo của một quả bóng thật.

## Ứng dụng ngày nay

- **Thử bóng.** Các tổ chức điều hành mỗi môn thể thao thử bóng bằng các phép thử thả rơi và các phép thử bóp trước khi một quả bóng được phép dùng trong thi đấu. Các nhà sản xuất bóng điều chỉnh cao su và áp suất để một quả bóng đạt yêu cầu ở nhiệt độ thi đấu.
- **Gậy và vợt.** Các nhà sản xuất vợt và gậy đặt khối lượng vào khung vợt hay thân gậy để dịch tâm va chạm và các nút về phía vùng mà người chơi đánh. Một số cây vợt có bộ giảm chấn trên dây để loại bỏ dao động.
- **Tiếp xúc và va đập.** Các kĩ sư dùng mô hình lò xo và bộ giảm chấn và định luật Hertz cho các va đập trong máy móc và trong việc đóng gói hàng hóa. Các mô phỏng máy tính của nhiều hạt, như cát hay viên thuốc trong một máy trộn, cũng dùng chúng.
- **Mặt sàn thể thao.** Sàn thi đấu và đường chạy được thử bằng cách thả một khối nặng và một quả bóng lên chúng, và độ nảy cho biết sàn trả lại bao nhiêu năng lượng.

## Thảo luận

1. Một người bạn nói rằng một vận động viên bóng quần làm ấm quả bóng trong năm phút chỉ là làm theo thói quen. Bạn sẽ đo gì, với dụng cụ gì, để kiểm tra xem việc khởi động có làm thay đổi quả bóng hay không?
2. Bảng của @sec:bnc-measuring-e cho một dải $e$ với mỗi quả bóng. Vì sao mỗi môn thể thao quy định độ nảy của quả bóng của mình? Điều gì sẽ xảy ra với trận đấu nếu dải này rộng gấp đôi?
3. Một người bạn nói rằng một quả bóng chạm sàn mà không xoáy thì phải rời đi mà không xoáy. Hãy dùng @eq:bnc-roll-speed và @fig:bnc-three-spins để giải thích ma sát làm gì.
4. Trong chồng bóng đàn hồi, quả bóng trên cùng rời đi với tốc độ gấp ba tốc độ lúc tới. Năng lượng đến từ đâu? Hãy dùng tốc độ của hai quả bóng sau va chạm.

Chỉ cho một người bạn: thả một quả bóng bàn đặt trên một quả bóng rổ từ độ cao ngang thắt lưng của bạn, ở ngoài trời và xa cửa sổ. Hãy bảo bạn của bạn đoán độ cao trước, rồi so sánh với @ex:bnc-pingpong.

## Đi tiếp đến đâu

Lần nảy của một quả bóng là một va chạm ngắn, và các ý tưởng đó còn trở lại trong phần còn lại của tập này. Chương 5 dùng ma sát tại chỗ tiếp xúc của bánh xe với mặt đường, nơi bánh xe lăn không trượt như quả bóng của @sec:bnc-spin-and-angle ở cuối pha trượt của nó. Chương 9 nghe các mode của dây đàn và cột khí trong ống; mode uốn của một cây gậy trong @sec:bnc-bats-and-rackets là một mode cùng loại. Chương 12 hỏi vì sao một chiếc mũ bảo hiểm có tác dụng: nó làm thời gian tiếp xúc của một cú va chạm dài hơn và do đó lực đỉnh nhỏ hơn, ý tưởng của @eq:mean-contact-force. Hiện tượng trễ trở lại trong E1, dưới dạng vòng từ trễ của một nam châm. Chồng bóng có một người anh em cỡ lớn. Trong một mô hình siêu tân tinh, lõi của một ngôi sao co sập rồi nảy lại, và các lớp ngoài bay đi nhanh, giống như quả bóng trên cùng của một chồng bóng [@sapia2023].
