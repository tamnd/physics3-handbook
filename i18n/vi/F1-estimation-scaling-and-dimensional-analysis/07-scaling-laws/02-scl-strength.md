---
title: Độ bền và kích thước
source: content/F1-estimation-scaling-and-dimensional-analysis/07-scaling-laws/02-scl-strength.md
source_hash: "b55f81ae"
translator: agent:f1
reviewed_by: ""
---

Người khổng lồ trong truyện có hình dạng như người thường nhưng cao gấp mười lần. Đôi chân ấy có đỡ nổi thân mình không? Muốn trả lời, ta cần một con số cho biết chân chịu tải nặng đến mức nào. Chân to chịu tải dễ hơn chân nhỏ, vì mỗi xentimét vuông xương phải gánh ít hơn. Vậy ta chia lực $F$ cho diện tích mặt cắt $A$. Kết quả là ứng suất,
$$ \sigma = \frac{F}{A} , $$ {#eq:scl-stress}
tính bằng pascal. Vật liệu nào cũng gãy hoặc biến dạng không trở lại ở một ứng suất nào đó, và ứng suất ấy là độ bền của nó. Độ bền là tính chất của vật liệu, không phụ thuộc chi tiết to hay nhỏ. Dây thép to chịu được lực lớn hơn dây thép nhỏ, nhưng cả hai đứt ở cùng một ứng suất.

## Ứng suất tăng theo kích thước

Bây giờ cho cơ thể lớn lên mà giữ nguyên hình dạng và vật liệu. Trọng lượng tăng theo $L^{3}$, nhưng mặt cắt của chân chỉ tăng theo $L^{2}$. Vậy ứng suất trong chân tăng theo
$$ \sigma \propto \frac{L^{3}}{L^{2}} = L . $$ {#eq:scl-stress-size}
Cơ thể cao gấp đôi thì ứng suất trong xương cũng gấp đôi. Bản thân xương không bền hơn trước, nên cơ thể càng lớn càng gần đến lúc gãy xương (@fig:scl-stress-size). Định luật đúng cho tỉ lệ đẳng cự với cùng một vật liệu, trong cùng một trọng trường và với cùng một kiểu tải.

::: figure fig:scl-stress-size {fig=f1-07-stress-size width=1}
Ứng suất trong xương đùi của một người đứng trên một chân, đổi tỉ lệ sang các chiều cao khác với cùng hình dạng, trên các trục logarit. Đường nét đứt là ước lượng của Haldane cho ứng suất tại đó xương gãy. Các thí nghiệm trên xương đặc cho một độ bền cao hơn nhiều. Các chấm đánh dấu người và người khổng lồ của @ex:scl-giant.
:::

::: example ex:scl-giant (Chân của một người khổng lồ)
Một người có khối lượng 70 kg đứng trên một chân. Thành xương của thân xương đùi có mặt cắt khoảng $\qty{4.0}{cm^2}$. Một người khổng lồ có cùng hình dạng cao hơn 10 lần. Tìm ứng suất trong xương cho cả hai.

*Người.* $\sigma = 70 \times 9.80665/(\qty{4.0e-4}{m^2}) = \qty{1.7}{MPa}$.

*Người khổng lồ.* Trọng lượng lớn hơn $10^{3}$ lần và mặt cắt lớn hơn $10^{2}$ lần, nên $\sigma = \qty{17}{MPa}$.

*Ý nghĩa.* Haldane kể câu chuyện này về hai người khổng lồ cao gấp 10 lần một người [@haldane1926]. Mỗi đơn vị diện tích xương của họ mang trọng lượng gấp 10 lần. Ông ghi nhận rằng một xương đùi người gãy dưới khoảng 10 lần trọng lượng của cơ thể. Vậy những người khổng lồ đó sẽ gãy xương đùi ở mỗi bước đi.
:::

Cần hiểu con số của Haldane cho đúng. Theo ước lượng của ông, xương gãy khi ứng suất gấp 10 lần lúc đứng, tức ở 17 MPa. Nhưng trong các thí nghiệm, những mẩu xương đặc nhỏ lấy từ đùi người, bị nén dọc theo xương, chịu được đến khoảng 150 MPa đến 205 MPa [@morgan2018]. Như vậy là gấp khoảng mười lần. Vì sao hai con số lại xa nhau đến thế? Chân đang hoạt động không phải là một cây cột chỉ đỡ trọng lượng. Khi bạn đi hay chạy, các cú va chạm và các cơ ép lên xương và uốn nó. Khi đó ứng suất trong thành xương lớn hơn nhiều so với trọng lượng chia cho diện tích. Điều này không cứu được người khổng lồ, vì theo @eq:scl-stress-size, ứng suất do mỗi kiểu tải đều tăng theo $L$.

Nếu ứng suất tăng theo kích thước, làm sao con ngựa chạy được? Biewener đo ứng suất trong xương chân của các loài thú từ 0,1 kg đến 300 kg khi vận động mạnh [@biewener1989]. Ứng suất cực đại không tăng theo kích thước. Ở mọi loài, xương chịu được gấp 2 đến 4 lần ứng suất cực đại đó rồi mới gãy. Tỉ số này là hệ số an toàn. Các loài thú lớn có được nó nhờ tư thế: chúng đứng và chạy với chân thẳng hơn. Khi đó lực của mặt đất đi qua gần các khớp hơn, nên cơ và xương chịu lực nhỏ hơn. Chính sự thay đổi hình dạng, chứ không phải vật liệu bền hơn, đã cứu các loài thú lớn.

Người khổng lồ không có lợi thế đó, vì vẫn giữ hình dạng và tư thế của người thường. Lấy độ bền đo được ở trên và hệ số an toàn từ 2 đến 4 khi vận động mạnh. Khi đó ứng suất cực đại trong xương đùi của bạn là khoảng 40 MPa đến 100 MPa. Giá trị này gấp 20 đến 60 lần ứng suất khi bạn đứng trên một chân. Theo @eq:scl-stress-size, một người chỉ cần lớn hơn 2 đến 4 lần là dùng hết phần dự trữ này, và xương sẽ gãy khi vận động mạnh. Người khổng lồ lớn gấp mười lần thì đã vượt xa kích thước đó.

## Những chiếc xương của Galileo

Xương của người khổng lồ phải to đến mức nào? Galileo đặt câu hỏi này cho một con vật lớn gấp 3 lần, và ông vẽ luôn câu trả lời: một chiếc xương nhỏ, bên cạnh là chiếc xương dài gấp 3 lần làm cùng việc đó trong con vật lớn [@galilei1914]. Để ứng suất không đổi, mặt cắt phải tăng theo trọng lượng, nên $d^{2} \propto L^{3}$ với đường kính $d$, và
$$ d \propto L^{3/2} . $$ {#eq:scl-bone}
Một chiếc xương dài hơn 3 lần phải dày hơn $3^{3/2} = 5.2$ lần, không phải 3 lần (@fig:scl-galileo-bones). Khi đó tỉ số giữa độ dày và chiều dài của nó lớn hơn $\sqrt{3} = 1.7$ lần so với chiếc xương nhỏ. Chiếc xương lớn trông nặng nề và thô so với chiều dài của nó, như Galileo đã nói.

::: figure fig:scl-galileo-bones {fig=f1-07-galileo-bones width=1}
Hai chiếc xương của Galileo, vẽ lại. Bên trái: một chiếc xương nhỏ. Ở giữa: cùng chiếc xương đó lớn hơn 3 lần theo mỗi độ dài. Bên phải: một chiếc xương dài hơn 3 lần và đủ dày để có cùng ứng suất dưới một trọng lượng lớn hơn 27 lần.
:::

## Một cột có thể cao đến đâu?

Hãy xếp đá chồng lên đá thành một cột thẳng. Đến một độ cao nào đó, trọng lượng của cột sẽ nghiền vỡ đá ở chân cột. Để tìm độ cao này, xét một cột cao $h$ có mặt cắt như nhau từ chân đến đỉnh. Ứng suất tại chân cột là trọng lượng chia cho diện tích, $\rho g h$. Cột vỡ khi ứng suất này bằng độ bền $\sigma_\text{max}$ của vật liệu, nên cột chỉ có thể cao nhất là
$$ h_\text{max} = \frac{\sigma_\text{max}}{\rho g} . $$ {#eq:scl-column}
Với đá granit có $\sigma_\text{max} = \qty{200}{MPa}$ và $\rho = \qty{2700}{kg/m^3}$, $h_\text{max} = \qty{7.6}{km}$. Định luật đúng cho một cột không bị uốn. Một cột mảnh bị uốn sang bên và đổ rất lâu trước khi chân của nó bị nghiền vỡ. Một cột rộng hơn ở chân có thể cao hơn, vì mỗi tầng chỉ mang trọng lượng phía trên nó trên diện tích của chính nó.

Với gỗ, có độ bền khoảng 40 MPa dọc theo thớ và $\rho = \qty{500}{kg/m^3}$, chiều cao nghiền vỡ là 8,2 km. Vậy sự nghiền vỡ của gỗ không giới hạn chiều cao của cây. Sự uốn trong gió và việc đưa nước lên lá mới giới hạn nó. Koch và các đồng nghiệp nghiên cứu các cây gỗ đỏ ở California, trong đó có cây cao nhất được biết năm 2004, cao 112,7 m [@koch2004]. Từ ứng suất của nước trong các lá ở ngọn, họ ước lượng chiều cao cực đại của một cây là từ 122 m đến 130 m.

## Các kỉ lục cử tạ

Định luật về độ bền có đúng với con người không? Cử tạ là một phép thử tốt, vì những người có tầm vóc rất khác nhau cùng thực hiện một động tác với toàn bộ sức lực. Lực của cơ tăng theo mặt cắt của nó, giống như ở sợi dây. Vậy nếu các vận động viên có cùng hình dạng, khối lượng mà họ nâng được phải tăng theo $L^{2}$, tức theo $M^{2/3}$, với $M$ là khối lượng cơ thể. Người nặng hơn nâng được nhiều hơn, nhưng tính trên mỗi kilôgam cơ thể thì ít hơn. Galileo thấy điều tương tự ở loài vật: con chó nhỏ mang được hai, ba con chó cỡ nó, còn con ngựa không mang nổi dù chỉ một con ngựa [@galilei1914].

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
