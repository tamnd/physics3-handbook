---
title: Những quan niệm sai
source: content/F4-mathematical-methods-for-physics-ii/10-bessel/08-bsl-misconceptions.md
source_hash: "d36e60f6"
translator: agent
reviewed_by: ""
---

Dây đàn là vật dao động đầu tiên mà phần lớn mọi người học, và hàm sin là sóng đầu tiên. Nhiều thói quen về trống, bóng và thấu kính đến từ việc mang hai hình ảnh ấy sang chỗ khác. Dưới đây là sáu ý sai phổ biến. Mỗi ý đi kèm mục hoặc bài thực hành trả lời nó.

::: misconception mis:bsl-drum-harmonics (Trống có các âm bồi ở 2, 3 và 4 lần nốt thấp nhất)
Điều đó đúng với dây đàn, vì các mode của dây xếp vừa những nửa sóng trọn vẹn giữa hai đầu. Các mode của một mặt trống tròn xếp theo các không điểm của $J_n$, mà các không điểm này không cách đều. Các âm bồi đầu tiên của một mặt trống lí tưởng ở $1{,}593$, $2{,}136$ và $2{,}295$ lần nốt thấp nhất (@sec:bsl-drum). Trống định âm gần một dãy điều hòa chỉ vì không khí làm các mode của nó dịch đi. Cao độ của nó đến từ $(1, 1)$, không phải từ $(0, 1)$ (@sec:bsl-drum-lab).
:::

::: misconception mis:bsl-fading-cosine (Hàm Bessel là một hàm cosin tắt dần)
Xa tâm thì đúng, theo @eq:bsl-large, với một pha phụ thuộc cấp của hàm. Gần tâm thì không. Hàm $J_0$ nằm phẳng tại $x = 0$, và không điểm đầu tiên của nó ở $2{,}4048$, không phải ở $\pi/2$. Khoảng cách giữa các không điểm bắt đầu ở $3{,}115$ và chỉ tăng chậm về phía $\pi$ (@sec:bsl-functions). Những không điểm đầu ấy định ra các nốt trầm của trống, đúng nơi hàm cosin không còn đúng.
:::

::: misconception mis:bsl-strike-hard (Gõ trống mạnh hay nhẹ quyết định mode nào ngân)
Với các dao động nhỏ của @eq:bsl-membrane, mọi mode lớn lên tỉ lệ với cú gõ. Vì thế gõ mạnh hơn làm mọi mode to lên cùng một thừa số. Chỗ gõ mới quyết định tỉ lệ pha trộn: gõ lên một đường nút thì mode ấy im lặng, theo @eq:bsl-strike. Chất liệu của dùi cũng có vai trò, vì dùi cứng chạm nhanh nuôi các mode cao nhiều hơn dùi mềm (@sec:bsl-drum).
:::

::: misconception mis:bsl-ball-breathing (Nốt thấp nhất của không khí trong quả bóng là khi nó thở ra thở vào)
Với mode thở, $\ell = 0$, điều kiện ở vỏ $j_0' = 0$ trở thành $\tan x = x$, và nghiệm đầu tiên là $4{,}4934$. Với không khí dồn từ bên này sang bên kia, $\ell = 1$, nghiệm đầu tiên chỉ là $2{,}0816$. Vậy mode dồn qua lại là mode thấp nhất, còn mode thở cao hơn nó hơn một quãng tám, như tiếng ngân của quả bóng rổ cho thấy (@sec:bsl-spherical).
:::

::: misconception mis:bsl-airy-star (Cái đĩa mà kính thiên văn cho thấy là ngôi sao)
Gần như mọi ngôi sao đều quá nhỏ để lộ ra kích thước nào. Cái đĩa là hình nhiễu xạ Airy của lỗ kính, với vòng tối đầu tiên tại $1{,}22\,\lambda/D$ (@sec:bsl-airy). Gương rộng hơn làm đĩa nhỏ hơn và cho thấy chi tiết tinh hơn. Trên mặt đất, không khí làm đĩa nhòe thêm, tới khoảng \qty{1}{″} trong một đêm tốt.
:::

::: misconception mis:bsl-magnify (Phóng đại nhiều hơn cho thấy nhiều chi tiết hơn)
Thấu kính hay gương không thể đưa vào ảnh chi tiết nào nhỏ hơn đĩa Airy của nó. Khi mắt đã thấy được đĩa ấy, phóng đại thêm chỉ làm đĩa to hơn và mờ hơn, không cho thấy gì mới. Các nhà thiên văn gọi đó là độ phóng đại rỗng. Chi tiết do $D$ và $\lambda$ quyết định (@sec:bsl-airy).
:::
