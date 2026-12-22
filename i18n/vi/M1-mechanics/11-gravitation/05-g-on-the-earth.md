---
title: g trên Trái Đất thật
source: content/M1-mechanics/11-gravitation/05-g-on-the-earth.md
source_hash: "6115d4eb"
translator: agent:m1ch11
reviewed_by: ""
---

Hãy mang một đồng hồ quả lắc tốt từ xích đạo lên tận vùng cực bắc và giữ nó ở cùng nhiệt độ: nó sẽ chạy nhanh. Trong đồng hồ không có gì thay đổi. Cái đã thay đổi là $g$. Các Chương 1 đến 10 dùng một giá trị, $g = \const{g}$, cho mọi nơi. Nhưng một trọng lực kế, hay một con lắc điện thoại đo cẩn thận, cho thấy $g$ giảm theo độ cao. Ở hai cực, nó lớn hơn ở xích đạo khoảng \qty{0.05}{m/s^2}, vì Trái Đất quay và không tròn. Nó cũng thay đổi một chút ở gần một khối đá đặc hay một hang động. Mỗi hiệu ứng ấy lớn đến đâu?

## g giảm theo độ cao

Bên ngoài một Trái Đất hình cầu bán kính $R$, trường ở độ cao $h$ so với bề mặt là, theo @eq:field-point-mass,
$$ g(h) = \frac{GM}{(R + h)^2} = g_\text{s}\,\frac{R^2}{(R + h)^2} , $$ {#eq:g-height}
trong đó $g_\text{s} = GM/R^2$ là trường tại bề mặt. Với $h \ll R$, hai số hạng đầu của chuỗi nhị thức cho
$$ g(h) \approx g_\text{s}\left(1 - \frac{2h}{R}\right) . $$ {#eq:g-height-linear}
Vậy $g$ giảm $2g_\text{s}/R = \qty{3.08e-6}{m/s^2}$ cho mỗi mét độ cao. Đó là khoảng 0,03 phần trăm cho mỗi kilômét. Các nhà trắc địa dùng giá trị \qty{3.086e-6}{m/s^2} trên mỗi mét [@moritz2000], gần với $2g_\text{s}/R$.

::: example ex:g-at-iss (Trường ở độ cao của ISS)
Trạm Vũ trụ Quốc tế chuyển động ở độ cao khoảng $h = \qty{4.20e5}{m}$ so với mặt đất. Tìm trường ở đó, với $g_\text{s} = \const{g}$ và $R = \const{R_E_mean}$.

*Lời giải.* Theo @eq:g-height,
$$ g = g_\text{s}\,\frac{R^2}{(R + h)^2} = \qty{8.63}{m/s^2} , $$
tức là 0,880 lần trường ở mặt đất.

*Kiểm tra.* Đường thẳng @eq:g-height-linear cho $g_\text{s}(1 - 2h/R) = \qty{8.52}{m/s^2}$, hơi thấp, vì $h/R = 0{,}066$ chưa đủ nhỏ để chỉ giữ một số hạng của chuỗi. Các nhà du hành lơ lửng trong trạm, nhưng không phải vì không có lực hấp dẫn: 88 phần trăm trọng lượng của họ vẫn tác dụng lên họ. Họ lơ lửng vì họ và trạm cùng rơi (@mis:no-gravity-in-orbit).
:::

@fig:g-vs-height cho thấy trường từ mặt đất ra đến khoảng cách của các vệ tinh của hệ thống định vị và xa hơn nữa.

::: figure fig:g-vs-height {fig=m1-11-g-vs-height width=0.85}
Trường $g = g_\text{s}R^2/(R + h)^2$ theo độ cao $h$ so với mặt đất. Nét đứt là đường thẳng $g_\text{s}(1 - 2h/R)$, tốt ở gần mặt đất. Các chấm đánh dấu Trạm Vũ trụ Quốc tế ở \qty{420}{km}, nơi $g$ bằng 0,88 lần $g_\text{s}$, các vệ tinh định vị ở khoảng \qty{20200}{km}, và quỹ đạo địa tĩnh ở \qty{35786}{km}.
:::

## Chuyển động quay và hình dạng của Trái Đất

Dù bạn đứng yên trên mặt đất, bạn vẫn đi vòng quanh trục Trái Đất. Trái Đất quay một vòng trong một [ngày thiên văn]{.idx key="ngày sao"}, với tốc độ góc $\omega = \qty{7.292115e-5}{rad/s}$. Một vật đứng yên trên mặt đất ở vĩ độ $\lambda$ chuyển động trên một đường tròn bán kính $R\cos\lambda$ quanh trục quay. Nó có gia tốc $\omega^2 R\cos\lambda$ hướng về trục, và một phần của lực hấp dẫn phải gây ra gia tốc đó. Phần còn lại là cái ta đo được: bằng lực kế, ta được một lực; bằng con lắc, ta được gia tốc rơi tự do so với mặt đất. Vậy $g$ đo được bằng trường hấp dẫn trừ đi gia tốc hướng tâm tại nơi đó, theo phép trừ vectơ. Ở xích đạo, hai vectơ nằm trên cùng một đường thẳng, và $g$ nhỏ hơn một lượng
$$ \omega^2 R_\text{eq} = \qty{0.0339}{m/s^2} , $$
với $R_\text{eq} = \const[4]{R_E}$. Ở hai cực, đường tròn có bán kính bằng không, và chuyển động quay không làm thay đổi gì. Ở giữa, gia tốc hướng tâm hướng về trục quay, không hướng về tâm, nên $g$ đo được không hướng đúng về tâm Trái Đất. Trên một Trái Đất tròn đang quay, dây dọi sẽ lệch khỏi đường thẳng hướng về tâm một góc đến khoảng $0{,}1^\circ$. @fig:plumb-line-tilt vẽ góc lệch này. Chương 13 xét cùng hiệu ứng này trong một hệ quy chiếu quay cùng Trái Đất.

::: figure fig:plumb-line-tilt {fig=m1-11-plumb-line-tilt width=1.0 alt="(a) Mặt cắt của Trái Đất cùng với trục quay, và một điểm P ở vĩ độ 45 độ. Tại P, một mũi tên g 0, trường hấp dẫn, hướng về tâm O. Một mũi tên ngắn đi từ P đến trục quay: gia tốc hướng tâm, được vẽ dài gấp 100 lần. Vectơ g đo được, bằng trường trừ gia tốc hướng tâm, chếch một chút ra khỏi O, và đường thẳng của nó cắt trục quay ở dưới O. (b) Đồ thị góc giữa g đo được và đường thẳng tới tâm theo vĩ độ: bằng không ở xích đạo và ở hai cực, và lớn nhất, 0,099 độ, ở 45 độ."}
Hướng của $g$ đo được trên một Trái Đất tròn đang quay. (a) Ở vĩ độ $45^\circ$, trường hấp dẫn $\mathbf{g}_0$ hướng về tâm O. Vectơ $\mathbf{g}$ đo được bằng $\mathbf{g}_0$ trừ đi gia tốc hướng tâm $\omega^2 R\cos\lambda$, được vẽ dài gấp 100 lần. Dây dọi dọc theo $\mathbf{g}$ cắt trục quay ở dưới O. (b) Góc $\delta$ giữa $\mathbf{g}$ và đường thẳng tới tâm bằng không ở xích đạo và ở hai cực, và lớn nhất, $0{,}099^\circ$, ở gần $45^\circ$.
:::

Chuyển động quay cũng tạo nên hình dạng của Trái Đất. Qua hàng triệu năm, đất đá chảy rất chậm, như một chất lỏng đặc, và Trái Đất có dạng một quả cầu dẹt. Bán kính của nó ở xích đạo là \qty{6378.137}{km} và ở hai cực là \qty{6356.752}{km}, nhỏ hơn \qty{21}{km} [@moritz2000]. Ở hai cực, bạn đứng gần tâm hơn, nên $g$ lớn hơn. Mặt biển nằm theo một mặt có thế không đổi, với thế gộp cả lực hấp dẫn và chuyển động quay. Dạng cầu dẹt nói trên gần trùng với mặt đó.

Các nhà trắc địa gộp hai hiệu ứng vào [trọng lực chuẩn]{.idx} của [Hệ quy chiếu Trắc địa 1980]{.idx}, tức là trường của một Trái Đất dẹt đang quay [@moritz2000]. Ở mực nước biển và ở vĩ độ $\lambda$, một dạng rút gọn của nó là
$$ g(\lambda) = \qty{9.780327}{m/s^2} \left(1 + 0.0053024\sin^2\lambda - 0.0000058\sin^2 2\lambda\right) , $$ {#eq:normal-gravity}
chính xác đến khoảng \qty{1e-6}{m/s^2}. Ở độ cao $h$, trừ đi $\qty{3.086e-6}{m/s^2} \times h$, với $h$ tính bằng mét. Chương 1 đã dùng công thức này cho bài thí nghiệm về rơi tự do.

::: example ex:g-equator-poles (g ở xích đạo, ở vĩ độ 45 độ và ở hai cực)
Từ @eq:normal-gravity, tìm $g$ ở mực nước biển tại xích đạo, tại vĩ độ $45^\circ$ và tại hai cực.

*Lời giải.* Ở xích đạo, $\sin\lambda = 0$, nên $g = \qty{9.780}{m/s^2}$. Ở $45^\circ$, $\sin^2\lambda = 0{,}5$ và $\sin^2 2\lambda = 1$, nên
$$ g_{45} = 9.780327 \times (1 + 0.0026512 - 0.0000058)\ \mathrm{m/s^2} = \qty{9.806}{m/s^2} . $$
Ở hai cực, $\sin^2\lambda = 1$ và $\sin 2\lambda = 0$, nên $g = 9{,}780327 \times 1{,}0053024\ \mathrm{m/s^2} = \qty{9.832}{m/s^2}$.

*Kiểm tra.* Từ xích đạo đến hai cực, $g$ tăng \qty{0.052}{m/s^2}, khoảng 0,5 phần trăm. Riêng chuyển động quay đóng góp \qty{0.034}{m/s^2} trong số đó, tức hai phần ba. Phần còn lại, \qty{0.018}{m/s^2}, đến từ dạng cầu dẹt. Một đồng hồ quả lắc chạy đúng ở xích đạo sẽ chạy nhanh khoảng 0,26 phần trăm của một ngày ở hai cực, tức khoảng 230 giây. @exr:pendulum-clock đặt cùng câu hỏi đó cho hai thành phố.
:::

@fig:g-vs-latitude vẽ @eq:normal-gravity và phần của nó do chuyển động quay gây ra.

::: figure fig:g-vs-latitude {fig=m1-11-g-vs-latitude width=0.85}
Trọng lực chuẩn $g$ ở mực nước biển theo vĩ độ $\lambda$, từ công thức của Hệ quy chiếu Trắc địa 1980 [@moritz2000]. Nó tăng từ \qty{9.780}{m/s^2} ở xích đạo đến \qty{9.832}{m/s^2} ở hai cực. Đường nét đứt là giá trị ở cực trừ đi thành phần theo phương thẳng đứng của gia tốc hướng tâm, $\omega^2R_\text{eq}\cos^2\lambda$. Khoảng cách giữa hai đường là hiệu ứng của dạng cầu dẹt.
:::

## Các khối lượng cục bộ và phép đo trọng lực

Nếu Trái Đất trơn nhẵn, trường của nó sẽ đúng bằng trọng lực chuẩn. Trái Đất thật có núi, quặng đặc, vòm muối, hang động và nước ngầm. Mỗi thứ góp thêm một trường nhỏ vào trường chuẩn. Hiệu giữa $g$ đo được và $g$ chuẩn ở cùng nơi và cùng độ cao là một [dị thường trọng lực]{.idx}. Các dụng cụ đo $g$, gọi là [trọng lực kế]{.idx}, phát hiện những dị thường này. Các nhà địa chất dùng chúng để tìm quặng, dầu mỏ và hang động, và để theo dõi sự thay đổi của nước ngầm.

Một trường như vậy lớn bao nhiêu? Trường hợp đơn giản nhất là một quả cầu nằm dưới đất. Xét một quả cầu đá có khối lượng riêng lớn hơn đá xung quanh một lượng $\Delta\rho$. Theo định lí vỏ cầu, khối lượng dư $\Delta M = \tfrac43\pi r_0^3\Delta\rho$ của một quả cầu bán kính $r_0$ hút như một chất điểm đặt ở tâm của nó, ở độ sâu $d$. Tại một điểm trên mặt đất, cách điểm nằm ngay trên tâm một khoảng $x$ dọc theo mặt đất, thành phần thẳng đứng của trường này là
$$ \Delta g(x) = \frac{G\,\Delta M\,d}{(x^2 + d^2)^{3/2}} . $$ {#eq:buried-ball}
Nó lớn nhất ngay phía trên quả cầu, $\Delta g = G\,\Delta M/d^2$, và giảm còn một nửa giá trị đó tại $x = 0{,}766d$. Vậy bề rộng của chỗ nhô lên cho biết độ sâu của quả cầu.

::: example ex:buried-ball (Dị thường của một thân quặng bị chôn)
Một khối quặng hình cầu bán kính $r_0 = \qty{100}{m}$ có khối lượng riêng lớn hơn đá xung quanh một lượng $\Delta\rho = \qty{1000}{kg/m^3}$. Tâm của nó ở độ sâu $d = \qty{200}{m}$. Tìm dị thường lớn nhất trên mặt đất, với $G = \const[3]{G}$.

*Lời giải.* Khối lượng dư là
$$ \Delta M = \tfrac43\pi r_0^3\,\Delta\rho = \qty{4.19e9}{kg} . $$
Ngay phía trên tâm, @eq:buried-ball cho
$$ \Delta g = G\,\Delta M/d^2 = \qty{6.99e-6}{m/s^2} . $$

*Kiểm tra.* Lượng này bằng 0,7 phần triệu của $g$. Đi lên một ngọn đồi \qty{2}{m} làm $g$ thay đổi khoảng chừng đó, nên một cuộc khảo sát phải biết độ cao của từng điểm đến vài xentimét. @fig:gravity-anomaly cho thấy dị thường dọc theo một đường trên mặt đất.
:::

::: figure fig:gravity-anomaly {fig=m1-11-gravity-anomaly width=0.85}
(a) Dị thường trọng lực $\Delta g$ dọc theo một đường trên mặt đất, phía trên một khối quặng hình cầu bị chôn, tính từ @eq:buried-ball cho quả cầu của @ex:buried-ball. (b) Quả cầu bán kính \qty{100}{m}, với tâm ở \qty{200}{m} dưới mặt đất. Chỗ nhô lên có đỉnh \qty{7.0e-6}{m/s^2} ngay phía trên quả cầu, và giảm còn một nửa ở cách \qty{153}{m} về mỗi bên.
:::

## Giá trị chuẩn

Vì $g$ thay đổi từ nơi này sang nơi khác, muốn có một giá trị chuẩn ta phải chọn một con số cố định. Gia tốc rơi tự do chuẩn là
$$ g_\text{n} = \const{g_n} , $$
chính xác, theo quy ước. Nó gần với trọng lực chuẩn ở mực nước biển tại vĩ độ $45^\circ$, \qty{9.806}{m/s^2}, nhưng nó không phải là kết quả đo ở một nơi nào. Nó định nghĩa những đơn vị như [kilôgam lực]{.idx} và "g" mà phi công và kĩ sư dùng để nêu gia tốc. Với một vật đang rơi hay một trọng lượng, cuốn sách này dùng $\const{g}$, hoặc giá trị tại chỗ khi biết nơi đó.

::: check chk:g-on-the-earth
1. $g$ thay đổi bao nhiêu khi bạn đi lên \qty{100}{m} trong một tòa nhà cao tầng?
2. Vì sao chuyển động quay của Trái Đất làm thay đổi $g$ ở xích đạo nhưng không làm thay đổi ở hai cực?
3. Một người đứng trên cân sức khỏe ở xích đạo, rồi ở Bắc Cực. Số chỉ nào lớn hơn, và lớn hơn khoảng bao nhiêu phần trăm?
4. Một cuộc khảo sát phía trên một hang động chứa đầy không khí tìm thấy một dị thường. $\Delta g$ dương hay âm?
:::
