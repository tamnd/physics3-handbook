---
title: "Thực hành: định luật Malus với điện thoại"
source: content/E3-optics/05-polarization/07-pol-malus-lab.md
source_hash: "66c37299"
translator: agent
reviewed_by: ""
---

Bài thực hành của E1 (@lab:emw-malus-phone) kiểm tra định luật Malus bằng hai điện thoại và một cặp kính râm. Bài này dùng màn hình máy tính xách tay làm kính phân cực thứ nhất. Tấm phân cực trong bộ dụng cụ là kính thứ hai. Bài đi thêm một bước và đo phần ánh sáng nhỏ lọt qua cặp kính bắt chéo. Phần lọt qua này lớn cỡ ánh sáng của căn phòng tối, nên phép khớp cũng phải tìm mức tối $E_\mathrm{d}$. Ở phần thứ hai, nhựa bị ứng suất đặt giữa màn hình và tấm phân cực cho thấy các màu ở @sec:pol-wave-plates. Phần thứ ba mang điện thoại ra ngoài trời, dưới bầu trời xanh ở @sec:pol-nature. Các bảng và đồ thị của mục này là số đo mô phỏng, không phải phép đo. @fig:pol-lab-setup vẽ cách bố trí.

::: figure fig:pol-lab-setup {fig=e3-05-lab-setup width=1}
Cách bố trí nhìn từ bên cạnh, không theo tỉ lệ. Máy tính xách tay hiện cửa sổ trắng, và ánh sáng phát ra phân cực thẳng. Cách màn hình khoảng \qty{5}{cm}, điện thoại quay về phía màn hình, với tấm phân cực dán trên cảm biến ánh sáng. Mặt sau của điện thoại áp phẳng lên tấm bìa có thước đo góc, và tấm bìa đứng trên chồng sách. Điện thoại quay quanh cảm biến, và cạnh dài của điện thoại chỉ góc $\theta$.
:::

## Mô hình

Phần lớn máy tính xách tay có màn hình tinh thể lỏng, nên ánh sáng của chúng phân cực thẳng (@sec:pol-polarizers). Màn hình OLED cũng có kính phân cực ở trên cùng, nên ánh sáng của màn hình này cũng phân cực thẳng. Giả sử tấm phân cực trên cảm biến ánh sáng của điện thoại có trục hợp với trường của màn hình góc $\theta - \theta_0$. Theo @eq:pol-malus-real, cảm biến đọc được độ rọi
$$ E_\mathrm{v}(\theta) = E_\mathrm{s}\cos^2(\theta - \theta_0) + E_\mathrm{d} . $$ {#eq:pol-lab-model}
Ở đây $E_\mathrm{s}$ là độ rọi mà tấm cho qua dọc theo trục. Mức tối $E_\mathrm{d}$ gồm ánh sáng lọt qua theo hướng vuông góc với trục và ánh sáng của căn phòng, $E_\mathrm{r}$. Góc $\theta$ đọc trên thước đo góc, còn $\theta_0$ là góc chưa biết mà tấm cho qua nhiều nhất.

Với $\cos^2 x = \tfrac12(1 + \cos 2x)$, mô hình trở thành $a + b\cos 2\theta + c\sin 2\theta$. Ở đây $a = E_\mathrm{d} + E_\mathrm{s}/2$, còn $b$, $c$ là hai phần của $E_\mathrm{s}/2$ theo $\cos 2\theta_0$ và $\sin 2\theta_0$. Mô hình tuyến tính theo $a$, $b$ và $c$, nên phép khớp bình phương tối thiểu thông thường tìm được chúng, như trong bảng tính. Khi đó $E_\mathrm{s} = 2\sqrt{b^2 + c^2}$, $\tan 2\theta_0 = c/b$ và $E_\mathrm{d} = a - E_\mathrm{s}/2$.

::: lab lab:pol-malus-phone (Định luật Malus với máy tính xách tay và điện thoại) {kind=home kit=optics}
*Mục tiêu.* Đo độ rọi qua tấm phân cực theo góc giữa tấm và ánh sáng của màn hình máy tính xách tay. Khớp @eq:pol-lab-model, và tìm tỉ số dập tắt của cặp kính. Quan sát nhựa bị ứng suất đặt giữa màn hình và tấm phân cực, và đo sự phân cực của bầu trời.

*Dụng cụ.* Một máy tính xách tay. Một điện thoại có ứng dụng miễn phí phyphox, ứng dụng này đọc cảm biến ánh sáng gần camera trước. Tấm phân cực trong bộ dụng cụ, hình vuông cạnh khoảng \qty{3}{cm}, và băng dính trong. Thước đo góc bằng giấy dán lên tấm bìa cứng khổ A4, và một chồng sách. Cho phần thứ hai: thước kẻ nhựa trong, nĩa nhựa, hộp đĩa CD trong suốt, băng dính và tấm kính. Cho phần thứ ba: một ngày trời quang.

*Các bước.*

1. Hiện cửa sổ trắng phủ kín màn hình với độ sáng lớn nhất. Tắt chế độ tự chỉnh độ sáng và chế độ ánh sáng ban đêm của máy tính. Dựng màn hình thẳng đứng.
2. Tìm cảm biến ánh sáng của điện thoại như ở @lab:emw-malus-phone, và dán tấm phân cực lên trên nó. Chỉ dán ở các mép của tấm, để không có băng dính nằm trên cảm biến.
3. Dựng tấm bìa thẳng đứng trên chồng sách, cách màn hình khoảng \qty{5}{cm}, với thước đo góc quay về phía màn hình. Giữ điện thoại sao cho mặt sau áp phẳng lên thước đo góc và cảm biến nằm trên tâm. Cạnh dài của điện thoại là kim chỉ góc.
4. Làm tối căn phòng. Trong phyphox, bắt đầu phép đo *Light*, và bật chế độ truy cập từ xa. Khi đó máy tính hiện các số đọc trong một cửa sổ nhỏ ở mép màn hình.
5. Xoay điện thoại từng bước $15^\circ$ từ $0^\circ$ đến $180^\circ$, giữ cảm biến luôn nằm trên tâm. Ở mỗi góc, đợi hai giây rồi ghi lại số đọc.
6. Gập màn hình máy tính lại, và đọc ánh sáng của căn phòng ba lần. Đây là $E_\mathrm{r}$.
7. Mở màn hình ra lần nữa. Gỡ tấm phân cực khỏi điện thoại và cầm tấm trước mắt. Nhìn màn hình trắng qua tấm, và xoay tấm cho đến khi màn hình tối nhất. Lần lượt đặt từng vật bằng nhựa vào giữa màn hình và tấm phân cực. Xoay vật, rồi xoay tấm đi $90^\circ$, và ghi lại các màu. Bóp nhẹ cái nĩa, và quan sát các dải màu dịch chuyển. Dán các dải băng dính lên tấm kính thành bậc thang 1, 2, 3 và 4 lớp, tất cả theo cùng một hướng. Nhìn bậc thang ở $45^\circ$.
8. Vào một ngày trời quang, dán lại tấm phân cực lên cảm biến và ra ngoài trời. Hướng cảm biến lên bầu trời ở $90^\circ$ so với Mặt Trời. Mặt Trời phải nằm ngoài tầm nhìn của điện thoại và của mắt bạn. Xoay điện thoại quanh hướng nhìn, và ghi lại số đọc lớn nhất và nhỏ nhất. Làm lại như vậy ở $30^\circ$ và $60^\circ$ so với Mặt Trời.

::: safety
Bài thực hành không dùng laser, và không dùng điện lưới ngoài bộ sạc của máy tính xách tay. Không ấn lên màn hình, và để chất lỏng tránh xa máy tính. Không bao giờ nhìn Mặt Trời, dù có hay không có tấm phân cực. Kính phân cực cho qua ít ánh sáng hơn, nhưng Mặt Trời vẫn nguy hiểm cho mắt. Chỉ bẻ gãy cái nĩa nếu nó là đồ sẽ vứt đi, và giữ mắt tránh xa nó.
:::
:::

## Phân tích

*Số đo mô phỏng.* Các số đọc ở @tbl:pol-lab-readings là số đo mô phỏng, không phải phép đo. Chúng được tính từ @eq:pol-lab-model với $E_\mathrm{s} = \qty{386}{lx}$, $\theta_0 = 4^\circ$, phần lọt qua \qty{0.5}{lx} và ánh sáng căn phòng \qty{2.6}{lx}. Mỗi số đọc được cộng thêm sai số ngẫu nhiên \qty{1}{\%} cộng \qty{0.1}{lx}. Hãy tự làm và dùng số liệu của chính bạn.

| $\theta$ | $0^\circ$ | $15^\circ$ | $30^\circ$ | $45^\circ$ | $60^\circ$ | $75^\circ$ | $90^\circ$ |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 386,5 | 371,9 | 311,7 | 223,7 | 123,1 | 44,2 | 5,0 |

| $\theta$ | $105^\circ$ | $120^\circ$ | $135^\circ$ | $150^\circ$ | $165^\circ$ | $180^\circ$ |
| --- | --- | --- | --- | --- | --- | --- |
| $E_\mathrm{v}$ (lx) | 17,3 | 78,0 | 168,3 | 267,4 | 349,6 | 382,1 |

: Số đo mô phỏng của điện thoại sau tấm phân cực, theo góc của điện thoại trên thước đo góc. Khi gập màn hình, ánh sáng của căn phòng đọc được \qty{2.7}{lx}, \qty{2.7}{lx} và \qty{2.5}{lx}. {#tbl:pol-lab-readings}

Số đọc nhỏ nhất, \qty{5.0}{lx} ở $90^\circ$, không phải mức tối. Cực tiểu nằm lệch đi vài độ, giữa hai góc đo. Khớp @eq:pol-lab-model với 13 số đọc cho $E_\mathrm{s} = 385 \pm \qty{1}{lx}$, $\theta_0 = 4{,}0^\circ$ và $E_\mathrm{d} = 3{,}20 \pm \qty{0.13}{lx}$ (@fig:pol-lab-fit). Mỗi số đọc được gán trọng số theo sai số riêng. Các số đọc lệch khỏi đường cong không quá sai số của chúng, nên mô hình khớp.

::: figure fig:pol-lab-fit {fig=e3-05-lab-fit width=1}
Số đo mô phỏng ở @tbl:pol-lab-readings, không phải phép đo, cùng với đường khớp của @eq:pol-lab-model. (a) Độ rọi theo góc từ $0^\circ$ đến $180^\circ$. Đường cong là đường khớp, với $E_\mathrm{s} = \qty{385}{lx}$ và $\theta_0 = 4{,}0^\circ$. (b) Vùng từ $60^\circ$ đến $120^\circ$ với thang lớn hơn 20 lần. Đường nét đứt là mức tối khớp được $E_\mathrm{d} = \qty{3.20}{lx}$, và đường chấm là ánh sáng của căn phòng $E_\mathrm{r} = \qty{2.63}{lx}$.
:::

Căn phòng cho $E_\mathrm{r} = \qty{2.63}{lx}$, nên cặp kính bắt chéo để lọt $E_\mathrm{d} - E_\mathrm{r} = 0{,}57 \pm \qty{0.15}{lx}$. Tỉ số dập tắt của cặp kính là $E_\mathrm{s}/(E_\mathrm{d} - E_\mathrm{r}) \approx 670$, trong phạm vi sai số là từ khoảng 530 đến 920. Giá trị này phù hợp với con số 760 của tấm HN38 có $T_2 = 0{,}001$ (@sec:pol-polarizers). Sai số của tỉ số lớn, vì phần lọt qua là hiệu nhỏ của hai số đọc nhỏ. Ánh sáng của màn hình cũng không phân cực thẳng hoàn toàn, nên tỉ số này là giới hạn dưới cho tấm phân cực.

Ở phần thứ hai, nhựa cho thấy các màu ở @fig:pol-colours. Màu của bậc thang băng dính phụ thuộc vào loại băng dính. Mỗi lớp thêm cùng một lượng $\lvert\Delta n\rvert d$, nên bậc thang đi từng bước dọc theo dải màu ở @fig:pol-colours. Mỗi màu chuyển thành màu bù khi tấm phân cực xoay đi $90^\circ$. Các màu không đổi khi vật xoay. Nhưng chúng tối đi ở chỗ các trục của vật nằm dọc theo các trục của kính phân cực, như @eq:pol-crossed-plate dự đoán.

Ở phần thứ ba, @eq:pol-degree biến số đọc lớn nhất và nhỏ nhất ở mỗi góc thành $P$. So sánh các giá trị của bạn với @fig:pol-sky. Cảm biến nhìn thấy một mảng trời rộng, gộp ánh sáng từ nhiều góc tán xạ. Vì vậy các giá trị của bạn thường sẽ thấp hơn đường cong.

*Độ bất định.* Góc chỉ đọc được chính xác tới $2^\circ$. Khi đó số đọc gần $45^\circ$ có thể lệch khoảng \qty{13}{lx}, tức ba đến bốn phần trăm của $E_\mathrm{s}$. Cảm biến của điện thoại làm tròn số đọc và không hoàn toàn tuyến tính khi ánh sáng yếu. Vì vậy mức tối là phần kém chắc chắn nhất. Các số đọc gần $90^\circ$, lấy từng bước $5^\circ$, tìm $\theta_0$ và $E_\mathrm{d}$ tốt hơn so với thêm nhiều số đọc gần $0^\circ$.
