---
title: Tóm tắt
source: content/Q1-modern-physics/04-photoelectric-effect/summary.md
source_hash: "0725df46"
translator: agent
reviewed_by: ""
---

- Các thí nghiệm cho thấy gì. Ánh sáng giải phóng electron khỏi một kim loại: hiện tượng quang điện. Trong một tế bào quang điện, một nguồn đặt điện thế $V$ của anốt so với catốt, và dòng điện ngừng tại $V = -V_0$, trong đó $V_0$ là hiệu điện thế hãm. Động năng lớn nhất của các electron là $K_\mathrm{max} = eV_0$ (@eq:pho-kmax). Một dòng điện ngừng tại $\qty{-0.76}{V}$ nghĩa là các electron có năng lượng tới $\qty{1.22e-19}{J}$ và tốc độ tới $\qty{5.2e5}{m/s}$. Một dòng bão hoà $\qty{2.0}{\micro A}$ nghĩa là $1{,}25 \times 10^{13}$ electron mỗi giây. Một mô hình với các điện cực phẳng, các năng lượng phân bố đều và các hướng của định luật Lambert cho $I/I_\mathrm{s} = 1 - x + x\ln x$ (@eq:pho-retarding), đường cong này gặp trục mà không có góc gãy, nên $V_0$ là số đọc khó nhất. Năm kết quả với một kim loại sạch trong chân không: dòng bão hoà tỉ lệ với công suất; $V_0$ không phụ thuộc vào công suất; $V_0$ tăng tuyến tính theo tần số, với cùng một hệ số góc cho mọi kim loại; dưới một tần số ngưỡng $\nu_0$ không có electron nào rời đi; và chúng rời đi mà không có độ trễ đo được (@sec:pho-observations).
- Vì sao sóng thất bại. Nếu một sóng chia đều năng lượng của nó cho các nguyên tử của bề mặt, một electron sẽ phải chờ $t = \phi/(Ia)$ (@eq:pho-delay). Với kali, với $a = \qty{1.78e-19}{m^2}$ cho mỗi nguyên tử, thời gian này là $\qty{2.07}{s}$ ở $\qty{1}{W/m^2}$ và khoảng 24 ngày ở $\qty{1e-6}{W/m^2}$. Năm 1928 Lawrence và Beams thấy các electron rời đi chưa đến $\qty{3e-9}{s}$ sau khi ánh sáng tới. Một sóng cho một electron tự do năng lượng trung bình $\bar{K} = e^2I/(2c\varepsilon_0m_\mathrm{e}\omega^2)$ (@eq:pho-shaken), bằng $\qty{1.5e-18}{eV}$ trong ánh sáng tím $\qty{1}{W/m^2}$; nó tăng theo cường độ và giảm theo tần số, ngược với các phép đo. Cộng hưởng sẽ cho một đỉnh, và sự kích hoạt của Lenard không cho hệ số góc, nên đến năm 1905 lí thuyết sóng không giải thích được kết quả nào trong các kết quả 2 đến 5 (@sec:pho-waves-fail).
- Phương trình Einstein. Từ entropy của bức xạ trong vùng của định luật Wien, năm 1905 Einstein thấy rằng ánh sáng xử sự như một khí gồm các lượng tử độc lập, ngày nay là các photon. Một photon có năng lượng $E = h\nu = hc/\lambda$ (@eq:pho-photon-energy), với $hc = \qty{1239.84}{eV.nm}$: ánh sáng nhìn thấy mang $\qty{1.63}{eV}$ đến $\qty{3.26}{eV}$ cho mỗi photon. Một photon trao toàn bộ năng lượng của nó cho một electron, electron này tiêu tốn ít nhất công thoát $\phi$ để rời đi, nên $K_\mathrm{max} = h\nu - \phi$ (@eq:pho-einstein), và ngưỡng là $\nu_0 = \phi/h$, $\lambda_0 = hc/\phi$ (@eq:pho-threshold). Natri, $\phi = \qty{2.75}{eV}$, trong ánh sáng $\qty{400}{nm}$ cho $V_0 = \qty{0.35}{V}$; xesi, $\phi = \qty{2.14}{eV}$, có $\lambda_0 = \qty{579}{nm}$. Các kim loại kiềm có công thoát nằm trong dải nhìn thấy, phần lớn các kim loại khác có $\qty{4}{eV}$ đến $\qty{6}{eV}$. Hiệu điện thế hãm là một đường thẳng theo $\nu$ với hệ số góc $h/e = \qty{4.1356677e-15}{V.s}$, như nhau với mọi kim loại (@thm:pho-line). Phương trình đúng với một bề mặt sạch trong chân không, một photon cho mỗi electron, một kim loại có $k_\mathrm{B}T$ nhỏ so với $h\nu - \phi$, và một $V_0$ đã hiệu chỉnh hiệu điện thế tiếp xúc (@sec:pho-einstein-equation).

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
