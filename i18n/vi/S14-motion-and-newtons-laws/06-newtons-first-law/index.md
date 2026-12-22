---
title: Định luật 1 Newton
source: content/S14-motion-and-newtons-laws/06-newtons-first-law/index.md
source_hash: "6b69bfed"
translator: agent
reviewed_by: ""
---

::: figure fig:inr-bus-opening {fig=s14-06-opening width=1}
Một chiếc xe buýt phanh trên một con đường bằng phẳng, và những hành khách đang đứng chúi người về phía trước. Hãy nhìn hai trục: trục $x$ gắn với mặt đường, và trục $x'$ gắn với xe buýt. Mũi tên rỗng là vận tốc của xe buýt so với mặt đường.
:::

Bạn đứng trong một chiếc xe buýt và không bám vào đâu cả. Người lái xe phanh gấp, và bạn bị chúi về phía trước, @fig:inr-bus-opening. Bạn cảm thấy như có một thứ gì đó đẩy bạn về phía đầu xe. Nhưng không có gì ở phía trước kéo bạn, và không có gì ở phía sau đẩy bạn.

Câu hỏi của chương này là: vì sao hành khách bị chúi về phía trước khi xe buýt phanh? Để trả lời, bạn cần các lực, và một quy tắc nối các lực với những thay đổi của chuyển động. Chương này cộng các lực như những vectơ và tìm hợp lực tác dụng lên một vật. Chương đi theo Galileo, người đã làm cho lực ma sát ngày càng nhỏ hơn, tới định luật 1 Newton. Chương hỏi định luật này đúng trong những hệ quy chiếu nào. Sau đó chương xét những vật mà các lực tác dụng lên chúng triệt tiêu nhau. Cuối chương, bạn đẩy một chiếc xe đẩy trên ba mặt khác nhau và đo xem nó chậm lại nhanh đến mức nào.

::: note {for=teachers}
Mục tiêu: không có hợp lực thì không có thay đổi của vận tốc. Những ý mà học sinh mang tới: chuyển động cần một lực theo hướng của nó. Ý này còn tồn tại sau một khóa học vật lí đầu tiên, và Force Concept Inventory (FCI), một bài kiểm tra khái niệm lực, đo được nó [@hestenes1992]. Cách giúp: cho học sinh làm FCI trước chương này. Hãy làm bài thực hành về chuyển động theo quán tính ở @sec:inr-coasting-lab như một thí nghiệm biểu diễn tương tác: mỗi học sinh viết ra một dự đoán, thảo luận với bạn bên cạnh, và sau đó cả lớp xem kết quả [@sokoloff1997].
:::

## Mục tiêu

Sau chương này bạn có thể:

- nêu hợp lực tác dụng lên một vật là tổng vectơ của các lực tác dụng lên nó, trên một đường thẳng với các dấu, hoặc bằng một hình vẽ theo tỉ lệ;
- phát biểu định luật 1 Newton cùng với điều kiện của nó: trong một hệ quy chiếu quán tính, một vật có hợp lực tác dụng lên nó bằng không thì giữ nguyên vận tốc của nó;
- giải thích sự chúi người trong xe buýt từ hệ quy chiếu gắn với mặt đường, và nói vì sao xe buýt không phải là một hệ quy chiếu quán tính khi nó phanh;
- phân biệt một vật ở trạng thái cân bằng với một vật không có lực nào tác dụng lên nó, và tìm lực còn thiếu tác dụng lên một vật chuyển động với vận tốc không đổi.

## Bạn đã sẵn sàng chưa?

Chương này dùng vectơ, định lí Pythagoras, và vận tốc và gia tốc của Chương 2 và Chương 3. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:inr-ready
1. Một con mèo đi \qty{5}{m} về phía đông rồi \qty{2}{m} về phía tây. Tìm quãng đường nó đi được và độ dịch chuyển của nó. (@sec:tdm-vectors)
2. Trên giấy kẻ ô, $\mathbf{A}$ là 2 ô về phía đông và $\mathbf{B}$ là 2 ô về phía bắc. Vẽ $\mathbf{B}$ từ đầu của $\mathbf{A}$, và vẽ tổng $\mathbf{A} + \mathbf{B}$. (@sec:tdm-vectors)
3. Một vectơ có các thành phần 6 ô về phía đông và 8 ô về phía bắc. Tìm độ lớn của nó. (@sec:tdm-pythagoras)
4. Một đoàn tàu chuyển động với tốc độ đều \qty{20}{m/s} dọc theo một đường ray thẳng. Một hành khách ngồi trong tàu. Vận tốc của hành khách so với đoàn tàu là bao nhiêu, và so với mặt đất là bao nhiêu? (@sec:vel-relative)
5. Một người đi xe đạp chậm lại từ \qty{8.0}{m/s} xuống \qty{2.0}{m/s} trong \qty{3.0}{s}. Tìm gia tốc của bạn ấy, cùng với dấu của nó. (@sec:acc-changing-velocity)
:::

## Dự đoán

Dùng một cây gậy đánh một cái đĩa khúc côn cầu để nó trượt trên mặt một cái hồ đóng băng, @fig:inr-predict. Sau đó, không ai chạm vào nó nữa. Cái đĩa có chậm lại và dừng không? Nó có đi mãi mãi không? Điều gì sẽ làm nó đi mãi mãi? Hãy viết ra các câu trả lời của bạn và một lí do trước khi đọc tiếp. @sec:inr-inertia cho câu trả lời.

::: figure fig:inr-predict {fig=s14-06-predict width=0.9}
Cây gậy đã rời khỏi cái đĩa, và cái đĩa tiếp tục trượt trên mặt băng. Điều gì xảy ra với nó tiếp theo, khi không ai đẩy nó?
:::
