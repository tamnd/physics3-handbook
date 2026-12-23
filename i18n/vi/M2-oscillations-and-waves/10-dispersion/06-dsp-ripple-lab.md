---
title: Thực hành
source: content/M2-oscillations-and-waves/10-dispersion/06-dsp-ripple-lab.md
source_hash: "03d6d3b7"
translator: agent:m1ch13
reviewed_by: ""
---

Chương này có hai bài thực hành. Trong bài thứ nhất, bạn tạo gợn sóng trong một khay thủy tinh bằng một cái [loa nhỏ]{.idx key="loa"} và đo tốc độ của chúng theo bước sóng. Các gợn sóng đủ ngắn để cả sức căng mặt ngoài lẫn trọng lực đều có vai trò, nên bạn thấy tốc độ nhỏ nhất của @sec:dsp-min-speed ngay trong bếp nhà mình. Bảng và các đồ thị của bài thực hành thứ nhất cho thấy số đọc mô phỏng, không phải một phép đo. Trong bài thứ hai, bạn đọc sóng lừng của một cơn bão ở xa trong số liệu phao của @sec:dsp-swell-buoy và kiểm tra xem khoảng cách phụ thuộc bao nhiêu vào cách bạn đọc đường gờ.

::: lab lab:dsp-ripples (Tốc độ của gợn sóng) {kind=home kit=kitchen}
*Mục tiêu.* Đo bước sóng $\lambda$ của gợn sóng trên mặt nước ở nhiều tần số $f$ từ $\qty{8}{Hz}$ đến $\qty{60}{Hz}$. Vẽ vận tốc pha $v_\mathrm{p} = f\lambda$ theo $\lambda$ và so sánh với hệ thức của @eq:dsp-water. Tìm sức căng mặt ngoài của nước bạn dùng và tốc độ nhỏ nhất của gợn sóng.

*Dụng cụ.* Một khay nướng bằng thủy tinh, cỡ $\qty{20}{cm}$ nhân $\qty{30}{cm}$, và một tờ giấy trắng lót dưới khay. Nước máy. Một cái loa nhỏ, đường kính 5 đến 10 cm, có bộ khuếch đại, ví dụ một chiếc trong cặp loa máy tính có nguồn, và một dây cáp nối với điện thoại. Một ứng dụng phát âm miễn phí trên điện thoại, ví dụ [phyphox]{.idx}. Một ống hút có khớp gập và một ít băng dính. Màng bọc thực phẩm. Một ngọn đèn nhỏ hoặc đèn pin của một điện thoại thứ hai, và một chồng sách hoặc một giá đỡ để giữ nó cao khoảng $\qty{1}{m}$ trên tờ giấy. Một cây thước và một thước dây. Một điện thoại có camera.

*Bố trí.* @fig:dsp-lab-setup vẽ cách bố trí.

1. Đặt khay lên tờ giấy trắng trên một mặt bàn chắc. Đổ nước vào đến độ sâu $h$ khoảng $\qty{1.5}{cm}$ và đo $h$ bằng thước.
2. Bọc loa bằng màng bọc thực phẩm để giữ khô. Đặt loa cạnh khay, màng loa hướng lên, trên chồng sách, sao cho màng loa cao hơn mặt nước vài xentimét.
3. Dán phần dài của ống hút nằm phẳng trên giữa màng loa sao cho nó vươn qua thành khay. Gập đầu ngắn xuống ở chỗ khớp, và cắt nó sao cho đầu ống nhúng $\qty{1}{mm}$ đến $\qty{2}{mm}$ vào nước ở gần một đầu khay.
4. Giữ đèn ở độ cao $H = \qty{1.0}{m}$ trên tờ giấy, ngay phía trên giữa khay, và tắt các đèn khác. Đặt thước trên giấy cạnh khay, ở chỗ camera nhìn thấy. Đo độ cao $s$ của mặt nước so với tờ giấy.

::: figure fig:dsp-lab-setup {fig=m2-10-lab-setup width=1.0}
Cách bố trí của bài thực hành, nhìn ngang. Khay, nước và ống hút được vẽ đúng tỉ lệ; đèn ở cao hơn so với hình vẽ. Mỗi đỉnh sóng tác dụng như một thấu kính yếu và tạo một vạch sáng trên giấy dưới khay.
:::

*Cách làm.*

1. Cho ứng dụng phát âm ở $\qty{20}{Hz}$ và tăng âm lượng đến khi bạn thấy các vòng gợn sóng lan ra từ đầu ống. Giữ âm lượng nhỏ: đầu ống phải luôn ở trong nước. Nếu bạn thấy hai khoảng cách vạch khác nhau, đầu ống rời khỏi nước một lần trong mỗi chu kì, nên hãy giảm âm lượng.
2. Mỗi đỉnh sóng làm lệch ánh sáng của đèn thành một vạch sáng trên giấy. Chụp một bức ảnh từ ngay phía trên, có thước trong ảnh. Trong phòng sáng, phần lớn điện thoại dùng thời gian phơi sáng gần $\qty{1}{ms}$, và gợn sóng đi được ít hơn $\qty{0.3}{mm}$ trong thời gian đó.
3. Trên ảnh, đo khoảng cách qua mười khoảng giữa các vạch sáng, dọc theo một đường đi ra từ đầu ống, bắt đầu từ chỗ cách đầu ống khoảng $\qty{3}{cm}$, như ở @fig:dsp-lab-pattern. Chia cho mười. Với các âm trầm, mười khoảng không vừa trong khay: hãy dùng số khoảng nhiều nhất mà bạn thấy được, ít nhất là bốn, và chia cho số đó.
4. Đèn là một điểm ở độ cao $H$, nên hình trên giấy lớn hơn gợn sóng theo hệ số $H/(H - s)$. Nhân mỗi khoảng cách với $(H - s)/H$ để được $\lambda$. Với $H = \qty{1.0}{m}$ và $s = \qty{2.2}{cm}$, hệ số này là $0{,}978$.
5. Làm lại với các tần số $8$, $10$, $12$, $15$, $25$, $30$, $40$, $50$ và $\qty{60}{Hz}$.

::: figure fig:dsp-lab-pattern {fig=m2-10-lab-pattern width=1.0}
Cách đọc bước sóng: hình mô phỏng các vạch sáng ở $\qty{20}{Hz}$ trên giấy, nhìn từ trên xuống, có thước bên cạnh. Hãy đếm các khoảng, không đếm các vạch, và đo từ giữa một vạch sáng đến giữa một vạch sáng khác. Hình này được tính từ số đọc mô phỏng, không phải ảnh chụp.
:::

*Xử lí số liệu.* Nước nông, nhưng không nông đối với gợn sóng. Trong $\qty{1.5}{cm}$ nước, $\tanh(kh) > 0{,}995$ với mọi bước sóng của bài thực hành, nên dạng nước sâu của @eq:dsp-water cho $\omega$ sai lệch chưa tới 0,3 phần trăm: $\omega^2 = gk + \gamma_\mathrm{s}k^3/\rho$. Chia cho $k$:
$$ \frac{\omega^2}{k} = g + \frac{\gamma_\mathrm{s}}{\rho}\,k^2. $$ {#eq:dsp-lab-line}
Vậy đồ thị $\omega^2/k$ theo $k^2$ là một đường thẳng. Tung độ gốc của nó là $g$ và hệ số góc của nó là $\gamma_\mathrm{s}/\rho$.

1. Với mỗi âm, tính $k = 2\pi/\lambda$, $v_\mathrm{p} = f\lambda$, $k^2$ và $\omega^2/k$ với $\omega = 2\pi f$.
2. Vẽ $v_\mathrm{p}$ theo $\lambda$. Vẽ dự đoán của @sec:dsp-min-speed cho nước sạch trên cùng đồ thị.
3. Khớp một đường thẳng với $\omega^2/k$ theo $k^2$ bằng phương pháp bình phương tối thiểu, dùng hàm khớp của một bảng tính. Tìm $g$ và $\gamma_\mathrm{s} = \rho \times \text{hệ số góc}$, cùng với độ bất định của chúng.
4. Từ $g$ và $\gamma_\mathrm{s}$ của bạn, tìm bước sóng có tốc độ nhỏ nhất, $\lambda_\mathrm{c} = 2\pi\sqrt{\gamma_\mathrm{s}/(\rho g)}$, và tốc độ đó, theo @eq:dsp-min-speed.

*Số đọc mô phỏng.* Bảng cho số đọc mô phỏng của mười âm, không phải một phép đo. Chúng được tính từ @eq:dsp-water cho nước sạch ở 20 °C, sâu 1,5 cm, với một sai số ngẫu nhiên 2 phần trăm cộng vào mỗi bước sóng. Hãy tự đo và dùng số liệu của chính bạn. Các bước sóng đã được hiệu chỉnh theo bước 4 của cách làm, và mỗi cột khác được tính từ bước sóng trong bảng.

| $f$ (Hz) | $\lambda$ (cm) | $v_\mathrm{p}$ (m/s) | $k$ (rad/m) | $k^2$ ($10^4\ \mathrm{rad^2/m^2}$) | $\omega^2/k$ ($\mathrm{m/s^2}$) |
| --- | --- | --- | --- | --- | --- |
| 8 | 3,09 | 0,247 | 203 | 4,13 | 12,43 |
| 10 | 2,35 | 0,235 | 267 | 7,15 | 14,77 |
| 12 | 1,91 | 0,229 | 329 | 10,82 | 17,28 |
| 15 | 1,54 | 0,231 | 408 | 16,65 | 21,77 |
| 20 | 1,21 | 0,242 | 519 | 26,96 | 30,41 |
| 25 | 0,96 | 0,240 | 654 | 42,84 | 37,70 |
| 30 | 0,85 | 0,255 | 739 | 54,64 | 48,07 |
| 40 | 0,69 | 0,276 | 911 | 82,92 | 69,37 |
| 50 | 0,58 | 0,290 | 1083 | 117,36 | 91,11 |
| 60 | 0,52 | 0,312 | 1208 | 146,0 | 117,62 |

@fig:dsp-lab-results (a) vẽ $v_\mathrm{p}$ theo $\lambda$. Tốc độ giảm từ $\qty{0.247}{m/s}$ ở $\qty{3.09}{cm}$ xuống khoảng $\qty{0.23}{m/s}$ ở gần $\qty{1.5}{cm}$ đến $\qty{1.9}{cm}$, rồi tăng lại đến $\qty{0.312}{m/s}$ ở $\qty{0.52}{cm}$. Các gợn sóng ngắn hơn hoặc dài hơn khoảng $\qty{1.7}{cm}$ đều nhanh hơn các gợn sóng ở gần $\qty{1.7}{cm}$: đó là cực tiểu.

::: figure fig:dsp-lab-results {fig=m2-10-lab-results width=1.0}
(a) Vận tốc pha của gợn sóng theo bước sóng, cho số đọc mô phỏng của mười âm, không phải một phép đo, với thanh sai số 2 phần trăm. Đường cong là dự đoán cho nước sạch ở 20 °C. Hãy tìm điểm thấp nhất của đường cong, giữa các điểm ở $\qty{12}{Hz}$ và $\qty{15}{Hz}$. (b) Cùng bộ số liệu đó dưới dạng $\omega^2/k$ theo $k^2$, với đường thẳng khớp. Tung độ gốc của đường thẳng là $g$, và hệ số góc của nó là $\gamma_\mathrm{s}/\rho$.
:::

@fig:dsp-lab-results (b) cho thấy đường thẳng. Phép khớp số đọc mô phỏng cho tung độ gốc $g = \qty{9.21(86)}{m/s^2}$ và hệ số góc $\gamma_\mathrm{s}/\rho = \qty{7.23(12)e-5}{m^3/s^2}$, nên $\gamma_\mathrm{s} = \qty{0.0722(12)}{N/m}$. Cả hai đều phù hợp với các giá trị trong mô hình, $\const{g}$ và $\qty{0.0728}{N/m}$, trong phạm vi độ bất định của chúng. Với các giá trị này, tốc độ nhỏ nhất là $\qty{0.227}{m/s}$ ở $\lambda_\mathrm{c} = \qty{1.76}{cm}$, gần với $\qty{0.231}{m/s}$ ở $\qty{1.71}{cm}$ của @ex:dsp-ripple-minimum.

Phép khớp cho hệ số góc với độ bất định dưới 2 phần trăm, nhưng cho tung độ gốc với độ bất định tới 9 phần trăm. Phần lớn gợn sóng của bài thực hành là ngắn, và với chúng số hạng $\gamma_\mathrm{s}k^2/\rho$ lớn hơn $g$ nhiều: ở $\qty{60}{Hz}$ nó lớn gấp 11 lần. Vì vậy gợn sóng đo sức căng mặt ngoài tốt và đo trọng lực kém. Chỉ các âm dưới khoảng $\qty{12}{Hz}$ cho nhiều thông tin về $g$. Một phép khớp gán cho mỗi điểm một trọng số tỉ lệ với nghịch đảo bình phương độ bất định của nó sẽ dùng các điểm này tốt hơn.

*Số liệu của bạn.* Lập bảng các âm của bạn và vẽ hai đồ thị. Nếu $\gamma_\mathrm{s}$ của bạn nhỏ hơn $\qty{0.07}{N/m}$ nhiều, mặt nước của bạn không sạch: một chút xà phòng hoặc dầu mỡ từ khay làm giảm sức căng mặt ngoài. Rửa khay bằng nước nóng không có xà phòng, tráng thật kĩ, và dùng nước mới. Nếu các điểm của các âm trầm nằm xa đường thẳng, hãy kiểm tra $h$. Ở $\qty{8}{Hz}$ trong nước sâu $\qty{0.5}{cm}$, $\tanh(kh)$ chỉ là $0{,}81$, và bước sóng ngắn hơn khoảng 12 phần trăm so với trong nước sâu.

::: safety
Dùng loa và bộ khuếch đại chạy bằng pin hoặc bằng bộ đổi nguồn điện áp thấp, và giữ mọi phích cắm và dây điện lưới xa nước. Lau ngay nước bị đổ. Khay thủy tinh nặng khi đầy nước: hãy mang nó khi còn rỗng.
:::
:::

::: lab lab:dsp-buoy-ridge (Ba cách đọc một đường gờ của sóng lừng) {kind=data data=ndbc-spectra}
*Mục tiêu.* Tìm khoảng cách đến cơn bão của @sec:dsp-swell-buoy từ số liệu của phao 46086 theo ba cách, và xem kết quả phụ thuộc bao nhiêu vào cách bạn đọc đường gờ.

*Số liệu.* Bộ số liệu `ndbc-spectra` chứa các phổ của phao 46086 từ ngày 26 đến ngày 30 tháng 11 năm 2024, cứ 30 phút một phổ, trong tệp `extract/spectra.csv` [@ndbc2026]. Mỗi hàng cho thời điểm theo giờ UTC, tần số của dải và mật độ phổ theo $\mathrm{m^2/Hz}$. Tập lệnh `fetch.py` tạo lại tệp này từ các tệp của Trung tâm Dữ liệu Phao Quốc gia Hoa Kỳ (National Data Buoy Center).

*Xử lí số liệu.* Đếm thời gian $t$ theo giờ từ 00:00 UTC ngày 26 tháng 11 năm 2024, và dùng cửa sổ từ $t = \qty{36}{h}$ đến $t = \qty{102}{h}$ của @ex:dsp-swell-buoy.

1. *Dải đỉnh.* Với mỗi phổ, lấy dải có mật độ lớn nhất trong khoảng từ $\qty{0.045}{Hz}$ đến $\qty{0.080}{Hz}$. Khớp một đường thẳng với tần số của nó theo $t$. Từ hệ số góc $\dot{f}$, tìm $D = g/(4\pi \dot{f})$, và tìm thời điểm $t_0$ mà đường thẳng đạt $f = 0$.
2. *Ba dải.* Lấy tần số trung bình của dải đỉnh và hai dải bên cạnh, với các mật độ làm trọng số, như ở @sec:dsp-swell-buoy. Khớp lại.
3. *Thời gian theo tần số.* Khớp đường thẳng kia với đường gờ của bước 2: $t$ theo $f$. Theo @eq:dsp-swell-arrival, hệ số góc của nó là $4\pi D/g$.

*Kết quả.* Dải đỉnh của bước 1 chỉ nhận năm giá trị trong cửa sổ, từ $\qty{0.0525}{Hz}$ đến $\qty{0.0725}{Hz}$, nên đường gờ của nó đi lên theo bậc. Phép khớp của nó cho $D = \qty{9800}{km}$ và $t_0 = \qty{-145}{h}$. Đường gờ của bước 2 trơn, và nó cho $D = \qty{10000}{km}$ và $t_0 = \qty{-149}{h}$, như ở @ex:dsp-swell-buoy. Phép khớp của bước 3 cho $D = \qty{9500}{km}$. Ba giá trị khác nhau 5 phần trăm, ít hơn 7 phần trăm do thay đổi cửa sổ ở @ex:dsp-swell-buoy. Cơn bão ở cách xa khoảng $\qty{10000}{km}$ dù bạn đọc đường gờ theo cách nào.

*Điều còn ngờ.* Các phép khớp của bước 2 và bước 3 dùng cùng các điểm, nhưng cho các hệ số góc khác nhau. Phép khớp bình phương tối thiểu của $f$ theo $t$ đặt toàn bộ độ phân tán vào $f$, còn phép khớp của $t$ theo $f$ đặt toàn bộ độ phân tán vào $t$. Khi các điểm phân tán quanh đường thẳng, hai hệ số góc khác nhau, và hiệu của chúng tăng theo độ phân tán. Không phép khớp nào sai. Hiệu đó là thêm một phần của độ bất định của $D$, bên cạnh cửa sổ và kích thước của cơn bão.
:::
