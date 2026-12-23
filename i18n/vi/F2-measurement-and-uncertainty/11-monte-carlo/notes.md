---
title: Ghi chú
source: content/F2-measurement-and-uncertainty/11-monte-carlo/notes.md
source_hash: "b37f39a5"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Stanislaw Ulam nảy ra ý tưởng này năm 1946, khi ông chơi trò xếp bài trong một lần bị ốm. Thay vì đếm các cách một ván bài có thể kết thúc, hãy chia nhiều ván và đếm số ván thắng. Cùng John von Neumann, ông dùng ý tưởng đó trên máy tính ENIAC cho đường đi của các neutron qua vật chất. Nicholas Metropolis đặt tên nó theo sòng bạc Monte Carlo. Metropolis và Ulam mô tả phương pháp này cho các nhà thống kê năm 1949 [@metropolis1949]. Box và Muller đưa ra quy tắc của họ cho các lần rút có phân bố chuẩn năm 1958 [@box1958]. Năm 1968, Marsaglia chỉ ra rằng các bộ sinh thời đó đặt các số của chúng trên các mặt phẳng [@marsaglia1968]. Phương pháp đến với đo lường học muộn hơn nhiều. JCGM 101, bản bổ sung thứ nhất của GUM, biến nó thành một cách chuẩn để đánh giá độ bất định năm 2008 [@jcgm2008mc].
:::

## Đi tiếp về đâu

Chương 12 chuyển sang các sai số mà một mô phỏng các đầu vào đã nêu không thể cho thấy, tức các sai số hệ thống mà một bảng tổng hợp bỏ sót. Chương 13 báo cáo các khoảng phủ của chương này cùng tên gọi và xác suất phủ của chúng. Một lan truyền Monte Carlo không cần gì mới cho nhiều đầu ra cùng lúc. Mỗi lần thử cho một vectơ các đầu ra, và hiệp phương sai của chúng đến từ chính các lần thử đó, như trong bản bổ sung thứ hai của GUM [@jcgm2011gum2]. Số ngẫu nhiên và mô phỏng được trình bày ở math3:P1, Chương 13, và các luật số lớn ở math3:P1, Chương 10. Tích phân Monte Carlo và sai số của nó nằm ở math3:C13, Chương 1, hiện đang dự kiến. Bootstrap, phương pháp rút các mẫu mới từ dữ liệu, nằm ở math3:P2, Chương 9.

## Các sách khác

Taylor [@taylor1997] đưa ra các quy tắc lan truyền độ bất định trong Chương 3 của ông. Đó là luật lan truyền mà chương này kiểm tra, và ông không trình bày lan truyền Monte Carlo. JCGM 101 [@jcgm2008mc] là tài liệu tham chiếu cho phương pháp này, có miễn phí từ BIPM, với các ví dụ có lời giải cùng các khoảng của chúng. NIST Uncertainty Machine [@lafarge2015] chạy cả hai phương pháp trên một mô hình của riêng bạn, và bài báo về nó giải một số ví dụ.
