---
title: "Thực hành: các mode của một sợi dây xâu hạt"
source: content/M2-oscillations-and-waves/05-many-oscillators/06-chn-beaded-string.md
source_hash: "5570dc4c"
translator: agent:e1ch02
reviewed_by: ""
---

Sợi dây xâu hạt của @sec:chn-matrix là một chuỗi mà bạn có thể làm trên bàn và nhìn bằng mắt. Trong bài thực hành này, bạn đặt năm hạt lên một [sợi dây chun]{.idx key="dây chun"} được kéo căng, dùng tay kích thích từng mode trong năm mode, và quay phim dao động tự do bằng điện thoại. Bạn đo năm tần số và năm dạng, rồi so sánh chúng với @eq:chn-omega-n và @eq:chn-sine-shape. Đồ thị của các tần số theo số sóng chính là hệ thức tán sắc của @sec:chn-dispersion, đo được. Các bảng và các đồ thị của bài thực hành này cho thấy số đọc mô phỏng, không phải một phép đo. @fig:chn-lab-setup cho thấy cách bố trí.

::: figure fig:chn-lab-setup {fig=m2-05-lab-setup width=1}
Cách bố trí, đúng tỉ lệ. (a) Nhìn từ phía trước. Sợi dây chun được kẹp vào lưng của hai chiếc ghế tại hai điểm cách nhau $D = \qty{1.20}{m}$, và năm hạt nằm trên nó, cách nhau \qty{20}{cm}. Hạt giữa treo thấp hơn đường nối hai cái kẹp khoảng \qty{7}{cm}. (b) Nhìn từ trên xuống. Điện thoại quay các hạt từ vị trí cách hạt giữa \qty{1}{m} về phía trước. (c) Một hạt: hai đai ốc \qty{10}{g} trên sợi dây, được giữ bởi một dây rút siết chặt ở mỗi bên. Dây an toàn mảnh chạy qua các đai ốc, bên cạnh sợi dây chun.
:::

## Thiết kế

Hai đầu được kẹp chặt, nên các hạt tạo thành một chuỗi có hai đầu cố định, @eq:chn-fixed-ends. Lấy lực căng $F_\mathrm{T} = \qty{2.4}{N}$, khoảng cách $a = \qty{0.20}{m}$ và khối lượng hạt $m = \qty{20.6}{g}$. Khi đó $\kappa = F_\mathrm{T}/a = \qty{12}{N/m}$ theo @eq:chn-string-kappa, và $\omega_0 = \sqrt{\kappa/m} = \sqrt{\qty{12}{N/m}/\qty{0.0206}{kg}} = \qty{24.1}{rad/s}$. Với $N = 5$, @eq:chn-omega-n cho $\omega_n = 2\omega_0\sin(n\pi/12)$. Với mode 1, $f_1 = 2 \times \qty{24.1}{rad/s} \times 0.2588/2\pi = \qty{1.99}{Hz}$. Các hệ số $\sin(n\pi/12)$ là 0,259; 0,500; 0,707; 0,866 và 0,966, nên năm mode nằm ở 1,99; 3,84; 5,43; 6,65 và \qty{7.42}{Hz}.

Mô hình chuỗi của @sec:chn-matrix bỏ qua trọng lực. Trên sợi dây này các hạt treo xuống, và sợi dây [bị võng]{.idx key="độ chùng của sợi dây"}. Phép dẫn sau tìm độ võng và kiểm tra xem nó có nhỏ không.

::: derivation der:chn-lab-sag (Độ võng của năm hạt)
Gọi $\theta = mg/F_\mathrm{T}$. Khi đứng yên, mỗi hạt cân bằng dưới trọng lượng $mg$ của nó và lực kéo của hai đoạn dây hai bên. Thành phần nằm ngang của mỗi lực kéo là $F_\mathrm{T}$, và các thành phần thẳng đứng khác nhau một lượng $mg$, nên độ dốc thay đổi một lượng $\theta$ tại mỗi hạt. Do đối xứng, mỗi cái kẹp mang một nửa trọng lượng của năm hạt, $2.5\,mg$. Vậy sáu đoạn dây có các độ dốc $2.5\theta$, $1.5\theta$, $0.5\theta$, $-0.5\theta$, $-1.5\theta$ và $-2.5\theta$. Hạt giữa treo thấp hơn hai cái kẹp một đoạn $a(2.5 + 1.5 + 0.5)\theta$. Một đoạn dây dài $a$ có độ dốc $\alpha$ thì dài hơn $a$ một lượng $a\alpha^2/2$. Cộng sáu đoạn lại:
$$ s = 4.5\,a\,\frac{mg}{F_\mathrm{T}}, \qquad \Delta L = 8.75\,a\,\theta^2 = 0.432\,\frac{s^2}{a}. $$ {#eq:chn-lab-sag}
:::

Ở \qty{2.4}{N}, góc là $\theta = \qty{0.202}{N}/\qty{2.4}{N} = \qty{0.084}{rad}$. Các đoạn dốc nhất có độ dốc \qty{0.21}{rad}, khoảng $12^\circ$, và hạt giữa treo thấp $s = \qty{7.6}{cm}$ (@fig:chn-lab-sag). Với các góc dưới \qty{0.21}{rad}, sin và góc khác nhau không quá 1 phần trăm, nên mô hình chuỗi vẫn đúng. Nhưng độ võng chưa đủ nhỏ để bỏ qua. Sợi dây dài hơn $D$ một đoạn $\Delta L = \qty{1.2}{cm}$, và độ giãn thêm này làm lực căng tăng khoảng 3 phần trăm và các tần số tăng 1,5 phần trăm. Đến lượt nó, lực căng lớn hơn làm độ võng nhỏ đi một chút, còn \qty{7.4}{cm}. Vì vậy bạn đo độ võng và hiệu chỉnh lực căng.

::: figure fig:chn-lab-sag {fig=m2-05-lab-sag width=1}
Sợi dây khi đứng yên, với tỉ lệ theo phương thẳng đứng gấp ba lần tỉ lệ theo phương nằm ngang. Độ dốc thay đổi một lượng $\theta = mg/F_\mathrm{T}$ tại mỗi hạt, nên sáu đoạn dây có các độ dốc $2.5\theta$, $1.5\theta$ và $0.5\theta$ cùng các ảnh đối xứng của chúng. Hình nhỏ cho thấy các lực tác dụng lên hạt 1: trọng lượng của nó và lực kéo của hai đoạn dây.
:::

Dao động cũng phải nhỏ. Một dao động làm sợi dây cong đi, nên kéo giãn nó và làm tăng lực căng. Trong mode 5, một dao động \qty{1}{cm} làm sợi dây dài thêm tới \qty{2.8}{mm} và làm lực căng tăng tới 0,7 phần trăm. Một dao động \qty{2.5}{cm} làm lực căng tăng 4 phần trăm. Vì vậy hãy giữ dao động lớn nhất dưới \qty{1}{cm}.

::: lab lab:chn-beaded-string (Các mode của một sợi dây xâu hạt) {kind=home kit=phone}
*Mục tiêu.* Đo tần số và dạng của năm mode của năm hạt trên một sợi dây chun. So sánh chúng với chuỗi có hai đầu cố định, @eq:chn-omega-n, và với một sợi dây trơn có cùng khối lượng trên một đơn vị chiều dài.

*Dụng cụ.* Danh sách vật liệu:

- \qty{2}{m} dây chun tròn cỡ khoảng \qty{2}{mm}, loại dùng cho khẩu trang và xâu hạt;
- mười đai ốc thép \qty{10}{g}, cỡ M10;
- mười dây rút \qty{100}{mm};
- \qty{1.5}{m} dây câu cá bện chịu được \qty{10}{kg} trở lên, làm dây an toàn;
- hai chiếc ghế có lưng cao bằng nhau, và khoảng \qty{5}{kg} sách cho mỗi mặt ghế;
- hai cái kẹp chữ G hoặc kẹp lò xo chắc;
- một [cân nhà bếp]{.idx}, một cái túi và một ít gạo;
- một thước dây và một bút đánh dấu nét mảnh;
- [kính bảo hộ]{.idx} cho mỗi người trong phòng;
- một điện thoại [quay chậm]{.idx key="video quay chậm"} được 240 khung hình mỗi giây, và một cái giá hoặc một chồng sách để đặt nó;
- một [ứng dụng máy đếm nhịp]{.idx} hoặc một máy phát âm, và chương trình miễn phí [Tracker]{.idx} trên máy tính.

*Bố trí.*

1. Đặt sợi dây chùng trên bàn. Đánh dấu hai điểm đầu cách nhau \qty{80.0}{cm}, chừa khoảng \qty{60}{cm} dây ở mỗi đầu. Đánh dấu năm điểm giữa chúng, cách nhau \qty{13.3}{cm}, tại 1/6 đến 5/6 của khoảng cách. Sợi dây giãn đều, nên các điểm này sẽ cách nhau \qty{20.0}{cm} khi hai dấu đầu cách nhau \qty{1.200}{m}.
2. [Hiệu chuẩn]{.idx key="hiệu chuẩn!dây chun"} sợi dây. Kẹp nó tại một dấu đầu vào mép một cái kệ, và treo túi vào dấu đầu kia. Với các khối lượng túi 100, 200, 300 và \qty{400}{g}, đo chiều dài $l$ giữa hai dấu đầu.
3. Cân mười đai ốc và mười dây rút cùng một lúc. Các đuôi mà bạn cắt đi sau này nặng chưa tới \qty{1}{g}.
4. Làm các hạt. Xỏ hai đai ốc vào sợi dây tại mỗi dấu trong năm dấu ở giữa. Siết chặt một dây rút quanh sợi dây ở mỗi bên của mỗi cặp đai ốc, và cắt đuôi của nó.
5. Xỏ dây an toàn qua mười đai ốc, bên cạnh sợi dây chun và bên ngoài các dây rút.
6. Đặt hai chiếc ghế quay lưng vào nhau và đặt sách lên mặt ghế. Kẹp sợi dây vào hai thanh trên cùng tại hai dấu đầu, cách nhau $D = \qty{1.200}{m}$. Khi đó sợi dây chịu lực căng khoảng \qty{2.4}{N}. Buộc dây an toàn vào hai thanh, để chùng \qty{5}{cm}.
7. Đo độ võng $s$ của hạt giữa dưới đường nối hai cái kẹp.
8. Gắn thước dây dọc theo đường nối hai cái kẹp, làm thang đo. Đặt điện thoại trên giá cách hạt giữa \qty{1}{m} về phía trước, ngang độ cao của nó, sao cho thấy cả năm hạt và thước dây.

*Các bước.*

1. Mode $n$. Đặt nhịp bằng $f_n$ từ thiết kế, tức $60f_n$ nhịp mỗi phút. Một ứng dụng máy đếm nhịp lên được khoảng 300 nhịp mỗi phút. Với các mode nhanh hơn, phát cùng lúc hai âm, một âm \qty{440}{Hz} và một âm cao hơn $f_n$, rồi kích thích theo các phách mà bạn nghe được (@sec:cpl-beats).
2. Cầm sợi dây giữa ngón cái và ngón trỏ, cách một cái kẹp \qty{5}{cm}. Đưa nó lên xuống khoảng \qty{2}{mm}, một lần mỗi nhịp, trong khoảng \qty{5}{s}. Với mode 4 và 5, gõ nhẹ vào sợi dây bằng hai ngón tay lần lượt. Đổi nhịp một chút cho đến khi dao động lớn lên nhanh nhất.
3. Dừng lại khi dao động lớn nhất khoảng \qty{8}{mm}, và bỏ tay ra. Quay dao động tự do trong ít nhất 10 chu kì.
4. Làm các bước 1 đến 3 cho mỗi mode từ 1 đến 5.
5. Trong Tracker, đặt tốc độ khung hình là 240 khung hình mỗi giây, vì một tệp quay chậm thường phát ở 30. Đặt thang đo bằng thước dây. Theo dõi hạt 1, hạt chuyển động trong mọi mode.
6. Đọc thời gian $t_{10}$ của 10 dao động của hạt 1, từ một cực đại đến cực đại thứ mười sau nó. Trong khung hình có dao động lớn nhất, đọc độ dịch chuyển của mỗi hạt so với vị trí đứng yên của nó, chiều dương hướng lên.

*Phân tích.*

1. Khớp $l = l_0 + Mg/k_\mathrm{b}$ với số liệu hiệu chuẩn, và tìm hằng số dây $k_\mathrm{b}$ và chiều dài khi chùng $l_0$.
2. Tìm $\Delta L$ từ $s$ bằng @eq:chn-lab-sag, và lực căng $F_\mathrm{T} = k_\mathrm{b}(D + \Delta L - l_0)$.
3. Tìm $\omega_0$ và các tần số của mô hình từ @eq:chn-omega-n, và các tần số đo được $f_n = 10/t_{10}$.
4. Vẽ $f_n$ theo $k_n = n\pi/D$, cùng với đường cong của @eq:chn-dispersion và đường thẳng $f = vk/2\pi$ của một sợi dây trơn, $v = \sqrt{F_\mathrm{T}/\mu}$ với $\mu = m/a$.
5. So sánh mỗi dạng với $\sin(jn\pi/6)$.

::: safety
Đeo kính bảo hộ trong suốt bài thực hành, kể cả khi hiệu chuẩn. Sợi dây bị kéo căng tích trữ năng lượng bằng $\frac12 F_\mathrm{T}$ nhân với độ giãn của nó. Ở \qty{2.4}{N}, độ giãn là \qty{0.40}{m} và năng lượng là \qty{0.48}{J}. Ở \qty{4}{N}, độ giãn là \qty{0.67}{m} và năng lượng là \qty{1.3}{J}, đủ để ném một hạt đi với tốc độ \qty{11}{m/s}. Giữ lực căng trong khoảng từ \qty{1}{N} đến \qty{4}{N}, tức là hai cái kẹp cách nhau từ 0,97 đến \qty{1.47}{m} với sợi dây này (@fig:chn-lab-energy). Dưới \qty{1}{N}, các hạt võng xuống \qty{18}{cm} và mô hình không còn đúng. Hãy kẹp hai đầu, vì một nút buộc trên dây chun bị trượt. Các dây rút giữ mỗi hạt trên đoạn dây của nó, và dây an toàn giữ các hạt nếu sợi dây bị đứt. Chặn hai chiếc ghế bằng vật nặng, giữ mặt bạn ngoài đường thẳng của sợi dây, và kiểm tra xem sợi dây có vết cắt không trước mỗi lần đo.
:::
:::

::: figure fig:chn-lab-energy {fig=m2-05-lab-energy width=0.75}
Năng lượng tích trữ trong sợi dây của bài thực hành, $F_\mathrm{T}^2/2k_\mathrm{b}$ với $k_\mathrm{b} = \qty{6.0}{N/m}$, theo lực căng. Dải tô màu đánh dấu khoảng an toàn từ \qty{1}{N} đến \qty{4}{N}, và chấm tròn là lực căng của bài thực hành. Năng lượng tăng theo bình phương của lực căng: ở \qty{4}{N} nó gần gấp ba năng lượng ở \qty{2.4}{N}.
:::

## Các số đọc

*Số đọc mô phỏng.* Các bảng cho [các số đọc mô phỏng]{.idx key="số đọc mô phỏng"}, không phải một phép đo. Chương trình của bộ dữ liệu `chn-beaded-string` tính chúng từ mô hình của mục này, không làm tròn bên trong mô hình. Nó dùng $l_0 = \qty{0.800}{m}$, $k_\mathrm{b} = \qty{6.0}{N/m}$, $D = \qty{1.200}{m}$, $m = \qty{20.6}{g}$, độ võng của @eq:chn-lab-sag và hai đầu cố định. Nó cộng thêm một sai số ngẫu nhiên \qty{2}{mm} vào mỗi chiều dài và vào độ võng, một sai số \qty{0.006}{s} vào mỗi thời gian của 10 dao động, và một sai số \qty{0.7}{mm} vào mỗi độ dịch chuyển. Một lần đo thật nên thay thế chúng, và các nghi vấn của chương đề nghị một lần đo như vậy. Hãy tự làm các lần đo của bạn và dùng số liệu của chính bạn.

Phép hiệu chuẩn cho các chiều dài $l = 0.961$; 1,125; 1,292 và \qty{1.449}{m} với $M = 100$; 200; 300 và \qty{400}{g} (@fig:chn-lab-calibration). Năm hạt nặng tổng cộng \qty{103}{g}, nên $m = \qty{20.6}{g}$, và hạt giữa treo thấp $s = \qty{7.3}{cm}$.

::: figure fig:chn-lab-calibration {fig=m2-05-lab-calibration width=0.75}
Phép hiệu chuẩn sợi dây: mô phỏng, không phải một phép đo. Chiều dài giữa hai dấu đầu theo trọng lượng $Mg$ của cái túi, cùng với đường khớp. Độ dốc là $1/k_\mathrm{b}$, và đường thẳng cắt trục tại chiều dài khi chùng $l_0$. Mũi tên đánh dấu lực căng trong bài thực hành.
:::

| $n$ | $t_{10}$ (s) | $y_1$ (mm) | $y_2$ (mm) | $y_3$ (mm) | $y_4$ (mm) | $y_5$ (mm) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 4,944 | 4,8 | 7,1 | 8,9 | 6,6 | 4,3 |
| 2 | 2,564 | 7,5 | 8,1 | -0,9 | -8,2 | -7,5 |
| 3 | 1,815 | 7,7 | 1,5 | -8,0 | -0,4 | 8,1 |
| 4 | 1,478 | 7,7 | -8,2 | 1,4 | 8,0 | -7,9 |
| 5 | 1,332 | 5,4 | -7,1 | 7,6 | -5,2 | 3,0 |

@fig:chn-lab-track cho thấy đường đi của hạt 1 trong dao động tự do của mode 3. Dao động giữ một tần số và tắt dần chậm, nên lần khởi động đã cho một mode sạch.

::: figure fig:chn-lab-track {fig=m2-05-lab-track width=1}
Đường đi của hạt 1 trong dao động tự do của mode 3: mô phỏng, không phải một phép đo. Hai vạch cách nhau 10 dao động, $t_{10} = \qty{1.815}{s}$. Dao động nhỏ dần chậm, vì sợi dây và không khí lấy đi năng lượng.
:::

## Phân tích

Phép khớp cho $k_\mathrm{b} = \qty{6.01(5)}{N/m}$ và $l_0 = \qty{0.799(4)}{m}$, nên một sợi dây thẳng sẽ chịu lực căng $k_\mathrm{b}(D - l_0) = \qty{2.41}{N}$. Độ võng cho $\theta = s/(4.5a) = \qty{0.081}{rad}$ và $\Delta L = \qty{1.15}{cm}$ theo @eq:chn-lab-sag. Vậy $F_\mathrm{T} = \qty{2.481(10)}{N}$, lớn hơn 3 phần trăm. Khi đó $\kappa = \qty{12.41}{N/m}$, $\omega_0 = \qty{24.54}{rad/s}$ và $\omega_0/\pi = \qty{7.81}{Hz}$, với độ bất định 0,3 phần trăm do $F_\mathrm{T}$ và $m$. Một thời gian của 10 dao động chính xác tới \qty{0.006}{s}, khoảng một khung hình ở mỗi đầu. Các số trong ngoặc là độ bất định ở các chữ số cuối.

| $n$ | $k_n$ (rad/m) | $f_n = 10/t_{10}$ (Hz) | $f_n$ của mô hình (Hz) | $f_n/f_1$ | $\sin(n\pi/12)/\sin(\pi/12)$ | dây trơn $nv/2D$ (Hz) |
| --- | --- | --- | --- | --- | --- | --- |
| 1 | 2,62 | 2,023(2) | 2,022(6) | 1 | 1 | 2,05 |
| 2 | 5,24 | 3,900(9) | 3,906(12) | 1,928 | 1,932 | 4,09 |
| 3 | 7,85 | 5,510(18) | 5,523(18) | 2,724 | 2,732 | 6,14 |
| 4 | 10,47 | 6,766(27) | 6,765(22) | 3,345 | 3,346 | 8,18 |
| 5 | 13,09 | 7,508(34) | 7,545(24) | 3,712 | 3,732 | 10,2 |

Mỗi tần số đo được khớp với mô hình trong phạm vi một [độ bất định tổng hợp]{.idx key="độ bất định!tổng hợp"} (@fig:chn-lab-results). Các tỉ số $f_n/f_1$ khớp với các tỉ số sin trong phạm vi 0,6 phần trăm, và chúng không cần lực căng lẫn khối lượng. Sợi dây trơn, với $v = \sqrt{F_\mathrm{T}/\mu} = \qty{4.91}{m/s}$, cho đúng $f_1$ nhưng đặt mode 5 ở \qty{10.2}{Hz}. Các hạt dao động ở \qty{7.5}{Hz}, thấp hơn 27 phần trăm. Các điểm uốn cong dần về tần số cắt $\omega_0/\pi = \qty{7.81}{Hz}$ tại $k = \pi/a$. Đây là hệ thức tán sắc của một chuỗi thật, đo được. Chương 6 lấy giới hạn của nhiều hạt nhỏ, khi đó đường cong trở thành đường thẳng của sợi dây.

::: figure fig:chn-lab-results {fig=m2-05-lab-results width=1}
Kết quả của các lần đo mô phỏng, không phải một phép đo. (a) Năm tần số đo được theo số sóng $k_n = n\pi/D$. Đường cong là hệ thức tán sắc @eq:chn-dispersion của chuỗi. Đường đứt nét là một sợi dây trơn có cùng khối lượng trên một đơn vị chiều dài và cùng lực căng. Đường cong dừng ở tần số cắt. (b) Tần số đo được trừ tần số của mô hình, với thanh sai số tổng hợp của cả hai.
:::

Các dạng cũng khớp (@fig:chn-lab-shapes). Mode $n$ đổi dấu $n - 1$ lần. Một số hạt nằm tại các nút của đường sin: hạt 3 trong mode 2 và 4, và hạt 2 và 4 trong mode 3. Chúng chuyển động không quá \qty{1.5}{mm}. Khớp $A\sin(jn\pi/6)$ với mỗi hàng để lại một độ lệch căn quân phương từ 0,5 đến \qty{1.0}{mm}, cỡ sai số của một lần đọc.

::: figure fig:chn-lab-shapes {fig=m2-05-lab-shapes width=1}
Dạng của năm mode trong khung hình có dao động lớn nhất: mô phỏng, không phải một phép đo. Các chấm là năm hạt với thanh sai số của chúng, và đường cong là đường sin khớp $A\sin(n\pi x/D)$ giữa hai cái kẹp.
:::

## Độ bất định

Mô hình bỏ qua ba hiệu ứng mà các số đọc mô phỏng không cho thấy. Thứ nhất, một sợi dây chun bị võng làm cứng thêm các mode đối xứng 1, 3 và 5, vì dao động của chúng làm thay đổi chiều dài sợi dây ở bậc nhất. Với độ võng này, ước lượng là khoảng 1 phần trăm cho mode 1 và nhỏ hơn nhiều cho mode 3 và 5. Thứ hai, sợi dây có khối lượng khoảng \qty{2}{g}, so với \qty{103}{g} của các hạt, và điều này làm mọi tần số giảm tới 1 phần trăm. Thứ ba, một sợi dây chun thật không tuyến tính và [bị rão]{.idx key="sự rão của cao su"} dưới tải. Vì vậy hãy hiệu chuẩn lại sau các lần đo, và dùng giá trị trung bình của hai giá trị $k_\mathrm{b}$.

*Bản ghi của bạn.* Lập hai bảng và vẽ hai đồ thị. Một lần đo thật sẽ cho mode 1 cao hơn mô hình khoảng 1 phần trăm, do hiệu ứng thứ nhất. Nếu nó lệch nhiều hơn, hãy đo lại độ võng và hiệu chuẩn lại. Nếu một tần số không khớp và đường đi của nó thay đổi độ lớn khi dao động, thì hai mode đã bị trộn: hãy kích thích lại, gần nhịp hơn. Các kí hiệu $k_\mathrm{b}$, $l_0$, $l$, $M$, $D$, $s$, $\theta$, $\Delta L$ và $t_{10}$ là cục bộ trong bài thực hành này.
