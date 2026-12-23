---
title: Độ phản xạ và độ truyền qua
source: content/E3-optics/06-fresnel/03-frs-energy.md
source_hash: "36c0154a"
translator: agent
reviewed_by: ""
---

Khi tới vuông góc, mặt thứ nhất của tấm kính cho qua phần trường $t = 0{,}795$ của ánh sáng tới, và $t^2$ chỉ bằng 0,63. Thế nhưng cửa sổ trông gần như trong suốt, và máy đo ánh sáng đặt phía sau đọc được khoảng 92 phần trăm. Phần công suất còn lại ở đâu? Máy dò và mắt phản ứng với công suất, không phải với trường. Mục này đổi các hệ số Fresnel thành các tỉ lệ công suất.

## Các tỉ lệ công suất

::: definition def:frs-reflectance (Độ phản xạ và độ truyền qua)
**Độ phản xạ** $R$ của bề mặt là tỉ lệ công suất tới mà sóng phản xạ mang đi. **Độ truyền qua** $T$ là tỉ lệ mà sóng truyền qua mang vào vật liệu thứ hai. Với bề mặt không hấp thụ chút nào, $R + T = 1$.
:::

Độ rọi năng lượng của sóng trong vật liệu suy ra từ @eq:emw-intensity, $I = E_0B_0/(2\mu_0)$. Với $B_0 = nE_0/c$, độ rọi năng lượng bằng
$$ I = \tfrac{1}{2}\,n\,\varepsilon_0 c\,E_0^2 . $$ {#eq:frs-irradiance}
Với cùng điện trường, sóng trong thủy tinh mang công suất gấp 1,5 lần sóng trong không khí. Lí do là từ trường của sóng mạnh hơn 1,5 lần.

Độ rọi năng lượng là công suất trên mỗi đơn vị diện tích tiết diện của chùm sáng. Chùm sáng chiếu xiên trải ra trên mảng bề mặt rộng hơn (@fig:frs-beam-area). Xét mảng bề mặt có diện tích $A$. Chùm tới và chùm phản xạ đi qua mảng đó có tiết diện ngang $A\cos\theta_1$, còn chùm truyền qua có tiết diện ngang $A\cos\theta_2$.

::: figure fig:frs-beam-area {fig=e3-06-beam-area width=0.8}
Chùm sáng gặp mặt phân cách dưới góc $\theta_1$ và chiếu sáng mảng diện tích $A$. Chùm tới và chùm phản xạ có tiết diện $A\cos\theta_1$, còn chùm truyền qua có tiết diện $A\cos\theta_2$. Trong thủy tinh, chùm truyền qua rộng hơn chùm tới, vì $\theta_2 < \theta_1$.
:::

::: derivation der:frs-energy (Độ phản xạ và độ truyền qua từ các hệ số)
Công suất của mỗi chùm bằng độ rọi năng lượng nhân với tiết diện. Với @eq:frs-irradiance,
$$ P_\mathrm{I} = \tfrac12 n_1\varepsilon_0 c\,E_\mathrm{I}^2\,A\cos\theta_1 , \quad P_\mathrm{R} = \tfrac12 n_1\varepsilon_0 c\,E_\mathrm{R}^2\,A\cos\theta_1 , \quad P_\mathrm{T} = \tfrac12 n_2\varepsilon_0 c\,E_\mathrm{T}^2\,A\cos\theta_2 . $$
Chia cho $P_\mathrm{I}$. Các thừa số $\tfrac12\varepsilon_0 cA$ triệt tiêu, và
$$ R = r^2 , \qquad T = \frac{n_2\cos\theta_2}{n_1\cos\theta_1}\,t^2 , $$ {#eq:frs-rt}
với mỗi phân cực. Để kiểm tra $R + T = 1$ với ánh sáng s, viết $a = n_1\cos\theta_1$ và $b = n_2\cos\theta_2$. Khi đó $r_\mathrm{s} = (a - b)/(a + b)$, $t_\mathrm{s} = 2a/(a + b)$, và
$$ R_\mathrm{s} + T_\mathrm{s} = \frac{(a - b)^2 + (b/a)(2a)^2}{(a + b)^2} = \frac{a^2 - 2ab + b^2 + 4ab}{(a + b)^2} = 1 . $$
@exr:frs-energy-p làm tương tự với ánh sáng p.
:::

Khi tới vuông góc, cả hai phân cực đều cho
$$ R = \left(\frac{n_1 - n_2}{n_1 + n_2}\right)^2 , \qquad T = \frac{4n_1n_2}{(n_1 + n_2)^2} . $$ {#eq:frs-normal-rt}
Độ phản xạ không đổi khi đổi chỗ $n_1$ và $n_2$. Thủy tinh có $n = 1{,}5168$ phản xạ $0{,}20534^2 = 0{,}04216$ ánh sáng ở mỗi mặt, từ phía nào cũng vậy. Nước có $n = 1{,}3334$ phản xạ 0,02042, và kim cương có $n = 2{,}417$ phản xạ 0,172. Trường $t' = 1{,}20534$ đi từ thủy tinh ra không khí giờ cho $T' = 1{,}20534^2/1{,}5168 = 0{,}95784$, bằng giá trị từ không khí vào thủy tinh. Trường lớn hơn trong không khí đi kèm chiết suất nhỏ hơn, nên không mang thêm công suất.

## Độ phản xạ theo góc tới

@fig:frs-reflectance vẽ $R_\mathrm{s}$ và $R_\mathrm{p}$ cho thủy tinh và cho nước. Gần pháp tuyến, hai giá trị gần nhau và thay đổi ít cho tới khoảng $30^\circ$. Sau đó $R_\mathrm{s}$ tăng đều, còn $R_\mathrm{p}$ giảm về không rồi tăng lên. Khi tới sát mặt, cả hai đều đạt 1. Ánh sáng không phân cực mang một nửa công suất ở mỗi phần, nên độ phản xạ của ánh sáng này là trung bình, $\tfrac12(R_\mathrm{s} + R_\mathrm{p})$.

::: figure fig:frs-reflectance {fig=e3-06-reflectance width=1}
Các độ phản xạ $R_\mathrm{s}$, $R_\mathrm{p}$ và trung bình của chúng với ánh sáng không phân cực, theo góc tới $\theta_1$, từ không khí. (a) Thủy tinh có $n = 1{,}5168$: 0,042 khi tới vuông góc, $R_\mathrm{p} = 0$ ở $56{,}6^\circ$, và 1 khi tới sát mặt. (b) Nước có $n = 1{,}3334$: 0,020 khi tới vuông góc, và $R_\mathrm{p} = 0$ ở $53{,}1^\circ$. Các chấm đánh dấu góc của các ví dụ.
:::

Vì vậy ánh sáng mà bề mặt phản xạ xiên bị phân cực một phần, với nhiều s hơn p. Mặt nằm ngang có mặt phẳng tới thẳng đứng, và trường của ánh sáng s nằm ngang. Do đó ánh chói từ mặt đường hay mặt hồ chủ yếu phân cực theo phương ngang, như @sec:pol-nature đã thấy.

::: example ex:frs-water60 (Ánh sáng Mặt Trời trên mặt hồ ở góc 60 độ)
Ánh sáng Mặt Trời không phân cực gặp mặt hồ có $n = 1{,}3334$ dưới góc $60^\circ$ so với pháp tuyến. Tìm $R_\mathrm{s}$, $R_\mathrm{p}$ và độ phản xạ với ánh sáng không phân cực. Tìm độ phân cực của ánh sáng phản xạ.

*Ước lượng.* $60^\circ$ gần góc mà ở đó $R_\mathrm{p}$ triệt tiêu, nên ánh chói hầu như chỉ là ánh sáng s. Khi tới vuông góc, nước phản xạ 2 phần trăm, nên ở đây có thể chờ đợi vài phần trăm.

*Lời giải.* Định luật Snell cho $\sin\theta_2 = 0{,}86603/1{,}3334$, nên $\theta_2 = 40{,}503^\circ$. @eq:frs-s và @eq:frs-p cho $r_\mathrm{s} = -0{,}33945$ và $r_\mathrm{p} = 0{,}06564$. Vậy $R_\mathrm{s} = 0{,}11522$ và $R_\mathrm{p} = 0{,}00431$, và ánh sáng không phân cực có $R = 0{,}0598$. Độ phân cực ở @sec:pol-states là
$$ P = \frac{R_\mathrm{s} - R_\mathrm{p}}{R_\mathrm{s} + R_\mathrm{p}} = \frac{0.11091}{0.11953} = 0.928 . $$

*Kiểm tra.* Các kết quả khớp với @fig:frs-reflectance (b). Kính râm chỉ cho qua trường thẳng đứng sẽ loại bỏ 96 phần trăm ánh chói này.
:::

## Cửa sổ ban ngày và ban đêm

Cửa sổ có hai mặt, và ánh sáng nảy qua lại giữa chúng. Tấm kính dày hơn nhiều so với quãng đường mà ánh đèn còn giữ được pha. Vì vậy công suất của các chùm nảy qua lại cộng với nhau, chứ không phải trường của chúng. Chương 7 xét màng mỏng, nơi các trường cộng với nhau. Khi tới vuông góc, tỉ lệ $(1 - R)^2$ đi thẳng qua cả hai mặt. Tỉ lệ $(1 - R)^2R^2$ đi qua sau một lượt đi và về bên trong, với hai lần phản xạ, và cứ thế tiếp tục. Tổng của chuỗi này là
$$ T_\text{tấm} = \frac{(1 - R)^2}{1 - R^2} = \frac{1 - R}{1 + R} , \qquad R_\text{tấm} = \frac{2R}{1 + R} . $$ {#eq:frs-sheet}
Với thủy tinh, $T_\text{tấm} = 0{,}919$ và $R_\text{tấm} = 0{,}081$. Cửa sổ cho qua khoảng 92 phần trăm ánh sáng và phản xạ khoảng 8 phần trăm, cả ban ngày lẫn ban đêm.

Vậy vì sao ban đêm cửa sổ là tấm gương? Căn phòng sáng đèn có độ rọi vài trăm lux, và cửa sổ gửi lại cho bạn khoảng 8 phần trăm ánh sáng của phòng. Ban ngày, đường phố bên ngoài được chiếu sáng cỡ mười nghìn lux, và 92 phần trăm ánh sáng đó đi qua kính. Ảnh mờ của căn phòng chìm trong đường phố sáng. Nhưng ban đêm đường phố tối, và cũng 8 phần trăm ánh sáng của căn phòng giờ là thứ sáng nhất trên mặt kính. Sự phản xạ không mạnh lên, mà ánh sáng từng che lấp nó đã biến mất.

Tấm kính ở @fig:frs-predict phản xạ $R_\text{tấm} = 0{,}081$ dọc theo pháp tuyến. Ở $85^\circ$, riêng mặt thứ nhất đã phản xạ 0,61 ánh sáng không phân cực, là trung bình của $R_\mathrm{s} = 0{,}737$ và $R_\mathrm{p} = 0{,}492$. Tính cả hai mặt và các lần nảy, @eq:frs-sheet áp dụng cho từng phân cực cho khoảng 0,75. Ảnh khi tới sát mặt sáng hơn ảnh dọc theo pháp tuyến khoảng chín lần.

## Nhiều bề mặt

Mỗi mặt phân cách giữa không khí và thủy tinh làm mất khoảng 4 phần trăm ánh sáng. Ống kính máy ảnh có nhiều mặt như vậy, và các hao hụt nhân lên với nhau.

::: example ex:frs-lens (Ống kính máy ảnh có tám bề mặt)
Ống kính máy ảnh có bốn thấu kính thủy tinh $n = 1{,}5168$ đặt trong không khí. Ánh sáng đi qua tám bề mặt, gần theo pháp tuyến. Bao nhiêu phần ánh sáng tới được cảm biến? Mỗi bề mặt của ống kính có lớp phủ chỉ phản xạ 0,5 phần trăm. Khi đó bao nhiêu phần ánh sáng đi qua?

*Ước lượng.* Tám lần mất 4 phần trăm lấy đi khoảng một phần ba ánh sáng.

*Lời giải.* Mỗi bề mặt cho qua $1 - R = 0{,}95784$. Bỏ qua ánh sáng nảy qua lại giữa các bề mặt, vì ít ánh sáng như vậy tới cảm biến đúng chỗ. Khi đó $(0{,}95784)^8 = 0{,}708$. Với lớp phủ, $(0{,}995)^8 = 0{,}961$.

*Kiểm tra.* Ống kính không phủ mất khoảng 29 phần trăm, gần với ước lượng. Ánh sáng bị mất không biến đi đâu cả. Một phần nảy qua lại giữa các bề mặt, rồi tới cảm biến thành lớp mờ và thành ảnh ma của những ngọn đèn sáng. Chương 7 giải thích cách lớp phủ mỏng làm giảm phản xạ ở mỗi bề mặt.
:::

::: check chk:frs-energy
1. Tìm độ phản xạ khi tới vuông góc của mặt phân cách giữa nước, $n = 1{,}333$, và thủy tinh, $n = 1{,}517$.
2. Ở $45^\circ$, thủy tinh có $R_\mathrm{s} = 0{,}0960$ và $R_\mathrm{p} = 0{,}0092$. Tìm độ phản xạ với ánh sáng không phân cực.
3. Vì sao hệ số truyền qua $t$ có thể lớn hơn 1 trong khi độ truyền qua $T$ vẫn nhỏ hơn 1?
4. Kính hai lớp gồm hai tấm kính. Ước lượng tỉ lệ ánh sáng mà kính này phản xạ khi tới vuông góc. Giải thích vì sao ban đêm ảnh của căn phòng trên kính này rõ hơn.
:::
