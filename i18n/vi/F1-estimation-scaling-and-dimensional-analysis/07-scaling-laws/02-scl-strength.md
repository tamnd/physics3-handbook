---
title: Độ bền và kích thước
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/02-scl-strength.md
source_hash: "e2d7b013"
translator: agent:f1
reviewed_by: ""
---

Một chiếc xương, một sợi dây hay một cột bị hỏng khi lực trên mỗi đơn vị mặt cắt của nó trở nên quá lớn. Lực chia cho diện tích đó là ứng suất,
$$ \sigma = \frac{F}{A} , $$ {#eq:scl-stress}
tính bằng pascal. Một vật liệu có một độ bền, tức ứng suất tại đó nó gãy hoặc biến dạng không trở lại. Độ bền là một tính chất của vật liệu, không phải của kích thước của chi tiết.

## Ứng suất tăng theo kích thước

Một vật có một hình dạng và một vật liệu mang trọng lượng của chính nó trên các chân của nó. Trọng lượng tăng theo $L^{3}$, và mặt cắt của một chân tăng theo $L^{2}$. Vậy ứng suất trong chân tăng theo
$$ \sigma \propto \frac{L^{3}}{L^{2}} = L . $$ {#eq:scl-stress-size}
Định luật đúng cho tỉ lệ đẳng cự trong một vật liệu, dưới cùng một trọng lực, và với cùng một kiểu tải. Một vật cao gấp đôi có ứng suất gấp đôi trong xương của nó. Độ bền của xương không thay đổi theo kích thước, nên khoảng cách đến lúc gãy nhỏ đi khi vật lớn lên (@fig:scl-stress-size).

::: figure fig:scl-stress-size {fig=f1-07-stress-size width=1}
Ứng suất trong xương đùi của một người đứng trên một chân, đổi tỉ lệ sang các chiều cao khác với cùng hình dạng, trên các trục logarit. Đường nét đứt là ước lượng của Haldane cho ứng suất tại đó xương gãy. Các thí nghiệm trên xương đặc cho một độ bền cao hơn nhiều. Các chấm đánh dấu người và người khổng lồ của @ex:scl-giant.
:::

::: example ex:scl-giant (Chân của một người khổng lồ)
Một người có khối lượng 70 kg đứng trên một chân. Thành xương của thân xương đùi có mặt cắt khoảng $\qty{4.0}{cm^2}$. Một người khổng lồ có cùng hình dạng cao hơn 10 lần. Tìm ứng suất trong xương cho cả hai.

*Người.* $\sigma = 70 \times 9.80665/(\qty{4.0e-4}{m^2}) = \qty{1.7}{MPa}$.

*Người khổng lồ.* Trọng lượng lớn hơn $10^{3}$ lần và mặt cắt lớn hơn $10^{2}$ lần, nên $\sigma = \qty{17}{MPa}$.

*Ý nghĩa.* Haldane kể câu chuyện này về hai người khổng lồ cao gấp 10 lần một người [@haldane1926]. Mỗi đơn vị diện tích xương của họ mang trọng lượng gấp 10 lần. Ông ghi nhận rằng một xương đùi người gãy dưới khoảng 10 lần trọng lượng của cơ thể. Vậy những người khổng lồ đó sẽ gãy xương đùi ở mỗi bước đi.
:::

Theo ước lượng của Haldane, xương gãy ở ứng suất gấp 10 lần ứng suất khi đứng, tức ở 17 MPa. Đây không phải là độ bền của xương. Trong các thí nghiệm, các mẩu nhỏ của xương đặc ở đùi người, bị nén dọc theo xương, gãy ở khoảng 150 MPa đến 205 MPa [@morgan2018]. Giá trị này lớn hơn khoảng 10 lần. Hai giá trị khác nhau vì một xương chân khi dùng không phải là một cột chỉ mang trọng lượng. Khi một người đi hoặc chạy, các cú va chạm và các cơ đẩy lên xương và uốn nó, nên ứng suất trong thành xương lớn hơn nhiều so với trọng lượng chia cho diện tích. Những người khổng lồ vẫn gãy xương đùi, vì ứng suất từ mỗi kiểu tải tăng theo $L$ theo @eq:scl-stress-size.

Các động vật thật làm tốt hơn định luật đơn giản này. Biewener đo ứng suất trong xương chân của các loài thú từ 0,1 kg đến 300 kg khi vận động mạnh [@biewener1989]. Ứng suất cực đại không phụ thuộc vào kích thước, và xương có hệ số an toàn từ 2 đến 4 ở tất cả các loài. Với một xương đùi người có độ bền của các thí nghiệm ở trên, một hệ số an toàn từ 2 đến 4 nghĩa là ứng suất cực đại khoảng 40 MPa đến 100 MPa khi vận động mạnh. Giá trị này gấp 20 đến 60 lần ứng suất của một người đứng trên một chân. Các loài thú lớn đứng và chạy với chân thẳng hơn. Khi đó lực của mặt đất đi qua gần các khớp hơn, và cơ và xương mang lực nhỏ hơn. Một sự thay đổi hình dạng, không phải một vật liệu bền hơn, cứu động vật lớn.

Một người có một hình dạng cố định có hệ số an toàn từ 2 đến 4 khi vận động mạnh. Theo @eq:scl-stress-size, một người lớn hơn từ 2 đến 4 lần với cùng hình dạng và tư thế sẽ có hệ số an toàn bằng 1, và xương sẽ gãy khi vận động mạnh.

## Những chiếc xương của Galileo

Galileo vẽ một chiếc xương và một chiếc xương dài hơn 3 lần làm cùng việc đó cho một động vật lớn hơn 3 lần [@galilei1914]. Để có cùng ứng suất, mặt cắt phải tăng theo trọng lượng, nên $d^{2} \propto L^{3}$ với một đường kính $d$, và
$$ d \propto L^{3/2} . $$ {#eq:scl-bone}
Một chiếc xương dài hơn 3 lần phải dày hơn $3^{3/2} = 5.2$ lần, không phải 3 lần (@fig:scl-galileo-bones). Khi đó tỉ số giữa độ dày và chiều dài của nó lớn hơn $\sqrt{3} = 1.7$ lần so với chiếc xương nhỏ. Chiếc xương lớn trông nặng nề và thô so với chiều dài của nó, như Galileo đã nói.

::: figure fig:scl-galileo-bones {fig=f1-07-galileo-bones width=1}
Hai chiếc xương của Galileo, vẽ lại. Bên trái: một chiếc xương nhỏ. Ở giữa: cùng chiếc xương đó lớn hơn 3 lần theo mỗi độ dài. Bên phải: một chiếc xương dài hơn 3 lần và đủ dày để có cùng ứng suất dưới một trọng lượng lớn hơn 27 lần.
:::

## Một cột có thể cao đến đâu?

Một cột có chiều cao $h$ và một mặt cắt mang trọng lượng của chính nó. Ứng suất tại chân cột là trọng lượng chia cho diện tích, $\rho g h$. Cột vỡ khi ứng suất này bằng độ bền $\sigma_\text{max}$ của vật liệu, nên chiều cao của nó nhiều nhất là
$$ h_\text{max} = \frac{\sigma_\text{max}}{\rho g} . $$ {#eq:scl-column}
Với đá granit có $\sigma_\text{max} = \qty{200}{MPa}$ và $\rho = \qty{2700}{kg/m^3}$, $h_\text{max} = \qty{7.6}{km}$. Định luật đúng cho một cột không bị uốn. Một cột mảnh bị uốn sang bên và đổ rất lâu trước khi chân của nó bị nghiền vỡ. Một cột rộng hơn ở chân có thể cao hơn, vì mỗi tầng chỉ mang trọng lượng phía trên nó trên diện tích của chính nó.

Với gỗ, có độ bền khoảng 40 MPa dọc theo thớ và $\rho = \qty{500}{kg/m^3}$, chiều cao nghiền vỡ là 8,2 km. Vậy sự nghiền vỡ của gỗ không giới hạn chiều cao của cây. Sự uốn trong gió và việc đưa nước lên lá mới giới hạn nó. Koch và các đồng nghiệp nghiên cứu các cây gỗ đỏ ở California, trong đó có cây cao nhất được biết năm 2004, cao 112,7 m [@koch2004]. Từ ứng suất của nước trong các lá ở ngọn, họ ước lượng chiều cao cực đại của một cây là từ 122 m đến 130 m.

## Các kỉ lục cử tạ

Lực của một cơ tăng theo mặt cắt của nó, giống như một sợi dây. Gọi $M$ là khối lượng của cơ thể. Với các vận động viên cử tạ có một hình dạng, lực của các cơ và khối lượng mà họ nâng được phải tăng theo $L^{2}$, tức theo $M^{2/3}$. Một vận động viên nặng hơn nâng được nhiều hơn, nhưng ít hơn cho mỗi kilôgam của cơ thể. Đây là con chó nhỏ của Galileo mang được hai hoặc ba con chó cỡ của nó, so với con ngựa không mang nổi một con ngựa [@galilei1914].

Liên đoàn Cử tạ Quốc tế (IWF) tổ chức các cuộc thi theo các hạng cân của cơ thể. Bộ dữ liệu `iwf-records` có các kỉ lục thế giới của tổng cử trong các hạng cân từ 2018 đến 2025 [@iwf2025]. Tổng cử là tổng của hai bài cử. @fig:scl-records cho các kỉ lục theo giới hạn trên của mỗi hạng cân.

::: figure fig:scl-records {fig=f1-07-records width=1 interactive=scl-records}
Các kỉ lục thế giới của tổng cử trong môn cử tạ theo giới hạn trên của hạng cân, trên các trục logarit, cho nam và cho nữ, từ 2018 đến 2025. Mỗi thanh nằm ngang trải trên khoảng khối lượng cơ thể của hạng cân. Các đường là các đường khớp bằng bình phương tối thiểu; đường nét đứt có độ dốc 2/3.
:::

Phép khớp bằng bình phương tối thiểu của $\log$ tổng cử theo $\log M$ cho số mũ $0.558 \pm 0.035$ với chín hạng cân của nam và $0.588 \pm 0.050$ với tám hạng cân của nữ. Hạng cân trên giới hạn cuối cùng không có giới hạn trên và không có trong phép khớp. Hạng cân 87 kg của nữ cũng không có, vì kỉ lục của nó là một mức mà IWF đặt ra và chưa vận động viên nào đạt tới.

Số mũ của nam thấp hơn $\frac{2}{3}$ 3,1 độ bất định chuẩn, và số mũ của nữ thấp hơn 1,6. Định luật $\frac{2}{3}$ giả thiết các vận động viên có một hình dạng, còn các vận động viên nặng không phải là bản sao phóng to của các vận động viên nhẹ. Một phần lớn hơn của khối lượng của họ là mỡ, thêm trọng lượng nhưng không thêm lực. Vậy độ bền của họ tăng chậm hơn $M^{2/3}$. Phép khớp cũng dùng giới hạn của mỗi hạng cân làm khối lượng của vận động viên. Phần lớn các vận động viên trong một cuộc thi có khối lượng gần giới hạn của hạng cân của họ, nên sai số của cách chọn này nhỏ.

::: example ex:scl-lifter (Từ một hạng cân sang một hạng cân khác)
Kỉ lục của hạng cân 61 kg của nam là 318 kg. Hãy dự đoán kỉ lục của hạng cân 102 kg bằng định luật $\frac{2}{3}$, và so sánh với kỉ lục, 413 kg.

*Định luật.* $318 \times (102/61)^{2/3} = 318 \times 1.409 = \qty{448}{kg}$.

*Kỉ lục.* Dự đoán cao hơn kỉ lục 8 %. Đường khớp của @fig:scl-records cho 426 kg, cao hơn 3 %.

*Ý nghĩa.* Định luật $\frac{2}{3}$ cho kỉ lục của một hạng cân nặng hơn 1,7 lần với sai lệch trong khoảng 8 %. Số mũ khớp được, từ cả chín hạng cân, cho kết quả gần hơn.
:::

::: check chk:scl-strength
1. Một sợi dây thép chịu được 20 kN. Một sợi dây cùng loại thép có đường kính gấp đôi chịu được bao nhiêu?
2. Một con chó và một con ngựa có một hình dạng, và con ngựa cao hơn 4 lần. Tìm tỉ số ứng suất trong chân của chúng.
3. Tìm chiều cao cực đại của một cột thép có $\sigma_\text{max} = \qty{250}{MPa}$ và $\rho = \qty{7850}{kg/m^3}$.
:::
