---
title: Tóm tắt
source: content/A1-astronomy/08-hr-diagram/summary.md
source_hash: "8636e949"
translator: agent:m1ch12
reviewed_by: ""
---

- Chỉ số màu. Hiệu của hai cấp sao, $B - V = m_B - m_V$, đo tỉ số thông lượng trong một dải lam và một dải vàng lục (@eq:hrd-colour-index). Nó không phụ thuộc khoảng cách, nhưng bụi làm một ngôi sao trông đỏ hơn. Một sao nóng hơn có $B - V$ nhỏ hơn: 1,42 ở $\qty{3850}{K}$, 0,65 với Mặt Trời và 0 ở $\qty{9700}{K}$ (@fig:hrd-colour-temperature). Gaia dùng chỉ số màu riêng $G_\mathrm{BP} - G_\mathrm{RP}$.
- Một nhiệt kế. Một công thức khớp hiệu chuẩn trên các sao đổi $B - V$ thành $T_\mathrm{eff}$ tới vài phần trăm (@eq:hrd-ballesteros, @ex:hrd-colour-temperature): $B - V = 0{,}0$ cho khoảng $\qty{10000}{K}$ và $B - V = 1{,}5$ cho khoảng $\qty{3800}{K}$. $B - V$ không dùng được cho các sao nóng nhất, vì cả hai dải của chúng nằm xa đỉnh của đường cong Planck.
- Toàn bộ ánh sáng. Cấp sao toàn phần đếm ánh sáng ở mọi bước sóng, với $M_\mathrm{bol} = 4{,}74$ cho Mặt Trời (@eq:hrd-bol-luminosity). Hiệu chỉnh toàn phần nối nó với dải $V$, $M_\mathrm{bol} = M_V + BC_V$ (@eq:hrd-bc). Nó gần 0 ở 6000 đến $\qty{8000}{K}$, và lớn, âm với các sao nóng và lạnh (@fig:hrd-bc). Betelgeuse phát ra khoảng $10^5 L_\odot$ (@ex:hrd-betelgeuse-luminosity).
- Loại quang phổ. Các loại Harvard O, B, A, F, G, K và M xếp các sao theo vạch phổ, từ nóng nhất đến lạnh nhất (@fig:hrd-class-spectra). Mỗi loại chia thành mười bậc nhỏ từ 0 đến 9, và Mặt Trời là G2.
- Vì sao các vạch thay đổi. Một vạch cần các nguyên tử ở đúng mức ion hoá và đúng mức năng lượng. Thừa số Boltzmann $e^{-\Delta E/k_\mathrm{B} T}$ lấp đầy các mức trên khi chất khí nóng lên, và phương trình Saha ion hoá các nguyên tử khi nó nóng thêm (@fig:hrd-line-strength, @ex:hrd-hydrogen-share). Vì vậy các vạch Balmer đạt cực đại ở loại A, heli ion hoá ở O, heli trung hoà ở B và canxi ion hoá ở F đến G. Các sao có thành phần khá giống nhau, phần lớn là hiđrô.
- Lớp độ trưng. Ở cùng một loại quang phổ, một sao khổng lồ có chất khí loãng hơn và vạch hẹp hơn một sao lùn. Các lớp I đến V của Morgan, Keenan và Kellman đọc kích thước một ngôi sao từ các vạch của nó. Mặt Trời là G2 V và Betelgeuse là M2 Ib (@fig:hrd-luminosity-classes).
- Biểu đồ HR. Độ trưng theo nhiệt độ, với nhiệt độ tăng về bên trái (@fig:hrd-russell, @fig:hrd-gaia-100pc). Trong vòng $\qty{100}{pc}$, khoảng 94 phần trăm các sao nằm trên dãy chính. Khoảng 5 đến 6 phần trăm là sao lùn trắng ở phía dưới bên trái, và dưới 1 phần trăm là sao khổng lồ ở phía trên bên phải. Các sao gần Mặt Trời phần lớn là sao lùn M lạnh; các sao sáng trên bầu trời phần lớn là những sao hiếm, có độ trưng lớn, nhìn từ xa.
- Bán kính. Từ $L = 4\pi R^2 \sigma T_\mathrm{eff}^4$, $R/R_\odot = \sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ (@eq:hrd-radius). Các sao cùng bán kính nằm trên một đường thẳng hệ số góc 4 trong đồ thị $\log L$ theo $\log T_\mathrm{eff}$ (@fig:hrd-radius-lines). Betelgeuse có khoảng $800\,R_\odot$, cỡ $\qty{3.8}{au}$ (@ex:hrd-betelgeuse-radius), và Sirius B có $0{,}0081\,R_\odot$, nhỏ hơn Trái Đất một chút (@ex:hrd-sirius-b-radius, @fig:hrd-to-scale).
- Cân các ngôi sao. Khối lượng chỉ lộ ra qua lực hấp dẫn, nên ta cân các ngôi sao trong các sao đôi. Hai sao quay quanh khối tâm của chúng, sao nặng hơn trên elip nhỏ hơn (@eq:hrd-orbit-ratio), và định luật thứ ba cho tổng khối lượng (@eq:hrd-third-law). Sirius A có $2{,}06\,M_\odot$ và Sirius B, một sao lùn trắng, có $1{,}02\,M_\odot$ (@ex:hrd-sirius-mass).
- Sao đôi quang phổ và sao đôi che khuất. Hai đường cong vận tốc cho tỉ số khối lượng, $K_2/K_1$, và tổng khối lượng nhân với $\sin^3 i$ (@eq:hrd-sb-mass, @fig:hrd-velocity-curves). Một lần che khuất cho thấy $i$ gần $\qty{90}{°}$, và thời gian của các lần giảm sáng cho hai bán kính (@eq:hrd-eclipse-radii, @fig:hrd-light-curve). Torres và cộng sự liệt kê 190 ngôi sao được cân theo cách này tới khoảng 1 phần trăm.
- Khối lượng và độ trưng. Trên dãy chính $L/L_\odot = (M/M_\odot)^a$ (@eq:hrd-mass-luminosity). Các sao trong danh sách cho $a = 3{,}86$ (@fig:hrd-mass-luminosity), với hệ số góc giảm từ khoảng 4,2 cho các sao nhẹ xuống 3,2 cho các sao nặng. Dãy chính là một dãy khối lượng, từ $0{,}08\,M_\odot$ đến khoảng $150\,M_\odot$ (@fig:hrd-ms-mass).
- Thời gian sống. Nhiên liệu tỉ lệ với $M$ và được tiêu với tốc độ $L$, nên $t_\mathrm{MS} \propto M^{-2{,}5}$, khoảng mười tỉ năm với Mặt Trời (@eq:hrd-lifetime, @fig:hrd-lifetime). Một ngôi sao $2\,M_\odot$ sống 1,8 tỉ năm, và một ngôi sao $0{,}5\,M_\odot$ sống 57 tỉ năm, lâu hơn tuổi của Vũ trụ (@ex:hrd-lifetimes).
- Cụm sao. Các sao của một cụm có chung một tuổi và một khoảng cách. Dãy chính của cụm kết thúc ở điểm rẽ, nơi các sao có thời gian sống bằng tuổi của cụm đang rời khỏi nó (@eq:hrd-turn-off-mass, @fig:hrd-clusters). Điểm rẽ của M67 cho tuổi khoảng 3,4 tỉ năm (@ex:hrd-cluster-age).
- Một biểu đồ HR từ Gaia. Cấp sao tuyệt đối là $M_G = G + 5 \log_{10} \varpi - 10$ khi $\varpi$ tính bằng mas, với sai số $\sigma_{M_G} = 2{,}17\,\sigma_\varpi/\varpi$ (@eq:hrd-gaia-mg, @eq:hrd-gaia-error, @ex:hrd-gaia-star). Bài thực hành lấy 2,21 phần trăm ngẫu nhiên của các ngôi sao trong $\qty{100}{pc}$ và giữ các sao có $\sigma_\varpi/\varpi < 0{,}1$. Còn lại 7765 sao: 6523 sao trên dãy chính, 1218 sao dưới đường của các sao lùn trắng và 24 sao khổng lồ (@fig:hrd-lab-diagram). Ở màu của Mặt Trời, dãy chính trải ra khoảng 0,47 mag về mỗi phía, lớn hơn nhiều so với sai số, và cụm Hyades tạo thành một dải hẹp hơn (@fig:hrd-lab-hyades). Một phép cắt lỏng để các nguồn mờ bị hỏng lấp khoảng trống phía trên các sao lùn trắng, còn một phép cắt chặt làm mất các sao lùn trắng mờ.

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| chỉ số màu | $B - V$ | $m_B - m_V$ | mag |
| độ trưng từ cấp sao toàn phần | $L/L_\odot$ | $10^{-0.4\,(M_\mathrm{bol} - 4.74)}$ | 1 |
| hiệu chỉnh toàn phần | $BC_V$ | $M_\mathrm{bol} - M_V$ | mag |
| thừa số Boltzmann của một mức | | $e^{-\Delta E / k_\mathrm{B} T}$ | 1 |
| bán kính từ độ trưng và nhiệt độ | $R/R_\odot$ | $\sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ | 1 |
| tổng khối lượng của một sao đôi thị giác | $(m_1 + m_2)/M_\odot$ | $(a/\qty{1}{au})^3/(P/\qty{1}{yr})^2$ | 1 |
| tỉ số khối lượng | $m_1/m_2$ | $K_2/K_1$ | 1 |
| khối lượng của một sao đôi quang phổ | $(m_1 + m_2) \sin^3 i$ | $P\,(K_1 + K_2)^3/(2\pi G)$ | kg |
| bán kính từ một lần che khuất | $R_\mathrm{L}$, $R_\mathrm{S}$ | $(v/4)\,(t_{14} \pm t_{23})$ | m |
| hệ thức khối lượng - độ trưng | $L/L_\odot$ | $(M/M_\odot)^a$ | 1 |
| thời gian sống trên dãy chính | $t_\mathrm{MS}$ | $\qty{1.0e10}{yr} \times (M/M_\odot)^{-2{,}5}$ | yr |
| khối lượng tại điểm rẽ | $M_\mathrm{to}/M_\odot$ | $(t/\qty{1.0e10}{yr})^{-0{,}4}$ | 1 |
| cấp sao tuyệt đối từ Gaia, $\varpi$ tính bằng mas | $M_G$ | $G + 5 \log_{10} \varpi - 10$ | mag |
| sai số của nó do thị sai | $\sigma_{M_G}$ | $(5/\ln 10)\,\sigma_\varpi/\varpi$ | mag |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B$, $V$ | cấp sao của một ngôi sao trong các dải $B$ và $V$ | @sec:hrd-colour-temperature |
| $B - V$ | chỉ số màu của một ngôi sao trong các dải $B$ và $V$ | @sec:hrd-colour-temperature |
| $G_\mathrm{BP} - G_\mathrm{RP}$ | chỉ số màu của một ngôi sao trong dải lam và dải đỏ của Gaia | @sec:hrd-colour-temperature |
| $M_G$ | cấp sao tuyệt đối của một ngôi sao trong dải $G$ của Gaia | @sec:hrd-colour-temperature |
| $M_\mathrm{bol}$ | cấp sao tuyệt đối toàn phần, của ánh sáng ở mọi bước sóng | @sec:hrd-colour-temperature |
| $BC_V$ | hiệu chỉnh toàn phần của dải $V$ | @sec:hrd-colour-temperature |
| $A_V$ | độ tắt sáng do bụi trong dải $V$, tính bằng cấp sao | @sec:hrd-colour-temperature |
| $\Delta E$ | năng lượng của một mức so với trạng thái cơ bản | @sec:hrd-spectral-classes |
| $T_\odot$ | nhiệt độ hiệu dụng của Mặt Trời | @sec:hrd-the-diagram |
| $m_1$, $m_2$ | khối lượng của hai sao trong một sao đôi | @sec:hrd-binary-masses |
| $a_1$, $a_2$ | bán trục lớn của quỹ đạo của hai sao quanh khối tâm của chúng | @sec:hrd-binary-masses |
| $a$ | bán trục lớn của quỹ đạo của một sao quanh sao kia | @sec:hrd-binary-masses |
| $P$ | chu kì của một sao đôi | @sec:hrd-binary-masses |
| $i$ | độ nghiêng của một quỹ đạo so với mặt phẳng bầu trời | @sec:hrd-binary-masses |
| $K_1$, $K_2$ | biên độ vận tốc xuyên tâm của hai sao trong một sao đôi | @sec:hrd-binary-masses |
| $R_\mathrm{L}$, $R_\mathrm{S}$ | bán kính của sao lớn hơn và sao nhỏ hơn trong một sao đôi che khuất | @sec:hrd-binary-masses |
| $t_{14}$, $t_{23}$ | thời gian từ lần tiếp xúc thứ nhất đến thứ tư và từ lần thứ hai đến thứ ba của một lần che khuất | @sec:hrd-binary-masses |
| $M$ | khối lượng của một ngôi sao | @sec:hrd-mass-luminosity |
| $a$ | số mũ của hệ thức khối lượng - độ trưng | @sec:hrd-mass-luminosity |
| $t_\mathrm{MS}$ | thời gian sống trên dãy chính của một ngôi sao | @sec:hrd-lifetimes |
| $M_\mathrm{to}$ | khối lượng của các sao tại điểm rẽ của một cụm | @sec:hrd-lifetimes |
| $\sigma_{M_G}$ | sai số của $M_G$ do sai số của thị sai | @sec:hrd-gaia-lab |
