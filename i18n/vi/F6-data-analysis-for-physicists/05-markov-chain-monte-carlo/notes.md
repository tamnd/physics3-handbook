---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/05-markov-chain-monte-carlo/notes.md
source_hash: "3eb85d96"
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

::: note {for=history}
Monte Carlo Hamilton ra đời từ lí thuyết trường trên mạng. Năm 1987, Simon Duane, Anthony Kennedy, Brian Pendleton và Duncan Roweth cần lấy mẫu các trường của sắc động lực học lượng tử trên một mạng [@duane1987]. Họ ghép động lực học phân tử của các trường với một bước chấp nhận của Metropolis, và gọi kết quả là Monte Carlo lai (hybrid Monte Carlo). Radford Neal đưa nó vào thống kê trong những năm 1990, và bài tổng quan năm 2011 của ông vẫn là tài liệu chuẩn [@neal2011]. Chương trình Stan, phát hành năm 2012, biến nó thành bộ lấy mẫu mặc định của nhiều nhà thống kê.
:::

::: note {for=history}
Năm 1992, Andrew Gelman và Donald Rubin đề nghị chạy nhiều chuỗi từ những điểm xuất phát rải rác và so sánh chúng với nhau [@gelman1992]. Hệ số giảm thang đo tiềm năng của họ trở thành một phép kiểm định tiêu chuẩn cho sự hội tụ. Năm 2021, Aki Vehtari và các đồng nghiệp tinh chỉnh nó bằng các chuỗi tách đôi và thứ hạng, và đề nghị ngưỡng chặt hơn là 1,01 [@vehtari2021].
:::

::: note {for=history}
Năm 2014, Marc Betoule và các đồng nghiệp đưa ra cách nén một giản đồ Hubble thành các nút [@betoule2014]. Phép phân tích chung các đường cong ánh sáng của họ gồm 740 siêu tân tinh từ SDSS-II, SNLS và các khảo sát khác. Họ chứng tỏ rằng các môđun ở 31 nút theo $\ln z$, cùng ma trận hiệp phương sai của chúng, giữ được nội dung vũ trụ học của giản đồ đầy đủ cho các mô hình trơn.
:::

## Đi tiếp về đâu

@sec:mcm-hamiltonian đã mượn bước nhảy cóc của Chương 7 của F5, cùng giới hạn ổn định của nó (@sec:ham-energy). Chương 6 cho sai số của một trung bình tính từ một chuỗi có các điểm tương quan với nhau. Chương ấy cũng cho biết một chuỗi đáng giá bao nhiêu điểm độc lập. Chương 13 của F5 dùng thuật toán Metropolis để lấy mẫu các trạng thái của một mô hình spin ở một nhiệt độ cho trước. Chương 10 cần bằng chứng, thứ mà một chuỗi không cho, và tính nó bằng những cách khác. Chương 13 kết hợp những giá trị $H_0$ không khớp nhau, như các giá trị từ bài thực hành của Chương 4, của Chương 5 và của Planck.

Các chuỗi Markov và sự hội tụ của chúng được trình bày như toán học trong math3:C13.

## Các sách khác

Gelman và các đồng nghiệp [@gelman2013] trình bày thuật toán Metropolis, cách chỉnh nó và các phép kiểm tra nó cho những người làm thống kê. MacKay [@mackay2003] giải thích các phương pháp Monte Carlo cho các nhà vật lí trong vài chương sáng sủa, có tính sẵn cái giá của một bước đi ngẫu nhiên.
