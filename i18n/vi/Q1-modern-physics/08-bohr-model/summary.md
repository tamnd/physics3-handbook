---
title: Tóm tắt
source: content/Q1-modern-physics/08-bohr-model/summary.md
source_hash: "96dfc731"
translator: agent
reviewed_by: ""
---

- Các vạch của hiđrô. Các vạch trên $\qty{200}{nm}$ được đo trong không khí, còn các vạch dưới mức ấy được đo trong chân không; với $n_\mathrm{air} = 1{,}00028$, hai bước sóng khác nhau ở chữ số thứ tư. Quy tắc cho các vạch dùng số sóng $\tilde{\nu} = 1/\lambda_\mathrm{vac} = \nu/c$ (@eq:bhr-wave-number). 83 vạch của @xp:bhr-lines tuân theo công thức Rydberg $\tilde{\nu} = R_\mathrm{H}(1/m^2 - 1/n^2)$ (@law:bhr-rydberg). Chỉ một vạch, H-alpha, cho $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$, và với hằng số này các vạch Balmer khác tính ra lệch không quá 9 phần triệu. Các vạch có cùng $m$ hợp thành một dãy: Lyman trong vùng tử ngoại, Balmer trong vùng nhìn thấy, Paschen, Brackett và Pfund trong vùng hồng ngoại. Mỗi dãy dồn về một giới hạn ở $m^2/R_\mathrm{H}$. Mỗi vạch là hiệu của hai số hạng (@eq:bhr-ritz), nên H-beta trừ H-alpha cho Paschen-alpha ở $\qty{1875.15}{nm}$ trong không khí, còn NIST đo được $\qty{1875.13(10)}{nm}$.
- Mẫu nguyên tử Bohr. Một electron chạy trên đường tròn nhờ lực Coulomb chỉ bức xạ khi nó nhảy giữa các trạng thái dừng, là những trạng thái có mômen động lượng $n\hbar$ (@law:bhr-postulates). Các quỹ đạo có bán kính $r_n = n^2a_0$, với bán kính Bohr $a_0 = \const[4]{a_0}$, và tốc độ $v_n = v_1/n$, với $v_1 = c/137{,}04$ (@eq:bhr-radius, @eq:bhr-speed). Các mức năng lượng là $E_n = \qty{-13.606}{eV}/n^2$ (@thm:bhr-levels), và mỗi bước nhảy cho một photon với $h\nu = E_i - E_f$. Đó là công thức Rydberg với một hằng số tạo từ $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ và $c$. Mẫu cho H-alpha ở $\qty{656.11}{nm}$, ngắn hơn vạch thật 5 phần $10^4$. Hiđrô lạnh ở trạng thái cơ bản, nên nó chỉ hấp thụ các vạch Lyman. Khi $n$ lớn, ánh sáng của bước nhảy từ $n$ xuống $n - 1$ có tần số gần bằng tần số quỹ đạo $f_n$ (@eq:bhr-orbit-frequency), đúng như vật lí cổ điển chờ đợi. Kính thiên văn vô tuyến thấy những bước nhảy như thế gần $n = 110$.
- Hằng số Rydberg. Hằng số trong công thức Bohr là $R_\infty = m_\mathrm{e}e^4/(8\varepsilon_0^2h^3c)$ (@eq:bhr-rinf), với $hcR_\infty = \qty{13.605693}{eV}$. Nó lớn hơn $R_\mathrm{H}$ của H-alpha 5,30 phần $10^4$, gần bằng $m_\mathrm{e}/m_\mathrm{p}$. CODATA tính $m_\mathrm{e}$ và $\varepsilon_0$ từ $R_\infty$ và $\alpha$, nên khi ấy công thức chỉ trả lại giá trị đầu vào. Phép thử năm 1913, với các hằng số độc lập, khớp tới 6 phần trăm. $R_\infty$ được biết tới $1{,}1 \times 10^{-12}$, chủ yếu nhờ tần số 1S-2S (@eq:bhr-1s2s). Kích thước của proton làm dịch các mức, nên các vạch phải xác định $R_\infty$ và $r_\mathrm{p}$ cùng lúc. Sau khi hiđrô muon cho $r_\mathrm{p} = \qty{0.84184(67)}{fm}$, CODATA 2018 hạ $R_\infty$ đi $3{,}2 \times 10^{-11}$, gấp 5,4 lần độ bất định cũ (@fig:bhr-rydberg-history).
- Khối lượng rút gọn và hiđrô nặng. Electron và hạt nhân cùng quay quanh khối tâm của chúng. Khi đó mẫu Bohr vẫn đúng nếu thay $m_\mathrm{e}$ bằng khối lượng rút gọn $\mu = m_\mathrm{e}M/(m_\mathrm{e} + M)$ (@eq:bhr-reduced-mass). Mỗi nguyên tử có hằng số riêng $R_M = R_\infty/(1 + m_\mathrm{e}/M)$ (@eq:bhr-rm), và $R_\mathrm{H} = \qty{1.0967758e7}{m^{-1}}$ khớp với H-alpha tới 1,4 phần $10^5$. Hạt nhân đơteri có khối lượng $3670{,}48\,m_\mathrm{e}$, nên các vạch của nó ngắn hơn $2{,}720 \times 10^{-4}$ (@eq:bhr-isotope-shift). D-alpha nằm dưới H-alpha $\qty{0.179}{nm}$. Urey tìm ra những vạch mờ này năm 1932, và chín độ dịch của ông cho hạt nhân nặng $2{,}004$ lần khối lượng proton, với sai số chuẩn 0,016 (@lab:bhr-urey). Các vạch Pickering của He⁺ tuân theo $4R_\mathrm{He}$, bằng $R_\mathrm{H}$ nhân 4,00163. Positronium có $\mu = m_\mathrm{e}/2$ và một nửa hằng số.
- Cột mốc. Với $R_\mathrm{H}$, @eq:bhr-balmer-vac cho các vạch Balmer trong chân không. NIST liệt kê chúng trong không khí chuẩn, và công thức Edlén cho chiết suất của không khí ở mỗi bước sóng (@eq:bhr-edlen), bằng $1{,}000276$ ở H-alpha. Khi đó mẫu cho $\qty{656.2883}{nm}$, $\qty{486.1380}{nm}$, $\qty{434.0510}{nm}$ và $\qty{410.1777}{nm}$, mỗi vạch khớp với NIST trong phạm vi một đơn vị của chữ số có nghĩa thứ năm (@tbl:bhr-milestone). Cả bốn đều quá dài, từ 6 đến 14 phần triệu; với H-gamma và H-delta, độ lệch gấp 6,3 và 7,2 lần độ bất định. Cấu trúc tinh tế, cỡ $\alpha^2$, tách mỗi vạch thành các thành phần nằm sát nhau. Tâm của các vạch chồng này khớp với các vạch đo được trong phạm vi 1,5 lần độ bất định (@fig:bhr-milestone).
- Các ion giống hiđrô và giới hạn của mẫu. Với một electron và hạt nhân có điện tích $Ze$, bán kính giảm theo $1/Z$ và năng lượng tăng theo $Z^2$ (@eq:bhr-ions). Năng lượng ion hoá của He⁺ và Li²⁺ tính ra thấp hơn 4,5 và 10,4 phần $10^5$, một tỉ lệ tăng theo $Z^2$. Tốc độ trên quỹ đạo thứ nhất là $Z\alpha c$, với hằng số cấu trúc tinh tế $\alpha = e^2/(4\pi\varepsilon_0\hbar c) \approx 1/137{,}036$ (@eq:bhr-alpha). Vì thế thuyết tương đối quan trọng với các hạt nhân nặng. Mẫu giải thích định luật Moseley và tia X của hiđrô muon. Nó thất bại với heli, khi vòng hai electron liên kết mạnh hơn thực tế 5,5 phần trăm, và với mômen động lượng của trạng thái cơ bản. Mối nối của nó với vật lí cổ điển ở $n$ lớn, tức nguyên lí tương ứng, đã dẫn đường cho bước sang cơ học lượng tử.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $n_\mathrm{air}$ | chiết suất của không khí | @sec:bhr-hydrogen-lines |
| $\lambda_\mathrm{vac}$ | bước sóng trong chân không | @sec:bhr-hydrogen-lines |
| $\tilde{\nu}$ | số sóng, $1/\lambda_\mathrm{vac}$ | @sec:bhr-hydrogen-lines |
| $R_\mathrm{H}$ | hằng số Rydberg của hiđrô, lấy từ các vạch | @sec:bhr-hydrogen-lines |
| $m$ | số nguyên của mức dưới của một vạch | @sec:bhr-hydrogen-lines |
| $n$ | số nguyên của một mức, số lượng tử chính | @sec:bhr-hydrogen-lines |
| $T_n$ | số hạng của mức $n$, một số sóng | @sec:bhr-hydrogen-lines |
| $L$ | mômen động lượng của electron | @sec:bhr-bohr-model |
| $r_n$ | bán kính của quỹ đạo $n$ | @sec:bhr-bohr-model |
| $v_n$ | tốc độ trên quỹ đạo $n$ | @sec:bhr-bohr-model |
| $a_0$ | bán kính Bohr | @sec:bhr-bohr-model |
| $E_n$ | năng lượng của mức $n$ | @sec:bhr-bohr-model |
| $E_i$, $E_f$ | năng lượng của trạng thái đầu và trạng thái cuối của một bước nhảy | @sec:bhr-bohr-model |
| $n_i$, $n_f$ | số nguyên của mức đầu và mức cuối của một bước nhảy | @sec:bhr-bohr-model |
| $K$ | động năng của electron | @sec:bhr-bohr-model |
| $U$ | thế năng của electron và proton | @sec:bhr-bohr-model |
| $f_n$ | tần số quỹ đạo của quỹ đạo $n$ | @sec:bhr-bohr-model |
| $R_\infty$ | hằng số Rydberg | @sec:bhr-rydberg-constant |
| $\alpha$ | hằng số cấu trúc tinh tế | @sec:bhr-rydberg-constant |
| $r_\mathrm{p}$ | bán kính điện tích của proton | @sec:bhr-rydberg-constant |
| $\nu_\mathrm{1S\text{-}2S}$ | tần số của vạch 1S-2S | @sec:bhr-rydberg-constant |
| $\mu$ | khối lượng rút gọn | @sec:bhr-reduced-mass |
| $M$ | khối lượng của hạt nhân | @sec:bhr-reduced-mass |
| $R_M$ | hằng số Rydberg của nguyên tử có hạt nhân khối lượng $M$ | @sec:bhr-reduced-mass |
| $m_\mathrm{d}$ | khối lượng của đơteron | @sec:bhr-reduced-mass |
| $R_\mathrm{D}$ | hằng số Rydberg của đơteri | @sec:bhr-reduced-mass |
| $\lambda_\mathrm{H}$, $\lambda_\mathrm{D}$ | bước sóng của cùng một vạch của hiđrô và của đơteri | @sec:bhr-reduced-mass |
| $R_\mathrm{He}$ | hằng số Rydberg của heli ion hoá | @sec:bhr-reduced-mass |
| $m_\alpha$ | khối lượng của hạt nhân heli | @sec:bhr-reduced-mass |
| $\lambda_\mathrm{air}$ | bước sóng trong không khí | @sec:bhr-milestone |
| $\sigma$ | số sóng trong chân không tính bằng micrômét nghịch đảo, trong công thức Edlén | @sec:bhr-milestone |
| $Z$ | số điện tích của hạt nhân | @sec:bhr-limits |
