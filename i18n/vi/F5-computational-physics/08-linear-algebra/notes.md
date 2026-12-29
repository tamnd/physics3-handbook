---
title: Ghi chú
source: content/F5-computational-physics/08-linear-algebra/notes.md
source_hash: "4dd15159"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Phép khử đã có từ khoảng hai nghìn năm trước. Sách *Cửu chương toán thuật* của Trung Hoa giải các hệ nhiều ẩn bằng que tính xếp trên một bàn tính. Sách dùng chính những phép biến đổi theo cột mà ngày nay ta vẫn dùng. Ở châu Âu, quy tắc này đi vào sách giáo khoa từ các ghi chép về đại số của Newton. Gauss dùng nó khi khớp quỹ đạo theo phương pháp bình phương tối thiểu, nhưng phải đến thế kỉ hai mươi, phương pháp mới gắn liền với tên ông. Grcar kể lại toàn bộ câu chuyện [@grcar2011].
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

::: note {for=teachers}
Người vận hành lưới điện dùng mô hình DC hằng ngày, vì nó tuyến tính và tính nhanh. Họ hiệu chỉnh nó để tính đến tổn hao, và khi cần thì kiểm tra các dòng công suất của nó bằng hệ phương trình AC đầy đủ. Stott, Jardim và Alsaç so sánh hai mô hình và liệt kê những gì mô hình DC bỏ qua [@stott2009]. MATPOWER, nguồn của bài toán mẫu 14 nút, giải được cả hai [@zimmerman2011].
:::

## Đi tiếp về đâu

Các mục sau của chương này khớp dữ liệu theo phương pháp bình phương tối thiểu và xem xét điều kiện của hệ phương trình chuẩn. Chúng tìm các mode của những vật nặng liên kết với nhau từ các trị riêng, và thử các phương pháp trên một mạng điện trở lắp trên bảng mạch cắm. Chương 11 về phương trình đạo hàm riêng dùng bộ giải ba đường chéo của @sec:lin-lu ở mỗi bước của phương pháp Crank-Nicolson. Tập F3 trình bày đại số ma trận và các giá trị kì dị đứng sau @eq:mtx-condition.

## Các sách khác

Trefethen và Bau [@trefethen1997] dạy môn này qua những bài giảng ngắn, với điều kiện và tính ổn định ở Phần III và việc giải hệ phương trình ở Phần IV. Golub và Van Loan [@golub2013] là sách tham khảo về thuật toán, có cả hệ thưa và hệ dạng băng. Higham [@higham2002] suy ra các cận sai số một cách cẩn thận và kể lịch sử của từng cận. Newman [@newman2013] trình bày phép khử, phân tích LU và hệ ba đường chéo trong Chương 6, với các chương trình viết bằng Python.
