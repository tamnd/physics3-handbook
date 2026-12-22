---
title: Khối lượng riêng của Trái Đất
source: content/F2-measurement-and-uncertainty/03-repeated-measurements/06-rep-cavendish.md
source_hash: "5b7cc2be"
translator: agent
reviewed_by: ""
---

Trong các năm 1797 và 1798, Henry Cavendish cân Trái Đất. Cân xoắn của ông là một thanh có một quả cầu chì nhỏ ở mỗi đầu, treo vào một sợi dây mảnh. Nó quay một góc rất nhỏ khi hai quả cầu chì lớn được đưa lại gần các quả cầu nhỏ. Từ góc quay và chu kì dao động của thanh, ông tìm ra khối lượng riêng trung bình của Trái Đất so với nước. Ông thực hiện 29 lần xác định và in tất cả kết quả [@cavendish1798]. Tập dữ liệu `cavendish-1798` chứa chúng như Stigler in lại về sau [@stigler1977].

@fig:rep-cavendish vẽ chúng theo thứ tự ông đã đo. Hai điều nổi bật trước khi tính bất cứ điều gì. Sáu giá trị đầu tản nhiều hơn các giá trị còn lại. Và sau giá trị thứ sáu, Cavendish thay sợi dây bằng một sợi cứng hơn. Vì vậy sáu giá trị đầu được đo với một hệ thống đo khác: chúng không ở trong cùng điều kiện lặp lại với 23 giá trị kia.

::: figure fig:rep-cavendish {fig=f2-03-cavendish width=1}
29 lần xác định khối lượng riêng trung bình của Trái Đất so với nước của Cavendish, từ tập dữ liệu `cavendish-1798`, theo thứ tự ông đã đo. Sáu giá trị đầu, đo với sợi dây thứ nhất, là các vòng tròn rỗng; 23 giá trị kia là các chấm đặc. Một đường liền đánh dấu giá trị trung bình của cả 29 giá trị, 5,448, với một dải $\pm s(q_k)$, và một dải hẹp hơn $\pm s(\bar{q})$. Một đường nét đứt đánh dấu giá trị hiện đại, 5,513.
:::

## Đánh giá loại A

Trước hết hãy lấy cả 29 giá trị làm một tập. Giá trị trung bình là $\bar{q} = 5{,}4479$, độ lệch chuẩn thực nghiệm là $s(q_k) = 0{,}2209$, và độ lệch chuẩn của giá trị trung bình là
$$ s(\bar{q}) = \frac{0.2209}{\sqrt{29}} = 0.0410 , $$
với $\nu = 28$. Ở dạng ngắn, kết quả là $5{,}448(41)$. Bản thân độ bất định của nó được biết đến khoảng $1/\sqrt{56} = 13$ phần trăm (@eq:rep-rel-s).

Bây giờ hãy lấy 23 giá trị đo với sợi dây thứ hai. Giá trị trung bình của chúng là $5{,}4835$, với $s = 0{,}1904$ và $s(\bar{q}) = 0{,}0397$, tức là $5{,}483(40)$ với $\nu = 22$. Riêng sáu giá trị đầu cho $5{,}31(12)$. Hai nhóm chênh nhau $0{,}17$, với độ bất định chuẩn $\sqrt{0{,}0397^2 + 0{,}1195^2} = 0{,}126$, nên hiệu bằng 1,4 lần độ bất định của nó. Dữ liệu không chứng minh rằng sợi dây đã làm thay đổi kết quả. Nhưng các điều kiện đã thay đổi, và lựa chọn trung thực là phân tích 23 giá trị đo trong cùng một bộ điều kiện, và báo cáo riêng sáu giá trị đầu.

Giá trị thứ ba có câu chuyện riêng. Cavendish in nó là 4,88, nhưng trong giá trị trung bình 5,48 của mình, ông dùng 5,88 [@stigler1977]. Với 5,88, giá trị trung bình của cả 29 giá trị là 5,482. Một lỗi trong một giá trị trên 29 đã làm giá trị trung bình dịch đi 0,035, gần bằng một độ lệch chuẩn của giá trị trung bình. Một phép kiểm tra lại số học tìm ra lỗi đó.

## Những gì độ bất định loại A bỏ sót

Giá trị hiện đại của khối lượng riêng trung bình của Trái Đất là 5,513, từ khối lượng và thể tích của Trái Đất. 23 giá trị của sợi dây thứ hai cho $5{,}483(40)$, thấp hơn giá trị đó 0,030, ít hơn một độ bất định chuẩn. $s(\bar{q})$ của ông chỉ mô tả các sai số thay đổi từ lần xác định này sang lần khác: việc đọc góc, việc bấm giờ dao động, các luồng không khí trong hộp. Các sai số chung cho mọi lần xác định không xuất hiện trong nó. Trong số đó có lực hút của các quả cầu lớn lên thanh và lên các cánh tay giữ chúng. Cũng có các khối lượng và khoảng cách đo được, và lí thuyết biến chu kì thành độ cứng của sợi dây. Chính Cavendish đã hiệu chính một vài sai số trong số đó. Một độ bất định đầy đủ cần các thành phần loại B cho từng sai số, và Chương 5 lập một bảng ngân sách như vậy.

::: check chk:rep-cavendish
1. Tìm $s(\bar{q})$ cho sáu giá trị của sợi dây thứ nhất từ $s = 0{,}2928$.
2. Giá trị trung bình của cả 29 giá trị sẽ dịch đi bao nhiêu nếu bỏ giá trị lớn nhất, 5,85?
:::
