---
title: Vectơ và số phức
source: content/F3-mathematical-methods-for-physics-i/01-vectors-complex/index.md
source_hash: "17f83f38"
translator: agent
reviewed_by: ""
---

::: figure fig:vec-opening {fig=f3-01-opening width=1}
(a) Một vòng đứng yên, được giữ bởi ba sợi dây. Hai sợi dây kéo với \qty{40}{N} và \qty{30}{N}, hợp với nhau một góc $120^\circ$. (b) Ba lực kéo được vẽ thành các mũi tên, gốc của mỗi mũi tên đặt ở ngọn của mũi tên trước nó. Các mũi tên khép kín thành một tam giác, vì vòng không chuyển động.
:::

Hãy buộc ba sợi dây vào một vòng thép nhỏ và kéo chúng, như trong @fig:vec-opening. Hai người bạn kéo bằng lực kế lò xo, còn bạn kéo sợi dây thứ ba cho đến khi vòng đứng yên. Một lực kế chỉ \qty{40}{N}, lực kế kia chỉ \qty{30}{N}, và hai sợi dây hợp với nhau một góc $120^\circ$. Bạn phải kéo mạnh bao nhiêu, và theo hướng nào? Đáp số không phải là $\qty{40}{N} + \qty{30}{N} = \qty{70}{N}$, và cũng không phải là $\qty{40}{N} - \qty{30}{N} = \qty{10}{N}$. Đáp số vào khoảng \qty{36}{N}, theo một hướng phụ thuộc vào cả ba sợi dây.

Một lực có độ lớn và hướng, và quy tắc cộng hai lực dùng cả hai thứ đó. Hãy vẽ mỗi lực kéo thành một mũi tên, với độ dài tỉ lệ với độ lớn của lực, và đặt các mũi tên nối đuôi nhau: gốc của mũi tên sau ở ngọn của mũi tên trước. Khi vòng đứng yên, ba mũi tên khép kín thành một tam giác (@fig:vec-opening b). Quy tắc của cả chương nằm trong hình vẽ này. Chương này biến hình vẽ thành những con số mà bạn tính được. Trước hết là các thành phần của một vectơ. Sau đó là tích vô hướng, dùng để tính công của một lực, và tích có hướng, dùng để tính mômen lực.

Nửa sau của chương đưa vào một loại mũi tên thứ hai: số phức. Một số phức là một mũi tên trong mặt phẳng, và nhân hai số phức là quay mũi tên này đi một góc bằng góc của mũi tên kia. Như vậy một phép quay trong mặt phẳng trở thành một phép nhân. Một dao động là hình chiếu của một mũi tên quay, nên có thể viết dao động thành phần thực của một số phức quay. Các nhà vật lí dùng ý tưởng này cho mọi dao động và mọi sóng, và phần còn lại của cuốn sách này dùng nó trong các Chương 11, 13 và 14.

Mỗi phương pháp ở đây bắt đầu từ một câu hỏi vật lí và kết thúc bằng một con số mà bạn kiểm tra được. Các chứng minh nằm trong Math 3.0: math3:S23 (vectơ trong các Chương 1 đến 5, số phức trong các Chương 6 đến 9) và math3:A1, Chương 1. Trong bài thực hành, gia tốc kế của điện thoại trở thành dụng cụ đo vectơ $\mathbf{g}$. Chỉ cần hai số đọc và một tích vô hướng, bạn tìm được góc mà bạn đã nghiêng điện thoại.

## Mục tiêu

Sau chương này, bạn có thể:

- cộng các lực và các vận tốc như cộng vectơ, bằng hình vẽ và bằng các thành phần, trong hai và trong ba chiều;
- tìm công của một lực bằng tích vô hướng và mômen của một lực bằng tích có hướng, và vẽ mỗi đại lượng đó;
- tìm góc giữa hai hướng và thành phần của một vectơ theo một đường thẳng;
- viết một phép quay trong mặt phẳng thành một phép nhân với $e^{i\varphi}$, và một dao động thành phần thực của một số phức quay;
- cộng hai dao động cùng tần số như cộng hai mũi tên;
- đo vectơ $\mathbf{g}$ bằng gia tốc kế của một điện thoại ở năm vị trí, và kiểm tra rằng độ dài của vectơ đó luôn bằng $g$ trong phạm vi 1 phần trăm.

## Bạn đã sẵn sàng chưa?

Chương này dùng lượng giác của tam giác vuông, định lí Pythagoras, và các khái niệm lực, công và mômen lực của vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi sau. Nếu trả lời sai câu nào, hãy đọc phần của S15 hoặc của toán phổ thông ghi sau câu đó.

::: check chk:vec-ready
1. Một tam giác vuông có hai cạnh góc vuông là 6 và 8. Tìm cạnh thứ ba và góc nhỏ hơn của tam giác. (lượng giác phổ thông)
2. Không dùng máy tính, hãy cho biết $\sin 30^\circ$, $\cos 60^\circ$, $\cos 90^\circ$ và $\cos 180^\circ$. (lượng giác phổ thông)
3. Một lực \qty{20}{N} đẩy một cái hộp đi \qty{3.0}{m} trên sàn, theo hướng chuyển động. Tìm công thực hiện lên cái hộp. (S15, công)
4. Bạn đẩy ở mép một cánh cửa, cách bản lề \qty{0.80}{m}, với lực \qty{15}{N} vuông góc với cánh cửa. Tìm mômen lực đối với bản lề. (S15, chuyển động quay)
5. Giải $x^2 = -4$. Những số nào mà bạn biết có thể là $x$? (đại số phổ thông)
:::

## Dự đoán

::: figure fig:vec-predict {fig=f3-01-predict width=1}
Hai người kéo một cái vòng, mỗi người với \qty{30}{N}. Góc giữa hai sợi dây là $0^\circ$, $90^\circ$, $120^\circ$ hoặc $180^\circ$.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho các câu hỏi sau về @fig:vec-predict. Với mỗi góc trong bốn góc, hãy ước lượng độ lớn của tổng lực kéo lên vòng. Ở góc nào tổng lực kéo là \qty{30}{N}, bằng mỗi lực kéo riêng lẻ? Có góc nào mà tổng lực kéo lớn hơn \qty{60}{N} không? @sec:vec-adding có các câu trả lời, và @exr:vec-predict-check yêu cầu bạn tính ra chúng.
