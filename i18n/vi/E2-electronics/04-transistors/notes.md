---
title: Ghi chú
source: content/E2-electronics/04-transistors/notes.md
source_hash: "2d55461e"
translator: agent
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Tháng 12 năm 1947, John Bardeen và Walter Brattain ở Bell Labs ấn hai tiếp điểm bằng vàng lên một tinh thể germani. Hai tiếp điểm cách nhau chưa tới một milimét. Dòng điện của tiếp điểm này điều khiển dòng điện của tiếp điểm kia, và công suất được khuếch đại. Năm 1948, họ công bố tranzito tiếp điểm [@bardeen1948]. Nó chạy được, nhưng không ai giải thích được rõ, và không có hai chiếc nào giống nhau. Trưởng nhóm của họ, William Shockley, chỉ trong vài tuần đã nghĩ ra một thiết kế tốt hơn: một chiếc bánh kẹp ba lớp, tức là tranzito lớp chuyển tiếp. Lí thuyết năm 1949 của ông cho định luật hàm mũ của nó [@shockley1949], và những tranzito lớp chuyển tiếp đầu tiên được nuôi năm 1951. Ba người cùng nhận giải Nobel năm 1956. Năm 1952, James Early giải thích vì sao dòng điện cực góp tăng theo hiệu điện thế của cực góp [@early1952]. Ý tưởng tranzito hiệu ứng trường còn có từ trước đó: Julius Lilienfeld được cấp bằng sáng chế cho một linh kiện như thế từ những năm 1920, nhưng không ai làm được một bề mặt đủ sạch. Năm 1959, Mohamed Atalla và Dawon Kahng, cũng ở Bell Labs, nuôi một lớp ôxit trên silic và làm ra MOSFET đầu tiên. Một chiếc điện thoại ngày nay chứa hàng tỉ MOSFET.
:::

## Đi tiếp về đâu

Tầng của chương này có hệ số khuếch đại phụ thuộc vào dòng điện, làm méo các tín hiệu lớn và mất các tần số cao vì hiệu ứng Miller. Chương 5 giấu vài chục tranzito trong một bộ khuếch đại thuật toán và dùng nó như một linh kiện, với hệ số khuếch đại do hai điện trở quyết định. Chương 6 cho thấy hồi tiếp đổi hệ số khuếch đại lấy độ tuyến tính và độ ổn định ra sao, cũng là sự đổi chác mà hồi tiếp âm ở cực phát đã làm ở đây trên quy mô nhỏ. Chương ấy còn tìm hiểu vì sao một bộ khuếch đại có hồi tiếp có thể tự dao động. Chương 8 lắp các cổng logic từ những cặp MOSFET, chính là các khoá của chương này, và tính năng lượng mà mỗi lần đóng ngắt tiêu tốn. Vật lí của lớp chuyển tiếp và của kênh dẫn, cùng các vùng năng lượng của silic, được trình bày ở C5.

## Các sách khác

Horowitz và Hill [@horowitz2015, Chương 2] trình bày tranzito lưỡng cực như một linh kiện để dùng, với các khoá, các mạch lặp và những quy tắc kinh nghiệm của người thiết kế. Hai ông dành riêng một chương cho MOSFET [@horowitz2015, Chương 3]. Sedra và Smith [@sedra2015, Chương 5 và 6] suy ra các đường đặc trưng của MOSFET và của tranzito lưỡng cực từ vật lí của linh kiện, với nhiều bài toán có lời giải.
