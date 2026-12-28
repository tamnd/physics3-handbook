---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/03-fitting-nonlinear-models/notes.md
source_hash: "a78cc99c"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Gauss công bố bình phương tối thiểu năm 1809, trong một cuốn sách về quỹ đạo của các hành tinh và sao chổi [@stigler1986]. Một quỹ đạo phụ thuộc phi tuyến vào các yếu tố của nó. Vì vậy ông hiệu chỉnh một quỹ đạo thô bằng những thay đổi nhỏ của các yếu tố, với mô hình được thay bằng tiếp tuyến của nó, chính là bước ở @sec:nlf-gauss-newton. Suốt hơn một thế kỉ, các nhà thiên văn và trắc địa khớp mô hình của họ bằng những phép hiệu chỉnh như thế, tính bằng tay.
:::

::: note {for=history}
Kenneth Levenberg làm việc ở Frankford Arsenal, một phòng thí nghiệm vũ khí của Lục quân Hoa Kì. Năm 1944, ông nhận thấy bước Gauss-Newton có thể làm tổng bình phương tăng lên, và đề xuất hãm nó bằng một số hạng cộng vào đường chéo [@levenberg1944]. Donald Marquardt, một nhà thống kê ở DuPont, đi tới cùng ý tưởng ấy năm 1963 và chia tỉ lệ số hạng theo chính đường chéo, để bước không phụ thuộc vào đơn vị [@marquardt1963]. Ông cũng đưa ra quy tắc tăng và giảm hệ số hãm mười lần. Ngày nay phương pháp này chạy bên trong phần lớn các chương trình khớp.
:::

::: note {for=history}
NIST đã thu thập các bài toán thử cho phần mềm thống kê, gọi là Statistical Reference Datasets [@nist-strd-nonlinear]. Các giá trị được chứng nhận của những bài toán phi tuyến được tính bằng số học 128 bit, được xác nhận bởi ít nhất hai chương trình khác nhau, và in tới 11 chữ số. Một số bài toán là phép đo thật, như Eckerle4; số khác được dựng ra để khó. Các chương trình khớp vẫn được đánh giá theo số chữ số chúng đạt được từ mỗi điểm xuất phát.
:::

::: note {for=history}
Năm 1981, Jorge Moré, Burton Garbow và Kenneth Hillstrom, ở Phòng thí nghiệm Quốc gia Argonne, đã gom các hàm thử cho những chương trình tìm cực tiểu [@more1981]. Một số hàm đến từ các phép khớp thật, như dữ liệu của Kowalik và Osborne mà NIST lưu giữ với tên MGH09. Số khác cố ý có những thung lũng dài và cong, như thung lũng của Rosenbrock. Họ cho mỗi hàm những điểm xuất phát cố định, để ai cũng so sánh được các chương trình trên cùng những bài toán.
:::

## Đi tiếp về đâu

Chương 7 so sánh các mô hình qua sự thay đổi của khi bình phương. Chương 8 biến độ cong của chương này thành hàm hợp lí profile, cho những tham số mà câu hỏi không quan tâm.

Sự hội tụ của Gauss-Newton và Levenberg-Marquardt, cùng các miền tin cậy chọn bước theo độ dài của nó, được trình bày như toán học trong math3:C5. Phương pháp Newton, nơi Gauss-Newton bắt nguồn, được trình bày trong math3:C1.

## Các sách khác

Press và các đồng tác giả [@press2007] trình bày phương pháp Levenberg-Marquardt trong vài trang, với mã gần với mã của chương này. Cowan [@cowan1998] suy ra hiệp phương sai của các ước lượng bình phương tối thiểu từ độ cong của hàm hợp lí. Hughes và Hase [@hughes2010] khớp các mô hình phi tuyến với dữ liệu phòng thí nghiệm và chỉ cách đọc phần dư. Staacks và các đồng tác giả [@staacks2018] mô tả phyphox và những thí nghiệm nó chạy trên điện thoại, trong đó có phổ của một âm thanh.
