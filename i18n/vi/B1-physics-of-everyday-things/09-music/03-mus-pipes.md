---
title: Ống và chai
source: content/B1-physics-of-everyday-things/09-music/03-mus-pipes.md
source_hash: "911bd4c3"
translator: agent
reviewed_by: ""
---

Hãy thổi ngang miệng một cái chai rỗng, và tập một chút thì nó ngân một nốt trầm, êm. Thổi ngang một cái nắp bút ngắn thì nó huýt cao. Một người thổi sáo thổi ngang một cái lỗ theo cùng cách đó, và ống dài của cây sáo hát lên. Trong cây sáo không có dây nào, và không có gì trong nó bị kéo căng. Cái gì dao động để tạo ra nốt nhạc, và cái gì quyết định cao độ của nó?

## Không khí trong một ống

Một sóng âm có thể chạy dọc bên trong một ống, như nó chạy qua không khí ngoài trời. Nó phản xạ ở hai đầu, và các sóng chạy theo hai chiều cộng lại thành một sóng dừng, như trên một dây. Chính không khí là cái dao động: các lớp không khí chuyển động tới lui dọc theo ống, và áp suất tăng giảm giữa chúng. Điều xảy ra ở một đầu phụ thuộc vào đầu đó kín hay hở.

Ở một đầu kín, không khí không chuyển động được. Vậy chuyển động của không khí có một nút ở đó, như ở đầu cố định của một dây. Áp suất dao động mạnh nhất ở một đầu kín, vì không khí dồn lại sát nó rồi lại loãng ra. Ở một đầu hở, không khí bên trong gặp căn phòng, và căn phòng giữ áp suất gần bằng áp suất của phòng. Vậy áp suất có một nút ở một đầu hở, và không khí chuyển động mạnh nhất ở đó. @fig:mus-pipes cho thấy ba mode đầu tiên của một ống hở cả hai đầu và của một ống kín một đầu.

::: figure fig:mus-pipes {fig=b1-09-pipes width=1 interactive=mus-pipes}
Ba mode đầu tiên của (a) một ống hở cả hai đầu và (b) một ống kín ở đầu bên trái. Trong mỗi mode, đường màu mực là chuyển động lớn nhất của không khí dọc theo ống. Đường màu nhấn là thay đổi lớn nhất của áp suất. Một đầu hở không có thay đổi áp suất, và một đầu kín không có chuyển động. Ống hở chứa $1$, $2$ và $3$ nửa bước sóng; ống kín chứa $1$, $3$ và $5$ phần tư bước sóng.
:::

Một ống hở cả hai đầu có không khí chuyển động mạnh nhất ở mỗi đầu. Giữa hai đầu là một số nguyên nửa bước sóng, như giữa hai đầu cố định của một dây, nên
$$ f_n = \frac{nv}{2L}, \qquad n = 1, 2, 3, \dots $$ {#eq:mus-open-pipe}
trong đó $v$ là tốc độ âm thanh trong ống. Một ống kín một đầu có một nút của chuyển động ở đầu kín và chuyển động lớn nhất ở đầu hở. Từ đầu này tới đầu kia là một phần tư bước sóng, hoặc ba phần tư, hoặc năm phần tư, nên
$$ f_n = \frac{nv}{4L}, \qquad n = 1, 3, 5, \dots $$ {#eq:mus-closed-pipe}
Đây là các định luật của M2 (@eq:stw-open-tube và @eq:stw-closed-tube). Chúng đúng cho một ống hẹp có độ rộng không đổi, với bước sóng dài hơn độ rộng nhiều. Ống hở có mọi hoạ âm. Ống kín chỉ có các hoạ âm lẻ. Nốt thấp nhất của nó bằng một nửa nốt của một ống hở cùng chiều dài, thấp hơn một quãng tám.

## Hiệu chỉnh đầu ống

Áp suất ở một đầu hở không được giữ bằng áp suất của phòng đúng tại miệng ống. Không khí ngay bên ngoài ống chuyển động cùng không khí bên trong, ra xa một đoạn ngắn, trước khi sóng tỏa vào phòng. Vì vậy ống kêu như thể nó dài hơn một chút (@fig:mus-end-correction). Với một ống mảnh có đầu không gắn vào tường, mỗi đầu hở thêm khoảng $0{,}6$ lần bán kính $r$ [@levine1948]:
$$ L_\mathrm{eff} = L + 0.6r \quad \text{for each open end} . $$ {#eq:mus-end-correction}
Quy tắc đúng khi bước sóng dài hơn bán kính nhiều, như với các nốt trầm của một nhạc cụ. M2 bàn về nó ở @sec:stw-end-correction. Phần hiệu chỉnh này nhỏ, nhưng tai nghe được một thay đổi vài phần mười phần trăm, nên người làm nhạc cụ phải tính tới nó.

::: figure fig:mus-end-correction {fig=b1-09-end-correction width=0.85}
Thay đổi áp suất trong mode thấp nhất gần đầu hở của một ống bán kính $r$. Đường cong không dừng ở miệng ống. Nó chạy tiếp ra ngoài và về không ở khoảng $0{,}6r$ sau đầu ống. Vì vậy ống kêu như thể nó có chiều dài $L_\mathrm{eff}$.
:::

::: example ex:mus-flute (Một cây sáo và một ống kín)
Một cây sáo đơn giản là một ống hở cả hai đầu, dài $\qty{0.60}{m}$, với bán kính trong $\qty{9.5}{mm}$. Hãy tìm nốt thấp nhất của nó trong không khí ở $\qty{20}{°C}$, ở đó $v = \qty{343}{m/s}$, có tính hiệu chỉnh đầu ống. Rồi tìm nốt thấp nhất của một ống cùng chiều dài và bán kính, kín một đầu.

*Ước lượng.* Ống hở chứa nửa bước sóng, nên $\lambda$ vào khoảng $\qty{1.2}{m}$ và $f$ vào khoảng $340/1{,}2$, gần $\qty{280}{Hz}$. Ống kín chứa một phần tư bước sóng, nên nó kêu thấp hơn một quãng tám, gần $\qty{140}{Hz}$.

*Lời giải.* Ống hở có hai đầu hở, nên theo @eq:mus-end-correction
$$ L_\mathrm{eff} = \qty{0.60}{m} + 2 \times 0.6 \times \qty{0.0095}{m} = \qty{0.6114}{m} , $$
và @eq:mus-open-pipe với $n = 1$ cho
$$ f_1 = \frac{v}{2L_\mathrm{eff}} = \frac{\qty{343}{m/s}}{2 \times \qty{0.6114}{m}} = \qty{281}{Hz} . $$
Ống kín có một đầu hở, nên $L_\mathrm{eff} = \qty{0.6057}{m}$, và @eq:mus-closed-pipe cho
$$ f_1 = \frac{v}{4L_\mathrm{eff}} = \frac{\qty{343}{m/s}}{4 \times \qty{0.6057}{m}} = \qty{142}{Hz} . $$

*Kiểm tra.* Không có hiệu chỉnh, hai nốt sẽ là $\qty{286}{Hz}$ và $\qty{143}{Hz}$. Hiệu chỉnh hạ ống hở 1,9 phần trăm, khoảng một phần ba phím đàn, và người chơi nghe được điều đó. Ống kín thấp hơn ống hở chưa tới một quãng tám, $281/142 = 1{,}98$. Nó chỉ có một đầu cần hiệu chỉnh, nên phần hiệu chỉnh hạ nó ít hơn.
:::

## Sáo và clarinet

Một cây sáo hòa nhạc dài khoảng $\qty{0.67}{m}$, và nốt thấp nhất của nó là C4, ở $\qty{262}{Hz}$. Người chơi thổi ngang lỗ thổi, lỗ này hở ra phòng, và đầu xa cũng hở. Vậy cây sáo là một ống hở, và nó có mọi hoạ âm. Cho nó lòng ống của @ex:mus-flute, bán kính $\qty{9.5}{mm}$, cùng hai hiệu chỉnh đầu ống. Khi đó một ống hở cùng chiều dài cho $\qty{252}{Hz}$, trong vòng 4 phần trăm của nốt thật. Hình dạng của đầu sáo và của lỗ thổi bù phần còn lại.

Một cây clarinet dài cỡ như vậy, nhưng nốt thấp nhất của nó gần $\qty{147}{Hz}$, thấp hơn cây sáo nhiều. Lưỡi gà ở đầu trên đóng ống trong phần lớn mỗi chu kì, nên clarinet hoạt động như một ống kín một đầu. Các nốt trầm của nó mạnh ở các hoạ âm lẻ và yếu ở các hoạ âm chẵn, như @eq:mus-closed-pipe cho biết. Đó là một phần lí do clarinet nghe rỗng và tối hơn khi đặt cạnh cây sáo.

Cả hai nhạc cụ đổi nốt bằng các lỗ. Một lỗ mở để áp suất bên trong giảm về áp suất của phòng, nên ống hoạt động như thể nó kết thúc gần lỗ đó. Mở lần lượt các lỗ từ đầu xa rút ngắn ống từng bước và nâng nốt lên.

Ở đây tốc độ âm thanh có vai trò. Tần số của một ống tỉ lệ với $v$, nên nó tăng theo nhiệt độ của không khí bên trong. Hãy mang một cây sáo từ một hội trường ở $\qty{20}{°C}$ vào một cái lều ở $\qty{30}{°C}$. Nó lệch cao 1,7 phần trăm, tỉ số $349{,}15/343{,}36$ của các tốc độ trong dữ liệu. Người chơi làm ấm nhạc cụ bằng hơi thở trước khi lên dây. Một cây guitar không đi theo không khí theo cách này, vì cao độ của nó đến từ dây.

## Một cái chai biết kêu

Một cái chai không phải là một ống có độ rộng không đổi. Nó có thân rộng và cổ hẹp, và nốt của nó thấp hơn nhiều so với nốt của một ống dài bằng cái chai. Không khí của nó dao động theo một cách khác. Không khí trong cổ chai chuyển động ra vào như một cái nút, có khối lượng. Không khí trong thân chai hoạt động như một lò xo: đẩy cái nút vào, và không khí trong thân bị nén và đẩy nó ra. Một vật trên một lò xo dao động với một tần số, như M2 cho thấy (@sec:sho-restoring-force). Loại bộ cộng hưởng này được gọi là bình cộng hưởng Helmholtz, và M6 bàn đầy đủ về nó.

Mô hình cho tần số. @fig:mus-bottle cho thấy các phần của cái chai. Gọi tiết diện của cổ chai là $A$ và chiều dài của nó là $L_\mathrm{n}$, và thể tích của thân chai là $V$. Cái nút dài hơn cổ chai một chút, vì không khí ngay sát mỗi đầu chuyển động cùng nó. Với một cổ tròn bán kính $r$, nó dài khoảng $L_\mathrm{n} + 1{,}4r$, với $0{,}6r$ ở ngoài và khoảng $0{,}8r$ ở trong [@rayleigh1878]. Với độ cứng của không khí, ta dùng một kết quả của âm học. Trong một chất lưu khối lượng riêng $\rho$, tốc độ âm thanh là $\sqrt{K/\rho}$. Suất đàn hồi khối $K$ là mức tăng áp suất ứng với mỗi phần mà thể tích co lại. Vậy $K = \rho v^2$. Đẩy cái nút vào một đoạn $x$ nén thân chai đi $Ax$, và điều đó nâng áp suất của nó thêm $\rho v^2 Ax/V$. Trên cái nút, đó là một lực $\rho v^2 A^2 x/V$, trong khi khối lượng của cái nút là $\rho A L_\mathrm{eff}$. Tỉ số của chúng cho tần số:
$$ f = \frac{v}{2\pi}\sqrt{\frac{A}{V L_\mathrm{eff}}} . $$ {#eq:mus-helmholtz}
Mô hình đúng khi cái chai nhỏ hơn bước sóng nhiều, để áp suất trong thân chai như nhau ở mọi chỗ. Khối lượng riêng của không khí bị triệt tiêu.

::: figure fig:mus-bottle {fig=b1-09-bottle width=0.7}
Một cái chai như một bình cộng hưởng Helmholtz. Không khí trong cổ chai, có tiết diện $A$ và chiều dài $L_\mathrm{n}$, chuyển động ra vào như một cái nút có khối lượng. Không khí trong thân chai, có thể tích $V$, bị nén và giãn và đóng vai lò xo. Rót nước vào làm $V$ nhỏ đi.
:::

::: example ex:mus-bottle (Một cái chai rỗng và một cái chai đầy một nửa)
Một cái chai có thân $\qty{0.75}{L}$ và một cổ thẳng dài $\qty{8.0}{cm}$ với bán kính trong $\qty{9.5}{mm}$. Hãy tìm nốt của nó trong không khí ở $\qty{20}{°C}$, rồi tìm nốt khi chai đầy một nửa nước.

*Ước lượng.* Tỉ số $A/(V L_\mathrm{eff})$ vào khoảng $3 \times 10^{-4}/(7{,}5 \times 10^{-4} \times 0{,}09)$, khoảng 4 tính theo đơn vị một trên mét vuông. Căn của nó là 2, và $343/(2\pi)$ vào khoảng 55, nên nốt gần $\qty{110}{Hz}$.

*Lời giải.* Cổ chai có $A = \pi r^2 = \qty{2.835e-4}{m^2}$ và $L_\mathrm{eff} = \qty{0.080}{m} + 1{,}4 \times \qty{0.0095}{m} = \qty{0.0933}{m}$. Với $V = \qty{7.5e-4}{m^3}$, @eq:mus-helmholtz cho
$$ f = \frac{\qty{343}{m/s}}{2\pi}\sqrt{\frac{\qty{2.835e-4}{m^2}}{\qty{7.5e-4}{m^3} \times \qty{0.0933}{m}}} = \qty{110}{Hz} . $$
Khi đầy một nửa, không khí trong thân chai có $V = \qty{3.75e-4}{m^3}$. Tần số tỉ lệ với $1/\sqrt{V}$, nên nó tăng $\sqrt{2}$ lần, lên $\qty{155}{Hz}$.

*Kiểm tra.* Một ống kín một đầu và dài bằng cái chai, khoảng $\qty{30}{cm}$, sẽ kêu ở khoảng $\qty{286}{Hz}$ theo @eq:mus-closed-pipe. Cái chai kêu thấp hơn nhiều, vì thân lớn của nó là một lò xo mềm. Nước làm lò xo cứng hơn và nốt cao hơn, và điều đó trả lời câu hỏi Dự đoán thứ hai.
:::

Nước nâng nốt lên vì nó chiếm chỗ của không khí, nên còn ít không khí hơn để nén. Thay vào đó, hãy gõ cùng cái chai bằng một cái thìa, và nốt bạn nghe đến từ thủy tinh, không phải từ không khí. Lúc đó nước hạ nốt xuống, vì nó thêm khối lượng cho thủy tinh đang dao động.

::: check chk:mus-pipes
1. Một ống hở và một ống kín đều có nốt thấp nhất là $\qty{220}{Hz}$. Ống nào dài hơn, và dài hơn bao nhiêu lần, nếu bỏ qua hiệu chỉnh đầu ống?
2. Một ống nghiệm dài $\qty{15}{cm}$ với bán kính trong $\qty{8.0}{mm}$. Hãy tìm nốt thấp nhất của nó trong không khí ở $\qty{20}{°C}$, có tính hiệu chỉnh đầu ống.
3. Theo @eq:mus-helmholtz, thể tích của một cái chai phải thay đổi ra sao để hạ nốt của nó xuống một quãng tám?
:::
