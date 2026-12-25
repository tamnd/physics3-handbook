---
title: Tóm tắt
source: content/Q1-modern-physics/10-space-quantization/summary.md
source_hash: "6db1d65c"
translator: agent
reviewed_by: ""
---

- Nguyên tử là những nam châm nhỏ. Electron trên quỹ đạo là một vòng dòng điện có mômen từ $\boldsymbol{\mu} = -(e/2m_\mathrm{e})\mathbf{L}$ (@eq:stg-orbital-moment). Tỉ số từ hồi chuyển $\gamma = e/(2m_\mathrm{e})$ đúng cho mọi quỹ đạo khép kín dưới lực xuyên tâm (@thm:stg-moment-orbit). Với $L = n\hbar$, các mômen là bội nguyên của magneton Bohr, $\mu_\mathrm{B} = e\hbar/(2m_\mathrm{e}) = \qty{9.274e-24}{J/T} = \qty{5.788e-5}{eV/T}$ (@eq:stg-bohr-magneton). Quỹ đạo thứ nhất của hiđrô mang dòng $\qty{1.054}{mA}$ quanh diện tích $\qty{8.80e-21}{m^2}$. Trong $\qty{1}{T}$, $\mu_\mathrm{B}B$ chỉ bằng $2{,}24 \times 10^{-3}$ lần $k_\mathrm{B}T$ ở $\qty{300}{K}$, nên từ trường hầu như không xếp hàng được các nam châm nguyên tử (@ex:stg-thermal). Từ trường làm mômen tuế sai với $\omega_\mathrm{L} = eB/(2m_\mathrm{e})$, tức $\qty{14.0}{GHz}$ trong $\qty{1}{T}$, còn $\mu_z$ không đổi (@eq:stg-larmor).
- Lực trong từ trường không đều. Một nam châm nhỏ có mômen cố định chịu lực $\mathbf{F} = \nabla(\boldsymbol{\mu}\cdot\mathbf{B})$ (@eq:stg-force), bằng không trong từ trường đều. Tuế sai làm trung bình các thành phần ngang triệt tiêu, nên $F_z = \mu_zG$ với $G = \partial B_z/\partial z$ (@eq:stg-force-z). Một lưỡi dao đối diện một rãnh cho cỡ $\qty{1000}{T/m}$. Ở đó, một nguyên tử bạc có mômen $\mu_\mathrm{B}$ chịu lực gấp 5280 lần trọng lượng của nó và dời ngang $\qty{0.078}{mm}$ trên quãng $\qty{3.5}{cm}$ khi bay với tốc độ $\qty{639}{m/s}$ (@ex:stg-force). Với các mômen hướng ngẫu nhiên, $\mu_z$ trải đều giữa $-\mu$ và $\mu$ (@der:stg-classical-band), nên chùm cổ điển cho một dải duy nhất, dày nhất ở tâm.
- Thí nghiệm Stern-Gerlach. Thành phần của $\mathbf{L}$ dọc theo từ trường nhận các giá trị $m_l\hbar$ với $m_l = -l, \ldots, l$ (@eq:stg-lz), nên $\mu_z = -m_l\mu_\mathrm{B}$ và chùm tách thành $2l + 1$ chùm (@law:stg-space-quantization). Năm 1922, một dải nguyên tử bạc dẹt từ lò ở $\qty{1323}{K}$ bay qua nam châm dài $\qty{3.5}{cm}$. Vết tách thành hai dải, giữa chúng không có nguyên tử nào, cách nhau $b = \qty{0.20}{mm}$ ở chỗ giữa (@xp:stg-1922). Hai chùm có $\mu_z = \pm\mu$ rơi cách nhau $\Delta = \mu GD^2/(2K)$ (@eq:stg-splitting). Động năng trung bình trong chùm là $2k_\mathrm{B}T$, cho $\qty{0.281}{mm}$ ở gradient $\qty{1.81}{T/mm}$. Phần dày nhất của mỗi dải chứa các nguyên tử có $K = 3k_\mathrm{B}T$. Khi đó, ở cách lưỡi dao $\qty{0.201}{mm}$, vết cho $1{,}07\,\mu_\mathrm{B}$, còn một mô hình có tính độ nhoè của khe cho $0{,}95\,\mu_\mathrm{B}$ (@ex:stg-moment-1922). Vì không biết chùm cách lưỡi dao bao xa, giá trị có thể nằm trong khoảng từ 0,73 đến $1{,}26\,\mu_\mathrm{B}$.
- Spin. Mômen từ quỹ đạo cho một số lẻ chùm, mà electron 5s của bạc có $l = 0$. Hai chùm đến từ spin của electron, $s = \tfrac12$ với $S_z = m_s\hbar$, $m_s = \pm\tfrac12$ (@eq:stg-sz), do Uhlenbeck và Goudsmit đề xuất năm 1925. Mômen từ của spin là $\mu_z = -g\,m_s\mu_\mathrm{B}$ với $g = 2{,}00231930436$ (@eq:stg-spin-moment), nên $\mu_z = \mp 1{,}00116\,\mu_\mathrm{B}$. Sự khớp năm 1922 với quỹ đạo Bohr là một sự trùng hợp, vì một nửa và thừa số 2 triệt tiêu nhau. Năm 1927, các nguyên tử hiđrô ở trạng thái cơ bản, không có mômen từ quỹ đạo, cũng tách làm hai.
- Các bộ lọc nối tiếp. Một nam châm bị chặn một chùm là một bộ lọc. Nguyên tử từ bộ lọc $+z$ đều qua được bộ lọc $+z$ thứ hai. Nam châm $x$ chia đôi chúng. Nam châm $z$ đặt sau bộ lọc $+x$ lại chia đôi chúng lần nữa, nên một phần tư số nguyên tử kết thúc ở $-z$ (@fig:stg-filters). Bộ lọc đặt nghiêng góc $\theta$ cho qua tỉ lệ $P_+ = \cos^2(\theta/2)$ (@eq:stg-tilted). Bộ lọc ở $90^\circ$ cho qua một nửa, và chỉ bộ lọc ngược chiều, ở $180^\circ$, mới chặn hết. Giá trị trung bình $\langle S_\theta \rangle = \tfrac12\hbar\cos\theta$ theo đúng phép chiếu cổ điển, nhưng mỗi nguyên tử cho $\pm\tfrac12\hbar$ (@eq:stg-mean-spin). Các bộ lọc $+z$, $+x$ và $-z$ cho qua một phần tám số nguyên tử từ lò, và không cho nguyên tử nào qua khi bỏ bộ lọc giữa (@ex:stg-zxz).
- Hiệu ứng Zeeman. Trong từ trường $B$, một mức tách thành $2l + 1$ mức con $E = E_0 + m_l\mu_\mathrm{B}B$ (@eq:stg-zeeman-levels). Mỗi bước nhảy làm $m_l$ thay đổi $0$ hoặc $\pm 1$, nên một vạch có các mức không mang mômen từ spin tách thành ba vạch. Chúng cách nhau $\Delta f = eB/(4\pi m_\mathrm{e})$, tức $\qty{14.0}{GHz}$ trong $\qty{1}{T}$ (@eq:stg-zeeman-df), hay $\Delta\lambda = eB\lambda^2/(4\pi m_\mathrm{e}c)$ (@eq:stg-zeeman-dl). Vạch $\qty{500}{nm}$ trong $\qty{0.3}{T}$ dịch đi $\qty{0.0035}{nm}$ (@ex:stg-zeeman-500). Năm 1896, các vạch natri bị mở rộng của Zeeman cho $e/m$ cỡ $\qty{1e11}{C/kg}$ ứng với một điện tích âm. Năm 1908, Hale tìm được từ 0,26 đến $\qty{0.29}{T}$ trong các vết đen. Một vạch sắt có $g_\mathrm{eff} = 2{,}5$ dịch đi $\qty{0.010}{nm}$ nghĩa là từ trường $\qty{0.22}{T}$ (@ex:stg-sunspot). Những vạch tách thành hơn ba phần, tức hiệu ứng dị thường, cần đến spin.
- Bài thực hành. Trên trục của một nam châm đĩa, từ trường giảm theo $1/z^3$ (@eq:stg-axis-field) và gradient của nó bằng $3B/z$ (@eq:stg-axis-gradient). Nam châm thứ hai chịu lực $\mu'G$, và lực đổi dấu khi lật nam châm. Bộ số liệu mô phỏng cho hệ số góc $-3{,}00 \pm 0{,}03$, $\mu = \qty{0.239}{A.m^2}$ từ từ trường, và $\mu' = (0{,}238 \pm 0{,}003)\ \mathrm{A\,m^2}$ từ đường lực theo gradient. Sai số của $k$ đi vào mọi điểm theo cùng một cách và được cộng với độ tản mạn (@lab:stg-magnet-gradient). Kết quả ứng với $1{,}86\,\mu_\mathrm{B}$ cho mỗi nguyên tử sắt, gần $2{,}2\,\mu_\mathrm{B}$ của sắt nguyên chất.
- Những quan niệm sai. Nguyên tử bạc trung hoà điện, và từ trường đều không đẩy nam châm. Spin không phải một quả cầu tự quay, vì quả cầu ấy cần tốc độ gấp 171 lần tốc độ ánh sáng. Hai vết không phải hai loại nguyên tử, bộ lọc ở $90^\circ$ cho qua một nửa, và mômen từ của bạc đến từ một electron (@sec:stg-misconceptions).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\boldsymbol{\mu}$ | mômen từ | @sec:stg-atomic-magnets |
| $\mu_z$ | thành phần của mômen từ dọc theo từ trường | @sec:stg-atomic-magnets |
| $\mathbf{L}$ | mômen động lượng quỹ đạo | @sec:stg-atomic-magnets |
| $m_\mathrm{e}$ | khối lượng electron | @sec:stg-atomic-magnets |
| $v$ | tốc độ của electron; ở @sec:stg-gradient và @sec:stg-experiment là tốc độ của nguyên tử | @sec:stg-atomic-magnets |
| $r$ | bán kính quỹ đạo | @sec:stg-atomic-magnets |
| $\gamma$ | tỉ số từ hồi chuyển | @sec:stg-atomic-magnets |
| $q$, $m$ | điện tích và khối lượng của hạt chuyển động trên quỹ đạo | @sec:stg-atomic-magnets |
| $T_\mathrm{p}$ | chu kì quỹ đạo | @sec:stg-atomic-magnets |
| $A$ | diện tích quỹ đạo | @sec:stg-atomic-magnets |
| $I$ | dòng điện của quỹ đạo | @sec:stg-atomic-magnets |
| $\mu_\mathrm{B}$ | magneton Bohr | @sec:stg-atomic-magnets |
| $n$ | số thứ tự quỹ đạo Bohr | @sec:stg-atomic-magnets |
| $v_1$, $a_0$ | tốc độ và bán kính trên quỹ đạo Bohr thứ nhất | @sec:stg-atomic-magnets |
| $\mathbf{B}$, $B$ | từ trường và độ lớn của nó | @sec:stg-atomic-magnets |
| $U$ | năng lượng của mômen từ trong từ trường | @sec:stg-atomic-magnets |
| $T$ | nhiệt độ | @sec:stg-atomic-magnets |
| $k_\mathrm{B}$ | hằng số Boltzmann | @sec:stg-atomic-magnets |
| $\boldsymbol{\tau}$ | mômen lực | @sec:stg-atomic-magnets |
| $\omega_\mathrm{L}$ | tần số góc Larmor | @sec:stg-atomic-magnets |
| $\theta$ | góc giữa mômen từ và từ trường; ở @sec:stg-filters là góc giữa trục của hai bộ lọc | @sec:stg-atomic-magnets |
| $\mathbf{F}$, $F_z$ | lực tác dụng lên mômen từ và thành phần của nó dọc theo từ trường | @sec:stg-gradient |
| $B_z$ | thành phần của từ trường theo $z$ | @sec:stg-gradient |
| $G$ | gradient từ trường $\partial B_z/\partial z$ | @sec:stg-gradient |
| $m_\mathrm{Ag}$ | khối lượng nguyên tử bạc | @sec:stg-gradient |
| $D$ | chiều dài nam châm | @sec:stg-gradient |
| $t$ | thời gian trong nam châm | @sec:stg-gradient |
| $P$ | tỉ lệ các mômen | @sec:stg-gradient |
| $l$ | số lượng tử quỹ đạo | @sec:stg-experiment |
| $m_l$ | số lượng tử từ | @sec:stg-experiment |
| $L_z$ | thành phần của mômen động lượng dọc theo từ trường | @sec:stg-experiment |
| $a$, $b$ | khe giữa hai dải và khoảng cách giữa hai đường giữa của chúng | @sec:stg-experiment |
| $K$ | động năng của nguyên tử | @sec:stg-experiment |
| $\Delta$ | khoảng cách giữa hai chùm trên tấm kính | @sec:stg-experiment |
| $\mathbf{S}$, $S_z$ | spin của electron và thành phần của nó dọc theo từ trường | @sec:stg-spin |
| $s$ | số lượng tử spin | @sec:stg-spin |
| $m_s$ | số lượng tử từ spin | @sec:stg-spin |
| $g$ | thừa số g | @sec:stg-spin |
| $\boldsymbol{\mu}_s$ | mômen từ của spin | @sec:stg-spin |
| $P_+$, $P_-$ | tỉ lệ đi vào chùm $+\theta$ và chùm $-\theta$ | @sec:stg-filters |
| $\langle S_\theta \rangle$ | thành phần trung bình của spin dọc theo trục nghiêng góc $\theta$ | @sec:stg-filters |
| $E$, $E_0$ | năng lượng của một mức con trong từ trường và của mức khi không có từ trường | @sec:stg-zeeman |
| $E_\mathrm{ph}$ | năng lượng của photon khi không có từ trường | @sec:stg-zeeman |
| $\Delta f$ | khoảng cách tần số giữa các vạch Zeeman | @sec:stg-zeeman |
| $\lambda$, $\Delta\lambda$ | bước sóng của một vạch và khoảng cách bước sóng giữa các vạch Zeeman của nó | @sec:stg-zeeman |
| $g_\mathrm{eff}$ | thừa số g hiệu dụng của một vạch phổ | @sec:stg-zeeman |
| $\mu_0$ | hằng số từ | @sec:stg-magnet-lab |
| $z$ | khoảng cách từ tâm nam châm dọc theo trục của nó | @sec:stg-magnet-lab |
| $\mu'$ | mômen từ của nam châm thứ hai trong bài thực hành | @sec:stg-magnet-lab |
| $k$ | tích $Bz^3$, như nhau ở mọi khoảng cách trên trục | @sec:stg-magnet-lab |
| $\Delta M$ | độ thay đổi số chỉ của cân | @sec:stg-magnet-lab |
