---
title: "Nhảy"
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/04-scl-jumping.md
source_hash: "b7078464"
translator: agent:f1
reviewed_by: ""
---

Người dài hơn bọ chét khoảng một nghìn lần. Vậy người có nhảy cao hơn một nghìn lần không? Năm 1680, Borelli lập luận rằng con vật lớn nhỏ khác nhau nhảy cao gần như nhau, quy tắc nay gọi là định luật Borelli [@bobbert2013]. Mục này rút ra quy tắc đó từ định luật bình phương-lập phương, rồi tìm chỗ nó không còn đúng.

## Độ cao không phụ thuộc vào kích thước

Khi nhảy từ tư thế đứng yên, cơ chân sinh công lên cơ thể trong lúc bàn chân đẩy mặt đất. Lúc bàn chân rời đất, cơ thể đi lên với tốc độ $v$. Nếu không có không khí thì sau đó nó lên tới độ cao
$$ h = \frac{v^{2}}{2g} . $$ {#eq:scl-jump-height}
$v$ lớn cỡ nào? Giả sử cơ dùng để nhảy chiếm phần $\phi$ của khối lượng cơ thể $M$. Mỗi kilôgam cơ sinh công $w$ trong một lần đẩy. Công của cú nhảy, $w\phi M$, thành năng lượng $Mgh$ ở điểm cao nhất. Vậy
$$ h = \frac{w\phi}{g} . $$ {#eq:scl-jump}
Khối lượng đã biến mất. Hill đưa ra lập luận này năm 1950 [@hill1950]. Nó cần bốn điều kiện: cùng hình dạng, cùng loại cơ sinh cùng công trên mỗi kilôgam, không có lực cản không khí, và cùng $g$. Khi đó mọi con vật nhảy cao như nhau, với cùng tốc độ rời đất $v = \sqrt{2gh}$.

::: example ex:scl-jump-muscle (Độ cao từ các cơ)
Lấy $w = \qty{50}{J/kg}$ cho công của một lần đẩy của cơ, và $\phi = 0.10$ cho phần khối lượng nằm trong các cơ dùng để nhảy. Đây là các giá trị thô. Tìm độ cao của cú nhảy và tốc độ rời đất.

*Độ cao.* Theo @eq:scl-jump, $h = 50 \times 0.10/9.80665 = \qty{0.51}{m}$.

*Tốc độ.* $v = \sqrt{2 \times 9.80665 \times 0.51} = \qty{3.2}{m/s}$.

*Ý nghĩa.* Đáp số không phụ thuộc vào kích thước. Với các giá trị này, cả bọ chét và người đều nhảy cao khoảng nửa mét.
:::

## Bọ chét, châu chấu và người

Động vật thật có khớp với điều này không? Bennet-Clark quay phim con châu chấu rời đất ở 3,2 m/s [@bennetclark1975], nên nếu không có không khí nó sẽ lên cao 0,52 m. Một cú bật nhảy tại chỗ tốt của người nâng khối tâm lên khoảng 0,50 m, với tốc độ rời đất 3,1 m/s. Bọ chét thỏ rời đất ở khoảng 1 m/s và lên cao 35 mm [@bennetclark1967]. @fig:scl-jump cho thấy cả ba. Khối lượng của châu chấu và người chênh nhau hơn $10^{4}$ lần, mà chúng lên gần cùng độ cao. Còn bọ chét lên chưa tới một phần mười độ cao ấy.

::: figure fig:scl-jump {fig=f1-07-jump width=1}
Độ cao của cú nhảy của một con bọ chét, một con châu chấu và một người, trên một thang tuyến tính. Cột của bọ chét là độ cao mà nó đạt được. Các cột của châu chấu và người là các độ cao khi không có không khí, tính từ tốc độ rời đất của chúng.
:::

## Nơi quy tắc không còn đúng

Vì sao bọ chét nhảy thấp hơn? Nó vi phạm hai trong các điều kiện.

*Lực cản của không khí.* Lực cản lên vật tăng theo diện tích, $L^{2}$, nhưng trọng lượng tăng theo $L^{3}$. Thế nên ở cùng tốc độ, tỉ số lực cản trên trọng lượng tăng theo $1/L$. Vật nhỏ mất vào không khí nhiều tốc độ hơn, nên cũng mất nhiều độ cao hơn.

*Thời gian đẩy.* Chân đẩy trên quãng $\ell$ tỉ lệ với $L$. Với tốc độ trung bình $v/2$, lần đẩy kéo dài
$$ t_\text{push} = \frac{2\ell}{v} \propto L , $$ {#eq:scl-push}
với cùng $v$. Người đẩy trên 0,40 m ở 3,1 m/s cần 0,26 s. Bọ chét đẩy trên 0,40 mm ở 1 m/s chỉ cần 0,8 ms. Bennet-Clark và Lucey đo được lần đẩy trên 0,37 đến 0,5 mm, kéo dài 0,75 đến 1 ms [@bennetclark1967]. Không cơ nào co ngắn nhanh như vậy được. Thế nên bọ chét dùng cơ để nạp trước một lò xo, là tấm đệm bằng protein đàn hồi. Rồi nó thả lò xo, và lò xo sinh công trong thời gian ngắn ấy.

Còn một giới hạn thứ ba. Cơ co càng nhanh thì lực càng nhỏ. Bobbert lấy mô hình cơ và xương của người rồi thu nhỏ với cùng hình dạng [@bobbert2013]. Người 82 kg trong mô hình nhảy cao khoảng 40 cm. Bản sao nhỏ hơn 10 lần, cỡ con vượn cáo chuột, nhảy cao khoảng 6 cm. Thế mà vượn cáo chuột thật nhảy cao khoảng 33 cm, vì cơ và chân của chúng không giống của một người tí hon. Vậy quy tắc cùng độ cao chỉ đúng gần đúng, giữa những con vật dùng lò xo hoặc cơ loại nhanh.

::: check chk:scl-jumping
1. Trên Mặt Trăng, với $g = \qty{1.62}{m/s^2}$, một người rời đất ở 3,1 m/s. Người đó lên cao bao nhiêu?
2. Hai con vật có cùng một hình dạng. Một con dài hơn con kia 5 lần. Tìm tỉ số giữa thời gian đẩy của chúng, ở cùng tốc độ rời đất.
3. Vì sao lực cản của không khí quan trọng với bọ chét hơn với người ở cùng tốc độ?
:::
