---
title: Lan truyền độ bất định
source: content/F2-measurement-and-uncertainty/06-propagation/index.md
source_hash: "021ff7c3"
translator: agent
reviewed_by: ""
---

::: figure fig:prp-opening {fig=f2-06-opening width=1}
Chiều cao của một cái cây từ một góc. (a) Bạn đứng cách gốc cây một khoảng $d$, giữ điện thoại ngang tầm mắt, và nghiêng nó cho đến khi cạnh của nó chỉ vào ngọn cây. Điện thoại đọc góc $\theta$, và ngọn cây ở cao hơn điện thoại $H = d \tan\theta$. (b) Độ bất định chuẩn $u(H) = d\,u(\theta)/\cos^2\theta$ theo $\theta$ với $d = \qty{20}{m}$ và $u(\theta) = 0{,}5$ độ. Nó nhỏ ở các góc nhỏ và tăng nhanh khi góc vượt quá 70 độ; ở 40 độ, $H = \qty{16.78}{m}$ với $u(H) = \qty{0.30}{m}$.
:::

Đứng cách một cái cây 20 m, ngắm ngọn cây dọc theo cạnh điện thoại của bạn, và đọc góc trên điện thoại: 40 độ. Ngọn cây ở cao hơn mắt bạn $\qty{20}{m} \times \tan 40^\circ = \qty{16.78}{m}$. Tay bạn run, và góc chỉ biết tới khoảng nửa độ. Bạn biết chiều cao tốt đến đâu?

Câu trả lời không phải là "tới nửa độ". Góc và chiều cao có đơn vị khác nhau, và công thức biến đại lượng này thành đại lượng kia. Một bước nửa độ làm $\tan\theta$ thay đổi ở 80 độ nhiều hơn ở 40 độ. Vì thế cùng một bàn tay run cho một chiều cao biết tới 0,30 m khi đứng cách 20 m, và kém hơn nhiều khi đứng gần. @fig:prp-opening cho thấy độ bất định của chiều cao tăng theo góc. Công cụ biến độ bất định của một đầu vào thành độ bất định của đầu ra là một đạo hàm.

Chương 5 tìm mỗi thành phần bằng cách thay đổi từng đầu vào một. Ở đây ta tìm nó từ độ dốc của mô hình, tức hệ số độ nhạy. Ta bắt đầu với một đầu vào và đường tiếp tuyến của nó, rồi suy ra định luật lan truyền độ bất định cho nhiều đầu vào độc lập. Với các tích và lũy thừa, định luật trở thành một quy tắc cho các độ bất định tương đối, với thừa số 2 trên chu kì của một con lắc. Cũng định luật ấy giúp thiết kế một phép đo: bấm giờ bao nhiêu dao động, và đứng ở đâu để ngắm một cái cây. Định luật có giới hạn, ở các góc dốc và gần một số không, và ta đưa ra phép kiểm tra để phát hiện chúng. Sau đó khối lượng riêng của Trái Đất mà Cavendish tìm được trở thành một giá trị của hằng số hấp dẫn $G$. Trong bài thực hành, bạn đo một cái cây từ ba khoảng cách.

## Mục tiêu

Sau chương này bạn có thể:

- lan truyền độ bất định của một đầu vào qua một hàm bằng đạo hàm của nó, $u(y) = \lvert f'(x) \rvert u(x)$, và xem nó như độ dốc của một đường tiếp tuyến;
- suy ra định luật lan truyền độ bất định cho các đầu vào độc lập từ một khai triển Taylor bậc một, và nêu các điều kiện của nó;
- dùng quy tắc cho các độ bất định tương đối của các tích và lũy thừa, và suy ra nó từ định luật;
- thiết kế một phép đo bằng lan truyền: số chu kì cần bấm giờ, góc tốt nhất để ngắm một cái cây, chiều dài của một con lắc;
- tìm nơi định luật tuyến tính thất bại, bằng số hạng bậc hai và bằng phép kiểm tra với $f(x \pm u)$;
- lan truyền khối lượng riêng của Trái Đất của Cavendish thành một giá trị của $G$, cùng với thành phần của mỗi đầu vào.

## Bạn đã sẵn sàng chưa?

Chương này dùng Chương 5, mô hình đo và độ bất định chuẩn tổng hợp (@sec:bdg-measurement-model, @sec:bdg-combining), và Chương 3, khối lượng riêng của Trái Đất (@sec:rep-cavendish). Chương dùng đạo hàm của một lũy thừa, của $\sin$ và của $\tan$. Hãy thử trả lời các câu hỏi.

::: check chk:prp-ready
1. Tìm đạo hàm của $x^3$, $\sqrt{x}$, $1/x$ và $\tan x$.
2. Với $y = 5x$, $x$ có $u(x) = 0{,}2$. Tìm $u(y)$. (@sec:bdg-combining)
3. Hai đầu vào độc lập đóng góp 0,24 và 0,22 vào $u_\mathrm{c}(y)$. Tìm $u_\mathrm{c}(y)$. (@sec:bdg-combining)
4. Tìm $\tan 40^\circ$, $\tan 45^\circ$ và $\tan 85^\circ$ tới ba chữ số.
5. 23 giá trị của Cavendish với sợi dây thứ hai có giá trị trung bình 5,483 và $s(\bar{q}) = 0{,}040$. Tìm độ bất định chuẩn tương đối của giá trị trung bình theo phần trăm. (@sec:rep-cavendish)
:::

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. (1) Cạnh của một hình vuông biết tới 1 phần trăm. Diện tích của nó biết tới 1, 2 hay 4 phần trăm? (2) Bạn ngắm một cái cây với một góc biết tới nửa độ. Bạn nên đứng gần, để góc dốc, hay đứng xa? (3) Chiều dài của một con lắc biết tới 0,25 phần trăm và chu kì của nó tới 0,11 phần trăm. Đầu vào nào đóng góp nhiều hơn vào $u_\mathrm{c}(g)$? @sec:prp-products, @sec:prp-design và @sec:prp-misconceptions cho câu trả lời, và @exr:prp-predict-check yêu cầu bạn kiểm tra câu trả lời của mình.
