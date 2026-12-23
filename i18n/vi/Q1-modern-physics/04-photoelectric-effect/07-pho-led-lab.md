---
title: "Thí nghiệm: Hằng số Planck từ các đèn LED"
source: content/Q1-modern-physics/04-photoelectric-effect/07-pho-led-lab.md
source_hash: "d4fe6f91"
translator: agent
reviewed_by: ""
---

Millikan cần chân không và một bề mặt kim loại vừa cắt để đo $h$, nhưng bạn có thể đo nó trên mặt bàn với các đèn LED. Trong hiện tượng quang điện, một photon trao năng lượng cho một electron. Điốt phát quang, hay đèn LED, làm điều ngược lại: một electron được dòng điện đẩy qua đèn trao năng lượng cho một photon. Thí nghiệm này dùng sáu đèn LED có màu khác nhau và bộ dụng cụ có bo mạch vi điều khiển. Kết quả kém chính xác hơn kết quả của Millikan, và lí do của điều đó là một phần của thí nghiệm.

## Đèn LED như hiện tượng quang điện đảo ngược

Đèn LED là một tinh thể bán dẫn nhỏ, trong đó hai miền gặp nhau (@fig:pho-band-gap). Một miền có thêm electron trong vùng dẫn, miền kia có thêm lỗ trống trong vùng hoá trị. Hiệu điện thế $V$ theo chiều thuận đẩy electron và lỗ trống vào miền nơi chúng gặp nhau. Khi một electron rơi từ vùng dẫn vào một lỗ trống, nó cho một photon có năng lượng gần bằng vùng cấm, $h\nu \approx E_\mathrm{g}$. Vậy vùng cấm của vật liệu quyết định màu của đèn LED. Các đèn LED đỏ, da cam và vàng được làm bằng AlGaInP, một hợp chất của nhôm, gali, indi và phốtpho. Các đèn LED lục, lam và tím được làm bằng InGaN, một hợp chất của indi, gali và nitơ.

Mỗi electron đi qua nhận năng lượng $eV$ từ nguồn. Để cho một photon $h\nu$, một electron cần khoảng $eV \approx h\nu$. Vậy dòng điện nhỏ cho tới khi hiệu điện thế tới gần $h\nu/e$, và sau đó nó tăng nhanh. Hiệu điện thế tại đó một dòng điện được chọn chạy qua, ở đây là $\qty{1}{mA}$, là **điện áp mở** $V_\mathrm{on}$ của đèn LED, và mô hình đơn giản là

$$
eV_\mathrm{on} \approx h\nu = \frac{hc}{\lambda}.
$$ {#eq:pho-led}

Đường thẳng của $V_\mathrm{on}$ theo $\nu$ với nhiều đèn LED có hệ số góc $h/e$, như đường thẳng của Millikan. Nhưng mô hình này kém chính xác hơn phương trình Einstein. Dòng điện không bắt đầu tại một hiệu điện thế sắc nét. Nó tăng như $e^{eV/(nk_\mathrm{B}T)}$, trong đó $n$ nằm giữa 1 và 3 với phần lớn đèn LED, nên $V_\mathrm{on}$ phụ thuộc vào dòng điện được chọn. Chuyển động nhiệt trong tinh thể làm năng lượng của electron và lỗ trống trải rộng. Ánh sáng của đèn LED cũng có bước sóng trải rộng, khoảng 20 đến $\qty{30}{nm}$. Trong một số vật liệu, photon có năng lượng lớn hơn $eV_\mathrm{on}$, và trong các vật liệu khác thì nhỏ hơn. Thí nghiệm cho thấy các hiệu ứng này lớn đến đâu.

## Thí nghiệm

::: lab lab:pho-led-planck (Hằng số Planck từ sáu đèn LED) {kind=home kit=maker}
*Mục tiêu.* Đo dòng điện qua sáu đèn LED có màu khác nhau theo hiệu điện thế. Tìm điện áp mở $V_\mathrm{on}$ của mỗi đèn tại $\qty{1}{mA}$. Sau đó tìm $h$ từ hệ số góc của $V_\mathrm{on}$ theo tần số của ánh sáng.

*Dụng cụ.* Bạn cần bo mạch vi điều khiển của bộ dụng cụ maker cùng cáp USB, bảng mạch thử và dây nối. Bạn cũng cần sáu điện trở: $\qty{10}{k\ohm}$, $\qty{4.7}{k\ohm}$, $\qty{2.2}{k\ohm}$, $\qty{1}{k\ohm}$, $\qty{470}{\ohm}$ và $\qty{220}{\ohm}$. Các phần còn lại là sáu đèn LED của bộ dụng cụ (đỏ, da cam, vàng, lục, lam và tím), đồng hồ vạn năng, và máy quang phổ dùng điện thoại của @lab:cri-phone-spectrometer. Nếu bạn không có bộ dụng cụ, hãy làm phần phân tích với bản ghi mẫu ở dưới.

*Lắp đặt.* Nối chân $\qty{5}{V}$ qua một điện trở $R$ tới chân dài của đèn LED, tức anốt. Nối chân ngắn, tức catốt, tới chân nối đất, @fig:pho-led-circuit. Nối điểm giữa điện trở và đèn LED tới một đầu vào tương tự của bo mạch. Đầu vào đọc hiệu điện thế $V_\mathrm{b}$ trên đèn LED với 10 bit: một bước là $5/1024 = \qty{4.88}{mV}$. Dòng điện trong điện trở và trong đèn LED như nhau,

$$
I = \frac{V_5 - V_\mathrm{b}}{R},
$$ {#eq:pho-led-current}

trong đó $V_5$ là hiệu điện thế của chân $\qty{5}{V}$. Đầu vào tương tự lấy một dòng điện nhỏ hơn $\qty{1}{\micro A}$, bạn có thể bỏ qua dòng này.

::: figure fig:pho-led-circuit {fig=q1-04-led-circuit width=0.6}
Mạch điện của thí nghiệm. Bo mạch cho $V_5$ và đọc $V_\mathrm{b}$ tại đầu vào A0 của nó. Dòng điện là $I = (V_5 - V_\mathrm{b})/R$.
:::

*Các bước.*

1. Nối bo mạch với một máy tính bằng cáp USB, và đo $V_5$ bằng đồng hồ vạn năng. Nó thường thấp hơn $\qty{5}{V}$ từ 0,5 đến 2 phần trăm.
2. Nạp một chương trình đọc đầu vào A0 và in số đọc theo vôn, $V_\mathrm{b} = 5 \times N/1024$ với số đếm $N$.
3. Với mỗi đèn LED, lần lượt lắp từng điện trở trong sáu điện trở, từ $\qty{10}{k\ohm}$ đến $\qty{220}{\ohm}$, và ghi lại $V_\mathrm{b}$. Dòng điện đi từ khoảng $\qty{0.2}{mA}$ tới khoảng $\qty{13}{mA}$.
4. Đo bước sóng đỉnh của mỗi đèn LED bằng máy quang phổ dùng điện thoại, với điện trở $\qty{1}{k\ohm}$. Hướng đèn LED vào khe từ khoảng cách vài xentimét. Nếu bạn không có máy quang phổ, hãy lấy bước sóng đỉnh từ bảng dữ liệu của đèn LED.

*Phân tích.*

1. Với mỗi số đọc, tính $I$ theo @eq:pho-led-current. Vẽ $\ln I$ theo $V_\mathrm{b}$ cho sáu đèn LED trên một đồ thị.
2. Với mỗi đèn LED, tìm hai số đọc ở hai bên của $\qty{1}{mA}$, và nội suy trên một đường thẳng theo $\ln I$ để tìm $V_\mathrm{on}$.
3. Tính tần số $\nu = c/\lambda$ của mỗi bước sóng đỉnh.
4. Làm khớp một đường thẳng $V_\mathrm{on} = a + b\nu$ với sáu điểm bằng bình phương tối thiểu, cùng sai số chuẩn của hệ số góc (math3:P2, Chương 10). Khi đó $h = eb$.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải phép đo. Chúng đến từ một mô hình trong đó mỗi đèn LED tuân theo

$$
V_\mathrm{b} = V_\mathrm{x} + n\,\frac{k_\mathrm{B}T}{e}\ln\frac{I}{\qty{1}{mA}} + IR_\mathrm{s},
$$ {#eq:pho-led-model}

tại $T = \qty{298.15}{K}$, trong đó $k_\mathrm{B}T/e = \qty{25.69}{mV}$. Mô hình có $n = 2$ và $R_\mathrm{s} = 8$ đến $\qty{9}{\ohm}$ với các đèn LED đỏ, da cam và vàng, và $n = 3$ và $R_\mathrm{s} = \qty{12}{\ohm}$ với ba đèn còn lại. Các giá trị $V_\mathrm{x}$ của mô hình, tức hiệu điện thế tại $\qty{1}{mA}$ khi không có điện trở nối tiếp $R_\mathrm{s}$, là 1,80; 1,87; 1,92; 2,40; 2,60 và $\qty{2.98}{V}$. Bo mạch mô hình có $V_5 = \qty{4.961}{V}$. Mỗi số đọc có sai số ngẫu nhiên bằng 0,6 lần bước và được làm tròn tới bước của đầu vào. Sáu đèn LED có các đỉnh thật tại 630, 605, 590, 525, 470 và $\qty{405}{nm}$. Các đèn LED của bạn khác, nên hãy dùng các số đọc của chính bạn.

| LED | $\lambda$ (nm) | $\qty{10}{k\ohm}$ | $\qty{4.7}{k\ohm}$ | $\qty{2.2}{k\ohm}$ | $\qty{1}{k\ohm}$ | $\qty{470}{\ohm}$ | $\qty{220}{\ohm}$ | $V_\mathrm{on}$ (V) |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| đỏ | 631 | 1,743 | 1,787 | 1,826 | 1,885 | 1,948 | 2,041 | 1,808 |
| da cam | 606 | 1,816 | 1,851 | 1,899 | 1,948 | 2,012 | 2,104 | 1,878 |
| vàng | 589 | 1,865 | 1,904 | 1,948 | 2,007 | 2,070 | 2,158 | 1,929 |
| lục | 523 | 2,300 | 2,358 | 2,422 | 2,505 | 2,583 | 2,695 | 2,410 |
| lam | 469 | 2,495 | 2,554 | 2,612 | 2,686 | 2,773 | 2,886 | 2,607 |
| tím | 406 | 2,861 | 2,920 | 2,988 | 3,052 | 3,130 | 3,232 | 2,997 |

Các cột dưới các điện trở cho $V_\mathrm{b}$ tính bằng vôn, và $\lambda$ là đỉnh đo bằng máy quang phổ. Trong @fig:pho-led-iv bạn thấy $\ln I$ theo $V_\mathrm{b}$. Mỗi đèn LED cho một đường gần như thẳng, như @eq:pho-led-model cho. Ở các dòng điện lớn nhất, đường hơi cong lên vì $IR_\mathrm{s}$ cộng thêm vào hiệu điện thế.

::: figure fig:pho-led-iv {fig=q1-04-led-iv width=1}
Dòng điện theo hiệu điện thế của sáu đèn LED, từ bản ghi mẫu mô phỏng, không phải một phép đo, trên một trục lôgarit của dòng điện. Đường đứt nét đánh dấu $\qty{1}{mA}$, nơi mỗi hàng cho điện áp mở của nó.
:::

*Đèn LED đỏ.* Các số đọc ở hai bên của $\qty{1}{mA}$ là các số đọc với $\qty{4.7}{k\ohm}$ và $\qty{2.2}{k\ohm}$. Theo @eq:pho-led-current, $I_1 = (4{,}961 - 1{,}787)/4700 = \qty{0.6753}{mA}$ và $I_2 = (4{,}961 - 1{,}826)/2200 = \qty{1.4250}{mA}$. Trên một đường thẳng theo $\ln I$,

$$
V_\mathrm{on} = 1.787 + (1.826 - 1.787)\,\frac{\ln(1/0.6753)}{\ln(1.4250/0.6753)} = \qty{1.808}{V}.
$$

Đỉnh tại $\qty{631}{nm}$ có $h\nu = hc/\lambda = \qty{1.965}{eV}$, nên $eV_\mathrm{on}$ thấp hơn năng lượng của photon $\qty{0.157}{eV}$.

Sáu điểm và phép khớp ở trong @fig:pho-led-fit. Phép khớp cho hệ số góc $b = (4{,}66 \pm 0{,}34) \times 10^{-15}\ \mathrm{V\,s}$ và tung độ gốc $a = \qty{-0.395}{V}$, nên

$$
h = eb = (7.47 \pm 0.55) \times 10^{-34}\ \mathrm{J\,s}.
$$

Giá trị này cao hơn $h$ chính xác 12,8 phần trăm, và cách nó 1,5 sai số chuẩn. Các phần dư là $-0{,}014$, $-0{,}035$, $-0{,}050$, $+0{,}131$, $+0{,}020$ và $\qty{-0.052}{V}$, với đèn LED lục ở cao hơn hẳn đường thẳng.

::: figure fig:pho-led-fit {fig=q1-04-led-fit width=1}
Các điện áp mở tại $\qty{1}{mA}$ của sáu đèn LED theo tần số tại các đỉnh của chúng, từ bản ghi mẫu mô phỏng, không phải một phép đo. Đường liền là phép khớp bình phương tối thiểu. Đường đứt nét có hệ số góc $h/e$ của $h$ chính xác và đi qua điểm trung bình của các điểm.
:::

*Kết quả.* Bản ghi mẫu cho $h = (7{,}47 \pm 0{,}55) \times 10^{-34}\ \mathrm{J\,s}$, cao hơn giá trị chính xác 13 phần trăm. Các đèn LED cho thấy năng lượng của photon tăng tỉ lệ với tần số, với hệ số góc có độ lớn đúng. Nhưng chúng không đo $h$ tốt bằng đường thẳng của Millikan.

*Nghi vấn.* Mô hình biết vì sao kết quả cao. Trong mô hình, độ chênh $eV_\mathrm{on} - h\nu$ bằng $-0{,}157$, $-0{,}168$ và $\qty{-0.176}{eV}$ với các đèn LED đỏ, da cam và vàng. Với các đèn LED lục, lam và tím, nó bằng $+0{,}039$, $-0{,}037$ và $\qty{-0.057}{eV}$. Vậy hai vật liệu có độ chênh khác nhau. Ba đèn LED của mỗi vật liệu cho các hệ số góc $3{,}60 \times 10^{-15}\ \mathrm{V\,s}$ và $3{,}59 \times 10^{-15}\ \mathrm{V\,s}$, cả hai thấp hơn $h/e$ 13 phần trăm. Một đường thẳng đi qua cả hai vật liệu dốc hơn vì độ chênh nhảy khoảng $\qty{0.15}{eV}$ giữa chúng. Đây là sai số hệ thống: thêm số đọc không làm nó nhỏ đi, và sai số chuẩn của phép khớp không cho thấy nó. Các đèn LED thật có độ chênh cỡ này, với dấu bất kì.

Việc chọn dòng điện cũng làm dịch kết quả. Tại $\qty{0.5}{mA}$ bản ghi mẫu cho hệ số góc cao hơn $h/e$ 10,3 phần trăm, tại $\qty{1}{mA}$ 12,8 phần trăm và tại $\qty{3}{mA}$ 16,3 phần trăm. Đó là vì hiệu điện thế tăng theo dòng điện như $n\,k_\mathrm{B}T/e$ nhân với $\ln I$, và $n$ lớn hơn với các đèn LED InGaN. Các sai số khác nhỏ: một bước của đầu vào là $\qty{4.88}{mV}$, và phép nội suy theo $\ln I$ thêm ít hơn $\qty{2}{mV}$. Dung sai 5 phần trăm của $R$ thay đổi $I$ 5 phần trăm và thay đổi $V_\mathrm{on}$ nhiều nhất $3 \times \qty{25.7}{mV} \times 0{,}05 = \qty{3.9}{mV}$. Ánh sáng của đèn LED có độ rộng khoảng 4 đến 6 phần trăm bước sóng. Đỉnh của nó dịch đi vài nanômét theo dòng điện và nhiệt độ. Sai số $\qty{2}{nm}$ ở đỉnh tại $\qty{631}{nm}$ thay đổi $\nu$ 0,3 phần trăm.

Đèn LED tím cho thấy độ lớn của các độ chênh tại một điểm. Đỉnh của nó tại $\qty{406}{nm}$ có $h\nu = \qty{3.054}{eV}$, và $V_\mathrm{on} = \qty{2.997}{V}$: mô hình đơn giản của @eq:pho-led đúng tới 2 phần trăm với đèn LED này. Với đèn LED đỏ, nó đúng tới 8 phần trăm.

*Bản ghi của bạn.* Lập cùng bảng đó và hai đồ thị với các đèn LED của bạn. Hệ số góc của bạn có sai khác $h/e$ không quá 20 phần trăm không? Làm khớp riêng các đèn LED của mỗi vật liệu và so sánh các hệ số góc. Chọn $\qty{0.5}{mA}$ và $\qty{3}{mA}$ thay cho $\qty{1}{mA}$ và xem $h$ thay đổi thế nào.

::: safety
Luôn đặt một điện trở ít nhất $\qty{220}{\ohm}$ nối tiếp với đèn LED. Không có điện trở, đèn LED nối vào chân $\qty{5}{V}$ sẽ nhận quá nhiều dòng điện và bị hỏng. Không nhìn vào đèn LED tím từ khoảng cách gần. Ánh sáng $\qty{405}{nm}$ của nó gần tử ngoại và mắt thấy nó mờ, nên bạn không nhận ra rằng nó sáng mạnh. Hãy nhìn các đèn LED từ bên cạnh, hoặc qua máy quang phổ.
:::
:::

Một đèn LED $\qty{1}{mA}$ tại $\qty{2}{V}$ tiêu thụ $\qty{2}{mW}$ và phát ra một phần của công suất đó dưới dạng ánh sáng. Các đèn LED tốt nhất ngày nay biến hơn một nửa công suất điện thành ánh sáng. Một đèn có dây tóc ở $\qty{2700}{K}$ chỉ phát ra khoảng 5 phần trăm công suất của nó dưới dạng ánh sáng nhìn thấy (@mis:bbr-black-looks-black).
