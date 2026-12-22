---
title: "Nhảy"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/04-scl-jumping.md
source_hash: "fbe3474e"
translator: agent:f1
reviewed_by: ""
---

Một con bọ chét, một con châu chấu và một người đều nhảy. Người dài hơn bọ chét khoảng một nghìn lần. Người có nhảy cao hơn một nghìn lần không? Năm 1680, Borelli lập luận rằng các con vật có kích thước khác nhau nhảy cao khoảng như nhau. Quy tắc này nay được gọi là định luật Borelli [@bobbert2013]. Mục này tìm ra nó từ định luật bình phương-lập phương, rồi tìm nơi nó không còn đúng.

## Độ cao không phụ thuộc vào kích thước

Trong một cú nhảy từ trạng thái nghỉ, các cơ của chân sinh công lên cơ thể trong khi bàn chân đẩy lên mặt đất. Ở thời điểm bàn chân rời mặt đất, cơ thể có tốc độ $v$ hướng lên. Khi không có không khí, sau đó nó lên đến độ cao
$$ h = \frac{v^{2}}{2g} . $$ {#eq:scl-jump-height}
Giả sử các cơ dùng để nhảy là một phần $\phi$ của khối lượng $M$ của cơ thể, và mỗi kilôgam cơ sinh công $w$ trong một lần đẩy. Công của cú nhảy là $w\phi M$, và nó trở thành năng lượng $Mgh$ ở điểm cao nhất. Vậy
$$ h = \frac{w\phi}{g} . $$ {#eq:scl-jump}
Khối lượng đã biến mất. Hill đưa ra lập luận này năm 1950 cho các con vật có một hình dạng và cùng loại cơ [@hill1950]. Định luật cần bốn điều kiện: một hình dạng, cơ cùng loại sinh cùng một công cho mỗi kilôgam, không có lực cản của không khí, và cùng $g$. Khi đó mọi con vật nhảy đến cùng một độ cao, và tốc độ rời đất $v = \sqrt{2gh}$ là như nhau.

::: example ex:scl-jump-muscle (Độ cao từ các cơ)
Lấy $w = \qty{50}{J/kg}$ cho công của một lần đẩy của cơ, và $\phi = 0.10$ cho phần khối lượng nằm trong các cơ dùng để nhảy. Đây là các giá trị thô. Tìm độ cao của cú nhảy và tốc độ rời đất.

*Độ cao.* Theo @eq:scl-jump, $h = 50 \times 0.10/9.80665 = \qty{0.51}{m}$.

*Tốc độ.* $v = \sqrt{2 \times 9.80665 \times 0.51} = \qty{3.2}{m/s}$.

*Ý nghĩa.* Đáp số không phụ thuộc vào kích thước. Với các giá trị này, cả bọ chét và người đều nhảy cao khoảng nửa mét.
:::

## Bọ chét, châu chấu và người

Bennet-Clark đã quay phim một con châu chấu rời đất ở 3,2 m/s [@bennetclark1975]. Khi không có không khí, nó sẽ lên cao 0,52 m. Một cú bật nhảy tại chỗ tốt của một người nâng khối tâm lên khoảng 0,50 m, với tốc độ rời đất 3,1 m/s. Một con bọ chét thỏ rời đất ở khoảng 1 m/s và lên cao 35 mm [@bennetclark1967]. @fig:scl-jump cho thấy ba trường hợp này. Châu chấu và người, với khối lượng khác nhau hơn $10^{4}$ lần, lên đến gần cùng một độ cao. Bọ chét lên cao chưa bằng một phần mười độ cao đó.

::: figure fig:scl-jump {fig=f1-07-jump width=1}
Độ cao của cú nhảy của một con bọ chét, một con châu chấu và một người, trên một thang tuyến tính. Cột của bọ chét là độ cao mà nó đạt được. Các cột của châu chấu và người là các độ cao khi không có không khí, tính từ tốc độ rời đất của chúng.
:::

## Nơi quy tắc không còn đúng

Bọ chét vi phạm hai trong các điều kiện.

*Lực cản của không khí.* Lực cản lên một vật tăng theo diện tích của nó, $L^{2}$, còn trọng lượng tăng theo $L^{3}$. Ở cùng một tốc độ, tỉ số giữa lực cản và trọng lượng tăng theo $1/L$. Một vật nhỏ mất vào không khí một phần lớn hơn của tốc độ, và vì thế mất một phần lớn hơn của độ cao.

*Thời gian đẩy.* Chân đẩy trên một độ dài $\ell$ tỉ lệ với $L$. Với tốc độ trung bình $v/2$, lần đẩy kéo dài
$$ t_\text{push} = \frac{2\ell}{v} \propto L , $$ {#eq:scl-push}
với cùng $v$. Một người đẩy trên 0,40 m ở 3,1 m/s cần 0,26 s. Một con bọ chét đẩy trên 0,40 mm ở 1 m/s cần 0,8 ms. Bennet-Clark và Lucey tìm thấy một lần đẩy trên 0,37 đến 0,5 mm, kéo dài 0,75 đến 1 ms [@bennetclark1967]. Không cơ nào có thể co ngắn nhanh như vậy. Vì thế bọ chét trước tiên dùng cơ để nạp một lò xo, một tấm đệm bằng protein đàn hồi. Sau đó nó thả lò xo ra, và lò xo cung cấp công trong thời gian ngắn đó.

Một cơ cũng cho lực nhỏ hơn khi nó co ngắn nhanh hơn. Bobbert dùng một mô hình của các cơ và xương của một người, và thu nhỏ nó với cùng một hình dạng [@bobbert2013]. Một người 82 kg trong mô hình nhảy cao khoảng 40 cm. Một bản sao nhỏ hơn 10 lần, cỡ một con vượn cáo chuột, nhảy cao khoảng 6 cm. Vượn cáo chuột thật nhảy cao khoảng 33 cm. Cơ và chân của chúng không phải là cơ và chân của một người nhỏ. Quy tắc cùng độ cao chỉ đúng một cách gần đúng, giữa các con vật dùng lò xo hoặc dùng cơ loại nhanh.

::: check chk:scl-jumping
1. Trên Mặt Trăng, với $g = \qty{1.62}{m/s^2}$, một người rời đất ở 3,1 m/s. Người đó lên cao bao nhiêu?
2. Hai con vật có cùng một hình dạng. Một con dài hơn con kia 5 lần. Tìm tỉ số giữa thời gian đẩy của chúng, ở cùng tốc độ rời đất.
3. Vì sao lực cản của không khí quan trọng với bọ chét hơn với người ở cùng tốc độ?
:::
