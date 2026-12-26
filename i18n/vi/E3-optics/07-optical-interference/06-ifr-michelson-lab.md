---
title: "Thực hành: giao thoa kế Michelson trên bàn bếp"
source: content/E3-optics/07-optical-interference/06-ifr-michelson-lab.md
source_hash: "fa4b5e6c"
translator: agent
reviewed_by: ""
---

Bàn bếp có giữ được dụng cụ đếm nửa bước sóng không? Được, nếu bàn vững và phòng yên tĩnh. Bài thực hành này dựng giao thoa kế Michelson với bút laser và làm hai việc với nó. Thứ nhất, nó đếm vân với độ dịch đã biết của vít và tìm bước sóng của laser. Thứ hai, nó đếm vân khi thanh nhôm ấm nguội đi và tìm xem kim loại co lại bao nhiêu. Các bảng của mục này là số đọc mô phỏng, không phải phép đo, và @fig:ifr-lab-setup cho thấy cách bố trí.

::: figure fig:ifr-lab-setup {fig=e3-07-lab-setup width=1}
Cách bố trí nhìn từ trên xuống, không theo tỉ lệ. Laser và thấu kính tiêu cự ngắn chiếu sáng bản chia chùm BS trên tấm ván nặng. Gương M2 dịch chuyển nhờ vít. Gương M1 được dán vào đầu thanh nhôm có độ dài $L$, đầu kia của thanh được kẹp vào tấm ván. Các vân tròn rơi trên tấm bìa trắng, nơi điện thoại có cảm biến ánh sáng ở tâm vân đếm chúng. Nhiệt kế được dán vào giữa thanh.
:::

## Bộ dụng cụ và bản tự làm

Bộ giao thoa kế Michelson có giá khoảng 60 đô la Mỹ. Bộ có bản chia chùm, bản bù, hai gương với vít chỉnh nghiêng tinh, và vít trắc vi dịch một gương. Trong nhiều bộ, một đòn bẩy chia độ dịch của vít theo hệ số mà tờ hướng dẫn cho. Ở đây ta lấy bộ có vít dịch gương \qty{1}{\micro m} cho mỗi vạch chia. Hãy đọc tờ hướng dẫn của bộ dụng cụ của bạn và đổi theo cách tương tự.

Bản tự làm có giá khoảng 10 đô la. Phiến kính hiển vi đóng vai bản chia chùm, và hai gương nhỏ trong hộp trang điểm đóng vai M1 và M2. Dán chúng bằng vài giọt keo nến lên tấm ván nặng, như thớt dày hoặc viên gạch lát. Thủy tinh trơn của phiến kính chỉ phản xạ khoảng 4 phần trăm ở mỗi mặt, nên các vân tròn mờ nhạt. Nhưng mỗi chùm phản xạ một lần ở phiến kính và đi qua nó một lần. Vậy hai chùm trên tấm bìa bằng nhau, và vân vẫn rõ. Bản tự làm không có vít tinh chỉnh, nên không làm được phần 1. Với phần 2, nó dùng bước sóng ghi trên nhãn laser, thường là \qty{650}{nm}, có thể sai tới \qty{10}{nm}.

## Mô hình

Cảm biến ánh sáng của điện thoại nằm ở tâm các vân tròn. Mỗi khi gương dịch $\lambda/2$, tâm đi qua một vân sáng và cảm biến đọc một đỉnh. Với độ dịch $x$ của vít, @eq:ifr-count cho $N = 2x/\lambda$, nên hệ số góc của $N$ theo $x$ là $2/\lambda$.

Thanh có độ dài $L$ co lại $\Delta L = \alpha L\,\Delta T$ khi nguội đi $\Delta T$, trong đó $\alpha$ là hệ số nở dài của kim loại. M1 nằm ở đầu tự do của thanh, nên nó dịch $\Delta L$, và
$$ N = \frac{2\alpha L\,\Delta T}{\lambda} , \qquad \alpha = \frac{\lambda}{2L}\,\frac{\mathrm{d}N}{\mathrm{d}T} . $$ {#eq:ifr-lab-alpha}
Nhôm có $\alpha = \qty{23.1e-6}{K^{-1}}$ gần nhiệt độ phòng [@haynes2016]. Khi đó thanh dài \qty{100}{mm} co lại \qty{2.3}{\micro m} cho mỗi kelvin, khoảng 7 vân của ánh sáng đỏ.

::: lab lab:ifr-michelson-kitchen (Giao thoa kế Michelson trên bàn bếp) {kind=home kit=optics}
*Mục tiêu.* Đếm vân với các độ dịch đã biết của gương M2, và tìm bước sóng của laser từ hệ số góc của $N$ theo $x$. Đếm vân khi thanh nhôm ấm dưới M1 nguội đi, và tìm hệ số nở dài của nhôm từ @eq:ifr-lab-alpha.

*Dụng cụ.* Bộ giao thoa kế Michelson, hoặc bản tự làm gồm phiến kính hiển vi và hai gương nhỏ trên tấm ván nặng. Bút laser đỏ loại 2, công suất dưới 1 mW và có nhãn ghi rõ, kẹp trên giá. Thấu kính tiêu cự ngắn, như thấu kính của kính lúp 25 tới \qty{50}{mm} hoặc hạt thủy tinh, để làm loe chùm tia. Thanh nhôm tròn dài khoảng \qty{100}{mm}, đường kính 6 tới \qty{10}{mm}, có gương nhỏ dán ở một đầu. Kẹp cho đầu kia. Cốc nước nóng, khăn, nhiệt kế nhà bếp có đầu dò, băng dính, tấm bìa trắng và thước. Điện thoại có ứng dụng miễn phí phyphox, và người phụ giúp.

*Các bước.*

1. Đặt tấm ván lên bàn vững trong phòng yên tĩnh, tránh gió lùa và xa cốc nước. Kẹp đầu xa của thanh vào tấm ván, với gương của thanh quay về phía BS làm M1.
2. Dùng thước làm hai nhánh bằng nhau trong phạm vi một hai xentimét. Bật laser và chiếu vào BS, thấp hơn tầm mắt.
3. Chưa đặt thấu kính, chỉnh nghiêng M1 và M2 cho tới khi hai đốm sáng trên tấm bìa trùng nhau. Sau đó đặt thấu kính trước laser. Các vân tròn hiện ra trên tấm bìa; chỉnh nghiêng M2 một chút cho tới khi thấy tâm của chúng.
4. Mở phép đo *Light* của phyphox, và giữ điện thoại sao cho cảm biến ánh sáng ở tâm các vân tròn. Dán cố định điện thoại.
5. Với phần 1, bắt đầu ghi, và vặn vít chậm theo một chiều 20 vạch chia. Dừng lại, ghi số đọc của vít, và đếm các đỉnh trên đồ thị. Tiếp tục theo từng bước 20 vạch chia tới 100 vạch chia, luôn theo cùng một chiều, để độ rơ của vít không ảnh hưởng.
6. Với phần 2, dán đầu dò của nhiệt kế vào giữa thanh. Nhúng khăn vào nước trong cốc, quấn quanh thanh hai phút, rồi bỏ ra.
7. Bắt đầu ghi khi thanh chỉ \qty{50}{°C}. Để người phụ giúp đọc to mỗi bước \qty{3}{°C} khi thanh nguội đi, và đánh dấu thời điểm của mỗi lần đọc trên đồ thị. Dừng ở \qty{32}{°C}, và đếm các đỉnh giữa các lần đọc.

::: safety
Laser là bút đỏ loại 2, dưới 1 mW. Không bao giờ nhìn vào chùm tia, và không bao giờ nhìn ảnh phản xạ của nó trong gương hay trong bản chia chùm. Giao thoa kế Michelson gửi một phần ánh sáng ngược về laser và một phần ra tấm bìa: chỉ nhìn vào tấm bìa. Giữ chùm tia thấp hơn tầm mắt, và không bao giờ chiếu vào người hay vật nuôi. Nước nóng gây bỏng. Rót nước dưới \qty{80}{°C} vào cốc và đặt cốc trên bàn vững xa tấm ván. Vắt khô khăn trước khi chạm vào thanh. Mép phiến kính hiển vi sắc; hãy dán băng dính che lại.
:::
:::

## Phân tích

*Số đọc mô phỏng.* Các số đọc của @tbl:ifr-lab-screw và @tbl:ifr-lab-rod là số đọc mô phỏng, không phải phép đo. Chúng được tạo từ laser \qty{652}{nm} và thanh \qty{100.0}{mm} có $\alpha = \qty{23.1e-6}{K^{-1}}$, với sai số khoảng một vân ở mỗi lần đếm. Hãy tự đo và dùng số của chính bạn.

| Độ dịch $x$ của M2 (µm) | 20 | 40 | 60 | 80 | 100 |
| --- | --- | --- | --- | --- | --- |
| Số vân $N$ | 61 | 122 | 185 | 245 | 307 |

: Số vân mô phỏng với các độ dịch của vít, tính từ đầu lần đo. {#tbl:ifr-lab-screw}

Đường thẳng qua gốc tọa độ khớp với các số vân của @tbl:ifr-lab-screw có hệ số góc $3{,}068$ vân trên micrômét. Các số vân tản mát quanh nó dưới một vân. Vậy $\lambda = 2/(\qty{3.068}{\micro m^{-1}}) = \qty{651.9}{nm}$ (@fig:ifr-lab-count (a)). Độ tản mát chỉ cho sai số \qty{0.9}{nm}. Vít là điểm yếu: đọc tới nửa vạch chia và bước ren biết tới 1 phần trăm cho $\lambda = (652 \pm 7)\ \mathrm{nm}$. Bút laser đỏ được bán với bước sóng 635 tới \qty{660}{nm}, và nhãn của chiếc này ghi \qty{650}{nm}.

| $T$ (°C) | 50 | 47 | 44 | 41 | 38 | 35 | 32 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| Số vân $N$ từ \qty{50}{°C} | 0 | 21 | 43 | 63 | 86 | 106 | 127 |

: Số vân mô phỏng khi thanh nguội đi, đọc ở mỗi lần người phụ giúp đọc to. {#tbl:ifr-lab-rod}

Các số vân của @tbl:ifr-lab-rod nằm trên đường thẳng có hệ số góc $\mathrm{d}N/\mathrm{d}T = -7{,}07 \pm 0{,}04$ vân trên kelvin (@fig:ifr-lab-count (b)). Dấu chỉ cho biết thanh co lại. Với bước sóng của phần 1 và $L = \qty{100.0}{mm}$, @eq:ifr-lab-alpha cho
$$ \alpha = \frac{\qty{651.9e-9}{m}}{2 \times \qty{0.1000}{m}} \times \qty{7.07}{K^{-1}} = \qty{23.0e-6}{K^{-1}} . $$
Hệ số góc góp 0,6 phần trăm vào sai số, bước sóng 1 phần trăm, và độ dài, đọc tới \qty{0.5}{mm}, 0,5 phần trăm. Gộp lại chúng cho $\alpha = (23{,}0 \pm 0{,}3) \times 10^{-6}\ \mathrm{K^{-1}}$, so với \qty{23.1e-6}{K^{-1}} trong các bảng tra.

::: figure fig:ifr-lab-count {fig=e3-07-lab-count width=1}
Các số đọc mô phỏng của @tbl:ifr-lab-screw và @tbl:ifr-lab-rod, không phải phép đo. (a) Số vân $N$ theo độ dịch $x$ của vít, với đường thẳng qua gốc tọa độ có hệ số góc $2/\lambda$ cho $\lambda = \qty{651.9}{nm}$. (b) Số vân theo nhiệt độ của thanh khi nó nguội từ 50 xuống \qty{32}{°C}. Đường khớp có hệ số góc $-7{,}07$ vân trên kelvin.
:::

*Độ bất định.* Sai số $\pm 0{,}3 \times 10^{-6}$ chỉ tính độ tản mát, bước sóng và độ dài. Nhiệt kế đọc nhiệt độ bề mặt thanh, nơi nguội trước, nên nó chạy trước kim loại bên trong một chút. Hãy làm thanh nguội chậm, hoặc quấn lỏng thanh bằng giấy, để độ trễ này nhỏ. Không khí ấm gần thanh cũng có chiết suất nhỏ hơn, và khi không khí này nguội đi, các vân của nó cộng vào vân của thanh (@exr:ifr-lab-air). Hãy đếm thêm lần nữa với thanh nguội và khăn ấm gần thanh nhưng không chạm vào. Xem các vân có dịch không. Bản tự làm, với bước sóng ghi trên nhãn, đạt $\alpha$ tới khoảng 5 phần trăm nếu tấm ván giữ ở nhiệt độ phòng. Tấm ván gỗ ấm lên thì bị trôi, và độ trôi của nó thêm vào các vân riêng.
