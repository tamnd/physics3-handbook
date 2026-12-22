---
title: Nhiệt lượng và công
source: content/T1-thermal-physics/03-heat-and-work/02-hwk-heat-and-work.md
source_hash: "d1609e80"
translator: agent
reviewed_by: ""
---

Làm sao cho cốc trà ấm hơn? Bạn có thể đặt nó lên bếp điện, hoặc khuấy thật mạnh trong thời gian dài. Cách nào cũng làm nhiệt độ tăng, và cách nào cũng cho trà thêm năng lượng. Thế nhưng hai cách trông chẳng giống nhau chút nào. Cách thứ nhất cần một vật nóng hơn, cách thứ hai cần một lực làm vật dịch chuyển. Mục này đặt tên cho hai cách đó, và chỉ ra rằng khi năng lượng đã vào trà thì không gì cho biết nó đến bằng cách nào.

## Hệ và biên của hệ

Muốn theo dõi năng lượng, trước hết ta nói rõ mình đang xét cái gì. *Hệ* là phần thế giới mà ta chọn, như trà trong cốc hay khí dưới một pít-tông. Mọi thứ còn lại là môi trường xung quanh. Giữa hai phần là biên của hệ, có thể là một thành thật hoặc một đường ta vạch ra trong ý nghĩ (@fig:hwk-boundary). Năng lượng chỉ vào được hệ qua biên, và có hai cách để đi qua.

::: figure fig:hwk-boundary {fig=t1-03-boundary width=0.8}
Khí trong một xi lanh dưới pít-tông. Đường nét đứt là biên của hệ, tức khối khí. Bếp điện bên dưới truyền cho khí nhiệt lượng $Q$ qua đáy xi lanh. Lực đặt lên pít-tông thực hiện công $W$ lên khí khi pít-tông đi vào.
:::

Cách thứ nhất cần có chênh lệch nhiệt độ. Đặt xi lanh lên bếp điện, năng lượng sẽ truyền qua đáy vào khối khí lạnh hơn. Không có gì chuyển động mà mắt thấy được. Chương 1 gọi thành cho phép điều này là thành truyền nhiệt, và thành ngăn nó là thành đoạn nhiệt (@sec:tem-equilibrium).

::: definition def:hwk-heat (Nhiệt lượng)
**Nhiệt lượng** là năng lượng đi qua biên của hệ vì nhiệt độ ở hai bên biên khác nhau. Ta kí hiệu nó là $Q$, và tính nó là dương khi nó đi vào hệ.
:::

Cách thứ hai cần một lực có điểm đặt dịch chuyển. Đẩy pít-tông vào, lực của bạn thực hiện công lên khí, như trong M1: lực nhân với quãng đường đi theo phương của lực. Một cánh guồng quay trong nước, một chiếc thìa khuấy trà và một dòng điện trong dây dẫn đều thực hiện công theo nghĩa này. Ta kí hiệu công thực hiện lên hệ là $W$, và tính nó là dương khi môi trường xung quanh thực hiện công lên hệ. Khi khí đẩy pít-tông ra, $W$ âm.

Nhìn từ các phân tử, hai cách khác nhau ở tính trật tự. Pít-tông đi vào đập vào các phân tử khí từ một phía, đồng loạt, và chúng bật lại nhanh hơn. Đó là bức tranh áp suất của @sec:gas-kinetic-pressure, với một thành đang chuyển động. Thành nóng làm việc khác hẳn. Các nguyên tử của nó rung hỗn loạn, nhanh hơn các phân tử của khí lạnh, và mỗi lần va chạm chúng truyền sang một ít năng lượng. Không phần nào của thành phải chuyển động như một khối.

::: example ex:hwk-falling-weight (Quả nặng khuấy nước)
Một quả nặng \qty{10}{kg} rơi \qty{2.0}{m} với tốc độ chậm và đều. Sợi dây của nó quay một cánh guồng trong \qty{1.0}{kg} nước đựng trong bình kín. Tìm công thực hiện lên nước và độ tăng nhiệt độ của nước. Chương 4 cho thấy \qty{4186}{J} làm \qty{1}{kg} nước nóng thêm \qty{1}{K}.

*Giải.* Quả nặng rơi đều, nên dây kéo bằng đúng trọng lượng $mg$. Công truyền tới nước là
$$ W = mgh = \qty{10}{kg} \times \qty{9.81}{m/s^2} \times \qty{2.0}{m} = \qty{196}{J} . $$
Công này làm nước nóng thêm $196/4186 = \qty{0.047}{K}$.

*Kiểm tra.* Để nước nóng thêm \qty{1}{K}, quả nặng phải rơi $4186/196 = 21$ lần. Cánh guồng chỉ làm nước ấm lên rất ít. Vì thế Joule cần một nhiệt kế đọc được tới những phần nhỏ của một độ.
:::

## Cốc khuấy và cốc đun

Giờ lấy hai cốc, mỗi cốc đựng \qty{0.25}{kg} trà, cùng ở \qty{20}{°C} (@fig:hwk-cups). Đặt cốc thứ nhất lên bếp điện cho tới khi nó nhận \qty{1.05}{kJ} nhiệt lượng. Khuấy cốc thứ hai bằng một động cơ nhỏ cho tới khi que khuấy thực hiện \qty{1.05}{kJ} công lên nó. Giờ mỗi cốc ở \qty{21}{°C}, cùng thể tích và cùng áp suất. Theo ngôn ngữ của Chương 1, hai cốc ở cùng một trạng thái.

::: figure fig:hwk-cups {fig=t1-03-cups width=1 interactive=hwk-stirred-cup}
Hai cốc, mỗi cốc \qty{0.25}{kg} trà, lúc đầu cùng ở \qty{20}{°C}. (a) Bếp điện truyền cho cốc thứ nhất \qty{1.05}{kJ} nhiệt lượng. (b) Que khuấy thực hiện \qty{1.05}{kJ} công lên cốc thứ hai. Cả hai kết thúc ở \qty{21}{°C}, cùng một trạng thái.
:::

Đưa hai cốc cho một người bạn. Có phép đo nào trên trà cho biết cốc nào được đun, cốc nào được khuấy không? Không. Nhiệt kế, cân và mọi phép thử khác cho cùng số đọc với cả hai cốc. Trà ở mỗi cốc có thêm năng lượng so với trước, thêm cùng một lượng. Nhưng trà không giữ lại dấu vết nào về cách năng lượng đó đi vào.

Một cái ao cho ta hình ảnh dễ hiểu. Mưa rơi xuống ao, và một con suối chảy vào ao. Một ít nước ra theo con suối chảy đi, một ít bay hơi. Ta đo được lượng nước trong ao, và đo được từng dòng chảy. Nhưng khi mưa đã vào ao thì nó cũng là nước như mọi phần nước khác, và không ai chỉ ra được đâu là nước mưa. Nước trong ao giống nội năng ở @sec:hwk-internal-energy. Mưa và suối giống nhiệt lượng và công. Mỗi thứ là một đường để năng lượng đi vào, không phải một phần của cái mà hệ chứa.

## Nhiệt lượng là năng lượng đang di chuyển

Vậy một vật không chứa nhiệt lượng, và cũng không chứa công. Nó chứa nội năng. Nhiệt lượng và công là tên gọi của năng lượng khi nó đang đi qua biên, giống như khoản nộp là tiền đang trên đường vào tài khoản. Nộp xong rồi thì ngân hàng có tiền, chứ không có khoản nộp. Vì thế cuốn sách này nói "nhiệt lượng truyền cho khí" và không bao giờ nói "nhiệt lượng trong khí".

Lời nói hằng ngày làm mờ điều này. Ta nói bếp lò tỏa nhiệt, điều đó không sao, nhưng cũng nói chảo nóng chứa nhiều nhiệt, điều đó thì sai. Chảo nóng có nhiệt độ cao và nội năng lớn. Nhiệt lượng là cái truyền từ chảo ra không khí và thức ăn lạnh hơn.

Cách ta vạch biên có thể đổi tên của quá trình. Xét một ấm đun nước điện. Nếu hệ là nước, dây đốt nóng truyền nhiệt lượng cho nước, vì dây nóng hơn nước. Nếu hệ gồm cả nước và dây đốt, không có gì nóng hơn chạm vào hệ. Dòng điện chạy vào qua dây dẫn, và lực điện thực hiện công lên các điện tích. Quá trình vẫn thế, nhưng tên của nó đi theo biên. Vậy hãy luôn nói trước hệ là gì.

::: check chk:hwk-heat-and-work
1. Một vật \qty{5.0}{kg} rơi \qty{1.5}{m} với tốc độ đều và quay một cánh guồng trong nước. Nó thực hiện bao nhiêu công lên nước?
2. Bạn bịt đầu ra của bơm xe đạp và ấn nhanh cán bơm vào. Không khí bên trong nóng lên. Năng lượng mà không khí nhận được là nhiệt lượng hay công?
3. Một nồi nước đặt trên ngọn lửa ga. Lấy nước làm hệ. Nước nhận năng lượng bằng nhiệt lượng hay bằng công?
4. Hai cốc nước như nhau kết thúc ở cùng nhiệt độ. Một cốc được khuấy, cốc kia được đun. Nhiệt kế có phân biệt được chúng không? Phép thử nào khác có phân biệt được không?
:::
