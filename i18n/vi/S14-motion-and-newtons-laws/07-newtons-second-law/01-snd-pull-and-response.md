---
title: Một lực kéo và một sự đáp lại
source: content/S14-motion-and-newtons-laws/07-newtons-second-law/01-snd-pull-and-response.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Ở @sec:inr-force một hợp lực đã làm thay đổi vận tốc của một cái hộp. Mục này hỏi: thay đổi bao nhiêu? Một thí nghiệm trên lớp kéo một xe đẩy bằng một lực đều và đo gia tốc của nó. Sau đó thí nghiệm thay đổi lực kéo, rồi thay đổi khối lượng của xe đẩy.

## Một lực kéo đều

@fig:snd-class-setup cho thấy cách lắp đặt. Một xe đẩy động lực học chạy trên một đường ray nằm ngang. Các bánh xe của nó quay trên ổ bi, nên lực ma sát tác dụng lên xe đẩy nhỏ so với các lực kéo của mục này, và ta bỏ qua nó. Một cảm biến lực được gắn chặt trên nóc xe đẩy. Một học sinh dùng một sợi dây kéo cái móc của cảm biến dọc theo đường ray. Cô nhìn số đọc của cảm biến trên một màn hình và giữ nó đều nhất có thể. Một cảm biến chuyển động ở cuối đường ray đọc vận tốc của xe đẩy sau mỗi \qty{0.1}{s}.

::: figure fig:snd-class-setup {fig=s14-07-class-setup width=1}
Thí nghiệm trên lớp, không theo tỉ lệ. Cảm biến lực đi cùng xe đẩy và đọc lực kéo của sợi dây lên xe đẩy. Cảm biến chuyển động đọc vận tốc của xe đẩy. Các thanh kim loại đặt trên xe đẩy làm thay đổi khối lượng của nó.
:::

Xe đẩy cùng với cảm biến lực có khối lượng \qty{0.500}{kg}, và mỗi thanh kim loại thêm vào \qty{0.250}{kg}. Xe đẩy xuất phát từ trạng thái đứng yên, và mỗi lần chạy kết thúc khi xe đẩy đã đi được \qty{1.0}{m}. Các số đọc trong mục này là số đọc mô phỏng: một máy tính đã tạo ra chúng từ các quy tắc mà mục này tìm ra, và thêm vào các sai số ngẫu nhiên có cỡ như một lớp học thật gặp phải.

@fig:snd-one-run cho thấy một lần chạy. Ở hình (a) số đọc của cảm biến lực dao động một chút, vì không bàn tay nào kéo đều một cách hoàn hảo. Giá trị trung bình của nó trong lần chạy là \qty{0.295}{N}. Ở hình (b) các số đọc vận tốc nằm gần một đường thẳng. Một đồ thị vận tốc - thời gian thẳng có nghĩa là một gia tốc không đổi, và độ dốc của nó là gia tốc (@sec:acc-velocity-graphs). Đường khớp với các số đọc có độ dốc \qty{0.60}{m/s^2}.

::: figure fig:snd-one-run {fig=s14-07-one-run width=1}
Một lần chạy của thí nghiệm trên lớp (số đọc mô phỏng). (a) Lực kéo của sợi dây lên xe đẩy theo thời gian, với giá trị trung bình của nó là một đường nét đứt. (b) Vận tốc của xe đẩy theo thời gian, với đường thẳng khớp với các số đọc.
:::

Vậy một lực kéo đều không cho một vận tốc đều. Nó cho một gia tốc đều: vận tốc tăng thêm cùng một lượng trong mỗi giây, chừng nào lực kéo còn kéo dài. Đây là kết quả thứ nhất của thí nghiệm.

## Lực kéo gấp đôi

Trong phần A của thí nghiệm, khối lượng giữ ở \qty{0.500}{kg}, và học sinh kéo với năm lực đều khác nhau. Với mỗi lần chạy, bảng cho lực kéo trung bình $F$ và gia tốc $a$ từ độ dốc của đồ thị vận tốc - thời gian.

| Lần chạy | Lực kéo $F$ (N) | Gia tốc $a$ (m/s²) | $a/F$ (m/s² cho mỗi N) |
| --- | --- | --- | --- |
| A1 | 0,101 | 0,20 | 1,98 |
| A2 | 0,202 | 0,40 | 1,98 |
| A3 | 0,295 | 0,60 | 2,03 |
| A4 | 0,409 | 0,82 | 2,00 |
| A5 | 0,498 | 0,98 | 1,97 |

@fig:snd-a-against-f vẽ gia tốc theo lực kéo. Các điểm nằm gần một đường thẳng đi qua gốc tọa độ. Hãy so sánh lần chạy A2 và A4: lực kéo của A4 gần gấp đôi lực kéo của A2, và gia tốc của nó cũng lớn gần gấp đôi. Cột cuối cùng nói cùng điều đó theo một cách khác. Tỉ số $a/F$ gần bằng 2,0 trong mọi lần chạy, trong khi lực kéo tăng lên năm lần.

::: figure fig:snd-a-against-f {fig=s14-07-a-against-f width=1}
Phần A của thí nghiệm trên lớp (số đọc mô phỏng): gia tốc của xe đẩy theo lực kéo, khi khối lượng không đổi. Các thanh cho thấy độ bất định của mỗi gia tốc. Đường thẳng được khớp với năm điểm; hãy xem nó cắt trục thẳng đứng ở đâu.
:::

Đường khớp có độ dốc \qty{1.98}{m/s^2} cho mỗi niutơn, và nó cắt trục tại \qty{0.005}{m/s^2}. Giá trị này nhỏ hơn nhiều so với độ bất định của mỗi điểm, nên đường thẳng đi qua gốc tọa độ trong phạm vi sai số. Không có lực kéo thì không có gia tốc, như định luật 1 Newton nói. Khi một đại lượng bằng một số cố định nhân với một đại lượng khác, đại lượng thứ nhất *tỉ lệ thuận* với đại lượng thứ hai. Vậy khi khối lượng không đổi, gia tốc tỉ lệ thuận với lực kéo:
$$ a \propto F. $$
Kí hiệu $\propto$ đọc là "tỉ lệ với". Lực kéo gấp đôi cho gia tốc gấp đôi, và lực kéo gấp ba cho gia tốc gấp ba.

## Khối lượng gấp đôi

Trong phần B, học sinh giữ lực kéo gần \qty{0.40}{N} và đặt từ 0 tới 4 thanh lên xe đẩy. Cột cuối cùng nhân khối lượng với gia tốc.

| Lần chạy | Khối lượng $m$ (kg) | Lực kéo $F$ (N) | Gia tốc $a$ (m/s²) | $m a$ (kg m/s²) |
| --- | --- | --- | --- | --- |
| B1 | 0,50 | 0,394 | 0,80 | 0,40 |
| B2 | 0,75 | 0,398 | 0,52 | 0,39 |
| B3 | 1,00 | 0,404 | 0,40 | 0,40 |
| B4 | 1,25 | 0,402 | 0,33 | 0,41 |
| B5 | 1,50 | 0,396 | 0,26 | 0,39 |

Một khối lượng lớn hơn cho một gia tốc nhỏ hơn. Từ B1 tới B3 khối lượng tăng gấp đôi, và gia tốc giảm từ 0,80 xuống \qty{0.40}{m/s^2}, còn một nửa. Từ B1 tới B5 khối lượng tăng gấp ba, và gia tốc giảm còn khoảng một phần ba. Ở @fig:snd-a-against-m (a) các điểm của $a$ theo $m$ nằm trên một đường cong, không phải trên một đường thẳng, và khó kiểm tra một đường cong bằng mắt. Vì vậy hình (b) vẽ $a$ theo $1/m$, số 1 chia cho khối lượng. Bây giờ các điểm nằm gần một đường thẳng đi qua gốc tọa độ.

::: figure fig:snd-a-against-m {fig=s14-07-a-against-m width=1 interactive=snd-a-against-m}
Phần B của thí nghiệm trên lớp (số đọc mô phỏng), với cùng một lực kéo lên một khối lượng ngày càng lớn. (a) Gia tốc theo khối lượng: các điểm giảm dần dọc theo một đường cong. (b) Cùng các gia tốc đó theo 1 chia cho khối lượng: các điểm nằm gần một đường thẳng đi qua gốc tọa độ.
:::

Vậy khi lực kéo không đổi, gia tốc tỉ lệ thuận với $1/m$:
$$ a \propto \frac{1}{m}. $$
Ta nói rằng $a$ *tỉ lệ nghịch* với $m$. Khối lượng gấp đôi cho gia tốc bằng một nửa. Cột cuối cùng của bảng cho thấy điều đó theo một cách khác. Tích $m a$ giữ gần bằng 0,40 trong mọi lần chạy, cùng con số với lực kéo tính bằng niutơn.

## Lực kéo và khối lượng cùng nhau

Hai kết quả gộp lại thành một quy tắc: gia tốc tỉ lệ thuận với lực kéo chia cho khối lượng,
$$ a \propto \frac{F}{m}. $$
Hãy thử với lần chạy A3. Lực kéo chia cho khối lượng là $0{,}295 / 0{,}500 = 0{,}590$, và gia tốc đo được là \qty{0.60}{m/s^2}. Với các đơn vị này, quy tắc còn hơn một phép tỉ lệ: gia tốc tính bằng m/s² bằng lực kéo tính bằng niutơn chia cho khối lượng tính bằng kilôgam. @sec:snd-law cho thấy đây không phải là một sự tình cờ, và biến quy tắc thành một định luật.

@fig:snd-cart cho thấy quy tắc này hoạt động với xe đẩy của lớp học. Một lực kéo \qty{0.40}{N} lên \qty{0.50}{kg} cho \qty{0.80}{m/s^2}. Lực kéo gấp đôi, \qty{0.80}{N}, làm cho đường vận tốc - thời gian dốc gấp đôi, \qty{1.6}{m/s^2}. Khối lượng gấp đôi, \qty{1.00}{kg}, làm cho nó dốc bằng một nửa, \qty{0.40}{m/s^2}. Điều này trả lời câu hỏi dự đoán ở đầu chương. Trong hình động, bạn đặt lực kéo và khối lượng, và đồ thị được vẽ ra khi xe đẩy chuyển động.

::: figure fig:snd-cart {fig=s14-07-cart width=1 interactive=snd-cart}
(a) Xe đẩy sau những khoảng thời gian bằng nhau dưới một lực kéo đều: khoảng cách giữa các hình tăng lên. (b) Vận tốc theo thời gian cho ba cách đặt lực kéo và khối lượng. Hãy so sánh độ dốc của ba đường thẳng.
:::

::: example ex:snd-proportion (Một lực kéo mới lên một khối lượng mới)
Một lực kéo đều $F_1 = \qty{0.30}{N}$ cho xe đẩy của lớp học, có khối lượng $m_1 = \qty{0.50}{kg}$, một gia tốc $a_1 = \qty{0.60}{m/s^2}$. Học sinh đặt hai thanh lên xe đẩy, để khối lượng của nó là $m_2 = \qty{1.00}{kg}$, và kéo với $F_2 = \qty{0.45}{N}$. Tìm gia tốc mới. Bỏ qua lực ma sát.

Lực kéo tăng lên $F_2 / F_1 = 1{,}5$ lần, nên gia tốc tăng lên 1,5 lần. Khối lượng tăng lên 2 lần, nên gia tốc giảm đi 2 lần. Gộp lại,
$$ a_2 = a_1 \times \frac{F_2}{F_1} \times \frac{m_1}{m_2} = \qty{0.45}{m/s^2}. $$

Kiểm tra: lực kéo chia cho khối lượng là $0{,}45 / 1{,}00 = 0{,}45$, cùng con số đó. @sec:snd-law cho cách làm ngắn hơn này.
:::

::: check chk:snd-pull-and-response
1. Một xe đẩy có một hợp lực đều tác dụng lên nó. Hãy phác họa đồ thị vận tốc - thời gian của nó. Vận tốc hay gia tốc của nó là không đổi?
2. Một lực kéo đều \qty{0.20}{N} cho một xe đẩy một gia tốc \qty{0.50}{m/s^2}. Tìm gia tốc của cùng xe đẩy đó với một lực kéo \qty{0.60}{N}.
3. Cùng một lực kéo đều tác dụng lên một xe đẩy \qty{2.0}{kg} và lên một xe đẩy \qty{4.0}{kg}. Xe đẩy thứ nhất có gia tốc \qty{0.80}{m/s^2}. Tìm gia tốc của xe thứ hai.
4. Vì sao phần B vẽ gia tốc theo $1/m$, mà không chỉ theo $m$?
5. Một người bạn nói: "Trong lần chạy A3 lực kéo đều, nên xe đẩy chuyển động với tốc độ đều." Hãy dùng @fig:snd-one-run để trả lời.
:::
