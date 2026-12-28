---
title: Tóm tắt
source: content/Q2-quantum-mechanics/02-stationary-states/summary.md
source_hash: "0e9ce416"
translator: agent
reviewed_by: ""
---

- Một năng lượng, một đồng hồ. Trong trạng thái có một năng lượng, hàm sóng là $\Psi(x,t) = \psi(x)\,e^{-iEt/\hbar}$, và $\psi$ là nghiệm của phương trình Schrödinger dừng (@eq:sst-tise, @eq:sst-clock). Cả trạng thái quay như kim của một chiếc đồng hồ duy nhất, $E/h$ vòng mỗi giây.
- Vì sao không có gì chuyển động. Đồng hồ biến mất khỏi mật độ, $|\Psi|^2 = |\psi|^2$ (@eq:sst-still). Mọi giá trị trung bình cũng đứng yên. Phép đo năng lượng lần nào cũng cho $E$, không tản mạn chút nào (@eq:sst-sharp).
- Hộp. $E_n = n^2h^2/(8ma^2)$ (@eq:sst-box). Với electron trong hộp $\qty{1.0}{nm}$, $E_1 = \qty{0.376}{eV}$, và đồng hồ của nó quay một vòng hết $\qty{11.0}{fs}$. Trong đơn vị tự nhiên, chỉ cần tính một lần cho mọi hộp (@eq:sst-units).
- Tổng. Khởi đầu nào vừa với hộp cũng là tổng của các trạng thái của hộp (@eq:sst-start). Hai trạng thái khác nhau có độ chồng phủ bằng không (@eq:sst-orthonormal). Nhờ thế, tích phân của $\psi_n^*$ nhân với khởi đầu cho biên độ $c_n$ (@eq:sst-overlap), và các $|c_n|^2$ có tổng bằng 1 (@eq:sst-total).
- Đo năng lượng thì được gì. Kết quả luôn là một trong các $E_n$, với xác suất $|c_n|^2$. Trung bình là $\langle E \rangle = \sum |c_n|^2E_n$ (@eq:sst-energy-mean). Nó không đổi theo thời gian, và có thể không lần đo nào cho đúng giá trị ấy.
- Chiếc hộp rộng gấp đôi. Electron giữ nguyên hàm sóng, và năng lượng trung bình không đổi. Trong hộp mới, một nửa số phép đo cho lại năng lượng cũ (@ex:sst-doubled).
- Chuyển động là hiệu của hai đồng hồ. Trong tổng của hai trạng thái, mật độ có thêm số hạng thứ ba, dao động với chu kì $T = h/(E_2 - E_1)$ (@eq:sst-beat, @eq:sst-period). Trong hộp $\qty{1.0}{nm}$, electron qua lại một lần hết $\qty{3.67}{fs}$. Tần số ấy chính là tần số ánh sáng trong công thức Bohr. Một tập hợp electron trộn lẫn hai trạng thái có cùng các năng lượng, nhưng không chuyển động.
- Sự trở về. Sau thời gian $T_\mathrm{rev} = h/E_1$, mọi đồng hồ của hộp lại chỉ như lúc đầu, và bó sóng có lại hình dạng ban đầu (@eq:sst-revival, @fig:sst-revival).
- Giếng hữu hạn. Mọi thứ nằm trong một con số, $z_0 = (a/2\hbar)\sqrt{2mU_0}$. Các trạng thái là giao điểm của đường tròn bán kính $z_0$ với những nhánh cố định (@eq:sst-circle, @fig:sst-circle). Có tất cả $N = 1 + \lfloor 2z_0/\pi \rfloor$ trạng thái (@eq:sst-count). Vài bước bấm máy tính bỏ túi cho ra các năng lượng (@eq:sst-iterate).
- Bên ngoài vách. Đuôi giảm theo $e^{-\kappa x}$. Hạt ở bên ngoài với xác suất $(E/U_0)/(1 + \zeta)$ (@eq:sst-outside). Trong một chiều, giếng dù nông đến đâu cũng giữ được một trạng thái, và khi đó $B \approx z_0^2U_0$ (@eq:sst-shallow).
- Đọc một thế năng. Nơi $E > U$, đường cong uốn về phía trục và tạo thành sóng. Nơi $E < U$, nó uốn ra xa và tạo thành đuôi (@eq:sst-curvature). Ở chỗ quả bóng đi chậm, sóng dài và cao (@eq:sst-local-wavelength, @eq:sst-slow). Chỉ ở một số năng lượng, cả hai đuôi mới cùng hạ xuống trục, và đó là các mức.
- Nút và gương. Trạng thái số $n$ có $n - 1$ nút. Trong giếng có gương, các trạng thái lần lượt chẵn rồi lẻ, và trạng thái thấp nhất là chẵn.
- Giếng bất kì trên lưới. Với các điểm cách nhau $h$, phương trình trở thành một ma trận, giống như của một dãy vật nối nhau (@eq:sst-second-difference, @eq:sst-grid). Đi từ điểm này sang điểm kia và đếm số lần đổi dấu, ta được số mức nằm dưới $E$ (@eq:sst-step). Sai số giảm theo $h^2$ (@eq:sst-grid-error). Hãy thử lại mỗi kết quả với bước nhỏ đi một nửa, với hai vách xa hơn, và với một phương pháp thứ hai.
- Hai giếng. Mỗi mức trở thành một cặp, trạng thái chẵn nằm dưới trạng thái lẻ. Độ tách đường hầm $\Delta$ giảm theo $e^{-\kappa b}$ khi bề rộng $b$ của rào tăng (@eq:sst-splitting). Với hai giếng $\qty{0.5}{nm}$, $\qty{10}{eV}$, mỗi $\qty{0.1}{nm}$ làm nó nhỏ đi 4,7 lần.
- Sang bên kia. Một hạt bắt đầu ở bên trái là tổng của hai trạng thái. Sau $t_\mathrm{over} = h/(2\Delta)$ nó ở bên phải, rồi nó quay về (@eq:sst-left, @eq:sst-over). Trong amoniac, $\Delta/h$ là $\qty{23.87}{GHz}$, và nguyên tử nitơ sang bên kia trong $\qty{21}{ps}$.
- Các lớp tinh thể. Một lớp mỏng gali arsenua là một cái giếng cho electron và cho lỗ trống. Photon phải trả năng lượng bứt electron ra và một mức của mỗi hạt (@eq:sst-photon). Với lớp $\qty{14}{nm}$, khoảng cách tính được giữa các vạch khớp với thí nghiệm trong phạm vi $\qty{3}{meV}$. Mô hình thiếu lực hút giữa electron và lỗ trống.
- Hai ống. Hai ống giống nhau nối qua một lỗ có một cặp cộng hưởng. Cộng hưởng chẵn không để ý đến lỗ, còn cộng hưởng lẻ nằm cao hơn (@eq:sst-lab-hole).

## Kí hiệu

| Kí hiệu | Ý nghĩa | Mục |
| --- | --- | --- |
| $\Psi(x,t)$ | hàm sóng cùng với các đồng hồ của nó | @sec:sst-one-energy |
| $\psi(x)$ | phần của trạng thái dừng phụ thuộc vào vị trí | @sec:sst-one-energy |
| $U(x)$ | thế năng | @sec:sst-one-energy |
| $E$ | năng lượng của một trạng thái dừng | @sec:sst-one-energy |
| $\langle E \rangle$ | năng lượng trung bình | @sec:sst-one-energy |
| $\Delta E$ | độ lệch chuẩn của năng lượng | @sec:sst-one-energy |
| $\psi_n$, $E_n$ | trạng thái số $n$ và năng lượng của nó | @sec:sst-one-energy |
| $a$ | bề rộng của hộp hoặc của giếng | @sec:sst-one-energy |
| $\xi$ | vị trí tính theo bề rộng, $x/a$ | @sec:sst-one-energy |
| $\varepsilon_0$ | đơn vị năng lượng tự nhiên, $\hbar^2/(2ma^2)$ | @sec:sst-one-energy |
| $c_n$ | biên độ của trạng thái $\psi_n$ trong tổng | @sec:sst-many-states |
| $T$ | chu kì của mật độ của hai trạng thái | @sec:sst-motion |
| $T_\mathrm{rev}$ | thời gian hồi sinh của hộp | @sec:sst-motion |
| $U_0$ | độ sâu của giếng hữu hạn | @sec:sst-finite-well |
| $k$ | số sóng bên trong giếng | @sec:sst-finite-well |
| $\kappa$ | hằng số của đuôi bên ngoài giếng | @sec:sst-finite-well |
| $z$, $\zeta$ | $ka/2$ và $\kappa a/2$ | @sec:sst-finite-well |
| $z_0$ | độ sâu của giếng viết thành một số thuần tuý, cũng là bán kính đường tròn | @sec:sst-finite-well |
| $N$ | số trạng thái liên kết | @sec:sst-finite-well |
| $P_\mathrm{out}$ | xác suất tìm thấy hạt ở ngoài giếng | @sec:sst-finite-well |
| $B$ | năng lượng liên kết, $U_0 - E$ | @sec:sst-finite-well |
| $\lambda(x)$ | bước sóng tại chỗ | @sec:sst-shape |
| $v$ | tốc độ của quả bóng có cùng năng lượng | @sec:sst-shape |
| $h$ | bước của lưới; ở những chỗ khác là hằng số Planck | @sec:sst-matrix |
| $\varepsilon$ | đơn vị năng lượng của lưới, $\hbar^2/(2mh^2)$ | @sec:sst-matrix |
| $\psi_j$, $U_j$ | hàm sóng và thế năng tại điểm $j$ | @sec:sst-matrix |
| $\psi_\mathrm{e}$, $\psi_\mathrm{o}$ | trạng thái chẵn và trạng thái lẻ của giếng đôi | @sec:sst-double-well |
| $E_\mathrm{e}$, $E_\mathrm{o}$ | năng lượng của chúng | @sec:sst-double-well |
| $\Delta$ | độ tách đường hầm, $E_\mathrm{o} - E_\mathrm{e}$ | @sec:sst-double-well |
| $b$ | bề rộng của rào | @sec:sst-double-well |
| $t_\mathrm{over}$ | thời gian để sang giếng bên kia | @sec:sst-double-well |
| $E_\mathrm{g}$ | năng lượng để bứt một electron ra khỏi liên kết | @sec:sst-quantum-wells |
| $E_n^\mathrm{e}$, $E_n^\mathrm{h}$ | các mức của electron và của lỗ trống trong một lớp | @sec:sst-quantum-wells |
