---
title: Màu sắc và ánh sáng
source: content/B1-physics-of-everyday-things/10-colour-and-light/index.md
source_hash: "0e9086cd"
translator: agent
reviewed_by: ""
---

::: figure fig:col-opening {fig=b1-10-opening width=1}
Một cầu vồng kép nhìn thấy khi Mặt Trời ở thấp sau lưng người quan sát. Bóng đầu của người quan sát rơi vào điểm đối Mặt Trời, dưới đường chân trời. Cung chính sáng là một đường tròn quanh điểm này ở góc $\qty{42}{°}$, với màu đỏ ở phía ngoài. Cung phụ mờ hơn ở góc $\qty{51}{°}$, với màu đỏ ở phía trong. Dải trời giữa hai cung tối hơn vùng trời bên trong cầu vồng chính. Hình được vẽ từ hình học của các cung, không phải từ một bức ảnh.
:::

Sau một cơn mưa rào mùa hè, Mặt Trời ló ra ở thấp sau lưng bạn, và một cung nhiều màu hiện lên trên màn mưa phía trước. Thường có một cầu vồng thứ hai, mờ hơn, nằm bên ngoài cầu vồng thứ nhất, với các màu theo thứ tự ngược lại. Vùng trời giữa hai cung trông tối hơn vùng trời xung quanh. Bây giờ hãy nhìn xuống và tìm bóng đầu của bạn. Chỉ một tay vào cái bóng và tay kia vào đỉnh cung. Góc giữa hai tay bạn khoảng $\qty{42}{°}$, dù bạn đứng ở đâu và dù cơn mưa lớn đến đâu. @fig:col-opening đánh dấu góc này.

Vậy câu hỏi của chương này là: vì sao cầu vồng luôn ở cùng một góc tính từ bóng đầu của bạn? Câu trả lời ghép ba sự thật. Ánh sáng Mặt Trời là hỗn hợp của nhiều màu. Nước làm lệch mỗi màu một lượng hơi khác nhau. Và ánh sáng đi vào một giọt tròn, phản xạ một lần bên trong rồi đi ra lại sẽ dồn lại gần một góc. Góc đó chỉ phụ thuộc vào việc nước làm lệch ánh sáng mạnh đến đâu, không phụ thuộc vào kích thước của giọt.

Ta bắt đầu với chính ánh sáng: một màu là gì, ánh sáng Mặt Trời chứa những gì, và mắt phân loại nó bằng ba loại tế bào như thế nào. Rồi ta xem vì sao bầu trời màu lam và Mặt Trời lúc lặn màu đỏ, điều này đến từ cách không khí tán xạ ánh sáng. Tiếp theo ta theo một tia sáng vào nước, nơi nó bị lệch và tách thành các màu. Với các mảnh ghép này ta dựng cầu vồng, từng tia một. Cuối cùng, ta xem một màn hình tạo ra mọi màu từ ba màu như thế nào, và vì sao sơn trộn theo một cách khác.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả ánh sáng trắng như một hỗn hợp các bước sóng, và đọc phổ của Mặt Trời từ dữ liệu;
- giải thích thị giác màu bằng ba loại tế bào nón, và nói vì sao hai phổ khác nhau có thể trông giống nhau;
- giải thích bầu trời lam và hoàng hôn đỏ bằng sự tán xạ tăng theo $1/\lambda^4$, và màu trắng của mây;
- tìm mức không khí làm Mặt Trời mờ đi từ độ sâu quang học và khối khí quyển;
- dùng định luật Snell và chiết suất của nước để theo một tia qua một mặt phân cách, và tìm góc giới hạn;
- suy ra góc cầu vồng từ độ lệch nhỏ nhất của một tia trong một giọt, và giải thích cầu vồng thứ hai và dải tối;
- giải thích một màn hình tạo màu từ đỏ, lục và lam như thế nào, và vì sao sơn trộn theo một cách khác.

## Bạn đã sẵn sàng chưa?

Chương này dùng mối liên hệ giữa tốc độ, tần số và bước sóng của một sóng. Nó cũng dùng hàm sin và hàm ngược của nó, hàm mũ và giá trị nhỏ nhất của một hàm. Hãy thử các câu hỏi. Nếu một câu trả lời sai, hãy đọc lại chỗ được ghi sau câu hỏi.

::: check chk:col-ready
1. Ánh sáng đi với tốc độ $\const{c}$. Tần số của ánh sáng có bước sóng $\qty{500}{nm}$ là bao nhiêu? (@eq:mus-wave-speed)
2. $\sin 30^\circ$ bằng bao nhiêu? Góc nào giữa $0^\circ$ và $90^\circ$ có sin bằng $0{,}75$? (Math 3.0, S19 Lượng giác)
3. $e^{-1}$ bằng bao nhiêu, lấy hai chữ số? $e^{-x}$ giảm đi bao nhiêu lần khi $x$ tăng thêm 1? (Math 3.0, S18 Hàm mũ và lôgarit)
4. Với $x$ nào thì $f(x) = x^2 - 4x$ có giá trị nhỏ nhất, và giá trị đó bằng bao nhiêu? (Math 3.0, N1 Giải tích)
:::

## Dự đoán

Đổ đầy nước vào một cái cốc trong và khuấy vào vài giọt sữa. Trong một phòng tối, chiếu đèn pin xuyên qua cốc từ một bên. Trước khi đọc tiếp, hãy viết ra các dự đoán của bạn. Cốc có màu gì khi bạn nhìn nó từ bên cạnh, ngang qua chùm sáng? Vệt sáng của đèn pin trên một tấm bìa sau cốc có màu gì? Hãy đoán thêm một điều. Đặt một đồng xu dưới đáy một cái cốc sứ rỗng, và lùi đầu lại cho tới khi đồng xu vừa khuất sau miệng cốc. Một người bạn rót nước vào cốc. Đồng xu có còn khuất không? @sec:col-scattering trả lời câu hỏi thứ nhất, và @sec:col-refraction trả lời câu hỏi thứ hai.
