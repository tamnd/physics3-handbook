---
title: Vận dụng các định luật Newton
source: content/S14-motion-and-newtons-laws/13-laws-at-work/index.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

::: figure fig:nla-opening {fig=s14-13-opening width=1}
Hai chai nước buộc vào một sợi dây vắt qua hai ròng rọc. Chai nặng hơn rơi xuống, còn chai nhẹ hơn đi lên. Các hình mờ cho thấy chai nặng hơn sau những khoảng thời gian bằng nhau kể từ lúc bắt đầu, như trên ảnh chụp hoạt nghiệm. Hãy nhìn khoảng cách giữa các hình: chúng lớn dần, nên chai chuyển động nhanh dần.
:::

Buộc hai chai nước vào hai đầu sợi dây, vắt dây qua cán chổi, rồi thả tay. Nếu hai chai có cùng khối lượng, không có gì xảy ra. Thêm một ít nước vào một chai, và chai đó bắt đầu rơi, lúc đầu chậm rồi nhanh dần, trong khi chai kia đi lên, @fig:nla-opening. Chai nặng hơn rơi với gia tốc không đổi, nhưng nhỏ hơn $g$ nhiều. Hai chai vắt qua ròng rọc có gia tốc bao nhiêu?

Bạn đã có đủ kiến thức vật lí cần dùng: định luật 2 Newton, giản đồ lực, trọng lượng, lực ma sát và lực căng của dây. Chương này ghép chúng thành một phương pháp cho mọi bài toán với các lực không đổi, kèm hai phép thử cho mỗi câu trả lời. Sau đó bạn dùng phương pháp này cho các vật chuyển động cùng nhau. Đó là đoàn xe đẩy, hai chai vắt qua ròng rọc, và khối vật trên mặt bàn hay mặt dốc được vật treo kéo. Cuối chương là các bài toán cột mốc của tập này và bài thực hành với hai chai nước, điện thoại và Tracker.

::: note {for=teachers}
Mục tiêu: một phương pháp cho mọi bài toán của chương, kèm phép kiểm tra mỗi câu trả lời bằng các trường hợp giới hạn và bằng đơn vị. Học sinh thường mang tới hai ý sai. Các em coi các vật như một vật và quên lực căng, hoặc cho lực căng bằng trọng lượng của vật treo. Cách giúp: giao cho mỗi nhóm một bài toán khác nhau, và yêu cầu các nhóm trình bày giản đồ lực trước khi viết phương trình nào. Trước mỗi lần biểu diễn, hãy yêu cầu học sinh dự đoán, theo kiểu thí nghiệm biểu diễn tương tác [@sokoloff1997]. Đây là chương cuối về lực. Sau chương này, hãy cho làm lại Force Concept Inventory [@hestenes1992], bài kiểm tra khái niệm lực, và so sánh điểm với lần đầu.
:::

## Mục tiêu

Sau chương này bạn có thể:

- dùng một phương pháp cho mọi bài toán chuyển động dưới các lực không đổi, với giản đồ lực, trục và định luật 2 Newton cho mỗi vật;
- kiểm tra câu trả lời bằng đơn vị và bằng các trường hợp giới hạn;
- tìm gia tốc của hệ vật liên kết và các lực giữa các vật, cho đoàn xe đẩy và cho hai khối nối bằng dây;
- suy ra gia tốc và lực căng của máy Atwood;
- giải bài toán khối vật trên mặt bàn hay trên mặt dốc được vật treo kéo, có và không có lực ma sát;
- so sánh dự đoán với số đo cùng độ bất định của nó, và nói được dự đoán đạt hay không đạt;
- đo gia tốc của hai chai vắt qua thanh tròn bằng điện thoại và Tracker.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật 2 Newton ở Chương 7, giản đồ lực và hệ ở Chương 8. Chương cũng dùng chuyển động từ trạng thái đứng yên ở Chương 3, trọng lượng ở Chương 9 và lực căng ở Chương 12. Hãy thử trả lời các câu hỏi. Câu nào sai, hãy đọc lại phần được nêu sau câu hỏi đó.

::: check chk:nla-ready
1. Hợp lực \qty{6.0}{N} tác dụng lên xe đẩy \qty{2.0}{kg}. Tìm gia tốc của xe. (@sec:snd-law)
2. Cái hộp nằm yên trên sàn thang máy đang đi lên với tốc độ đều. Vẽ giản đồ lực của hộp. (@sec:trd-fbd)
3. Sợi dây nhẹ vắt qua ròng rọc nhẹ và trơn. Lực kéo ở đầu dây này so với lực kéo ở đầu kia thế nào? (@sec:spr-tension)
4. Xe đẩy xuất phát từ trạng thái đứng yên với gia tốc \qty{2.0}{m/s^2}. Trong \qty{3.0}{s} xe đi được bao xa? (@sec:acc-equations)
5. Hai khối chạm nhau và chuyển động cùng nhau. Khi coi cả hai khối là một hệ, vì sao các lực đẩy giữa chúng triệt tiêu nhau? (@sec:trd-systems)
:::

## Dự đoán

Treo hai chai cùng khối lượng vào sợi dây vắt qua ròng rọc nhẹ và trơn, rồi thả tay khi chúng đang đứng yên. Sau đó làm lại với một chai nặng hơn chai kia nhiều, @fig:nla-predict. Với mỗi trường hợp, hãy dự đoán gia tốc của hai chai: bằng không, bằng $g$, hay một giá trị ở giữa. Hãy viết câu trả lời và lí do, rồi tìm đáp án ở @sec:nla-atwood.

::: figure fig:nla-predict {fig=s14-13-predict width=0.9}
Hai chai treo trên sợi dây vắt qua ròng rọc. (a) Hai khối lượng bằng nhau. (b) Một khối lượng lớn hơn khối lượng kia nhiều. Hãy dự đoán gia tốc trong mỗi trường hợp.
:::
