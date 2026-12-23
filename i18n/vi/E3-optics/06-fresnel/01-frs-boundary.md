---
title: Trường tại mặt phân cách
source: content/E3-optics/06-fresnel/01-frs-boundary.md
source_hash: "7c6aeed6"
translator: agent
reviewed_by: ""
---

Ánh sáng gặp tấm kính thì tách thành sóng phản xạ và sóng truyền qua. Điều gì quyết định cách ánh sáng chia ra? Sóng mang điện trường và từ trường. Tại bề mặt, các trường này phải tuân theo vài quy tắc suy ra từ các phương trình Maxwell. Mục này tìm các quy tắc đó, rồi rút ra kết quả đầu tiên: hai định luật của Chương 2.

## Hai loại phân cực

Đặt mặt phân cách trong mặt phẳng $z = 0$, với chiết suất $n_1$ ở phía $z < 0$ và $n_2$ ở phía $z > 0$. Sóng phẳng tới từ phía thứ nhất, với vectơ sóng hợp với pháp tuyến góc $\theta_1$. Vectơ sóng và pháp tuyến nằm trong một mặt phẳng, gọi là mặt phẳng tới, và ta chọn nó là mặt phẳng $xz$. Chương 2 đã chỉ ra rằng tia phản xạ và tia khúc xạ cũng nằm trong mặt phẳng này (@sec:rfr-snell).

Trường $\mathbf{E}$ của sóng vuông góc với vectơ sóng, nhưng có thể chỉ theo bất kì hướng nào vuông góc với tia. Hãy tách trường thành hai phần. Ánh sáng có $\mathbf{E}$ vuông góc với mặt phẳng tới, tức dọc theo $y$, có **phân cực s**. Chữ s lấy từ tiếng Đức *senkrecht*, nghĩa là vuông góc. Ánh sáng có $\mathbf{E}$ nằm trong mặt phẳng tới có **phân cực p**, chữ p lấy từ parallel, nghĩa là song song. Mọi trạng thái phân cực khác là tổng của phần s và phần p, như ở @sec:pol-states. Ánh sáng không phân cực mang công suất bằng nhau ở hai phần.

Phép đối xứng gương qua mặt phẳng tới giữ nguyên toàn bộ bài toán. Phép đối xứng này đảo chiều trường s và giữ nguyên trường p. Vì vậy sóng s chỉ tạo ra sóng s, sóng p chỉ tạo ra sóng p, và ta có thể xét riêng hai trường hợp. Với mỗi sóng, ta chọn một hướng quy chiếu của $\mathbf{E}$ (@fig:frs-sp). Biên độ dương nghĩa là $\mathbf{E}$ chỉ theo mũi tên trên hình vào lúc pha của sóng bằng không. Biên độ âm nghĩa là trường chỉ theo chiều ngược lại.

::: figure fig:frs-sp {fig=e3-06-sp width=1}
Sóng tới I, sóng phản xạ R và sóng truyền qua T tại mặt phân cách, với mặt phẳng tới là mặt trang giấy. (a) Phân cực s: $\mathbf{E}$ của mỗi sóng chỉ ra khỏi trang giấy, dọc theo $y$, còn $\mathbf{H}$ nằm trong trang giấy. (b) Phân cực p: $\mathbf{E}$ của mỗi sóng nằm trong trang giấy, dọc theo các mũi tên. $\mathbf{H}$ chỉ ra khỏi trang giấy với I và T, và chỉ vào trang giấy với R. Khi tới vuông góc, ba mũi tên $\mathbf{E}$ ở (b) đều chỉ cùng một hướng dọc theo bề mặt.
:::

## Điều kiện biên

Hãy hình dung vòng chữ nhật dẹt cắt ngang bề mặt (@fig:frs-loop). Hai cạnh dài, độ dài $\ell$, chạy dọc theo bề mặt, mỗi cạnh nằm trong một vật liệu. Hai cạnh ngắn, độ dài $h$, cắt ngang bề mặt. Định luật Faraday, @eq:mxw-int-faraday, nói rằng tích phân đường của $\mathbf{E}$ quanh vòng bằng $-\mathrm{d}\Phi_B/\mathrm{d}t$. Giờ cho $h$ tiến tới không trong khi giữ nguyên $\ell$. Diện tích của vòng tiến tới không, và từ thông qua vòng cũng vậy, vì $\mathbf{B}$ vẫn hữu hạn. Hai cạnh ngắn cũng không đóng góp gì. Vậy $E_{\parallel 1}\,\ell - E_{\parallel 2}\,\ell = 0$, trong đó $E_\parallel$ là phần của $\mathbf{E}$ dọc theo các cạnh dài.

::: figure fig:frs-loop {fig=e3-06-loop width=0.7}
Vòng dẹt cắt ngang mặt phân cách giữa vật liệu 1 và vật liệu 2. Hai cạnh dài, độ dài $\ell$, nằm dọc theo bề mặt, mỗi cạnh ở một phía. Hai cạnh ngắn, chiều cao $h$, cắt ngang bề mặt. Khi $h$ tiến tới không, thông lượng qua vòng tiến tới không, và tích phân đường chỉ còn trên hai cạnh dài.
:::

Cũng vòng đó dùng được cho từ trường. Trong môi trường vật chất, định luật Ampère-Maxwell có dạng $\oint \mathbf{H}\cdot\mathrm{d}\boldsymbol{\ell} = I_\text{f,enc} + \mathrm{d}\Phi_D/\mathrm{d}t$ (@sec:mxw-matter). Thủy tinh và nước không có lớp dòng điện tự do nào trên bề mặt. Vì vậy khi $h$ tiến tới không, dòng điện tự do qua vòng và thông lượng của $\mathbf{D}$ đều tiến tới không. Do đó phần của $\mathbf{H}$ dọc theo bề mặt là như nhau ở hai phía. Xoay vòng trong bề mặt, ta được cùng kết quả cho mọi hướng dọc theo bề mặt.

::: definition def:frs-boundary-conditions (Điều kiện biên của ánh sáng)
**Điều kiện biên của ánh sáng** áp dụng cho mặt phân cách giữa hai vật liệu không có điện tích hay dòng điện tự do. Phần của $\mathbf{E}$ và của $\mathbf{H}$ dọc theo bề mặt là như nhau ở hai phía,
$$ \mathbf{E}_{\parallel 1} = \mathbf{E}_{\parallel 2} , \qquad \mathbf{H}_{\parallel 1} = \mathbf{H}_{\parallel 2} . $$ {#eq:frs-boundary}
Ở phía thứ nhất, trường là tổng của trường tới và trường phản xạ. Ở phía thứ hai, đó là trường truyền qua.
:::

Hộp nhỏ cắt ngang bề mặt và định luật Gauss cho thêm hai quy tắc, về phần của $\mathbf{D}$ và $\mathbf{B}$ theo pháp tuyến. Với sóng phẳng, hai quy tắc này suy ra từ hai quy tắc trên, nên ta không cần đến chúng. Thủy tinh và nước không có từ tính, nên trong chúng $\mathbf{H} = \mathbf{B}/\mu_0$.

Để dùng @eq:frs-boundary, ta cần $\mathbf{H}$ của sóng phẳng trong vật liệu. Sóng truyền với tốc độ $v = c/n$, và E1 đã tìm được $E = vB$ cho sóng (@eq:emw-step-faraday). Vậy $B_0 = nE_0/c$, và
$$ H_0 = \frac{n E_0}{\mu_0 c} = n\,\varepsilon_0 c\,E_0 , \qquad \mu_0 c = \qty{376.73}{\ohm} . $$ {#eq:frs-h}
Trường $\mathbf{H}$ vuông góc với $\mathbf{E}$ và với vectơ sóng, dọc theo $\hat{\mathbf{k}}\times\mathbf{E}$. Ánh sáng Mặt Trời trong không khí, với $E_0 = \qty{1.01}{kV/m}$, có $H_0 = \qty{2.68}{A/m}$. Trong thủy tinh có $n = 1{,}5$, cùng $E_0$ đó đi kèm từ trường mạnh hơn 1,5 lần.

## Pha phải khớp

Các điều kiện phải đúng tại mọi điểm của bề mặt và tại mọi thời điểm. Mỗi sóng biến thiên theo $e^{i(\omega t - \mathbf{k}\cdot\mathbf{r})}$, nên trên bề mặt $z = 0$ pha của sóng là $\omega t - k_x x$. Ở phía thứ nhất có hai sóng cộng lại, và tổng phải bằng sóng truyền qua với mọi $x$ và mọi $t$. Điều này chỉ xảy ra khi cả ba sóng có cùng $\omega$ và cùng $k_x$. Nếu không, pha của chúng lệch dần nhau dọc theo bề mặt hay theo thời gian. Khi đó các trường có thể khớp tại một điểm nhưng không khớp tại điểm bên cạnh.

Cùng $\omega$ nghĩa là màu không đổi khi phản xạ hay khúc xạ. Cùng $k_x$, với $k = n\omega/c$, nghĩa là
$$ n_1\sin\theta_1 = n_1\sin\theta_\mathrm{r} = n_2\sin\theta_2 . $$
Đẳng thức thứ nhất là định luật phản xạ, @eq:rfr-reflection, và đẳng thức thứ hai là định luật Snell, @eq:rfr-snell. Cả hai định luật đều suy ra từ sự khớp pha, không cần đến chi tiết của các trường. Mọi sóng đều tuân theo chúng tại mặt phân cách phẳng, dù đó là ánh sáng, âm thanh hay sóng trên mặt nước.

Trên hình vẽ, đỉnh sóng của ba sóng gặp bề mặt với cùng một khoảng cách, gọi là vết $\Lambda$ ở @fig:frs-phase-match. Sóng tới cho $\Lambda = \lambda_1/\sin\theta_1$, và sóng truyền qua cho $\Lambda = \lambda_2/\sin\theta_2$, với $\lambda_1$ và $\lambda_2$ là bước sóng trong hai vật liệu. Sóng trong thủy tinh ngắn hơn, nên phải đi dốc hơn để giữ nhịp với các đỉnh sóng trên bề mặt.

::: figure fig:frs-phase-match {fig=e3-06-phase-match width=0.85}
Đỉnh sóng của sóng tới, sóng phản xạ và sóng truyền qua gặp mặt phân cách tại cùng những điểm. Khoảng cách giữa các điểm này dọc theo bề mặt là vết $\Lambda$. Sóng trong thủy tinh ngắn hơn, nên hợp với pháp tuyến góc nhỏ hơn.
:::

::: example ex:frs-trace (Vết của chùm laser trên thủy tinh)
Ánh sáng đỏ \qty{633}{nm} trong không khí gặp thủy tinh có $n = 1{,}51509$ dưới góc $60^\circ$. Tìm vết $\Lambda$, góc $\theta_2$ và bước sóng trong thủy tinh. Kiểm tra rằng các đỉnh sóng truyền qua giữ đúng nhịp trên bề mặt.

*Ước lượng.* $\sin 60^\circ$ nhỏ hơn 0,9 một chút, nên $\Lambda$ vào khoảng $633/0{,}87 \approx \qty{730}{nm}$, dài hơn bước sóng một chút.

*Lời giải.* $\Lambda = 633/\sin 60^\circ = \qty{730.93}{nm}$. Định luật Snell cho $\sin\theta_2 = 0{,}86603/1{,}51509 = 0{,}57160$, nên $\theta_2 = 34{,}862^\circ$. Bước sóng trong thủy tinh là $\lambda_2 = 633/1{,}51509 = \qty{417.80}{nm}$.

*Kiểm tra.* $\lambda_2/\sin\theta_2 = 417{,}80/0{,}57160 = \qty{730.93}{nm}$, đúng bằng vết trong không khí.
:::

::: check chk:frs-boundary
1. Chùm sáng đi trong mặt phẳng nằm ngang và gặp cửa sổ thẳng đứng. Trường $\mathbf{E}$ của chùm sáng thẳng đứng. Ánh sáng có phân cực s hay phân cực p?
2. Những phần nào của $\mathbf{E}$ và $\mathbf{H}$ là như nhau ở hai phía của mặt phân cách giữa thủy tinh và không khí?
3. Sóng trong nước, $n = 1{,}333$, có $E_0 = \qty{50}{V/m}$. Tìm $H_0$.
4. Vì sao sóng phản xạ và sóng truyền qua phải có tần số của sóng tới?
:::
