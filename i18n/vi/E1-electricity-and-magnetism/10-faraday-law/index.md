---
title: Định luật Faraday
source: content/E1-electricity-and-magnetism/10-faraday-law/index.md
source_hash: "3f478cea"
translator: agent:m1ch07
reviewed_by: ""
---

::: figure fig:far-opening {fig=e1-10-opening width=1}
Một nam châm rơi qua một ống đồng. (a) Ống được cắt ra. Các đường $\mathbf{B}$ của nam châm (tính toán) cắt qua thành ống. Bên dưới nam châm, từ thông qua ống tăng khi nam châm tới gần, và một vòng dòng điện chạy theo một chiều. Bên trên nó, từ thông giảm, và một vòng dòng điện chạy theo chiều kia. Cả hai vòng đều đẩy ngược lại chuyển động của nam châm. (b) Quãng đường rơi theo thời gian của cùng một nam châm trong một ống nhựa và trong một ống đồng, dài \qty{1.0}{m}. Trong ống nhựa nó rơi tự do và mất \qty{0.45}{s}. Trong ống đồng nó sớm đạt tốc độ giới hạn khoảng \qty{0.11}{m/s} và mất \qty{9.2}{s}.
:::

Hãy giữ một nam châm mạnh phía trên một ống đồng rồi thả ra. Nó không dính vào ống: đồng không có từ tính, và nam châm tủ lạnh đặt lên chảo đồng thì trượt xuống. Thế nhưng nam châm không rơi qua ống như một hòn đá. Nó chìm xuống chậm chạp, như trong mật ong, và ra khỏi đáy một ống dài \qty{1.0}{m} sau khoảng chín giây. Cùng nam châm đó rơi qua một ống nhựa cùng cỡ trong chưa tới nửa giây. @fig:far-opening cho thấy hai lần rơi. Trong cả hai ống không có gì chạm vào nam châm, và không khí trong hai ống như nhau.

Câu hỏi của chương này là: vì sao một nam châm rơi chậm qua một ống đồng, dù nó không dính vào ống?

Câu trả lời là định luật mà Michael Faraday tìm ra năm 1831. Một từ trường biến thiên tạo ra một điện trường, và trong kim loại điện trường đó làm dòng điện chạy. Các dòng điện trong thành ống tác dụng như những nam châm, và chúng đẩy ngược lại nam châm đang rơi. Trong @sec:far-induction, ta theo các thí nghiệm của Faraday và phát biểu định luật của ông. Trong @sec:far-lenz, ta tìm chiều của dòng điện cảm ứng, và cùng với nó là lí do vì sao ống hãm nam châm lại chứ không làm nó nhanh thêm. Trong @sec:far-motional, một thanh trượt trên hai thanh ray, rồi một cuộn dây quay trong từ trường, tạo ra một suất điện động: phần lớn điện năng của chúng ta được tạo ra theo cách này. Trong @sec:far-induced-field, ta gặp một loại điện trường mới, có các đường sức khép kín, và dùng nó để tăng tốc electron. @sec:far-eddy trở lại với các dòng điện trong ống và tìm xem nam châm rơi nhanh bao nhiêu. @sec:far-transformer giải thích máy biến áp, và trong @sec:far-pipe-lab bạn đo thời gian rơi của nam châm bằng điện thoại.

## Mục tiêu

- Phát biểu định luật Faraday và định luật Lenz, và tính suất điện động của một thanh chuyển động, một cuộn dây quay và một từ trường biến thiên.
- Tìm chiều của một dòng điện cảm ứng, và giải thích vì sao nó phải là chiều chống lại sự biến thiên.
- Phân biệt suất điện động chuyển động với suất điện động của một điện trường cảm ứng, và tính điện trường cảm ứng của một ống dây (solenoid) có dòng điện biến thiên.
- Theo dõi năng lượng trong một mạch có dòng điện cảm ứng, từ công của lực đẩy tới nhiệt trong điện trở.
- Giải thích máy phát điện xoay chiều và tính suất điện động của nó theo thời gian.
- Giải thích dòng điện Foucault và máy biến áp, và tìm tốc độ giới hạn của một nam châm trong một ống kim loại.
- Đo thời gian rơi của một nam châm trong hai ống bằng điện thoại, và so sánh tỉ số các tốc độ với dự đoán.

## Kiến thức cần có

Bạn cần thông lượng điện của Chương 3 (@def:gau-flux) và công trên một vòng kín của Chương 4 (@eq:pot-loop). Từ Chương 6, bạn cần dòng điện, điện trở, suất điện động và công suất $I^2R$. Từ Chương 7, bạn cần lực từ $q\mathbf{v}\times\mathbf{B}$ tác dụng lên một điện tích chuyển động và $I\boldsymbol{\ell}\times\mathbf{B}$ tác dụng lên một dây thẳng. Từ Chương 8, bạn cần từ trường của một ống dây dài, $B = \mu_0 n I$ (@eq:bsv-solenoid), và quy tắc bàn tay phải cho từ trường của một vòng dòng điện. Từ M1 Cơ học, bạn cần công, công suất và động năng (M1, Chương 6). Phần toán là đạo hàm của một tích và của $\cos\omega t$ (math3:N1, Chương 7). Bạn cũng cần phương trình tuyến tính bậc nhất $\mathrm{d}v/\mathrm{d}t = -v/\tau$ (math3:N1, Chương 17), tích phân mặt (math3:N2, Chương 14) và định lí Stokes (math3:N2, Chương 15).

## Bạn đã sẵn sàng chưa?

::: check chk:far-ready
1. Một proton chuyển động với vận tốc $\qty{2.0e5}{m/s}$ vuông góc với một từ trường $\qty{0.50}{T}$. Tìm độ lớn của lực từ tác dụng lên nó (@eq:mag-force-size).
2. Một pin có suất điện động $\qty{1.5}{V}$ đẩy dòng điện qua một điện trở $\qty{3.0}{\ohm}$. Tìm cường độ dòng điện và công suất trong điện trở. Bỏ qua điện trở của pin (Chương 6).
3. Một điện trường đều $\qty{200}{N/C}$ cắt qua một hình vuông phẳng cạnh $\qty{0.10}{m}$. Pháp tuyến của hình vuông hợp góc $60^\circ$ với điện trường. Tìm thông lượng điện qua hình vuông (@def:gau-flux).
4. Tìm $\mathrm{d}/\mathrm{d}t$ của $\cos\omega t$. Sau đó kiểm tra rằng $v = v_0e^{-t/\tau}$ là nghiệm của $\mathrm{d}v/\mathrm{d}t = -v/\tau$ (math3:N1, Chương 17).
:::

Đáp số có trong phần lời giải ở cuối chương.

## Dự đoán

Trước khi đọc tiếp, hãy viết ra câu trả lời của bạn. Bạn sẽ kiểm tra chúng trong chương.

::: figure fig:far-predict {fig=e1-10-predict width=0.8}
Ba ống cùng cỡ, dựng thẳng đứng: ống nhựa, ống đồng, và ống đồng có một khe hẹp xẻ dọc suốt chiều dài. Cùng một loại nam châm được thả vào mỗi ống cùng một lúc. Chúng ra khỏi đáy theo thứ tự nào?
:::

1. Trả lời câu hỏi của @fig:far-predict.
2. Một nam châm mạnh nằm yên bên trong một cuộn dây có hai đầu nối với một đồng hồ đo nhạy. Đồng hồ có chỉ một dòng điện không? Nếu bạn giữ nam châm đứng yên và di chuyển cuộn dây, đồng hồ có chỉ dòng điện không?
3. Một vòng đồng và một vòng nhựa cùng cỡ nằm trong cùng một từ trường, và từ trường tăng lên. Trong vòng nào có một điện trường đẩy điện tích chạy quanh vòng?
