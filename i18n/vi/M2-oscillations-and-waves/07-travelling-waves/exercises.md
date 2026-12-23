---
title: Bài tập
source: content/M2-oscillations-and-waves/07-travelling-waves/exercises.md
source_hash: "626dfbe4"
translator: agent:m1ch10
reviewed_by: ""
---

::: exercise exr:trw-wire {level=1 kind=computation}
Một sợi dây kim loại có $\mu = \qty{5.0}{g/m}$ được kéo với $F_\mathrm{T} = \qty{80}{N}$. Một đầu được rung lên xuống ở \qty{200}{Hz} với biên độ \qty{2.0}{mm}, và sợi dây dài đến mức không có sóng nào quay lại. (a) Tìm tốc độ truyền sóng, mật độ năng lượng dài trung bình và công suất trung bình. (b) Tìm trở kháng của sợi dây, và tìm lại công suất trung bình từ $\tfrac12 Z\omega^2A^2$.
:::

::: exercise exr:trw-triangle {level=2 kind=derivation}
Một xung trên một sợi dây có dạng một tam giác. Sợi dây đi lên theo một đường thẳng một độ cao $h$ trên chiều dài $\ell$, và đi xuống theo một đường thẳng trên chiều dài $\ell$ tiếp theo. Xung chuyển động với tốc độ $v$. (a) Chứng tỏ rằng năng lượng của xung là $2F_\mathrm{T}h^2/\ell$. (b) Tìm nó với $h = \qty{1.0}{cm}$, $\ell = \qty{10}{cm}$ và $F_\mathrm{T} = \qty{50}{N}$, và cho biết bao nhiêu trong đó là động năng. (c) Một xung thứ hai có cùng độ cao và rộng bằng một nửa. Nó có năng lượng nhiều hơn hay ít hơn? Giải thích bằng các độ dốc.
:::

::: exercise exr:trw-find-mu {level=1 kind=computation}
Một xung trên một sợi dây \qty{2.0}{g/m} tới một nút nơi một sợi dây thứ hai bắt đầu, với cùng lực căng. Xung phản xạ bị lộn ngược, và độ cao của nó bằng 0,20 lần độ cao của xung tới. (a) Tìm tỉ số $Z_2/Z_1$ và mật độ khối lượng dài của sợi dây thứ hai. (b) Tìm độ cao của xung truyền qua, tính theo phần của xung tới, và kiểm tra rằng năng lượng được bảo toàn.
:::

::: exercise exr:trw-slinky {level=1 kind=computation}
Trong @fig:trw-opening lò xo mềm có mật độ khối lượng dài bằng 16 lần của sợi thừng, và hai vật chịu cùng một lực căng. (a) Tìm các tỉ số $v_2/v_1$ và $Z_2/Z_1$. (b) Tìm $\mathcal{R}$ và $\mathcal{T}$, và so sánh chúng với các độ cao trong hình. (c) Tìm các phần năng lượng quay lại dọc theo sợi thừng và đi tiếp vào lò xo. (d) Chiều dài của xung trên lò xo so với chiều dài của xung tới thế nào?
:::

::: exercise exr:trw-bead {level=3 kind=derivation}
Một hạt nhỏ khối lượng $m$ được gắn chặt vào một sợi dây dài tại $x = 0$. Sợi dây có trở kháng $Z$ ở cả hai phía của hạt. Một sóng điều hòa $\operatorname{Re}(\tilde{w}_\mathrm{i}\,e^{i\omega t})$ của vận tốc đi tới từ bên trái. (a) Chứng tỏ rằng hạt thay đổi điều kiện thứ hai của @der:trw-join thành $Z(w_\mathrm{i} - w_\mathrm{r}) - Zw_\mathrm{t} = m\,\mathrm{d}w_\mathrm{t}/\mathrm{d}t$. (b) Tìm các hệ số phức $\mathcal{T} = 2Z/(2Z + i\omega m)$ và $\mathcal{R} = \mathcal{T} - 1$. (c) Chứng tỏ rằng $|\mathcal{R}|^2 = \omega^2m^2/(4Z^2 + \omega^2m^2)$, và cho biết những tần số nào đi qua hạt và những tần số nào bị nó phản xạ. (d) Với $Z = \qty{0.10}{kg/s}$ và $m = \qty{1.0}{g}$, tìm tần số mà tại đó một nửa năng lượng quay lại.
:::

::: exercise exr:trw-probe {level=2 kind=context}
Gốm của một đầu dò siêu âm có trở kháng trên một đơn vị diện tích $\rho v = \qty{3.4e7}{kg/(m^2 s)}$, và mô mềm có \qty{1.63e6}{kg/(m^2 s)} (@ex:trw-ultrasound). Coi gel giống như mô. (a) Tìm phần công suất đi từ gốm vào mô khi không có lớp. (b) Tìm trở kháng trên một đơn vị diện tích của một lớp một phần tư bước sóng, theo @eq:trw-quarter. (c) Vật liệu của lớp có tốc độ âm thanh \qty{2500}{m/s}. Tìm độ dày của lớp cho \qty{5.0}{MHz}. (d) Tìm trở kháng $(Z_1Z_3^2)^{1/3}$ mà @sec:trw-matching nêu cho các xung ngắn, và cho biết vì sao một xung ngắn cần một lớp có tác dụng trên một dải tần số.
:::

::: exercise exr:trw-local-energy {level=3 kind=derivation}
Đặt $u = \tfrac12\mu(\partial y/\partial t)^2 + \tfrac12 F_\mathrm{T}(\partial y/\partial x)^2$ và $P = -F_\mathrm{T}(\partial y/\partial x)(\partial y/\partial t)$, với mọi chuyển động của sợi dây, không chỉ với một sóng chạy. (a) Dùng phương trình sóng @eq:weq-string để chứng tỏ rằng
$$ \frac{\partial u}{\partial t} + \frac{\partial P}{\partial x} = 0 . $$
(b) Lấy tích phân hệ thức này từ $x = a$ tới $x = b$, và nói bằng lời kết quả có nghĩa gì đối với năng lượng của sợi dây giữa $a$ và $b$. (c) Với một sợi dây có hai đầu cố định, chứng tỏ rằng tổng năng lượng của nó không đổi.
:::

::: exercise exr:trw-underwater {level=1 kind=context}
Một người hét lên bên một hồ nước yên tĩnh, và một người bơi dưới nước gần như không nghe thấy gì. Không khí có $\rho v = \qty{412}{kg/(m^2 s)}$ và nước có \qty{1.48e6}{kg/(m^2 s)}. (a) Tìm phần công suất của âm thanh đi vào nước theo phương vuông góc với mặt nước. (b) Mức của một âm thanh tính bằng đêxiben là $10\log_{10}$ của tỉ số của hai công suất. Âm thanh trong nước dưới mặt nước yếu hơn trong không khí trên mặt nước bao nhiêu đêxiben, với cùng một diện tích?
:::

::: exercise exr:trw-power-history {level=1 kind=data}
Một sóng điều hòa chuyển động dọc theo một sợi thừng dài \qty{0.10}{kg/m} với lực căng \qty{40}{N}. Một cảm biến đo công suất đi qua một điểm của sợi thừng, và @fig:trw-exr-power cho thấy công suất đó trong nửa giây. (a) Đọc chu kì của công suất trên đồ thị. Tần số của sóng là bao nhiêu? (b) Đọc công suất lớn nhất, và tìm công suất trung bình. (c) Tìm biên độ của sóng. (d) Tìm mật độ năng lượng dài trung bình của sợi thừng.
:::

::: figure fig:trw-exr-power {fig=m2-07-exr-power width=0.8}
Công suất mà một sóng điều hòa mang qua một điểm của sợi thừng, theo thời gian. Lưới giúp bạn đọc đồ thị.
:::

::: exercise exr:trw-sketch-join {level=1 kind=computation}
Trong @fig:trw-exr-sketch một xung tam giác chuyển động sang phải dọc theo một sợi dây nhẹ, về phía chỗ nối với một sợi dây có mật độ khối lượng dài gấp 9 lần, với cùng lực căng. (a) Tìm $\mathcal{R}$ và $\mathcal{T}$. (b) Vẽ sợi dây tại thời điểm mà tâm của xung tới sẽ ở $x = \qty{0.60}{m}$ nếu sợi dây nhẹ kéo dài tiếp. Cho biết độ cao, độ rộng và vị trí của mỗi xung. (c) Dùng năng lượng của một xung tam giác từ @exr:trw-triangle để kiểm tra rằng hai xung ở (b) mang năng lượng của xung tới.
:::

::: figure fig:trw-exr-sketch {fig=m2-07-exr-sketch width=1}
Một xung tam giác trên một sợi dây nhẹ tại $t = 0$, chuyển động về phía chỗ nối với một sợi dây nặng tại $x = 0$. Mỗi ô của lưới rộng \qty{0.10}{m} và cao \qty{1}{cm}.
:::

::: exercise exr:trw-middle {level=2 kind=computation}
Một sợi dây nhẹ dài có một đoạn dây nặng, dài $L = \qty{0.50}{m}$ và có mật độ khối lượng dài gấp 9 lần, ở giữa (@fig:trw-exr-middle). Toàn bộ sợi dây có một lực căng, và sóng chuyển động với tốc độ \qty{30}{m/s} trên sợi dây nhẹ. Một xung ngắn cao \qty{3.0}{cm} đi tới từ bên trái. (a) Tìm độ cao của xung quay lại từ chỗ nối thứ nhất và của xung đi vào đoạn nặng. (b) Theo xung trong đoạn nặng tới chỗ nối thứ hai và trở lại chỗ nối thứ nhất. Tìm độ cao của xung đi ra về bên phải và của xung thứ hai đi ra về bên trái. (c) Xung thứ hai đi ra về bên trái sau xung thứ nhất bao lâu, và trên sợi dây nhẹ chúng cách nhau bao xa? (d) Tìm phần năng lượng mà mỗi xung trong ba xung ở (a) và (b) mang đi, và phần vẫn còn trong đoạn nặng.
:::

::: figure fig:trw-exr-middle {fig=m2-07-exr-middle width=1}
Một sợi dây nhẹ có một đoạn nặng dài $L$ ở giữa, và một xung đi tới từ bên trái.
:::

::: exercise exr:trw-speaker {level=1 kind=computation}
Một nguồn nhỏ phát âm thanh đều theo mọi hướng với công suất \qty{0.10}{W}. Coi không khí không làm mất năng lượng. (a) Dùng @fig:trw-exr-sphere để giải thích vì sao cường độ giảm theo $1/r^2$ với khoảng cách $r$ tới nguồn. (b) Tìm cường độ tại \qty{1.0}{m} và tại \qty{3.0}{m}. (c) Lỗ tai có diện tích \qty{0.50}{cm^2}. Tìm công suất đi vào tai tại \qty{3.0}{m}. (d) Các con tàu xưa có ống truyền tiếng giữa buồng lái và buồng máy. Vì sao âm thanh trong một ống dài có diện tích mặt cắt không đổi không yếu đi theo $1/r^2$?
:::

::: figure fig:trw-exr-sphere {fig=m2-07-exr-sphere width=0.6}
Một nguồn nhỏ ở tâm của hai mặt cầu bán kính $r$ và $2r$. Các đường thẳng từ nguồn đánh dấu cùng một phần của âm thanh trên mỗi mặt cầu.
:::

::: exercise exr:trw-whip {level=2 kind=context}
Một cái roi thon dần dọc theo chiều dài \qty{2.0}{m} của nó, từ \qty{0.10}{kg/m} ở cán tới \qty{0.0010}{kg/m} ở ngọn (@fig:trw-exr-whip). Coi lực căng bằng \qty{50}{N} dọc theo cả cái roi, và sự thay đổi chậm đến mức không có sóng nào quay lại. (a) Tìm tốc độ truyền sóng và trở kháng ở cán và ở ngọn. (b) Một sóng mang cùng một công suất qua mỗi điểm. Chứng tỏ rằng biên độ của nó tăng theo $Z^{-1/2}$, và tìm tỉ số giữa biên độ của nó ở ngọn và ở cán. (c) Tay đưa cán với vận tốc \qty{20}{m/s} theo phương ngang qua roi. Tìm vận tốc của ngọn theo phương ngang qua roi. Tỉ số nào của các mật độ khối lượng dài sẽ làm ngọn nhanh bằng âm thanh, \qty{343}{m/s}? (d) Một xung từ tay kéo dài \qty{0.05}{s}. Tìm chiều dài của nó ở cán và ở ngọn, và cho biết mô hình thay đổi chậm không còn đúng ở đâu.
:::

::: figure fig:trw-exr-whip {fig=m2-07-exr-whip width=1}
(a) Một cái roi và một xung chuyển động dọc theo nó về phía ngọn. (b) Mật độ khối lượng dài của roi theo khoảng cách tới cán, trên thang logarit.
:::

::: exercise exr:trw-ring-mass {level=3 kind=derivation}
Một sợi dây có trở kháng $Z$ kết thúc ở một vòng khối lượng $m$ trượt dọc theo một cột nhẵn, như trong @fig:trw-exr-ring. Sợi dây nằm dọc theo $x < 0$, và vòng ở $x = 0$. (a) Chứng tỏ rằng chuyển động của vòng tuân theo $m\,\mathrm{d}^2y/\mathrm{d}t^2 = -F_\mathrm{T}\,\partial y/\partial x$ tại $x = 0$. (b) Một sóng điều hòa $\operatorname{Re}(a\,e^{i(\omega t - kx)})$ đi tới từ bên trái, và sóng phản xạ là $\operatorname{Re}(b\,e^{i(\omega t + kx)})$. Chứng tỏ rằng $\mathcal{R} = b/a = (Z - i\omega m)/(Z + i\omega m)$, và $|\mathcal{R}| = 1$. (c) Vòng làm gì ở tần số thấp và ở tần số cao? So sánh với đầu tự do và đầu cố định. (d) Với $Z = \qty{0.20}{kg/s}$ và $m = \qty{2.0}{g}$, tìm tần số tại đó $\mathcal{R} = -i$.
:::

::: figure fig:trw-exr-ring {fig=m2-07-exr-ring width=0.6}
Một sợi dây kết thúc ở một vòng khối lượng $m$ trên một cột nhẵn. Lực căng kéo vòng dọc theo sợi dây.
:::

::: exercise exr:trw-lab-thin {level=2 kind=data}
Dùng các số đọc mô phỏng của @lab:trw-rope-join, hoặc số đọc của bạn. Trong lần đo thứ năm, một xung đi từ dây nhẹ, \qty{0.0200}{kg/m}, vào dây mảnh, \qty{0.0100}{kg/m}. Các độ cao trung bình là $h_\mathrm{i} = \qty{41.0}{mm}$, $h_\mathrm{r} = \qty{6.8}{mm}$ và $h_\mathrm{t} = \qty{46.1}{mm}$. (a) Tìm $\mathcal{R}$ và $\mathcal{T}$ đo được, và các giá trị dự đoán từ cân nhà bếp. (b) Tìm $\mathcal{T} - \mathcal{R}$, và so sánh nó với bốn lần đo của bài thực hành. (c) Dùng @eq:trw-lab-ratio để tìm $Z_2/Z_1$ và mật độ khối lượng dài của dây mảnh. So sánh nó với cân nhà bếp. (d) Tìm $\mathcal{R}^2 + (Z_2/Z_1)\,\mathcal{T}^2$ với các giá trị đo được, và giải thích kết quả.
:::

::: exercise exr:trw-pulse-points {level=2 kind=computation}
@fig:trw-exr-pulse cho thấy một xung trên một sợi thừng \qty{0.050}{kg/m} với lực căng \qty{20}{N}, tại một thời điểm. Xung chuyển động sang phải. Hai đường thẳng tiếp xúc với sợi dây tại các điểm $P_1$ và $P_3$, và $P_2$ là đỉnh. (a) Đọc độ dốc của sợi dây tại ba điểm. (b) Tìm vận tốc của sợi thừng tại mỗi điểm, và cho biết nó đi lên hay đi xuống. (c) Tìm mật độ năng lượng dài và công suất tại mỗi điểm. (d) Kiểm tra các công suất bằng $P = Zw^2$.
:::

::: figure fig:trw-exr-pulse {fig=m2-07-exr-pulse width=1}
Một xung trên một sợi thừng tại một thời điểm, với các đường thẳng tiếp xúc với nó tại $P_1$ và $P_3$. Mỗi ô của lưới rộng \qty{0.10}{m} và cao \qty{1}{cm}.
:::
