---
title: Góc Brewster
source: content/E3-optics/06-fresnel/04-frs-brewster.md
source_hash: "79dbf57c"
translator: agent
reviewed_by: ""
---

Xoay tấm phân cực trước ánh chói trên mặt hồ, và ở một góc nhìn, ánh chói gần như tắt hẳn. Định luật tang ở @eq:frs-sine-forms cho thấy $r_\mathrm{p} = 0$ khi $\theta_1 + \theta_2 = 90^\circ$. Mục này tìm góc đó và giải thích nó bằng các electron trong thủy tinh. Sau đó mục đưa góc này vào kính râm, laser và kính phân cực kiểu cũ.

## Tìm góc

Thay $\theta_2 = 90^\circ - \theta_1$ vào định luật Snell. Khi đó $n_1\sin\theta_1 = n_2\sin(90^\circ - \theta_1) = n_2\cos\theta_1$, và tỉ số của sin với cos là tang.

::: definition def:frs-brewster-angle (Góc Brewster)
**Góc Brewster** $\theta_\mathrm{B}$ là góc tới mà ở đó bề mặt không phản xạ ánh sáng phân cực p. Với ánh sáng đi từ vật liệu có chiết suất $n_1$ vào vật liệu có chiết suất $n_2$,
$$ \tan\theta_\mathrm{B} = \frac{n_2}{n_1} . $$ {#eq:frs-brewster}
Ở góc này, tia phản xạ và tia khúc xạ vuông góc với nhau.
:::

Ánh sáng từ phía bên kia gặp cùng bề mặt ở góc $\theta'_\mathrm{B}$, với $\tan\theta'_\mathrm{B} = n_1/n_2$. Tổng hai góc bằng $90^\circ$, nên $\theta'_\mathrm{B}$ là góc khúc xạ của ánh sáng tới ở $\theta_\mathrm{B}$. Chùm tia gặp tấm kính hai mặt song song ở góc Brewster cũng gặp mặt thứ hai ở góc Brewster của mặt đó. Vậy ánh sáng p đi qua cả tấm kính mà hoàn toàn không bị phản xạ.

Sóng s vẫn phản xạ ở $\theta_\mathrm{B}$. Với $\theta_1 + \theta_2 = 90^\circ$, định luật sin ở @eq:frs-sine-forms cho $r_\mathrm{s} = -\sin(2\theta_\mathrm{B} - 90^\circ) = \cos 2\theta_\mathrm{B}$. Vậy ánh sáng phản xạ ở góc Brewster hoàn toàn là ánh sáng s, dù ánh sáng tới thế nào. Vì thế Brewster gọi nó là góc phân cực.

::: example ex:frs-brewster (Góc Brewster của nước và của thủy tinh)
Tìm góc Brewster với ánh sáng từ không khí tới nước có $n = 1{,}3334$ và tới thủy tinh có $n = 1{,}5168$. Tìm góc khúc xạ và $R_\mathrm{s}$ ở góc này, và độ phản xạ với ánh sáng không phân cực.

*Ước lượng.* $\tan 45^\circ = 1$ và $\tan 60^\circ = 1{,}73$, nên với chiết suất từ 1,3 đến 1,5, góc nằm giữa $50^\circ$ và $60^\circ$. Nước có chiết suất nhỏ hơn, nên có góc nhỏ hơn.

*Lời giải.* Với nước, $\theta_\mathrm{B} = \arctan 1{,}3334 = 53{,}131^\circ$ và $\theta_2 = 90^\circ - \theta_\mathrm{B} = 36{,}869^\circ$. Khi đó $r_\mathrm{s} = \cos 106{,}262^\circ = -0{,}28005$ và $R_\mathrm{s} = 0{,}07843$. Với thủy tinh, $\theta_\mathrm{B} = \arctan 1{,}5168 = 56{,}604^\circ$ và $\theta_2 = 33{,}396^\circ$. Khi đó $r_\mathrm{s} = \cos 113{,}208^\circ = -0{,}39406$ và $R_\mathrm{s} = 0{,}15529$. Ánh sáng không phân cực mang một nửa công suất dưới dạng ánh sáng s, và $R_\mathrm{p} = 0$. Vậy $R = \tfrac12 R_\mathrm{s}$: 0,0392 với nước và 0,0776 với thủy tinh.

*Kiểm tra.* Định luật Snell với nước: $\sin 53{,}131^\circ = 0{,}80000$ và $1{,}3334 \times \sin 36{,}869^\circ = 1{,}3334 \times 0{,}60000 = 0{,}80004$. Các góc này khớp với các điểm không của $R_\mathrm{p}$ ở @fig:frs-reflectance, $53{,}1^\circ$ và $56{,}6^\circ$.
:::

Chiết suất thay đổi chút ít theo màu, nên $\theta_\mathrm{B}$ cũng vậy. Thủy tinh N-BK7 có $n = 1{,}52238$ trong ánh sáng lam ở \qty{486.1}{nm} và 1,51432 trong ánh sáng đỏ ở \qty{656.3}{nm} [@schott2014nbk7]. Góc Brewster của loại thủy tinh này chỉ dời từ $56{,}70^\circ$ tới $56{,}56^\circ$. Vậy một góc dùng được cho cả vùng khả kiến.

## Các electron trong thủy tinh

Công thức Fresnel cho ra góc này, nhưng vì sao sóng p có góc tối còn sóng s thì không? Bức tranh về các electron cho biết lí do. Sóng truyền qua làm các electron trong thủy tinh dao động dọc theo trường $\mathbf{E}$ của sóng. Các electron gần bề mặt phát ra sóng phản xạ. Điện tích dao động không phát ánh sáng dọc theo phương dao động (@sec:pol-nature).

Với ánh sáng s, các electron dao động dọc theo $y$, vuông góc với mọi tia trong mặt phẳng tới. Vì thế chúng luôn phát ánh sáng theo tia phản xạ. Với ánh sáng p, chúng dao động trong mặt phẳng tới, vuông góc với tia khúc xạ (@fig:frs-dipole). Tia phản xạ đi ra ở góc $\theta_1$, phía bên kia pháp tuyến. Khi $\theta_1 + \theta_2 = 90^\circ$, tia này nằm dọc theo phương dao động, nơi các electron không phát gì.

::: figure fig:frs-dipole {fig=e3-06-dipole width=1}
Các electron dao động gần bề mặt phát ra sóng phản xạ. (a) Khi không ở góc Brewster, các electron trong thủy tinh dao động vuông góc với tia khúc xạ. Một phần ánh sáng của chúng đi theo tia phản xạ. (b) Ở góc Brewster, tia phản xạ sẽ nằm dọc theo phương dao động, nơi điện tích dao động không phát ánh sáng. Các thùy cho biết mỗi electron phát bao nhiêu ánh sáng theo mỗi hướng.
:::

Bức tranh này không phải là phép dẫn, nhưng cho đúng góc và giải thích vì sao chỉ ánh sáng p có góc tối. Các electron quan trọng là các electron trong vật liệu, chịu tác dụng của trường đã đi vào vật liệu.

## Ánh chói và kính râm

Mặt hồ, mặt đường ướt và nắp capô ô tô đều có bề mặt nằm ngang, với mặt phẳng tới thẳng đứng. Trường của ánh sáng s vuông góc với mặt phẳng này, nên nằm ngang. Khi Mặt Trời ở độ cao $36{,}9^\circ$ trên đường chân trời, ánh sáng gặp mặt hồ ở $53{,}1^\circ$ so với pháp tuyến. Khi đó ánh chói hoàn toàn nằm ngang. Ánh chói mang 3,9 phần trăm ánh nắng chiếu xuống nước, như @ex:frs-brewster đã tìm.

Kính râm phân cực cho qua trường thẳng đứng, nên kính lí tưởng chặn toàn bộ ánh chói này. Kính vẫn cho qua một nửa ánh sáng từ những hòn đá dưới nước. Vì thế người câu cá đeo loại kính này để thấy cá. Ở các góc khác, ánh chói chỉ phân cực một phần và kính loại bỏ ít hơn. Dù vậy, ở $60^\circ$ kính vẫn loại bỏ 96 phần trăm (@ex:frs-water60).

Người chụp ảnh dùng cùng mẹo này với kính lọc phân cực trên ống kính. Tủ kính cửa hàng nhìn ở khoảng $56^\circ$ so với pháp tuyến chỉ phản xạ ánh sáng s. Kính lọc xoay để cho qua trường p sẽ loại bỏ ảnh phản xạ, và hàng hóa sau tấm kính hiện ra. Nhìn dọc theo pháp tuyến, tủ kính phản xạ hai phân cực như nhau, và không kính lọc nào giúp được.

## Cửa sổ của laser

Laser heli-neon giữ khí trong ống thủy tinh đặt giữa hai gương. Ánh sáng chạy tới chạy lui qua khí nhiều lần, và mỗi lượt chỉ mạnh thêm vài phần trăm. Mỗi đầu ống được đóng bằng một cửa sổ. Khi tới vuông góc, bốn bề mặt cửa sổ làm mất khoảng 16 phần trăm mỗi lượt, nhiều hơn phần khí bù vào. Vì thế các cửa sổ được nghiêng tới góc Brewster (@fig:frs-laser-window).

Silica nung chảy có $n = 1{,}4570$ ở \qty{632.8}{nm} [@malitson1965], nên $\theta_\mathrm{B} = 55{,}54^\circ$. Ánh sáng p đi qua cả hai cửa sổ mà không hao hụt. Ánh sáng s mất $R_\mathrm{s} = 0{,}1293$ ở mỗi bề mặt trong bốn bề mặt. Sau một lượt chỉ còn $(1 - 0{,}1293)^4 = 0{,}575$ ánh sáng s, nên chỉ ánh sáng p mạnh lên. Chùm tia đi ra qua gương bị phân cực thẳng, với trường nằm trong mặt phẳng nghiêng.

::: figure fig:frs-laser-window {fig=e3-06-laser-window width=1}
Laser khí với các cửa sổ Brewster, nhìn từ bên cạnh và không theo tỉ lệ. (a) Ống khí giữa hai gương. Mỗi cửa sổ được nghiêng để chùm tia gặp nó ở góc Brewster. (b) Một cửa sổ. Ánh sáng p, với trường nằm trong mặt phẳng trang giấy, đi qua cả hai bề mặt mà không hao hụt. Ánh sáng s, với trường vuông góc với trang giấy, mất khoảng 13 phần trăm ở mỗi bề mặt.
:::

## Chồng bản kính

Trước khi có tấm phân cực, người ta tạo ánh sáng phân cực bằng chồng bản kính mỏng đặt ở góc Brewster. Ánh sáng p đi qua mọi bề mặt mà không mất gì. Mỗi bề mặt phản xạ phần $R_\mathrm{s}$ của ánh sáng s. Các lần nảy giữa các bề mặt lại đưa một phần ánh sáng đó về phía trước. @exr:frs-plates đã cho tổng với $N$ bản, nên phần ánh sáng s đi qua là
$$ T_{\mathrm{s},N} = \frac{1 - R_\mathrm{s}}{1 + (2N - 1)R_\mathrm{s}} . $$ {#eq:frs-pile}
Theo @eq:pol-degree, ánh sáng đi qua có độ phân cực $P = (1 - T_{\mathrm{s},N})/(1 + T_{\mathrm{s},N})$.

Với thủy tinh ở góc Brewster, $R_\mathrm{s} = 0{,}1553$. Chồng bản kính như vậy hoạt động tốt đến đâu? Một bản cho qua phần $T_{\mathrm{s},1} = 0{,}731$ của ánh sáng s và cho $P = 0{,}155$. Bốn bản cho $T_{\mathrm{s},4} = 0{,}405$ và $P = 0{,}42$. Mười bản cho $T_{\mathrm{s},10} = 0{,}214$ và $P = 0{,}65$ (@fig:frs-pile). Nếu không có các lần nảy, mười bản sẽ chỉ cho qua phần $(1 - 0{,}1553)^{20} = 0{,}034$ của ánh sáng s. Các lần nảy đưa nhiều ánh sáng s về phía trước, nên chồng bản kính phân cực chậm.

::: figure fig:frs-pile {fig=e3-06-pile width=1}
Chồng bản kính ở góc Brewster của thủy tinh, $n = 1{,}5168$. (a) Ánh sáng không phân cực gặp bốn bản ở $56{,}6^\circ$. Ánh sáng p đi qua mọi bề mặt. Một phần ánh sáng s phản xạ ở mỗi bề mặt, nên ánh sáng phản xạ hoàn toàn là ánh sáng s. (b) Độ phân cực của ánh sáng đi qua theo số bản $N$, khi tính các lần nảy theo @eq:frs-pile và khi bỏ qua chúng. Mười bản cho $P = 0{,}65$.
:::

Ánh sáng phản xạ từ chồng bản kính hoàn toàn là ánh sáng s với mọi $N$. Vậy bề mặt thủy tinh ở $56{,}6^\circ$ là kính phân cực hoàn hảo nhờ phản xạ, nhưng là kính yếu. Nó chỉ phản xạ 7,8 phần trăm ánh sáng không phân cực. Tấm phân cực ở @sec:pol-polarizers làm tốt hơn nhiều, chỉ với một lớp mỏng.

::: check chk:frs-brewster
1. Tìm góc Brewster với ánh sáng đi từ nước, $n = 1{,}333$, vào thủy tinh, $n = 1{,}517$.
2. Tìm góc Brewster với ánh sáng trong thủy tinh, $n = 1{,}5168$, gặp mặt phân cách với không khí. So sánh góc này với góc giới hạn phản xạ toàn phần.
3. Cửa sổ phản xạ ánh nắng ở $56^\circ$ so với pháp tuyến. Trường của ánh sáng phản xạ hướng theo phương nào?
4. Vì sao laser heli-neon có cửa sổ Brewster cho ánh sáng phân cực, dù khí trong ống không ưu tiên phân cực nào?
:::
