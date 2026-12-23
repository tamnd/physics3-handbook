---
title: Hai dao động tử liên kết
source: content/M2-oscillations-and-waves/04-coupled-oscillators/index.md
source_hash: "7bb48e66"
translator: agent:e1ch02
reviewed_by: ""
---

::: figure fig:cpl-opening {fig=m2-04-opening width=1}
Hai con lắc giống nhau treo trên một sợi dây chùng căng giữa hai chiếc ghế. Lúc đầu con lắc 1 lắc, còn con lắc 2 đứng yên. Dưới mỗi con lắc là dao động của nó trong một chu kì phách, với trục thời gian hướng xuống, giống như vệt cát chảy từ một quả nặng bị thủng xuống một mặt sàn đang chuyển động. Hãy so sánh độ rộng của hai vệt tại cùng một thời điểm.
:::

Hãy buộc lỏng một sợi dây giữa hai chiếc ghế, rồi treo hai chai nước lên dây bằng hai sợi chỉ dài bằng nhau. Kéo một chai sang một bên rồi thả ra. Lúc đầu chai đó lắc, còn chai kia treo yên. Sau đó chai thứ hai bắt đầu lắc, mỗi lần lắc rộng hơn một chút, trong khi dao động của chai thứ nhất nhỏ dần. Sau khoảng một phút, chai thứ nhất gần như đứng yên, và chai thứ hai lắc với biên độ đầy đủ. Rồi chuyển động quay trở lại. Năng lượng truyền từ chai này sang chai kia rồi quay về, lặp đi lặp lại, cho đến khi ma sát làm cả hai dừng lại.

Không có gì trong sợi dây quyết định lúc nào năng lượng quay về. Ở mỗi thời điểm, mỗi chai tuân theo định luật 2 Newton, còn sợi dây chỉ kéo nhẹ mỗi chai. Vậy câu hỏi của chương là: vì sao năng lượng truyền qua lại giữa hai con lắc được buộc với nhau bằng một sợi dây?

Câu trả lời có hai phần. Thứ nhất, hai chai có hai chuyển động đặc biệt, các mode chuẩn, trong đó cả hai chai lắc với cùng một tần số và lần lắc nào cũng giống lần lắc trước. Thứ hai, mọi chuyển động khác là tổng của hai mode đó. Hai mode có tần số hơi khác nhau, nên chúng lúc cùng pha lúc lệch pha, và năng lượng di chuyển theo chúng. Ý tưởng này cũng cho ta các tần số co giãn của một phân tử, và các phách chậm mà nhạc công nghe thấy khi hai dây đàn gần cùng cao độ. Nó còn là phương pháp của các chương sau, khi số vật nặng tăng lên và các mode trở thành sóng. Tập M3 Cơ học giải tích nghiên cứu các dao động nhỏ trong nhiều chiều, xuất phát từ động năng và thế năng của hệ. Chương này chỉ cần định luật Newton và các ma trận cỡ $2 \times 2$.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các phương trình của hai dao động tử liên kết, và tìm các mode chuẩn bằng tính đối xứng, bằng một phép đổi tọa độ và bằng cách giải một bài toán trị riêng;
- viết mọi chuyển động thành tổng của hai mode, và giải thích hiện tượng phách và sự truyền năng lượng;
- tính chu kì phách từ tần số của hai mode, và tính độ mạnh của liên kết từ chu kì phách;
- nhận ra các dao động tử liên kết trong phân tử, trong các mạch cộng hưởng và trong các dây đàn guitar;
- đo chu kì phách của hai con lắc liên kết theo độ mạnh của liên kết.

## Bạn đã sẵn sàng chưa?

::: check chk:cpl-ready
1. Một vật nặng \qty{0.20}{kg} treo trên một lò xo có $k = \qty{20}{N/m}$. Tìm tần số góc và chu kì của nó. Chương 4 của M1 cho @eq:oscillator-omega.
2. Tìm tần số góc của một con lắc dài \qty{0.50}{m} khi góc lệch nhỏ. Chương 6 của M1 cho phương pháp.
3. Tìm các trị riêng và các vectơ riêng của ma trận có các hàng $(3, 1)$ và $(1, 3)$.
4. Viết $\cos\alpha + \cos\beta$ thành tích của hai côsin.
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:cpl-predict {fig=m2-04-predict width=0.8}
Hai chai giống nhau treo bằng hai sợi chỉ dài bằng nhau trên một sợi dây chùng. Chai 1 bị kéo sang một bên, còn chai 2 treo đứng yên.
:::

Trong @fig:cpl-predict bạn thả chai 1 ra. Hãy ghi lại câu trả lời của bạn trước khi đọc tiếp. (a) Chai 2 làm gì trong phút tiếp theo? (b) Chai 1 có luôn lắc với một chu kì duy nhất không? (c) Bạn giữ hai chai dừng lại, kéo cả hai lệch cùng một khoảng về cùng một phía, rồi thả chúng ra cùng lúc. Bây giờ điều gì xảy ra? @sec:cpl-beats trả lời các câu hỏi này trong @ex:cpl-predict.
