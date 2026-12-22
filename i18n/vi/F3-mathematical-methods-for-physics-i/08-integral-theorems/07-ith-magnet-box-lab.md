---
title: "Thực hành: từ thông ra khỏi một hộp"
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/07-ith-magnet-box-lab.md
source_hash: "727efcf0"
translator: agent
reviewed_by: ""
---

@sec:ith-no-monopoles nói rằng từ thông ra khỏi mỗi mặt kín bằng không, và mô hình của @fig:ith-opening cho thấy điều đó với một nam châm trong một hộp. Bài thực hành này làm cùng phép cộng đó từ các số đọc. Đặt một điện thoại nằm phẳng trên một mặt của hộp, và từ kế của nó đọc trường dọc theo trục hướng ra khỏi màn hình, tức thành phần dọc theo pháp tuyến hướng ra ngoài. Đọc nó trên một lưới ở mỗi mặt và cộng các tích của trường với diện tích của mỗi ô, như trong @sec:ith-gauss-theorem (@fig:ith-lab-setup).

::: figure fig:ith-lab-setup {fig=f3-08-lab-setup width=1}
(a) Một hộp các tông kín cạnh \qty{10}{cm} có một nam châm đĩa bên trong, dán trên một nút bần lệch khỏi tâm và nghiêng khoảng 30°. Mỗi mặt có một lưới 5 nhân 5 điểm, là tâm của các ô \qty{2}{cm}. Điện thoại nằm phẳng trên mặt trên, màn hình hướng lên, với dấu của cảm biến (màu nhấn) đặt trên một điểm lưới. (b) Tìm cảm biến: độ lớn từ trường của nam châm, giữ phẳng cách cảm biến \qty{4}{cm}, khi nam châm di chuyển dọc theo điện thoại. Trong mô hình lưỡng cực điểm, độ lớn đạt đỉnh \qty{781}{\mu T} ngay trên cảm biến và giảm còn một nửa ở \qty{26.9}{mm} về mỗi phía. Từ trường của Trái Đất cộng thêm tới \qty{50}{\mu T} vào một số đọc thật; điểm giữa của hai điểm có nửa độ lớn (màu nhấn) đánh dấu cảm biến.
:::

::: lab lab:ith-magnet-box (Từ thông của một nam châm ra khỏi một hộp) {kind=home kit=phone}
*Mục tiêu.* Đo từ thông của một nam châm đi ra qua mỗi mặt của một hộp kín, cộng sáu từ thông, và xét xem tổng có khớp với số không hay không.

*Dụng cụ.* Một điện thoại có từ kế và ứng dụng phyphox [@staacks2018], trong đó thí nghiệm "Magnetometer" (từ kế) hiện trường theo ba trục của điện thoại. Một nam châm neodymi hình đĩa, đường kính khoảng \qty{10}{mm} và dày \qty{3}{mm}, hoặc một nam châm ferit hình cúc áo (không dùng tấm nam châm dẻo dán tủ lạnh). Một hộp các tông kín cạnh khoảng \qty{10}{cm}, một nút bần, keo dán, băng dính, một cây thước và một bút chì.

*Các bước.*

1. Tìm cảm biến, nó nằm tại một điểm bên trong điện thoại. Giữ điện thoại thẳng đứng, màn hình hướng về phía bạn, và di chuyển nam châm chậm dọc theo mặt lưng của nó, nằm phẳng và cách khoảng \qty{4}{cm}, trong khi bạn theo dõi độ lớn của trường. Cảm biến nằm sau điểm giữa của hai chỗ mà độ lớn bằng một nửa giá trị lớn nhất của nó. Làm như vậy theo chiều ngang của điện thoại, và đánh dấu chỗ đó trên một dải băng dính dán ở mặt lưng.
2. Trên mỗi mặt, kẻ các đường cách nhau \qty{2}{cm}, để mặt có 25 ô, và đánh dấu tâm của mỗi ô. Gọi tên các mặt theo pháp tuyến hướng ra ngoài của chúng, từ $+x$ đến $-z$, như trong @fig:ith-opening.
3. Khi nam châm ở xa ít nhất \qty{1}{m} và không có thép ở gần, đặt hộp rỗng lên bàn với mặt $+z$ ở trên. Đặt điện thoại lên đó, màn hình hướng lên, với dấu trên điểm ở tâm, và ghi 20 số đọc của thành phần $z$. Xoay hộp để lần lượt mỗi mặt ở trên, tại cùng một chỗ, và làm như vậy.
4. Dán nút bần vào bên trong hộp, lệch khỏi tâm, dán nam châm lên nó với trục nghiêng khoảng 30°, và đóng hộp.
5. Với một mặt ở trên, đặt điện thoại lên đó với dấu lần lượt trên mỗi điểm trong 25 điểm, và ghi thành phần $z$. Xoay hộp và đọc mặt tiếp theo, cho đến khi bạn có đủ 150 số đọc.
6. Lấy nam châm ra khỏi hộp và lặp lại 20 số đọc trên mặt $+z$. Nếu giá trị trung bình của chúng khác giá trị trung bình của bước 3 hơn khoảng \qty{0.3}{\mu T} (hai lần sai số của một giá trị trung bình), điện thoại đã thay đổi độ lệch của nó; hãy làm lại lượt đo.

Trục $z$ của điện thoại hướng ra khỏi màn hình, nên khi màn hình hướng lên, số đọc của nó là $\mathbf{B}\cdot\hat{\mathbf{n}}$ trên mỗi mặt. Vị trí và độ nghiêng của nam châm không cần chính xác. Giữ nam châm cách mỗi mặt hơn \qty{3}{cm}, để trường tại cảm biến luôn dưới khoảng \qty{1300}{\mu T}. Thang đo của cảm biến là từ một đến vài nghìn micrôtesla, tùy điện thoại. Trong mô hình bên dưới, trường lớn nhất là \qty{604}{\mu T}.

::: safety
Một nam châm neodymi rất mạnh so với kích thước của nó. Hai nam châm như vậy, hoặc một nam châm và một dụng cụ bằng thép, hút đập mạnh vào nhau: chúng kẹp da và có thể vỡ thành những mảnh sắc. Để nam châm xa máy tạo nhịp tim, thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt chúng. Mỗi lần chỉ cầm một nam châm, để nam châm thứ hai và các dụng cụ bằng thép ra khỏi bàn làm việc, và trượt nam châm ra khỏi thép thay vì kéo nó ra. Đừng đặt nam châm lên chính điện thoại; giữ nó cách điện thoại ít nhất \qty{3}{cm}, vì một nam châm mạnh có thể từ hóa các bộ phận của điện thoại và làm lệch các số đọc của nó.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng được tính cho một lưỡng cực điểm có mômen \qty{0.25}{A.m^2}, cỡ mômen của một đĩa neodymi \qty{10}{mm} nhân \qty{3}{mm}, đặt tại (1,5; 0,5; −1,0) cm tính từ tâm hộp và nghiêng 30° từ $+z$ về phía $+x$, như trong @fig:ith-opening. Cảm biến nằm sâu \qty{4}{mm} tính từ mặt lưng của điện thoại, nên mỗi số đọc được lấy ở \qty{4}{mm} bên ngoài mặt hộp. Từ trường của Trái Đất là \qty{50}{\mu T}, hướng xuống 60° dưới phương nằm ngang, nên một điện thoại nằm phẳng đọc được \qty{-43.30}{\mu T} từ trường này. Mỗi số đọc có một sai số ngẫu nhiên \qty{0.5}{\mu T} và được làm tròn tới \qty{0.1}{\mu T}, và cảm biến lệch khỏi mỗi điểm lưới một lượng ngẫu nhiên \qty{2}{mm} theo mỗi hướng dọc theo mặt. Chương trình của @fig:ith-lab-results tạo ra các số đọc với một hạt giống ngẫu nhiên cố định. Hãy tự làm các lượt đo và dùng các số của chính bạn.

*Nền.* Trên mặt $+z$, 20 số đọc tại tâm có giá trị trung bình \qty{-43.18}{\mu T} và độ lệch chuẩn $\sigma = \qty{0.57}{\mu T}$, tức nhiễu của một số đọc. Giá trị trung bình của sáu mặt nằm giữa \qty{-43.40}{\mu T} và \qty{-43.14}{\mu T}, trong phạm vi hai lần sai số của một giá trị trung bình, $\sigma/\sqrt{20} = \qty{0.13}{\mu T}$: điện thoại giữ nguyên vị trí của nó trong phòng trong khi hộp xoay. Trừ giá trị trung bình của mỗi mặt khỏi mỗi số đọc trên mặt đó. Nếu bỏ qua bước này, từ thông tổng ra \qty{-2.61}{\mu Wb}.

*Từ thông qua các mặt.* Theo quy tắc điểm giữa của @sec:itg-numerical, từ thông qua một mặt bằng tổng các số đọc của nó nhân với diện tích của một ô, $\Delta A = \qty{4}{cm^2}$:
$$ \Phi \approx \sum_{i=1}^{25} (\mathbf{B}\cdot\hat{\mathbf{n}})_i\,\Delta A . $$
Trên mặt $-z$, các số đọc sau khi trừ nền đi từ \qty{16.1}{\mu T} tại một góc đến \qty{-496.0}{\mu T} dưới nam châm và cộng lại thành \qty{-3181.8}{\mu T}, nên từ thông là \qty{-1.273}{\mu Wb}. Bảng cho mỗi mặt trên lưới đầy đủ và trên lưới thưa gồm các điểm cách một điểm lấy một, cùng ba phần của độ bất định của nó, tính bằng micrôvêbe.

| Mặt | Lưới đầy đủ | Lưới thưa | Nhiễu | Vị trí | Lưới | Toàn phần |
| --- | --- | --- | --- | --- | --- | --- |
| $+x$ | 0,932 | 0,942 | 0,002 | 0,039 | 0,003 | 0,039 |
| $-x$ | -0,278 | -0,256 | 0,002 | 0,006 | 0,007 | 0,010 |
| $+y$ | 0,015 | 0,003 | 0,002 | 0,016 | 0,004 | 0,016 |
| $-y$ | -0,005 | 0,004 | 0,002 | 0,009 | 0,003 | 0,010 |
| $+z$ | 0,594 | 0,542 | 0,002 | 0,010 | 0,018 | 0,020 |
| $-z$ | -1,273 | -1,236 | 0,002 | 0,034 | 0,012 | 0,036 |
| tổng | -0,013 | -0,002 | 0,004 | 0,056 | 0,023 | 0,061 |

*Độ bất định.* Mỗi phần được tìm cho từng mặt, và các phần của sáu mặt được cộng theo căn bậc hai của tổng bình phương để cho từ thông tổng.

- Nhiễu. Tổng của 25 số đọc có sai số $5\sigma$, điều này cho $5\sigma\,\Delta A = \qty{0.0011}{\mu Wb}$. Sai số của nền, có mặt trong cả 25 số đọc, cộng thêm \qty{0.13}{\mu T} nhân với diện tích của mặt, tức \qty{0.0013}{\mu Wb}.
- Vị trí. Một độ dời của cảm biến làm số đọc thay đổi một lượng bằng gradient của trường dọc theo mặt nhân với độ dời. Tìm gradient tại mỗi điểm từ các số đọc ở hai bên của nó. Gần giữa mặt $-z$, nó đạt khoảng \qty{110}{\mu T} trên một xentimét, nên một độ dời \qty{2}{mm} làm một số đọc thay đổi khoảng \qty{20}{\mu T}. Mỗi điểm cho sai số này nhân với $\Delta A$, và các sai số được cộng theo căn bậc hai của tổng bình phương.
- Lưới. Trong tổng thưa, mỗi điểm trong chín điểm đại diện cho phần của mặt gần nó nhất. Đó là một hình vuông \qty{3}{cm} ở một góc, một dải \qty{3}{cm} nhân \qty{4}{cm} ở một cạnh, và một hình vuông \qty{4}{cm} ở giữa. Lưới thưa có bước gấp đôi, và các điểm ngoài của nó không nằm ở giữa các dải của chúng. Vậy nó không phải là một quy tắc điểm giữa, và sai số của nó gấp vài lần sai số của lưới đầy đủ. Khi đó một phần ba hiệu của hai tổng là một ước lượng thô, và thường là rộng rãi, của phần lưới. Trong mô hình không có nhiễu, nó gấp hai đến năm lần sai số thật của lưới đầy đủ, và sai số này trên từ thông tổng chỉ là \qty{0.004}{\mu Wb}.

Vị trí của cảm biến là phần lớn nhất: điện thoại đọc trường tốt, nhưng không đúng ở chỗ bạn nghĩ.

::: figure fig:ith-lab-results {fig=f3-08-lab-results width=1}
Số đọc mô phỏng của @lab:ith-magnet-box. (a) Từ thông ra khỏi mỗi mặt trên lưới đầy đủ (các chấm, với các thanh sai số của độ bất định toàn phần) và trên lưới thưa (các vòng tròn rỗng). Từ thông tổng \qty{-0.013(61)}{\mu Wb} (màu nhấn) chạm tới đường số không trong phạm vi thanh sai số của nó. (b) Ba phần của độ bất định của từ thông tổng: nhiễu \qty{0.004}{\mu Wb}, vị trí của cảm biến \qty{0.056}{\mu Wb} và lưới \qty{0.023}{\mu Wb}.
:::

*Kết quả.* Từ thông tổng ra khỏi hộp là \qty{-0.013(61)}{\mu Wb}, cách số không một phần năm độ bất định: tổng khớp với số không. Một mặt riêng lẻ thì không. Mặt $-z$ có \qty{-1.273(36)}{\mu Wb}, cách số không 35 lần độ bất định. Các mặt cho ra tất cả \qty{1.542}{\mu Wb} và nhận vào \qty{1.555}{\mu Wb}, nên từ thông tổng bằng không với sai lệch khoảng bốn phần trăm của từ thông đi qua hộp.

*Kiểm tra.* Mô hình cho từ thông qua sáu hình vuông ở \qty{4}{mm} bên ngoài các mặt là 0,930; $-0{,}263$; 0,015; 0,012; 0,578 và $-1{,}263$ micrôvêbe. Mỗi từ thông đo được cách các giá trị này không quá hai lần độ bất định. Chúng nhỏ hơn các giá trị của @fig:ith-opening 5 đến 10 phần trăm, vì cảm biến ở xa nam châm hơn. Các hình vuông để hở những dải mỏng dọc theo các cạnh của hộp, nhưng trong mô hình, từ thông tổng của các hình vuông chỉ là \qty{0.010}{\mu Wb}. Trường lớn nhất trên chúng là \qty{604}{\mu T}, thấp hơn nhiều so với thang đo của cảm biến. Về đơn vị: một tesla nhân một mét vuông là một vêbe.

*Bài thực hành cho thấy gì.* Từ thông tổng của một nam châm ra khỏi một hộp kín bằng không trong phạm vi \qty{0.06}{\mu Wb}, trong khi một mặt mang \qty{1.27}{\mu Wb}. Đây là @eq:ith-no-monopoles-integral cho một hộp, dạng tích phân của $\nabla\cdot\mathbf{B} = 0$. Nó không kiểm tra định luật tại một điểm: một đơn cực từ bắc và một đơn cực từ nam nằm cạnh nhau trong hộp cũng sẽ cho số không. Định luật tại một điểm cần các hộp nhỏ, và với một cảm biến đặt chính xác đến \qty{2}{mm}, ta không thể làm một hộp nhỏ hơn nhiều so với vài xentimét. Bài thực hành của Chương 6 vẽ bản đồ trường của một nam châm trong một mặt phẳng bằng cùng chiếc điện thoại và tìm divergence của nó tại mỗi điểm từ các hiệu. Định lí divergence nối bản đồ đó với hộp này, và cùng nhau chúng là nửa đầu của mốc của cuốn sách. @exr:ith-lab-earth hỏi từ trường của Trái Đất làm gì với tổng, @exr:ith-lab-touch đặt nam châm sát một mặt, và @exr:ith-lab-grid làm lưới mịn hơn.
