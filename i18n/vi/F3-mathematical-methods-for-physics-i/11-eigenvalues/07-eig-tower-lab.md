---
title: "Thực hành: các mode của một tòa tháp"
source: content/F3-mathematical-methods-for-physics-i/11-eigenvalues/07-eig-tower-lab.md
source_hash: "89d19436"
translator: agent
reviewed_by: ""
---

@sec:eig-tower dự đoán ba tần số mode cho một tòa tháp ba tầng, theo tỉ lệ $1 : 2{,}80 : 4{,}05$ khi các tầng bằng nhau. Bài thực hành này dựng tòa tháp từ thước kẻ và đất nặn, đo độ cứng của mỗi tầng cột bằng một lực kéo tĩnh, và tính các trị riêng của mô hình. Sau đó nó quay video tòa tháp sau một cú gõ và đọc ba tần số từ phổ của chuyển động. @fig:eig-lab-setup cho thấy cách bố trí.

::: figure fig:eig-lab-setup {fig=f3-11-lab-setup width=1}
(a) Tòa tháp nhìn từ phía trước. Một cuốn sách nặng nằm phẳng, và hai thước nhựa mỏng dựng đứng áp vào hai cạnh đối diện của nó làm các cột, cách nhau \qty{20}{cm}, với mặt rộng hướng về phía lắc. Ba thước đặt đứng trên cạnh giữa chúng, cách nhau \qty{9}{cm}, là các tầng, mỗi tầng có một cục đất nặn. Một sợi chỉ từ tầng trên cùng vắt qua một cây bút chì tới một túi có khối lượng biết trước; một tờ giấy kẻ li phía sau tòa tháp cho các độ dời $x_1$, $x_2$ và $x_3$ trên một bức ảnh. (b) Cũng cách bố trí đó nhìn từ trên xuống. Các cột lắc trong mặt phẳng của các tầng, và điện thoại quay tòa tháp từ phía trước với 240 khung hình mỗi giây, sau một cú gõ vào một tầng; một chương trình theo dõi một vạch dấu trên mỗi tầng từ khung hình này sang khung hình khác.
:::

::: lab lab:eig-tower (Ba mode của một tòa tháp bằng thước kẻ) {kind=home kit=phone}
*Mục tiêu.* Đo độ cứng của mỗi tầng cột và khối lượng của mỗi tầng của một tòa tháp ba tầng, và tính ba tần số mode của nó. Sau đó đo ba tần số trên video, và xét xem chúng có khớp nhau không.

*Dụng cụ.* Năm thước nhựa \qty{30}{cm}: hai thước mỏng, dẻo, dày khoảng \qty{1.5}{mm}, làm các cột, và ba thước cứng làm các tầng. Khoảng \qty{600}{g} đất nặn, một cuốn sách nặng dày khoảng \qty{3}{cm} và rộng \qty{20}{cm}, băng dính chắc, dây chun, một sợi chỉ, một cây bút chì, một túi nhựa, một tờ giấy kẻ li và cân nhà bếp. Một điện thoại quay chậm được 240 khung hình mỗi giây, trên một giá đỡ, và chương trình miễn phí Tracker trên một máy tính.

*Các bước.*

1. Đặt cuốn sách nằm phẳng trên bàn. Dựng đứng một thước mỏng áp vào mỗi cạnh trong hai cạnh đối diện của nó, gáy sách và mép trước, với mặt rộng của cả hai thước hướng về phía tòa tháp sẽ lắc, để chúng chỉ uốn trong mặt phẳng đó. Gắn \qty{3}{cm} ở chân mỗi thước vào cuốn sách bằng băng dính chắc, và quấn dây chun quanh cuốn sách và cả hai chân.
2. Dán ba thước làm tầng vào các cột, đặt đứng trên cạnh, ở độ cao 9, 18 và \qty{27}{cm} tính từ mặt trên của cuốn sách, mỗi tầng đứng trên cạnh trong mặt phẳng lắc. Cân ba cục đất nặn \qty{190}{g}, và ấn một cục vào giữa mỗi tầng. Cân mỗi tầng cùng đất nặn của nó trước khi dán lên, hoặc cân một thước dự phòng rồi cộng lại.
3. Dán tờ giấy kẻ li đứng thẳng phía sau tòa tháp, và kẻ một vạch dấu mảnh ở đầu mỗi tầng.
4. Buộc sợi chỉ vào giữa tầng trên cùng, kéo nó sang ngang qua cây bút chì, được dán ngang với tầng trên cùng trên một chồng sách, và treo túi vào đó. Cho nước vào túi tới 100, 200, 300, 400 và \qty{500}{g} trên cân. Với mỗi tải, chụp một bức ảnh vuông góc với tờ giấy từ khoảng cách khoảng \qty{1}{m}, và đọc độ dời của mỗi vạch dấu trên ảnh tới \qty{0.1}{mm}. Kiểm tra rằng mỗi vạch dấu trở về chỗ cũ khi bỏ tải.
5. Tháo sợi chỉ. Bắt đầu quay video chậm, gõ nhẹ tầng 1 sang ngang bằng một đầu ngón tay, và quay ít nhất \qty{4}{s}. Làm như vậy với một cú gõ vào tầng 2 và vào tầng 3.
6. Trong Tracker, đặt tốc độ khung hình là 240 khung hình mỗi giây, vì một tệp quay chậm thường phát ở 30. Theo dõi vạch dấu trên mỗi tầng, và xuất ba vị trí theo thời gian.
7. Trượt cuốn sách qua lại trên bàn bằng tay, mỗi lúc một nhanh hơn. Tòa tháp lắc mạnh gần ba nhịp, mỗi nhịp cho một mode; quan sát hình dạng ở mỗi nhịp.

Một tầng chỉ làm các tầng kề nó chuyển động qua các cột, nên tòa tháp có ma trận $\mathsf{K}$ của @eq:eig-tower với một $k$ cho mỗi tầng cột. Giữ các độ dời dưới khoảng \qty{2}{cm}, một phần hai mươi chiều cao của một tầng cột, để các cột vẫn tuyến tính.

::: safety
Một tòa tháp có tải có thể đổ hoặc bung khỏi cuốn sách. Dựng nó trên một bàn trống, xa mép bàn nơi người qua lại, và giữ mặt và đồ thủy tinh tránh xa nó. Không uốn một thước quá vài xentimét; một thước nhựa bị gãy để lại các cạnh sắc. Gõ các tầng bằng đầu ngón tay, không dùng dụng cụ.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc dưới đây là số đọc mô phỏng, không phải một phép đo. Chúng đến từ một tòa tháp với các tầng cột 812, 790 và \qty{805}{N/m}, các tầng 201, 199 và \qty{202}{g}, và các cột \qty{0.4}{g/cm}, tức \qty{7.2}{g} một tầng cột. Mỗi số đọc trên ảnh có một sai số ngẫu nhiên \qty{0.15}{mm}, và mỗi vị trí trên video \qty{0.05}{mm}. Chương trình của @fig:eig-lab-spectrum tạo ra chúng với một hạt giống cố định; hãy dùng số của chính bạn.

*Độ cứng.* Lực kéo $F$ lên tầng trên cùng truyền xuống qua mỗi tầng cột, nên tầng cột $i$ dời một đoạn $d_i = F/k_i$: $d_1 = x_1$, $d_2 = x_2 - x_1$ và $d_3 = x_3 - x_2$. Các bức ảnh cho độ dời của các tầng, tính bằng milimét:

| Tải (g) | $F$ (N) | $x_1$ | $x_2$ | $x_3$ |
| --- | --- | --- | --- | --- |
| 100 | 0,981 | 1,2 | 2,2 | 3,8 |
| 200 | 1,962 | 2,8 | 4,9 | 7,0 |
| 300 | 2,943 | 3,6 | 7,4 | 11,2 |
| 400 | 3,924 | 4,9 | 9,9 | 14,9 |
| 500 | 4,905 | 6,1 | 12,2 | 18,2 |

Với mỗi tầng cột, khớp một đường thẳng $d = F/k$ đi qua gốc bằng bình phương tối thiểu (@fig:eig-lab-static). Hệ số góc là $\sum F d / \sum F^2$, và sai số của nó đến từ độ tản mát của năm điểm quanh đường thẳng. Điều này cho $k_1 = \qty{797(16)}{N/m}$, $k_2 = \qty{804(20)}{N/m}$ và $k_3 = \qty{803(24)}{N/m}$. Ba giá trị khớp nhau trong phạm vi sai số, như chúng phải thế với các tầng cột được dựng giống nhau.

::: figure fig:eig-lab-static {fig=f3-11-lab-static width=0.7}
Số đọc mô phỏng của @lab:eig-tower: độ dời $d_i$ của mỗi tầng cột theo lực kéo $F$ lên tầng trên cùng, với các đường thẳng qua gốc được khớp bằng bình phương tối thiểu. Hệ số góc của chúng cho $k_1 = \qty{797(16)}{N/m}$, $k_2 = \qty{804(20)}{N/m}$ và $k_3 = \qty{803(24)}{N/m}$.
:::

*Mô hình.* Các tầng nặng 201, 199 và \qty{202}{g}. Đưa ba giá trị $k$ vào $\mathsf{K}$, như trong @eq:eig-tower nhưng với $k_1 + k_2$, $k_2 + k_3$ và $k_3$ trên đường chéo, và các khối lượng vào $\mathsf{M}$, rồi tìm các trị riêng của @eq:eig-mass-weighted bằng `examples/F3/towermodes`. Các tần số của mô hình là 4,471; 12,52 và \qty{18.17}{Hz}. Độ bất định của chúng, 0,032; 0,12 và \qty{0.17}{Hz}, đến từ việc giải lại 2000 lần với mỗi $k$ và mỗi khối lượng được rút ngẫu nhiên trong phạm vi sai số của nó. Một sai số độ cứng \qty{2}{\%} cho một sai số tần số khoảng \qty{1}{\%}, vì $f$ tỉ lệ với $\sqrt{k}$.

*Các tần số.* Mỗi video cho ba vị trí theo thời gian; @fig:eig-lab-spectrum (a) cho thấy tầng trên cùng sau cú gõ vào tầng 1. Phổ của nó, tính bằng phép biến đổi Fourier nhanh với cửa sổ Hann, có ba đỉnh (@fig:eig-lab-spectrum (b)). Một bản ghi \qty{4}{s} có các ô tần số cách nhau \qty{0.25}{Hz}. Đệm thêm số không vào bản ghi tới 16 lần độ dài của nó và đặt một parabol qua ba điểm cao nhất của lôgarit của mỗi đỉnh, để định vị đỉnh trong một phần nhỏ của một ô. Đọc mỗi mode trên tầng mà đỉnh của nó cao nhất. Ba cú gõ cho, tính bằng héc:

| Gõ vào | $f_1$ | $f_2$ | $f_3$ |
| --- | --- | --- | --- |
| tầng 1 | 4,424 | 12,376 | 17,840 |
| tầng 2 | 4,421 | 12,367 | 17,809 |
| tầng 3 | 4,422 | 12,381 | 17,822 |
| trung bình | 4,422 | 12,374 | 17,824 |

Sai số của các giá trị trung bình, tức các độ lệch chuẩn chia cho $\sqrt{3}$, là 0,001; 0,004 và \qty{0.009}{Hz}, nhỏ hơn nhiều so với sai số của mô hình.

::: figure fig:eig-lab-spectrum {fig=f3-11-lab-spectrum width=1}
Số đọc mô phỏng của @lab:eig-tower. (a) Độ dời của tầng trên cùng trong \qty{2}{s} đầu tiên sau một cú gõ vào tầng 1: một dao động lắc chậm khoảng \qty{4.4}{Hz} với các dao động nhanh hơn chồng lên. (b) Phổ của nó, trên thang lôgarit, với ba đỉnh tại 4,42; 12,38 và \qty{17.82}{Hz}. (c) Các giá trị trung bình đo được trừ các tần số của mô hình, tính theo phần trăm của mô hình, với các thanh sai số của mô hình: mô hình từ lực kéo tĩnh (các vòng tròn rỗng) và mô hình có khối lượng của các cột (các chấm).
:::

*So sánh.* Các tần số đo được thấp hơn mô hình 0,049; 0,150 và \qty{0.347}{Hz}, tức thấp hơn 1,1; 1,2 và \qty{1.9}{\%}, hay 1,5; 1,3 và 2,1 lần độ bất định. Một khoảng chênh như vậy có thể do ngẫu nhiên, nhưng cả ba đều thấp: mô hình đã bỏ sót một điều gì đó. Các tỉ số gần hơn. Các giá trị đo được $f_2/f_1 = 2{,}798$ và $f_3/f_1 = 4{,}031$ cách các giá trị 2,801(20) và 4,065(25) của mô hình 0,1 và 1,4 lần độ bất định, vì một sai số chung cho mọi tầng, chẳng hạn một khối lượng quá nhỏ cùng một hệ số ở mỗi tầng, bị triệt tiêu trong một tỉ số.

*Khối lượng của các cột.* Mô hình đặt toàn bộ khối lượng vào các tầng, nhưng các cột nặng \qty{7.2}{g} một tầng cột. Đặt một nửa mỗi tầng cột lên tầng phía trên nó và một nửa lên tầng phía dưới: thêm 7,2; 7,2 và \qty{3.6}{g} vào các tầng 1, 2 và 3. Các tần số của mô hình giảm xuống 4,413; 12,343 và \qty{17.869}{Hz}, và các khoảng chênh trở thành $+0{,}20$, $+0{,}26$ và \qty{-0.25}{\%}, mỗi khoảng chênh bằng một phần tư độ bất định (@fig:eig-lab-spectrum (c)). Trong mô phỏng này, tòa tháp thật có khối lượng cột nằm trong các cục đó, nên sự khớp nhau đã được dựng sẵn; một cột thật trải khối lượng dọc theo chiều dài của nó, và các cục chỉ là một mô hình đầu tiên của nó.

*Kiểm tra.* Theo @sec:eig-checks, tổng các trị riêng $\omega^2$ là vết của $\mathsf{M}^{-1}\mathsf{K}$, $(k_1 + k_2)/m_1 + (k_2 + k_3)/m_2 + k_3/m_3$. Các giá trị đo được $\omega = 2\pi f$ cho $\sum \omega^2 = \qty{19359}{s^{-2}}$. Vết bằng \qty{20016}{s^{-2}} khi chỉ có các tầng, lớn hơn \qty{3.4}{\%}, và \qty{19389}{s^{-2}} khi có các cột, lớn hơn \qty{0.2}{\%}. Vết kiểm tra mô hình mà không cần giải phương trình bậc ba.

*Kết quả.* Ba mode của tòa tháp ở 4,422(1); 12,374(4) và \qty{17.824(9)}{Hz}. Mô hình với độ cứng từ lực kéo tĩnh và khối lượng của các tầng và các cột cho 4,413(32); 12,34(12) và \qty{17.87(17)}{Hz}. Chúng khớp nhau trong phạm vi một phần ba độ bất định.

*Bài thực hành cho thấy gì.* Một ma trận dựng từ một lực kéo tĩnh và một cái cân nhà bếp dự đoán cả ba tần số của một tòa tháp đang chuyển động tới \qty{0.3}{\%}. Đây là nửa sau của cột mốc của tập sách: ba con số đo trên video là các trị riêng của một ma trận đo khi đứng yên. Phép thử bị giới hạn bởi độ cứng, không phải bởi video, nên nhiều tải hơn hoặc một thước chia mịn hơn cho một phép thử sắc nét hơn. @exr:eig-lab-predict, @exr:eig-lab-ratios và @exr:eig-lab-shape đưa bài thực hành đi xa hơn.
