---
title: "Thực hành: kiểm tra một cân nhà bếp"
source: content/F2-measurement-and-uncertainty/01-why-measure/07-msr-scale-lab.md
source_hash: "82443c05"
translator: agent
reviewed_by: ""
---

Một cân nhà bếp hiện khối lượng đến 1 g. Bạn có thể tin chữ số cuối đó đến mức nào? Bài thực hành này kiểm tra cái cân với một chuẩn tham chiếu mà bạn có thể đổi ở bất kì ngân hàng nào: các đồng xu mới cùng một loại, mà xưởng đúc tiền công bố khối lượng danh nghĩa và dung sai. Các đồng xu là bậc cuối của một chuỗi liên kết chuẩn (@sec:msr-traceability). Chuỗi đi từ SI đến viện đo lường quốc gia của nước có xưởng đúc tiền, đến các cân của xưởng đúc tiền, đến các đồng xu, và từ các đồng xu đến cái cân của bạn. Bạn cân 1, 2, 5, 10 và 20 đồng xu, và so sánh mỗi số đọc với khối lượng danh nghĩa của chồng xu. Rồi bạn viết kết quả đầu tiên của cuốn sách này: một phát biểu bằng lời về việc cái cân của bạn đọc tốt đến đâu (@fig:msr-scale-lab-setup).

::: figure fig:msr-scale-lab-setup {fig=f2-01-lab-setup width=0.9}
Cách bố trí bài thực hành. Một cân nhà bếp trên một mặt bàn chắc và nằm ngang, với một chồng đồng xu ở giữa đĩa cân. Bên cạnh là số đồng xu còn lại trong 20 đồng xu, xếp thành một hàng, và một tờ giấy có một bảng gồm số đồng xu, khối lượng danh nghĩa và ba số đọc.
:::

::: lab lab:msr-scale-check (Kiểm tra một cân nhà bếp) {kind=home kit=kitchen}
*Mục tiêu.* Cân các chồng 1, 2, 5, 10 và 20 đồng xu cùng một loại, so sánh các số đọc với khối lượng danh nghĩa của mỗi chồng, và quyết định xem cái cân có đọc đúng trong phạm vi độ bất định của các đồng xu hay không.

*Dụng cụ.* Một cân nhà bếp đọc đến 1 g, có nút trừ bì. Hai mươi đồng xu mới cùng một loại, từ các cuộn khác nhau hoặc các năm khác nhau nếu bạn có được, cùng với khối lượng danh nghĩa và dung sai lấy từ trang web của xưởng đúc tiền. Một mặt bàn chắc và nằm ngang. Giấy và bút chì, hoặc một bảng tính.

*Các bước.*

1. Tra khối lượng danh nghĩa $m_0$ của một đồng xu và dung sai $\pm a$ của nó. Nếu xưởng đúc tiền không cho dung sai, hãy ghi lại điều đó: khi đó chuẩn tham chiếu có một độ bất định chưa biết, và bài thực hành cho bạn biết ít hơn.
2. Đặt cân lên bàn, tránh gió lùa và tránh tủ lạnh hoặc máy giặt làm rung sàn. Bật cân, chờ một phút, và nhấn nút trừ bì khi đĩa cân trống. Kiểm tra rằng cân chỉ 0 g.
3. Đặt một đồng xu vào giữa đĩa cân. Ghi lại số đọc. Nhấc đồng xu ra, kiểm tra rằng cân trở về 0 g, rồi đặt nó lại. Làm như vậy tất cả ba lần.
4. Lặp lại bước 3 với các chồng 2, 5, 10 và 20 đồng xu. Giữ mỗi chồng ở giữa đĩa cân.
5. Với mỗi chồng $n$ đồng xu, tính khối lượng danh nghĩa $n m_0$, giá trị trung bình của ba số đọc, và hiệu giữa chúng.
6. Tính độ bất định chuẩn của khối lượng danh nghĩa của mỗi chồng là $\sqrt{n}\, a/\sqrt{3}$ (@ex:msr-coins), cho các đồng xu độc lập với nhau. Thêm độ bất định của màn hiển thị: một số đọc đến 1 g có độ bất định chuẩn khoảng 0,3 g, như Chương 2 cho thấy. Kết hợp hai độ bất định như trong @eq:msr-u-difference, vì các đồng xu và màn hiển thị có sai số độc lập.
7. Vẽ các hiệu theo $n$, mỗi hiệu có một thanh bằng độ bất định chuẩn tổng hợp của nó, như trong @fig:msr-lab-results.

::: safety
Đồng xu đủ nhỏ để nuốt phải: hãy để chúng xa tầm tay trẻ nhỏ, và đếm lại chúng vào túi khi bạn làm xong. Không đặt lên cân quá mức tải tối đa ghi trên nhãn của nó.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho các đồng xu có khối lượng danh nghĩa 5,000 g với dung sai $\pm 0{,}20$ g, có khối lượng thực phân tán cỡ vài phần trăm của một gam. Cái cân mô phỏng đọc cao hơn 0,6 phần trăm, có nhiễu vài phần mười gam, và làm tròn đến 1 g. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

| $n$ | Khối lượng danh nghĩa (g) | Số đọc (g) | Trung bình (g) | Trung bình trừ danh nghĩa (g) | $u$ của khối lượng danh nghĩa (g) | $u$ tổng hợp (g) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 5,000 | 5; 5; 5 | 5,00 | 0,00 | 0,12 | 0,31 |
| 2 | 10,000 | 10; 10; 10 | 10,00 | 0,00 | 0,16 | 0,33 |
| 5 | 25,000 | 25; 26; 25 | 25,33 | +0,33 | 0,26 | 0,39 |
| 10 | 50,000 | 51; 50; 50 | 50,33 | +0,33 | 0,37 | 0,47 |
| 20 | 100,000 | 100; 100; 101 | 100,33 | +0,33 | 0,52 | 0,59 |

Cột "$u$ của khối lượng danh nghĩa" là $\sqrt{n} \times 0{,}20\ \mathrm{g}/\sqrt{3}$. Cột "$u$ tổng hợp" thêm 0,29 g của màn hiển thị: với một đồng xu, $\sqrt{0{,}115^2 + 0{,}289^2}$ g là 0,31 g. Độ bất định của màn hiển thị không được chia cho $\sqrt{3}$ khi có ba số đọc. Lí do là các số đọc của một cái cân làm tròn đến 1 g lặp lại cùng một phép làm tròn: sai số của chúng không độc lập.

::: figure fig:msr-lab-results {fig=f2-01-lab-results width=0.9}
Số đọc mô phỏng của @lab:msr-scale-check: số đọc trung bình trừ khối lượng danh nghĩa của chồng xu, theo số đồng xu, từ 1 đến 20. Mỗi vòng tròn rỗng có một thanh bằng một độ bất định chuẩn tổng hợp, từ 0,31 g ở một đồng xu đến 0,59 g ở hai mươi đồng xu. Đường nét đứt ở số không là một cái cân đọc đúng; dải màu xám là $\pm 2$ độ bất định chuẩn tổng hợp.
:::

*Các số đọc có phù hợp với các đồng xu không?* Mọi hiệu trong bảng đều nhỏ hơn độ bất định chuẩn tổng hợp của nó, nên nằm rất xa bên trong giới hạn $2u$ của @eq:msr-compatible. Cái cân và các đồng xu tương thích ở mọi tải từ 5 g đến 100 g (@fig:msr-lab-results).

*Điều bài thực hành không thấy được.* Cái cân mô phỏng đọc cao hơn 0,6 phần trăm, tức là 0,6 g ở 100 g. Bài thực hành tìm được $+0{,}33$ g với độ bất định chuẩn 0,59 g: sai số có ở đó, nhưng phép kiểm tra không đủ tốt để cho thấy nó. Để thấy một sai số 0,6 g, chuẩn tham chiếu cần một độ bất định chuẩn khoảng 0,2 g ở 100 g. Nó có thể đến từ những đồng xu tốt hơn, từ các quả cân có giấy chứng nhận, hoặc từ một tải lớn hơn nếu cái cân cho phép. Một phép kiểm tra chỉ tìm ra các sai số lớn hơn độ bất định của chính nó.

*Kết quả đầu tiên.* Viết bằng lời, với độ bất định mà nó có được:

> Từ 5 g đến 100 g, cân nhà bếp của tôi phù hợp với các chồng đồng xu mới trong phạm vi 0,4 g. Ở 100 g nó chỉ 100,3 g cho các đồng xu có khối lượng danh nghĩa 100,0 g. Phép so sánh có độ bất định chuẩn tổng hợp 0,6 g, từ dung sai của các đồng xu và độ phân giải của màn hiển thị. Cái cân đọc đúng đến khoảng 1 g trong khoảng này. Phép kiểm tra có liên kết chuẩn với SI qua xưởng đúc tiền, trong chừng mực dung sai của các đồng xu còn đúng cho đồng xu mới.

Đó là một kết quả khiêm tốn, và nó trung thực. Mỗi con số của nó nói nó đến từ đâu, và người đọc có thể kiểm tra từng bước. Phần còn lại của cuốn sách xây dựng các công cụ làm cho những phát biểu như vậy trở nên chính xác. Chương 2 biến độ phân giải và dung sai thành các độ bất định chuẩn, Chương 3 xử lí các số đọc lặp lại, và Chương 9 khớp một đường thẳng qua các hiệu để tìm sai số tỉ lệ của cái cân.
