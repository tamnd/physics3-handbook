---
title: Ghi chú
source: content/F3-mathematical-methods-for-physics-i/13-second-order/notes.md
source_hash: "9f0e95f7"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Leonhard Euler nghiên cứu các phương trình vi phân tuyến tính thuần nhất với hệ số hằng, ở mọi cấp, trong một bài báo của viện hàn lâm Berlin in năm 1743 [@euler1743]. Năm năm sau, cuốn nhập môn giải tích của ông đưa ra công thức nối hàm mũ với hàm côsin và hàm sin [@euler1748]. Nhờ công thức đó, các nghiệm phức của phương trình đặc trưng trở thành một dao động nằm trong đường bao. Năm 1853 William Thomson tính sự phóng điện của một chai Leyden, tụ điện của thời đó, qua một cuộn dây [@thomson1853]. Ông thấy dòng phóng điện dao động khi điện trở đủ nhỏ, và tắt dần mà không dao động khi điện trở lớn. Đó là trường hợp cản yếu và cản mạnh của @sec:sod-damped, trong một mạch điện. Nhiều thập kỉ sau, Hertz dùng những tia lửa điện như vậy để tạo ra sóng radio [@hertz1888].
:::

## Đi tiếp về đâu

Phương trình của chương này trở lại ở mọi hệ có một trạng thái nghỉ bền. Chương 11 tách các phương trình liên kết của nhiều vật nặng thành các mode chuẩn độc lập, mỗi mode là một dao động tử của chương này. Chương 14 viết một lực cưỡng bức tuần hoàn thành chuỗi Fourier, nhờ đó nguyên lí chồng chất cho đáp ứng với mọi lực tuần hoàn. Ngoài tập này, tập M2 Dao động và sóng xuất phát từ dao động tử cưỡng bức để đi tới dao động cưỡng bức và sóng. Tập E1 Điện học và từ học dựa vào nó để xây dựng mạch điện xoay chiều và các bộ lọc.

## Dữ liệu

Chương này không dùng bộ dữ liệu nào. Các số đọc của @lab:sod-rc-rlc là mô phỏng. Một chương trình tính điện áp chính xác của hai mạch, với các giá trị linh kiện nêu trong bài thực hành, đều nằm trong dung sai. Chương trình cộng thêm nhiễu nửa đơn vị đếm rồi làm tròn tới đơn vị đếm nguyên, như bộ chuyển đổi của Arduino. Các phép khớp xử lí những số đọc này như một lần đo thật, nên nếu tự lắp mạch, bạn chỉ việc thay chúng bằng số đọc của mình. Chúng tôi từng định dùng bản ghi của một tòa nhà cao tầng lắc lư sau động đất. Nhưng trong các bản ghi chuyển động mạnh công khai, tải về không cần đăng kí, không bản nào có một đoạn tắt dần tự do rõ ràng.

## Các sách khác

Boas [@boas2006, Chương 8] giải các phương trình tuyến tính với hệ số hằng, và trong phần bài tập có dao động tử cưỡng bức và mạch RLC. Riley, Hobson và Bence [@riley2006, Chương 15] trình bày các phương trình tuyến tính cấp cao hơn, cùng các phương pháp tìm nghiệm riêng. French [@french1971waves, Chương 3 và 4] trình bày dao động tự do, dao động cưỡng bức và cộng hưởng với các ví dụ đo thật, còn Taylor [@taylor1997, Chương 8] đưa ra phép khớp bình phương tối thiểu một đường thẳng mà bài thực hành dùng.
