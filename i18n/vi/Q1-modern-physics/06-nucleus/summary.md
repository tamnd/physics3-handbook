---
title: Tóm tắt
source: content/Q1-modern-physics/06-nucleus/summary.md
source_hash: "cbd7ca5d"
translator: agent
reviewed_by: ""
---

- Nguyên tử Thomson. Trong mẫu nguyên tử Thomson, điện tích dương lấp đầy một quả cầu có kích thước bằng nguyên tử, và các electron nằm bên trong. Với vàng, $n = \qty{5.907e28}{m^{-3}}$ (@eq:rth-number-density) cho bán kính $R = \qty{0.1593}{nm}$ (@eq:rth-atom-radius). Bên trong quả cầu tích điện đều, điện trường tăng theo $r$, còn bên ngoài thì giảm theo $1/r^2$ (@eq:rth-ball-field). Hạt alpha có tham số va chạm $b$ chịu một lực không đổi theo phương vuông góc với đường đi. Hạt lệch một góc $\theta(b)$ cho bởi @eq:rth-thomson-deflection, tối đa là $\theta_\mathrm{max} = Ze^2/(4\pi\varepsilon_0KR)$ (@eq:rth-thomson-max). Với vàng và $\qty{5.0}{MeV}$, góc này là $0{,}0082°$, xấp xỉ góc lệch lớn nhất mà một electron gây ra (@ex:rth-thomson-largest). Lá kim loại dày $\qty{0.4}{\micro m}$ có bề dày $N = 3t/(4R) = 1883$ nguyên tử (@eq:rth-atoms-crossed). Các góc lệch nhỏ cộng lại như một bước ngẫu nhiên, $\theta_0^2 = \frac{2}{3}N\theta_\mathrm{max}^2$ (@eq:rth-thomson-width), và tỉ lệ hạt lệch quá $\theta$ là $\exp(-\theta^2/\theta_0^2)$ (@eq:rth-rayleigh). Ngay cả với nón mà Geiger đã đo, ứng với góc có xác suất lớn nhất $0{,}87°$, tỉ lệ lệch quá $90°$ vẫn chỉ là $10^{-2324}$ (@eq:rth-thomson-90). Nhiều cú đẩy nhỏ không thể làm hạt alpha quay ngược lại (@sec:rth-thomson-atom).
- Các góc lệch lớn của Geiger và Marsden. Người quan sát ngồi ở kính hiển vi đếm các chớp sáng mà hạt alpha tạo ra trên kẽm sunfua; số đếm $N$ có độ bất định khoảng $\sqrt{N}$. Năm 1909, các tấm làm từ tám kim loại hắt hạt alpha trở lại phía nguồn, tấm vàng hắt nhiều gấp 20 lần tấm nhôm (@xp:rth-gm1909). Khoảng một hạt trong 8000 hạt bật trở lại từ bạch kim. Năm 1911, Rutherford giải thích điều này bằng một cú đẩy lớn duy nhất từ một hạt nhân nhỏ, nặng, mang điện dương nằm ở tâm nguyên tử: đó là mẫu nguyên tử Rutherford. Hạt alpha $\qty{7.7}{MeV}$ tiến tới cách hạt nhân vàng $\qty{29.5}{fm}$, nơi lực lớn gấp 29 triệu lần lực lớn nhất trong nguyên tử Thomson. Số đếm của các tấm chia cho $A^{3/2}$ có trung bình 244 và độ lệch chuẩn 22, tính theo đơn vị $10^{-4}$ số đếm mỗi phút (@fig:rth-gm1909-counts). Rutherford tìm được điện tích hạt nhân, tính theo đơn vị $e$, vào khoảng một nửa khối lượng nguyên tử (@sec:rth-large-angles).
- Quỹ đạo hypebol. Điện tích $ze$ có động năng $K$ bị điện tích cố định $Ze$ đẩy ra với lực cho bởi @eq:rth-coulomb. Hạt bay thẳng vào hạt nhân sẽ dừng lại ở khoảng cách tiến gần nhất $d = zZe^2/(4\pi\varepsilon_0K)$ (@eq:rth-closest): $\qty{29.55}{fm}$ với vàng và $\qty{4.86}{fm}$ với nhôm ở $\qty{7.7}{MeV}$ (@ex:rth-closest). Phương trình Binet với hằng số âm (@eq:rth-binet) cho một hypebol có tâm sai $e^2 = 1 + (2b/d)^2$ (@der:rth-orbit, @eq:rth-eccentricity). Góc lệch là $\theta = \pi - 2\varphi_\infty$ (@eq:rth-angle-asymptote), và $b = (d/2)\cot(\theta/2)$ (@thm:rth-impact). Khoảng cách gần nhất là $r_\mathrm{min} = (d/2)(1 + 1/\sin(\theta/2))$ (@eq:rth-rmin), không bao giờ nhỏ hơn $d$, nên hạt bật trở lại không hề chạm vào hạt nhân. Với góc lệch $90°$ trên vàng, $b = \qty{14.77}{fm}$ và $r_\mathrm{min} = \qty{35.67}{fm}$ (@ex:rth-b90). Chuyển động giật lùi của hạt nhân thay $d$ bằng $d(1 + m/M)$ (@eq:rth-recoil-d). Khi đó $\theta$ là góc trong hệ quy chiếu khối tâm; với vàng, sai khác vào khoảng 2 phần trăm (@sec:rth-orbits).
- Tiết diện tán xạ. Chùm $N_\mathrm{in}$ hạt chiếu vào lá kim loại có $nt$ hạt nhân trên một đơn vị diện tích cho $N(>\theta)/N_\mathrm{in} = nt\,\sigma(>\theta)$ khi $nt\sigma \ll 1$ (@eq:rth-count). Tiết diện tán xạ $\sigma$ là diện tích mà mỗi hạt bia chắn trước chùm tia, thường tính bằng barn, $\qty{1e-28}{m^2}$. Với góc lệch quá $\theta$, $\sigma = \pi(d/2)^2\cot^2(\theta/2)$ (@eq:rth-sigma-beyond). Lá vàng dày $\qty{0.4}{\micro m}$ làm lệch quá $90°$ một trong 61 700 hạt alpha $\qty{7.7}{MeV}$ (@ex:rth-fraction-90). Vành nằm giữa $b$ và $b + \mathrm{d}b$ đưa hạt vào góc khối $\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta$ (@eq:rth-solid-angle). Tỉ số giữa diện tích vành và góc khối là tiết diện tán xạ vi phân ở @eq:rth-dsdo-general, đại lượng cho ta số đếm của máy dò nhỏ (@eq:rth-detector). Với lực Coulomb, đó là công thức Rutherford $\mathrm{d}\sigma/\mathrm{d}\Omega = (d/4)^2/\sin^4(\theta/2)$ (@thm:rth-rutherford), tức $\qty{0.5457}{b}$ nhân với $1/\sin^4(\theta/2)$ đối với vàng ở $\qty{7.7}{MeV}$. Số đếm ở $30°$ và $120°$ theo tỉ số 125,4, bất kể năng lượng và lá kim loại (@ex:rth-ratio). Tiết diện tán xạ toàn phần của điện tích điểm là vô hạn. Sự che chắn của các electron làm công thức hết đúng dưới $0{,}0106°$, và nhiều lần lệch liên tiếp làm công thức bị nhoè dưới khoảng $0{,}5°$ (@sec:rth-cross-section).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $Z$ | số điện tích của hạt nhân, hoặc của quả cầu Thomson | @sec:rth-thomson-atom |
| $n$ | số nguyên tử trong một đơn vị thể tích | @sec:rth-thomson-atom |
| $\rho$ | khối lượng riêng | @sec:rth-thomson-atom |
| $M$ | khối lượng mol | @sec:rth-thomson-atom |
| $R$ | bán kính quả cầu Thomson, tức bán kính nguyên tử | @sec:rth-thomson-atom |
| $E(r)$ | điện trường của quả cầu tích điện đều ở khoảng cách $r$ | @sec:rth-thomson-atom |
| $Q$ | điện tích của quả cầu tích điện đều | @sec:rth-thomson-atom |
| $m$ | khối lượng hạt alpha | @sec:rth-thomson-atom |
| $v$ | tốc độ hạt alpha | @sec:rth-thomson-atom |
| $K$ | động năng hạt alpha | @sec:rth-thomson-atom |
| $b$ | tham số va chạm | @sec:rth-thomson-atom |
| $F_\perp$ | lực vuông góc với đường đi của hạt | @sec:rth-thomson-atom |
| $\theta$ | góc lệch của hạt | @sec:rth-thomson-atom |
| $\theta_\mathrm{max}$ | góc lệch lớn nhất do một nguyên tử Thomson gây ra | @sec:rth-thomson-atom |
| $t$ | bề dày lá kim loại | @sec:rth-thomson-atom |
| $N$ | số nguyên tử mà hạt đi qua | @sec:rth-thomson-atom |
| $u$ | $b^2/R^2$, một phần diện tích đĩa của nguyên tử | @sec:rth-thomson-atom |
| $\theta_0$ | căn quân phương của góc lệch sau nhiều nguyên tử | @sec:rth-thomson-atom |
| $P(>\theta)$ | tỉ lệ hạt bị lệch quá $\theta$ | @sec:rth-thomson-atom |
| $A$ | khối lượng nguyên tử | @sec:rth-large-angles |
| $z$ | số điện tích của hạt, bằng 2 với hạt alpha | @sec:rth-orbits |
| $v_0$ | tốc độ của hạt khi ở xa hạt nhân | @sec:rth-orbits |
| $F$ | lực Coulomb | @sec:rth-orbits |
| $L$ | mômen động lượng đối với hạt nhân | @sec:rth-orbits |
| $d$ | khoảng cách tiến gần nhất | @sec:rth-orbits |
| $\varphi$ | góc cực quanh hạt nhân | @sec:rth-orbits |
| $u$ | $1/r$, nghịch đảo của khoảng cách | @sec:rth-orbits |
| $p$ | tham số của hypebol, $2b^2/d$ | @sec:rth-orbits |
| $e$ | tâm sai của hypebol | @sec:rth-orbits |
| $\varphi_\infty$ | góc cực của đường tiệm cận | @sec:rth-orbits |
| $r_\mathrm{min}$ | khoảng cách gần nhất từ hạt đến hạt nhân | @sec:rth-orbits |
| $M$ | khối lượng hạt nhân | @sec:rth-orbits |
| $\mu$ | khối lượng rút gọn | @sec:rth-orbits |
| $d_\mathrm{cm}$ | khoảng cách tiến gần nhất trong hệ quy chiếu khối tâm | @sec:rth-orbits |
| $\theta_\mathrm{lab}$ | góc lệch trong hệ quy chiếu phòng thí nghiệm | @sec:rth-orbits |
| $N_\mathrm{in}$ | số hạt trong chùm tia | @sec:rth-cross-section |
| $N(>\theta)$ | số hạt bị lệch quá $\theta$ | @sec:rth-cross-section |
| $\sigma$ | tiết diện tán xạ | @sec:rth-cross-section |
| $\sigma(>\theta)$ | tiết diện tán xạ ứng với góc lệch quá $\theta$ | @sec:rth-cross-section |
| $\mathrm{d}\Omega$ | yếu tố góc khối | @sec:rth-cross-section |
| $\mathrm{d}\sigma/\mathrm{d}\Omega$ | tiết diện tán xạ vi phân | @sec:rth-cross-section |
| $A$ | diện tích của máy đếm | @sec:rth-cross-section |
| $r$ | khoảng cách từ máy đếm đến lá kim loại | @sec:rth-cross-section |
| $\Delta\Omega$ | góc khối của máy đếm | @sec:rth-cross-section |
| $\Delta N$ | số hạt đếm được | @sec:rth-cross-section |
