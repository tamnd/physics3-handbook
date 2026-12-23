---
title: Bài tập
source: content/S14-motion-and-newtons-laws/05-two-dimensions/exercises.md
source_hash: "0ab87dd0"
translator: agent
reviewed_by: ""
---

Hãy cho mỗi đáp số kèm đơn vị và với số chữ số có nghĩa mà dữ liệu cho phép. Hãy lấy $g = \const{g}$ trừ khi bài cho một giá trị khác, và bỏ qua không khí trừ khi bài nói khác. Hãy vẽ các vectơ theo tỉ lệ trên giấy kẻ ô vuông khi điều đó giúp ích.

## Vectơ và các thành phần của nó

::: exercise exr:tdm-scalar-vector (Đại lượng vô hướng hay vectơ?) {level=1 kind=context}
Hãy xếp các đại lượng sau thành đại lượng vô hướng và vectơ. (a) Nhiệt độ của một căn phòng. (b) Một cơn gió \qty{5}{m/s} thổi từ phía tây. (c) Quãng đường mà một người chạy đi được trong một cuộc đua. (d) Độ dịch chuyển của một thang máy từ tầng trệt lên tầng năm. (e) Số chỉ của đồng hồ tốc độ. (f) Thời gian của một cuộc đua. (g) Độ thay đổi vận tốc của một quả bóng nảy ra khỏi một bức tường. Với mỗi vectơ, hãy cho biết điều gì cho hướng của nó.
:::

::: exercise exr:tdm-sum-difference (Một tổng và một hiệu) {level=1 kind=computation}
@fig:tdm-exr-two-arrows cho thấy hai độ dịch chuyển $\mathbf{A}$ và $\mathbf{B}$ từ cùng một điểm, trên giấy kẻ ô vuông với một ô ứng với \qty{1}{km}. Trục $x$ hướng về phía đông và trục $y$ hướng về phía bắc. (a) Đọc các thành phần của $\mathbf{A}$ và $\mathbf{B}$. (b) Tìm các thành phần và độ lớn của $\mathbf{A} + \mathbf{B}$. (c) Tìm các thành phần và độ lớn của $\mathbf{A} - \mathbf{B}$. (d) Vẽ cả hai trên giấy kẻ ô vuông, nối đầu với đuôi, và kiểm tra các độ lớn bằng thước kẻ.
:::

::: figure fig:tdm-exr-two-arrows {fig=s14-05-exr-two-arrows width=0.9}
Hai độ dịch chuyển $\mathbf{A}$ và $\mathbf{B}$ từ điểm O, một ô ứng với \qty{1}{km} (@exr:tdm-sum-difference).
:::

::: exercise exr:tdm-orienteering (Một đường chạy định hướng) {level=1 kind=computation}
@fig:tdm-exr-orienteering cho thấy một đường chạy định hướng (số liệu giả định). Từ điểm xuất phát, một người chạy đi \qty{600}{m} về phía bắc đến điểm kiểm soát 1, \qty{800}{m} về phía đông đến điểm kiểm soát 2, và \qty{200}{m} về phía nam đến đích. (a) Người chạy đi được quãng đường bao nhiêu? (b) Tìm các thành phần của độ dịch chuyển từ điểm xuất phát đến đích. (c) Tìm độ lớn của độ dịch chuyển, và cho hướng của nó bằng tỉ số của các thành phần. (d) Kiểm tra (c) bằng một hình vẽ theo tỉ lệ \qty{1}{cm} ứng với \qty{100}{m}.
:::

::: figure fig:tdm-exr-orienteering {fig=s14-05-exr-orienteering width=0.9}
Một đường chạy định hướng trên một bản đồ có các ô vuông \qty{100}{m} (tình huống giả định, @exr:tdm-orienteering).
:::

::: exercise exr:tdm-ramp-parts (Một ô tô đồ chơi trên dốc) {level=2 kind=computation}
Một ô tô đồ chơi chạy lên một con dốc thẳng với tốc độ không đổi \qty{2.0}{m/s}. Con dốc lên \qty{3}{cm} ứng với mỗi \qty{4}{cm} sang ngang (số liệu giả định). (a) Tìm các thành phần sang ngang và hướng lên của vận tốc. (b) Trong \qty{0.50}{s}, ô tô đi được bao xa sang ngang và lên cao bao nhiêu? (c) Kiểm tra (b) bằng định lí Pythagoras: ô tô đi được bao xa dọc theo con dốc?
:::

::: exercise exr:tdm-shorter-longer (Dài hơn một thành phần, ngắn hơn đường đi) {level=2 kind=derivation}
Một vectơ có các thành phần vuông góc $a > 0$ và $b > 0$, và độ lớn $c$. (a) Dùng @eq:tdm-pythagoras để chứng tỏ rằng $c$ lớn hơn $a$ và lớn hơn $b$. (b) Chứng tỏ rằng $c$ nhỏ hơn $a + b$. Gợi ý: so sánh $(a + b)^2$ với $c^2$. (c) Câu (b) nói gì về độ dịch chuyển và quãng đường của một lần đi bộ gồm hai đoạn vuông góc với nhau? (d) Cộng hai vectơ không vuông góc với nhau. Khi nào độ lớn của tổng bằng tổng các độ lớn của chúng?
:::

## Vận tốc tương đối

::: exercise exr:tdm-rain-streaks (Vệt mưa trên cửa kính bên) {level=2 kind=data}
Một ô tô chạy với tốc độ \qty{9.0}{m/s} vào một ngày không có gió, và mưa rơi thẳng đứng xuống. @fig:tdm-exr-rain-streaks cho thấy các vệt của những giọt mưa trên một cửa kính bên, với một lưới ô vuông trên kính (số liệu giả định). (a) Đọc độ dốc của các vệt trên lưới. (b) Tìm tốc độ của mưa so với mặt đất. (c) Tìm tốc độ của các giọt mưa so với ô tô. (d) Ô tô tăng tốc. Các vệt thay đổi thế nào?
:::

::: figure fig:tdm-exr-rain-streaks {fig=s14-05-exr-rain-streaks width=0.9}
Các vệt mưa trên cửa kính bên của một ô tô chuyển động với tốc độ \qty{9.0}{m/s}, với một lưới ô vuông trên kính (tình huống giả định, @exr:tdm-rain-streaks).
:::

## Ném ngang từ mặt bàn

::: exercise exr:tdm-strobe-photo (Đọc một ảnh hoạt nghiệm của một lần ném) {level=1 kind=data}
@fig:tdm-exr-strobe cho các số đọc giả định của một ảnh hoạt nghiệm một quả bóng lăn khỏi mặt bàn, với một lần chớp sáng mỗi \qty{0.04}{s}: $x$ sang ngang và $y$ hướng xuống, tính từ hình đầu tiên. (a) Sáu khoảng sang ngang có bằng nhau không, trong giới hạn \qty{0.1}{cm}? Tìm $v_x$. (b) Dùng số đọc cuối cùng của $y$ để tìm $g$.
:::

::: figure fig:tdm-exr-strobe {fig=s14-05-exr-strobe width=0.9}
Các số đọc của một ảnh hoạt nghiệm một quả bóng lăn khỏi mặt bàn, tính bằng xentimét, với một lần chớp sáng mỗi \qty{0.04}{s} (@exr:tdm-strobe-photo). Các số đọc được đặt ra cho bài này.
:::

::: exercise exr:tdm-drone (Gói hàng thả từ drone) {level=1 kind=computation}
Một chiếc drone bay ngang với tốc độ \qty{6.0}{m/s}, ở độ cao \qty{20.0}{m} trên mặt đất bằng phẳng, và thả một gói hàng. Bỏ qua không khí. (a) Gói hàng rơi trong bao lâu, và nó đi được bao xa sang ngang? (b) Drone ở đâu khi gói hàng chạm đất? (c) Gói hàng chạm đất với tốc độ bao nhiêu?
:::

::: exercise exr:tdm-counter-estimate (Rơi khỏi mặt bếp) {level=1 kind=estimation}
Một ô tô đồ chơi lăn khỏi mặt bếp với tốc độ cỡ tốc độ đi bộ. Hãy ước lượng nó chạm sàn cách chân tủ bếp bao xa. Bỏ qua không khí.
:::

::: exercise exr:tdm-range-rule (Quy tắc tầm xa cho biết gì) {level=2 kind=derivation}
Dùng @eq:tdm-range cho một lần ném ngang xuống một mặt sàn bằng phẳng, không có không khí. (a) Chứng tỏ rằng một cái bàn cao gấp bốn lần cho tầm xa gấp đôi với cùng tốc độ. (b) Trên Mặt Trăng, $g_\mathrm{M} = \qty{1.62}{m/s^2}$. Tầm xa từ cùng cái bàn đó lớn hơn bao nhiêu lần? (c) Dùng @eq:tdm-pythagoras để chứng tỏ rằng quả bóng chạm sàn với tốc độ $\sqrt{v^2 + 2gh}$.
:::

::: exercise exr:tdm-stairs (Quả bóng lăn xuống cầu thang) {level=2 kind=computation}
Một quả bóng lăn ngang khỏi bậc trên cùng của một cầu thang với tốc độ \qty{1.8}{m/s}, @fig:tdm-exr-stairs. Mỗi bậc cao \qty{18}{cm} và sâu \qty{25}{cm}. Bỏ qua không khí. (a) Nó chạm bậc nào đầu tiên, và cách mép của bậc đó bao xa? (b) Nó phải rời bậc trên cùng nhanh bao nhiêu để chạm xuống thấp hơn một bậc?
:::

::: figure fig:tdm-exr-stairs {fig=s14-05-exr-stairs width=0.9}
Một quả bóng lăn khỏi bậc trên cùng của một cầu thang với tốc độ \qty{1.8}{m/s}; mỗi bậc cao \qty{18}{cm} và sâu \qty{25}{cm} (@exr:tdm-stairs). Các số liệu được đặt ra cho bài này.
:::

::: exercise exr:tdm-folio-root (Các số của Galileo trên đồ thị) {level=2 kind=data}
@fig:tdm-exr-folio vẽ khoảng cách chạm sàn $d$ trong tờ 116v của Galileo theo $\sqrt{h}$, với $h$ là độ cao xuất phát trên máng. (a) Vẽ đường thẳng tốt nhất đi qua gốc tọa độ và đọc độ dốc của nó. (b) Giá trị trung bình của năm giá trị $d/\sqrt{h}$ là 47,0. Dự đoán từng $d$ từ $d = 47{,}0\sqrt{h}$, và tìm từng hiệu số theo phần trăm. (c) Vì sao các dự đoán này khớp tốt hơn các dự đoán từ hàng đầu tiên?
:::

::: figure fig:tdm-exr-folio {fig=s14-05-exr-folio width=0.9}
Khoảng cách chạm sàn $d$ trong tờ 116v của Galileo theo căn bậc hai của độ cao xuất phát $h$, cả hai tính bằng punti, theo cách đọc của Drake [@drake1973] (@exr:tdm-folio-root).
:::

## Lập kế hoạch và đánh giá

::: exercise exr:tdm-swim-plan (Hai cách qua sông) {level=3 kind=context}
Một người bơi với tốc độ \qty{1.0}{m/s} so với nước và đi bộ với tốc độ \qty{1.5}{m/s} trên bờ. Người đó muốn đi từ S đến cầu tàu J ở ngay bên kia một con sông rộng \qty{80}{m}, với dòng nước chảy \qty{0.6}{m/s}, @fig:tdm-exr-swim (số liệu giả định). Phương án 1: hướng người ngược dòng, sao cho người bơi chuyển động thẳng sang bờ bên kia. Phương án 2: hướng người thẳng sang bờ bên kia, lên bờ ở phía hạ lưu, và đi bộ ngược lại dọc theo bờ. (a) Phương án nào nhanh hơn, và nhanh hơn bao nhiêu giây? (b) Dòng nước tăng lên \qty{0.8}{m/s}. Bây giờ phương án nào nhanh hơn? (c) Người bơi không thể làm gì khi dòng nước nhanh hơn \qty{1.0}{m/s}?
:::

::: figure fig:tdm-exr-swim {fig=s14-05-exr-swim width=0.9}
Một con sông rộng \qty{80}{m} với dòng nước chảy \qty{0.6}{m/s}, và hai phương án bơi từ S đến cầu tàu J (tình huống giả định, @exr:tdm-swim-plan).
:::

::: exercise exr:tdm-grid-city (Theo các con phố hay đi thẳng) {level=3 kind=context}
Trong một thành phố có các con phố tạo thành lưới ô vuông, một chuyến đi đi $\Delta x$ về phía đông và $\Delta y$ về phía bắc, với $\Delta x \ge 0$ và $\Delta y \ge 0$. (a) Viết độ dài của đường đi ngắn nhất theo các con phố, và độ lớn của độ dịch chuyển. (b) Chứng tỏ rằng đường đi dài nhiều nhất bằng $\sqrt{2}$ lần độ dịch chuyển. Với những chuyến đi nào thì nó dài gấp $\sqrt{2}$ lần, và với những chuyến đi nào thì nó dài bằng độ dịch chuyển? (c) Một ứng dụng bản đồ nói rằng một quán cà phê cách bạn \qty{500}{m} theo đường thẳng. Quãng đường bạn đi bộ theo các con phố nằm giữa những độ dài nào?
:::

::: exercise exr:tdm-plan-target (Viên bi rơi vào cốc) {level=3 kind=context}
Bạn muốn viên bi của @lab:tdm-table-launch chạm sàn trong một cái cốc đặt trên sàn, cách điểm nằm dưới mép bàn \qty{0.50}{m}. Cái bàn cao \qty{0.762}{m}. (a) Nó cần tốc độ ném bao nhiêu? (b) Từ các kết quả của bài thực hành, hãy chọn một độ cao xuất phát trên máng. Bạn có thể chắc chắn về nó đến mức nào? (c) Bạn sẽ kiểm tra lựa chọn của mình như thế nào?
:::

::: exercise exr:tdm-lab-second (Lần làm thứ hai của bài thực hành) {level=3 kind=data}
Một học sinh làm bài thực hành trên một bàn thí nghiệm cao \qty{0.905}{m}. Báo cáo cho các tốc độ ném trung bình \qty{0.59}{m/s}, \qty{0.85}{m/s} và \qty{1.05}{m/s}, và các tầm xa trung bình \qty{28.5}{cm}, \qty{39.6}{cm} và \qty{48.1}{cm}, @fig:tdm-exr-lab-second. Các nửa khoảng biến thiên là \qty{0.01}{m/s} và \qty{0.6}{cm}. (a) Tìm các tầm xa dự đoán. (b) Hiệu số là ngẫu nhiên hay hệ thống? (c) Hãy đề xuất một nguyên nhân, và một cách kiểm tra nó.
:::

::: figure fig:tdm-exr-lab-second {fig=s14-05-exr-lab-second width=0.9}
Đồ thị của một học sinh cho lần làm thứ hai của bài ném ngang từ mặt bàn, từ một bàn thí nghiệm cao \qty{0.905}{m} (số đọc mô phỏng). Đồ thị cho tầm xa theo tốc độ ném, với đường dự đoán (@exr:tdm-lab-second).
:::
