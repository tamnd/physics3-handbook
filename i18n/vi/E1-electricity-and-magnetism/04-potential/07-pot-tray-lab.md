---
title: "Thí nghiệm: vẽ bản đồ các đường đẳng thế"
source: content/E1-electricity-and-magnetism/04-potential/07-pot-tray-lab.md
source_hash: "1e09e50d"
translator: agent
reviewed_by: ""
---

Bản đồ trong @fig:pot-opening là do ta tính ra. Trong thí nghiệm này, bạn đo một bản đồ giống như vậy, với một hộp nhựa đựng nước muối, hai vỏ lon, một pin 9 V và một đồng hồ vạn năng. Một dòng điện chạy qua nước, nên các điện tích không đứng yên. Nhưng trong một lớp nước muối mỏng, mật độ dòng điện tỉ lệ với điện trường, và không có điện tích nào dồn lại bên trong nước. Vậy, nếu lớp nước có độ sâu như nhau ở mọi chỗ, điện thế trong nước tuân theo phương trình Laplace, @eq:pot-laplace, như trong khoảng không. Thành hộp không có dòng điện chạy qua, nên các đường sức điện chạy dọc theo thành, và các đường đẳng thế gặp thành theo góc vuông. @fig:pot-tray-setup cho thấy cách bố trí và điện thế mà mô hình cho.

::: figure fig:pot-tray-setup {fig=e1-04-lab-tray width=1}
(a) Cách bố trí nhìn từ trên xuống. Hai vỏ lon đứng trong một lớp nước muối trong một hộp trong suốt đặt trên giấy kẻ ô. Chúng được nối với hai cực của một pin 9 V. Dây COM của đồng hồ vạn năng nối với vỏ lon $-$, và que đo chạm vào nước. (b) Mô hình: điện thế của @fig:pot-opening dọc theo đường giữa $y = \qty{10}{cm}$ (màu) và dọc theo đường $y = \qty{17.5}{cm}$, cách thành \qty{2.5}{cm} (nét đứt). Các dải xám là các vỏ lon. Cả hai đường đi qua \qty{4.5}{V} ở chính giữa, $x = \qty{15}{cm}$. Mô hình giả thiết rằng các vỏ lon giữ đủ \qty{9}{V} và \qty{0}{V}.
:::

::: lab lab:pot-tray-map (Vẽ bản đồ các đường đẳng thế của một khay nước muối) {kind=home kit=maker}
*Dụng cụ.* Một hộp nhựa trong suốt khoảng $\qty{30}{cm} \times \qty{20}{cm}$, có đáy phẳng. Nước và một thìa cà phê muối ăn. Hai vỏ lon thép sạch đường kính khoảng \qty{5}{cm}, chẳng hạn những lon thực phẩm nhỏ không sơn ở mặt ngoài. Một pin 9 V có kẹp, và hai dây có kẹp cá sấu. Một [đồng hồ vạn năng]{.idx} ở thang 20 V DC. Hai tờ giấy kẻ ô, một cây thước và một cây bút chì.

*Các bước.*

1. Vẽ các trục trên giấy kẻ ô, gốc ở một góc của hộp, trục $x$ dọc theo cạnh dài. Đặt tờ giấy dưới hộp. Đặt hai vỏ lon có tâm tại $(7{,}5; 10)$ và $(22{,}5; 10)$, tính bằng xentimét, như trong @fig:pot-tray-setup.
2. Đổ nước tới độ sâu khoảng \qty{1}{cm}, cho muối vào và khuấy. Độ sâu phải như nhau ở mọi chỗ, nên hộp phải đặt nằm ngang.
3. Kẹp các dây của pin vào hai vỏ lon, cực $+$ vào vỏ lon bên trái. Kẹp dây COM của đồng hồ vào vỏ lon $-$. Đọc đồng hồ với que đo nhúng trong nước ngay sát mỗi vỏ lon. Gọi các số đọc này là $V_+$ và $V_-$.
4. Nhúng đầu que đo vào nước tại các điểm của đường giữa $y = \qty{10}{cm}$, từ $x = \qty{11}{cm}$ tới $\qty{19}{cm}$, cách nhau \qty{1}{cm}. Giữ que đo thẳng đứng và đọc đồng hồ tại mỗi điểm.
5. Làm như vậy trên đường $y = \qty{17.5}{cm}$, từ $x = \qty{1}{cm}$ tới $\qty{29}{cm}$, cách nhau \qty{2}{cm}.
6. Tìm các điểm mà đồng hồ chỉ \qty{2}{V}, \qty{3}{V}, và cứ thế tới \qty{7}{V}: di chuyển que đo cho tới khi số đọc đúng. Đọc vị trí của nó trên giấy kẻ ô qua đáy hộp, và ghi lại. Tìm ít nhất sáu điểm cho mỗi giá trị, từ thành bên này tới thành bên kia. Vẽ chúng lên một tờ giấy kẻ ô thứ hai và nối mỗi tập điểm thành một đường cong trơn.
7. Cuối cùng, đọc đồng hồ một lần nữa tại tâm $(15; 10)$ và sát mỗi vỏ lon. Nếu các số đọc đã trôi, ghi lại trôi bao nhiêu.

::: safety
Chỉ dùng pin 9 V, không bao giờ dùng bộ đổi nguồn cắm điện lưới hay ắc quy ô tô. Không để hai kẹp chạm vào nhau: như vậy làm đoản mạch pin, và pin nóng lên. Mép cắt của vỏ lon có thể sắc, nên hãy dán băng dính lên mép. Chỉ dùng một thìa cà phê muối: nhiều muối hơn làm dòng điện lớn hơn và pin hết nhanh. Tại các vỏ lon, dòng điện tách một ít nước và muối thành khí hiđrô và khí clo, nên hãy làm cạnh một cửa sổ mở, giữ mỗi lần đo ngắn, và tháo pin ra giữa các lần đo. Đổ nước đi sau thí nghiệm và không uống nó. Giữ pin, các kẹp và nước muối xa trẻ nhỏ.
:::
:::

## Phân tích

Các số đọc $V_+$ và $V_-$ của bạn sát các vỏ lon không phải là \qty{9}{V} và \qty{0}{V}. Một vỏ lon và nước muối gặp nhau tại một lớp mỏng, nơi diễn ra các phản ứng hóa học, và dòng điện mất một số vôn trong lớp đó. Độ lớn của mỗi độ sụt áp phụ thuộc vào kim loại, lượng muối và dòng điện, nên bài thực hành đo nó: các số đọc sát các vỏ lon cho biết nó. Nước bên ngoài các lớp này vẫn tuân theo phương trình Laplace, với $V_+$ và $V_-$ thay cho \qty{9}{V} và \qty{0}{V}.

Bắt đầu với đường $x = \qty{15}{cm}$. Lấy đối xứng cách bố trí qua đường này. Hai vỏ lon đổi chỗ cho nhau, nên điện thế tại mỗi điểm trở thành $V_+ + V_- - V$. Một điểm trên đường thì đứng yên tại chỗ, nên ở đó $V = V_+ + V_- - V$, và $V = (V_+ + V_-)/2$ tại mọi điểm của đường. Các số đọc của bạn ở đó kiểm tra cách bố trí. Phép kiểm tra này cũng cho biết hộp có đặt thăng bằng hay không. Ở chỗ nước sâu hơn, dòng điện chạy dễ hơn, nên số đọc ở tâm lệch khỏi $(V_+ + V_-)/2$ (@fig:pot-tray-tilt).

::: figure fig:pot-tray-tilt {fig=e1-04-lab-tilt width=0.95}
Mô hình của @fig:pot-tray-setup trong một hộp không đặt thăng bằng. Trong một lớp nước có độ sâu thay đổi từ chỗ này sang chỗ khác, điện thế không tuân theo phương trình Laplace, vì dòng điện chạy dễ hơn ở chỗ nước sâu hơn. (a) Độ thay đổi của $V$ khi nước sâu \qty{0.8}{cm} ở thành bên trái và \qty{1.2}{cm} ở thành bên phải, dọc đường giữa (màu) và dọc $y = \qty{17.5}{cm}$ (nét đứt). Phía nước nông gần vỏ lon $+$ có điện trở lớn hơn, nên phần lớn hơn của \qty{9}{V} bị mất ở đó. (b) Số đọc ở tâm theo $\Delta d$, độ sâu ở thành bên phải trừ độ sâu ở thành bên trái. Mỗi milimét của $\Delta d$ làm số đọc thay đổi khoảng \qty{0.05}{V}, nên \qty{4}{mm} dùng hết \qty{0.2}{V} mà phần phân tích cho phép (dải màu xám).
:::

Để so sánh các số đọc khác với mô hình, đổi thang mỗi số đọc $V$ bằng
$$ V_\text{scaled} = \qty{9}{V}\times\frac{V - V_-}{V_+ - V_-} . $$
Trên đường giữa, mô hình của @fig:pot-tray-setup cho \qty{5.25}{V} tại $x = \qty{14}{cm}$ và \qty{3.75}{V} tại $x = \qty{16}{cm}$. Điện trường ở tâm là độ giảm điện thế chia cho khoảng cách, @eq:pot-gradient:
$$ E \approx \frac{\qty{5.25}{V} - \qty{3.75}{V}}{\qty{2.0}{cm}} = \qty{0.75}{V/cm} . $$
Điện trường gần các vỏ lon lớn hơn, và trên đường gần thành thì nhỏ hơn. Mô hình cho $V = 7{,}86$, $6{,}69$, $4{,}50$, $2{,}31$ và $1{,}14$, tính bằng vôn, tại $x = 5$, $10$, $15$, $20$ và $25$, tính bằng xentimét, dọc theo $y = \qty{17.5}{cm}$.

So sánh các đường cong của bạn với @fig:pot-opening, sau khi đã đổi thang các giá trị của chúng. Mỗi đường đẳng thế phải gặp thành hộp theo góc vuông. Các đường cong gần vỏ lon phải gần với những đường tròn quanh chúng, và các điểm có số đọc $(V_+ + V_-)/2$ phải nằm trên đường thẳng $x = \qty{15}{cm}$.

## Độ bất định

Đầu que đo rộng khoảng \qty{1}{mm}, và bạn đặt nó trong phạm vi khoảng \qty{2}{mm} quanh điểm bạn định đo. Gần tâm, điện trường là \qty{0.75}{V/cm}, nên một sai số \qty{2}{mm} về vị trí cho khoảng \qty{0.15}{V}. Gần một vỏ lon, nơi điện trường lớn hơn, nó cho nhiều hơn. Bản thân đồng hồ chỉ tới \qty{0.01}{V}, nên vị trí của que đo quyết định sai số, không phải đồng hồ.

Các số đọc cũng trôi. Các lớp tại vỏ lon thay đổi khi dòng điện chạy, và pin yếu dần. Số đọc thứ hai của bạn ở tâm trong bước 7 cho thấy chúng đã trôi bao nhiêu. Nếu các giá trị đã đổi thang khớp với mô hình trong khoảng \qty{0.2}{V}, mô hình một lớp đồng đều tuân theo phương trình Laplace đúng với khay của bạn. @exr:pot-tray-lab xử lí một bộ số đọc.

::: check chk:pot-tray-map
1. Vì sao đường $x = \qty{15}{cm}$ chỉ một nửa điện áp giữa hai vỏ lon, tại mọi $y$?
2. Hai số đọc trên đường giữa, cách nhau \qty{1.0}{cm}, chênh nhau \qty{0.80}{V}. Điện trường giữa hai điểm bằng bao nhiêu?
3. Vì sao các đường đẳng thế phải gặp thành hộp theo góc vuông?
:::
