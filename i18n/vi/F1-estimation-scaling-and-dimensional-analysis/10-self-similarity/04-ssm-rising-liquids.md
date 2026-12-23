---
title: Chất lỏng dâng lên và giọt chất lỏng loang ra
source: content/F1-estimation-scaling-and-dimensional-analysis/10-self-similarity/04-ssm-rising-liquids.md
source_hash: "4bb89312"
translator: agent:f1
reviewed_by: ""
---

Nhúng một góc của tờ giấy ăn vào nước màu. Màu leo lên giấy lúc đầu nhanh, rồi càng lúc càng chậm. Bạn đã gặp một mặt chậm dần theo cách này ở @sec:ssm-diffusion, nơi nó đi theo căn bậc hai của thời gian. Ở đây không có phân tử nào khuếch tán. Nước chảy qua các khe hẹp giữa những sợi giấy, được sức căng bề mặt kéo lên và bị độ nhớt giữ lại. Mục này tìm định luật của mặt nước ướt, rồi định luật của một giọt dầu loang ra trên một tấm kính.

## Nước trong một ống hẹp

Bắt đầu với một ống thủy tinh có bán kính trong $r_\text{t}$, đặt thẳng đứng với một đầu nhúng trong nước. Chương 5 đã tìm độ cao nơi nước dừng lại, định luật Jurin trong @sec:bpi-theorem. Ở đây câu hỏi là nước lên tới đó như thế nào. Mặt nước trong ống bị cong, và sức căng bề mặt $\gamma_\mathrm{s}$ kéo nó lên. Khi nước làm ướt thủy tinh với góc tiếp xúc $\theta$, lực kéo cho hiệu áp suất
$$ \Delta p = \frac{2 \gamma_\mathrm{s} \cos\theta}{r_\text{t}} $$ {#eq:ssm-laplace}
qua mặt cong. Áp suất này đẩy cột nước lên trong ống. Độ nhớt $\mu$ của nước cản dòng chảy dọc theo thành ống, và lực cản tăng theo chiều dài của cột nước.

Trước hết xét một cột nước còn ngắn, sao cho trọng lượng của nó nhỏ so với lực kéo. Dòng chảy trong một ống hẹp là dòng chảy Poiseuille, với tốc độ trung bình $r_\text{t}^{2} \Delta p/(8 \mu h)$ cho một cột có độ cao $h$. Tốc độ trung bình này là tốc độ của đỉnh cột, $\mathrm{d}h/\mathrm{d}t$. Thay @eq:ssm-laplace vào:
$$ h\, \frac{\mathrm{d}h}{\mathrm{d}t} = \frac{\gamma_\mathrm{s} r_\text{t} \cos\theta}{4 \mu} . $$
Vế phải là một hằng số, nên $h^{2}$ tăng tỉ lệ với thời gian. Với $h = 0$ tại $t = 0$,
$$ h = \sqrt{\frac{\gamma_\mathrm{s} r_\text{t} \cos\theta}{2 \mu}\, t} . $$ {#eq:ssm-washburn}
Đây là **định luật Lucas và Washburn**. Lucas tìm ra nó năm 1918 [@lucas1918], và Washburn tìm lại nó năm 1921 [@washburn1921].

Nhóm dưới dấu căn có đơn vị của $D$, mét vuông trên giây. Vậy mặt của cột nước đi giống như mặt của đám mực trong @eq:ssm-width, với hệ số $\gamma_\mathrm{s} r_\text{t} \cos\theta/(2\mu)$ thay cho $2D$. Lí do cũng giống như với khuếch tán. Lực đẩy không đổi, còn lực cản tăng tỉ lệ với quãng đường đã đi. Mỗi milimét mới mất nhiều thời gian hơn milimét trước.

Định luật cần thêm một điều kiện. Lúc bắt đầu, nước phải chuyển động được đã, và dòng chảy Poiseuille cần thời gian để hình thành. Với $\rho$ là khối lượng riêng của nước, thời gian khởi đầu này vào khoảng $\rho r_\text{t}^{2}/(8\mu)$. Trước thời điểm đó, quán tính của nước giới hạn sự dâng lên, và @eq:ssm-washburn chỉ đúng sau thời điểm đó. Trong một ống 0,05 mm, thời gian khởi đầu là 0,3 ms, nhưng trong một ống 0,5 mm nó là 31 ms. Đó là lí do các ống trong mục này đều hẹp.

::: example ex:ssm-tube-rise (Nước trong một ống mảnh)
Nước ở 20 °C dâng lên trong một ống thủy tinh sạch có bán kính trong 0,05 mm. Hãy tìm thời gian để nước lên tới 1 cm và thời gian để nước lên tới 4 cm, khi trọng lượng của cột nước còn nhỏ.

*Lời giải.* Với nước, $\gamma_\mathrm{s} = \qty{0.072}{N/m}$ và $\mu = \qty{1.0e-3}{Pa.s}$, và $\theta$ gần bằng không trong thủy tinh sạch. Hệ số của @eq:ssm-washburn là
$$ \frac{\gamma_\mathrm{s} r_\text{t}}{2 \mu} = \frac{\qty{0.072}{N/m} \times \qty{0.05e-3}{m}}{2 \times \qty{1.0e-3}{Pa.s}} = \qty{1.8e-3}{m^2/s} . $$
Với 1 cm, $t = h^{2}/\qty{1.8e-3}{m^2/s} = \qty{0.056}{s}$. Với 4 cm, $t$ tăng theo thừa số $4^{2} = 16$, thành 0,89 s.

*Kiểm tra.* Thời gian khởi đầu $\rho r_\text{t}^{2}/(8\mu)$ là 0,3 ms, nhỏ hơn nhiều so với 0,056 s, nên định luật đúng ngay từ xentimét đầu tiên.
:::

## Trọng lực làm cột nước dừng lại

Khi cột nước dài ra, trọng lượng $w h$ của nó trên mỗi đơn vị diện tích của ống tiến gần tới lực kéo $\Delta p$. Ở đây $w$ là trọng lượng trên mỗi đơn vị thể tích của nước, tức là khối lượng riêng của nó nhân với gia tốc rơi tự do. Áp suất đẩy dòng chảy khi đó là $\Delta p - w h$, và cột nước dừng lại nơi hai đại lượng này bằng nhau. Đó là độ cao Jurin,
$$ h_\text{J} = \frac{2 \gamma_\mathrm{s} \cos\theta}{w r_\text{t}} . $$ {#eq:ssm-jurin}
Khi có trọng lượng, bài toán có một chiều dài riêng, $h_\text{J}$. Nó cũng có một thời gian riêng, thời gian để đi được một phần đáng kể của chiều dài đó. Vậy sự dâng lên chỉ tự đồng dạng khi $h$ nhỏ hơn nhiều so với $h_\text{J}$. Thang thời gian là
$$ \tau_\text{J} = \frac{8 \mu h_\text{J}}{w r_\text{t}^{2}} , $$ {#eq:ssm-tau-jurin}
thời gian mà cột nước cần để dâng lên một khoảng cỡ $h_\text{J}$ với tốc độ lúc đầu.

@fig:ssm-tubes vẽ sự dâng lên trong các ống có bán kính 0,05 mm và 0,1 mm. Trong ống hẹp, $h_\text{J} = \qty{29}{cm}$ và $\tau_\text{J} = \qty{96}{s}$. Với ống rộng, $h_\text{J}$ chỉ bằng một nửa, và $\tau_\text{J}$ ngắn hơn 8 lần, tức là 12 s. Trong giây đầu tiên, ống hẹp không lệch quá 5 % so với @eq:ssm-washburn. Sau 60 s nước đứng ở 22 cm, trong khi @eq:ssm-washburn sẽ cho 33 cm. Lúc đầu ống rộng đầy nhanh hơn, nhưng nó dừng thấp hơn và sớm hơn.

::: figure fig:ssm-tubes {fig=f1-10-tubes width=0.8}
Độ cao của nước trong hai ống thủy tinh sạch theo thời gian, từ phương trình của dòng chảy có tính trọng lượng của cột nước. Nét đứt: định luật Lucas và Washburn, @eq:ssm-washburn. Nét chấm: các độ cao Jurin, 29 cm và 15 cm.
:::

Một tờ giấy ăn là một mớ sợi đan rối, với các khe rộng vài chục micrômét giữa chúng. Nó giống như một bó ống hẹp và cong queo. Định luật giữ dạng $h \propto \sqrt{t}$ của nó. Nhưng hệ số phụ thuộc vào kích thước và hình dạng của các khe, và một cây thước không cho được hệ số đó. Bạn đo nó trong @sec:ssm-wicking-lab. Các khe hẹp cho một $h_\text{J}$ lớn, nên giấy ở trong chế độ tự đồng dạng trong nhiều phút, và một điện thoại quay phim được.

::: example ex:ssm-strip-five (Năm xentimét giấy)
Mặt ướt trong một dải giấy ăn ở cao 1 cm trên mặt nước sau 4 s. Hãy tìm lúc nó ở cao 5 cm trên mặt nước, nếu dải giấy vẫn ở trong chế độ tự đồng dạng.

*Lời giải.* Theo @eq:ssm-washburn, $t$ tăng theo $h^{2}$. Độ cao gấp năm lần cần thời gian gấp $5^{2} = 25$ lần, nên $t = 25 \times \qty{4}{s} = \qty{100}{s}$. Không cần biết hệ số. Một số đọc cố định hệ số, và định luật cho mọi thời điểm khác.

*Kiểm tra.* Mặt ướt đi hết xentimét đầu tiên trong 4 s và xentimét thứ năm trong $100 - 64 = 36$ s. Sự dâng lên chậm dần, đúng như định luật căn bậc hai nói.
:::

## Một giọt loang ra

Đặt một giọt dầu silicone nhỏ lên một tấm kính sạch. Dầu làm ướt kính hoàn toàn, và giọt loang thành một chỏm tròn mỏng. Bán kính $R$ của nó tăng trong nhiều giờ, và mỗi giờ thêm được ít hơn giờ trước. Tanner đã đo sự loang này năm 1979 [@tanner1979]. Ông thấy $R$ tăng theo căn bậc mười của thời gian:
$$ R \propto t^{1/10} . $$ {#eq:ssm-tanner}
Đây là **định luật Tanner**.

Thử tìm số mũ từ thứ nguyên. Bán kính phụ thuộc vào thể tích $V$ của giọt, vào $\gamma_\mathrm{s}/\mu$, là một tốc độ, và vào $t$. Định lí pi cho hai nhóm, $R/V^{1/3}$ và $\gamma_\mathrm{s} t/(\mu V^{1/3})$. Liên hệ giữa chúng có thể là một hàm bất kì, nên tự thứ nguyên không cho được số mũ 1/10. Cần thêm một điều về vật lí.

Điều đó là định luật của mép chuyển động. Gần mép của một giọt đang loang, góc $\theta$ giữa dầu và tấm kính nhỏ. Mép chuyển động với tốc độ $\mathrm{d}R/\mathrm{d}t \approx (\gamma_\mathrm{s}/\mu)\, \theta^{3}/C$, trong đó $C$ là một số gần 90, thay đổi chậm theo kích thước của giọt [@degennes1985]. Một chỏm mỏng có bán kính $R$ có góc $\theta \approx 4V/(\pi R^{3})$ ở mép. Vậy
$$ R^{9} \frac{\mathrm{d}R}{\mathrm{d}t} = \frac{\gamma_\mathrm{s}}{C \mu} \left( \frac{4V}{\pi} \right)^{3} , $$
và $R^{10}$ tăng tỉ lệ với thời gian. Số mũ đến từ lũy thừa 3 trong định luật của mép và lũy thừa 3 trong góc của chỏm.

@fig:ssm-tanner cho thấy sự loang này chậm đến mức nào. Với một giọt $\qty{1}{mm^3}$ của một loại dầu có $\gamma_\mathrm{s}/\mu = \qty{0.2}{m/s}$, bán kính là 2,3 mm sau 100 s và 2,9 mm sau 1000 s. Thời gian gấp mười lần chỉ cho bán kính lớn hơn 26 %, vì $10^{1/10} = 1.26$. Trong cùng thời gian đó, góc ở mép giảm từ khoảng 6° xuống khoảng 3°. Sự loang là tự đồng dạng, vì hình dạng của chỏm giữ nguyên trong khi nó rộng ra. Nhưng thứ nguyên không cho số mũ của nó, như @sec:ssm-limits giải thích.

::: figure fig:ssm-tanner {fig=f1-10-tanner width=0.8}
Bán kính của một giọt dầu silicone $\qty{1}{mm^3}$ trên kính theo thời gian, trên các thang logarit. Đường cong được tính từ định luật của mép với $C = 90$. Đường thẳng có hệ số góc 1/10. Góc ở mép được ghi tại bốn thời điểm.
:::

::: check chk:ssm-rising-liquids
1. Nước dâng 1 cm trong một ống sau 0,05 s. Nước cần bao lâu để dâng 3 cm, khi trọng lượng còn nhỏ?
2. Hãy tìm độ cao Jurin của một ống thủy tinh sạch có bán kính trong 0,02 mm, với nước.
3. Một giọt đang loang có bán kính 2 mm. Bạn phải chờ để nó đạt 4 mm lâu hơn bao nhiêu lần so với thời gian để nó đạt 2 mm?
:::
