---
title: Ghi chú
source: content/F5-computational-physics/08-linear-algebra/notes.md
source_hash: "c55ee531"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phép khử đã có từ khoảng hai nghìn năm trước. Sách *Cửu chương toán thuật* của Trung Hoa giải các hệ nhiều ẩn bằng que tính xếp trên một tấm bảng. Sách dùng chính những phép biến đổi theo cột mà ngày nay ta vẫn dùng. Ở châu Âu, quy tắc này đi vào sách giáo khoa từ các ghi chép về đại số của Newton. Gauss dùng nó khi khớp quỹ đạo theo phương pháp bình phương tối thiểu, nhưng phải đến thế kỉ hai mươi, phương pháp mới gắn liền với tên ông. Grcar kể lại toàn bộ câu chuyện [@grcar2011].
:::

::: note {for=history}
Những máy tính điện tử đầu tiên làm dấy lên một nỗi lo: sai số làm tròn của hàng triệu phép tính liệu có nhấn chìm đáp số? Một ước lượng năm 1943 cho rằng sai số có thể tăng bốn lần với mỗi ẩn thêm vào [@higham2002]. Năm 1947, John von Neumann và Herman Goldstine phân tích đầy đủ sai số làm tròn của quá trình này [@vonneumann1947]. Với các ma trận đối xứng xác định dương, hai ông chặn trên được sai số, và chỉ ra rằng sai số tăng chậm hơn nhiều so với nỗi lo của những người bi quan. Bài báo của họ thường được coi là khởi đầu của giải tích số hiện đại.
:::

::: note {for=history}
Năm 1948, Alan Turing viết phép khử dưới dạng tích của một ma trận tam giác dưới và một ma trận tam giác trên [@turing1948]. Trong cùng bài báo, ông đặt tên *số điều kiện* cho hệ số mà một ma trận có thể khuếch đại sai số của dữ liệu. James Wilkinson, người từng cùng Turing làm máy tính ACE, đã lật ngược câu hỏi vào năm 1961 [@wilkinson1961]. Ông không hỏi đáp số tính được sai bao nhiêu, mà hỏi nó là nghiệm đúng của bài toán lân cận nào. Cách nhìn ngược này giải thích vì sao phép khử có chọn phần tử trội theo cột lại hiệu quả đến thế, và cận tăng trưởng $2^{N-1}$ cũng đến từ chính bài báo ấy.
:::

::: note {for=history}
Hilbert gặp ma trận mang tên ông vào năm 1894, khi khớp đa thức trên một khoảng theo phương pháp bình phương tối thiểu [@hilbert1894]. Ông tính định thức của nó, một con số rất nhỏ. Về sau, ma trận này trở thành phép thử chuẩn cho một hệ điều kiện xấu, vì số điều kiện của nó tăng rất nhanh và ma trận nghịch đảo chính xác của nó đã biết.
:::

::: note {for=history}
Trong một thế kỉ rưỡi sau Gauss và Legendre, các phép khớp bình phương tối thiểu đều dùng hệ phương trình chuẩn. Năm 1961, Läuchli chỉ ra cách chúng có thể thất bại trên một ma trận hoàn toàn không có điều kiện xấu [@lauchli1961]. Năm 1958, Householder đã đưa ra các phép phản xạ, để đưa một ma trận về dạng tam giác mà không bao giờ phải bình phương nó [@householder1958]. Năm 1965, Golub ghép hai ý ấy lại với nhau [@golub1965]. Ông xây dựng chi tiết cách khớp bằng phép phân tích QR của Householder. Việc phân tích sai số làm tròn của cách này đến trong vài năm sau đó. Từ đó đến nay, các chương trình thư viện cho bình phương tối thiểu đều làm theo cách ấy.
:::

::: note {for=history}
Năm 1929, Richard von Mises và Hilda Pollaczek-Geiringer mô tả phương pháp lũy thừa, trong một bài báo về những cách thực hành để giải phương trình [@vonmises1929]. Các phép quay của Jacobi còn ra đời sớm hơn hơn 80 năm. Năm 1846, Jacobi dùng chúng cho những biến đổi chậm của quỹ đạo các hành tinh, và ông quay ma trận của mình bằng tay [@jacobi1846]. Phương pháp này được dùng trở lại trên những máy tính điện tử đầu tiên. Nó viết thành chương trình rất ngắn, và mỗi bước là một phép quay, nhờ đó sai số làm tròn luôn nhỏ.
:::

::: note {for=teachers}
Vạch cacbon ở @sec:lin-eigen không chỉ là phép thử cho một mô hình. Cường độ của vạch gần 607 sóng trên mỗi centimét là cách chuẩn để đo lượng cacbon chứa trong một tấm silic. Newman và Willis đã dùng nó theo cách ấy [@newman1965]. Cả lớp có thể so sánh mode định xứ của chuỗi với vạch đo được. Sau đó có thể hỏi xem 5 phần trăm còn lệch nói gì về các lò xo.
:::

::: note {for=teachers}
Người vận hành lưới điện dùng mô hình DC hằng ngày, vì nó tuyến tính và tính nhanh. Họ hiệu chỉnh nó để tính đến tổn hao, và khi cần thì kiểm tra các dòng công suất của nó bằng hệ phương trình AC đầy đủ. Stott, Jardim và Alsaç so sánh hai mô hình và liệt kê những gì mô hình DC bỏ qua [@stott2009]. MATPOWER, nguồn của bài toán mẫu 14 nút, giải được cả hai [@zimmerman2011].
:::

## Đi tiếp về đâu

Chương 9 biến bài toán giá trị riêng của một phương trình vi phân thành bài toán giá trị riêng của một ma trận ba đường chéo. Chương ấy tìm các mức năng lượng của một giếng lượng tử bằng các ý tưởng của @sec:lin-eigen. Chương 11 về phương trình đạo hàm riêng dùng bộ giải ba đường chéo của @sec:lin-lu ở mỗi bước của phương pháp Crank-Nicolson. Tập F2 trình bày thống kê của phép khớp bình phương tối thiểu, còn Tập F3 trình bày đại số ma trận và các giá trị kì dị đứng sau @eq:mtx-condition.

## Các sách khác

Trefethen và Bau [@trefethen1997] dạy môn này qua những bài giảng ngắn, với điều kiện và tính ổn định ở Phần III và việc giải hệ phương trình ở Phần IV. Golub và Van Loan [@golub2013] là sách tham khảo về thuật toán, có cả hệ thưa và hệ dạng băng. Higham [@higham2002] suy ra các cận sai số một cách cẩn thận và kể lịch sử của từng cận. Newman [@newman2013] trình bày phép khử, phân tích LU và hệ ba đường chéo trong Chương 6, với các chương trình viết bằng Python. Golub và Van Loan trình bày bình phương tối thiểu bằng QR trong Chương 5 của họ. Bài toán giá trị riêng đối xứng, cùng với phương pháp Jacobi, nằm ở Chương 8.
