---
title: Tóm tắt
source: content/E1-electricity-and-magnetism/13-em-waves/summary.md
source_hash: "2f57d367"
translator: agent:e1ch13
reviewed_by: ""
---

- Trong không gian trống, định luật Faraday và định luật Ampère-Maxwell gắn hai trường với nhau: một $\mathbf{B}$ thay đổi tạo ra $\mathbf{E}$, và một $\mathbf{E}$ thay đổi tạo ra $\mathbf{B}$. Một mặt đầu sóng có các trường đều chỉ thỏa mãn cả hai định luật nếu nó chuyển động, với tốc độ $1/\sqrt{\mu_0\varepsilon_0}$, và $E = vB$.
- Với các trường $E_x(z, t)$ và $B_y(z, t)$, hai phương trình rôta cho phương trình sóng $\partial^2E_x/\partial z^2 = \mu_0\varepsilon_0\,\partial^2E_x/\partial t^2$, và phương trình giống hệt cho $B_y$. Trong ba chiều, rôta của một rôta và $\nabla\cdot\mathbf{E} = 0$ cho $\nabla^2\mathbf{E} = \mu_0\varepsilon_0\,\partial^2\mathbf{E}/\partial t^2$.
- Mọi khuôn mẫu $f(z - ct)$ đều là nghiệm của phương trình sóng và chuyển động theo $+z$ với tốc độ $c$ mà không đổi hình dạng; $g(z + ct)$ chuyển động theo $-z$. Với một sóng truyền theo $+z$, $B_y = E_x/c$; với một sóng truyền theo $-z$, $B_y = -E_x/c$.
- Tốc độ $c = 1/\sqrt{\mu_0\varepsilon_0} = \const[4]{c}$ đến từ hai hằng số đo được bằng điện tích và dòng điện, và nó là tốc độ ánh sáng. Ánh sáng là một sóng điện từ.
- Máy tính có thể cho hai phương trình rôta tiến từng bước theo thời gian trên một lưới (phương pháp của Yee). Trong một vật liệu có $4\varepsilon_0$ thay cho $\varepsilon_0$, sóng chuyển động với tốc độ $c/2$.
- Một sóng sin $E_0\cos(kz - \omega t)$ có số sóng $k = 2\pi/\lambda$, tần số góc $\omega = 2\pi f$, và $\omega = ck$, nên $c = f\lambda$.
- Trong một sóng phẳng $\mathbf{E}_0\cos(\mathbf{k}\cdot\mathbf{r} - \omega t)$, các phương trình Maxwell đòi hỏi $\mathbf{k}\cdot\mathbf{E}_0 = 0$ và $\mathbf{B}_0 = \hat{\mathbf{k}}\times\mathbf{E}_0/c$. $\mathbf{E}$, $\mathbf{B}$ và $\hat{\mathbf{k}}$ vuông góc với nhau từng đôi một, $\mathbf{E}\times\mathbf{B}$ hướng theo $\hat{\mathbf{k}}$, $E = cB$, và hai trường cùng pha.
- Sự phân cực của một sóng là đường đi của đầu mút $\mathbf{E}$ tại một điểm: một đoạn thẳng, một đường tròn hoặc một đường elip. Ánh nắng và ánh đèn không phân cực.
- Một kính phân cực cho qua phần của $\mathbf{E}$ dọc theo trục của nó. Một lưới dây có trục vuông góc với các dây. Định luật Malus: $I = I_0\cos^2\theta$. Một kính phân cực lí tưởng cho qua một nửa ánh sáng không phân cực. Màn hình LCD và phần lớn màn hình OLED phát ánh sáng phân cực.
- Năng lượng trên một đơn vị thể tích của các trường là $\varepsilon_0E^2/2 + B^2/(2\mu_0)$. Trong một sóng, hai phần này bằng nhau.
- Vectơ Poynting $\mathbf{S} = \mathbf{E}\times\mathbf{B}/\mu_0$ cho hướng và độ lớn của dòng năng lượng, tính bằng $\mathrm{W/m^2}$. Cường độ của một sóng phẳng là $I = \tfrac{1}{2}c\varepsilon_0E_0^2 = E_0B_0/(2\mu_0)$. Ánh nắng ở Trái Đất, \qty{1361}{W/m^2}, có $E_0 \approx \qty{1.0}{kV/m}$ và $B_0 \approx \qty{3.4}{\mu T}$.
- Định lí Poynting, $\partial u/\partial t + \nabla\cdot\mathbf{S} = -\mathbf{J}\cdot\mathbf{E}$, là sự bảo toàn năng lượng cho các trường. Năng lượng làm nóng một điện trở chảy vào nó từ không gian xung quanh, vuông góc với dây, và tổng của nó là $VI$.
- Ánh sáng mang năng lượng $U$ thì mang động lượng $p = U/c$. Điện trường của một sóng kéo các điện tích, và từ trường của nó đẩy chúng theo hướng của sóng.
- Khi chiếu vuông góc, một sóng ép với áp suất $p_\mathrm{rad} = I/c$ lên một bề mặt đen và $2I/c$ lên một gương. Ánh nắng ở Trái Đất cho \qty{4.5e-6}{Pa} lên một bề mặt đen. Một cánh buồm Mặt Trời tăng tốc mà không cần nhiên liệu, và ánh nắng thổi các hạt nhỏ của một sao chổi thành đuôi bụi cong của nó.
- Với một hạt đen bán kính $s$ và khối lượng riêng $\rho$, tỉ số giữa lực đẩy của ánh nắng và lực hút của Mặt Trời là $\beta = 3L_\odot/(16\pi GM_\odot c\rho s)$, như nhau ở mọi khoảng cách. Với $\rho = \qty{1000}{kg/m^3}$, $\beta = (\qty{0.57}{\mu m})/s$.
- Sóng vô tuyến, vi sóng, hồng ngoại, ánh sáng nhìn thấy (\qty{400}{nm} đến \qty{700}{nm}), tử ngoại, tia X và tia gamma là cùng một loại sóng, trải hơn mười tám bậc của mười về bước sóng.
- Các điện tích có gia tốc phát ra sóng. Ở xa một ăng ten ngắn, $E$ đi theo $\sin\theta/r$ và cường độ đi theo $\sin^2\theta/r^2$: không có sóng nào đi ra dọc theo thanh, và $\mathbf{E}$ nằm trong mặt phẳng chứa thanh. Một ăng ten nửa sóng dài nửa bước sóng.
- Không khí cho qua ánh sáng nhìn thấy và sóng vô tuyến từ khoảng \qty{1}{cm} đến \qty{20}{m}. Nó hấp thụ tia gamma, tia X, tử ngoại và phần lớn hồng ngoại.
- Trong một lò vi sóng, sóng dừng có các điểm nóng cách nhau nửa bước sóng, nên khoảng cách $d$ giữa chúng và tần số $f$ cho $c = 2df$.

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $c$ | tốc độ ánh sáng trong chân không, $1/\sqrt{\mu_0\varepsilon_0}$ | @sec:emw-wave-equation |
| $\nabla^2$ | toán tử Laplace, tác dụng lên từng thành phần của một trường vectơ | @sec:emw-wave-equation |
| $E_0$ | biên độ của điện trường của một sóng sin | @sec:emw-plane-waves |
| $B_0$ | biên độ của từ trường của một sóng sin | @sec:emw-plane-waves |
| $\lambda$ | bước sóng | @sec:emw-plane-waves |
| $k$ | số sóng, $2\pi/\lambda$ | @sec:emw-plane-waves |
| $\mathbf{k}$ | vectơ sóng, $k\hat{\mathbf{k}}$ | @sec:emw-plane-waves |
| $\omega$ | tần số góc $2\pi f$ | @sec:emw-plane-waves |
| $\hat{\mathbf{k}}$ | vectơ đơn vị theo hướng truyền | @sec:emw-plane-waves |
| $\theta$ | góc giữa $\mathbf{E}$ và trục của một kính phân cực | @sec:emw-plane-waves |
| $u$ | năng lượng trên một đơn vị thể tích của các trường | @sec:emw-energy |
| $\mathbf{S}$ | vectơ Poynting | @sec:emw-energy |
| $I$ | cường độ, công suất trung bình trên một đơn vị diện tích | @sec:emw-energy |
| $p$ | động lượng mà một sóng mang | @sec:emw-momentum |
| $p_\mathrm{rad}$ | áp suất bức xạ | @sec:emw-momentum |
| $L_\odot$ | độ trưng của Mặt Trời, công suất của toàn bộ ánh sáng của nó | @sec:emw-momentum |
| $\beta$ | tỉ số giữa lực đẩy của ánh nắng lên một hạt và lực hút của Mặt Trời | @sec:emw-momentum |
| $s$ | bán kính của một hạt | @sec:emw-momentum |
| $d$ | khoảng cách giữa hai điểm nóng kề nhau | @sec:emw-microwave-lab |
