---
title: Các quan niệm sai
source: content/F6-data-analysis-for-physicists/02-likelihood/08-lik-misconceptions.md
source_hash: "2c221e8c"
translator: agent:m1ch08
reviewed_by: ""
---

Bốn ý tưởng sai về hàm hợp lí hay xuất hiện khi khớp dữ liệu thật. Mỗi ý tưởng dưới đây đi kèm với bằng chứng chống lại nó.

::: misconception mis:lik-probability (Hàm hợp lí là xác suất để tham số có một giá trị)
Hàm hợp lí là xác suất của dữ liệu, đọc như một hàm của tham số (@sec:lik-function). Diện tích của nó theo tham số không nhất thiết bằng 1, và diện tích ấy thay đổi khi đổi tên tham số. Hàm hợp lí của 12 số đếm có diện tích 1 theo $\mu$ nhưng $1/132$ theo $1/\mu$ (@exr:lik-reparam). Thứ còn nguyên sau khi đổi tên là tỉ số của hai giá trị. Vì thế khoảng của tốc độ phân rã là khoảng của thời gian sống lộn ngược (@sec:lik-intervals). Muốn có một xác suất cho tham số thì cần một phân bố tiên nghiệm, mà Chương 4 sẽ thêm vào.
:::

::: misconception mis:lik-unbiased (Cực đại của hàm hợp lí luôn không chệch)
Trung bình của 5 thời gian phân rã cho thời gian sống đúng về trung bình. Cùng hàm hợp lí ấy cho tốc độ $1/\hat\tau$, cao quá một phần tư về trung bình (@sec:lik-toys). Cả hai đều là cực đại của một đường cong, và chỉ một trong hai là không chệch. Độ chệch thuộc về một ước lượng theo một tham số cụ thể, không thuộc về hàm hợp lí. Nó giảm như $1/n$, nên chỉ đáng kể với mẫu nhỏ.
:::

::: misconception mis:lik-chi2-any (Khi bình phương đúng cho mọi biểu đồ tần số)
Khi bình phương là $-2\ln L$ với sai số Gauss (@eq:lik-chi2 của @sec:lik-least-squares). Với các khoảng chứa 0, 1 hay 2 số đếm, sai số không phải Gauss. Trên các dải biên của Chương 1, khi bình phương Neyman cho 37 sự kiện ở nơi chỉ có 14. Ngay cả với 20 số đếm mỗi khoảng, nó vẫn thấp 5 phần trăm, và thêm khoảng cũng không chữa được. Hàm hợp lí Poisson không mắc lỗi nào trong hai lỗi đó.
:::

::: misconception mis:lik-narrow (Khoảng hẹp hơn bao giờ cũng tốt hơn)
Một khoảng là tốt khi nó chứa giá trị thật thường đúng như nó hứa. Ngay trên $\mu = 0.5$, khoảng của một số đếm chỉ chứa giá trị trung bình thật 31 phần trăm số lần (@fig:lik-coverage của @sec:lik-toys). Giữ cố định phần của đỉnh ở giá trị tốt nhất sẽ làm đỉnh của $\ln L$ nhọn hơn và khoảng của $M$ ngắn đi, nhưng chỉ bằng cách bỏ qua điều ta chưa biết về $s$ (@sec:lik-intervals). Một khoảng ngắn mà hụt quá thường còn tệ hơn một khoảng dài hơn nhưng trung thực.
:::
