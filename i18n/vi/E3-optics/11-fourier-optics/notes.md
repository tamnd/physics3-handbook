---
title: Ghi chú
source: content/E3-optics/11-fourier-optics/notes.md
source_hash: "68c7c671"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Joseph Fourier nghiên cứu sự truyền nhiệt trong chất rắn. Trong cuốn sách năm 1822, ông viết một hàm thành chuỗi các hàm sin và cosin [@fourier1822]. Ông cho mỗi hệ số dưới dạng một tích phân của hàm. Tích phân của chương này là cùng công cụ đó, với một vị trí ngang qua mặt nạ thay cho một vị trí trong chất rắn.
:::

::: note {for=history}
Ernst Abbe thiết kế kính hiển vi cùng Carl Zeiss ở Jena. Năm 1873, ông lập luận rằng vật kính của kính hiển vi tạo ảnh từ ánh sáng mà vật làm nhiễu xạ [@abbe1873]. Chi tiết mảnh nhất mà kính cho thấy do bước sóng và khẩu độ của vật kính quyết định. Phần còn lại của chương này chuyển ý của ông sang ngôn ngữ của tần số không gian.
:::

## Đi tiếp đến đâu

Phần còn lại của chương đặt một thấu kính thứ hai sau thấu kính thứ nhất, để tạo hệ 4f. Một tấm bìa trong mặt phẳng Fourier giữa hai thấu kính lọc các tần số không gian của ảnh. Cùng ý đó giải thích lí thuyết của Abbe về kính hiển vi và hàm truyền của máy ảnh. Một bài thực hành so sánh các ảnh nhiễu xạ đo được với biến đổi Fourier của chúng. Chương 12 dùng các bậc sắc nét của @eq:fop-n-slits để tách ánh sáng thành các màu. F4 xét biến đổi Fourier và hàm delta dưới góc độ toán học.

## Dữ liệu

Mọi ảnh nhiễu xạ của chương này đều tính từ @eq:fop-transform hoặc các dạng khác của phương trình này, không phải ảnh chụp. Chương trình vẽ hình tính các biến đổi Fourier bằng số, và đối chiếu chúng với @eq:fop-slit, @eq:fop-circle và @eq:fop-n-slits. Các giá trị 0,405; 0,045 và 0,016 của cách tử vạch là $(2/(m\pi))^2$ với $m = 1$, 3 và 5. Lưới có các vạch cách nhau \qty{0.10}{mm} và ô vuông hở rộng \qty{0.07}{mm} là giá trị điển hình của một lưới dây mảnh. Khoảng cách rãnh của đĩa CD, đĩa DVD và đĩa Blu-ray trong @exr:fop-frequencies là các giá trị chuẩn của ba định dạng.

## Các sách khác

Hecht [@hecht2017] dành cho quang học Fourier một chương riêng, với ảnh chụp các mặt nạ thật và biến đổi Fourier của chúng. Saleh và Teich [@saleh2019] bắt đầu quang học Fourier từ sóng phẳng và tần số không gian, như chương này. Goodman [@goodman2017] là sách chuẩn ở bậc sau đại học. Sách xét mặt nạ đặt trước và sau thấu kính, và các hàm truyền của sự tạo ảnh.
