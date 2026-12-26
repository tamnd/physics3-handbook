---
title: Các phép đo lặp lại
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/index.md
source_hash: "bda40368"
translator: agent
reviewed_by: ""
---

::: figure fig:rep-opening {fig=f2-03-opening width=1 interactive=more-readings}
Hai mươi lần bấm giờ bằng tay một dao động của một con lắc, và các giá trị trung bình của các nhóm mười lần; tất cả là số đọc mô phỏng. (a) Hai mươi lần bấm giờ dưới dạng một biểu đồ chấm, trải từ 1,59 s đến 1,91 s. (b) Hai mươi giá trị trung bình, mỗi giá trị của mười lần bấm giờ, trên cùng một thang: chúng trải trên một khoảng hẹp hơn chừng ba lần. Đường nét đứt đánh dấu chu kì do điện thoại đo, 1,795 s.
:::

Treo một chiếc điện thoại trong túi zip vào một sợi dây, cho nó dao động, và bấm giờ một dao động bằng đồng hồ bấm giây. Bạn được 1,76 s. Bấm lại: 1,74 s, rồi 1,75 s, rồi 1,81 s. Không có gì trong con lắc thay đổi giữa các lần bấm. Ngón tay cái của bạn thì có: nó bấm hơi sớm hay hơi muộn lúc bắt đầu và lúc dừng. @fig:rep-opening cho thấy hai mươi lần bấm giờ như vậy, mô phỏng với độ tản của ngón tay cái người, và chúng trải trên một phần ba giây.

Chương 2 tìm độ bất định của một số đọc từ những gì bạn biết về dụng cụ. Độ phân giải của đồng hồ bấm giây, 0,01 s, gần như không cho bạn biết gì ở đây: độ tản lớn hơn nhiều, và nó đến từ bạn. Để biết độ lớn của nó, bạn phải lặp lại số đọc và nhìn vào độ trải.

Vì vậy ta lấy giá trị trung bình làm kết quả và mô tả độ trải bằng độ lệch chuẩn thực nghiệm. Khi nào giá trị trung bình của $n$ số đọc tốt hơn một số đọc $\sqrt{n}$ lần, như trong hình (b) của @fig:rep-opening? Ta tìm ra các điều kiện, và cùng với chúng là đánh giá loại A của độ bất định. Cuối chương là 29 giá trị khối lượng riêng của Trái Đất do Cavendish đo, và một bài thực hành trong đó bạn bấm giờ một con lắc bằng tay rồi đối chiếu với điện thoại.

## Mục tiêu

Sau chương này bạn có thể:

- vẽ các số đọc lặp lại thành một biểu đồ chấm và một biểu đồ tần số, và nêu điều kiện lặp lại và điều kiện tái lập;
- lấy giá trị trung bình làm ước lượng, và chứng tỏ rằng nó làm tổng bình phương các độ lệch nhỏ nhất;
- tính độ lệch chuẩn thực nghiệm $s$ với số chia $n - 1$, và nói nó ước lượng điều gì;
- tính độ lệch chuẩn của giá trị trung bình $s/\sqrt{n}$, nêu các điều kiện của nó, và tìm nơi quy luật $1/\sqrt{n}$ dừng: ở độ phân giải, khi trôi, khi số đọc tương quan;
- thực hiện một đánh giá loại A với số bậc tự do của nó, và nói bản thân $s$ được biết tốt đến đâu;
- áp dụng những điều này cho 29 giá trị khối lượng riêng của Trái Đất của Cavendish và cho các lần bấm giờ con lắc của chính bạn.

## Bạn đã sẵn sàng chưa?

Chương này dùng Chương 2: độ bất định chuẩn, độ phân giải của một màn hiển thị và phân bố chữ nhật của nó, và số bậc tự do của một độ bất định (@sec:ins-type-b). Chương cũng dùng các tổng viết bằng $\sum$, đạo hàm của một hàm bậc hai, và phương sai của một tổng các đại lượng độc lập (math3:P1, Chương 4). Hãy thử trả lời các câu hỏi.

::: check chk:rep-ready
1. Một đồng hồ bấm giây hiện đến phần trăm giây và làm tròn. Tìm độ bất định chuẩn của một số đọc từ độ phân giải của nó. (@sec:ins-rectangular)
2. Viết $\sum_{k=1}^{4} (q_k - 2)$ với $q_k = 1, 3, 2, 4$, và tìm giá trị của nó. (math3:S22, Chương 2)
3. Tìm giá trị của $c$ tại đó $(3 - c)^2 + (5 - c)^2$ nhỏ nhất. (math3:N1, Chương 7)
4. Hai đại lượng độc lập có phương sai $\sigma_1^2$ và $\sigma_2^2$. Phương sai của tổng của chúng là bao nhiêu? Của nửa tổng, nếu $\sigma_1 = \sigma_2 = \sigma$? (math3:P1, Chương 4)
5. Một độ bất định loại B đáng tin đến 25 phần trăm. Nó có khoảng bao nhiêu bậc tự do? (@sec:ins-type-b)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn bấm giờ một dao động của một con lắc mười lần, và các lần bấm tản ra khoảng 0,07 s. (1) Nếu thay vào đó bạn bấm một trăm lần, độ tản của các lần bấm có nhỏ đi không? (2) Giá trị trung bình có gần chu kì thực hơn không, và gần hơn bao nhiêu? (3) Bạn có thể làm độ bất định của giá trị trung bình nhỏ tùy ý bằng cách bấm giờ nhiều dao động hơn không? (4) Bấm giờ một dao động mười lần, hay mười dao động một lần thì tốt hơn? @sec:rep-standard-deviation, @sec:rep-standard-error và @sec:rep-pendulum-timing-lab cho câu trả lời, và @exr:rep-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
