---
title: Đa thức Legendre và hàm điều hòa cầu
source: content/F4-mathematical-methods-for-physics-ii/09-legendre/index.md
source_hash: "e39b6314"
translator: agent
reviewed_by: ""
---

La bàn chỉ hướng bắc vì Trái Đất là một nam châm, nhưng không phải nam châm đơn giản. Một nam châm nhỏ đặt ở tâm sẽ cho từ trường ở hai cực mạnh gấp đôi ở xích đạo. Từ trường thật ở mặt đất yếu nhất trên Nam Mỹ, \qty{22.1}{\mu T}, và mạnh nhất trên đại dương phía nam Australia, \qty{66.6}{\mu T}. Tỉ số ấy là ba, không phải hai (@fig:lgd-opening). Trường Địa từ Quy chiếu Quốc tế mô tả từ trường này cho năm 2025 bằng 195 con số [@beggan2026]. Làm sao vài trăm con số mô tả được từ trường trên cả hành tinh? Và chỗ phình của Trái Đất hiện ra thế nào trong quỹ đạo vệ tinh?

::: figure fig:lgd-opening {fig=f4-09-opening width=1}
Độ lớn từ trường Trái Đất ở mặt đất năm 2025, trên bản đồ với kinh độ theo chiều ngang và vĩ độ theo chiều dọc, tính từ 195 hệ số của IGRF-14 (`igrf14`). Màu xám đổi bậc sau mỗi \qty{5}{\mu T}, và các đường là những độ lớn 30, 40, 50 và \qty{60}{\mu T}. (a) Toàn bộ mô hình, từ \qty{22.1}{\mu T} trên Nam Mỹ tới \qty{66.6}{\mu T} phía nam Australia (chấm). (b) Chỉ ba hệ số đầu, tức một nam châm nghiêng đặt ở tâm. Từ trường của nó đi từ \qty{29.7}{\mu T} trên xích đạo của nó tới \qty{59.5}{\mu T} tại hai cực (dấu chữ thập).
:::

Câu trả lời bắt đầu từ phương trình Laplace. Phía trên mặt đất hầu như không có dòng điện, nên từ trường là gradien của một thế thỏa mãn $\nabla^2 V = 0$. Trên mặt cầu, phương trình tách biến được trong tọa độ cầu. Mỗi nghiệm tách biến là một lũy thừa của khoảng cách nhân với một hình trên mặt cầu. Những hình có trục đối xứng là các đa thức Legendre, mà Chương 8 đã gặp dưới dạng các mode của một bài toán Sturm-Liouville.

Trước hết chương này tách biến phương trình (@sec:lgd-spherical) và dựng các đa thức từ một hàm sinh duy nhất (@sec:lgd-polynomials). Hàm ấy cũng khai triển được $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$. Khi đó mọi nhóm điện tích, nhìn từ xa, giống tổng của một đơn cực, một lưỡng cực và một tứ cực, mỗi phần giảm theo khoảng cách nhanh hơn phần trước (@sec:lgd-multipoles). Tiếp theo là các mặt cầu giữ ở một thế cho trước, nằm trong điện trường đều và nằm gần một điện tích (@sec:lgd-spheres). Hàm điều hòa cầu thêm vào chiều quay quanh trục (@sec:lgd-harmonics), và cùng với chúng là từ trường và hình dạng Trái Đất (@sec:lgd-earth). Một bài thực hành dùng điện thoại so sánh từ trường nơi bạn sống với mô hình (@sec:lgd-compass-lab), và @sec:lgd-misconceptions gom lại sáu sai lầm phổ biến.

Math 3.0 cho các chứng minh. Hàm Legendre và hàm điều hòa cầu có trong math3:N23, còn phương trình Laplace trong quả cầu có trong math3:N9. Ở đây mỗi kết quả kết thúc bằng một thế, một điện tích hay một từ trường mà bạn đo được.

## Mục tiêu

Sau chương này bạn có thể:

- tách biến phương trình Laplace trong tọa độ cầu, và giải các bài toán có trục đối xứng bằng đa thức Legendre;
- dùng hàm sinh của $1/\lvert\mathbf{r} - \mathbf{r}'\rvert$ và tính trực giao của các $P_\ell$;
- khai triển một thế theo các đa cực, và đọc ra đơn cực, lưỡng cực và tứ cực;
- tìm thế gần một mặt cầu giữ ở thế cho trước, nằm trong điện trường đều và nằm gần một điện tích;
- dùng hàm điều hòa cầu, và nói rõ cách chuẩn hóa của địa từ học khác cách chuẩn hóa của cơ học lượng tử ở đâu;
- tính từ trường Trái Đất từ các hệ số IGRF, so sánh nó với số đo của điện thoại ở nhà, và đọc $J_2$ từ sự quay của một quỹ đạo.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ đã học. Hãy thử các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi nêu tên.

::: check chk:lgd-ready
1. Dùng toán tử Laplace trong tọa độ cầu để chứng tỏ cả $f = r\cos\theta$ lẫn $f = \cos\theta/r^2$ đều có $\nabla^2 f = 0$ khi $r > 0$. (F3, Chương 9, Toán tử Laplace)
2. Kiểm tra rằng $P_3 = \tfrac{1}{2}(5x^3 - 3x)$ là nghiệm của $\bigl((1 - x^2)X'\bigr)' + 12X = 0$. (Chương 8, Các mode đa thức)
3. Khai triển $(1 + u)^{-1/2}$ theo lũy thừa của $u$ tới $u^2$. (F3, Chương 2, Chuỗi Taylor)
4. Một điện tích \qty{1.0}{nC} đặt tại gốc tọa độ, và một điện tích \qty{-1.0}{nC} cách nó \qty{1.0}{cm}. Tìm thế trên đường thẳng qua hai điện tích, cách trung điểm của chúng \qty{20}{cm} về phía điện tích dương, tính chính xác và tính theo công thức lưỡng cực. (E1, Chương 4, Điện thế)
5. Một hình $f(x)$ trên $-1 < x < 1$ là tổng của các mode $X_n$ trực giao với hàm trọng $1$. Viết hệ số $c_n$ dưới dạng tỉ số của hai tích phân. (Chương 8, Khai triển theo mode)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn cho câu hỏi về @fig:lgd-predict. Quả cầu làm cong điện trường gần nó. Ngay sát bên ngoài mặt cầu, điện trường tại P lớn hơn $E_0$, bằng $E_0$ hay nhỏ hơn? Còn tại Q thì sao? Nước chảy qua một quả cầu chảy nhanh nhất ở phía trên đỉnh, gấp 1,5 lần tốc độ ở xa. Điện trường có làm như vậy không? @exr:lgd-predict-check trả lời câu này bằng số.

::: figure fig:lgd-predict {fig=f4-09-predict width=0.8}
Một quả cầu kim loại trong điện trường đều $E_0$ hướng sang phải, vẽ bằng các đường sức như trước khi đặt quả cầu vào. Điểm P nằm trên mặt cầu, nơi điện trường đâm thẳng vào nó, còn Q nằm trên mặt cầu ở đỉnh, cách P một phần tư vòng.
:::
