---
title: Ghi chú
source: content/M1-mechanics/05-momentum/notes.md
source_hash: "852a28d5"
translator: agent:m1ch05
reviewed_by: ""
---

## Lịch sử

Năm 1668, Hội Hoàng gia London đề nghị các nhà khoa học tìm ra các định luật va chạm của các vật. John Wallis và Christopher Wren gửi câu trả lời, và Hội in chúng vào đầu năm 1669 [@wallis1669]. Wallis đo chuyển động của một vật bằng tích của trọng lượng và tốc độ của nó. Tốc độ hướng về một phía được tính là dương, và tốc độ hướng về phía kia là âm. Wren và các đồng nghiệp kiểm tra các quy tắc bằng những quả cầu treo trên dây, trước mặt các thành viên của Hội.

Newton đặt đại lượng này ở phần mở đầu của cuốn *Principia* năm 1687. Định nghĩa 2 của ông gọi tích của vận tốc và lượng vật chất là lượng chuyển động. Định luật 2 của ông nói rằng sự thay đổi của chuyển động tỉ lệ với lực và hướng theo đường tác dụng của lực [@newton1999, Definition 2 and Law 2]. Hệ quả 3 của các định luật phát biểu sự bảo toàn động lượng. Cộng các chuyển động theo một chiều và trừ các chuyển động theo chiều kia: tác dụng của các vật lên nhau không làm thay đổi tổng này [@newton1999, Corollary 3]. Dạng hiện đại $\mathbf{F} = \mathrm{d}\mathbf{p}/\mathrm{d}t$ ra đời muộn hơn, cùng với phép tính vi tích phân của thế kỉ mười tám.

Năm 1903, Konstantin Tsiolkovsky, một giáo viên dạy toán ở Kaluga, công bố một bài báo về việc khám phá vũ trụ bằng tên lửa [@tsiolkovsky1965]. Ông coi tên lửa là một vật ném ra một phần khối lượng của chính nó, và ông suy ra hàm lôgarit của @eq:rocket. Ông thấy rằng tốc độ chỉ tăng theo lôgarit của tỉ số khối lượng, nên khí phụt phải nhanh nhất có thể. Ông đề xuất dùng hydro lỏng và oxy lỏng làm nhiên liệu, đúng cặp mà các tầng trên của Saturn V đã đốt 66 năm sau. @fig:tsiolkovsky-1903 phác họa một tên lửa theo kiểu mà bài báo của ông mô tả.

::: figure fig:tsiolkovsky-1903 {fig=m1-05-tsiolkovsky-1903 width=1}
Phác họa một tên lửa theo kiểu Tsiolkovsky mô tả năm 1903: các bồn hydro lỏng và oxy lỏng cấp nhiên liệu cho một buồng đốt, và khí thoát ra qua một ống dài loe dần về phía sau. Hình phác họa là của chúng tôi, dựa trên mô tả của ông, không phải bản sao hình vẽ của ông.
:::

## Ứng dụng ngày nay

Các phép thử va chạm dùng định lí xung lượng và động lượng. Trên @fig:crumple-zone, một ô tô đâm vào tường với tốc độ $13{,}9\ \mathrm{m/s}$, và phần đầu xe bị ép lại $0{,}6\ \mathrm{m}$. Nếu gia tốc hãm không đổi, khoang lái dừng lại trong $t = 2d/v = 0{,}086\ \mathrm{s}$, nên gia tốc trung bình của nó là $161\ \mathrm{m/s^2}$, khoảng 16 lần $g$. Một ô tô có đầu xe cứng chỉ bị ép $5\ \mathrm{cm}$ sẽ dừng trong $7\ \mathrm{ms}$, và gia tốc khoảng 200 lần $g$. Các kĩ sư thiết kế đầu xe để nó bị ép lại một cách có kiểm soát, còn khoang lái thì không bị ép.

::: figure fig:crumple-zone {fig=m1-05-crumple-zone width=1}
Một ô tô trong phép thử va chạm với một bức tường cứng ở tốc độ $50\ \mathrm{km/h}$. Đầu xe bị ép khoảng $0{,}6\ \mathrm{m}$ và khoang lái giữ nguyên hình dạng. Sự biến dạng kéo dài thời gian dừng và làm giảm lực trung bình.
:::

Các nhà khoa học thể thao dùng bàn đo lực. Bàn đo lực là một mặt phẳng cứng đặt trên các cảm biến lực, và nó ghi lực thẳng đứng của bàn chân hàng trăm lần mỗi giây. Diện tích dưới đường cong lực trừ đi trọng lượng, từ lúc bắt đầu nhảy đến lúc bàn chân rời bàn đo, là xung lượng tác dụng lên cơ thể. Chia nó cho khối lượng, bạn được tốc độ lúc giậm nhảy. Một vận động viên $70\ \mathrm{kg}$ nhận xung lượng tổng hợp $168\ \mathrm{N\,s}$ rời bàn đo với tốc độ $2{,}4\ \mathrm{m/s}$.

Các kĩ sư đánh giá một động cơ tên lửa bằng xung lượng riêng của nó: xung lượng mà động cơ cho được với mỗi kilôgam nhiên liệu nó đốt. Theo @eq:rocket-motion, đó chính là tốc độ phụt khí $u$, đơn vị $\mathrm{N\,s/kg} = \mathrm{m/s}$. Nhiều sách chia nó cho $g_\mathrm{n}$ và cho nó theo giây. Động cơ F-1 của Saturn V có $2594{,}4\ \mathrm{N\,s/kg}$, tức $264{,}6\ \mathrm{s}$, ở mực nước biển [@msfc1969, Table 5-1]. Các động cơ đốt hydro đạt $4$ đến $4{,}5\ \mathrm{km/s}$ trong chân không, và động cơ ion của các tàu thăm dò đạt $30\ \mathrm{km/s}$ với một lực đẩy rất nhỏ.

## Đi tiếp đến đâu

Chương 6 tách động năng của một hệ thành động năng của khối tâm và động năng của chuyển động quanh khối tâm. Chương 7 áp dụng định luật bảo toàn động lượng cho mọi loại va chạm. Chương này làm việc trong hệ quy chiếu khối tâm, nơi hai vật có động lượng bằng nhau và ngược chiều, và coi một tàu vũ trụ bay sượt qua một hành tinh để tăng tốc là một va chạm với hành tinh ấy. Chương 8 và 9 xây dựng chuyển động quay trên khối tâm: một vật rắn chuyển động như khối tâm của nó và quay quanh khối tâm, còn mômen động lượng là mômen của động lượng. Chương 10 giữ thăng bằng một vật trên trọng tâm của nó, và Chương 12 theo dõi hai vật chuyển động trên quỹ đạo quanh khối tâm chung. Các tập sau đưa ý tưởng này đi xa hơn. M5 theo dõi dòng động lượng trong chất lưu, còn E1 gán động lượng cho trường điện từ. Thuyết tương đối và cơ học lượng tử gán động lượng cho ánh sáng và cho các hạt.

## Sách khác

- Kleppner và Kolenkow trình bày động lượng và khối tâm với nhiều toán học hơn, có cả các mục về tên lửa và về dòng khối lượng [@kleppner2014, Chapter 4].
- Morin đưa ra nhiều bài toán khó về động lượng, có lời giải đầy đủ [@morin2008, Chapter 5].
- Sách miễn phí của OpenStax trình bày chủ đề này ở mức nhập môn, với nhiều ví dụ có lời giải [@ling2016, Chapter 9].
- Feynman suy ra định luật bảo toàn động lượng từ một lập luận đối xứng với hai vật giống nhau [@feynman1963, Chapter 10].

## Thảo luận

- Một cái cốc rơi xuống nền gạch và vỡ. Cũng cái cốc đó rơi xuống tấm thảm thì không vỡ. Hãy giải thích sự khác nhau cho một người bạn, dùng các từ xung lượng và thời gian.
- Bạn đi tất trơn, đứng trên mặt hồ đóng băng không ma sát. Làm sao bạn vào được bờ? Hãy dùng định luật bảo toàn động lượng.
- Một người trên thuyền ném một túi nặng lên bờ. Thuyền chuyển động ra xa bờ. Khối tâm của người, thuyền và túi có đứng yên không?
- Làm cho một người bạn xem: đặt một ô tô đồ chơi trên một tấm ván nhẹ kê trên mấy chiếc bút chì tròn. Đẩy ô tô tiến lên dọc tấm ván và quan sát tấm ván lăn lùi lại.
- Thổi căng một quả bóng bay rồi thả tay. Hãy giải thích đường bay của nó, dùng các từ lực đẩy phản lực và khí phụt. Trong chân không nó có bay được không?
- Một chiếc xe trượt tuyết chạy trên mặt băng nhẵn trong khi tuyết rơi lên nó. Một chiếc khác chạy trong khi cát chảy ra qua một lỗ ở sàn. Chiếc nào chậm lại?
