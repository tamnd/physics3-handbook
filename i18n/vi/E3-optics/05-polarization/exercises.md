---
title: Bài tập
source: content/E3-optics/05-polarization/exercises.md
source_hash: "b97c5687"
translator: agent
reviewed_by: ""
---

## Các trạng thái phân cực

::: exercise exr:pol-identify {level=1 kind=computation}
Mô tả sự phân cực của mỗi sóng, và cho biết chiều quay nếu sóng có chiều quay. Mọi sóng đều truyền theo $+z$, và các biên độ tính bằng V/m. (a) $E_x = 2\cos(\omega t - kz)$, $E_y = -2\cos(\omega t - kz)$. (b) $E_x = 4\cos(\omega t - kz)$, $E_y = 4\sin(\omega t - kz)$. (c) $E_x = 3\cos(\omega t - kz)$, $E_y = 1\cos(\omega t - kz + 90^\circ)$. (d) $E_x = 0$, $E_y = 5\sin(\omega t - kz)$.
:::

::: exercise exr:pol-ellipse-read {level=2 kind=computation}
@fig:pol-exr-ellipse cho đường đi của đầu mút $\mathbf{E}$ tại một điểm, như người nhận thấy. (a) Đọc $E_{0x}$ và $E_{0y}$ trên hình. (b) Chứng tỏ rằng elip cắt trục $y$ tại $E_y = \pm E_{0y}\lvert\sin\delta\rvert$, và tìm $\lvert\sin\delta\rvert$. (c) Dùng chiều của mũi tên và độ nghiêng của elip để tìm $\delta$. (d) Tìm độ nghiêng $\psi$ của trục lớn bằng @eq:pol-tilt.

::: figure fig:pol-exr-ellipse {fig=e3-05-exr-ellipse width=0.6}
Đường đi của đầu mút $\mathbf{E}$ tại một điểm, do người nhận thấy, trên lưới ô \qty{1}{V/m}. Elip nằm vừa trong hình chữ nhật nét đứt, từ $-3$ tới $3$ theo $E_x$ và từ $-2$ tới $2$ theo $E_y$. Elip cắt trục $E_y$ tại $\pm 1{,}0$, và trục lớn của elip nằm trong góc phần tư thứ nhất và thứ ba. Mũi tên cho chiều chuyển động của đầu mút.
:::
:::

::: exercise exr:pol-helix {level=2 kind=derivation}
Xét ánh sáng phân cực tròn phải, $E_x = E_0\cos(\omega t - kz)$ và $E_y = E_0\cos(\omega t - kz + 90^\circ)$. (a) Lúc $t = 0$, tìm hướng của $\mathbf{E}$ theo $z$. Chứng tỏ rằng các đầu mút nằm trên đường xoắn ốc phải có bước $\lambda$. (b) Tại $z = 0$, tìm hướng của trường theo $t$. Chứng tỏ rằng người nhận thấy trường quay theo chiều kim đồng hồ. (c) Giải thích vì sao đường xoắn ốc dường như chuyển động dọc theo $z$ mà không quay.
:::

::: exercise exr:pol-mixture {level=1 kind=derivation}
Một chùm sáng gồm ánh sáng không phân cực, độ rọi năng lượng $I_\mathrm{u}$, và ánh sáng phân cực thẳng, độ rọi năng lượng $I_\mathrm{p}$. (a) Một kính phân cực lí tưởng quay trước cảm biến. Tìm $I_\mathrm{max}$ và $I_\mathrm{min}$. (b) Chứng tỏ rằng $P = I_\mathrm{p}/(I_\mathrm{p} + I_\mathrm{u})$. (c) Pust và Shaw đo được $P = 0{,}66$ trên bầu trời xanh. Phần nào của ánh sáng từ vùng trời đó là phân cực thẳng?
:::

## Kính phân cực và định luật Malus

::: exercise exr:pol-many-sheets {level=2 kind=computation}
Ánh sáng phân cực thẳng theo $x$ gặp $N$ tấm lí tưởng (@fig:pol-exr-stack). Trục của tấm thứ nhất hợp với $x$ góc $90^\circ/N$, và mỗi tấm tiếp theo xoay thêm $90^\circ/N$. Vậy tấm cuối nằm theo $y$. (a) Chứng tỏ rằng tỉ lệ $\cos^{2N}(90^\circ/N)$ đi qua. Tìm tỉ lệ đó với $N = 2$, 3, 5 và 10. (b) Với $N$ lớn, dùng $\cos x \approx 1 - x^2/2$ để chứng tỏ rằng tỉ lệ đó xấp xỉ $e^{-\pi^2/(4N)}$. Kiểm tra với $N = 30$. (c) Tấm thật cho qua $T_1 = 0{,}76$ theo trục. Tìm tỉ lệ với $N = 10$ và nhận xét.

::: figure fig:pol-exr-stack {fig=e3-05-exr-stack width=1}
Ánh sáng phân cực thẳng theo $x$ gặp một chồng năm tấm lí tưởng, mỗi tấm xoay thêm $18^\circ$ so với tấm trước. Các vạch ngắn trên mỗi tấm cho biết trục, và các mũi tên cho $\mathbf{E}$ phía sau mỗi tấm. Tấm cuối nằm theo $y$.
:::
:::

::: exercise exr:pol-real-pair {level=1 kind=computation}
Hai tấm HN38 có $T_1 = 0{,}76$ và $T_2 = 0{,}001$, và trục của chúng hợp với nhau góc $\theta$. Ánh sáng không phân cực có độ rọi năng lượng $I_\mathrm{u}$ chiếu vào tấm thứ nhất. (a) Chứng tỏ rằng
$$ I = \frac{I_\mathrm{u}}{2}\left[\left(T_1^2 + T_2^2\right)\cos^2\theta + 2T_1T_2\sin^2\theta\right] . $$
(b) Tìm $I/I_\mathrm{u}$ ở $0^\circ$, $45^\circ$ và $90^\circ$, và so sánh mỗi giá trị với trường hợp tấm lí tưởng.
:::

::: exercise exr:pol-sunglasses {level=1 kind=context}
Ánh chói từ mặt hồ phân cực một phần, với $\mathbf{E}$ chủ yếu nằm ngang. Lấy $P = 0{,}80$. (a) Một tấm lí tưởng có trục thẳng đứng. Tìm phần ánh chói đi qua tấm, và phần ánh sáng không phân cực từ cây cối đi qua tấm. (b) Kính râm làm ánh chói mờ đi nhiều hơn ánh sáng từ cây cối bao nhiêu lần? (c) Giải thích vì sao ánh chói hiện lại khi bạn nghiêng đầu sang một bên. (d) Màn hình điện thoại phát ánh sáng phân cực thẳng dọc theo cạnh dài. Giải thích vì sao màn hình có thể tối đi khi bạn nhìn nó qua kính râm như vậy.
:::

## Vectơ Jones và ma trận Jones

::: exercise exr:pol-projection {level=2 kind=derivation}
(a) Chứng tỏ rằng $\mathsf{R}(\theta)\,\mathsf{P}(0)\,\mathsf{R}(-\theta)$ là @eq:pol-polarizer-matrix. (b) Chứng tỏ rằng $\mathsf{P}(\theta)^2 = \mathsf{P}(\theta)$, và $\mathsf{P}(\theta + 90^\circ)\,\mathsf{P}(\theta) = 0$. Cho biết mỗi kết quả có ý nghĩa gì với một cặp tấm. (c) Tìm các vectơ $\mathbf{J}$ có $\mathsf{P}(\theta)\,\mathbf{J} = \mathbf{J}$, và các vectơ có $\mathsf{P}(\theta)\,\mathbf{J} = 0$.
:::

::: exercise exr:pol-rotator {level=1 kind=computation}
Một ống đựng dung dịch đường là bộ quay phân cực $\mathsf{R}(\alpha)$. Ống đặt giữa hai kính phân cực lí tưởng. (a) Hai kính phân cực bắt chéo, với trục theo $x$ và $y$. Chứng tỏ rằng tỉ lệ $\sin^2\alpha$ của ánh sáng phía sau tấm thứ nhất đi qua tấm thứ hai. (b) Khi có ống, tấm thứ hai cho qua 0,050 ánh sáng phía sau tấm thứ nhất. Tìm hai góc $\alpha$ nằm giữa $-90^\circ$ và $90^\circ$ phù hợp với số liệu này. (c) Đề xuất một cách để biết góc nào trong hai góc là đúng.
:::

::: exercise exr:pol-real-sheet-matrix {level=2 kind=computation}
Tấm thật có trục theo $x$ có ma trận Jones là ma trận chéo với $\sqrt{T_1}$ và $\sqrt{T_2}$ trên đường chéo. Lấy $T_1 = 0{,}76$ và $T_2 = 0{,}001$. (a) Viết ma trận của tấm khi xoay đi $45^\circ$ và $90^\circ$. (b) Tìm tích $\mathsf{M}$ cho ba tấm ở $0^\circ$, $45^\circ$ và $90^\circ$, như ở @ex:pol-three. (c) Cho $(1,\ 0)$ và $(0,\ 1)$ đi qua $\mathsf{M}$, và tìm tỉ lệ ánh sáng không phân cực đi qua. So sánh với giá trị ước lượng $0{,}055$ ở @ex:pol-three.
:::

## Lưỡng chiết

::: exercise exr:pol-two-crystals {level=3 kind=context}
Hai bản canxit giống nhau đặt chồng lên nhau trên một chấm (@fig:pol-exr-two-crystals). Riêng mỗi bản tách chấm thành hai ảnh cách nhau khoảng $s$. Bản trên xoay góc $\beta$ quanh phương thẳng đứng so với bản dưới. Ánh sáng không phân cực có độ rọi năng lượng $I$ đi lên từ chấm. Với $\beta = 0$, $45^\circ$ và $90^\circ$, tìm số ảnh bạn thấy, vị trí và độ sáng của mỗi ảnh. Huygens đã làm thí nghiệm này và thấy rằng ông không giải thích được [@huygens1690].

::: figure fig:pol-exr-two-crystals {fig=e3-05-exr-two-crystals width=1}
Hai bản canxit giống nhau trên một chấm, nhìn từ trên xuống. Mũi tên trên mỗi bản cho hướng mà bản đó dịch ảnh e. (a) $\beta = 0$: hai mũi tên song song. (b) $\beta = 45^\circ$. (c) $\beta = 90^\circ$.
:::
:::

::: exercise exr:pol-quartz-plate {level=2 kind=computation}
Một bản thạch anh có quang trục nằm trong mặt bản. Dùng @tbl:pol-indices. (a) Tìm $\Gamma$ theo số bước sóng với bề dày \qty{1.00}{mm} ở \qty{632.8}{nm} và ở \qty{589.3}{nm}. (b) Tìm hai bề dày gần \qty{1}{mm} nhất cho độ lệch pha bằng một số nguyên bước sóng cộng một nửa ở \qty{632.8}{nm}. (c) Bản dày cho độ lệch pha khác xa nhau với các màu gần nhau. Giải thích vì sao bản dùng cho một bước sóng thường được làm mỏng.
:::

::: exercise exr:pol-split-angle {level=1 kind=computation}
Một bản thạch anh dày \qty{10}{mm} có quang trục hợp với pháp tuyến của hai mặt góc $45^\circ$. Ánh sáng vàng tới vuông góc. (a) Tìm góc lệch tia $\rho$ và khoảng cách giữa hai ảnh. (b) Giải thích vì sao tia e lệch về phía quang trục trong thạch anh và lệch ra xa quang trục trong canxit. (c) Giải thích vì sao tinh thể thạch anh không cho mắt thấy hai ảnh.
:::

## Bản lệch pha

::: exercise exr:pol-qwp-states {level=1 kind=computation}
Bản một phần tư bước sóng có trục nhanh theo $x$. Với mỗi ánh sáng chiếu vào bản dưới đây, tìm trạng thái phía sau bản, kèm chiều quay nếu có. (a) Ánh sáng phân cực thẳng ở $30^\circ$. (b) Ánh sáng phân cực tròn phải. (c) Ánh sáng phân cực thẳng theo $y$. (d) Ánh sáng phân cực tròn trái.
:::

::: exercise exr:pol-half-wave-turn {level=2 kind=derivation}
(a) Dẫn ra @eq:pol-half-wave từ @eq:pol-qwp-hwp và các ma trận quay. (b) Chứng tỏ bản nửa bước sóng có trục nhanh ở $\theta$ biến phân cực thẳng ở $\alpha$ thành phân cực thẳng ở $2\theta - \alpha$. (c) Bản quay đều trước một chùm sáng phân cực thẳng cố định. Hướng của ánh sáng phía sau bản quay với tốc độ nào, và theo chiều nào? (d) Chứng tỏ rằng bản biến ánh sáng phân cực tròn phải thành phân cực tròn trái với mọi $\theta$.
:::

::: exercise exr:pol-oled {level=2 kind=context}
Màn hình điện thoại dùng điốt phát quang hữu cơ có các điện cực kim loại phản xạ như gương. Để che phản xạ của các điện cực, màn hình có kính phân cực theo $x$. Bên dưới kính là bản một phần tư bước sóng, với trục nhanh ở $45^\circ$ (@fig:pol-exr-oled). (a) Ánh sáng trong phòng đi qua kính phân cực rồi qua bản. Tìm trạng thái của ánh sáng đó. (b) Trên đường trở ra, ánh sáng đi qua bản lần nữa. Hai lần đi qua tác dụng như một bản nửa bước sóng có trục nhanh ở $45^\circ$. Tìm trạng thái của ánh sáng tới kính phân cực, và tỉ lệ ánh sáng trong phòng ra khỏi màn hình. (c) Các điốt phát ánh sáng không phân cực. Tỉ lệ nào của ánh sáng đó ra khỏi màn hình? (d) Giải thích vì sao màn hình như vậy có thể trông tối khi nhìn qua kính râm phân cực.

::: figure fig:pol-exr-oled {fig=e3-05-exr-oled width=0.9}
Các lớp của màn hình điện thoại dùng điốt phát quang hữu cơ, nhìn từ bên cạnh và không theo tỉ lệ. Từ trên xuống là kính phân cực theo $x$, rồi bản một phần tư bước sóng có trục nhanh ở $45^\circ$. Dưới nữa là các điốt, và điện cực kim loại phản xạ như gương. Ánh sáng trong phòng đi vào từ phía trên và bị điện cực phản xạ. Các điốt phát ánh sáng riêng của chúng lên trên.
:::
:::

::: exercise exr:pol-tape-stair {level=2 kind=computation}
Một bậc thang gồm 1, 2, 3 và 4 lớp băng dính, tất cả theo cùng một hướng. Bậc thang nằm ở $45^\circ$ giữa hai kính phân cực bắt chéo trong ánh sáng trắng (@fig:pol-exr-tape). Lấy $\lvert\Delta n\rvert d = \qty{140}{nm}$ cho một lớp, đây là giá trị giả định. (a) Tìm tỉ lệ mà mỗi bậc cho qua ở \qty{450}{nm}, \qty{550}{nm} và \qty{650}{nm}. (b) Bậc nào chặn gần hết màu lục, và bậc đó cho màu gì? (c) Bậc nào trông sáng nhất, và vì sao? (d) Tìm các tỉ lệ của bậc hai lớp giữa hai kính phân cực song song.

::: figure fig:pol-exr-tape {fig=e3-05-exr-tape width=0.9}
Tấm kính có bậc thang băng dính trong suốt giữa hai kính phân cực bắt chéo, nhìn từ bên cạnh và không theo tỉ lệ. Các bậc có 1, 2, 3 và 4 lớp, với băng dính theo cùng một hướng. Hướng này ở $45^\circ$ so với các trục của kính phân cực. Ánh sáng trắng đi tới từ bên dưới.
:::
:::

## Phân cực trong tự nhiên

::: exercise exr:pol-sky-sheet {level=1 kind=computation}
(a) Dùng @eq:pol-sky để tìm $P$ của ánh sáng tán xạ một lần ở $30^\circ$, $60^\circ$ và $90^\circ$ so với Mặt Trời. (b) Ở $90^\circ$ so với Mặt Trời, bầu trời thật có $P = 0{,}66$. Tìm $I_\mathrm{max}/I_\mathrm{min}$ phía sau kính phân cực quay trước vùng trời đó. (c) Giải thích vì sao vùng trời gần Mặt Trời hầu như không cho thấy sự phân cực.
:::

::: exercise exr:pol-sunstone {level=3 kind=context}
Một mảng trời cho ánh sáng phân cực một phần, có độ rọi năng lượng $I$ và độ phân cực $P$. Bạn nhìn mảng trời qua tinh thể canxit, tinh thể cho ảnh o và ảnh e (@fig:pol-exr-sunstone). Trường của phần phân cực hợp với hướng trường của ảnh o góc $\alpha$. (a) Tìm độ rọi năng lượng của mỗi ảnh. (b) Chứng tỏ rằng hai ảnh sáng như nhau khi $\alpha = 45^\circ$. (c) Mắt nhận ra chênh lệch \qty{5}{\%} giữa hai vùng nằm cạnh nhau, $(I_\mathrm{o} - I_\mathrm{e})/(I_\mathrm{o} + I_\mathrm{e}) = 0{,}05$. Với $P = 0{,}3$ và với $P = 0{,}6$, cách đặt có thể lệch khỏi $45^\circ$ bao nhiêu? (d) Vì sao đặt cho hai ảnh sáng bằng nhau thì tốt hơn tìm góc mà một ảnh tối nhất?

::: figure fig:pol-exr-sunstone {fig=e3-05-exr-sunstone width=0.7}
Tinh thể canxit đặt trước một mảng trời cho hai ảnh của một lỗ tròn, ảnh o và ảnh e. Mũi tên hai đầu trên mỗi ảnh cho hướng trường của ảnh đó. Mũi tên hai đầu nét đứt cho trường của phần phân cực của bầu trời, hợp với trường của ảnh o góc $\alpha$.
:::
:::

## Bài thực hành

::: exercise exr:pol-lab-fit {level=2 kind=computation}
Dùng các số đo mô phỏng ở @tbl:pol-lab-readings và đường khớp $E_\mathrm{s} = \qty{385}{lx}$, $\theta_0 = 4{,}0^\circ$ và $E_\mathrm{d} = \qty{3.20}{lx}$. (a) Chứng tỏ rằng @eq:pol-lab-model dự đoán \qty{5.1}{lx} ở $90^\circ$, và giải thích vì sao số đọc ở đó lớn hơn $E_\mathrm{d}$. (b) Dùng số đọc nhỏ nhất thay cho $E_\mathrm{d}$, và trừ ánh sáng căn phòng \qty{2.63}{lx}. Tìm tỉ số dập tắt mà bạn sẽ được. (c) Trong một lần đo khác, căn phòng không tối, và \qty{3.0}{lx} ánh sáng căn phòng cộng vào mọi số đọc. Tấm cho qua \qty{900}{lx} dọc theo trục và có $T_1/T_2 = 760$. Nếu quên ánh sáng căn phòng, bạn sẽ tìm được tỉ số nào giữa số đọc lớn nhất và nhỏ nhất?
:::
