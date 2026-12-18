---
title: Tóm tắt
source: content/M1-mechanics/12-orbits/summary.md
source_hash: "fc0d9610"
translator: agent:m1ch12
reviewed_by: ""
---

- Các định luật Kepler. Các hành tinh chuyển động trên những elip có Mặt Trời ở một tiêu điểm (@law:kepler-first). Đoạn thẳng nối Mặt Trời với một hành tinh quét những diện tích bằng nhau trong những khoảng thời gian bằng nhau (@law:kepler-second). Bình phương chu kì tỉ lệ với lập phương kích thước quỹ đạo, $T^2 = 4\pi^2r^3/(GM)$ với quỹ đạo tròn (@eq:kepler-third-circular). Đó là các định luật của số liệu. Quỹ đạo của tám hành tinh theo Horizons ủng hộ định luật III đến một phần nghìn, và Sao Mộc cho thấy một sai lệch nhỏ.
- Elip. Một elip có bán trục lớn $a$, bán trục nhỏ $b = a\sqrt{1 - e^2}$ và tâm sai $e = c/a$. Nhìn từ một tiêu điểm, nó có phương trình $r = p/(1 + e\cos\theta)$ với $p = a(1 - e^2)$ (@eq:ellipse-polar). Điểm gần nhất và điểm xa nhất ở các khoảng cách $r_p = a(1 - e)$ và $r_a = a(1 + e)$.
- Bài toán Kepler. Một vật khối lượng $m$ chuyển động dưới lực hấp dẫn $-GMm\,\mathbf{r}/r^3$ của một vật đứng yên khối lượng $M$ (@mod:kepler-problem). Mô hình coi cả hai vật là chất điểm và bỏ qua mọi vật khác. Mục 12.5 cho vật trung tâm chuyển động.
- Lực xuyên tâm. Một lực dọc theo đường nối với một tâm cố định không có mômen lực đối với tâm đó, nên động lượng góc $\mathbf{L}$ không đổi (@der:angular-momentum-conservation). Quỹ đạo nằm trong mặt phẳng vuông góc với $\mathbf{L}$, và diện tích quét được mỗi giây là $L/(2m)$ (@eq:areal-velocity). Đó là định luật II Kepler, đúng với mọi lực xuyên tâm, không chỉ với lực hấp dẫn (@der:kepler-second-law).
- Thế năng hiệu dụng. Năng lượng $E = \tfrac12 mv^2 - GMm/r$ không đổi. Với $L$ cố định, chuyển động theo bán kính là một chuyển động một chiều trong thế năng hiệu dụng $U_\text{eff} = L^2/(2mr^2) - GMm/r$ (@eq:effective-potential). Các điểm quay lui là nơi $E = U_\text{eff}$. Một quỹ đạo có $E < 0$ là quỹ đạo liên kết, với $r \le GMm/(-E)$, và một quỹ đạo có $E \ge 0$ đi ra vô cùng. Cực tiểu của $U_\text{eff}$ là quỹ đạo tròn, với tốc độ $v_c = \sqrt{GM/R}$ (@eq:circular-speed).
- Hình dạng. Với $u = 1/r$ và lấy góc $\theta$ làm biến, phương trình theo bán kính trở thành $u'' + u = GMm^2/L^2$ (@eq:binet). Nghiệm của nó là đường conic $r(1 + e\cos(\theta - \varpi)) = p$ với $p = L^2/(GMm^2)$ (@eq:orbit). Đó là một elip khi $0 \le e < 1$, một parabol khi $e = 1$ và một hypebol khi $e > 1$. Tâm lực ở một tiêu điểm, và đó là định luật I Kepler (@der:kepler-first-law). Vectơ tâm sai chỉ về điểm cận tâm và không đổi (@eq:eccentricity-vector), và $e^2 = 1 + 2EL^2/(G^2M^2m^3)$ (@eq:eccentricity-energy).
- Phóng vào quỹ đạo. Một vật được phóng vuông góc với bán kính tại $r_0$ với tốc độ $kv_c$ có $e = \lvert k^2 - 1 \rvert$ và $a = r_0/(2 - k^2)$ (@eq:launch-orbit). Khi $k = \sqrt2$, vật thoát ra trên một parabol.
- Lean kiểm tra gì. physics3-lean kiểm tra @der:kepler-second-law, @der:effective-potential và @der:kepler-first-law trong @mod:kepler-problem. Nó coi là cho trước rằng chuyển động nằm trong một mặt phẳng và vật không bao giờ ở tại tâm. Chương này suy ra mặt phẳng đó từ $\mathbf{L}$ không đổi.

| Ký hiệu | Ý nghĩa | Đơn vị | Mục |
| --- | --- | --- | --- |
| $a$ | bán trục lớn của một elip | m, au | @sec:keplers-laws |
| $b$ | bán trục nhỏ | m, au | @sec:keplers-laws |
| $e$ | tâm sai | | @sec:keplers-laws |
| $p$ | tham số tiêu | m, au | @sec:keplers-laws |
| $r_p$, $r_a$ | khoảng cách của điểm cận tâm và điểm viễn tâm | m, au | @sec:keplers-laws |
| $T$ | chu kì của một quỹ đạo | s, ngày, năm | @sec:keplers-laws |
| $GM$ | tham số hấp dẫn của vật trung tâm | m³/s² | @sec:keplers-laws |
| $\mathbf{L}$ | động lượng góc đối với tâm lực | kg m²/s | @sec:central-forces |
| $\mathrm{d}A/\mathrm{d}t$ | tốc độ quét diện tích, $L/(2m)$ | m²/s | @sec:central-forces |
| $E$ | năng lượng của quỹ đạo | J | @sec:effective-potential |
| $U_\text{eff}$ | thế năng hiệu dụng của chuyển động theo bán kính | J | @sec:effective-potential |
| $v_c$ | tốc độ trên quỹ đạo tròn | m/s | @sec:effective-potential |
| $u$ | nghịch đảo khoảng cách, $1/r$ | 1/m | @sec:orbit-shape |
| $\mathbf{e}$ | vectơ tâm sai | | @sec:orbit-shape |
| $\varpi$ | góc của điểm cận tâm | rad | @sec:orbit-shape |
