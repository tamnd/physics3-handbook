---
title: "Thực hành: các dòng điện trong một mạng điện"
source: content/F3-mathematical-methods-for-physics-i/10-matrices/07-mtx-network-lab.md
source_hash: "ef584318"
translator: agent
reviewed_by: ""
---

Một chương trình đã cho bạn năm dòng điện vòng của phần mở đầu, tới bốn chữ số. Các điện trở thật có biết tới những con số đó không? Trong bài thực hành này bạn lắp mạng điện của @fig:mtx-opening trên một bảng mạch thử, rồi đo từng điện trở và từng hiệu điện thế bằng đồng hồ vạn năng. Sau đó bạn so sánh dòng điện trong mỗi điện trở với nghiệm của hệ. @fig:mtx-lab-setup cho thấy cách bố trí.

::: figure fig:mtx-lab-setup {fig=f3-10-lab-setup width=1}
Cách bố trí của bài thực hành. (a) Mạng điện của @fig:mtx-opening trên một bảng mạch thử, với một vôn kế (màu nhấn) mắc vào hai đầu $R_1$. Vôn kế gần như không lấy dòng điện, nên nó không làm thay đổi mạng điện. (b) Cũng đồng hồ đó ở thang đo điện trở, với một điện trở đã lấy ra khỏi bảng mạch.
:::

::: lab lab:mtx-network (Các dòng điện trong một mạng điện) {kind=home kit=maker}
*Mục tiêu.* Đo dòng điện trong mỗi điện trở của một mạng điện có năm mạch vòng, và so sánh nó với nghiệm của hệ các mạch vòng của mạng.

*Dụng cụ.* Một bảng mạch thử và các dây nối. Tám điện trở với các giá trị ghi của @fig:mtx-opening và dung sai 5 phần trăm: \qty{1.0}{kΩ} (hai cái), \qty{1.5}{kΩ}, \qty{2.2}{kΩ} (hai cái), \qty{3.3}{kΩ}, \qty{4.7}{kΩ} và \qty{6.8}{kΩ}. Một cục pin \qty{9}{V} có kẹp, và một đồng hồ vạn năng số.

*Các bước.*

1. Trước khi cắm mỗi điện trở lên bảng mạch, đo điện trở của nó ở thang \qty{20}{kΩ}. Ghi lại giá trị và vị trí $R_1$ đến $R_8$ mà điện trở đó sẽ được cắm vào.
2. Lắp mạng điện trên bảng mạch. Kiểm tra mỗi chỗ nối theo @fig:mtx-opening a, rồi nối cục pin.
3. Đặt đồng hồ ở thang \qty{20}{V}. Lần lượt đặt hai que đo vào hai đầu của mỗi điện trở, và ghi lại hiệu điện thế. Một số đọc dương cho biết dòng điện đi qua điện trở từ que đỏ sang que đen.
4. Đo hiệu điện thế của cục pin trong khi nó đang nối với mạng điện.
5. Tháo cục pin ra. Tìm dòng điện trong mỗi điện trở bằng $I = V/R$.

Vì sao không đo thẳng các dòng điện, bằng đồng hồ ở thang đo dòng điện? Ở thang đó đồng hồ đưa điện trở riêng của nó, thường khoảng \qty{10}{Ω}, vào mạng điện, và chính các dòng điện bạn muốn đo bị thay đổi. Ở thang đo hiệu điện thế, đồng hồ lấy ít hơn \qty{1}{µA}, và mạng điện hầu như không bị ảnh hưởng. Hãy đo cục pin khi đang có tải, vì hiệu điện thế của pin giảm khi nó cung cấp dòng điện.

::: safety
Chỉ dùng cục pin \qty{9}{V}, không bao giờ dùng một bộ nguồn cắm vào điện lưới. Các dòng điện nhỏ hơn \qty{10}{mA}, và các điện trở vẫn nguội. Tháo cục pin ra trước khi bạn thay đổi mạng điện hay đặt đồng hồ ở thang đo điện trở, và đừng để một dây dẫn nối hai cực của cục pin với nhau.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của mục này là số đọc mô phỏng, không phải một phép đo. Chúng tôi tính chúng cho tám điện trở lệch không quá 4 phần trăm so với giá trị ghi của chúng và một cục pin \qty{9.42}{V} có điện trở trong \qty{1.8}{Ω}. Đồng hồ mô phỏng có một sai số ngẫu nhiên nhỏ ở chữ số cuối. Hãy tự lắp mạng điện của bạn và dùng các số của chính bạn.

Bảng cho giá trị ghi, điện trở đo được $R$ và hiệu điện thế đo được $V$ của mỗi điện trở. Bảng cũng cho dòng điện $V/R$ như được đọc, dòng điện tính từ hệ, và độ chênh lệch giữa hai dòng đó. Cục pin có tải đọc được \qty{9.42}{V}.

| Điện trở | Giá trị ghi (kΩ) | $R$ (kΩ) | $V$ (V) | $V/R$ (mA) | Hệ (mA) | Chênh lệch (phần trăm) |
| --- | --- | --- | --- | --- | --- | --- |
| $R_1$ | 1,0 | 0,990 | 3,68 | 3,717 | 3,729 | $-0{,}31$ |
| $R_2$ | 2,2 | 2,27 | 5,70 | 2,511 | 2,524 | $-0{,}50$ |
| $R_3$ | 1,5 | 1,471 | 3,06 | 2,080 | 2,086 | $-0{,}27$ |
| $R_4$ | 3,3 | 3,40 | 6,33 | 1,862 | 1,868 | $-0{,}34$ |
| $R_5$ | 4,7 | 4,71 | 4,89 | 1,038 | 1,043 | $-0{,}46$ |
| $R_6$ | 1,0 | 1,013 | 1,218 | 1,202 | 1,205 | $-0{,}24$ |
| $R_7$ | 2,2 | 2,22 | 4,49 | 2,023 | 2,030 | $-0{,}39$ |
| $R_8$ | 6,8 | 6,61 | 1,432 | 0,217 | 0,218 | $-0{,}51$ |

*Hệ phương trình.* Lập lại ma trận của @eq:mtx-opening-system với các điện trở đo được, và đặt \qty{9.42}{V} đo được vào vế phải. Phép khử cho các dòng điện vòng \qty{3.729}{mA}, \qty{2.524}{mA}, \qty{4.554}{mA}, \qty{4.772}{mA} và \qty{6.640}{mA}. Dòng điện trong mỗi điện trở là một dòng điện vòng hoặc hiệu của hai dòng điện vòng, như trong @sec:mtx-elimination. Cột "Hệ" cho các dòng điện này theo chiều mà chúng chạy.

*Phép so sánh.* Tám số đọc khớp với hệ trong phạm vi 0,6 phần trăm hoặc tốt hơn (@fig:mtx-lab-results a). Đồng hồ có độ chính xác công bố khoảng 0,5 phần trăm với hiệu điện thế và 0,8 phần trăm với điện trở, nên mỗi $V/R$ chính xác đến khoảng 1 phần trăm. Độ chênh lệch nằm trong phạm vi này.

::: figure fig:mtx-lab-results {fig=f3-10-lab-results width=1}
Các số đọc mô phỏng của @lab:mtx-network. (a) Dòng điện $V/R$ trong mỗi điện trở, như được đọc, theo dòng điện tính từ hệ với các điện trở đo được. Tám chấm nằm trên đường thẳng $y = x$ (nét đứt). (b) Độ chênh lệch giữa số đọc và dòng điện tính được, tính bằng phần trăm. Với các điện trở đo được (màu nhấn), các độ chênh lệch nằm giữa $-0{,}51$ và $-0{,}24$ phần trăm. Với các giá trị ghi (chấm rỗng), chúng lên tới $-2{,}5$ phần trăm, và $+10{,}4$ phần trăm với $R_8$.
:::

*Cùng một dấu.* Cả tám độ chênh lệch đều âm, trung bình $-0{,}38$ phần trăm. Sai số ngẫu nhiên thì phải lệch về cả hai phía. Độ lệch chung cho thấy nguyên nhân là một con số có mặt trong mọi dòng điện tính được: hiệu điện thế của cục pin. Quy tắc vòng quanh mạch vòng 5 với các hiệu điện thế đo được cho $9{,}42 - 6{,}33 - 3{,}06 = \qty{0.03}{V}$ thay vì không, bằng 0,3 phần trăm của cục pin. Bốn mạch vòng còn lại khép kín đến \qty{0.008}{V} hoặc tốt hơn. Vậy số đọc của cục pin có lẽ cao khoảng 0,3 phần trăm, trong phạm vi độ chính xác của đồng hồ, và mỗi dòng điện tính được cũng cao theo.

*Quy tắc nút.* Ở tâm, $R_5$ và $R_6$ đưa vào $1{,}038 + 1{,}202 = \qty{2.240}{mA}$, và $R_7$ và $R_8$ đưa ra $2{,}023 + 0{,}217 = \qty{2.240}{mA}$. Các số đọc tuân theo quy tắc nút. Với các dòng điện vòng thì đương nhiên phải thế, vì chúng được đặt ra như vậy, còn với các số đọc thì không.

*Các giá trị ghi.* Bây giờ giải hệ với các điện trở theo giá trị ghi và cùng \qty{9.42}{V}. Khi đó các dòng điện của $R_1$ đến $R_7$ lệch khỏi số đọc đến 2,5 phần trăm, và dòng điện của $R_8$ lệch 10 phần trăm (@fig:mtx-lab-results b). Dòng điện trong $R_8$ là hiệu $I_4 - I_3$ của hai dòng điện vòng khoảng \qty{4.6}{mA}, và nó chỉ bằng \qty{0.22}{mA}. Một sai số 1 phần trăm chỉ riêng trong $I_3$ khi đó là một sai số khoảng 20 phần trăm trong hiệu. Ở đây bạn gặp lại sự mất chữ số của @sec:mtx-ill-conditioned dưới một dạng mới: một kết quả nhỏ từ hai số lớn. Nếu dùng cả giá trị \qty{9.0}{V} ghi trên nhãn, như trong @fig:mtx-opening, thì các số đọc cao hơn mô hình từ 2 đến 16 phần trăm.

*Bài thực hành cho thấy gì.* Phương pháp dòng điện vòng dự đoán mỗi dòng điện đến độ chính xác của đồng hồ, khi hệ có các điện trở đo được và hiệu điện thế của cục pin khi có tải. Với các giá trị ghi, dự đoán chỉ tốt tới mức dung sai của các linh kiện, và kém hơn nhiều với một dòng điện nhỏ là hiệu của hai dòng điện lớn. @exr:mtx-lab-analysis yêu cầu bạn làm phần phân tích, @exr:mtx-lab-tolerance hỏi dung sai làm dòng điện trong $R_8$ dịch đi bao xa, và @exr:mtx-lab-ammeter đặt một ampe kế vào mạng điện.
