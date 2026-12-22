---
title: Hàm giải tích
source: content/F4-mathematical-methods-for-physics-ii/01-analytic/index.md
source_hash: "ee0ef232"
translator: agent
reviewed_by: ""
---

Nước chảy dọc theo một sàn và gặp một bức tường phải rẽ qua góc. Gần góc nó chảy chậm lại, và ngay tại góc nó dừng hẳn. Một tấm kim loại mang điện tích có điện trường mạnh nhất ở mép của nó, và các đường sức dồn lại ở đó (@fig:anf-opening). Hai hình trông khác nhau, nhưng mỗi hình là một họ đường cong phủ kín mặt phẳng, và trong mỗi hình các đường cong loại này cắt các đường cong loại kia theo góc vuông. Các đường dòng ở góc là các đường cong $2xy = \text{const}$, và các đường sức ở mép tấm là các parabol. Chương này chỉ ra rằng cả hai đến từ một nguồn: một hàm của một biến phức.

::: figure fig:anf-opening {fig=f4-01-opening width=1}
(a) Một chất lưu lí tưởng chảy vào một góc vuông giữa một sàn và một tường. Các đường dòng là các hypebol $2xy = \text{const}$, một trong số đó có màu nhấn; chất lưu đi xuống dọc theo tường, rẽ và rời đi dọc theo sàn, và nó đứng yên ở góc (chấm). (b) Mép của một tấm mỏng tích điện nằm dọc nửa trục $x$ âm. Các mặt đẳng thế (nét đứt) và các đường sức (có mũi tên) là hai họ parabol quanh mép, và các đường sức rời tấm sát nhau hơn ở gần mép.
:::

F3 dùng các số phức $z = x + iy$ cho các dao động: một mũi tên quay mà bóng của nó là chuyển động. Ở đây một số phức là một điểm của mặt phẳng, và một hàm $w = f(z)$ chuyển mỗi điểm tới một điểm mới. Một hàm loại này, có đạo hàm như nhau theo mọi hướng, là một *hàm giải tích* (math3:N5). Yêu cầu này nghe có vẻ yếu, nhưng nó mạnh: phần thực và phần ảo của hàm đều phải thỏa mãn phương trình Laplace của F3, và các đường mức của chúng phải cắt nhau theo góc vuông. Đó là hai tính chất của một thế và các đường sức của nó trong một miền không có điện tích, hoặc của thế và các đường dòng của một dòng chảy êm. Một hàm giải tích cho cả hai họ cùng một lúc.

Chương này trước hết vẽ các hàm như các ánh xạ của mặt phẳng và hỏi một đạo hàm phức phải là gì (@sec:anf-maps, @sec:anf-derivative). Sau đó chương biến đạo hàm thành các phương trình Cauchy-Riemann và tìm điện trường của các điện tích dây bằng một công thức, thế phức (@sec:anf-potentials). Nửa sau của chương dựng các dòng nước quanh một hình trụ (@sec:anf-flows), mang một trường đã giải sang một hình dạng mới bằng một ánh xạ bảo giác (@sec:anf-conformal), tìm điện trường ở một mép và trong một cáp đồng trục (@sec:anf-edges), và đo bản đồ của một thế trên một tờ giấy phủ than chì (@lab:anf-graphite-potential).

Math 3.0 cho các chứng minh. Hàm giải tích, các phương trình Cauchy-Riemann và ánh xạ bảo giác có trong math3:N5, phương trình Laplace trong mặt phẳng có trong math3:N9, và quy tắc dây chuyền cho hai biến có trong math3:N2. Ở đây mỗi kết quả đi kèm một hình hoặc một lập luận ngắn, và mỗi phương pháp kết thúc bằng một con số mà bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ một hàm của một biến phức như một ánh xạ của một lưới, cho $z^2$, $1/z$ và $e^z$, và nói ở đâu $\ln z$ và $\sqrt{z}$ cần một lát cắt;
- kiểm tra một hàm bằng các phương trình Cauchy-Riemann, tính đạo hàm phức của nó, và đọc đạo hàm như một phép quay và một phép giãn của một hình vuông nhỏ;
- chỉ ra rằng hai phần của một hàm giải tích thỏa mãn phương trình Laplace và cắt nhau theo góc vuông, và dùng chúng làm thế và các đường sức của một trường trong mặt phẳng;
- viết thế phức của các điện tích dây, và tìm điện trường từ đạo hàm của nó;
- viết thế phức của một dòng đều, một nguồn, một xoáy và dòng chảy qua một hình trụ, và tìm tốc độ và áp suất từ nó;
- mang một trường đã giải sang một hình dạng mới bằng một ánh xạ bảo giác, và tìm điện trường ở một mép và điện dung của một cáp đồng trục;
- đo bản đồ của một thế trên một tờ giấy phủ than chì và so sánh nó với ánh xạ $\ln z$.

## Bạn đã sẵn sàng chưa?

Chương này dùng các số phức của F3, Chương 1, các đạo hàm riêng và gradient của F3, Chương 5, và toán tử Laplace của F3, Chương 6. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của F3 mà câu hỏi nêu tên.

::: check chk:anf-ready
1. Viết $-1 - i$ dưới dạng cực $re^{i\theta}$ với $-\pi < \theta \le \pi$. (F3, Chương 1, Số phức)
2. Tính $(2 + i)(1 - 3i)$, và viết $1/(1 + i)$ dưới dạng $a + ib$. (F3, Chương 1, Số phức)
3. Với $u = x^2 - y^2$, tìm $\partial u/\partial x$, $\partial u/\partial y$ và $\nabla^2 u$. (F3, Chương 6, Toán tử Laplace)
4. Tìm gradient của $\ln s$, với $s = \sqrt{x^2 + y^2}$ là khoảng cách tới gốc tọa độ. (F3, Chương 5, Gradient)
5. Một điểm chuyển động trên đường tròn $(x, y) = (\cos t, \sin t)$. Tìm tốc độ thay đổi $\mathrm{d}\phi/\mathrm{d}t$ của hàm $\phi = xy$ dọc theo nó. (F3, Chương 5, Gradient)
:::

## Dự đoán

::: figure fig:anf-predict {fig=f4-01-predict width=0.8}
(a) Đường thẳng $x = 1$ của mặt phẳng $z$ (màu nhấn) và một hình vuông nhỏ cạnh $0{,}2$ có tâm tại $z_0 = 1 + 0{,}5i$. (b) Mặt phẳng $w$, nơi ánh xạ $w = z^2$ đưa chúng tới. Điểm $1$ nằm yên tại chỗ.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi này về @fig:anf-predict. Ánh xạ $w = z^2$ bình phương mỗi điểm của đường thẳng $x = 1$. Ảnh của đường thẳng là một đường thẳng, một đường tròn hay một đường cong khác, và nó cắt trục ảo ở đâu? Và ảnh của hình vuông nhỏ có còn gần một hình vuông không, hay nó bị kéo méo đi? @ex:anf-square-line trả lời câu hỏi thứ nhất, và @sec:anf-derivative trả lời câu hỏi thứ hai.
