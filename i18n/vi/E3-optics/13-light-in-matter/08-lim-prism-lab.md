---
title: "Thực hành: sự tán sắc của lăng kính nước"
source: content/E3-optics/13-light-in-matter/08-lim-prism-lab.md
source_hash: "c9ffdedf"
translator: agent
reviewed_by: ""
---

Ở nhà, ta đo được chiết suất của nước ở bốn màu chính xác tới đâu? Bài thực hành này đổ nước vào một lăng kính rỗng làm bằng lam kính hiển vi, rồi đặt nó giữa ống chuẩn trực của Chương 12 và một chiếc điện thoại. Điện thoại đọc hướng của các vạch thủy ngân, khi có và khi không có lăng kính. Hiệu của chúng là góc lệch cực tiểu, và @eq:rfr-min-deviation đổi nó thành chiết suất. Sau đó phép khớp @eq:lim-straight cho cường độ và bước sóng cộng hưởng của nước.

## Thiết kế

Một lăng kính rỗng có góc chiết quang $A = 60°$ cần ba thành. Ba lam kính hiển vi cỡ $75 \times \qty{25}{mm}$ đứng trên cạnh dài và tạo thành một tam giác đều (@fig:lim-lab-setup). Khi đó nước ở \qty{20}{°C} có $\delta_\mathrm{m} = 23{,}71°$ ở \qty{546.07}{nm} và $24{,}35°$ ở \qty{404.66}{nm}. Đổ nước sâu \qty{20}{mm}, lăng kính chứa \qty{49}{mL}. Mỗi thành là một bản phẳng có hai mặt song song, nên nó dời tia sáng sang bên nhưng không làm tia đổi hướng. Chỉ có nước bẻ cong ánh sáng. Một thành có hai mặt hợp với nhau một góc một phút cung sẽ làm tia lệch nửa phút, tức $0{,}009°$, nhỏ so với các sai số khác.

Ống chuẩn trực là ống ngoài của bài thực hành ở Chương 12, với thấu kính là mắt kính lão và khe nằm ở mặt phẳng tiêu của nó (@lab:grt-dvd-spectrometer). Ở đây ống không có đĩa DVD. Một tấm bìa có lỗ tròn đường kính \qty{12}{mm} bịt đầu có thấu kính, để chùm sáng lọt vào nước bên dưới mặt nước cong. Mỗi vạch của đèn ra khỏi thấu kính thành một chùm song song. Điện thoại, đã lấy nét ở vô cực, chụp khe thành một vạch mảnh, và điểm ảnh của vạch cho hướng của chùm theo $\tan\psi = (x - x_0)/f$.

Các màu trải ra rất ít. Từ \qty{435.83}{nm} tới \qty{579.07}{nm}, góc lệch thay đổi $0{,}532°$, tức 28 điểm ảnh của điện thoại ở Chương 4. Khe rộng \qty{0.1}{mm}, cách thấu kính \qty{333}{mm}, cho ảnh rộng 0,9 điểm ảnh. Hai vạch vàng của thủy ngân chỉ cách nhau 0,3 điểm ảnh, nên chúng nhập làm một vạch. Hãy đọc vạch đó ở bước sóng trung bình của chúng, \qty{578.0}{nm}. Sai số do cách đọc này nhỏ hơn $0{,}003°$.

Độ bất định đến từ đâu? Khi $\delta_\mathrm{m}$ thay đổi $1°$, $n$ thay đổi 0,0130. Khi $A$ thay đổi $1°$, $n$ thay đổi $-0{,}0072$. Vậy có thể quy mỗi nguồn sai số ra đơn vị của chiết suất.

- Góc chiết quang. Một bức ảnh chụp lăng kính từ trên xuống, có thước đặt bên cạnh, cho $A$ tới khoảng $\pm 0{,}2°$. Như vậy là $\pm 0{,}0014$ trong $n$, sai số lớn nhất. Nó dời mọi màu đi gần như cùng một lượng.
- Tiêu cự $f$ tính bằng điểm ảnh. Một thước mét đặt cách xa \qty{3.000}{m} cho $f$ tới khoảng \qty{0.3}{\%}, nên cho $\delta_\mathrm{m}$ tới $0{,}07°$. Như vậy là $\pm 0{,}0009$ trong $n$, cũng gần như bằng nhau với mọi màu.
- Nhiệt độ. Chiết suất của nước giảm $1{,}0 \times 10^{-4}$ cho mỗi kelvin, theo các phép khớp của Daimon và Masumura ở bốn nhiệt độ [@daimon2007]. Hãy đọc nhiệt độ của nước tới \qty{1}{K}.
- Điểm ảnh. Đọc tới 0,3 điểm ảnh trên mỗi ảnh trong hai ảnh cho $\pm 0{,}0001$.
- Góc lệch cực tiểu. Lăng kính xoay lệch khỏi vị trí đó $1°$ làm $\delta_\mathrm{m}$ tăng $0{,}009°$, tức $1{,}2 \times 10^{-4}$ trong $n$. Lăng kính đặt cho vạch lục cũng nằm cách cực tiểu của các vạch khác không quá $0{,}001°$.

Gộp lại, chúng cho khoảng $\pm 0{,}0017$ với chiết suất ở một màu. Hiệu của hai màu chính xác hơn nhiều, vì hai sai số đầu triệt tiêu trong hiệu đó.

::: figure fig:lim-lab-setup {fig=e3-13-lab-setup width=1}
Bài thực hành lăng kính nước nhìn từ trên xuống, không theo tỉ lệ. Khe ở đầu xa của ống nằm ở mặt phẳng tiêu của thấu kính, cách nó \qty{333}{mm}, và một tấm bìa có lỗ đường kính \qty{12}{mm} bịt đầu có thấu kính. Lăng kính rỗng làm từ ba lam kính đứng trên một cuốn sách mỏng, với chùm sáng đi qua giữa lớp nước. Điện thoại đứng ở vị trí 1 để chụp khe khi không có lăng kính. Để chụp qua lăng kính, nó trượt dọc theo thước tới vị trí 2 mà không xoay. Góc lệch $\delta_\mathrm{m}$ là góc giữa hai chùm. Điện thoại hướng lệch trục của ống khoảng $12°$, để cả hai chùm đều rơi vào trường nhìn của nó.
:::

## Bài thực hành

::: lab lab:lim-prism-dispersion (Sự tán sắc của lăng kính nước) {kind=home kit=phone}
*Mục tiêu.* Đo chiết suất của nước ở bốn vạch thủy ngân bằng một lăng kính rỗng và một chiếc điện thoại, rồi tìm cường độ và bước sóng cộng hưởng của mô hình một số hạng.

*Dụng cụ.* Ống ngoài của Chương 12 cùng thấu kính và khe của nó, hoặc một ống mới làm theo cùng cách. Ba lam kính hiển vi mới cỡ $75 \times \qty{25}{mm}$, và một miếng nhựa trong, phẳng, cỡ $10 \times \qty{10}{cm}$ cắt từ một hộp đựng thức ăn. Keo silicon trong dùng cho bể cá hoặc một súng bắn keo nến. Một tấm bìa, một thước \qty{30}{cm}, một thước mét và một thước dây. Một đèn huỳnh quang compact lắp trong đui đèn của nó. Một nhiệt kế nhà bếp, một ca đong và nước máy đã để yên một giờ. Một cuốn sách mỏng hoặc một xấp thẻ, và ít bìa để gấp. Một điện thoại có ứng dụng camera khóa được tiêu điểm, một trình sửa ảnh cho thấy vị trí của con trỏ theo điểm ảnh, và một bảng tính.

*Lắp đặt.*

1. Lau sạch các lam kính. Dựng chúng trên cạnh dài lên miếng nhựa thành một tam giác đều, với các đầu chạm nhau. Dán kín ba góc và các cạnh đáy ở phía ngoài bằng silicon hoặc keo nến. Để silicon khô trong một ngày.
2. Chụp lăng kính rỗng thẳng từ trên xuống, với thước đặt bên cạnh. Trên ảnh, đọc các góc của mặt trong của hai thành mà ánh sáng sẽ đi qua, và tìm góc $A$ giữa chúng. Làm ba lần, và lấy giá trị trung bình.
3. Bịt đầu có thấu kính của ống bằng một tấm bìa có lỗ đường kính \qty{12}{mm}. Đặt ống nằm trên bàn và dán cố định. Hướng khe về phía đèn, cách khoảng \qty{0.3}{m}.
4. Dán thước lên bàn, nằm ngang qua đầu ống, cách thấu kính \qty{15}{cm}. Xoay thước sao cho nó vuông góc với một đường lệch trục của ống $12°$, về phía mà lăng kính bẻ ánh sáng. Dựng điện thoại trên cạnh của nó, màn hình áp vào một chiếc hộp nhỏ, sao cho camera nhìn dọc theo đường đó. Chiếc hộp trượt dọc theo thước và giữ điện thoại ở cùng một góc.
5. Đưa chùm sáng, lớp nước và camera về cùng một độ cao. Đo độ cao của tâm thấu kính so với mặt bàn: với một ống vừa thấu kính rộng \qty{5}{cm}, độ cao đó vào khoảng \qty{2.5}{cm}. Tâm của chùm sáng phải nằm cao hơn đáy lăng kính \qty{10}{mm}, để có \qty{4}{mm} nước ở phía trên và phía dưới chùm rộng \qty{12}{mm}. Vậy lăng kính cần một cuốn sách mỏng hoặc một xấp thẻ nâng đáy của nó lên khoảng \qty{1.4}{cm}. Dựng điện thoại trên cạnh dài ở gần camera hơn, khi đó camera cao khoảng \qty{1}{cm}. Kê nó trên một tấm đệm bằng bìa gấp trượt cùng với chiếc hộp, cho tới khi camera cao bằng tâm thấu kính.
6. Khóa tiêu điểm ở vô cực, như ở Chương 12. Tắt đèn flash và HDR, và đặt mức thu phóng 1×.
7. Hiệu chuẩn $f$ theo điểm ảnh. Dựng thước mét cách điện thoại \qty{3.000}{m}, vuông góc với trục của nó, và chụp một ảnh. Chia 3,000 cho 1,000, rồi nhân với số điểm ảnh giữa hai đầu thước. Điểm ảnh của trục $x_0$ là điểm giữa của hàng.

*Các bước.*

1. Trượt điện thoại tới vị trí 1, nơi chùm sáng từ thấu kính lọt vào camera của nó. Chụp ba ảnh của khe. Đọc điểm ảnh $x_\mathrm{s}$ của khe bằng @eq:grt-lab-top.
2. Rót \qty{49}{mL} nước vào lăng kính. Đặt lăng kính trên cuốn sách mỏng của nó, giữa ống và thước, sao cho chùm sáng đi qua giữa lớp nước. Đọc nhiệt độ của nước.
3. Trượt điện thoại tới vị trí 2, nơi chùm đã bị bẻ lọt vào camera của nó. Đèn cho nhiều vạch hơn năm vạch của thủy ngân, trong đó có vạch đỏ của bột huỳnh quang gần \qty{611}{nm}. Chỉ đo các vạch thủy ngân, vì bước sóng của chúng được biết tới vài phần nghìn nanômét [@kramida2026]. Tìm vạch lục ở \qty{546.07}{nm} trên màn hình.
4. Nhìn vạch lục trên màn hình điện thoại, từ phía sau điện thoại. Xoay lăng kính chậm trên cuốn sách bằng một ngón tay đặt ở một góc của đáy, tay để ở bên cạnh, ngoài chùm sáng và không che camera. Vạch dịch đi, dừng lại, rồi quay ngược lại. Để lăng kính ở chỗ vạch dừng. Đó là góc lệch cực tiểu.
5. Chụp ba ảnh. Đọc điểm ảnh của vạch tím ở \qty{404.66}{nm}, vạch lam ở \qty{435.83}{nm}, vạch lục, và vạch vàng đã nhập ở \qty{578.0}{nm}.
6. Đọc lại nhiệt độ. Rồi nhấc lăng kính ra, trượt điện thoại về vị trí 1, và chụp khe. Nếu khe dịch đi quá nửa điểm ảnh, điện thoại đã bị xoay, và bạn phải làm lại từ đầu.

*Xử lí số liệu.*

1. Tìm $\psi_\mathrm{s}$ của khe và $\psi$ của mỗi vạch từ $\tan\psi = (x - x_0)/f$. Góc lệch là $\delta_\mathrm{m} = \psi - \psi_\mathrm{s}$.
2. Tìm $n$ từ @eq:rfr-min-deviation với giá trị $A$ của bạn. Đây là chiết suất so với không khí, như mọi chiết suất của thủy tinh trong một catalô.
3. Để có giá trị tham chiếu, chia chiết suất của nước ở \qty{20}{°C} [@daimon2007] cho 1,00027, chiết suất của không khí. Trừ đi $1{,}0 \times 10^{-4}$ cho mỗi kelvin trên \qty{20}{°C}.
4. Vẽ $1/(n^2 - 1)$ theo $1/\lambda^2$, với $\lambda$ trong chân không, bằng $1{,}00028$ lần bước sóng trong không khí. Khớp một đường thẳng, và tìm $B$ và $\lambda_0$ như ở @ex:lim-bk7-resonance.

*Một bản ghi mẫu.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng đến từ một lăng kính có $A = 60{,}20°$ và nước ở \qty{22}{°C}, đặt lệch góc lệch cực tiểu của vạch lục $0{,}3°$. Điện thoại của Chương 4 có $f = 3014$ và $x_0 = 2016$. Trục của nó lệch trục của ống $12{,}10°$. Mỗi vạch được thêm nhiễu 0,2 điểm ảnh. Ảnh chụp từ trên xuống cho $A = 60{,}3°$, và thước mét phủ 1004,6 điểm ảnh, nên $f = 3013{,}8$. Khe nằm ở $x_\mathrm{s} = 1370{,}2$, nên $\psi_\mathrm{s} = -12{,}094°$.

| vạch của thủy ngân, trong không khí (nm) | 404,66 | 435,83 | 546,07 | 578,0 |
| --- | --- | --- | --- | --- |
| điểm ảnh $x$ | 2675,5 | 2664,5 | 2640,5 | 2635,8 |
| $\delta_\mathrm{m}$ | $24{,}438°$ | $24{,}238°$ | $23{,}801°$ | $23{,}716°$ |
| $n$ | 1,34172 | 1,33916 | 1,33353 | 1,33243 |
| tham chiếu ở \qty{20}{°C} | 1,34275 | 1,34022 | 1,33446 | 1,33334 |
| hiệu | $-0{,}00103$ | $-0{,}00106$ | $-0{,}00093$ | $-0{,}00092$ |

: Bản ghi mô phỏng của lăng kính nước. Giá trị tham chiếu là chiết suất của Daimon và Masumura [@daimon2007] so với không khí. Với \qty{578.0}{nm}, đó là trung bình của hai vạch vàng. {#tbl:lim-lab-record}

Mọi chiết suất đều thấp hơn giá trị tham chiếu khoảng 0,001, trong phạm vi độ bất định $\pm 0{,}0017$. Hiệu gần như bằng nhau ở mọi màu, nên nó có một nguyên nhân chung. Nước ấm hơn \qty{20}{°C} là \qty{2}{K}, điều này giải thích được $-0{,}0002$. Phần còn lại, $-0{,}0008$, là đúng lượng mà một góc chiết quang lớn hơn $0{,}1°$ sẽ gây ra. Ảnh chụp từ trên xuống không loại trừ được điều đó.

Bản thân các màu được đo chính xác hơn nhiều. Từ tím tới vàng, chiết suất giảm $1{,}34172 - 1{,}33243 = 0{,}00929$, so với 0,00941 của giá trị tham chiếu. Góc chiết quang và $f$ làm hiệu này thay đổi chưa tới nửa phần trăm. Nhiễu 0,2 điểm ảnh ở mỗi vạch cho $\pm 0{,}00007$, và độ lệch 0,00012 nằm trong phạm vi gấp đôi giá trị đó.

Đường thẳng qua bốn điểm cho $B = 0{,}7530$ và $\lambda_0 = \qty{98.3}{nm}$, với phần dư dưới $4 \times 10^{-5}$. Cùng phép khớp đó với giá trị tham chiếu cho $B = 0{,}7551$ và $\lambda_0 = \qty{98.9}{nm}$ (@fig:lim-lab-fit). Vậy cộng hưởng duy nhất của nước mà ta thấy từ dải nhìn thấy nằm gần \qty{99}{nm}, trong vùng tử ngoại xa. Phép khớp của Daimon và Masumura đặt các cộng hưởng của nó ở 71, 135 và \qty{162}{nm} (@tbl:lim-resonances). Một số hạng thay cho cả ba, như với thủy tinh.

::: figure fig:lim-lab-fit {fig=e3-13-lab-fit width=1}
Bản ghi mô phỏng của lăng kính nước, không phải số đo. (a) Chiết suất theo bước sóng trong không khí. Các chấm là bản ghi, với thanh sai số $\pm 0{,}0017$; đường cong là chiết suất của nước ở \qty{20}{°C} so với không khí [@daimon2007]. Mọi chấm đều thấp khoảng 0,001. (b) $1/(n^2 - 1)$ theo $1/\lambda^2$. Đường thẳng qua bản ghi cho $B = 0{,}7530$ và $\lambda_0 = \qty{98.3}{nm}$. Đường nét đứt, khớp cùng cách với giá trị tham chiếu, cho $B = 0{,}7551$ và $\lambda_0 = \qty{98.9}{nm}$.
:::

*Bản ghi của bạn.* Ghi $A$ cùng độ trải của nó, $f$ và $x_0$, nhiệt độ của nước, và điểm ảnh của khe. Ghi điểm ảnh, $\delta_\mathrm{m}$ và $n$ của mỗi vạch, cùng giá trị tham chiếu và hiệu. Rồi ghi $B$ và $\lambda_0$ từ phép khớp của bạn.

*Khi không có máy quang phổ điện thoại.* Một bút laser đỏ cho chiết suất ở một màu. Chiếu nó qua lăng kính lên một bức tường cách \qty{3.000}{m}, và đánh dấu vết sáng. Bỏ lăng kính ra và đánh dấu vết sáng lần nữa. Ở \qty{650}{nm}, hai vết cách nhau \qty{1.30}{m}. Một milimét trên tường là $0{,}016°$, tức $2 \times 10^{-4}$ trong $n$. Sai số \qty{5}{mm} trong khoảng cách tới tường thêm vào $\pm 0{,}0005$. Một bút ghi \qty{650}{nm} có thể phát ở bất kì đâu từ 635 tới \qty{660}{nm}, làm chiết suất dời đi tới $4 \times 10^{-4}$.

*Những gì phương pháp không làm được.* Góc chiết quang giới hạn chiết suất ở một màu, nên phương pháp kiểm tra dạng của $n(\lambda)$ tốt hơn là mức của nó. Bốn vạch từ 405 tới \qty{578}{nm} xác định được một số hạng chứ không được hai. Một số hạng Sellmeier thứ hai, cho cộng hưởng hồng ngoại của nước gần \qty{3}{\mu m}, cần các vạch nằm sâu trong vùng đỏ và hồng ngoại, nơi điện thoại thấy rất ít. Bụi trên mặt nước, hoặc một mặt khum mà chùm sáng chạm vào, bẻ ánh sáng đi một chút và làm nhòe các vạch.

::: safety
Nước đổ ra gần một chiếc đèn trong đui của nó là nguy hiểm: để đèn trên một bàn riêng, xa lăng kính, và lau ngay chỗ nước đổ. Đừng bao giờ làm vỡ đèn huỳnh quang, vì nó chứa một lượng nhỏ thủy ngân. Silicon tỏa ra axit axetic khi khô, nên hãy để nó khô cạnh một cửa sổ mở. Súng bắn keo nến gây bỏng: đặt nó xuống trên giá đỡ của nó. Đừng bao giờ nhìn vào bút laser hay chiếu nó vào bất kì ai. Dùng bút loại 2, dưới \qty{1}{mW}. Giữ chùm sáng ở độ cao của mặt bàn, thấp hơn mắt, vì các mặt của lăng kính phản xạ một phần của nó.
:::
:::

::: check chk:lim-prism-lab
1. Vì sao sai số của góc chiết quang làm chiết suất đo được của mọi màu thay đổi gần như cùng một lượng?
2. Nước ấm lên \qty{3}{K} trong lúc thực hành. Chiết suất của nó thay đổi bao nhiêu?
3. Vì sao trong bài thực hành này không đọc tách được hai vạch vàng của thủy ngân, trong khi máy quang phổ bằng đĩa DVD của Chương 12 đã tách được chúng?
:::
