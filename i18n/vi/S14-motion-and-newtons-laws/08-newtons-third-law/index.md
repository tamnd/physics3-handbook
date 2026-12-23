---
title: Định luật 3 Newton và giản đồ lực
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/index.md
source_hash: "34ce4805"
translator: agent
reviewed_by: ""
---

::: figure fig:trd-opening {fig=s14-08-opening width=1}
Người đi bộ, bàn chân sau đẩy lên mặt đất. (a) Vòng tròn nét đứt đánh dấu bàn chân sau. (b) Bàn chân và phần mặt đất trong vòng tròn, vẽ to hơn và tách rời nhau. Hãy nhìn hai mũi tên: mỗi mũi tên tác dụng lên một vật khác nhau, và chúng dài bằng nhau.
:::

Hãy đứng yên, rồi bước một bước về phía trước. Cơ thể bạn đang đứng yên mà giờ chuyển động, nên đã có lực hướng về phía trước tác dụng lên nó (@law:snd-second-law). Lực này từ đâu ra? Chân bạn đẩy mặt đất về phía sau, nhưng lực đẩy của chân lên mặt đất không tác dụng lên bạn. Câu trả lời nằm ở @fig:trd-opening: khi bàn chân đẩy mặt đất về phía sau, mặt đất đẩy bàn chân về phía trước. Chính lực đẩy về phía trước của mặt đất làm bạn chuyển động.

Định luật 1 ở Chương 6 và định luật 2 ở Chương 7 nói về một vật và các lực tác dụng lên nó. Nhưng lực nào cũng là sự đẩy hoặc kéo của vật này lên vật khác, và vật thứ hai luôn đẩy hoặc kéo lại. Hai lực trong cặp như thế liên hệ với nhau ra sao? Định luật 3 Newton trả lời câu hỏi này. Đi kèm với nó là công cụ bạn sẽ dùng ở mọi chương sau: giản đồ lực. Giản đồ lực vẽ một vật cùng mọi lực tác dụng lên vật đó. Cuối chương là bài thực hành trong đó hai lực kế kéo nhau.

::: note {for=teachers}
Mục tiêu: lực là một nửa của tương tác giữa hai vật. Ý nghĩ học sinh thường mang tới: vật lớn hơn, nhanh hơn hay chủ động hơn thì đẩy mạnh hơn. Trong Force Concept Inventory, một bài kiểm tra khái niệm lực, nhiều học sinh trả lời rằng khi va chạm, xe tải nặng tác dụng lên ô tô nhỏ lực lớn hơn [@hestenes1992]. Nhiều em cũng coi trọng lượng quyển sách và lực đẩy của mặt bàn là một cặp lực theo định luật 3. Cách giúp: ngay từ bài đầu, gọi tên mọi lực là lực "của A lên B", có đủ hai vật. Khi đó cặp lực theo định luật 3 rất dễ tìm: đó là hai tên ấy đổi thứ tự. Hãy cho học sinh làm phần Dự đoán trước @sec:trd-third-law, và ghi câu trả lời của cả lớp lên bảng.
:::

## Mục tiêu

Sau chương này bạn có thể:

- mô tả lực là một nửa của tương tác giữa hai vật, và gọi tên mỗi lực là lực "của A lên B";
- phát biểu định luật 3 Newton kèm các điều kiện, và tìm lực cùng cặp với một lực bất kì;
- giải thích vì sao hai lực trong một cặp không triệt tiêu nhau;
- vẽ giản đồ lực của một vật, có mọi lực tác dụng lên vật và không có lực nào do vật tác dụng;
- chọn hệ gồm một hay nhiều vật, và chia các lực thành nội lực và ngoại lực;
- áp dụng định luật 2 cho cả hệ và cho từng phần của hệ, để tìm gia tốc và lực giữa hai vật.

## Bạn đã sẵn sàng chưa?

Chương này dùng hợp lực và trạng thái cân bằng ở Chương 6, cùng định luật 2 và phương pháp giải ở Chương 7. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:trd-ready
1. Hai học sinh kéo xe trượt tuyết. Một bạn kéo với \qty{30}{N} về phía đông, bạn kia với \qty{20}{N} về phía tây. Tìm hợp lực tác dụng lên xe trượt tuyết. (@sec:inr-force)
2. Cái đèn treo đứng yên trên sợi dây. Hợp lực tác dụng lên cái đèn bằng bao nhiêu? Hãy giải thích. (@sec:inr-equilibrium)
3. Hợp lực \qty{12}{N} tác dụng lên xe đẩy \qty{4.0}{kg}. Tìm gia tốc của xe đẩy. (@sec:snd-law)
4. Cùng một hợp lực tác dụng lên xe đẩy \qty{2.0}{kg} và lên xe đẩy \qty{6.0}{kg}. Xe nào có gia tốc lớn hơn, và lớn hơn bao nhiêu lần? (@sec:snd-mass)
5. Kể tên năm bước của phương pháp ở Chương 7 cho bài toán dùng định luật 2. (@sec:snd-method)
:::

## Dự đoán

Xe tải chạy rất nhanh trên đường, và một con ruồi đang lơ lửng trong không khí phía trước xe, @fig:trd-predict. Con ruồi đập vào kính chắn gió. Trong cú va chạm, xe tải đẩy con ruồi và con ruồi đẩy xe tải. Lực đẩy nào lớn hơn: lực đẩy của xe tải lên con ruồi, hay lực đẩy của con ruồi lên xe tải? Hay hai lực bằng nhau? Hãy viết câu trả lời của bạn kèm một lí do. @sec:trd-third-law cho câu trả lời.

::: figure fig:trd-predict {fig=s14-08-predict width=0.9}
Xe tải chạy về phía con ruồi đang lơ lửng trong không khí. Không theo tỉ lệ. Trong cú va chạm, lực nào lớn hơn: lực của xe tải lên con ruồi, hay lực của con ruồi lên xe tải?
:::
