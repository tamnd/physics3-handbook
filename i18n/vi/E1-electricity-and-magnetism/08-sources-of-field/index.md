---
title: Nguồn của từ trường
source: content/E1-electricity-and-magnetism/08-sources-of-field/index.md
source_hash: "0351beb0"
translator: agent:e1ch08
reviewed_by: ""
---

::: figure fig:bsv-opening {fig=e1-08-opening width=1}
(a) Mạt sắt trên một tấm bìa quanh một dây dẫn thẳng dài đi xuyên qua tấm bìa theo phương vuông góc. Mỗi mạt sắt nằm dọc theo từ trường, và các mạt sắt tạo thành những đường tròn quanh dây. (b) Các đường sức từ của một cuộn dây ngắn gồm bốn vòng, cắt dọc theo trục, được tính từ định luật Biot-Savart. Một chấm trong vòng tròn là một dây có dòng điện đi ra khỏi trang giấy, và một dấu nhân trong vòng tròn là một dây có dòng điện đi vào trang giấy. Bên trong cuộn dây, các đường sức nằm sát nhau và gần như thẳng. Bên ngoài, chúng tỏa ra và vòng sang đầu kia. Các đường sức từ không bắt đầu hay kết thúc ở đâu cả: mỗi đường khép kín.
:::

Hãy luồn một dây dẫn thẳng dài qua một lỗ trên tấm bìa, rắc mạt sắt lên tấm bìa, và cho một dòng điện vài ampe chạy qua dây. Khi bạn gõ nhẹ vào tấm bìa, các mạt sắt xếp thành những đường tròn quanh dây. Mỗi mẩu sắt nhỏ xoay theo từ trường tại chỗ đó, nên các đường tròn cho thấy hình dạng của từ trường. Hãy quấn dây thành một cuộn và làm lại. Lần này các mạt sắt nằm theo những đường gần như thẳng bên trong cuộn dây và tỏa ra ở hai đầu, như quanh một thanh nam châm. @fig:bsv-opening cho thấy cả hai hình ảnh đó.

Chương 7 bắt đầu từ một từ trường như vậy và hỏi nó làm gì: nó đẩy một điện tích chuyển động với lực $q\mathbf{v} \times \mathbf{B}$, và đẩy một dây có dòng điện. Chương này hỏi cái gì sinh ra từ trường. Câu trả lời là dòng điện. Báo cáo của Oersted đến Paris vào tháng Chín năm 1820. Chỉ trong vài tuần, Biot và Savart ở đó đã đo được từ trường của một dây dài giảm theo khoảng cách như thế nào. Ampère đã chỉ ra rằng hai dây có dòng điện hút nhau hoặc đẩy nhau, mà không cần nam châm nào. Một nam châm cũng tạo ra từ trường, nhưng Chương 9 cho thấy từ trường đó cũng do dòng điện sinh ra, là những dòng điện nhỏ trong các nguyên tử của nam châm.

Có hai cách tính từ trường của một dòng điện, và bạn sẽ học cả hai. Với định luật Biot-Savart, ta cộng từ trường của các đoạn dây nhỏ, như đã cộng điện trường của các điện tích nhỏ theo định luật Coulomb. Cách này dùng được cho mọi hình dạng, nhưng phải tính một tích phân, thường là khó. Định luật Ampère cho từ trường trong vài dòng khi các dòng điện có tính đối xứng, như định luật Gauss đã làm với các điện tích trong Chương 3. Ở cuối chương, bạn đo từ trường của một cuộn dây do chính bạn quấn bằng từ kế của điện thoại, và bạn tìm hằng số $\mu_0$ của chương này từ lực giữa hai cuộn dây đặt trên một chiếc cân nhà bếp.

## Mục tiêu

Sau chương này, bạn có thể:

- phát biểu định luật Biot-Savart, và dùng nó để tính từ trường của một dây thẳng, một vòng dây và một cuộn dây, trên trục và ở xa;
- suy ra lực giữa hai dây song song, và nói ampe đã được định nghĩa như thế nào bằng lực đó cho đến năm 2019;
- phát biểu định luật Ampère, chọn một vòng Ampère, và tìm từ trường của một dây, một dây dày, một ống dây và một cuộn dây hình xuyến;
- nói khi nào định luật Ampère cho từ trường và khi nào thì không;
- suy ra $\nabla \times \mathbf{B} = \mu_0 \mathbf{J}$ và $\nabla \cdot \mathbf{B} = 0$, và nói mỗi phương trình có nghĩa gì đối với các đường sức;
- thiết kế một cặp cuộn dây tạo ra từ trường đều, và đo từ trường của một cuộn dây cùng hằng số $\mu_0$ tại nhà.

## Bạn đã sẵn sàng chưa?

Chương này dùng tích có hướng, lực từ của Chương 7, và tích phân đường của Math 3.0. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:bsv-ready
1. Tìm $\mathbf{a} \times \mathbf{b}$ với $\mathbf{a} = (0, 0, 1)$ và $\mathbf{b} = (1, 0, 0)$. Nó hướng về đâu khi $\mathbf{a}$ hướng lên trên và $\mathbf{b}$ hướng về phía đông? (math3:A1, Chương 1)
2. Một dây thẳng dài \qty{0.50}{m} mang dòng điện \qty{3.0}{A} vuông góc với một từ trường đều \qty{0.20}{T}. Tìm độ lớn của lực tác dụng lên dây. (Chương 7, lực tác dụng lên dòng điện)
3. Một trường vectơ trong mặt phẳng là $\mathbf{F} = (-y, x)$. Tính tích phân đường của nó một vòng quanh đường tròn $x^2 + y^2 = 4$, ngược chiều kim đồng hồ. (math3:N2, Chương 12)
4. Chứng minh rằng $\int_{-\infty}^{\infty} \frac{\mathrm{d}y}{(x^2 + y^2)^{3/2}} = \frac{2}{x^2}$ với $x > 0$, bằng phép đổi biến $y = x\tan\theta$. (math3:N1)
:::

## Dự đoán

::: figure fig:bsv-predict {fig=e1-08-predict width=0.8}
(a) Hai dây dài song song có dòng điện cùng chiều. (b) Hai ống dây dài có cùng số vòng trên mỗi mét và cùng dòng điện. Ống thứ hai có bán kính gấp ba lần ống thứ nhất.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho hai câu hỏi của @fig:bsv-predict. Trong (a), hai dây hút nhau, đẩy nhau, hay không tác dụng gì lên nhau? Các điện tích cùng dấu đẩy nhau. Các dòng điện cùng chiều có như vậy không? Trong (b), ống dây nào có từ trường mạnh hơn ở tâm, ống hẹp hay ống rộng? @sec:bsv-parallel-wires trả lời câu hỏi thứ nhất, và @sec:bsv-ampere trả lời câu hỏi thứ hai.
