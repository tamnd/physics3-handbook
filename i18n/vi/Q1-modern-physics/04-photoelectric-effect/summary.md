---
title: Tóm tắt
source: content/Q1-modern-physics/04-photoelectric-effect/summary.md
source_hash: "398bf9c2"
translator: agent
reviewed_by: ""
---

- Các thí nghiệm cho thấy gì. Ánh sáng giải phóng electron khỏi kim loại: hiện tượng quang điện. Trong tế bào quang điện, một nguồn đặt điện thế $V$ của anốt so với catốt. Dòng điện ngừng tại $V = -V_0$, trong đó $V_0$ là hiệu điện thế hãm. Động năng lớn nhất của các electron là $K_\mathrm{max} = eV_0$ (@eq:pho-kmax). Dòng điện ngừng tại $\qty{-0.76}{V}$ nghĩa là các electron có năng lượng tới $\qty{1.22e-19}{J}$ và tốc độ tới $\qty{5.2e5}{m/s}$. Dòng bão hoà $\qty{2.0}{\micro A}$ nghĩa là $1{,}25 \times 10^{13}$ electron mỗi giây. Xét một mô hình với các điện cực phẳng, các năng lượng phân bố đều và các hướng của định luật Lambert. Mô hình cho $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding), đường cong này gặp trục mà không có góc gãy, nên $V_0$ là số đọc khó nhất. Kim loại sạch trong chân không cho năm kết quả. Dòng bão hoà tỉ lệ với công suất, và $V_0$ không phụ thuộc vào công suất. Nhưng $V_0$ tăng tuyến tính theo tần số, với cùng một hệ số góc cho mọi kim loại. Dưới tần số ngưỡng $\nu_0$ không có electron nào rời đi, và trên ngưỡng chúng rời đi mà không có độ trễ đo được (@sec:pho-observations).
- Vì sao sóng thất bại. Nếu sóng chia đều năng lượng cho các nguyên tử của bề mặt, một electron sẽ phải chờ $t = \phi/(Ia)$ (@eq:pho-delay). Với kali, với $a = \qty{1.78e-19}{m^2}$ cho mỗi nguyên tử, thời gian này là $\qty{2.07}{s}$ ở $\qty{1}{W/m^2}$ và khoảng 24 ngày ở $\qty{1e-6}{W/m^2}$. Nhưng năm 1928 Lawrence và Beams thấy các electron rời đi chưa đến $\qty{3e-9}{s}$ sau khi ánh sáng tới. Sóng cho một electron tự do năng lượng trung bình $\bar{K} = e^2I/(2c\varepsilon_0m_\mathrm{e}\omega^2)$ (@eq:pho-shaken), bằng $\qty{1.5e-18}{eV}$ trong ánh sáng tím $\qty{1}{W/m^2}$. Năng lượng này tăng theo cường độ và giảm theo tần số, ngược với các phép đo. Cộng hưởng sẽ cho một đỉnh, và sự kích hoạt của Lenard không cho hệ số góc. Vậy đến năm 1905 lí thuyết sóng không giải thích được kết quả nào trong các kết quả 2 đến 5 (@sec:pho-waves-fail).
- Phương trình Einstein. Năm 1905 Einstein dùng entropy của bức xạ trong vùng của định luật Wien. Ông thấy rằng ánh sáng xử sự như một khí gồm các lượng tử độc lập, ngày nay gọi là photon. Photon có năng lượng $E = h\nu = hc/\lambda$ (@eq:pho-photon-energy), với $hc = \qty{1239.84}{eV.nm}$: ánh sáng nhìn thấy mang $\qty{1.63}{eV}$ đến $\qty{3.26}{eV}$ cho mỗi photon. Một photon trao toàn bộ năng lượng cho một electron, electron này tiêu tốn ít nhất công thoát $\phi$ để rời đi. Vậy $K_\mathrm{max} = h\nu - \phi$ (@eq:pho-einstein), và ngưỡng là $\nu_0 = \phi/h$, $\lambda_0 = hc/\phi$ (@eq:pho-threshold). Natri, $\phi = \qty{2.75}{eV}$, trong ánh sáng $\qty{400}{nm}$ cho $V_0 = \qty{0.35}{V}$. Xesi, $\phi = \qty{2.14}{eV}$, có $\lambda_0 = \qty{579}{nm}$. Các kim loại kiềm có công thoát nằm trong dải nhìn thấy, phần lớn các kim loại khác có $\qty{4}{eV}$ đến $\qty{6}{eV}$. Hiệu điện thế hãm là một đường thẳng theo $\nu$ với hệ số góc $h/e = \qty{4.1356677e-15}{V.s}$, như nhau với mọi kim loại (@thm:pho-line). Phương trình đúng với bốn điều kiện (@sec:pho-einstein-equation). Bề mặt sạch và ở trong chân không, và mỗi electron nhận một photon. Kim loại có $k_\mathrm{B}T$ nhỏ so với $h\nu - \phi$, và $V_0$ đã được hiệu chỉnh hiệu điện thế tiếp xúc.
- Phép đo của Millikan. Millikan cắt các bề mặt mới của các kim loại kiềm trong chân không. Với natri, ông đo điểm dòng điện ngừng cho sáu vạch của thuỷ ngân [@millikan1916]. Hai kim loại tiếp xúc nhau có điện thế khác nhau một lượng bằng hiệu điện thế tiếp xúc $V_\mathrm{c} = (\phi_\mathrm{C} - \phi_\mathrm{E})/e$ (@eq:pho-contact). Vậy dòng điện ngừng tại $P_\mathrm{s} = (h\nu - \phi_\mathrm{C})/e$, với công thoát của cực thu (@eq:pho-millikan-line). Gần điểm ngừng, dòng điện tăng như bình phương của khoảng cách tới điểm đó (@eq:pho-end). Vậy đường thẳng của $\sqrt{D}$ theo $P$ cho các điểm cắt trục, từ $\qty{-2.029}{V}$ đến $\qty{+0.595}{V}$. Đường thẳng bình phương tối thiểu (@eq:pho-lsq, @eq:pho-lsq-errors) có hệ số góc $(4{,}171 \pm 0{,}057) \times 10^{-15}\ \mathrm{V/Hz}$, và $h = (6{,}683 \pm 0{,}091) \times 10^{-34}\ \mathrm{J\,s}$, cách giá trị chính xác 0,63 sai số chuẩn (@xp:pho-millikan). Giá trị $6{,}569 \times 10^{-34}\ \mathrm{J\,s}$ của chính Millikan thấp chủ yếu vì giá trị $e$ của ông thấp 0,61 phần trăm. Với hiệu điện thế tiếp xúc $\qty{2.51}{V}$, ngưỡng của natri là $(4{,}38 \pm 0{,}06) \times 10^{14}\ \mathrm{Hz}$. Độ bất định này cần đến hiệp phương sai của tung độ gốc và hệ số góc. Nếu không có hiệp phương sai, độ bất định lớn gấp đôi giá trị đúng (@sec:pho-millikan).
- Photon. Chùm sáng có công suất $P$ mang $\dot{N} = P\lambda/(hc)$ photon mỗi giây (@eq:pho-flux). Con số này là $2{,}68 \times 10^{15}$ với bút laser $\qty{1}{mW}$ tại $\qty{532}{nm}$. Trong ánh sáng Mặt Trời phía trên khí quyển, nó là $6{,}53 \times 10^{17}$ trên mỗi xentimét vuông, với năng lượng trung bình $\qty{1.30}{eV}$. Photon có động lượng $p = h/\lambda$ (@eq:pho-momentum). Ống nhân quang điện biến một photon thành một xung gồm $G = \delta^n$ electron (@eq:pho-pmt-gain), khoảng $10^6$. Hiệu suất lượng tử của nó tốt nhất là 20 đến 30 phần trăm. Các vân của Taylor năm 1909 vẫn sắc nét trong ánh sáng có ít hơn nhiều so với một photon mỗi lúc. Sóng cho xác suất của photon tại mỗi chỗ, và photon cho sự kiện. Lewis đặt tên cho photon năm 1926 (@sec:pho-photons).
- Tế bào quang điện, pin mặt trời và mắt. Trong chất bán dẫn, photon có $h\nu \geq E_\mathrm{g}$ nâng một electron qua vùng cấm, nên ngưỡng là $\lambda_\mathrm{g} = hc/E_\mathrm{g}$ (@eq:pho-gap-threshold), $\qty{1107}{nm}$ với silic. Pin mặt trời mất các photon dưới vùng cấm và phần năng lượng vượt quá $E_\mathrm{g}$ của mỗi photon. Hiệu suất tối hậu $\eta_\mathrm{u} = E_\mathrm{g}\dot{N}(h\nu \geq E_\mathrm{g})/P$ (@eq:pho-ultimate) là 0,436 với silic trong ánh sáng Mặt Trời phía trên khí quyển, với nhiều nhất $\qty{53.2}{mA/cm^2}$. Số đếm của một điểm ảnh máy ảnh phân tán một lượng $\sqrt{\bar{N}}$, nhiễu lượng tử (nhiễu bắn). Năm 1942 Hecht, Shlaer và Pirenne đo ngưỡng của thị giác. Một chớp sáng gồm 54 đến 148 photon tới giác mạc, 5 đến 14 photon bị hấp thụ, được thấy sáu lần trong mười lần. Hình dạng của đường cong xác suất thấy, @eq:pho-seeing, cho 5 đến 7 photon (@sec:pho-applications).
- Thí nghiệm. Đèn LED cho một photon với một electron, với $eV_\mathrm{on} \approx h\nu$ (@eq:pho-led), trong đó điện áp mở $V_\mathrm{on}$ là hiệu điện thế tại $\qty{1}{mA}$. Bản ghi mẫu mô phỏng, không phải phép đo, của sáu đèn LED trên một bo mạch vi điều khiển cho $h = (7{,}47 \pm 0{,}55) \times 10^{-34}\ \mathrm{J\,s}$, cao 13 phần trăm. Đó là vì độ chênh $eV_\mathrm{on} - h\nu$ khác nhau giữa hai vật liệu của các đèn LED. Việc chọn dòng điện thay đổi kết quả vài phần trăm. Thí nghiệm kiểm tra sự tăng của năng lượng photon theo tần số tới khoảng 15 phần trăm (@lab:pho-led-planck).
- Các quan niệm sai. Ánh sáng mạnh hơn cho nhiều electron hơn, không phải electron nhanh hơn. Dưới ngưỡng không ánh sáng nào giải phóng electron, trừ quá trình hai photon của các xung mạnh. Photon bị hấp thụ trọn vẹn. Điểm dòng điện ngừng cho công thoát của cực thu. Giải Nobel của Einstein là cho định luật của hiện tượng quang điện. Đèn LED chỉ đo $h$ tới khoảng 15 phần trăm (@sec:pho-misconceptions).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $V$ | điện thế của anốt so với catốt | @sec:pho-observations |
| $I$ | dòng điện của một tế bào quang điện | @sec:pho-observations |
| $V_0$ | hiệu điện thế hãm | @sec:pho-observations |
| $K_\mathrm{max}$ | động năng lớn nhất của các quang electron | @sec:pho-observations |
| $I_\mathrm{s}$ | dòng bão hoà | @sec:pho-observations |
| $x$ | tỉ số $e\lvert V\rvert/K_\mathrm{max}$ | @sec:pho-observations |
| $\nu_0$ | tần số ngưỡng | @sec:pho-observations |
| $t$ | độ trễ mà một sóng sẽ cho | @sec:pho-waves-fail |
| $\phi$ | công thoát | @sec:pho-waves-fail |
| $I$ | cường độ của ánh sáng | @sec:pho-waves-fail |
| $a$ | diện tích bề mặt cho mỗi nguyên tử | @sec:pho-waves-fail |
| $n$ | số nguyên tử trên một đơn vị thể tích | @sec:pho-waves-fail |
| $E_0$ | biên độ của điện trường của sóng | @sec:pho-waves-fail |
| $\bar{K}$ | động năng trung bình của một electron tự do bị lắc | @sec:pho-waves-fail |
| $S$ | entropy của bức xạ | @sec:pho-einstein-equation |
| $\mathcal{V}$ | thể tích mà bức xạ chiếm | @sec:pho-einstein-equation |
| $\lambda_0$ | bước sóng ngưỡng | @sec:pho-einstein-equation |
| $\delta$ | độ sâu của một electron dưới mặt trên của biển | @sec:pho-einstein-equation |
| $P$ | điện thế của cực phát so với cực thu | @sec:pho-millikan |
| $P_\mathrm{s}$ | điện thế của cực phát tại đó dòng điện ngừng | @sec:pho-millikan |
| $V_\mathrm{c}$ | hiệu điện thế tiếp xúc | @sec:pho-millikan |
| $\phi_\mathrm{E}$ | công thoát của cực phát | @sec:pho-millikan |
| $\phi_\mathrm{C}$ | công thoát của cực thu | @sec:pho-millikan |
| $D$ | độ lệch của tĩnh điện kế | @sec:pho-millikan |
| $\varepsilon$ | khoảng cách $1 - x$ tới điểm dòng điện ngừng | @sec:pho-millikan |
| $a$ | tung độ gốc của một đường thẳng được làm khớp | @sec:pho-millikan |
| $b$ | hệ số góc của một đường thẳng được làm khớp | @sec:pho-millikan |
| $s$ | độ lệch chuẩn của các phần dư | @sec:pho-millikan |
| $\sigma_b$ | sai số chuẩn của hệ số góc | @sec:pho-millikan |
| $P$ | công suất của một chùm sáng | @sec:pho-photons |
| $\dot{N}$ | thông lượng photon | @sec:pho-photons |
| $p$ | động lượng của một photon | @sec:pho-photons |
| $G$ | hệ số khuếch đại của một ống nhân quang điện | @sec:pho-photons |
| $\delta$ | số electron ra ứng với một electron vào tại một đinốt | @sec:pho-photons |
| $E_\mathrm{g}$ | vùng cấm | @sec:pho-applications |
| $\lambda_\mathrm{g}$ | bước sóng ngưỡng của một chất bán dẫn | @sec:pho-applications |
| $\eta_\mathrm{u}$ | hiệu suất tối hậu của một pin mặt trời | @sec:pho-applications |
| $\bar{N}$ | số trung bình của photon hoặc electron trong một điểm ảnh | @sec:pho-applications |
| $a$ | số trung bình của photon bị hấp thụ từ một chớp sáng | @sec:pho-applications |
| $P_n$ | xác suất thấy với ít nhất $n$ photon | @sec:pho-applications |
| $V_\mathrm{on}$ | điện áp mở của một đèn LED | @sec:pho-led-lab |
| $V_\mathrm{b}$ | hiệu điện thế trên đèn LED | @sec:pho-led-lab |
| $V_5$ | hiệu điện thế của chân $\qty{5}{V}$ | @sec:pho-led-lab |
| $V_\mathrm{x}$ | hiệu điện thế của đèn LED mô hình tại $\qty{1}{mA}$ khi không có điện trở nối tiếp | @sec:pho-led-lab |
| $R_\mathrm{s}$ | điện trở nối tiếp của đèn LED mô hình | @sec:pho-led-lab |
