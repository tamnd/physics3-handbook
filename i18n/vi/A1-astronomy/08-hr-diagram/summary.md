---
title: Tóm tắt
source: content/A1-astronomy/08-hr-diagram/summary.md
source_hash: "6c982232"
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

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| chỉ số màu | $B - V$ | $m_B - m_V$ | mag |
| độ trưng từ cấp sao toàn phần | $L/L_\odot$ | $10^{-0.4\,(M_\mathrm{bol} - 4.74)}$ | 1 |
| hiệu chỉnh toàn phần | $BC_V$ | $M_\mathrm{bol} - M_V$ | mag |
| thừa số Boltzmann của một mức | | $e^{-\Delta E / k_\mathrm{B} T}$ | 1 |
| bán kính từ độ trưng và nhiệt độ | $R/R_\odot$ | $\sqrt{L/L_\odot}\,(T_\odot/T_\mathrm{eff})^2$ | 1 |

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $B$, $V$ | cấp sao của một ngôi sao trong các dải $B$ và $V$ | @sec:hrd-colour-temperature |
| $B - V$ | chỉ số màu của một ngôi sao trong các dải $B$ và $V$ | @sec:hrd-colour-temperature |
| $G_\mathrm{BP} - G_\mathrm{RP}$ | chỉ số màu của một ngôi sao trong dải lam và dải đỏ của Gaia | @sec:hrd-colour-temperature |
| $M_G$ | cấp sao tuyệt đối của một ngôi sao trong dải $G$ của Gaia | @sec:hrd-colour-temperature |
| $M_\mathrm{bol}$ | cấp sao tuyệt đối toàn phần, của ánh sáng ở mọi bước sóng | @sec:hrd-colour-temperature |
| $BC_V$ | hiệu chỉnh toàn phần của dải $V$ | @sec:hrd-colour-temperature |
| $A_V$ | độ mờ đi do bụi trong dải $V$, tính bằng cấp sao | @sec:hrd-colour-temperature |
| $\Delta E$ | năng lượng của một mức so với trạng thái cơ bản | @sec:hrd-spectral-classes |
| $T_\odot$ | nhiệt độ hiệu dụng của Mặt Trời | @sec:hrd-the-diagram |
