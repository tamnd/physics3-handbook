---
title: Sút và ném
source: content/B1-physics-of-everyday-things/01-kicks-and-throws/index.md
source_hash: "d4c5fc5d"
translator: agent
reviewed_by: ""
---

::: figure fig:kck-opening {fig=b1-01-opening width=1}
Một cú sút phạt nhìn từ trên xuống, được tính bằng mô hình của chương này. Quả bóng xuất phát cách khung thành $\qty{25}{m}$ ở $\qty{25}{m/s}$, với xoáy quanh một trục thẳng đứng, và hệ số cản cùng hệ số nâng đều bằng $0{,}25$. Đường nét đứt là hướng của cú sút, ra ngoài cột dọc bên phải. Quả bóng đi qua cạnh hàng rào cầu thủ ở $\qty{9.15}{m}$ và cong vào khung thành. Một quả bóng không xoáy đi theo đường nét đứt và ra ngoài.
:::

Một cầu thủ đứng trước quả bóng, cách khung thành $\qty{25}{m}$. Giữa quả bóng và khung thành, cách $\qty{9.15}{m}$, bốn cầu thủ đứng thành một hàng rào. Đường thẳng tới khung thành bị chặn. Cầu thủ sút quả bóng ra ngoài hàng rào, về phía một điểm bên cạnh cột dọc, và quả bóng rẽ trên không rồi đi vào khung thành, như trong @fig:kck-opening. Một quả bóng không có động cơ và không có bánh lái. Vậy cái gì làm nó rẽ?

Câu hỏi của chương này là: một cú sút phạt cong qua hàng rào như thế nào? Trong M1, một quả bóng đang bay đi theo một parabol, và nó ở trong mặt phẳng thẳng đứng chứa vận tốc ban đầu của nó. Mô hình đó không có không khí. Ở đây chúng ta thêm không khí theo hai bước. Trước hết không khí làm chậm quả bóng: đó là lực cản. Sau đó một quả bóng xoáy đẩy không khí sang một bên, và không khí đẩy quả bóng sang bên kia: đó là lực Magnus. Với hai lực này, chúng ta có thể nói khi nào parabol đủ tốt và khi nào không, và chúng ta có thể tính một cú sút cong bao nhiêu. Cũng hai lực đó giải thích các vết lõm của một quả bóng golf và xoáy xuôi của một quả bóng tennis.

## Mục tiêu

Sau chương này bạn có thể:

- nói khi nào đường đi của một quả bóng không có không khí là đủ tốt, từ tỉ số của lực cản với trọng lượng, và khi nào không khí thay đổi tầm xa hơn 10 phần trăm;
- dùng lực cản bậc hai với hệ số cản, và giải thích độ dài cản $L_\mathrm{D} = 2m/(\rho C_\mathrm{D} A)$ là quãng đường mà trên đó không khí lấy đi một phần lớn tốc độ;
- tính số Reynolds của một quả bóng, giải thích khủng hoảng lực cản, và nói vì sao một quả bóng golf có các vết lõm;
- phát biểu lực Magnus lên một quả bóng xoáy cùng các điều kiện của nó, tìm hướng của nó từ $\vec\omega \times \vec v$, và tìm bán kính của đường đi cong và độ dịch ngang của một cú sút;
- tính đường đi của một quả bóng được sút với lực cản và xoáy theo từng bước, và kiểm tra bước tính;
- giải thích đường cong của một cú sút phạt, xoáy xuôi của một quả bóng tennis, xoáy ngược của một quả bóng golf và góc tốt nhất của cú đẩy tạ.

## Bạn đã sẵn sàng chưa?

Chương này dùng đường đi của một vật ném và lực cản của M1, tích có hướng của hai vectơ, và hàm mũ. Hãy thử các câu hỏi. Nếu một đáp án sai, hãy đọc lại chỗ được nêu sau câu hỏi.

::: check chk:kck-ready
1. Một quả bóng rời mặt đất ở $\qty{20}{m/s}$ và $\qty{45}{°}$. Khi không có không khí, nó rơi xuống cách bao xa? (M1, @der:projectile-range)
2. Một quả bóng khối lượng $\qty{0.43}{kg}$ rơi ở tốc độ giới hạn của nó. Lực cản lên nó lớn bao nhiêu? (M1, @eq:terminal-speed)
3. Tìm $\hat x \times \hat y$ và $\hat z \times \hat x$ với các vectơ đơn vị của một hệ toạ độ thuận. (math3:S23)
4. Giải $\mathrm{d}v/\mathrm{d}x = -v/L$ với $v = v_0$ tại $x = 0$, với một $L$ không đổi. (math3:N4)
5. Một chiếc xe đi quanh một đường tròn bán kính $\qty{50}{m}$ ở $\qty{10}{m/s}$. Tìm gia tốc của nó và hướng của gia tốc. (M1)
:::

## Dự đoán

@fig:kck-predict cho thấy một quả bóng nhìn từ trên xuống. Nó chuyển động lên trang và quay ngược chiều kim đồng hồ, quanh một trục thẳng đứng. Ba đường đi được vẽ: A rẽ sang trái, B đi thẳng và C rẽ sang phải.

::: figure fig:kck-predict {fig=b1-01-predict width=0.6}
Một quả bóng nhìn từ trên xuống. Nó chuyển động lên trang và quay quanh một trục thẳng đứng, ngược chiều kim đồng hồ. Đường A rẽ sang trái, đường B đi thẳng và đường C rẽ sang phải.
:::

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Quả bóng đi theo đường nào? Câu trả lời có thay đổi không nếu quả bóng chuyển động nhanh gấp đôi với cùng độ xoáy? @sec:kck-magnus trả lời cả hai câu hỏi.
