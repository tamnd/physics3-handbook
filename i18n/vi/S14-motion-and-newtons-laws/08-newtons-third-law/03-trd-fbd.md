---
title: Giản đồ lực
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/03-trd-fbd.md
source_hash: "00000000"
translator: agent
reviewed_by: ""
---

Định luật 2 cần các lực tác dụng lên một vật, và chỉ những lực đó (@sec:snd-method). Định luật 3 nói rằng mỗi lực trong số này có một lực cùng cặp, và lực cùng cặp tác dụng lên một vật khác. Rất dễ nhầm lẫn hai lực của một cặp. Một hình vẽ một vật với các lực của nó giữ chúng tách riêng.

## Vẽ một giản đồ lực

Một **giản đồ lực** là một hình vẽ một vật, được tách riêng khỏi mọi thứ xung quanh nó, với mỗi lực tác dụng lên vật đó là một mũi tên. Nó cho thấy các lực tác dụng lên vật và không gì khác: không có lực nào mà vật tác dụng, không có vận tốc và không có vật nào khác.

@fig:trd-fbd-steps cho thấy các bước cho một quyển sách mà một bàn tay đẩy dọc theo mặt bàn. Quyển sách tăng tốc sang phải.

1. *Chọn vật.* Hãy vẽ một đường bao quanh vật trong hình phác họa, như hình bầu dục nét đứt ở (a). Đường này cắt qua mỗi vật chạm vào vật được chọn.
2. *Tìm các lực.* Hãy bắt đầu với trọng lượng: Trái Đất hút mọi vật ở gần nó. Sau đó hãy đi theo đường bao quanh vật. Mỗi vật chạm vào nó đều có thể đẩy hoặc kéo nó: một bề mặt, một sợi dây, một bàn tay. Ngoài trọng lượng, và lực hút của một nam châm nếu có, mỗi lực đều cần sự tiếp xúc. Ở (a) đường bao cắt qua bàn tay và mặt bàn.
3. *Vẽ dấu chấm.* Hãy vẽ vật thành một dấu chấm, và vẽ mỗi lực thành một mũi tên đi ra từ dấu chấm, theo hướng của lực. Hãy cho các mũi tên có độ dài tỉ lệ với độ lớn của các lực, khi bạn biết chúng.
4. *Gọi tên mỗi lực.* Hãy viết tên của mỗi mũi tên bằng vật tác dụng lực đó, như "lực đẩy của tay" hoặc "trọng lượng".
5. *Thêm gia tốc bên cạnh.* Nếu bạn biết hướng của gia tốc, hãy vẽ nó thành một mũi tên mảnh bên cạnh giản đồ, không đi ra từ dấu chấm. Nó không phải là một lực.

::: figure fig:trd-fbd-steps {fig=s14-08-fbd-steps width=1 interactive=trd-fbd-builder}
Giản đồ lực của một quyển sách mà một bàn tay đẩy dọc theo mặt bàn. (a) Đường nét đứt đánh dấu một vật được xét. Nó cắt qua bàn tay và mặt bàn, hai vật chạm vào quyển sách. (b) Quyển sách được vẽ thành một dấu chấm, với bốn lực của nó. Gia tốc được vẽ bên cạnh dấu chấm, vì nó không phải là một lực.
:::

Quyển sách có bốn lực. Trái Đất hút nó xuống, và mặt bàn chạm vào nó, nên mặt bàn đẩy nó lên và cọ xát vào nó. Bàn tay đẩy nó sang phải. Quyển sách không chuyển động lên hay xuống, nên lực đẩy của mặt bàn và trọng lượng có cùng độ dài (@sec:inr-equilibrium). Quyển sách tăng tốc sang phải, nên lực đẩy của tay dài hơn lực ma sát của mặt bàn.

Lực đẩy của mặt bàn và lực ma sát của mặt bàn đều đến từ mặt bàn. Chúng là hai phần của một lực tiếp xúc, nhưng ta vẽ chúng thành hai mũi tên. Chương 9 đặt tên cho phần thứ nhất, và Chương 10 nghiên cứu phần thứ hai. Giản đồ bây giờ là bước 2 của phương pháp ở @sec:snd-method, sẵn sàng cho một trục và một tổng.

## Các lỗi thường gặp

@fig:trd-fbd-errors cho thấy ba mũi tên không thuộc về một giản đồ lực.

- *Một lực chuyển động.* Một cái đĩa trượt trên mặt băng nhẵn (a). Cây gậy đã rời khỏi nó, và không có gì đẩy nó về phía trước. Theo định luật 1, nó giữ nguyên vận tốc khi không có hợp lực (@law:inr-first-law). Một vận tốc không phải là một lực.
- *Một lực mà vật tác dụng.* Một quyển sách nằm yên trên mặt bàn (b). Quyển sách đẩy xuống mặt bàn, nhưng lực đẩy này tác dụng lên mặt bàn. Nó thuộc về giản đồ lực của mặt bàn. Hai lực của một cặp không bao giờ có mặt trong cùng một giản đồ lực.
- *Một lực từ một vật đã rời đi.* Một quả bóng bay trong không khí sau một cú ném (c). Bàn tay không còn chạm vào nó, nên bàn tay không thể đẩy nó. Hãy bỏ qua không khí: khi đó trọng lượng là lực duy nhất, ngay cả khi quả bóng vẫn đang đi lên.

Lỗi thứ tư là vẽ $m\mathbf{a}$ thành một mũi tên. Tích $m\mathbf{a}$ không phải là một lực: theo định luật 2, nó bằng hợp lực, tổng của các lực trong giản đồ. Với mỗi mũi tên, hãy hỏi: vật nào tác dụng lực này? Nếu không có vật nào, mũi tên đó không thuộc về giản đồ.

::: figure fig:trd-fbd-errors {fig=s14-08-fbd-errors width=1}
Ba mũi tên sai, mỗi mũi tên được vẽ nét đứt và bị gạch bỏ. (a) Một cái đĩa trượt sang phải không có "lực chuyển động" nào. (b) Lực đẩy của quyển sách lên mặt bàn tác dụng lên mặt bàn, không phải lên quyển sách. (c) Một quả bóng đang bay không có lực đẩy của tay. Không khí được bỏ qua.
:::

::: example ex:trd-lamp (Một cái đèn treo trên một sợi dây)
Một cái đèn có trọng lượng \qty{12}{N} treo đứng yên trên trần nhà bằng một sợi dây nhẹ. Hãy vẽ giản đồ lực của cái đèn và của sợi dây. Tìm mỗi lực, và gọi tên lực cùng cặp với mỗi lực.

*Cái đèn.* Một đường bao quanh cái đèn chỉ cắt qua sợi dây. Cái đèn có hai lực: trọng lượng của nó, \qty{12}{N} hướng xuống, và lực kéo của dây lên cái đèn, hướng lên. Cái đèn đứng yên, nên hợp lực tác dụng lên nó bằng không (@sec:inr-equilibrium). Vậy lực kéo của dây lên cái đèn là \qty{12}{N} hướng lên, @fig:trd-lamp (b).

*Sợi dây.* Sợi dây nhẹ, nên ta bỏ qua trọng lượng của nó. Một đường bao quanh sợi dây cắt qua cái đèn ở phía dưới và trần nhà ở phía trên. Lực kéo của đèn lên dây là lực cùng cặp với lực kéo của dây lên đèn. Theo định luật 3, nó là \qty{12}{N}, hướng xuống. Sợi dây đứng yên, nên lực kéo của trần nhà lên sợi dây là \qty{12}{N} hướng lên (c).

*Các lực cùng cặp.* Hãy đổi chỗ hai tên của mỗi lực.

- Lực kéo của dây lên đèn và lực kéo của đèn lên dây là một cặp, mỗi lực \qty{12}{N}.
- Lực cùng cặp với lực kéo của trần nhà lên dây là lực kéo của dây lên trần nhà, \qty{12}{N} hướng xuống. Nó tác dụng lên trần nhà.
- Lực cùng cặp với trọng lượng của cái đèn là lực hút của cái đèn lên Trái Đất, \qty{12}{N} hướng lên. Nó tác dụng lên Trái Đất.

Trọng lượng của cái đèn và lực kéo của dây lên cái đèn bằng nhau, nhưng chúng không phải là một cặp. Chúng bằng nhau vì cái đèn đứng yên. Hãy cắt sợi dây: lực kéo của dây không còn nữa, nhưng trọng lượng vẫn còn, và cái đèn rơi xuống.

Kiểm tra: mỗi mũi tên ở (b) tác dụng lên cái đèn, và mỗi mũi tên ở (c) tác dụng lên sợi dây. Không có cặp lực nào có mặt trong cùng một giản đồ. Chương 12 nghiên cứu lực kéo của các sợi dây thừng và dây treo.
:::

::: figure fig:trd-lamp {fig=s14-08-lamp width=1}
Cái đèn của @ex:trd-lamp. (a) Cái đèn treo trên trần nhà bằng một sợi dây nhẹ. (b) Giản đồ lực của cái đèn. (c) Giản đồ lực của sợi dây. Các mũi tên được vẽ theo cùng một tỉ lệ. Hai mũi tên có một vạch là một cặp lực tương tác, và chúng có mặt trong hai giản đồ khác nhau.
:::

::: check chk:trd-fbd
1. Một giản đồ lực cho thấy gì? Hãy kể tên hai thứ mà nó không bao giờ cho thấy.
2. Một quả bóng lăn với tốc độ đều dọc theo một sàn nhà nằm ngang. Bỏ qua không khí. Hãy vẽ giản đồ lực của nó, và gọi tên mỗi lực bằng vật tác dụng lực đó.
3. Một học sinh vẽ giản đồ lực của một quyển sách nằm yên trên mặt bàn với ba mũi tên: trọng lượng, lực đẩy của mặt bàn và lực đẩy của quyển sách lên mặt bàn. Mũi tên nào sai? Nó thuộc về giản đồ lực nào?
4. Một quả bóng được ném thẳng lên, và nó vẫn đang đi lên. Bỏ qua không khí. Hãy vẽ giản đồ lực của nó. Có lực nào hướng lên tác dụng lên quả bóng không?
5. Một bức tranh có trọng lượng \qty{20}{N} treo đứng yên trên một sợi dây thép thẳng đứng. Hãy vẽ giản đồ lực của bức tranh. Tìm lực kéo của sợi dây thép lên bức tranh và lực kéo của bức tranh lên sợi dây thép, mỗi lực cùng với hướng của nó.
:::
