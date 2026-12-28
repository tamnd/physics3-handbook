---
title: Ghi chú
source: content/E3-optics/11-fourier-optics/notes.md
source_hash: "a20eac54"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fourier nghiên cứu sự truyền nhiệt trong chất rắn. Trong cuốn sách năm 1822, ông viết một hàm thành chuỗi các hàm sin và cosin [@fourier1822]. Ông cho mỗi hệ số dưới dạng một tích phân của hàm. Tích phân của chương này là cùng công cụ đó, với một vị trí ngang qua mặt nạ thay cho một vị trí trong chất rắn.
:::

::: note {for=history}
Ernst Abbe thiết kế kính hiển vi cùng Carl Zeiss ở Jena. Năm 1873, ông lập luận rằng vật kính của kính hiển vi tạo ảnh từ ánh sáng mà vật làm nhiễu xạ [@abbe1873]. Chi tiết mảnh nhất mà kính cho thấy do bước sóng và khẩu độ của vật kính quyết định. @sec:fop-imaging diễn đạt ý của ông bằng ngôn ngữ của tần số không gian.
:::

::: note {for=history}
Năm 1906, A. B. Porter mô tả những thí nghiệm đơn giản về lí thuyết của Abbe [@porter1906]. Ông dùng đèn hồ quang chiếu sáng một lưới dây, có khoảng 30 sợi dây trên mỗi xentimét. Một thấu kính tạo ảnh nhiễu xạ của lưới dây, và các tấm bìa có lỗ chọn lấy từng phần của ảnh ấy. Ngày nay những thí nghiệm kiểu này thường được gọi theo tên Abbe và Porter.
:::

## Đi tiếp đến đâu

Tấm bìa trong mặt phẳng Fourier của hệ 4f lọc các tần số không gian của ảnh. Cùng phép lọc đó, làm trên máy tính, làm ảnh chụp sắc nét hơn. Nó cũng xóa nhiễu đều đặn trên các ảnh quét. Các nhà sản xuất thấu kính và cảm biến dùng hàm truyền của @sec:fop-imaging để công bố độ nét của sản phẩm. Chương 12 dùng các bậc sắc nét của @eq:fop-n-slits để tách ánh sáng thành các màu. F4 xét biến đổi Fourier và hàm delta dưới góc độ toán học.

## Dữ liệu

Mọi ảnh nhiễu xạ của chương này đều tính từ @eq:fop-transform hoặc các dạng khác của phương trình này, không phải ảnh chụp. Chương trình vẽ hình tính các biến đổi Fourier bằng số, và đối chiếu chúng với @eq:fop-slit, @eq:fop-circle và @eq:fop-n-slits. Các giá trị 0,405; 0,045 và 0,016 của cách tử vạch là $(2/(m\pi))^2$ với $m = 1$, 3 và 5. Lưới có các vạch cách nhau \qty{0.10}{mm} và ô vuông hở rộng \qty{0.07}{mm} là giá trị điển hình của một lưới dây mảnh. Khoảng cách rãnh của đĩa CD, đĩa DVD và đĩa Blu-ray trong @exr:fop-frequencies là các giá trị chuẩn của ba định dạng. Các số đọc của bài thực hành được mô phỏng từ ảnh nhiễu xạ chính xác, có thêm sai số, và không phải phép đo. Lũy thừa 2,2 là phép gần đúng thông dụng cho cách mã hóa mà điện thoại và màn hình dùng cho giá trị điểm ảnh. Các hàm truyền ở @sec:fop-imaging là hàm truyền của đồng tử tròn không có khuyết tật. Thấu kính thật truyền kém hơn.

## Các sách khác

Hecht [@hecht2017] dành cho quang học Fourier một chương riêng, với ảnh chụp các mặt nạ thật và biến đổi Fourier của chúng. Saleh và Teich [@saleh2019] bắt đầu quang học Fourier từ sóng phẳng và tần số không gian, như chương này. Goodman [@goodman2017] là sách chuẩn ở bậc sau đại học. Sách xét mặt nạ đặt trước và sau thấu kính, và các hàm truyền của sự tạo ảnh.
