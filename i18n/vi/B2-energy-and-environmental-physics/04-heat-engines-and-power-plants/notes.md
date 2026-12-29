---
title: Ghi chú
source: content/B2-energy-and-environmental-physics/04-heat-engines-and-power-plants/notes.md
source_hash: "b0381a2a"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một câu hỏi về lửa.** Năm 1824, Sadi Carnot hỏi nhiệt có thể cho bao nhiêu công. Ông thấy rằng công lớn nhất mà một động cơ làm được chỉ phụ thuộc vào nhiệt độ của hai vật mà nó làm việc giữa chúng [@carnot1824]. Ông lập luận bằng chất nhiệt, một chất lỏng của nhiệt không hề tồn tại, vậy mà kết quả của ông vẫn đứng vững. Mọi giới hạn của Mục 1 đều bắt đầu từ đó.

**Một động cơ chạy hết công suất.** Năm 1975, Curzon và Ahlborn đặt một câu hỏi khác. Nhiệt phải chảy vào và ra khỏi một động cơ thật qua những hiệu nhiệt độ. Động cơ ấy đạt hiệu suất bao nhiêu khi nó cho công suất lớn nhất? Họ tìm ra $1 - \sqrt{T_\mathrm{c}/T_\mathrm{h}}$ và so sánh nó với ba nhà máy điện [@curzon1975]. T1 dùng bảng của họ, còn @tbl:pwp-plants thêm hai thiết kế mới hơn.

**Một chuẩn chung cho hơi nước.** Hiệp hội Quốc tế về Tính chất của Nước và Hơi nước đặt ra các chuẩn cho bảng hơi nước. Năm 1995, hiệp hội thông qua một phương trình trạng thái của nước dùng cho mục đích chung và khoa học [@wagner2002]. Các bảng NIST của chương này theo phương trình đó [@lemmon2026].
:::

## Nguồn và tài liệu đọc thêm

- **Các giới hạn.** T1, Chương 6, rút ra hiệu suất Carnot và hiệu suất Curzon-Ahlborn. Schroeder bàn về các động cơ thật, trong đó có máy hơi nước, trong một mục ngắn [@schroeder2000, Section 4.3].
- **Năng lượng và động cơ.** Andrews và Jelley trình bày động cơ nhiệt và điện từ nhiên liệu hoá thạch trong một giáo trình đại học về vật lí của năng lượng [@andrews2017].
- **Một nhà máy than thật.** Nghiên cứu thiết kế của Phòng thí nghiệm Công nghệ Năng lượng Quốc gia Hoa Kỳ cho các dòng năng lượng và các mất mát của từng nhà máy [@netl2019]. Tài liệu này đọc miễn phí. Các trường hợp B11A và B12A là các tổ máy than cận tới hạn và siêu tới hạn của chương này.
- **Hơi nước của nhà máy than.** Một báo cáo ngắn của Cơ quan Năng lượng Quốc tế xếp loại các nhà máy than theo hơi nước của chúng và cho hiệu suất của từng loại [@iea2012hele].
- **Bảng hơi nước.** NIST Chemistry WebBook cho tính chất của nước trên mọi đường đẳng áp hay đẳng nhiệt [@lemmon2026]. Bộ dữ liệu data/B2/steam-tables lưu các đường đẳng áp và các trạng thái bão hoà dùng ở đây, cùng chương trình tải chúng về.
- **Các chất khí.** Các bảng JANAF cho entanpi của các khí trong ngọn lửa tới $\qty{6000}{K}$ [@chase1998].

## Giới hạn của mô hình

- **Các cỗ máy lí tưởng.** Máy bơm, tuabin và máy nén của các chu trình lí tưởng không sinh entropy. Các giá trị 85 và 90 phần trăm cho các cỗ máy thật là giá trị giả định, không lấy từ một nhà máy.
- **Dòng chảy dừng.** Các chu trình bỏ qua động năng và thế năng của chất lưu, cũng như độ giảm áp suất trong các đường ống.
- **Các bảng.** Các trạng thái ở cửa ra của tuabin và của các chu trình có quá nhiệt trung gian lấy từ các bảng của WebBook. Các giá trị nằm giữa các hàng của một đường đẳng áp được tìm bằng nội suy tuyến tính.
- **Nhiệt dung không đổi.** Chu trình Brayton coi không khí có $\gamma = 1{,}4$ ở mọi nhiệt độ. Nhiệt dung của không khí thật tăng theo nhiệt độ (T1, @fig:cal-gas-heat-capacities), và khí cháy cũng không phải là không khí.
- **Một vòng kín.** Một tuabin khí thật hút không khí mới vào và thải khí thải ra. Mô hình thay cả hai bằng một dòng nhiệt ở áp suất không đổi.
- **Ngọn lửa.** Ngọn lửa của Mục 1 đốt cacbon tinh khiết, không mất nhiệt, và khí của nó không bị phân li. Than thật chứa hiđro, nước và tro, và một ngọn lửa thật truyền nhiệt cho các thành lò ngay khi đang cháy. Nhiệt độ trung bình $\qty{946}{K}$ coi nhiệt dung của khí là không đổi, nhưng thực ra nó tăng theo nhiệt độ.
- **Động cơ thuận nghịch trong.** Mô hình của Curzon và Ahlborn coi các dòng nhiệt tỉ lệ với các hiệu nhiệt độ, và không có mất mát nào khác. Nó cho một ước đoán khá tốt cho một nhà máy, chứ không phải một cận.
- **Một đội nhà máy.** Tỉ số của Việt Nam trộn một lượng nhiệt không tính nước trong khói với một lượng điện có tính cả phần tự dùng của các nhà máy.

## Ứng dụng ngày nay

- **Bảng hơi nước.** Mọi thiết kế lò hơi, tuabin hay bình ngưng đều bắt đầu từ chính các bảng của nước như trong @tbl:pwp-states.
- **Nhà máy than.** Một nhà máy than mới được đánh giá theo hơi nước của nó. Cơ quan Năng lượng Quốc tế khuyến nghị mọi tổ máy mới trên $\qty{300}{MW}$ dùng hơi ít nhất là siêu tới hạn, vì phần lợi trong @tbl:pwp-improve [@iea2012hele, p. 5].
- **Tuabin khí.** Tuabin khí chạy các nhà máy điện, và cũng chu trình Brayton ấy chạy động cơ của máy bay. Các nhà chế tạo công bố tỉ số áp suất, hiệu suất và khí thải, như trong @sec:pwp-brayton.
- **Dữ liệu nhà máy.** Các đơn vị vận hành và cơ quan quản lí theo dõi hiệu suất của từng tổ máy từ nhiên liệu nó đốt và lượng điện nó phát lên lưới. Mục 6 làm việc với những dữ liệu như vậy.

## Thảo luận

1. Một người bạn nói rằng tháp làm mát của một nhà máy điện lãng phí khoảng một nửa nhiên liệu vì thiết kế kém. Hãy trả lời bằng @fig:pwp-opening và T1, @eq:eng-limit.
2. Hãy thảo luận vì sao ngọn lửa của một nhà máy than đạt khoảng $\qty{2160}{K}$, vậy mà hơi nước vẫn ở dưới $\qty{900}{K}$.
3. Hiệu suất Curzon-Ahlborn thấp hơn hiệu suất Carnot. Hãy thảo luận vì sao một công ti bán điện có thể muốn chạy gần hiệu suất thứ nhất hơn.
4. Hãy thảo luận vì sao chu trình Rankine nén nước ở thể lỏng, và điều gì sẽ xảy ra nếu máy bơm hút vào hơi ẩm.
5. Hãy thảo luận vì sao hiệu suất của chu trình Brayton lí tưởng không phụ thuộc vào nhiệt độ cao nhất, vậy mà các nhà chế tạo tuabin khí vẫn đẩy nhiệt độ ấy lên.
6. Hai nhà máy công bố 38 phần trăm và 40 phần trăm. Hãy thảo luận xem bạn cần biết những gì trước khi gọi một nhà máy là tốt hơn.

Chỉ cho một người bạn: hãy bơm lốp xe đạp bằng một chiếc bơm tay rồi sờ vào đầu bơm. Giải thích vì sao nó ấm lên, và điều này nói gì về máy nén của một tuabin khí.

## Đi tiếp đến đâu

Một nhà máy hơi nước bị giữ dưới giới hạn Carnot của hơi nước của nó vì nhiệt độ trung bình thấp mà nó nhận nhiệt. Hơi nóng hơn, quá nhiệt trung gian và hơi siêu tới hạn nâng nhiệt độ trung bình ấy lên. Một tuabin khí nhận nhiệt ở nhiệt độ cao hơn nhiều, nhưng lại thải khí ở khoảng $\qty{600}{°C}$. Mục 4 ghép hai loại với nhau, và Mục 5 theo dấu phần nhiệt mà cả hai trao cho nước làm mát và dòng sông.
