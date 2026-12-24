---
title: Đồng hồ và hệ quy chiếu
source: content/R1-special-relativity/02-the-two-postulates/02-pst-clocks.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cơn dông ở cách \qty{3.0}{km}, và tia sét đánh xuống vào một thời điểm mà bản tin sau đó cho là 21:14:07. Thời điểm ấy có nghĩa là gì? Không ai đứng cạnh chỗ sét đánh với chiếc đồng hồ đeo tay. Bạn thấy tia chớp ngay sau đó một chút, và nghe tiếng sấm muộn hơn nhiều. Để nói sét đánh lúc nào, vật lí cần có đồng hồ ở những nơi sự việc xảy ra. Mục này nói đồng hồ là gì, và một hệ quy chiếu có thể mang đồng hồ tới khắp nơi như thế nào.

## Đồng hồ là gì

Đồng hồ gồm hai thứ: một cái gì đó lặp lại đều đặn, và một bộ đếm số lần lặp. Con lắc dao động, và bánh răng đếm các dao động. Đồng hồ thạch anh có một âm thoa nhỏ bằng tinh thể thạch anh dao động $32\,768$ lần mỗi giây. Con số ấy là $2^{15}$, nên một chuỗi mười lăm mạch, mỗi mạch chia đôi tần số, biến dao động thành một xung mỗi giây. Xung đẩy kim đồng hồ.

::: example ex:pst-quartz (Đồng hồ thạch anh tốt đến đâu?)
*Bài toán.* Một chiếc đồng hồ thạch anh chạy nhanh \qty{0.5}{s} mỗi ngày. Tinh thể của nó chạy nhanh bao nhiêu phần? Tần số của nó lệch bao nhiêu héc?

*Lời giải.* Một ngày có \qty{86400}{s}. Phần lệch là $0{,}5/86\,400 = 5{,}8 \times 10^{-6}$, khoảng sáu phần triệu. Khi đó tinh thể dao động nhanh hơn $32\,768 \times 5{,}8 \times 10^{-6} = \qty{0.19}{Hz}$.

*Kiểm tra.* Nhà sản xuất đồng hồ thạch anh rẻ tiền hứa sai số khoảng \qty{15}{s} mỗi tháng. Như thế là \qty{0.5}{s} mỗi ngày, nên chiếc đồng hồ này thuộc loại thông thường.
:::

Chính giây cũng được định nghĩa bằng một đồng hồ. Nguyên tử xêsi-133 hấp thụ vi sóng có một tần số rất sắc nét, và định nghĩa cố định tần số ấy là $9\,192\,631\,770$ Hz [@bipm2019]. Đồng hồ xêsi chỉnh một bộ dao động vi sóng theo các nguyên tử và đếm số chu kì của nó. Khi đếm đủ $9\,192\,631\,770$ chu kì, một giây đã trôi qua. Các đồng hồ xêsi tốt nhất khớp nhau tới khoảng một phần $10^{16}$.

Sự lặp lại đều đặn nào cũng được, và chương này cần thêm một loại nữa: đồng hồ ánh sáng. Hai gương đặt đối diện nhau, cách nhau $L$, và một xung ánh sáng nảy qua lại giữa chúng. Mỗi lượt đi và về mất $2L/c$, và một bộ đếm đếm số lượt. Với hai gương cách nhau \qty{0.15}{m}, một lượt đi và về mất $0{,}30/c = \qty{1.0}{ns}$, nên đồng hồ tích tắc một tỉ lần mỗi giây. Không ai làm đồng hồ đeo tay theo cách này. Đồng hồ ánh sáng có ích vì tiên đề thứ hai cho biết chính xác ánh sáng trong nó đi thế nào trong mọi hệ quy chiếu. Ở phần sau của chương, nó cho biết đồng hồ chuyển động chạy nhanh chậm ra sao.

## Hệ quy chiếu gồm thước và đồng hồ

M1, Chương 1, mô tả [[frame-of-reference|hệ quy chiếu]] bằng một vật đứng yên, các trục và một đồng hồ. Trong thuyết tương đối, một đồng hồ là không đủ. Thay vào đó, hãy hình dung một mạng gồm các thanh thước, mỗi thanh dài một mét, ghép vuông góc với nhau để lấp đầy không gian (@fig:pst-lattice). Ở mỗi góc của mạng có một đồng hồ. Mọi thanh thước và đồng hồ đều đứng yên đối với nhau, và cả mạng là hệ quy chiếu.

::: figure fig:pst-lattice {fig=r1-02-lattice width=0.8}
Hệ quy chiếu như một mạng các thanh thước với một đồng hồ ở mỗi góc, theo Taylor và Wheeler [@taylor1992]. Tia lửa điện tại chấm là một sự kiện. Đồng hồ gần nó nhất ghi lại thời điểm trên mặt đồng hồ của chính nó, và vị trí của đồng hồ trong mạng cho tọa độ. Trước hết các đồng hồ phải được chỉnh về cùng một giờ, đó là việc của @sec:pst-synchronising.
:::

Mạng là một ý tưởng, không phải một công trình xây dựng. Thế nhưng nó cho biết phép đo trong một hệ quy chiếu là gì. Khi có điều gì xảy ra, đồng hồ ở chỗ ấy ghi lại nó. Vị trí của đồng hồ trong mạng cho tọa độ, và số chỉ của nó cho thời điểm. Không ai cần gửi tin nhắn hay nhìn thấy gì từ xa. Các bản ghi được gom lại sau, thong thả, và ghép thành một bảng các sự kiện.

## Sự kiện

Vật lí trong một hệ quy chiếu là danh sách những điều xảy ra ở một nơi vào một lúc. Tia lửa điện, sự phân rã của một muon và tiếng tích tắc của đồng hồ là những điều như thế. Mỗi điều ấy là một sự kiện. Trong một hệ quy chiếu, sự kiện có bốn tọa độ, vị trí $x, y, z$ và thời điểm $t$. Lần lóe sáng của ngọn đèn trong @fig:pst-opening là một sự kiện, và lúc ánh sáng của nó tới mỗi cửa cũng vậy. Chương 1 đã dùng sự kiện khi biến đổi tọa độ $(x, t)$ thành $(x', t')$ (@fig:gal-frames).

Hai sự kiện ở cùng một nơi, như hai tiếng tích tắc của một đồng hồ, dễ so sánh. Một đồng hồ đọc cả hai. Hai sự kiện ở hai nơi khác nhau thì khó hơn, vì thời điểm của chúng lấy từ hai đồng hồ. Hai đồng hồ ấy có khớp nhau không là toàn bộ câu hỏi của mục sau.

## Ghi lại không phải là nhìn thấy

Thời điểm của một sự kiện trong một hệ quy chiếu là số chỉ của đồng hồ ở cạnh nó. Đó không phải là lúc mà ai đó ở xa nhìn thấy nó. Ánh sáng mang tin tức đi, và ánh sáng cần thời gian.

::: example ex:pst-seeing (Hai chớp sáng thấy cùng lúc)
*Bài toán.* Bạn đứng ở gốc của một hệ quy chiếu. Một chớp sáng cách bạn \qty{300}{m} và một chớp sáng cách bạn \qty{3.0}{km} tới mắt bạn cùng một lúc. Chúng có xảy ra cùng lúc không? Nếu không, chớp nào xảy ra trước, và trước bao lâu? Còn tiếng sấm của chớp ở xa, với tốc độ \qty{343}{m/s}, thì sao?

*Lời giải.* Ánh sáng đi \qty{300}{m} mất $300/c = \qty{1.0}{\micro s}$ và đi \qty{3.0}{km} mất \qty{10.0}{\micro s}. Bạn thấy cả hai cùng lúc, nên chớp ở xa xảy ra trước chớp ở gần $10{,}0 - 1{,}0 = \qty{9.0}{\micro s}$. Đồng hồ ở cạnh mỗi chớp ghi lại trực tiếp điều đó. Tiếng sấm của chớp ở xa mất $3000/343 = \qty{8.7}{s}$ để tới chỗ bạn.

*Kiểm tra.* Quy tắc đếm số giây tới khi nghe tiếng sấm dùng được vì ánh sáng tới gần như tức thì. Trong \qty{8.7}{s}, ánh sáng đi được $2{,}6 \times 10^{9}$ m, hơn sáu lần khoảng cách tới Mặt Trăng.
:::

Trong thuyết tương đối, người quan sát là cả mạng đồng hồ, không phải một đôi mắt. Giả sử một người quan sát thấy hai sự kiện xảy ra cùng lúc. Trong cuốn sách này, điều đó có nghĩa là các đồng hồ ở cạnh hai sự kiện cho cùng một số chỉ. Độ trễ của việc nhìn thấy đã được loại bỏ. Các hiệu ứng của những mục sau không phải là độ trễ của việc nhìn thấy. Chúng vẫn còn sau mọi hiệu chỉnh như thế.

::: check chk:pst-clocks
1. Mỗi lần con lắc của đồng hồ đi từ bên này sang bên kia mất một giây, nên chu kì của nó là \qty{2.0}{s}. Con lắc dài bao nhiêu, với $g = \const{g}$?
2. Trong một giờ, đồng hồ xêsi đếm được bao nhiêu chu kì?
3. Hai gương cách nhau \qty{1.5}{m} tạo thành một đồng hồ ánh sáng. Một lượt đi và về mất bao lâu, và đồng hồ tích tắc bao nhiêu lần mỗi giây?
4. Mặt Trời ở cách \qty{1.496e11}{m}. Một vụ bùng nổ trên Mặt Trời được thấy trên Trái Đất lúc 12:00:00. Trong hệ quy chiếu của Trái Đất, nó xảy ra lúc mấy giờ?
:::
