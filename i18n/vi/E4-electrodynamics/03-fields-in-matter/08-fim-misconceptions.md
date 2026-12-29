---
title: Các quan niệm sai
source: content/E4-electrodynamics/03-fields-in-matter/08-fim-misconceptions.md
source_hash: "717c7a5c"
translator: agent
reviewed_by: ""
---

Có sáu ý nghĩ sai hay gặp về trường trong vật chất. Mỗi ý dưới đây đi kèm bằng chứng cho thấy nó sai.

::: misconception mis:fim-d-free (D chỉ do điện tích tự do tạo ra)
Định luật $\nabla\cdot\mathbf{D} = \rho_\mathrm{f}$ xác định divergence của $\mathbf{D}$, chứ không xác định chính $\mathbf{D}$. Một trường còn cần cả rôta của nó, và rôta của $\mathbf{D}$ là rôta của $\mathbf{P}$ (@sec:fim-displacement). Một quả cầu bị phân cực đều hoàn toàn không có điện tích tự do, vậy mà bên trong nó $\mathbf{D} = \tfrac23\mathbf{P}$, và bên ngoài nó $\mathbf{D} = \varepsilon_0\mathbf{E}$ của một lưỡng cực (@fig:fim-sphere). Định luật Gauss cho $\mathbf{D}$ chỉ cho ra $\mathbf{D}$ từ điện tích tự do khi có một tính đối xứng xác định hướng của nó, như với điện tích ở tâm một quả cầu (@ex:fim-charge-in-ball).
:::

::: misconception mis:fim-always-lowers (Điện môi luôn làm giảm điện trường)
Một điện môi làm giảm điện trường bên trong nó khi điện tích liên kết của nó quay mặt về phía điện trường, và hình dạng quyết định giảm bao nhiêu (@sec:fim-linear). Một tấm đặt dọc theo điện trường hoàn toàn không làm thay đổi điện trường. Bên ngoài điện môi, điện trường có thể tăng lên: ở hai cực của một giọt nước trong điện trường $E_0$, điện trường bằng $2{,}93E_0$. Trong một hốc hình cầu trong điện môi, điện trường lớn hơn trong vật liệu xung quanh, tới hệ số $\tfrac32$ (@eq:fim-cavity). Và dầu bị kéo lên giữa hai bản của một tụ điện vì điện trường ở bề mặt của nó thực hiện công lên nó (@sec:fim-linear).
:::

::: misconception mis:fim-inside-magnet (Từ trường bên trong nam châm cùng chiều với bên ngoài)
Bên ngoài một nam châm thẳng, các đường sức của $\mathbf{B}$ đi từ đầu bắc vòng qua tới đầu nam. Bên trong, chúng đi tiếp từ đầu nam tới đầu bắc, và tự khép kín (@sec:fim-magnetization). Vì vậy, bên cạnh nam châm, gần khoảng giữa của nó, $\mathbf{B}$ ngược chiều với $\mathbf{B}$ bên trong. Ở xích đạo của một quả cầu bị từ hoá, từ trường ngay bên ngoài bằng $-\tfrac13\mu_0\mathbf{M}$, còn ngay bên trong bằng $+\tfrac23\mu_0\mathbf{M}$ (@sec:fim-demagnetization). Trường $\mathbf{H}$ bên trong nam châm ngược chiều $\mathbf{M}$, đi từ mặt bắc tới mặt nam.
:::

::: misconception mis:fim-h-real (H là trường "thực" còn B là trường suy ra)
Trường đẩy các điện tích chuyển động là $\mathbf{B}$, qua $q\mathbf{v}\times\mathbf{B}$, và trường có thông lượng qua một mặt kín luôn bằng không cũng là $\mathbf{B}$ (@sec:fim-magnetization). $\mathbf{H}$ là phần của $\mathbf{B}/\mu_0$ còn lại khi bỏ đi độ từ hoá, một trường được dựng sao cho định luật Ampère của nó chỉ tính dòng điện tự do. Bên trong một nam châm vĩnh cửu không có dòng điện nào quanh nó, $\mathbf{H}$ ngược chiều $\mathbf{B}$, và tích phân đường của nó theo mọi vòng kín đều bằng không. Một đầu dò chỉ đo được $\mu_0\mathbf{H}$ trong một hốc có hình dạng đúng, một cây kim dọc theo $\mathbf{M}$; trong một khe phẳng, nó đo được $\mathbf{B}$.
:::

::: misconception mis:fim-water-large (Nước có độ điện thẩm lớn vì phân tử của nó lớn)
Một phân tử nước thì nhỏ và khó bị kéo giãn. Độ phân cực hoá của nó, lấy từ đường thẳng của hơi nước, là $\alpha/4\pi\varepsilon_0 = \qty{1.55e-30}{m^3}$, nhỏ hơn của một nguyên tử argon, \qty{1.64e-30}{m^3} (@sec:fim-microscopic). Argon lỏng có $\varepsilon_\mathrm{r}$ gần 1,5. Ở tần số của ánh sáng, khi các phân tử không kịp quay, nước có $\varepsilon_\mathrm{r} = 1{,}78$. Giá trị 78 đến từ sự quay của các lưỡng cực vĩnh cửu của nó. Đó là lí do nó giảm khi nước ấm lên, từ 87,7 ở \qty{0}{°C} xuống 55,7 ở \qty{100}{°C} [@malmberg1956].
:::

::: misconception mis:fim-remanence (Nam châm vĩnh cửu làm việc ở cảm ứng từ dư của nó)
Cảm ứng từ dư $B_\mathrm{r}$ là từ trường bên trong một nam châm khi $H = 0$, và một nam châm chỉ có điều đó khi nằm trong một vòng khép kín bằng sắt non. Một nam châm đặt trong không khí có từ trường ngược $-N_\mathrm{d}M$ bên trong, và làm việc ở chỗ thấp hơn trên đường của nó (@sec:fim-demagnetization). Một đĩa neodymi, sắt và bo đường kính \qty{10}{mm}, dày \qty{3}{mm}, với $B_\mathrm{r} = \qty{1.3}{T}$, có $B = \qty{0.361}{T}$ ở tâm và \qty{0.323}{T} ở mặt (@ex:fim-disc-working-point). Một thanh dài bằng cùng vật liệu có \qty{1.29}{T}.
:::
