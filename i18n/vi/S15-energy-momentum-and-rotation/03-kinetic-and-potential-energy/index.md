---
title: Động năng và thế năng
source: content/S15-energy-momentum-and-rotation/03-kinetic-and-potential-energy/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:kpe-opening {fig=s15-03-opening width=1}
Quả bóng được thả từ trạng thái đứng yên ở độ cao \qty{2.0}{m} so với sàn, bên cạnh hai thước mét dựng nối tiếp nhau. (a) Quả bóng ở bảy thời điểm cách nhau \qty{0.1}{s}. (b) Động năng của quả bóng ở mỗi thời điểm, vẽ thành cột. Hãy so sánh mỗi cột với quãng đường quả bóng đã rơi tới lúc đó.
:::

Thả quả bóng quần vợt từ trạng thái đứng yên ở độ cao \qty{2.0}{m} so với sàn, bên cạnh hai thước mét dựng nối tiếp nhau, @fig:kpe-opening. Điện thoại quay lại lần rơi, và bảy khung hình cách nhau \qty{0.1}{s} cho thấy quả bóng trên đường rơi xuống. Trong \qty{0.1}{s} đầu tiên, quả bóng rơi chưa tới \qty{5}{cm}, còn trong \qty{0.1}{s} cuối cùng nó rơi hơn \qty{50}{cm}. Trọng lực kéo quả bóng với cùng một lực suốt đường rơi, vậy mà tốc độ của quả bóng cứ tăng mãi. Sau khi rơi \qty{2.0}{m}, quả bóng chuyển động nhanh tới mức nào?

Chương này trả lời bằng năng lượng. Chương 2 đã tìm công mà lực thực hiện lên vật. Ở đây công đó đi vào một kho, động năng của vật đang chuyển động, và động năng tăng theo bình phương tốc độ. Các cột ở @fig:kpe-opening tăng tỉ lệ thuận với quãng đường đã rơi, vì trọng lực thực hiện lên quả bóng công bằng $m g$ nhân quãng đường đó. Tiếp theo là quãng đường phanh, năng lượng của vật được nâng lên cao và năng lượng của lò xo. Biểu đồ cột năng lượng cho thấy toàn bộ một quá trình chỉ trong một cái nhìn. Trong bài thực hành, bạn quay video quả bóng rơi và tìm các năng lượng của nó qua từng khung hình. Chương 4 ghép các mảnh lại với nhau trong định luật bảo toàn năng lượng.

::: note {for=teachers}
Mục tiêu: động năng và thế năng là các kho, và công của lực làm đầy hoặc làm vơi chúng. Mỗi năng lượng thuộc về một vật hay một hệ được nêu tên, và được đo bằng jun. Học sinh mang tới hai ý từ lời nói hằng ngày. Ý thứ nhất: năng lượng là một chất mà vật sở hữu rồi dùng dần hết. Ý thứ hai: năng lượng là một loại lực. Cách giúp: bắt đầu mỗi quá trình bằng biểu đồ cột của các kho trước và sau, chưa có số [@vanheuvelen2001]. Chỉ thêm số khi các cột đã đúng. Hãy yêu cầu dự đoán bằng văn bản trước mỗi ví dụ mẫu [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm động năng của vật đang chuyển động, và dùng định lí động năng;
- giải thích bằng năng lượng vì sao quãng đường phanh tăng theo bình phương tốc độ;
- tìm thế năng trọng trường của vật ở trên một mức đã nêu, và độ biến thiên thế năng;
- tìm thế năng đàn hồi của lò xo bị kéo giãn hoặc bị nén;
- vẽ biểu đồ cột năng lượng cho vật rơi, vật bị ném lên và lò xo;
- tìm các năng lượng của quả bóng rơi từ video, qua từng khung hình.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở Tập S14 hoặc ở Chương 2, và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:kpe-ready
1. Xe đẩy chuyển động với tốc độ \qty{2.0}{m/s} và tăng tốc đều \qty{1.5}{m/s^2} dọc theo đường ray thẳng. Tìm tốc độ của xe sau khi đi thêm \qty{3.0}{m}. (@sec:acc-equations)
2. Hợp lực \qty{12}{N} tác dụng lên vật \qty{3.0}{kg}. Tìm gia tốc của vật. (@sec:snd-law)
3. Lực đẩy không đổi \qty{25}{N} làm cái hộp dịch chuyển \qty{4.0}{m} theo hướng lực đẩy. Tìm công của lực đẩy. (@sec:wrk-force-and-distance)
4. Túi \qty{5.0}{kg} được nâng lên cao \qty{1.2}{m}. Tìm công của trọng lực lên túi. (@sec:wrk-net-work)
5. Lò xo có $k = \qty{200}{N/m}$ bị kéo giãn \qty{0.10}{m} từ chiều dài tự nhiên. Dùng diện tích dưới đồ thị lực theo độ giãn để tìm công thực hiện lên lò xo. (@sec:wrk-graphs)
:::

## Dự đoán

Hai quả bóng rơi từ trạng thái đứng yên, không có lực cản của không khí, @fig:kpe-predict. Một quả rơi \qty{2.0}{m}, quả kia rơi \qty{4.0}{m}, xa gấp đôi. Quả thứ hai có chạm sàn với tốc độ gấp đôi quả thứ nhất không? Hãy viết câu trả lời cùng lí do. Bạn sẽ tìm thấy đáp án ở @sec:kpe-kinetic-energy.

::: figure fig:kpe-predict {fig=s15-03-predict width=0.6}
Hai quả bóng được thả từ trạng thái đứng yên, một quả ở độ cao \qty{2.0}{m}, quả kia ở độ cao \qty{4.0}{m} so với sàn. Các mũi tên rỗng, ghi dấu chấm hỏi, là vận tốc của hai quả bóng khi tới sàn. Hãy dự đoán: vận tốc thứ hai có gấp đôi vận tốc thứ nhất không?
:::
