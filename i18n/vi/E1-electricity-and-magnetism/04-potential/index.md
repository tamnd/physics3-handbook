---
title: Điện thế và năng lượng
source: content/E1-electricity-and-magnetism/04-potential/index.md
source_hash: "33ee743d"
translator: agent
reviewed_by: ""
---

::: figure fig:pot-opening {fig=e1-04-opening width=1}
Một khay nước muối có hai điện cực kim loại, nối với hai cực của một pin 9 V. Các đường cong nét đứt nối những điểm của nước có cùng điện áp, cách nhau từng 1 V. Các đường liền cho biết hướng của điện trường. Chúng cắt mỗi đường nét đứt theo một góc vuông.
:::

Hãy nhìn một cục pin. Viên pin nhỏ trong cái điều khiển từ xa ghi "1,5 V", còn cục pin hình hộp ghi "9 V". Con số đó không phải là điện tích trong pin, cũng không phải là năng lượng của pin: một viên pin lớn và một viên pin nhỏ cùng loại ghi cùng một con số. Cắm hai dây của một pin 9 V vào một khay nước muối. Khi đó một vôn kế có một dây đo nối với dây âm đo được tại mỗi điểm của nước một giá trị nằm giữa 0 và 9 V. Những điểm có cùng giá trị nằm trên các đường cong trơn, như trong @fig:pot-opening.

Câu hỏi của chương này là: con số "1,5 V" trên một cục pin đo cái gì?

Câu trả lời là một năng lượng trên một đơn vị điện tích. Trong @sec:pot-work, ta thấy rằng lực điện của các điện tích đứng yên là một lực thế, giống như trọng lực, nên nó có một thế năng. Trong @sec:pot-potential, ta chia năng lượng đó cho điện tích và được điện thế, đo bằng vôn. Khi đó con số "1,5 V" có một nghĩa rõ ràng, và từ nó ta có electronvôn, đơn vị năng lượng của nguyên tử và hạt nhân. Trong @sec:pot-equipotentials, ta vẽ bản đồ của điện thế, giống như bản đồ ở @fig:pot-opening, và đọc điện trường từ đó, như ta đọc độ dốc của một ngọn đồi trên bản đồ đường đồng mức. Trong @sec:pot-continuous, ta cộng điện thế của các phần nhỏ của một vòng, một đĩa, một quả cầu và một đường thẳng. Trong @sec:pot-energy, ta tìm năng lượng của một hệ điện tích, của một quả cầu tích điện và của một hạt nhân urani, và thấy rằng năng lượng đó có thể được tính trong điện trường. Trong @sec:pot-laplace, ta biến định luật Gauss thành một phương trình cho chính điện thế và giải nó trên một lưới bằng phương pháp hồi phục. Bản đồ của @fig:pot-opening được tính theo cách đó, và phương pháp này cho điện trường tại một mũi nhọn. Trong @sec:pot-tray-lab, bạn đo một bản đồ như vậy bằng một khay nước muối, và @sec:pot-misconceptions bàn về sáu ý tưởng sai thường gặp về điện thế.

## Mục tiêu

- Định nghĩa điện thế là công trên một đơn vị điện tích, và tính nó cho các điện tích điểm, một vòng tròn, một đĩa, một quả cầu và một đường thẳng.
- Vẽ các mặt đẳng thế cùng với các đường sức điện, và tìm $\mathbf{E} = -\nabla V$ từ một bản đồ của $V$.
- Tính năng lượng của một hệ điện tích và của một điện trường, và năng lượng của một quả cầu tích điện.
- Phát biểu phương trình Poisson và phương trình Laplace, và giải phương trình Laplace trên một lưới bằng phương pháp hồi phục.
- Vẽ bản đồ các mặt đẳng thế của một khay nước muối hoặc của giấy than chì bằng một pin 9 V và một đồng hồ vạn năng.

## Kiến thức cần có

Bạn cần công, thế năng và lực thế của M1 Cơ học, Chương 6, và thế hấp dẫn của M1, Chương 11. Từ tập này, bạn cần định luật Coulomb (Chương 1) và điện trường của các điện tích điểm (Chương 2). Phần toán là gradient và tích phân đường của math3:N2, Chương 4, 5 và 12.

## Bạn đã sẵn sàng chưa?

::: check chk:pot-ready
1. Bạn nâng một quả bóng khối lượng $m = \qty{2.0}{kg}$ lên cao $h = \qty{3.0}{m}$ với tốc độ không đổi. Tìm công của trọng lực tác dụng lên quả bóng và độ biến thiên thế năng hấp dẫn của nó. Nếu bạn chưa chắc, hãy đọc lại M1, Chương 6.
2. Tìm độ lớn của điện trường tại $r = \qty{10}{cm}$ cách một điện tích điểm $q = \qty{4.0}{nC}$ (Chương 2).
3. Tìm $\int_{a}^{b} \mathrm{d}r/r^2$, và cho giá trị của nó khi $a = 1$ và $b = 2$.
4. Tìm $\partial f/\partial x$ và $\partial f/\partial y$ của $f(x, y) = x^2 y$. math3:N2, Chương 4, trình bày đạo hàm riêng.
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

1. Bạn mang một điện tích dương nhỏ từ một điểm tới một điểm khác ở gần một điện tích cố định, một lần theo đường thẳng và một lần theo một đường vòng dài. Công của lực điện có như nhau trên hai đường không?
2. Tại một điểm nằm giữa hai điện tích bằng nhau và trái dấu, điện thế bằng không. Điện trường tại điểm đó có bằng không không?
3. Một electron và một proton, mỗi hạt được tăng tốc qua một hiệu điện thế 100 V. Hạt nào nhận được nhiều động năng hơn? Hạt nào cuối cùng chạy nhanh hơn?
