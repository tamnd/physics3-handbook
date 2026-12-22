---
title: Bài tập
source: content/A1-astronomy/05-spectra/exercises.md
source_hash: "0f643197"
translator: agent:m1ch12
reviewed_by: ""
---

## Dịch chuyển Doppler

::: exercise exr:spc-earth-orbit (Trái Đất cũng chuyển động) {level=1 kind=computation}
Trái Đất đi quanh Mặt Trời với tốc độ $\qty{29.8}{km/s}$ (@ex:sky-orbit-speed). Một ngôi sao ở xa nằm trong mặt phẳng quỹ đạo, theo hướng của mũi tên dài trên @fig:spc-exr-earth-orbit. (a) Ở chỗ nào trong các chỗ A đến D thì Trái Đất đi thẳng về phía ngôi sao, và ở chỗ nào thì đi thẳng ra xa nó? (b) Chuyển động của Trái Đất làm vạch H$\alpha$ của ngôi sao, ở $\qty{656.28}{nm}$, dịch đi bao nhiêu ở hai chỗ đó? (c) Ngôi sao đi ra xa Mặt Trời với tốc độ $\qty{20.0}{km/s}$. Một người quan sát trên Trái Đất đo được vận tốc xuyên tâm bao nhiêu ở A, B, C và D? (d) Vì sao các nhà thiên văn phải hiệu chỉnh mọi vận tốc xuyên tâm đo được theo chuyển động của Trái Đất?
:::

::: figure fig:spc-exr-earth-orbit {fig=a1-05-exr-earth-orbit width=0.5}
Quỹ đạo của Trái Đất quanh Mặt Trời, nhìn từ phía bắc, với Trái Đất ở bốn chỗ cách nhau một phần tư năm và mũi tên vận tốc của nó ở mỗi chỗ. Mũi tên dài chỉ về một ngôi sao ở xa trong mặt phẳng quỹ đạo. Không theo tỉ lệ (@exr:spc-earth-orbit).
:::

::: exercise exr:spc-resolving-speed (Tốc độ nhỏ nhất mà một máy quang phổ thấy được) {level=1 kind=computation}
Một máy quang phổ có năng suất phân giải $R$ tách được hai vạch có bước sóng khác nhau $\lambda/R$ (@sec:spc-prism-grating). (a) Chứng tỏ rằng vận tốc xuyên tâm làm một vạch dịch đi $\lambda/R$ là $c/R$, như nhau với mọi vạch. (b) Tìm nó với $R = 1000$ và với $R = 100\,000$. (c) Cần năng suất phân giải bao nhiêu để tách hai mép Mặt Trời trong @ex:spc-sun-edge, mà các vạch H$\alpha$ của chúng khác nhau $\qty{0.0088}{nm}$?
:::

::: exercise exr:spc-galaxy-lines (Hai vạch của một thiên hà) {level=2 kind=computation}
Các vạch K và H của canxi ion hóa nằm ở $\qty{393.366}{nm}$ và $\qty{396.847}{nm}$ trong không khí khi đứng yên [@kramida2026]. Trong quang phổ của một thiên hà, chúng ở $\qty{399.27}{nm}$ và $\qty{402.80}{nm}$, đọc đến $\qty{0.01}{nm}$. (a) Tìm dịch chuyển đỏ từ mỗi vạch. (b) Tìm vận tốc xuyên tâm từ mỗi vạch theo @eq:spc-radial-velocity. (c) Việc đọc đến $\qty{0.01}{nm}$ cho độ bất định nào của tốc độ? Hai vạch có phù hợp nhau không? (d) Bạn chờ đợi vạch H$\alpha$ của thiên hà này, khi đứng yên ở $\qty{656.28}{nm}$, ở đâu?
:::

::: exercise exr:spc-binary (Cân một sao đôi bằng các vạch của nó) {level=2 kind=data}
@fig:spc-exr-binary cho các vận tốc xuyên tâm của hai ngôi sao của một sao đôi, từ độ dịch của các vạch của chúng trong tám ngày. Các số đọc là mô phỏng. (a) Đọc chu kì $P$, vận tốc xuyên tâm $\gamma$ của cả cặp, và nửa khoảng dao động $K_\mathrm{A}$ và $K_\mathrm{B}$ của hai sao. (b) Cả hai sao đi quanh khối tâm chung của chúng. Sao nào nặng hơn, và nặng hơn bao nhiêu lần (@ex:binary-masses)? (c) Coi các quỹ đạo là đường tròn nhìn từ cạnh bên. Mỗi sao chuyển động trên một đường tròn bán kính $K P/(2\pi)$. Tìm khoảng cách $a$ giữa hai sao theo au. (d) Tìm hai khối lượng theo định luật thứ ba của Kepler ở dạng của @ex:binary-masses. (e) Hai vạch H$\alpha$ cách nhau bao nhiêu nanômét khi hai sao chuyển động nhanh nhất dọc theo đường ngắm?
:::

::: figure fig:spc-exr-binary {fig=a1-05-exr-binary width=1}
Các vận tốc xuyên tâm của hai sao A và B của một sao đôi theo thời gian, mô phỏng với độ bất định $\qty{3}{km/s}$ cho mỗi số đọc, cùng các đường cong khớp với chúng. Đường nằm ngang đứt nét là vận tốc xuyên tâm của cả cặp (@exr:spc-binary).
:::

::: exercise exr:spc-sun-synodic (Trái Đất đuổi theo mép Mặt Trời) {level=3 kind=derivation}
@ex:spc-sun-edge tìm chu kì của Mặt Trời từ độ dịch ở hai mép của nó. Trái Đất đi quanh Mặt Trời cùng chiều với chiều quay của Mặt Trời. Coi trục của Mặt Trời vuông góc với đường ngắm. (a) Trái Đất chuyển động với tốc độ $v_\mathrm{E}$ vuông góc với đường đến Mặt Trời, ở khoảng cách $d = \qty{1}{au}$. Chứng tỏ rằng chuyển động này cộng thêm $+v_\mathrm{E} R_\odot/d$ vào vận tốc xuyên tâm của một mép và $-v_\mathrm{E} R_\odot/d$ vào mép kia. (b) Chứng tỏ rằng $v_\mathrm{E} R_\odot/d = 2\pi R_\odot/(\qty{1}{yr})$, và tìm nó theo km/s. (c) Chứng tỏ rằng hai mép cho chu kì $T_\mathrm{syn}$ của sự quay của Mặt Trời nhìn từ Trái Đất đang chuyển động, và chu kì $T_\mathrm{sid}$ so với các sao suy ra từ $1/T_\mathrm{sid} = 1/T_\mathrm{syn} + 1/(\qty{1}{yr})$. (d) Lấy $T_\mathrm{syn} = \qty{25.2}{d}$. Tìm $T_\mathrm{sid}$.
:::
