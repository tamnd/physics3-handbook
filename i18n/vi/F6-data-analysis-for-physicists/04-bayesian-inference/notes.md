---
title: Ghi chú
source: content/F6-data-analysis-for-physicists/04-bayesian-inference/notes.md
source_hash: "797fe378"
translator: agent:m1ch08
reviewed_by: ""
---

## Lịch sử

::: note {for=history}
Thomas Bayes, một mục sư người Anh, tìm ra cách suy ngược từ một tần suất quan sát được về khả năng nằm sau nó. Ông coi mọi giá trị của khả năng ấy là như nhau trước khi có dữ liệu, tức tiên nghiệm phẳng của @sec:bay-priors. Ông không bao giờ công bố kết quả. Sau khi ông mất, Richard Price gửi bài luận tới Hội Hoàng gia, nơi in nó năm 1763 [@bayes1763]. Pierre-Simon Laplace tự mình tìm ra cùng quy tắc năm 1774 và dùng nó nhiều hơn hẳn. Ông áp dụng nó cho số trẻ sinh ở Paris và London, và thấy gần như chắc chắn rằng trẻ sinh ra là trai thường hơn là gái [@stigler1986].
:::

::: note {for=history}
Trong thế kỉ sau Laplace, các nhà thống kê ngày càng ngờ vực tiên nghiệm phẳng, vì nó thay đổi theo biến, như @sec:bay-theorem đã chỉ ra. Harold Jeffreys, một nhà địa vật lí ở Cambridge, bảo vệ lối suy luận bằng mức độ tin tưởng trong cuốn sách năm 1939 của ông. Năm 1946, ông đưa ra một tiên nghiệm dựng từ thông tin Fisher, cho cùng đáp số với mọi biến [@jeffreys1946]. Trong những thập kỉ trước đó, Fisher và Neyman đã xây phần lớn thống kê tần suất của Chương 2, một phần là để hoàn toàn không cần đến tiên nghiệm.
:::

::: note {for=history}
Giản đồ năm 1929 của Hubble dùng 24 thiên hà, với khoảng cách lấy từ sao Cepheid và các ngôi sao sáng [@hubble1929]; Lemaître đã tìm ra cùng hệ thức đó hai năm trước [@lemaitre1927]. Siêu tân tinh loại Ia trở thành ngọn nến chuẩn khi Phillips chỉ ra năm 1993 rằng những siêu tân tinh sáng hơn thì mờ đi chậm hơn [@phillips1993]. Năm 1998, hai nhóm dùng chúng để phát hiện rằng sự giãn nở đang nhanh dần [@riess1998; @perlmutter1999]. Khảo sát Năng lượng Tối tìm thấy 1635 siêu tân tinh của mình từ 2013 đến 2018 bằng một máy ảnh duy nhất, nhờ thế việc hiệu chuẩn mẫu ở xa được đồng đều. Bản công bố của nó thêm 194 siêu tân tinh ở gần từ các khảo sát trước [@sanchez2024; @des2024].
:::

## Đi tiếp về đâu

Ở phần sau của chương này, một hậu nghiệm hai tham số được rút về một tham số bằng cách lấy tích phân bỏ đi tham số kia. Trung bình, trung vị và mốt được so sánh như những cách tóm tắt. Khoảng khả tín được đặt cạnh khoảng tin cậy của Chương 2. Phần thực hành tìm $H_0$ từ các siêu tân tinh với cấp sao tuyệt đối của các sao Cepheid. Chương 5 lấy mẫu hậu nghiệm trong nhiều chiều bằng chuỗi Markov, và khớp $H_0$ cùng mật độ vật chất từ DES-SN5YR với ma trận hiệp phương sai của nó. Chương 10 so sánh các mô hình qua bằng chứng của chúng.

Thống kê Bayes, các mật độ gamma của chương này và những tiên nghiệm không đổi theo biến được trình bày như toán học ở math3:P2 và math3:P7.

## Các sách khác

Sivia [@sivia2006] xây dựng phân tích dữ liệu trên định lí Bayes trong một cuốn sách ngắn, với trung bình Poisson và việc chọn tiên nghiệm nằm trong số những ví dụ đầu tiên. Cowan [@cowan1998] đặt các ước lượng Bayes và tần suất cạnh nhau cho người làm vật lí.
