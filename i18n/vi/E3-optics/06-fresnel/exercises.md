---
title: Bài tập
source: content/E3-optics/06-fresnel/exercises.md
source_hash: "e2f5e70c"
translator: agent
reviewed_by: ""
---

## Trường tại mặt phân cách

::: exercise exr:frs-sp-sort {level=1 kind=context}
Cho biết mỗi chùm sáng có phân cực s hay phân cực p tại bề mặt mà chùm gặp. (a) Ánh sáng từ bầu trời phản xạ trên mặt hồ nằm ngang, phẳng lặng, và trường $\mathbf{E}$ của ánh sáng phản xạ nằm ngang. (b) Chùm laser đi trong mặt phẳng nằm ngang và gặp cửa sổ thẳng đứng, với $\mathbf{E}$ thẳng đứng. (c) Cũng chùm đó, với $\mathbf{E}$ nằm ngang. (d) Chùm sáng gặp cửa sổ dọc theo pháp tuyến. Trong trường hợp này có gì thay đổi?
:::

::: exercise exr:frs-trace {level=2 kind=computation}
Ánh sáng lục \qty{532}{nm} trong không khí gặp nước có $n = 1{,}3334$ dưới góc $30^\circ$. (a) Tìm vết $\Lambda$ của các đỉnh sóng trên bề mặt. (b) Tìm góc $\theta_2$ và bước sóng trong nước. (c) Chứng tỏ rằng trên bề mặt, các đỉnh sóng trong nước giữ nhịp với các đỉnh sóng trong không khí. (d) Chứng tỏ rằng vết không bao giờ ngắn hơn bước sóng trong không khí.
:::

::: exercise exr:frs-h-field {level=1 kind=computation}
Ánh sáng Mặt Trời có $E_0 = \qty{1.01}{kV/m}$ chiếu dọc theo pháp tuyến lên thủy tinh có $n = 1{,}5168$. (a) Tìm $H_0$ của sóng tới. (b) Tìm biên độ của $\mathbf{E}$ trong sóng phản xạ và trong sóng truyền qua. (c) Vào lúc trường tới lớn nhất, tìm tổng trường $E$ và $H$ ở mỗi phía của bề mặt. Kiểm tra rằng cả hai điều kiện của @eq:frs-boundary đều thỏa mãn.
:::

## Các hệ số

::: exercise exr:frs-diamond {level=1 kind=computation}
Kim cương có $n = 2{,}417$. (a) Tìm $r$ và $R$ khi tới vuông góc với ánh sáng từ không khí, và so sánh với thủy tinh, $n = 1{,}5168$. (b) Giải thích vì sao viên kim cương đã cắt mài lấp lánh hơn bản sao bằng thủy tinh. Dùng câu trả lời ở (a) và góc giới hạn phản xạ toàn phần ở Chương 2 (@sec:rfr-tir).
:::

::: exercise exr:frs-stokes {level=3 kind=derivation}
Gọi $r$ và $t$ là các hệ số với ánh sáng đi từ vật liệu 1 vào vật liệu 2 dưới góc $\theta_1$. Gọi $r'$ và $t'$ là các hệ số với ánh sáng đi từ 2 vào 1 dưới góc $\theta_2$ của định luật Snell. (a) Dùng @eq:frs-normal để chứng tỏ rằng $r' = -r$ và $tt' + r^2 = 1$ khi tới vuông góc. Kiểm tra cả hai bằng các số ở @ex:frs-normal. (b) Stokes tìm ra cùng các hệ thức này mà không cần các phương trình Maxwell. Hãy đảo chiều sóng phản xạ và sóng truyền qua ở @fig:frs-exr-stokes. Mỗi sóng bị đảo chiều gặp bề mặt và lại tách ra. Chứng tỏ rằng các sóng đảo chiều chỉ dựng lại được sóng tới đảo chiều khi $r' = -r$ và $tt' + r^2 = 1$. (c) Kiểm tra các hệ thức với @eq:frs-s ở góc xiên.

::: figure fig:frs-exr-stokes {fig=e3-06-exr-stokes width=1}
Lập luận của Stokes. (a) Sóng tới biên độ 1 tách thành sóng phản xạ $r$ và sóng truyền qua $t$. (b) Cũng các sóng đó, với hướng bị đảo ngược. Sóng $r$ đảo chiều tách thành $r^2$ và $rt$, còn sóng $t$ đảo chiều tách thành $tt'$ và $tr'$. Sự đảo ngược thời gian đòi hỏi kết quả chỉ là sóng tới đảo chiều, ngoài ra không có gì khác.
:::
:::

::: exercise exr:frs-45 {level=3 kind=derivation}
(a) Chứng tỏ rằng $r_\mathrm{p} = -r_\mathrm{s}^2$ tại $\theta_1 = 45^\circ$, với hai vật liệu bất kì và $\theta_2$ tìm từ định luật Snell. Vậy ở góc này $R_\mathrm{p} = R_\mathrm{s}^2$. (b) Kiểm tra điều này với thủy tinh, $n = 1{,}5168$, khi đó $\theta_2 = 27{,}787^\circ$. (c) Một sinh viên đo $R_\mathrm{s}$ và $R_\mathrm{p}$ ở $45^\circ$ để kiểm tra máy dò của mình. Giải thích vì sao phép kiểm tra dùng được với mọi loại thủy tinh, kể cả khi cô không biết $n$.
:::

## Độ phản xạ và độ truyền qua

::: exercise exr:frs-energy-p {level=2 kind=derivation}
Dùng @eq:frs-p và @eq:frs-rt để chứng tỏ rằng $R_\mathrm{p} + T_\mathrm{p} = 1$. Kiểm tra với thủy tinh ở $60^\circ$, khi đó $\theta_2 = 34{,}817^\circ$; $r_\mathrm{p} = 0{,}03962$ và $t_\mathrm{p} = 0{,}63316$.
:::

::: exercise exr:frs-t-large {level=1 kind=computation}
Ánh sáng trong thủy tinh, $n = 1{,}5168$, gặp mặt phân cách với không khí dọc theo pháp tuyến. (a) Tìm $t'$ và giải thích vì sao trường trong không khí lớn hơn trường trong thủy tinh. (b) Tìm $T'$ và chứng tỏ rằng giá trị này bằng $T$ với ánh sáng từ không khí vào thủy tinh. (c) Ở góc $40^\circ$ trong thủy tinh, $\theta_2 = 77{,}156^\circ$ và $t'_\mathrm{p} = 2{,}10645$. Tìm $T'_\mathrm{p}$.
:::

::: exercise exr:frs-window {level=2 kind=computation}
Kính hai lớp gồm hai tấm thủy tinh có $n = 1{,}5168$, giữa hai tấm là không khí (@fig:frs-exr-window). Ánh sáng chiếu tới dọc theo pháp tuyến. (a) Bỏ qua các lần nảy giữa các bề mặt, tìm tỉ lệ đi qua cả bốn bề mặt. (b) Tính cả mọi lần nảy, $N$ tấm cho qua $T_N = (1 - R)/(1 + (2N - 1)R)$, với $R$ là độ phản xạ của một bề mặt. Tìm $T_2$ và tỉ lệ mà cửa sổ phản xạ. (c) Căn phòng được chiếu sáng ở \qty{300}{lx}, còn đường phố ban đêm ở \qty{2}{lx}. So sánh ánh sáng của ảnh căn phòng trên cửa sổ với ánh sáng từ đường phố.

::: figure fig:frs-exr-window {fig=e3-06-exr-window width=0.8}
Kính hai lớp nhìn từ bên cạnh: hai tấm thủy tinh với khe không khí ở giữa. Chùm sáng gặp tấm thứ nhất dọc theo pháp tuyến, nhưng hình vẽ chùm nghiêng đi để các chùm tách nhau. Ở mỗi bề mặt trong bốn bề mặt, một phần ánh sáng phản xạ, và một phần ánh sáng đó lại nảy ngược lại.
:::
:::

::: exercise exr:frs-sunset {level=2 kind=computation}
Ánh sáng Mặt Trời chiếu xuống mặt hồ lặng, $n = 1{,}3334$. (a) Khi Mặt Trời ở cao, ánh sáng gặp mặt nước dưới góc $30^\circ$ so với pháp tuyến, và $\theta_2 = 22{,}023^\circ$. Tìm $R_\mathrm{s}$, $R_\mathrm{p}$ và độ phản xạ với ánh sáng không phân cực. (b) Lúc hoàng hôn, ánh sáng gặp mặt nước dưới góc $85^\circ$, và $\theta_2 = 48{,}341^\circ$. Làm tương tự. (c) Với cùng ánh sáng Mặt Trời chiếu lên mặt hướng về Mặt Trời, ánh phản xạ lúc hoàng hôn sáng hơn bao nhiêu lần? Tìm độ phân cực của ánh sáng phản xạ trong mỗi trường hợp.
:::

::: exercise exr:frs-plates {level=2 kind=computation}
Chồng $N$ tấm thủy tinh, $n = 1{,}5168$, đặt trong chùm sáng tới vuông góc, giữa các tấm là không khí (@fig:frs-exr-plates). (a) Lấy tổng chuỗi các lần nảy bên trong một tấm, và chứng tỏ rằng tấm cho qua $(1 - R)/(1 + R)$. (b) Tính cả mọi lần nảy, chồng tấm cho qua $T_N = (1 - R)/(1 + (2N - 1)R)$. Tìm $T_N$ với $N = 1$, 2, 4 và 8, và so sánh với $(1 - R)^{2N}$. (c) Cần bao nhiêu tấm để ánh sáng giảm một nửa, khi tính và khi không tính các lần nảy?

::: figure fig:frs-exr-plates {fig=e3-06-exr-plates width=0.8}
Chồng bốn tấm thủy tinh trong chùm sáng. Mỗi bề mặt trong tám bề mặt phản xạ một phần ánh sáng. Một phần ánh sáng phản xạ nảy ngược về phía cảm biến và cộng vào ánh sáng đi qua. Hình vẽ chùm sáng nghiêng đi để các chùm tách nhau.
:::
:::
