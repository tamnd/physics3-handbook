---
title: Mẫu nguyên tử Bohr
source: content/Q1-modern-physics/08-bohr-model/02-bhr-bohr-model.md
source_hash: "4c95709b"
translator: agent
reviewed_by: ""
---

Nguyên tử Rutherford ở Chương 6 có một hạt nhân nhỏ và các electron quanh nó. Vật lí cổ điển không cho nguyên tử ấy cơ hội nào. Electron chạy trên đường tròn thì có gia tốc, nên nó bức xạ và xoáy ốc rơi vào hạt nhân, với hiđrô chỉ trong $\qty{15.6}{ps}$ (@ex:cri-collapse). Thế nhưng nguyên tử hiđrô tồn tại mãi, và nó chỉ phát ra những vạch sắc nét. Các số hạng của Ritz ở Mục 1 gợi ra lối thoát. Nếu mỗi số hạng là một năng lượng của nguyên tử, thì nguyên tử chỉ có vài năng lượng được phép. Năm 1913, Bohr biến gợi ý này thành **mẫu nguyên tử Bohr** [@bohr1913].

## Các tiên đề của Bohr

Bohr giữ cơ học Newton và định luật Coulomb cho electron trên quỹ đạo. Ông bỏ sự bức xạ của điện động lực học cổ điển, và thêm một quy tắc dựa trên hằng số Planck.

::: law law:bhr-postulates (Các tiên đề của Bohr) {evidence=xp:bhr-lines lean="none: postulates of a model, tested through the lines that follow from them"}
1. Electron của nguyên tử hiđrô chuyển động trên đường tròn quanh hạt nhân, được lực Coulomb giữ lại, đúng như các định luật Newton. Trên một số quỹ đạo nhất định, nó không bức xạ. Khi đó nguyên tử có năng lượng xác định, và nó ở trong một **trạng thái dừng**.
2. Các quỹ đạo dừng là những quỹ đạo có mômen động lượng bằng một bội nguyên của $\hbar = h/2\pi$:
$$
L = m_\mathrm{e}vr = n\hbar, \qquad n = 1, 2, 3, \ldots
$$ {#eq:bhr-quant}
3. Nguyên tử chỉ phát xạ hay hấp thụ ánh sáng khi nó nhảy từ trạng thái dừng này sang trạng thái dừng khác. Ánh sáng ấy là một phôtôn, mang hiệu năng lượng của hai trạng thái:
$$
h\nu = E_i - E_f.
$$ {#eq:bhr-frequency}
:::

Tiên đề thứ nhất giữ cơ học cổ điển và bỏ bức xạ cổ điển. Tiên đề thứ hai chọn ra các quỹ đạo, @fig:bhr-orbits. Tiên đề thứ ba nối nguyên tử với phôtôn của Einstein ở Chương 4 (@eq:pho-photon-energy). Tần số của ánh sáng không phải là tần số của quỹ đạo, như với một ăngten. Năm 1913, Bohr chưa có lí do sâu xa nào cho các quy tắc này. Ông đánh giá chúng qua những gì chúng dự đoán. Ở đây ta coi hạt nhân đứng yên; Mục 4 cho nó chuyển động.

::: figure fig:bhr-orbits {fig=q1-08-orbits width=1}
Các quỹ đạo Bohr của hiđrô. (a) Trên đường tròn bán kính $r$, lực Coulomb $F$ tạo cho electron gia tốc hướng tâm, còn vận tốc $v$ dọc theo đường tròn. (b) Các quỹ đạo với $n = 1$ đến 4, vẽ đúng tỉ lệ. Bán kính của chúng là $n^2a_0$, nên quỹ đạo $n = 4$ rộng gấp 16 lần quỹ đạo $n = 1$.
:::

## Bán kính và tốc độ

Các tiên đề cho phép những quỹ đạo nào? Hai phương trình xác định bán kính và tốc độ ứng với mỗi $n$.

::: derivation der:bhr-orbits (Bán kính và tốc độ của một quỹ đạo)
Trên đường tròn bán kính $r$, electron có gia tốc hướng tâm $v^2/r$ (@sec:circular-motion). Lực Coulomb của proton tạo ra gia tốc này, theo @eq:rth-coulomb với các điện tích $e$ và $-e$:
$$
\frac{m_\mathrm{e}v^2}{r} = \frac{e^2}{4\pi\varepsilon_0 r^2}.
$$ {#eq:bhr-force}
Tiên đề thứ hai cho $v = n\hbar/(m_\mathrm{e}r)$. Thế vào @eq:bhr-force: $n^2\hbar^2/(m_\mathrm{e}r^3) = e^2/(4\pi\varepsilon_0 r^2)$. Giải ra $r$:
$$
r_n = n^2a_0, \qquad a_0 = \frac{4\pi\varepsilon_0\hbar^2}{m_\mathrm{e}e^2}.
$$ {#eq:bhr-radius}
Khi đó $v_n = n\hbar/(m_\mathrm{e}n^2a_0)$, và với $a_0$ từ @eq:bhr-radius,
$$
v_n = \frac{v_1}{n}, \qquad v_1 = \frac{e^2}{4\pi\varepsilon_0\hbar}.
$$ {#eq:bhr-speed}
:::

Độ dài $a_0$ là **bán kính Bohr**. Thay các hằng số vào, $a_0 = \const[4]{a_0}$, cỡ nửa ångström. Đó đúng là cỡ kích thước của nguyên tử mà thuyết động học chất khí đã tìm ra. Các quỹ đạo lớn lên theo $n^2$, @fig:bhr-orbits, còn tốc độ giảm theo $1/n$. Vì vậy electron chạy nhanh nhất trên quỹ đạo nhỏ nhất, nơi lực mạnh nhất.

::: example ex:bhr-ground-speed (Electron trên quỹ đạo nhỏ nhất)
Tìm tốc độ, lực, gia tốc và thời gian đi một vòng trên quỹ đạo $n = 1$.

Theo @eq:bhr-speed, $v_1 = e^2/(4\pi\varepsilon_0\hbar) = \qty{2.188e6}{m/s}$. Tức là $c/137{,}04$, nên thuyết tương đối chỉ thay đổi chuyển động một chút. Số thuần tuý $v_1/c$ là hằng số cấu trúc tinh tế $\alpha$, mà Mục 6 sẽ trở lại. Lực bằng $e^2/(4\pi\varepsilon_0a_0^2) = \qty{8.24e-8}{N}$, và gia tốc là $\qty{9.04e22}{m/s^2}$. Một vòng mất $2\pi a_0/v_1 = \qty{1.520e-16}{s}$, nên mỗi giây electron quay $6{,}58 \times 10^{15}$ vòng.
:::

## Các mức năng lượng

Mỗi vạch là hiệu của hai năng lượng, nên ta cần năng lượng của từng quỹ đạo. Đó là động năng của electron cộng với thế năng của cặp hạt. Nhân @eq:bhr-force với $r/2$: động năng là $K = \frac{1}{2}m_\mathrm{e}v^2 = e^2/(8\pi\varepsilon_0 r)$. Thế năng là $U = -e^2/(4\pi\varepsilon_0 r)$, lớn gấp đôi và mang dấu âm. Vậy $E = K + U = -e^2/(8\pi\varepsilon_0 r)$, và trên quỹ đạo $n$, với $r_n$ từ @eq:bhr-radius:

::: theorem thm:bhr-levels (Các mức năng lượng của hiđrô) {lean="none: the levels and the transition frequencies are a target of the Lean list of Q1 (Physlib Hydrogen/Rydberg.lean, energyLevel and transitionFrequency) that is not written yet"}
Theo các tiên đề của Bohr, với hạt nhân đứng yên, nguyên tử hiđrô có các năng lượng
$$
E_n = -\frac{e^2}{8\pi\varepsilon_0a_0}\,\frac{1}{n^2} = -\frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^2}\,\frac{1}{n^2}, \qquad n = 1, 2, 3, \ldots
$$ {#eq:bhr-energy}
Một bước nhảy từ mức $n_i$ xuống mức thấp hơn $n_f$ phát ra ánh sáng có số sóng
$$
\tilde{\nu} = \frac{E_{n_i} - E_{n_f}}{hc} = \frac{m_\mathrm{e}e^4}{8\varepsilon_0^2h^3c}\left(\frac{1}{n_f^2} - \frac{1}{n_i^2}\right).
$$ {#eq:bhr-lines}
:::

Các năng lượng được phép là các **mức năng lượng** của nguyên tử, @fig:bhr-levels. Thay các hằng số vào, $E_1 = \qty{-13.606}{eV}$, $E_2 = \qty{-3.401}{eV}$ và $E_3 = \qty{-1.512}{eV}$. Mức $n = 1$ là **trạng thái cơ bản**, trạng thái có năng lượng thấp nhất. Để yên, nguyên tử rơi về mức này và ở lại đó. Các mức phía trên là các **trạng thái kích thích**. Chúng dồn về phía $E = 0$, nơi electron tự do. Muốn kéo electron ra khỏi trạng thái cơ bản thì cần **năng lượng ion hoá**, trong mẫu này bằng $\qty{13.606}{eV}$.

@eq:bhr-lines có dạng công thức Rydberg, @eq:bhr-rydberg, với $m = n_f$ và $n = n_i$. Các số hạng của Ritz chính là các mức: $T_n = -E_n/(hc)$. Một dãy là tập các bước nhảy kết thúc trên cùng một mức. Các vạch Lyman kết thúc trên $n = 1$, các vạch Balmer trên $n = 2$ và các vạch Paschen trên $n = 3$. Hằng số trước dấu ngoặc chỉ gồm $m_\mathrm{e}$, $e$, $\varepsilon_0$, $h$ và $c$. Mục 3 tính hằng số ấy và so nó với $R_\mathrm{H}$.

::: figure fig:bhr-levels {fig=q1-08-levels width=1}
Các mức năng lượng của hiđrô theo @eq:bhr-energy, với các bước nhảy của ba dãy đầu vẽ bằng mũi tên. Các bước nhảy Lyman kết thúc trên trạng thái cơ bản, các bước nhảy Balmer trên $n = 2$ và các bước nhảy Paschen trên $n = 3$. Mỗi mũi tên là một phôtôn có năng lượng bằng độ dài của mũi tên.
:::

::: example ex:bhr-halpha-energy (Phôtôn của H-alpha)
Tìm năng lượng và bước sóng của phôtôn phát ra khi nhảy từ $n = 3$ xuống $n = 2$.

Theo @eq:bhr-energy, $E_3 - E_2 = \qty{13.6057}{eV} \times (1/4 - 1/9) = \qty{1.8897}{eV}$. Vậy $\lambda = hc/(E_3 - E_2) = \qty{656.11}{nm}$ trong chân không. Vạch đo được nằm ở $\qty{656.46}{nm}$ trong chân không. Mẫu cho kết quả ngắn hơn $\qty{0.35}{nm}$, sai 5 phần $10^4$. Sai số này lớn hơn nhiều so với độ bất định của vạch, và Mục 4 tìm ra nguyên nhân của nó.
:::

Các mức cũng giải thích vì sao hiđrô lạnh hấp thụ rất ít vạch. Nguyên tử chỉ hấp thụ một phôtôn nếu phôtôn ấy nâng nó từ mức đang có lên một mức cao hơn. Ở nhiệt độ phòng, $k_\mathrm{B}T = \qty{0.026}{eV}$, nhỏ hơn rất nhiều so với $\qty{10.2}{eV}$ để đi từ $n = 1$ lên $n = 2$. Chưa tới $10^{-170}$ số nguyên tử ở trạng thái $n = 2$, nên hiđrô lạnh chỉ hấp thụ các vạch Lyman, trong vùng tử ngoại xa. Nó không thể hấp thụ các vạch Balmer, vì hầu như không nguyên tử nào xuất phát từ $n = 2$.

## Các quỹ đạo lớn

Bohr kiểm tra các quy tắc của mình với vật lí cổ điển. Một electron cổ điển trên đường tròn bức xạ ở tần số quỹ đạo của nó và ở các bội nguyên của tần số ấy. Tần số quỹ đạo là $f_n = v_n/(2\pi r_n)$. Với @eq:bhr-radius và @eq:bhr-speed,
$$
f_n = \frac{v_1}{2\pi a_0}\,\frac{1}{n^3} = \frac{m_\mathrm{e}e^4}{4\varepsilon_0^2h^3}\,\frac{1}{n^3}.
$$ {#eq:bhr-orbit-frequency}
Còn một bước nhảy từ $n$ xuống $n - 1$ thì phát ra tần số $\nu = \frac{1}{2}f_1\left[1/(n - 1)^2 - 1/n^2\right]$, theo @eq:bhr-lines. Biểu thức trong ngoặc bằng $(2n - 1)/[n^2(n - 1)^2]$, nên $\nu/f_n = (2n - 1)n/[2(n - 1)^2]$. Với quỹ đạo nhỏ, hai tần số khác xa nhau; với quỹ đạo lớn, chúng gặp nhau, @fig:bhr-correspondence:

| $n$ | 2 | 3 | 5 | 10 | 20 | 100 | 1000 |
| --- | --- | --- | --- | --- | --- | --- | --- |
| $\nu/f_n$ | 3,000 | 1,875 | 1,406 | 1,173 | 1,080 | 1,015 | 1,0015 |

Như vậy, khi $n$ lớn, ánh sáng của một bước nhảy có đúng tần số mà vật lí cổ điển chờ đợi từ quỹ đạo. Bước nhảy từ $n$ xuống $n - 2$ cho tần số cỡ $2f_n$, tức hoạ âm bậc hai. Các quy tắc của Bohr trả lại vật lí cũ ở nơi các bước giữa các quỹ đạo nhỏ. Mục 6 trở lại sự trùng khớp này, điều mà Bohr nâng thành một nguyên lí.

::: figure fig:bhr-correspondence {fig=q1-08-correspondence width=1}
Tần số ánh sáng của một bước nhảy, chia cho tần số quỹ đạo $f_n$ ở @eq:bhr-orbit-frequency, theo $n$. Với các bước nhảy từ $n$ xuống $n - 1$, tỉ số giảm từ 3 về 1 khi $n$ tăng. Với các bước nhảy từ $n$ xuống $n - 2$, tỉ số giảm về 2; nó bằng 12 ở $n = 3$ và 6 ở $n = 4$, nằm trên phạm vi của đồ thị. Khi $n$ lớn, ánh sáng có các tần số của một quỹ đạo cổ điển và các hoạ âm của nó (nét đứt).
:::

Những nguyên tử lớn như thế có thật. Các đám khí trong vũ trụ chứa nguyên tử hiđrô ở các trạng thái có $n$ trên 100, rộng cỡ một micrômét. Năm 1965, Höglund và Mezger tìm thấy vạch của bước nhảy từ $n = 110$ xuống $n = 109$ bằng một kính thiên văn vô tuyến, ở $\qty{5009}{MHz}$ [@hoglund1965]. Công thức Bohr, với hiệu chỉnh nhỏ ở Mục 4, cho $\qty{5008.9}{MHz}$. Tần số quỹ đạo của $n = 110$ chỉ thấp hơn 1,4 phần trăm.

::: check chk:bhr-bohr-model
1. Từ quỹ đạo $n = 1$ sang quỹ đạo $n = 3$, bán kính, tốc độ và năng lượng thay đổi theo những thừa số nào?
2. Một chất khí có các nguyên tử ở trạng thái $n = 4$, và mỗi nguyên tử có thể nhảy xuống bất kì mức nào thấp hơn. Khi các nguyên tử rơi về trạng thái cơ bản, chất khí có thể phát ra bao nhiêu vạch khác nhau, và chúng thuộc những dãy nào?
3. Nếu electron chuyển động trên một quỹ đạo cổ điển, thì vì sao với $n$ nhỏ tần số của ánh sáng phát ra lại khác tần số quỹ đạo?
:::
