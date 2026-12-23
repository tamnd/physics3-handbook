---
title: Tóm tắt
source: content/E3-optics/05-polarization/summary.md
source_hash: "ca636bdd"
translator: agent
reviewed_by: ""
---

- Sóng phẳng truyền theo $z$ có $E_x = E_{0x}\cos(\omega t - kz)$ và $E_y = E_{0y}\cos(\omega t - kz + \delta)$. Các biên độ $E_{0x}$, $E_{0y}$ và độ lệch pha $\delta$ xác định trạng thái của sóng. Tại một điểm, đầu mút của $\mathbf{E}$ đi hết một đoạn thẳng, đường tròn hay elip trong mỗi chu kì. Với ánh sáng nhìn thấy, chu kì khoảng \qty{2}{fs}.
- Với $\delta = 0$ hoặc $180^\circ$, ánh sáng phân cực thẳng. Ánh sáng phân cực thẳng ở góc $\theta$ có tỉ lệ $\cos^2\theta$ của độ rọi năng lượng nằm trong thành phần $x$.
- Với $E_{0x} = E_{0y}$ và $\delta = \pm 90^\circ$, ánh sáng phân cực tròn. Sách này gọi tên chiều quay theo cách người nhận thấy. $\delta = +90^\circ$ quay theo chiều kim đồng hồ và là phân cực tròn phải, $\delta = -90^\circ$ là phân cực tròn trái. Tại một thời điểm, ánh sáng phân cực tròn phải nằm trên đường xoắn ốc phải. Các kĩ sư dùng tên gọi ngược lại.
- Trong trường hợp tổng quát, đầu mút đi vòng trên một elip nằm trong hình chữ nhật có các cạnh $2E_{0x}$ và $2E_{0y}$. Ánh sáng là phân cực elip phải khi $\sin\delta > 0$, và trục lớn có độ nghiêng $\tan 2\psi = 2E_{0x}E_{0y}\cos\delta/(E_{0x}^2 - E_{0y}^2)$.
- Ánh sáng không phân cực đổi trạng thái ngẫu nhiên, nhanh hơn nhiều so với mọi cảm biến theo kịp. Ánh sáng phân cực một phần có độ phân cực $P = (I_\mathrm{max} - I_\mathrm{min})/(I_\mathrm{max} + I_\mathrm{min})$. Bầu trời quang đạt $P = 0{,}66$ ở \qty{450}{nm}, cách Mặt Trời $90^\circ$.
- Kính phân cực cho qua phần của $\mathbf{E}$ dọc theo trục của kính. Tấm lí tưởng tuân theo định luật Malus, $I = I_0\cos^2\theta$, và cho qua một nửa ánh sáng không phân cực.
- Tấm thật cho qua tỉ lệ $T_1$ dọc theo trục và $T_2$ vuông góc với trục: $I = I_0(T_1\cos^2\theta + T_2\sin^2\theta)$. $T_1/T_2$ là tỉ số dập tắt. Tấm HN38 cho qua \qty{38}{\%} ánh sáng không phân cực, nên $T_1 \approx 0{,}76$, và với $T_2 = 0{,}001$ tỉ số này là 760.
- Hai tấm thật cho qua $\tfrac12 I_\mathrm{u}(T_1^2 + T_2^2)$ khi song song và $I_\mathrm{u}T_1T_2$ khi bắt chéo. Ba tấm lí tưởng ở $0^\circ$, $45^\circ$ và $90^\circ$ cho qua $I_\mathrm{u}/8$, còn ba tấm HN38 cho qua khoảng $0{,}051\,I_\mathrm{u}$.
- Điểm ảnh nematic xoắn nằm giữa hai kính phân cực bắt chéo. Khi không có điện áp, độ xoắn làm hướng phân cực quay $90^\circ$ và điểm ảnh sáng. Điện áp vài vôn làm mất độ xoắn và điểm ảnh tối đi. Ánh sáng ra khỏi LCD phân cực thẳng.
- Vectơ Jones $\mathbf{J} = (E_{0x},\ E_{0y}e^{i\delta})$ mô tả ánh sáng phân cực hoàn toàn. Ánh sáng phân cực tròn phải là $(1,\ i)/\sqrt{2}$ và ánh sáng phân cực tròn trái là $(1,\ -i)/\sqrt{2}$. Các sách viết sóng dưới dạng $e^{i(kz - \omega t)}$ dùng liên hợp phức.
- Mỗi phần tử có một ma trận Jones, $\mathbf{J}_\mathrm{out} = \mathsf{M}\,\mathbf{J}_\mathrm{in}$. Kính phân cực ở góc $\theta$ là phép chiếu $\mathsf{P}(\theta) = \mathbf{u}\,\mathbf{u}^\mathsf{T}$, và bộ quay phân cực là ma trận quay $\mathsf{R}(\alpha)$. Phần tử xoay đi góc $\theta$ có ma trận $\mathsf{R}(\theta)\,\mathsf{M}\,\mathsf{R}(-\theta)$.
- Chuỗi phần tử là tích $\mathsf{M}_3\mathsf{M}_2\mathsf{M}_1$, với phần tử đầu tiên ở bên phải. Thứ tự là quan trọng.
- Trong tinh thể đơn trục, ánh sáng có $\mathbf{E}$ vuông góc với quang trục gặp chiết suất $n_\mathrm{o}$. Khi $\mathbf{E}$ dọc theo quang trục, chiết suất là $n_\mathrm{e}$. Lưỡng chiết là $\Delta n = n_\mathrm{e} - n_\mathrm{o}$: $-0{,}1722$ với canxit và $+0{,}0091$ với thạch anh ở \qty{589.3}{nm}.
- Sóng bất thường hợp với quang trục góc $\theta$ có $1/n^2 = \cos^2\theta/n_\mathrm{o}^2 + \sin^2\theta/n_\mathrm{e}^2$. Năng lượng của sóng lệch đi góc $\rho$, với $\tan(\theta + \rho) = (n_\mathrm{o}/n_\mathrm{e})^2\tan\theta$. Trong canxit ở $45^\circ$, $\rho = 6{,}23^\circ$, nên tinh thể dày \qty{9.2}{mm} tách một chấm thành hai ảnh cách nhau \qty{1.0}{mm}.
- Ảnh o và ảnh e phân cực thẳng theo hai hướng vuông góc với nhau. Kính phân cực quay làm một ảnh mờ đi khi làm ảnh kia sáng lên.
- Bản có quang trục nằm trong mặt bản cho độ lệch pha $\Gamma = 2\pi\lvert\Delta n\rvert d/\lambda$ giữa trục chậm và trục nhanh. Khi trục nhanh theo $x$, ma trận Jones của bản có 1 và $e^{-i\Gamma}$ trên đường chéo. Thạch anh dày \qty{1.00}{mm} cho 14,29 bước sóng ở \qty{633}{nm}, và độ lệch pha một phần tư bước sóng cần bề dày \qty{17.5}{\micro m}.

- Bản một phần tư bước sóng có $\Gamma = 90^\circ$, còn bản nửa bước sóng có $\Gamma = 180^\circ$. Bản thạch anh dày \qty{17.5}{\micro m} là bản một phần tư bước sóng bậc không ở \qty{632.8}{nm}.
- Bản một phần tư bước sóng biến ánh sáng phân cực thẳng ở $45^\circ$ so với trục nhanh thành phân cực tròn. Bản cũng biến phân cực tròn trở lại thành phân cực thẳng. Các góc khác cho ánh sáng phân cực elip.
- Bản nửa bước sóng có trục nhanh ở $\theta$ biến ánh sáng phân cực thẳng ở $\alpha$ thành phân cực thẳng ở $2\theta - \alpha$. Bản cũng đổi chiều quay của ánh sáng phân cực tròn.
- Bản ở $\theta$ giữa hai kính phân cực bắt chéo cho qua $T = \sin^2 2\theta\,\sin^2(\Gamma/2)$. Trong ánh sáng trắng, mỗi màu đi qua với tỉ lệ riêng, nên tinh thể mỏng và nhựa bị ứng suất cho màu sắc. Hai kính phân cực song song cho các màu bù.
- Ánh sáng tán xạ một lần ở góc $\gamma$ so với Mặt Trời có $P = \sin^2\gamma/(1 + \cos^2\gamma)$. Trường của ánh sáng này vuông góc với mặt phẳng đi qua Mặt Trời, không khí và mắt. Bầu trời thật phân cực yếu hơn, vì một phần ánh sáng tán xạ nhiều lần.
- Ong và kiến sa mạc tìm Mặt Trời nhờ sự phân cực của bầu trời. Tôm tít thấy ánh sáng phân cực tròn nhờ một tế bào đóng vai trò bản một phần tư bước sóng. Tinh thể canxit đặt cho hai ảnh sáng bằng nhau tìm được Mặt Trời bị che khuất.
- Trong bài thực hành, điện thoại đọc ánh sáng của màn hình máy tính xách tay qua tấm phân cực quay. Các số đo mô phỏng khớp với $E_\mathrm{v} = E_\mathrm{s}\cos^2(\theta - \theta_0) + E_\mathrm{d}$, với $E_\mathrm{s} = \qty{385}{lx}$ và $E_\mathrm{d} = \qty{3.20}{lx}$. Sau khi trừ ánh sáng của căn phòng, tỉ số dập tắt khoảng 670.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $E_{0x}$, $E_{0y}$ | biên độ của thành phần $x$ và thành phần $y$ của trường | @sec:pol-states |
| $\delta$ | lượng pha mà thành phần $y$ sớm hơn thành phần $x$ | @sec:pol-states |
| $\psi$ | góc nghiêng của trục lớn của elip so với trục $x$ | @sec:pol-states |
| $P$ | độ phân cực | @sec:pol-states |
| $I_\mathrm{max}$, $I_\mathrm{min}$ | độ rọi năng lượng lớn nhất và nhỏ nhất phía sau kính phân cực quay | @sec:pol-states |
| $T_1$, $T_2$ | tỉ lệ độ rọi năng lượng mà tấm cho qua dọc theo trục và vuông góc với trục | @sec:pol-polarizers |
| $I_\mathrm{u}$ | độ rọi năng lượng của ánh sáng không phân cực | @sec:pol-polarizers |
| $\mathbf{J}$ | vectơ Jones | @sec:pol-jones |
| $\mathsf{M}$ | ma trận Jones của một phần tử | @sec:pol-jones |
| $\mathsf{P}(\theta)$ | ma trận Jones của kính phân cực lí tưởng có trục ở góc $\theta$ | @sec:pol-jones |
| $\mathbf{u}$ | vectơ đơn vị dọc theo trục của kính phân cực | @sec:pol-jones |
| $\mathsf{R}(\alpha)$ | ma trận quay, ma trận Jones của bộ quay phân cực | @sec:pol-jones |
| $n_\mathrm{o}$, $n_\mathrm{e}$ | chiết suất thường và chiết suất bất thường của tinh thể | @sec:pol-birefringence |
| $\Delta n$ | lưỡng chiết, $n_\mathrm{e} - n_\mathrm{o}$ | @sec:pol-birefringence |
| $n(\theta)$ | chiết suất của sóng bất thường hợp với quang trục góc $\theta$ | @sec:pol-birefringence |
| $\rho$ | góc lệch tia | @sec:pol-birefringence |
| $\Gamma$ | độ lệch pha của một bản | @sec:pol-birefringence |
| $\mathsf{W}(\Gamma)$ | ma trận Jones của bản có trục nhanh theo $x$ | @sec:pol-birefringence |
| $T$ | tỉ lệ mà bản đặt giữa hai kính phân cực bắt chéo cho qua | @sec:pol-wave-plates |
| $\gamma$ | góc tán xạ, từ Mặt Trời tới điểm trên bầu trời | @sec:pol-nature |
| $E_\mathrm{v}$ | độ rọi mà điện thoại đọc được | @sec:pol-malus-lab |
| $E_\mathrm{s}$ | độ rọi mà tấm phân cực cho qua dọc theo trục | @sec:pol-malus-lab |
| $E_\mathrm{d}$ | mức tối của đường khớp | @sec:pol-malus-lab |
| $E_\mathrm{r}$ | ánh sáng của căn phòng khi gập màn hình | @sec:pol-malus-lab |
| $\theta_0$ | góc mà tấm phân cực cho qua nhiều nhất | @sec:pol-malus-lab |
