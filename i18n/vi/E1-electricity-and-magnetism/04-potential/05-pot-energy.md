---
title: Năng lượng của các điện tích và của trường
source: content/E1-electricity-and-magnetism/04-potential/05-pot-energy.md
source_hash: "cc328be9"
translator: agent
reviewed_by: ""
---

Một [đám mây giông]{.idx sub="năng lượng của"} tích điện giữ một năng lượng lớn, và một tia sét giải phóng nó trong chưa đầy một giây. Trước tia sét, năng lượng đó nằm ở đâu? Trong mục này, ta tìm năng lượng của một hệ điện tích, trước hết từng điện tích một, rồi cho một quả cầu tích điện. Sau đó ta thấy rằng cùng năng lượng đó có thể được tính như một tính chất của trường, trải ra trong không gian quanh các điện tích.

## Năng lượng của một hệ điện tích

Đưa các điện tích từ rất xa vào, từng cái một và thật chậm, để chúng không nhận động năng. Công mà bạn thực hiện là thế năng của hệ. Điện tích thứ nhất không tốn công, vì chưa có điện tích nào khác ở đó. Điện tích thứ hai tốn $q_2$ nhân với điện thế của điện tích thứ nhất tại chỗ của nó, $kq_1q_2/r_{12}$. Điện tích thứ ba tốn $q_3$ nhân với điện thế của hai điện tích đầu, $kq_1q_3/r_{13} + kq_2q_3/r_{23}$, và vân vân. Mỗi cặp điện tích xuất hiện một lần:
$$ U = \sum_{\text{các cặp}} \frac{kq_iq_j}{r_{ij}} . $$ {#eq:pot-system-energy}
Thứ tự đưa các điện tích vào không làm thay đổi tổng. $U$ cũng là công mà các lực điện thực hiện khi các điện tích bay ra xa nhau. Một $U$ âm nghĩa là một hệ liên kết: bạn phải cung cấp năng lượng $|U|$ để tách nó ra.

Có một cách thứ hai để viết tổng này. Gọi $V_i$ là điện thế tại điện tích $q_i$ do mọi điện tích khác gây ra. Khi đó tổng $\sum_i q_iV_i$ đếm mỗi cặp hai lần, một lần từ mỗi đầu, nên
$$ U = \frac12\sum_i q_iV_i . $$ {#eq:pot-half-sum}

::: example ex:pot-assemble (Ba điện tích trên một tam giác)
Các điện tích $q_1 = q_2 = \qty{2.0}{nC}$ và $q_3 = \qty{-2.0}{nC}$ sẽ được đặt tại các đỉnh của một tam giác đều có cạnh $a = \qty{10}{cm}$. Cần bao nhiêu công để đưa chúng từ rất xa vào, từng cái một? Năng lượng của hệ bằng bao nhiêu?

Mỗi cặp có $k|q_iq_j|/a = \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-9}{C})^2/\qty{0.10}{m} = \qty{3.60e-7}{J}$. Đưa $q_1$ vào trước: $W_1 = 0$. Rồi $q_2$, ngược với lực đẩy của $q_1$: $W_2 = \qty{+3.60e-7}{J}$. Rồi $q_3$, bị cả hai hút vào: $W_3 = 2 \times \qty{-3.60e-7}{J} = \qty{-7.20e-7}{J}$, @fig:pot-assemble. Tổng là
$$ U = W_1 + W_2 + W_3 = \qty{-3.60e-7}{J} , $$
tức là tổng trên ba cặp, $+1 - 1 - 1$ lần $\qty{3.60e-7}{J}$. Hệ là một hệ liên kết. Để tách ba điện tích ra lại, bạn phải thực hiện công $\qty{3.60e-7}{J}$. Theo @eq:pot-half-sum, mỗi điện tích dương nằm ở điện thế $k(q - q)/a = 0$, còn $q_3$ ở $2kq/a$, nên $U = \tfrac12 q_3 \times 2kq/a = -kq^2/a$, cùng kết quả.
:::

::: figure fig:pot-assemble {fig=e1-04-assemble width=1 interactive=assemble-charges}
Các điện tích của @ex:pot-assemble được đưa từ rất xa vào, từng cái một. Mỗi bước tốn một công bằng điện tích mới nhân với điện thế của các điện tích đã có mặt. Các bước tốn $0$, rồi $\qty{+0.36}{\mu J}$ ngược với lực đẩy của $q_1$, rồi $\qty{-0.72}{\mu J}$ cho $q_3$, bị cả hai hút vào. Tổng, $\qty{-0.36}{\mu J}$, là năng lượng của hệ.
:::

Cũng tổng này giữ các tinh thể muối ăn lại với nhau. Các ion $+e$ và $-e$ của chúng nằm cách nhau $\qty{0.28}{nm}$, nên mỗi cặp khác dấu có khoảng $\qty{-5}{eV}$. Các cặp ion cùng dấu ở xa hơn thêm vào các số hạng dương, và tổng trên cả tinh thể vẫn âm. @exr:pot-ion-chain tính tổng này cho một hàng ion.

## Năng lượng của một quả cầu tích điện

Với một vật có điện tích trải ra trong nó, tổng của @eq:pot-half-sum trở thành một tích phân trên các mẩu $\mathrm{d}q$:
$$ U = \frac12\int V\,\mathrm{d}q . $$ {#eq:pot-continuous-energy}
Một mặt cầu mỏng bán kính $R$ cho thấy thừa số $\tfrac12$ đến từ đâu. Tích điện cho nó từng chút một. Khi nó mang điện tích $q$, điện thế của nó là $kq/R$ theo @eq:pot-shell, và phần tiếp theo $\mathrm{d}q$ tốn công $kq\,\mathrm{d}q/R$. Từ $0$ tới $Q$,
$$ U = \int_0^Q \frac{kq}{R}\,\mathrm{d}q = \frac{kQ^2}{2R} = \frac12 QV . $$ {#eq:pot-shell-energy}
Những phần đầu tiên đi vào ở điện thế thấp, còn những phần cuối ở điện thế đầy đủ $V = kQ/R$, nên công bằng một nửa của $QV$.

::: derivation der:pot-ball-energy (Năng lượng của một quả cầu tích điện đều)
Xây quả cầu bán kính $R$ và điện tích $Q$ từng lớp một, từ tâm ra ngoài. Khi nó có bán kính $r$, nó mang điện tích $q = Qr^3/R^3$, và điện thế tại mặt của nó là $kq/r = kQr^2/R^3$. Lớp tiếp theo, dày $\mathrm{d}r$, mang $\mathrm{d}q = 3Qr^2\,\mathrm{d}r/R^3$. Đưa nó từ rất xa vào tốn
$$ \mathrm{d}U = \frac{kQr^2}{R^3}\,\frac{3Qr^2\,\mathrm{d}r}{R^3} = \frac{3kQ^2r^4}{R^6}\,\mathrm{d}r . $$
Từ $r = 0$ tới $R$,
$$ U = \frac{3kQ^2}{R^6}\,\frac{R^5}{5} = \frac{3}{5}\frac{kQ^2}{R} . $$ {#eq:pot-ball-energy}
:::

::: lean der:pot-ball-energy
Lean kiểm tra tích phân của phép suy ra này với $R \ne 0$. Với tích phân của Mathlib, nó chỉ ra rằng tích phân của $(kQr^2/R^3)(3Qr^2/R^3)$ từ $0$ tới $R$ là @eq:pot-ball-energy. Điện thế $kq/r$ tại bề mặt của mỗi lớp là giả thiết trong Lean.
:::

Với cùng điện tích và bán kính, quả cầu đặc có $3/5$ và mặt cầu có $1/2$ của $kQ^2/R$. Trong quả cầu đặc, một phần điện tích nằm gần tâm, gần phần điện tích còn lại, nên tốn nhiều công hơn để xây. @fig:pot-build-sphere so sánh hai cách xây. Quả cầu nhựa của @ex:pot-ball có $U = 0{,}6 \times \qty{8.99e9}{N m^2/C^2} \times (\qty{2.0e-8}{C})^2/\qty{0.050}{m} = \qty{4.3e-5}{J}$, một năng lượng nhỏ.

::: figure fig:pot-build-sphere {fig=e1-04-build-sphere width=0.8}
Công để xây một quả cầu tích điện. Mỗi phần điện tích mới $\mathrm{d}q$ được đưa vào ở điện thế $V$ của điện tích $q$ đã có sẵn, và diện tích dưới đường cong là $U/(kQ^2/R)$. Với mặt cầu, $V = kq/R$ là một đường thẳng (nét đứt), và diện tích bằng $1/2$, một nửa hình vuông $QV$. Với quả cầu đặc, $V = (kQ/R)(q/Q)^{2/3}$ tại mặt của phần đã xây. Đường cong nằm cao hơn, và diện tích bằng $3/5$, lớn hơn $1/10$.
:::

::: example ex:pot-dome (Năng lượng của vòm máy Van de Graaff)
Máy phát của trường học ở @est:pot-van-de-graaff có một vòm bán kính $R = \qty{0.15}{m}$ ở $V = \qty{450}{kV}$ và mang điện tích $Q = \qty{7.5}{\mu C}$. Vòm giữ bao nhiêu năng lượng? So sánh nó với một cục pin $\qty{9}{V}$, có thể đưa được khoảng $\qty{0.5}{A h} = \qty{1800}{C}$.

Vòm là một mặt cầu, nên theo @eq:pot-shell-energy
$$ U = \tfrac12 QV = \tfrac12 \times \qty{7.5e-6}{C} \times \qty{4.5e5}{V} = \qty{1.7}{J} . $$
Cục pin cho $\qty{1800}{C} \times \qty{9}{V} = \qty{1.6e4}{J}$, nhiều hơn mười nghìn lần. Vòm có điện áp cao nhưng điện tích nhỏ. Một tia lửa từ nó làm bạn nhói đau, nhưng năng lượng của nó cỡ năng lượng của một quả bóng $\qty{170}{g}$ rơi $\qty{1}{m}$.
:::

::: estimate est:pot-electron-radius (Electron lớn cỡ nào?)
Theo @eq:pot-shell-energy, năng lượng của một điện tích $e$ trên một mặt cầu tăng không giới hạn khi mặt cầu co lại. Một điện tích điểm sẽ có năng lượng vô hạn. Giả sử năng lượng nghỉ $m_\mathrm{e}c^2$ của electron là năng lượng điện của điện tích của nó trên một mặt cầu bán kính $r$. Bỏ qua một thừa số cỡ 1, $ke^2/r \approx m_\mathrm{e}c^2$, nên
$$ r_\mathrm{e} = \frac{ke^2}{m_\mathrm{e}c^2} = \frac{\qty{1.440}{MeV fm}}{\qty{0.511}{MeV}} = \qty{2.82}{fm} , $$
với $ke^2 = \qty{1.440}{MeV fm}$, một giá trị tiện dùng cho nguyên tử và hạt nhân. Độ dài này là [bán kính cổ điển của electron]{.idx key="electron!bán kính cổ điển của"}, và CODATA cho nó bằng $\qty{2.8179e-15}{m}$ [@mohr2025]. Nó cho thang độ dài mà ở đó bức tranh cổ điển về electron không còn đúng. Các va chạm giữa electron và positron ở [máy gia tốc LEP]{.idx} không cho thấy kích thước nào của electron. Hiểu theo bán kính, chúng đặt bán kính đó dưới \qty{1.1e-19}{m}, nhỏ hơn $r_\mathrm{e}$ hơn hai mươi nghìn lần [@schael2013]. Tập E5 trở lại bài toán này, và [lí thuyết trường lượng tử]{.idx} (Tập H2) xử lí năng lượng của electron theo một cách khác.
:::

::: estimate est:pot-fission (Vì sao một hạt nhân urani tách đôi)
Một hạt nhân có bán kính $R \approx r_0A^{1/3}$, với $A$ là số proton và neutron và $r_0 \approx \qty{1.2}{fm}$ [@krane1988]. Một hạt nhân [urani 235]{.idx sub="sự phân hạch của"} đã bắt một neutron có $Z = 92$ proton và $A = 236$, nên $R = \qty{7.42}{fm}$. Coi điện tích $Ze$ của nó như một quả cầu tích điện đều. Theo @eq:pot-ball-energy, năng lượng điện của nó là
$$ U = \frac35\,\frac{k(Ze)^2}{R} = 0.6 \times \frac{92^2 \times \qty{1.440}{MeV fm}}{\qty{7.42}{fm}} = \qty{986}{MeV} . $$
Tách nó thành hai nửa bằng nhau với $Z = 46$ và $A = 118$, nên $R = \qty{5.886}{fm}$ và mỗi nửa có $U = \qty{310.6}{MeV}$. Khi ở xa nhau, hai nửa giữ $\qty{621}{MeV}$, nên sự tách đôi làm năng lượng điện giảm $\qty{365}{MeV}$.

Lực hạt nhân tác dụng theo chiều ngược lại: hai nửa có nhiều mặt ngoài hơn một quả cầu, và mỗi nucleon ở mặt ngoài bị giữ kém chặt hơn. Năng lượng giải phóng thực là khoảng $\qty{200}{MeV}$ [@krane1988]. Phần lớn của nó là động năng của hai nửa, bị lực đẩy giữa chúng đẩy ra xa nhau. Khi tiếp xúc, tâm của chúng cách nhau $2R = \qty{11.77}{fm}$, và lực đẩy có năng lượng $k(46e)^2/\qty{11.77}{fm} = \qty{259}{MeV}$, @fig:pot-fission. Các nửa thật tách ra dưới dạng những giọt bị kéo dài, xa nhau hơn thế, và nhận ít hơn. Năm 1939, [Meitner]{.idx key="Meitner, Lise"} và [Frisch]{.idx key="Frisch, Otto Robert"} đã làm ước lượng này từ điện tích và bán kính của hạt nhân, và tìm được khoảng 200 MeV [@meitner1939].
:::

::: figure fig:pot-fission {fig=e1-04-fission width=0.8}
Năng lượng điện của một hạt nhân urani 236 coi như một quả cầu tích điện đều, $\qty{986}{MeV}$ (bên trái), và của hai nửa của nó theo khoảng cách $d$ giữa hai tâm. Hai nửa có $\qty{880}{MeV}$ khi chúng tiếp xúc, ở $d = \qty{11.8}{fm}$, và $\qty{621}{MeV}$ khi ở xa nhau (nét đứt). Mũi tên đánh dấu $\qty{259}{MeV}$ mà lực đẩy giữa chúng cho chúng khi chúng bay ra xa nhau.
:::

## Năng lượng trong trường

Năng lượng của một mặt cầu tích điện nằm ở đâu? Tính tích phân của $\tfrac12\varepsilon_0E^2$ trên toàn không gian. Bên trong mặt cầu $E = 0$. Bên ngoài, $E = kQ/r^2$, và một lớp cầu mỏng bán kính $r$, dày $\mathrm{d}r$ có thể tích $4\pi r^2\,\mathrm{d}r$:
$$ \int_R^\infty \frac{\varepsilon_0}{2}\,\frac{k^2Q^2}{r^4}\,4\pi r^2\,\mathrm{d}r = 2\pi\varepsilon_0k^2Q^2\int_R^\infty \frac{\mathrm{d}r}{r^2} = \frac{kQ^2}{2R} , $$
vì $2\pi\varepsilon_0 k = 1/2$. Đây là @eq:pot-shell-energy. Vậy ta có thể nói rằng năng lượng của mặt cầu được tích trữ trong trường của nó. Năng lượng trên một đơn vị thể tích là
$$ u_E = \frac{\varepsilon_0E^2}{2} . $$ {#eq:pot-energy-density}
Đây là **mật độ năng lượng điện trường**. Đơn vị của nó là $\mathrm{J/m^3}$. Với quả cầu tích điện đều, cùng tích phân đó trên trường bên trong và bên ngoài cho $3kQ^2/(5R)$, @eq:pot-ball-energy. Kết quả đúng với mọi hệ điện tích đứng yên [@purcell2013; @griffiths2017]: tích phân của $u_E$ trên toàn không gian bằng năng lượng của @eq:pot-system-energy cộng với năng lượng riêng của mỗi điện tích. Chương 5 tìm lại cùng $u_E$ này trong một tụ điện.

@fig:pot-field-energy cho thấy năng lượng của quả cầu ở @ex:pot-ball nằm ở đâu. Một nửa năng lượng của mặt cầu nằm trong $r = 2R$, và một nửa năng lượng của quả cầu đặc nằm trong $r = 5R/3$. Chỉ một phần sáu năng lượng của quả cầu đặc nằm bên trong nó.

::: figure fig:pot-field-energy {fig=e1-04-field-energy width=1}
(a) Năng lượng trên một đơn vị thể tích $u_E = \varepsilon_0E^2/2$ của trường của quả cầu ở @ex:pot-ball. Nó tăng theo $r^2$ ở bên trong, đạt $\qty{0.023}{J/m^3}$ tại mặt quả cầu và giảm theo $1/r^4$ ở bên ngoài. (b) Phần của toàn bộ năng lượng nằm trong bán kính $r$. Với mặt cầu, nó bằng $1 - R/r$ ở bên ngoài. Với quả cầu đặc, nó bằng $1/6$ tại mặt và $1/2$ tại $r = 5R/3$.
:::

Với các điện tích đứng yên, hai bức tranh cho cùng một tổng, và dùng bức tranh nào cũng được. Bức tranh của trường là bức tranh còn đứng vững về sau. Một sóng vô tuyến mang năng lượng qua không gian trống, xa mọi điện tích. Chương 13 tìm ra rằng năng lượng của nó là $u_E$ của điện trường của nó cộng một số hạng tương tự cho từ trường của nó.

::: estimate est:pot-storm-energy (Năng lượng trong không khí của một cơn giông)
Khi [trời đẹp]{.idx key="điện trường khi trời quang"}, điện trường gần mặt đất vào khoảng $\qty{100}{V/m}$ [@feynman1964]. Theo @eq:pot-energy-density, năng lượng trên một đơn vị thể tích của nó là $\tfrac12 \times \const[3]{epsilon_0} \times (\qty{100}{V/m})^2 = \qty{4.4e-8}{J/m^3}$. Ở điện trường đánh thủng của không khí, $\qty{3e6}{V/m}$, nó bằng $\qty{40}{J/m^3}$. Không khí không giữ được nhiều hơn, còn xăng chứa khoảng $\qty{3e10}{J/m^3}$. @fig:pot-air-energy biểu diễn các giá trị này trên cùng một thang. Bên trong một đám mây giông, người ta đo được những điện trường $\qty{1e5}{V/m}$ và lớn hơn [@rakov2003]. Lấy điện trường này trong một khối không khí cạnh $\qty{5}{km}$. Khi đó $u_E = \qty{0.044}{J/m^3}$, thể tích là $\qty{1.25e11}{m^3}$, và năng lượng vào khoảng $\qty{5.5e9}{J}$. Kết quả này khớp với 1 tới 10 GJ của một tia sét trong @est:pot-lightning. Năng lượng của tia sét đã được tích trữ trong trường của đám mây.
:::

::: figure fig:pot-air-energy {fig=e1-04-air-energy width=0.8}
Năng lượng trên một đơn vị thể tích $u_E = \varepsilon_0E^2/2$ của điện trường trong không khí, @est:pot-storm-energy, trên thang logarit. Nó bằng \qty{4.4e-8}{J/m^3} khi trời đẹp, \qty{0.044}{J/m^3} trong một đám mây giông và \qty{40}{J/m^3} ở điện trường đánh thủng, nơi đường thẳng dừng lại. Xăng (nét đứt) chứa khoảng \qty{3e10}{J/m^3}, gần $10^9$ lần nhiều hơn.
:::

::: check chk:pot-energy
1. Ba điện tích bằng nhau $q$ nằm tại các đỉnh của một tam giác đều cạnh $a$. Năng lượng của hệ bằng bao nhiêu?
2. Bạn tăng gấp đôi điện tích trên một quả cầu kim loại. Năng lượng của nó tăng lên bao nhiêu lần?
3. Một vùng có điện trường đều $\qty{1.0e4}{V/m}$. $\qty{1.0}{m^3}$ của trường đó giữ bao nhiêu năng lượng?
:::
