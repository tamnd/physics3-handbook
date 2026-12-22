---
title: Bài tập
source: content/Q1-modern-physics/06-nucleus/exercises.md
source_hash: "9812ae7e"
translator: agent
reviewed_by: ""
---

Bài tập mức 1 chỉ dùng một ý trong một mục, còn bài tập mức 2 kết hợp hai hoặc ba ý. Bài tập mức 3 đòi hỏi bạn tự lập kế hoạch giải. Lời giải nằm ở cuối chương.

## Nguyên tử Thomson và những gì mô hình tiên đoán

::: exercise exr:rth-thick-thomson (Lá dày hơn làm từ nguyên tử Thomson) {level=1 kind=computation}
Hạt alpha $\qty{7.7}{MeV}$ đi qua lá vàng dày $\qty{1.0}{\micro m}$ gồm các nguyên tử Thomson. Dùng $R = \qty{0.1593}{nm}$ và $\theta_\mathrm{max} = 0{,}00531°$ từ @sec:rth-thomson-atom. Tìm số nguyên tử mà mỗi hạt đi qua, độ rộng $\theta_0$, góc có xác suất lớn nhất và tỉ lệ hạt bị lệch quá $1°$.
:::

::: exercise exr:rth-heavy-light (Vật nặng va vào vật nhẹ) {level=2 kind=derivation}
Vật khối lượng $M$, tốc độ $v$ va chạm đàn hồi với vật khối lượng $m < M$ đang đứng yên. (a) Tìm vận tốc $V$ của khối tâm và tốc độ $u$ của vật nặng trong hệ khối tâm (@sec:centre-of-mass-frame). (b) Trong hệ đó, va chạm làm quay vận tốc của vật nặng nhưng giữ nguyên độ lớn. Vẽ vận tốc trong hệ phòng thí nghiệm dưới dạng $V$ cộng với một vectơ dài $u$ theo hướng bất kì. Chứng tỏ góc lệch lớn nhất trong hệ phòng thí nghiệm thoả $\sin\theta_\mathrm{max} = m/M$. (c) Tìm góc này khi hạt alpha va vào electron.
:::

::: exercise exr:rth-rayleigh (Định luật Rayleigh) {level=2 kind=derivation}
Tỉ lệ hạt bị lệch quá góc $\theta$ là $P(>\theta) = \exp(-\theta^2/\theta_0^2)$, @eq:rth-rayleigh. (a) Tìm tỉ lệ hạt lệch trong khoảng từ $\theta$ đến $\theta + \mathrm{d}\theta$. (b) Chứng tỏ góc có xác suất lớn nhất là $\theta_0/\sqrt{2}$. (c) Chứng tỏ giá trị trung bình của $\theta^2$ là $\theta_0^2$.
:::

## Góc lệch lớn của Geiger và Marsden

::: exercise exr:rth-a32 (Thương số của Rutherford) {level=1 kind=data}
Dùng bảng trong @xp:rth-gm1909. (a) Chia mỗi số đếm cho $A^{3/2}$, rồi cho biết tám thương số theo đơn vị $10^{-4}$ số đếm mỗi phút. (b) Tìm giá trị trung bình và độ lệch chuẩn của chúng. (c) Tính theo đơn vị độ lệch chuẩn, kim loại nào nằm xa giá trị trung bình nhất?
:::

::: exercise exr:rth-field-ratio (Hai điện trường) {level=1 kind=computation}
Tìm điện trường của hạt nhân vàng ở khoảng cách $\qty{29.55}{fm}$. So sánh với điện trường ở bề mặt nguyên tử Thomson của vàng, $\qty{4.48e12}{V/m}$.
:::

::: exercise exr:rth-charge-law (Điện tích hay khối lượng?) {level=3 kind=data}
Định luật $A^{3/2}$ của Rutherford giả thiết điện tích hạt nhân tỉ lệ với $A$. Với điện tích $Ze$ theo Moseley, cùng lập luận ấy cho số đếm tỉ lệ với $Z^2/\sqrt{A}$. Số hiệu nguyên tử của tám kim loại trong @xp:rth-gm1909 là 82, 79, 78, 50, 47, 29, 26 và 13. Dùng bảng để kiểm tra cả hai định luật, và cho biết định luật nào khớp tốt hơn. Kết quả này cho bạn biết gì về thí nghiệm và về lập luận?
:::

## Quỹ đạo hypebol trong trường Coulomb

::: exercise exr:rth-proton (Proton bị lệch 60°) {level=1 kind=computation}
Proton $\qty{5.0}{MeV}$ bị hạt nhân vàng giữ cố định làm lệch $60°$. Tìm khoảng cách tiến gần nhất $d$, tham số va chạm và khoảng cách nhỏ nhất trên quỹ đạo này.
:::

::: exercise exr:rth-rmin-energy (Khoảng cách gần nhất suy từ các định luật bảo toàn) {level=2 kind=derivation}
Tại điểm gần nhất của quỹ đạo, vận tốc vuông góc với bán kính. (a) Dùng định luật bảo toàn năng lượng và bảo toàn mômen động lượng, chứng tỏ $r_\mathrm{min}$ thoả $r^2 - dr - b^2 = 0$. (b) Giải phương trình này, và chứng tỏ kết quả phù hợp với @eq:rth-rmin và @eq:rth-impact.
:::

::: exercise exr:rth-al-recoil (Sự giật lùi của hạt nhân nhôm) {level=2 kind=derivation}
Hạt alpha khối lượng $m$, tốc độ $v_0$ bị hạt nhân khối lượng $M$ đứng yên tán xạ. (a) Trong hệ khối tâm, hạt alpha có cùng tốc độ trước và sau va chạm. Chứng tỏ góc lệch $\theta_\mathrm{lab}$ của hạt trong hệ phòng thí nghiệm suy ra từ $\tan\theta_\mathrm{lab} = \sin\theta/(\cos\theta + m/M)$, trong đó $\theta$ là góc lệch trong hệ khối tâm. (b) Với hạt alpha $\qty{7.7}{MeV}$ trên nhôm, $m/M = 0{,}148$, tìm $d$, $d_\mathrm{cm}$ và $\theta_\mathrm{lab}$ khi $\theta = 90°$.
:::

::: exercise exr:rth-backscatter (Năng lượng của hạt bật trở lại) {level=2 kind=computation}
Hạt alpha khối lượng $m$, động năng $K$ bị hạt nhân khối lượng $M$ ban đầu đứng yên làm bật thẳng trở lại. (a) Dùng bảo toàn năng lượng và bảo toàn động lượng trên một đường thẳng, chứng tỏ hạt bay ra với năng lượng $K' = K\left((M - m)/(M + m)\right)^2$. (b) Tìm $K'$ cho hạt alpha $\qty{2.0}{MeV}$ trên vàng và trên silic. Lấy $m = \qty{4.0015}{u}$, và khối lượng hạt nhân là $\qty{196.92}{u}$ với vàng, $\qty{27.969}{u}$ với silic.
:::

## Tiết diện tán xạ

::: exercise exr:rth-hard-sphere (Quả cầu cứng) {level=2 kind=derivation}
Hạt điểm nảy đàn hồi trên quả cầu cứng cố định bán kính $a$. (a) Chứng tỏ hạt bị lệch góc $\theta$ với $b = a\cos(\theta/2)$; so sánh với @eq:hard-disc-angle. (b) Tìm $\mathrm{d}\sigma/\mathrm{d}\Omega$ bằng @eq:rth-dsdo-general, và tiết diện tán xạ toàn phần. (c) Nếu hạt nhân vàng là quả cầu cứng, số đếm của Geiger và Marsden theo góc sẽ trông thế nào?
:::

::: exercise exr:rth-counter (Số đếm mỗi phút) {level=2 kind=computation}
Chùm hạt alpha $\qty{7.7}{MeV}$, mỗi giây $10^5$ hạt, chiếu vào lá vàng dày $\qty{0.4}{\micro m}$. Màn diện tích $\qty{1}{mm^2}$ đặt cách lá $\qty{1.0}{cm}$. Tìm số đếm mỗi phút ở $30°$, $90°$ và $150°$.
:::

::: exercise exr:rth-single (Khi nào một cú đẩy là đủ?) {level=3 kind=derivation}
@eq:rth-rutherford giả thiết mỗi hạt bị nhiều nhất một hạt nhân làm lệch. Với hạt alpha $\qty{7.7}{MeV}$ trên lá vàng $\qty{0.4}{\micro m}$ của Rutherford, tìm các góc mà tại đó $nt\sigma(>\theta)$ bằng 1; 0,1 và 0,01. Từ góc nào trở lên thì bạn tin công thức đúng tới vài phần trăm? Sau đó giải thích vì sao tiết diện tán xạ toàn phần của nguyên tử bị che chắn vào khoảng $\pi R^2$.
:::
