---
title: Trọng lượng và trọng lượng biểu kiến
source: content/S14-motion-and-newtons-laws/09-weight/index.md
source_hash: "14344bc1"
translator: agent
reviewed_by: ""
---

::: figure fig:wgt-opening {fig=s14-09-opening width=1}
Người đứng trên cân sức khỏe trong thang máy. (a) Thang máy bắt đầu đi lên. (b) Thang máy đi lên với tốc độ đều. (c) Thang máy chậm dần để dừng ở một tầng. Mũi tên mảnh bên cạnh thang máy là gia tốc của nó. Hãy nhìn số chỉ của cân ở từng hình.
:::

Hãy đứng trên cân sức khỏe trong thang máy và đi lên. Khi thang máy bắt đầu chạy, con số trên cân tăng lên, và bạn thấy mình nặng hơn. Ở @fig:wgt-opening, cân dưới chân người \qty{60}{kg} chỉ \qty{67.3}{kg} khi thang máy bắt đầu đi lên. Khi thang máy đi lên với tốc độ đều, cân chỉ \qty{60.0}{kg}. Khi thang máy chậm dần để dừng, cân chỉ \qty{52.7}{kg}. Khối lượng của cô không đổi, và lực hút của Trái Đất lên cô cũng không đổi. Vậy cân đo cái gì?

Chương này trả lời bằng ba định luật chuyển động. Chương bắt đầu với lực hút của Trái Đất lên vật, tức trọng lượng của vật. Sau đó chương xét lực đẩy của sàn nhà hay mặt bàn, gọi là phản lực pháp tuyến. Cân đo lực đẩy này, không đo trọng lượng và cũng không đo khối lượng. Định luật 2 cho lực đẩy này trong thang máy nhanh dần hay chậm dần, và trong thang máy đang rơi. Cuối chương là bài thực hành trong đó điện thoại ghi lại một chuyến đi thang máy.

::: note {for=teachers}
Mục tiêu: cân chỉ phản lực pháp tuyến, và định luật 2 quyết định phản lực pháp tuyến. Học sinh thường mang tới ba ý sai: mặt bàn đứng yên thì không đẩy được; bề mặt luôn đẩy bằng trọng lượng; trên quỹ đạo không có lực hấp dẫn. Cách giúp: dùng phép so sánh bắc cầu của Clement [@clement1993]. Bắt đầu từ quyển sách đặt trên lò xo, ai cũng đồng ý là lò xo đẩy lên. Tiếp theo là quyển sách trên tấm ván dẻo, cuối cùng là quyển sách trên mặt bàn. Mỗi bước giống bước trước, và mặt bàn trở thành lò xo cứng. Hãy cho học sinh làm phần Dự đoán ngay trong bài đầu, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Giữ câu trả lời của cả lớp trên bảng cho tới @sec:wgt-lifts.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm trọng lượng $F_g = m g$ của vật trên Trái Đất, trên Mặt Trăng và trên Sao Hỏa, và hiểu $g$ là lực tác dụng lên mỗi kilôgam;
- nói $g$ thay đổi thế nào trên bề mặt Trái Đất, và thay đổi bao nhiêu;
- giải thích phản lực pháp tuyến là lực đẩy của bề mặt bị ép lõm xuống một chút;
- tìm phản lực pháp tuyến bằng định luật 2, và dùng ví dụ chứng tỏ nó không phải lúc nào cũng bằng trọng lượng;
- nói rằng cân chỉ phản lực pháp tuyến, và tìm số chỉ của cân trong thang máy nhanh dần, chuyển động đều hay chậm dần;
- giải thích trạng thái không trọng lượng khi rơi tự do và khi bay trên quỹ đạo;
- đo trọng lượng biểu kiến của người trong thang máy bằng điện thoại.

## Bạn đã sẵn sàng chưa?

Chương này dùng sự rơi tự do ở Chương 4 và hợp lực ở Chương 6. Chương cũng dùng định luật 2 ở Chương 7, cùng các cặp lực và giản đồ lực ở Chương 8. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:wgt-ready
1. Hòn đá rơi, không có không khí làm nó chậm lại. Gia tốc của hòn đá có độ lớn và hướng thế nào? (@sec:ffa-g)
2. Quyển sách nằm yên trên mặt bàn. Hợp lực tác dụng lên quyển sách bằng bao nhiêu? (@sec:inr-equilibrium)
3. Cái hộp \qty{2.0}{kg} có gia tốc \qty{1.5}{m/s^2} hướng lên. Tìm hợp lực tác dụng lên cái hộp. (@sec:snd-law)
4. Quyển sách nằm trên mặt bàn. Kể tên lực cùng cặp với lực đẩy của mặt bàn lên quyển sách. Lực đó tác dụng lên vật nào? (@sec:trd-interactions)
5. Cái đèn treo đứng yên trên sợi dây. Vẽ giản đồ lực của cái đèn. (@sec:trd-fbd)
:::

## Dự đoán

Bạn đứng trên cân sức khỏe trong thang máy ở tầng trệt, và cân chỉ khối lượng của bạn. Thang máy bắt đầu đi lên, đi lên với tốc độ đều, rồi dừng ở tầng trên cùng. Hãy phác đồ thị số chỉ của cân theo thời gian trên các trục giống như ở @fig:wgt-predict. Ở mỗi phần của chuyến đi, số chỉ lớn hơn, bằng hay nhỏ hơn số chỉ khi đứng yên? @sec:wgt-lifts cho câu trả lời.

::: figure fig:wgt-predict {fig=s14-09-predict width=0.9}
Các trục cho phần Dự đoán. Đường nét đứt là số chỉ của cân khi thang máy đứng yên. Hãy phác số chỉ ở cả ba phần của chuyến đi.
:::
