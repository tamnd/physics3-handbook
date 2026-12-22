---
title: Dòng điện Foucault
source: content/E1-electricity-and-magnetism/10-faraday-law/05-far-eddy.md
source_hash: "c76acec7"
translator: agent:m1ch07
reviewed_by: ""
---

Hãy đặt nghiêng một tấm nhôm dày rồi thả cho một nam châm mạnh trượt trên đó. Nam châm bò xuống chậm chạp, dù nó không dính vào nhôm. Ở đây không có cuộn dây, cũng không có dây dẫn nào. Nhưng định luật Faraday đúng với mọi đường cong kín, kể cả một đường cong nằm bên trong một khối kim loại đặc. Ở đâu từ thông qua một đường như vậy biến thiên, một suất điện động tác dụng quanh nó, và trong một vật dẫn có một dòng điện chạy. Vậy một khối kim loại trong một từ trường biến thiên, hay một khối kim loại chuyển động qua một từ trường, có các dòng điện chạy vòng theo những vòng kín bên trong nó. Đó là các **dòng điện Foucault** (dòng xoáy), giống như những xoáy nước trong một dòng suối. Theo định luật Lenz, chúng chống lại sự biến thiên sinh ra chúng, và với công suất $I^2R$, chúng làm nóng kim loại.

## Phanh từ

Đẩy một tấm đồng phẳng qua khe của một nam châm, @fig:far-eddy-plate (a). Ở chỗ tấm đi vào từ trường, từ thông qua một vòng trong tấm tăng, và một vòng dòng điện chạy theo một chiều. Ở chỗ tấm đi ra khỏi từ trường, từ thông giảm, và một vòng dòng điện chạy theo chiều kia. Giữa hai vòng, trong từ trường, cả hai dòng điện chạy ngang qua tấm theo cùng một chiều. Đây lại là thanh trên hai thanh ray của @sec:far-motional: mỗi dải của tấm nằm trong từ trường là một thanh chuyển động, và phần kim loại xung quanh khép kín mạch. Từ trường đẩy các dòng điện này ngược với chuyển động của tấm, theo @eq:far-rod-force.

::: figure fig:far-eddy-plate {fig=e1-10-eddy-plate width=1}
Dòng điện Foucault trong một tấm chuyển động qua một từ trường. (a) Một tấm đồng chuyển động sang phải qua một vùng từ trường hướng vào trong trang giấy. Ở chỗ tấm đi vào, từ thông qua tấm tăng và một vòng dòng điện chạy ngược chiều kim đồng hồ. Ở chỗ tấm đi ra, một vòng chạy cùng chiều kim đồng hồ. Trong từ trường, hai vòng cộng vào nhau, và lực $\mathbf{F}$ tác dụng lên dòng điện hướng ngược $\mathbf{v}$. (b) Cùng tấm đó với các khe cắt ngang. Các dòng điện không thể chạy vòng, và lực nhỏ hơn nhiều.
:::

Lực tăng tỉ lệ với tốc độ, như với thanh trên hai thanh ray. Nó tác dụng giống như lực cản của chất lưu ở tốc độ thấp (M1, Chương 4), không có tiếp xúc và không mài mòn. [Phanh]{.idx key="phanh từ"} của nhiều đoàn tàu, tàu lượn siêu tốc và xe đạp tập thể dục dùng lực này. Cũng chính tính chất đó làm cho nó vô dụng khi cần giữ một đoàn tàu đứng yên: ở tốc độ bằng không thì không có lực, nên các phương tiện này cũng cần một phanh ma sát.

::: estimate est:far-eddy-brake (Lực tác dụng lên một tấm trong nam châm)
Lực có thể lớn tới đâu? Trong từ trường, mỗi điện tích trong tấm chịu lực $q\mathbf{v}\times\mathbf{B}$, lực này tác dụng giống như một điện trường có độ lớn $vB$. Trong một kim loại có độ dẫn điện $\sigma$ (Chương 6), nó đẩy một mật độ dòng điện $\sigma vB$, nhiều nhất là vậy, nếu dòng điện có thể khép kín mà không gặp điện trở nào khác. Cho phần của tấm nằm trong từ trường có bề dày $d$ và diện tích $\ell^2$. Khi đó lực tác dụng lên dòng điện trong phần này nhiều nhất là $\sigma vB \times B \times d\ell^2$. Lấy một tấm đồng dày $\qty{2.0}{mm}$ trong một khe kích thước $\qty{4.0}{cm}$ nhân $\qty{4.0}{cm}$, với $B = \qty{0.50}{T}$, ở tốc độ $v = \qty{1.0}{m/s}$:
$$ \sigma vB^2d\ell^2 = \qty{5.8e7}{S/m} \times \qty{1.0}{m/s} \times (\qty{0.50}{T})^2 \times \qty{2.0e-3}{m} \times (\qty{4.0e-2}{m})^2 = \qty{46}{N} . $$
Lực thật nhỏ hơn, vì các dòng điện phải khép kín qua phần kim loại ở ngoài từ trường, nơi chúng gặp điện trở nhưng không chịu lực nào. Lực vẫn có cỡ mười niutơn, bằng trọng lượng của một kilôgam, chỉ từ một nam châm nhỏ và một tấm mỏng. Ở tốc độ cao, lực ngừng tăng: từ trường của chính các dòng điện Foucault đẩy từ trường của nam châm ra khỏi tấm.
:::

Cắt các khe ngang qua tấm, @fig:far-eddy-plate(b), và lực gần như biến mất. Suất điện động vẫn như cũ, nhưng các vòng dòng điện phải đi vòng qua các khe theo những đường dài và hẹp, và dòng điện nhỏ. Lõi của máy biến áp và động cơ điện được làm bằng những lá sắt mỏng, cách điện với nhau, cũng vì lí do đó: một lõi đặc sẽ có các dòng điện Foucault lớn và nóng lên. @sec:far-transformer trở lại với các lõi này.

## Một nam châm trong một ống

Bây giờ ta trả lời được câu hỏi của chương. Một nam châm rơi qua một ống đồng làm biến thiên từ thông qua mỗi vòng của ống khi nó đi qua. Bên dưới nam châm, từ thông qua một vòng tăng, và bên trên nó, từ thông giảm, nên hai vòng dòng điện chạy theo hai chiều ngược nhau, @fig:far-pipe-rings. Theo định luật Lenz, vòng bên dưới đẩy nam châm lên và vòng bên trên kéo nó lên. Lực tăng theo tốc độ, nên nam châm tăng tốc cho tới khi lực bằng trọng lượng của nó. Khi đó nó rơi với một tốc độ giới hạn không đổi $v_\text{t}$, và toàn bộ thế năng mà nó mất đi trở thành nhiệt trong ống.

::: figure fig:far-pipe-rings {fig=e1-10-pipe-rings width=0.8 interactive=magnet-pipe}
Một nam châm có mômen $\mu$ rơi với tốc độ $v$ qua một ống bán kính $a$ và thành ống dày $w$. Từ thông qua vòng của ống bên dưới nam châm tăng, và từ thông qua vòng bên trên nó giảm. Các dòng điện Foucault trong hai vòng chạy theo hai chiều ngược nhau, và cả hai đều đẩy nam châm lên. Với một nam châm điểm, mật độ dòng điện lớn nhất ở khoảng cách $a/2$ bên trên và bên dưới nam châm.
:::

Nam châm rơi nhanh bao nhiêu? Một lập luận về bậc độ lớn cho ta dạng của câu trả lời. Coi nam châm là một vòng dòng điện nhỏ có mômen từ $\mu$, và ống là một chồng các vòng mỏng bán kính $a$. @eq:bsv-dipole viết mômen là $m$; chương này giữ $m$ cho khối lượng. Từ trường của nam châm tại thành ống có cỡ $\mu_0\mu/a^3$. Một vòng ở khoảng cách cỡ $a$ tính từ nam châm có từ thông biến thiên với tốc độ cỡ $v \times \mu_0\mu/a^2$, nên điện trường cảm ứng trong thành ống có cỡ $v\mu_0\mu/a^3$. Công suất trên một đơn vị thể tích trong một kim loại có điện trường $E$ là $\sigma E^2$ (Chương 6), và thể tích đáng kể vào khoảng $2\pi a \times a \times w$. Khi rơi đều, công suất này bằng tốc độ $Mgv$ mà trọng lực thực hiện công lên nam châm khối lượng $M$:
$$ Mgv_\text{t} \sim \sigma\left(\frac{v_\text{t}\mu_0\mu}{a^3}\right)^2 a^2w , \qquad v_\text{t} \sim \frac{Mga^4}{\sigma w\mu_0^2\mu^2} . $$
Lập luận này bỏ qua mọi hệ số thuần số. @exr:far-pipe-integral cộng chính xác công suất của mọi vòng, với một nam châm nhỏ, và tìm được thừa số $1024/45 \approx 23$ ở phía trước. [Levin]{.idx key="Levin, Yan"}, [da Silveira]{.idx key="da Silveira, Fernando L."} và [Rizzato]{.idx key="Rizzato, Felipe B."} đưa ra một mô hình loại này [@levin2006].

::: example ex:far-pipe-speed (Một nam châm trong một ống đồng)
Một nam châm neodymi hình trụ, đường kính $\qty{10}{mm}$ và dài $\qty{10}{mm}$, có khối lượng $M = \qty{5.9}{g}$ và mômen từ $\mu = \qty{0.80}{A m^2}$. Nó rơi qua một ống đồng có đường kính trong $\qty{15}{mm}$ và thành dày $w = \qty{1.0}{mm}$, nên giữa thành ống nằm ở $a = \qty{8.0}{mm}$. Đồng làm ống nước có độ dẫn điện $\sigma = \qty{4.9e7}{S/m}$, nhỏ hơn đồng nguyên chất một chút. Ước lượng tốc độ giới hạn và thời gian rơi qua $\qty{1.0}{m}$ ống.

Với thừa số của @exr:far-pipe-integral,
$$ v_\text{t} = \frac{1024}{45}\,\frac{Mga^4}{\sigma w\mu_0^2\mu^2} = \frac{1024}{45} \times \frac{\qty{5.9e-3}{kg} \times \const{g} \times (\qty{8.0e-3}{m})^4}{\qty{4.9e7}{S/m} \times \qty{1.0e-3}{m} \times (\const[4]{mu_0})^2 \times (\qty{0.80}{A m^2})^2} = \qty{0.11}{m/s} . $$
Nam châm đạt tốc độ này chỉ trong vài milimét, nên nó mất khoảng $\qty{1.0}{m}/\qty{0.11}{m/s} \approx \qty{9}{s}$ để rơi hết ống. Qua một ống nhựa, nó rơi trong $\qty{0.45}{s}$, nhanh hơn hai mươi lần. Mô hình coi nam châm là một điểm, nhưng nam châm này dài bằng đường kính ống, nên ước lượng chỉ đúng tới mức sai không quá khoảng 2 lần. Dạng của câu trả lời đáng tin hơn con số: với cùng nam châm và cùng lòng ống, tốc độ tỉ lệ với $1/(\sigma w)$. Bài thực hành của chương này kiểm tra điều đó với một ống đồng và một ống nhôm.
:::

Tốc độ giới hạn không phụ thuộc vào chiều dài của ống, và nó đạt được rất nhanh. Hằng số thời gian bằng tốc độ giới hạn chia cho $g$, ở đây khoảng $\qty{11}{ms}$ (@fig:far-pipe-start), như với vòng rơi của @exr:far-falling-loop. Một nam châm mạnh cho một tốc độ giới hạn nhỏ, theo $1/\mu^2$: nam châm càng mạnh, các dòng điện Foucault càng lớn và nam châm rơi càng chậm.

::: figure fig:far-pipe-start {fig=e1-10-pipe-start width=1}
Lúc bắt đầu rơi của nam châm trong @ex:far-pipe-speed qua ống đồng, từ trạng thái nghỉ (tính toán). (a) Tốc độ đạt 63 phần trăm của $v_\text{t} = \qty{0.109}{m/s}$ sau một hằng số thời gian, $\tau = \qty{11}{ms}$, và 99 phần trăm sau $5\tau = \qty{56}{ms}$. Đường nét đứt là sự rơi tự do. (b) Quãng đường đã rơi. Tại $5\tau$ nam châm đã rơi \qty{4.8}{mm}. Sau đó nó chuyển động dọc theo đường nét đứt, chậm \qty{11}{ms} so với một nam châm chuyển động với $v_\text{t}$ ngay từ đầu. Trong một lần rơi \qty{9}{s} qua một ống dài \qty{1}{m}, độ chậm này khoảng 0,1 phần trăm.
:::

## Bếp từ và máy dò kim loại

Một [bếp từ]{.idx} có một cuộn dây phẳng nằm dưới một tấm kính, @fig:far-hob. Một dòng điện xoay chiều khoảng $\qty{25}{kHz}$ trong cuộn dây tạo ra một từ trường biến thiên nhanh qua đáy nồi. Các dòng điện Foucault trong nồi làm nóng trực tiếp nồi, trong khi tấm kính, không có dòng điện chạy qua, vẫn mát, trừ những chỗ bị nồi nóng hâm nóng. Nồi phải làm bằng một kim loại mà trong đó từ trường và các dòng điện tập trung ở gần đáy: sắt và phần lớn các loại thép dùng tốt. Nồi nhôm và nồi đồng thường nóng kém trên phần lớn các bếp, vì điện trở của chúng quá nhỏ để cuộn dây truyền được công suất của nó, trừ khi đáy nồi có một tấm sắt.

::: figure fig:far-hob {fig=e1-10-hob width=1}
(a) Một bếp từ. Một cuộn dây phẳng dưới tấm kính có dòng điện xoay chiều chạy qua. Từ trường biến thiên của nó đi qua đáy nồi, và các dòng điện Foucault chạy vòng trong đáy nồi và làm nóng nó. (b) Một máy dò kim loại. Một cuộn dây phát một từ trường biến thiên vào lòng đất. Một mẩu kim loại có các dòng điện Foucault, và từ trường của chúng tạo ra một suất điện động trong một cuộn dây thu.
:::

Một [máy dò kim loại]{.idx} dùng dòng điện Foucault để tìm kim loại, @fig:far-hob (b). Một cuộn dây phát một từ trường biến thiên vào lòng đất. Một đồng xu hay một đoạn ống trong lòng đất có các dòng điện Foucault, và từ trường của chúng tạo ra một suất điện động nhỏ trong một cuộn dây thứ hai, hoặc làm thay đổi suất điện động trong cuộn thứ nhất. Các cổng dò ở sân bay, bộ phân loại đồng xu của máy bán hàng tự động và các cảm biến đếm xe ở đèn giao thông cũng hoạt động theo cách đó.

::: check chk:far-eddy
1. Một con lắc bằng đồng dao động qua khe của một nam châm và dừng lại sau vài lần dao động. Năng lượng của nó đi đâu? Điều gì xảy ra nếu con lắc làm bằng nhựa?
2. Tốc độ giới hạn của nam châm của @ex:far-pipe-speed thay đổi bao nhiêu lần trong một ống đồng có thành dày gấp đôi? Giả sử bán kính giữa thành ống $a$ giữ nguyên.
3. Vì sao một bếp từ không làm nóng được một nồi thủy tinh?
:::
