---
title: Lượng tử hoá không gian
source: content/Q1-modern-physics/10-space-quantization/index.md
source_hash: "27de9181"
translator: agent
reviewed_by: ""
---

::: figure fig:stg-opening {fig=q1-10-opening width=1}
Vết của một chùm nguyên tử bạc sau khi đi qua nam châm, phác hoạ đúng tỉ lệ theo các số liệu của Gerlach và Stern [@gerlach1922]. (a) Điều vật lí cổ điển chờ đợi: các nguyên tử trải thành một dải, dày nhất ở giữa. (b) Điều tấm kính cho thấy vào tháng Hai năm 1922: hai dải, giữa chúng không có nguyên tử nào, cách nhau $\qty{0.20}{mm}$ ở chỗ giữa. Dải trên là dải bị kéo về phía lưỡi dao của nam châm.
:::

Ngày 8 tháng Hai năm 1922, từ Frankfurt, Walther Gerlach gửi cho Niels Bohr một tấm bưu thiếp. Mặt sau có hai tấm ảnh nhỏ chụp một lớp bạc bám, một tấm làm khi không có từ trường và một tấm khi có từ trường [@toennies2011]. Ở tấm thứ hai, đường bạc mảnh đã tách thành hai dải, @fig:stg-opening. Gerlach viết rằng ông và Otto Stern chúc mừng Bohr vì lí thuyết của ông đã được xác nhận.

Chương này hỏi vì sao một chùm nguyên tử bạc đi qua nam châm lại tách thành đúng hai chùm, và điều đó cho ta biết gì về nguyên tử.

Mỗi nguyên tử bạc là một nam châm nhỏ, và nam châm đặt trong một từ trường thay đổi theo vị trí thì chịu một lực. Nếu các nguyên tử hướng lung tung, lực ấy sẽ trải chùm thành một dải rộng. Thực tế mỗi nguyên tử chỉ đi theo một trong hai đường. Hướng của nam châm nguyên tử bị lượng tử hoá, như năng lượng của nó ở Chương 8. Gerlach và Stern hiểu kết quả của mình qua các quỹ đạo của Bohr. Ba năm sau, người ta nhận ra nó cho thấy một điều khác: electron mang một mômen động lượng và một nam châm riêng, gọi là spin.

Mục 1 cho thấy vì sao electron quay quanh hạt nhân là một nam châm, và tìm đơn vị tự nhiên của các nam châm nguyên tử (@sec:stg-atomic-magnets). Mục 2 tìm lực tác dụng lên một nam châm nhỏ trong từ trường không đều, và vết mà một chùm cổ điển phải để lại (@sec:stg-gradient). Mục 3 dựng lại thí nghiệm năm 1922 từ các số liệu của nó và kiểm tra độ lớn của độ tách (@sec:stg-experiment). Mục 4 giải thích vì sao bạc cho hai vết chứ không cho một số lẻ vết (@sec:stg-spin). Mục 5 đặt các bộ lọc nối tiếp nhau và tìm tỉ lệ nguyên tử đi qua (@sec:stg-filters). Mục 6 đọc ra cùng sự lượng tử hoá ấy từ sự tách các vạch phổ và đo từ trường trên Mặt Trời (@sec:stg-zeeman). Trong bài thực hành ở Mục 7, một chiếc cân nhà bếp cân lực của gradient từ trường lên một nam châm (@lab:stg-magnet-gradient). Mục 8 gom lại sáu ý tưởng sai (@sec:stg-misconceptions).

## Mục tiêu

- Suy ra mômen từ của một điện tích chuyển động trên quỹ đạo từ mômen động lượng của nó.
- Tính magneton Bohr theo jun trên tesla và theo electronvôn trên tesla.
- So sánh năng lượng của một nam châm nguyên tử trong từ trường với năng lượng nhiệt, và tìm tốc độ tuế sai của mômen.
- Tìm lực tác dụng lên mômen từ trong một gradient từ trường, và giải thích vì sao từ trường đều không gây ra lực.
- Dự đoán vết của một chùm cổ điển gồm các nguyên tử định hướng ngẫu nhiên.
- Mô tả thiết bị của Gerlach và Stern.
- Tính độ tách trên tấm kính từ gradient từ trường, chiều dài nam châm và nhiệt độ lò.
- Tìm mômen từ của bạc từ vết năm 1922, và chỉ ra những đại lượng chưa biết nào giới hạn kết quả.
- Giải thích sự lượng tử hoá không gian bằng số lượng tử từ, và vì sao nó dự đoán một số lẻ vết cho mômen quỹ đạo.
- Giải thích hai vết của bạc bằng spin của electron và thừa số g của nó.
- Dùng các bộ lọc Stern-Gerlach nối tiếp để dự đoán tỉ lệ nguyên tử đi qua, như bước đầu làm quen với trạng thái lượng tử.
- Tính độ tách Zeeman thường, và dùng nó để tìm $e/m$ và từ trường của một vết đen Mặt Trời.
- Đo mômen từ của một nam châm từ lực trong gradient từ trường, và tìm mômen từ của một nguyên tử trong nó.

## Kiến thức cần có

Từ E1, bạn cần mômen từ của một vòng dòng điện, cùng mômen lực và năng lượng của nó trong từ trường (@sec:mag-torque). Từ M1, bạn cần mômen động lượng (@sec:angular-momentum-of-a-particle) và chuyển động tuế sai (@sec:precession). Từ Chương 8, bạn cần các quỹ đạo của Bohr và mômen động lượng lượng tử hoá (@sec:bhr-bohr-model), và từ Chương 2, electronvôn (@sec:fst-units). Phần toán là gradient và hình chiếu của một vectơ lên một trục (math3:N2; math3:A1, Chương 1).

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời. Bạn sẽ kiểm tra chúng trong chương.

1. Một kim la bàn nhỏ nằm trong từ trường đều. Từ trường đẩy kim đi, hay chỉ làm nó quay?
2. Các nguyên tử bạc bay qua nam châm với mômen hướng ngẫu nhiên. Vết trên tấm kính trông thế nào?
3. Mômen có thể xoay theo từ trường không, nếu mỗi nguyên tử bay qua nam châm trong chưa tới một phần vạn giây?
4. Nếu hướng của quỹ đạo chỉ có $2l + 1$ cách đặt, một chùm có thể cho bao nhiêu vết? Nó có thể cho hai vết không?
