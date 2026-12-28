---
title: Tiết diện tán xạ
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/06-orb-cross-section.md
source_hash: "9628c9e1"
translator: agent:m1ch12
reviewed_by: ""
---

Không ai có thể nhắm một hạt alpha vào một hạt nhân với một tham số va chạm chọn trước. Hạt nhân có bề ngang $10^{-14}$ m, còn một chùm hạt rộng hơn nhiều triệu lần. Điều có thể làm là bắn một chùm rộng vào một lá mỏng và đếm xem có bao nhiêu hạt đi ra ở mỗi góc. Khi đó các tham số va chạm phân bố ngẫu nhiên, và số đếm ở một góc đo phần chùm hạt bị đưa tới đó. Mục này biến @eq:orb-coulomb-angle thành một dự đoán cho số đếm đó.

## Chùm hạt, bia và máy đếm

Cho một chùm rộng mang $j$ hạt trong một đơn vị thời gian qua mỗi đơn vị diện tích vuông góc với nó, và cho nó chiếu vào một tâm. Các hạt đi qua vành giữa $b$ và $b + \mathrm{d}b$ quanh trục cắt qua diện tích $2\pi b\,\mathrm{d}b$. Theo @eq:orb-deflection, tất cả chúng bị lệch cùng một góc, giữa $\Theta$ và $\Theta + \mathrm{d}\Theta$. Chúng đi ra trong một mặt nón mỏng quanh trục, chiếm góc khối (math3:N2) $\mathrm{d}\Omega = 2\pi\sin\Theta\,\mathrm{d}\Theta$ (@fig:orb-beam-ring).

::: figure fig:orb-beam-ring {fig=m3-05-beam-ring width=0.9}
Các hạt đi qua một vành bán kính $b$ và bề rộng $\mathrm{d}b$ quanh trục đều bị lệch một góc $\Theta$. Chúng đi ra trong một mặt nón có góc khối $\mathrm{d}\Omega = 2\pi\sin\Theta\,\mathrm{d}\Theta$. Diện tích của vành là tiết diện tán xạ $\mathrm{d}\sigma$ ứng với mặt nón đó.
:::

Ứng với một tập hướng, **tiết diện tán xạ cổ điển** $\mathrm{d}\sigma$ là diện tích ngang chùm hạt mà các hạt đi qua đó bị đưa vào các hướng ấy. Với mặt nón, nó là diện tích của vành, $\mathrm{d}\sigma = 2\pi b\,|\mathrm{d}b|$. Chia cho góc khối:

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{b}{\sin\Theta}\left|\frac{\mathrm{d}b}{\mathrm{d}\Theta}\right| . $$ {#eq:orb-dsigma}

Đây là tiết diện tán xạ vi phân. Dấu của $\mathrm{d}b/\mathrm{d}\Theta$ không quan trọng, vì diện tích là một số dương. Tiết diện tán xạ toàn phần $\sigma$ là tích phân của @eq:orb-dsigma theo mọi hướng, tức diện tích phần chùm hạt bị lệch đi dù ít dù nhiều.

Một tiết diện tán xạ chuyển được thành một số đếm. Một lá mỏng bề dày $t$ chứa $n$ nguyên tử trong một đơn vị thể tích, nên mỗi đơn vị diện tích của nó chứa $nt$ tâm. Nếu lá đủ mỏng để mỗi hạt đi gần nhiều nhất một tâm, một máy đếm nhìn góc khối $\Delta\Omega$ ở góc $\Theta$ sẽ bắt được tỉ lệ

$$ \frac{\Delta N}{N} = nt\,\frac{\mathrm{d}\sigma}{\mathrm{d}\Omega}\,\Delta\Omega $$ {#eq:orb-count}

trong số các hạt đập vào lá. Diện tích và cường độ của chính chùm hạt biến mất khỏi tỉ số của hai số đếm.

## Quả cầu cứng

Với quả cầu cứng, @eq:orb-hard-sphere cho $b = a\cos(\Theta/2)$ và $|\mathrm{d}b/\mathrm{d}\Theta| = (a/2)\sin(\Theta/2)$. Với $\sin\Theta = 2\sin(\Theta/2)\cos(\Theta/2)$, @eq:orb-dsigma trở thành

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \frac{a^2}{4} , \qquad \sigma = 4\pi\cdot\frac{a^2}{4} = \pi a^2 . $$ {#eq:orb-hard-sphere-sigma}

Một quả cầu cứng đưa chùm hạt đều vào mọi hướng, số hạt bật thẳng trở lại cũng nhiều như số hạt đi lệch sang bên. Tiết diện tán xạ toàn phần của nó là diện tích cái bóng của nó, $\pi a^2$. Đây là trường hợp duy nhất trong chương này mà tiết diện tán xạ bằng diện tích của bia như chùm hạt nhìn thấy.

::: example ex:orb-argon (Nguyên tử argon như những quả cầu cứng)
*Bài toán.* Coi một nguyên tử argon là một quả cầu cứng bán kính \qty{0.18}{nm}. Một chùm nguyên tử argon đi qua khí argon ở \qty{273}{K} và một atmôtphe, nơi có \qty{2.69e25}{m^{-3}} nguyên tử. Các nguyên tử khí chậm hơn chùm hạt nhiều, nên coi chúng là đứng yên. Tìm tiết diện tán xạ toàn phần và quãng đường trung bình mà một nguyên tử của chùm đi được trước khi bị lệch. Tìm cả tỉ lệ các va chạm làm nó bật ngược lại trong hệ quy chiếu khối tâm.

*Lời giải.* Hai quả cầu bán kính \qty{0.18}{nm} chạm nhau khi tâm của chúng cách nhau \qty{0.36}{nm}. Vậy chuyển động tương đối là chuyển động của một chất điểm va vào một quả cầu cứng bán kính $a = \qty{0.36}{nm}$, và $\sigma = \pi a^2 = \qty{0.407}{nm^2}$. Trên một quãng khí dài $x$, chùm hạt gặp $n\sigma x$ tâm trên mỗi đơn vị diện tích của nó, nên quãng đường tự do trung bình của nó là $1/(n\sigma) = 1/((\qty{2.69e25}{m^{-3}})(\qty{4.07e-19}{m^2})) = \qty{91}{nm}$. Tiết diện tán xạ như nhau theo mọi hướng, nên một nửa số va chạm làm nguyên tử của chùm bật ngược lại, $\Theta > 90^\circ$.

*Kiểm tra.* Quãng đường tự do trung bình bằng 27 lần khoảng cách trung bình giữa các nguyên tử khí, \qty{3.3}{nm}. Vậy một nguyên tử của chùm đi qua nhiều nguyên tử khí rồi mới va vào một nguyên tử. Khi đó chùm hạt yếu dần theo $e^{-n\sigma x}$, nên sau \qty{1}{\micro m}, phần chưa bị va chạm của nó là $e^{-11}$. Trong hệ phòng thí nghiệm, hai nguyên tử có khối lượng bằng nhau, nên nguyên tử của chùm không bao giờ bật ngược lại, như @sec:orb-lab-frame cho thấy.
:::

## Công thức Rutherford

Với lực đẩy giữa hai điện tích, @eq:orb-coulomb-angle cho $b = (d/2)\cot(\Theta/2)$ và $|\mathrm{d}b/\mathrm{d}\Theta| = (d/4)/\sin^2(\Theta/2)$. Khi đó @eq:orb-dsigma cho công thức mà Rutherford tìm ra năm 1911 [@rutherford1911]:

$$ \frac{\mathrm{d}\sigma}{\mathrm{d}\Omega} = \left(\frac{d}{4}\right)^2\frac{1}{\sin^4(\Theta/2)} = \left(\frac{k}{4E}\right)^2\frac{1}{\sin^4(\Theta/2)} . $$ {#eq:orb-rutherford}

Công thức có ba phần mà một số đếm có thể kiểm tra. Nó tăng theo $k^2$, bình phương của tích các điện tích, và nó như nhau với lực đẩy và lực hút. Nó giảm theo $1/E^2$. Và ở một năng lượng cố định, nó giảm theo $1/\sin^4(\Theta/2)$, dốc ở góc nhỏ và thoải ở góc lớn. Với các hạt alpha của @ex:orb-closest trên vàng, $(d/4)^2 = \qty{0.568}{b}$, trong đó một barn bằng \qty{1e-28}{m^2}. Công thức cho \qty{9840}{b/sr} ở $10^\circ$, \qty{2.27}{b/sr} ở $90^\circ$ và \qty{0.65}{b/sr} ở $150^\circ$, tức giảm $15\,000$ lần (@fig:orb-cross-section).

Tỉ lệ bị lệch quá một góc $\Theta_0$ không cần tích phân theo các hướng. Mọi hạt có $b < b(\Theta_0)$ đều bị lệch nhiều hơn, và chúng lấp đầy một đĩa:

$$ \sigma(\Theta > \Theta_0) = \pi b(\Theta_0)^2 = \pi\left(\frac{d}{2}\right)^2\cot^2\frac{\Theta_0}{2} . $$ {#eq:orb-sigma-beyond}

::: example ex:orb-foil (Tỉ lệ bị một lá vàng làm bật ngược lại)
*Bài toán.* Các hạt alpha của @ex:orb-closest chiếu vào một lá vàng dày \qty{0.40}{\micro m}. Vàng có \qty{5.90e28}{m^{-3}} nguyên tử. Tỉ lệ hạt alpha bị lệch quá $90^\circ$ là bao nhiêu?

*Lời giải.* Theo @eq:orb-sigma-beyond với $\cot 45^\circ = 1$, $\sigma(\Theta > 90^\circ) = \pi(\qty{15.07}{fm})^2 = \qty{714}{fm^2} = \qty{7.14}{b}$. Lá chứa $nt = (\qty{5.90e28}{m^{-3}})(\qty{4.0e-7}{m}) = \qty{2.36e22}{m^{-2}}$ hạt nhân trên một đơn vị diện tích. Tỉ lệ đó là $nt\sigma = (\qty{2.36e22}{m^{-2}})(\qty{7.14e-28}{m^2}) = 1{,}68\times10^{-5}$, một hạt alpha trong $59\,000$ hạt.

*Kiểm tra.* Các hạt nhân phủ một phần $1{,}68\times10^{-5}$ của lá bằng những đĩa \qty{7.14}{b}, nên hai đĩa hầu như không bao giờ chồng lên nhau. Vậy một hạt nhân duy nhất làm hạt lệch đi, như @eq:orb-count giả thiết. Tỉ lệ này tăng tỉ lệ với bề dày. Con số một trên tám nghìn của Geiger và Marsden năm 1909 đến từ một tấm platin dày, nơi các hạt alpha bị bật ngược lại ở mọi độ sâu [@geiger1909].
:::

## Tiết diện toàn phần không có giới hạn

Bây giờ cho $\Theta_0$ tiến tới không trong @eq:orb-sigma-beyond. Hàm cotang tăng không giới hạn, và $\sigma$ cũng vậy. Mọi hạt của chùm, dù đi qua xa đến đâu, đều bị lệch một chút, khoảng $d/b$. Vậy tiết diện tán xạ toàn phần của lực đẩy giữa hai điện tích không có giới hạn. Điều này đúng với mọi lực vươn tới mọi khoảng cách. Trong cơ học cổ điển, chỉ một lực có biên, như quả cầu cứng, mới cho một tiết diện toàn phần hữu hạn.

Trong vật chất, hạt nhân không trần. Các electron của nó bao quanh nó, và ở xa thì nguyên tử không mang điện. Một mô hình đơn giản cắt lực đẩy ở một bán kính chắn $a_\mathrm{s}$:

$$ U = \frac{k}{r}\,e^{-r/a_\mathrm{s}} . $$ {#eq:orb-screened}

Với vàng, một lựa chọn thường dùng là $a_\mathrm{s} = \qty{0.011}{nm}$, bằng khoảng 360 lần $d$. Tính bằng máy, @eq:orb-deflection cho góc lệch của lực này, và @eq:orb-dsigma cho tiết diện tán xạ của nó (@fig:orb-cross-section). Trên $10^\circ$, hai tiết diện tán xạ khớp nhau đến nửa phần trăm, vì các hạt alpha đó đi qua sâu bên trong lớp electron. Ở $1^\circ$, tiết diện có chắn thấp hơn mười phần trăm, và dưới $0{,}1^\circ$ nó giảm xuống thấp hơn nhiều. Tỉ lệ bị lệch quá $0{,}01^\circ$ nhỏ hơn 36 lần khi có chắn.

::: figure fig:orb-cross-section {fig=m3-05-cross-section width=1}
Tiết diện tán xạ của hạt alpha \qty{7.7}{MeV} trên vàng. (a) Tiết diện tán xạ vi phân theo góc, cả hai trục theo thang logarit. Các đường là công thức Rutherford @eq:orb-rutherford (nét liền) và lực đẩy có chắn @eq:orb-screened với $a_\mathrm{s} = \qty{0.011}{nm}$ (nét đứt), tính từ @eq:orb-deflection. (b) Tiết diện tán xạ ứng với góc lớn hơn $\Theta_0$. Đường cong có chắn vẫn không có giới hạn khi $\Theta_0 \to 0$, nhưng nó tăng chậm hơn nhiều.
:::

Tuy vậy, tiết diện tán xạ toàn phần có chắn vẫn không có giới hạn. Hàm mũ trong @eq:orb-screened không bao giờ đúng bằng không, nên mọi hạt vẫn bị lệch một góc nhỏ xíu nào đó. Máy đếm không thấy được các góc dưới một góc nhỏ nhất nào đó. Vì thế một tiết diện toàn phần đo được luôn là tiết diện tán xạ ứng với các góc lớn hơn góc đó. Cơ học lượng tử thay đổi điều này: ở đó, một lực có thế năng giảm nhanh hơn $1/r^2$ có tiết diện tán xạ toàn phần hữu hạn.

::: check chk:orb-cross-section
1. Chứng tỏ rằng $\sigma(\Theta > \Theta_0) = \pi a^2\cos^2(\Theta_0/2)$ với một quả cầu cứng, và nó bằng $\pi a^2$ khi $\Theta_0 = 0$.
2. Tiết diện tán xạ Rutherford ở $90^\circ$ thay đổi bao nhiêu lần nếu năng lượng của các hạt alpha giảm một nửa? Nếu lá vàng được thay bằng lá bạc, $Z = 47$, ở cùng năng lượng?
3. Dùng @eq:orb-rutherford để tìm tỉ số của các số đếm ở $30^\circ$ và ở $150^\circ$.
4. Vì sao một máy đếm ở góc nhỏ thấy được các electron chắn hạt nhân, còn một máy đếm ở góc lớn thì không?
:::
