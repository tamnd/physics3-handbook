---
title: Năng lượng và động lượng
source: content/R1-special-relativity/08-energy-and-momentum/index.md
source_hash: "e80e1b27"
translator: agent
reviewed_by: ""
---

::: figure fig:emc-opening {fig=r1-08-opening width=1}
Mặt Trời mất dần khối lượng khi nó chiếu sáng. (a) Trái Đất, cách Mặt Trời 1 au, nhận \qty{1361}{W/m^2}. Một mặt cầu bán kính 1 au bao quanh Mặt Trời hứng toàn bộ ánh sáng của nó, $\qty{3.83e26}{W}$. (b) Khối lượng mà Mặt Trời đã phát ra dưới dạng ánh sáng kể từ khi hình thành, tính bằng khối lượng Trái Đất, với độ trưng như hiện nay. Sau 4,57 tỉ năm, khối lượng ấy bằng 103 lần khối lượng Trái Đất, tức ba phần mười nghìn khối lượng của Mặt Trời.
:::

Phía trên khí quyển, mỗi mét vuông hướng về Mặt Trời nhận \qty{1361}{W} ánh sáng mặt trời [@kopp2011]. Trái Đất cách Mặt Trời 1 au, nên cũng thông lượng ấy đi qua mỗi mét vuông của một mặt cầu bán kính 1 au bao quanh Mặt Trời (@fig:emc-opening). Diện tích của mặt cầu này là $4\pi \times (\qty{1.496e11}{m})^2 = \qty{2.81e23}{m^2}$. Vậy Mặt Trời phát ra $\qty{3.83e26}{W}$, gần với độ trưng danh định của Mặt Trời, $\qty{3.828e26}{W}$ [@prsa2016].

Năng lượng này đến từ lõi, nơi hiđrô cháy thành heli. Bốn proton đi vào và một hạt nhân heli đi ra, và hạt nhân heli có khối lượng nhỏ hơn bốn proton. Phần chênh lệch rời Mặt Trời dưới dạng ánh sáng và neutrino. Quy tắc $E = mc^2$ của Einstein cho biết tốc độ mất khối lượng. Mỗi giây Mặt Trời mất khối lượng $\qty{3.828e26}{J}/c^2 = \qty{4.26e9}{kg}$, hơn bốn triệu tấn. Với tốc độ này, sau 4,57 tỉ năm con số lên tới khoảng 100 lần khối lượng Trái Đất. Đó chỉ là một phần nhỏ của Mặt Trời, vốn có khối lượng $\qty{1.99e30}{kg}$.

Một nhà máy điện hạt nhân trên Trái Đất cũng làm như vậy ở quy mô nhỏ hơn. Một nhà máy cho công suất điện \qty{1}{GW} phải biến khoảng \qty{3}{GW} nhiệt thành điện, và trong một năm lượng nhiệt đó là $\qty{9.47e16}{J}$. Chia cho $c^2$, ta được \qty{1.05}{kg}: urani và các sản phẩm của nó mất khoảng một kilôgam khối lượng mỗi năm. Hệ thức $E = mc^2$ từ đâu mà ra? Nó nói gì về khối lượng?

Chương này trả lời cả hai câu hỏi bằng các công cụ của những chương trước. Chương tìm động lượng của một vật chuyển động nhanh từ một va chạm được quan sát trong hai hệ quy chiếu, và năng lượng của vật từ công thực hiện để tăng tốc nó. Năng lượng của một vật đứng yên là $mc^2$, và một vật nhận thêm hay mất đi năng lượng thì cũng nhận thêm hay mất đi khối lượng. Năng lượng và động lượng của một hạt gắn với nhau bởi $E^2 = (pc)^2 + (mc^2)^2$, hệ thức này cũng đúng cho các hạt có khối lượng bằng không. Sau đó chương kiểm tra năng lượng trên các electron mà Bertozzi cho chạy đua trên một đường dài \qty{8.4}{m}. Chương kết thúc với khối lượng của các hạt nhân, từ đó suy ra năng lượng của phân hạch và nhiệt hạch.

Chương dùng phép biến đổi vận tốc theo phương vuông góc với chuyển động (@eq:lrt-add-across), động lượng bốn chiều (@eq:fvc-four-momentum) và tích các hệ số Lorentz (@eq:fvc-gamma-product).

## Mục tiêu

Sau chương này bạn có thể:

- suy ra động lượng $\gamma_u m\mathbf{u}$ của một vật nhanh từ một va chạm nhìn từ hai hệ quy chiếu, và chỉ ra rằng động lượng của Newton không được bảo toàn trong cả hai;
- suy ra động năng $(\gamma_u - 1)\,mc^2$ từ công thực hiện lên một vật, và khai triển nó ở tốc độ thấp;
- giải thích vì sao một vật đứng yên nhận thêm năng lượng thì có thêm khối lượng, và tính độ thay đổi đó;
- dùng $E^2 = (pc)^2 + (mc^2)^2$ và $\mathbf{u} = \mathbf{p}c^2/E$ cho các hạt có khối lượng và không có khối lượng;
- so sánh tốc độ của các electron nhanh với dự đoán của Newton và của thuyết tương đối;
- tính năng lượng của một phản ứng hạt nhân từ khối lượng của các hạt nhân;
- đọc đường cong năng lượng liên kết riêng từ một bảng khối lượng nguyên tử.

## Bạn đã sẵn sàng chưa?

Chương này dùng phép cộng vận tốc ở Chương 4 và động lượng bốn chiều ở Chương 7. Hãy thử trả lời các câu hỏi. Nếu sai câu nào, bạn hãy đọc lại @sec:lrt-velocities, @sec:fvc-four-velocity và @sec:fvc-four-momentum.

::: check chk:emc-ready
1. Tìm hệ số Lorentz $\gamma$ ở $0{,}6c$ và ở $0{,}8c$.
2. Hệ quy chiếu $S'$ chuyển động với tốc độ $0{,}6c$ dọc trục $x$ của $S$. Một quả bóng chuyển động dọc $y'$ với tốc độ $0{,}5c$ trong $S'$. Tìm vận tốc của nó trong $S$.
3. Một proton có năng lượng nghỉ \qty{938.272}{MeV}. Tìm năng lượng và động lượng của nó ở $0{,}6c$.
4. Khai triển $(1 - x)^{-1/2}$ theo lũy thừa của $x$ tới $x^2$, rồi so sánh kết quả tại $x = 0{,}01$ với giá trị chính xác.
:::

## Dự đoán

Một máy gia tốc truyền cho electron động năng \qty{10}{MeV}, khoảng 20 lần năng lượng nghỉ \qty{0.511}{MeV} của nó. Khi đó công thức $\tfrac{1}{2}mu^2$ của Newton cho $u = \sqrt{2 \times 10/0{,}511}\,c = 6{,}26c$. Trước khi đọc tiếp, hãy đoán xem electron chuyển động nhanh đến đâu, và nó còn chậm hơn $c$ bao nhiêu. Hãy ghi lại dự đoán kèm một lí do. @sec:emc-energy trả lời câu hỏi này.
