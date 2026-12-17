---
title: Lời giải
source: content/M1-mechanics/12-orbits/solutions.md
source_hash: "a8372a7f"
translator: agent:m1ch12
reviewed_by: ""
---

## Tự kiểm tra

::: answer chk:keplers-laws
1. $a = (r_p + r_a)/2 = 10\,000\ \mathrm{km}$ và $e = (r_a - r_p)/(r_a + r_p) = 0{,}3$. Khi đó $b = a\sqrt{1 - e^2} = 9539\ \mathrm{km}$ và $p = a(1 - e^2) = 9100\ \mathrm{km}$.
2. $T = a^{3/2}$ tính bằng năm khi $a$ tính bằng đơn vị thiên văn: $17{,}9^{3/2} = 75{,}7$ năm. Chu kì trung bình đo được gần 76 năm.
3. Theo @eq:kepler-third-circular, $T^2/a^3 = 4\pi^2/(GM)$, nên $M$ tỉ lệ nghịch với $T^2/a^3$. Ngôi sao có khối lượng bằng một phần tư khối lượng Mặt Trời.
4. Một đường tròn có Mặt Trời dời khỏi tâm một khoảng thích hợp cho đúng mọi hiệu ứng bậc nhất theo $e$, như các tốc độ khác nhau và các khoảng cách khác nhau. Elip chỉ khác đường tròn đó ở bậc $e^2 \approx 0{,}009$, ở độ dẹt của nó. Khi đổi ra các hướng nhìn từ Trái Đất, các hiệu ứng bậc này cỡ vài phút góc: quá nhỏ với số liệu chính xác đến 10 phút góc, nhưng lớn hơn sai số của số liệu của Tycho.
:::

::: answer chk:central-forces
1. (a) Xuyên tâm. (b) Xuyên tâm: sợi dây kéo đĩa trượt về phía cái chốt. (c) Không xuyên tâm: trọng lực hướng xuống ở mọi điểm, không hướng về điểm ném, và nó có mômen đối với điểm đó.
2. Tại cả hai đầu của trục lớn, vận tốc vuông góc với bán kính, nên @eq:apsides cho $v_a = v_p r_p/r_a = 55{,}1\ \mathrm{km/s} \times 0{,}575/35{,}3 = 0{,}898\ \mathrm{km/s}$.
3. Trong những khoảng thời gian bằng nhau, vật đi được những đoạn dài bằng nhau trên đường thẳng của nó. Các tam giác được quét có đáy là các đoạn này, và chúng có cùng chiều cao: khoảng cách từ điểm cố định đến đường thẳng. Vậy chúng có diện tích bằng nhau. Đây là định luật diện tích với lực bằng không, một lực xuyên tâm đối với mọi điểm.
4. $v_p/v_a = r_a/r_p = 7100/6700 = 1{,}060$, nên ở điểm cận tâm nó nhanh hơn 6,0 phần trăm.
:::

::: answer chk:effective-potential
1. Nó có hai điểm quay lui, nên nó bị giữ lại, với $r_p = 2R$ và $r_a = 6R$. Bán trục lớn là $a = (r_p + r_a)/2 = 4R$.
2. Tại $r = 6378{,}1\ \mathrm{km} + 1000\ \mathrm{km} = 7378{,}1\ \mathrm{km}$, $v_c = \sqrt{GM_\oplus/r} = 7{,}350\ \mathrm{km/s}$, và $T = 2\pi r/v_c = 6307\ \mathrm{s} = 105{,}1\ \mathrm{min}$.
3. Trên một đường tròn, $mv^2/r = GMm/r^2$, nên động năng là $\tfrac12 mv^2 = GMm/(2r)$. Thế năng là $U = -GMm/r$, nên động năng bằng $-\tfrac12 U$ và năng lượng toàn phần bằng $U - \tfrac12 U = \tfrac12 U$.
4. Với $L = 0$ không có hàng rào, và vật chuyển động trên một đường thẳng qua tâm. Nó đi lên đến khoảng cách $GMm/(-E)$, dừng lại ở đó trong một khoảnh khắc rồi rơi trở lại về phía tâm. @eq:bound-orbit trở thành đẳng thức tại điểm cao nhất đó, nơi $\dot r = 0$ và động năng bằng không.
:::

::: answer chk:orbit-shape
1. Với $u = (1 + e\cos\theta)/p$, $u'' = -e\cos\theta/p$, nên $u'' + u = 1/p$. Đây là @eq:binet với $1/p = GMm^2/L^2$.
2. $r_p = p/(1 + e) = 7000\ \mathrm{km}$, $r_a = p/(1 - e) = 13\,000\ \mathrm{km}$ và $a = p/(1 - e^2) = 10\,000\ \mathrm{km}$. Đây là các số của @chk:keplers-laws, câu 1.
3. $e = \lvert 0{,}81 - 1 \rvert = 0{,}19$. Điểm phóng là điểm viễn tâm, và khoảng cách nhỏ nhất là $r_p = a(1 - e) = r_0(1 - e)/(2 - k^2) = 0{,}81\,r_0/1{,}19 = 0{,}681\,r_0$. Với $r_0 = 6678\ \mathrm{km}$, khoảng cách này là 4546 km, nhỏ hơn bán kính Trái Đất: vật chạm đất.
4. Với tốc độ đó, $E = \tfrac12 mv^2 - GMm/r = 0$, nên @eq:eccentricity-energy cho $e = 1$: một parabol. Năng lượng phụ thuộc vào tốc độ và vào $r$, không phụ thuộc vào hướng của vận tốc, nên mọi hướng đều cho một parabol. Ngoại lệ duy nhất là phóng thẳng lên hoặc thẳng xuống, với $L = 0$, khi đó vật chuyển động trên một đường thẳng.
:::
