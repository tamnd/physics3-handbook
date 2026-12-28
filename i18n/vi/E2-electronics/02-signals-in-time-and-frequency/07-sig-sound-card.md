---
title: Card âm thanh như một dụng cụ đo
source: content/E2-electronics/02-signals-in-time-and-frequency/07-sig-sound-card.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Một chiếc máy tính phát và thu được âm thanh là đã có sẵn một máy phát tín hiệu và một máy hiện sóng hai kênh cho dải tần từ khoảng $\qty{20}{Hz}$ đến $\qty{20}{kHz}$. Đầu ra tạo được bất kì dạng sóng nào mà một chương trình viết ra, còn đầu vào biến hai hiệu điện thế thành các con số, nhiều nghìn lần mỗi giây. Một card âm thanh nhỏ gắn trên dây USB rẻ hơn một chiếc đồng hồ vạn năng mà làm được cả hai việc đó. Nó được chế tạo để nghe nhạc chứ không phải để đo, nên trước khi dùng nó đo một đồ thị Bode, bạn phải biết nó làm gì với tín hiệu trên đường vào và trên đường ra. Mục này mở nó ra, bằng một mô hình, và chỉ cách hiệu chuẩn nó.

## Đầu vào

@fig:sig-card-input(a) là mô hình của một kênh của đầu vào line. Mỗi bộ phận của nó giới hạn một điều mà card đo được.

::: figure fig:sig-card-input {fig=e2-02-card-input width=1}
Mô hình của một kênh vào của card âm thanh, và điều nó làm với tín hiệu. (a) Giắc cắm, một tụ ghép $C_\mathrm{in}$, điện trở vào $R_\mathrm{in}$ nối xuống đất, một bộ khuếch đại có hệ số khuếch đại do máy tính đặt, một bộ lọc thông thấp loại bỏ các tần số trên khoảng $\qty{20}{kHz}$, và bộ chuyển đổi, lấy $48000$ mẫu mỗi giây. Với $C_\mathrm{in} = \qty{1}{\mu F}$ và $R_\mathrm{in} = \qty{20}{kΩ}$, đầu vào là một bộ lọc thông cao có tần số gãy $\qty{8.0}{Hz}$. (b) Một hàm sin biên độ $\qty{1.3}{V}$ đi vào một đầu vào có toàn thang $\qty{1.0}{V}$: các mẫu dừng lại ở toàn thang, và các đỉnh sóng bị cắt phẳng. Các con số là giá trị điển hình, không phải của một card cụ thể nào.
:::

*Tụ ghép.* Đầu vào được nối qua một tụ điện, để hiệu điện thế không đổi trên giắc cắm không đến được bộ khuếch đại. Cùng với điện trở vào, tụ này tạo thành bộ lọc thông cao ở @sec:sig-frequency-response, với tần số gãy $f_\mathrm{L} = 1/(2\pi R_\mathrm{in}C_\mathrm{in})$, bằng $\qty{8.0}{Hz}$ với các con số trên hình. Vì vậy card âm thanh hoàn toàn không đo được hiệu điện thế không đổi. Một hàm sin $\qty{20}{Hz}$ mất $0{,}6$ dB và lệch pha $22^\circ$, và theo @eq:sig-tilt, một sóng vuông $\qty{100}{Hz}$ bị sụt một phần tư biên độ. Một card có đầu vào sụt như thế không hỏng; bộ lọc thông cao của nó đang làm đúng việc nó được thiết kế để làm.

*Điện trở vào.* Đầu vào lấy dòng, như một đồng hồ đo ở Chương 1, và điện trở $R_\mathrm{in}$ của nó nhỏ hơn của một đồng hồ đo: từ khoảng $\qty{10}{kΩ}$ đến $\qty{50}{kΩ}$ với một đầu vào line. Một mạch có điện trở Thévenin vài kilôôm sẽ bị nó làm tải, như @sec:ckt-multimeter đã chỉ ra với vôn kế, và bài thực hành ở mục sau phải tính đến điều này.

*Toàn thang.* Bộ chuyển đổi cho các con số từ $-1$ đến $+1$ của toàn thang, và toàn thang của một đầu vào line có biên độ gần $\qty{1}{V}$, từ khoảng $\qty{0.5}{V}$ đến $\qty{2}{V}$ tuỳ card và tuỳ cách đặt. Một hiệu điện thế vượt quá nó không cho con số lớn hơn: các mẫu dừng lại ở toàn thang và sóng bị cắt phẳng, như ở @fig:sig-card-input(b). Một hàm sin bị xén đỉnh không còn là hàm sin nữa. Trong phổ của nó xuất hiện các hoạ âm ở tần số gấp ba và gấp năm lần, vốn không có trong tín hiệu. Một bản ghi có đỉnh phẳng, hay có các con số bằng $\pm1$, phải được ghi lại ở mức thấp hơn.

*Đầu vào micrô.* Nhiều máy tính có đầu vào micrô thay cho đầu vào line, hoặc chỉ có một giắc cắm chung cho tai nghe có micrô. Đầu vào micrô có toàn thang chỉ vài chục milivôn, và nó đặt lên giắc cắm một hiệu điện thế không đổi vài vôn, qua một điện trở vài kilôôm, để cấp nguồn cho micrô. Một bộ lọc nối vào đó sẽ bị làm tải và bị phân cực theo những cách mà các mô hình của chương này không tính đến. Đầu vào micrô cũng chỉ có một kênh chứ không phải hai. Cho bài thực hành, hãy dùng một đầu vào line hai kênh, thứ mà một card âm thanh USB rẻ tiền vẫn có.

*Các mẫu.* Một card có tần số lấy mẫu $f_\mathrm{s} = 48000$ mẫu mỗi giây ghi được các hàm sin đến $f_\mathrm{s}/2 = \qty{24}{kHz}$. Một hàm sin trên tần số này sẽ cho đúng các mẫu như một hàm sin có tần số thấp hơn, và bản ghi không thể phân biệt được hai hàm sin đó. Bộ lọc thông thấp đặt trước bộ chuyển đổi loại bỏ những hàm sin như thế trước khi chúng được lấy mẫu, và nó bắt đầu cắt ở gần $\qty{20}{kHz}$. Chương 9 phát biểu quy tắc lấy mẫu và xét nó một cách đầy đủ. Với chương này, chỉ cần biết rằng card đo được từ tần số gãy của bộ lọc thông cao, vài héc, đến khoảng $\qty{20}{kHz}$.

*Bảo vệ.* Đầu vào chịu được vài vôn vượt quá toàn thang, nhưng không hơn. Nó dùng chung đất với máy tính, và qua bộ sạc của máy tính xách tay, máy tính được nối với điện lưới. Không bao giờ nối card âm thanh với điện lưới, với một bộ nguồn cắm vào điện lưới, hay với bất kì mạch nào chạy bằng nguồn quá vài vôn. Các mạch 9 V của Chương 1 không được nối thẳng vào nó: một mạch chia điện áp gồm $\qty{10}{kΩ}$ ở trên và $\qty{1.0}{kΩ}$ ở dưới hạ $\qty{9}{V}$ xuống còn $\qty{0.82}{V}$. Trong bài thực hành của chương này, nguồn duy nhất là đầu ra của chính card, có biên độ dưới $\qty{1.5}{V}$, nên không hiệu điện thế nào trên đầu vào có thể lớn hơn mức đó.

*Một điểm đất.* Hai đầu vào và đầu ra của card dùng chung một điểm đất. Mỗi kênh đọc hiệu điện thế của một điểm so với điểm đất đó, nên một linh kiện có cả hai đầu đều không nối đất thì một kênh không đọc được. Các bộ lọc trong bài thực hành được lắp sao cho tín hiệu ra lấy trên một linh kiện có một đầu nối đất.

## Đầu ra

Đầu ra của card được làm để kéo tai nghe. Ở âm lượng lớn nhất, nó cho một hàm sin biên độ khoảng $\qty{1}{V}$, và điện trở Thévenin của nó từ khoảng $\qty{1}{Ω}$ đến $\qty{100}{Ω}$. Nó có tụ ghép riêng, mà tần số gãy, với tải vài kilôôm, nằm thấp hơn nhiều so với $\qty{20}{Hz}$. Nút chỉnh âm lượng của máy tính nhân các con số với một hệ số trước khi chúng đến bộ chuyển đổi, nên đầu ra có thể đặt ở bất kì mức nào dưới toàn thang. Khi nối đầu ra với một đầu vào, card đo được đáp ứng của chính nó: phẳng từ vài chục héc đến vài kilôhéc, và giảm ở mỗi đầu (@fig:sig-card-response).

::: figure fig:sig-card-response {fig=e2-02-card-response width=1}
Hệ số khuếch đại của một card âm thanh khi nối đầu ra với đầu vào của nó, mô phỏng từ mô hình ở @fig:sig-card-input. Bộ lọc thông cao của đầu vào, ở $\qty{8.0}{Hz}$, và của đầu ra, ở $\qty{3.0}{Hz}$, cho $-2{,}5$ dB tại $\qty{10}{Hz}$, còn bộ lọc thông thấp trước bộ chuyển đổi cắt mạnh phía trên $\qty{20}{kHz}$. Giữa $\qty{50}{Hz}$ và $\qty{20}{kHz}$, hệ số khuếch đại phẳng trong phạm vi $0{,}15$ dB.
:::

## Hiệu chuẩn

Các con số của card là những phần của toàn thang, không phải vôn. Để đổi chúng ra vôn, hãy so card với đồng hồ vạn năng, thứ đọc được vôn nhưng chỉ cho giá trị hiệu dụng và chỉ trong một dải tần hẹp. Thang xoay chiều của một đồng hồ vạn năng rẻ tiền được quy định từ khoảng $\qty{40}{Hz}$ đến vài trăm héc; sách hướng dẫn của đồng hồ cho biết dải tần đó.

1. Phát một hàm sin $\qty{200}{Hz}$, nằm trong dải tần của cả hai dụng cụ, ở một âm lượng cố định, với đầu ra nối vào đầu vào.
2. Đo đầu ra bằng đồng hồ vạn năng ở thang điện áp xoay chiều. Giá trị hiệu dụng nhân với $\sqrt{2}$ là biên độ tính bằng vôn.
3. Ghi tín hiệu ở đầu vào, và tìm biên độ của hàm sin tính theo phần của toàn thang. Tỉ số của hai biên độ là toàn thang tính bằng vôn.
4. Đặt một điện trở $R_\mathrm{s}$ bằng $\qty{10}{kΩ}$ giữa đầu ra và đầu vào, rồi ghi lại. Đầu vào và $R_\mathrm{s}$ tạo thành một mạch chia điện áp, nên biên độ giảm theo hệ số $R_\mathrm{in}/(R_\mathrm{in} + R_\mathrm{s})$, từ đó suy ra $R_\mathrm{in}$.
5. Nối cùng một tín hiệu vào cả hai kênh, và so sánh chúng trên toàn dải tần. Tỉ số của chúng phải bằng 1 và độ lệch pha giữa chúng phải bằng $0^\circ$; điều bạn tìm được chính là phần hiệu chỉnh cho hai kênh.

::: example ex:sig-calibration (Hiệu chuẩn một đầu vào)
*Bài toán.* Đầu ra của một card phát một hàm sin $\qty{200}{Hz}$, và đồng hồ vạn năng đo được $\qty{0.355}{V}$ hiệu dụng trên nó. Đầu vào ghi được hàm sin với biên độ bằng $0{,}480$ toàn thang. Khi mắc nối tiếp $\qty{10}{kΩ}$, đầu vào ghi được $0{,}320$. Tìm toàn thang và điện trở vào.

*Lời giải.* Biên độ là $\sqrt{2} \times \qty{0.355}{V} = \qty{0.502}{V}$, mà card ghi là $0{,}480$ toàn thang, nên toàn thang bằng $\qty{0.502}{V}/0{,}480 = \qty{1.05}{V}$. Khi có điện trở, bản ghi giảm theo tỉ số $0{,}320/0{,}480 = 0{,}667$, nên $R_\mathrm{in}/(R_\mathrm{in} + \qty{10}{kΩ}) = 2/3$, và $R_\mathrm{in} = \qty{20}{kΩ}$.

*Kiểm tra.* Đầu ra của card cũng có điện trở Thévenin, có lẽ cỡ $\qty{50}{Ω}$, nhưng đồng hồ đo đầu ra trong lúc đầu vào đang được nối, nên cả hai số chỉ là của cùng một hiệu điện thế. Bộ lọc thông cao ở $\qty{8}{Hz}$ chỉ làm mất $0{,}08$ phần trăm ở $\qty{200}{Hz}$, nhỏ hơn rất nhiều so với sai số của đồng hồ. Toàn thang chỉ đúng với mức đặt này của đầu vào: đổi mức đặt thì phải hiệu chuẩn lại.
:::

::: check chk:sig-sound-card
1. Một card có $R_\mathrm{in} = \qty{47}{kΩ}$ và $C_\mathrm{in} = \qty{2.2}{\mu F}$. Tìm tần số gãy của bộ lọc thông cao ở đầu vào, và độ sụt của một sóng vuông $\qty{50}{Hz}$ đi qua nó.
2. Một card lấy $44100$ mẫu mỗi giây. Nó ghi được hàm sin đến tần số nào?
3. Toàn thang của một đầu vào là $\qty{0.90}{V}$. Giá trị hiệu dụng lớn nhất của một hàm sin mà nó ghi được mà không bị xén đỉnh là bao nhiêu?
4. Vì sao một kênh của card âm thanh không đọc được hiệu điện thế trên cuộn cảm trong bộ lọc thông dải ở @fig:sig-rlc-circuits(a)?
:::
