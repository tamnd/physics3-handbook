---
title: Tóm tắt
source: content/Q1-modern-physics/08-bohr-model/summary.md
source_hash: "9cb845de"
translator: agent
reviewed_by: ""
---

- Các vạch của hiđrô. Các vạch trên $\qty{200}{nm}$ được đo trong không khí, còn các vạch dưới mức ấy được đo trong chân không; với $n_\mathrm{air} = 1{,}00028$, hai bước sóng khác nhau ở chữ số thứ tư. Quy tắc cho các vạch dùng số sóng $\tilde{\nu} = 1/\lambda_\mathrm{vac} = \nu/c$ (@eq:bhr-wave-number). 83 vạch của @xp:bhr-lines tuân theo công thức Rydberg $\tilde{\nu} = R_\mathrm{H}(1/m^2 - 1/n^2)$ (@law:bhr-rydberg). Chỉ một vạch, H-alpha, cho $R_\mathrm{H} = \qty{1.096791e7}{m^{-1}}$, và với hằng số này các vạch Balmer khác tính ra lệch không quá 9 phần triệu. Các vạch có cùng $m$ hợp thành một dãy: Lyman trong vùng tử ngoại, Balmer trong vùng nhìn thấy, Paschen, Brackett và Pfund trong vùng hồng ngoại. Mỗi dãy dồn về một giới hạn ở $m^2/R_\mathrm{H}$. Mỗi vạch là hiệu của hai số hạng (@eq:bhr-ritz), nên H-beta trừ H-alpha cho Paschen-alpha ở $\qty{1875.15}{nm}$ trong không khí, còn NIST đo được $\qty{1875.13(10)}{nm}$.
- Mẫu nguyên tử Bohr. Một electron chạy trên đường tròn nhờ lực Coulomb chỉ bức xạ khi nó nhảy giữa các trạng thái dừng, là những trạng thái có mômen động lượng $n\hbar$ (@law:bhr-postulates). Các quỹ đạo có bán kính $r_n = n^2a_0$, với bán kính Bohr $a_0 = \const[4]{a_0}$, và tốc độ $v_n = v_1/n$, với $v_1 = c/137{,}04$ (@eq:bhr-radius, @eq:bhr-speed). Các mức năng lượng là $E_n = \qty{-13.606}{eV}/n^2$ (@thm:bhr-levels), và mỗi bước nhảy cho một photon với $h\nu = E_i - E_f$. Đó là công thức Rydberg với một hằng số tạo từ $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ và $c$. Mẫu cho H-alpha ở $\qty{656.11}{nm}$, ngắn hơn vạch thật 5 phần $10^4$. Hiđrô lạnh ở trạng thái cơ bản, nên nó chỉ hấp thụ các vạch Lyman. Khi $n$ lớn, ánh sáng của bước nhảy từ $n$ xuống $n - 1$ có tần số gần bằng tần số quỹ đạo $f_n$ (@eq:bhr-orbit-frequency), đúng như vật lí cổ điển chờ đợi. Kính thiên văn vô tuyến thấy những bước nhảy như thế gần $n = 110$.
- Hằng số Rydberg. Hằng số trong công thức Bohr là $R_\infty = m_\mathrm{e}e^4/(8\varepsilon_0^2h^3c)$ (@eq:bhr-rinf), với $hcR_\infty = \qty{13.605693}{eV}$. Nó lớn hơn $R_\mathrm{H}$ của H-alpha 5,30 phần $10^4$, gần bằng $m_\mathrm{e}/m_\mathrm{p}$. CODATA tính $m_\mathrm{e}$ và $\varepsilon_0$ từ $R_\infty$ và $\alpha$, nên khi ấy công thức chỉ trả lại giá trị đầu vào. Phép thử năm 1913, với các hằng số độc lập, khớp tới 6 phần trăm. $R_\infty$ được biết tới $1{,}1 \times 10^{-12}$, chủ yếu nhờ tần số 1S-2S (@eq:bhr-1s2s). Kích thước của proton làm dịch các mức, nên các vạch phải xác định $R_\infty$ và $r_\mathrm{p}$ cùng lúc. Sau khi hiđrô muon cho $r_\mathrm{p} = \qty{0.84184(67)}{fm}$, CODATA 2018 hạ $R_\infty$ đi $3{,}2 \times 10^{-11}$, gấp 5,4 lần độ bất định cũ (@fig:bhr-rydberg-history).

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
