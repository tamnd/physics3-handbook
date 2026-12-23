---
title: Tính tuyến tính và giới hạn của nó
source: content/M2-oscillations-and-waves/06-wave-equation/05-weq-linearity.md
source_hash: "bba84884"
translator: agent:m1ch10
reviewed_by: ""
---

Hai người cầm hai đầu một sợi dây thừng dài, và mỗi người gửi một chỗ nhô về phía người kia. Hai chỗ nhô gặp nhau ở giữa, và một lát sau mỗi chỗ nhô chạy tiếp tới đầu bên kia, không thay đổi. Lí do là phương trình sóng tuyến tính: ẩn $y$ và các đạo hàm của nó chỉ xuất hiện với lũy thừa bậc một. Trong mục này, ta xem [tính tuyến tính]{.idx} có nghĩa gì đối với hai sóng trên một sợi dây. Sau đó ta trở lại các điều kiện của @sec:weq-string, và tìm chỗ mỗi điều kiện không còn đúng.

## Hai xung trên một sợi dây

Giả sử $y_1(x, t)$ và $y_2(x, t)$ đều là nghiệm của @eq:weq-wave. Tổng của chúng cũng là nghiệm, vì đạo hàm bậc hai của một tổng bằng tổng các đạo hàm bậc hai:
$$ \frac{\partial^2 (y_1 + y_2)}{\partial t^2} = v^2\,\frac{\partial^2 y_1}{\partial x^2} + v^2\,\frac{\partial^2 y_2}{\partial x^2} = v^2\,\frac{\partial^2 (y_1 + y_2)}{\partial x^2} . $$
Điều tương tự đúng với $c_1y_1 + c_2y_2$ với mọi hằng số $c_1$ và $c_2$. Đây là [nguyên lí chồng chất]{.idx key="chồng chất, nguyên lí"} của Chương 1 của E1, bây giờ cho sóng. Ta đã dùng nó rồi: nghiệm d'Alembert là tổng của hai sóng, và một xung là tổng của các sóng điều hòa.

@fig:weq-pass-through cho thấy hai xung gặp nhau. Trong khi chúng chồng lên nhau, sợi dây có hình dạng của tổng của chúng, không giống xung nào cả. Sau khi chúng tách ra, mỗi xung lại có hình dạng và tốc độ của riêng nó, như thể xung kia chưa từng ở đó. Hai quả bóng gặp nhau thì bật ra khỏi nhau; hai sóng trên một sợi dây thì đi xuyên qua nhau. Nếu một xung hướng lên gặp một xung hướng xuống bằng nó, sợi dây thẳng trong một khoảnh khắc. Các xung không biến mất. Sợi dây vẫn đang chuyển động ở đó, và một lát sau hai xung lại xuất hiện.

::: figure fig:weq-pass-through {fig=m2-06-pass-through width=1}
Một xung cao và hẹp chuyển động sang phải và một xung rộng và thấp, lộn ngược, chuyển động sang trái, trên một sợi dây tại bốn thời điểm. Đường cong màu đậm là sợi dây; các đường cong nét đứt là hai xung. Hãy nhìn các hình dạng sau khi gặp nhau.
:::

## Nơi các điều kiện không còn đúng

@der:weq-string đã dùng hai phép gần đúng: các độ dốc nhỏ, và một lực căng không thay đổi. @fig:weq-large-pluck cho thấy độ lớn của mỗi sai số.

::: figure fig:weq-large-pluck {fig=m2-06-large-pluck width=1}
(a) Sai số của bước $\sin\theta \approx \tan\theta$ theo độ dốc $\tan\theta$ của sợi dây. (b) Độ tăng lực căng của dây đàn guitar của @ex:weq-guitar khi điểm giữa của nó bị kéo sang bên một đoạn $h$. Hãy so sánh các sai số ở độ dốc mà cú kéo của (b) tạo ra.
:::

Bước thứ nhất đã thay $\sin\theta$ bằng độ dốc $\tan\theta$. Sai số tương đối của nó là $(\tan\theta - \sin\theta)/\tan\theta = 1 - \cos\theta$. Với độ dốc 0,1, sai số này là 0,5 phần trăm, với 0,3 là 4,2 phần trăm, và với 0,5 là 10,6 phần trăm. Một xung có độ dốc 0,1 tuân theo phương trình sóng tốt. Một xung có độ dốc gần 0,5 thì không.

Điều kiện thứ hai là lực căng không thay đổi. Nhưng một sợi dây bị kéo sang bên thì dài ra, và một sợi dây dài hơn có lực căng lớn hơn. Hãy kéo điểm giữa của một sợi dây dài $L$ sang bên một đoạn $h$, thành một hình tam giác. Mỗi nửa dài ra từ $L/2$ tới $\sqrt{(L/2)^2 + h^2} \approx L/2 + h^2/L$, nên sợi dây giãn ra một đoạn $2h^2/L$. [Định luật Hooke]{.idx key="định luật Hooke"} cho một sợi dây kim loại có suất Young $Y$ và diện tích mặt cắt $A_\mathrm{c}$ khi đó cho độ tăng lực căng
$$ \Delta F_\mathrm{T} = YA_\mathrm{c}\,\frac{2h^2}{L^2} . $$ {#eq:weq-tension-rise}
Với dây đàn guitar của @ex:weq-guitar, $YA_\mathrm{c} = \qty{2.00e11}{Pa} \times \pi(\qty{0.30e-3}{m})^2/4 = \qty{1.414e4}{N}$. Một cú kéo $h = \qty{3.0}{mm}$ cho $\Delta F_\mathrm{T} = \qty{1.414e4}{N} \times 2 \times (\qty{3.0e-3}{m})^2/(\qty{0.65}{m})^2 = \qty{0.60}{N}$, bằng 0,86 phần trăm của \qty{70}{N}. Một cú kéo \qty{10}{mm} cho \qty{6.7}{N}, tức 9,6 phần trăm.

Độ dốc của sợi dây tại $h = \qty{3.0}{mm}$ là $2h/L = 0{,}0092$, và sai số của bước thứ nhất ở đó chỉ là $4 \times 10^{-5}$. Vậy với một dây thép, điều kiện về lực căng không còn đúng trước, từ rất lâu trước khi các độ dốc trở nên lớn. Khi đó tốc độ phụ thuộc vào biên độ, và phương trình không còn tuyến tính. Một cú gảy mạnh làm tăng lực căng, nên một dây đàn guitar lúc đầu phát âm hơi cao rồi trở về cao độ của nó khi âm tắt dần.

Sợi dây lí tưởng còn hai điều kiện nữa. Một sợi dây kim loại thật chống lại sự uốn; Chương 10 thêm độ cứng này và tìm ra rằng khi đó các sóng ngắn chuyển động nhanh hơn. Một sợi dây thật cũng mất năng lượng vào không khí và vào các giá đỡ của nó, như các dao động tử của Chương 2.

## Tiếng nổ của một cái roi

Một [cái roi]{.idx key="roi, tiếng quất của"} là một sợi dây có mật độ khối lượng dài giảm dần từ cán tới ngọn, như trong @fig:weq-whip. Một cú vụt cán gửi một vòng chạy dọc theo nó. Như một mô hình thô, hãy coi lực căng gần như như nhau dọc theo cả cái roi. Theo @eq:weq-speed, vòng khi đó chạy nhanh hơn ở chỗ $\mu$ nhỏ hơn. Vòng cũng mang năng lượng của nó đi theo, và gần ngọn năng lượng đó nằm trong khối lượng ngày càng nhỏ, nên các đoạn của vòng phải chuyển động ngày càng nhanh. [Krehl]{.idx key="Krehl, Peter"}, [Engemann]{.idx key="Engemann, Stephan"} và [Schwenkel]{.idx key="Schwenkel, Detlef"} đã quay phim ngọn của một cái roi và đồng thời ghi lại âm thanh [@krehl1998]. Tiếng nổ xuất hiện khi vòng gần ngọn vượt quá tốc độ âm: đó là một [tiếng nổ siêu thanh]{.idx} nhỏ. Họ đo được ngọn roi chuyển động với tốc độ hơn hai lần tốc độ âm.

::: figure fig:weq-whip {fig=m2-06-whip width=1}
Một cái roi được vẽ như một dải có bề dày giảm dần từ cán tới ngọn, như mật độ khối lượng dài của nó. Một vòng được cho thấy tại ba thời điểm. Các mũi tên cho thấy tốc độ của vòng. Đây là một hình phác, không theo tỉ lệ. Hãy xem vòng thay đổi hình dạng thế nào khi nó chạy vào phần mảnh.
:::

Phương trình sóng của chương này không mô tả một cái roi. Vòng có độ dốc lớn, lực căng thay đổi dọc theo roi và theo thời gian, và các tốc độ không nhỏ. [McMillen]{.idx key="McMillen, Thomas"} và [Goriely]{.idx key="Goriely, Alain"} coi cái roi như một thanh đàn hồi thon dần và tìm ra cách độ thon dồn năng lượng vào ngọn [@mcmillen2003]. Phương trình tuyến tính vẫn cho lí do: một sóng chạy vào phần dây ngày càng nhẹ, và chuyển động của nó tăng lên.

::: check chk:weq-linearity
1. Hai xung bằng nhau, một hướng lên và một hướng xuống, gặp nhau trên một sợi dây và triệt tiêu nhau trong một khoảnh khắc. Năng lượng của sợi dây ở đâu tại khoảnh khắc đó?
2. Độ dốc của một xung bằng 0,2 tại chỗ dốc nhất. Tìm sai số của bước $\sin\theta \approx \tan\theta$ ở đó.
3. Tốc độ truyền sóng của dây đàn guitar tăng bao nhiêu phần trăm khi lực căng tăng 9,6 phần trăm?
:::
