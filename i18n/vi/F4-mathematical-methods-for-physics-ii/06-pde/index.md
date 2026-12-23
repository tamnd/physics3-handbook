---
title: Các phương trình của vật lí
source: content/F4-mathematical-methods-for-physics-ii/06-pde/index.md
source_hash: "dffa1498"
translator: agent
reviewed_by: ""
---

Nhỏ một giọt phẩm màu thực phẩm vào cốc gelatin đã đông rồi quan sát sau một giờ, một ngày và ba ngày (@fig:pde-opening). Đám mây xanh lớn dần, nhưng không lớn với tốc độ đều. Sau một ngày đám mây rộng khoảng \qty{8.4}{mm}, còn sau ba ngày chỉ \qty{14.4}{mm}, không gấp ba. Bình phương độ rộng tăng tỉ lệ với thời gian. Vì sao màu lan theo cách này, trong khi một cú gảy trên dây đàn guitar chạy đi với tốc độ cố định? Và vì sao nhiệt, mực, sợi dây và thế của điện tích chỉ tuân theo ba loại phương trình?

::: figure fig:pde-opening {fig=f4-06-opening width=1}
Giọt phẩm màu thực phẩm trong gelatin đã đông, chất ngăn chất lỏng chảy. (a) tới (c) Giọt màu trong cốc rộng \qty{70}{mm} sau một giờ, một ngày và ba ngày, vẽ cùng tỉ lệ. Chỗ có nhiều thuốc nhuộm hơn được tô đậm hơn, mỗi giọt đo so với tâm của chính nó, và vòng tròn đánh dấu độ rộng $\sigma$. (d) Bình phương độ rộng theo thời gian. Các điểm nằm trên đường thẳng $\sigma^2 = \sigma_0^2 + 2Dt$, với $\sigma_0 = \qty{1.0}{mm}$ và $D = \qty{4.0e-10}{m^2/s}$, nên độ rộng tăng theo căn bậc hai của thời gian.
:::

Vì sao phải quan tâm đến một giọt màu? Cùng quy tắc ấy làm nhiệt lan trong nồi, đường lan trong trà và oxy lan vào tế bào. Nó mang cái lạnh mùa đông xuống lòng đất. Trong mỗi trường hợp, có một đại lượng được bảo toàn, và nó chảy từ nơi có nhiều tới nơi có ít. Hai điều ấy cho một phương trình, phương trình khuếch tán. Phương trình có đạo hàm bậc nhất theo thời gian và đạo hàm bậc hai theo không gian, và các nghiệm lan ra và trơn dần.

Sợi dây, cột không khí và mặt trống tuân theo quy tắc thứ hai. Phương trình của chúng có đạo hàm bậc hai theo thời gian, vì định luật Newton cho gia tốc. Các nghiệm chạy với tốc độ cố định và giữ nguyên dạng. Khi không còn gì thay đổi theo thời gian, cả hai quy tắc để lại phương trình thứ ba, phương trình Laplace. Nó đúng cho nhiệt độ dừng của bức tường, thế của các điện tích và dòng nước thấm qua cát. Như vậy ba phương trình bao quát phần lớn vật lí cổ điển. Mỗi phương trình cần dữ kiện bổ sung riêng, ở điểm khởi đầu và trên biên, để chọn ra một đáp số.

Chương này trước hết rút ra phương trình khuếch tán từ định luật bảo toàn và định luật thông lượng. Từ đó ta tìm ra căn bậc hai ở phần mở đầu (@sec:pde-diffusion). Định luật Newton áp cho một đoạn dây cho phương trình sóng, mà nghiệm là hai dạng chạy xa nhau (@sec:pde-wave). Trạng thái dừng của cả hai là nghiệm của phương trình Laplace và phương trình Poisson (@sec:pde-laplace). Mỗi phương trình cần giá trị ban đầu, giá trị trên biên hoặc cả hai. Một lập luận năng lượng cho biết khi nào chúng cho đúng một đáp số (@sec:pde-conditions). Sau đó mọi phân bố đầu lan ra như một tổng các hàm Gauss, và sóng nhiệt theo năm đi xuống lòng đất ở năm độ sâu tại Nebraska (@sec:pde-spreading). Trên lưới, mỗi đạo hàm thành một hiệu, và phương trình nhiệt có một bước thời gian ổn định lớn nhất (@sec:pde-grids). Trong bài thực hành, bạn chụp giọt màu ở phần mở đầu trong ba ngày và khớp hệ số khuếch tán của nó (@sec:pde-dye-lab). Chương kết thúc với những lỗi hay gặp (@sec:pde-misconceptions).

Math 3.0 cho các chứng minh. Phương trình truyền nhiệt, phương trình sóng, phương trình Laplace, các bài toán có đúng một đáp số và sai phân hữu hạn có trong math3:N9. Ở đây mỗi phương trình xuất phát từ một định luật vật lí, còn mỗi nghiệm kết thúc bằng con số bạn có thể kiểm tra.

## Mục tiêu

Sau chương này bạn có thể:

- rút ra phương trình khuếch tán từ định luật bảo toàn và định luật thông lượng, và phương trình sóng từ định luật Newton cho sợi dây;
- viết phương trình Laplace và phương trình Poisson của nhiệt dừng và của thế;
- nói mỗi phương trình cần những giá trị ban đầu và điều kiện biên nào, và dùng lập luận năng lượng để chứng tỏ chúng cho đúng một đáp số;
- dùng hàm Gauss lan rộng, định luật lan theo căn bậc hai và sóng nhiệt trong lòng đất;
- đặt các phương trình lên lưới, và tìm bước thời gian ổn định của phương pháp hiện;
- đo sự lan của màu trong gelatin và khớp hệ số khuếch tán.

## Bạn đã sẵn sàng chưa?

Chương này dựa trên năm công cụ đã gặp. Đạo hàm riêng lấy từ F3, Chương 5, còn divergence từ F3, Chương 6. Phương trình liên tục lấy từ F3, Chương 8, còn dòng nhiệt qua một tấm phẳng từ T1, Chương 5. Tốc độ sóng trên dây lấy từ M2, Chương 6. Hãy thử trả lời các câu hỏi. Nếu trả lời sai, hãy đọc lại phần mà câu hỏi chỉ ra.

::: check chk:pde-ready
1. Với $f(x, t) = x^2 e^{-3t}$, tìm $\partial f/\partial t$ và $\partial^2 f/\partial x^2$. (F3, Chương 5, Trường vô hướng)
2. Tìm divergence của $\mathbf{F} = (x^2, xy, 0)$ tại điểm $(1, 2, 0)$. (F3, Chương 6, Nguồn và giếng)
3. Trong một dây dẫn, mật độ dòng điện là $\mathbf{J} = (kx, 0, 0)$, với $k = \qty{3}{A/m^3}$. Mật độ điện tích thay đổi nhanh thế nào? (F3, Chương 8, Phương trình liên tục)
4. Tấm kính cửa sổ dày \qty{4.0}{mm}, diện tích \qty{1.0}{m^2}, có một mặt ở \qty{20}{°C} và mặt kia ở \qty{10}{°C}. Độ dẫn nhiệt của kính là \qty{0.80}{W/(m.K)}. Dòng nhiệt qua tấm kính bằng bao nhiêu? (T1, Chương 5, Dẫn nhiệt)
5. Sợi dây thừng có mật độ khối lượng dài \qty{0.25}{kg/m} được kéo với lực căng \qty{100}{N}. Một xung chạy dọc dây nhanh thế nào? (M2, Chương 6, Phương trình sóng của sợi dây)
:::

## Dự đoán

::: figure fig:pde-predict {fig=f4-06-predict width=1}
(a) Một chỗ lồi trơn, đứng yên lúc đầu. (b) Bốn dạng sau đó một chút, vẽ theo thứ tự xáo trộn thành 1 tới 4. Ở 1, chỗ lồi đã dịch sang phải. Ở 2, nó tách thành hai nửa chạy xa nhau. Ở 3, nó rộng hơn và thấp hơn tại cùng chỗ, còn ở 4 nó hẹp hơn và cao hơn.
:::

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn cho câu hỏi về @fig:pde-predict. Trước hết chỗ lồi là một điểm nóng trên thanh đồng dài, sau đó là một chỗ lồi được giữ yên trên sợi dây dài rồi thả ra. Dạng nào về sau thuộc về thanh, và dạng nào thuộc về dây? Cả hai trường hợp có giữ nguyên diện tích dưới chỗ lồi không? @exr:pde-predict-check trả lời cả hai câu hỏi.
