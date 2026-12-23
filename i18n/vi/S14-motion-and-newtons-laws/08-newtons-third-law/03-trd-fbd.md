---
title: Giản đồ lực
source: content/S14-motion-and-newtons-laws/08-newtons-third-law/03-trd-fbd.md
source_hash: "3dbba7cc"
translator: agent
reviewed_by: ""
---

Những lực nào được đưa vào tổng của định luật 2? Chỉ các lực tác dụng lên một vật (@sec:snd-method). Nhưng định luật 3 cho mỗi lực ấy một lực cùng cặp, và lực cùng cặp tác dụng lên vật khác. Vậy mỗi lực bạn cần lại đi kèm một lực bạn không cần, và hai lực rất dễ lẫn vào nhau. Hình vẽ một vật cùng các lực tác dụng lên nó giúp tách chúng ra.

## Vẽ giản đồ lực

**Giản đồ lực** là hình vẽ một vật, tách khỏi mọi thứ xung quanh, với mỗi lực tác dụng lên vật là một mũi tên. Giản đồ chỉ vẽ các lực tác dụng lên vật, ngoài ra không có gì: không có lực do vật tác dụng, không có vận tốc, không có vật nào khác.

@fig:trd-fbd-steps trình bày các bước cho quyển sách được bàn tay đẩy trên mặt bàn, và quyển sách tăng tốc sang phải.

1. *Chọn vật.* Vẽ đường bao quanh vật trong hình phác họa, như hình bầu dục nét đứt ở (a). Đường này cắt qua mọi vật chạm vào vật được chọn.
2. *Tìm các lực.* Bắt đầu với trọng lượng: Trái Đất hút mọi vật ở gần nó. Sau đó đi theo đường bao quanh vật. Mỗi vật chạm vào nó đều có thể đẩy hoặc kéo nó: bề mặt, sợi dây, bàn tay. Ngoài trọng lượng, và lực hút của nam châm nếu có, lực nào cũng cần tiếp xúc. Ở (a), đường bao cắt qua bàn tay và mặt bàn.
3. *Vẽ dấu chấm.* Vẽ vật thành dấu chấm, và vẽ mỗi lực thành mũi tên đi ra từ dấu chấm, theo hướng của lực. Nếu biết độ lớn các lực, hãy vẽ độ dài mũi tên tỉ lệ với độ lớn.
4. *Gọi tên mỗi lực.* Ghi tên mỗi mũi tên theo vật tác dụng lực, như "lực đẩy của tay" hay "trọng lượng".
5. *Thêm gia tốc bên cạnh.* Nếu biết hướng gia tốc, hãy vẽ nó thành mũi tên mảnh bên cạnh giản đồ, không đi ra từ dấu chấm. Gia tốc không phải là lực.

::: figure fig:trd-fbd-steps {fig=s14-08-fbd-steps width=1 interactive=trd-fbd-builder}
Giản đồ lực của quyển sách được bàn tay đẩy trên mặt bàn. (a) Đường nét đứt đánh dấu vật được xét. Đường này cắt qua bàn tay và mặt bàn, hai vật chạm vào quyển sách. (b) Quyển sách vẽ thành dấu chấm, với bốn lực tác dụng lên nó. Gia tốc vẽ bên cạnh dấu chấm, vì gia tốc không phải là lực.
:::

Quyển sách chịu bốn lực. Trái Đất hút sách xuống, mặt bàn đẩy sách lên và cọ xát với sách, còn bàn tay đẩy sách sang phải. Sách không chuyển động lên hay xuống, nên lực đẩy của mặt bàn và trọng lượng dài bằng nhau (@sec:inr-equilibrium). Sách tăng tốc sang phải, nên lực đẩy của tay dài hơn lực ma sát của mặt bàn.

Lực đẩy của mặt bàn và lực ma sát của mặt bàn đều đến từ mặt bàn. Chúng là hai phần của cùng một lực tiếp xúc, nhưng ta vẽ thành hai mũi tên. Chương 9 đặt tên cho phần thứ nhất, và Chương 10 nghiên cứu phần thứ hai. Giản đồ giờ chính là bước 2 của phương pháp ở @sec:snd-method, sẵn sàng để chọn trục và lấy tổng.

## Các lỗi thường gặp

@fig:trd-fbd-errors vẽ ba mũi tên không được có trong giản đồ lực.

- *"Lực chuyển động".* Cái đĩa trượt trên mặt băng nhẵn (a), và vì cây gậy đã rời đĩa nên không có gì đẩy đĩa về phía trước. Theo định luật 1, đĩa giữ nguyên vận tốc khi không có hợp lực (@law:inr-first-law). Vận tốc không phải là lực.
- *Lực do vật tác dụng.* Quyển sách nằm yên trên mặt bàn (b). Sách đẩy mặt bàn xuống, nhưng lực đẩy này tác dụng lên mặt bàn, nên nó thuộc về giản đồ lực của cái bàn. Hai lực trong một cặp không bao giờ cùng có mặt trong một giản đồ lực.
- *Lực từ vật đã rời đi.* Quả bóng bay trong không khí sau cú ném (c), và vì bàn tay không còn chạm vào bóng nên tay không thể đẩy bóng. Bỏ qua không khí: khi đó trọng lượng là lực duy nhất, kể cả lúc bóng vẫn đang đi lên.

Lỗi thứ tư là vẽ $m\mathbf{a}$ thành mũi tên, nhưng tích $m\mathbf{a}$ không phải là lực. Theo định luật 2, nó bằng hợp lực, tức tổng các lực trong giản đồ. Với mỗi mũi tên, hãy hỏi: vật nào tác dụng lực này? Nếu không có vật nào, mũi tên đó không được có trong giản đồ.

::: figure fig:trd-fbd-errors {fig=s14-08-fbd-errors width=1}
Ba mũi tên sai, mỗi mũi tên vẽ nét đứt và bị gạch bỏ. (a) Cái đĩa trượt sang phải không có "lực chuyển động" nào. (b) Lực đẩy của quyển sách lên mặt bàn tác dụng lên mặt bàn, không phải lên quyển sách. (c) Quả bóng đang bay không chịu lực đẩy của tay. Không khí được bỏ qua.
:::

::: example ex:trd-lamp (Cái đèn treo trên sợi dây)
Cái đèn có trọng lượng \qty{12}{N} treo đứng yên dưới trần nhà bằng sợi dây nhẹ. Vẽ giản đồ lực của cái đèn và của sợi dây. Tìm từng lực, và gọi tên lực cùng cặp với từng lực.

*Cái đèn.* Đường bao quanh cái đèn chỉ cắt qua sợi dây. Đèn chịu hai lực: trọng lượng, \qty{12}{N} hướng xuống, và lực kéo của dây lên đèn, hướng lên. Đèn đứng yên, nên hợp lực lên đèn bằng không (@sec:inr-equilibrium). Vậy lực kéo của dây lên đèn là \qty{12}{N} hướng lên, @fig:trd-lamp (b).

*Sợi dây.* Dây nhẹ, nên ta bỏ qua trọng lượng của dây. Đường bao quanh sợi dây cắt qua cái đèn ở dưới và trần nhà ở trên. Lực kéo của đèn lên dây là lực cùng cặp với lực kéo của dây lên đèn. Theo định luật 3, lực này là \qty{12}{N}, hướng xuống. Dây đứng yên, nên lực kéo của trần nhà lên dây là \qty{12}{N} hướng lên (c).

*Các lực cùng cặp.* Đổi chỗ hai tên của mỗi lực.

- Lực kéo của dây lên đèn và lực kéo của đèn lên dây là một cặp, mỗi lực \qty{12}{N}.
- Lực cùng cặp với lực kéo của trần nhà lên dây là lực kéo của dây lên trần nhà, \qty{12}{N} hướng xuống. Lực này tác dụng lên trần nhà.
- Lực cùng cặp với trọng lượng cái đèn là lực hút của cái đèn lên Trái Đất, \qty{12}{N} hướng lên. Lực này tác dụng lên Trái Đất.

Trọng lượng cái đèn và lực kéo của dây lên đèn bằng nhau, nhưng không phải là một cặp. Chúng bằng nhau vì đèn đứng yên. Hãy cắt dây: lực kéo của dây mất đi, nhưng trọng lượng vẫn còn, và đèn rơi xuống.

Kiểm tra: mọi mũi tên ở (b) tác dụng lên cái đèn, và mọi mũi tên ở (c) tác dụng lên sợi dây. Không có cặp lực nào nằm trong cùng một giản đồ. Chương 12 nghiên cứu lực kéo của dây thừng và dây treo.
:::

::: figure fig:trd-lamp {fig=s14-08-lamp width=1}
Cái đèn của @ex:trd-lamp. (a) Cái đèn treo dưới trần nhà bằng sợi dây nhẹ. (b) Giản đồ lực của cái đèn. (c) Giản đồ lực của sợi dây. Các mũi tên vẽ theo cùng một tỉ lệ. Hai mũi tên có một vạch là một cặp lực tương tác, và chúng nằm ở hai giản đồ khác nhau.
:::

::: check chk:trd-fbd
1. Giản đồ lực vẽ những gì? Kể tên hai thứ mà giản đồ không bao giờ vẽ.
2. Quả bóng lăn với tốc độ không đổi trên sàn nằm ngang. Bỏ qua không khí. Vẽ giản đồ lực của quả bóng, và gọi tên mỗi lực theo vật tác dụng lực đó.
3. Quyển sách nằm yên trên mặt bàn. Một học sinh vẽ giản đồ lực của sách với ba mũi tên: trọng lượng, lực đẩy của mặt bàn và lực đẩy của quyển sách lên mặt bàn. Mũi tên nào sai? Nó thuộc về giản đồ lực nào?
4. Quả bóng được ném thẳng lên và vẫn đang đi lên. Bỏ qua không khí. Vẽ giản đồ lực của quả bóng. Có lực nào hướng lên tác dụng lên quả bóng không?
5. Bức tranh có trọng lượng \qty{20}{N} treo đứng yên trên một sợi dây thép thẳng đứng. Vẽ giản đồ lực của bức tranh. Tìm lực kéo của dây thép lên bức tranh và lực kéo của bức tranh lên dây thép, kèm hướng của từng lực.
:::
