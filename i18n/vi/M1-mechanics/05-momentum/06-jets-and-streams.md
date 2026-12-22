---
title: Tia và dòng chảy
source: content/M1-mechanics/05-momentum/06-jets-and-streams.md
source_hash: "fe3f283f"
translator: agent:m1ch05
reviewed_by: ""
---

Đưa bàn tay vào tia nước của vòi tưới vườn, bạn thấy nước đẩy tay ra. Một dòng nước, dòng khí hay dòng cát mang theo động lượng. Khi dòng ấy đổi hướng hay dừng lại, động lượng của nó thay đổi, nên phải có một vật nào đó tác dụng lực lên nó. Theo định luật 3 Newton, dòng chảy đẩy ngược lại vật đó. Phương pháp của @sec:changing-mass cho ngay lực này: chọn một tập hợp hạt cố định, rồi tìm tốc độ biến thiên động lượng của nó.

## Tia nước đập vào tấm phẳng

Một [tia nước]{.idx} đập thẳng vào một tấm phẳng và tỏa ra hai bên trên mặt tấm, như trên @fig:jet-on-plate. Giả sử mỗi giây tia nước mang tới một khối lượng $\dot{m}$ với tốc độ $v$. Tia nước tác dụng lên tấm một lực bằng bao nhiêu?

::: figure fig:jet-on-plate {fig=m1-05-jet-on-plate width=1}
Bên trái: một tia nước $\dot{m} = \qty{2}{kg/s}$ có tốc độ $v = \qty{10}{m/s}$ đập vào một tấm phẳng rồi chảy ra hai bên. Mỗi giây tấm lấy đi động lượng $\dot{m} v = \qty{20}{kg m/s}$ theo phương của tia, nên tia đẩy tấm với lực $\qty{20}{N}$. Bên phải: một cái gáo hắt nước quay ngược lại với cùng tốc độ. Độ biến thiên động lượng tăng gấp đôi, và lực cũng vậy.
:::

Ta chọn hệ gồm phần nước trong một hộp bao quanh tấm, cùng với phần nước sẽ đi vào hộp trong $\mathrm{d}t$ tiếp theo. Trong thời gian $\mathrm{d}t$, một khối lượng $\dot{m}\,\mathrm{d}t$ đi vào hộp với động lượng $\dot{m} v\,\mathrm{d}t$ theo phương của tia. Cũng khối lượng đó đi ra hai bên, không có động lượng theo phương của tia. Ở mỗi thời điểm, nước trong hộp vẫn chuyển động như cũ. Vậy động lượng của hệ theo phương của tia giảm đi $\dot{m} v\,\mathrm{d}t$, và tấm đẩy nước ngược lại với lực $\dot{m} v$. Theo định luật 3 Newton, nước đẩy tấm về phía trước với lực
$$ F = \dot{m} v. $$ {#eq:jet-force}

::: example ex:jet-plate (Tia nước đập vào tấm phẳng)
Một tia nước mang $\dot{m} = \qty{2.0}{kg/s}$ nước với tốc độ $v = \qty{10}{m/s}$ tới một tấm phẳng. Theo @eq:jet-force, nó đẩy tấm với lực $F = (\qty{2.0}{kg/s})(\qty{10}{m/s}) = \qty{20}{N}$, xấp xỉ trọng lượng của $\qty{2}{kg}$. Nếu một cái gáo hắt nước quay ngược lại với cùng tốc độ, mỗi kilôgam nước có độ biến thiên động lượng $2v$, và lực bằng $\qty{40}{N}$. Vì lí do đó, bánh xe của tuabin Pelton có những cái gáo hình dạng như vậy.
:::

Tích $\dot{m} v$ che giấu một điều. Qua cùng một đầu phun, tia nước nhanh gấp đôi mang tới khối lượng gấp đôi mỗi giây, và mỗi kilôgam lại mang động lượng gấp đôi. Vậy lực tăng theo $v^2$.

## Lực đẩy của vòi nước

Nước chảy chậm từ vòi máy vào ống rồi ra khỏi đầu phun rất nhanh, nên trên đường đi nó nhận thêm động lượng. Mỗi giây ống truyền cho nước động lượng $\dot{m} v$, nên theo định luật 3 Newton nước đẩy đầu phun lùi lại với lực $\dot{m} v$. Người lính cứu hỏa cảm nhận rõ lực đẩy này, như trên @fig:hose-push.

::: figure fig:hose-push {fig=m1-05-hose-push width=1}
Một vòi chữa cháy phun $1000$ lít nước mỗi phút với tốc độ $\qty{30}{m/s}$. Nước nhận động lượng với tốc độ $\dot{m} v$, nên nó đẩy đầu phun lùi lại với lực khoảng $\qty{500}{N}$. Hai người lính cứu hỏa giữ đầu phun và chúi người về phía trước để chống lại lực đẩy.
:::

Một vòi tưới vườn phun $\qty{0.25}{kg/s}$ với tốc độ $\qty{10}{m/s}$ chỉ đẩy lùi với lực $\qty{2.5}{N}$. Một [vòi chữa cháy]{.idx} phun $\qty{1000}{L}$ mỗi phút, khoảng $\qty{16.7}{kg/s}$, với tốc độ $\qty{30}{m/s}$, và đẩy lùi với lực khoảng $\qty{500}{N}$, gần bằng trọng lượng của một người. Vòi nước là một tên lửa lấy khối lượng từ vòi máy: lực đẩy $\dot{m} v$ chính là lực đẩy phản lực $u\,\lvert\mathrm{d}m/\mathrm{d}t\rvert$ của @sec:rocket-equation, với tốc độ của nước thay cho $u$.

## Dòng động lượng

Tia nước trên @fig:jet-on-plate cho ta một cách nhìn mới về động lượng: động lượng là một thứ chảy được. Một dòng có khối lượng riêng $\rho$ chuyển động với tốc độ $v$ qua diện tích $A$ mang theo khối lượng $\rho A v$ mỗi giây, và mỗi kilôgam mang động lượng $v$. Vậy mỗi giây dòng mang động lượng $\rho v^2 A$, tức $\rho v^2$ qua mỗi mét vuông. [Dòng động lượng]{.idx key="dòng động lượng"} này có đơn vị của áp suất, $\mathrm{N/m^2}$. Khi dòng dừng lại ở một bức tường và chảy đi dọc theo tường, bức tường chịu lực $\rho v^2 A$. Gió tác dụng lên mặt người đi xe đạp một áp suất cùng bậc độ lớn. Động lượng chảy qua không gian như khối lượng, và lực tác dụng lên một vật là động lượng chảy vào vật đó trong mỗi đơn vị thời gian. Tập M5, Cơ học chất lưu, viết định luật 2 Newton cho chất lưu dưới dạng cân bằng giữa động lượng chảy vào và chảy ra khỏi một hộp cố định. Các tập về điện từ học, bắt đầu từ E1, cho thấy ánh sáng cũng mang động lượng, và ánh sáng Mặt Trời tác dụng lên một tấm gương một áp suất nhỏ.
