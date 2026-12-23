---
title: Lan truyền Monte Carlo
source: content/F2-measurement-and-uncertainty/11-monte-carlo/index.md
source_hash: "8201ae2c"
translator: agent
reviewed_by: ""
---

::: figure fig:mcp-opening {fig=f2-11-opening width=1}
Chiều cao $h = d \tan\theta$ của một tòa tháp từ $10^6$ cặp đầu vào mô phỏng: khoảng cách $d$ có phân bố chuẩn quanh 10,00 m với $u = \qty{0.02}{m}$, và góc ngắm $\theta$ có phân bố chuẩn quanh 80,0 độ với $u = 1{,}0$ độ. Biểu đồ tần suất của các chiều cao được vẽ dưới dạng mật độ từ 30 m đến 100 m. Nó đi lên dốc ở bên trái và có một đuôi dài về bên phải. Mật độ chuẩn của luật lan truyền, với trung bình 56,71 m và độ lệch chuẩn 5,79 m, được vẽ chồng lên dưới dạng một đường cong. Hai thanh dưới biểu đồ tần suất đánh dấu các khoảng phủ 95 phần trăm. Khoảng của luật lan truyền chạy từ 45,37 m đến 68,06 m, còn khoảng của mô phỏng chạy từ 47,22 m đến 70,74 m.
:::

Chương 6 đã ngắm một tòa tháp ở 85 độ và thấy rằng luật lan truyền bỏ sót hình dạng của kết quả (@sec:prp-nonlinear). Hãy xét một trường hợp nhẹ hơn. Bạn đứng cách chân một tòa tháp $d = \qty{10.00}{m}$. Một chiếc điện thoại đọc góc ngắm lên đỉnh tháp là $\theta = 80{,}0^\circ$. Thước dây cho $u(d) = \qty{0.02}{m}$ và điện thoại cho $u(\theta) = 1{,}0^\circ$, cả hai đều có phân bố chuẩn. Chiều cao là $h = d \tan\theta = \qty{56.71}{m}$, và luật lan truyền cho $u(h) = \qty{5.79}{m}$. Với hệ số phủ 1,96 của một đầu ra có phân bố chuẩn, khoảng 95 phần trăm của nó chạy từ 45,37 m đến 68,06 m.

Một máy tính có thể kiểm tra điều này mà không cần đạo hàm nào. Nó rút một khoảng cách và một góc từ phân bố của chúng, tính chiều cao, và làm như vậy một triệu lần. @fig:mcp-opening cho thấy một triệu chiều cao đó dưới dạng biểu đồ tần suất, và đó không phải hình chuông của luật lan truyền. Nó đi lên dốc ở bên trái và thoải dần về bên phải, vì hàm tang tăng ngày càng nhanh khi góc tiến tới 90 độ. Trung bình của các chiều cao mô phỏng là 57,31 m và độ lệch chuẩn của chúng là 6,03 m. Trong các chiều cao đó, 95 phần trăm nằm giữa 47,22 m và 70,74 m. Cả hai đầu đều nằm cao hơn hai đầu của luật lan truyền, đầu dưới cao hơn 1,85 m và đầu trên cao hơn 2,68 m.

Bạn nên báo cáo khoảng nào? Một triệu chiều cao suy ra từ các phân bố đã nêu của $d$ và $\theta$, và phép gần đúng duy nhất là số lượng hữu hạn của chúng. Luật lan truyền chỉ giữ đường tiếp tuyến của $h(\theta)$. Khi hai cách không khớp nhau và mô phỏng đã chạy đủ lâu, mô phỏng là chỉ dẫn tốt hơn. Đây là lan truyền Monte Carlo. JCGM, tổ chức công bố GUM, đưa ra các quy tắc của nó trong một bản bổ sung của GUM, JCGM 101 [@jcgm2008mc].

Ta bắt đầu với ý tưởng và luật số lớn đứng sau nó. Sau đó ta theo các bước của JCGM 101: số ngẫu nhiên cho từng phân bố, số lần thử, và khoảng phủ của đầu ra. Tiếp theo là các mô hình mà luật lan truyền thất bại, các đầu vào có tương quan, và phép kiểm tra cho biết khi nào có thể tin luật lan truyền. Bài thực hành chạy bảng tổng hợp con lắc của Chương 5 qua một triệu bộ đầu vào mô phỏng.

## Mục tiêu

Sau chương này bạn có thể:

- lan truyền phân bố của các đầu vào qua một mô hình bằng cách rút các giá trị ngẫu nhiên, và tìm ước lượng, độ bất định chuẩn và một khoảng phủ của đầu ra;
- biến các số ngẫu nhiên đều thành các giá trị rút từ phân bố chữ nhật, phân bố tam giác và phân bố chuẩn, và chọn số lần thử theo dung sai số trị của JCGM 101;
- tìm khoảng phủ đối xứng về xác suất và khoảng phủ ngắn nhất từ các đầu ra được sắp xếp, và nói bạn báo cáo khoảng nào;
- nhận ra các mô hình mà luật lan truyền thất bại, và nói đầu ra mô phỏng trông như thế nào ở mỗi mô hình;
- rút các đầu vào có một tương quan cho trước, từ một sai số chung hoặc từ hệ số tương quan;
- xác nhận luật lan truyền bằng một kết quả Monte Carlo, và kiểm tra bảng tổng hợp của con lắc điện thoại bằng Monte Carlo.

## Bạn đã sẵn sàng chưa?

Chương này dùng luật lan truyền (@sec:prp-law) và các thất bại của nó (@sec:prp-nonlinear), phân bố chữ nhật (@sec:ins-rectangular) và phân bố Gauss (@sec:dis-gaussian). Nó cũng dùng biểu đồ tần suất dưới dạng mật độ (@sec:dis-histograms) và hiệp phương sai của một sai số chung (@sec:cov-covariance). Hãy thử các câu hỏi sau.

::: check chk:mcp-ready
1. Hai điện trở mắc nối tiếp, $R = R_1 + R_2$, mỗi điện trở nằm giữa 99 Ω và 101 Ω với phân bố chữ nhật. Tìm $u(R)$ theo luật lan truyền. (@sec:prp-law)
2. Bao nhiêu phần trăm của một phân bố Gauss nằm trong phạm vi $\pm 1{,}96\sigma$ quanh trung bình của nó? (@sec:dis-gaussian)
3. Một biểu đồ tần suất của 1000 giá trị có một khoảng rộng 0,5 chứa 120 giá trị trong số đó. Khoảng đó cho thấy mật độ bằng bao nhiêu? (@sec:dis-histograms)
4. Hai chiều dài đọc bằng cùng một thước dây có chung một sai số với phân bố chữ nhật nửa độ rộng 0,5 mm. Tìm hiệp phương sai của chúng. (@sec:cov-covariance)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một máy tính rút hai điện trở ở bất kì đâu giữa 99 Ω và 101 Ω với khả năng như nhau rồi cộng chúng lại, một triệu lần. Biểu đồ tần suất của các tổng là phẳng, hình tam giác hay hình chuông? (2) Bạn chạy bài toán tòa tháp với $10^4$ lần thử rồi với $10^6$ lần thử. Độ lệch chuẩn của các chiều cao ở lần thứ hai có nhỏ hơn mười lần không? (3) Một khoảng phủ Monte Carlo có luôn rộng hơn khoảng của luật lan truyền không? @sec:mcp-idea, @sec:mcp-method, @sec:mcp-nonlinear và @sec:mcp-validation cho câu trả lời, và @exr:mcp-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
