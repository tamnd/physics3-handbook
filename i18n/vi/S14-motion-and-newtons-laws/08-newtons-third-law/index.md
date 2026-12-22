---
title: Định luật 3 Newton và giản đồ lực
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:trd-opening {fig=s14-08-opening width=1}
Một người đi bộ, và bàn chân phía sau đẩy lên mặt đất. (a) Vòng tròn nét đứt đánh dấu bàn chân phía sau. (b) Bàn chân và phần mặt đất trong vòng tròn, được vẽ to hơn và tách rời nhau. Hãy nhìn hai mũi tên: mỗi mũi tên tác dụng lên một vật khác nhau, và chúng có cùng độ dài.
:::

Hãy đứng yên, rồi bước một bước về phía trước. Cơ thể bạn đang đứng yên và bây giờ nó chuyển động, nên một lực hướng về phía trước đã tác dụng lên nó (@law:snd-second-law). Lực này từ đâu tới? Bàn chân bạn đẩy mặt đất về phía sau, nhưng lực đẩy của bàn chân lên mặt đất không tác dụng lên bạn. Câu trả lời ở @fig:trd-opening: trong khi bàn chân bạn đẩy mặt đất về phía sau, mặt đất đẩy bàn chân bạn về phía trước. Lực đẩy về phía trước của mặt đất là lực làm bạn chuyển động.

Định luật 1 của Chương 6 và định luật 2 của Chương 7 nói về một vật và các lực tác dụng lên nó. Chương này hỏi một lực từ đâu tới. Mỗi lực là một sự đẩy hoặc một sự kéo của một vật lên một vật khác, và vật thứ hai luôn đẩy hoặc kéo ngược lại. Câu hỏi của chương này là: hai lực của một cặp như vậy liên hệ với nhau thế nào? Câu trả lời là định luật 3 Newton. Cùng với nó là một công cụ mà bạn sẽ dùng trong mọi chương sau: giản đồ lực, hình vẽ cho thấy một vật và tất cả các lực tác dụng lên nó. Cuối chương là một bài thực hành trong đó hai lực kế kéo nhau.

::: note {for=teachers}
Mục tiêu: một lực là một nửa của một tương tác giữa hai vật. Những ý mà học sinh mang tới: vật lớn hơn, nhanh hơn hoặc chủ động hơn thì đẩy mạnh hơn. Trong Force Concept Inventory, một bài kiểm tra khái niệm lực, nhiều học sinh trả lời rằng trong một vụ va chạm một chiếc xe tải nặng tác dụng lên một chiếc ô tô nhỏ một lực lớn hơn [@hestenes1992]. Nhiều em cũng coi trọng lượng của một quyển sách và lực đẩy của mặt bàn là một cặp lực của định luật 3. Cách giúp: ngay từ bài học đầu tiên, hãy gọi tên mỗi lực là lực "của A lên B", với hai vật. Khi đó một cặp lực của định luật 3 rất dễ tìm: nó có cùng hai tên theo thứ tự ngược lại. Hãy cho học sinh làm phần Dự đoán trước @sec:trd-third-law, và giữ các câu trả lời của cả lớp trên bảng.
:::

## Mục tiêu

Sau chương này bạn có thể:

- mô tả một lực là một nửa của một tương tác giữa hai vật, và gọi tên mỗi lực là lực "của A lên B";
- phát biểu định luật 3 Newton cùng với các điều kiện của nó, và tìm lực cùng cặp với một lực bất kì;
- giải thích vì sao hai lực của một cặp không triệt tiêu nhau;
- vẽ giản đồ lực của một vật, với mọi lực tác dụng lên nó và không có lực nào mà nó tác dụng;
- chọn một hệ gồm một hoặc nhiều vật, và chia các lực thành nội lực và ngoại lực;
- dùng định luật 2 cho một hệ và cho từng phần của nó, để tìm một gia tốc và một lực giữa hai vật.

## Bạn đã sẵn sàng chưa?

Chương này dùng hợp lực và trạng thái cân bằng của Chương 6, và định luật 2 cùng với phương pháp của nó ở Chương 7. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:trd-ready
1. Hai học sinh kéo một chiếc xe trượt tuyết. Một bạn kéo với \qty{30}{N} về phía đông, và bạn kia với \qty{20}{N} về phía tây. Tìm hợp lực tác dụng lên xe trượt tuyết. (@sec:inr-force)
2. Một cái đèn treo đứng yên trên một sợi dây. Hợp lực tác dụng lên cái đèn là bao nhiêu? Hãy giải thích. (@sec:inr-equilibrium)
3. Một hợp lực \qty{12}{N} tác dụng lên một xe đẩy \qty{4.0}{kg}. Tìm gia tốc của xe đẩy. (@sec:snd-law)
4. Cùng một hợp lực tác dụng lên một xe đẩy \qty{2.0}{kg} và lên một xe đẩy \qty{6.0}{kg}. Xe đẩy nào có gia tốc lớn hơn, và lớn hơn bao nhiêu lần? (@sec:snd-mass)
5. Hãy kể tên năm bước của phương pháp ở Chương 7 cho một bài toán với định luật 2. (@sec:snd-method)
:::

## Dự đoán

Một chiếc xe tải chạy trên đường với tốc độ cao, và một con ruồi đang lơ lửng trong không khí ở phía trước nó, @fig:trd-predict. Con ruồi đập vào kính chắn gió. Trong cú va chạm, xe tải đẩy con ruồi và con ruồi đẩy xe tải. Lực đẩy nào lớn hơn: lực đẩy của xe tải lên con ruồi, hay lực đẩy của con ruồi lên xe tải? Hay chúng bằng nhau? Hãy viết ra câu trả lời của bạn và một lí do. @sec:trd-third-law cho câu trả lời.

::: figure fig:trd-predict {fig=s14-08-predict width=0.9}
Một chiếc xe tải chạy về phía một con ruồi đang lơ lửng trong không khí. Không theo tỉ lệ. Trong cú va chạm, lực nào lớn hơn: lực của xe tải lên con ruồi, hay lực của con ruồi lên xe tải?
:::
