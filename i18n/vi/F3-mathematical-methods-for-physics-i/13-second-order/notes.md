---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/13-second-order/notes.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Leonhard Euler nghiên cứu các phương trình vi phân tuyến tính thuần nhất với hệ số hằng, ở mọi cấp, trong một bài báo của viện hàn lâm Berlin in năm 1743 [@euler1743]. Năm năm sau, cuốn nhập môn giải tích của ông đưa ra công thức nối hàm mũ với hàm cosin và hàm sin [@euler1748], bước biến các nghiệm phức của phương trình đặc trưng thành một dao động bên trong một đường bao. Năm 1853 William Thomson tính toán sự phóng điện của một chai Leyden, tụ điện của thời đó, qua một cuộn dây [@thomson1853]. Ông thấy rằng sự phóng điện dao động khi điện trở đủ nhỏ, và tắt dần mà không dao động khi điện trở lớn: các trường hợp cản yếu và cản mạnh của @sec:sod-damped, trong một mạch điện, nhiều thập kỉ trước khi Hertz dùng những tia lửa điện như vậy để tạo ra sóng radio [@hertz1888].
:::

## Đi tiếp đến đâu

Phương trình của chương này trở lại ở bất cứ đâu một hệ có một trạng thái nghỉ bền. Chương 11 biến các phương trình liên kết của nhiều vật nặng thành các mode chuẩn độc lập, mỗi mode là một dao động tử của chương này. Chương 14 viết một lực cưỡng bức tuần hoàn thành một chuỗi Fourier, để nguyên lí chồng chất cho đáp ứng với bất kì lực tuần hoàn nào. Ngoài tập này, dao động tử cưỡng bức là điểm khởi đầu của các dao động cưỡng bức và các sóng của M2 Dao động và sóng, và của các mạch điện xoay chiều và các bộ lọc của E1 Điện học và từ học.

## Dữ liệu

Chương này không dùng bộ dữ liệu nào. Các số đọc của @lab:sod-rc-rlc là mô phỏng: một chương trình tính các điện áp chính xác của hai mạch với các giá trị linh kiện nằm trong dung sai của chúng, được nêu trong bài thực hành, cộng thêm một nhiễu nửa đơn vị đếm và làm tròn tới một đơn vị đếm nguyên, như bộ chuyển đổi của Arduino làm. Các phép khớp xử lí chúng như một người đọc sẽ xử lí một lần đo thật, và một người đọc tự lắp mạch có thể đặt các số đọc thật vào chỗ của chúng. Chương này từng dự định dùng một bản ghi của một tòa nhà cao tầng lắc lư sau một trận động đất, nhưng không có bản ghi chuyển động mạnh công khai nào tải về được mà không cần đăng kí lại cho một sự tắt dần tự do rõ ràng.

## Các sách khác

Boas [@boas2006, Chương 8] giải các phương trình tuyến tính với hệ số hằng, với dao động tử cưỡng bức và mạch RLC nằm trong các bài toán. Riley, Hobson và Bence [@riley2006, Chương 15] trình bày các phương trình tuyến tính cấp cao hơn, cùng các phương pháp tìm nghiệm riêng. French [@french1971waves, Chương 3 và 4] trình bày các dao động tự do, các dao động cưỡng bức và cộng hưởng với các ví dụ đo được, và Taylor [@taylor1997, Chương 8] đưa ra phép khớp bình phương tối thiểu một đường thẳng mà bài thực hành dùng.
