---
title: Sin, côsin và tang
source: content/S15-energy-momentum-and-rotation/01-forces-at-an-angle/01-fan-sine-cosine.md
source_hash: "b633b06a"
translator: agent
reviewed_by: ""
---

Mái nhà, đường trượt tuyết và đường dốc cho xe lăn thường được cho bằng một góc, không bằng độ dài các cạnh. Ở @sec:frc-slope-parts, bạn cho mặt dốc bằng chiều cao $h$, cạnh đáy $d$ và chiều dài $L$. Rồi bạn dùng các tỉ số $h/L$, $d/L$ và $h/d$. Mục này đặt tên cho các tỉ số ấy, để từ góc bạn tìm được các cạnh, và từ các cạnh bạn tìm được góc.

## Các cạnh của tam giác vuông

Vẽ một tam giác vuông và đánh dấu một trong hai góc nhọn là $\theta$, @fig:fan-triangle. Cạnh đối diện góc vuông là cạnh dài nhất, gọi là cạnh huyền. Cạnh đối diện $\theta$ là cạnh đối, còn cạnh kia nằm kề $\theta$ là cạnh kề. Cạnh huyền cũng chạm vào $\theta$, nhưng ta không bao giờ gọi nó là cạnh kề. Các tên gọi thuộc về góc. Nếu đánh dấu góc nhọn kia, cạnh đối và cạnh kề đổi chỗ cho nhau.

::: figure fig:fan-triangle {fig=s15-01-triangle width=0.9}
(a) Tam giác vuông có một góc nhọn $\theta$ được đánh dấu, và ba cạnh được gọi tên theo góc đó. (b) Cùng tam giác ấy, với góc nhọn kia được đánh dấu. Hãy nhìn xem hai tên nào đổi chỗ cho nhau, và tên nào giữ nguyên.
:::

## Ba tỉ số

Vì sao phải đặt tên mới cho các tỉ số mặt dốc ở Tập S14? Mọi tam giác vuông có cùng một góc đều có cùng ba tỉ số, nên chỉ một góc đã xác định cả ba. Với góc $\theta$, ba tỉ số giữa các cạnh có tên riêng (math3:S19, Chương 1):
$$ \sin\theta = \frac{\text{cạnh đối}}{\text{cạnh huyền}} , \qquad \cos\theta = \frac{\text{cạnh kề}}{\text{cạnh huyền}} , \qquad \tan\theta = \frac{\text{cạnh đối}}{\text{cạnh kề}} . $$ {#eq:fan-ratios}
Ta đọc chúng là "sin", "côsin" và "tang". Mỗi tỉ số phụ thuộc vào góc, không phụ thuộc vào kích thước tam giác. Hai tam giác vuông có cùng góc $\theta$ thì có cùng hình dạng: chúng là hai tam giác đồng dạng (math3:S12, Chương 6). Vì vậy tỉ số các cạnh của chúng bằng nhau. Bạn đã thấy điều này ở @fig:tdm-direction, nơi các tam giác có cạnh 4, 3, 5 và 8, 6, 10 cùng chỉ một hướng.

Mặt dốc ở Tập S14 chính là một tam giác như vậy, với góc $\theta$ ở chân, @fig:fan-slope-ratios. Chiều cao $h$ là cạnh đối, cạnh đáy $d$ là cạnh kề, và chiều dài $L$ là cạnh huyền. Vậy
$$ \sin\theta = \frac{h}{L} , \qquad \cos\theta = \frac{d}{L} , \qquad \tan\theta = \frac{h}{d} . $$ {#eq:fan-slope-ratios}
Tập S14 đã dùng các tỉ số này. Ở đó $h/L$ và $d/L$ cho các thành phần của trọng lượng, còn $h/d$ cho độ nghiêng mà quyển sách bắt đầu trượt (@eq:frc-slip). Góc chỉ là tên mới cho các tỉ số cũ.

::: figure fig:fan-slope-ratios {fig=s15-01-slope-ratios width=1}
(a) Tấm ván làm mặt dốc, với chiều cao, cạnh đáy và chiều dài như ở Tập S14. (b) Cùng mặt dốc ấy vẽ thành tam giác, với góc $\theta$ ở chân và ba tỉ số. Hãy nhìn xem những cạnh nào của (a) đi vào mỗi tỉ số của (b).
:::

Tam giác còn cho ba điều nữa. Hai cạnh ngắn đều ngắn hơn cạnh huyền, nên sin và côsin của một góc nhọn nằm giữa 0 và 1. Tang có thể là bất kì số dương nào, và nó bằng 1 khi hai cạnh ngắn bằng nhau. Định lí Pythagoras (math3:S12, Chương 9), $h^2 + d^2 = L^2$, chia cho $L^2$, cho
$$ \sin^2\theta + \cos^2\theta = 1 , $$ {#eq:fan-sin2-cos2}
trong đó $\sin^2\theta$ nghĩa là $(\sin\theta)^2$. Cuối cùng, $h/L$ chia cho $d/L$ bằng $h/d$, nên $\tan\theta = \sin\theta / \cos\theta$.

## Máy tính ở chế độ độ

Trong tập này, góc được đo bằng độ. Radian xuất hiện ở Chương 10, cùng với chuyển động quay. Máy tính khoa học có các phím sin, cos và tan. Nó chỉ dùng độ khi ở chế độ độ, thường có chữ D hoặc DEG trên màn hình. Hãy thử máy trước khi bắt đầu: $\sin\qty{30}{°}$ phải cho 0,5. Nếu máy cho $-0{,}988$, nó đang ở chế độ radian, và bạn phải đổi chế độ. Máy tính trên điện thoại có nút chuyển giữa deg và rad.

## Hai chiếc ê ke

Ba góc xuất hiện thường tới mức bạn có thể học thuộc các tỉ số của chúng: \qty{30}{°}, \qty{45}{°} và \qty{60}{°}. Hai chiếc ê ke trong bộ dụng cụ hình học có các góc này, @fig:fan-set-squares. Cắt đôi tam giác đều cạnh 2, bạn được chiếc ê ke có góc \qty{30}{°} và \qty{60}{°}. Theo định lí Pythagoras, các cạnh của nó là 1, $\sqrt{3}$ và 2. Cắt hình vuông cạnh 1 theo đường chéo, bạn được chiếc ê ke có góc \qty{45}{°}, với các cạnh 1, 1 và $\sqrt{2}$. Tỉ số các cạnh của chúng cho bảng dưới đây (math3:S19, Chương 2).

| $\theta$ | $\sin\theta$ | $\cos\theta$ | $\tan\theta$ |
| --- | --- | --- | --- |
| \qty{30}{°} | $1/2 = 0{,}500$ | $\sqrt{3}/2 = 0{,}866$ | $1/\sqrt{3} = 0{,}577$ |
| \qty{45}{°} | $1/\sqrt{2} = 0{,}707$ | $1/\sqrt{2} = 0{,}707$ | 1 |
| \qty{60}{°} | $\sqrt{3}/2 = 0{,}866$ | $1/2 = 0{,}500$ | $\sqrt{3} = 1{,}732$ |

::: figure fig:fan-set-squares {fig=s15-01-set-squares width=1}
(a) Chiếc ê ke có các góc \qty{30}{°} và \qty{60}{°}, bằng một nửa tam giác đều. (b) Chiếc ê ke có hai góc \qty{45}{°}, bằng một nửa hình vuông. Hãy nhìn cạnh ngắn nhất của (a): nó bằng một nửa cạnh huyền.
:::

Sin của \qty{30}{°} bằng côsin của \qty{60}{°}. Đây không phải là sự trùng hợp. Hai góc nhọn của tam giác vuông có tổng bằng \qty{90}{°}, và cạnh đối của góc này là cạnh kề của góc kia. Vậy sin của một góc bằng côsin của góc nhọn còn lại, $\sin\theta = \cos(\qty{90}{°} - \theta)$.

## Tìm góc từ một tỉ số

Đường dốc mà bạn chỉ đo được bằng thước dây thì dốc đến mức nào? Các cạnh cho một tỉ số, và các phím ngược $\sin^{-1}$, $\cos^{-1}$ và $\tan^{-1}$ đổi tỉ số trở lại thành góc (math3:S19, Chương 11). Chẳng hạn, $\sin^{-1}$ đổi 0,5 thành \qty{30}{°}. Ở đây $-1$ không phải là số mũ, nên $\sin^{-1}$ không có nghĩa là $1/\sin$.

::: example ex:fan-345 (Góc của đường dốc)
Đường dốc dài \qty{5.0}{m}, và đỉnh của nó cao \qty{3.0}{m} so với sàn, @fig:fan-ex-345. Tìm sin, côsin và tang của góc dốc, rồi tìm góc.

Dữ kiện: $L = \qty{5.0}{m}$; $h = \qty{3.0}{m}$.

Ước lượng: chiều cao lớn hơn một nửa chiều dài một chút. Mặt dốc \qty{30}{°} có $h/L = 0{,}500$ và mặt dốc \qty{45}{°} có $h/L = 0{,}707$, nên góc nằm giữa \qty{30}{°} và \qty{45}{°}.

Cạnh đáy tìm từ định lí Pythagoras:
$$ d = \sqrt{L^2 - h^2} = \qty{4.0}{m} . $$
Rồi @eq:fan-slope-ratios cho
$$ \sin\theta = \frac{h}{L} = 0.60 , \qquad \cos\theta = \frac{d}{L} = 0.80 , \qquad \tan\theta = \frac{h}{d} = 0.75 . $$
Đặt máy tính ở chế độ độ. Phím $\sin^{-1}$ đổi 0,60 thành góc $\theta = \qty{36.87}{°}$, và $\cos^{-1}$ của 0,80 cũng như $\tan^{-1}$ của 0,75 cho cùng góc đó. Làm tròn tới hai chữ số như dữ kiện, đường dốc nghiêng \qty{37}{°}.

Đơn vị: mỗi tỉ số là độ dài chia cho độ dài, nên không có đơn vị. Góc tính bằng độ.

Kiểm tra: $\sin^2\theta + \cos^2\theta = 0{,}36 + 0{,}64 = 1$, đúng như @eq:fan-sin2-cos2 đòi hỏi, và $0{,}60/0{,}80 = 0{,}75$ là tang. Đường dốc thấp hơn có $h$ nhỏ hơn, và khi $h$ tiến tới không, sin và góc cũng tiến tới không. Góc nằm trong khoảng của ước lượng.
:::

::: figure fig:fan-ex-345 {fig=s15-01-ex-345 width=0.6}
Đường dốc ở @ex:fan-345 vẽ thành tam giác vuông đúng tỉ lệ, với chiều dài, chiều cao, cạnh đáy và góc ở chân. Hãy nhìn xem cạnh nào là cạnh đối của góc và cạnh nào là cạnh kề.
:::

Với ba tỉ số này, bạn tách được lực xiên góc thành hai thành phần, mỗi thành phần theo một trục. @sec:fan-components làm việc đó.

::: check chk:fan-sine-cosine
1. Trong tam giác vuông, cạnh nào là cạnh huyền? Cạnh nào là cạnh kề của góc $\theta$?
2. Tấm ván dài \qty{1.0}{m} có đỉnh cao \qty{0.50}{m} so với sàn. Tìm $\sin\theta$, $\cos\theta$ và góc $\theta$.
3. Máy tính của bạn cho $-0{,}988$ với $\sin\qty{30}{°}$. Có gì sai?
4. Không dùng máy tính, hãy cho biết $\cos\qty{60}{°}$ và $\tan\qty{45}{°}$.
5. Đường dốc cho xe lăn đi lên \qty{1}{m} ứng với mỗi \qty{12}{m} dọc theo sàn. Tìm góc dốc.
:::
