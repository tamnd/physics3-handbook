---
title: Lò xo, dây và vật liệu
source: content/S14-motion-and-newtons-laws/12-springs-and-materials/index.md
source_hash: "26a868fb"
translator: agent
reviewed_by: ""
---

::: figure fig:spr-opening {fig=s14-12-opening width=1}
Hai vật bị kéo căng. (a) Buồng thang máy treo vào dây cáp thép vắt qua một bánh xe dưới thanh dầm. (b) Dây đàn ghi-ta được kéo căng giữa chốt lên dây và ngựa đàn. Đoạn thẳng dưới cây đàn cho thấy các lực tác dụng lên dây đàn. Hãy nhìn các lực lên buồng thang máy và lên dây đàn: mỗi lực là một lực kéo dọc theo một đường thẳng.
:::

Buồng thang máy chở đầy người treo trên vài sợi dây cáp thép. Mỗi khi có người bước vào, các dây cáp giãn ra một chút, ít tới mức mắt không thấy được. Dây đàn ghi-ta được kéo căng với khoảng \qty{70}{N}. Vặn chốt lên dây làm dây đàn giãn thêm một chút và cho nốt nhạc cao hơn, @fig:spr-opening. Dây thừng, dây cáp, dây đàn và lò xo đều kéo được vì chúng bị kéo giãn. Dây thép giãn ra bao nhiêu, và giữ được vật nặng tới đâu?

Chương này bắt đầu với lò xo, vật đơn giản nhất có thể giãn ra. Tới một giới hạn, độ giãn của lò xo tăng tỉ lệ thuận với vật treo. Một con số, độ cứng, cho biết lò xo cứng tới mức nào. Bạn tìm số này từ hai vật treo. Bạn cũng ghép hai lò xo, nối đuôi nhau và đặt cạnh nhau. Sau đó bạn gặp lực căng của dây: lực kéo mà sợi dây bị kéo căng truyền từ đầu này sang đầu kia. Cuối cùng, bạn thấy vì sao dây kim loại dày giãn ít hơn dây mảnh cùng vật liệu. Ba đại lượng mới giúp bạn: ứng suất, biến dạng tỉ đối và suất Young. Cuối chương là bài thực hành với dây kim loại hay dây câu cá chịu vật treo.

::: note {for=teachers}
Mục tiêu: lò xo chỉ tuân theo định luật Hooke tới một giới hạn, và dây nhẹ có lực căng như nhau dọc theo chiều dài. Tính cứng của vật liệu không phụ thuộc vào hình dạng của vật, còn độ cứng của lò xo thì phụ thuộc. Học sinh thường mang tới hai ý sai. Ý thứ nhất: lực căng là "lực kéo ở đầu dây", nên nó phải lớn hơn ở gần đầu đang kéo. Ý thứ hai: lực kế nối giữa hai người, mỗi người kéo với \qty{200}{N}, chỉ \qty{400}{N}, hoặc chỉ số không. Cách giúp: nối một lực kế vào giữa sợi dây trong trò kéo co. Trước hết hãy yêu cầu học sinh dự đoán số chỉ của lực kế, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Số chỉ bằng lực kéo ở mỗi đầu. Force Concept Inventory [@hestenes1992], một bài kiểm tra khái niệm lực, có câu về thang máy được dây cáp kéo lên với tốc độ đều. Câu này cho thấy cả lớp có còn nghĩ rằng dây cáp phải kéo mạnh hơn trọng lượng hay không.
:::

## Mục tiêu

Sau chương này bạn có thể:

- phát biểu định luật Hooke, $F = kx$, kèm điều kiện của nó: dưới giới hạn tỉ lệ;
- tìm độ cứng của lò xo từ hai vật treo, hoặc từ độ dốc của đồ thị lực theo độ giãn;
- phân biệt giới hạn tỉ lệ với giới hạn đàn hồi;
- tìm độ cứng của hai lò xo mắc nối tiếp và mắc song song;
- nói được rằng dây nhẹ có lực căng như nhau tại mọi điểm, và ròng rọc nhẹ và trơn giữ nguyên lực căng;
- tìm lực căng của dây từ các định luật Newton và giản đồ lực;
- định nghĩa ứng suất, biến dạng tỉ đối và suất Young, và giải thích vì sao dây dày giãn ít hơn dây mảnh;
- đo suất Young của dây câu cá hay dây kim loại ở nhà.

## Bạn đã sẵn sàng chưa?

Chương này dùng lực và niutơn ở Chương 6 và Chương 7, và giản đồ lực ở Chương 8. Chương cũng dùng trọng lượng và phản lực pháp tuyến ở Chương 9. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:spr-ready
1. Tìm trọng lượng của cái túi \qty{0.50}{kg}. (@sec:wgt-weight)
2. Cái đèn treo đứng yên dưới một sợi dây. Hợp lực tác dụng lên đèn bằng bao nhiêu? (@sec:inr-equilibrium)
3. Hợp lực \qty{12}{N} tác dụng lên xe đẩy \qty{4.0}{kg}. Tìm gia tốc của xe. (@sec:snd-law)
4. Vẽ giản đồ lực của cái đèn treo đứng yên dưới một sợi dây. (@sec:trd-fbd)
5. Quyển sách nằm yên trên mặt bàn. Vì sao mặt bàn đẩy quyển sách lên? (@sec:wgt-normal)
:::

## Dự đoán

Treo một vật nặng vào đầu sợi dây kim loại mảnh, và đánh dấu xem dây giãn ra bao nhiêu. Giờ hãy lấy dây thứ hai cùng kim loại, cùng độ dày nhưng dài gấp đôi, rồi treo cùng vật nặng vào, @fig:spr-predict. Dây dài giãn bằng dây ngắn, gấp đôi, hay chỉ bằng một nửa? Hãy viết câu trả lời và lí do, rồi tìm đáp án ở @sec:spr-two-springs và @sec:spr-materials.

::: figure fig:spr-predict {fig=s14-12-predict width=0.9}
Hai sợi dây cùng kim loại và cùng độ dày treo vào một thanh dầm, mỗi dây mang cùng một vật nặng. (a) Dây ngắn. (b) Dây dài gấp đôi. Hãy dự đoán độ giãn của chúng so với nhau ra sao.
:::
