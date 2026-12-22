---
title: Một bảng tổng hợp ở mức một phần tỉ
source: content/F2-measurement-and-uncertainty/05-uncertainty-budget/06-bdg-gravimeter.md
source_hash: "05816d2b"
translator: agent
reviewed_by: ""
---

Một trọng lực kế tuyệt đối trả lời câu hỏi của cuốn sách này bằng một chiều dài và một thời gian, như chiếc điện thoại, nhưng tốt hơn một triệu lần. Trong FG5, một gương góc, tức một tấm gương gửi ánh sáng trở lại theo đúng đường nó đến, rơi tự do trong một buồng chân không trong khoảng 0,2 s. Một giao thoa kế laser đo quãng rơi của nó theo bước sóng ánh sáng, và một đồng hồ rubidi bấm giờ các vân (@fig:bdg-fg5). Một phép khớp vị trí theo thời gian cho $g$. Dụng cụ lặp lại phép thả nhiều lần, và các nhà chế tạo đã công bố bảng tổng hợp của nó năm 1995 [@niebauer1995]. Bộ dữ liệu `fg5-budget` chứa bảng tổng hợp đó như một bài báo truy cập mở in lại [@rodriguezpujol2005gravity].

::: figure fig:bdg-fg5 {fig=f2-05-fg5 width=0.9}
Sơ đồ đơn giản hóa của một trọng lực kế tuyệt đối FG5, không theo tỉ lệ. Trong thiết bị thật, gương góc thứ hai nằm dưới buồng, thẳng hàng với gương góc đang rơi. Ở trên cùng là một buồng chân không, trong đó một gương góc rơi tự do. Bên dưới, một chùm laser được tách ra. Một phần đi lên tới gương góc đang rơi rồi quay lại, phần kia tới một gương góc thứ hai được giữ yên trên một lò xo dài và mềm. Hai chùm gặp nhau tại một detector đếm các vân, và một đồng hồ rubidi bấm giờ chúng.
:::

## Các số hạng

Các nhà trắc địa nêu các bảng tổng hợp như thế theo microgal, trong đó một microgal là $10^{-8}$ m/s². Bảng nêu chúng theo nm/s², mười nm/s² cho một microgal. Mỗi số hạng là một độ bất định chuẩn.

| Số hạng | $u$ (nm/s²) | Nó là gì |
| --- | --- | --- |
| Áp suất khí dư | 1 | lực cản của khí còn lại trong buồng |
| Chênh lệch nhiệt độ | 1 | các lực khí do chênh lệch nhiệt độ giữa hai phía của buồng |
| Gradient từ trường | 1 | lực từ tác dụng lên xe trượt đang rơi |
| Tĩnh điện | 1 | các lực điện giữa xe trượt và buồng |
| Lực hút của thiết bị | 1 | lực hút do khối lượng của chính dụng cụ |
| Độ thẳng đứng | 1 | độ nghiêng của chùm tia, khi đó nó đo $g$ nhân với côsin của góc nghiêng |
| Biến điệu khe không khí | 6 | thay đổi của đường đi ánh sáng trong không khí bên ngoài buồng |
| Bước sóng laser | 1 | chuẩn chiều dài |
| Sự quay của gương góc | 3 | một gương quay quanh một điểm khác với tâm quang học của nó |
| Hiệu ứng Coriolis | 4 | một chuyển động về phía đông hoặc tây của gương đang rơi |
| Sự giật và nghiêng của sàn | 1 | cú đẩy của phép thả lên sàn |
| Độ dịch pha điện tử | 6 | độ trễ của tín hiệu vân, thay đổi khi các vân nhanh dần |
| Chuẩn tần số | 2 | chuẩn thời gian |
| Các nêm thủy tinh | 3 | các sai số của đường đi trong các cửa sổ và bộ tách chùm |
| Nhiễu xạ | 2 | một chùm không phải sóng phẳng có các vân cách nhau hơn nửa bước sóng một chút |

Mười lăm số hạng là các nguồn độc lập, và kết quả là tổng của chúng trong mô hình của dụng cụ. Theo @eq:bdg-rss, các bình phương cộng lại thành 122 theo đơn vị (nm/s²)², và $u_\mathrm{c} = \qty{11.05}{nm/s^2}$, làm tròn thành 1,1 microgal đã công bố. Đó là $1{,}1 \times 10^{-9}$ của $g$, khoảng một phần tỉ. Tổng thông thường của các số hạng sẽ là 34 nm/s².

## So sánh hai bảng tổng hợp

Trước hết hãy nhìn hình dạng, với hai bảng tổng hợp đặt cạnh nhau trên một thang logarit (@fig:bdg-fg5-phone). Hai số hạng lớn nhất của FG5, mỗi số hạng 6 nm/s², mỗi số hạng chiếm 30 phần trăm phương sai. Tám số hạng 1 nm/s² gộp lại chiếm 7 phần trăm. Không số hạng đơn lẻ nào chiếm ưu thế như $d$ chiếm ưu thế ở chiếc điện thoại. Một bảng tổng hợp như thế là dấu hiệu của một dụng cụ đã được cải thiện qua nhiều thập kỉ. Mỗi lần một số hạng dẫn đầu, các nhà chế tạo đã làm việc với nó cho đến khi nó không còn dẫn đầu nữa.

::: figure fig:bdg-fg5-phone {fig=f2-05-fg5-phone width=1}
Hai bảng tổng hợp trên cùng một thang logarit của thành phần của $g$, tính bằng m/s². (a) Con lắc điện thoại mô phỏng sau khi dùng bút chì: sáu chấm từ $1{,}3 \times 10^{-3}$ đến $1{,}5 \times 10^{-2}$, và $u_\mathrm{c} = \qty{1.9e-2}{m/s^2}$. (b) FG5: mười lăm chấm, xếp chồng ở nơi các số hạng bằng nhau, từ $1 \times 10^{-9}$ đến $6 \times 10^{-9}$, và $u_\mathrm{c} = \qty{1.1e-8}{m/s^2}$. Thang đi từ $10^{-9}$ đến $10^{-1}$ m/s², với một khoảng trống hơn năm bậc giữa hai nhóm.
:::

Sau đó hãy nhìn nội dung. FG5 có một chuẩn chiều dài và một chuẩn thời gian, như chiếc điện thoại có một thước dây và một đồng hồ. Nó có các số hạng của phương pháp: không khí trong buồng, các lực tác dụng lên xe trượt và sự quay của gương góc. Chúng đóng vai trò của biên độ, kích thước của điện thoại và không khí đối với con lắc. Và nó có các số hạng của địa điểm: hiệu ứng Coriolis, sàn và khe không khí.

::: example ex:bdg-ratio (Chiếc điện thoại và FG5)
So sánh độ bất định chuẩn tổng hợp của con lắc điện thoại sau khi dùng bút chì, 0,018651 m/s², với độ bất định chuẩn tổng hợp của FG5. Sau đó so sánh các chuẩn thời gian: đồng hồ điện thoại trong phạm vi $\pm 50$ ppm, và chuẩn tần số của FG5, 2 nm/s².

*Ước lượng.* Một phần 500 so với một phần $10^9$: một tỉ số khoảng hai triệu.

*Giải.* Với $u_\mathrm{c} = \qty{1.105e-8}{m/s^2}$ của FG5, tỉ số là $0{,}018651/1{,}105 \times 10^{-8} = 1{,}7 \times 10^6$. Đồng hồ điện thoại có độ bất định chuẩn tương đối $50 \times 10^{-6}/\sqrt{3} = 2{,}887 \times 10^{-5}$. Vì $g$ tỉ lệ với $1/T^2$, nó cho $2 \times 2{,}887 \times 10^{-5} \times \qty{9.8085}{m/s^2} = \qty{5.66e-4}{m/s^2}$. So với $\qty{2e-9}{m/s^2}$, đó là một tỉ số $2{,}8 \times 10^5$.

*Kiểm tra.* Tỉ số của các đồng hồ nhỏ hơn tỉ số của các bảng tổng hợp: đồng hồ điện thoại là một trong các số hạng tốt hơn của nó. Chiếc điện thoại bị giới hạn bởi đối tượng của nó, khối tâm, còn FG5 bởi phần điện tử và cách lắp đặt của nó.
:::

## Những gì bảng bỏ qua

Bảng tổng hợp đã công bố chỉ bao gồm dụng cụ. Nó không cho các giá trị hiệu chính, và không nói số hạng nào là loại A và số hạng nào là loại B. Địa điểm thêm vào nhiều hơn, và ở mức này mọi hiệu ứng của @fig:bdg-fishbone mà chiếc điện thoại có thể bỏ qua đều quay lại. Thủy triều làm $g$ thay đổi tới khoảng 3 phần $10^7$, cỡ 3000 nm/s², và được loại bỏ bằng một mô hình. Sự đè nén của vỏ Trái Đất do thủy triều đại dương được biết tới 20 đến 50 nm/s² [@rodriguezpujol2005gravity]. Không khí phía trên địa điểm kéo dụng cụ lên: $g$ thay đổi khoảng $-3$ nm/s² cho mỗi hectopascal áp suất không khí. Gia tốc trọng trường giảm khoảng 30 nm/s² cho mỗi xentimét độ cao, nên độ cao của phép đo phải được biết tới vài milimét. Vì vậy, một kết quả đầy đủ tại một địa điểm kém chính xác hơn 11 nm/s². Bảng tổng hợp của một dụng cụ và bảng tổng hợp của một phép đo không phải là một, và một báo cáo phải nói nó đưa ra bảng nào.

::: check chk:bdg-gravimeter
1. Tìm $u_\mathrm{c}$ của FG5 nếu hai số hạng 6 nm/s² được giảm một nửa.
2. Số hạng nào của bảng FG5 đóng vai trò của cấp của thước dây trong bảng tổng hợp của điện thoại?
3. Một trọng lực kế được đặt cao hơn 5 mm so với hồ sơ của nó ghi. Giá trị $g$ của nó lệch khoảng bao nhiêu?
:::
