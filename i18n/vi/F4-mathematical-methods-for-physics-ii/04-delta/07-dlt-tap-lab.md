---
title: "Thực hành: tiếng ngân của chiếc ly"
source: content/F4-mathematical-methods-for-physics-ii/04-delta/07-dlt-tap-lab.md
source_hash: "ffad9e55"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã hỏi vì sao cú đẩy gần như không có bề dài lại làm chiếc ly ngân suốt một giây. @sec:dlt-response đã trả lời: cú gõ là cú hích, và ly đáp lại bằng đáp ứng xung, tức tổng các âm tắt dần. Bài thực hành này ghi lại câu trả lời ấy bằng điện thoại. Tần số của mỗi mode đọc từ phổ của tiếng ngân, còn thời gian tắt dần đọc từ chỗ đỉnh của mode hạ xuống. Theo @eq:dlt-impulse-response, mỗi mode tắt dần theo
$$ A(t) = A_0\,e^{-t/\tau} , \qquad \tau = \frac{1}{\gamma} = \frac{2Q}{\omega_0} , $$ {#eq:dlt-mode-decay}
nên đường thẳng qua $\ln A$ theo $t$ cho $\tau$, và cùng với tần số, nó cho $Q$.

## Bài thực hành

::: lab lab:dlt-glass-ring (Tần số và thời gian tắt dần của chiếc ly đang ngân) {kind=home kit=phone}
*Mục tiêu.* Ghi tiếng ngân của ly rượu vang sau khi gõ bằng bút chì. Tìm tần số của hai mode mạnh nhất, rồi tìm thời gian tắt dần và hệ số phẩm chất của từng mode bằng phép khớp đường thẳng. Sau đó kiểm tra xem độ dài cú gõ làm gì với trọng số của các mode.

*Dụng cụ.* Điện thoại có phyphox [@staacks2018], hoặc ứng dụng bất kì lưu được âm thanh thành tệp WAV. Ly rượu vang mỏng có chân. Bút chì có cục tẩy ở đầu. Máy tính có bảng tính hoặc chương trình ngắn tính biến đổi rời rạc, như ở Chương 3. Khăn mềm và căn phòng yên tĩnh.

*Lắp đặt.* Đặt ly lên khăn trên mặt bàn. Đặt điện thoại trên bàn sao cho micrô cách thân ly khoảng \qty{10}{cm}, như hình (a) của @fig:dlt-opening. Một tay giữ chân ly để thân ly ngân tự do.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán: đầu nào của bút chì làm các nốt cao nổi lên rõ hơn, đầu chì hay đầu tẩy?
2. Bắt đầu ghi âm. Gõ vào miệng ly một lần bằng cạnh đầu chì, rồi giữ yên cho tới khi tiếng ngân tắt hẳn. Dừng ghi âm.
3. Cắt bản ghi lấy \qty{1.0}{s} đầu tiên sau cú gõ. Tính độ lớn biến đổi của nó từ \qty{0}{Hz} tới \qty{3}{kHz}, và đọc tần số của hai đỉnh mạnh nhất.
4. Cắt từ bản ghi các cửa sổ dài \qty{0.10}{s}, có tâm tại các thời điểm $t$ trong các bảng dưới đây. Với mỗi cửa sổ và mỗi mode, đọc chiều cao đỉnh trong biến đổi. Chia mọi chiều cao cho chiều cao đầu tiên của mode mạnh nhất.
5. Với mỗi mode, khớp đường thẳng $\ln A = a - t/\tau$ bằng bình phương tối thiểu, như trong F2. Từ độ dốc, tìm $\tau$ và độ bất định chuẩn, rồi tìm biên độ ban đầu $A_0 = e^a$.
6. Tính $Q = \pi f\tau$ cho mỗi mode, và bề rộng vạch $1/\pi\tau$ tính bằng héc.
7. Gõ vào cùng chỗ bằng đầu tẩy, rồi lặp lại bước 4 và 5. So sánh tỉ số $A_{0,2}/A_{0,1}$ của các biên độ ban đầu với tỉ số sau cú gõ bằng đầu chì.

::: safety
Gõ nhẹ, với lực như khi gõ cửa bằng một ngón tay. Cú đập mạnh hay cú gõ lên ly đã nứt có thể làm vỡ ly, và mảnh vỡ gây đứt tay. Hãy dùng chiếc ly mà bạn được phép làm vỡ, giữ khăn bên dưới, và để mặt trẻ em tránh xa thân ly. Nếu ly vỡ, hãy gom mảnh bằng chổi và hót rác, không dùng tay.
:::
:::

## Kết quả

Các số đọc trong mục này là số mô phỏng: máy tính tạo ra chúng để cho thấy bài thực hành loại này cho kết quả ra sao. Máy dùng chiếc ly có các mode tại \qty{880.4}{Hz} và \qty{2311}{Hz}, với thời gian tắt dần \qty{0.40}{s} và \qty{0.15}{s}. Máy thêm $2\,\%$ nhiễu vào mỗi chiều cao, cùng chút tiếng ù của phòng. Phổ của giây đầu tiên có hai đỉnh mạnh nhất tại \qty{880.4}{Hz} và \qty{2311}{Hz}, theo tỉ số $2{,}625$ (@fig:dlt-glass-ring).

Mode mạnh nhất, tại \qty{880.4}{Hz}, ngân đủ lâu để đọc mỗi \qty{0.1}{s} trong một giây:

| $t$ (s) | 0,05 | 0,15 | 0,25 | 0,35 | 0,45 | 0,55 | 0,65 | 0,75 | 0,85 | 0,95 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A_1$ | 1,000 | 0,786 | 0,635 | 0,485 | 0,361 | 0,290 | 0,223 | 0,177 | 0,133 | 0,107 |

Mode tại \qty{2311}{Hz} tắt nhanh hơn, nên được đọc mỗi \qty{0.05}{s} trong nửa giây:

| $t$ (s) | 0,05 | 0,10 | 0,15 | 0,20 | 0,25 | 0,30 | 0,35 | 0,40 | 0,45 | 0,50 | 0,55 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| $A_2$ | 0,414 | 0,309 | 0,213 | 0,154 | 0,104 | 0,083 | 0,052 | 0,041 | 0,028 | 0,020 | 0,014 |

Phép khớp cho độ dốc $-1/\tau_1 = \qty{-2.514}{s^{-1}}$ với độ bất định chuẩn \qty{0.022}{s^{-1}}, và $-1/\tau_2 = \qty{-6.784}{s^{-1}}$ với \qty{0.074}{s^{-1}} (@fig:dlt-glass-decay). Các điểm tản quanh đường thẳng $0{,}020$ và $0{,}039$ theo $\ln A$. Vậy thời gian tắt dần là $\tau_1 = \qty{0.3977}{s}$ với \qty{0.0035}{s}, và $\tau_2 = \qty{0.1474}{s}$ với \qty{0.0016}{s}. Các biên độ ban đầu là $A_{0,1} = 1{,}152$ và $A_{0,2} = 0{,}593$, theo tỉ số $0{,}515$.

::: figure fig:dlt-glass-ring {fig=f4-04-glass-ring width=1}
Tiếng ngân mô phỏng của bài thực hành. (a) Âm thanh theo thời gian trong \qty{1.0}{s}, vẽ dưới dạng đường bao, với cú gõ tại $t = 0$. (b) \qty{10}{ms} đầu tiên, nơi các dao động nhanh của mode thứ hai chồng lên mode thứ nhất. (c) Độ lớn biến đổi của giây đầu tiên trên thang lôgarit. Các đỉnh nằm tại \qty{880.4}{Hz} và \qty{2311}{Hz}, còn tiếng ù của phòng tại \qty{50}{Hz}.
:::

::: figure fig:dlt-glass-decay {fig=f4-04-glass-decay width=1}
Sự tắt dần của hai mode. (a) $\ln A$ theo $t$ cho mode tại \qty{880.4}{Hz} (chuỗi 1, chấm) và mode tại \qty{2311}{Hz} (chuỗi 2, vòng tròn rỗng), cùng các đường khớp. (b) Phần dư của các phép khớp theo $\ln A$, với cùng kí hiệu.
:::

Với $Q = \pi f\tau$, mode mạnh nhất có $Q_1 = 1100$ với độ bất định chuẩn $10$, và mode thứ hai có $Q_2 = 1070$ với $12$. Vạch của chúng rộng $1/\pi\tau_1 = \qty{0.800}{Hz}$ và $1/\pi\tau_2 = \qty{2.16}{Hz}$. Sau cú gõ bằng đầu tẩy, tỉ số $A_{0,2}/A_{0,1}$ là $0{,}036$, so với $0{,}515$ sau cú gõ bằng đầu chì.

## Bài thực hành cho thấy gì

Mỗi mode tắt dần theo đúng một hàm mũ, như đáp ứng xung cho biết: phần dư không uốn thành đường cong mà chỉ tản ngẫu nhiên. Hai mode có $Q$ gần bằng nhau, nên mode cao tắt nhanh hơn, tỉ lệ với chu kì của nó. Vì thế tiếng ngân của chiếc ly kết thúc ở nốt thấp nhất.

Phổ của một giây không cho thấy bề rộng vạch. Cửa sổ \qty{1.0}{s} cho biến đổi theo các bước \qty{1.0}{Hz} (Chương 3), rộng hơn vạch \qty{0.80}{Hz}. Sự tắt dần cho bề rộng thay vào đó, vì bề rộng vạch và thời gian tắt dần là một cặp biến đổi. Vạch rộng $\gamma/\pi$ héc ứng với sự tắt dần $e^{-\gamma t}$. Vậy phép khớp $\ln A$ đọc bề rộng mịn hơn mức phổ làm được.

Cú gõ bằng đầu tẩy kiểm tra phần cuối của @sec:dlt-response. Cú gõ dài khoảng \qty{1}{ms} có trọng số $0{,}443$ tại \qty{880}{Hz} và $0{,}0275$ tại \qty{2311}{Hz}, còn cú gõ bằng đầu chì có $0{,}993$ và $0{,}951$. Khi đó tỉ số các biên độ ban đầu phải giảm theo thừa số $(0{,}0275/0{,}443)/(0{,}951/0{,}993) = 0{,}065$, từ $0{,}515$ xuống $0{,}033$. Giá trị đo $0{,}036$ khá gần, nhưng phép thử này còn thô. Trọng số tại \qty{2311}{Hz} nằm gần một điểm không của phổ cú gõ, nên đổi nhanh theo độ dài cú gõ. Cú gõ \qty{0.95}{ms} cho tỉ số $0{,}050$, còn cú gõ \qty{1.05}{ms} cho $0{,}014$. Tần số và thời gian tắt dần không đổi, đúng như đáp ứng xung cho biết: cú gõ chỉ chọn trọng số.

::: check chk:dlt-glass-lab
1. Vì sao tiếng ngân của chiếc ly kết thúc ở nốt thấp nhất, dù hai mode có $Q$ gần bằng nhau?
2. Bản ghi phải dài bao nhiêu để thấy được vạch của mode mạnh nhất ngay trên phổ, không cần phép khớp?
3. Cú gõ bằng đầu chì kéo dài \qty{0.30}{ms} thay vì \qty{0.10}{ms}. Tỉ số các đỉnh có đổi nhiều không?
:::
