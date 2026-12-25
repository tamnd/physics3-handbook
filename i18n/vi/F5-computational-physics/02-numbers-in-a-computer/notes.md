---
title: Ghi chú
source: content/F5-computational-physics/02-numbers-in-a-computer/notes.md
source_hash: "2abaeda4"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Trước năm 1985, mỗi hãng máy tính có dạng số dấu phẩy động riêng và cách làm tròn riêng. Một chương trình có thể cho những đáp số khác nhau trên hai máy, và có máy thậm chí thấy $x \ne y$ trong khi $x - y$ lại ra 0. William Kahan dẫn dắt công việc của một ủy ban IEEE đã thống nhất một chuẩn chung, IEEE 754, được thông qua năm 1985 [@goldberg1991]. Chuẩn này quy định các dạng số và yêu cầu mỗi phép tính trả về số dấu phẩy động gần kết quả chính xác nhất. Nó cũng định nghĩa các số dưới chuẩn, các giá trị vô cùng và `NaN`. Kahan nhận Giải Turing năm 1989 cho công trình này. Chuẩn được sửa đổi năm 2008 và năm 2019, khi nó thêm các phép tính nhưng giữ dạng binary64 của chương này [@ieee2019].
:::

::: note {for=history}
Văn phòng Kế toán Tổng hợp, cơ quan kiểm toán của Quốc hội Hoa Kỳ, báo cáo về thất bại ở Dhahran ngày 4 tháng 2 năm 1992 [@gao1992]. Bảng độ trôi của đồng hồ trong báo cáo là nguồn của @fig:flt-opening. Báo cáo cho biết số liệu do Israel gửi đã cho thấy cổng cự li bị dịch sau những lần chạy dài, 20 phần trăm sau 8 giờ. Phần mềm đã sửa tới Dhahran ngày 26 tháng 2 năm 1991, một ngày sau vụ tấn công. Báo cáo in độ trôi cho các lần chạy từ 1 đến 100 giờ, và Phụ lục II cho độ dịch của cổng cự li ứng với mỗi lần.
:::

::: note {for=history}
Hội đồng điều tra Ariane 501 do nhà toán học Jacques-Louis Lions làm chủ tịch và báo cáo ngày 19 tháng 7 năm 1996 [@lions1996]. Hội đồng thấy phần mềm của các hệ quy chiếu quán tính được dùng lại từ Ariane 4 mà không kiểm thử với đường bay của Ariane 5. Hội đồng khuyến nghị các phép kiểm thử như thế phải dùng số liệu bay thực tế. Hội đồng cũng khuyến nghị không hàm nào được chạy sau khi cất cánh nếu không cần đến nó. Hội đồng ghi nhận quan điểm phổ biến rằng phần mềm là đúng cho tới khi bị chỉ ra là có lỗi. Hội đồng đòi hỏi quan điểm ngược lại: phần mềm phải được coi là có lỗi cho tới khi các phương pháp được công nhận cho thấy nó đúng.
:::

## Đi tiếp về đâu

Chương 3 tìm cực tiểu của cặp Lennard-Jones tại $2^{1/6}\sigma$, trong các đơn vị rút gọn của @sec:flt-units. Chương 13 và 14 dựng mô hình của chúng trong đơn vị rút gọn, và Chương 14 mô phỏng argon của @sec:flt-units với cùng $\varepsilon$ và $\sigma$. Chương 3 dừng việc tìm nghiệm khi đoạn chứa nghiệm thu nhỏ tới khoảng cách giữa các số dấu phẩy động. Chương 4 tìm bước của đạo hàm số bằng cách cân bằng sai số của phương pháp với sai số làm tròn. Chương 6 gặp cùng mức sàn đó ở bước của một phương pháp tích phân. Chương 12 dùng bộ sinh số SplitMix64 của @sec:flt-roundoff để rút các số ngẫu nhiên. Mô hình làm tròn và sai số của một tổng được xét như toán học trong math3:C1.

## Các sách khác

Goldberg [@goldberg1991] là bài tổng quan kinh điển về số học dấu phẩy động cho người lập trình. Nó được đọc miễn phí và suy ra các sự kiện chính về làm tròn. Higham [@higham2002] là sách tham khảo về sai số của các phương pháp số. Chương 2 của ông trình bày mô hình của @eq:flt-model, và Chương 4 trình bày các tổng, trong đó có phương pháp của Kahan. Newman [@newman2013] trình bày ngắn gọn và thực dụng ở Chương 4 của ông. Press và các đồng tác giả [@press2007] nêu các giới hạn của số dấu phẩy động trong chương đầu của họ.
