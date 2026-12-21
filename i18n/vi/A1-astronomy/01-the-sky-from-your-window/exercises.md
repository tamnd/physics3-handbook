---
title: Bài tập
source: content/A1-astronomy/01-the-sky-from-your-window/exercises.md
source_hash: "380d947c"
translator: agent:m1ch12
reviewed_by: ""
---

Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu. Lấy độ nghiêng của hoàng đạo là $\varepsilon = \qty{23.44}{°}$, và bỏ qua khúc xạ trừ khi bài tập yêu cầu. Vĩ độ dương về phía bắc, kinh độ dương về phía đông.

## Thiên cầu

::: exercise exr:sky-pole-cities (Thiên cực nhìn từ ba thành phố) {level=1 kind=computation}
Đà Nẵng ở $\qty{16.05}{°}$ B, Singapore ở $\qty{1.35}{°}$ B và Tokyo ở $\qty{35.68}{°}$ B, @fig:sky-exr-pole-cities. Với mỗi thành phố, hãy tìm (a) độ cao của thiên cực bắc, (b) xích vĩ của các ngôi sao không bao giờ lặn và (c) xích vĩ của các ngôi sao không bao giờ mọc.
:::

::: figure fig:sky-exr-pole-cities {fig=a1-01-exr-pole-cities width=0.9}
Kinh tuyến trời ở Singapore, Đà Nẵng và Tokyo, trong ba hình với đường chân trời nằm ngang. Thiên cực đứng ở độ cao bằng vĩ độ phía trên điểm bắc, và các chỏm tô đậm là các ngôi sao không bao giờ lặn và không bao giờ mọc (@exr:sky-pole-cities).
:::

::: exercise exr:sky-canopus (Canopus được thấy xa về phía bắc đến đâu?) {level=1 kind=computation}
Canopus, ngôi sao sáng thứ hai của bầu trời đêm, có xích vĩ $\delta = -\qty{52.70}{°}$. (a) Tìm độ cao của nó trên kinh tuyến trời ở Thành phố Hồ Chí Minh ($\qty{10.82}{°}$ B) và ở Hà Nội ($\qty{21.03}{°}$ B). (b) Vĩ độ xa nhất về phía bắc mà từ đó nó còn mọc được là bao nhiêu? (c) Khúc xạ nâng một ngôi sao ở đường chân trời lên khoảng $\qty{0.57}{°}$. Điều này làm thay đổi đáp số của (b) như thế nào?
:::

## Tọa độ

::: exercise exr:sky-rotation-check (Ma trận là một phép quay) {level=1 kind=derivation}
Lấy ma trận $\mathsf{R}$ của @eq:sky-rotation. (a) Chứng tỏ rằng $\mathsf{R}^\mathsf{T}\mathsf{R}$ là ma trận đơn vị và $\det\mathsf{R} = 1$. (b) Chuyển hướng của thiên cực bắc, $\delta = \qty{90}{°}$, sang hệ tọa độ chân trời, và chứng tỏ rằng độ cao của nó là $\phi$ và góc phương vị của nó là $\qty{0}{°}$. (c) Làm tương tự cho điểm của xích đạo trời có $H = \qty{90}{°}$. Điểm đó nằm ở đâu trên đường chân trời?
:::

::: exercise exr:sky-arcturus (Arcturus lúc chiều tối) {level=2 kind=computation}
Arcturus có $\delta = \qty{19.18}{°}$. Ở Hà Nội ($\phi = \qty{21.03}{°}$), vào một buổi tối nó ở góc giờ $H = +\qty{30}{°}$, @fig:sky-exr-arcturus. (a) Tìm độ cao của nó từ @eq:sky-sin-h. (b) Tìm góc phương vị của nó từ @eq:sky-azimuth, với góc phần tư đúng. (c) Nó ở đâu khi $H = -\qty{30}{°}$? Hãy dùng tính đối xứng của bầu trời qua kinh tuyến trời.
:::

::: figure fig:sky-exr-arcturus {fig=a1-01-exr-arcturus width=0.8}
Đường tròn hằng ngày của Arcturus trên bầu trời Hà Nội, nhìn từ phía trên thiên cực bắc, với kinh tuyến trời và góc giờ $H = +\qty{30}{°}$ được đánh dấu ở phía tây của nó (@exr:sky-arcturus).
:::

::: exercise exr:sky-rise-azimuth (Nơi Mặt Trời mọc) {level=2 kind=computation}
Trên đường chân trời $h = 0$, @eq:sky-azimuth cho $\cos A = \sin\delta/\cos\phi$ đối với điểm mọc. (a) Hãy suy ra hệ thức này từ @eq:sky-azimuth và @eq:sky-rising. (b) Tìm góc phương vị của điểm Mặt Trời mọc vào ngày hạ chí ở Hà Nội, ở Thành phố Hồ Chí Minh và ở $\qty{60}{°}$ B. (c) Ở vĩ độ nào thì Mặt Trời ngày hạ chí mọc đúng hướng đông bắc, tại $A = \qty{45}{°}$? @fig:sky-exr-rise-azimuth cho thấy các điểm mọc.
:::

::: figure fig:sky-exr-rise-azimuth {fig=a1-01-exr-rise-azimuth width=0.9}
Đường chân trời phía đông của Hà Nội nhìn từ trên xuống, với các điểm Mặt Trời mọc vào ngày hạ chí, vào các ngày phân và vào ngày đông chí, và góc $A$ tính từ hướng bắc (@exr:sky-rise-azimuth).
:::

## Thời gian

::: exercise exr:sky-star-earlier (Một ngôi sao mọc sớm hơn) {level=1 kind=computation}
(a) Mỗi ngày mặt trời, một ngôi sao mọc sớm hơn bao nhiêu phút và bao nhiêu giây? (b) Tối nay một ngôi sao mọc lúc 21:00. Sau bao nhiêu ngày thì nó mọc lúc 19:00? (c) Trong 365 ngày mặt trời của lịch có bao nhiêu ngày sao, với bốn chữ số?
:::

::: exercise exr:sky-mars-sol (Ngày trên Sao Hỏa và trên Sao Kim) {level=2 kind=computation}
Sao Hỏa quay một vòng so với các ngôi sao trong $\qty{24.6229}{h}$ và đi một vòng quanh Mặt Trời trong $\qty{686.98}{d}$ theo cùng chiều, @fig:sky-exr-mars-sol. (a) Dùng @eq:sky-two-days để tìm ngày mặt trời của Sao Hỏa, gọi là sol, tính bằng giờ, phút và giây. (b) Sao Kim quay theo chiều ngược lại: ngày sao của nó là $\qty{243.025}{d}$ theo chiều nghịch hành, và năm của nó là $\qty{224.701}{d}$. Viết @eq:sky-two-days với một $T_\mathrm{sid}$ âm và tìm ngày mặt trời của nó. Trên Sao Kim, Mặt Trời mọc ở phía đông hay ở phía tây?
:::

::: figure fig:sky-exr-mars-sol {fig=a1-01-exr-mars-sol width=0.8}
Sao Hỏa trên quỹ đạo của nó ở đầu và ở cuối một sol, không theo tỉ lệ. Sau một vòng quay so với các ngôi sao, nó phải quay thêm một chút để đưa Mặt Trời trở lại kinh tuyến trời của nó (@exr:sky-mars-sol).
:::

::: exercise exr:sky-sirius-hcmc (Sirius trên bầu trời Thành phố Hồ Chí Minh) {level=2 kind=computation}
Thành phố Hồ Chí Minh ở $\qty{106.70}{°}$ Đ và $\qty{10.82}{°}$ B, theo giờ UTC+7. Sirius đi qua kinh tuyến trời của Hà Nội ($\qty{105.85}{°}$ Đ) lúc 23:58:28 trong đêm 1 tháng 1 năm 2027, tại $\delta = -\qty{16.75}{°}$. (a) Tìm giờ sao địa phương ở Thành phố Hồ Chí Minh lúc 20:00 đêm đó. Lấy $\theta_\mathrm{G} = \qty{19.7304}{h}$. (b) Sirius đi qua kinh tuyến trời của Thành phố Hồ Chí Minh lúc mấy giờ? (c) Ở độ cao nào?
:::

::: exercise exr:sky-sundial (Một đồng hồ mặt trời ở Thành phố Hồ Chí Minh) {level=1 kind=computation}
Ở Thành phố Hồ Chí Minh, Mặt Trời trung bình đi qua kinh tuyến trời lúc 11:53,2 theo đồng hồ. (a) Tìm giờ đồng hồ mà lúc đó một đồng hồ mặt trời chỉ giữa trưa vào ngày 11 tháng 2 và ngày 3 tháng 11 năm 2027, khi phương trình thời gian lần lượt là $-\qty{14.2}{min}$ và $+\qty{16.4}{min}$. (b) Vào những ngày nào của năm 2027, đồng hồ mặt trời chỉ giữa trưa lúc 12:00 theo đồng hồ? Hãy đọc phương trình thời gian từ @fig:sky-eqtime.
:::

## Mặt Trời suốt một năm

::: exercise exr:sky-noon-shadow (Cái bóng lúc giữa trưa) {level=1 kind=computation}
Một cây gậy cao $\qty{1.00}{m}$ đứng thẳng trên mặt đất bằng phẳng ở Hà Nội, @fig:sky-exr-noon-shadow. Tìm độ dài và hướng của bóng nó lúc giữa trưa ngày 22 tháng 12 và ngày 21 tháng 6 năm 2027, khi Mặt Trời giữa trưa ở độ cao $\qty{45.54}{°}$ phía nam và $\qty{87.59}{°}$ phía bắc.
:::

::: figure fig:sky-exr-noon-shadow {fig=a1-01-exr-noon-shadow width=0.8}
Một cây gậy $\qty{1.00}{m}$ ở Hà Nội với bóng giữa trưa của nó vào hai ngày chí, nhìn từ phía đông, đúng tỉ lệ (@exr:sky-noon-shadow).
:::

::: exercise exr:sky-day-hcmc (Ngày dài nhất và ngày ngắn nhất của Thành phố Hồ Chí Minh) {level=2 kind=computation}
(a) Tìm độ dài ban ngày vào ngày hạ chí và ngày đông chí ở Thành phố Hồ Chí Minh ($\phi = \qty{10.82}{°}$), với tâm Mặt Trời ở $-\qty{0.833}{°}$ lúc mọc và lúc lặn. (b) Làm lại mà không tính khúc xạ và kích thước của Mặt Trời. Hai yếu tố này thêm bao nhiêu phút? (c) Ở vĩ độ bắc nào thì ngày ngắn nhất trong năm kéo dài 8 giờ, không tính khúc xạ?
:::

::: exercise exr:sky-sunlight-60 (Ánh nắng ở 60° B) {level=2 kind=computation}
Tìm tỉ số giữa công suất của ánh nắng giữa trưa trên một mét vuông mặt đất nằm ngang vào tháng 6 và vào tháng 12 ở $\qty{60}{°}$ B, bên ngoài khí quyển. So sánh nó với tỉ số 1,40 của Hà Nội trong @ex:sky-sun-ratio. Vì sao mùa đông ở $\qty{60}{°}$ B tối hơn nhiều so với những gì tỉ số lúc giữa trưa cho thấy?
:::

::: exercise exr:sky-midnight-sun (Mặt Trời nửa đêm) {level=2 kind=derivation}
(a) Chứng tỏ rằng một ngôi sao có xích vĩ $\delta > 0$ đi qua kinh tuyến trời ở phía dưới thiên cực tại độ cao $h = \phi + \delta - \qty{90}{°}$, với $\phi > 0$. (b) Người ta thấy Mặt Trời lúc nửa đêm khi tâm của nó ở trên $-\qty{0.833}{°}$ ở lần đi qua phía dưới này. Tìm vĩ độ thấp nhất mà ở đó thấy được Mặt Trời nửa đêm vào ngày hạ chí. So sánh nó với vòng cực Bắc.
:::

## Trục chuyển động

::: exercise exr:sky-sirius-date (Đưa Sirius về ngày quan sát) {level=2 kind=computation}
Bright Star Catalogue cho Sirius tại $\alpha = \qty{101.287}{°}$, $\delta = -\qty{16.716}{°}$ cho J2000, với chuyển động riêng $-\qty{1.205}{″}$ mỗi năm theo xích vĩ. Dùng tốc độ $n\cos\alpha$ của @ex:sky-polaris-drift, với $n = \qty{20.04}{″}$ mỗi năm, để tìm xích vĩ của nó vào ngày 1 tháng 1 năm 2027. So sánh nó với giá trị $-\qty{16.75}{°}$ của `skychart`.
:::

::: exercise exr:sky-thuban (Thuban làm sao Bắc Cực) {level=3 kind=estimation}
Thuban cách cực bắc của hoàng đạo $\qty{23.64}{°}$, và Vega cách $\qty{28.27}{°}$. Trong mô hình của @sec:sky-moving-axis, thiên cực bắc chuyển động trên một đường tròn bán kính $\varepsilon$ quanh cực của hoàng đạo, @fig:sky-exr-thuban. (a) Thiên cực đến gần mỗi ngôi sao nhất là bao nhiêu? (b) Độ nghiêng $\varepsilon$ vào khoảng $\qty{24.0}{°}$ vào năm 2800 trước Công nguyên. Điều này làm thay đổi đáp số cho Thuban như thế nào?
:::

::: figure fig:sky-exr-thuban {fig=a1-01-exr-thuban width=0.7}
Đường tròn của thiên cực bắc quanh cực của hoàng đạo, bán kính $\varepsilon$. Hình cho thấy thiên cực ngày nay ở gần Polaris và chuyển động của nó, cùng Thuban và Vega ở khoảng cách của chúng đến cực của hoàng đạo (@exr:sky-thuban).
:::

## Bài thực hành

::: exercise exr:sky-lab-hcmc (Một kết quả từ Thành phố Hồ Chí Minh) {level=2 kind=data}
Một bạn đọc ở Thành phố Hồ Chí Minh làm bài thực hành của @sec:sky-pole-lab và có mười số đọc, @fig:sky-exr-lab-hcmc. Đó là 11,4; 11,9; 11,2; 11,6; 12,1; 11,5; 11,8; 11,3; 11,7 và $\qty{11.6}{°}$. Phép kiểm tra trên mặt bàn cho thấy điện thoại đọc cao hơn $\qty{0.1}{°}$. Giờ sao địa phương là $\qty{6.15}{h}$, và khúc xạ ở $\qty{11.6}{°}$ là $\qty{0.08}{°}$. (a) Tìm giá trị trung bình, độ lệch chuẩn và độ bất định của giá trị trung bình. (b) Tìm vĩ độ cùng với độ bất định của nó. (c) So sánh nó với $\qty{10.82}{°}$.
:::

::: figure fig:sky-exr-lab-hcmc {fig=a1-01-exr-lab-hcmc width=0.8}
Mười số đọc của bạn đọc ở Thành phố Hồ Chí Minh, theo thứ tự, cùng với giá trị trung bình của chúng (@exr:sky-lab-hcmc).
:::

::: exercise exr:sky-crux-pole (Phương pháp chòm Nam Thập Tự tốt đến đâu?) {level=3 kind=data}
Lấy Gacrux tại $\alpha = \qty{187.79}{°}$, $\delta = -\qty{57.11}{°}$ và Acrux tại $\alpha = \qty{186.65}{°}$, $\delta = -\qty{63.10}{°}$, từ bộ dữ liệu `bright-stars`. (a) Tìm góc giữa chúng từ tích vô hướng của các vectơ đơn vị của chúng. (b) Đi theo đường tròn lớn từ Gacrux qua Acrux thêm bốn lần rưỡi độ dài đó, và tìm xem điểm đến cách thiên cực nam bao xa. (c) Điều này cho độ bất định nào đối với một vĩ độ đo theo phương án phía nam của bài thực hành?
:::

::: exercise exr:sky-sun-program (Một chương trình cho Mặt Trời) {level=3 kind=computation}
Viết một chương trình ngắn nhận một vĩ độ và một ngày, rồi vẽ độ cao của Mặt Trời theo giờ đồng hồ trong một ngày. Dùng $\sin\delta_\odot = \sin\varepsilon\sin\lambda_\odot$, với $\lambda_\odot$ tăng thêm $360°/\qty{365.2422}{d}$ kể từ điểm xuân phân ngày 20 tháng 3, và dùng @eq:sky-sin-h. Bỏ qua phương trình thời gian. So sánh giờ mọc và giờ lặn của Mặt Trời mà bạn tính được ở Hà Nội ngày 21 tháng 6 năm 2027 với kết quả của `skychart`, và giải thích sự khác nhau.
:::
