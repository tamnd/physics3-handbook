---
title: Bài tập
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/exercises.md
source_hash: "c66187e5"
translator: agent
reviewed_by: ""
---

## Độ tản và giá trị trung bình

::: exercise exr:rep-predict-check {level=1 kind=context}
Quay lại các dự đoán của bạn ở đầu chương. (a) Độ tản của các lần bấm giờ có co lại với một trăm lần bấm giờ không? (b) Giá trị trung bình của một trăm lần bấm giờ tốt hơn giá trị trung bình của mười lần theo hệ số nào? (c) Hãy nêu ba điều ngăn độ bất định của giá trị trung bình giảm mãi. (d) Bấm giờ một dao động mười lần hay mười dao động một lần thì tốt hơn, và trong những điều kiện nào?
:::

::: exercise exr:rep-desk {level=1 kind=computation}
Mười hai học sinh đo chiều rộng của một cái bàn bằng một cái thước dây. @fig:rep-exr-desk cho thấy các số đọc của họ tính bằng milimét: 602, 600, 603, 601, 598, 602, 604, 601, 600, 602, 615 và 601. (a) Các số đọc này được lấy trong điều kiện lặp lại hay điều kiện tái lập? (b) Tìm giá trị trung bình, trung vị, $s$ và $s(\bar{q})$. (c) Học sinh đã ghi 615 phát hiện rằng mình đã đọc thước ở sai đầu của cạnh bo tròn của bàn, và đo lại được 605. Lặp lại (b) và so sánh.
:::

::: figure fig:rep-exr-desk {fig=f2-03-exr-desk width=0.8}
Một biểu đồ chấm của mười hai số đọc chiều rộng của một cái bàn, từ 598 mm đến 615 mm, với một chấm cho mỗi số đọc. Mười một số đọc nằm giữa 598 mm và 604 mm; một số đọc nằm ở 615 mm.
:::

::: exercise exr:rep-weights {level=2 kind=derivation}
Các số đọc $q_1, \ldots, q_n$ có các sai số độc lập với cùng một phương sai $\sigma^2$. Một giá trị trung bình có trọng số là $\sum_k w_k q_k$ với $\sum_k w_k = 1$. (a) Chứng minh rằng phương sai của nó là $\sigma^2 \sum_k w_k^2$. (b) Viết $w_k = 1/n + d_k$, trong đó các $d_k$ có tổng bằng không, và chứng minh rằng $\sum_k w_k^2 = 1/n + \sum_k d_k^2$. (c) Kết luận rằng giá trị trung bình có phương sai nhỏ nhất trong mọi giá trị trung bình như thế. (d) Giả thiết nào không còn đúng nếu biết một số đọc chính xác hơn các số đọc khác, và khi đó bạn nên làm gì? (Chương 8 trả lời câu này.)
:::

## Độ lệch chuẩn và sai số chuẩn

::: exercise exr:rep-two-readings {level=1 kind=derivation}
Bạn lấy hai số đọc, $q_1$ và $q_2$. (a) Chứng minh rằng $s(q_k) = |q_1 - q_2|/\sqrt{2}$ và $s(\bar{q}) = |q_1 - q_2|/2$. (b) Hai lần bấm giờ một dao động là 1,76 s và 1,74 s. Tìm cả hai đại lượng, và cho biết $s$ được biết rõ đến đâu (@eq:rep-rel-s). (c) Tại sao một kết quả từ hai số đọc là rủi ro?
:::

::: exercise exr:rep-correlated {level=2 kind=derivation}
Mỗi cặp trong $n$ số đọc có hệ số tương quan $\rho$, và mỗi số đọc có phương sai $\sigma^2$. (a) Từ @eq:rep-var-mean-general, hãy suy ra @eq:rep-var-mean-rho. (b) Tìm giới hạn khi $n \to \infty$. (c) Với $\rho = 0{,}05$, tìm $n$ mà từ đó trở đi $\sigma(\bar{q})$ nằm trong khoảng 10 phần trăm quanh giới hạn của nó. (d) Khi $n$ lớn, $\rho$ có thể âm với mọi cặp không? Hãy dùng sự kiện một phương sai không thể âm.
:::

::: exercise exr:rep-program {level=3 kind=computation}
Viết một chương trình ngắn lấy $n$ số đọc theo phân bố chuẩn với $\sigma = 1$, tính giá trị trung bình, và lặp lại 2000 lần. (a) Vẽ độ lệch chuẩn của 2000 giá trị trung bình theo $n$ với $n = 1$ đến 1000 trên các trục logarit, và kiểm tra hệ số góc $-1/2$. (b) Thêm một độ trôi: số đọc thứ $k$ có tâm $0{,}01k$. Vẽ sai số căn quân phương của giá trị trung bình so với giá trị lúc bắt đầu, và tìm $n$ mà tại đó định luật không còn đúng. (c) Thay độ trôi bằng các sai số $e_k = 0{,}8 e_{k-1} + \sqrt{0{,}36}\, z_k$, với $z_k$ theo phân bố chuẩn tắc, và so sánh độ tản của giá trị trung bình với $1/\sqrt{n}$ và với $3/\sqrt{n}$.
:::

::: exercise exr:rep-resolution-floor {level=2 kind=context}
Một cái cân nhà bếp hiển thị số gam nguyên. Bạn cân một đồng xu mười lần và lần nào cũng đọc được 8 g. (a) $s$ và $s/\sqrt{10}$ bằng bao nhiêu? (b) Hãy đưa ra một độ bất định chuẩn tốt hơn cho khối lượng, và cho biết nó đến từ đâu. (c) Mỗi lần, một người bạn cân một vật nhỏ khác, chẳng hạn vài hạt gạo, trước tiên không có đồng xu rồi cùng với đồng xu, và lấy hiệu. Tại sao các hiệu này có thể thay đổi, và giá trị trung bình của nhiều hiệu như thế có thể vượt qua độ phân giải không? Hãy nêu các điều kiện.
:::

## Đánh giá loại A

::: exercise exr:rep-spring-runs {level=2 kind=data}
Chương 2 đã bấm giờ một chiếc điện thoại trên một lò xo ở 50 Hz và tìm được độ bất định loại B 0,41 ms cho một chu kì từ 20 chu kì (@sec:ins-clock-sampling). Mười lần lặp lại phép đo đó cho, tính bằng giây, 0,81103, 0,81064, 0,81062, 0,81067, 0,81136, 0,81143, 0,81113, 0,81103, 0,81203 và 0,81136 (số đọc mô phỏng). (a) Tìm độ bất định chuẩn loại A của một lần đo, và so sánh nó với giá trị loại B. (b) Sự phù hợp cho thấy điều gì? (c) Tìm chu kì từ mười lần đo, với độ bất định chuẩn và $\nu$ của nó.
:::

::: exercise exr:rep-cavendish-order {level=2 kind=data}
Dùng 23 giá trị của Cavendish đo với sợi dây thứ hai (@sec:rep-cavendish, bộ dữ liệu `cavendish-1798`). (a) Tìm giá trị trung bình và $s(\bar{q})$ của 11 giá trị đầu và của 12 giá trị cuối. (b) Hiệu của chúng có lớn so với độ bất định chuẩn của nó không? (c) Một hiệu lớn sẽ gợi ý điều gì về các điều kiện?
:::

::: exercise exr:rep-lab-bias {level=2 kind=data}
Dùng kết quả của bài thực hành (@sec:rep-pendulum-timing-lab). Chu kì từ hai mươi lần bấm giờ mười dao động là 1,797 35 s với $u = 0{,}00141$ s, và điện thoại cho 1,7952 s với $u = 0{,}0002$ s. (a) Giả sử mọi lần bấm giờ mười dao động có cùng một sai số chung $b$, do dừng muộn nhiều hơn bắt đầu muộn. Tìm ước lượng của $b$ và độ bất định chuẩn của nó. (b) Những giá trị nào của $b$ nằm trong khoảng hai độ bất định chuẩn quanh ước lượng? (c) Lặp lại (a) và (b) cho các lần bấm giờ một dao động, với 1,7965 s và $u = 0{,}0163$ s. So sánh hai phép kiểm tra $b$, và giải thích tại sao chúng gần nhau đến vậy, trong khi các chu kì khác nhau về độ chính xác theo hệ số 11.
:::
