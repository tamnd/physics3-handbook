---
title: "Thực hành: một chiếc ô tô đồ chơi trong video"
source: content/S14-motion-and-newtons-laws/02-position-and-velocity/06-vel-tracker-lab.md
source_hash: "b2fa5903"
translator: agent
reviewed_by: ""
---

Trong bài thực hành này, bạn đo vận tốc của một chiếc ô tô đồ chơi từ một video. Một điện thoại quay chiếc xe khi nó lăn qua một cây thước mét. Chương trình miễn phí Tracker, của dự án Open Source Physics, cho xem video từng khung hình một, và bạn bấm chuột vào chiếc xe trong mỗi khung hình mà bạn chọn. Tracker biến mỗi cú bấm thành một vị trí và một thời gian. Một đường thẳng qua các điểm cho vận tốc là độ dốc của nó, và độ phân tán của các điểm quanh đường thẳng cho độ bất định của vận tốc.

## Bài thực hành

::: lab lab:vel-toy-car (Vận tốc của một chiếc ô tô đồ chơi từ một video) {kind=home kit=phone}
*Mục tiêu.* Quay một chiếc ô tô đồ chơi chuyển động với tốc độ đều, tìm vị trí của nó tại mười một thời điểm trong Tracker, và tìm vận tốc của nó cùng một độ bất định từ độ dốc của đồ thị vị trí - thời gian.

*Dụng cụ.* Một chiếc ô tô đồ chơi chạy pin với tốc độ đều, hoặc một chiếc ô tô đồ chơi có bánh xe quay tự do mà bạn đẩy nhẹ. Một điện thoại hoặc một máy tính bảng quay được 30 hoặc 60 khung hình mỗi giây, đặt trên một chồng sách hoặc một giá ba chân nhỏ. Một cây thước mét. Băng dính giấy. Một máy tính có Tracker. Một sàn nhà nhẵn với ít nhất \qty{2}{m} chỗ trống.

*Lắp đặt.* @fig:vel-lab-setup cho thấy cách lắp đặt. Hãy dán cây thước mét xuống sàn, và dùng băng dính đánh dấu một đường thẳng bên cạnh nó, dọc theo đó chiếc xe sẽ lăn. Hãy đặt điện thoại lên chồng sách, cách đường thẳng khoảng \qty{1.5}{m}, ở độ cao của chiếc xe, sao cho nó nhìn vuông góc với đường thẳng. Hãy kiểm tra trên màn hình rằng cả cây thước mét nằm trong khung hình. Cây thước phải ở cùng khoảng cách tới điện thoại như chiếc xe, vì một vật ở gần hơn trông lớn hơn trong video.

::: figure fig:vel-lab-setup {fig=s14-02-lab-setup width=1}
Cách lắp đặt của bài thực hành, nhìn từ trên xuống (không theo tỉ lệ). Chiếc xe lăn dọc theo một đường dán băng dính bên cạnh một cây thước mét trên sàn. Một điện thoại trên một chồng sách quay chiếc xe, nhìn vuông góc với đường đi của nó.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán của bạn: đồ thị vị trí - thời gian sẽ trông như thế nào, và chiếc xe sẽ chuyển động nhanh khoảng bao nhiêu?
2. Hãy bắt đầu quay video. Hãy cho chiếc xe chạy từ khoảng \qty{0.5}{m} trước khung hình, để nó đã có tốc độ đều khi đi vào. Hãy dừng quay sau khi chiếc xe đã ra khỏi khung hình. Hãy quay ba lần chạy.
3. Hãy mở video tốt nhất trong Tracker. Hãy đặt bước nhảy sao cho Tracker hiện cứ sáu khung hình một lần: ở 30 khung hình mỗi giây, cách này cho một khung hình sau mỗi \qty{0.2}{s}.
4. Hãy đặt tỉ lệ bằng thước hiệu chuẩn của Tracker: kéo hai đầu của nó tới hai đầu của cây thước mét, và nhập độ dài của nó là \qty{1.000}{m}. Hãy đặt gốc của hệ trục ở vạch số không của cây thước mét, với trục $x$ dọc theo cây thước và chiều dương theo chiều chuyển động của chiếc xe (@fig:vel-tracker-screen).
5. Hãy tạo một vệt chất điểm (point mass). Trong mỗi khung hình, giữ phím Shift và bấm chuột vào đầu xe, ở cùng một chỗ mỗi lần. Tracker cho một bảng $t$ và $x$. Hãy cho mỗi vị trí một độ bất định \qty{0.01}{m}, là khoảng mà cú bấm của bạn có thể trượt khỏi đầu của một chiếc xe bị nhòe.
6. Hãy vẽ đồ thị vị trí - thời gian với các thanh sai số, trên giấy hoặc trong công cụ dữ liệu của Tracker. Hãy kẻ một đường thẳng qua các thanh sai số, hoặc khớp một đường xu hướng, và tìm độ dốc của nó.
7. Hãy kẻ đường dốc nhất và đường ít dốc nhất vẫn còn đi qua tất cả các thanh sai số, và tìm độ dốc của chúng. Một nửa hiệu của chúng là độ bất định của vận tốc.

::: figure fig:vel-tracker-screen {fig=s14-02-tracker-screen width=1}
Hình vẽ phác màn hình của Tracker. Video cho thấy chiếc xe bên cạnh cây thước mét. Thước hiệu chuẩn nằm dọc theo cây thước mét và cho tỉ lệ, và hệ trục đặt gốc ở vạch số không của cây thước, với $x$ hướng sang phải. Các dấu chỉ đầu xe trong cứ sáu khung hình một lần, và bảng bên cạnh video liệt kê $t$ và $x$.
:::

::: safety
Hãy làm việc trên một sàn có chỗ trống xung quanh, tránh xa cầu thang, cửa ra vào và những chỗ người ta đi lại. Hãy giữ dây cáp của điện thoại và máy tính ra khỏi đường chạy. Đừng nằm trên sàn ngang qua một lối cửa để quay. Hãy nhặt chiếc xe sau mỗi lần chạy, để không ai vấp vào hoặc giẫm lên nó.
:::
:::

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng để cho thấy một bài thực hành loại này cho kết quả gì. Nó dùng một chiếc xe có vận tốc thật \qty{0.36}{m/s} và các cú bấm phân tán khoảng \qty{0.005}{m}. Các số đọc của chính bạn sẽ khác. Bảng cho mười một vị trí, cứ \qty{0.2}{s} một vị trí, và @fig:vel-lab-graph vẽ chúng.

| $t$ (s) | 0 | 0,2 | 0,4 | 0,6 | 0,8 | 1,0 | 1,2 | 1,4 | 1,6 | 1,8 | 2,0 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $x$ (m) | 0,146 | 0,223 | 0,294 | 0,366 | 0,440 | 0,513 | 0,583 | 0,655 | 0,720 | 0,801 | 0,868 |

::: figure fig:vel-lab-graph {fig=s14-02-lab-graph width=1}
Vị trí của chiếc ô tô đồ chơi theo thời gian, lấy từ video (số đọc mô phỏng, từ một vận tốc thật \qty{0.36}{m/s} với các cú bấm phân tán khoảng \qty{0.005}{m}). (a) Cả lần chạy. Các thanh sai số cho thấy độ bất định \qty{0.01}{m}, và đường liền là đường xu hướng, có độ dốc \qty{0.360}{m/s}. (b) Phần cuối của lần chạy, vẽ ở tỉ lệ lớn hơn. Hai đường nét đứt là đường dốc nhất và đường ít dốc nhất đi qua tất cả các thanh sai số.
:::

@fig:vel-lab-graph cho thấy các điểm. Chúng nằm trên một đường thẳng, nên chiếc xe đã chuyển động với vận tốc không đổi, và độ dốc của đường thẳng là vận tốc đó. Đường xu hướng có độ dốc \qty{0.360}{m/s} và đi qua \qty{0.150}{m} tại $t = 0$. Mỗi điểm nằm trong khoảng \qty{0.006}{m} quanh nó.

Đường dốc nhất đi qua tất cả các thanh sai số chạm đáy của thanh tại \qty{0.2}{s}, ở \qty{0.213}{m}, và chạm đỉnh của thanh tại \qty{1.6}{s}, ở \qty{0.730}{m}. Độ dốc của nó là $\qty{0.517}{m} / \qty{1.4}{s} = \qty{0.369}{m/s}$. Đường ít dốc nhất chạm đỉnh của thanh tại \qty{0}{s}, ở \qty{0.156}{m}, và chạm đáy của thanh tại \qty{1.8}{s}, ở \qty{0.791}{m}. Độ dốc của nó là $\qty{0.635}{m} / \qty{1.8}{s} = \qty{0.353}{m/s}$. Một nửa hiệu của hai độ dốc là \qty{0.008}{m/s}, nên kết quả là
$$ v = \qty{0.360}{m/s} \pm \qty{0.008}{m/s}. $$

## Bài thực hành cho thấy điều gì

Vận tốc của chiếc xe là độ dốc của đồ thị vị trí - thời gian của nó, và một đồ thị có nhiều điểm cho vận tốc chắc chắn hơn so với hai điểm. Khoảng của kết quả, từ \qty{0.352}{m/s} đến \qty{0.368}{m/s}, chứa giá trị thật của mô phỏng, \qty{0.36}{m/s}. Độ bất định khoảng 2 phần trăm của vận tốc.

Đường thẳng là một phép thử cho tốc độ đều. Nếu chiếc xe đã chậm dần, các điểm sẽ nằm trên một đường cong thoải dần, và độ dốc của tiếp tuyến sẽ thay đổi từ điểm này sang điểm khác, như ở @sec:vel-instantaneous. Một chiếc xe có bánh quay tự do mà bạn đẩy sẽ chậm đi một chút trên một mét; hãy tìm đường cong này trong đồ thị của chính bạn. Chương 6 đo xem một chiếc xe đẩy chạy theo quán tính chậm dần nhanh đến đâu.

Tỉ lệ là một nguồn sai số mà độ phân tán của các điểm không cho thấy. Nếu cây thước mét nằm gần điện thoại hơn đường đi của chiếc xe, nó trông lớn hơn, và mọi vị trí đều ra nhỏ quá theo cùng một thừa số. Các điểm vẫn nằm trên một đường thẳng, nhưng độ dốc của nó sai. Hãy đặt cây thước bên cạnh đường đi, ở cùng khoảng cách tới điện thoại. Trong báo cáo, hãy cho tốc độ khung hình, bảng số đo của bạn, đồ thị với ba đường thẳng của nó, và vận tốc của bạn cùng độ bất định của nó.
