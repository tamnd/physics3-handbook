---
title: Tìm sai số hệ thống
source: content/F2-measurement-and-uncertainty/12-systematic-errors/02-sys-finding.md
source_hash: "559ae686"
translator: agent
reviewed_by: ""
---

Một sai số hệ thống ẩn trong độ tản, nên phải tìm nó từ bên ngoài các số đọc. Có bốn cách làm việc này. Bạn thay đổi một điều kiện và theo dõi kết quả. Bạn đo bằng một phương pháp thứ hai. Bạn đo một giá trị đã biết. Và bạn vẽ các kết quả theo thứ tự bạn đã lấy chúng. Mỗi cách bắt được một số sai số và bỏ lọt những sai số khác.

## Thay đổi một điều kiện

Một hiệu ứng hệ thống thường phụ thuộc vào một điều kiện của phép đo. Hãy cố ý thay đổi điều kiện đó, giữ nguyên các điều kiện còn lại, và xem kết quả có dịch chuyển không. Nếu nó dịch chuyển nhiều hơn mức độ bất định cho phép, kết quả phụ thuộc vào một điều mà mô hình bỏ qua.

Biên độ của một con lắc là một điều kiện như thế. Công thức $g = 4\pi^2 L/T^2$ đúng với các dao động nhỏ. Ở biên độ $\theta_0$, chu kì dài hơn, và ở gần đúng bậc nhất
$$ T = T_0 \left( 1 + \frac{\theta_0^2}{16} \right) , $$ {#eq:sys-amplitude}
trong đó $T_0$ là chu kì của một dao động nhỏ và $\theta_0$ tính bằng radian. Số hạng tiếp theo của chuỗi là $11\theta_0^4/3072$, và Chương 2 của F3 dẫn ra cả chuỗi. Một giá trị $g$ tìm từ $T$ mà không có thừa số này thấp đi khoảng $\theta_0^2/8$, vì $g$ tỉ lệ với $1/T^2$. @fig:sys-amplitude vẽ $g$ tìm theo cách đó ở các biên độ từ 5 đến 30 độ, tính từ chu kì chính xác. Không có hiệu chính, $g$ giảm theo biên độ: 0,38 phần trăm ở 10 độ và 3,4 phần trăm ở 30 độ. Với thừa số $(1 + \theta_0^2/16)^2$ của @eq:bdg-pendulum-model, đường thẳng phẳng tới 0,001 phần trăm ở 10 độ và tới 0,054 phần trăm ở 30 độ.

::: figure fig:sys-amplitude {fig=f2-12-amplitude width=1}
Sai số tương đối của $g$ tìm từ chu kì của một con lắc, tính bằng phần trăm, theo biên độ từ 0 đến 30 độ. Nó được tính từ chu kì chính xác chứ không đo. Không có hiệu chính, sai số giảm từ 0 xuống $-3{,}39$ phần trăm, qua $-0{,}38$ phần trăm ở 10 độ. Với thừa số $(1 + \theta_0^2/16)^2$, sai số nằm trong khoảng 0,06 phần trăm quanh không, và bằng $-0{,}054$ phần trăm ở 30 độ.
:::

Phép thử này chỉ tìm ra một hiệu ứng nếu bạn thay đổi điều kiện của nó. Một con lắc luôn được bấm giờ ở 10 độ không cho thấy xu hướng nào, và sai số 0,38 phần trăm vẫn ẩn. Sự rơi tự do của Chương 8 cũng vậy. Mọi lần thả đều để điện thoại trên bàn, cao 1 m so với sàn, nên mọi thời gian đều dài hơn cùng 2,9 ms (@sec:cmb-free-fall-lab). Đặt điện thoại xuống sàn thì độ trễ của âm thanh thay đổi. Bài thực hành ở cuối chương này làm cả hai việc.

## Một phương pháp thứ hai

Hai phương pháp dựa trên vật lí khác nhau có các sai số hệ thống khác nhau. Nếu cả hai khớp nhau trong phạm vi độ bất định, không phương pháp nào có sai số đủ lớn để lộ ra. Nếu chúng không khớp, ít nhất một trong hai có sai số, và phép kiểm tra tính tương thích của Chương 8 cho biết bạn có thể chắc chắn đến đâu. Phép kiểm tra đó đã tìm ra độ trễ của âm thanh: quả bóng rơi và con lắc cho $\zeta = -3{,}45$ (@sec:cmb-free-fall-lab).

Sự khớp nhau là bằng chứng yếu hơn vẻ ngoài của nó. Hai phương pháp có thể chung một sai số, chẳng hạn một thước dây đọc cả hai chiều dài, hoặc một hằng số mà cả hai cùng dùng. Và một kết quả khớp với điều bạn chờ đợi ít bị kiểm tra lại hơn một kết quả không khớp. Một **phân tích mù** giấu kết quả khỏi những người phân tích cho tới khi mọi hiệu chính đã được ấn định. Nó chống lại mối nguy đó, và nó xuất hiện ở phần sau của chương này.

## Một giá trị đã biết

Đo một thứ mà bạn đã biết giá trị, rồi so sánh. Một cái cân được kiểm tra bằng một quả cân đã hiệu chuẩn, một đồng hồ bằng một tín hiệu giờ, một nhiệt kế bằng nước đá đang tan. Giá trị đã biết cũng có độ bất định. Phép thử lại là phép kiểm tra tính tương thích: hiệu có nằm trong khoảng hai lần độ bất định chuẩn của hiệu không?

Đồng xu của Chương 7 đã không qua một phép thử như thế. Khối lượng riêng của nó ra 7,26 g/cm³, với $u_\mathrm{c} = 0{,}025$ g/cm³, so với 8,9 g/cm³ của hợp kim đồng và niken (@sec:cov-coin-lab). Không đầu vào nào của bảng ngân sách giải thích được một khoảng chênh 65 độ bất định chuẩn. Sai số nằm ở mô hình: vành và hình nổi cao hơn mặt đồng xu, nên chồng xu chứa không khí.

::: example ex:sys-coin (Đồng xu bằng một phương pháp thứ hai)
*Số đọc mô phỏng.* Một ly nước đặt trên cân nhà bếp của bài thí nghiệm đồng xu, và cân được chỉnh về không. Mười đồng xu treo trong nước bằng một sợi chỉ, không chạm ly. Lúc này cân đọc khối lượng của phần nước chúng chiếm chỗ, $m_\mathrm{w} = \qty{5.6}{g}$. Nước ở 20 °C có $\rho_\mathrm{w} = \qty{0.9982}{g/cm^3}$. Tìm khối lượng riêng của kim loại, và thể tích không khí trong chồng xu.

*Ước lượng.* Các đồng xu chiếm chỗ khoảng 5,6 cm³ nước, so với 6,9 cm³ của hình trụ chồng xu. Vậy khối lượng riêng sẽ ra gần $50/5{,}6$, khoảng 9 g/cm³.

*Khối lượng riêng.* Kim loại có thể tích $V = m_\mathrm{w}/\rho_\mathrm{w}$, nên $\rho = m\rho_\mathrm{w}/m_\mathrm{w} = 50{,}0 \times 0{,}9982/5{,}6\ \mathrm{g/cm^3} = \qty{8.9125}{g/cm^3}$.

*Độ bất định.* Một cái cân cân cả $m$ lẫn $m_\mathrm{w}$, nên sai số hiệu chuẩn của nó là cùng một tỉ lệ của mỗi giá trị. Sai số đó triệt tiêu trong tỉ số, một hiệp phương sai có lợi. Màn hiển thị, $0{,}05/\sqrt{3}\ \mathrm{g} = \qty{0.0289}{g}$ trong mỗi số đọc, thì không triệt tiêu. Nó cho $u_\mathrm{r}(\rho) = \sqrt{(0{,}0289/50{,}0)^2 + (0{,}0289/5{,}6)^2} = 0{,}519$ phần trăm, nên $u(\rho) = \qty{0.046}{g/cm^3}$.

*Không khí.* Hình trụ của chồng xu chứa 6,891 cm³ và kim loại 5,610 cm³. Vậy không khí là $\qty{1.281}{cm^3}$, 18,6 phần trăm của chồng xu.

*Ý nghĩa.* Phương pháp thứ hai cho 8,91 g/cm³, tương thích với hợp kim. Nó không dùng hình dạng của đồng xu, nên không chung sai số với mô hình hình trụ. Mô hình hình trụ đã ước lượng thể tích lớn gấp 1,23 lần giá trị đúng.
:::

::: figure fig:sys-coin {fig=f2-12-coin width=1}
Khối lượng riêng của đồng xu của Chương 7 theo hai cách, tính bằng g/cm³, trên một trục từ 7,0 đến 9,2. Mỗi giá trị có một thanh $\pm 2$ độ bất định chuẩn. Chồng xu coi như một hình trụ (mô phỏng): $7{,}256 \pm 0{,}051$. Các đồng xu trong nước (mô phỏng): $8{,}912 \pm 0{,}092$. Một đường nét đứt đánh dấu khoảng 8,9, khối lượng riêng của hợp kim 75 phần trăm đồng và 25 phần trăm niken. Hình trụ nằm xa về bên trái của nước và của hợp kim.
:::

## Vẽ theo thời gian

Vẽ các kết quả theo thứ tự bạn đã lấy chúng. Một độ trôi chậm, một bước nhảy sau một lần nghỉ, hay một thay đổi giữa các ngày hiện ra trên đồ thị như thế. Một biểu đồ tần suất của cùng các giá trị che mất nó. Các số đọc của Michelson trong @sec:sys-michelson khác nhau từ ngày này sang ngày khác, và đồ thị theo ngày cho thấy điều đó.

Không cách nào trong bốn cách là đầy đủ. Mỗi cách thử các hiệu ứng mà thay đổi điều kiện, phương pháp thứ hai hay giá trị đã biết của nó có thể làm lộ ra. Một hiệu ứng mà mọi phương pháp của bạn cùng chịu, và không điều kiện nào bạn thay đổi ảnh hưởng tới nó, sẽ qua được mọi phép thử.

::: check chk:sys-finding
1. Một con lắc được bấm giờ ở 20 độ, và $g$ được tìm mà không có hiệu chính biên độ. Ở gần đúng bậc nhất, nó thấp đi bao nhiêu phần trăm?
2. Trong @ex:sys-coin, vì sao sai số hiệu chuẩn của cân không còn trong $\rho$?
3. Hai phương pháp khớp nhau trong phạm vi độ bất định. Hãy nêu một cách mà cả hai vẫn có thể cùng sai.
:::
