---
title: Bài tập
source: content/M1-mechanics/08-rotation/exercises.md
source_hash: "6f4495ac"
translator: agent:m1ch08
reviewed_by: ""
---

Lấy $g = \const[3]{g_n}$. Ghi mỗi đáp số với số chữ số có nghĩa của dữ liệu.

## Các đại lượng góc và mômen quán tính

::: exercise exr:wheel-spin-up {level=1 kind=computation}
Một đá mài là một đĩa đồng chất 2,0 kg, bán kính 0,10 m. Từ trạng thái nghỉ, động cơ của nó cho nó một mômen lực không đổi 0,50 N m. Bỏ qua ma sát. (a) Tìm gia tốc góc của nó. (b) Mất bao lâu để nó đạt 3000 vòng/phút? (c) Nó quay được bao nhiêu vòng trong thời gian đó? (d) Động năng quay của nó ở 3000 vòng/phút bằng bao nhiêu?
:::

::: exercise exr:three-masses-rod {level=1 kind=computation}
Một thanh nhẹ dài 1,0 m mang ba quả cầu nhỏ: 1,0 kg ở đầu trái, 2,0 kg ở giữa và 3,0 kg ở đầu phải, như @fig:exr-three-masses-rod cho thấy. (a) Tìm mômen quán tính đối với trục A đi qua đầu trái, vuông góc với thanh. (b) Tìm nó đối với trục song song B đi qua điểm giữa. (c) Tìm khối tâm, và chứng tỏ rằng hai kết quả của bạn tuân theo định lí trục song song.
:::

::: figure fig:exr-three-masses-rod {fig=m1-08-exr-three-masses-rod width=0.7}
Ba quả cầu nhỏ trên một thanh nhẹ, với hai trục A và B vuông góc với thanh (@exr:three-masses-rod).
:::

::: exercise exr:earth-rotation-energy {level=1 kind=estimation}
Ước lượng động năng quay của Trái Đất. Dùng $M = 5{,}97 \times 10^{24}\,\mathrm{kg}$, $R = 6{,}37 \times 10^6\,\mathrm{m}$, $I = 0{,}331MR^2$ và một vòng quay trong 23,93 h. So sánh nó với động năng của chuyển động của Trái Đất quanh Mặt Trời, ở 29,8 km/s, và với năng lượng mà toàn bộ loài người dùng trong một năm, khoảng $6 \times 10^{20}\,\mathrm{J}$.
:::

::: exercise exr:hollow-cylinder {level=2 kind=derivation}
Một ống dày khối lượng $M$ có bán kính trong $R_1$ và bán kính ngoài $R_2$. Chứng tỏ rằng mômen quán tính của nó đối với trục của nó là $\tfrac12M(R_1^2 + R_2^2)$. Kiểm tra kết quả trong các giới hạn $R_1 = 0$ và $R_1 \to R_2$.
:::

::: exercise exr:centrifuge {level=2 kind=context}
Một máy li tâm phòng thí nghiệm phải cho một mẫu ở 0,10 m tính từ trục một gia tốc $1000g$. (a) Nó phải quay với tốc độ bao nhiêu vòng/phút? (b) Rôto đạt tốc độ này từ trạng thái nghỉ trong 10 s với gia tốc góc không đổi. Tìm phần gia tốc của mẫu dọc theo đường tròn của nó trong khi rôto quay nhanh dần, và so sánh nó với phần hướng vào trục ở cuối. (c) Lồng của một máy giặt có bán kính 0,25 m và quay ở 1400 vòng/phút. Nó cho quần áo ép vào thành lồng một gia tốc bằng bao nhiêu, tính theo đơn vị $g$?
:::

::: exercise exr:cone-inertia {level=3 kind=derivation}
Một hình nón đặc đồng chất có khối lượng $M$, bán kính đáy $R$ và chiều cao $H$, như @fig:exr-cone-inertia cho thấy. Tìm mômen quán tính của nó đối với trục của nó. Kết quả có phụ thuộc vào $H$ không?
:::

::: figure fig:exr-cone-inertia {fig=m1-08-exr-cone-inertia width=0.45}
Một hình nón đặc với trục thẳng đứng, được chia thành các đĩa mỏng (@exr:cone-inertia).
:::

## Các định lí về trục quay

::: exercise exr:parallel-axis-3d {level=2 kind=derivation}
Đặt khối tâm của một vật tại gốc tọa độ, và cho trục thứ nhất là trục $z$. Một trục song song đi qua điểm $(a, b, 0)$. Viết khoảng cách của một mẩu $\mathrm{d}m$ tại $(x, y, z)$ đến mỗi trục, và chứng minh định lí trục song song bằng tọa độ. Bạn dùng tính chất nào của khối tâm, và ở đâu?
:::

## Mômen lực

::: exercise exr:bolt-torque {level=1 kind=computation}
Các đai ốc của bánh xe ô tô cần một mômen lực 40 N m. Cờ lê của bạn dài 0,20 m, như trong @fig:exr-bolt-torque. (a) Bạn phải tác dụng một lực bằng bao nhiêu ở đầu tay cầm, vuông góc với nó? (b) Bạn cần lực bằng bao nhiêu nếu bạn đẩy hợp với tay cầm một góc $60^\circ$?
:::

::: figure fig:exr-bolt-torque {fig=m1-08-exr-bolt-torque width=0.6}
Một cờ lê trên đai ốc bánh xe, được đẩy vuông góc với tay cầm và hợp với nó một góc $60^\circ$ (@exr:bolt-torque).
:::

::: exercise exr:measure-wheel-inertia {level=2 kind=computation}
Để đo mômen quán tính của một bánh xe, bạn quấn một sợi dây quanh moay ơ bán kính 0,020 m của nó và treo một vật 0,50 kg vào dây, như @fig:exr-measure-wheel-inertia cho thấy. Từ trạng thái nghỉ, vật rơi 1,00 m trong 4,0 s. Bỏ qua ma sát của trục. (a) Tìm gia tốc của vật và lực căng của dây. (b) Tìm mômen quán tính của bánh xe. (c) Kiểm tra kết quả bằng năng lượng: so sánh độ giảm thế năng của vật với độ tăng động năng của vật và bánh xe.
:::

::: figure fig:exr-measure-wheel-inertia {fig=m1-08-exr-measure-wheel-inertia width=0.55}
Một bánh xe trên một trục cố định, được làm quay bởi một vật treo trên sợi dây quấn quanh moay ơ của nó (@exr:measure-wheel-inertia).
:::
