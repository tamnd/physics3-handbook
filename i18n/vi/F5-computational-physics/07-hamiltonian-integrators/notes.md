---
title: Ghi chú
source: content/F5-computational-physics/07-hamiltonian-integrators/notes.md
source_hash: "9e82511e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phương pháp nhảy cóc còn có trước cả máy tính. Trong Quyển I của bộ Principia, Mệnh đề 1 suy ra định luật diện tích từ một vật trôi theo những đoạn thẳng. Cứ sau những khoảng thời gian bằng nhau, vật lại nhận một cú hích hướng về tâm [@newton1687]. Đó là một chuỗi cú hích và bước trôi, và mọi tam giác của nó đều có cùng diện tích. Hairer, Lubich và Wanner lần theo phương pháp này từ Newton tới các ứng dụng hiện đại [@hairer2003].
:::

::: note {for=history}
Từ năm 1907, Carl Størmer dùng @eq:ham-stormer cùng những biến thể bậc cao hơn để giải thích cực quang [@hairer2003]. Ông theo dấu các electron từ Mặt Trời bay trong từ trường của Trái Đất. Các phép tính đều làm bằng tay. Năm 1967, Loup Verlet dùng cùng quy tắc ấy cho 864 nguyên tử trong một mô hình argon lỏng [@verlet1967]. Ngành động lực học phân tử đến nay vẫn gọi nó theo tên ông. Năm 1961, Richard Feynman dạy nó cho sinh viên năm thứ nhất, với vận tốc đặt ở các nửa bước, cho một hành tinh quay quanh Mặt Trời [@feynman1963].
:::

::: note {for=history}
Năm 1838, Joseph Liouville chứng minh rằng nghiệm của một số hệ phương trình giữ nguyên thể tích, và định lí về không gian pha mang tên ông. Mãi về sau người ta mới chủ ý xây dựng các phương pháp tích phân symplectic. Năm 1983, Ronald Ruth viết ra các phương pháp bậc 2 và bậc 3 dưới dạng tích của các ánh xạ chính tắc [@ruth1983]. Ông dùng chúng để theo các hạt đi nhiều vòng trong máy gia tốc. Haruo Yoshida ghép các bước nhảy cóc có độ dài được chọn trước, trong đó có những bước âm, thành các phương pháp symplectic bậc 4, 6 và 8 [@yoshida1990].
:::

::: note {for=history}
Câu hỏi vì sao một phương pháp symplectic giữ được năng lượng trong thời gian dài được giải quyết vào những năm 1990. Giancarlo Benettin và Antonio Giorgilli chứng minh rằng một bước như thế đi theo chuyển động đúng của một hàm Hamilton bóng [@benettin1994]. Sai số nhỏ theo hàm mũ của $1/h$. Hairer, Lubich và Wanner trình bày lí thuyết về các phương trình sửa đổi này, cùng các điều kiện của nó [@hairer2006].
:::

::: note {for=history}
Điểm cận nhật của Sao Thuỷ quay nhanh hơn một chút so với mức mà lực hút của các hành tinh khác giải thích được. Đến cuối thế kỉ mười chín, các nhà thiên văn đã ước lượng phần dư ấy vào khoảng 43 giây cung mỗi thế kỉ. Năm 1915, Albert Einstein suy ra độ quay này từ thuyết tương đối rộng [@einstein1915]. Một chương trình muốn kiểm tra hiệu ứng này phải giữ độ quay do chính nó gây ra nhỏ hơn rất nhiều, như @ex:ham-mercury-step cho thấy.
:::

::: note {for=history}
Sai số làm tròn khiến một lần chạy của nhiều nguyên tử không quay về được trạng thái đầu. Năm 1993, Dominique Levesque và Loup Verlet loại bỏ sai số làm tròn [@levesque1993]. Họ lưu các vị trí dưới dạng số nguyên và làm tròn cả lực về số nguyên, nhờ đó mỗi bước có thể được đảo ngược một cách chính xác. Khối khí hỗn loạn của họ khi ấy quay về trạng thái đầu đúng đến từng bit.
:::

## Đi tiếp về đâu

Chương 14 dùng Verlet vận tốc cho chuyển động của nhiều nguyên tử. Ở đó việc tính lực là phần tốn kém nhất, nên chỉ một lần tính lực mỗi bước là điều quyết định việc chọn phương pháp. Tập M3 suy ra các phương trình Hamilton từ hàm Lagrange, và trình bày các phép biến đổi chính tắc nằm sau các ánh xạ symplectic. Các phương pháp symplectic và điều kiện bậc của chúng được trình bày ở math3:C10.

## Các sách khác

Cuốn sách của Hairer, Lubich và Wanner [@hairer2006] là tài liệu chuẩn về tích phân hình học, với các phương pháp symplectic, phép tách, tính khả nghịch và lí thuyết về hàm Hamilton bóng. Bài tổng quan của họ về phương pháp Störmer-Verlet [@hairer2003] trình bày cùng nội dung ấy cho phương pháp nhảy cóc trong năm mươi trang, kèm theo lịch sử của nó. Newman [@newman2013] trình bày phương pháp nhảy cóc và phương pháp Verlet ở Chương 8 của ông, với các chương trình Python.
