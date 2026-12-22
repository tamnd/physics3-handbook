---
title: Những quan niệm sai về quả bóng đang bay
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/07-kck-misconceptions.md
source_hash: "797dc93e"
translator: agent
reviewed_by: ""
---

Ai đã từng sút hay ném một quả bóng đều có những ý nghĩ về đường bay của nó. Mỗi khung dưới đây nêu một ý nghĩ phổ biến, nói vì sao nó sai và chỉ ra mục giải quyết nó.

::: misconception mis:kck-always-45 (Góc tốt nhất luôn là 45 độ)
"Ném ở góc 45 độ thì quả bóng đi xa nhất." Điều này chỉ đúng với một quả bóng được phóng từ mặt đất và rơi xuống ở cùng độ cao. Nó cũng cần không có không khí, và một tốc độ không phụ thuộc vào góc. Một quả tạ rời tay ở độ cao khoảng $\qty{2}{m}$, và khi đó @eq:kck-best-angle cho một góc tốt nhất nhỏ hơn $\qty{45}{°}$, gần $\qty{42}{°}$ với một tốc độ cố định. Một vận động viên cũng ném chậm hơn ở một góc cao, và với Vận động viên 1 của @sec:kck-sports, góc tốt nhất giảm xuống khoảng $\qty{31}{°}$. Với một quả bóng đá, lực cản cũng làm giảm góc tốt nhất, xuống $\qty{41.5}{°}$ (@sec:kck-flight-without-air).
:::

::: misconception mis:kck-no-spin-straight (Một quả bóng không xoáy bay thẳng)
"Không có xoáy thì không có lực ngang, nên quả bóng ở yên trong một mặt phẳng thẳng đứng." Lực Magnus cần có xoáy, nhưng không khí có thể đẩy một quả bóng sang bên mà không cần xoáy. Phía sau một quả bóng không xoáy, vùng xoáy lắc từ bên này sang bên kia, và gần khủng hoảng lực cản các lực ngang lớn. Một quả bóng đá được sút gần như không xoáy qua $\qty{30}{m}$ có thể đi zíc zắc: đó là kiểu bóng không xoáy của @sec:kck-spinning-paths. Một quả bóng cricket có đường may nghiêng lượn sang bên vì một lí do khác, đó là các lớp biên khác nhau ở hai bên của nó (@sec:kck-sports).
:::

::: misconception mis:kck-curve-circle (Một quả bóng cong rẽ với tốc độ không đổi)
"Quả bóng cong theo một cung tròn." Đường tròn của @sec:kck-magnus cần một hệ số nâng không đổi. Một quả bóng được sút giữ nguyên độ xoáy của nó trong khi lực cản làm nó chậm lại, nên tham số quay của nó, và cùng với đó là $C_\mathrm{L}$, tăng dọc theo đường đi. Khi đó đường đi rẽ ngày càng gắt thành đường xoắn ốc của @eq:kck-spiral. Qua $\qty{25}{m}$, một quả bóng đá rẽ $\qty{22.5}{°}$ trên đường xoắn ốc, so với $\qty{19.0}{°}$ trên đường tròn (@sec:kck-spinning-paths). Phần rẽ thêm đến muộn trong đường bay, gần khung thành.
:::

::: misconception mis:kck-drag-hurts (Lực cản chỉ làm một cú sút phạt khó hơn)
"Nếu không có không khí, sẽ dễ dàng đưa quả bóng qua hàng rào và dưới xà ngang." Không có không khí, đường đi là một parabol. Ở $\qty{25}{m/s}$, chỉ một dải góc nâng rộng $\qty{0.33}{°}$ vượt qua được một hàng rào cao $\qty{2.0}{m}$ và đi dưới xà ngang. Lực cản làm quả bóng chậm lại trong nửa sau của đường bay, nên quả bóng chúi xuống, và dải góc rộng ra đến $\qty{3.9}{°}$ (@sec:kck-sports). Một cú sút mạnh chậm dần trên đường đi có thể bay lên qua hàng rào và vẫn hạ xuống dưới xà ngang.
:::

::: misconception mis:kck-small-step (Một đường đi tính được là đúng nếu máy tính cho ra nó)
"Máy tính đã giải các phương trình, nên đường đi là chính xác." Một phương pháp bước cho một giá trị gần đúng, và sai số của nó phụ thuộc vào bước. Với một bước $\qty{0.1}{s}$, phương pháp Euler đặt một cú sút phạt cách vị trí thật của nó $\qty{0.5}{m}$ sau một giây, còn RK4 đặt nó cách khoảng hai micrômét (@sec:kck-spinning-paths). Phép thử là chia đôi bước và so sánh. Khi hai kết quả khớp nhau đến độ chính xác mà bạn cần, bước đã đủ nhỏ. Bản thân các phương trình cũng là một mô hình: một đường đi tính được chỉ tốt bằng $C_\mathrm{D}$ và $C_\mathrm{L}$ được đưa vào nó.
:::

::: misconception mis:kck-spin-falls-same (Một quả bóng xoáy rơi như mọi quả bóng khác)
"Mọi quả bóng đều rơi với gia tốc $g$, dù nó làm gì đi nữa." Khi không có không khí, điều này đúng. Trong không khí, một quả bóng có xoáy ngược được lực Magnus giữ lên. Trong bài thực hành của @sec:kck-ball-lab, các lần ném có xoáy ngược rơi với gia tốc từ 8,85 đến $\qty{9.13}{m/s^2}$ ở đỉnh của đường đi, và lần ném không xoáy rơi với gia tốc $\qty{9.77}{m/s^2}$, cách $\const{g}$ chưa đến một độ bất định. Với xoáy xuôi, lực hướng xuống, và một quả bóng quần vợt rơi nhanh hơn $g$ (@sec:kck-sports).
:::
