---
title: "Thực hành: sôi và đông đặc ở nhà"
source: content/B1-physics-of-everyday-things/07-boiling-freezing-and-pressure/06-bol-lab.md
source_hash: "7cc61258"
translator: agent
reviewed_by: ""
---

Phần lớn căn bếp có sẵn dụng cụ cho chương này. Điện thoại có khí áp kế, một nhiệt kế que đo kĩ thuật số không đắt, còn bếp, muối và nước đá thì đã có sẵn. Trong phần đầu của bài thực hành, bạn đun sôi nước và đọc áp suất không khí cùng một lúc. Rồi bạn so cặp số ấy với đường cong bão hoà của @sec:bol-boiling-point. Trong phần thứ hai, bạn làm đông đặc nước muối có nồng độ biết trước và kiểm tra @eq:bol-freezing. Cả hai phần đều đối chiếu một đường cong lấy từ dữ liệu với chính cái nồi của bạn.

::: lab lab:bol-boil-freeze (Sôi và đông đặc) {kind=home kit=kitchen}
*Mục tiêu.* Đo nhiệt độ sôi của nước cùng với áp suất không khí, và tìm $L_\mathrm{v}$ từ các số đọc ở vài áp suất khác nhau. Rồi đo điểm đông đặc của nước muối ở bốn nồng độ, và của nước đá trộn muối.

*Dụng cụ.* Một nhiệt kế que đo kĩ thuật số đọc tới $\qty{0.1}{°C}$, có que đo kim loại nối dây. Một cái nồi nhỏ có nắp, một cái bếp và một điện thoại có khí áp kế và ứng dụng phyphox [@staacks2018]. Đá đập vụn, một gói muối ăn, một cân nhà bếp đọc tới gam và bốn cốc kim loại nhỏ. Một cái bát to, một cái thìa và một cuốn sổ.

::: safety
Làm cùng một người lớn trong bếp. Nước sôi và hơi nước gây bỏng, nên hãy xoay cán nồi vào trong và để tay tránh xa luồng hơi. Để dây của nhiệt kế tránh xa mặt bếp nóng. Hỗn hợp nước đá và muối xuống tới $\qty{-20}{°C}$, đủ lạnh để làm hại da, nên chỉ chạm vào nó bằng găng tay hoặc bằng thìa.
:::

*Cách làm, phần 1.* @fig:bol-lab-boil cho thấy các số đọc mà bạn sẽ so sánh.

1. Kiểm tra nhiệt kế trước. Đổ đầy một cốc đá đập vụn và một ít nước lạnh, khuấy trong một phút rồi đọc. Nhiệt kế phải chỉ $\qty{0.0}{°C}$. Nếu không, ghi lại độ lệch và trừ nó khỏi mọi số đọc sau đó.
2. Cho $\qty{0.5}{L}$ nước vào nồi và đun tới khi sôi đều, sôi mạnh.
3. Giữ que đo ở giữa lòng nước, tránh xa đáy và thành nồi.
4. Khi số đọc đứng yên trong một phút, ghi nó lại. Đọc áp suất trên điện thoại cùng lúc đó, với điện thoại đặt cạnh bếp.
5. Lặp lại vào những ngày khác, khi thời tiết đem lại một áp suất khác. Nếu bạn đi tới một nơi cao hơn, hãy mang bộ dụng cụ theo.

*Cách làm, phần 2.* @fig:bol-lab-salt cho thấy các số đọc mà bạn sẽ so sánh.

1. Pha bốn dung dịch nước muối theo khối lượng: 10, 20, 30 và $\qty{40}{g}$ muối, mỗi phần thêm nước cho đủ $\qty{200}{g}$. Các dung dịch này chứa 5, 10, 15 và 20 phần trăm muối. Khuấy tới khi không còn hạt muối nào.
2. Đổ đầy đá đập vụn vào bát và trộn vào khoảng một phần ba khối lượng ấy muối. Đây là bể lạnh của bạn.
3. Đặt một cốc chứa $\qty{50}{g}$ một dung dịch nước muối vào bể, cắm que đo vào và khuấy nhẹ.
4. Số đọc giảm xuống, thường xuống dưới điểm đông đặc, cho tới khi các tinh thể đầu tiên xuất hiện. Rồi nó nhảy lên và đứng yên một lúc. Ghi lại số đọc đứng yên ấy: đó là điểm đông đặc.
5. Lặp lại với mỗi dung dịch. Cuối cùng, cắm que đo thẳng vào bể, thêm muối tới khi có muối không tan hết, khuấy, và ghi lại số đọc ổn định thấp nhất.

*Phân tích, phần 1.* Với mỗi áp suất $p$, tìm nhiệt độ sôi $T_\mathrm{b}$ trong bộ dữ liệu `water-properties`, giữa hai hàng như trong @ex:bol-fansipan-boiling, và hiệu $T - T_\mathrm{b}$. @eq:bol-cc-boiling không đủ chính xác ở đây: trên Fansipan nó lệch $\qty{0.22}{K}$. Rồi vẽ $\ln p$ theo $1/T$. Theo @eq:bol-cc, các điểm nằm trên một đường thẳng có độ dốc $-L_\mathrm{v}M/R$, nên độ dốc cho $L_\mathrm{v}$.

*Phân tích, phần 2.* Với mỗi dung dịch nước muối, tìm $b$ và điểm đông đặc theo mô hình, như ở @ex:bol-brine. So cả hai với số đọc của bạn và với dữ liệu của @tbl:bol-brine.

*Bản ghi mẫu, phần 1.* Các số đọc dưới đây là mô phỏng, không phải đo được. Chúng hình dung bốn ngày ở Hà Nội, hai ngày ở Đà Lạt và hai ngày trên đỉnh Phan Xi Păng, với một bếp điện nhỏ. Mỗi áp suất là một giá trị hợp lí cho nơi đó, được cộng thêm một sai số ngẫu nhiên $\qty{0.05}{kPa}$. Mỗi nhiệt độ là nhiệt độ sôi theo dữ liệu ở áp suất ấy, được cộng thêm một sai số $\qty{0.15}{K}$, rồi làm tròn tới $\qty{0.1}{°C}$. Cột cuối là nhiệt độ sôi theo dữ liệu ở áp suất đọc được.

| Nơi | $p$, mô phỏng (kPa) | $T$, mô phỏng (°C) | $T_\mathrm{b}$, dữ liệu (°C) | $T - T_\mathrm{b}$ (K) |
| --- | --- | --- | --- | --- |
| Hà Nội | 100,66 | 99,9 | 99,79 | +0,11 |
| Hà Nội | 100,95 | 99,9 | 99,87 | +0,03 |
| Hà Nội | 101,51 | 100,1 | 100,03 | +0,07 |
| Hà Nội | 101,88 | 100,0 | 100,13 | −0,13 |
| Đà Lạt | 84,31 | 94,7 | 94,90 | −0,20 |
| Đà Lạt | 84,94 | 94,9 | 95,11 | −0,21 |
| Phan Xi Păng | 68,55 | 89,2 | 89,38 | −0,18 |
| Phan Xi Păng | 69,20 | 89,8 | 89,63 | +0,17 |

Tám hiệu số có trung bình $\qty{-0.04}{K}$, với độ lệch chuẩn $\qty{0.15}{K}$ và sai số chuẩn $0{,}15/\sqrt 8 = \qty{0.05}{K}$. Trung bình nằm trong một sai số chuẩn quanh số không, nên các số đọc phù hợp với dữ liệu. Một đường thẳng khớp với $\ln p$ theo $1/T$ có độ dốc $s = \qty{-4956(68)}{K}$. Với $M = \qty{0.018015}{kg/mol}$, điều này cho
$$ L_\mathrm{v} = -\frac{Rs}{M} = \qty{2287(31)}{kJ/kg} . $$
Trên cùng khoảng ấy, dữ liệu cho $L_\mathrm{v}$ từ $\qty{2256}{kJ/kg}$ ở $\qty{100}{°C}$ tới $\qty{2284}{kJ/kg}$ ở $\qty{89.5}{°C}$ [@lemmon2026]. Cùng phép khớp ấy làm trên chính dữ liệu, từ $\qty{89.5}{°C}$ tới $\qty{99.94}{°C}$, cho $\qty{2303}{kJ/kg}$. Giá trị này cao hơn các giá trị trong bảng vì hơi nước không phải khí lí tưởng. Giá trị mô phỏng nằm trong một sai số chuẩn quanh cả hai.

::: figure fig:bol-lab-boil {fig=b1-07-lab-boil width=0.85}
Nhiệt độ sôi của nước theo áp suất không khí. Đường cong lấy từ bộ dữ liệu `water-properties` [@lemmon2026]. Các chấm là tám số đọc mô phỏng của một cái nồi và khí áp kế của điện thoại, ở Hà Nội, Đà Lạt và trên Phan Xi Păng. Các số đọc là mô phỏng, không phải đo được.
:::

*Bản ghi mẫu, phần 2.* Các số đọc này cũng là mô phỏng, không phải đo được. Mỗi số lấy từ dữ liệu của @bodnar1993, được cộng thêm một sai số ngẫu nhiên $\qty{0.2}{K}$, rồi làm tròn tới $\qty{0.1}{°C}$.

| Muối theo khối lượng (%) | Số đọc, mô phỏng (°C) | Dữ liệu (°C) | Mô hình (°C) |
| --- | --- | --- | --- |
| 5 | −2,8 | −3,03 | −3,34 |
| 10 | −7,0 | −6,61 | −7,06 |
| 15 | −10,9 | −11,03 | −11,22 |
| 20 | −16,8 | −16,71 | −15,89 |

Các số đọc lệch khỏi dữ liệu $\qty{0.23}{K}$, $\qty{0.39}{K}$, $\qty{0.13}{K}$ và $\qty{0.09}{K}$, cỡ bằng sai số đã cộng vào. Chúng lệch khỏi mô hình tới $\qty{0.9}{K}$. Kiểu lệch giống như ở @tbl:bol-brine: nóng hơn mô hình trong nước muối loãng, lạnh hơn trong nước muối đặc. Bể nước đá có muối dư được mô phỏng ở $\qty{-20.6}{°C}$, cao hơn điểm cùng tinh $\qty{0.6}{K}$. Nhiệt rò vào từ căn phòng giữ cho một bể thật ấm hơn $\qty{-21.2}{°C}$ một chút.

::: figure fig:bol-lab-salt {fig=b1-07-lab-salt width=0.85}
Điểm đông đặc của nước muối theo lượng muối tính theo khối lượng. Đường liền là đường khớp với dữ liệu đo [@bodnar1993], và đường nét đứt là mô hình của @eq:bol-freezing. Các chấm là bốn số đọc mô phỏng của các dung dịch nước muối. Vòng tròn rỗng là một bể nước đá có muối dư, được mô phỏng, vẽ ở thành phần cùng tinh. Các số đọc là mô phỏng, không phải đo được.
:::

*Mô hình và giới hạn.* Các số đọc mô phỏng không thể kiểm tra dữ liệu, vì chúng lấy từ chính dữ liệu. Chúng cho thấy một nhiệt kế chính xác tới $\qty{0.15}{K}$ phân biệt được những gì. Nó dễ dàng thấy độ giảm $\qty{10}{K}$ giữa Hà Nội và Phan Xi Păng. Nó thấy được cả sự thay đổi khoảng $\qty{0.3}{K}$ từ một ngày áp suất cao sang một ngày áp suất thấp. Một cái nồi thật thêm vào những sai số của riêng nó. Nước ở đáy nóng hơn ở trên một chút. Nó chịu trọng lượng của lớp nước phía trên, và nó chạm vào kim loại nóng. Nước máy có một chút muối hoà tan, làm tăng nhiệt độ sôi. Với các dung dịch nước muối, những tinh thể đầu tiên là nước đá tinh khiết, nên phần nước muối còn lại đặc dần, và đoạn nằm ngang từ từ chìm xuống. Hãy đọc nó ngay sau cú nhảy.

*Câu hỏi.* Nhiệt kế có chỉ cùng một số ở trên và ở đáy nồi không? Phải thêm bao nhiêu muối vào $\qty{0.5}{L}$ nước để nâng nhiệt độ sôi của nó lên $\qty{0.15}{K}$, mức mà nhiệt kế của bạn phân biệt được? Vì sao nước muối bị quá lạnh xuống dưới điểm đông đặc trước khi các tinh thể xuất hiện?
:::

Bài thực hành cho hai con số mà các bài tập dùng tới. Cái nồi mô phỏng cho $L_\mathrm{v} = \qty{2287(31)}{kJ/kg}$ từ các số đọc ở ba độ cao. Các dung dịch nước muối mô phỏng đông đặc lệch khỏi dữ liệu vài phần mười kelvin, và dung dịch 5 phần trăm đông đặc ở $\qty{-2.8}{°C}$. Một cái nồi, một điện thoại và một túi đá là đủ để thấy cả hai đầu của khoảng nhiệt độ mà nước ở thể lỏng dịch chuyển.
