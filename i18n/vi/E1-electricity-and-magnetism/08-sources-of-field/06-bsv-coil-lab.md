---
title: "Thực hành: từ trường của một cuộn dây và $\\mu_0$"
source: content/E1-electricity-and-magnetism/08-sources-of-field/06-bsv-coil-lab.md
source_hash: "ca840894"
translator: agent:e1ch08
reviewed_by: ""
---

Bài thực hành này kiểm tra hai kết quả của chương với một cuộn dây tự quấn. Trong phần thứ nhất, [từ kế]{.idx sub="của điện thoại"} của một điện thoại đo từ trường trên trục của cuộn dây, và bạn so sánh nó với @eq:bsv-loop-axis. Trong phần thứ hai, hai cuộn dây giống nhau trên một cân nhà bếp hút nhau, và lực đó cho $\mu_0$ theo cách của định nghĩa cũ của ampe trong @sec:bsv-parallel-wires. @fig:bsv-lab-setup cho thấy hai cách bố trí.

::: figure fig:bsv-lab-setup {fig=e1-08-lab-setup width=1}
(a) Từ trường trên trục. Cuộn dây đứng trên cạnh của nó trong một khe của tấm bìa, với trục nằm ngang. Điện thoại nằm phẳng trên một chồng sách, với từ kế của nó trên trục của cuộn dây, và trượt dọc theo một cây thước. (b) Cân cuộn dây. Cuộn dây dưới nằm trên một cái cốc nhựa úp ngược trên cân. Cuộn dây trên được dán dưới một cây thước đặt trên hai chồng sách, với mặt phẳng của hai cuộn dây cách nhau một khoảng $d$. Cùng một dòng điện chạy qua cả hai cuộn dây.
:::

::: lab lab:bsv-coil-field (Từ trường trên trục của một cuộn dây) {kind=home kit=phone}
*Dụng cụ.* Một điện thoại có [phyphox]{.idx}. Khoảng \qty{15}{m} [dây đồng tráng men]{.idx}, đường kính \qty{0.3}{mm}, và một lọ thủy tinh đường kính khoảng \qty{9}{cm}. Hai pin AA trong một hộp pin, một điện trở công suất \qty{1.5}{\ohm} chịu được ít nhất \qty{5}{W}, một công tắc hoặc một dây kẹp, và đồng hồ vạn năng. Băng dính, giấy nhám mịn, một cây thước, một chồng sách và một tấm bìa.

*Các bước.*

1. Quấn 50 vòng trên lọ thành một dải hẹp: năm lớp, mỗi lớp mười vòng, để dải rộng khoảng \qty{3}{mm} và dày \qty{2}{mm}. Dán các vòng dây với nhau tại bốn chỗ và tháo cuộn dây ra khỏi lọ. Đo đường kính của cuộn dây đến giữa dải, tại ba chỗ, và lấy giá trị trung bình. Một nửa của nó là $R$. Đánh nhám lớp men ở \qty{1}{cm} cuối của mỗi đầu dây.
2. Mắc nối tiếp các pin, điện trở, công tắc, đồng hồ vạn năng ở thang \qty{10}{A} và cuộn dây. Xoắn hai dây dẫn của cuộn dây vào nhau, để từ trường của chúng triệt tiêu nhau.
3. Tìm từ kế trong điện thoại của bạn: mở "Magnetometer" trong phyphox và di chuyển một con vít thép trên mặt sau của điện thoại. Số đọc thay đổi nhiều nhất ở chỗ có cảm biến. Đánh dấu chỗ này trên vỏ bằng băng dính.
4. Dựng cuộn dây trên cạnh của nó trong một khe cắt trên tấm bìa. Đặt điện thoại nằm phẳng trên chồng sách, với cạnh dài dọc theo trục của cuộn dây và dấu nằm trên trục. Làm chồng sách cao sao cho giữa điện thoại ở ngang tâm của cuộn dây. Đầu của điện thoại có thể đi vào trong cuộn dây. Dán cây thước lên chồng sách dọc theo trục, với vạch không nằm trong mặt phẳng của cuộn dây.
5. Đặt dấu tại $z = 0$. Bật mạch, chờ hai giây và đọc thành phần của từ trường dọc theo trục, giá trị trung bình trong hai giây. Sau đó đổi chỗ hai dây dẫn ở pin và đọc lại. Tắt mạch. Một nửa hiệu của hai số đọc là từ trường của cuộn dây: từ trường của Trái Đất và độ lệch của điện thoại không đổi dấu, nên chúng triệt tiêu nhau.
6. Lặp lại bước 5 tại $z = 1, 2, \dots, 12$ cm. Đọc dòng điện lúc bắt đầu và lúc kết thúc.
7. Không bắt buộc, từ trường của một dây dẫn. Đặt một mét dây thẳng trên bàn, xa cuộn dây và pin, và đặt điện thoại nằm phẳng bên cạnh nó. Đọc từ trường theo cùng cách tại các khoảng cách $r = 1, 2, 3, 4$ và \qty{5}{cm} từ dây đến dấu.

::: safety
Cuộn dây nóng lên: chỉ bật mạch khi đọc số, và tắt mạch giữa các lần đọc. Không bao giờ nối cuộn dây với pin mà không có điện trở. Không dùng pin lithium hoặc sạc dự phòng. Giữ các đầu dây xa mắt khi bạn cắt chúng.
:::
:::

## Phân tích từ trường trên trục

Theo @eq:bsv-loop-axis, với $N$ vòng,
$$ B(z) = \frac{B_0}{\left(1 + z^2/R^2\right)^{3/2}}, \qquad B_0 = \frac{\mu_0 N I}{2R} . $$ {#eq:bsv-lab-axis}
Tính $u = (1 + z^2/R^2)^{-3/2}$ cho mỗi $z$, và vẽ $B$ theo $u$. Nếu định luật đúng, các điểm nằm trên một đường thẳng đi qua gốc tọa độ, và hệ số góc của nó là $B_0$. Khi đó
$$ \mu_0 = \frac{2 R B_0}{N I} . $$ {#eq:bsv-lab-mu0}

*Một bản ghi mẫu.* Các số liệu của bài thực hành này lấy từ một lần chạy mô phỏng, tính theo @eq:bsv-lab-axis với các sai số ngẫu nhiên. Chúng không phải là một phép đo. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

Trong lần chạy mô phỏng, $R = \qty{4.50}{cm}$, $N = 50$ và $I = \qty{0.600}{A}$, nên giá trị dự đoán là $B_0 = \qty{419}{\mu T}$. Mỗi số đọc có một sai số ngẫu nhiên \qty{1}{\mu T}, và mỗi vị trí một sai số \qty{1}{mm}. @fig:bsv-lab-field (a) cho thấy các số đọc cùng với đường cong của @eq:bsv-lab-axis. Đường thẳng đi qua gốc tọa độ trong (b) có hệ số góc $B_0 = \qty{417.6}{\mu T}$, với sai số chuẩn \qty{2.2}{\mu T}. Theo @eq:bsv-lab-mu0,
$$ \mu_0 = \frac{2 \times \qty{0.0450}{m} \times \qty{417.6e-6}{T}}{50 \times \qty{0.600}{A}} = \qty{1.253e-6}{T.m/A} . $$

::: figure fig:bsv-lab-field {fig=e1-08-lab-field width=1}
Một lần chạy mô phỏng của bài thực hành, không phải một phép đo. (a) Từ trường trên trục của cuộn dây theo $z$, với giá trị dự đoán của @eq:bsv-lab-axis cho $R = \qty{4.50}{cm}$, $N = 50$ và $I = \qty{0.600}{A}$. (b) Cùng các số đọc theo $u = (1 + z^2/R^2)^{-3/2}$, với đường thẳng đi qua gốc tọa độ khớp với chúng nhất. Hệ số góc của nó là $B_0$.
:::

## Độ bất định của $\mu_0$

Hệ số góc có sai số chuẩn 0,5 phần trăm. Hai sai số khác lớn hơn. Bán kính $R$ được biết đến khoảng \qty{0.5}{mm}, vì các vòng dây nằm trong một dải chứ không nằm trên một đường tròn: đó là 1,1 phần trăm. Đồng hồ vạn năng đo dòng điện với sai số khoảng 1 phần trăm. Ba sai số này cộng theo bình phương cho 1,6 phần trăm, nên lần chạy mô phỏng cho $\mu_0 = (1{,}25 \pm 0{,}02) \times 10^{-6}$ T m/A. Giá trị của [CODATA]{.idx} 2022 là $1{,}25663706127 \times 10^{-6}$ T m/A, nằm trong khoảng này.

Những chỗ mà các số đọc phân tán nhiều nhất cho bạn biết sai số nào quan trọng. Gần $z = R/2$ từ trường giảm nhanh nhất, khoảng \qty{8}{\mu T} cho mỗi milimét, nên một sai số \qty{1}{mm} ở vị trí của cảm biến gây ra một sai số lớn ở đó và một sai số nhỏ ở tâm và ở xa. Nếu các điểm của bạn phân tán nhiều nhất gần $z = R/2$, thì hãy xem lại vị trí của dấu. Nếu mọi điểm của bạn nằm cao hơn hoặc thấp hơn đường cong vài phần trăm, hãy xem lại $R$ và $I$.

Với bước 7 không bắt buộc, vẽ $B$ theo $1/r$. Theo @eq:bsv-wire các điểm nằm trên một đường thẳng đi qua gốc tọa độ với hệ số góc $\mu_0 I/(2\pi)$. Với \qty{0.6}{A}, từ trường là \qty{6}{\mu T} tại \qty{2}{cm}, khoảng một phần mười từ trường của Trái Đất, nên ở đây việc đảo chiều dòng điện trong bước 5 càng cần thiết hơn.

::: lab lab:bsv-coil-balance (Hai cuộn dây trên một cân nhà bếp) {kind=home kit=kitchen}
*Dụng cụ.* Hai cuộn dây 50 vòng, quấn như trong phần thứ nhất trên cùng một lọ. Cân nhà bếp có độ chia \qty{0.01}{g}. Bốn pin AA trong một hộp pin có một đầu ra sau mỗi pin, điện trở công suất, đồng hồ vạn năng, một cái cốc nhựa, một cây thước, hai chồng sách, băng dính và vài đồng xu.

*Các bước.*

1. Dán cuộn dây dưới nằm phẳng trên đáy cốc, và đặt cốc úp ngược trên cân. Cái cốc giữ cuộn dây cao hơn cân \qty{10}{cm}.
2. Dán cuộn dây trên dưới giữa cây thước, và đặt hai đầu thước lên hai chồng sách, sao cho hai cuộn dây nằm trên một trục. Chỉnh các chồng sách bằng giấy cho đến khi mặt phẳng của hai cuộn dây cách nhau \qty{10}{mm}. Kiểm tra khe hở bằng một chồng đồng xu có chiều cao đã biết, rồi lấy các đồng xu ra.
3. Mắc nối tiếp hai cuộn dây, điện trở, đồng hồ vạn năng và các pin. Để các dây dẫn của cuộn dây dưới treo thành một vòng lỏng, để chúng không kéo cái cốc.
4. Đặt cân về không khi tắt dòng điện. Dùng một pin. Bật mạch, đọc cân và dòng điện, rồi tắt mạch. Chỉ đổi chỗ hai dây dẫn của cuộn dây trên, bật mạch và đọc lại. Trong một trong hai lần đọc, hai cuộn dây hút nhau và số chỉ của cân giảm; trong lần kia chúng đẩy nhau và số chỉ tăng.
5. Lặp lại bước 4 với hai, ba và bốn pin. Đặt cân về không lại trước mỗi cặp số đọc.

::: safety
Các cuộn dây nóng lên: chỉ bật mạch khi đọc số. Không bao giờ nối pin mà không có điện trở. Không dùng pin lithium hoặc sạc dự phòng.
:::
:::

## Phân tích cân cuộn dây

Gọi $m_r$ và $m_a$ là hai số đọc của cân, tính bằng kilôgam, với $m_a$ âm. Lực giữa hai cuộn dây là $F = (m_r - m_a) g/2$: lấy một nửa hiệu loại bỏ lực kéo của các dây dẫn và mọi sự trôi của cân. Khi khe hở nhỏ, đối với mỗi vòng dây, cuộn dây kia giống như một dây thẳng, và @eq:bsv-parallel-force cho lực giữa hai dây dài $2\pi R$ với các dòng điện $NI$:
$$ F = \eta\,\frac{\mu_0 N^2 I^2 R}{d} , $$ {#eq:bsv-lab-balance}
trong đó $\eta$ là một hệ số hiệu chỉnh cho độ cong của các vòng dây. Với $d = \qty{10}{mm}$ và $R = \qty{4.5}{cm}$, lực chính xác giữa hai đường tròn cho $\eta = 0{,}949$ (xem phần ghi chú). Vẽ $F$ theo $I^2$. Các điểm nằm trên một đường thẳng đi qua gốc tọa độ với hệ số góc $k = \eta\mu_0 N^2 R/d$, nên $\mu_0 = k d/(\eta N^2 R)$.

Trong lần chạy mô phỏng, các dòng điện là \qty{0.178}{A}, \qty{0.350}{A}, \qty{0.515}{A} và \qty{0.670}{A}, và với bốn pin hai số đọc là \qty{-0.62}{g} và \qty{0.62}{g}. @fig:bsv-lab-balance cho thấy bốn lực theo $I^2$. Hệ số góc là $k = \qty{13.47e-3}{N/A^2}$ với sai số chuẩn 0,6 phần trăm, nên
$$ \mu_0 = \frac{\qty{13.47e-3}{N/A^2} \times \qty{0.010}{m}}{0.949 \times 50^2 \times \qty{0.045}{m}} = \qty{1.262e-6}{T.m/A} . $$

::: figure fig:bsv-lab-balance {fig=e1-08-lab-balance width=0.7}
Một lần chạy mô phỏng của cân cuộn dây, không phải một phép đo. Lực giữa hai cuộn dây theo bình phương của dòng điện, cho một đến bốn pin, với đường thẳng đi qua gốc tọa độ khớp nhất. Các thanh sai số là do số đọc của cân, \qty{0.01}{g}.
:::

Ở đây khe hở là sai số lớn nhất. Một khe hở $\qty{10}{mm}$ được biết đến $\qty{0.3}{mm}$ gây ra 3 phần trăm trong $\mu_0$, vì $F$ tỉ lệ nghịch với $d$. Bán kính thêm 1 phần trăm và dòng điện 2 phần trăm (nó xuất hiện dưới dạng $I^2$). Các vòng dây nằm trong một dải chứ không nằm trên một đường tròn, và điều này làm thay đổi lực khoảng 1 phần trăm. Vậy lần chạy mô phỏng cho $\mu_0 = (1{,}26 \pm 0{,}05) \times 10^{-6}$ T m/A. Để kiểm tra định luật $1/d$, hãy lặp lại lần đo tại $d = 15$ và \qty{20}{mm}; ở đó $\eta$ bằng 0,904 và 0,851. Hãy giữ hai giá trị $\mu_0$ của bạn: chương cuối của sách kết hợp $\mu_0$ với $\varepsilon_0$ từ bài thực hành tụ điện của Chương 5 để tính tốc độ ánh sáng.

::: check chk:bsv-coil-lab
1. Tại sao một nửa hiệu của hai số đọc, với dòng điện theo một chiều rồi theo chiều kia, loại bỏ được từ trường của Trái Đất?
2. Trong lần chạy mô phỏng của phần thứ nhất, hệ số góc $B_0$ thấp hơn giá trị dự đoán 0,3 phần trăm. Đây có phải là dấu hiệu của một sai lầm trong định luật không?
3. Trong cân cuộn dây, tại sao đo ở khe hở \qty{10}{mm} tốt hơn ở \qty{2}{mm}, dù lực ở \qty{2}{mm} lớn gấp năm lần?
:::
