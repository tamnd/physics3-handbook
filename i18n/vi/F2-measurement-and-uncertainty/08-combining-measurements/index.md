---
title: Kết hợp các phép đo
source: content/F2-measurement-and-uncertainty/08-combining-measurements/index.md
source_hash: "6574cb59"
translator: agent
reviewed_by: ""
---

::: figure fig:cmb-opening {fig=f2-08-opening width=1}
Mười sáu phép đo hằng số hấp dẫn Newton $G$, từ 1982 đến 2018, theo năm công bố. Mỗi chấm mang một thanh dài bằng một độ bất định chuẩn, và các giá trị tính theo đơn vị $10^{-11}\ \mathrm{m^3\,kg^{-1}\,s^{-2}}$. Dải xám là giá trị CODATA 2022, $6{,}67430 \pm 0{,}00015$. Nhiều thanh không chạm dải xám và không chạm nhau. Các giá trị trải trên 5,5 phần $10^4$, trong khi những giá trị tốt nhất nhận độ bất định chỉ khoảng 1,2 phần $10^5$.
:::

Một con lắc cho một giá trị của $g$, và một viên bi thả xuống sàn cho một giá trị khác. Bạn nên báo cáo giá trị nào? Bạn có thể chọn kết quả tốt hơn, hoặc lấy trung bình cộng của hai giá trị. Cách nào cũng bỏ phí một điều gì đó. Kết quả tốt hơn bỏ qua những gì kết quả kia biết, còn trung bình cộng cho kết quả kém tiếng nói ngang với kết quả tốt. Mà trước khi kết hợp, còn một câu hỏi phải trả lời trước: hai kết quả có phù hợp với nhau không?

@fig:cmb-opening cho thấy cùng vấn đề ấy ở đỉnh cao của vật lí. Mười hai phòng thí nghiệm đã thực hiện mười sáu phép đo $G$ này, hằng số trong định luật hấp dẫn của Newton, bằng cân xoắn, nguyên tử rơi và vật treo. Nếu mọi phòng thí nghiệm đã tìm ra hết sai số trong các thí nghiệm của mình thì các thanh phải chồng lên nhau. Nhiều thanh lại không. Thế nhưng CODATA, ủy ban công bố các hằng số, vẫn phải đưa ra một giá trị. CODATA đã làm điều đó thế nào, và đã xử lí ra sao với những kết quả không phù hợp nhau, là câu chuyện của chương này.

Chương bắt đầu với hai kết quả và độ bất định của hiệu giữa chúng, từ đó có một phép kiểm tra sự phù hợp. Khi hai kết quả dùng chung một dụng cụ, phép kiểm tra cần một hiệp phương sai. Tiếp theo là các trọng số cho cách kết hợp có độ bất định nhỏ nhất, trong đó mỗi kết quả có phần tỉ lệ với $1/u^2$. Trung bình có trọng số này chỉ đúng khi một số điều kiện được thỏa mãn, và khi bình phương của các phần dư kiểm tra một trong các điều kiện đó. Khi phép kiểm tra thất bại, tỉ số Birge cho biết thất bại đến mức nào. Các kết quả có chung một sai số lại cần đến hiệp phương sai, và trung bình của chúng thậm chí có thể nằm ngoài cả hai giá trị. Sau đó là hai trường hợp thật: hằng số $G$, và hằng số Planck trước khi được cố định năm 2019. Cuối cùng, bài thực hành thả một viên bi, đo thời gian rơi bằng tiếng động nó gây ra, rồi đặt kết quả cạnh con lắc của Chương 5.

## Mục tiêu

Sau chương này bạn có thể:

- kiểm tra hai kết quả có tương thích đo lường hay không, từ hiệu của chúng và độ bất định chuẩn của hiệu, có tính hiệp phương sai khi chúng chung một đầu vào;
- suy ra trung bình có trọng số với các trọng số $1/u^2(x_i)$ cùng độ bất định chuẩn của nó, và nêu các điều kiện của nó;
- tính khi bình phương của một trung bình có trọng số và tỉ số Birge, và biết phải làm gì khi tỉ số lớn;
- kết hợp các kết quả tương quan mà không tính một sai số chung hai lần;
- đọc cách CODATA kết hợp các phép đo $G$ và $h$, và CODATA đã làm gì khi chúng không phù hợp nhau.

## Bạn đã sẵn sàng chưa?

Chương này dùng hiệu của hai kết quả và quy tắc tương thích (@sec:msr-measurement), cùng định luật lan truyền (@sec:prp-law). Chương cũng dùng giá trị trung bình như ước lượng bình phương tối thiểu (@sec:rep-mean) và định luật có hiệp phương sai (@sec:cov-law). Hãy thử trả lời các câu hỏi.

::: check chk:cmb-ready
1. Hai kết quả độc lập là $\qty{9.80}{m/s^2}$ và $\qty{9.74}{m/s^2}$, với các độ bất định chuẩn $\qty{0.03}{m/s^2}$ và $\qty{0.04}{m/s^2}$. Tìm hiệu của chúng và độ bất định chuẩn của hiệu. Hai kết quả có tương thích không? (@sec:msr-measurement)
2. Hai ước lượng độc lập có $u(x_1)$ và $u(x_2)$. Viết phương sai của $a x_1 + (1 - a) x_2$, với $a$ là một số cố định. (@sec:prp-law)
3. Giá trị nào của $c$ làm $\sum_k (q_k - c)^2$ nhỏ nhất? (@sec:rep-mean)
4. Hai ước lượng có $u(x_1) = u(x_2) = 1$ và $u(x_1, x_2) = 0{,}5$. Tìm độ bất định chuẩn của $x_1 - x_2$. (@sec:cov-law)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Một con lắc cho $\qty{9.81}{m/s^2}$ với $u = \qty{0.02}{m/s^2}$, và một điện thoại nằm yên cho $\qty{9.78}{m/s^2}$ với $u = \qty{0.04}{m/s^2}$. Giá trị kết hợp tốt nhất là 9,795, gần 9,81 hơn, hay gần 9,78 hơn? (2) Hai kết quả có các thanh $\pm u$ chạm nhau ở đầu mút. Chúng phù hợp, không phù hợp, hay bạn không thể biết? (3) Thêm một kết quả thứ ba có độ bất định lớn có thể làm độ bất định kết hợp lớn hơn không? @sec:cmb-weighted-mean và @sec:cmb-misconceptions cho câu trả lời, và @exr:cmb-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
