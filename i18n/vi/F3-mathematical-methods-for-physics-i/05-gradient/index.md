---
title: Trường và gradient
source: content/F3-mathematical-methods-for-physics-i/05-gradient/index.md
source_hash: "a73eb40f"
translator: agent
reviewed_by: ""
---

::: figure fig:grd-opening {fig=f3-05-opening width=1}
(a) Mô hình nhiệt độ trong một căn phòng \qty{5.0}{m} nhân \qty{4.0}{m}, ở độ cao của mặt bàn, giống như hình ảnh từ một camera nhiệt gắn trên trần nhà. Lò sưởi đặt ở bức tường bên trái, cửa sổ chiếm phần giữa bức tường bên phải. Chỗ xám đậm hơn thì ấm hơn. Các đường mảnh nối những điểm có cùng nhiệt độ, đường nọ cách đường kia một độ, một vài đường có ghi giá trị tính bằng °C. Các mũi tên nhỏ cho thấy nhiệt truyền theo hướng nào và nhanh đến đâu, và đường màu nhấn là một đường nhiệt truyền từ lò sưởi tới cửa sổ. Mũi tên đậm là dòng nhiệt tại điểm D, gần cửa ra vào. (b) Nhiệt độ dọc theo đường giữa căn phòng, từ lò sưởi tới cửa sổ.
:::

Đặt một cái chảo nguội lên bếp nóng, nhiệt sẽ truyền từ bếp vào chảo. Với hai vật, chiều truyền nhiệt thật dễ thấy: từ vật nóng sang vật lạnh. Một căn phòng vào mùa đông thì khó hơn. Phòng có lò sưởi ở một bức tường, cửa sổ ở bức tường đối diện, và không có "vật lạnh" nào riêng biệt cả. Không khí ở mỗi điểm có nhiệt độ riêng: khoảng \qty{27}{°C} cạnh lò sưởi, khoảng \qty{13}{°C} ở mặt kính của cửa sổ, và gần \qty{19}{°C} ở giữa phòng. Tại điểm D gần cửa ra vào, nhiệt truyền theo hướng nào, và nhanh đến đâu?

@fig:grd-opening a trả lời bằng một hình vẽ. Tại mỗi điểm trong phòng, nhiệt độ là một con số. Bản đồ nhiệt độ trông giống bản đồ một ngọn đồi, với lò sưởi là đỉnh và cửa sổ là thung lũng. Tại mỗi điểm, nhiệt truyền theo hướng mà nhiệt độ giảm nhanh nhất, như nước trên đồi chảy xuống theo lối dốc nhất. Vì vậy nhiệt không đi thẳng tới cửa sổ: tại D, nhiệt truyền gần như dọc theo bức tường có cửa ra vào. Đường truyền của nhiệt vuông góc với các đường cùng nhiệt độ, và nhiệt truyền nhanh nhất ở nơi các đường này sát nhau nhất. Bây giờ hãy vẽ một mũi tên chỉ hướng nhiệt độ tăng nhanh nhất, có độ dài bằng tốc độ tăng đó. Mũi tên này là gradient của nhiệt độ, và nhiệt truyền ngược chiều gradient.

Một đại lượng có giá trị tại mỗi điểm của không gian được gọi là một trường. Với nhiệt độ trong phòng, áp suất không khí hay độ cao mặt đất, giá trị tại mỗi điểm là một con số. Với gió, dòng nước sông hay lực hút của trọng trường, giá trị tại mỗi điểm là một mũi tên. Trong chương này, bạn học cách vẽ và cách đọc cả hai loại, bằng bản đồ đồng mức hoặc bằng mũi tên và đường sức. Sau đó, bạn lập gradient từ các độ dốc theo các trục. Nhờ gradient, bạn tìm được tốc độ thay đổi dọc theo một đường đi bất kì, của một người leo núi hay một máy bay không người lái. Cuối cùng, bạn tìm lực từ thế năng: lực bằng gradient của thế năng, lấy dấu trừ. Trọng lực của một hòn đá và lực kéo của một lò xo đều hướng theo chiều thế năng giảm nhanh nhất, còn không khí bị đẩy theo chiều áp suất giảm nhanh nhất.

Các chứng minh có trong Math 3.0. Đạo hàm riêng ở math3:N2, Chương 4, quy tắc đạo hàm hàm hợp trong Chương 5, và gradient cùng các tập mức của một hàm trong Chương 4 và 8. Ở đây, mỗi trường đều gắn với một căn phòng, một ngọn đồi, một con sông hay với không khí. Trong @sec:grd-maps, bạn tính gradient của một ngọn núi thật từ các độ cao do radar trên tàu con thoi đo được. Trong bài thực hành, bạn mang điện thoại leo cầu thang bộ và đọc khí áp kế ở mỗi tầng. Từ gradient của áp suất, bạn tìm được khối lượng riêng của không khí.

## Mục tiêu

Sau chương này bạn có thể:

- mô tả nhiệt độ, áp suất hay độ cao như một trường vô hướng, vẽ trường đó thành bản đồ đồng mức, và tìm các đạo hàm riêng;
- mô tả gió, dòng chảy hay lực như một trường vectơ, và vẽ trường đó bằng các mũi tên và bằng các đường sức;
- tính gradient của một trường và hiểu ý nghĩa của nó: gradient chỉ hướng tăng nhanh nhất, có độ dài bằng tốc độ tăng đó, và vuông góc với các đường đồng mức;
- tính đạo hàm theo hướng và tốc độ thay đổi dọc theo một đường đi;
- tìm lực bằng cách lấy gradient của thế năng rồi đổi dấu;
- tính gradient từ một lưới độ cao đo được, và ước lượng sai số;
- đo gradient áp suất của không khí trong một cầu thang bộ bằng khí áp kế của điện thoại, và tìm khối lượng riêng của không khí.

## Bạn đã sẵn sàng chưa?

Chương này dùng vectơ và tích vô hướng từ Chương 1, đạo hàm và sai phân trung tâm từ Chương 2, và các khái niệm thế năng và áp suất của vật lí phổ thông (S15). Hãy thử trả lời các câu hỏi sau. Nếu sai câu nào, hãy đọc lại phần được ghi sau câu hỏi đó.

::: check chk:grd-ready
1. Tìm đạo hàm của $f(x) = 3x^2 - 2x$ tại $x = 2$, và đạo hàm của $e^{-x^2}$. (Chương 2, đạo hàm)
2. Cho các vectơ $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$ và $\mathbf{b} = \hat{\mathbf{x}}$. Tìm độ dài của $\mathbf{a}$, tích vô hướng $\mathbf{a} \cdot \mathbf{b}$ và góc giữa chúng. (Chương 1, tích vô hướng)
3. Tìm vectơ đơn vị theo hướng của $\mathbf{a} = 3\hat{\mathbf{x}} + 4\hat{\mathbf{y}}$. (Chương 1, vectơ đơn vị)
4. Một quả bóng khối lượng \qty{0.50}{kg} được nâng lên \qty{2.0}{m}. Tìm độ biến thiên thế năng của nó. (S15, thế năng)
5. Một lực \qty{50}{N} ép lên diện tích \qty{0.010}{m^2}. Tìm áp suất. (S15, áp suất)
:::

## Dự đoán

::: figure fig:grd-predict {fig=f3-05-predict width=0.8}
Bản đồ đồng mức của một ngọn đồi, hai đường liền nhau chênh nhau \qty{20}{m} độ cao. Các điểm A, B và C nằm trên ngọn đồi. Các mũi tên tại A chỉ ba hướng: dọc theo đường đồng mức, vuông góc với nó, và xiên góc với nó.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời cho các câu hỏi sau về @fig:grd-predict. Trong ba điểm, mặt đất dốc nhất ở đâu, và thoải nhất ở đâu? Bạn đổ nước xuống đất tại A. Nước bắt đầu chảy theo mũi tên nào trong ba mũi tên? Một học sinh nói rằng mặt đất dốc nhất tại điểm cao nhất, vì ở đó độ cao lớn nhất. Bạn ấy nói có đúng không? Câu trả lời có trong @sec:grd-gradient, và trong @exr:grd-predict-check bạn sẽ kiểm tra lại bằng số.
