---
title: Phản xạ toàn phần
source: content/E3-optics/02-reflection-refraction/05-rfr-tir.md
source_hash: "0b5a2f0b"
translator: agent
reviewed_by: ""
---

Ánh sáng trong tia nước ở @fig:rfr-opening gặp mặt nước hết lần này tới lần khác. Không chút ánh sáng nào thoát ra, dù nước trong suốt. Định luật Snell giải thích cái bẫy này. Tới giờ, tia sáng đi từ không khí vào nước, từ chiết suất nhỏ sang chiết suất lớn. Giờ ta theo nó đi chiều ngược lại, từ nước ra ngoài.

## Góc giới hạn phản xạ toàn phần

Tia sáng đi từ nước ra không khí bị bẻ ra xa pháp tuyến. Trong định luật Snell, $n_1\sin\theta_1 = n_2\sin\theta_2$ với $n_1 > n_2$, góc $\theta_2$ luôn lớn hơn $\theta_1$. Khi $\theta_1$ tăng, $\theta_2$ đạt $90^\circ$ trước, và tia ló đi sát mặt nước (@fig:rfr-critical). Điều này xảy ra tại **góc giới hạn phản xạ toàn phần** $\theta_\mathrm{c}$, nơi $\sin\theta_2 = 1$:
$$ \sin\theta_\mathrm{c} = \frac{n_2}{n_1} . $$ {#eq:rfr-critical}

::: figure fig:rfr-critical {fig=e3-02-critical width=0.8}
Các tia từ ngọn đèn dưới nước gặp mặt nước dưới ba góc. Tia 1 tới dưới góc nhỏ hơn góc giới hạn. Nó ló ra và bị bẻ ra xa pháp tuyến, còn một phần nhỏ bị phản xạ. Tia 2 tới đúng góc giới hạn $\theta_\mathrm{c}$, và tia ló đi sát mặt nước. Tia 3 tới dưới góc lớn hơn $\theta_\mathrm{c}$, và toàn bộ ánh sáng của nó bị phản xạ trở lại vào nước.
:::

Vượt quá góc giới hạn, định luật Snell đòi $\sin\theta_2 > 1$, mà không góc nào có sin như thế. Không có tia khúc xạ, và toàn bộ ánh sáng quay lại vào nước. Đây là **phản xạ toàn phần**: toàn bộ ánh sáng ở lại bên trong vật liệu có chiết suất lớn hơn. Tia đi vào vật liệu có chiết suất lớn hơn không bao giờ gặp giới hạn này. Khi đó $n_2/n_1$ lớn hơn 1, và @eq:rfr-critical vô nghiệm. Vậy góc giới hạn chỉ tồn tại khi $n_1 > n_2$.

Tại $\theta_\mathrm{c}$, độ sáng không nhảy vọt đột ngột. Dưới góc giới hạn, mặt nước phản xạ một phần ánh sáng. Phần này lớn dần khi $\theta_1$ tiến gần $\theta_\mathrm{c}$, và tia ló yếu dần. Tại $\theta_\mathrm{c}$, phần phản xạ đạt toàn bộ ánh sáng. Chương 6 tìm các phần này từ các trường của sóng. Chương đó cũng cho thấy trường lấn vào không khí một quãng ngắn mà không mang năng lượng đi.

::: example ex:rfr-critical (Góc giới hạn của nước và của kim cương)
Tìm góc giới hạn với ánh sáng đi ra không khí từ nước, có $n = 1{,}333$, và từ kim cương, có $n = 2{,}42$.

*Ước lượng.* Với nước, $\sin\theta_\mathrm{c} = 3/4$, nhỏ hơn $\sin 50^\circ = 0{,}766$ một chút. Vậy $\theta_\mathrm{c}$ nhỏ hơn $50^\circ$ một chút. Chiết suất của kim cương gần gấp đôi của nước, nên sin của nó gần bằng nửa của $3/4$, và góc khoảng $25^\circ$.

*Lời giải.* Với nước, $\sin\theta_\mathrm{c} = 1/1{,}333 = 0{,}7502$, nên $\theta_\mathrm{c} = 48{,}6^\circ$. Với kim cương, $\sin\theta_\mathrm{c} = 1/2{,}42 = 0{,}4132$, nên $\theta_\mathrm{c} = 24{,}4^\circ$.

*Kiểm tra.* Thay góc trở lại định luật Snell: $1{,}333 \times \sin 48{,}6^\circ = 1{,}333 \times 0{,}7501 = 1{,}000 = \sin 90^\circ$. Chiết suất lớn hơn cho góc nhỏ hơn, đúng như @eq:rfr-critical. Với thủy tinh crown, có $n = 1{,}52$, các bước tương tự cho $41{,}1^\circ$, nằm giữa hai góc trên.
:::

## Hình nón ánh sáng dưới nước

Thợ lặn thấy gì của bầu trời khi nhìn lên từ dưới mặt nước lặng? Hãy đảo chiều các tia ở @fig:rfr-critical. Tia từ bầu trời có thể gặp mặt nước dưới mọi góc tới $90^\circ$. Trong nước, nó đi tiếp dưới góc nhỏ hơn $\theta_\mathrm{c}$. Vì vậy ánh sáng của cả bầu trời tới mắt cô từ trong hình nón nửa góc ở đỉnh $48{,}6^\circ$ quanh phương thẳng đứng (@fig:rfr-window). Mép hình nón mang ánh sáng đi sát mặt nước. Nên gần mép, cô thấy cây cối và nhà cửa trên bờ, bị ép dẹt và cong đi. Vòng tròn sáng này được gọi là cửa sổ Snell.

::: figure fig:rfr-window {fig=e3-02-window width=0.8}
Cửa sổ Snell. Các tia từ cả bầu trời tới mắt thợ lặn ở độ sâu $h$ qua một vòng tròn trên mặt nước, bán kính $h\tan\theta_\mathrm{c}$. Chúng tới từ bên trong hình nón có nửa góc ở đỉnh $\theta_\mathrm{c} = 48{,}6^\circ$. Ngoài hình nón, mắt thấy ánh sáng từ trong nước bị mặt nước phản xạ.
:::

Ngoài hình nón, không có ánh sáng nào từ không khí tới. Ở đó mặt nước là gương nhờ phản xạ toàn phần. Trong gương ấy, thợ lặn thấy đáy hồ hoặc làn nước tối bên dưới. Cửa sổ di chuyển theo mắt cô. Ở độ sâu $h$, bán kính của nó trên mặt nước là $h\tan\theta_\mathrm{c} = 1{,}13\,h$. Vậy ở độ sâu \qty{2.0}{m}, cửa sổ là vòng tròn đường kính \qty{4.5}{m}. @exr:rfr-diver tìm hướng của Mặt Trời đang lặn trong khung cảnh này.

## Lăng kính phản xạ

Vì sao ống nhòm dùng lăng kính mà không dùng gương? Phản xạ toàn phần tạo ra gương tốt hơn lớp phủ kim loại. Gương tráng bạc hấp thụ vài phần trăm ánh sáng mỗi lần phản xạ, và lớp phủ bị xỉn đi. Trong thủy tinh, tia tới vượt quá góc giới hạn không mất gì ở bề mặt. Lăng kính thủy tinh có các góc $45^\circ$, $90^\circ$ và $45^\circ$ tận dụng điều này (@fig:rfr-tir-prism). Tia sáng đi vào một mặt bên ngắn theo pháp tuyến và đi tiếp không bị bẻ cong. Nó gặp mặt dài dưới góc $45^\circ$. Với thủy tinh có $n = 1{,}52$, góc giới hạn là $41{,}1^\circ$, nên tia bị phản xạ toàn phần. Nó ló ra qua mặt ngắn còn lại, bị quay $90^\circ$.

::: figure fig:rfr-tir-prism {fig=e3-02-tir-prism width=0.9}
(a) Lăng kính có các góc $45^\circ$, $90^\circ$ và $45^\circ$ quay tia sáng $90^\circ$ bằng một lần phản xạ toàn phần. (b) Khi xoay đi, cũng lăng kính đó gửi tia sáng trở về song song với chính nó. Tia phản xạ toàn phần hai lần, như ở hai gương của @fig:rfr-corner. Nhiều ống nhòm dùng hai lăng kính loại này.
:::

Hãy xoay lăng kính để tia đi vào qua mặt dài. Giờ nó gặp mỗi mặt ngắn dưới góc $45^\circ$ và bị phản xạ hai lần, như bởi hai gương vuông góc ở @sec:rfr-reflection. Tia quay về song song với chính nó, bị dịch sang một bên. Nhiều ống nhòm dùng một cặp lăng kính như vậy. Cặp lăng kính lật ảnh về đúng chiều, và gấp quãng đường dài giữa các thấu kính vào trong vỏ ngắn.

Lăng kính chỉ hoạt động khi góc giới hạn nhỏ hơn $45^\circ$. Khi đó $\sin 45^\circ > 1/n$, nên $n > \sqrt{2} = 1{,}414$. Thủy tinh và các loại nhựa trong đều đạt yêu cầu này. Lăng kính rỗng chứa đầy nước, với $\theta_\mathrm{c} = 48{,}6^\circ$, sẽ để ánh sáng thoát ra ở mặt dài. @exr:rfr-prism-water đặt nước áp vào mặt dài của lăng kính thủy tinh.

## Kim cương

Vì sao kim cương lấp lánh hơn mẩu thủy tinh? Câu trả lời là góc giới hạn nhỏ của nó, $24{,}4^\circ$. Viên kim cương đã cắt mài có mặt trên phẳng, gọi là mặt bàn. Bên dưới là hình nón gồm các mặt phẳng, gọi là phần đáy (@fig:rfr-diamond). Ánh sáng đi vào qua mặt trên và gặp một mặt của phần đáy. Trong hình, mặt này hợp với phương ngang góc $40^\circ$, nên tia đi thẳng xuống gặp nó dưới góc $40^\circ$ so với pháp tuyến. Góc này vượt xa $24{,}4^\circ$, và tia bị phản xạ toàn phần. Nó đi ngang sang mặt ở phía bên kia và gặp mặt đó dưới góc $60^\circ$, nơi nó lại bị phản xạ toàn phần. Giờ tia đi lên, lệch $20^\circ$ so với phương thẳng đứng. Nó gặp mặt trên dưới góc nhỏ hơn góc giới hạn, nên ló ra. Ánh sáng vào ở mặt trên thì ra ở mặt trên, và viên đá sáng lên.

::: figure fig:rfr-diamond {fig=e3-02-diamond width=0.9}
Mặt cắt của viên đá đã cắt mài, các mặt sau hợp với phương ngang góc $40^\circ$. (a) Trong kim cương, tia đi thẳng xuống bị phản xạ toàn phần ở cả hai mặt sau, và ló ra qua mặt trên. (b) Trong thủy tinh cùng hình dạng, với $\theta_\mathrm{c} = 41{,}1^\circ$, tia gặp mặt sau thứ nhất dưới góc nhỏ hơn góc giới hạn. Phần lớn ánh sáng của nó thoát ra phía sau.
:::

Bản sao bằng thủy tinh cùng hình dạng không sáng lên như vậy. Với $n = 1{,}52$, góc giới hạn của nó là $41{,}1^\circ$. Vì thế tia gặp mặt sau thứ nhất dưới góc $40^\circ$, nhỏ hơn góc giới hạn, và phần lớn ánh sáng thoát ra phía sau. Kim cương cũng tách ánh sáng trắng thành các màu mạnh hơn thủy tinh. Các mặt cắt gửi những màu này ra khỏi mặt trên thành các tia lóe. Chương 13 giải thích vì sao chiết suất phụ thuộc vào màu (@sec:lim-dispersion).

## Tia nước

Tia nước ở @fig:rfr-opening là thanh nước uốn cong. Ánh sáng đi vào dọc trục của nó và gặp bề mặt dưới góc gần $90^\circ$ so với pháp tuyến, vượt xa $48{,}6^\circ$. Vì vậy mỗi lần phản xạ đều là phản xạ toàn phần, và tia đi tiếp dọc tia nước. Ở chỗ tia nước uốn cong, các tia gặp bề mặt dưới góc nhỏ hơn. Nếu tia nước uốn quá gắt, góc giảm xuống dưới $\theta_\mathrm{c}$ và ánh sáng thoát ra ở phía ngoài chỗ uốn. Tia nước có thể uốn gắt tới mức nào trước khi ánh sáng thoát ra? @exr:rfr-bent-jet trả lời câu hỏi này cho thanh bán kính $a$. Thanh giữ được mọi tia xuất phát dọc trục nếu bán kính uốn lớn hơn $a(n + 1)/(n - 1)$. Với nước, giá trị này là $7{,}0\,a$. Tia nước đường kính \qty{4}{mm} giữ được ánh sáng khi bán kính uốn lớn hơn khoảng \qty{14}{mm}. Tia nước rơi xuống uốn thoải hơn thế nhiều. Ở dưới, tia nước vỡ thành các giọt. Các mặt cong của giọt để ánh sáng thoát ra, và nước trong bồn rửa sáng đỏ lên.

Cùng cái bẫy ấy dẫn ánh sáng trong thanh thủy tinh mảnh, uốn tùy ý, nếu bề mặt của nó sạch. Một giọt nước hay dấu vân tay trên bề mặt làm tăng chiết suất bên ngoài, và ánh sáng rò ra ở đó. @sec:rfr-fibres cho thấy sợi quang giữ mặt phản xạ sạch bên trong thủy tinh như thế nào.

::: check chk:rfr-tir
1. Tìm góc giới hạn với ánh sáng đi từ thủy tinh có $n = 1{,}52$ vào nước có $n = 1{,}333$.
2. Ánh sáng đi từ không khí vào nước có thể bị phản xạ toàn phần không? Nêu lí do.
3. Thợ lặn ở độ sâu \qty{3.0}{m} dưới mặt nước lặng nhìn lên. Tìm bán kính cửa sổ nhìn lên bầu trời của cô trên mặt nước.
4. Vì sao thủy tinh của lăng kính phản xạ $45^\circ$ phải có $n > 1{,}414$?
5. Vì sao bản sao bằng thủy tinh của viên kim cương, cắt mài cùng kiểu, kém lấp lánh hơn?
:::
