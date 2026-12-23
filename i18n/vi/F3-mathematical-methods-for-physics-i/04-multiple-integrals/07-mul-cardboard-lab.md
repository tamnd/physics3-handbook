---
title: "Thực hành: khối tâm của một hình phẳng"
source: content/F3-mathematical-methods-for-physics-i/04-multiple-integrals/07-mul-cardboard-lab.md
source_hash: "9b9d9990"
translator: agent
reviewed_by: ""
---

Hãy treo một tấm bìa lên một cái ghim cắm gần mép. Nó đung đưa vài lần rồi đứng yên, lần nào cũng ở cùng một vị trí, với khối tâm nằm ngay dưới ghim. Vì vậy dây dọi thả từ ghim đi qua khối tâm. Treo tấm bìa lần lượt ở ba lỗ, kẻ ba đường thẳng, và chúng cắt nhau tại khối tâm. Không cần tích phân nào cả. Tấm bìa trong bài thực hành này có một vết khoét tròn. Bạn tìm khối tâm của nó bằng cách treo, bằng cách đếm ô vuông như ở @sec:mul-double, và bằng kết quả chính xác của @ex:mul-half-disc (@fig:mul-lab-setup).

::: figure fig:mul-lab-setup {fig=f3-04-lab-setup width=1}
(a) Tấm bìa và một dây dọi treo trên cùng một cái ghim qua lỗ C. (b) Tấm bìa trên giấy kẻ ô, với vết khoét bán kính \qty{8.0}{cm} có tâm ở $x = \qty{10.0}{cm}$ trên cạnh dưới; các ô \qty{1}{cm} có tâm nằm trong vết khoét được tô xám. Các đường thẳng từ các lỗ A, B và C cắt nhau gần khối tâm (màu nhấn).
:::

::: lab lab:mul-cardboard (Tấm bìa thăng bằng ở đâu?) {kind=home kit=kitchen}
*Mục tiêu.* Tìm khối tâm của một tấm bìa cứng theo hai cách, đếm ô vuông và treo tấm bìa lần lượt ở ba lỗ, rồi so sánh cả hai với giá trị chính xác.

*Dụng cụ.* Một tấm bìa phẳng và cứng, như bìa sau của một tập giấy viết, kích thước ít nhất \qty{25}{cm} nhân \qty{20}{cm}. Một thước kẻ, một cái compa và một bút chì nhọn. Giấy kẻ ô, hoặc một lưới ô \qty{1}{cm} vẽ trên tấm bìa. Kéo hoặc dao rọc giấy và một tấm lót cắt. Một cái ghim cắm vào một tấm bảng bần hoặc vào mép một cái kệ gỗ. Một sợi chỉ mảnh dài khoảng \qty{40}{cm} có buộc một đai ốc nhỏ ở đầu, làm dây dọi.

*Các bước.*

1. Vẽ một hình chữ nhật \qty{24.0}{cm} nhân \qty{18.0}{cm} trên tấm bìa. Đặt gốc tọa độ ở góc dưới bên trái của nó, với $x$ dọc theo cạnh dưới và $y$ hướng lên dọc theo cạnh trái.
2. Vẽ một nửa đường tròn bán kính \qty{8.0}{cm} có tâm nằm trên cạnh dưới tại $x = \qty{10.0}{cm}$. Cắt hình chữ nhật ra, rồi cắt nửa hình tròn khỏi nó, để tấm bìa có một vết khoét tròn từ $x = \qty{2.0}{cm}$ đến $x = \qty{18.0}{cm}$.
3. Dùng ghim xuyên qua tấm bìa tại ba điểm và dùng đầu bút chì nới rộng mỗi lỗ đến khoảng \qty{3}{mm}. Đặt lỗ A tại $(1{,}0;\ 5{,}0)$, lỗ B tại $(23{,}0;\ 5{,}0)$ và lỗ C tại $(12{,}0;\ 17{,}0)$, tính bằng xentimét. Xoay ghim trong mỗi lỗ để tấm bìa đung đưa tự do.
4. Treo tấm bìa trên ghim qua lỗ A, và treo dây dọi trên cùng cái ghim đó, ở phía trước tấm bìa. Chờ đến khi cả hai đứng yên, gõ nhẹ vào tấm bìa cho nó thoát khỏi ma sát ở ghim, rồi chờ nó đứng yên trở lại.
5. Đánh dấu chỗ sợi chỉ cắt mép xa của tấm bìa bằng một chấm nhỏ. Tháo tấm bìa xuống và kẻ đường thẳng từ lỗ đến chấm.
6. Lặp lại các bước 4 và 5 với các lỗ B và C, và đọc ba điểm mà các đường thẳng cắt nhau từng đôi một, chính xác đến \qty{0.5}{mm}.
7. Vẽ một lưới ô \qty{1}{cm} lên tấm bìa, hoặc đặt nó lên giấy kẻ ô. Đếm các ô có tâm nằm trong vết khoét, theo từng hàng, và ghi lại $x$ và $y$ của tâm mỗi ô.

Các lỗ nằm gần mép và cách xa nhau, để các đường thẳng cắt nhau dưới các góc lớn. Ở chỗ hai đường thẳng cắt nhau dưới một góc nhỏ, chỉ cần một đường xoay đi một chút là giao điểm dời đi rất xa.

::: safety
Dao rọc giấy dễ trượt trên bìa. Hãy cắt trên một tấm lót cắt, giữ bàn tay cầm tấm bìa tránh xa đường đi của lưỡi dao, và cắt bằng nhiều nhát nhẹ. Ấn ghim bằng một cái đê khâu hoặc một đồng xu, không ấn bằng ngón cái trần.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho khối tâm chính xác. Mỗi đường treo được xoay đi một góc ngẫu nhiên cỡ $0{,}5^\circ$ và dời sang bên cỡ \qty{0.5}{mm}, và mọi số đọc được làm tròn đến \qty{0.5}{mm}. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

*Giá trị chính xác.* Tấm bìa là một hình chữ nhật bị lấy đi một nửa hình tròn. Vì vậy mômen của nó, tức diện tích nhân với vị trí tâm, bằng mômen của hình chữ nhật trừ đi mômen của nửa hình tròn. Phần bị khoét được tính như một vật có khối lượng âm. Hình chữ nhật có diện tích \qty{432}{cm^2} và tâm ở $(12{,}00;\ 9{,}00)$ cm. Nửa hình tròn có diện tích $\pi R^2/2 = \qty{100.53}{cm^2}$, và theo @ex:mul-half-disc, tâm của nó ở $x = \qty{10.00}{cm}$ và ở độ cao $4R/(3\pi) = \qty{3.395}{cm}$. Tấm bìa có diện tích \qty{331.47}{cm^2}, bằng hiệu của hai diện tích, và
$$ x_\mathrm{cm} = \frac{432 \times 12.00 - 100.53 \times 10.00}{331.47}\ \mathrm{cm} = \qty{12.607}{cm} , \qquad y_\mathrm{cm} = \frac{432 \times 9.00 - 100.53 \times 3.395}{331.47}\ \mathrm{cm} = \qty{10.700}{cm} . $$
Việc khoét đưa khối tâm lên trên và sang phải so với điểm giữa của hình chữ nhật, ra xa phần khối lượng bị mất.

*Phép đếm.* Vết khoét chứa 104 ô \qty{1}{cm} có tâm nằm bên trong nó: 16, 16, 16, 14, 14, 12, 10 và 6 ô trong các hàng tính từ dưới lên. Tức là \qty{104}{cm^2}, nhiều hơn diện tích chính xác của vết khoét 3,5 phần trăm. Các hàng đối xứng qua $x = \qty{10}{cm}$, nên tổng các $x$ của tâm các ô là $104 \times \qty{10}{cm}$. Tổng các độ cao của chúng là \qty{360}{cm}, cộng theo từng hàng từ $16 \times 0{,}5$ đến $6 \times 7{,}5$. Tấm bìa còn lại $432 - 104 = 328$ ô, và cùng phép trừ như trên cho
$$ x_\mathrm{cm} = \frac{432 \times 12 - 104 \times 10}{328}\ \mathrm{cm} = \qty{12.63}{cm} , \qquad y_\mathrm{cm} = \frac{432 \times 9 - 360}{328}\ \mathrm{cm} = \qty{10.76}{cm} . $$
Đây là tích phân kép của @eq:mul-centre-of-mass tính dưới dạng một tổng. Nó lệch \qty{0.03}{cm} và \qty{0.06}{cm}, vì một ô ở mép cong hoặc nằm trọn bên trong, hoặc nằm trọn bên ngoài. Các ô \qty{0.5}{cm} cho 406 ô trong vết khoét và khối tâm $(12{,}61;\ 10{,}72)$ cm, gần hơn ba đến bốn lần.

*Các dây dọi.* Các bảng cho các lỗ, các dấu trên mép xa và các giao điểm, tính bằng xentimét. Dấu của đường 3 nằm trên mép cong.

| Đường | lỗ | dấu trên mép |
| --- | --- | --- |
| 1 | A $(1{,}0;\ 5{,}0)$ | $(24{,}0;\ 16{,}60)$ |
| 2 | B $(23{,}0;\ 5{,}0)$ | $(0{,}0;\ 17{,}45)$ |
| 3 | C $(12{,}0;\ 17{,}0)$ | $(12{,}95;\ 7{,}45)$ |

| Các đường | giao điểm |
| --- | --- |
| 1 và 2 | $(12{,}40;\ 10{,}75)$ |
| 2 và 3 | $(12{,}65;\ 10{,}60)$ |
| 1 và 3 | $(12{,}60;\ 10{,}85)$ |

Ba đường thẳng không cắt nhau tại đúng một điểm. Chúng tạo thành một tam giác nhỏ, rộng \qty{3}{mm}, và kích thước tam giác cho thấy bạn treo và kẻ đường chính xác đến đâu. Trung bình của ba đỉnh là giá trị tốt nhất, $(12{,}55;\ 10{,}73)$ cm. Độ lệch chuẩn của ba giá trị là \qty{0.13}{cm} theo $x$ và theo $y$, nên độ bất định chuẩn của giá trị trung bình vào khoảng $\qty{0.13}{cm}/\sqrt3 = \qty{0.08}{cm}$ theo mỗi tọa độ. Đây là một giá trị thô, vì mỗi đường đi qua hai trong ba đỉnh. Kết quả từ các dây dọi là
$$ x_\mathrm{cm} = \qty{12.55(8)}{cm} , \qquad y_\mathrm{cm} = \qty{10.73(8)}{cm} . $$

*Phép so sánh* nằm trong @fig:mul-lab-results. Phép treo khác giá trị chính xác \qty{-0.06}{cm} theo $x$ và \qty{+0.03}{cm} theo $y$, cả hai đều trong phạm vi một độ bất định chuẩn, và phép đếm cũng gần như vậy. Cả hai phương pháp tìm được khối tâm chính xác hơn \qty{1}{mm} trên một tấm bìa \qty{24}{cm}.

::: figure fig:mul-lab-results {fig=f3-04-lab-results width=0.85}
Số đọc mô phỏng của @lab:mul-cardboard, trong một ô vuông \qty{1}{cm} quanh khối tâm. Ba dây dọi là các đường nét liền, và ba giao điểm của chúng là các chấm. Vòng tròn rỗng là trung bình của chúng, với các thanh sai số bằng một độ bất định chuẩn, \qty{0.08}{cm}. Dấu chéo là phép đếm với các ô \qty{1}{cm}, và chấm màu nhấn là khối tâm chính xác, $(12{,}607;\ 10{,}700)$ cm.
:::

Khi bạn đo thật, ba hiệu ứng có thể làm kết quả lệch nhiều hơn độ phân tán. Một là ghim có ma sát, nên tấm bìa dừng lại hơi sớm, trước khi khối tâm nằm ngay dưới ghim. Cú gõ ở bước 4 làm hiệu ứng này nhỏ đi. Hai là sợi chỉ treo ở phía trước tấm bìa, nên khi đánh dấu chấm, bạn phải nhìn thẳng vào tấm bìa. Ba là tấm bìa có thể không đồng chất. Nếu khối lượng trên một đơn vị diện tích tăng đều 5 phần trăm từ mép trái sang mép phải, $x_\mathrm{cm}$ dời đi khoảng \qty{1}{mm}. Phép treo luôn cho khối tâm thực, còn phép đếm và công thức thì giả thiết tấm bìa đồng chất.

*Bài thực hành cho thấy gì.* Với bút chì và giấy kẻ ô, bạn tính được tích phân kép của @eq:mul-centre-of-mass với sai số chưa đến một milimét, và trừ đi vết khoét như một vật có khối lượng âm. Phép treo không cần công thức nào cho hình dạng: nó dùng được cho mọi tấm bìa phẳng, đường viền và bề dày thế nào cũng được. @exr:mul-lab-cm kiểm tra xem phép treo thấy được gì, và @exr:mul-card-pendulum cho cùng tấm bìa đó dao động trên cái ghim của nó.
