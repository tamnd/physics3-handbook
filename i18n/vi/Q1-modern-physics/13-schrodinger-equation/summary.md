---
title: Tóm tắt
source: content/Q1-modern-physics/13-schrodinger-equation/summary.md
source_hash: "935e1327"
translator: agent
reviewed_by: ""
---

- Một phương trình cho sóng vật chất. Một hạt tự do có sóng phẳng $\Psi = Ae^{i(kx - \omega t)}$ với $p = \hbar k$ và $E = \hbar\omega$ (@eq:sch-plane). Các đạo hàm của sóng biến $E = p^2/(2m)$ thành phương trình tự do @eq:sch-free: năng lượng trở thành $i\hbar\,\partial/\partial t$ và động lượng trở thành $-i\hbar\,\partial/\partial x$. Thêm thế năng $U(x)$, ta được phương trình Schrödinger @eq:sch-schrodinger, cho một hạt chậm không có spin trong một $U$ thực (@law:sch-schrodinger). Phương trình là một phỏng đoán được kiểm tra bằng các tiên đoán của nó, không phải một phép suy ra. Nó tuyến tính, nên tổng các nghiệm với hệ số phức cũng là nghiệm (@eq:sch-superposition). Một nghiệm thực không thể thay đổi theo thời gian, nên hàm sóng chuyển động phải là hàm phức. Một electron $\qty{10.0}{eV}$ có $k = \qty{1.620e10}{m^{-1}}$, $\lambda = \qty{0.388}{nm}$, và giá trị của $\Psi$ quay hết một vòng trong $\qty{0.414}{fs}$ (@ex:sch-electron-10).
- Ý nghĩa của hàm sóng. Theo quy tắc Born, $|\Psi|^2\,\mathrm{d}x$ là xác suất tìm thấy hạt giữa $x$ và $x + \mathrm{d}x$ (@eq:sch-born). Xác suất trên cả đường thẳng cộng lại bằng 1, và điều kiện chuẩn hoá này cố định độ lớn của $\Psi$, chỉ trừ một thừa số $e^{i\alpha}$ (@eq:sch-norm). Sóng phẳng không chuẩn hoá được. Xác suất trong một khoảng là diện tích dưới $|\Psi|^2$ (@eq:sch-interval), và trung bình của nhiều vị trí đo được là $\langle x\rangle = \int x|\Psi|^2\,\mathrm{d}x$ (@eq:sch-mean). Parabol $\sqrt{30/L^5}\,x(L - x)$ giữa hai bức tường cho hạt nằm trong phần tư bên trái với xác suất $53/512 = 0{,}104$ (@ex:sch-parabola).
- Trạng thái dừng. Khi $U$ chỉ phụ thuộc vào vị trí, $\Psi = \psi(x)\,e^{-iEt/\hbar}$ là nghiệm của phương trình nếu $\psi$ là nghiệm của phương trình dừng @eq:sch-tise (@der:sch-separate). Mật độ $|\psi|^2$ của một trạng thái như vậy không thay đổi theo thời gian (@thm:sch-stationary), và đó là trạng thái dừng của Bohr trong hình thức mới. Phương trình dừng là một bài toán giá trị riêng $\hat{H}\psi = E\psi$ (@eq:sch-eigen), và với một hạt bị giữ, chỉ một số giá trị của $E$ cho một $\psi$ chuẩn hoá được. Nơi $E > U$, $\psi$ dao động, còn nơi $E < U$, nó uốn ra xa trục và tắt dần như $e^{-\kappa x}$ (@eq:sch-curvature, @eq:sch-kappa). Tại một bậc thế hữu hạn, $\psi$ và độ dốc của nó liên tục, còn tại một bức tường vô hạn thì $\psi = 0$. Một electron $\qty{1.0}{eV}$ dưới một bậc thế $\qty{5.0}{eV}$ có cái đuôi với $1/\kappa = \qty{0.098}{nm}$ (@ex:sch-step-tail).
- Hạt trong hộp thế. Giữa hai bức tường vô hạn cách nhau $L$, $\psi_n = \sqrt{2/L}\,\sin(n\pi x/L)$ và $E_n = n^2h^2/(8mL^2)$ với $n = 1, 2, 3, \ldots$ (@thm:sch-box). Các trạng thái đã chuẩn hoá và trực giao với nhau. Trạng thái $n$ có $n - 1$ nút, và các mức tỉ lệ với $1/L^2$ và $1/m$. Năng lượng thấp nhất $E_1$ không bằng không: đó là năng lượng điểm không của hộp. Một electron trong hộp $\qty{1.0}{nm}$ có $E_1 = \qty{0.376}{eV}$, và bước chuyển từ 2 xuống 1 cho ánh sáng $\qty{1099}{nm}$ (@ex:sch-box-electron). Một neutron trong hộp $\qty{10}{fm}$ có $E_1 = \qty{2.05}{MeV}$ (@ex:sch-neutron-nucleus). Trạng thái thấp nhất cho hạt nằm trong một phần ba ở giữa với xác suất $0{,}609$ (@ex:sch-middle-third). Tổng của hai trạng thái thấp nhất dồn qua dồn lại giữa hai bên với chu kì $h/(E_2 - E_1)$, bằng $\qty{3.67}{fs}$ trong hộp $\qty{1.0}{nm}$ (@eq:sch-two-mean). Một hạt cườm $\qty{1.0}{g}$ trong hộp $\qty{1.0}{cm}$ ở mức $n = 3{,}0 \times 10^{26}$. Các mức của nó và các bướu của $|\psi_n|^2$ sát nhau đến mức không thể nhìn thấy.
- Giếng thế hữu hạn và hiệu ứng đường hầm. Trong một giếng thế có tường cao hữu hạn $U_0$, sóng tắt dần ở bên ngoài như $e^{-\kappa|x|}$, và mỗi mức nằm dưới mức tương ứng của hộp. Một electron trong giếng rộng $\qty{1.0}{nm}$ và sâu $\qty{5.0}{eV}$ có bốn mức, từ $\qty{0.272}{eV}$ đến $\qty{4.059}{eV}$. Số mức là số nguyên nhỏ nhất lớn hơn $L\sqrt{8mU_0}/h$. Phương pháp bắn bước phương trình qua một giếng bất kì và tìm các mức bằng cách thử (@eq:sch-shoot). Qua một hàng rào có $\kappa a \gg 1$, $T \approx 16(E/U_0)(1 - E/U_0)\,e^{-2\kappa a}$ (@eq:sch-tunnel). Một electron $\qty{1.0}{eV}$ đi qua hàng rào cao $\qty{2.0}{eV}$ và dày $\qty{1.0}{nm}$ với $T = 1{,}4 \times 10^{-4}$ (@ex:sch-tunnel-electron). Công thức $T \approx e^{-2G}$ của Gamow (@eq:sch-gamow) cho chu kì bán rã của sáu đồng vị poloni qua 14 bậc độ lớn, mỗi giá trị lệch từ 1,4 đến 22 lần (@ex:sch-gamow). Dòng điện của kính hiển vi xuyên hầm giảm 8,8 lần khi khe rộng thêm $\qty{0.1}{nm}$.
- Hộp thế trong tự nhiên. $N$ electron lấp $N/2$ mức thấp nhất của hộp, mỗi mức hai electron, và dải thứ nhất nằm ở $\lambda = 8mcL^2/(h(N + 1))$ (@eq:sch-dye). Chất màu của Kuhn với $N = 8$ cho $\qty{453}{nm}$, còn kết quả đo là $\qty{445}{nm}$ (@ex:sch-cyanine). Bốn xianin của @xp:sch-kuhn-dyes đòi những hộp dài thêm $\qty{0.251}{nm}$ cho mỗi đơn vị $\mathrm{CH{=}CH}$, đúng chiều dài của đơn vị ấy với sai lệch 1 phần trăm. Với β-caroten, hộp cho $\qty{1497}{nm}$, còn kết quả đo là $\qty{451}{nm}$, vì các liên kết của nó xen kẽ dài ngắn và mở ra một khe. Các chấm cađimi selenua theo đường khớp của Yu (@eq:sch-yu): đỉnh ở $\qty{550}{nm}$ cần $D = \qty{3.04}{nm}$ (@ex:sch-dot-550). Năng lượng của đỉnh trên vùng cấm tăng gần như theo $D^{-1{,}26}$, không phải theo $D^{-2}$.
- Thêm hai kết quả. Dao động tử có các mức $(n + \frac{1}{2})\hbar\omega$ (@eq:sch-oscillator): các bậc đều nhau của Planck, cộng năng lượng điểm không $\frac{1}{2}\hbar\omega$ ở dưới cùng. Lò xo của HCl hấp thụ ở $\qty{3.343}{\micro m}$, còn kết quả đo là $\qty{3.465}{\micro m}$ (@ex:sch-hcl). Trong nguyên tử hiđrô, $\psi = e^{-r/a}$ là nghiệm của phương trình khi $a = a_0$, với $E = \qty{-13.606}{eV}$ (@eq:sch-h-check), mức thấp nhất của Bohr mà không cần quỹ đạo. Xác suất trên một đơn vị khoảng cách đạt đỉnh tại $a_0$, với 32 phần trăm nằm bên trong (@eq:sch-h-radial). Q2 thêm các sóng phụ thuộc vào góc, mômen động lượng, spin và các toán tử.
- Thí nghiệm: màu của cà rốt. Độ hấp thụ là $A = \log_{10}(I_0/I)$ (@eq:sch-absorbance). Trong bản ghi mô phỏng của @lab:sch-carrot-colour, dải của dầu cà rốt đạt đỉnh tại $\qty{455.4(11)}{nm}$, và thìa thứ hai làm độ hấp thụ lớn gấp $1{,}965 \pm 0{,}014$ lần, so với 1,96 mà định luật Beer và Lambert cho khi lượng chất màu gấp đôi trong lượng dầu nhiều hơn một chút. Hộp với $N = 22$ cho đỉnh này dài $\qty{1.782}{nm}$, bằng 55 phần trăm hộp của Kuhn.
- Những quan niệm sai. $\Psi$ không phải là sóng trong một môi trường vật chất, và chỉ $|\Psi|^2$ là đo được. Ở trạng thái thấp nhất của hộp, hạt không chuyển động, và năng lượng của nó không bằng không. Quy tắc Born không cho quỹ đạo nào đi qua nút. Trong hiệu ứng đường hầm, năng lượng ở hai phía hàng rào như nhau. Phương trình được đoán ra, và được chấp nhận vì các tiên đoán của nó vượt qua được phép thử.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Psi$ | hàm sóng, một hàm của vị trí và thời gian | @sec:sch-equation |
| $A$ | biên độ của một sóng phẳng; ở Mục 4, hệ số của hàm sin trong hộp; ở Mục 8, độ hấp thụ | @sec:sch-equation |
| $k$ | số sóng | @sec:sch-equation |
| $\omega$ | tần số góc | @sec:sch-equation |
| $p$ | động lượng của hạt | @sec:sch-equation |
| $E$ | năng lượng của hạt | @sec:sch-equation |
| $\hbar$ | hằng số Planck rút gọn, $h/2\pi$ | @sec:sch-equation |
| $T$ | chu kì quay của $\Psi$; ở Mục 4, chu kì $h/(E_2 - E_1)$ của tổng hai trạng thái; ở Mục 5, hệ số truyền qua của hàng rào | @sec:sch-equation |
| $m$ | khối lượng của hạt | @sec:sch-equation |
| $U$ | thế năng của hạt | @sec:sch-equation |
| $c_1$, $c_2$ | các số phức nhân với hai nghiệm | @sec:sch-equation |
| $m_\mathrm{e}$ | khối lượng của electron | @sec:sch-equation |
| $P$ | một xác suất; ở Mục 7, $P(r)$, xác suất trên một đơn vị khoảng cách tới proton | @sec:sch-born |
| $N$ | hằng số chuẩn hoá; ở Mục 6, số electron π | @sec:sch-born |
| $\alpha$ | một góc pha | @sec:sch-born |
| $a$ | đầu dưới của một khoảng; ở Mục 5, bề dày của hàng rào; ở Mục 7, một độ dài trong sóng thử của hiđrô | @sec:sch-born |
| $b$ | đầu trên của một khoảng; trong bài tập, một độ dài; ở Mục 5, khoảng cách tại đó hạt alpha ra khỏi bức tường; ở Mục 7, độ dài $\sqrt{\hbar/(m\omega)}$ của dao động tử | @sec:sch-born |
| $\langle x\rangle$ | vị trí trung bình | @sec:sch-born |
| $L$ | khoảng cách giữa hai bức tường của hộp | @sec:sch-born |
| $\psi$ | phần của trạng thái dừng phụ thuộc vào vị trí | @sec:sch-stationary |
| $f$ | phần của trạng thái dừng phụ thuộc vào thời gian | @sec:sch-stationary |
| $\hat{H}$ | toán tử Hamilton, toán tử của năng lượng | @sec:sch-stationary |
| $\kappa$ | tốc độ tắt dần của $\psi$ nơi $E < U$ | @sec:sch-stationary |
| $U_0$ | độ cao của một bậc thế, hoặc một hằng số cộng vào thế năng; ở Mục 5, độ cao của tường giếng hoặc của hàng rào | @sec:sch-stationary |
| $n$ | số thứ tự của một trạng thái của hộp; ở Mục 7, của dao động tử hoặc của hiđrô | @sec:sch-box |
| $\psi_n$ | trạng thái thứ $n$ của hộp, của giếng hoặc của dao động tử | @sec:sch-box |
| $E_n$ | năng lượng của trạng thái $n$ của hộp; ở Mục 7, của dao động tử hoặc của hiđrô | @sec:sch-box |
| $m_\mathrm{n}$ | khối lượng của neutron | @sec:sch-box |
| $\Delta x$ | độ lệch chuẩn của vị trí | @sec:sch-box |
| $\Delta p_x$ | độ lệch chuẩn của động lượng theo trục $x$ | @sec:sch-box |
| $G$ | một nửa số mũ $2G$ của hiệu ứng đường hầm qua bức tường Coulomb | @sec:sch-finite-well |
| $R$ | bán kính của hạt nhân | @sec:sch-finite-well |
| $Z_\mathrm{d}$ | số điện tích của hạt nhân còn lại | @sec:sch-finite-well |
| $m_\alpha$ | khối lượng của hạt alpha | @sec:sch-finite-well |
| $v$ | tốc độ của hạt alpha bên trong hạt nhân | @sec:sch-finite-well |
| $\lambda$ | hằng số phân rã; ở các Mục 1, 6 và 8, bước sóng | @sec:sch-finite-well |
| $t_{1/2}$ | chu kì bán rã | @sec:sch-finite-well |
| $\phi$ | công thoát của kim loại | @sec:sch-finite-well |
| $D$ | đường kính của chấm lượng tử | @sec:sch-nature |
| $Z$ | số điện tích của hạt nhân | @sec:sch-oscillator-hydrogen |
| $a_0$ | bán kính Bohr | @sec:sch-oscillator-hydrogen |
| $r$ | khoảng cách từ electron tới proton | @sec:sch-oscillator-hydrogen |
| $I_0$ | độ sáng của ánh sáng qua dầu sạch | @sec:sch-carrot-lab |
| $I$ | độ sáng của ánh sáng qua dầu có chất màu | @sec:sch-carrot-lab |
