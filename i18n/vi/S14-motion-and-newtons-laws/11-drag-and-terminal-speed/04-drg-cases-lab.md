---
title: "Thực hành: cốc giấy rơi"
source: content/S14-motion-and-newtons-laws/11-drag-and-terminal-speed/04-drg-cases-lab.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Cốc giấy làm bánh rơi chậm và đều, miệng hướng lên, như một chiếc dù nhỏ. Lồng bốn cốc vào nhau thành một chồng: chồng cốc có trọng lượng gấp bốn, nhưng cùng hình dạng và kích thước. Theo @eq:drg-terminal, tốc độ giới hạn của nó khi đó phải gấp đôi tốc độ giới hạn của một cốc. Trong bài thực hành này, bạn kiểm tra nhận định đó bằng video quay bằng điện thoại, và đo thừa số cản $b$ của một cốc.

Phép kiểm tra cần một đồ thị đường thẳng. Bình phương hai vế của @eq:drg-terminal, bạn được $v_t^2 = (g/b)\, m$. Nếu mọi chồng cốc có cùng $b$, đồ thị $v_t^2$ theo khối lượng $m$ của chồng cốc là đường thẳng đi qua gốc tọa độ. Độ dốc của nó là $g/b$. Độ dốc cho ta $b$.

## Bài thực hành

::: lab lab:drg-paper-cases (Tốc độ giới hạn của các chồng cốc giấy) {kind=home kit=phone}
*Mục tiêu.* Đo tốc độ giới hạn của các chồng một, hai, ba và bốn cốc giấy từ video. Kiểm tra rằng đồ thị $v_t^2$ theo $m$ là đường thẳng đi qua gốc tọa độ, và tìm $b$ từ độ dốc của nó.

*Dụng cụ.* Một gói cốc giấy làm bánh cùng cỡ, hoặc giấy lọc cà phê. Thước mét và băng dính giấy. Điện thoại hoặc máy tính bảng quay được 60 khung hình mỗi giây, đặt trên bàn hay trên chồng sách. Máy tính có Tracker. Cân nhà bếp. Một bức tường trống, phía trước có khoảng sàn trống.

*Lắp đặt.* @fig:drg-lab-setup vẽ cách lắp đặt. Dán thước mét thẳng đứng lên tường, đầu dưới chạm sàn. Dán một dải băng dính lên tường, cao \qty{1.50}{m} so với sàn. Đặt điện thoại cách tường khoảng \qty{2.5}{m}, ở độ cao khoảng \qty{0.75}{m}, để nó nhìn thẳng vào thước. Kiểm tra trên màn hình rằng hình ảnh có cả bức tường, từ sàn tới băng dính.

::: figure fig:drg-lab-setup {fig=s14-11-lab-setup width=1}
Cách lắp đặt bài thực hành, nhìn từ bên cạnh (không theo tỉ lệ). Chồng cốc rơi từ dấu băng dính, sát phía trước thước mét trên tường. Điện thoại quay nó từ phía bên kia căn phòng.
:::

*Các bước.*

1. Trước khi bắt đầu, hãy ghi dự đoán của bạn. Chồng bốn cốc có rơi nhanh hơn một cốc không? Nhanh gấp mấy lần?
2. Cân cả gói cốc trên cân nhà bếp, và đếm số cốc. Chia để tìm khối lượng của một cốc.
3. Cầm một cốc, miệng hướng lên, đáy ngang băng dính và ở phía trước thước khoảng \qty{5}{cm}.
4. Bắt đầu quay video. Thả cốc ra mà không đẩy, và dừng quay sau khi cốc chạm sàn. Làm năm lần thả.
5. Ấn chặt hai cốc vào nhau, và làm năm lần thả chồng cốc này. Rồi làm như vậy với ba và với bốn cốc.
6. Mở từng video trong Tracker, như ở @sec:vel-tracker-lab. Đặt bước nhảy là cứ ba khung hình một lần: ở 60 khung hình mỗi giây, cứ \qty{0.05}{s} một khung hình.
7. Đặt thước hiệu chuẩn lên thước mét, với độ dài \qty{1.000}{m}. Đặt gốc tọa độ trên sàn, trục $y$ hướng lên.
8. Trong mỗi khung hình từ lúc thả tới lúc chạm sàn, giữ phím Shift và bấm vào đáy chồng cốc. Tracker cho một bảng $t$ và $y$.
9. Vẽ $y$ theo $t$. Khớp một đường thẳng với các điểm dưới \qty{0.70}{m}, nơi đồ thị thẳng. Tốc độ giới hạn là độ lớn của độ dốc đường này.
10. Với mỗi chồng cốc, tìm trung bình của năm tốc độ và nửa khoảng biến thiên của chúng, như ở @sec:msr-how-sure.
11. Vẽ $v_t^2$ theo $m$ với thanh sai số. Kẻ đường thẳng tốt nhất đi qua gốc tọa độ. Kẻ thêm đường dốc nhất và đường ít dốc nhất đi qua gốc tọa độ và mọi thanh sai số.

::: safety
Chỉ thả cốc từ độ cao khi bạn đứng, hai chân trên sàn. Không bao giờ đứng lên ghế, ghế đẩu hay bàn để thả cốc. Không bao giờ thả cốc từ cầu thang hay ban công. Giữ khoảng sàn dưới chỗ thả và quanh điện thoại không có người, đồ chơi và dây điện, để không ai vấp ngã. Nhặt cốc lên sau mỗi lần thả.
:::
:::

Hãy viết dự đoán trước, trước lần thả đầu tiên. Ở những lớp học mà học sinh viết dự đoán rồi mới xem kết quả, các em học được nhiều hơn so với giờ giảng thông thường [@sokoloff1997].

## Kết quả

Các số đọc trong mục này là số đọc mô phỏng: máy tính tạo ra chúng để cho thấy bài thực hành này cho kết quả ra sao. Máy lấy mỗi cốc \qty{0.50}{g} và một thừa số cản chung cho mọi chồng cốc, $b = \qty{0.0050}{kg/m}$. Máy làm mỗi lần thả hơi khác nhau, với độ phân tán 2 phần trăm ở tốc độ giới hạn, vì chồng cốc đang rơi bị nghiêng và chao đảo. Máy cộng vào mỗi vị trí độ phân tán \qty{3}{mm}, như các cú bấm chuột của bạn gây ra. Số đọc của chính bạn sẽ khác.

Cả gói 50 cốc chỉ \qty{25}{g} trên cân, nên một cốc có khối lượng \qty{0.50}{g}. Cân đọc tới \qty{1}{g}, nên khối lượng này chính xác tới $\qty{1}{g} / 50 = \qty{0.02}{g}$, tức 4 phần trăm.

@fig:drg-lab-track vẽ lần thả đầu tiên của một cốc và lần thả đầu tiên của bốn cốc. Mỗi đồ thị bắt đầu nằm ngang, vì mỗi chồng cốc xuất phát từ trạng thái đứng yên. Sau đó nó cong xuống và trở thành đường thẳng: chồng cốc thôi tăng tốc và rơi với tốc độ giới hạn. Bốn cốc cần quãng đường dài hơn để tới phần thẳng. Dưới mốc \qty{0.70}{m}, cả hai đồ thị đều thẳng, và các đường thẳng qua những điểm này có độ dốc \qty{-1.01}{m/s} và \qty{-1.96}{m/s}.

::: figure fig:drg-lab-track {fig=s14-11-lab-track width=1}
Độ cao của chồng cốc theo thời gian, ở lần thả đầu tiên của một cốc và của bốn cốc (số đọc mô phỏng, cứ \qty{0.05}{s} một điểm). Độ phân tán của các vị trí nhỏ hơn các chấm. Mỗi đường liền được khớp với các điểm nằm dưới mốc nét đứt. Hãy dõi theo mỗi đường ngược về lúc bắt đầu, và xem các điểm rời khỏi nó ở đâu.
:::

Bảng cho tốc độ của mọi lần thả, đọc từ độ dốc của phần thẳng.

| số cốc trong chồng | 1 | 2 | 3 | 4 |
| --- | --- | --- | --- | --- |
| khối lượng $m$ (g) | 0,50 | 1,00 | 1,50 | 2,00 |
| lần thả 1 (m/s) | 1,01 | 1,43 | 1,74 | 1,96 |
| lần thả 2 (m/s) | 1,00 | 1,45 | 1,73 | 1,93 |
| lần thả 3 (m/s) | 0,99 | 1,40 | 1,73 | 2,02 |
| lần thả 4 (m/s) | 1,00 | 1,45 | 1,73 | 1,97 |
| lần thả 5 (m/s) | 0,98 | 1,37 | 1,68 | 1,97 |
| $v_t$ trung bình (m/s) | 0,996 | 1,420 | 1,722 | 1,970 |
| nửa khoảng biến thiên (m/s) | 0,015 | 0,040 | 0,030 | 0,045 |
| $v_t^2$ (m²/s²) | 0,992 | 2,016 | 2,965 | 3,881 |
| độ bất định của $v_t^2$ (m²/s²) | 0,030 | 0,114 | 0,103 | 0,177 |

Khối lượng gấp bốn cho tốc độ giới hạn gấp $1{,}970 / 0{,}996 = 1{,}98$ lần, gần gấp đôi. Ở tốc độ giới hạn, mỗi chồng cốc chuyển động với vận tốc không đổi, nên các lực lên nó cân bằng (@law:inr-first-law). Lực cản của không khí lên nó lớn bằng trọng lượng của nó, như @fig:drg-lab-balance cho thấy. Điều này cho $b$ từ một chồng cốc.

::: figure fig:drg-lab-balance {fig=s14-11-lab-balance width=0.9}
Một cốc ở tốc độ giới hạn. (a) Cốc rơi với vận tốc không đổi $v_t$. (b) Giản đồ lực của cốc, với trọng lượng và lực cản của không khí vẽ theo cùng một tỉ lệ. Hãy so sánh độ dài của hai mũi tên.
:::

::: example ex:drg-lab-one-case (Thừa số cản của một cốc)
Một cốc có khối lượng $m = \qty{0.50}{g}$ rơi với tốc độ giới hạn $v_t = \qty{0.996}{m/s}$, trung bình của năm lần thả. Tìm thừa số cản $b$ của cốc.

*Ước lượng.* Trọng lượng vào khoảng $\qty{0.0005}{kg} \times \qty{10}{m/s^2} = \qty{0.005}{N}$. Tốc độ vào khoảng \qty{1}{m/s}, nên $v_t^2$ vào khoảng \qty{1}{m^2/s^2}, và $b$ vào khoảng \qty{0.005}{kg/m}.

*Kết quả.* Ở tốc độ giới hạn, lực cản bằng trọng lượng, $b v_t^2 = m g$, nên
$$ b = \frac{m g}{v_t^2} = \frac{\qty{5.0e-4}{kg} \times \const{g}}{(\qty{0.996}{m/s})^2} = \frac{\qty{4.905e-3}{N}}{\qty{0.992}{m^2/s^2}} = \qty{0.00494}{kg/m}. $$

Làm tròn tới hai chữ số có nghĩa, như khối lượng, ta được $b = \qty{0.0049}{kg/m}$, gần với ước lượng.

Kiểm tra: đơn vị của $m g / v_t^2$ là $\mathrm{N}$ chia cho $\mathrm{m^2/s^2}$. Một niutơn là $\mathrm{kg\,m/s^2}$, nên đơn vị này là $\mathrm{kg/m}$, đơn vị của $b$.
:::

Các bình phương trong bảng cũng mang độ bất định. Nếu $v_t$ chính xác tới $\Delta v$, thì $v_t^2$ nằm giữa $(v_t - \Delta v)^2$ và $(v_t + \Delta v)^2$. Nửa khoảng này là $2 v_t \Delta v$, hàng cuối của bảng. Với một cốc, nó là $2 \times \qty{0.996}{m/s} \times \qty{0.015}{m/s} = \qty{0.030}{m^2/s^2}$.

@fig:drg-lab-fit (a) vẽ các tốc độ trung bình theo khối lượng. Các điểm không nằm trên một đường thẳng đi qua gốc tọa độ: tốc độ tăng chậm hơn khối lượng. @fig:drg-lab-fit (b) vẽ $v_t^2$ theo $m$, và lúc này bốn điểm nằm gần một đường thẳng đi qua gốc tọa độ.

::: figure fig:drg-lab-fit {fig=s14-11-lab-fit width=1}
Tốc độ giới hạn của bốn chồng cốc theo khối lượng của chúng (số đọc mô phỏng), với nửa khoảng biến thiên của năm lần thả làm thanh sai số. (a) $v_t$ theo $m$, với một đường nét đứt đi qua gốc tọa độ và điểm của một cốc. (b) $v_t^2$ theo $m$. Đường liền là đường thẳng tốt nhất đi qua gốc tọa độ. Các đường nét đứt là đường dốc nhất và đường ít dốc nhất đi qua gốc tọa độ và mọi thanh sai số. Hãy so sánh dáng của các điểm ở hai hình.
:::

::: example ex:drg-lab-slope (Thừa số cản từ độ dốc)
Đường thẳng tốt nhất đi qua gốc tọa độ ở @fig:drg-lab-fit (b) có độ dốc \qty{1963}{m^2/(s^2 kg)}. Đường dốc nhất có độ dốc \qty{2029}{m^2/(s^2 kg)}, và đường ít dốc nhất có độ dốc \qty{1924}{m^2/(s^2 kg)}. Tìm $b$ kèm độ bất định.

*Ước lượng.* Độ dốc là $g/b$, nên $b = g/\text{độ dốc}$, vào khoảng $10/2000 = \qty{0.005}{kg/m}$.

*Kết quả.* Đường thẳng tốt nhất cho
$$ b = \frac{g}{\text{độ dốc}} = \frac{\const{g}}{\qty{1963}{m^2/(s^2 kg)}} = \qty{0.004998}{kg/m}. $$
Đường ít dốc nhất cho $\const{g} / \qty{1924}{m^2/(s^2 kg)} = \qty{0.005099}{kg/m}$, và đường dốc nhất cho $\const{g} / \qty{2029}{m^2/(s^2 kg)} = \qty{0.004835}{kg/m}$. Nửa hiệu của chúng là \qty{0.000132}{kg/m}, làm tròn thành \qty{0.0001}{kg/m}. Vậy
$$ b = \qty{0.0050}{kg/m} \pm \qty{0.0001}{kg/m}. $$

Kiểm tra: độ dốc có đơn vị $\mathrm{m^2/s^2}$ cho mỗi kilôgam. Khi đó $g/\text{độ dốc}$ có đơn vị $(\mathrm{m/s^2}) \times (\mathrm{s^2\,kg/m^2}) = \mathrm{kg/m}$.
:::

## Bài thực hành cho thấy điều gì

Bốn cốc rơi nhanh khoảng gấp đôi một cốc, không phải gấp bốn. Điều này trả lời ô Dự đoán ở đầu chương. Bốn điểm của $v_t^2$ theo $m$ nằm trên cùng một đường thẳng đi qua gốc tọa độ, nên một thừa số cản đúng cho cả bốn chồng cốc. Mô hình $F_D = b v^2$ của @eq:drg-quadratic khớp với các cốc này ở tốc độ từ 1 tới \qty{2}{m/s}. Một cốc cho \qty{0.0049}{kg/m}, còn đường thẳng qua cả bốn chồng cốc cho $\qty{0.0050}{kg/m} \pm \qty{0.0001}{kg/m}$. Hai giá trị phù hợp với nhau, và khoảng này chứa giá trị của mô phỏng, \qty{0.0050}{kg/m}.

Chồng cốc phải rơi bao xa thì mới đạt tốc độ giới hạn? Phép tính từng bước như ở @sec:drg-terminal trả lời câu hỏi này, với $b = \qty{0.0050}{kg/m}$ và bước thời gian \qty{0.01}{s}. Một cốc đạt 99 phần trăm tốc độ giới hạn sau khi rơi khoảng \qty{0.2}{m}, còn bốn cốc sau khoảng \qty{0.8}{m}. Quãng đường này tăng tỉ lệ thuận với khối lượng. Mốc \qty{0.70}{m} nằm dưới điểm thả \qty{0.80}{m}. Vậy dưới mốc này, ngay cả chồng bốn cốc cũng đã đạt 99 phần trăm tốc độ giới hạn. Phép khớp bắt đầu cao hơn sẽ trộn phần cong vào đường thẳng, và cho tốc độ quá nhỏ.

Các lần thả phân tán vài phần trăm từ lần này sang lần khác, và thả nhiều lần hơn làm trung bình chắc chắn hơn. Có bốn hiệu ứng làm mọi lần thả lệch theo cùng một kiểu. Chúng là sai số hệ thống, và thả thêm nhiều lần cũng không loại bỏ được.

- Chồng cốc rơi gần điện thoại hơn thước khoảng \qty{5}{cm}, nên trông lớn hơn khoảng 2 phần trăm. Khi đó mọi tốc độ quá lớn khoảng 2 phần trăm, $v_t^2$ quá lớn khoảng 4 phần trăm, và $b$ quá nhỏ khoảng 4 phần trăm. Hãy thả các chồng cốc càng sát thước càng tốt.
- Khối lượng của một cốc chỉ chính xác tới 4 phần trăm. Khối lượng sai làm cả bốn điểm dịch sang ngang theo cùng một thừa số. Chúng vẫn nằm trên một đường thẳng đi qua gốc tọa độ, nên đồ thị không cho thấy sai số này. Nhưng $b$ sai đúng 4 phần trăm đó. Hãy cân gói lớn hơn, hoặc dùng cân đọc tới \qty{0.1}{g}.
- Chồng cốc lồng lỏng có hình dạng khác một cốc, và vì vậy có $b$ khác. Hãy ấn chặt các cốc vào nhau.
- Không khí chuyển động từ quạt, máy sưởi hay cửa sổ mở làm tăng hoặc giảm tốc độ. Hãy đóng cửa sổ và tắt quạt.

Tập M1 làm bài thực hành này với giấy lọc cà phê ở Chương 4. Tập đó so sánh $F_D = b v^2$ với lực cản tăng tỉ lệ thuận với $v$, bằng đồ thị trên thang logarit.

::: check chk:drg-cases-lab
1. Vì sao đồ thị $y$ theo $t$ cong ở đầu mỗi lần thả, và thẳng ở gần sàn?
2. Chồng chín cốc có khối lượng gấp chín lần một cốc. Dùng bảng để dự đoán tốc độ giới hạn của nó.
3. Vì sao bài thực hành vẽ $v_t^2$ theo $m$, mà không vẽ $v_t$ theo $m$?
4. Một người bạn đo được $v_t = \qty{1.10}{m/s}$ với một cốc \qty{0.60}{g}. Tìm thừa số cản của cốc này.
5. Điện thoại đặt cách tường \qty{2.5}{m}, và các chồng cốc rơi ở phía trước thước \qty{5}{cm}. $b$ của bạn quá lớn hay quá nhỏ?
:::
