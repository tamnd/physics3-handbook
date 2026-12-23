---
title: Khi luật lan truyền thất bại
source: content/F2-measurement-and-uncertainty/11-monte-carlo/04-mcp-nonlinear.md
source_hash: "6ff156c8"
translator: agent
reviewed_by: ""
---

Luật lan truyền thay mô hình bằng mặt phẳng tiếp xúc của nó tại các ước lượng. Chương 6 đã tìm ra ba nơi điều đó sai (@sec:prp-nonlinear). Mô hình có thể uốn trên dải của một đầu vào, một mẫu số có thể tiến gần không, hoặc một độ dốc có thể bằng không. Phương pháp Monte Carlo cho thấy sai số lớn đến đâu trong mỗi trường hợp, và đầu ra thực sự trông như thế nào.

## Tòa tháp ở ba góc

Ngắm tòa tháp ở phần mở đầu từ cùng khoảng cách 10,00 m, lần lượt ở ba góc: 30, 60 và 80 độ. Các đầu vào giữ nguyên độ bất định của chúng, $u(d) = \qty{0.02}{m}$ và $u(\theta) = 1{,}0^\circ$, và mỗi góc nhận $10^6$ lần thử mô phỏng. @tbl:mcp-tower đặt hai phương pháp cạnh nhau.

| $\theta$ | $h$ (m) | $u(h)$ (m) | Luật lan truyền, 95 % (m) | $\tilde{y}$ (m) | $u(\tilde{y})$ (m) | Monte Carlo, 95 % (m) |
| --- | --- | --- | --- | --- | --- | --- |
| 30° | 5,7735 | 0,2330 | 5,3168 đến 6,2302 | 5,7760 | 0,2330 | 5,3262 đến 6,2381 |
| 60° | 17,3205 | 0,6990 | 15,9505 đến 18,6905 | 17,3420 | 0,7013 | 16,0282 đến 18,7721 |
| 80° | 56,7128 | 5,7892 | 45,3661 đến 68,0595 | 57,3059 | 6,0277 | 47,2182 đến 70,7414 |

: Chiều cao của tòa tháp theo luật lan truyền và theo $10^6$ lần thử mô phỏng ở mỗi góc. Khoảng của mô phỏng là khoảng phủ đối xứng về xác suất. {#tbl:mcp-tower}

Ở 30 độ, hai phương pháp khớp nhau tới 0,01 m, một phần nhỏ của $u$. Ở 60 độ, khoảng mô phỏng nằm cao hơn khoảng của luật 0,08 m. Ở 80 độ, nó nằm cao hơn khoảng 2 m và dài hơn 0,83 m. Độ bất định tương đối theo luật lan truyền như nhau ở 30 và ở 60 độ, 4,0 phần trăm, nhưng độ dịch thì không. Độ dịch tăng theo độ cong của hàm tang, mà Chương 6 đã tìm ra dưới dạng độ dịch của giá trị trung bình, $\tfrac{1}{2} f''(\theta)\,u^2(\theta)$ (@eq:prp-second-order). Ở 80 độ, $f'' = 2d\tan\theta/\cos^2\theta = \qty{3762}{m/rad^2}$, và độ dịch là $\tfrac{1}{2} \times 3762 \times 0{,}017453^2\ \mathrm{m} = \qty{0.573}{m}$. Giá trị trung bình mô phỏng nằm cao hơn $h$ một khoảng 0,593 m.

::: figure fig:mcp-tower-angles {fig=f2-11-tower-angles width=1 interactive=mcp-steep-angle}
Chiều cao của tòa tháp từ 10,00 m ở ba góc ngắm, mỗi góc từ $10^6$ lần thử mô phỏng, dưới dạng các biểu đồ tần suất vẽ như mật độ. Mật độ chuẩn của luật lan truyền được vẽ chồng lên mỗi biểu đồ dưới dạng một đường cong. (a) 30 độ, các chiều cao từ 4,8 m đến 6,8 m: biểu đồ tần suất và đường cong trùng nhau. (b) 60 độ, từ 15 m đến 20 m: biểu đồ tần suất hơi nghiêng về bên phải của đường cong. (c) 80 độ, từ 30 m đến 100 m: biểu đồ tần suất có đỉnh ở bên trái đường cong và có một đuôi dài bên phải. Trong hình động, một thanh trượt đặt góc từ 30 đến 85 độ, với $10^5$ lần thử.
:::

Vì sao đầu ra bị lệch? Sự lệch của phân bố đi theo hàm tang. Giữa 79 và 81 độ, hàm tang tăng từ 5,14 lên 6,31. Các góc trên 80 độ kéo giãn các chiều cao ra, còn các góc dưới 80 độ ép chúng lại gần nhau. @fig:mcp-tower-angles cho thấy kết quả, và hình động của nó cho thấy biểu đồ tần suất và hình chuông tách xa nhau khi góc tiến gần 90 độ.

## Một tỉ số có mẫu số nhỏ

Viên bi của Chương 6 đi qua hai cổng quang cách nhau $s = \qty{1.00}{m}$, coi là chính xác, trong $t = \qty{0.050}{s}$ với $u(t) = \qty{0.010}{s}$, phân bố chuẩn. Tốc độ là $v = s/t = \qty{20.0}{m/s}$, và luật lan truyền cho $u(v) = s\,u(t)/t^2 = \qty{4.0}{m/s}$. Khoảng 95 phần trăm của nó chạy từ 12,2 m/s đến 27,8 m/s.

$10^6$ thời gian mô phỏng cho các tốc độ có trung vị 20,00 m/s và khoảng đối xứng từ 14,37 m/s đến 32,87 m/s. Khoảng ngắn nhất chạy từ 13,40 m/s đến 30,43 m/s. Cả hai đều nằm cao hơn hẳn khoảng của luật, và đầu trên cao hơn 5 m/s (@fig:mcp-ratio). Một thời gian ngắn hơn 2 độ lệch chuẩn, 0,030 s, cho 33 m/s. Một thời gian dài hơn 2 độ lệch chuẩn, 0,070 s, chỉ cho 14 m/s.

Có thể tin những con số nào trong số này? Ở đây giá trị trung bình và độ lệch chuẩn hành xử thất thường. Hãy chạy mô phỏng thêm năm lần với các hạt giống khác. Qua sáu lượt chạy, các đầu của khoảng khớp nhau trong phạm vi 0,06 m/s, từ 14,37 m/s đến 14,38 m/s và từ 32,87 m/s đến 32,93 m/s. Nhưng độ lệch chuẩn dao động từ 4,94 m/s đến 5,17 m/s, và giá trị trung bình từ 20,924 m/s đến 20,934 m/s. Một $t$ có phân bố chuẩn có thể đến gần không, nơi $s/t$ cực lớn, và chính những lần thử hiếm hoi đó quyết định giá trị trung bình và độ trải. Về lí thuyết, $s/t$ với một $t$ có phân bố chuẩn hoàn toàn không có giá trị trung bình và cũng không có phương sai. Vậy hãy báo cáo trung vị và một khoảng phủ, là những đại lượng ổn định, và nói rõ điều đó. Tốt hơn nữa, hãy bấm giờ một quãng đường dài hơn.

::: figure fig:mcp-ratio {fig=f2-11-ratio width=0.9}
Tốc độ $v = s/t$ của viên bi của Chương 6 từ $10^6$ thời gian mô phỏng, phân bố chuẩn quanh 0,050 s với $u = \qty{0.010}{s}$. Biểu đồ tần suất, vẽ dưới dạng mật độ từ 0 đến 60 m/s, có đỉnh gần 18,6 m/s và một đuôi dài về bên phải. Mật độ chuẩn của luật lan truyền, với giá trị trung bình 20,0 m/s và độ lệch chuẩn 4,0 m/s, được vẽ chồng lên dưới dạng một đường cong. Hai thanh ngang bên dưới đánh dấu các khoảng 95 phần trăm. Khoảng của luật chạy từ 12,2 m/s đến 27,8 m/s, và khoảng của mô phỏng từ 14,37 m/s đến 32,87 m/s.
:::

## Ở nơi đầu ra không có phân bố Gauss

Luật lan truyền cho một độ bất định chuẩn. Một khoảng phủ tính từ nó cần thêm một giả thiết: đầu ra gần như có phân bố Gauss. Giả thiết đó có thể sai ngay cả khi mô hình tuyến tính. Các điện trở của @ex:mcp-resistors cho một phân bố tam giác, và khoảng 95 phần trăm của nó ngắn hơn 3 phần trăm so với $\pm 1{,}96\,u$. Khi một đầu vào có phân bố chữ nhật chiếm ưu thế trong bảng tổng hợp, đầu ra gần với một phân bố chữ nhật, và khoảng 95 phần trăm của nó chỉ là $\pm 1{,}65\,u$.

Ba trường hợp của mục này thất bại theo những cách khác nhau. Một mô hình uốn cong làm đầu ra dịch đi và bị lệch, và một mẫu số nhỏ cho đầu ra một đuôi dài. Một đầu vào chiếm ưu thế không có phân bố Gauss truyền hình dạng của chính nó cho đầu ra. Một độ dốc bằng không, trường hợp thứ ba của Chương 6, khiến luật lan truyền cho $u = 0$ đối với một đầu ra vẫn có độ tản. @exr:mcp-square mô phỏng trường hợp đó. @exr:mcp-short-pendulum mô phỏng $g$ từ một con lắc ngắn, nơi cả độ uốn của $1/T^2$ lẫn một $u(T)$ lớn đều quan trọng. Trong mỗi trường hợp, mô phỏng không cần gì mới: cùng các lần rút, cùng mô hình và cùng danh sách đã sắp xếp.

::: check chk:mcp-nonlinear
1. Từ @tbl:mcp-tower, ở mỗi đầu, khoảng mô phỏng ở 80 độ vượt khoảng của luật bao nhiêu?
2. Trong tỉ số $s/t$, giả sử thời gian được cho với $u(t) = \qty{0.002}{s}$. Bạn có chờ đợi luật lan truyền và mô phỏng khớp nhau không, và vì sao?
3. Vì sao trung vị của các tốc độ mô phỏng là 20,00 m/s, bằng $s/t$ tại ước lượng, trong khi giá trị trung bình của chúng là 20,93 m/s?
:::
