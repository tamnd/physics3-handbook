---
title: "Thực hành: từ thông ra khỏi một hộp"
source: content/F3-mathematical-methods-for-physics-i/08-integral-theorems/07-ith-magnet-box-lab.md
source_hash: "c6a5e3ac"
translator: agent
reviewed_by: ""
---

Ở mục trước, từ thông tổng phải bằng không, vì mô hình được xây dựng như vậy. Một nam châm thật thì không biết gì về mô hình, và bạn có thể dùng điện thoại để thử định luật với nó. Khi nằm phẳng trên một mặt hộp, điện thoại đọc trường dọc theo pháp tuyến hướng ra ngoài. Hãy đo trên một lưới ở mỗi mặt, nhân mỗi số đọc với diện tích ô rồi cộng lại, như trong @sec:ith-gauss-theorem. Với một nam châm trong hộp, tổng phải bằng không (@sec:ith-no-monopoles, @fig:ith-lab-setup).

::: figure fig:ith-lab-setup {fig=f3-08-lab-setup width=1}
(a) Một hộp các tông kín cạnh \qty{10}{cm} có một nam châm đĩa trên một nút bần bên trong, đặt lệch tâm và nghiêng khoảng 30°. Mỗi mặt có 5 nhân 5 điểm lưới, là tâm của các ô \qty{2}{cm}. Điện thoại nằm phẳng ở trên, màn hình hướng lên, với dấu cảm biến (màu nhấn) trên một điểm lưới. (b) Tìm cảm biến: độ lớn của trường khi nam châm, giữ phẳng cách \qty{4}{cm}, di chuyển dọc theo điện thoại. Với một lưỡng cực điểm, nó đạt đỉnh \qty{781}{\mu T} ngay trên cảm biến và giảm còn một nửa ở \qty{26.9}{mm} về mỗi phía. Từ trường Trái Đất cộng thêm tối đa \qty{50}{\mu T}; cảm biến nằm ở chính giữa hai điểm có nửa độ lớn (màu nhấn).
:::

::: lab lab:ith-magnet-box (Từ thông của một nam châm ra khỏi một hộp) {kind=home kit=phone}
*Mục tiêu.* Đo từ thông của một nam châm đi ra qua mỗi mặt của một hộp kín, cộng sáu từ thông, và xét xem tổng có khớp với số không hay không.

*Dụng cụ.* Một điện thoại có từ kế và ứng dụng phyphox [@staacks2018] (thí nghiệm "Magnetometer", từ kế). Một nam châm neodymi hình đĩa, đường kính khoảng \qty{10}{mm} và dày \qty{3}{mm}, hoặc một nam châm ferit hình cúc áo (không dùng tấm nam châm dẻo dán tủ lạnh). Một hộp các tông kín cạnh khoảng \qty{10}{cm}, một nút bần, keo dán, băng dính, một cây thước và một bút chì.

*Các bước.*

1. Tìm cảm biến. Di chuyển nam châm chậm dọc theo mặt lưng của điện thoại, nằm phẳng và cách khoảng \qty{4}{cm}, và theo dõi độ lớn của trường. Cảm biến nằm chính giữa hai chỗ mà độ lớn bằng một nửa giá trị đỉnh. Làm như vậy theo chiều ngang của điện thoại, và đánh dấu chỗ đó trên băng dính.
2. Trên mỗi mặt, kẻ một lưới 25 ô \qty{2}{cm} và đánh dấu tâm các ô. Gọi tên các mặt theo pháp tuyến hướng ra ngoài, từ $+x$ đến $-z$, như trong @fig:ith-opening.
3. Khi nam châm ở xa ít nhất \qty{1}{m} và không có thép ở gần, đặt điện thoại lên hộp rỗng, màn hình hướng lên, với dấu trên tâm của mặt trên. Ghi 20 số đọc của thành phần $z$, lần lượt với mỗi mặt ở trên, tại cùng một chỗ.
4. Dán nút bần vào bên trong hộp, lệch khỏi tâm, dán nam châm lên nó với trục nghiêng khoảng 30°, và đóng hộp.
5. Lần lượt với mỗi mặt ở trên, đặt điện thoại với dấu trên mỗi điểm trong 25 điểm và ghi thành phần $z$: tất cả 150 số đọc.
6. Lấy nam châm ra và lặp lại 20 số đọc trên mặt $+z$. Nếu giá trị trung bình của chúng khác giá trị trung bình của bước 3 hơn khoảng \qty{0.3}{\mu T} (hai lần sai số của một giá trị trung bình) thì độ lệch của cảm biến đã thay đổi; hãy làm lại lượt đo.

Khi màn hình hướng lên, điện thoại đọc $\mathbf{B}\cdot\hat{\mathbf{n}}$. Giữ nam châm cách mỗi mặt hơn \qty{3}{cm}, để trường tại cảm biến luôn dưới khoảng \qty{1300}{\mu T}, nằm trong thang đo của cảm biến, cỡ một đến vài nghìn micrôtesla.

::: safety
Nam châm neodymi tuy nhỏ nhưng rất mạnh. Hai nam châm như vậy, hoặc một nam châm và một dụng cụ bằng thép, hút nhau rồi đập mạnh vào nhau: chúng kẹp da và có thể vỡ thành những mảnh sắc. Để nam châm xa máy tạo nhịp tim, thẻ ngân hàng và trẻ nhỏ, vì trẻ có thể nuốt chúng. Mỗi lần chỉ cầm một nam châm, để nam châm thứ hai và các dụng cụ bằng thép ra khỏi bàn làm việc, và trượt nam châm ra khỏi thép thay vì kéo nó ra. Đừng đặt nam châm lên chính điện thoại; giữ nó cách điện thoại ít nhất \qty{3}{cm}, vì một nam châm mạnh có thể từ hóa các bộ phận của điện thoại và làm lệch số đọc.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải kết quả đo. Chúng được tính từ một lưỡng cực điểm \qty{0.25}{A.m^2} (một đĩa neodymi \qty{10}{mm} nhân \qty{3}{mm}) tại (1,5; 0,5; −1,0) cm tính từ tâm. Lưỡng cực nghiêng 30° từ $+z$ về phía $+x$, như trong @fig:ith-opening. Mỗi số đọc được lấy ở \qty{4}{mm} bên ngoài mặt hộp, nơi cảm biến nằm. Trái Đất, \qty{50}{\mu T} ở 60° dưới phương nằm ngang, cộng thêm \qty{-43.30}{\mu T}. Mỗi số đọc có sai số ngẫu nhiên \qty{0.5}{\mu T}, được làm tròn tới \qty{0.1}{\mu T}, và lấy lệch khỏi điểm lưới một lượng ngẫu nhiên \qty{2}{mm} theo mỗi hướng. Chương trình của @fig:ith-lab-results tạo ra chúng với một hạt giống cố định; bạn hãy dùng số đo của mình.

*Nền.* 20 số đọc tại tâm mặt $+z$ có giá trị trung bình \qty{-43.18}{\mu T} và độ lệch chuẩn $\sigma = \qty{0.57}{\mu T}$, tức nhiễu của một số đọc. Giá trị trung bình của sáu mặt nằm giữa \qty{-43.40}{\mu T} và \qty{-43.14}{\mu T}, trong phạm vi hai lần sai số của một giá trị trung bình, $\sigma/\sqrt{20} = \qty{0.13}{\mu T}$. Hãy lấy các số đọc của mỗi mặt trừ đi giá trị trung bình nền của mặt đó. Nếu bỏ qua bước này, từ thông tổng sẽ là \qty{-2.61}{\mu Wb}.

*Từ thông qua các mặt.* Theo quy tắc điểm giữa của @sec:itg-numerical, với diện tích ô $\Delta A = \qty{4}{cm^2}$, một mặt có từ thông
$$ \Phi \approx \sum_{i=1}^{25} (\mathbf{B}\cdot\hat{\mathbf{n}})_i\,\Delta A . $$
Trên mặt $-z$, các số đọc sau khi trừ nền cộng lại thành \qty{-3181.8}{\mu T}, nên từ thông của mặt là \qty{-1.273}{\mu Wb}. Bảng cho mỗi mặt trên lưới đầy đủ và trên lưới thưa gồm các điểm cách một điểm lấy một, cùng ba phần của độ bất định, tính bằng micrôvêbe.

| Mặt | Lưới đầy đủ | Lưới thưa | Nhiễu | Vị trí | Lưới | Toàn phần |
| --- | --- | --- | --- | --- | --- | --- |
| $+x$ | 0,932 | 0,942 | 0,002 | 0,039 | 0,003 | 0,039 |
| $-x$ | -0,278 | -0,256 | 0,002 | 0,006 | 0,007 | 0,010 |
| $+y$ | 0,015 | 0,003 | 0,002 | 0,016 | 0,004 | 0,016 |
| $-y$ | -0,005 | 0,004 | 0,002 | 0,009 | 0,003 | 0,010 |
| $+z$ | 0,594 | 0,542 | 0,002 | 0,010 | 0,018 | 0,020 |
| $-z$ | -1,273 | -1,236 | 0,002 | 0,034 | 0,012 | 0,036 |
| tổng | -0,013 | -0,002 | 0,004 | 0,056 | 0,023 | 0,061 |

*Độ bất định.* Mỗi phần được tìm cho từng mặt, và sáu mặt được cộng theo căn bậc hai của tổng bình phương. Vị trí của cảm biến là phần lớn nhất.

- Nhiễu. Tổng của 25 số đọc có sai số $5\sigma$, nên $5\sigma\,\Delta A = \qty{0.0011}{\mu Wb}$. Sai số của nền cộng thêm \qty{0.13}{\mu T} nhân với diện tích của mặt, tức \qty{0.0013}{\mu Wb}.
- Vị trí. Một độ dịch chuyển của cảm biến làm số đọc thay đổi một lượng bằng gradient dọc theo mặt nhân với độ dịch chuyển. Gần giữa mặt $-z$, gradient, tìm từ các số đọc ở hai bên một điểm, vào khoảng \qty{110}{\mu T} trên một xentimét. Khi đó dịch \qty{2}{mm} thì số đọc thay đổi khoảng \qty{20}{\mu T}. Mỗi điểm đóng góp lượng này nhân với $\Delta A$, và ta cộng theo căn bậc hai của tổng bình phương.
- Lưới. Mỗi điểm lưới đại diện cho một phần của mặt. Ở lưới thưa, các điểm ngoài không nằm ở giữa phần của mình, nên sai số gấp vài lần sai số của lưới đầy đủ. Ta lấy một phần ba hiệu của hai tổng làm phần lưới. Ước lượng này thô và thường hơi rộng: trong mô hình nó gấp hai đến năm lần sai số thật.

::: figure fig:ith-lab-results {fig=f3-08-lab-results width=1}
Số đọc mô phỏng của @lab:ith-magnet-box. (a) Từ thông ra khỏi mỗi mặt trên lưới đầy đủ (các chấm, với các thanh sai số của độ bất định toàn phần) và trên lưới thưa (các vòng tròn rỗng). Từ thông tổng \qty{-0.013(61)}{\mu Wb} (màu nhấn) chạm tới đường số không trong phạm vi thanh sai số. (b) Ba phần của độ bất định của từ thông tổng: nhiễu \qty{0.004}{\mu Wb}, vị trí của cảm biến \qty{0.056}{\mu Wb} và lưới \qty{0.023}{\mu Wb}.
:::

*Kết quả.* Từ thông tổng là \qty{-0.013(61)}{\mu Wb}, cách số không một phần năm độ bất định: tổng khớp với số không. Riêng mặt $-z$ có \qty{-1.273(36)}{\mu Wb}, cách số không 35 lần độ bất định. Các mặt cho ra \qty{1.542}{\mu Wb} và nhận vào \qty{1.555}{\mu Wb}.

*Kiểm tra.* Trong mô hình, từ thông qua các hình vuông ở \qty{4}{mm} bên ngoài các mặt là 0,930; $-0{,}263$; 0,015; 0,012; 0,578 và $-1{,}263$ micrôvêbe, mỗi giá trị cách từ thông đo được không quá hai lần độ bất định. Trường lớn nhất trên chúng là \qty{604}{\mu T}.

*Bài thực hành cho thấy gì.* Từ thông tổng bằng không trong phạm vi \qty{0.06}{\mu Wb}, trong khi riêng một mặt có \qty{1.27}{\mu Wb}: đây là @eq:ith-no-monopoles-integral cho một hộp. Bài này không kiểm tra $\nabla\cdot\mathbf{B} = 0$ tại một điểm, vì một đơn cực bắc và một đơn cực nam nằm cạnh nhau cũng sẽ cho số không. Bài thực hành của Chương 6 tìm divergence tại từng điểm, và định lí divergence nối kết quả đó với cái hộp này. Hai bài thực hành cùng nhau là nửa đầu của cột mốc của tập này. @exr:ith-lab-earth, @exr:ith-lab-touch và @exr:ith-lab-grid đưa bài thực hành đi xa hơn.
