---
title: Lưỡng cực từ
source: content/E4-electrodynamics/02-multipoles/05-mpl-magnetic.md
source_hash: "3c3d81de"
translator: agent
reviewed_by: ""
---

Nam châm đĩa ở phần mở đầu không có từ tích, vậy mà trường của nó giảm theo $1/r^3$, giống trường của một lưỡng cực điện. E1 đã lấy tổng theo định luật Biot-Savart quanh một vòng dòng điện và tìm được cùng trường ở xa ấy (@eq:bsv-dipole), với mômen $\mathbf{m} = IA\,\hat{\mathbf{n}}$ (@sec:mag-torque). Mục này tìm lại trường đó theo một cách song song với lớp lưỡng cực của @sec:mpl-dipole. Sau đó mục này so sánh lưỡng cực từ với lưỡng cực điện, và tìm ra chỗ duy nhất mà chúng khác nhau: tại nguồn. Vạch \qty{21}{cm} của hydro đo được sự khác nhau ấy.

## Vòng dây là một lớp lưỡng cực

Một vòng dây mang dòng điện $I$. Nhìn vòng dây từ một điểm P không có dòng điện chạy qua. Vòng dây chiếm một góc khối $\Omega$ trên bầu trời của P. Lấy $\Omega$ dương khi từ P thấy dòng điện chạy ngược chiều kim đồng hồ, tức là phía mà $\hat{\mathbf{n}}$ hướng tới theo quy tắc bàn tay phải (@fig:mpl-loop).

::: derivation der:mpl-loop-angle (Trường của vòng dây tính từ góc khối)
Định luật Biot-Savart cho trường tại $\mathbf{r}$ là
$$ \mathbf{B} = \frac{\mu_0I}{4\pi}\oint\frac{\mathrm{d}\mathbf{l}'\times\mathbf{R}}{R^3} , \qquad \mathbf{R} = \mathbf{r} - \mathbf{r}' . $$
Dời P một bước nhỏ $\delta\mathbf{r}$. Nhìn từ P, việc đó giống như dời vòng dây một đoạn $-\delta\mathbf{r}$. Góc khối là thông lượng của $\mathbf{R}/R^3$ qua một mặt bất kì có biên là vòng dây, và ở ngoài P thì $\mathbf{R}/R^3$ có divergence bằng không. Vậy thông lượng qua mặt cũ, mặt mới và dải nằm giữa chúng cộng lại bằng không, và độ thay đổi của $\Omega$ bằng trừ thông lượng đi ra qua dải. Xét một bước dời vòng dây dọc theo $\hat{\mathbf{n}}$; dấu của kết quả vẫn đúng với mọi bước. Phần tử $\mathrm{d}\mathbf{l}'$ quét nên mảnh $\mathrm{d}\mathbf{l}'\times(-\delta\mathbf{r})$ của dải, với pháp tuyến hướng ra ngoài. Do đó
$$ \delta\Omega = \oint(\mathrm{d}\mathbf{l}'\times\delta\mathbf{r})\cdot\frac{\mathbf{R}}{R^3} = -\,\delta\mathbf{r}\cdot\oint\frac{\mathrm{d}\mathbf{l}'\times\mathbf{R}}{R^3} = -\frac{4\pi}{\mu_0I}\,\mathbf{B}\cdot\delta\mathbf{r} , $$
trong đó bước ở giữa hoán vị vòng tích hỗn tạp. Vì $\delta\Omega = \delta\mathbf{r}\cdot\nabla\Omega$ với mọi bước dời,
$$ \mathbf{B} = -\mu_0\nabla\psi , \qquad \psi = \frac{I\,\Omega}{4\pi} . $$ {#eq:mpl-loop-potential}
:::

So sánh với @eq:mpl-layer: một lớp lưỡng cực có cường độ $\mathcal{D}$ có thế $\mathcal{D}\,\Omega/4\pi\varepsilon_0$. Vậy một vòng dòng điện tạo ra trường của một lớp lưỡng cực từ có cường độ $I$, trải trên một mặt bất kì có biên là vòng dây. Trên trục của một vòng dây tròn bán kính $b$, ở độ cao $z$, góc khối bằng $2\pi(1 - z/\sqrt{z^2 + b^2})$, và @eq:mpl-loop-potential cho $B_z = \mu_0Ib^2/2(z^2 + b^2)^{3/2}$, như ở E1 (@eq:bsv-loop-axis). Có một điểm khác với lớp lưỡng cực điện. Một đường đi xuyên qua vòng dây một lần, theo chiều của trường qua vòng, thì quay về điểm xuất phát với $\Omega$ đã giảm đi $4\pi$, nên $\psi$ đã giảm đi $I$. Với $\mathbf{B} = -\mu_0\nabla\psi$, đó là định luật Ampère, $\oint\mathbf{B}\cdot\mathrm{d}\mathbf{l} = \mu_0I$. Vì thế $\psi$ chỉ là một thế trên những đường không xuyên qua vòng dây.

::: figure fig:mpl-loop {fig=e4-02-loop width=1}
Một vòng dây và một cặp điện tích có cùng trường ở xa. (a) Một vòng dòng điện $I$, cắt qua trục của nó, và góc khối $\Omega$ mà nó chiếm khi nhìn từ P. Các đường sức của $\mathbf{B}$ đi lên qua vòng dây và quay xuống ở bên ngoài vòng. (b) Một điện tích $+q$ ở phía trên một điện tích $-q$, với $\mathbf{p}$ hướng lên. Ở xa, các đường sức ở (a) và (b) giống nhau. Giữa hai điện tích, các đường sức của $\mathbf{E}$ hướng xuống, ngược chiều $\mathbf{p}$; bên trong vòng dây, các đường sức của $\mathbf{B}$ hướng lên, cùng chiều $\mathbf{m}$.
:::

Ở xa một vòng dây phẳng nhỏ có diện tích $A$, vòng dây chiếm góc khối $\Omega = A\cos\theta/r^2$, với $\theta$ đo từ $\hat{\mathbf{n}}$. Vậy $\psi = \mathbf{m}\cdot\mathbf{r}/4\pi r^3$ với $\mathbf{m} = IA\,\hat{\mathbf{n}}$. Đây là @eq:mpl-dipole-potential với $\mathbf{p}/\varepsilon_0$ thay bằng $\mathbf{m}$, và phép lấy gradien đã cho @eq:mpl-dipole-field nay cho
$$ \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\,\hat{\mathbf{r}} - \mathbf{m}}{r^3} . $$ {#eq:mpl-magnetic-field}
Một vòng dây không phẳng thì ở xa chiếm góc khối $\mathbf{a}\cdot\hat{\mathbf{r}}/r^2$, trong đó $\mathbf{a} = \tfrac{1}{2}\oint\mathbf{r}'\times\mathrm{d}\mathbf{l}'$ là diện tích vectơ của nó. Vậy mômen của nó là $\mathbf{m} = I\mathbf{a}$, dù vòng dây có hình dạng nào. Nam châm là một tập hợp đông đảo các mômen như thế. Mỗi nguyên tử sắt hay neodymi mang một mômen sinh ra từ spin của các electron, và trong nam châm các mômen này cùng hướng về một phía. Các mômen cộng lại, nên một vật có độ từ hoá $\mathbf{M}$, tức mômen trong mỗi mét khối, có $\mathbf{m} = \mathbf{M}V$.

::: example ex:mpl-disc-moment (Mômen của nam châm đĩa)
Điện thoại ở phần mở đầu chỉ \qty{195}{\micro T} ở \qty{5}{cm} tính từ đĩa, trên mặt bàn, trong mặt phẳng của đĩa, với trường hướng xuống. Tìm mômen của đĩa, độ từ hoá của nó và $\mu_0M$. Đĩa có đường kính \qty{10}{mm} và dày \qty{3}{mm}.

*Ước lượng.* Trường cỡ $\mu_0m/4\pi r^3$, nên $m \approx \qty{2e-4}{T} \times \qty{1.25e-4}{m^3}/(\qty{1e-7}{T.m/A}) = \qty{0.25}{A.m^2}$.

*Lời giải.* Mặt bàn là mặt phẳng của đĩa, nên P nằm trên mặt phẳng xích đạo của lưỡng cực, $\mathbf{m}\cdot\hat{\mathbf{r}} = 0$, và @eq:mpl-magnetic-field cho $\mathbf{B} = -\mu_0\mathbf{m}/4\pi r^3$. Trường hướng ngược chiều $\mathbf{m}$, tức hướng xuống khi cực bắc hướng lên. Với $r = \qty{0.05}{m}$ và $B = \qty{195e-6}{T}$,
$$ m = \frac{4\pi r^3B}{\mu_0} = \qty{0.244}{A.m^2} . $$
Đĩa có bán kính $a = \qty{0.005}{m}$ và độ dày $t = \qty{0.003}{m}$, nên thể tích của nó là $V = \pi a^2t = \qty{2.36e-7}{m^3}$, và
$$ M = \frac{m}{V} = \qty{1.03e6}{A/m} , \qquad \mu_0M = \qty{1.30}{T} . $$

*Kiểm tra.* Đơn vị: $\unit{T.m^3}/(\unit{T.m/A}) = \unit{A.m^2}$. Nam châm làm từ neodymi, sắt và bo được bán với cảm ứng từ dư từ 1,2 đến \qty{1.4}{T}, và với một nam châm giữ nguyên độ từ hoá thì cảm ứng từ dư bằng $\mu_0M$. Mômen của một nguyên tử sắt khoảng $2\mu_\mathrm{B}$, nên đĩa chứa các mômen đã xếp cùng hướng của khoảng $10^{22}$ nguyên tử.
:::

## Trường tại nguồn

Ở xa, hai loại lưỡng cực có cùng một trường. Ở gần thì không, như @fig:mpl-loop cho thấy. Một lập luận về thông lượng cho biết sự khác nhau lớn đến đâu. Vẽ mặt phẳng của một vòng dây nhỏ, và trong mặt phẳng đó vẽ một đĩa bán kính $R$, có tâm trùng với tâm vòng dây và lớn hơn vòng dây. Ngoài đĩa, trường trên mặt phẳng là trường lưỡng cực trên mặt phẳng xích đạo của nó, $-\mu_0\mathbf{m}/4\pi r^3$. Thông lượng của trường này đi xuống qua phần mặt phẳng ngoài đĩa là
$$ \int_R^\infty\frac{\mu_0m}{4\pi r^3}\,2\pi r\,\mathrm{d}r = \frac{\mu_0m}{2R} . $$
Các đường sức của $\mathbf{B}$ không bao giờ kết thúc, nên mọi đường sức đi xuống qua mặt phẳng ở ngoài đĩa đều phải đi lên qua đĩa. Thông lượng đi lên qua đĩa bằng $\mu_0m/2R$, và trường trung bình trên đĩa bằng $\mu_0\mathbf{m}/2\pi R^3$, cùng chiều $\mathbf{m}$ (@fig:mpl-contact (a)).

Các đường sức của $\mathbf{E}$ thì có kết thúc, ở các điện tích. Giữa hai điện tích của một lưỡng cực điện, trường hướng ngược chiều $\mathbf{p}$, và với một lưỡng cực điểm, trường này bị ép vào trong một điểm. Trung bình của $\mathbf{E}$ trên một quả cầu bán kính $R$ chứa mọi điện tích có một dạng gọn. Cho quả cầu mật độ đều $1/V$. Khi đó trung bình trên quả cầu của trường do một điện tích $q$ tại $\mathbf{r}'$ gây ra bằng trừ lực mà điện tích ấy chịu từ quả cầu (định luật III Newton). Bên trong một quả cầu đều, trường đó bằng $\mathbf{r}'/3\varepsilon_0V$, nên trường trung bình của $q$ bằng $-q\mathbf{r}'/3\varepsilon_0V$. Lấy tổng theo các điện tích, ta được $-\mathbf{p}/3\varepsilon_0V$. Trung bình của $\mathbf{B}$ trên một quả cầu chứa mọi dòng điện cần đến thế vectơ của Chương 4, và bằng $2\mu_0\mathbf{m}/3V$ [@jackson1999, Mục 5.6]. Đặt cạnh nhau, với $V = 4\pi R^3/3$,
$$ \overline{\mathbf{E}} = -\frac{\mathbf{p}}{4\pi\varepsilon_0R^3} , \qquad \overline{\mathbf{B}} = \frac{2\mu_0\mathbf{m}}{4\pi R^3} . $$ {#eq:mpl-mean-fields}
Trung bình của $\mathbf{B}$ trên quả cầu bằng trung bình trên đĩa. Ở ngoài các nguồn, các trường lưỡng cực không góp gì vào các trung bình này. Lí do là trung bình của $3\hat{r}_i\hat{r}_j$ theo mọi hướng bằng $\delta_{ij}$, và số hạng ấy triệt tiêu $-\mathbf{p}$ hoặc $-\mathbf{m}$. Vậy toàn bộ trung bình đến từ nguồn. Một lưỡng cực điểm phải mang phần đó dưới dạng một số hạng tại gốc toạ độ, với hàm delta $\delta^3(\mathbf{r})$:
$$ \mathbf{E} = \frac{1}{4\pi\varepsilon_0}\,\frac{3(\mathbf{p}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{p}}{r^3} - \frac{\mathbf{p}}{3\varepsilon_0}\,\delta^3(\mathbf{r}) , \qquad \mathbf{B} = \frac{\mu_0}{4\pi}\,\frac{3(\mathbf{m}\cdot\hat{\mathbf{r}})\hat{\mathbf{r}} - \mathbf{m}}{r^3} + \frac{2\mu_0\mathbf{m}}{3}\,\delta^3(\mathbf{r}) . $$ {#eq:mpl-contact}
Tích phân của mỗi số hạng delta trên quả cầu, chia cho $V$, cho @eq:mpl-mean-fields. Các số hạng tiếp xúc này không làm thay đổi trường tại bất kì điểm nào ở ngoài nguồn. Chúng chỉ có vai trò khi trường được lấy trung bình trên một vùng chứa nguồn, và một electron trong nguyên tử làm đúng như vậy.

::: figure fig:mpl-contact {fig=e4-02-contact width=1}
Trường tại nguồn. (a) Mặt phẳng của một vòng dây nhỏ, cắt qua trục của nó. Thông lượng đi xuống qua phần mặt phẳng ngoài đĩa bán kính $R$ (mũi tên màu xám) quay lên qua đĩa (mũi tên màu nhấn), nên trường trung bình trên đĩa bằng $\mu_0\mathbf{m}/2\pi R^3$, cùng chiều $\mathbf{m}$. (b) Cũng lát cắt ấy qua một cặp điện tích. Các đường sức cắt mặt phẳng ở giữa hai điện tích hướng xuống, ngược chiều $\mathbf{p}$. (c) Đám mây electron của nguyên tử hydro ở trạng thái thấp nhất, vẽ thành một mật độ lớn nhất tại proton. Lấy trung bình trên đám mây, trường lưỡng cực của proton triệt tiêu và chỉ còn lại số hạng tiếp xúc.
:::

## Vạch 21 xentimét

Ở trạng thái thấp nhất, electron của hydro là một đám mây tròn có mật độ lớn nhất tại proton, bằng $1/\pi a_0^3$ trên mỗi mét khối, trong đó $a_0$ là bán kính Bohr. Proton là một nam châm nhỏ có mômen $\mu_\mathrm{p}$, còn electron là một nam châm có mômen $\mu_\mathrm{e}$ nằm trong trường của proton. Lấy trung bình trên một đám mây tròn, phần lưỡng cực của @eq:mpl-contact cho kết quả bằng không. Chỉ còn lại số hạng tiếp xúc, và trường trung bình tại electron bằng $\tfrac{2}{3}\mu_0\mathbf{m}_\mathrm{p}/\pi a_0^3$. Năng lượng $-\mathbf{m}_\mathrm{e}\cdot\overline{\mathbf{B}}$ thấp nhất khi hai mômen cùng chiều. Electron mang điện âm, nên mômen của nó ngược chiều spin, và ở trạng thái thấp hơn hai spin ngược chiều nhau. Theo cơ học lượng tử của hai spin 1/2, hai trạng thái cách nhau $4\mu_\mathrm{e}\mu_\mathrm{p}$ nhân với $\tfrac{2}{3}\mu_0/\pi a_0^3$. Hai nam châm cổ điển quay từ chiều này sang chiều kia thì chỉ chênh nhau $2\mu_\mathrm{e}\mu_\mathrm{p}$ nhân với cùng thừa số đó. Hiệu năng lượng là
$$ \Delta E = \frac{8\mu_0}{3}\,\frac{\mu_\mathrm{e}\,\mu_\mathrm{p}}{\pi a_0^3} . $$ {#eq:mpl-hyperfine}
Khi spin của electron lật, nguyên tử phát ra hoặc hấp thụ một photon có năng lượng này (@fig:mpl-hydrogen).

::: figure fig:mpl-hydrogen {fig=e4-02-hydrogen width=0.9}
Hai trạng thái thấp nhất của hydro. (a) Với số hạng tiếp xúc của một vòng dòng điện (trường hợp đo được), trạng thái có spin của electron và của proton cùng chiều nằm cao hơn trạng thái có hai spin ngược chiều một lượng $h \times \qty{1420}{MHz}$. (b) Nếu proton là một cặp từ tích, số hạng tiếp xúc của nó sẽ có dấu và độ lớn như số hạng của trường điện, $-\tfrac{1}{3}$ thay cho $\tfrac{2}{3}$. Thứ tự của hai trạng thái sẽ đảo lại, và khoảng cách giữa chúng chỉ còn một nửa.
:::

::: example ex:mpl-hydrogen (Vạch của hydro từ số hạng tiếp xúc)
Tìm tần số và bước sóng của photon từ @eq:mpl-hyperfine. Các mômen là $\mu_\mathrm{e} = \qty{9.2848e-24}{J/T}$ và $\mu_\mathrm{p} = \qty{1.4106e-26}{J/T}$.

*Ước lượng.* Trường của proton ở khoảng cách $a_0$ cỡ $\mu_0\mu_\mathrm{p}/4\pi a_0^3 = \qty{1e-7}{T.m/A} \times \qty{1.4e-26}{J/T}/\qty{1.5e-31}{m^3} \approx \qty{0.01}{T}$. Electron nằm trong trường đó có năng lượng $\mu_\mathrm{e}B \approx \qty{1e-25}{J}$. Vài lần giá trị ấy, chia cho $h$, được khoảng một gigahéc.

*Lời giải.* Với $a_0 = \const{a_0}$,
$$ \Delta E = \frac{8\mu_0\mu_\mathrm{e}\mu_\mathrm{p}}{3\pi a_0^3} = \qty{9.43e-25}{J} , $$
tức 5,88 micrôelectronvôn. Tần số là $\nu = \Delta E/h = \qty{1.4228e9}{Hz}$, và bước sóng là $\lambda = c/\nu = \qty{0.2107}{m}$. Proton không đứng yên. Electron và proton cùng quay quanh khối tâm của chúng, nên đám mây co lại theo thừa số $1 + m_\mathrm{e}/m_\mathrm{p}$ và mật độ của nó tại proton giảm theo lập phương của thừa số ấy. Nhờ đó tần số giảm xuống còn \qty{1420.49}{MHz}.

*Kiểm tra.* Tần số đo được là \qty{1420.405751766}{MHz} [@gould1994], nên phép tính lệch 6 phần $10^5$. Phần còn lại đến từ các hiệu ứng nhỏ của điện động lực học lượng tử và từ kích thước của proton. Nếu proton là một cặp từ tích, số hạng tiếp xúc $-\tfrac{1}{3}$ sẽ cho khoảng cách chỉ bằng một nửa, \qty{711}{MHz}, với hai trạng thái theo thứ tự ngược lại. Vạch đo được cho biết trường bên trong proton hướng cùng chiều mômen của nó. Mômen của proton sinh ra từ các điện tích chuyển động, chứ không phải từ các từ tích.
:::

Ewen và Purcell tìm thấy vạch này trên bầu trời vô tuyến năm 1951, phát ra từ khí hydro giữa các vì sao [@ewen1951]. Với bước sóng \qty{21}{cm}, nó đi xuyên qua lớp bụi che khuất ánh sáng của các ngôi sao, và các nhà thiên văn vô tuyến dùng nó để vẽ bản đồ các nhánh của Ngân Hà.

## Nam châm bên trong Trái Đất

F4 đã khớp từ trường của Trái Đất bằng các hàm điều hoà cầu (@sec:lgd-earth). Các số hạng bậc 1 là một lưỡng cực ở tâm, có trường $B_0 = \qty{29733}{nT}$ trên xích đạo của nó vào năm 2025 (@ex:lgd-earth-dipole). Theo @eq:mpl-magnetic-field, mômen của nó bằng $4\pi a^3B_0/\mu_0$, với $a$ là bán kính của mô hình, tức khoảng $\qty{7.7e22}{A.m^2}$. Trục của nó nghiêng \qty{9.21}{°} so với trục quay, và mômen của nó hướng về phía nam, nên đầu phía bắc của nó là một cực nam. Lưỡng cực này mang 93 % công suất của trường ở mặt đất (@eq:lgd-lowes). Không ai nghĩ rằng có một thanh nam châm nằm trong lõi: sắt mất độ từ hoá ở trên khoảng \qty{770}{°C}, mà lõi thì nóng hơn nhiều. Lưỡng cực sinh ra từ các dòng điện trong sắt lỏng của lõi ngoài. Nó có dạng của @eq:mpl-magnetic-field vì lõi nằm rất sâu dưới mặt đất. Khi trường tới chỗ chúng ta, các số hạng bậc cao đã giảm đi hết, giống như các số hạng của một điện tích ở xa.

::: check chk:mpl-magnetic
1. Một vòng dây hình vuông cạnh \qty{2}{cm} mang dòng điện \qty{3}{A}. Mômen của nó bằng bao nhiêu, và nó tạo ra trường bằng bao nhiêu ở cách \qty{50}{cm}, trên trục và trên mặt phẳng xích đạo của nó?
2. Điện thoại chỉ \qty{24.4}{\micro T} ở \qty{10}{cm} tính từ một đĩa, trên mặt bàn. Bạn dự đoán số đọc bằng bao nhiêu ở \qty{10}{cm} ngay phía trên đĩa, trên trục của nó?
3. Trung bình của $\mathbf{B}$ trên một quả cầu chứa một vòng dây hướng cùng chiều $\mathbf{m}$. Vì sao cùng lập luận ấy không làm cho trung bình của $\mathbf{E}$ trên một quả cầu bao quanh một lưỡng cực hướng cùng chiều $\mathbf{p}$?
:::
