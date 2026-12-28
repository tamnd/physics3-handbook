---
title: Tóm tắt
source: content/B2-energy-and-environmental-physics/02-the-earths-energy-balance/summary.md
source_hash: "cbe40204"
translator: agent
reviewed_by: ""
---

- Ánh nắng. Tổng độ rọi Mặt Trời $S_0$ là thông lượng của toàn bộ ánh sáng Mặt Trời ở 1 au, phía trên khí quyển. Từ công suất của Mặt Trời, $S_0 = L_\odot/(4\pi d^2) = \qty{1361}{W/m^2}$. Nó đổi 0,08 phần trăm qua chu kì Mặt Trời, và khoảng 3,4 phần trăm về mỗi phía theo quỹ đạo. Trái Đất nhận ánh nắng trên hình tròn của nó và chia lượng ấy trên mặt cầu, nên bức xạ mặt trời tới trung bình là $S_0/4 = \qty{340}{W/m^2}$ (@eq:ebl-quarter). Cả Trái Đất chắn $\qty{1.735e17}{W}$, gấp chín nghìn lần công suất sơ cấp của thế giới. Bức xạ mặt trời tới theo ngày ở mỗi vĩ độ và mỗi ngày được tính từ độ xích vĩ và độ dài của ngày (@eq:ebl-daily). Ngày 21 tháng 6, Bắc Cực nhận nhiều hơn xích đạo, nhưng tính cả năm, hai cực chỉ nhận khoảng 0,40 lượng của xích đạo (@sec:ebl-sunlight).
- Suất phản chiếu. Suất phản chiếu là phần ánh nắng mà một bề mặt gửi trở lại, $\alpha = F_\text{back}/F_\text{in}$ (@eq:ebl-albedo). Nó đi từ 0,05 với đại dương mở và 0,12 với rừng đến khoảng 0,8 với khối băng. Theo CERES, suất phản chiếu của Trái Đất từ năm 2001 đến năm 2022 là 0,291, nên nó hấp thụ $\qty{241.5}{W/m^2}$. Mặt đất gửi trở lại chưa tới một phần tư lượng ánh sáng đi ra. Mây gửi trở lại phần lớn phần còn lại, nhiều hơn một Trái Đất không mây $\qty{45.7}{W/m^2}$ (@sec:ebl-albedo).
- Cân bằng năng lượng. Một hành tinh ở cân bằng năng lượng phát ra dưới dạng hồng ngoại đúng công suất ánh nắng nó hấp thụ, $(S_0/4)(1-\alpha) = F_\text{out}$ (@eq:ebl-balance). Nhiệt độ phát xạ là nhiệt độ của vật đen phát ra cùng thông lượng, $T_\mathrm{e} = [S_0(1-\alpha)/(4\sigma)]^{1/4}$ (@eq:ebl-te). Với Trái Đất, nó là $\qty{255.4}{K}$, tức $-\qty{17.8}{°C}$. Cân bằng này bền. Bản ghi CERES còn lại một khoảng chênh khoảng $\qty{1.0}{W/m^2}$ (@sec:ebl-balance).
- Sự thay đổi của $T_\mathrm{e}$. Khi thông lượng hấp thụ đổi một phần $\Delta F/F$, $T_\mathrm{e}$ đổi một phần tư mức đó (@eq:ebl-sensitivity). Tăng $\qty{1}{W/m^2}$ làm $T_\mathrm{e}$ tăng $\qty{0.26}{K}$, còn suất phản chiếu tăng 0,01 làm nó giảm $\qty{0.9}{K}$.
- Các giá trị trung bình. Cân bằng quyết định trung bình của $T^4$, không quyết định trung bình của $T$, và $\bar T \le (\overline{T^4})^{1/4}$ (@eq:ebl-means). Xích đạo Mặt Trăng có trung bình $\qty{217.0}{K}$ và căn bậc bốn của trung bình $T^4$ là $\qty{290.3}{K}$. Một mô hình không có nhiệt dung cho giá trị thứ hai là $\qty{287.2}{K}$ và sai với giá trị thứ nhất. Một Trái Đất không có khí quyển, với suất phản chiếu của mặt đất, sẽ có $T_\mathrm{e} = \qty{269.2}{K}$ và nhiệt độ trung bình còn thấp hơn.
- Cân bằng theo vĩ độ. Vùng nhiệt đới hấp thụ nhiều ánh nắng hơn lượng hồng ngoại nó phát ra, còn vùng vĩ độ cao thì ngược lại. Hai đường cong cắt nhau gần $\qty{37}{°}$ Nam và $\qty{36}{°}$ Bắc. Khí quyển và đại dương mang tới $\qty{5.8}{PW}$ về phía hai cực.

| Đại lượng | Kí hiệu | Công thức | Đơn vị |
| --- | --- | --- | --- |
| tổng độ rọi Mặt Trời | $S_0$ | $L_\odot/(4\pi d^2)$ | $\mathrm{W/m^2}$ |
| bức xạ mặt trời tới trung bình | $\bar Q_\text{global}$ | $S_0/4$ | $\mathrm{W/m^2}$ |
| bức xạ mặt trời tới trên mặt nằm ngang | $Q$ | $S\cos\theta_\mathrm{z}$ | $\mathrm{W/m^2}$ |
| suất phản chiếu | $\alpha$ | $F_\text{back}/F_\text{in}$ | $1$ |
| cân bằng năng lượng | | $(S_0/4)(1-\alpha) = F_\text{out}$ | $\mathrm{W/m^2}$ |
| nhiệt độ phát xạ | $T_\mathrm{e}$ | $[S_0(1-\alpha)/(4\sigma)]^{1/4}$ | $\mathrm{K}$ |
| độ thay đổi của $T_\mathrm{e}$ | $\Delta T_\mathrm{e}$ | $T_\mathrm{e}\,\Delta F/(4F)$ | $\mathrm{K}$ |
| nhiệt độ tại điểm dưới Mặt Trời khi không có nhiệt dung | $T_\text{ss}$ | $[S_0(1-\alpha)/\sigma]^{1/4}$ | $\mathrm{K}$ |
