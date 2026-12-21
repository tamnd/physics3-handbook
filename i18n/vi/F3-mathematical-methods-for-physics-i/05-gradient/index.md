---
title: Trường và gradient
source: content/F3-mathematical-methods-for-physics-i/05-gradient/index.md
source_hash: "1e73f315"
translator: agent
reviewed_by: ""
---

::: figure fig:grd-opening {fig=f3-05-opening width=1}
(a) Một mô hình nhiệt độ trong một căn phòng \qty{5.0}{m} nhân \qty{4.0}{m}, ở độ cao của mặt bàn, như một camera nhiệt trên trần nhà nhìn thấy. Một lò sưởi đặt ở bức tường bên trái và một cửa sổ chiếm phần giữa bức tường bên phải. Màu xám đậm hơn là ấm hơn, và các đường mảnh nối các điểm có cùng nhiệt độ, cách nhau một độ, với một vài giá trị của chúng tính bằng °C. Các mũi tên nhỏ cho thấy nhiệt truyền theo hướng nào và nhanh đến đâu, và đường màu nhấn đi theo một đường truyền của nhiệt từ lò sưởi tới cửa sổ. Mũi tên đậm cho thấy dòng nhiệt tại điểm D, gần cửa ra vào. (b) Nhiệt độ dọc theo đường giữa căn phòng, từ lò sưởi tới cửa sổ.
:::

Đặt một cái chảo nguội lên một bếp nóng, và nhiệt truyền từ bếp vào chảo. Với hai vật, hướng truyền thật dễ thấy: từ vật nóng sang vật lạnh. Bây giờ hãy đứng trong một căn phòng vào mùa đông, với một lò sưởi ở một bức tường và một cửa sổ ở bức tường kia. Mỗi điểm của không khí có nhiệt độ riêng: khoảng \qty{27}{°C} cạnh lò sưởi, khoảng \qty{13}{°C} ở mặt kính của cửa sổ, và gần \qty{19}{°C} ở giữa phòng. Tại điểm D gần cửa ra vào, nhiệt truyền theo hướng nào? Về phía cửa sổ, nơi lạnh nhất? Ra xa lò sưởi? Và nhanh đến đâu?

@fig:grd-opening a trả lời bằng một hình vẽ. Nhiệt độ là một con số tại mỗi điểm của căn phòng, và bản đồ của nó trông giống bản đồ của một ngọn đồi, với lò sưởi là đỉnh và cửa sổ là một thung lũng. Tại mỗi điểm, nhiệt truyền theo hướng mà nhiệt độ giảm nhanh nhất, như nước chảy xuống theo đường dốc nhất trên một ngọn đồi. Vậy nhiệt không đi thẳng tới cửa sổ: tại D nó truyền gần như dọc theo bức tường có cửa ra vào. Nó đi cắt ngang các đường cùng nhiệt độ, vuông góc với chúng, và nó truyền nhanh nhất ở nơi các đường gần nhau nhất. Mũi tên chỉ theo hướng tăng nhanh nhất, với độ dài bằng tốc độ tăng đó, là gradient của nhiệt độ. Nhiệt truyền xuôi theo chiều giảm của gradient.

Một đại lượng có một giá trị tại mỗi điểm của không gian là một trường. Nhiệt độ của một căn phòng, áp suất của không khí và độ cao của mặt đất là các trường có một con số tại mỗi điểm. Gió, dòng chảy của một con sông và lực hút của trọng trường là các trường có một mũi tên tại mỗi điểm. Chương này chỉ cho bạn cách vẽ cả hai loại, dưới dạng bản đồ đồng mức và dưới dạng mũi tên và đường sức, và cách đọc chúng. Sau đó chương xây dựng gradient từ các độ dốc theo các trục. Chương dùng nó để tìm tốc độ thay đổi dọc theo một đường đi bất kì, như với một người đi bộ đường núi hay một máy bay không người lái. Cuối cùng, chương cho lực hấp dẫn, lực của một lò xo và lực của áp suất không khí từ thế năng của chúng, bằng trừ một gradient. Mỗi lực loại này hướng xuống theo độ dốc lớn nhất của năng lượng của nó.

Math 3.0 cho các chứng minh. Đạo hàm riêng có trong math3:N2, Chương 4, quy tắc đạo hàm hàm hợp trong Chương 5, và gradient cùng các tập mức của một hàm trong Chương 4 và 8. Ở đây mỗi trường đến từ một căn phòng, một ngọn đồi, một con sông hay không khí. Trong mục cuối, bạn tính gradient của một ngọn núi thật từ các độ cao mà một radar trên tàu con thoi đã đo. Trong bài thực hành, bạn mang một chiếc điện thoại lên một cầu thang bộ và đọc khí áp kế của nó ở mỗi tầng. Gradient của áp suất cho bạn khối lượng riêng của không khí.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả một nhiệt độ, một áp suất hay một độ cao như một trường vô hướng, vẽ nó thành một bản đồ đồng mức, và tìm các đạo hàm riêng của nó;
- mô tả một cơn gió, một dòng chảy hay một lực như một trường vectơ, và vẽ nó bằng các mũi tên và bằng các đường sức;
- tính gradient của một trường và đọc nó: hướng của nó là hướng tăng nhanh nhất, độ dài của nó là tốc độ tăng đó, và nó cắt các đường đồng mức theo một góc vuông;
- tính một đạo hàm theo hướng và tốc độ thay đổi dọc theo một đường đi;
- tìm một lực bằng trừ gradient của thế năng của nó;
- tính gradient của một lưới các độ cao đo được, kèm một ước lượng sai số của nó;
- đo gradient áp suất của không khí trong một cầu thang bộ bằng khí áp kế của một chiếc điện thoại, và tìm khối lượng riêng của không khí.

## Bạn đã sẵn sàng chưa?

Chương này dùng vectơ và tích vô hướng từ Chương 1, đạo hàm và sai phân trung tâm từ Chương 2, và các khái niệm thế năng và áp suất của vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi. Nếu một câu trả lời sai, hãy đọc phần của chương hoặc của S15 được nêu sau câu hỏi.

::: check chk:grd-ready
1. Tìm đạo hàm của $f(x) = 3x^2 - 2x$ tại $x = 2$, và đạo hàm của $e^{-x^2}$. (Chương 2, đạo hàm)
2. Cho các vectơ $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$ và $\mathbf{b} = \hat{\mathbf{x}}$. Tìm độ dài của $\mathbf{a}$, tích vô hướng $\mathbf{a} \cdot \mathbf{b}$ và góc giữa chúng. (Chương 1, tích vô hướng)
3. Tìm vectơ đơn vị theo hướng của $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$. (Chương 1, vectơ đơn vị)
4. Một quả bóng khối lượng \qty{0.50}{kg} được nâng lên \qty{2.0}{m}. Tìm độ thay đổi thế năng của nó. (S15, thế năng)
5. Một lực \qty{50}{N} đẩy lên một diện tích \qty{0.010}{m^2}. Tìm áp suất. (S15, áp suất)
:::

## Dự đoán

::: figure fig:grd-predict {fig=f3-05-predict width=0.8}
Một bản đồ đồng mức của một ngọn đồi, với các đường đồng mức cách nhau \qty{20}{m} độ cao. Các điểm A, B và C nằm trên ngọn đồi, và các mũi tên tại A chỉ ba hướng: dọc theo đường đồng mức, cắt thẳng góc qua nó, và xiên một góc với nó.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho các câu hỏi này về @fig:grd-predict. Tại điểm nào trong ba điểm mặt đất dốc nhất, và tại điểm nào ít dốc nhất? Bạn đổ nước lên mặt đất tại A. Nước bắt đầu đi theo mũi tên nào trong ba mũi tên? Một học sinh nói rằng mặt đất dốc nhất tại điểm cao nhất, vì độ cao lớn nhất ở đó. Học sinh đó có đúng không? @sec:grd-gradient cho các câu trả lời, và @exr:grd-predict-check yêu cầu bạn kiểm tra chúng bằng các con số.
