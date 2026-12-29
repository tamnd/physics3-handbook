---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/notes.md
source_hash: "a9555692"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thuật toán của @sec:mcm-metropolis-hastings ra đời ở Los Alamos. Năm 1953, Nicholas Metropolis và bốn đồng nghiệp tính phương trình trạng thái của một chất lỏng gồm các đĩa cứng trên máy tính MANIAC [@metropolis1953]. Bốn người ấy là Arianna và Marshall Rosenbluth cùng Augusta và Edward Teller. Họ dịch chuyển mỗi lần một hạt và chấp nhận bước chuyển với trọng số Boltzmann. Chương 13 của F5 dùng cùng quy tắc ấy cho các mô hình spin. Tên của phương pháp lấy từ tác giả đứng đầu.
:::

::: note {for=history}
W. Keith Hastings, một nhà thống kê ở Đại học Toronto, mở rộng quy tắc vào năm 1970 cho những đề xuất không đối xứng [@hastings1970]. Ông cũng đặt nó vào ngôn ngữ của thống kê. Suốt hai mươi năm, ít nhà thống kê dùng nó. Bước ngoặt đến vào khoảng năm 1990, khi máy tính nhanh gặp bộ lấy mẫu Gibbs và các mô hình Bayes có nhiều tham số. Năm 1997, Roberts, Gelman và Gilks tìm ra bước cho tỉ lệ 23,4 phần trăm [@roberts1997].
:::

::: note {for=history}
Năm 2010, Jonathan Goodman và Jonathan Weare, ở Viện Courant tại New York, đề xuất các bộ lấy mẫu tập hợp không thay đổi dưới các ánh xạ tuyến tính [@goodman2010]. Năm 2013, Daniel Foreman-Mackey và các đồng nghiệp phát hành `emcee`, một gói Python ngắn gọn cho bước kéo giãn [@foremanmackey2013]. Chỉ trong vài năm, nó lan khắp ngành thiên văn học.
:::

## Đi tiếp về đâu

Một mục sau của chương này gán cho mỗi tham số một động lượng và dịch chuyển chuỗi bằng các bước nhảy cóc của Chương 7 của F5. Đó là Monte Carlo Hamilton. Các mục sau cũng kiểm định xem nhiều chuỗi có khớp nhau không. Bài thực hành của chương khớp $H_0$ và mật độ vật chất từ DES-SN5YR với ma trận hiệp phương sai đầy đủ của các siêu tân tinh. Chương 6 cho sai số của một trung bình tính từ một chuỗi có các điểm tương quan với nhau. Chương 13 của F5 dùng thuật toán Metropolis để lấy mẫu các trạng thái của một mô hình spin ở một nhiệt độ cho trước. Chương 10 cần bằng chứng, thứ mà một chuỗi không cho, và tính nó bằng những cách khác.

Các chuỗi Markov và sự hội tụ của chúng được trình bày như toán học trong math3:C13.

## Các sách khác

Gelman và các đồng nghiệp [@gelman2013] trình bày thuật toán Metropolis, cách chỉnh nó và các phép kiểm tra nó cho những người làm thống kê. MacKay [@mackay2003] giải thích các phương pháp Monte Carlo cho các nhà vật lí trong vài chương sáng sủa, có tính sẵn cái giá của một bước đi ngẫu nhiên.
