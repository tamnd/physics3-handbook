---
title: Định luật Gauss
source: content/E1-electricity-and-magnetism/03-gauss-law/index.md
source_hash: "934ddb6a"
translator: agent:e1ch03
reviewed_by: ""
---

::: figure fig:gau-opening {fig=e1-03-opening width=1}
(a) Một mặt cầu bán kính $R$ mang điện tích $Q$ phân bố đều trên bề mặt, được vẽ bằng 260 trong số 2000 điện tích điểm của nó. (b) Điện trường trên một đường thẳng đi ra từ tâm, được cộng từ 2000 điện tích theo định luật Coulomb (các chấm), theo khoảng cách $r$. Bên ngoài mặt cầu, các chấm nằm trên điện trường của một điện tích điểm $Q$ đặt tại tâm. Bên trong, các chấm nằm trên giá trị không. Chương này chỉ ra lí do, mà không cần phép cộng đó.
:::

Một quả cầu kim loại mang điện tích. Điện tích trải ra trên bề mặt, nên nó có mặt ở mọi chỗ trên quả cầu trừ tâm. Thế nhưng một điện tích thử ở bên ngoài chịu đúng lực của một điện tích điểm đặt tại tâm, là điểm không có chút điện tích nào. Còn một điện tích thử ở bên trong, ở bất kì chỗ nào bên trong, không chịu lực nào. @fig:gau-opening cho thấy cả hai điều đó. Các chấm đến từ một phép cộng trên 2000 điện tích điểm theo định luật Coulomb của Chương 1. Máy tính cần một thời gian để làm phép cộng này, và phép cộng chỉ cho câu trả lời tại những điểm mà bạn tính.

Câu hỏi của chương này là: vì sao điện trường bên ngoài một quả cầu tích điện giống điện trường của một điện tích điểm đặt tại tâm của nó? Newton đã hỏi cùng câu hỏi đó về lực hấp dẫn. Ông cần câu trả lời để coi Trái Đất và Mặt Trăng là các chất điểm, và ông tìm ra nó bằng một chứng minh hình học dài. Chương này trả lời câu hỏi đó trong ba dòng, với một định luật.

Định luật đó là định luật Gauss. Nó không cho bạn biết điện trường tại một điểm. Nó cho bạn biết *thông lượng* của điện trường qua một mặt kín, một đại lượng đo lượng điện trường đi ra qua mặt đó. Định luật Gauss nói rằng thông lượng này chỉ phụ thuộc vào điện tích bên trong mặt. Hình dạng của mặt, vị trí của các điện tích bên trong và tất cả các điện tích bên ngoài không làm nó thay đổi. Khi một phân bố điện tích có một tính đối xứng, như một mặt cầu, một đường thẳng dài hay một mặt phẳng rộng, con số duy nhất này đủ để tìm điện trường ở mọi nơi. Khi phân bố không có tính đối xứng, định luật vẫn đúng. Nó vẫn cho bạn biết nhiều điều về điện trường: điện trường bên trong một vật dẫn bằng không, điện tích của một vật dẫn nằm ở đâu, và một đường sức điện có thể bắt đầu và kết thúc như thế nào.

## Mục tiêu

Sau chương này, bạn có thể:

- tính thông lượng của một điện trường qua một mặt phẳng hoặc một mặt cong, với dấu do pháp tuyến quyết định;
- phát biểu định luật Gauss, suy ra nó từ định luật Coulomb bằng góc khối, và nói thí nghiệm nào kiểm tra nó và kiểm tra tốt đến mức nào;
- chọn một mặt Gauss cho đối xứng cầu, đối xứng trụ và đối xứng phẳng, và tìm điện trường của một vỏ cầu, một quả cầu, một đường thẳng, một cáp đồng trục, một mặt phẳng và một bản phẳng dày;
- ước lượng điện tích của Trái Đất từ điện trường thời tiết đẹp đo được;
- giải thích vì sao điện trường bên trong một vật dẫn kín bằng không, và kiểm tra điều đó bằng một hộp thiếc và một lá giấy nhôm;
- suy ra dạng vi phân $\nabla\cdot\mathbf{E} = \rho/\varepsilon_0$ bằng định lí divergence, và tính một divergence.

## Bạn đã sẵn sàng chưa?

Chương này dùng điện trường của một điện tích điểm và sự chồng chất các điện trường từ Chương 2, cùng tích phân mặt và tọa độ cầu của Math 3.0. Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại phần được nêu sau câu hỏi.

::: check chk:gau-ready
1. Diện tích của một mặt cầu bán kính $r$ là bao nhiêu? Nó tăng lên bao nhiêu lần khi $r$ tăng gấp đôi? (hình học ở trường phổ thông)
2. Một điện tích điểm $q = \qty{1.0}{nC}$ đặt tại gốc tọa độ. Độ lớn của điện trường của nó tại $r = \qty{0.10}{m}$ là bao nhiêu, và điện trường hướng theo chiều nào? (Chương 2)
3. Một vectơ đơn vị $\hat{\mathbf{n}}$ hợp góc $60°$ với một vectơ $\mathbf{E}$ có độ lớn $\qty{200}{N/C}$. Tính $\mathbf{E}\cdot\hat{\mathbf{n}}$. (math3:A1, Chương 1)
4. Hai điện tích $+q$ và $-q$ đặt tại hai điểm. Ở rất xa, điện trường tổng của chúng so với điện trường của một điện tích $q$ thì như thế nào? (Chương 2, nguyên lí chồng chất)
5. Trong tọa độ cầu, một mảnh nhỏ của mặt cầu bán kính $r$ có diện tích $\mathrm{d}A = r^2\sin\theta\,\mathrm{d}\theta\,\mathrm{d}\phi$. Hãy lấy tích phân của nó trên toàn mặt cầu. (math3:N2, Chương 11)
:::

## Dự đoán

@fig:gau-predict cho thấy một điện tích điểm dương và các đường sức điện của nó, cùng ba đường cong kín. Hãy coi mỗi đường cong là vết cắt qua một mặt kín. Với mỗi đường cong, hãy đếm số đường sức đi ra qua nó và số đường sức đi vào.

::: figure fig:gau-predict {fig=e1-03-predict}
Một điện tích điểm dương $+q$ với 16 đường sức điện, và ba đường cong kín. $S_1$ là một đường tròn nhỏ bao quanh điện tích, $S_2$ là một đường cong lượn sóng lớn bao quanh điện tích, và $S_3$ nằm bên cạnh điện tích và không bao quanh nó.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. Đường cong nào có số đường đi ra trừ số đường đi vào lớn nhất? Hình lượn sóng của $S_2$ có làm thay đổi con số đó không? Con số của $S_3$ là bao nhiêu? @sec:gau-law trả lời ba câu hỏi này, và chỉ ra rằng câu trả lời không phụ thuộc vào cách chúng ta vẽ các đường sức.
