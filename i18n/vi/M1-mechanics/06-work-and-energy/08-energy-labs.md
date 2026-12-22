---
title: "Thí nghiệm: dây bungee bằng dây chun và xung va chạm"
source: content/M1-mechanics/06-work-and-energy/08-energy-labs.md
source_hash: "7aaf0f47"
translator: agent:m1ch06
reviewed_by: ""
---

Hai bài thí nghiệm kiểm tra phép cân bằng năng lượng của chương này. Bài thứ nhất là một thí nghiệm ở nhà: bạn đo lực của một chuỗi dây chun, tính công mà chuỗi dây có thể tích trữ, và dự đoán một cái chai rơi xuống kéo giãn chuỗi dây bao xa. Bài thứ hai là một thí nghiệm với số liệu: bạn lấy gia tốc của một ô tô trong một thử nghiệm va chạm và theo dõi động năng của nó đi vào sự biến dạng của xe.

::: lab lab:rubber-band-bungee (Dây bungee bằng dây chun) {kind=home kit=kitchen}
*Mục tiêu.* Đo đường cong lực theo độ giãn của một chuỗi dây chun. Dùng diện tích dưới đường cong để dự đoán điểm thấp nhất của một cái chai rơi trên chuỗi dây, rồi so sánh dự đoán với video quay cú rơi.

*Dụng cụ.* Từ năm đến tám dây chun giống nhau, một cân nhà bếp chia đến 1 g, một cây thước hoặc một thước dây, dây buộc và băng dính. Hai chai đậy kín: một chai đầy \qty{1.5}{L} và một chai nhỏ \qty{0.33}{L}. Một điện thoại quay được từ 60 khung hình mỗi giây trở lên.

::: safety
Một dây chun đang bị kéo giãn có thể đứt và bật vào mắt. Hãy giữ mặt tránh xa phương của dây chun đang giãn, và đeo kính nếu bạn có. Buộc đầu trên của chuỗi dây vào một vật không thể đổ, như tay nắm của một cánh cửa đang đóng, hay một cán chổi gác ngang trên hai chiếc ghế nặng. Đặt một cái gối hay một chiếc khăn gấp lại ở chỗ chai rơi xuống. Giữ chân và mọi đồ dễ vỡ ra khỏi khoảng không bên dưới chai. Kiểm tra từng vòng dây và từng nút buộc trước mỗi lần thả.
:::

*Phương pháp, phần đo lực.* Móc các dây chun thành một chuỗi và treo chuỗi vào điểm cố định. Đặt cân lên một chồng sách mỏng. Buộc chai lớn vào đầu dưới của chuỗi và đặt chai đứng trên cân, sao cho chuỗi dây thẳng nhưng chưa bị kéo giãn. Đọc số chỉ của cân, $m_0$, và đánh dấu chiều dài $L_0$ của chuỗi. Bây giờ hạ cân và chai xuống từng bước \qty{1}{cm}: rút bớt sách khỏi chồng sách dưới cân. Chuỗi dây giãn ra một đoạn $s$, bằng độ hạ của cân. Khi đó chuỗi dây đỡ một phần trọng lượng, và cân chỉ số nhỏ hơn, $m_s$. Lực của chuỗi dây là $F = (m_0 - m_s)\,g$. Làm tiếp cho đến khi cân chỉ khoảng không. @fig:bungee-force-curve cho thấy cách bố trí và dạng đường cong mà bạn sẽ thu được.

::: figure fig:bungee-force-curve {fig=m1-06-bungee-force-curve width=1}
(a) Phép đo lực: chuỗi dây chun giữ chai lớn, chai đứng trên cân nhà bếp. Khi rút bớt sách dưới cân, chai hạ xuống, chuỗi dây giãn ra một đoạn $s$, và số chỉ của cân giảm đi $F/g$. (b) Dạng thường gặp của đường cong lực theo độ giãn của dây chun: lúc đầu dốc, sau đó thỏai hơn, rồi lại dốc. Đường cong này là hình vẽ phác, không phải số đo. Các hình thang cho thấy cách cộng diện tích từ các điểm đo của bạn.
:::

*Phân tích.* Vẽ đồ thị $F$ theo $s$ với các vạch sai số: khoảng \qty{2}{mm} cho $s$, do thước. Với $F$, sai số là bước chia của cân nhân với $g$, cộng thêm độ trôi của số đọc. Công mà chuỗi dây tích trữ khi giãn đến $s$ là diện tích dưới đường cong, theo @eq:work-one-dimension. Hãy cộng diện tích theo quy tắc hình thang: $A(s_n) = \sum_{j=1}^{n} \tfrac12 (F_{j-1} + F_j)(s_j - s_{j-1})$. Sau đó cân chai nhỏ, khối lượng $m$. Giữ chai tại điểm cố định, với chuỗi dây chùng buộc vào chai, rồi thả cho chai rơi. Chai rơi tự do qua đoạn $L_0$ rồi kéo giãn chuỗi dây. Ở điểm thấp nhất, chai lại đứng yên, nên phép cân bằng năng lượng cho
$$ mg\,(L_0 + s_\text{max}) = A(s_\text{max}) . $$
@fig:bungee-energy-prediction cho thấy cách đọc $s_\text{max}$ từ bảng số liệu của bạn: đó là chỗ đường cong $A(s)$ gặp đường thẳng $mg(L_0 + s)$.

::: figure fig:bungee-energy-prediction {fig=m1-06-bungee-energy-prediction width=0.8}
Hình vẽ phác phép cân bằng năng lượng của cú rơi. Đường cong là năng lượng $A(s)$ mà chuỗi dây tích trữ, lấy từ diện tích dưới đường cong lực. Đường thẳng là thế năng $mg(L_0 + s)$ mà chai đã mất sau khi rơi qua đoạn $L_0 + s$. Điểm thấp nhất là chỗ hai đường gặp nhau. Dải tô màu cho thấy độ bất định của $A$ làm dịch chuyển dự đoán như thế nào.
:::

*So sánh.* Dán một cây thước, hoặc một dải giấy có vạch chia từng xentimét, lên tường phía sau chuỗi dây. Quay năm lần thả, và đọc điểm thấp nhất trong mỗi video theo từng khung hình. So sánh giá trị trung bình với dự đoán của bạn. Để tìm độ bất định của dự đoán, hãy đọc lại $s_\text{max}$ với diện tích thay đổi một lượng bằng độ bất định của nó, như dải tô màu trên @fig:bungee-energy-prediction. Một chuỗi dây tốt cho kết quả khớp đến khoảng một xentimét. Nếu chai dừng lại phía trên điểm dự đoán, có thể dây chun cứng hơn khi bị kéo giãn nhanh so với trong phép đo chậm của bạn. Để kiểm tra điều này, hãy đo lực khi bạn kéo giãn chuỗi dây thật nhanh và khi bạn để nó co lại thật chậm. Nếu mỗi lần chai nảy lên thấp hơn, thì dây chun đã chuyển một phần năng lượng thành nội năng.
:::

::: lab lab:crash-pulse (Năng lượng của một vụ va chạm) {kind=data data=nhtsa-crash-pulse}
*Mục tiêu.* Từ gia tốc của một ô tô trong một [thử nghiệm va chạm]{.idx}, tìm tốc độ và quãng đường biến dạng của xe trong lúc va chạm, rồi theo dõi động năng \qty{216}{kJ} của xe.

*Số liệu.* Số liệu lấy từ thử nghiệm 10146 trong cơ sở dữ liệu thử nghiệm va chạm xe của [Cục Quản lí An toàn Giao thông Đường cao tốc Quốc gia]{.idx} Hoa Kỳ [@nhtsa10146]. Trong thử nghiệm này, một chiếc Toyota Camry đời 2018 nặng \qty{1719}{kg} lao vào một bức tường chắn bằng bê tông cứng với tốc độ \qty{57.09}{km/h}, tức \qty{15.86}{m/s}. Bốn gia tốc kế đặt trên thanh ngang dưới ghế sau ghi lại gia tốc của khoang xe theo chiều dọc xe, 10 000 lần mỗi giây. Tệp `data/M1/nhtsa-crash-pulse/extract/pulse.csv` cho bốn tín hiệu, tính bằng m/s², sau bộ lọc chuẩn của thử nghiệm va chạm (CFC 60). Tệp có bước \qty{1}{ms}, từ \qty{10}{ms} trước lúc va chạm đến \qty{200}{ms} sau đó. Sau thử nghiệm, đầu xe ngắn đi \qty{0.518}{m}.

*Phương pháp.* (1) Vẽ đồ thị bốn tín hiệu theo thời gian, như trên @fig:crash-pulse. Tại mỗi thời điểm, lấy giá trị trung bình và độ lệch chuẩn của chúng. (2) Lấy tích phân gia tốc trung bình theo quy tắc hình thang để có tốc độ, $v(t) = v_0 + \int_{t_0}^{t} a\,\mathrm{d}t'$, với $v_0 = \qty{15.86}{m/s}$. (3) Lấy tích phân tốc độ để có quãng đường $x(t)$ mà khoang xe đi được sau lúc va chạm. (4) Vẽ đồ thị lực của tường chắn, $F = -Ma$, theo $x$, và tìm diện tích dưới đồ thị cho đến giá trị lớn nhất của $x$. (5) Lặp lại các bước (2) đến (4) cho riêng từng tín hiệu, để tìm độ phân tán của các kết quả.

::: figure fig:crash-pulse {fig=m1-06-crash-pulse width=1}
Gia tốc của khoang xe một chiếc Toyota Camry đời 2018 trong một vụ va chạm trực diện toàn phần vào tường chắn cứng ở \qty{57.09}{km/h}, thử nghiệm 10146 của NHTSA [@nhtsa10146]. Đường cong là giá trị trung bình của bốn gia tốc kế dưới ghế sau, và dải tô màu rộng một độ lệch chuẩn của bốn tín hiệu về mỗi phía. Xung kéo dài khoảng \qty{0.1}{s} và đạt đỉnh khoảng 42 g.
:::

*Phân tích.* Tốc độ giảm về không sau lúc va chạm \qty{74}{ms}, như @fig:crash-v-and-x cho thấy. Lúc đó khoang xe đã đi được $x_\text{max} = \qty{0.74}{m}$ về phía tường chắn. Bốn tín hiệu cho $x_\text{max}$ từ \qty{0.733}{m} đến \qty{0.750}{m}, nên $x_\text{max} = 0{,}74 \pm 0{,}01\,\mathrm{m}$. Sau đó xe lùi ra khỏi tường chắn với tốc độ khoảng \qty{2.4}{m/s}. Lực trung bình trong quá trình biến dạng vào khoảng $\qty{216}{kJ}/\qty{0.74}{m} = \qty{290}{kN}$, gấp 17 lần trọng lượng của xe.

::: figure fig:crash-v-and-x {fig=m1-06-crash-v-and-x width=1}
(a) Tốc độ của khoang xe, lấy từ tích phân của gia tốc trung bình trên @fig:crash-pulse. Tốc độ giảm từ \qty{15.86}{m/s} về không trong \qty{74}{ms}, rồi xe lùi lại với tốc độ khoảng \qty{2.4}{m/s}. (b) Quãng đường mà khoang xe đi được sau lúc va chạm. Quãng đường đạt cực đại \qty{0.74}{m} khi tốc độ bằng không. Dải tô màu là độ phân tán của bốn tín hiệu.
:::

*So sánh.* Theo định lí động năng, diện tích dưới $F(x)$ cho đến $x_\text{max}$ phải bằng $\tfrac12 Mv_0^2 = \tfrac12 \times 1719 \times 15{,}86^2\,\mathrm{J} = \qty{216}{kJ}$. Hai con số của bạn phải khớp nhau với sai lệch dưới 0,1 phần trăm, như trên @fig:crash-energy. Điều đó kiểm tra các phép tích phân của bạn, không kiểm tra vật lí. Vật lí nằm ở chỗ năng lượng đi đâu. Xe lùi lại với tốc độ khoảng \qty{2.4}{m/s}, mang $\tfrac12 \times 1719 \times 2{,}4^2\,\mathrm{J} = \qty{5}{kJ}$, khoảng 2 phần trăm năng lượng. Đầu xe bật lại một phần độ biến dạng: hãy so sánh $x_\text{max}$ với \qty{0.518}{m} đo được sau thử nghiệm. Gần như toàn bộ phần còn lại, khoảng 98 phần trăm, ở lại trong xe dưới dạng nội năng của phần thép bị uốn cong và nóng lên. Một vùng hấp thụ va chạm tốt hấp thụ năng lượng trên một quãng đường dài, để lực và gia tốc của khoang xe vẫn nhỏ. Vì sao $x_\text{max}$ lớn hơn độ biến dạng mà người làm thử nghiệm đo được ở đầu xe, và phần nào của hiệu số này là do đầu xe bật lại?

::: figure fig:crash-energy {fig=m1-06-crash-energy width=1}
(a) Giản đồ lực của xe trong lúc va chạm: lực $\mathbf{F}$ của tường chắn, trọng lượng $\mathbf{F}_g$ và phản lực pháp tuyến $\mathbf{F}_N$ của mặt sàn. (b) Lực của tường chắn, $F = -Ma$, theo quãng đường mà khoang xe đi được. Diện tích tô màu cho đến quãng đường lớn nhất bằng \qty{216}{kJ}, đúng bằng động năng $\tfrac12 Mv_0^2$ trước va chạm. Phần đường cong ứng với lúc xe lùi lại trả về vài phần trăm của năng lượng đó.
:::
:::
