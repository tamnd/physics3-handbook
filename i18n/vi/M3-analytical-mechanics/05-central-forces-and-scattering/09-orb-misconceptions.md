---
title: Những quan niệm sai
source: content/M3-analytical-mechanics/05-central-forces-and-scattering/09-orb-misconceptions.md
source_hash: "89840ed5"
translator: agent:m1ch12
reviewed_by: ""
---

Sáu [quan niệm sai]{.idx key="quan niệm sai!về lực xuyên tâm và tán xạ"} về quỹ đạo và tán xạ phổ biến, kể cả ở những sinh viên làm được các ví dụ của chương này. Mỗi quan niệm dưới đây đi kèm bằng chứng chống lại nó.

::: misconception mis:orb-reduced-body (Khối lượng rút gọn là một vật quay quanh khối tâm)
Không có vật nào nằm ở đầu mút của vectơ $\mathbf{r}$. Khối lượng rút gọn $\mu$ là khối lượng mà tọa độ tương đối mang trong hàm Lagrange @eq:orb-one-body. Còn $\mathbf{r}$ đi từ vật này đến vật kia, không phải từ khối tâm. Hai vật thật chuyển động trên các bản sao của quỹ đạo của $\mathbf{r}$, thu nhỏ theo tỉ lệ $m_2/M$ và $m_1/M$ (@sec:orb-two-body). Với Mặt Trời và Sao Mộc, $\mu = 0{,}99905\,m_\mathrm{J}$, vậy mà chính Mặt Trời đi vòng trên một đường tròn bán kính \qty{7.42e8}{m} (@ex:orb-sun-jupiter).
:::

::: misconception mis:orb-closed (Mọi lực xuyên tâm đều cho quỹ đạo khép kín)
Một lực xuyên tâm giữ $\ell$ và $E$ và giữ quỹ đạo trong một mặt phẳng, nhưng nó không làm quỹ đạo khép kín. Các quỹ đạo của $F = -kr^n$ với $n = -1$ và $n = -2{,}5$ là những hình hoa hồng, không phải đường cong khép kín (@fig:orb-rosettes). Theo định lí Bertrand (@sec:orb-orbit-equation), chỉ lực nghịch đảo bình phương và lò xo làm mọi quỹ đạo liên kết khép kín. Bất kì lực thêm nhỏ nào cũng làm elip quay, như độ dẹt của Trái Đất làm quỹ đạo một vệ tinh quay $7{,}2^\circ$ một ngày (@ex:orb-j2, @sec:orb-precession).
:::

::: misconception mis:orb-mercury (Điểm cận nhật của Sao Thủy dịch chuyển chỉ vì thuyết tương đối rộng)
Nhìn từ Trái Đất, điểm cận nhật dịch đi 5599,74 giây cung mỗi thế kỉ. Tuế sai của các điểm phân cho 5025,6 trong số đó, và lực kéo của các hành tinh khác cho 531,5, theo định luật Newton (@fig:orb-mercury). Thuyết tương đối rộng cho phần còn lại, 43 giây cung mỗi thế kỉ (@sec:orb-precession), chưa tới một phần mười sự quay thật. Phần này chỉ lộ ra vì các phần kia đã được đếm cẩn thận.
:::

::: misconception mis:orb-area (Tiết diện tán xạ là diện tích của bia khi chùm nhìn vào nó)
Điều đó đúng với một quả cầu cứng, @eq:orb-hard-sphere-sigma, và không đúng với bia nào khác trong chương này. Tiết diện tán xạ của vàng để làm một hạt alpha \qty{7.7}{MeV} lệch quá $90^\circ$ là \qty{7.14}{b} (@ex:orb-foil trong @sec:orb-cross-section). Trong khi đó một đĩa có bán kính của hạt nhân, \qty{7}{fm}, có diện tích \qty{1.5}{b}. Tiết diện tán xạ ứng với các góc lớn hơn một góc nhỏ tăng không giới hạn khi góc đó giảm (@eq:orb-sigma-beyond), dù hạt nhân nhỏ đến đâu. Tiết diện tán xạ đo phần chùm mà lực gửi vào một số hướng, và lực vươn ra xa hơn mép của bia.
:::

::: misconception mis:orb-bounce (Hạt alpha nảy ra khỏi một hạt nhân cứng)
Các hạt alpha năm 1913 không bao giờ chạm vào hạt nhân vàng. Ngay cả hạt bị bật thẳng trở lại cũng dừng ở $d = \qty{30.15}{fm}$, bằng bốn lần bán kính hạt nhân (@ex:orb-closest), và bị lệch bởi lực đẩy của điện tích. Một quả cầu cứng sẽ gửi chùm đều vào mọi hướng, @eq:orb-hard-sphere-sigma. Còn các số đếm của Geiger và Marsden giảm 4000 lần từ $15^\circ$ đến $150^\circ$, theo $1/\sin^4(\Theta/2)$ (@fig:orb-gm-fit, @lab:orb-gm1913).
:::

::: misconception mis:orb-large (Phần lớn các hạt alpha bị lệch những góc lớn)
Số ít hạt bật trở lại đã gây tiếng vang, nhưng chúng chỉ là số ít. Một lá vàng dày \qty{0.40}{\micro m} làm lệch quá $90^\circ$ một hạt alpha trong $59\,000$ hạt (@ex:orb-foil). Phần lớn các hạt alpha đi qua các hạt nhân (@sec:orb-scattering) ở những tham số va chạm hàng nghìn femtômét và bị lệch một phần nhỏ của một độ. Năm 1909, Geiger và Marsden thấy một hạt trong tám nghìn bật trở lại từ một tấm platin dày, và chừng đó đã đủ gây ngạc nhiên [@geiger1909].
:::
