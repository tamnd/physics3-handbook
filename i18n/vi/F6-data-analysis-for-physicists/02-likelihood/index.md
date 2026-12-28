---
title: Hàm hợp lí
source: content/F6-data-analysis-for-physicists/02-likelihood/index.md
source_hash: "673a7bf8"
translator: agent:m1ch08
reviewed_by: ""
---

::: figure fig:lik-opening {fig=f6-02-opening width=1}
28 sự kiện bốn lepton trong dữ liệu mở của CMS có khối lượng từ 110 đến 150 GeV. Mỗi vạch ngắn là một sự kiện, và các cột đếm chúng trong các khoảng 2 GeV. 13 sự kiện từ 120 đến 130 GeV được vẽ bằng màu nhấn. Đỉnh nằm ở đâu, và các sự kiện này xác định nó chắc đến mức nào?
:::

Chương 1 đã hỏi liệu 12 sự kiện gần 125 GeV có thể là ngẫu nhiên hay không. Một phông phẳng chỉ cho 12 sự kiện trở lên khoảng một lần trong 730 lần thử. Vậy nhiều khả năng ở đó có một cái gì đó, và câu hỏi tiếp theo là những câu nhà vật lí hỏi về mọi đỉnh. Đỉnh nằm ở đâu, và ta chắc chắn về vị trí ấy đến đâu?

@fig:lik-opening cho thấy các sự kiện từ 110 đến 150 GeV, từng sự kiện một và theo từng khoảng. Phần lớn các sự kiện gần 125 GeV nằm cách nhau chỉ vài GeV. Một vài sự kiện nằm xa hơn, và trong số đó có những sự kiện phông. Câu hỏi của chương này là: khối lượng nào của hạt mới làm cho các sự kiện của CMS có xác suất lớn nhất, và khối lượng ấy chắc chắn đến đâu?

Công cụ là hàm hợp lí, mà bạn đã gặp một lần ở @sec:pwl-likelihood, khi nó cho số mũ của một luật lũy thừa. Ở đây nó trở thành công cụ chính của cả tập sách, và ý tưởng của nó gói gọn trong một dòng. Hãy viết xác suất của dữ liệu bạn có như một hàm của đại lượng chưa biết, rồi tìm giá trị của đại lượng ấy làm cho xác suất lớn nhất.

Ba mục đầu xây dựng ý tưởng trên những trường hợp nhỏ đã biết đáp số. Chúng đọc ngược một số đếm Poisson và tìm thời gian sống của muon từ 20 thời điểm phân rã. Chúng tìm tâm của đỉnh Z bằng phương pháp Newton. Chúng chỉ ra bình phương tối thiểu đến từ đâu, và vì sao nó hỏng khi các khoảng thưa sự kiện. Các mục sau khớp một đỉnh trên nền phông mà không chia khoảng, và cho một khoảng từ hình dạng của hàm hợp lí. Chúng cũng kiểm tra phương pháp trên các thí nghiệm mô phỏng, và một bài thực hành khớp khối lượng của hạt mới từ các sự kiện của CMS. Mã là gói Go `examples/F6/likelihood`, còn phép khớp đỉnh nằm trong `examples/F6/higgs4l`. Cả hai được kiểm tra trước trên dữ liệu mô phỏng có đáp số đã biết.

## Mục tiêu

Sau chương này bạn có thể:

- viết hàm hợp lí của một bộ dữ liệu như một hàm của tham số, và nói được vì sao nó không phải là xác suất của tham số;
- tìm cực đại của hàm hợp lí bằng tay khi đạo hàm cho được nó, và bằng phương pháp Newton khi không cho được;
- suy ra bình phương tối thiểu từ sai số Gauss, và thay vào đó khớp các số đếm ít sự kiện mỗi khoảng bằng hàm hợp lí Poisson;
- khớp một đỉnh trên nền phông từ chính các sự kiện, không chia khoảng;
- cho một khoảng của tham số từ hình dạng của hàm hợp lí gần cực đại;
- kiểm tra một phép khớp trên các thí nghiệm mô phỏng, qua độ tản của kết quả và các độ lệch chuẩn hóa của chúng.

## Bạn đã sẵn sàng chưa?

Chương này dùng phân bố Poisson và phân bố Gauss (@sec:dis-poisson, @sec:dis-gaussian), phép khớp bình phương tối thiểu (@sec:lsq-least-squares) và phương pháp Newton (@sec:rts-newton). Hãy thử các câu hỏi.

::: check chk:lik-ready
1. Các số đếm tuân theo phân bố Poisson với giá trị trung bình 3. Xác suất để có đúng 3 số đếm là bao nhiêu? (@sec:dis-poisson)
2. Một phân bố Gauss có giá trị trung bình 10 và độ lệch chuẩn 2. Mật độ của nó tại 12 thấp hơn tại 10 bao nhiêu lần? (@sec:dis-gaussian)
3. Phép khớp bình phương tối thiểu làm cực tiểu một tổng. Tổng của cái gì? (@sec:lsq-least-squares)
4. Phương pháp Newton tìm nghiệm của $f(x) = x^2 - 2$ từ $x_0 = 1$. $x_1$ bằng bao nhiêu? (@sec:rts-newton)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một khoảng chứa 12 số đếm. Giá trị trung bình Poisson nào làm cho 12 có xác suất lớn nhất? (2) Hai mươi muon phân rã ở những thời điểm đo được. Ước lượng tốt nhất của thời gian sống là trung bình, trung vị của chúng, hay một thứ khác? (3) Một mức phẳng được khớp bằng bình phương tối thiểu vào các khoảng chứa 0, 1 hoặc 2 số đếm, mỗi khoảng có độ bất định $\sqrt{k}$ như trong F2. Kết quả khớp ra quá thấp, gần đúng hay quá cao? @sec:lik-maximum và @sec:lik-least-squares cho câu trả lời, và @exr:lik-predict-check yêu cầu bạn đối chiếu.
