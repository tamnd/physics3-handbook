---
title: Dao động tử điều hoà đơn giản
source: content/M2-oscillations-and-waves/01-harmonic-oscillator/index.md
source_hash: "fb268d09"
translator: agent:m1ch10
reviewed_by: ""
---

::: figure fig:sho-opening {fig=m2-01-opening width=1}
(a) Một điện thoại trong túi zip treo vào một lò xo mềm. (b) Gia tốc theo phương thẳng đứng mà điện thoại ghi trong nửa phút sau khi bị kéo xuống vài xentimét. Hãy so sánh thời gian của dao động đầu tiên với thời gian của dao động cuối cùng, và độ lớn của hai dao động đó. Bản ghi được tính cho chu kì 0,60 s và một sự mất năng lượng chậm; nó không phải là một phép đo.
:::

Hãy treo điện thoại của bạn vào một lò xo mềm, kéo nó xuống vài xentimét, rồi thả ra. Nó nhún lên nhún xuống. Mở cảm biến gia tốc của phyphox và ghi trong nửa phút. Đường ghi của @fig:sho-opening lặp đi lặp lại. Độ lớn của nó giảm chậm, vì lò xo và không khí lấy đi một ít năng lượng ở mỗi dao động. Bây giờ hãy đo thời gian của một dao động lúc đầu và lúc cuối. Hai thời gian này khớp nhau đến vài mili giây, mặc dù dao động cuối cùng nhỏ chưa bằng một nửa dao động đầu tiên.

Năm 1638 Galileo viết rằng một con lắc mất cùng một thời gian cho một lần lắc lớn và một lần lắc nhỏ. Ông gần đúng, và trong @sec:sho-examples bạn sẽ thấy gần đến mức nào. Huygens đã chế tạo chiếc đồng hồ quả lắc tốt đầu tiên dựa trên ý tưởng này, vì một chiếc đồng hồ cần một chuyển động có chu kì không đổi khi biên độ nhỏ dần. Chương này tìm ra lí do. Lực của một lò xo tăng tỉ lệ với độ giãn, như định luật Hooke nói trong Chương 4 của M1. Một lực như vậy cho một chuyển động có cùng một chu kì với mọi độ lớn của dao động.

Cùng một phương trình chuyển động xuất hiện ở nhiều nơi. Một con lắc, một khúc gỗ nổi, không khí trong một cái chai và hai nguyên tử trong một phân tử đều tuân theo nó, và điện tích trong một mạch gồm một cuộn cảm và một tụ điện cũng vậy. Chương này giải nó một lần, mô tả nghiệm bằng ba con số, và tìm năng lượng của nó. Chương cũng đưa vào một công cụ mà phần còn lại của tập sách dùng ở mọi bước, biên độ phức, công cụ biến mỗi đạo hàm thành một phép nhân. Trong bài thực hành, bạn treo điện thoại vào một lò xo, tìm độ cứng của lò xo từ chu kì, và tìm phần khối lượng của lò xo chuyển động cùng điện thoại.

## Mục tiêu

Sau chương này, bạn có thể:

- nhận ra một lực kéo về tuyến tính, và viết phương trình $\ddot{x} = -\omega_0^2 x$ cho một vật gắn vào lò xo, một con lắc, một vật nổi, không khí trong một cái chai và một phân tử;
- mô tả một dao động bằng biên độ, tần số góc và pha ban đầu của nó, và tìm chúng từ vị trí và vận tốc tại một thời điểm;
- chứng minh rằng vị trí và vận tốc tại một thời điểm xác định chuyển động ở mọi thời điểm;
- dùng đường tròn tham chiếu và biên độ phức để tìm vận tốc và để cộng các dao động cùng tần số;
- tính động năng và thế năng của một dao động tử và giá trị trung bình của chúng trong một chu kì;
- đo độ cứng của một lò xo và khối lượng hiệu dụng của lò xo từ chu kì của một điện thoại treo.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật Hooke và chuyển động của vật gắn vào lò xo của Chương 4 của M1, năng lượng của Chương 6 của M1, mômen quán tính của Chương 8 của M1, và số phức. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:sho-ready
1. Một lò xo có $k = \qty{40}{N/m}$ bị giãn \qty{5.0}{cm}. Tìm độ lớn lực của nó và năng lượng mà nó tích trữ. (Chương 4 của M1, @eq:hooke, và Chương 6 của M1, @eq:u-spring)
2. Chứng minh rằng $x = A\cos(\omega t)$ là nghiệm của $\ddot{x} = -\omega^2 x$ với mọi hằng số $A$. (Chương 4 của M1, @der:oscillator-solution)
3. Viết $e^{i\pi/3}$ dưới dạng $a + ib$, và tìm độ lớn của $3 + 4i$. (math3:S23)
4. Tìm giá trị trung bình của $\sin^2 t$ trên $0 \le t \le 2\pi$. (math3:N1)
5. Một thanh mảnh đồng chất có khối lượng $M$ và chiều dài $L$. Tìm mômen quán tính của nó đối với một trục đi qua một đầu, vuông góc với thanh. (Chương 8 của M1, @eq:i-rod-centre và @eq:parallel-axis)
:::

## Dự đoán

::: figure fig:sho-predict {fig=m2-01-predict width=1}
(a) Cùng một điện thoại trên cùng một lò xo, bị kéo xuống \qty{2}{cm} và \qty{4}{cm} trước khi được thả ra. (b) Cùng một con lắc, được thả từ $10^\circ$ và từ $60^\circ$.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho hai câu hỏi của @fig:sho-predict. Trong (a), chuyển động nào mất nhiều thời gian hơn cho một dao động toàn phần, chuyển động nhỏ hay chuyển động lớn, hay chúng mất cùng một thời gian? Trong (b), hãy hỏi cùng câu hỏi đó cho con lắc. Rồi hãy nói vì sao hai câu trả lời của bạn giống hoặc khác nhau. @sec:sho-restoring-force trả lời câu hỏi thứ nhất, và @sec:sho-examples trả lời câu hỏi thứ hai.
