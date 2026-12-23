---
title: Các quan niệm sai
source: content/F2-measurement-and-uncertainty/11-monte-carlo/08-mcp-misconceptions.md
source_hash: "a2c2cddd"
translator: agent
reviewed_by: ""
---

Một mô phỏng in kết quả ra với bao nhiêu chữ số tùy bạn yêu cầu, và điều đó gợi nên lòng tin. Sáu ý tưởng sai về lan truyền Monte Carlo thường gặp trong các báo cáo thực hành và trong sách hướng dẫn phần mềm. Mỗi ý tưởng được nêu ở đây cùng bằng chứng bác bỏ nó, và gộp lại, chúng trả lời phần Dự đoán.

::: misconception mis:mcp-exact (Một kết quả Monte Carlo là chính xác)
Một kết quả Monte Carlo đến từ một mẫu hữu hạn, nên nó tản từ lượt chạy này sang lượt chạy khác. 100 lần thử mô phỏng đầu tiên của tòa tháp cho $u(\tilde{y}) = \qty{5.59}{m}$, và $10^4$ lần thử đầu tiên cho 6,03 m (@sec:mcp-method). Ngay cả $10^6$ lần thử vẫn để đầu trên của tốc độ viên bi bất định khoảng 0,06 m/s qua sáu hạt giống. Kết quả cũng không tốt hơn các đầu vào của nó. Nó đi theo mô hình và các phân bố bạn gán, và không thể sửa cái nào trong hai thứ đó. Hãy nêu $M$ cùng kết quả, và đừng đưa nhiều chữ số hơn mức dung sai số trị cho phép.
:::

::: misconception mis:mcp-more-trials (Nhiều lần thử hơn làm độ bất định của đại lượng đo nhỏ hơn)
Nhiều lần thử hơn làm độ tản số trị của các kết quả nhỏ hơn, chứ không làm nhỏ độ bất định mà chúng mô tả. Đây là lời giải cho câu hỏi thứ hai của phần Dự đoán. $10^4$ lần thử mô phỏng đầu tiên của tòa tháp cho $u(\tilde{y}) = \qty{6.027}{m}$, và cả $10^6$ lần thử cho 6,028 m (@sec:mcp-method). Thứ co lại là độ tản của $\tilde{y}$ từ lượt chạy này sang lượt chạy khác, từ 0,06 m xuống 0,006 m. Độ lệch chuẩn của các đầu ra đo độ trải của các chiều cao mà các đầu vào cho phép. Chỉ các đầu vào tốt hơn mới thu hẹp được nó: một thước dây tốt hơn, một chiếc điện thoại cầm vững hơn, hoặc một góc nhỏ hơn.
:::

::: misconception mis:mcp-no-judgement (Phương pháp Monte Carlo không cần phán đoán nào về các đầu vào)
Mỗi đầu vào cần một phân bố, và lựa chọn đó là một phán đoán, như với một đánh giá loại B. Nó có thể thay đổi kết quả. Với hai điện trở, các phân bố chữ nhật cho một phân bố tam giác với khoảng $\pm 1{,}552$ Ω. Các đầu vào có phân bố chuẩn với cùng $u$ sẽ cho một hình chuông và $\pm 1{,}600$ Ω (@sec:mcp-idea). Với viên bi của @sec:mcp-nonlinear, một thời gian có phân bố chuẩn có thể đến gần không, điều mà không cổng quang thật nào cho được. Chính những lần thử đó quyết định giá trị trung bình của tốc độ. Phương pháp lan truyền các phán đoán một cách trung thực, nên hãy nêu rõ chúng.
:::

::: misconception mis:mcp-wider (Một khoảng Monte Carlo luôn rộng hơn khoảng của luật lan truyền)
Khoảng mô phỏng có thể rộng hơn, ngắn hơn hoặc bị dịch đi. Đây là lời giải cho câu hỏi thứ ba của phần Dự đoán. Với hai điện trở, nó là $\pm 1{,}552$ Ω so với $\pm 1{,}600$ Ω của luật lan truyền. Với tòa tháp ở 80 độ, nó dài hơn 0,83 m và cao hơn khoảng 2 m (@sec:mcp-nonlinear). Với viên bi, đầu trên của nó cao hơn 5 m/s. Luật lan truyền giả định một đầu ra có phân bố chuẩn. Vì vậy khoảng của nó quá rộng ở nơi đầu ra phẳng hơn một hình chuông, và quá hẹp ở nơi đầu ra có một đuôi dài.
:::

::: misconception mis:mcp-any-generator (Bộ sinh số ngẫu nhiên nào cũng được)
Một bộ sinh kém đưa một khuôn mẫu vào các lần rút, và khuôn mẫu đó đi vào kết quả. Quy tắc $x_{n+1} = (5x_n + 1) \bmod 256$ cho đủ 256 giá trị trước khi lặp lại. Thế nhưng các cặp $(x_n, x_{n+1})$ của nó chỉ nằm trên 5 đường thẳng, như @exr:mcp-lcg cho thấy. RANDU, $x_{n+1} = 65539\,x_n \bmod 2^{31}$, là một bộ sinh thông dụng trong các thư viện vào những năm 1960. Vì $65539 = 2^{16} + 3$, nó thỏa mãn $x_{n+2} = 6x_{n+1} - 9x_n \bmod 2^{31}$, và mọi bộ ba của nó nằm trên 15 mặt phẳng. Marsaglia đã chỉ ra rằng mọi bộ sinh thuộc loại này đều đặt các bộ số của nó trên các mặt phẳng [@marsaglia1968]. Hãy dùng một bộ sinh đã được kiểm định như MT19937 (@sec:mcp-method), và một hạt giống mới cho mỗi lần lặp lại.
:::

::: misconception mis:mcp-law-analytic (Khi hai phương pháp không khớp, luật lan truyền đúng vì nó là một công thức)
Luật lan truyền là công thức của một phép gần đúng, mặt phẳng tiếp xúc của mô hình. Mô phỏng cũng là một phép gần đúng, nhưng sai số của nó co lại khi $M$ tăng. Với tỉ số các cường độ của @sec:mcp-coverage, khoảng của luật lan truyền vươn xuống dưới không, tới $-0{,}354$. Không tỉ số nào có thể nằm ở đó, và mọi tỉ số mô phỏng đều dương. Khi hai phương pháp không khớp, trước hết hãy kiểm tra chương trình, sau đó tin vào mô phỏng và tìm xem điều kiện nào của luật lan truyền đã không thỏa mãn.
:::
