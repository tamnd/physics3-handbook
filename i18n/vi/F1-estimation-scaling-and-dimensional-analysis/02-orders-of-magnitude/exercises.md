---
title: Bài tập
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/exercises.md
source_hash: "978bdaef"
translator: agent:f1
reviewed_by: ""
---

## Lũy thừa của mười

::: exercise exr:oom-prefixes {level=1 kind=computation}
Viết mỗi đại lượng với tiền tố SI cho một số từ 1 đến 1000: (a) $4.7 \times 10^{-6}$ m, (b) $3.2 \times 10^{10}$ W, (c) $5.97 \times 10^{24}$ kg, (d) $1.6 \times 10^{-19}$ C. Với (c), trước hết hãy viết khối lượng theo gam.
:::

::: exercise exr:oom-order-rule {level=1 kind=computation}
Tìm bậc độ lớn của $2.5 \times 10^{3}$, $3.5 \times 10^{3}$, $9.9 \times 10^{-4}$ và $7.8 \times 10^{-12}$ bằng quy tắc $\sqrt{10}$, và bằng quy tắc chỉ lấy số mũ. Với những số nào thì hai quy tắc cho kết quả khác nhau? Mỗi đáp số của quy tắc thứ hai lệch bao nhiêu lần?
:::

::: exercise exr:oom-atoms-body {level=2 kind=estimation}
Ước lượng số nguyên tử trong một người nặng 70 kg. Coi cơ thể là nước, $\mathrm{H_2O}$, với khối lượng mol 0,018 kg/mol và ba nguyên tử trong mỗi đơn vị. (a) Tìm số nguyên tử và bậc độ lớn của nó. (b) Cơ thể có một ít nguyên tử cacbon, nitơ và các nguyên tử khác nặng hơn các nguyên tử của nước. Điều đó làm số thật lớn hơn hay nhỏ hơn? (c) Bao nhiêu hạt cát của @ex:oom-sand-atoms có cùng số nguyên tử đó?
:::

## Thang logarit

::: exercise exr:oom-kepler-loglog {level=1 kind=data}
@fig:oom-exr-read-log là một đồ thị log-log của chu kì quỹ đạo của mỗi hành tinh theo bán trục lớn của quỹ đạo, lấy từ `nasa-planets`. (a) Đọc bán trục lớn và chu kì của Sao Hỏa và của Sao Hải Vương từ đồ thị. (b) Tìm hệ số góc của đường thẳng qua hai điểm đó. (c) So sánh hệ số góc với 3/2, số mũ của định luật thứ ba của Kepler.
:::

::: figure fig:oom-exr-read-log {fig=f1-02-exr-read-log width=0.8}
Chu kì quỹ đạo của tám hành tinh theo bán trục lớn của quỹ đạo, trên các trục logarit, lấy từ `nasa-planets`, cho @exr:oom-kepler-loglog. Các điểm của Sao Hỏa và Sao Hải Vương là các vòng tròn rỗng.
:::

::: exercise exr:oom-decibel {level=1 kind=computation}
Dùng @eq:oom-decibel. (a) Một máy tạo ra 70 dB. Mười máy như vậy cùng chạy tạo ra bao nhiêu? (b) Cường độ âm ở 85 dB, mức mà nghe lâu có thể làm hại thính giác, lớn hơn ở 70 dB bao nhiêu lần? (c) Một buổi bắn pháo hoa tạo ra 150 dB. Tìm cường độ âm của nó theo W/m².
:::

::: exercise exr:oom-loglog-slopes {level=2 kind=computation}
@fig:oom-exr-loglog cho thấy ba đường thẳng A, B và C trên một đồ thị log-log. (a) Tìm hệ số góc của mỗi đường. (b) Viết mỗi đường dưới dạng một luật lũy thừa $y = A x^{p}$, với $A$ đọc tại $x = 1$. (c) Đường nào có thể là thể tích của một hình lập phương theo độ dài cạnh của nó, trong một hệ đơn vị nào đó?
:::

::: figure fig:oom-exr-loglog {fig=f1-02-exr-loglog width=0.8}
Ba luật lũy thừa trên các trục logarit, cho @exr:oom-loglog-slopes: các đường A, B và C, với $x$ từ 1 đến 100. Các đường lưới nằm ở mỗi lũy thừa của mười.
:::

::: exercise exr:oom-slide-rule {level=2 kind=derivation}
Một thước logarit nhân bằng hai thang logarit, C và D, mỗi thang từ 1 đến 10. Ở @fig:oom-exr-slide-rule, số 1 của thang C được đặt tại số 2 của thang D. (a) Thang D chỉ số nào bên dưới số 3,5 của thang C? (b) Hãy chứng tỏ bằng @eq:oom-power-line, hoặc bằng quy tắc $\log_{10}(ab) = \log_{10} a + \log_{10} b$, vì sao thước logarit thực hiện được phép nhân. (c) Bạn đặt thước thế nào để chia 8 cho 4? (d) Làm thế nào một thang từ 1 đến 10 tìm được $20 \times 350$?
:::

::: figure fig:oom-exr-slide-rule {fig=f1-02-exr-slide-rule width=1}
Các thang C và D của một thước logarit, cho @exr:oom-slide-rule. Số 1 của thang C nằm tại số 2 của thang D, và con chạy nằm tại số 3,5 của thang C.
:::

## Các thang và các hằng số

::: exercise exr:oom-light-times {level=1 kind=computation}
Tìm thời gian ánh sáng đi tới Trái Đất từ (a) Mặt Trăng, cách $3.84 \times 10^{8}$ m, (b) Mặt Trời, cách $1.496 \times 10^{11}$ m, và (c) Sao Hải Vương, cách khoảng $4.5 \times 10^{12}$ m. (d) Tìm thời gian ánh sáng đi qua đĩa của Dải Ngân Hà, $10^{21}$ m, tính bằng năm. Đặt bốn thời gian đó lên thang ở @fig:oom-ladder-time.
:::

::: exercise exr:oom-planck-energy {level=2 kind=computation}
Máy Va chạm Hadron Lớn (LHC) tạo ra các va chạm của proton với năng lượng 13,6 TeV, trong đó $1\ \mathrm{eV} = \qty{1.602e-19}{J}$. (a) Tìm năng lượng đó theo jun. (b) Nó thấp hơn năng lượng Planck ở @ex:oom-planck-length bao nhiêu bậc độ lớn? (c) Năng lượng của một va chạm tăng gần tỉ lệ với kích thước của vòng. Một vòng cùng loại phải lớn bao nhiêu để đạt tới năng lượng Planck? Vòng của LHC có chu vi 27 km.
:::

::: exercise exr:oom-gravity-electric {level=2 kind=computation}
Một electron và một proton hút nhau bằng hấp dẫn, $F_\mathrm{g} = G m_\mathrm{e} m_\mathrm{p}/r^{2}$, và bằng lực điện, $F_\mathrm{e} = e^{2}/(4\pi\varepsilon_0 r^{2})$. (a) Tìm tỉ số $F_\mathrm{g}/F_\mathrm{e}$. Vì sao nó không phụ thuộc vào $r$? (b) Hai lực cách nhau bao nhiêu bậc độ lớn? (c) Vì sao hấp dẫn là lực giữ các hành tinh và các ngôi sao lại với nhau, dù nó là một lực yếu như vậy?
:::

## Bài thực hành

::: exercise exr:oom-leaf-spots {level=2 kind=data}
Dưới một cái cây vào một ngày nắng, mặt đất có nhiều đốm sáng (@fig:oom-exr-leaf-spots). Các khe giữa lá cây có đủ mọi hình dạng, nhưng các đốm sáng đều là các elip có cùng một hình dạng. Một đốm có bề ngang 6,0 cm theo chiều ngắn và 6,9 cm theo chiều dài. (a) Vì sao các đốm là elip chứ không có hình dạng của các khe? (b) Dùng góc trông của Mặt Trời, 0,00930 rad, để tìm khoảng cách từ khe đến đốm dọc theo tia sáng. (c) Tỉ số của trục ngắn và trục dài là sin của độ cao của Mặt Trời trên đường chân trời. Tìm độ cao của Mặt Trời theo độ, và độ cao của khe so với mặt đất.
:::

::: figure fig:oom-exr-leaf-spots {fig=f1-02-exr-leaf-spots width=0.8}
Các đốm sáng dưới một cái cây, cho @exr:oom-leaf-spots. (a) Các tia Mặt Trời đi qua một khe giữa lá cây xuống mặt đất. (b) Một đốm nhìn từ trên xuống, một elip 6,0 cm nhân 6,9 cm. Hình vẽ không theo tỉ lệ.
:::

::: exercise exr:oom-sort-program {level=3 kind=computation}
Viết một chương trình ngắn đọc một danh sách các đại lượng cùng đơn vị của chúng, như `2.5 km`, `380 nm` hay `5.97e24 kg`, và sắp xếp chúng theo bậc độ lớn. (a) Đổi mỗi đại lượng sang đơn vị cơ bản theo tiền tố của nó. (b) Tìm bậc độ lớn bằng quy tắc $\sqrt{10}$. (c) In các đại lượng theo nhóm, mỗi nhóm cho một bậc độ lớn, bắt đầu từ nhóm nhỏ nhất. Thử chương trình với các độ dài của @sec:oom-ladders.
:::
