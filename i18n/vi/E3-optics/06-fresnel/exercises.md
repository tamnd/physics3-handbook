---
title: Bài tập
source: content/E3-optics/06-fresnel/exercises.md
source_hash: "682d3219"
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

## Góc Brewster

::: exercise exr:frs-brewster-pairs {level=1 kind=computation}
(a) Tìm góc Brewster với ánh sáng đi từ nước, $n = 1{,}333$, vào thủy tinh, $n = 1{,}517$, và với ánh sáng đi từ thủy tinh vào nước. Chứng tỏ rằng tổng hai góc bằng $90^\circ$. (b) Tìm góc Brewster với ánh sáng từ không khí tới kim cương, $n = 2{,}417$. (c) Giải thích vì sao không có góc nào mà ở đó bề mặt không phản xạ ánh sáng s.
:::

::: exercise exr:frs-brewster-proof {level=2 kind=derivation}
(a) Dùng định luật Snell để chứng tỏ rằng $\sin\theta_2 = \cos\theta_1$ khi $\tan\theta_1 = n_2/n_1$. Sau đó, từ @eq:frs-p và không dùng định luật tang, chứng tỏ rằng $r_\mathrm{p} = 0$ ở góc này. (b) Chứng tỏ rằng $t_\mathrm{p} = n_1/n_2$ ở góc Brewster. (c) Dùng @eq:frs-rt để chứng tỏ rằng $T_\mathrm{p} = 1$, đúng như phải thế.
:::

::: exercise exr:frs-sunglasses {level=2 kind=context}
Mặt Trời ở độ cao $20^\circ$ trên đường chân trời, phía trên mặt hồ lặng, $n = 1{,}3334$. Ánh nắng gặp mặt nước ở $70^\circ$ so với pháp tuyến, và $\theta_2 = 44{,}808^\circ$. (a) Tìm $R_\mathrm{s}$, $R_\mathrm{p}$ và độ phân cực của ánh chói. (b) Kính râm phân cực lí tưởng cho qua trường thẳng đứng. Kính loại bỏ bao nhiêu phần ánh chói? (c) So sánh với ánh chói ở góc Brewster, và cho biết kính có tác dụng tốt nhất khi Mặt Trời ở độ cao nào.
:::

::: exercise exr:frs-brewster-window {level=2 kind=computation}
Cửa sổ của laser heli-neon là bản thủy tinh N-BK7 dày \qty{3.0}{mm}, với $n = 1{,}51509$ ở \qty{632.8}{nm} (@fig:frs-exr-brewster-window). (a) Tìm góc Brewster và góc của chùm tia bên trong bản. (b) Tìm $R_\mathrm{s}$ ở mỗi bề mặt. Ống có hai cửa sổ, và trong một vòng đi về, ánh sáng qua mỗi cửa sổ hai lần. Sau một vòng đi về, còn lại bao nhiêu phần ánh sáng s? (c) Dùng @eq:rfr-plate để tìm độ dời ngang của chùm tia do bản gây ra.

::: figure fig:frs-exr-brewster-window {fig=e3-06-exr-brewster-window width=0.8}
Bản dày $t$ đặt trong chùm laser ở góc Brewster. Chùm tia khúc xạ ở góc $\theta_2$ bên trong, đi ra song song với hướng ban đầu, và bị dời ngang một đoạn $s$. Ánh sáng p đi qua hai bề mặt mà không mất gì, còn một phần ánh sáng s phản xạ ở mỗi bề mặt.
:::
:::

::: exercise exr:frs-pile-derive {level=3 kind=derivation}
(a) Hai lớp không hấp thụ cho qua $T_1$ và $T_2$, và phản xạ $R_1 = 1 - T_1$ và $R_2 = 1 - T_2$. Cộng công suất của mọi lần nảy giữa hai lớp, và chứng tỏ rằng cả hai lớp cho qua $T_1T_2/(1 - R_1R_2)$. (b) Chứng tỏ rằng $m$ bề mặt, mỗi bề mặt có độ phản xạ $R$, cho qua $(1 - R)/(1 + (m - 1)R)$. Dùng phép quy nạp theo $m$. Với $m = 2N$, đây là @eq:frs-pile. (c) Cần bao nhiêu bản kính ở góc Brewster của thủy tinh, với $R_\mathrm{s} = 0{,}1553$, để ánh sáng đi qua có độ phân cực 0,9?
:::

## Bên trong phản xạ toàn phần

::: exercise exr:frs-tir-water {level=1 kind=computation}
Ánh sáng trong nước, $n = 1{,}3334$, gặp mặt phân cách với không khí ở $60^\circ$. (a) Kiểm tra rằng ánh sáng bị phản xạ toàn phần. (b) Tìm $\delta_\mathrm{s}$, $\delta_\mathrm{p}$ và hiệu $\Delta$ của chúng từ @eq:frs-tir-phase. (c) Kiểm tra $\Delta$ bằng @eq:frs-tir-delta.
:::

::: exercise exr:frs-rhomb-silica {level=2 kind=computation}
Khối thoi bằng silica nung chảy, $n = 1{,}4570$, được dùng để biến ánh sáng phân cực thẳng thành ánh sáng phân cực tròn. (a) Tìm hiệu $\Delta$ lớn nhất mà một lần phản xạ toàn phần có thể tạo ra, và góc ứng với hiệu đó. (b) Giải thích vì sao hai lần phản xạ không thể cho $90^\circ$. (c) Tìm các góc mà ở đó ba lần phản xạ, mỗi lần có $\Delta = 30^\circ$, cho $90^\circ$. Bạn sẽ chọn góc nào trong hai góc cho lăng kính ngắn?
:::

::: exercise exr:frs-tirf {level=2 kind=context}
Kính hiển vi huỳnh quang phản xạ toàn phần chiếu sáng tế bào từ bên dưới qua lá kính, $n = 1{,}518$ (@fig:frs-exr-tirf). Tế bào nằm trong nước, $n = 1{,}333$, và ánh sáng có bước sóng \qty{488}{nm}. (a) Tìm góc giới hạn phản xạ toàn phần từ thủy tinh vào nước. (b) Ở $65^\circ$, tìm độ dài mà sau đó độ rọi năng lượng trong nước giảm $e$ lần. (c) Ở \qty{100}{nm} và \qty{1}{\micro m} trong nước, còn lại bao nhiêu phần độ rọi năng lượng tại mặt kính? Giải thích vì sao kính hiển vi thấy đáy tế bào chứ không thấy bên trong tế bào.

::: figure fig:frs-exr-tirf {fig=e3-06-exr-tirf width=0.8}
Tế bào trên lá kính, nhìn từ bên cạnh và không theo tỉ lệ. Ánh sáng gặp mặt phân cách từ thủy tinh vào nước ở góc quá góc giới hạn và phản xạ toàn phần. Trường phù du chỉ chiếu sáng một lớp nước mỏng, nơi có đáy tế bào.
:::
:::

::: exercise exr:frs-fingerprint {level=2 kind=context}
Máy đọc vân tay chiếu ánh sáng qua lăng kính thủy tinh, $n = 1{,}52$, tới mặt đặt ngón tay, ở $45^\circ$ so với pháp tuyến (@fig:frs-exr-fingerprint). Camera ghi ánh sáng phản xạ. (a) Tìm góc giới hạn phản xạ toàn phần của thủy tinh tiếp giáp không khí, và tiếp giáp da có $n = 1{,}40$. Những phần nào của mặt lăng kính phản xạ toàn phần? (b) Tìm độ dài suy giảm của trường trong không khí với ánh sáng \qty{550}{nm}. (c) Các rãnh giữa các đường vân sâu khoảng \qty{50}{\micro m}. Dùng @eq:frs-ftir để chứng tỏ rằng không có ánh sáng nào vượt qua các rãnh. Giải thích vì sao các đường vân hiện màu tối trong ảnh.

::: figure fig:frs-exr-fingerprint {fig=e3-06-exr-fingerprint width=0.8}
Ngón tay trên mặt lăng kính, nhìn từ bên cạnh và không theo tỉ lệ. Ánh sáng gặp mặt lăng kính ở $45^\circ$. Dưới rãnh da, ánh sáng phản xạ toàn phần về phía camera. Dưới đường vân, da chạm vào thủy tinh, và ánh sáng đi vào da.
:::
:::

## Thực hành: góc Brewster từ màn hình

::: exercise exr:frs-lab-height {level=2 kind=computation}
Trong bài thực hành ở @sec:frs-brewster-lab, một bạn đứng ở $x = \qty{50.0}{cm}$ và thấy ảnh phản xạ tối nhất ở $h = \qty{33.0}{cm}$. (a) Tìm $n$ và $\theta_\mathrm{B}$. (b) Các độ cao bạn đọc được tản mát \qty{2.0}{cm} giữa các lần đọc. Bạn cần bao nhiêu số đọc để sai số của $n$ là 0,02? (c) Vì sao các số đọc nên lần lượt đi từ trên xuống và từ dưới lên?
:::
