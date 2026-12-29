---
title: Đọc các vạch
source: content/E3-optics/12-gratings/05-grt-lines.md
source_hash: "61a952ce"
translator: agent
reviewed_by: ""
---

Máy quang phổ đã hiệu chuẩn biến một bức ảnh thành một danh sách bước sóng. Mỗi nguyên tử chỉ phát sáng ở những bước sóng riêng của nó, tức các vạch của A1 (@sec:spc-lines). Nên danh sách đó cho biết những nguyên tử nào có trong một ngọn đèn, hay trong các lớp ngoài của Mặt Trời. Nhưng vạch trên ảnh không phải là vạch mà nguyên tử phát ra. Mục này hỏi dụng cụ làm gì với một vạch, sáng hay tối. Mục đọc các vạch của bốn ngọn đèn, hai vạch D và hai vạch D tối của Mặt Trời. Cuối mục là một câu hỏi mà mọi bảng vạch phổ phải trả lời. Các bước sóng trong bảng đo trong không khí hay trong chân không?

## Các ngọn đèn và vạch của chúng

Một vạch của ngọn đèn rộng bao nhiêu? Các nguyên tử trong đèn chuyển động với tốc độ cỡ vài trăm mét mỗi giây. Tốc độ \qty{400}{m/s} làm bước sóng dịch đi một phần $v/c = 1{,}3 \times 10^{-6}$ do hiệu ứng Doppler. Ở \qty{589}{nm}, độ dịch đó là \qty{0.0008}{nm}. Vậy các vạch của đèn áp suất thấp rộng khoảng một phần nghìn nanômét. Máy quang phổ của @sec:grt-spectrometer làm nhòe mỗi vạch trên khoảng \qty{0.3}{nm}. Vì thế mỗi vạch sáng trên ảnh của nó là hình ảnh của dụng cụ, không phải của nguyên tử. Dạng của vạch là ảnh của khe, bị đồng tử làm nhòe và bị các điểm ảnh cắt thành từng ô. Chỉ tâm và diện tích của vạch là thuộc về nguyên tử.

@fig:grt-lamp-lines vẽ các vạch của bốn ngọn đèn, lấy từ cơ sở dữ liệu NIST [@kramida2026]. Hiđrô cho các vạch Balmer, H$\alpha$ ở \qty{656.279}{nm}, H$\beta$ ở \qty{486.135}{nm} và hai vạch nữa trong vùng tím. Heli cho một vạch vàng ở \qty{587.562}{nm}, một vạch đỏ ở \qty{667.815}{nm}, và các vạch khác trong vùng lục và vùng lam. Natri cho hai vạch D. Thủy ngân cho các vạch tím, lam, lục và vàng của đèn huỳnh quang.

::: figure fig:grt-lamp-lines {fig=e3-12-lamp-lines width=1}
Các vạch của hiđrô, heli, natri và thủy ngân từ \qty{380}{nm} tới \qty{700}{nm} trong không khí, lấy từ cơ sở dữ liệu NIST [@kramida2026]. Mỗi vạch là một que có chiều cao bằng cường độ của nó, chỉ so sánh được trong cùng một ngọn đèn. Các hình nhỏ vẽ ba cặp vạch gần nhau, mỗi cặp ghi với các vạch rộng \qty{1}{nm} và rộng \qty{0.25}{nm}. Đó là cặp vạch vàng của thủy ngân, hai vạch D, và vạch heli cạnh D2.
:::

Các cặp vạch gần nhau cho thấy vạch nào cần dụng cụ tốt hơn. Hai vạch vàng của thủy ngân cách nhau \qty{2.106}{nm}, nên ngay cả các vạch rộng \qty{1}{nm} cũng cho thấy chúng là hai. Vạch heli nằm thấp hơn D2 \qty{1.433}{nm}. Nên cả hai dụng cụ đều phân biệt được đèn heli với đèn natri. Hai vạch D, cách nhau \qty{0.597}{nm}, cần các vạch hẹp hơn của @sec:grt-spectrometer.

Đèn huỳnh quang cho các vạch thủy ngân nằm trên những dải rộng. Thủy ngân trong ống phát phần lớn ánh sáng ở vùng tử ngoại. Một lớp bột huỳnh quang phủ mặt trong ống thủy tinh đổi ánh sáng này thành ánh sáng nhìn thấy. Ánh sáng đó có các dải rộng nhiều nanômét. Các vạch thủy ngân đi xuyên qua lớp phủ, nên chúng hiện thành những đỉnh nhọn trên các dải (@sec:spc-dvd-lab). Chỉ các đỉnh nhọn mới dùng làm vạch đã biết cho phép hiệu chuẩn. Tâm của một dải rộng phụ thuộc vào loại bột huỳnh quang, nên nó không phải là một mốc cố định.

## Hai vạch D

Vì sao natri cho hai vạch chứ không phải một? Electron ngoài cùng của nó nhảy từ mức 3p xuống mức 3s. Mức 3p bị tách làm hai bởi một năng lượng từ nhỏ, giữa spin của electron và chuyển động của nó quanh hạt nhân. Tập Q2 dẫn ra năng lượng này. Hai mức trên cách nhau \qty{2.13e-3}{eV}, nên hai vạch D chênh nhau \qty{17.2}{cm^{-1}} theo $1/\lambda$. D2 đến từ mức trên, có bốn trạng thái, còn D1 đến từ mức dưới, có hai trạng thái. Trong một ngọn đèn nóng, mỗi trạng thái có số nguyên tử chiếm gần bằng nhau. Vì vậy D2 sáng gấp khoảng hai lần D1, như NIST liệt kê [@kramida2026].

Không phải đèn vàng nào cũng cho thấy hai vạch. Đèn natri áp suất thấp cho ánh sáng vàng đậm và hai vạch D hẹp. Ngày nay loại đèn này hiếm thấy trên đường phố. Đèn natri áp suất cao cho ánh sáng trắng ánh vàng với một dải rộng. Áp suất làm hai vạch D rộng ra nhiều nanômét, và natri lạnh hơn ở gần thành đèn hấp thụ phần giữa của chúng [@nijdam2022]. Một ngọn đèn như thế cho một khe tối gần \qty{589}{nm} và không có cặp vạch đôi (@sec:spc-dvd-lab). Một nhúm muối rắc vào ngọn lửa ga cũng cho hai vạch D, nhưng mờ và chập chờn. Vì thế bài thực hành ở @sec:grt-dvd-lab dùng hai vạch D tối của ánh sáng Mặt Trời.

## Vạch tối qua một dụng cụ

Máy quang phổ làm gì với một vạch tối? Một vạch tối của Mặt Trời là một chỗ lõm trong một dải sáng, không phải một đỉnh hẹp. Trong atlas Kitt Peak, lõi của D2 xuống tới 0,045 của phổ nền liên tục, còn lõi của D1 xuống tới 0,053 [@kurucz2005]. Atlas đó được đo với năng suất phân giải trên $300\,000$. Qua một máy quang phổ, mỗi bước sóng bị trải ra trên độ rộng của dụng cụ. Nên ảnh cho thấy phổ thật tích chập với dạng một vạch của dụng cụ (@sec:fop-convolution).

Phép tích chập giữ nguyên diện tích của chỗ lõm, vì dạng dùng để làm trơn có diện tích bằng 1. Diện tích của chỗ lõm, tính theo đơn vị của phổ nền liên tục, gọi là độ rộng tương đương của nó. Đó là độ rộng của một vạch đen hoàn toàn lấy đi cùng một lượng ánh sáng. Từ \qty{588.0}{nm} tới \qty{590.6}{nm}, trên cả hai vạch D, độ rộng này là \qty{0.236}{nm} trong atlas (@fig:grt-solar-d). Khoảng bước sóng đó còn chứa các cánh rộng của hai vạch D và các vạch yếu bên cạnh. Nên riêng hai vạch D có độ rộng tương đương nhỏ hơn. Máy quang phổ của @sec:grt-spectrometer giữ được diện tích, ở \qty{0.233}{nm}. Nhưng giờ D2 chỉ lõm xuống tới 0,71 của phổ nền, D1 tới 0,76, và chỗ giữa hai vạch vẫn ở 0,92. Một máy quang phổ có vạch rộng \qty{1}{nm} gộp hai vạch thành một chỗ lõm nông, gần 0,84.

::: figure fig:grt-solar-d {fig=e3-12-solar-d width=1}
Hai vạch D của Mặt Trời từ \qty{588.5}{nm} tới \qty{590.2}{nm} trong không khí. (a) Atlas Kitt Peak ở bước đầy đủ của nó [@kurucz2005], cùng các bước sóng NIST của D2 và D1 [@kramida2026]. (b) Cũng ánh sáng đó, tính qua một máy quang phổ có vạch rộng khoảng \qty{0.24}{nm}, như ở @ex:grt-phone-dispersion: hai chỗ lõm nông. (c) Qua các vạch rộng khoảng \qty{1}{nm}, như ở A1: một chỗ lõm. Diện tích tô đậm, tức độ rộng tương đương, gần như bằng nhau trong cả ba hình.
:::

Vậy qua một dụng cụ nhỏ, vạch tối không bao giờ trông tối như thực tế. Chỗ lõm nông không có nghĩa là Mặt Trời có ít natri. Chỉ diện tích mới mang thông tin đó. Và chỉ một mô hình các lớp ngoài của Mặt Trời mới đổi được nó thành số nguyên tử (@sec:spc-sun-lines).

Tâm của các chỗ lõm cũng khớp với phòng thí nghiệm. Trong atlas, lõi của các vạch K, H, H$\delta$, H$\beta$, b, E, D và H$\alpha$ lệch khỏi bước sóng NIST không quá \qty{0.006}{nm} [@kurucz2005; @kramida2026]. Dải B gần \qty{687}{nm} thì khác. Nó đến từ ôxi trong không khí của Trái Đất, không phải từ Mặt Trời.

## Không khí và chân không

Cách tử đo bước sóng nào? Bước pha của @eq:grt-phase-step đếm quãng đường giữa hai khe theo số bước sóng. Quãng đường đó đi qua không khí quanh cách tử, nên bước sóng là bước sóng trong không khí. Vì thế máy quang phổ hiệu chuẩn trên các bước sóng trong không khí sẽ cho bước sóng trong không khí. Đây là lí do NIST liệt kê các vạch nhìn thấy trong không khí, và chương này cũng vậy. Năng lượng của photon cần bước sóng trong chân không, bằng bước sóng trong không khí nhân với chiết suất của không khí (@sec:spc-lines).

Chiết suất của không khí phụ thuộc vào bước sóng. Edlén đã khớp nó cho không khí khô tiêu chuẩn ở \qty{15}{°C} [@edlen1966], và Q1 nêu công thức khớp của ông (@eq:bhr-edlen). Chiết suất còn phụ thuộc vào khối lượng riêng của không khí. Vào một ngày ấm, $n_\mathrm{air} - 1$ nhỏ hơn vài phần trăm, làm hai vạch D dịch chưa tới \qty{0.01}{nm}. Máy quang phổ điện thoại đọc \qty{0.15}{nm} mỗi điểm ảnh. Nên với nó, không khí trong phòng và không khí tiêu chuẩn là như nhau.

::: example ex:grt-balmer-vacuum (H-alpha và H-beta trong chân không)
NIST cho H$\alpha$ ở \qty{656.279}{nm} và H$\beta$ ở \qty{486.135}{nm} trong không khí tiêu chuẩn [@kramida2026]. Tìm bước sóng của chúng trong chân không bằng @eq:bhr-edlen. Kiểm tra tỉ số của hai bước sóng với công thức Balmer.

*Ước lượng.* Trong vùng nhìn thấy, $n_\mathrm{air} - 1$ vào khoảng $2{,}8 \times 10^{-4}$. Nên trong chân không, mỗi vạch dài hơn khoảng \qty{0.18}{nm} và \qty{0.14}{nm}.

*Lời giải.* @eq:bhr-edlen cần $\sigma = 1/\lambda_\mathrm{vac}$, chính là đại lượng ta đang tìm. Nên ta bắt đầu với $\sigma$ tính từ bước sóng trong không khí, rồi lặp lại một lần. Với H$\alpha$, $\sigma^2 = \qty{2.3218}{\micro m^{-2}}$ cho $(n_\mathrm{air} - 1) \times 10^8 = 8342{,}13 + 18844{,}48 + 437{,}34 = 27623{,}95$. Vậy $\lambda_\mathrm{vac} = 1{,}00027624 \times \qty{656.279}{nm} = \qty{656.460}{nm}$. Vòng thứ hai, với $\sigma^2 = \qty{2.3205}{\micro m^{-2}}$, cho 27623,75. Kết quả này làm $\lambda_\mathrm{vac}$ thay đổi chưa tới \qty{0.0001}{nm}. Với H$\beta$, các bước tương tự cho $n_\mathrm{air} - 1 = 2{,}7934 \times 10^{-4}$ và $\lambda_\mathrm{vac} = \qty{486.271}{nm}$. Không khí làm hai vạch ngắn đi \qty{0.181}{nm} và \qty{0.136}{nm}.

*Kiểm tra.* Với bước sóng trong chân không, công thức Balmer cho tỉ số các bước sóng $(1/4 - 1/9)/(1/4 - 1/16) = 20/27 = 0{,}740741$. Các kết quả trên cho $486{,}271/656{,}460 = 0{,}740747$. Hiệu số là $6 \times 10^{-6}$, tức \qty{0.004}{nm} ở H$\beta$. Hiệu này nằm trong độ bất định \qty{0.005}{nm} mà NIST cho với H$\beta$.
:::

::: check chk:grt-lines
1. Các vạch của đèn áp suất thấp rộng khoảng \qty{0.001}{nm}. Vì sao máy quang phổ điện thoại cho thấy chúng rộng khoảng \qty{0.24}{nm}?
2. Một máy quang phổ có vạch rộng \qty{1}{nm} có phân biệt được vạch heli ở \qty{587.562}{nm} với D2 không? Còn máy có vạch rộng \qty{0.25}{nm} thì sao?
3. Vì sao đèn natri áp suất cao không cho thấy hai vạch D?
4. Qua một máy quang phổ, chỗ lõm của D2 chỉ xuống tới 0,71 của phổ nền liên tục. Điều gì vẫn giữ nguyên như trong atlas?
:::
