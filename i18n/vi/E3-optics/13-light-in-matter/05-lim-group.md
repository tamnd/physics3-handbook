---
title: Chiết suất nhóm
source: content/E3-optics/13-light-in-matter/05-lim-group.md
source_hash: "b004279b"
translator: agent
reviewed_by: ""
---

Một tuyến cáp quang gửi dữ liệu dưới dạng các xung ánh sáng ngắn. Chiết suất cho biết các đỉnh sóng chuyển động nhanh đến đâu, nhưng một xung gồm nhiều sóng. Một xung đi trong thủy tinh nhanh đến đâu, và nó giãn ra bao nhiêu trên đường đi?

## Vận tốc nhóm của ánh sáng

M2 đã tìm ra rằng một nhóm sóng chuyển động với vận tốc nhóm $v_\mathrm{g} = \mathrm{d}\omega/\mathrm{d}k$ (@eq:dsp-group-velocity). Trong một chất, số sóng là $k = n\omega/c$, và $n$ phụ thuộc vào $\omega$.

::: derivation der:lim-group-index (Chiết suất nhóm)
Lấy đạo hàm $k = n(\omega)\,\omega/c$ theo $\omega$:
$$ \frac{\mathrm{d}k}{\mathrm{d}\omega} = \frac{1}{c}\left(n + \omega\frac{\mathrm{d}n}{\mathrm{d}\omega}\right) . $$
Vận tốc nhóm là nghịch đảo của biểu thức này, $v_\mathrm{g} = c/n_\mathrm{g}$, với $n_\mathrm{g} = n + \omega\,\mathrm{d}n/\mathrm{d}\omega$. Dữ liệu được cho theo bước sóng trong chân không $\lambda = 2\pi c/\omega$. Khi đó $\mathrm{d}\lambda/\mathrm{d}\omega = -\lambda/\omega$, nên $\omega\,\mathrm{d}n/\mathrm{d}\omega = -\lambda\,\mathrm{d}n/\mathrm{d}\lambda$, và
$$ n_\mathrm{g} = n - \lambda\frac{\mathrm{d}n}{\mathrm{d}\lambda} , \qquad v_\mathrm{g} = \frac{c}{n_\mathrm{g}} . $$ {#eq:lim-group-index}
:::

Số $n_\mathrm{g}$ là **chiết suất nhóm**. Trong cửa sổ tán sắc thường, chiết suất giảm khi bước sóng tăng, nên $\mathrm{d}n/\mathrm{d}\lambda < 0$. Khi đó $n_\mathrm{g} > n$, và xung chuyển động chậm hơn các đỉnh sóng của nó. Trong N-BK7 ở \qty{550}{nm}, $n = 1{,}51852$ nhưng $n_\mathrm{g} = 1{,}54620$. Trong nước, $n = 1{,}33468$ và $n_\mathrm{g} = 1{,}35509$. Các đỉnh sóng chạy về phía trước qua xung, xuất hiện ở phía sau xung và mờ dần ở phía trước, như trong các nhóm sóng của M2.

::: example ex:lim-silica-group (Silica nung chảy ở 1550 nm)
Các tuyến cáp quang dài làm việc gần \qty{1550}{nm}, và lõi của chúng gần như là silica nung chảy tinh khiết. Phép khớp Sellmeier của nó cho $n = 1{,}44402$ ở \qty{1550}{nm} và $\mathrm{d}n/\mathrm{d}\lambda = -1{,}198 \times 10^{-5}\ \mathrm{nm^{-1}}$ [@malitson1965]. Tìm chiết suất nhóm, vận tốc nhóm và thời gian một xung cần để đi \qty{1}{km}. Xung đến muộn hơn một đỉnh sóng bao lâu?

*Ước lượng.* $\lambda\,\mathrm{d}n/\mathrm{d}\lambda \approx 1550 \times 1{,}2 \times 10^{-5} \approx 0{,}019$, nên $n_\mathrm{g}$ lớn hơn $n$ khoảng 1,3 %.

*Lời giải.* Theo @eq:lim-group-index,
$$ n_\mathrm{g} = 1.44402 + 1550 \times 1.198 \times 10^{-5} = 1.46259 . $$
Vận tốc nhóm là $v_\mathrm{g} = c/n_\mathrm{g} = \qty{2.0497e8}{m/s}$. Một xung cần $n_\mathrm{g}L/c = \qty{4.879}{\mu s}$ để đi \qty{1}{km}. Một đỉnh sóng sẽ cần $nL/c = \qty{4.817}{\mu s}$. Xung đến muộn hơn \qty{62}{ns} trên mỗi kilômét.

*Kiểm tra.* Độ chênh $0{,}062/4{,}817 = 1{,}3\,\%$ đúng bằng ước lượng. Trên một tuyến cáp dài \qty{6000}{km}, xung chậm hơn các đỉnh sóng \qty{0.37}{ms}. Các kĩ sư tính thời gian cho một tuyến phải dùng $n_\mathrm{g}$, chứ không dùng $n$.
:::

Chiết suất nhóm của silica có giá trị nhỏ nhất, 1,4616, gần \qty{1.27}{\mu m} (@fig:lim-group). Ở đó $\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda = 0$, và mọi màu lân cận của một xung đều đi với cùng một tốc độ.

::: figure fig:lim-group {fig=e3-13-group width=1}
Chiết suất $n$ (nét liền) và chiết suất nhóm $n_\mathrm{g}$ (nét đứt) của silica nung chảy từ \qty{0.4}{\mu m} đến \qty{2}{\mu m}, theo phép khớp Sellmeier của Malitson [@malitson1965]. Chiết suất nhóm lớn hơn ở mọi nơi, lớn hơn 0,044 ở \qty{400}{nm} và 0,019 ở \qty{1550}{nm}. Nó nhỏ nhất, 1,4616, ở \qty{1.273}{\mu m} (có đánh dấu), nơi tán sắc của vật liệu bằng không.
:::

## Xung trong sợi quang

Một xung thật chứa một dải bước sóng $\Delta\lambda$, do laser và độ ngắn của xung quyết định. Mỗi màu đi với vận tốc nhóm của riêng nó. Các màu xuất phát cùng nhau và đến nơi lệch nhau.

::: derivation der:lim-fibre-spread (Sự giãn xung trong sợi quang)
Một màu cần thời gian $\tau = n_\mathrm{g}L/c$ để đi hết chiều dài $L$. Hai màu cách nhau $\Delta\lambda$ đến nơi lệch nhau $\Delta\tau = (L/c)(\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda)\,\Delta\lambda$. Lấy đạo hàm @eq:lim-group-index: $\mathrm{d}n_\mathrm{g}/\mathrm{d}\lambda = \mathrm{d}n/\mathrm{d}\lambda - \mathrm{d}n/\mathrm{d}\lambda - \lambda\,\mathrm{d}^2n/\mathrm{d}\lambda^2$. Hai số hạng đầu triệt tiêu nhau, nên
$$ \Delta\tau = D\,L\,\Delta\lambda , \qquad D = -\frac{\lambda}{c}\,\frac{\mathrm{d}^2n}{\mathrm{d}\lambda^2} . $$ {#eq:lim-fibre-spread}
:::

Tham số tán sắc $D$ được cho theo picôgiây trên mỗi nanômét của dải và trên mỗi kilômét sợi quang. Với silica ở \qty{1550}{nm}, phép khớp Sellmeier cho $D = \qty{21.9}{ps/(nm.km)}$. Khi đó một laser có dải \qty{0.1}{nm} làm xung giãn ra \qty{219}{ps} sau \qty{100}{km}. Một xung ngắn \qty{100}{ps} ra khỏi sợi dài khoảng \qty{240}{ps} (@fig:lim-pulse). Một dải \qty{1}{nm} sẽ làm nó giãn ra \qty{2.2}{ns}.

Đây là sự giãn xung nhỏ hơn mà Chương 2 để lại cho chương này (@sec:rfr-fibres). Sợi quang chiết suất bậc của @ex:rfr-fibre-1km làm xung giãn ra \qty{67.6}{ns} trong một kilômét, do các tia sáng có độ dài khác nhau của nó. Sợi quang đơn mode không có những tia như vậy. Sau \qty{100}{km}, với dải \qty{0.1}{nm}, độ giãn xung của nó chỉ bằng khoảng 1/300 độ giãn mà sợi kia gây ra trong một kilômét. Phần còn lại đến từ $n(\lambda)$, nên nó được gọi là tán sắc vật liệu.

Ở \qty{1.273}{\mu m}, nơi $n_\mathrm{g}$ nhỏ nhất, $D = 0$ với silica. Một tuyến làm việc gần bước sóng đó làm các xung của nó giãn ít. Bản thân ống dẫn sóng cũng thêm một tán sắc nhỏ của riêng nó, mà E4, Chương 6, "Sóng trong môi trường", sẽ xét. Nó dời điểm không của một sợi quang thật đi một chút. Các tuyến dài vẫn làm việc gần \qty{1550}{nm}, nơi các sợi quang tốt nhất chỉ mất 0,14 dB trên mỗi kilômét [@tamura2018]. Chúng khắc phục sự giãn xung bằng những cách khác.

::: figure fig:lim-pulse {fig=e3-13-pulse width=1}
Một xung trong sợi quang bằng silica nung chảy ở \qty{1550}{nm}. (a) Tham số tán sắc $D$ của vật liệu theo bước sóng, từ @eq:lim-fibre-spread và phép khớp Sellmeier. Nó đi qua không ở \qty{1.273}{\mu m} và bằng \qty{21.9}{ps/(nm.km)} ở \qty{1550}{nm}. (b) Một xung dài \qty{100}{ps} từ một laser có dải \qty{0.1}{nm}, lúc xuất phát và sau 50 và \qty{100}{km}, với cường độ $I$ được vẽ tương đối so với đỉnh $I_0$ lúc xuất phát. Đỉnh của nó thấp dần khi nó giãn ra, vì năng lượng của nó không đổi; các hao hụt được bỏ qua.
:::

## Nhanh hơn ánh sáng?

Gần một vạch hấp thụ, tán sắc là dị thường, và $\mathrm{d}n/\mathrm{d}\lambda > 0$ (@sec:lim-resonance). Khi đó @eq:lim-group-index có thể cho $n_\mathrm{g} < 1$, thậm chí $n_\mathrm{g} < 0$. Vậy xung có đi nhanh hơn ánh sáng không?

Đỉnh của một xung có thể ra sớm hơn so với khi đi qua chân không. Nhưng vạch hấp thụ phần lớn xung, và chất làm biến dạng phần còn lại. Chất cho phía trước của xung đi qua tốt hơn phía sau, nên đỉnh dịch về phía trước. Không có đỉnh mới nào được tạo ra mà trước đó chưa có sẵn ở phía trước của xung. Khi đó vận tốc nhóm không còn cho biết tốc độ của năng lượng hay của tín hiệu.

Mặt đầu của một tín hiệu luôn chuyển động với tốc độ $c$. Hãy xét một sóng được bật lên tại một thời điểm. Trước khi mặt đầu của nó tới, chưa có electron nào ở phía trước nó chuyển động. Trường tại mỗi điểm là trường của nguồn cộng với trường của các electron ở phía trước theo chiều truyền, và mỗi trường này đều truyền với tốc độ $c$, như trong @der:lim-sheet. Vậy không gì tới được một điểm trước thời gian mà ánh sáng cần để đi qua chân không. Một mặt đầu đột ngột chứa các tần số cao không giới hạn, mà với chúng $n \to 1$, và điều đó cũng cho cùng một kết luận.

::: check chk:lim-group
1. Một loại thủy tinh có $n = 1{,}600$ và $\mathrm{d}n/\mathrm{d}\lambda = -1{,}0 \times 10^{-4}\ \mathrm{nm^{-1}}$ ở \qty{500}{nm}. Tìm $n_\mathrm{g}$ và $v_\mathrm{g}$.
2. Trong vùng nào $n_\mathrm{g}$ nhỏ hơn $n$?
3. Một sợi quang có $D = \qty{17}{ps/(nm.km)}$. Nó làm một xung có dải \qty{0.2}{nm} giãn ra bao nhiêu sau \qty{80}{km}?
4. Vì sao một tuyến làm việc ở bước sóng mà $D = 0$ vẫn làm các xung của nó giãn ra một chút?
:::
