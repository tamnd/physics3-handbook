---
title: Bài tập
source: content/Q1-modern-physics/04-photoelectric-effect/exercises.md
source_hash: "cdfecee2"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 dùng một ý của một mục, và bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 cần một kế hoạch của riêng bạn. Lời giải ở cuối chương.

## Các thí nghiệm cho thấy gì

::: exercise exr:pho-stop-energy (Một số đọc của tế bào quang điện) {level=1 kind=computation}
Dòng điện của một tế bào quang điện ngừng tại $V = \qty{-2.1}{V}$, và tại $V$ dương lớn đồng hồ đọc $\qty{0.40}{\micro A}$. Tìm động năng lớn nhất của các electron tính bằng jun, tốc độ lớn nhất của chúng, và số electron rời catốt mỗi giây.
:::

::: exercise exr:pho-half-current (Nơi dòng điện bằng một nửa) {level=2 kind=derivation}
Trong mô hình của @der:pho-retarding, tìm giá trị của $x$ tại đó dòng điện bằng một nửa dòng bão hoà, với ba chữ số. Hãy dùng phương pháp chia đôi hoặc thử các giá trị. Điều này xảy ra tại hiệu điện thế nào với kali trong ánh sáng $\qty{404.7}{nm}$, khi $V_0 = \qty{0.76}{V}$? Chứng tỏ thêm rằng hệ số góc $\mathrm{d}(I/I_\mathrm{s})/\mathrm{d}x$ bằng không tại $x = 1$.
:::

::: exercise exr:pho-efficiency (Số electron trên một photon) {level=2 kind=computation}
Trong @fig:pho-iv-intensity, ánh sáng $\qty{404.7}{nm}$ và $\qty{100}{\micro W}$ cho dòng bão hoà $\qty{2.0}{\micro A}$. Có bao nhiêu photon chiếu vào catốt mỗi giây, và phần nào trong số chúng giải phóng một electron tới được anốt?
:::

## Vì sao sóng thất bại

::: exercise exr:pho-delay-sodium (Độ trễ với natri) {level=2 kind=computation}
Natri có khối lượng riêng $\qty{968}{kg/m^3}$, khối lượng mol $\qty{22.99}{g/mol}$ và công thoát $\qty{2.75}{eV}$. Tìm độ trễ của @eq:pho-delay trong ánh sáng $\qty{1e-3}{W/m^2}$, như trong @ex:pho-delay.
:::

## Phương trình Einstein

::: exercise exr:pho-thresholds (Ba ngưỡng) {level=1 kind=computation}
Tìm bước sóng ngưỡng của kali, canxi và bạc, với các công thoát $\qty{2.30}{eV}$, $\qty{2.87}{eV}$ và $\qty{4.26}{eV}$. Kim loại nào trong số đó phát ra electron trong vạch tím của thuỷ ngân, $\qty{404.7}{nm}$?
:::

::: exercise exr:pho-two-points (Hệ số góc từ hai vạch) {level=2 kind=computation}
Một catốt cho $V_0 = \qty{1.10}{V}$ trong ánh sáng $\qty{365.0}{nm}$ và $V_0 = \qty{0.54}{V}$ trong ánh sáng $\qty{435.8}{nm}$. Tìm hệ số góc của đường thẳng $V_0$ theo $\nu$, giá trị của $h$ mà nó cho với $e = \const{e}$, và công thoát. Vì sao giá trị của $h$ khác giá trị chính xác hơn một phần trăm, khi mỗi $V_0$ được cho tới $\qty{0.01}{V}$?
:::

::: exercise exr:pho-entropy-count (Một khí photon) {level=2 kind=derivation}
Ánh sáng $\qty{500}{nm}$ có năng lượng toàn phần $\qty{1e-15}{J}$ chiếm đầy một hộp. Theo @eq:pho-entropy, nó xử sự như bao nhiêu lượng tử độc lập? Tìm thêm độ thay đổi entropy của nó khi nó được đặt vào một nửa thể tích. Chỉ ra xác suất $(\mathcal{V}/\mathcal{V}_0)^n$ đến từ đâu với $n$ phân tử độc lập.
:::

::: exercise exr:pho-two-photon (Hai photon cho một electron) {level=3 kind=context}
Một laser xung $\qty{800}{nm}$ chiếu vào kali, $\phi = \qty{2.30}{eV}$. Theo @law:pho-einstein, không electron nào được phép rời đi. Với các xung ngắn và mạnh, các electron vẫn rời đi. Giải thích vì sao, tìm động năng lớn nhất mà chúng có thể có, và cho biết điều kiện nào của định luật không còn đúng. Dòng điện phải phụ thuộc thế nào vào cường độ của ánh sáng?
:::

## Phép đo $h/e$ của Millikan

::: exercise exr:pho-table-two (Các cặp vạch của Millikan) {level=2 kind=data}
Bảng II của Millikan cho chín hệ số góc theo đơn vị $10^{-15}\ \mathrm{V/Hz}$, mỗi hệ số góc từ hai vạch đo trong cùng một ngày. Chúng là 4,11; 4,14; 4,10; 4,12; 4,24; 3,98; 4,04; 4,24 và 4,21 (tệp `table2.csv` của bộ số liệu `millikan1916`). Tìm giá trị trung bình, độ lệch chuẩn của chúng và sai số chuẩn của giá trị trung bình. Giá trị trung bình có phù hợp với hệ số góc $(4{,}171 \pm 0{,}057) \times 10^{-15}\ \mathrm{V/Hz}$ của @xp:pho-millikan không?
:::

::: exercise exr:pho-collector (Công thoát nào?) {level=2 kind=computation}
Một ống có cực phát bằng xesi và cực thu bằng một kim loại chưa biết. Dòng điện ngừng tại điện thế của cực phát $P_\mathrm{s} = \qty{-1.34}{V}$ trong ánh sáng $\qty{404.7}{nm}$ và $P_\mathrm{s} = \qty{-2.13}{V}$ trong ánh sáng $\qty{546.1}{nm}$. Tìm $h$ từ hai điểm, và công thoát mà đường thẳng cho. Xesi có $\phi = \qty{2.14}{eV}$. Công thoát của đường thẳng là công thoát của kim loại nào, và hiệu điện thế tiếp xúc bằng bao nhiêu?
:::

::: exercise exr:pho-end-series (Điểm dòng điện ngừng) {level=2 kind=derivation}
Đặt $x = 1 - \varepsilon$ vào $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding) và khai triển theo các luỹ thừa của $\varepsilon$ tới $\varepsilon^4$, với chuỗi của $\ln(1 - \varepsilon)$ (math3:N1, Chương 16). So sánh chuỗi với giá trị chính xác tại $\varepsilon = 0{,}1$ và $0{,}3$. Vì sao một đồ thị của $\sqrt{I}$ theo điện thế kết thúc trên một đường thẳng?
:::

::: exercise exr:pho-drop-line (Bỏ đi một vạch) {level=2 kind=data}
Làm khớp năm điểm cắt trục của @xp:pho-millikan khi không có vạch 4047, vạch có phần dư lớn nhất. Tìm hệ số góc, sai số chuẩn của nó và $h$. Hệ số góc có thay đổi nhiều hơn độ bất định của nó không? Vì sao sai số chuẩn nhỏ hơn sai số chuẩn của phép khớp với cả sáu vạch?
:::

## Photon: đếm ánh sáng

::: exercise exr:pho-radio (Các photon của một đài phát thanh) {level=1 kind=computation}
Một đài phát thanh phát ra $\qty{100}{kW}$ tại $\qty{100}{MHz}$. Tìm năng lượng của một photon tính bằng jun và bằng electronvôn, và số photon mỗi giây. Vì sao một máy thu thanh không cho thấy từng photon riêng lẻ?
:::

::: exercise exr:pho-sail (Một cánh buồm ánh sáng Mặt Trời) {level=2 kind=computation}
Một cánh buồm hình vuông $\qty{100}{m}$ nhân $\qty{100}{m}$ có khối lượng $\qty{100}{kg}$ hướng về phía Mặt Trời ở khoảng cách của Trái Đất. Nó phản xạ toàn bộ ánh sáng thẳng trở lại. Với $\qty{1366}{W/m^2}$, tìm lực tác dụng lên cánh buồm và gia tốc của nó. Chứng tỏ rằng cùng lực đó suy ra được từ thông lượng photon của @ex:pho-sun-photons và động lượng của mỗi photon.
:::

::: exercise exr:pho-pmt-pulse (Xung của một ống nhân quang điện) {level=1 kind=computation}
Một ống nhân quang điện có 8 đinốt với $\delta = 5$. Tìm hệ số khuếch đại của nó, điện tích của xung do một photon, và độ cao của xung trên $\qty{50}{\ohm}$ nếu nó kéo dài $\qty{4}{ns}$. $\delta$ phải lớn bao nhiêu để có hệ số khuếch đại $10^7$ với 12 đinốt?
:::

::: exercise exr:pho-faint-star (Đếm một ngôi sao mờ) {level=3 kind=estimation}
Một kính thiên văn đưa $\qty{1e-16}{W}$ ánh sáng $\qty{500}{nm}$ từ một ngôi sao tới một ống nhân quang điện. Ống này có hiệu suất lượng tử 0,25 và 100 số đếm tối mỗi giây. Các số đếm tuân theo phân bố Poisson, và tốc độ đếm tối được biết chính xác. Bạn phải đếm trong bao lâu để đo tốc độ đếm của ngôi sao tới 1 phần trăm? Việc đó sẽ mất bao lâu nếu không có số đếm tối?
:::

## Tế bào quang điện, pin mặt trời và mắt

::: exercise exr:pho-other-gaps (Gali asenua và germani) {level=2 kind=data}
Gali asenua có $E_\mathrm{g} = \qty{1.42}{eV}$ và germani có $E_\mathrm{g} = \qty{0.67}{eV}$. Bảng của `solar-am0` cho, phía trên mỗi vùng cấm, $2{,}435 \times 10^{21}$ và $5{,}031 \times 10^{21}$ photon trên mỗi mét vuông và mỗi giây. Tìm bước sóng ngưỡng, dòng điện lớn nhất trên mỗi xentimét vuông và hiệu suất tối hậu của mỗi chất trong ánh sáng Mặt Trời phía trên khí quyển, $\qty{1366}{W/m^2}$. So sánh với silic trong @ex:pho-silicon-limit, và cho biết vì sao germani, với nhiều photon nhất, có hiệu suất nhỏ nhất trong ba chất.
:::

::: exercise exr:pho-grain (Nhiễu hạt trong một bức ảnh thiếu sáng) {level=1 kind=computation}
Một điểm ảnh có hiệu suất lượng tử 0,6 nhận trung bình 250 photon trong một lần phơi sáng. Tìm số electron trung bình và độ phân tán của chúng tính theo phần trăm. Điểm ảnh phải nhận trung bình bao nhiêu photon để có độ phân tán 1 phần trăm?
:::

::: exercise exr:pho-seeing-width (Độ rộng của đường cong xác suất thấy) {level=3 kind=computation}
Với @eq:pho-seeing với $n = 1$ và $n = 6$, tìm các số trung bình $a$ tại đó $P_n = 0{,}2$, $0{,}6$ và $0{,}8$, bằng cách thử các giá trị. Tìm tỉ số của $a$ tại 0,8 và $a$ tại 0,2 với mỗi $n$. Tỉ số này là độ rộng của đường cong trên một trục lôgarit. Giải thích vì sao nó không phụ thuộc vào tỉ lệ các photon mà mắt hấp thụ. Giải thích thêm vì sao Hecht, Shlaer và Pirenne có thể tìm $n$ mà không biết tỉ lệ đó.
:::

## Thí nghiệm: Hằng số Planck từ các đèn LED

::: exercise exr:pho-led-two (Hai đèn LED) {level=1 kind=data}
Từ bản ghi mẫu của @lab:pho-led-planck, tìm $h$ chỉ từ các đèn LED đỏ và tím, với các điện áp mở và các bước sóng đỉnh của chúng. Nó cách giá trị chính xác bao xa?
:::

::: exercise exr:pho-led-three-ma (Điện áp mở tại ba miliampe) {level=2 kind=data}
Tìm điện áp mở của đèn LED tím của bản ghi mẫu tại $\qty{3}{mA}$. Dùng hai số đọc ở hai bên, như với đèn LED đỏ trong @lab:pho-led-planck. Nó sai khác giá trị tại $\qty{1}{mA}$ bao nhiêu? So sánh với sự thay đổi mà @eq:pho-led-model cho, với $n = 3$, $R_\mathrm{s} = \qty{12}{\ohm}$ và $k_\mathrm{B}T/e = \qty{25.69}{mV}$.
:::
