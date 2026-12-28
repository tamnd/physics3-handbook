---
title: Tóm tắt
source: content/Q1-modern-physics/13-schrodinger-equation/summary.md
source_hash: "3cf0a250"
translator: agent
reviewed_by: ""
---

- Một phương trình cho sóng vật chất. Một hạt tự do có sóng phẳng $\Psi = Ae^{i(kx - \omega t)}$ với $p = \hbar k$ và $E = \hbar\omega$ (@eq:sch-plane). Các đạo hàm của sóng biến $E = p^2/(2m)$ thành phương trình tự do @eq:sch-free: năng lượng trở thành $i\hbar\,\partial/\partial t$ và động lượng trở thành $-i\hbar\,\partial/\partial x$. Thêm thế năng $U(x)$, ta được phương trình Schrödinger @eq:sch-schrodinger, cho một hạt chậm không có spin trong một $U$ thực (@law:sch-schrodinger). Phương trình là một phỏng đoán được kiểm tra bằng các tiên đoán của nó, không phải một phép suy ra. Nó tuyến tính, nên tổng các nghiệm với hệ số phức cũng là nghiệm (@eq:sch-superposition). Một nghiệm thực không thể thay đổi theo thời gian, nên hàm sóng chuyển động phải là hàm phức. Một electron $\qty{10.0}{eV}$ có $k = \qty{1.620e10}{m^{-1}}$, $\lambda = \qty{0.388}{nm}$, và giá trị của $\Psi$ quay hết một vòng trong $\qty{0.414}{fs}$ (@ex:sch-electron-10).
- Ý nghĩa của hàm sóng. Theo quy tắc Born, $|\Psi|^2\,\mathrm{d}x$ là xác suất tìm thấy hạt giữa $x$ và $x + \mathrm{d}x$ (@eq:sch-born). Xác suất trên cả đường thẳng cộng lại bằng 1, và điều kiện chuẩn hoá này cố định độ lớn của $\Psi$, chỉ trừ một thừa số $e^{i\alpha}$ (@eq:sch-norm). Sóng phẳng không chuẩn hoá được. Xác suất trong một khoảng là diện tích dưới $|\Psi|^2$ (@eq:sch-interval), và trung bình của nhiều vị trí đo được là $\langle x\rangle = \int x|\Psi|^2\,\mathrm{d}x$ (@eq:sch-mean). Parabol $\sqrt{30/L^5}\,x(L - x)$ giữa hai bức tường cho hạt nằm trong phần tư bên trái với xác suất $53/512 = 0{,}104$ (@ex:sch-parabola).
- Trạng thái dừng. Khi $U$ chỉ phụ thuộc vào vị trí, $\Psi = \psi(x)\,e^{-iEt/\hbar}$ là nghiệm của phương trình nếu $\psi$ là nghiệm của phương trình dừng @eq:sch-tise (@der:sch-separate). Mật độ $|\psi|^2$ của một trạng thái như vậy không thay đổi theo thời gian (@thm:sch-stationary), và đó là trạng thái dừng của Bohr trong hình thức mới. Phương trình dừng là một bài toán giá trị riêng $\hat{H}\psi = E\psi$ (@eq:sch-eigen), và với một hạt bị giữ, chỉ một số giá trị của $E$ cho một $\psi$ chuẩn hoá được. Nơi $E > U$, $\psi$ dao động, còn nơi $E < U$, nó uốn ra xa trục và tắt dần như $e^{-\kappa x}$ (@eq:sch-curvature, @eq:sch-kappa). Tại một bậc thế hữu hạn, $\psi$ và độ dốc của nó liên tục, còn tại một bức tường vô hạn thì $\psi = 0$. Một electron $\qty{1.0}{eV}$ dưới một bậc thế $\qty{5.0}{eV}$ có cái đuôi với $1/\kappa = \qty{0.098}{nm}$ (@ex:sch-step-tail).
- Hạt trong hộp thế. Giữa hai bức tường vô hạn cách nhau $L$, $\psi_n = \sqrt{2/L}\,\sin(n\pi x/L)$ và $E_n = n^2h^2/(8mL^2)$ với $n = 1, 2, 3, \ldots$ (@thm:sch-box). Các trạng thái đã chuẩn hoá và trực giao với nhau. Trạng thái $n$ có $n - 1$ nút, và các mức tỉ lệ với $1/L^2$ và $1/m$. Năng lượng thấp nhất $E_1$ không bằng không: đó là năng lượng điểm không của hộp. Một electron trong hộp $\qty{1.0}{nm}$ có $E_1 = \qty{0.376}{eV}$, và bước chuyển từ 2 xuống 1 cho ánh sáng $\qty{1099}{nm}$ (@ex:sch-box-electron). Một neutron trong hộp $\qty{10}{fm}$ có $E_1 = \qty{2.05}{MeV}$ (@ex:sch-neutron-nucleus). Trạng thái thấp nhất cho hạt nằm trong một phần ba ở giữa với xác suất $0{,}609$ (@ex:sch-middle-third). Tổng của hai trạng thái thấp nhất dồn qua dồn lại giữa hai bên với chu kì $h/(E_2 - E_1)$, bằng $\qty{3.67}{fs}$ trong hộp $\qty{1.0}{nm}$ (@eq:sch-two-mean). Một hạt cườm $\qty{1.0}{g}$ trong hộp $\qty{1.0}{cm}$ ở mức $n = 3{,}0 \times 10^{26}$. Các mức của nó và các bướu của $|\psi_n|^2$ sát nhau đến mức không thể nhìn thấy.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Psi$ | hàm sóng, một hàm của vị trí và thời gian | @sec:sch-equation |
| $A$ | biên độ của một sóng phẳng; ở Mục 4, hệ số của hàm sin trong hộp | @sec:sch-equation |
| $k$ | số sóng | @sec:sch-equation |
| $\omega$ | tần số góc | @sec:sch-equation |
| $p$ | động lượng của hạt | @sec:sch-equation |
| $E$ | năng lượng của hạt | @sec:sch-equation |
| $\hbar$ | hằng số Planck rút gọn, $h/2\pi$ | @sec:sch-equation |
| $T$ | chu kì quay của $\Psi$; ở Mục 4, chu kì $h/(E_2 - E_1)$ của tổng hai trạng thái | @sec:sch-equation |
| $m$ | khối lượng của hạt | @sec:sch-equation |
| $U$ | thế năng của hạt | @sec:sch-equation |
| $c_1$, $c_2$ | các số phức nhân với hai nghiệm | @sec:sch-equation |
| $m_\mathrm{e}$ | khối lượng của electron | @sec:sch-equation |
| $P$ | một xác suất | @sec:sch-born |
| $N$ | hằng số chuẩn hoá | @sec:sch-born |
| $\alpha$ | một góc pha | @sec:sch-born |
| $a$ | đầu dưới của một khoảng | @sec:sch-born |
| $b$ | đầu trên của một khoảng; trong bài tập, một độ dài | @sec:sch-born |
| $\langle x\rangle$ | vị trí trung bình | @sec:sch-born |
| $L$ | khoảng cách giữa hai bức tường của hộp | @sec:sch-born |
| $\psi$ | phần của trạng thái dừng phụ thuộc vào vị trí | @sec:sch-stationary |
| $f$ | phần của trạng thái dừng phụ thuộc vào thời gian | @sec:sch-stationary |
| $\hat{H}$ | toán tử Hamilton, toán tử của năng lượng | @sec:sch-stationary |
| $\kappa$ | tốc độ tắt dần của $\psi$ nơi $E < U$ | @sec:sch-stationary |
| $U_0$ | độ cao của một bậc thế, hoặc một hằng số cộng vào thế năng | @sec:sch-stationary |
| $n$ | số thứ tự của một trạng thái của hộp | @sec:sch-box |
| $\psi_n$ | trạng thái thứ $n$ của hộp | @sec:sch-box |
| $E_n$ | năng lượng của trạng thái $n$ của hộp | @sec:sch-box |
| $m_\mathrm{n}$ | khối lượng của neutron | @sec:sch-box |
| $\Delta x$ | độ lệch chuẩn của vị trí | @sec:sch-box |
| $\Delta p_x$ | độ lệch chuẩn của động lượng theo trục $x$ | @sec:sch-box |
