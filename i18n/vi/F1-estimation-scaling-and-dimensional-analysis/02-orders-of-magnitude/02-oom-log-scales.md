---
title: Thang logarit
source: content/F1-estimation-scaling-and-dimensional-analysis/02-orders-of-magnitude/02-oom-log-scales.md
source_hash: "0d85e394"
translator: agent:f1
reviewed_by: ""
---

Trên một trục tuyến tính, các độ dài bằng nhau biểu thị các hiệu bằng nhau: bước từ 0 đến 10 dài bằng bước từ 90 đến 100. Trên một **thang logarit**, các độ dài bằng nhau biểu thị các tỉ số bằng nhau: bước từ 1 đến 10 dài bằng bước từ 100 đến 1000. Vị trí của một số $x$ trên một trục logarit là $\log_{10} x$, nên mỗi thừa số mười dịch đi cùng một khoảng.

## Năm con số trên hai trục

@fig:oom-linear-log đặt cùng năm con số 2, 30, 400, 3000 và 50 000 lên một trục tuyến tính và một trục logarit. Trên trục tuyến tính, bốn số dồn lại gần số không, và chỉ số lớn nhất đứng tách ra. Trên trục logarit, mỗi số có chỗ riêng, và bạn đọc được bao nhiêu thừa số mười ngăn cách hai số bất kì. Một trục logarit không có số không. $\log_{10} x$ tiến tới âm vô cùng khi $x$ tiến tới không, nên trục có thể bắt đầu ở bất kì lũy thừa nào của mười nhưng không bao giờ ở số không. Trục cũng không có số âm. Một thang logarit dành cho các đại lượng dương trải qua nhiều thừa số mười.

::: figure fig:oom-linear-log {fig=f1-02-linear-log width=0.8}
Các số 2, 30, 400, 3000 và 50 000 trên hai trục. (a) Trên một trục tuyến tính từ 0 đến 50 000, bốn số đầu nằm trong 6 % chiều dài của trục tính từ số không. (b) Trên một trục logarit từ 1 đến $10^{5}$, năm số trải đều trên trục, và mỗi thừa số mười có cùng một chiều dài.
:::

Một trục logarit không làm thay đổi dữ liệu. Nó thay đổi điều mà mắt nhìn thấy. Trên một trục logarit, một tỉ số 2 có cùng chiều dài ở mọi chỗ: từ 1 đến 2, hay từ 1000 đến 2000. Vậy một trục logarit cho thấy các chênh lệch tương đối, và nó che đi các chênh lệch tuyệt đối. Hãy dùng nó khi tỉ số là điều quan trọng.

## Các thang là logarit

Một số thang dùng hằng ngày là logarit. Mức cường độ âm tính bằng đêxiben là
$$ L = 10 \log_{10} \frac{I}{I_0} , $$ {#eq:oom-decibel}
trong đó $I$ là cường độ của âm, tức là công suất của nó trên mỗi mét vuông, và $I_0 = 10^{-12}$ W/m² ở gần ngưỡng nghe. Mỗi 10 dB là một thừa số mười về cường độ, và mỗi 3 dB là một thừa số khoảng 2. Một cuộc trò chuyện bình thường ở mức 60 đến 70 dB, và một buổi bắn pháo hoa ở mức 140 đến 160 dB [@nidcd2025]. Cường độ của pháo hoa gấp $10^{7}$ đến $10^{10}$ lần cường độ của cuộc trò chuyện (@fig:oom-sound-stars).

[[apparent-magnitude>|Cấp sao biểu kiến]] của một ngôi sao, hay cấp sao của nó, là một thang logarit chạy ngược. Một ngôi sao sáng hơn 5 cấp gửi tới Trái Đất lượng ánh sáng nhiều hơn $100$ lần. Vậy thông lượng $F$ của ánh sáng và cấp sao $m$ liên hệ với nhau theo
$$ m_1 - m_2 = -2.5 \log_{10} \frac{F_1}{F_2} . $$ {#eq:oom-magnitude}
Sirius có cấp sao $-1.46$ và Polaris có cấp sao $2.02$ [@hoffleit1991]. Trăng tròn có cấp sao $-12.74$ [@williams2024] và Mặt Trời có cấp sao $-26.74$ [@williams2024sun]. Mặt Trời sáng hơn Sirius 25,3 cấp, tức là một thừa số $10^{25.3/2.5} = 1.3 \times 10^{10}$ về thông lượng. Độ axit của một dung dịch, tức là pH của nó, là thang logarit thứ ba: pH bằng $-\log_{10}$ của nồng độ ion hiđrô tính bằng mol/L.

::: figure fig:oom-sound-stars {fig=f1-02-sound-stars width=1}
Hai thang là logarit. (a) Mức cường độ âm của các nguồn âm hằng ngày tính bằng đêxiben, với cường độ âm trên một trục thứ hai [@nidcd2025]. Các thanh là khoảng giá trị của nguồn âm. Nghe lâu ở mức trên 85 dB có thể làm hại thính giác. (b) Cấp sao của Mặt Trời, trăng tròn, Sirius, Vega và Polaris [@williams2024sun; @williams2024; @hoffleit1991]. Các ngôi sao mờ nhất mà mắt thấy trong một đêm tối ở gần cấp sao 6. Phía trên là sáng hơn.
:::

## Đồ thị log-log

Một đồ thị log-log có trục logarit ở cả hai phía. Thế mạnh của nó là một luật lũy thừa là một đường thẳng trên đó. Nếu $y = A x^{p}$, thì
$$ \log_{10} y = \log_{10} A + p \log_{10} x , $$ {#eq:oom-power-line}
đây là một đường thẳng theo $\log_{10} x$ và $\log_{10} y$ với hệ số góc $p$. Số mũ của một luật lũy thừa là hệ số góc của đường thẳng của nó trên một đồ thị log-log, và thừa số $A$ quyết định độ cao của đường thẳng. Hai luật lũy thừa có cùng số mũ là hai đường thẳng song song.

Các thiên thể của hệ Mặt Trời cho thấy điều này. Một thiên thể có khối lượng riêng trung bình $\rho$ và bán kính $R$ có khối lượng
$$ M = \tfrac43 \pi \rho R^{3} . $$ {#eq:oom-mass-radius}
Với một khối lượng riêng, $M$ tỉ lệ với $R^{3}$, một đường thẳng có hệ số góc 3 trên đồ thị log-log. @fig:oom-planets đặt Mặt Trời, các hành tinh, Sao Diêm Vương và sáu vệ tinh lớn lên một đồ thị như vậy, lấy từ `nasa-planets` [@williams2026; @williams2023jovian; @williams2025saturnian]. Các khối lượng trải qua tám bậc độ lớn và các bán kính gần ba bậc. Các điểm nằm gần hai đường thẳng có hệ số góc 3. Các thiên thể đá, từ 3000 đến 5500 kg/m³, nằm gần đường $\rho = 5000$ kg/m³. Mặt Trời, các hành tinh khổng lồ và các vệ tinh băng, từ 700 đến 2000 kg/m³, nằm gần đường $\rho = 1000$ kg/m³, khối lượng riêng của nước. Trên một đồ thị tuyến tính, mọi thiên thể trừ Mặt Trời sẽ nằm ở một góc.

::: figure fig:oom-planets {fig=f1-02-planets width=0.8 interactive=oom-log-linear}
Khối lượng theo bán kính của Mặt Trời, tám hành tinh, Sao Diêm Vương, Mặt Trăng, bốn vệ tinh lớn của Sao Mộc và Titan, trên các trục logarit, lấy từ `nasa-planets`. Hai đường nét đứt là các thiên thể có cùng một khối lượng riêng, $\rho = 1000$ kg/m³ và $\rho = 5000$ kg/m³; mỗi đường có hệ số góc 3.
:::

Đường thẳng trên một đồ thị log-log vừa là một hình vẽ vừa là một phép thử. Nếu các điểm của một tập dữ liệu nằm gần một đường thẳng, một luật lũy thừa khớp với chúng, và hệ số góc cho số mũ của luật đó. Chương 9 khớp các đường thẳng như vậy với dữ liệu, cùng với độ bất định của hệ số góc.

::: check chk:oom-log-scales
1. Hai máy giống nhau, mỗi máy tạo ra 80 dB. Mức cường độ âm của cả hai máy cùng chạy là bao nhiêu?
2. Trên một trục logarit dài 10 cm từ 1 đến $10^{5}$, số 300 cách đầu bên trái bao xa?
3. Trên một đồ thị log-log, diện tích của một hình tròn theo bán kính của nó là một đường thẳng. Hệ số góc của nó là bao nhiêu?
:::
