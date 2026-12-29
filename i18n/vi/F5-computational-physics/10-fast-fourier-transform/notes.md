---
title: Ghi chú
source: content/F5-computational-physics/10-fast-fourier-transform/notes.md
source_hash: "fdddf405"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Gauss tìm ra thuật toán nhanh vào khoảng năm 1805, để khớp quỹ đạo của các tiểu hành tinh mới Pallas và Juno với một vài quan sát. Ông viết quỹ đạo thành một chuỗi lượng giác ngắn và tách tổng của các hệ số của nó thành những tổng ngắn hơn, như @sec:fft-fast làm. Ghi chép ấy không được công bố khi ông còn sống, và chỉ xuất hiện năm 1866, bằng tiếng Latinh, trong tập thứ ba của toàn tập của ông. Heideman, Johnson và Burrus đã lần theo ý tưởng này từ Gauss qua nhiều lần được tìm lại trong thế kỉ hai mươi [@heideman1984].
:::

::: note {for=history}
James Cooley và John Tukey công bố thuật toán năm 1965, trong năm trang của tạp chí Mathematics of Computation [@cooley1965]. Họ không biết đến Gauss. Điều làm thay đổi thế giới là thời điểm: lúc ấy máy tính đã đủ nhanh để phép biến đổi trở nên quan trọng, và cái giá $N\log_2 N$ thay cho $N^2$ biến những việc mất hàng giờ thành những việc mất vài giây. Chỉ trong vài năm, FFT đã được dùng trong địa chấn học, ra đa, tinh thể học và âm thanh, và ngày nay nó chạy trong mọi chiếc điện thoại.
:::

::: note {for=history}
Cửa sổ Hann mang tên nhà khí tượng học người Áo Julius von Hann, người đã làm trơn các bản ghi thời tiết bằng những trọng số có hình dạng này. Năm 1978, Fredric Harris tập hợp các cửa sổ đang được dùng và so sánh độ rò rỉ cùng độ rộng đỉnh của chúng trong một bài báo dài [@harris1978]. Các bảng của ông vẫn là nơi để tra khi một phổ cần một cửa sổ khác cửa sổ Hann.
:::

::: note {for=teachers}
Có thể cho thấy hiện tượng chồng phổ mà không cần máy tính. Hãy quay phim một chiếc quạt đang quay hay một bánh xe ô tô bằng điện thoại, và tần số khung hình của máy quay sẽ lấy mẫu chuyển động: ở một số tốc độ, cánh quạt đứng yên hoặc quay ngược. Hình động của @fig:fft-alias cho cùng bức tranh đó với các thanh trượt. @exr:fft-alias-bat cho thấy mặt kém vô hại hơn: một tần số chồng phổ trong một bản ghi không thể gỡ bỏ về sau.
:::

::: note {for=teachers}
Học sinh gặp phép biến đổi như một hộp đen thường tin rằng các ô chính là các tần số có trong âm thanh. `Example_tone` và `Example_leakage` cùng nhau cho thấy điều đó chỉ đúng với các âm đơn nằm đúng trên một ô. Sẽ có ích nếu để học sinh dời âm đơn của `Example_leakage` từ 440 Hz sang 375 Hz rồi quay lại, và nhìn phần rò rỉ xuất hiện rồi biến mất.
:::

## Đi tiếp về đâu

Phần thứ hai của chương lọc một tín hiệu bằng FFT, lấy đạo hàm trong không gian Fourier, và ghi một nốt nhạc bằng điện thoại. Chương 11 giải phương trình truyền nhiệt, ở đó mỗi hàm sin của lưới tắt dần với tốc độ riêng của nó. Chương 9 của Tập M2 trình bày giải tích Fourier, với tên gọi vật lí của phép biến đổi rời rạc, tần số Nyquist và rò rỉ phổ.

## Các sách khác

Newman [@newman2013] trình bày phép biến đổi rời rạc và FFT trong Chương 7 của ông, với phổ của một âm thanh là một trong các ví dụ. Press và các cộng sự [@press2007] cho FFT cùng các chương trình trong Chương 12 của họ, và các ứng dụng của nó, kể cả cửa sổ và rò rỉ phổ, trong Chương 13.
