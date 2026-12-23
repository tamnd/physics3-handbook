---
title: "Thực hành: đáp ứng bậc thang của mạch RLC"
source: content/F4-mathematical-methods-for-physics-ii/05-laplace/07-lpl-rlc-lab.md
source_hash: "ef9d4542"
translator: agent
reviewed_by: ""
---

Phần mở đầu đã hỏi tụ điện làm gì khi khóa đóng vào vòng mạch có cuộn cảm. @ex:lpl-rlc-step trả lời bằng hai cực tại $-\alpha \pm i\omega_\mathrm{d}$: dao động vượt quá rồi tắt dần. Liệu có đọc ngược được các cực từ dao động thật không? Chỉ cần hai số. Chu kì cho $\omega_\mathrm{d} = 2\pi/T_\mathrm{d}$, còn mức hạ từ đỉnh này sang đỉnh sau cho $\alpha$. Độ vượt $v_C - V_0$ co lại theo hệ số $e^{-\alpha T_\mathrm{d}}$ sau mỗi chu kì, nên giảm lượng lôga là
$$ \Lambda = \ln\frac{A_1}{A_2} = \alpha\,T_\mathrm{d} , $$ {#eq:lpl-decrement}
trong đó $A_1$ và $A_2$ là chiều cao hai đỉnh cách nhau một chu kì.

## Bài thực hành

::: lab lab:lpl-rlc-step (Các cực của mạch RLC từ đáp ứng bậc thang) {kind=home kit=maker}
*Mục tiêu.* Dùng vi điều khiển đóng \qty{5}{V} vào mạch RLC nối tiếp, rồi ghi dao động của tụ. Tìm $\omega_\mathrm{d}$ từ chu kì và $\alpha$ từ giảm lượng. So các cực $-\alpha \pm i\omega_\mathrm{d}$ với các cực mà $R$, $L$ và $C$ dự đoán.

*Dụng cụ.* Bo mạch Arduino Uno hoặc tương tự, kèm cáp và máy tính. Cuộn cảm \qty{100}{mH}, tụ \qty{1.0}{\mu F} không phải tụ hóa, và điện trở chọn ở bước 2. Hai điện trở \qty{100}{k\Omega}. Bảng mạch thử, dây nối và đồng hồ vạn năng.

*Lắp đặt.* Chân số của bo mạch vừa là nguồn vừa là khóa. Chương trình đặt chân từ \qty{0}{V} lên \qty{5}{V} tại $t = 0$. Chân cấp điện qua điện trở, cuộn cảm và tụ mắc nối tiếp xuống đất, như @fig:lpl-lab-setup. Tụ lên tới \qty{6.75}{V}, vượt tầm đo của đầu vào tương tự. Vì thế hai điện trở \qty{100}{k\Omega} chia đôi điện áp của tụ, và đầu vào A0 đọc điểm giữa. Bo mạch đọc A0 bằng analogRead khoảng mỗi \qty{110}{\mu s}, gần \qty{9}{kHz}, nên mỗi chu kì dao động \qty{477}{Hz} có $19$ mẫu.

*Các bước.*

1. Trước khi bắt đầu, hãy ghi lại dự đoán. Với $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$ và $C = \qty{1.0}{\mu F}$, một chu kì dao động dài bao lâu, và đỉnh đầu tiên cao bao nhiêu?
2. Đo điện trở của cuộn cảm bằng đồng hồ vạn năng. Cuộn \qty{100}{mH} cỡ nhỏ thường tự có từ \qty{100}{\Omega} trở lên, và chân còn thêm vài chục ôm. Chọn điện trở sao cho tổng gần \qty{200}{\Omega}. Nếu riêng cuộn cảm đã lớn hơn, hãy bỏ điện trở và chờ tắt dần mạnh hơn.
3. Lắp mạch theo @fig:lpl-lab-setup. Viết chương trình giữ chân ở \qty{0}{V} trong \qty{100}{ms} rồi đặt lên \qty{5}{V}. Sau đó chương trình lưu 100 số đọc của A0, kèm thời điểm lấy từ micros. Cuối cùng nó gửi các số đọc lên máy tính và đưa chân về \qty{0}{V}.
4. Đổi mỗi số đọc $N$ thành điện áp $v_C = 2 \times N \times \qty{5}{V}/1024$. Lấy giá trị cuối $V_\infty$ là trung bình các số đọc sau \qty{8}{ms}, vì chân có thể cho hơi thấp hơn \qty{5}{V}.
5. Tìm hai điểm cao nhất đầu tiên và điểm thấp nhất giữa chúng. Với mỗi điểm, vẽ parabol qua mẫu cực trị và hai mẫu kề bên, rồi lấy đỉnh parabol làm cực trị.
6. Tìm các thời điểm $v_C$ cắt $V_\infty$ theo chiều đi xuống, bằng đoạn thẳng nối hai mẫu ở hai phía. Lấy $T_\mathrm{d}$ từ hai lần cắt cách nhau một chu kì, hoặc nửa khoảng thời gian giữa hai lần cắt cách nhau hai chu kì.
7. Tính $\Lambda$ từ chiều cao $A_1$ và $A_2$ của hai đỉnh trên $V_\infty$, rồi tính $\alpha = \Lambda/T_\mathrm{d}$ và $\omega_\mathrm{d} = 2\pi/T_\mathrm{d}$. Tìm $\omega_0 = \sqrt{\alpha^2 + \omega_\mathrm{d}^2}$ và điện trở tổng $2L\alpha$, rồi so với $1/\sqrt{LC}$ và tổng điện trở ở bước 2.

::: safety
Giữ dòng ra từ một chân dưới \qty{20}{mA}. Mạch này đạt đỉnh gần \qty{10}{mA}, nhưng chập chân xuống đất có thể kéo dòng lớn hơn nhiều và làm hỏng bo mạch. Hãy rút cáp khi lắp hoặc sửa mạch. Mạch chia điện áp cũng giữ an toàn cho đầu vào khi dao động xuống dưới không sau lúc chân trở về \qty{0}{V}. Tụ hóa có thể hỏng khi điện áp đổi chiều, nên hãy dùng tụ màng hoặc tụ gốm.
:::
:::

## Kết quả

Trang này không có tập dữ liệu đo. Các số đọc dưới đây lấy từ mô hình của @ex:lpl-rlc-step với các giá trị đã nêu $R = \qty{200}{\Omega}$, $L = \qty{100}{mH}$, $C = \qty{1.0}{\mu F}$ và $V_0 = \qty{5.0}{V}$. Đó là giá trị mô hình sau mỗi \qty{110}{\mu s} kể từ lúc đóng khóa, không nhiễu và không làm tròn theo bước đầu vào. Lần đo thật cho số riêng, và mục sau nói chúng có thể lệch ở đâu.

Mẫu cao nhất của đỉnh đầu tiên là \qty{6.7310}{V} tại \qty{1.10}{ms}, thấp hơn đỉnh thật \qty{0.0236}{V}. Các parabol ở bước 5 cho những cực trị sau:

| Cực trị | đỉnh đầu | điểm thấp nhất | đỉnh thứ hai |
| --- | --- | --- | --- |
| thời điểm (ms) | 1,0486 | 2,0983 | 3,1435 |
| $v_C$ (V) | 6,7515 | 4,3841 | 5,2157 |

Vậy $A_1 = \qty{1.7515}{V}$ và $A_2 = \qty{0.2157}{V}$, và $\Lambda = \ln(1{,}7515/0{,}2157) = 2{,}0943$. Các lần cắt \qty{5}{V} theo chiều đi xuống rơi vào \qty{0.6330}{ms}, \qty{2.7271}{ms} và \qty{4.8212}{ms}. Hai chu kì kéo dài \qty{4.1883}{ms}, nên $T_\mathrm{d} = \qty{2.0941}{ms}$ (@fig:lpl-lab-ring).

::: figure fig:lpl-lab-setup {fig=f4-05-lab-setup width=1}
Mạch của bài thực hành. Chân số của bo mạch chuyển từ \qty{0}{V} lên \qty{5}{V} tại $t = 0$. Chân cấp điện qua điện trở $R$, cuộn cảm $L$ cùng điện trở riêng, và tụ $C$ xuống đất. Hai điện trở \qty{100}{k\Omega} chia đôi điện áp của tụ cho đầu vào A0.
:::

::: figure fig:lpl-lab-ring {fig=f4-05-lab-ring width=1}
Dao động trong bài thực hành, lấy từ mô hình với các giá trị đã nêu, không phải từ phép đo. (a) Điện áp trên tụ (đường liền) và giá trị sau mỗi \qty{110}{\mu s} (chấm), với mức \qty{5}{V} (nét đứt). (b) Chiều cao các cực trị trên hoặc dưới \qty{5}{V} theo thời gian, trên thang lôga. Chúng bám theo $\qty{5}{V}\,e^{-\alpha t}$, đường thẳng trên thang này, và giảm theo hệ số $e^{-\pi/3} = 0{,}351$ sau mỗi nửa chu kì.
:::

Hai số này cho $\alpha = 2{,}0943/\qty{2.0941}{ms} = \qty{1000.1}{s^{-1}}$ và $\omega_\mathrm{d} = 2\pi/T_\mathrm{d} = \qty{3000.4}{s^{-1}}$. Các cực là $(-1000{,}1 \pm 3000{,}4i)\,\unit{s^{-1}}$. Khi đó $\omega_0 = \qty{3162.7}{s^{-1}}$, so với $1/\sqrt{LC} = \qty{3162.3}{s^{-1}}$, và điện trở tổng là $2L\alpha = \qty{200.0}{\Omega}$.

## Bài thực hành cho thấy gì

Phương pháp trả lại các cực của mô hình với sai lệch trong \qty{0.02}{\%}. Vậy trong lần đo thật, độ lệch lớn hơn đến từ mạch chứ không từ cách đọc. Linh kiện thường lệch \qty{5}{\%} hoặc \qty{10}{\%} so với giá trị ghi trên vỏ. Độ dịch của $C$ hay $L$ làm $\omega_0$ dời đi, và phép khớp cho biết dời bao nhiêu. Cuộn cảm lõi sắt hay lõi ferit còn mất năng lượng trong lõi, và phần mất này tác dụng như điện trở thêm vào. Nếu $2L\alpha$ lớn hơn điện trở đo ở bước 2, lõi là nguyên nhân khả dĩ nhất.

Mạch chia điện áp cũng gây chút mất mát. Điện trở \qty{200}{k\Omega} mắc song song với tụ cộng thêm $1/(2 \times \qty{200}{k\Omega} \times \qty{1.0}{\mu F}) = \qty{2.5}{s^{-1}}$ vào $\alpha$, tức một phần tư phần trăm. Đầu vào làm tròn $v_C$ theo bước \qty{9.8}{mV}, nên đỉnh thứ hai cao \qty{0.22}{V} mang khoảng \qty{2}{\%} sai số làm tròn. Vì thế bài thực hành chỉ dùng hai đỉnh đầu.

Vì sao phải khớp parabol? Gần đỉnh, đường cong phẳng, nên mẫu lệch nửa bước chỉ đọc thấp hơn chút ít. Riêng mẫu cao nhất cho đỉnh đầu thấp hơn \qty{1.3}{\%}. Ở đây đỉnh thứ hai cũng đọc thấp gần như vậy, nên $\Lambda$ đúng tới \qty{0.1}{\%}. Đó là may mắn, vì nó tùy vào chỗ các mẫu rơi xuống. Parabol qua ba mẫu xóa phần lớn sai số ở từng đỉnh, ở đây chỉ còn \qty{0.2}{\%}. Gần chỗ cắt, đường cong dốc và gần như thẳng, nên đoạn thẳng nối hai mẫu cho thời điểm khá chính xác.

Các cực chứa mọi thông tin về đáp ứng bậc thang. Từ $\alpha$ và $\omega_\mathrm{d}$, @ex:lpl-rlc-step dự đoán cả đường cong, đỉnh tại $\pi/\omega_\mathrm{d}$ và giá trị cuối. Đó là công dụng của hàm truyền: hai số trong mặt phẳng $s$ đại diện cho toàn bộ đáp ứng.

::: check chk:lpl-rlc-lab
1. Phép khớp cho $\alpha = \qty{1500}{s^{-1}}$ với $L = \qty{100}{mH}$. Điện trở tổng của vòng mạch bằng bao nhiêu?
2. Vì sao bài thực hành tinh chỉnh các đỉnh bằng parabol, còn các lần cắt bằng đoạn thẳng?
3. Mỗi chu kì của dao động \qty{2}{kHz} có bao nhiêu mẫu analogRead? Bài thực hành còn đọc được các đỉnh không?
:::
