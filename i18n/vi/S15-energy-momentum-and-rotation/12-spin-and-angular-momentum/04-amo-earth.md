---
title: Trái Đất tự quay
source: content/S15-energy-momentum-and-rotation/12-spin-and-angular-momentum/04-amo-earth.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Trái Đất cũng là một vật quay, với mômen động lượng rất lớn. Thuỷ triều chậm rãi chuyển một phần mômen động lượng đó sang Mặt Trăng. Cũng định luật ấy giải thích vì sao hành tinh chuyển động nhanh hơn khi ở gần Mặt Trời.

## Sự tự quay của Trái Đất

Trái Đất quay một vòng so với các ngôi sao trong \qty{86164}{s}, nên $\omega = \qty{7.292e-5}{rad/s}$, như ở @ex:rot-equator. Khối lượng của Trái Đất là $M = \qty{5.97e24}{kg}$, và bán kính trung bình là $R = \const{R_E_mean}$. Một quả cầu đồng chất sẽ có $I = 0{,}4 M R^2$, theo @tbl:moi-shapes, nhưng giá trị đo được nhỏ hơn [@williams2024earth]:
$$ I = 0.3308\, M R^2 = \qty{8.02e37}{kg m^2} . $$

Vậy khối lượng của Trái Đất tập trung về phía tâm, trong một lõi sắt có khối lượng riêng lớn. Theo @eq:amo-l, mômen động lượng riêng của Trái Đất là
$$ L = I\omega = \qty{8.02e37}{kg m^2} \times \qty{7.292e-5}{rad/s} = \qty{5.85e33}{kg m^2/s} . $$

Nhìn từ phía trên Bắc Cực, Trái Đất quay ngược chiều kim đồng hồ, nên $L$ này dương.

## Thuỷ triều làm Trái Đất quay chậm lại

Mặt Trăng hút phía gần của Trái Đất mạnh hơn hút tâm, và hút tâm mạnh hơn hút phía xa. Vì vậy nước đại dương dâng lên thành hai chỗ phồng, một chỗ hướng về Mặt Trăng và một chỗ hướng ra xa Mặt Trăng. Mỗi ngày Trái Đất quay một vòng bên dưới các chỗ phồng thuỷ triều này, nhanh hơn nhiều so với Mặt Trăng đi vòng. Ma sát kéo các chỗ phồng về phía trước, hơi vượt lên trước đường nối tới Mặt Trăng, @fig:amo-tides.

::: figure fig:amo-tides {fig=s15-12-tides width=0.9}
Trái Đất và Mặt Trăng nhìn từ phía trên Bắc Cực, không theo tỉ lệ. Trái Đất quay ngược chiều kim đồng hồ, nhanh hơn Mặt Trăng đi vòng quanh nó. Các chỗ phồng thuỷ triều bị mang lên trước đường nối tới Mặt Trăng; hình vẽ góc này lớn hơn nhiều so với thực tế. Mặt Trăng hút chỗ phồng gần mạnh hơn chỗ phồng xa, nên mômen lực tổng hợp làm Trái Đất quay chậm lại.
:::

Những chỗ phồng của nước làm sao có thể làm cả một hành tinh quay chậm lại? Lực hút của Mặt Trăng lên chỗ phồng gần hơi hướng ngược chiều quay, và giá của lực không đi qua trục của Trái Đất. Vì vậy lực này tạo ra mômen lực ngược chiều quay, theo @eq:trq-torque. Lực hút lên chỗ phồng xa tạo ra mômen lực cùng chiều quay, nhưng yếu hơn, vì chỗ phồng đó ở xa Mặt Trăng hơn. Mômen lực tổng hợp ngược chiều quay, nên theo @eq:amo-torque, ngày dài ra.

Ngược lại, chỗ phồng gần kéo Mặt Trăng về phía trước dọc theo quỹ đạo. Vì vậy Mặt Trăng được thêm mômen động lượng và lùi ra một quỹ đạo lớn hơn. Phép đo khoảng cách bằng laser tới các gương đặt trên Mặt Trăng cho thấy Mặt Trăng lùi xa thêm \qty{38.3}{mm} mỗi năm [@williams2016].

Hai mômen lực này bằng nhau và ngược chiều, và chúng là mômen của các nội lực trong hệ Trái Đất và Mặt Trăng. Vì vậy mômen động lượng tổng không đổi, như ở @sec:amo-conservation. Sự tự quay của Trái Đất chuyển mômen động lượng sang chuyển động trên quỹ đạo của Mặt Trăng. Tuy vậy, động năng không được giữ nguyên: ma sát của thuỷ triều biến một phần động năng thành nhiệt.

## Độ dài ngày

Dịch vụ Quốc tế về Chuyển động quay của Trái Đất và Hệ quy chiếu có tên viết tắt là IERS. IERS đo chuyển động quay của Trái Đất bằng kính thiên văn vô tuyến và đồng hồ nguyên tử [@iers-eop20c04]. Phần dư của độ dài ngày theo IERS là thời gian trung bình của một vòng quay so với Mặt Trời, trừ đi \qty{86400}{s}. @fig:amo-lod cho các giá trị trung bình tháng từ năm 1962 đến năm 2026.

::: figure fig:amo-lod {fig=s15-12-lod width=1}
Phần dư của độ dài ngày, tức độ dài ngày trừ đi \qty{86400}{s}, tính bằng mili giây, theo số liệu của IERS [@iers-eop20c04]. Đường xám mảnh cho các giá trị trung bình tháng, còn đường màu cho các giá trị trung bình trong 12 tháng. Đường nét đứt có độ dốc của sự tăng chậm, \qty{1.8}{ms} mỗi thế kỉ, tìm từ ghi chép về nhật thực và nguyệt thực [@stephenson2016]. Chỉ độ dốc của đường này có ý nghĩa, còn độ cao của nó thì không.
:::

Số liệu không cho thấy sự tăng chậm này. Ngày dài nhất vào khoảng năm 1972, dài hơn \qty{86400}{s} là \qty{3.1}{ms}, và ngắn nhất vào khoảng năm 2022, ngắn hơn \qty{0.3}{ms}. Một đường thẳng khớp với toàn bộ số liệu đi xuống khoảng \qty{4}{ms} mỗi thế kỉ (math3:S14, Chương 9). Vậy trong 64 năm này, nhìn chung ngày đã ngắn đi.

Những dao động này do các nguyên nhân khác gây ra. Qua nhiều thập kỉ, lõi sắt lỏng trao đổi mômen động lượng với lớp phủ bằng đá. Đại dương và khí quyển cũng trao đổi mômen động lượng như vậy. Gió còn tạo ra một dao động theo mùa khoảng $\pm\qty{0.4}{ms}$ mỗi năm. Khi gió thổi mạnh hơn về phía đông, không khí được thêm mômen động lượng. Phần rắn của Trái Đất thì mất mômen động lượng và quay chậm hơn.

Qua nhiều thế kỉ, thuỷ triều chiếm ưu thế. Ghi chép về nhật thực và nguyệt thực từ năm 720 TCN cho thấy ngày đã dài thêm trung bình \qty{1.8}{ms} mỗi thế kỉ [@stephenson2016]. Riêng thuỷ triều sẽ làm ngày dài thêm 2,3 đến \qty{2.4}{ms} mỗi thế kỉ [@stephenson2016; @williams2016]. Phần chênh lệch đến từ một sự thay đổi hình dạng. Từ kỉ băng hà gần nhất, mặt đất dưới các lớp băng dày thời đó đã nâng lên. Nhờ vậy Trái Đất trở nên tròn hơn một chút. Mômen quán tính $I$ của Trái Đất nhỏ đi một chút, nên $\omega$ tăng lên, theo @eq:amo-conservation.

::: example ex:amo-day (Ngày dài hơn)
Với \qty{1.8}{ms} mỗi thế kỉ, sau 100 năm và sau 2000 năm thì ngày dài thêm bao nhiêu? So sánh phần tăng trong 64 năm của @fig:amo-lod với độ dao động của số liệu.

Dữ kiện: \qty{1.8}{ms} mỗi thế kỉ; 100; 2000 và 64 năm; giá trị trung bình 12 tháng lớn nhất, \qty{3.14}{ms}, và nhỏ nhất, \qty{-0.29}{ms}.

Ước lượng: 2000 năm là 20 thế kỉ, và 20 lần khoảng \qty{2}{ms} là khoảng \qty{40}{ms}.

*Sau 100 năm và 2000 năm.* Một thế kỉ thêm \qty{1.8}{ms}, và hai mươi thế kỉ thêm $20 \times \qty{1.8}{ms} = \qty{36}{ms}$.

*Trong thời gian của số liệu.* 64 năm là 0,64 thế kỉ, nên sự tăng chậm thêm vào $0{,}64 \times \qty{1.8}{ms} = \qty{1.15}{ms}$.

*Độ dao động.* Các giá trị trung bình trải từ \qty{-0.29}{ms} đến \qty{3.14}{ms}, tức độ dao động \qty{3.43}{ms}, gấp $3{,}43/1{,}15 = 3{,}0$ lần phần tăng này.

Đơn vị: ms mỗi thế kỉ nhân với số thế kỉ cho ms.

Kiểm tra: với 0 năm thì không có thay đổi, và thay đổi tăng tỉ lệ thuận với thời gian. Trong 64 năm, các dao động che lấp sự tăng chậm, và chỉ ghi chép qua nhiều thế kỉ mới cho thấy nó.
:::

## Những diện tích bằng nhau trong những khoảng thời gian bằng nhau

Hành tinh chuyển động quanh Mặt Trời trên một đường elip. Kepler dùng các vị trí đo được của Sao Hoả. Ông thấy đường nối Mặt Trời với hành tinh quét được những diện tích bằng nhau trong những khoảng thời gian bằng nhau [@kepler1609]. Đây là **định luật thứ hai của Kepler**. Ở gần Mặt Trời, đường nối ngắn, nên hành tinh phải chuyển động nhanh hơn, @fig:amo-kepler.

::: figure fig:amo-kepler {fig=s15-12-kepler width=0.5 interactive=amo-kepler}
Một hành tinh trên quỹ đạo elip quanh Mặt Trời, vẽ dẹt hơn nhiều so với quỹ đạo của Trái Đất. Hai phần diện tích tô bóng được quét trong những khoảng thời gian bằng nhau, và chúng bằng nhau. Hãy nhìn các mũi tên vận tốc ở điểm gần nhất và ở điểm xa nhất.
:::

Định luật này suy ra từ sự bảo toàn mômen động lượng. Lực hút của Mặt Trời hướng về Mặt Trời. Vì vậy đối với Mặt Trời, lực này không có cánh tay đòn và không có mômen lực, theo @eq:trq-torque. Lực hút của các hành tinh khác nhỏ. Vì vậy mômen động lượng của hành tinh đối với Mặt Trời, $L = m v r_\perp$ theo @eq:amo-point, không đổi.

Trong một khoảng thời gian ngắn $\Delta t$, đường nối từ Mặt Trời quét một tam giác mảnh có đáy $v\,\Delta t$ và chiều cao $r_\perp$. Diện tích của tam giác là $\frac{1}{2} r_\perp v\,\Delta t = L\,\Delta t/(2m)$, nên những khoảng thời gian bằng nhau cho những diện tích bằng nhau.

Ở điểm gần nhất và điểm xa nhất, vận tốc vuông góc với đường nối từ Mặt Trời, nên $r_\perp = r$. Khối lượng triệt tiêu trong $m v_1 r_1 = m v_2 r_2$:
$$ v_1 r_1 = v_2 r_2 . $$ {#eq:amo-kepler}
Ở đây $r_1$ và $r_2$ là khoảng cách tới Mặt Trời ở hai điểm này, còn $v_1$ và $v_2$ là tốc độ ở đó. Trên @fig:amo-kepler, điểm xa nhất cách Mặt Trời gấp ba lần điểm gần nhất. Vì vậy ở điểm gần nhất, hành tinh chuyển động nhanh gấp ba lần.

::: example ex:amo-earth-orbit (Trái Đất vào tháng 1 và tháng 7)
Trái Đất gần Mặt Trời nhất vào đầu tháng 1, cách 147,1 triệu km. Trái Đất xa Mặt Trời nhất vào đầu tháng 7, cách 152,1 triệu km. Tốc độ của Trái Đất ở điểm gần nhất là \qty{30.29}{km/s}. Tìm tốc độ của Trái Đất ở điểm xa nhất.

Dữ kiện: $r_1 = \qty{147.1e6}{km}$; $r_2 = \qty{152.1e6}{km}$; $v_1 = \qty{30.29}{km/s}$ [@williams2024earth].

Ước lượng: $r_2$ lớn hơn $r_1$ khoảng 3 %, nên $v_2$ nhỏ hơn $v_1$ khoảng 3 %, gần \qty{29.3}{km/s}.

*Tốc độ.* Theo @eq:amo-kepler,
$$ v_2 = v_1 \frac{r_1}{r_2} = \qty{30.29}{km/s} \times \frac{\qty{147.1e6}{km}}{\qty{152.1e6}{km}} = \qty{29.29}{km/s} . $$

Đơn vị: hai khoảng cách triệt tiêu nhau, nên $v_2$ có đơn vị của $v_1$.

Kiểm tra: bảng dữ liệu của NASA cho cả hai tốc độ, \qty{30.29}{km/s} và \qty{29.29}{km/s} [@williams2024earth]. Với quỹ đạo tròn, $r_1 = r_2$, và tốc độ sẽ không đổi.
:::

## Bánh xe đang quay

Mômen động lượng có cả hướng lẫn độ lớn: hướng của trục quay. Bánh xe đạp đang quay nhanh rất khó bị lật nghiêng. Mômen động lượng của bánh xe hướng dọc theo trục bánh, và $L$ lớn thì cần mômen lực lớn để đổi hướng nhanh. Ở trình độ đại học, Chương 9 của Tập M1 cho thấy trọng lượng làm bánh xe như vậy quay chậm sang một bên. Chương 12 của Tập M1 nghiên cứu các quỹ đạo.

::: check chk:amo-earth
1. Trái Đất co lại một chút, sao cho $I$ giảm 1 % trong khi $L$ không đổi. Ngày dài ra hay ngắn đi, và khoảng bao nhiêu?
2. Mặt Trăng lùi xa thêm \qty{38.3}{mm} mỗi năm. Trong 1000 năm, Mặt Trăng lùi xa thêm bao nhiêu?
3. Với \qty{1.8}{ms} mỗi thế kỉ, sau bao nhiêu năm thì ngày dài thêm \qty{9}{ms}?
4. Vì sao lực hút của Mặt Trời không làm thay đổi mômen động lượng của một hành tinh đối với Mặt Trời?
5. Một sao chổi đi qua điểm gần nhất, cách Mặt Trời \qty{1.0e8}{km}, với tốc độ \qty{51}{km/s}. Điểm xa nhất của nó cách Mặt Trời \qty{5.0e9}{km}. Tìm tốc độ của sao chổi ở đó.
:::
