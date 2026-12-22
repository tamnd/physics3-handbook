---
title: Một đáp số từ những gì bạn biết
source: content/F1-estimation-scaling-and-dimensional-analysis/01-fermi-problems/01-fer-first-estimate.md
source_hash: "9fc7c8a2"
translator: agent:f1
reviewed_by: ""
---

Có bao nhiêu thợ lên dây đàn piano làm việc ở vùng Chicago? Không cuốn sách nào trên giá của bạn cho con số này, và bạn không thể đếm họ. Nhưng bạn biết vài điều gần với câu hỏi. Bạn biết đại khái có bao nhiêu người sống trong một hộ, và bạn đoán được có bao nhiêu hộ có đàn piano. Một cây đàn piano thỉnh thoảng cần lên dây, và một thợ làm được vài lần lên dây trong một ngày. Các điều này không chính xác, nhưng mỗi điều đúng trong phạm vi một hệ số hai hoặc ba. Ghép chúng lại đúng cách, và chúng cho số thợ lên dây.

Một **bài toán Fermi** là một câu hỏi về một đại lượng mà bạn không đo hay tra cứu ngay được, được trả lời bằng một ước lượng từ một chuỗi các đại lượng nhỏ hơn mà bạn đoán được. Đáp số là một con số có đơn vị và một hệ số bất định, không phải một giá trị chính xác. Tên gọi này lấy từ Enrico Fermi, người nổi tiếng với những ước lượng như vậy, ở Trinity và trong các lớp học của ông [@weinstein2008]. Các kĩ sư gọi chúng là ước lượng mặt sau phong bì, vì phép tính vừa đủ trên mặt sau của một chiếc phong bì [@swartz2003].

## Năm bước

Một ước lượng loại này đi theo năm bước (@fig:fer-steps).

1. *Xác định.* Nói rõ bạn đếm hay đo cái gì, và theo đơn vị nào. "Thợ lên dây đàn piano" nghĩa là những người lấy việc lên dây đàn piano làm công việc chính, trong vùng đô thị Chicago, đếm theo số người. Một câu hỏi mơ hồ cho một đáp số mơ hồ.
2. *Tách.* Viết đại lượng dưới dạng một tích hay một tỉ số của các thừa số mà bạn đoán được. Viết đơn vị của mỗi thừa số, và kiểm tra rằng các đơn vị cho đơn vị của đáp số.
3. *Đoán.* Với mỗi thừa số, cho một cận dưới và một cận trên, sao cho bạn dám cược hai ăn một rằng giá trị thật nằm giữa chúng. Lấy trung bình nhân của hai cận làm giá trị. @sec:fer-bounds nói vì sao.
4. *Nhân.* Tính đáp số và hệ số bất định của nó. @sec:fer-errors-cancel cho quy tắc. Giữ một hoặc hai chữ số.
5. *Kiểm tra.* So với một giá trị mà bạn tìm được, hoặc với một ước lượng thứ hai theo một chuỗi thừa số khác. Nếu hai giá trị không khớp trong phạm vi độ bất định của chúng, một chuỗi có một thừa số sai hoặc thiếu một thừa số.

::: figure fig:fer-steps {fig=f1-01-steps width=1}
Năm bước của một ước lượng Fermi, từ trái sang phải. Xác định cái bạn đếm và đơn vị của nó; tách nó thành các thừa số; đoán mỗi thừa số từ hai cận; nhân, kèm hệ số bất định; kiểm tra với số liệu hoặc với một ước lượng thứ hai. Mũi tên quay lại từ bước cuối về bước thứ hai là đường trở lại khi kiểm tra không đạt.
:::

Các bước trông đơn giản, và chúng đơn giản thật. Sức mạnh của chúng là mỗi bước đều nhỏ. Bạn không đoán được số thợ lên dây, nhưng bạn đoán được số người trong một hộ. Đoán sai một thừa số cho đáp số sai đúng bằng hệ số đó, và không hơn.

## Những thợ lên dây đàn piano ở Chicago

::: example ex:fer-tuners (Những thợ lên dây đàn piano ở Chicago)
Ước lượng số $N$ thợ lên dây đàn piano trong vùng đô thị Chicago, với $P = 9.41 \times 10^{6}$ người [@census2025].

*Xác định.* $N$ là số người lấy việc lên dây đàn piano làm công việc của mình.

*Tách.* Mỗi thợ làm một số lần lên dây trong một năm, và các đàn piano của vùng cần một số lần lên dây trong một năm. Nếu các thợ có lượng việc xấp xỉ bằng lượng họ muốn, hai con số này bằng nhau:
$$ N = \frac{\text{số lần lên dây mà các đàn cần trong một năm}}{\text{số lần lên dây mà một thợ làm trong một năm}} . $$
Các đàn piano cần $P \times (\text{số hộ trên mỗi người}) \times (\text{số đàn trên mỗi hộ}) \times (\text{số lần lên dây trên mỗi đàn mỗi năm})$ lần lên dây trong một năm. Các đơn vị rút gọn thành số lần lên dây trên năm: người nhân số hộ trên mỗi người nhân số đàn trên mỗi hộ nhân số lần lên dây trên mỗi đàn mỗi năm.

*Đoán.* Một hộ có 2 đến 3 người, nên một người có $1/3$ đến $1/2$ của một hộ. Trung bình nhân là
$$ h = \sqrt{\tfrac13 \times \tfrac12} = 0.408 $$
hộ trên mỗi người. Từ một hộ trong 30 hộ đến một hộ trong 10 hộ có đàn piano: trung bình nhân là $q = 0.0577$ đàn trên mỗi hộ. Một đàn piano được lên dây từ mỗi năm một lần đến bốn năm một lần: $0.25$ đến $1$ lần lên dây trong một năm, với trung bình nhân $t = 0.5$. Một thợ làm 2 đến 4 lần lên dây trong một ngày, trong 250 ngày làm việc, nên 500 đến 1000 lần lên dây trong một năm, với trung bình nhân $k = 707$.

*Nhân.* Vùng này có $P h = 3.84 \times 10^{6}$ hộ và $P h q = 2.22 \times 10^{5}$ đàn piano. Các đàn cần $1.11 \times 10^{5}$ lần lên dây trong một năm, và
$$ N = \frac{P h q t}{k} = 157 . $$
*Kiểm tra đơn vị.* Người nhân số hộ trên mỗi người nhân số đàn trên mỗi hộ nhân số lần lên dây trên mỗi đàn mỗi năm cho số lần lên dây trên năm. Chia cho số lần lên dây trên mỗi thợ mỗi năm, và kết quả tính bằng số thợ.
:::

Đáp số là "khoảng 160 thợ", không phải "157 thợ". Mỗi thừa số bất định trong phạm vi một hệ số từ 1,2 đến 2, và @sec:fer-errors-cancel chỉ ra rằng đáp số bất định trong phạm vi một hệ số khoảng 2,6. Vậy ước lượng nói rằng số thợ lên dây nhiều khả năng nằm giữa 60 và 400. Đó là một khoảng rộng, nhưng nó hẹp hơn nhiều so với một lần đoán không có phương pháp. Nếu bạn đã đoán 10 hoặc 10 000 trên @fig:fer-predict, ước lượng đã cải thiện lần đoán của bạn một hệ số lớn.

@fig:fer-tuner-tree vẽ ước lượng thành một cây. Gốc là đáp số. Mỗi nhánh là một thừa số, kèm hai cận và giá trị của nó. Cây làm cho ước lượng dễ đọc và dễ thay đổi. Nếu bạn nghĩ một hộ trong năm hộ có đàn piano, hãy đổi nhánh đó, và gốc thay đổi theo. Trên trang web, bạn có thể dịch các cận của mỗi nhánh và thấy gốc cùng hệ số bất định của nó thay đổi.

::: figure fig:fer-tuner-tree {fig=f1-01-tuner-tree width=1 interactive=fer-tree}
Cây của @ex:fer-tuners. Gốc, màu nhấn, là số thợ lên dây kèm hệ số bất định của nó. Mỗi ô bên dưới cho một thừa số, hai cận của nó và trung bình nhân của hai cận; tên của thừa số cho đơn vị của nó. Ô bên trái của hàng giữa là tích của bốn thừa số bên dưới nó. Dân số đã biết, nên nó không có cận.
:::

## Ước lượng trong vật lí

Bài toán Fermi không chỉ là câu đố. Trong vật lí, một ước lượng đi trước một phép tính, và nó nói phép tính phải cho kết quả gì. Người thiết kế một cây cầu ước lượng tải trọng trước khi tính nó, và một tải trọng tính ra gấp mười lần ước lượng chỉ ra một lỗi trong mô hình máy tính hoặc trong ước lượng. Một nhà vật lí lập kế hoạch cho một phép đo trước hết ước lượng độ lớn của tín hiệu và của nhiễu. Nếu tín hiệu nhỏ hơn nhiễu một nghìn lần, phép đo cần một phương pháp mới, không phải một dụng cụ tốt hơn.

Ước lượng của Fermi ở Trinity thuộc loại này. Năng suất nổ của quả bom có được về sau từ các ảnh chụp quả cầu lửa, từ các sản phẩm phóng xạ và từ các dụng cụ của vụ thử. Ước lượng của ông có trong một phút, và nó đúng trong phạm vi một hệ số 2,5 so với giá trị năm 2021 [@selby2021]. Chương 5 tìm lại năng suất nổ từ các ảnh chụp, theo phương pháp của G. I. Taylor, và Chương 10 giải thích vì sao phương pháp đó đúng.

::: check chk:fer-first-estimate
1. Mỗi người của một thành phố 2 triệu dân ăn khoảng 1 kg thức ăn trong một ngày. Thành phố ăn khoảng bao nhiêu tấn thức ăn trong một ngày?
2. Trong @ex:fer-tuners, đổi tỉ lệ hộ có đàn piano thành từ 1 trong 5 đến 1 trong 3, và giữ các thừa số khác. Tìm ước lượng mới.
3. Trong năm bước, ước lượng số thợ lên dây cho đến giờ đã bỏ qua bước nào?
:::
