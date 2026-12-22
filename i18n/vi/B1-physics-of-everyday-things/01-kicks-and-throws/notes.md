---
title: Ghi chú
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/notes.md
source_hash: "ec1c16f9"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
**Một lực cản tăng theo bình phương của tốc độ.** Có lẽ Newton là người đầu tiên viết lực cản lên một vật chuyển động nhanh dưới dạng một hệ số nhân với $\rho v^2$ nhân với diện tích của vật. Hệ số đó lấy từ thí nghiệm [@dupeux2010]. Hơn hai thế kỉ sau, Gustave Eiffel, kĩ sư của ngọn tháp, đưa ra một giá trị gần 0,4 cho hệ số của một quả cầu từ các thí nghiệm của ông trong không khí. Các thí nghiệm sau đó xác nhận giá trị này với các số Reynolds từ $10^3$ đến $\qty{2e5}{}$ [@dupeux2010]. Trên khoảng $\qty{2e5}{}$, lớp biên chuyển sang chảy rối và lực cản giảm: đó là khủng hoảng lực cản của @sec:kck-drag.
:::

::: note {for=history}
**Bóng xoáy và súng.** Việc nghiên cứu lực lên một quả cầu quay bắt nguồn từ Benjamin Robins, một kĩ sư súng người Anh. Sau đó là Gustav Magnus, người được ghi công cho lực này [@dupeux2010]. Magnus muốn biết vì sao một viên đạn từ một khẩu pháo không bay thẳng, và ông đã đo lực ngang lên một hình trụ quay trong một dòng không khí [@magnus1853]. Cũng lực đó làm cong một cú sút phạt, làm một quả bóng golf bị cắt bay chệch, và làm một quả bóng bàn có xoáy xuôi chúi xuống.
:::

## Ứng dụng ngày nay

- **Bóng đá mới.** Các nhà sản xuất bóng và các phòng thí nghiệm thể thao đặt các quả bóng đá mới trong ống khí động và đo lực cản và lực ngang ở các tốc độ và độ xoáy khác nhau, như Asai và nhóm của ông đã làm [@asai2007]. Hình dạng, số mảnh và các đường may dời khủng hoảng lực cản, và vì vậy thay đổi cách một quả bóng bay ở tốc độ của một đường chuyền dài hoặc một cú sút phạt.
- **Bóng golf.** Các vết lõm của một quả bóng golf làm lớp biên chuyển sang chảy rối, nên quả bóng bay trên khủng hoảng lực cản của nó trong phần lớn một cú phát bóng. Xoáy ngược của một cú phát bóng cho một lực Magnus hướng lên giữ quả bóng trên không lâu hơn.
- **Tàu thuỷ.** Các con tàu có các hình trụ quay cao, gọi là buồm rôto, dùng lực Magnus của gió để đẩy tàu về phía trước và tiết kiệm nhiên liệu.
- **Theo dõi bóng.** Các đài truyền hình bóng đá và tennis theo dõi quả bóng bằng nhiều máy quay và tính tốc độ, độ xoáy và đường cong của nó bằng các mô hình giống mô hình trong chương này.

## Thảo luận

1. Một thủ môn nói rằng một quả bóng đá mới "đổi hướng trên không" nhiều hơn quả cũ. Bạn sẽ đo những con số nào trong chương này để kiểm tra nhận định đó?
2. Một quả bóng được sút không xoáy vẫn có thể dịch sang bên một chút, và chuyển động đó khó dự đoán. Điều gì trong dòng chảy quanh quả bóng có thể thay đổi từ cú sút này sang cú sút khác?
3. Một cú sút phạt sẽ cong nhiều hơn hay ít hơn ở một sân vận động trên núi cao? Phần nào của @eq:kck-curve-radius thay đổi?

Chỉ cho một người bạn: ném một quả bóng nhựa nhẹ với một độ xoáy mạnh quanh một trục thẳng đứng, và để bạn của bạn dự đoán quả bóng cong về phía nào trước khi ném. Dùng quy tắc của @fig:kck-spin-directions để kiểm tra câu trả lời.

## Đi tiếp đến đâu

Lực cản, xoáy và các bước của RK4 còn trở lại trong tập này. Chương 3 theo dõi một quả bóng khi nó chạm đất. Độ xoáy đã làm cong đường đi của nó trên không quyết định cách nó nảy, và một quả bóng đặc trượt trên mặt đất mà không xoáy sẽ bắt đầu lăn với 5/7 tốc độ của nó. Chương 5 dùng lực cản bậc hai của @sec:kck-drag cho một người đi xe đạp, để tìm công suất mà một chuyến đi ở một tốc độ cho trước cần. Chương 11 đọc áp suất, nhiệt độ và độ ẩm của không khí, những đại lượng quyết định khối lượng riêng của nó và do đó quyết định độ dài cản và bán kính của đường cong của @eq:kck-curve-radius. Phương pháp của @sec:kck-spinning-paths, các bước nhỏ với một phép kiểm tra bằng cách chia đôi bước, dùng được cho mọi phương trình chuyển động trong tập này không có công thức cho nghiệm của nó.
