---
title: Định luật Lenz
source: content/E1-electricity-and-magnetism/10-faraday-law/02-far-lenz.md
source_hash: "e8f713cf"
translator: agent:m1ch07
reviewed_by: ""
---

Hãy treo một vòng nhôm nhẹ bằng sợi chỉ rồi đẩy một nam châm mạnh về phía nó. Vòng nhôm lùi ra xa, dù nam châm không dính vào nhôm. Kéo nam châm lùi lại, vòng nhôm đi theo. Cả hai lần đều có một dòng điện cảm ứng trong vòng, và chiều của nó quyết định vòng bị đẩy hay bị hút. Quy tắc dấu của @sec:far-induction luôn cho biết chiều này, nhưng phải chọn pháp tuyến, dùng bàn tay phải và cẩn thận một chút. Năm 1834, [Emil Lenz]{.idx key="Lenz, Emil"}, ở Saint Petersburg, đưa ra một quy tắc tìm ngay được chiều đó [@lenz1834]. Mục này phát biểu quy tắc, dùng nó, và cho thấy vì sao nó phải đúng.

## Chiều của dòng điện cảm ứng

Hãy nhìn lại @fig:far-sign-rule(b). Từ trường qua vòng tăng lên, và dòng điện cảm ứng tạo ra từ trường của chính nó, hướng ngược lại sự tăng đó. Đây là quy tắc chung:

> Dòng điện cảm ứng chạy theo chiều sao cho từ trường của chính nó chống lại sự biến thiên của từ thông sinh ra nó.

Đây là **định luật Lenz**, còn gọi là quy tắc Lenz. Nó là dấu trừ của @eq:far-faraday nói bằng lời. Hãy để ý cái mà từ trường cảm ứng chống lại: sự biến thiên của từ thông, chứ không phải từ thông. Khi từ thông qua một vòng tăng, từ trường cảm ứng hướng ngược từ trường của nam châm. Khi từ thông giảm, từ trường cảm ứng hướng cùng từ trường của nam châm, và giữ lại một phần từ thông bị mất.

@fig:far-lenz-grid cho thấy bốn trường hợp của một nam châm chuyển động dọc theo trục của một vòng dây. Hãy dùng quy tắc theo bốn bước:

::: figure fig:far-lenz-grid {fig=e1-10-lenz-grid width=1}
Quy tắc Lenz trong bốn trường hợp. Một nam châm chuyển động dọc theo trục của một vòng dây. (a) Cực bắc tới gần: từ thông hướng xuống qua vòng tăng, và dòng điện cảm ứng tạo ra một từ trường hướng lên. (b) Cực bắc ra xa: từ trường cảm ứng hướng xuống, để giữ từ thông. (c) Cực nam tới gần: từ thông hướng lên tăng, và từ trường cảm ứng hướng xuống. (d) Cực nam ra xa: từ trường cảm ứng hướng lên. Trong mỗi trường hợp, vòng đẩy nam châm ngược với chuyển động của nó.
:::

1. Tìm hướng của từ trường của nam châm qua vòng. Các đường sức đi ra từ cực bắc và đi vào cực nam.
2. Xác định từ thông qua vòng tăng hay giảm.
3. Từ trường cảm ứng bên trong vòng hướng ngược từ trường của nam châm nếu từ thông tăng, và cùng hướng với nó nếu từ thông giảm.
4. Tìm dòng điện tạo ra từ trường này bằng quy tắc bàn tay phải của Chương 8: với ngón cái dọc theo từ trường cảm ứng, các ngón tay khum lại theo chiều dòng điện.

Trong @fig:far-lenz-grid(a), cực bắc đi xuống về phía vòng. Bên dưới một cực bắc, từ trường hướng xuống, ra xa cực, và nó tăng lên khi cực tới gần. Vậy từ trường cảm ứng hướng lên, và nhìn từ trên xuống, dòng điện chạy ngược chiều kim đồng hồ. Một vòng dòng điện là một nam châm nhỏ có cực bắc ở phía mà từ trường của nó hướng tới (Chương 8). Khi đó vòng là một nam châm có cực bắc hướng lên, đối diện với cực bắc của nam châm đang rơi, và hai cực đẩy nhau. Vòng đẩy nam châm ngược lại. Trong @fig:far-lenz-grid(b), cực bắc ra xa. Từ thông hướng xuống giảm, từ trường cảm ứng hướng xuống, và vòng là một nam châm có cực nam hướng lên. Nó hút cực bắc của nam châm, cũng ngược với chuyển động của nó. Các trường hợp (c) và (d) giống như vậy với từ trường bị đảo chiều.

Trong cả bốn trường hợp, vòng đẩy ngược lại chuyển động của nam châm. Điều này không phải ngẫu nhiên: đó là nội dung của định luật. Lenz phát biểu quy tắc của ông dưới dạng này: dòng điện cảm ứng chạy theo chiều sao cho lực của nó lên nam châm hay dây dẫn đang chuyển động sẽ làm vật đó chuyển động theo chiều ngược lại [@lenz1834].

::: example ex:far-loop-current (Dòng điện trong một vòng khi từ trường giảm)
Một vòng dây đồng tròn bán kính $r = \qty{5.0}{cm}$ có điện trở $R = \qty{0.020}{\ohm}$. Một từ trường đều $B_0 = \qty{0.40}{T}$ cắt vuông góc qua nó, hướng ra xa bạn. Một nam châm điện tạo ra từ trường này. Dòng điện trong nam châm điện bị ngắt, và từ trường giảm đều về không trong $\Delta t = \qty{0.20}{s}$. Tìm dòng điện cảm ứng, chiều của nó và nhiệt tỏa ra trong vòng.

Lúc đầu, từ thông qua vòng là
$$ \Phi_B = \pi r^2 B_0 = \pi \times (\qty{0.050}{m})^2 \times \qty{0.40}{T} = \qty{3.14e-3}{Wb} . $$
Nó giảm đều về không, nên suất điện động có độ lớn không đổi
$$ \frac{\Phi_B}{\Delta t} = \frac{\qty{3.14e-3}{Wb}}{\qty{0.20}{s}} = \qty{0.0157}{V} , $$
và dòng điện là
$$ I = \frac{\Phi_B}{R\,\Delta t} = \frac{\qty{0.0157}{V}}{\qty{0.020}{\ohm}} = \qty{0.79}{A} . $$
Từ thông hướng ra xa bạn giảm, nên từ trường cảm ứng hướng ra xa bạn, để giữ nó. Theo quy tắc bàn tay phải, dòng điện chạy cùng chiều kim đồng hồ khi bạn nhìn vào vòng. Công suất trong vòng là $P = I^2R = \qty{12}{mW}$, và trong $\qty{0.20}{s}$ vòng nhận nhiệt lượng $P\Delta t = \qty{2.5}{mJ}$. Năng lượng này lấy từ năng lượng từ trường của nam châm điện, năng lượng đó giảm về không.
:::

## Định luật Lenz và năng lượng

Vì sao dòng điện cảm ứng phải chống lại sự biến thiên? Hãy giả sử ngược lại, rằng nó giúp cho sự biến thiên. Bạn đẩy nhẹ cực bắc của một nam châm lại gần một vòng dây. Nếu dòng điện cảm ứng tạo ra một từ trường hướng xuống, cùng hướng với từ trường của nam châm, thì vòng sẽ là một nam châm có cực nam hướng lên, và nó sẽ hút nam châm vào. Nam châm sẽ chuyển động nhanh hơn, từ thông sẽ biến thiên nhanh hơn, dòng điện sẽ tăng, và lực hút sẽ tăng. Từ một cú đẩy nhỏ, nam châm sẽ tăng tốc mãi không ngừng, và vòng sẽ ngày càng nóng hơn. Động năng và nhiệt sẽ tăng mà không có nguồn năng lượng nào. Điều này không thể xảy ra, nên dòng điện cảm ứng phải chống lại sự biến thiên.

Với dấu thật, bạn phải thực hiện công để đẩy nam châm về phía vòng, ngược lại lực đẩy của vòng, và để kéo nó ra xa, ngược lại lực hút của vòng. Công đó trở thành nhiệt trong vòng. Trong @sec:far-motional, ta theo dõi năng lượng từng bước cho một thanh trượt trên hai thanh ray, và thấy rằng công của lực đẩy bằng đúng nhiệt lượng, không thiếu một jun nào. Dấu trừ của định luật Faraday chính là sự bảo toàn năng lượng.

Bây giờ hãy quay lại [nam châm trong ống đồng]{.idx}, @fig:far-opening. Thành ống là một chồng các vòng đồng. Bên dưới nam châm đang rơi, từ thông qua mỗi vòng tăng, và dòng điện cảm ứng tạo ra một từ trường đẩy nam châm lên. Bên trên nam châm, từ thông qua mỗi vòng giảm, và dòng điện cảm ứng tạo ra một từ trường kéo nam châm lên. Cả hai vòng dòng điện đều chống lại sự rơi, @fig:far-ring-pass. Nam châm rơi càng nhanh, từ thông biến thiên càng nhanh, các dòng điện càng lớn, và lực càng lớn. Khi lực bằng trọng lượng của nam châm, nam châm rơi với tốc độ không đổi, [tốc độ giới hạn]{.idx sub="của nam châm trong ống"} của nó. Khi đó toàn bộ thế năng mà nó mất đi trở thành nhiệt trong đồng. Trong một ống nhựa không có dòng điện chạy, và nam châm rơi tự do. Trong một ống đồng có một khe xẻ dọc chiều dài, các dòng điện không thể chạy vòng quanh ống, và nam châm rơi gần như tự do. @sec:far-eddy tính tốc độ giới hạn, và trong bài thực hành của @sec:far-pipe-lab bạn đo nó.

::: figure fig:far-ring-pass {fig=e1-10-ring-pass width=0.8}
Một nam châm nhỏ chuyển động với tốc độ không đổi $v$ dọc theo trục của một vòng dây bán kính $a$ (tính toán, bỏ qua độ tự cảm của vòng). Thời gian $t$ bằng không khi nam châm ở tâm của vòng. Dòng điện $I$ trong vòng đổi chiều tại $t = 0$. Lực $F$ tác dụng lên nam châm tỉ lệ với $I^2$, nên nó luôn ngược chiều chuyển động, và nó bằng không tại tâm. Cả hai đạt đỉnh tại $vt = \pm a/2$.
:::

## Vòng nhảy

Năm 1887, [Elihu Thomson]{.idx key="Thomson, Elihu"} trình diễn một dạng của định luật Lenz mà cả một giảng đường đều nhìn thấy được. Một cuộn dây đặt trên một thanh sắt dài nhô lên phía trên nó, và một [vòng nhôm]{.idx key="vòng nhảy"} được lồng lỏng vào thanh, @fig:far-jumping-ring. Khi cuộn dây được bật lên, vòng nhảy lên dọc theo thanh, và với một cuộn dây mạnh, nó bay vọt khỏi đầu trên của thanh. Dòng điện trong cuộn dây tăng, nên từ thông qua vòng tăng, và dòng điện cảm ứng trong vòng chạy vòng theo chiều ngược lại. Hai dây song song có dòng điện ngược chiều thì đẩy nhau (@sec:bsv-parallel-wires). Vậy cuộn dây đẩy vòng ra xa. Một vòng bị cắt hở có cùng suất điện động, nhưng không có dòng điện nào chạy vòng quanh được, và nó không chuyển động.

::: figure fig:far-jumping-ring {fig=e1-10-jumping-ring width=0.8}
Vòng nhảy (không theo tỉ lệ). Một cuộn dây đặt trên một lõi sắt dài và nối với một nguồn xoay chiều qua một công tắc. (a) Khi công tắc đóng, một vòng nhôm trên lõi nhảy lên: dòng điện cảm ứng của nó chạy ngược chiều dòng điện trong cuộn dây, và các dòng điện ngược chiều thì đẩy nhau. (b) Một vòng bị cắt hở không có dòng điện chạy vòng quanh, và nó nằm yên.
:::

Với một nguồn xoay chiều, dòng điện trong cuộn dây đổi chiều 100 lần mỗi giây. Vòng vẫn chịu một lực trung bình hướng ra xa cuộn dây: nó lơ lửng phía trên cuộn dây trong khi dòng điện chạy, và nó nóng lên. Vòng lơ lửng là do một chi tiết về thời gian. Dòng điện trong vòng trễ so với suất điện động của nó, và điều này làm cho lực đẩy của cuộn dây lớn hơn lực hút, tính trung bình, @fig:far-ring-force. Chương 11 giải thích độ trễ này.

::: figure fig:far-ring-force {fig=e1-10-ring-force width=1}
Lực tác dụng lên một vòng đặt trên một cuộn dây xoay chiều \qty{50}{Hz} (tính toán). (a) Dòng điện $I_1$ trong cuộn dây, suất điện động $\mathcal{E}_2$ của vòng và dòng điện $I_2$ trong vòng, mỗi đại lượng tính theo đơn vị là đỉnh của nó. Độ tự cảm của vòng làm $I_2$ trễ so với $\mathcal{E}_2$, ở đây một góc $45^\circ$, tức \qty{2.5}{ms}. (b) Lực tác dụng lên vòng hướng ra xa cuộn dây, theo đơn vị là một lực $F_0$ phụ thuộc vào cuộn dây và vòng. Khi không có độ trễ, $\varphi = 0$, lực đẩy và lực hút bằng nhau, và lực trung bình bằng không. Với độ trễ $45^\circ$, cuộn dây đẩy trong ba phần tư mỗi chu kì, và lực trung bình là $0{,}25F_0$, hướng ra xa cuộn dây.
:::

::: check chk:far-lenz
1. Cực nam của một nam châm chuyển động ra xa một vòng dọc theo trục của nó, như trong @fig:far-lenz-grid(d). Nhìn từ phía nam châm, dòng điện trong vòng chạy cùng chiều hay ngược chiều kim đồng hồ?
2. Một vòng nằm phẳng trên mặt bàn trong một từ trường hướng lên. Từ trường giảm. Nhìn từ trên xuống, dòng điện cảm ứng chạy theo chiều nào?
3. Một nam châm được thả rơi qua một vòng đồng và qua một vòng nhựa cùng cỡ. Trường hợp nào nam châm chạm sàn trước? Vì sao?
:::
