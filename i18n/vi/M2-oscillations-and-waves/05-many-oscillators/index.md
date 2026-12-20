---
title: Nhiều dao động tử liên kết
source: content/M2-oscillations-and-waves/05-many-oscillators/index.md
source_hash: "c15c8c90"
translator: agent:e1ch02
reviewed_by: ""
---

::: figure fig:chn-opening {fig=m2-05-opening width=1}
Năm đai ốc buộc cách đều nhau trên một sợi dây chun căng, chụp với thời gian phơi sáng dài trong khi sợi dây rung ở mode thứ ba. Mỗi đai ốc vẽ một vệt mờ thẳng đứng, và các vệt này theo một đường sin cắt sợi dây tại hai điểm giữa hai đầu. Các đai ốc 2 và 4 gần như đứng yên.
:::

Hãy buộc năm đai ốc lên một sợi dây chun, cách nhau một bàn tay, và căng sợi dây giữa hai chiếc ghế. Lắc nhẹ một đầu lên xuống, và tăng dần tần số. Ở hầu hết các tần số, các đai ốc chỉ dịch chuyển một chút và không theo một dạng rõ ràng nào. Ở năm tần số, sợi dây có một dạng ổn định và các đai ốc lắc rộng. Đầu tiên tất cả các đai ốc chuyển động cùng nhau thành một vòm, sau đó sợi dây lắc thành hai nửa, rồi thành ba phần, như trong @fig:chn-opening, và cứ thế cho đến năm phần. Trên tần số thứ năm, sợi dây hầu như không chuyển động, dù bạn lắc mạnh đến đâu.

Chương 4 đã tìm được hai mode cho hai dao động tử liên kết. Năm đai ốc cho năm mode, và một chuỗi $N$ vật nặng cho $N$ mode. Vậy câu hỏi của chương là: các mode của một chuỗi $N$ vật nặng là gì?

Câu trả lời ngắn gọn. Dạng của mỗi mode là một đường sin đọc tại các vật nặng, và các tần số nằm trên một đường cong, hệ thức tán sắc của chuỗi. Đường cong này có một tần số cao nhất, và đó là lí do sợi dây ngừng chuyển động khi bạn lắc nó quá nhanh. Mọi chuyển động của chuỗi là tổng của các mode của nó. Cùng một chuỗi mô tả các nguyên tử của một tinh thể, một hàng con lắc liên kết, và một sợi dây, tức là một chuỗi có các vật nặng quá gần nhau để nhìn thấy. Chương 6 thực hiện bước cuối đó (@sec:weq-continuum). Chương này chỉ nghiên cứu các chuỗi trên một đường thẳng. Tập M3 Cơ học giải tích nghiên cứu các dao động nhỏ của mọi hệ trong nhiều chiều.

## Mục tiêu

Sau chương này, bạn có thể:

- viết các phương trình của một chuỗi $N$ vật nặng bằng ma trận độ cứng, và tìm các mode của nó bằng máy tính;
- đoán các mode của một chuỗi có hai đầu cố định dưới dạng các vectơ sin, chứng minh dự đoán, và suy ra các tần số chuẩn $\omega_n$;
- đọc hệ thức tán sắc của chuỗi, tần số cắt của nó và ý nghĩa của số sóng;
- viết mọi chuyển động của chuỗi thành tổng các mode, nhờ tính trực giao của các vectơ sin;
- đo các mode của một sợi dây xâu hạt và so sánh chúng với dự đoán.

## Bạn đã sẵn sàng chưa?

::: check chk:chn-ready
1. Hai vật khối lượng $m$ được nối với nhau và với hai bức tường bằng ba lò xo có độ cứng $k$. Tìm hai tần số chuẩn bằng @eq:cpl-mode-1 và @eq:cpl-mode-2.
2. Tìm các trị riêng của ma trận có các hàng $(2, -1)$ và $(-1, 2)$, và một vectơ riêng ứng với mỗi trị riêng.
3. Viết $\sin(\alpha + \beta) + \sin(\alpha - \beta)$ thành một tích.
4. Một sợi dây có lực căng \qty{6.0}{N} tạo một góc nhỏ \qty{0.050}{rad} với phương ngang tại một điểm. Tìm thành phần thẳng đứng của lực kéo của nó tại đó.
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

::: figure fig:chn-predict {fig=m2-05-predict width=0.8}
Ba hạt giống nhau trên một sợi dây căng giữa hai cột cố định, cách đều nhau. Trong (a), cả ba hạt bị kéo về cùng một phía, hạt giữa ra xa nhất. Trong (b), hai hạt ngoài bị kéo về hai phía ngược nhau và hạt giữa nằm yên trên đường thẳng. Trong (c), hai hạt ngoài bị kéo về một phía và hạt giữa về phía kia.
:::

Chuỗi trong @fig:chn-predict có ba hạt. Hãy ghi lại câu trả lời của bạn trước khi đọc tiếp. (a) Nó có bao nhiêu mode? (b) Trong ba cách bắt đầu (a), (b) và (c), cách nào là mode, nếu độ lớn đúng? (c) Xếp ba dạng theo thứ tự tần số, thấp nhất trước. (d) Một dạng thứ tư, với các hạt đều ở một phía và bằng nhau, có thể là một mode không? @sec:chn-matrix trả lời các câu hỏi này trong @ex:chn-three.
