---
title: Quan niệm sai
source: content/M2-oscillations-and-waves/10-dispersion/07-dsp-misconceptions.md
source_hash: "60a4fb10"
translator: agent:m1ch13
reviewed_by: ""
---

Mỗi khối dưới đây nêu một [quan niệm sai]{.idx key="quan niệm sai!về tán sắc"} thường gặp, giải thích vì sao nó có vẻ đúng, và đưa ra kiến thức vật lí thay thế nó.

::: misconception mis:dsp-energy-with-crests (Năng lượng của sóng chạy cùng các đỉnh sóng)
*Quan niệm.* Một sóng mang năng lượng của nó về phía trước cùng với các đỉnh sóng. Nếu các đỉnh của một đợt sóng lừng chạy với tốc độ $\qty{15.6}{m/s}$, năng lượng tới bờ với tốc độ $\qty{15.6}{m/s}$.

*Vì sao có vẻ đúng.* Các đỉnh sóng là phần của sóng mà ta thấy chuyển động. Trên một sợi dây không có độ cứng uốn, mà Chương 7 đã nghiên cứu, các đỉnh sóng và năng lượng quả thật chạy cùng một tốc độ.

*Vật lí.* Năng lượng chạy cùng nhóm sóng, với vận tốc nhóm $\mathrm{d}\omega/\mathrm{d}k$ của @sec:dsp-two-waves. Trong một môi trường không tán sắc, vận tốc nhóm và vận tốc pha bằng nhau, nên sự khác nhau không lộ ra. Trên nước sâu, nhóm sóng chạy với tốc độ bằng một nửa tốc độ của các đỉnh sóng, theo @eq:dsp-deep-group. Một đợt sóng lừng chu kì $\qty{10}{s}$ có các đỉnh chạy với $\qty{15.6}{m/s}$, nhưng năng lượng của nó đi với $\qty{7.8}{m/s}$. Mỗi đỉnh sóng sinh ra ở phía sau nhóm, chạy xuyên qua nhóm, và mất đi ở phía trước, như @fig:dsp-group-xt cho thấy. Dự báo sóng lừng ở @sec:dsp-swell-sorting dùng vận tốc nhóm; nếu dùng vận tốc pha, nó sẽ cho thời gian tới chỉ bằng một nửa thời gian thật.
:::

::: misconception mis:dsp-longer-faster (Sóng dài hơn luôn nhanh hơn)
*Quan niệm.* Sóng dài trên mặt nước thì nhanh, sóng ngắn thì chậm. Vậy trong mọi môi trường, sóng dài hơn chạy nhanh hơn.

*Vì sao có vẻ đúng.* Sóng lừng chu kì dài tới trước, và [sóng thần]{.idx}, sóng dài nhất của biển, là sóng nhanh nhất. Trong chuỗi hạt của Chương 5, sóng ngắn cũng chậm hơn.

*Vật lí.* Điều đó phụ thuộc vào hệ thức tán sắc của môi trường. Với sóng trọng lực trên nước sâu, $v_\mathrm{p} = \sqrt{g/k}$, nên sóng dài hơn thì nhanh hơn. Với gợn sóng ngắn hơn $\qty{1.71}{cm}$, sức căng mặt ngoài thắng thế, và gợn sóng ngắn hơn thì nhanh hơn, như @sec:dsp-min-speed cho thấy và bài thực hành của @sec:dsp-ripple-lab đo được. Trên một sợi dây cứng, sóng ngắn cũng nhanh hơn sóng dài, theo @eq:dsp-stiff-string. Trên một sợi dây không có độ cứng uốn, mọi sóng có cùng tốc độ. Không có quy tắc nào đúng cho mọi môi trường: hãy tìm $\omega(k)$ và lấy độ dốc của nó.
:::

::: misconception mis:dsp-faster-boat-narrower (Thuyền nhanh hơn tạo vệt sóng hẹp hơn)
*Quan niệm.* Một chiếc thuyền chậm để lại phía sau một chữ V rộng, còn một chiếc thuyền nhanh để lại một chữ V hẹp. Vậy có thể tìm tốc độ của thuyền từ góc của vệt sóng.

*Vì sao có vẻ đúng.* Nón âm phía sau một [máy bay siêu thanh]{.idx key="bay siêu thanh"} quả thật hẹp lại khi máy bay bay nhanh hơn. Ảnh chụp các xuồng máy nhanh cũng thường cho thấy một chữ V hẹp.

*Vật lí.* Trên nước sâu, vệt sóng Kelvin có nửa góc $19{,}47^\circ$ và góc toàn phần khoảng $39^\circ$ ở mọi tốc độ, như @sec:dsp-kelvin cho thấy bằng @eq:dsp-kelvin-angle. Tốc độ $U$ bị triệt tiêu trong phép suy ra, vì vận tốc nhóm bằng một nửa vận tốc pha ở mọi bước sóng. Điều thay đổi theo tốc độ là kích thước của hình sóng: các đỉnh sóng ngang đường đi cách nhau $2\pi U^2/g$, nên tốc độ gấp đôi cho khoảng cách gấp bốn. Nón âm thì khác, vì âm trong không khí không tán sắc. Ảnh chụp các thuyền nhanh cho thấy một hiệu ứng có thật: khi $U$ lớn hơn khoảng $0{,}5\sqrt{gL}$, với $L$ là chiều dài thân thuyền, các đỉnh sóng sáng nhất nằm trong một hình nêm hẹp hơn [@rabaud2013]. Nhưng mép của hình nêm Kelvin không dịch chuyển.
:::

::: misconception mis:dsp-tsunami-wall (Sóng thần là một bức tường nước cao giữa biển khơi)
*Quan niệm.* Sóng thần băng qua đại dương như một con sóng khổng lồ, cao hàng chục mét, và một con tàu ở xa ngoài khơi thấy nó ập tới.

*Vì sao có vẻ đúng.* Phim và ảnh cho thấy sóng thần như những bức tường nước, và đó là những hình ảnh chụp từ bờ.

*Vật lí.* Trên đại dương mở, sóng thần thường cao chưa đến một mét, và bước sóng của nó dài hàng trăm kilômét. Ở @ex:dsp-tsunami, chu kì 20 phút trên $\qty{4000}{m}$ nước cho $\lambda = \qty{238}{km}$, gấp 60 lần độ sâu. Vậy cả đại dương là nông đối với sóng này, theo nghĩa của @sec:dsp-deep-shallow, và @fig:dsp-mis-tsunami-scale vẽ nó đúng tỉ lệ. Một con tàu cảm thấy mặt nước dâng lên chưa đến một mét trong mười phút và không nhận ra điều đó. Gần bờ, độ sâu giảm, sóng chậm lại từ $\qty{198}{m/s}$ xuống $\qty{10}{m/s}$ hoặc ít hơn, phần sau của sóng đuổi kịp phần trước, và chiều cao tăng lên. Bức tường nước chỉ hình thành ở đó.
:::

::: figure fig:dsp-mis-tsunami-scale {fig=m2-10-mis-tsunami-scale width=1.0}
Một bước sóng của sóng thần ở @ex:dsp-tsunami trên đại dương, vẽ đúng tỉ lệ theo cả hai chiều. Đại dương là dải mỏng ở dưới cùng. Ở tỉ lệ này, một con sóng cao 1 m mỏng hơn dải đó 4000 lần.
:::

::: misconception mis:dsp-spreading-loses-energy (Một bó sóng loe rộng ra thì mất năng lượng)
*Quan niệm.* Một bó sóng trong một môi trường có tán sắc thấp dần khi nó lan truyền. Vậy môi trường lấy đi năng lượng của nó, như ma sát.

*Vì sao có vẻ đúng.* Chiều cao của bó sóng quả thật giảm, và một sóng thấp hơn mang ít năng lượng hơn ở mỗi chỗ.

*Vật lí.* Tán sắc phân bố lại năng lượng nhưng không lấy năng lượng đi. Ở @sec:dsp-packet-width, các sóng của một bó sóng tách ra, vì mỗi số sóng chạy với vận tốc nhóm riêng của nó. Bó sóng rộng ra khi chiều cao của nó giảm, và bình phương chiều cao nhân với bề rộng giữ nguyên, nên tổng năng lượng giữ nguyên. Ma sát là một hiệu ứng khác: nó làm tắt dần chuyển động, như với dao động tử tắt dần ở @sec:dmp-equation, và biến năng lượng của sóng thành nhiệt. Một sóng thật có thể có cả hai hiệu ứng, nhưng một môi trường có tán sắc và không có tắt dần giữ toàn bộ năng lượng của nó.
:::
