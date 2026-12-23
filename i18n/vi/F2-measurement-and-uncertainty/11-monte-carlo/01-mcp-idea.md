---
title: Lan truyền các phân bố
source: content/F2-measurement-and-uncertainty/11-monte-carlo/01-mcp-idea.md
source_hash: "bb47178c"
translator: agent
reviewed_by: ""
---

Luật lan truyền chuyển đi hai con số cho mỗi đầu vào, một ước lượng và một độ bất định chuẩn. Một phân bố nói nhiều hơn, vì nó cho xác suất của mọi giá trị mà một đầu vào có thể nhận. Lan truyền Monte Carlo chuyển đi toàn bộ phân bố, và nó không cần đạo hàm nào để làm việc đó.

## Rút, tính, lặp lại

Xét một mô hình đo $Y = f(X_1, \dots, X_N)$, như ở Chương 5. Mỗi đầu vào có một phân bố xác suất, được gán từ những gì đã biết về nó. Một độ phân giải hay một dung sai nhận phân bố chữ nhật (@sec:ins-rectangular), còn một trung bình của các số đọc nhận phân bố Gauss (@sec:dis-gaussian). Phương pháp có ba bước.

1. Rút một giá trị $x_i$ từ phân bố của mỗi đầu vào $X_i$.
2. Tính đầu ra $y = f(x_1, \dots, x_N)$ từ các giá trị này.
3. Lặp lại bước 1 và 2 cho $M$ lần thử, và giữ lại $M$ đầu ra $y_1, \dots, y_M$.

$M$ đầu ra tạo thành một mẫu từ phân bố của $Y$ mà các phân bố đầu vào kéo theo. Biểu đồ tần suất của chúng cho thấy hình dạng của phân bố đó, và hai con số tóm tắt nó. Ước lượng của $Y$ là trung bình $\tilde{y}$ của chúng, và độ bất định chuẩn của ước lượng là độ lệch chuẩn của chúng:
$$ \tilde{y} = \frac{1}{M} \sum_{r=1}^{M} y_r , \qquad u^2(\tilde{y}) = \frac{1}{M - 1} \sum_{r=1}^{M} (y_r - \tilde{y})^2 . $$ {#eq:mcp-estimate}
Đây là **lan truyền Monte Carlo**, mà JCGM 101 gọi là sự lan truyền các phân bố [@jcgm2008mc]. Dấu ngã đánh dấu một giá trị tìm được bằng mô phỏng. Máy tính làm phần việc này, nhưng không bước nào thật sự cần máy tính: xúc xắc và một cây bút chì cũng làm được, chỉ chậm hơn.

Phương pháp chỉ đòi hỏi một mô hình và một phân bố cho mỗi đầu vào, không gì hơn. Nó không cần đạo hàm, nó giữ mọi số hạng của mô hình, và nó cho cả hình dạng của đầu ra lẫn độ tản của đầu ra. Cái giá của nó là số lần thử, mà @sec:mcp-method sẽ chọn. Các kết quả của nó là kết quả mô phỏng, và chúng mang độ tản ngẫu nhiên của mọi mẫu hữu hạn.

::: example ex:mcp-resistors (Hai điện trở mắc nối tiếp)
Hai điện trở 100 Ω được mắc nối tiếp. Mỗi điện trở có dung sai 1 phần trăm, nên mỗi điện trở nằm ở bất kì đâu giữa 99 Ω và 101 Ω, với phân bố chữ nhật. Tìm ước lượng, độ bất định chuẩn và khoảng 95 phần trăm của $R = R_1 + R_2$, theo luật lan truyền và theo $10^6$ cặp mô phỏng.

*Ước lượng.* Mỗi phân bố chữ nhật có nửa độ rộng 1 Ω có $u = 1/\sqrt{3}\ \Omega = \qty{0.577}{\ohm}$. Hai đầu vào độc lập cộng theo cầu phương, nên $u(R)$ sẽ gần 0,8 Ω.

*Theo luật lan truyền.* $R = \qty{200}{\ohm}$, và $u(R) = \sqrt{2} \times \qty{0.57735}{\ohm} = \qty{0.8165}{\ohm}$. Với một đầu ra có phân bố chuẩn, khoảng 95 phần trăm là $\pm 1{,}96\,u = \pm \qty{1.600}{\ohm}$.

*Mô phỏng.* $10^6$ tổng mô phỏng có trung bình $\tilde{y} = \qty{200.0000}{\ohm}$ và độ lệch chuẩn $u(\tilde{y}) = \qty{0.8162}{\ohm}$. Trong các tổng đó, 95 phần trăm nằm giữa 198,448 Ω và 201,552 Ω, tức là $\pm \qty{1.552}{\ohm}$ (@fig:mcp-sum).

*Kiểm tra.* Tổng của hai phân bố chữ nhật bằng nhau có phân bố tam giác của @sec:ins-other-shapes, ở đây trên đoạn từ 198 Ω đến 202 Ω. Một phần $(1 - x/a)^2$ của một phân bố tam giác có nửa độ rộng $a$ nằm ngoài $\pm x$. Đặt phần đó bằng 0,05 thì được $x = a(1 - \sqrt{0{,}05}) = \qty{1.553}{\ohm}$, và mô phỏng tái tạo đúng giá trị này.

*Ý nghĩa.* Mô hình là tuyến tính, nên luật lan truyền cho $u(R)$ đúng. Khoảng của nó rộng hơn mức đúng 3 phần trăm, vì đầu ra là một hình tam giác, không phải một hình chuông. Một độ bất định chuẩn chỉ cần phương sai của các đầu vào. Một khoảng phủ cần hình dạng của đầu ra, và mô phỏng cho hình dạng đó.
:::

::: figure fig:mcp-sum {fig=f2-11-sum width=1}
Hai điện trở của @ex:mcp-resistors từ $10^6$ cặp mô phỏng. (a) Biểu đồ tần suất của $R_1$, vẽ dưới dạng mật độ: phẳng ở mức 0,5 trên ôm từ 99 Ω đến 101 Ω. (b) Biểu đồ tần suất của tổng $R = R_1 + R_2$: một hình tam giác từ 198 Ω đến 202 Ω với đỉnh 0,5 trên ôm tại 200 Ω. Mật độ chuẩn của luật lan truyền, với độ lệch chuẩn 0,8165 Ω, được vẽ chồng lên dưới dạng một đường cong. Hai thanh bên dưới đánh dấu các khoảng 95 phần trăm. Khoảng của luật lan truyền chạy từ 198,400 Ω đến 201,600 Ω, còn khoảng của mô phỏng chạy từ 198,448 Ω đến 201,552 Ω.
:::

## Vì sao phương pháp đúng

Trung bình của $M$ lần rút độc lập của cùng một đại lượng tiến tới kì vọng của đại lượng đó khi $M$ tăng. Đây là luật số lớn. Ở dạng mạnh, sự hội tụ xảy ra với xác suất 1, miễn là kì vọng tồn tại (math3:P1, Chương 10). Áp dụng nó ba lần. Trung bình của các $y_r$ tiến tới kì vọng của $Y$. Trung bình của các $(y_r - \tilde{y})^2$ tiến tới phương sai của $Y$. Tỉ lệ các $y_r$ nằm dưới một giá trị $\eta$ bất kì tiến tới xác suất $G(\eta)$ để $Y$ nằm dưới $\eta$. Vậy biểu đồ tần suất tiến tới mật độ.

Giá trị trung bình ổn định nhanh đến mức nào? Luật số lớn không nói gì về tốc độ, và Chương 3 cung cấp điều đó. Trung bình của $M$ giá trị độc lập tản cỡ $\sigma/\sqrt{M}$ (@sec:rep-standard-error). Vậy $10^4$ lần thử cho $\tilde{y}$ tới 1 phần trăm của $u(\tilde{y})$, và mỗi chữ số thêm tốn gấp một trăm lần số lần thử. Độ tản đó là độ tản số trị. Nó đến từ số lần thử hữu hạn, không đến từ phép đo, và thêm lần thử không làm bản thân $u(\tilde{y})$ nhỏ đi chút nào.

::: check chk:mcp-idea
1. Tổng $R_1 + R_2$ của @ex:mcp-resistors được thay bằng hiệu $R_1 - R_2$. Ước lượng, độ bất định chuẩn và hình dạng biểu đồ tần suất của hiệu là gì?
2. $10^4$ lần thử cho $u(\tilde{y}) = \qty{0.80}{\ohm}$. $\tilde{y}$ tản bao nhiêu từ một lần chạy $10^4$ lần thử sang lần chạy tiếp theo?
3. Bước nào trong ba bước sẽ thay đổi nếu $R_1$ có phân bố Gauss thay cho phân bố chữ nhật?
:::
