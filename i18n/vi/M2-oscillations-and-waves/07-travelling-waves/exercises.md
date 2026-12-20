---
title: Bài tập
source: content/M2-oscillations-and-waves/07-travelling-waves/exercises.md
source_hash: "7ec85e7c"
translator: agent:m1ch10
reviewed_by: ""
---

::: exercise exr:trw-wire {level=1 kind=computation}
Một sợi dây kim loại có $\mu = \qty{5.0}{g/m}$ được kéo với $F_\mathrm{T} = \qty{80}{N}$. Một đầu được kích thích lên xuống ở \qty{200}{Hz} với biên độ \qty{2.0}{mm}, và sợi dây dài đến mức không có sóng nào quay lại. (a) Tìm tốc độ truyền sóng, mật độ năng lượng dài trung bình và công suất trung bình. (b) Tìm trở kháng của sợi dây, và tìm lại công suất trung bình từ $\tfrac12 Z\omega^2A^2$.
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
Một hạt nhỏ khối lượng $m$ được gắn chặt vào một sợi dây dài tại $x = 0$. Sợi dây có trở kháng $Z$ ở cả hai phía của hạt. Một sóng điều hoà $\operatorname{Re}(\tilde{w}_\mathrm{i}\,e^{i\omega t})$ của vận tốc đi tới từ bên trái. (a) Chứng tỏ rằng hạt thay đổi điều kiện thứ hai của @der:trw-join thành $Z(w_\mathrm{i} - w_\mathrm{r}) - Zw_\mathrm{t} = m\,\mathrm{d}w_\mathrm{t}/\mathrm{d}t$. (b) Tìm các hệ số phức $\mathcal{T} = 2Z/(2Z + i\omega m)$ và $\mathcal{R} = \mathcal{T} - 1$. (c) Chứng tỏ rằng $|\mathcal{R}|^2 = \omega^2m^2/(4Z^2 + \omega^2m^2)$, và cho biết những tần số nào đi qua hạt và những tần số nào bị nó phản xạ. (d) Với $Z = \qty{0.10}{kg/s}$ và $m = \qty{1.0}{g}$, tìm tần số mà tại đó một nửa năng lượng quay lại.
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
