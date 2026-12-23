---
title: Kính hiển vi
source: content/E3-optics/04-instruments/03-opi-microscope.md
source_hash: "ba32f829"
translator: agent
reviewed_by: ""
---

Kính lúp chỉ đạt khoảng 20 lần, còn kính hiển vi đạt tới 1000 lần nhờ hai thấu kính đặt nối tiếp. Thấu kính thứ nhất tạo một ảnh thật lớn, và thấu kính thứ hai quan sát ảnh đó như một kính lúp.

## Vật kính và thị kính

Vật kính là thấu kính có tiêu cự ngắn $f_\mathrm{o}$, và vật nằm hơi ngoài tiêu điểm $F_\mathrm{o}$ (@fig:opi-microscope). Vật kính tạo ảnh $I_1$ thật, ngược chiều và lớn hơn vật, ở trong ống kính. Thị kính là thấu kính có tiêu cự $f_\mathrm{e}$, đóng vai kính lúp cho ảnh đó. Khoảng cách $L$ từ tiêu điểm $F'_\mathrm{o}$ sau vật kính tới tiêu điểm $F_\mathrm{e}$ trước thị kính là độ dài quang học. Nhiều kính hiển vi có $L = \qty{160}{mm}$.

::: figure fig:opi-microscope {fig=e3-04-microscope width=1}
Kính hiển vi ghép, không theo tỉ lệ. Vật $O$ nằm hơi ngoài tiêu điểm $F_\mathrm{o}$ của vật kính. Vật kính tạo ảnh thật, ngược chiều $I_1$ ở sau tiêu điểm $F'_\mathrm{o}$ một khoảng $L$. $I_1$ nằm tại tiêu điểm $F_\mathrm{e}$ của thị kính. Thị kính đưa các tia từ mỗi điểm của $I_1$ ló ra song song, nên mắt nghỉ thấy ảnh cuối cùng ở vô cực.
:::

Ảnh $I_1$ nằm tại $F_\mathrm{e}$, nên ảnh cuối cùng ở vô cực. $I_1$ ở sau vật kính một khoảng $s_\mathrm{i} = f_\mathrm{o} + L$. Khi đó công thức thấu kính mỏng cho $s_\mathrm{o} = f_\mathrm{o}(f_\mathrm{o} + L)/L$, nên vật kính có số phóng đại ảnh
$$ m_\mathrm{o} = -\frac{s_\mathrm{i}}{s_\mathrm{o}} = -\frac{L}{f_\mathrm{o}} . $$
Thị kính cho ảnh $I_1$ số bội giác $d_\mathrm{np}/f_\mathrm{e}$ theo @eq:opi-magnifier. Số bội giác của kính hiển vi là tích
$$ M_\mathrm{A} = m_\mathrm{o}\,\frac{d_\mathrm{np}}{f_\mathrm{e}} = -\frac{L}{f_\mathrm{o}}\,\frac{d_\mathrm{np}}{f_\mathrm{e}} . $$ {#eq:opi-microscope}
Dấu trừ cho biết ảnh bị lộn ngược. Vật kính ghi $40\times$ có $|m_\mathrm{o}| = 40$, và thị kính ghi $10\times$ có $d_\mathrm{np}/f_\mathrm{e} = 10$.

::: example ex:opi-microscope (Kính hiển vi 4 mm và 25 mm)
Một kính hiển vi có vật kính với $f_\mathrm{o} = \qty{4.0}{mm}$, thị kính với $f_\mathrm{e} = \qty{25}{mm}$ và độ dài quang học $L = \qty{160}{mm}$. Tìm số bội giác, khoảng cách từ vật tới vật kính và khoảng cách giữa hai thấu kính.

*Ước lượng.* Vật kính cho $160/4 = 40$ lần và thị kính cho $250/25 = 10$ lần, nên kính hiển vi cho khoảng 400 lần.

*Lời giải.* $m_\mathrm{o} = -160/4{,}0 = -40$, và @eq:opi-microscope cho $M_\mathrm{A} = -40 \times 10 = -400$. Ảnh $I_1$ nằm sau vật kính $4{,}0 + 160 = \qty{164}{mm}$. Vật nằm tại $s_\mathrm{o} = 4{,}0 \times 164/160 = \qty{4.10}{mm}$, chỉ ở ngoài $F_\mathrm{o}$ \qty{0.10}{mm}. Hai thấu kính cách nhau $f_\mathrm{o} + L + f_\mathrm{e} = \qty{189}{mm}$.

*Kiểm tra.* $m_\mathrm{o} = -s_\mathrm{i}/s_\mathrm{o} = -164/4{,}10 = -40$. Khi đó tế bào rộng \qty{10}{\micro m} có cùng kích thước góc với vật rộng \qty{4}{mm} ở \qty{25}{cm}.
:::

Vật phải nằm đúng chỗ với sai lệch chỉ một phần nhỏ của milimét. Vì vậy một ốc vi cấp dịch ống kính từng phần trăm milimét.

## Khẩu độ số

Riêng số bội giác lớn có cho thấy nhiều chi tiết hơn không? Không, vì kính hiển vi còn phải nhận một hình nón rộng gồm các tia từ mỗi điểm của vật. Hình nón ấy mang ánh sáng tới và mang theo các chi tiết nhỏ. Gọi $\alpha$ là nửa góc ở đỉnh của hình nón tia vào vật kính, $n$ là chiết suất môi trường giữa vật và thấu kính. Khẩu độ số là
$$ \mathrm{NA} = n \sin\alpha , $$ {#eq:opi-na}
cùng đại lượng như với sợi quang ở @sec:rfr-fibres. Vật kính khô ghi $40\times$ thường có $\mathrm{NA} = 0{,}65$. Nó nhận hình nón có nửa góc ở đỉnh $40{,}5^\circ$ trong không khí.

Trong không khí $n = 1$, nên khẩu độ số nhỏ hơn 1. Phản xạ toàn phần làm giới hạn này tệ hơn, vì có một lá kính mỏng với $n = 1{,}52$ đậy trên vật. Tia gặp mặt trên của lá kính dưới góc lớn hơn $41{,}1^\circ$ so với pháp tuyến không ló ra không khí được (@sec:rfr-tir). Một giọt dầu có chiết suất gần bằng chiết suất thủy tinh xóa đi mặt phân cách này. Các tia khi đó đi thẳng vào vật kính. Vật kính nhúng dầu đạt $\mathrm{NA} = 1{,}25$ hoặc hơn. Trong dầu chiết suất 1,515, đó là hình nón có nửa góc ở đỉnh $55{,}6^\circ$. Ở phần sau của chương, khẩu độ số cũng quyết định chi tiết nhỏ nhất mà kính hiển vi cho thấy.

::: check chk:opi-microscope
1. Vật kính ghi $10\times$ được dùng với thị kính ghi $15\times$. Tìm số bội giác.
2. Vật kính có $f_\mathrm{o} = \qty{8.0}{mm}$ lắp trong kính hiển vi có $L = \qty{160}{mm}$. Tìm $m_\mathrm{o}$ và khoảng cách từ vật tới vật kính.
3. Vì sao vật phải nằm hơi ngoài tiêu điểm của vật kính, chứ không nằm trong tiêu điểm?
4. Tìm khẩu độ số của vật kính nhận hình nón có nửa góc ở đỉnh $60^\circ$ trong dầu chiết suất 1,515.
:::
