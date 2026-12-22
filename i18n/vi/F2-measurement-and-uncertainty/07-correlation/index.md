---
title: Tương quan
source: content/F2-measurement-and-uncertainty/07-correlation/index.md
source_hash: "e4679145"
translator: agent
reviewed_by: ""
---

::: figure fig:cov-opening {fig=f2-07-opening width=1}
Hai chiều dài đọc bằng một thước dây. (a) Một thước dây vải nằm dọc theo một cái giá dài 1,200 m và một cái hộp dài 0,800 m. Nếu thước bị giãn, nó đọc cả hai chiều dài ngắn đi cùng một tỉ lệ. (b) Sai số của hai chiều dài với 400 thước dây mô phỏng cùng loại, mỗi thước một điểm, tính bằng milimét. Các điểm nằm sát một đường thẳng qua gốc tọa độ có độ dốc $0{,}800/1{,}200$, và hệ số tương quan của đám điểm là 0,93.
:::

Bạn đo một cái giá và một cái hộp bằng một thước dây vải: 1,200 m và 0,800 m. Thước có thể giãn hoặc co tới 0,2 phần trăm, và bạn không biết là giãn hay co. Nếu thước giãn, cả hai số đọc đều ngắn hơn thật, và ngắn đi theo cùng một tỉ lệ so với chiều dài. Vậy hai sai số không phải là hai lần rút ngẫu nhiên riêng rẽ. Chúng có chung nguyên nhân.

Chương 6 giả thiết rằng không có hai đầu vào nào chung sai số. Ở đây thì có, và câu trả lời thay đổi. Tổng hai chiều dài nhận sai số chung hai lần, nên được biết kém hơn mức Chương 6 nói. Hiệu thì mất hẳn sai số đó và được biết tốt hơn nhiều. @fig:cov-opening cho thấy vì sao: qua nhiều thước dây, các cặp sai số xếp dọc theo một đường thẳng chứ không tụ thành đám tròn.

Phần chung ấy lớn đến đâu, và nó làm gì với kết quả? Chương này trả lời cả hai câu hỏi. Ta bắt đầu từ những nguyên nhân chung hay gặp trong phòng thí nghiệm: cùng một thước dây, cùng một cái cân, cùng một nhiệt kế. Sau đó ta gắn cho phần chung một con số, gọi là hiệp phương sai ước lượng của hai ước lượng. Chia nó cho hai độ bất định, ta được hệ số tương quan. Cả hai đều tìm được từ các số đọc theo cặp hoặc từ một đầu vào chung. Có hiệp phương sai, định luật lan truyền được thêm một số hạng chéo cho mỗi cặp đầu vào. Dấu của số hạng này quyết định sai số chung tăng lên hay triệt tiêu. Vì thế với tỉ số và tích, cũng quy tắc ấy cho biết khi nào hiệu chuẩn chung có lợi, khi nào có hại. Viết dưới dạng ma trận, định luật đưa ta trở lại con lắc của Chương 5. Tiếp đó, các hằng số CODATA cho thấy một tỉ số có thể được biết tốt hơn từng thành phần. Cuối cùng, bài thực hành đo khối lượng riêng của đồng xu, dùng một thước cặp cho hai chiều dài.

## Mục tiêu

Sau chương này bạn có thể:

- nhận ra một sai số chung: một dụng cụ, một phép hiệu chuẩn, một chuẩn hay một điều kiện chung;
- tính một hiệp phương sai ước lượng và một hệ số tương quan từ các số đọc theo cặp và từ một đầu vào chung;
- dùng định luật lan truyền với các số hạng hiệp phương sai, và thấy rằng một sai số chung tăng lên trong một tổng và triệt tiêu trong một hiệu;
- viết định luật dưới dạng ma trận với ma trận độ bất định;
- đo khối lượng riêng của một đồng xu với các đầu vào có chung một dụng cụ, và tìm khi nào tương quan có ảnh hưởng.

## Bạn đã sẵn sàng chưa?

Chương này dùng định luật lan truyền độ bất định và dạng tương đối của nó cho tích các lũy thừa (@sec:prp-law, @sec:prp-products). Chương cũng dùng độ lệch chuẩn thực nghiệm (@sec:rep-standard-deviation), bảng tổng hợp độ bất định của con lắc (@sec:bdg-pendulum-lab), và tích của một hàng, một ma trận với một cột. Hãy thử trả lời các câu hỏi.

::: check chk:cov-ready
1. Hai đầu vào độc lập có $u(x_1) = 0{,}3$ và $u(x_2) = 0{,}4$. Tìm độ bất định chuẩn của $x_1 + x_2$ và của $x_1 - x_2$. (@sec:prp-law)
2. Với $y = x_1/x_2$, mỗi đầu vào biết tới 1 phần trăm và hai đầu vào độc lập. Tìm $u_\mathrm{r}(y)$. (@sec:prp-products)
3. Tìm độ lệch chuẩn thực nghiệm của các số đọc 2, 4, 6. (@sec:rep-standard-deviation)
4. Tìm tích $\begin{pmatrix} 1 & 2 \end{pmatrix} \begin{pmatrix} 4 & 1 \\ 1 & 9 \end{pmatrix} \begin{pmatrix} 1 \\ 2 \end{pmatrix}$.
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Hai chiều dài được đọc bằng một thước dây có thể bị giãn. Hiệu của chúng được biết tốt hơn, kém hơn, hay bằng so với Chương 6 nói? (2) Bạn cân hai vật trên một cân nhà bếp có hiệu chuẩn lệch tới 1 phần trăm. Tỉ số của hai khối lượng được biết tới khoảng 1, 1,4 hay 0,03 phần trăm? (3) Một tương quan có luôn làm một kết quả kém chắc chắn hơn không? @sec:cov-law, @sec:cov-ratio và @sec:cov-misconceptions cho câu trả lời, và @exr:cov-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
