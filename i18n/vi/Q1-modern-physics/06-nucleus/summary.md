---
title: Tóm tắt
source: content/Q1-modern-physics/06-nucleus/summary.md
source_hash: "b6051884"
translator: agent
reviewed_by: ""
---

- Nguyên tử Thomson. Trong mẫu nguyên tử Thomson, điện tích dương lấp đầy một quả cầu có kích thước bằng nguyên tử, và các electron nằm bên trong. Với vàng, $n = \qty{5.907e28}{m^{-3}}$ (@eq:rth-number-density) cho bán kính $R = \qty{0.1593}{nm}$ (@eq:rth-atom-radius). Bên trong quả cầu tích điện đều, điện trường tăng theo $r$, còn bên ngoài thì giảm theo $1/r^2$ (@eq:rth-ball-field). Hạt alpha có tham số va chạm $b$ chịu một lực không đổi theo phương vuông góc với đường đi. Hạt lệch một góc $\theta(b)$ cho bởi @eq:rth-thomson-deflection, tối đa là $\theta_\mathrm{max} = Ze^2/(4\pi\varepsilon_0KR)$ (@eq:rth-thomson-max). Với vàng và $\qty{5.0}{MeV}$, góc này là $0{,}0082°$, xấp xỉ góc lệch lớn nhất mà một electron gây ra (@ex:rth-thomson-largest). Lá kim loại dày $\qty{0.4}{\micro m}$ có bề dày $N = 3t/(4R) = 1883$ nguyên tử (@eq:rth-atoms-crossed). Các góc lệch nhỏ cộng lại như một bước ngẫu nhiên, $\theta_0^2 = \frac{2}{3}N\theta_\mathrm{max}^2$ (@eq:rth-thomson-width), và tỉ lệ hạt lệch quá $\theta$ là $\exp(-\theta^2/\theta_0^2)$ (@eq:rth-rayleigh). Ngay cả với nón mà Geiger đã đo, ứng với góc có xác suất lớn nhất $0{,}87°$, tỉ lệ lệch quá $90°$ vẫn chỉ là $10^{-2324}$ (@eq:rth-thomson-90). Nhiều cú đẩy nhỏ không thể làm hạt alpha quay ngược lại (@sec:rth-thomson-atom).
- Các góc lệch lớn của Geiger và Marsden. Người quan sát ngồi ở kính hiển vi đếm các chớp sáng mà hạt alpha tạo ra trên kẽm sunfua; số đếm $N$ có độ bất định khoảng $\sqrt{N}$. Năm 1909, các tấm làm từ tám kim loại hắt hạt alpha trở lại phía nguồn, tấm vàng hắt nhiều gấp 20 lần tấm nhôm (@xp:rth-gm1909). Khoảng một hạt trong 8000 hạt bật trở lại từ bạch kim. Năm 1911, Rutherford giải thích điều này bằng một cú đẩy lớn duy nhất từ một hạt nhân nhỏ, nặng, mang điện dương nằm ở tâm nguyên tử: đó là mẫu nguyên tử Rutherford. Hạt alpha $\qty{7.7}{MeV}$ tiến tới cách hạt nhân vàng $\qty{29.5}{fm}$, nơi lực lớn gấp 29 triệu lần lực lớn nhất trong nguyên tử Thomson. Số đếm của các tấm chia cho $A^{3/2}$ có trung bình 244 và độ lệch chuẩn 22, tính theo đơn vị $10^{-4}$ số đếm mỗi phút (@fig:rth-gm1909-counts). Rutherford tìm được điện tích hạt nhân, tính theo đơn vị $e$, vào khoảng một nửa khối lượng nguyên tử (@sec:rth-large-angles).
- Quỹ đạo hypebol. Điện tích $ze$ có động năng $K$ bị điện tích cố định $Ze$ đẩy ra với lực cho bởi @eq:rth-coulomb. Hạt bay thẳng vào hạt nhân sẽ dừng lại ở khoảng cách tiến gần nhất $d = zZe^2/(4\pi\varepsilon_0K)$ (@eq:rth-closest): $\qty{29.55}{fm}$ với vàng và $\qty{4.86}{fm}$ với nhôm ở $\qty{7.7}{MeV}$ (@ex:rth-closest). Phương trình Binet với hằng số âm (@eq:rth-binet) cho một hypebol có tâm sai $e^2 = 1 + (2b/d)^2$ (@der:rth-orbit, @eq:rth-eccentricity). Góc lệch là $\theta = \pi - 2\varphi_\infty$ (@eq:rth-angle-asymptote), và $b = (d/2)\cot(\theta/2)$ (@thm:rth-impact). Khoảng cách gần nhất là $r_\mathrm{min} = (d/2)(1 + 1/\sin(\theta/2))$ (@eq:rth-rmin), không bao giờ nhỏ hơn $d$, nên hạt bật trở lại không hề chạm vào hạt nhân. Với góc lệch $90°$ trên vàng, $b = \qty{14.77}{fm}$ và $r_\mathrm{min} = \qty{35.67}{fm}$ (@ex:rth-b90). Chuyển động giật lùi của hạt nhân thay $d$ bằng $d(1 + m/M)$ (@eq:rth-recoil-d). Khi đó $\theta$ là góc trong hệ quy chiếu khối tâm; với vàng, sai khác vào khoảng 2 phần trăm (@sec:rth-orbits).
- Tiết diện tán xạ. Chùm $N_\mathrm{in}$ hạt chiếu vào lá kim loại có $nt$ hạt nhân trên một đơn vị diện tích cho $N(>\theta)/N_\mathrm{in} = nt\,\sigma(>\theta)$ khi $nt\sigma \ll 1$ (@eq:rth-count). Tiết diện tán xạ $\sigma$ là diện tích mà mỗi hạt bia chắn trước chùm tia, thường tính bằng barn, $\qty{1e-28}{m^2}$. Với góc lệch quá $\theta$, $\sigma = \pi(d/2)^2\cot^2(\theta/2)$ (@eq:rth-sigma-beyond). Lá vàng dày $\qty{0.4}{\micro m}$ làm lệch quá $90°$ một trong 61 700 hạt alpha $\qty{7.7}{MeV}$ (@ex:rth-fraction-90). Vành nằm giữa $b$ và $b + \mathrm{d}b$ đưa hạt vào góc khối $\mathrm{d}\Omega = 2\pi\sin\theta\,\mathrm{d}\theta$ (@eq:rth-solid-angle). Tỉ số giữa diện tích vành và góc khối là tiết diện tán xạ vi phân ở @eq:rth-dsdo-general, đại lượng cho ta số đếm của máy dò nhỏ (@eq:rth-detector). Với lực Coulomb, đó là công thức Rutherford $\mathrm{d}\sigma/\mathrm{d}\Omega = (d/4)^2/\sin^4(\theta/2)$ (@thm:rth-rutherford), tức $\qty{0.5457}{b}$ nhân với $1/\sin^4(\theta/2)$ đối với vàng ở $\qty{7.7}{MeV}$. Số đếm ở $30°$ và $120°$ theo tỉ số 125,4, bất kể năng lượng và lá kim loại (@ex:rth-ratio). Tiết diện tán xạ toàn phần của điện tích điểm là vô hạn. Sự che chắn của các electron làm công thức hết đúng dưới $0{,}0106°$, và nhiều lần lệch liên tiếp làm công thức bị nhoè dưới khoảng $0{,}5°$ (@sec:rth-cross-section).
- Số liệu năm 1913. Geiger và Marsden kiểm tra từng thừa số của @eq:rth-rutherford với lá kim loại mỏng và màn huỳnh quang quay quanh lá (@xp:rth-gm1913). Với vàng, số đếm giảm 3988 lần từ $15°$ đến $150°$. Khớp $\ln N$ theo $\ln(1/\sin(\theta/2))$ cho số mũ $p = 4{,}163 \pm 0{,}027$ khi dùng cả mười một góc. Từ $45°$ trở lên, số mũ là $4{,}039 \pm 0{,}053$ (@lab:rth-gm1913-angle). Số đếm tăng tỉ lệ với bề dày lá, với hệ số góc 158,3 số đếm mỗi phút trên mỗi xentimét không khí. Với các lá có cùng bề dày tương đương không khí, số đếm tăng theo $A^{1{,}386}$, so với $A^{3/2}$ theo dự đoán. Số đếm tăng theo $(1/v^4)^{1{,}062}$, so với số mũ 1 theo dự đoán. Một số đếm cùng với số hạt trong chùm cho $Z = 97{,}7$ đối với vàng, hay 85 nếu dùng năng lượng ngày nay là $\qty{7.69}{MeV}$ (@ex:rth-gm-charge). Năm 1920, Chadwick thấy điện tích hạt nhân bằng số hiệu nguyên tử, sai khác khoảng 1 phần trăm (@sec:rth-data).
- Kích thước hạt nhân. Với vàng ở $\qty{7.7}{MeV}$, công thức vẫn đúng ở $150°$, nơi $r_\mathrm{min} = \qty{30.07}{fm}$, nên khoảng cách này chỉ là cận trên của kích thước. Trên chì ở $60°$, hạt alpha lệch khỏi công thức khi năng lượng vượt $E_0 = \qty{27.5}{MeV}$, ứng với $r_\mathrm{min} = \qty{12.88}{fm}$ (@fig:rth-departure). Khoảng cách này gồm cả hai bán kính và tầm tác dụng của lực hạt nhân. Electron chỉ cảm nhận điện tích, và cho bán kính căn quân phương $r_\mathrm{rms}$ của điện tích. Quả cầu đều có cùng $r_\mathrm{rms}$ có bán kính hạt nhân $R = \sqrt{5/3}\,r_\mathrm{rms}$ (@eq:rth-equivalent-radius). Bán kính của 908 hạt nhân theo đúng $R = r_0A^{1/3}$ (@eq:rth-radius-law), với $r_0 = \qty{1.2248}{fm}$ khớp cho 834 hạt nhân có $A \ge 40$. Với urani 238, định luật cho $R = \qty{7.59}{fm}$ (@ex:rth-uranium). Trong mọi hạt nhân, mỗi nucleon chiếm cùng một thể tích (@sec:rth-size).
- Proton, neutron và năng lượng liên kết. Năm 1919, Aston thấy khối lượng các nguyên tử gần với số nguyên. Các nguyên tử cùng $Z$ nhưng khác khối lượng là đồng vị của nhau. Số khối $A$ là số nguyên gần nhất với khối lượng nguyên tử tính theo $m_\mathrm{u}$. Năm 1932, Chadwick tìm ra neutron, hạt không mang điện có khối lượng $\qty{1.008665}{u}$ (@eq:rth-chadwick). Hạt nhân gồm $Z$ proton và $N$ neutron, và $A = Z + N$ (@fig:rth-nuclide-chart). Độ hụt khối $\Delta m$ của @eq:rth-mass-defect cho năng lượng liên kết $B = \Delta m\,c^2$. Heli 4 có $B = \qty{28.296}{MeV}$, tức $\qty{7.074}{MeV}$ cho mỗi nucleon (@ex:rth-helium-binding). $B/A$ lớn nhất ở niken 62, bằng $\qty{8.7946}{MeV}$. Với các hạt nhân có trong tự nhiên nặng hơn cacbon 12, $B/A$ nằm giữa 7,4 và $\qty{8.8}{MeV}$ (@fig:rth-binding), nên lực giữa các nucleon có tầm ngắn. Vật chất hạt nhân có khối lượng riêng $\qty{2.16e17}{kg/m^3}$ (@ex:rth-density). Hạt nhân chứa 99,98 phần trăm khối lượng nguyên tử trong $10^{-13}$ thể tích của nguyên tử (@sec:rth-protons-neutrons).
- Thí nghiệm: bia bị giấu. Các viên bi bán kính $r$ lăn đều khắp tấm bìa rộng $W$ trúng đĩa bị giấu bán kính $R$ với tỉ lệ $f = 2(R + r)/W$ (@eq:rth-marble-hits). Tỉ lệ trúng cho biết bề rộng của bia, không cho biết hình dạng. Với đĩa cứng, $b = a\cos(\theta/2)$ với $a = R + r$ (@eq:rth-marble-disc), nên một nửa số lần trúng làm bi lệch hơn $120°$. Các cạnh tấm bìa mà bi lăn ra phân biệt được đĩa với hình vuông (@tbl:rth-marble-shares). Bản ghi mẫu mô phỏng gồm 200 lần lăn cho $R = (4{,}95 \pm 0{,}74)\ \mathrm{cm}$ (@sec:rth-marble-lab).
- Những quan niệm sai. Các hạt alpha bật ngược lại chưa bao giờ chạm vào hạt nhân. Nguyên tử gần như rỗng về khối lượng vẫn làm chậm các hạt mang điện. Tiết diện tán xạ không phải là diện tích của hạt nhân. Công thức Rutherford chỉ đúng khi đủ sáu điều kiện. Hạt nhân không chứa electron. Hạt nhân nhẹ hơn tổng các phần của nó (@sec:rth-misconceptions).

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
| $p$ | số mũ trong định luật góc $N \propto 1/\sin^p(\theta/2)$ | @sec:rth-data |
| $s$ | độ tản mạn của các điểm quanh đường khớp | @sec:rth-data |
| $E_0$ | năng lượng mà từ đó số đếm lệch khỏi công thức | @sec:rth-size |
| $r_\mathrm{rms}$ | bán kính căn quân phương của điện tích hạt nhân | @sec:rth-size |
| $R$ | bán kính hạt nhân, bán kính của quả cầu đều có cùng $r_\mathrm{rms}$ | @sec:rth-size |
| $r_0$ | hằng số trong định luật bán kính | @sec:rth-size |
| $A$ | số khối, số nucleon | @sec:rth-protons-neutrons |
| $N$ | số neutron | @sec:rth-protons-neutrons |
| $m_\mathrm{u}$ | đơn vị khối lượng nguyên tử | @sec:rth-protons-neutrons |
| $m_\mathrm{n}$ | khối lượng neutron | @sec:rth-protons-neutrons |
| $m(A, Z)$ | khối lượng nguyên tử trung hoà có $Z$ proton và $A - Z$ neutron | @sec:rth-protons-neutrons |
| $\Delta m$ | độ hụt khối | @sec:rth-protons-neutrons |
| $B$ | năng lượng liên kết của hạt nhân | @sec:rth-protons-neutrons |
| $\rho$ | khối lượng riêng của vật chất hạt nhân | @sec:rth-protons-neutrons |
| $r$ | bán kính viên bi | @sec:rth-marble-lab |
| $R$ | bán kính đĩa bị giấu | @sec:rth-marble-lab |
| $W$ | bề rộng tấm bìa | @sec:rth-marble-lab |
| $f$ | tỉ lệ số lần lăn trúng bia | @sec:rth-marble-lab |
| $a$ | $R + r$, tham số va chạm lớn nhất còn trúng bia | @sec:rth-marble-lab |
| $\alpha$ | góc giữa pháp tuyến tại điểm chạm và đường đi của viên bi | @sec:rth-marble-lab |
| $N_\mathrm{h}$ | số lần trúng | @sec:rth-marble-lab |
| $u_N$ | độ bất định chuẩn của số lần trúng | @sec:rth-marble-lab |
| $u_R$ | độ bất định chuẩn của bán kính đĩa | @sec:rth-marble-lab |
