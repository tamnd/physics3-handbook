---
title: Lực xiên góc
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/index.md
source_hash: "8681ff11"
translator: agent
reviewed_by: ""
---

::: figure fig:fan-opening {fig=s15-01-opening width=1}
Em bé kéo bạn ngồi trên xe trượt tuyết bằng sợi dây đi lên tới bàn tay. Hãy nhìn điểm buộc dây vào xe trượt tuyết. Lực kéo hướng dọc theo sợi dây. Các mũi tên nét đứt cho thấy thành phần hướng về phía trước và thành phần hướng lên của nó.
:::

Em bé kéo bạn ngồi trên xe trượt tuyết đi qua mặt tuyết phẳng, @fig:fan-opening. Sợi dây đi lên từ đầu xe trượt tuyết tới bàn tay em bé, hợp với mặt tuyết góc \qty{30}{°}. Dây kéo dọc theo chính nó, nên sợi dây này vừa kéo về phía trước vừa kéo lên trên. Chỉ phần hướng về phía trước của lực kéo làm xe trượt đi trên mặt tuyết. Phần hướng lên nâng đầu xe lên một chút, nên xe ép xuống mặt tuyết nhẹ hơn. Bao nhiêu phần lực kéo làm xe trượt tuyết tiến về phía trước?

Chương này cho bạn các công cụ để trả lời. Trước hết, ba tỉ số của mặt dốc ở @sec:frc-slope-parts được đặt tên: sin, côsin và tang của một góc. Với chúng, bạn tách lực thành hai thành phần theo hai phương vuông góc với nhau. Bạn cũng ghép được hai thành phần trở lại thành một lực. Bạn cộng các lực theo thành phần, và viết điều kiện cân bằng của vật đứng yên theo từng phương. Sau đó bạn tách trọng lượng của khối vật trên mặt dốc. Bạn cũng tìm góc mà quyển sách trên tấm ván bắt đầu trượt. Cùng các công cụ ấy trả lời câu hỏi về xe trượt tuyết. Chúng còn cho biết quả bóng đá xiên góc bay xa bao nhiêu. Cuối chương là bài thực hành, trong đó điện thoại đặt trên tấm ván nghiêng đo \const{g}.

::: note {for=teachers}
Mục tiêu: lực xiên góc có hai tác dụng, mỗi tác dụng theo một trục, và hai thành phần của nó có thể thay thế nó. Học sinh thường mang tới hai ý sai. Các em vẽ các thành phần như những lực thêm vào và cộng chúng với chính lực đó. Thế là xe trượt tuyết như chịu ba lực kéo. Các em cũng đổi chỗ sin và côsin, nhất là trên mặt dốc. Ở đó thành phần dọc theo mặt dốc có vẻ cần cạnh dài hơn. Cách giúp: luôn vẽ các trục trước, và hỏi cạnh nào của tam giác nằm kề góc. Cho học sinh kiểm tra mỗi cặp thành phần bằng định lí Pythagoras: tổng bình phương của chúng bằng bình phương của lực. Hãy yêu cầu dự đoán trước mỗi ví dụ mẫu, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Force Concept Inventory [@hestenes1992] là một bài kiểm tra khái niệm lực. Bài này có các câu về đĩa đang trượt rồi bị đánh vuông góc với hướng chuyển động. Các câu này cho thấy cả lớp có xét được hai phương cùng lúc hay không.
:::

## Mục tiêu

Sau chương này bạn có thể:

- tìm sin, côsin và tang của một góc từ tam giác vuông, và tìm góc từ một tỉ số;
- tách lực thành các thành phần theo hai trục vuông góc với nhau, và ghép hai thành phần thành một lực;
- cộng các lực theo thành phần, và viết điều kiện cân bằng theo từng phương;
- tìm các thành phần của trọng lượng dọc theo mặt dốc và vuông góc với mặt dốc, và góc mà khối vật bắt đầu trượt;
- tìm lực kéo hướng về phía trước và phản lực pháp tuyến khi dây kéo xiên góc;
- tìm thời gian bay, độ cao cực đại và tầm xa của cú ném xiên góc, và nói được khi nào góc \qty{45}{°} cho tầm xa lớn nhất.

## Bạn đã sẵn sàng chưa?

Mỗi câu hỏi dưới đây kiểm tra một ý ở Tập S14 và nêu chỗ bạn đã gặp ý đó. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại chỗ được nêu.

::: check chk:fan-ready
1. Người đi bộ đi \qty{3.0}{km} về phía đông rồi \qty{4.0}{km} về phía bắc. Cô ấy cách điểm xuất phát bao xa? (@sec:tdm-pythagoras)
2. Tìm trọng lượng của xe trượt tuyết \qty{25}{kg}. (@sec:wgt-weight)
3. Bức tranh treo đứng yên trên tường. Hợp lực tác dụng lên bức tranh bằng bao nhiêu? (@sec:inr-equilibrium)
4. Tấm ván dài \qty{1.0}{m} có đầu trên cao \qty{0.60}{m} so với sàn. Phần nào của trọng lượng quyển sách trên tấm ván hướng dọc theo tấm ván? (@sec:frc-slope-parts)
5. Cái đèn trọng lượng \qty{12}{N} treo đứng yên dưới một sợi dây. Tìm lực căng của dây. (@sec:spr-tension)
:::

## Dự đoán

Lấy một lực kéo và vẽ nó hai lần từ cùng một điểm (@fig:fan-predict). Một lần nó hợp với mặt tuyết góc \qty{30}{°}, một lần nó nằm ngang dọc theo mặt tuyết. Góc \qty{30}{°} bằng một phần ba góc vuông, và một vạch đánh dấu một nửa lực kéo nằm ngang. Thành phần hướng về phía trước của lực kéo ở góc \qty{30}{°} lớn hơn hay nhỏ hơn một nửa lực kéo? Hãy viết câu trả lời và lí do, rồi tìm đáp án ở @sec:fan-components.

::: figure fig:fan-predict {fig=s15-01-predict width=0.6}
Một lực kéo được vẽ hai lần từ cùng một điểm: xiên góc so với mặt tuyết, và nằm ngang dọc theo mặt tuyết bằng nét đứt. Vạch đánh dấu một nửa lực kéo nằm ngang. Hãy dự đoán thành phần hướng về phía trước của lực kéo xiên kết thúc ở đâu: trước vạch hay sau vạch.
:::
