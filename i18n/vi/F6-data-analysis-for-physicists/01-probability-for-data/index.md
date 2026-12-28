---
title: Xác suất cho dữ liệu
source: content/F6-data-analysis-for-physicists/01-probability-for-data/index.md
source_hash: "c89da4fc"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:prb-opening {fig=f6-01-opening width=1}
102 sự kiện bốn lepton trong dữ liệu mở của CMS năm 2011 và 2012 có khối lượng từ 70 đến 181 GeV, chia theo các khoảng 3 GeV. Khối lượng được ghi bằng năng lượng nghỉ của cả bốn lepton. Đỉnh cao gần 91 GeV là boson Z, hạt đôi khi phân rã thành bốn lepton. Khoảng từ 124 đến 127 GeV chứa 7 sự kiện, còn các khoảng xung quanh chỉ chứa từ 0 đến 3.
:::

Ngày 4 tháng 7 năm 2012, hai nhóm ở CERN công bố một hạt mới có khối lượng gần 125 GeV. Hai thí nghiệm CMS và ATLAS đã cùng tìm thấy nó, mỗi bên một cách độc lập, trong các va chạm proton ở Máy va chạm Hadron Lớn [@chatrchyan2012; @aad2012]. Đó là boson Higgs, hạt đã được săn tìm gần năm mươi năm. Một trong những cách nó lộ diện là phân rã thành bốn lepton, tức là thành electron và muon. Sự kiện loại này hiếm nhưng sạch: bốn vết nổi rõ trong máy dò, và năng lượng cùng động lượng của chúng được đo tốt.

Từ đó, CMS đã mở một phần dữ liệu của mình cho mọi người [@mccauley2019]. Các tệp chứa 278 sự kiện bốn lepton từ năm 2011 và 2012. Với mỗi sự kiện, chúng cho năng lượng, động lượng và điện tích của từng lepton, cùng khối lượng của cả bốn. Trong cuốn sách này, khối lượng trong vật lí hạt được ghi bằng năng lượng nghỉ $mc^2$ của nó, tính theo GeV. @fig:prb-opening cho thấy các khối lượng từ 70 đến 181 GeV. Đỉnh gần 91 GeV là boson Z. Gần 125 GeV, một khoảng duy nhất chứa 7 sự kiện, trong khi các khoảng quanh nó chỉ chứa từ 0 đến 3.

Khoảng ấy là một hạt, hay chỉ là ngẫu nhiên? Số đếm luôn dao động. Một khoảng chờ một hai sự kiện thỉnh thoảng sẽ nhận năm, hay bảy. Câu hỏi của chương này là: ngẫu nhiên tự nó tạo ra điều dữ liệu đã cho thấy thường đến mức nào? Để trả lời, ta cần bốn thứ. Ta cần nói một xác suất có nghĩa gì đối với một phép đo. Ta cần hiệu suất của phép chọn lọc, vì máy dò bỏ sót một số lepton. Ta cần phân bố của một số đếm trên nền phông, và một cách ước lượng phông đó từ dữ liệu. Có đủ những thứ này, nửa đầu chương sẽ cho một con số cho khoảng chứa 7 sự kiện.

Nửa sau so sánh đuôi Poisson với đuôi Gauss và xem xét nhiễu của một máy dò thật. Nó dựng lại khối lượng bốn lepton từ động lượng của chúng và đọc các tệp của CMS trong một bài thực hành. Các con số đến từ hai gói Go ngắn, `examples/F6/counts` và `examples/F6/fourlep`. Mỗi gói được kiểm thử trên dữ liệu mô phỏng có đáp số đã biết trước khi chạm vào các sự kiện thật.

## Mục tiêu

Sau chương này, bạn có thể:

- nói một xác suất có nghĩa gì theo hai cách hiểu, tần suất và mức độ tin tưởng, và dùng quy tắc cộng, quy tắc nhân và định lí Bayes cho một máy dò nhận dạng lepton;
- ước lượng hiệu suất của một phép chọn lọc từ số lần đạt và số lần thử, cho độ bất định của nó từ phân bố nhị thức, và nói nên báo cáo gì khi mọi lần thử đều đạt;
- cộng số đếm của các kênh và các năm, viết số đếm trung bình thành tín hiệu cộng phông, và ước lượng phông từ các dải biên;
- tính xác suất của một số đếm lớn bằng hoặc hơn số đã thấy, và xem nó đổi thế nào theo phông;
- so sánh đuôi Poisson với đuôi Gauss, và nhận ra đuôi nặng của nhiễu thật;
- đọc các sự kiện CMS bằng Go, dựng lại khối lượng bốn lepton từ năng lượng và động lượng của chúng, và đếm một cửa sổ cùng các dải biên của nó.

## Bạn đã sẵn sàng chưa?

Chương này dùng phân bố Poisson và độ bất định của một số đếm (@sec:dis-poisson), phân bố Gauss và các đuôi của nó (@sec:dis-gaussian), và các phép kiểm thử mã Go (@sec:gop-tests). Hãy thử các câu hỏi sau.

::: check chk:prb-ready
1. Một ống đếm ghi được 400 sự kiện trong một lượt đo. Độ bất định chuẩn của số đếm là bao nhiêu? (@sec:dis-poisson)
2. Các số đếm tuân theo phân bố Poisson với giá trị trung bình $\mu = 2$. Xác suất không đếm được gì là bao nhiêu? (@sec:dis-poisson)
3. Một số đọc có phân bố Gauss với giá trị trung bình 10 và độ lệch chuẩn 2. Khoảng bao nhiêu phần số đọc nằm trên 14? (@sec:dis-gaussian)
4. Một phép kiểm thử Go chạy một mô phỏng ngẫu nhiên 1000 lần và so giá trị trung bình của các lần chạy với giá trị trung bình chính xác. Vì sao dung sai của nó phải phụ thuộc vào số lần chạy? (@sec:gop-tests)
:::

## Dự đoán

Trước khi đọc tiếp, hãy ghi lại câu trả lời của bạn. (1) Một khoảng chờ 1,4 sự kiện phông và chứa 7. Khả năng có 7 sự kiện trở lên vào cỡ một phần mười, một phần trăm hay một phần nghìn? (2) Một máy dò tìm thấy mỗi lepton với xác suất 0,95. Nó tìm thấy trọn vẹn bao nhiêu phần các sự kiện bốn lepton? (3) Hai mươi lần thử một phép chọn lọc đều đạt. Hiệu suất của nó có bằng 1 không? @sec:prb-binomial và @sec:prb-poisson cho câu trả lời, và @exr:prb-predict-check mời bạn kiểm tra lại câu trả lời của mình.
