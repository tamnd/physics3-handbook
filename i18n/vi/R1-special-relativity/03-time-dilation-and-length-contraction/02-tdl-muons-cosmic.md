---
title: Muon từ bầu trời
source: content/R1-special-relativity/03-time-dilation-and-length-contraction/02-tdl-muons-cosmic.md
source_hash: "8d98eaad"
translator: agent
reviewed_by: ""
---

Muốn kiểm chứng một quy tắc về đồng hồ, ta cần một đồng hồ chạy nhanh, mà không đồng hồ nào trong phòng thí nghiệm chuyển động gần bằng tốc độ ánh sáng. Tự nhiên cung cấp sẵn một đồng hồ như thế. Mỗi muon mang theo một đồng hồ của riêng nó, vì nó phân rã với một tốc độ không đổi. Mục này đọc đồng hồ ấy ở các muon rơi xuống xuyên qua không khí.

## Muon là một đồng hồ

Một muon riêng lẻ không phân rã ở một tuổi định sẵn. Trong mỗi micrô giây, nó có cùng một xác suất phân rã, dù nó đã bao nhiêu tuổi, giống như một hạt nhân phóng xạ. Bắt đầu với $N_0$ muon đứng yên. Sau thời gian $t$, số muon còn lại là

$$
N = N_0\, e^{-t/\tau} ,
$$ {#eq:tdl-decay}

tức định luật phân rã của E1 và math3:N1. Hằng số $\tau$ là thời gian sống trung bình, khoảng thời gian trung bình mà một muon sống được. Với muon, $\tau_\mu = \qty{2.197}{\micro s}$ [@navas2024]. Sau một thời gian sống trung bình, phần còn lại là $1/e = 0{,}37$. Sau năm lần thời gian đó, phần còn lại chưa tới 1 phần trăm.

Bây giờ cho các muon bay với tốc độ $v$. Trong thời gian $t$ của mặt đất, theo @eq:tdl-dilation, đồng hồ của chính mỗi muon chỉ nhích thêm $t/\gamma$. Xác suất phân rã của muon phụ thuộc vào tuổi của chính nó, nên định luật phân rã vẫn đúng nếu thay $t$ bằng $t/\gamma$:

$$
N = N_0\, e^{-t/(\gamma\tau)} .
$$ {#eq:tdl-decay-moving}

::: definition def:tdl-mean-life (Thời gian sống trung bình của hạt chuyển động)
Cho một hạt có thời gian sống trung bình $\tau$ khi đứng yên. Trong một hệ quy chiếu mà hạt chuyển động với tốc độ $v$, thời gian sống trung bình của nó là $\gamma\tau$. Đó là **thời gian sống trung bình của hạt chuyển động**. Một chùm hạt như vậy phân rã theo @eq:tdl-decay-moving.
:::

Ở tốc độ $0{,}995c$ thì $\gamma = 10{,}0$, và đối với mặt đất một muon sống trung bình \qty{22}{\micro s}. Trong thời gian đó nó đi được \qty{6.6}{km}, gấp mười lần quãng \qty{660}{m} ở @fig:tdl-opening. Một cú rơi \qty{15}{km} với tốc độ $0{,}995c$ kéo dài \qty{50.3}{\micro s}. Nếu không có sự giãn thời gian, phần sống sót sau cú rơi chỉ là $e^{-50{,}3/2{,}197} = 1{,}1 \times 10^{-10}$. Có sự giãn thời gian thì phần đó là $e^{-50{,}3/22{,}0} = 0{,}10$.

## Rossi và Hall, 1941

Phép thử đầu tiên diễn ra trước cả khi muon có tên gọi. Năm 1941, Bruno Rossi và David Hall đếm các "mesotron" của tia vũ trụ ở hai trạm tại Colorado [@rossi1941]. Một trạm ở Denver, cao \qty{1616}{m} so với mực nước biển, trạm kia ở hồ Echo, cao \qty{3240}{m}. Giữa hai trạm, các muon đi qua một lớp không khí. Không khí chặn lại một số muon do va chạm, và trên đường đi sự phân rã làm mất thêm một số khác.

Để tách hai sự mất mát này, Rossi và Hall đặt một tấm sắt lên trên các ống đếm ở hồ Echo. Qua va chạm, tấm sắt làm muon chậm lại đúng bằng lớp không khí giữa hai trạm. Thế nhưng một muon đi qua tấm sắt chỉ trong khoảng một nanô giây, quá ngắn để kịp phân rã. Nếu muon không phân rã, Denver sẽ đếm được nhiều muon bằng hồ Echo dưới tấm sắt. Denver đếm được ít hơn, và các muon bị thiếu đã phân rã trên đường bay.

Hai ông phân loại các muon theo quãng chạy của chúng trong chì, đại lượng cho biết động lượng của chúng. Các muon chậm hơn phân rã trên đường bay nhanh gấp chừng ba lần các muon nhanh hơn. Sự giãn thời gian dự đoán đúng như vậy, vì muon chậm hơn có $\gamma$ nhỏ hơn. Từ động lượng, hai ông tìm ra thời gian sống trung bình khi đứng yên là \qty{2.4}{\micro s}, với sai số \qty{0.3}{\micro s}. Về sau, các muon bị chặn lại trong một khối vật chất cho thời gian sống chừng \qty{2.2}{\micro s}, đo trực tiếp bằng một đồng hồ đứng yên.

## Frisch và Smith trên núi Washington

Năm 1963, David Frisch và James Smith ở MIT làm phép thử này rõ ràng tới mức họ quay thành phim cho sinh viên xem [@frisch1963]. Họ mang một máy dò (@fig:tdl-fs-setup) lên đỉnh núi Washington ở New Hampshire, rồi xuống bờ biển ở Cambridge, Massachusetts. Độ chênh cao giữa hai nơi là \qty{1907}{m}.

::: figure fig:tdl-fs-setup {fig=r1-03-fs-setup width=1}
Máy dò của Frisch và Smith [@frisch1963]. (a) Một khối nhựa nhấp nháy nằm dưới một lớp sắt. Một muon đi qua lớp sắt mà chỉ còn ít năng lượng sẽ dừng lại trong khối nhựa và tạo ra một chớp sáng. Khi nó phân rã, electron tạo ra chớp sáng thứ hai. (b) Khoảng thời gian giữa hai chớp sáng, trên một dao động ký. Chỉ những sự kiện có đủ cả hai chớp sáng, cách nhau vài micrô giây, mới được tính là muon. Trên đỉnh núi lớp sắt dày \qty{2.5}{ft}, còn ở mực nước biển là \qty{1.5}{ft}.
:::

Máy dò chỉ đếm những muon dừng lại bên trong một khối nhựa (@fig:tdl-fs-setup). Lớp sắt phía trên khối nhựa làm muon chậm lại. Một muon dừng được trong khối nhựa thì khi tới lớp sắt phải có tốc độ nằm trong một dải hẹp. Trên đỉnh núi, dải đó là từ $0{,}9950c$ đến $0{,}9954c$. Ở mực nước biển lớp sắt mỏng hơn, đúng bằng lượng vật chất trong \qty{1907}{m} không khí. Một muon thuộc cùng dải tốc độ ấy trên đỉnh núi đã mất đủ năng lượng trong không khí để dừng lại trong khối nhựa ở mực nước biển. Vì thế hai nơi đếm cùng một loại muon.

Mỗi muon bị dừng tạo ra một chớp sáng trong khối nhựa, và vài micrô giây sau sự phân rã của nó tạo ra chớp sáng thứ hai. Khoảng thời gian giữa hai chớp sáng cho đường cong phân rã của muon đứng yên, với thời gian sống trung bình \qty{2.2}{\micro s}. Đường cong này cho thấy các số đếm đúng là muon chứ không phải hạt khác.

Các số đếm được ghi theo từng lần đo dài một giờ, như ở @fig:tdl-fs-counts. Trên đỉnh núi, sáu lần đo cho 568; 554; 582; 527; 588 và 559 lần đếm, trung bình $563 \pm 10$ mỗi giờ. Ở Cambridge, năm lần đo cho 412; 403; 436; 395 và 393, trung bình $408 \pm 9$. Mỗi sai số là độ tản mát sinh ra từ chính việc đếm: $\sqrt{N}$ với $N$ là tổng số lần đếm, chia cho số lần đo.

::: figure fig:tdl-fs-counts {fig=r1-03-fs-counts width=1}
Số đếm của Frisch và Smith, theo từng lần đo dài một giờ [@frisch1963]. Các chấm: những lần đo trên núi Washington (bên trái) và ở Cambridge (bên phải), với thanh sai số $\sqrt{N}$. Các đường liền: giá trị trung bình ở mỗi nơi. Đường nét đứt gần đáy là số đếm dự kiến ở mực nước biển nếu muon chuyển động chỉ sống \qty{2.2}{\micro s}, chừng 30 mỗi giờ.
:::

::: example ex:tdl-fs (Các muon có $\gamma = 9$ rơi qua \qty{1907}{m})
*Bài toán.* Các muon có $\gamma = 9$ rơi \qty{1907}{m} từ đỉnh núi xuống mực nước biển. Trên đỉnh núi, mỗi giờ có 563 muon tới. Có bao nhiêu muon tới được mực nước biển, khi có và khi không có sự giãn thời gian? Lấy $\tau_\mu = \qty{2.197}{\micro s}$.

*Lời giải.* Từ $\gamma = 9$ suy ra $\beta = \sqrt{1 - 1/81} = 0{,}99381$. Đối với mặt đất, cú rơi kéo dài

$$
t = \frac{1907}{0.99381 \times 2.998 \times 10^8} = \qty{6.40}{\micro s} .
$$

Không có sự giãn thời gian thì phần sống sót là $e^{-6{,}40/2{,}197} = 0{,}054$, và mỗi giờ có $563 \times 0{,}054 = 31$ muon tới mực nước biển. Có sự giãn thời gian thì đồng hồ của mỗi muon chỉ nhích thêm $6{,}40/9 = \qty{0.711}{\micro s}$. Phần sống sót là $e^{-0{,}711/2{,}197} = 0{,}723$, và có 407 muon tới nơi.

*Kiểm tra.* Frisch và Smith đếm được $408 \pm 9$ muon mỗi giờ ở mực nước biển. Số đếm khi không có sự giãn thời gian sai tới 13 lần.
:::

Chỉ cần so sánh như vậy là đủ để trả lời câu hỏi. Không có sự giãn thời gian thì mỗi giờ chỉ chừng 30 muon tới được bờ biển, trong khi máy dò đếm được chừng 408. Sau đó Frisch và Smith tính hệ số $\gamma$ từ số liệu của mình. Trong mỗi lần đo có một số lần đếm đến từ các hạt khác, chừng 13 mỗi giờ trên đỉnh núi và 11 ở mực nước biển. Bỏ các lần đếm này đi, phần muon sống sót sau cú rơi là

$$
\frac{408 - 11}{563 - 13} = \frac{397}{550} = 0.722 \pm 0.021 .
$$

Với thời gian sống trung bình \qty{2.211}{\micro s} được biết vào năm 1963, phương trình $e^{-1907/(\gamma \beta c \tau)} = 0{,}722$ cho $\gamma = 8{,}8 \pm 0{,}8$. Dải tốc độ cho $\gamma = 10$ ở đỉnh núi. Thế nhưng mỗi muon mất năng lượng trên đường xuống, và tới mực nước biển $\gamma$ của nó giảm còn chừng 7. Frisch và Smith lấy trung bình trên cả quãng đường và dự đoán $8{,}4 \pm 2$. Trong phạm vi sai số, các đồng hồ đo được đã chạy chậm đúng như hệ số dự đoán. @fig:tdl-survival theo dõi hai dự đoán trên suốt chiều cao của ngọn núi.

::: figure fig:tdl-survival {fig=r1-03-survival width=1 interactive=tdl-muon-fall}
Phần muon còn lại sau khi rơi từ độ cao \qty{1907}{m}, theo độ cao so với mực nước biển, với $\gamma = 9$. Đường liền dùng thời gian sống trung bình $\gamma\tau_\mu$ của @eq:tdl-decay-moving, còn đường nét đứt dùng thời gian sống $\tau_\mu$ khi đứng yên. Ở mực nước biển, đường thứ nhất còn lại 72 phần trăm, đường thứ hai còn 5 phần trăm. Chấm tròn là phần còn lại mà Frisch và Smith đo được.
:::

## Một dải năng lượng rộng

Bằng lớp sắt và khối nhựa, Frisch và Smith chọn ra một dải tốc độ hẹp. Các muon thật tới với năng lượng trải rộng, từ dưới \qty{1}{GeV} tới hơn hẳn \qty{100}{GeV}. Một máy dò không có lớp sắt đếm tất cả chúng. Các muon chậm phân rã sớm, còn các muon nhanh sống sót qua cú rơi dài nhiều kilômét. Vì thế số đếm của một ống đếm đơn giản trên núi và một ống đếm dưới chân núi chênh nhau ít hơn nhiều so với 13 lần. Chúng cũng chênh nhau vì không khí chặn lại những muon chậm nhất. Muốn dự đoán tỉ số của chúng, hãy cộng @eq:tdl-decay-moving trên cả phổ năng lượng, có tính đến sự mất năng lượng trong không khí. Bài thực hành của chương này làm việc đó, với một máy dò đặt trên mái một tòa nhà cao và trên bãi đất trống dưới chân tòa nhà (@sec:tdl-muon-lab).

::: check chk:tdl-muons
1. Sau \qty{4.4}{\micro s}, phần muon đứng yên còn lại là bao nhiêu?
2. Các muon bay với $\gamma = 5$. Đối với mặt đất, thời gian sống trung bình của chúng là bao nhiêu, và trong thời gian đó chúng đi được trung bình bao xa?
3. Vì sao Frisch và Smith đặt lớp sắt mỏng hơn lên máy dò ở mực nước biển?
4. Trong @ex:tdl-fs, nếu thời gian sống trung bình khi đứng yên là \qty{1.1}{\micro s} thì số đếm ở mực nước biển là bao nhiêu, khi có sự giãn thời gian?
:::
