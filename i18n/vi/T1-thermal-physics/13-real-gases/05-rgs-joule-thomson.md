---
title: Cái lạnh từ một chiếc van
source: content/T1-thermal-physics/13-real-gases/05-rgs-joule-thomson.md
source_hash: "ebea449d"
translator: agent
reviewed_by: ""
---

Một thợ lặn xuống dưới lớp băng của một mặt hồ, trên lưng là bình không khí \qty{200}{bar}. Chiếc van đầu tiên trên bình hạ áp suất không khí xuống khoảng \qty{10}{bar}, và kim loại của nó lạnh tới mức nước đá có thể làm nó kẹt cứng. Vậy mà trong van chẳng có gì làm lạnh cả. Nó không có bơm, cũng không có chất lỏng lạnh nào. Không khí tuôn qua một khe hẹp, và đi ra ở khoảng \qty{-20}{°C} nếu nó đi vào ở \qty{12}{°C}. Khí lí tưởng thì đi vào ấm bao nhiêu, đi ra ấm bấy nhiêu. Vậy cái lạnh này là do lực giữa các phân tử. Năm 1895, cũng hiệu ứng ấy đã biến không khí thành chất lỏng, từng lít một.

## Van tiết lưu giữ nguyên cái gì

James Joule và William Thomson, về sau là Huân tước Kelvin, đã đo hiện tượng này trong những năm 1850. Họ ép khí đi qua một nút bông không cho nhiệt lọt vào (@fig:rgs-throttle). Nút bông là một van tiết lưu, như chiếc ống hẹp của tủ lạnh trong @sec:frg-vapour-compression. Khí chảy chậm qua đó, và áp suất của nó hạ từ $p_1$ xuống $p_2$.

::: figure fig:rgs-throttle {fig=t1-13-throttle width=0.9}
Một nút xốp với một mol khí, trước và sau. Pit-tông bên trái đẩy mol khí vào và thực hiện lên nó công $p_1V_1$. Mol khí đẩy lùi pit-tông bên phải và cho đi công $p_2V_2$. Không có nhiệt nào vào, nên $U + pV$ ở hai phía bằng nhau.
:::

Hãy theo dõi một mol. Khí ở phía sau đẩy nó vào và thực hiện công $p_1V_1$. Nó đẩy khí ở phía trước ra và thực hiện công $p_2V_2$. Không có nhiệt đi vào, nên $U_2 - U_1 = p_1V_1 - p_2V_2$. Đây lại là @eq:frg-throttle:
$$ H_1 = H_2 . $$ {#eq:rgs-throttle}
Van tiết lưu giữ nguyên entanpi. Với khí lí tưởng, $H$ chỉ phụ thuộc vào nhiệt độ, nên nhiệt độ cũng giữ nguyên.

Khí thực có hai lí do để làm khác đi.

- *Lực hút.* Các phân tử rời xa nhau, và việc đó tốn năng lượng, như trong @eq:rgs-internal. Năng lượng lấy từ chuyển động của chúng, nên khí lạnh đi.
- *Tích $pV$.* Nơi lực hút thắng, khí đặc có $pV$ nhỏ hơn $RT$. Nó nhận vào ít công hơn nó cho ra, và lại lạnh đi. Nơi kích thước thắng, ở phía đặc $pV$ lớn hơn $RT$. Khi đó khí nhận vào nhiều công hơn nó cho ra, và điều ấy làm nó nóng lên.

Vậy lực hút làm lạnh khí hai lần, còn kích thước làm nóng khí một lần. Bên nào thắng thì tuỳ nhiệt độ.

## Lạnh đi bao nhiêu

::: definition def:rgs-joule-thomson (Hiệu ứng Joule-Thomson)
Sự thay đổi nhiệt độ của một chất khí trong van tiết lưu là **hiệu ứng Joule-Thomson**. *Hệ số Joule-Thomson* là độ dốc của nhiệt độ theo áp suất khi entanpi không đổi:
$$ \mu_\mathrm{JT} = \left(\frac{\partial T}{\partial p}\right)_H . $$ {#eq:rgs-jt}
Trong van tiết lưu áp suất giảm, nên khí có $\mu_\mathrm{JT}$ dương thì lạnh đi, còn khí có $\mu_\mathrm{JT}$ âm thì nóng lên.
:::

::: derivation der:rgs-jt (Độ lạnh đi suy từ phương trình trạng thái)
Với một mol, $\mathrm{d}H = T\,\mathrm{d}S + V_\mathrm{m}\,\mathrm{d}p$. Thay đổi áp suất ở nhiệt độ không đổi, và dùng hệ thức Maxwell @eq:mxr-ds-dp cho độ dốc của $S$:
$$ \left(\frac{\partial H}{\partial p}\right)_T = V_\mathrm{m} - T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p . $$
Ở áp suất không đổi, $\mathrm{d}H = C_p\,\mathrm{d}T$. Trong van tiết lưu, hai thay đổi bù nhau, $C_p\,\mathrm{d}T + (\partial H/\partial p)_T\,\mathrm{d}p = 0$, nên
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left[T\left(\frac{\partial V_\mathrm{m}}{\partial T}\right)_p - V_\mathrm{m}\right] . $$ {#eq:rgs-jt-state}
Theo @eq:rgs-shift, khí loãng có $V_\mathrm{m} = RT/p + B$. Phần lí tưởng triệt tiêu, và
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left(T\frac{\mathrm{d}B}{\mathrm{d}T} - B\right) . $$ {#eq:rgs-jt-virial}
Với khí van der Waals, $B = b - a/(RT)$ theo @eq:rgs-b-vdw, nên
$$ \mu_\mathrm{JT} = \frac{1}{C_p}\left(\frac{2a}{RT} - b\right) . $$ {#eq:rgs-jt-vdw}
:::

::: lean der:rgs-jt
Lean kiểm tra phép suy ra này từ năng lượng Gibbs của khí, với $C_p \ne 0$. Theo giả thiết, entanpi không đổi khi khí qua van tiết lưu. Lean tìm độ dốc của nhiệt độ cho một phương trình trạng thái bất kì. Sau đó nó tìm @eq:rgs-jt-virial và @eq:rgs-jt-vdw cho hai dạng của $V_\mathrm{m}$.
:::

Cách đếm ở trên hiện lại ở đây: trong dấu ngoặc, $a$ có mặt hai lần, còn $b$ một lần. Khi lạnh, số hạng thứ nhất thắng, và khí lạnh đi. Khi nóng, $b$ thắng, và khí nóng lên.

::: example ex:rgs-jt-nitrogen (Nitơ trong một chiếc van)
Nitơ ở \qty{300}{K} có $B = \qty{-4.6}{cm^3/mol}$, và cứ thêm một kelvin thì $B$ tăng \qty{0.192}{cm^3/mol}. $C_p$ bằng \qty{29.2}{J/(mol.K)}. Nó lạnh đi bao nhiêu trong một chiếc van từ 11 xuống \qty{1}{bar}?

*Giải.* Dấu ngoặc trong @eq:rgs-jt-virial bằng $300 \times 0{,}192 + 4{,}6 = \qty{62.2}{cm^3/mol}$. Vậy $\mu_\mathrm{JT} = 62{,}2\times 10^{-6}/29{,}2 = \qty{2.13e-6}{K/Pa}$, tức \qty{0.21}{K} cho mỗi bar. Với \qty{10}{bar}, đó là \qty{2.1}{K}.

*Kiểm tra.* Hệ số đo được ở \qty{1}{bar} cũng thế, 0,21 kelvin cho mỗi bar [@lemmon2026]. Các hằng số van der Waals trong bảng ở @sec:rgs-van-der-waals cho 0,24. Chưa phải là một cơn gió lạnh, nhưng một bình ở \qty{200}{bar} có độ giảm áp suất gấp 20 lần thế. Khi đó phép nhân đơn giản sẽ cho \qty{42}{K}. Khí thực lạnh đi \qty{31}{K}, vì $\mu_\mathrm{JT}$ nhỏ dần khi khí đặc.
:::

Joule và Thomson tìm được \qty{0.26}{K} với không khí và \qty{1.2}{K} với cacbon điôxit cho mỗi atmôtphe, ở nhiệt độ của một căn phòng mát [@joule1854]. Cả hai con số đều đúng, sai khoảng \qty{10}{\%}. Họ còn thấy không khí ở \qty{0}{°C} lạnh đi gấp đôi so với ở \qty{100}{°C}. Và có một chất khí làm ngược lại. Hiđrô ra khỏi nút bông ấm hơn lúc đi vào [@joule1862].

::: figure fig:rgs-jt-coefficient {fig=t1-13-jt-coefficient width=0.9}
Hệ số Joule-Thomson của bốn chất khí ở \qty{1}{bar} [@lemmon2026]. Trên đường số không, khí lạnh đi trong van tiết lưu; dưới đường ấy, khí nóng lên. Ở nhiệt độ phòng, heli và hiđrô nằm dưới đường.
:::

## Nơi lạnh đi chuyển thành nóng lên

::: definition def:rgs-inversion (Nhiệt độ nghịch đảo)
**Nhiệt độ nghịch đảo** $T_\mathrm{inv}$ là nhiệt độ mà ở đó $\mu_\mathrm{JT}$ bằng không. Dưới nhiệt độ ấy, khí loãng lạnh đi trong van tiết lưu; trên nhiệt độ ấy, nó nóng lên.
:::

Theo @eq:rgs-jt-vdw, khí van der Waals có
$$ T_\mathrm{inv} = \frac{2a}{Rb} = \frac{27}{4}\,T_\mathrm{c} . $$ {#eq:rgs-inversion}
Nó gấp đôi nhiệt độ Boyle của khí này. Giá trị đo được với khí loãng là \qty{45}{K} cho heli, \qty{200}{K} cho hiđrô và \qty{607}{K} cho nitơ. Công thức cho 35; 223 và \qty{854}{K}. Nó xếp các chất khí đúng thứ tự và kể được câu chuyện của @fig:rgs-jt-coefficient. Một căn phòng là nóng với hiđrô và lạnh với nitơ.

Ở áp suất cao có một giới hạn thứ hai. Hãy đi theo các đường entanpi không đổi trong @fig:rgs-isenthalps từ phải sang trái, như chất khí trong van tiết lưu vẫn đi. Khi áp suất lên tới vài trăm bar, các phân tử chen chúc nhau và kích thước của chúng quyết định. Lúc đầu nhiệt độ tăng. Nó tới một đỉnh, rồi sau đó mới giảm. Các đỉnh làm thành một đường cong. Chỉ chất khí xuất phát từ bên trong đường ấy mới lạnh đi ngay từ đầu. Với nitơ, đường cong kết thúc ở gần \qty{390}{bar}, và quá áp suất đó thì không nhiệt độ nào giúp được.

::: figure fig:rgs-isenthalps {fig=t1-13-isenthalps width=1 interactive=rgs-throttle}
Nitơ trong van tiết lưu [@lemmon2026]. Mỗi đường mảnh có một entanpi, và khí trong van tiết lưu đi dọc theo nó về bên trái. Đường đậm nối các đỉnh. Bên trong nó, khí lạnh đi. Trong hình động, bạn chọn điểm xuất phát và hai áp suất.
:::

## Không khí lỏng từng lít một

Từ \qty{200}{bar} và \qty{300}{K}, van tiết lưu đưa nitơ xuống \qty{269}{K}. Chất lỏng cần \qty{77}{K}. Carl von Linde thấy cách đi tới đó. Đừng bỏ phí phần khí lạnh. Hãy dẫn nó quay về, trong một ống bọc quanh ống có khí còn đang trên đường tới van (@fig:rgs-linde). Khi đó phần khí tiếp theo tới van ở \qty{269}{K} và rời van ở khoảng \qty{230}{K}. Phần sau nữa đi ra ở gần \qty{174}{K}, và cứ thế, cho tới khi từng giọt rơi khỏi van. Tháng 5 năm 1895, chiếc máy của ông ở München cho khoảng ba lít không khí lỏng mỗi giờ [@linde2019].

::: figure fig:rgs-linde {fig=t1-13-linde width=1}
Máy của Linde, với các con số cho nitơ được nén tới \qty{200}{bar}. Khí lạnh chảy ngược về, đi sát dòng khí đang đi vào, và nhận lấy nhiệt của dòng này. Chỉ có chất lỏng rời máy khi còn lạnh.
:::

::: example ex:rgs-linde (Phần khí hoá lỏng)
Nitơ đi vào các ống của @fig:rgs-linde ở \qty{200}{bar} và \qty{300}{K}. Phần khí không hoá lỏng rời máy ở \qty{1}{bar} và đã trở lại \qty{300}{K}. Ở \qty{300}{K}, entanpi của một mol là \qty{7.82}{kJ} dưới \qty{200}{bar} và \qty{8.72}{kJ} dưới \qty{1}{bar}. Chất lỏng đang sôi có \qty{-3.42}{kJ} [@lemmon2026]. Phần $y$ hoá lỏng là bao nhiêu?

*Hình dung.* Vẽ một cái hộp bao quanh các ống và van. Không có nhiệt và không có công nào qua thành hộp, nên entanpi đi vào bằng entanpi đi ra.

*Giải.* Một mol đi vào, $y$ đi ra dưới dạng lỏng và $1 - y$ dưới dạng khí:
$$ 7.82 = y \times (-3.42) + (1-y) \times 8.72 , \qquad\text{nên}\qquad y = \frac{8.72 - 7.82}{8.72 + 3.42} = 0.074 . $$

*Kiểm tra.* Bảy phần trăm mỗi lượt là ít, nhưng phần còn lại quay vòng thêm lần nữa. Toàn bộ cái lạnh đến từ hiệu $8{,}72 - 7{,}82$ ở đầu *ấm*. Khí lí tưởng không có hiệu nào ở đó, và sẽ không cho chất lỏng dù bạn chạy máy bao lâu.
:::

Hiđrô thất bại trong chiếc máy này, vì nhiệt độ phòng cao hơn nhiệt độ nghịch đảo của nó. Mỗi lượt chỉ làm nó ấm hơn. Trước hết phải làm lạnh nó xuống thấp hơn hẳn \qty{200}{K}, chẳng hạn bằng nitơ lỏng. Heli phải xuất phát từ dưới \qty{45}{K}. Kamerlingh Onnes làm lạnh nó bằng hiđrô lỏng, và nhờ thế mà ông có heli lỏng năm 1908. Ngày nay, ôxi cho bệnh viện và nhà máy thép lấy từ không khí lỏng, và argon trong bình của người thợ hàn cũng vậy. Trong các nhà máy ấy, dòng khí lạnh cũng quay về sát bên dòng khí ấm.

::: check chk:rgs-joule-thomson
1. Vì sao nhiệt độ của khí lí tưởng không đổi trong van tiết lưu?
2. Trong bốn chất khí của @fig:rgs-jt-coefficient, bạn sẽ *không* dùng chất nào để làm lạnh bằng van trong một căn phòng ấm?
3. Argon có $T_\mathrm{c} = \qty{150.7}{K}$. Ước tính nhiệt độ nghịch đảo của nó từ phương trình van der Waals.
4. Một bình xịt bụi bàn phím chứa chất lỏng nằm dưới hơi của chính nó. Sau mười giây sử dụng, bình lạnh buốt. Đó có phải là hiệu ứng Joule-Thomson không?
5. Trong @ex:rgs-linde, giả sử khí chảy ngược về rời máy ở \qty{290}{K}, không phải ở \qty{300}{K}. Phần hoá lỏng tăng hay giảm?
:::
