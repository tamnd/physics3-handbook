---
title: Một phép đo là gì
source: content/F2-measurement-and-uncertainty/01-why-measure/01-msr-measurement.md
source_hash: "857d607d"
translator: agent
reviewed_by: ""
---

Mọi phép đo đều bắt đầu bằng một quyết định: chính xác thì bạn muốn biết điều gì? VIM gọi câu trả lời là **đại lượng đo**, đại lượng mà ta định đo [@jcgm2012vim]. "Khối lượng của túi bột này" là một đại lượng đo. "Chiều dài của cạnh trước của cái bàn này ở nhiệt độ của căn phòng" cũng vậy, và "thời gian một dao động của con lắc này với biên độ $5^\circ$" cũng vậy. Chữ "định" có ý nghĩa. Cái cân đo lực mà túi bột ép lên đĩa cân, và cái cân đổi lực đó thành một khối lượng bằng một giá trị của $g$ do nhà sản xuất chọn. Cái mà cân phản ứng và cái mà bạn muốn biết không phải là một. Một mô tả tốt về đại lượng đo là bước đầu tiên để thấy hai cái đó có thể tách nhau ở đâu.

Một phép đo là một phép so sánh với một đơn vị. Một cái thước đặt cạnh một cây bút chì so sánh chiều dài của bút chì với các vạch milimét của thước, và chính các vạch này đã được so sánh với một chuẩn dài hơn khi thước được làm ra (@fig:msr-ruler-compare). Một cân nhà bếp so sánh lực của túi bột với lực của các khối lượng mà nhà sản xuất đã dùng để chỉnh cân. Một chiếc điện thoại đo thời gian dao động của một con lắc so sánh dao động đó với các nhịp của một tinh thể thạch anh, và tinh thể này lại đã được chỉnh theo một đồng hồ. Mỗi phép so sánh cho một số đếm các đơn vị, và con số chỉ tốt bằng phép so sánh và đơn vị.

::: figure fig:msr-ruler-compare {fig=f2-01-ruler-compare width=0.85}
Một phép đo là một phép so sánh. Đầu một cây bút chì nằm giữa các vạch 143 mm và 144 mm của một cái thước, gần vạch 144 hơn. Hình phóng to bên dưới cho thấy đầu bút chì và hai vạch; người đọc ước lượng vị trí của đầu bút chì giữa hai vạch.
:::

## Một kết quả có ba phần

Màn hình của một cái cân hiện một con số và một đơn vị. Một **kết quả đo** đầy đủ có phần thứ ba, độ bất định. VIM định nghĩa kết quả là tập hợp các giá trị có thể gán cho đại lượng đo, cùng với mọi thông tin liên quan khác. Trong thực hành, bạn viết nó thành một giá trị, một độ bất định và một đơn vị:

- bằng lời: khối lượng của túi là 500 g, với độ bất định chuẩn 3 g;
- bằng một dấu: $m = (500 \pm 3)$ g, trong đó văn bản nói rõ 3 g là một độ bất định chuẩn;
- ở dạng ngắn của các bảng CODATA: $m = 500(3)$ g, trong đó các chữ số trong ngoặc là độ bất định chuẩn tính theo các chữ số cuối của giá trị. Như vậy $h = 6{,}626\,070\,133(60) \times 10^{-34}$ J s nghĩa là độ bất định chuẩn bằng $0{,}000\,000\,060 \times 10^{-34}$ J s.

Độ bất định chuẩn của một ước lượng $x$ được viết là $u(x)$, luôn kèm theo đối số của nó, và có đơn vị của $x$. @sec:msr-error-uncertainty nói nó đo cái gì. Giờ đây người đọc kết quả có thể vẽ nó thành một khoảng trên một trục: giá trị ở giữa, và một vạch dài $u(x)$ về mỗi phía (@fig:msr-result-interval). Vạch không phải là một hàng rào. Các giá trị bên ngoài nó không bị loại trừ; chúng ít có khả năng hơn các giá trị bên trong, và các chương về phân bố làm cho phát biểu đó trở nên chính xác.

::: figure fig:msr-result-interval {fig=f2-01-result-interval width=0.85}
Một kết quả vẽ trên một trục khối lượng. Giá trị, 500 g, là dấu chấm. Vạch đậm dài một độ bất định chuẩn, 3 g, về mỗi phía, và vạch nhạt dài gấp đôi, 6 g. Phần tô nhạt dần khi ra xa dấu chấm, vì các giá trị ở xa nó ít có khả năng hơn, chứ không bị loại trừ.
:::

Một giá trị không có độ bất định thì không thể so sánh với bất cứ thứ gì. 497 g có giống 500 g không? Với một cái cân đọc đến 0,01 g và đã được kiểm tra đến 0,02 g, đó là hai khối lượng khác nhau. Với một cân nhà bếp được kiểm tra đến 3 g, chúng có thể là cùng một khối lượng. Hai con số là như nhau trong cả hai trường hợp. Chỉ có độ bất định cho bạn biết mình đang ở trường hợp nào.

## Khi nào hai kết quả phù hợp với nhau?

Hai kết quả $x_1$ và $x_2$ của cùng một đại lượng đo có hiệu $d = x_2 - x_1$. Nếu cả hai đều đo tốt cùng một đại lượng, $d$ phải gần bằng không, nhưng không đúng bằng không, vì mỗi giá trị có độ bất định riêng của nó. Câu hỏi là $d$ có lớn so với mức mà hai độ bất định cho phép hay không. Khi hai kết quả độc lập, tức là không có sai số nào chung cho cả hai, độ bất định chuẩn của hiệu là
$$ u(d) = \sqrt{u^2(x_1) + u^2(x_2)} . $$ {#eq:msr-u-difference}
Quy tắc này cần hai điều kiện. Thứ nhất, hai kết quả phải độc lập: dụng cụ khác nhau, phép hiệu chuẩn khác nhau, không có chuẩn tham chiếu chung. Khi cả hai kết quả dùng cùng một chuẩn tham chiếu, một phần sai số của chúng là như nhau ở cả hai và triệt tiêu trong hiệu, và @eq:msr-u-difference cho một $u(d)$ quá lớn. @ex:msr-two-desks ở mục sau cho thấy trường hợp này. Thứ hai, $u(x_1)$ và $u(x_2)$ phải là các độ bất định chuẩn, không phải các khoảng biến thiên hay các dung sai. Chương 6 cho thấy quy tắc đến từ đâu, và Chương 7 cho dạng của nó với các kết quả có chung một sai số.

VIM gọi hai kết quả là *tương thích* khi $\lvert d \rvert$ nhỏ hơn một bội số đã chọn của $u(d)$. Bội số này là một quy ước. Cuốn sách này dùng 2: hai kết quả là tương thích khi
$$ \lvert x_2 - x_1 \rvert \le 2\, u(d) . $$ {#eq:msr-compatible}
Một hiệu lớn hơn $2u(d)$ không cho thấy một kết quả là sai. Nó là một tín hiệu để tìm nguyên nhân: một nhầm lẫn, một hiệu ứng mà một phép đo đã bỏ sót, hoặc một đại lượng đo không giống nhau ở hai phép đo. Một hiệu nhỏ hơn $2u(d)$ không cho thấy cả hai đều đúng; cả hai có thể có chung một sai số mà không độ bất định nào bao được. @fig:msr-compatible cho thấy quy tắc. Chương 4 nói một hiệu lớn hơn $2u(d)$ xuất hiện do tình cờ thường đến mức nào khi không có gì sai: khoảng một lần trong hai mươi cặp, với các kết quả có sai số tuân theo phân bố chuẩn.

::: figure fig:msr-compatible {fig=f2-01-compatible width=1 interactive=compatible-results}
Hai kết quả và hiệu của chúng. (a) Hai kết quả cách nhau 4 đơn vị, mỗi kết quả có độ bất định chuẩn 2,5 đơn vị: hiệu bằng 1,13 lần độ bất định chuẩn 3,54 của nó, nên hai kết quả tương thích. (b) Hai kết quả cách nhau 4 đơn vị, mỗi kết quả có độ bất định chuẩn 1 đơn vị: hiệu bằng 2,83 lần độ bất định chuẩn 1,41 của nó, nên chúng không tương thích. Trong mỗi hình, đường bên dưới cho thấy hiệu với vạch $\pm 2u(d)$ của nó, và đường đứt nét đánh dấu số không.
:::

::: example ex:msr-three-scales (Ba cái cân và một túi bột)
Ba cái cân của @fig:msr-three-scales chỉ $m_1 = \qty{497}{g}$, $m_2 = \qty{500}{g}$ và $m_3 = \qty{503}{g}$ cho một túi. Mỗi cân đã được một cửa hàng khác nhau kiểm tra với các khối lượng đã biết, và mỗi số đọc có độ bất định chuẩn 3 g. Các cân có mâu thuẫn với nhau không?

*Ước lượng.* Hiệu lớn nhất, 6 g, bằng hai lần độ bất định của một số đọc. Nhưng hiệu mang độ bất định của cả hai số đọc, nên nó được phép lớn hơn 3 g. Một phỏng đoán: các số đọc phù hợp với nhau.

*Hiệu lớn nhất.* Cân thứ nhất và cân thứ ba khác nhau
$$ \Delta m = m_3 - m_1 = \qty{6}{g} . $$
Hai lần kiểm tra do hai cửa hàng khác nhau làm, nên các kết quả độc lập, và @eq:msr-u-difference cho độ bất định chuẩn của hiệu: $\sqrt{3^2 + 3^2}\ \mathrm{g} = \qty{4.24}{g}$. Giới hạn của @eq:msr-compatible bằng hai lần số đó, 8,49 g. Hiệu 6 g nằm dưới giới hạn, và nó bằng 1,41 lần độ bất định chuẩn của nó.

*Các cặp còn lại.* Cân thứ nhất và cân thứ hai, và cân thứ hai và cân thứ ba, khác nhau 3 g, bằng 0,71 lần cùng $u(d)$ đó.

*Kiểm tra.* Cả ba cặp đều tương thích, như ước lượng đã nói: ba cái cân phù hợp với nhau đến mức chất lượng mà các lần kiểm tra của chúng khẳng định, và không cân nào bị chứng tỏ là hỏng. Nếu một cửa hàng làm cả ba lần kiểm tra với cùng một bộ khối lượng, ba số đọc sẽ có chung sai số của các khối lượng đó, và hiệu sẽ có độ bất định nhỏ hơn 4,24 g. Khi đó phép thử sẽ chặt hơn (@ex:msr-two-desks).
:::

## Đại lượng đo phải được định nghĩa đủ tốt

Một đại lượng đo không bao giờ được định nghĩa hoàn hảo. "Chiều dài của cái bàn" bỏ ngỏ cạnh nào, ở độ cao nào, ở nhiệt độ nào, và góc bo tròn có được tính hay không. Mỗi lựa chọn bỏ ngỏ có thể làm thay đổi giá trị. VIM gọi độ trải đến từ một định nghĩa không đầy đủ là độ bất định định nghĩa. Đó là độ bất định nhỏ nhất mà bất kì phép đo nào của đại lượng đo đó có thể có, dù dụng cụ tốt đến đâu. Vì vậy bạn chỉ định nghĩa đại lượng đo đến mức mục đích cần: đủ tốt để các lựa chọn bỏ ngỏ làm thay đổi giá trị ít hơn nhiều so với độ bất định mà bạn muốn.

::: example ex:msr-table-length (Chiều dài của một cái bàn, đến milimét)
Bạn muốn biết chiều dài của một cái bàn gỗ đến 1 mm, cho một mặt kính phải vừa khít. Một thước cuộn thép cho 1503 mm dọc theo cạnh trước và 1506 mm dọc theo cạnh sau. Các mép của mặt bàn được bo tròn trên 2 mm. Căn phòng có thể ấm hơn hoặc lạnh hơn $\qty{5}{K}$ vào ngày cắt kính. Đại lượng đo phải cố định những lựa chọn nào trong số này?

*Ước lượng.* Các sai số 1 mm là đáng kể, nên mọi lựa chọn làm giá trị dịch đi hơn khoảng 0,3 mm đều phải được cố định.

*Hai cạnh.* Cạnh trước và cạnh sau khác nhau
$$ \Delta L = \qty{1506}{mm} - \qty{1503}{mm} = \qty{3}{mm} . $$
Cái bàn không phải là một hình chữ nhật hoàn hảo. "Chiều dài của cái bàn" mà không nói cạnh nào thì chỉ được định nghĩa đến 3 mm, gấp ba lần độ bất định mà bạn muốn. Đại lượng đo phải gọi tên cạnh: với một mặt kính, đó là cạnh dài hơn trong hai cạnh.

*Các góc bo tròn.* Đo từ chỗ bắt đầu đường cong hay từ mặt ngoài, chiều dài thay đổi tới 2 mm ở mỗi đầu. Đại lượng đo phải nói rõ: từ mặt ngoài đến mặt ngoài, ở độ cao của mặt trên.

*Nhiệt độ.* Gỗ dọc theo thớ nở ra khoảng $\alpha = \qty{4e-6}{1/K}$, nên một thay đổi $\Delta\theta = \qty{5}{K}$ làm chiều dài $L = \qty{1.506}{m}$ thay đổi
$$ \delta L = \alpha L \Delta\theta = \qty{3.0e-5}{m} , $$
tức là 0,03 mm. Con số đó nhỏ hơn 1 mm rất nhiều, và đại lượng đo không cần nêu nhiệt độ. Thước cuộn thép nở ra khoảng gấp ba lần gỗ, và mức đó cũng nhỏ hơn 1 mm rất nhiều.

*Kiểm tra.* Đại lượng đo "chiều dài của cạnh sau của mặt bàn, từ mặt ngoài đến mặt ngoài" cố định mọi lựa chọn làm giá trị dịch đi 0,3 mm trở lên. Một người làm kính muốn đến 0,01 mm thì còn phải cố định nhiệt độ và độ ẩm, vì gỗ trương lên do hơi ẩm nhiều hơn rất nhiều so với nở ra do nhiệt.
:::

::: check chk:msr-measurement
1. Viết kết quả "chu kì là 1,794 s với độ bất định chuẩn 0,012 s" ở dạng ngắn có ngoặc, và vẽ nó thành một khoảng.
2. Hai kết quả cho một khối lượng là 250,4(2) g và 250,9(2) g, từ hai cái cân độc lập. Chúng có tương thích theo @eq:msr-compatible không?
3. Nêu tên hai lựa chọn mà đại lượng đo "đường kính của đồng xu này" bỏ ngỏ, và nói lựa chọn nào đáng kể với một đồng xu hơi bầu dục.
:::
