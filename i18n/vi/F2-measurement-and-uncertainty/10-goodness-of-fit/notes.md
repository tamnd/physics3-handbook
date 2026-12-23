---
title: Ghi chú
source: content/F2-measurement-and-uncertainty/10-goodness-of-fit/notes.md
source_hash: "fa45b12f"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Karl Pearson đưa ra khi bình phương năm 1900, như một tiêu chuẩn để xét xem một bộ số đếm quan sát được có thể do ngẫu nhiên sinh ra từ một lí thuyết cho trước hay không [@pearson1900]. Ông cộng bình phương các hiệu giữa số đếm quan sát được và số đếm kì vọng, mỗi bình phương chia cho số đếm kì vọng, và ông tìm ra phân bố của tổng đó. Một trong các ví dụ của ông là một bản ghi dài các lần gieo mười hai con xúc xắc, cho thấy nhiều mặt năm và mặt sáu hơn mức xúc xắc cân đối có thể cho. Pearson lấy số bậc tự do bằng số lớp trừ một, kể cả khi lí thuyết có các tham số được khớp từ chính các số đếm đó. Ronald Fisher chứng minh năm 1922 rằng mỗi tham số được khớp lấy đi thêm một bậc tự do [@fisher1922]. Đó là quy tắc $\nu = n - n_\mathrm{p}$ của chương này.
:::

## Đi tiếp về đâu

Chương 11 truyền độ bất định bằng mô phỏng, như @fig:gof-histograms đã mô phỏng khi bình phương, và chương đó xử lí các trường hợp không có công thức nào cho phân bố. Một phép khớp không thể đưa về đường thẳng, chẳng hạn $a_0 e^{-t/\tau}$ có phách, không có dạng đóng cho các tham số của nó, và một chương trình dò tìm cực tiểu của $\chi^2$. Gần cực tiểu đó, cũng chính $\chi^2$, $\nu$ và đồ thị phần dư đánh giá phép khớp. Phân bố khi bình phương được trình bày ở math3:P2, Chương 2, việc dùng nó làm phép kiểm tra ở math3:P2, Chương 6, và mô hình tuyến tính chuẩn cùng các phần dư của nó ở math3:P2, Chương 12.

## Các sách khác

Taylor [@taylor1997] kiểm tra một phân bố bằng khi bình phương trong Chương 12 của ông, và cho một bảng các xác suất của nó trong một phụ lục. Hughes và Hase [@hughes2010] kiểm tra các phép khớp bằng khi bình phương, khi bình phương rút gọn và các phần dư trong Chương 8 của họ. NIST công bố dữ liệu Pontius cùng các giá trị được chứng nhận trong các bộ dữ liệu tham chiếu cho hồi quy của mình [@nist-strd-pontius].
