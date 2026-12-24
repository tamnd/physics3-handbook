---
title: Tóm tắt
source: content/E3-optics/07-optical-interference/summary.md
source_hash: "affee6b0"
translator: agent
reviewed_by: ""
---

- Hai chùm sáng cùng tần số có trường dọc theo cùng một đường thẳng cộng lại như các biên độ phức. Độ rọi năng lượng của chúng là $I = I_1 + I_2 + 2\sqrt{I_1I_2}\cos\delta$, trong đó số hạng cuối là số hạng giao thoa. Các phasor của hai chùm cộng lại theo kiểu nối đuôi nhau.
- Độ lệch pha của hai chùm từ cùng một nguồn là $\delta = 2\pi\Delta L_\mathrm{opt}/\lambda$, suy ra từ hiệu quang lộ của chúng. Mỗi lần phản xạ làm trường đổi dấu thì thêm nửa vòng.
- Độ rọi năng lượng chạy từ $(\sqrt{I_1} - \sqrt{I_2})^2$ tới $(\sqrt{I_1} + \sqrt{I_2})^2$, và giá trị trung bình là $I_1 + I_2$. Vân tối không phá hủy ánh sáng.
- Độ rõ của vân là $\mathcal{V} = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min}) = 2\sqrt{I_1I_2}/(I_1 + I_2)$. Độ rõ bằng 1 với hai chùm bằng nhau, và vẫn bằng 0,198 khi một chùm chỉ có 1 phần trăm công suất của chùm kia.
- Pha của ánh sáng đèn nhảy ngẫu nhiên, nên hai ngọn đèn không bao giờ tạo ra vân. Vân cần một nguồn được tách làm hai, các đường đi bằng nhau với sai lệch trong phạm vi độ dài kết hợp $\ell_\mathrm{c} \approx \lambda^2/\Delta\lambda$, và các trường không vuông góc nhau. Ánh sáng trắng có $\ell_\mathrm{c} \approx \qty{1}{\micro m}$.
- Hai khe tách một sóng theo bề ngang mặt sóng, tức là chia mặt sóng. Hai khe cách nhau $d$ cho các vân cách nhau $\Delta y = \lambda L/d$ trên màn ở khoảng cách $L$: \qty{5.06}{mm} với ánh sáng đỏ \qty{632.8}{nm}, $d = \qty{0.25}{mm}$ và $L = \qty{2.0}{m}$. Với hai chùm bằng nhau, $I = 4I_1\cos^2(\pi dy/\lambda L)$.
- Che một khe làm các vân tối sáng hơn và các vân sáng tối hơn, cả hai đều về $I_1$.
- Trong ánh sáng trắng, vân trung tâm màu trắng, vài vân có màu nằm bên cạnh, rồi các màu trộn lẫn.
- Gương Lloyd làm khe và ảnh của khe hoạt động như hai khe cách nhau $2h$. Vân ở gương là vân tối, vì sự phản xạ khi tới gần như sát mặt làm trường đổi dấu.
- Young biến các độ dày lớp không khí mỏng của Newton thành bước sóng, từ \qty{676}{nm} với đỏ tận cùng tới \qty{424}{nm} với tím tận cùng. Hai đầu tận cùng của ông nằm ở chỗ mắt chỉ còn 1 hoặc 2 phần trăm độ nhạy cực đại.
- Màng mỏng tách sóng bằng cách chia biên độ. Hai lần phản xạ có hiệu quang lộ $2nd\cos\theta_\mathrm{t}$. Sự phản xạ trên vật liệu có chiết suất lớn hơn làm trường đổi dấu.
- Màng xà phòng trong không khí, hay dầu trên nước, có một lần phản xạ đổi dấu. Màng sáng ở chỗ $2nd\cos\theta_\mathrm{t} = (m + \tfrac12)\lambda$ và tối ở chỗ $2nd\cos\theta_\mathrm{t} = m\lambda$. Màng mỏng hơn bước sóng rất nhiều có màu đen, vì hai lần phản xạ trên màng triệt tiêu nhau.
- Mỗi độ dày của màng phản xạ một số bước sóng và mất những bước sóng khác, nên màng có màu: màng xà phòng dày \qty{300}{nm} trông màu lục. Trên khoảng \qty{1}{\micro m}, các màu nhạt đi.
- Nêm không khí có góc $\alpha$ cho các vân thẳng cách nhau $\lambda/(2\alpha)$, với đường tiếp xúc tối.
- Thấu kính bán kính $R$ đặt trên tấm phẳng tạo khe hở $d = r^2/(2R)$ và cho vân tròn Newton, tối ở $r_m = \sqrt{m\lambda R}$. Chính số đo của Newton cho $\lambda = \qty{572}{nm}$ và $r_{10} = \qty{3.64}{mm}$.
- Lớp một phần tư bước sóng, $d = \lambda/(4n_\mathrm{c})$, làm hai lần phản xạ triệt tiêu nhau. Lớp này phản xạ $R = [(n_\mathrm{g} - n_\mathrm{c}^2)/(n_\mathrm{g} + n_\mathrm{c}^2)]^2$, bằng không khi $n_\mathrm{c} = \sqrt{n_\mathrm{g}}$. MgF₂ dày \qty{99.75}{nm} trên N-BK7 phản xạ 1,25 phần trăm ánh sáng lục, so với 4,24 phần trăm của thủy tinh không phủ.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $I_1$, $I_2$ | độ rọi năng lượng của riêng mỗi chùm trong hai chùm | @sec:ifr-two-beams |
| $\delta$ | độ lệch pha của hai chùm | @sec:ifr-two-beams |
| $I_\mathrm{max}$, $I_\mathrm{min}$ | độ rọi năng lượng lớn nhất và nhỏ nhất của các vân | @sec:ifr-two-beams |
| $\mathcal{V}$ | độ rõ của vân | @sec:ifr-two-beams |
| $\Delta L_\mathrm{opt}$ | hiệu của hai quang lộ | @sec:ifr-two-beams |
| $\ell_\mathrm{c}$ | độ dài kết hợp | @sec:ifr-two-beams |
| $d$ | khoảng cách giữa hai khe; độ dày của màng | @sec:ifr-young |
| $L$ | khoảng cách từ các khe tới màn | @sec:ifr-young |
| $\Delta y$ | khoảng vân trên màn | @sec:ifr-young |
| $h$ | độ cao của khe phía trên gương Lloyd | @sec:ifr-young |
| $\theta_\mathrm{t}$ | góc của ánh sáng bên trong màng | @sec:ifr-films |
| $\alpha$ | góc của nêm | @sec:ifr-films |
| $R$ | độ phản xạ; trong vân tròn Newton, bán kính mặt cong của thấu kính | @sec:ifr-films |
| $r_m$ | bán kính của vân tròn Newton tối bậc $m$ | @sec:ifr-films |
| $n_\mathrm{c}$, $n_\mathrm{g}$ | chiết suất của lớp phủ và của thủy tinh bên dưới | @sec:ifr-films |
