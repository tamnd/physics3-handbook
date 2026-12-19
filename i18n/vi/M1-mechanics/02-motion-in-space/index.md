---
title: Chuyển động trong hai và ba chiều
source: content/M1-mechanics/02-motion-in-space/index.md
source_hash: "690e2473"
translator: agent:m1ch02
reviewed_by: ""
---

::: figure fig:opening-two-balls {fig=m1-02-opening-two-balls width=1}
Hai quả bóng rời mặt bàn cao $\qty{0.80}{m}$ cùng một lúc, trong các khung hình cách nhau $\qty{0.05}{s}$. Quả bóng bên phải được ném ngang với $\qty{2.0}{m/s}$; quả bóng bên trái được thả rơi. Trong mọi khung hình, hai quả bóng ở cùng độ cao, và chúng chạm sàn cùng lúc sau $\qty{0.40}{s}$.
:::

Cho một quả bóng lăn khỏi mép bàn, nó chạm sàn cách chân bàn một khoảng. Đẩy nó mạnh hơn, nó chạm sàn xa hơn. Chính xác thì nó chạm sàn ở đâu? Một đoạn phim quay cú ném với 20 khung hình mỗi giây, có một lưới ô phía sau quả bóng, cho câu trả lời trên @fig:opening-two-balls. Hãy xem từng hàng một. Quả bóng được ném đi sang phải cùng một đoạn trong mỗi khung hình. Nó cũng rơi, và nó rơi đúng như một quả bóng mà ta thả rơi cùng lúc từ cùng độ cao. Hai chuyển động không ảnh hưởng đến nhau.

Chỉ một sự kiện đó biến một đường đi cong thành hai chuyển động thẳng mà bạn đã biết từ Chương 1. Để dùng nó, ta cần một ngôn ngữ cho chuyển động trong mặt phẳng và trong không gian: vị trí, vận tốc và gia tốc dưới dạng vectơ. Với ngôn ngữ đó, chương này dự đoán nơi một quả bóng bị ném chạm đất, trước hết khi không khí không đáng kể, rồi khi không khí có ảnh hưởng. Sau đó chương chuyển sang các vật chuyển động trên đường tròn, như một chiếc điện thoại trong rổ quay rau hay Mặt Trăng quanh Trái Đất. Cuối cùng, chương nhìn một chuyển động từ hai hệ quy chiếu chuyển động đối với nhau.

## Mục tiêu

Sau chương này, bạn có thể:

- viết vị trí, vận tốc và gia tốc của một vật dưới dạng vectơ, và tính vận tốc và gia tốc từ vị trí $\mathbf{r}(t)$;
- tách một gia tốc thành một phần dọc theo đường đi và một phần vuông góc với nó, và tìm bán kính cong của một đường đi;
- dự đoán tầm xa, độ cao và thời gian bay của một vật bị ném chính xác đến 1 phần trăm khi không khí không đáng kể, và nói khi nào không khí có ảnh hưởng;
- tính gia tốc của chuyển động tròn đều, và đo nó bằng một chiếc điện thoại trong rổ quay rau;
- chuyển từ một hệ quy chiếu sang một hệ quy chiếu khác chuyển động với vận tốc không đổi.

## Bạn đã sẵn sàng chưa?

Các câu hỏi này kiểm tra những gì chương này dùng. Nếu một câu khó, hãy đọc chỗ được nêu tên trước khi đi tiếp.

::: check chk:ready-motion-in-space
1. Một mũi tên dài $\qty{5.0}{m}$ hợp với trục $x$ một góc 37°. Tìm hai thành phần của nó với hai chữ số có nghĩa (S15, Chương 1).
2. Điểm $A$ ở $(1;\ 2;\ 2)\ \mathrm{m}$ và điểm $B$ ở $(4;\ 6;\ 2)\ \mathrm{m}$. Tìm vectơ từ $A$ đến $B$ và độ dài của nó (math3:S23, Chương 2).
3. Tìm đạo hàm của $\cos(\omega t)$ theo $t$, trong đó $\omega$ là một hằng số (math3:N1, Chương 7).
4. Một bánh xe bán kính $\qty{0.30}{m}$ quay với $\qty{2.0}{rad/s}$. Một điểm trên vành của nó chuyển động nhanh đến mức nào (S17, Chương 1)?
:::

## Dự đoán

Hãy nhìn lại quả bóng bị ném trên @fig:opening-two-balls. Bây giờ ném nó từ cùng mặt bàn nhanh gấp đôi, với $\qty{4.0}{m/s}$. Nó chạm sàn sớm hơn, muộn hơn hay cùng lúc với trước? Nó chạm sàn cách chân bàn bao xa: khoảng $\qty{0.8}{m}$, $\qty{1.6}{m}$ hay $\qty{3.2}{m}$? Hãy viết câu trả lời, mỗi câu kèm một câu nêu lý do, trước khi đọc tiếp. @sec:projectiles quay lại các câu hỏi này.
