---
title: Các bộ lọc Stern-Gerlach nối tiếp
source: content/Q1-modern-physics/10-space-quantization/05-stg-filters.md
source_hash: "af3a7da4"
translator: agent
reviewed_by: ""
---

Một nam châm Stern-Gerlach chia các nguyên tử bạc thành hai chùm. Chặn một chùm lại, nam châm trở thành một bộ lọc: mọi nguyên tử ra khỏi nó đều có cùng $S_z$. Một nam châm thứ hai sẽ làm gì với những nguyên tử như thế? Feynman mở đầu các bài giảng cơ học lượng tử của ông bằng chính câu hỏi này [@feynman1965]. Các câu trả lời đều ngắn, và không hình ảnh một mũi tên nhỏ tự quay nào giải thích được tất cả.

## Ba thí nghiệm với bộ lọc

Ta gọi tên các chùm theo spin của electron. Nguyên tử trong chùm $+z$ có $S_z = +\tfrac12\hbar$, nguyên tử trong chùm $-z$ có $S_z = -\tfrac12\hbar$ (@eq:stg-sz). Nam châm $z$ có gradient dọc theo $z$. Nam châm $x$ cũng là nam châm ấy, được xoay $90^\circ$ quanh chùm. Mỗi bộ lọc cho một chùm đi qua và chặn chùm kia. Ta coi các nguyên tử ra khỏi bộ lọc đầu là 100 phần trăm, và giữa các nam châm không có từ trường nào làm quay spin.

Trong thí nghiệm thứ nhất, các nguyên tử của chùm $+z$ gặp một nam châm $z$ thứ hai, @fig:stg-filters (a). Tất cả đều đi vào chùm $+z$ của nó, không nguyên tử nào vào $-z$. Đo lại $S_z$ thì được đúng đáp số của lần đo đầu. Đến đây nguyên tử vẫn cư xử như một nam châm nhỏ giữ nguyên hướng.

Trong thí nghiệm thứ hai, nam châm thứ hai là nam châm $x$, @fig:stg-filters (b). Một mũi tên cổ điển hướng theo $+z$ không có thành phần nào dọc theo $x$. Nó sẽ không chịu lực và bay thẳng, vào một chùm duy nhất ở giữa. Không nguyên tử nào rơi vào đó. Một nửa đi vào chùm $+x$, nửa kia vào $-x$, và không có quy tắc nào cho biết nguyên tử nào đi đường nào.

Thí nghiệm thứ ba giữ lại chùm $+x$ và cho nó vào nam châm $z$ thứ ba, @fig:stg-filters (c). Mọi nguyên tử này đều đã rời bộ lọc đầu trong chùm $+z$. Nếu chúng còn nhớ điều đó, tất cả sẽ lại đi lên. Thực tế một nửa đi lên, một nửa đi xuống. Phép đo theo $x$ đã xoá mất đáp số theo $z$. Thế là một phần tư số nguyên tử từ bộ lọc đầu rời nam châm cuối trong chùm $-z$, dù bộ lọc đầu đã loại bỏ mọi nguyên tử có $S_z = -\tfrac12\hbar$.

::: figure fig:stg-filters {fig=q1-10-filters width=1 interactive=filter-chain}
Ba thí nghiệm với các bộ lọc Stern-Gerlach. Các nguyên tử ra khỏi bộ lọc đầu, tất cả trong chùm $+z$, được tính là 100 phần trăm. (a) Nam châm $z$ thứ hai đưa tất cả vào $+z$. (b) Nam châm $x$ chia đôi chúng. (c) Sau bộ lọc $+x$, nam châm $z$ lại chia đôi chúng lần nữa. Bản chuyển động cho bạn thêm bộ lọc thứ ba và đặt góc của từng bộ lọc.
:::

Ba kết quả này là những quy tắc tìm được từ thí nghiệm, chưa phải một lí thuyết. Một mômen từ cổ điển có hướng xác định, và mỗi nam châm chỉ đọc ra một thành phần của nó. Nguyên tử thì khác: nam châm chỉ cho một trong hai đáp số, và một phép đo mới theo trục khác thay thế đáp số cũ. Q2 cho thấy cả hai điều đều suy ra từ một trạng thái có hai thành phần. Ở đây ta nhận các quy tắc như thí nghiệm cho và dùng chúng.

## Bộ lọc đặt nghiêng một góc bất kì

Giữa $z$ và $x$ còn mọi góc khác. Xoay nam châm thứ hai quanh chùm một góc $\theta$, để gradient của nó hợp với $z$ góc $\theta$. Một nguyên tử từ bộ lọc $+z$ vẫn đi vào một trong hai chùm, $+\theta$ hoặc $-\theta$. Tỉ lệ đi vào mỗi chùm là
$$
P_+ = \cos^2\frac{\theta}{2}, \qquad P_- = \sin^2\frac{\theta}{2}.
$$ {#eq:stg-tilted}
Quy tắc đúng cho một hạt spin một nửa đã ra khỏi bộ lọc theo $z$, khi không có gì giữa các nam châm làm quay spin của nó. Ở $\theta = 0$ mọi nguyên tử đều qua, ở $90^\circ$ một nửa qua, và ở $180^\circ$ không nguyên tử nào qua, vì khi đó bộ lọc $+\theta$ chính là bộ lọc $-z$. Hai tỉ lệ cộng lại bằng 1 ở mọi góc, đúng như phải thế, vì mỗi nguyên tử đi vào một trong hai chùm.

Giá trị trung bình của nhiều phép đo lại cư xử như một mũi tên cổ điển. Thành phần của spin theo trục mới bằng $+\tfrac12\hbar$ với xác suất $P_+$ và $-\tfrac12\hbar$ với xác suất $P_-$. Trung bình của nó là
$$
\langle S_\theta \rangle = \tfrac12\hbar\left(\cos^2\frac{\theta}{2} - \sin^2\frac{\theta}{2}\right) = \tfrac12\hbar\cos\theta.
$$ {#eq:stg-mean-spin}
Đó là hình chiếu lên trục mới của một mũi tên dài $\tfrac12\hbar$ hướng theo $z$ (math3:A1, Chương 1). Giá trị trung bình tuân theo quy tắc cổ điển, nhưng từng nguyên tử thì không: mỗi nguyên tử cho $+\tfrac12\hbar$ hoặc $-\tfrac12\hbar$, không bao giờ cho $\tfrac12\hbar\cos\theta$.

::: figure fig:stg-filter-angle {fig=q1-10-filter-angle width=0.8}
Tỉ lệ nguyên tử từ bộ lọc $+z$ đi qua bộ lọc thứ hai đặt nghiêng góc $\theta$, @eq:stg-tilted. Để so sánh, đường nét đứt cho tỉ lệ ánh sáng phân cực đi qua một kính phân cực đặt nghiêng góc $\theta$. Hai kính phân cực vuông góc, ở $90^\circ$, chặn hết ánh sáng. Với nguyên tử, bộ lọc chặn hết nằm ở $180^\circ$.
:::

Ánh sáng qua hai kính phân cực tuân theo một quy tắc tương tự, $\cos^2\theta$, tức định luật Malus (@eq:emw-malus). Góc ở đó là trọn góc giữa hai kính, và hai kính vuông góc ở $90^\circ$ thì chặn hết ánh sáng, @fig:stg-filter-angle. Với spin một nửa, góc bị chia đôi. Hai hướng ngược nhau trong không gian, $0^\circ$ và $180^\circ$, là hai trạng thái loại trừ nhau.

::: example ex:stg-zxz (Tỉ lệ qua z, rồi x, rồi z)
Một lò phóng $1{,}0 \times 10^6$ nguyên tử bạc mỗi giây vào bộ lọc $+z$, rồi bộ lọc $+x$, rồi bộ lọc $-z$. Tìm số nguyên tử mỗi giây ra khỏi bộ lọc cuối, và số đó khi bỏ bộ lọc ở giữa đi.

Mỗi nguyên tử từ lò có cơ hội ngang nhau đi vào mỗi chùm, nên mỗi giây có $5{,}0 \times 10^5$ nguyên tử qua bộ lọc đầu. Theo @eq:stg-tilted với $\theta = 90^\circ$, một nửa trong số đó qua bộ lọc $+x$, tức $2{,}5 \times 10^5$ mỗi giây. Đến bộ lọc thứ ba, trục quay từ $+x$ sang $-z$, lại một góc $90^\circ$, nên một nửa nữa đi qua. Chùm ra có $1{,}25 \times 10^5$ nguyên tử mỗi giây, bằng một phần tám số nguyên tử từ lò.

Không có bộ lọc ở giữa, nguyên tử đi thẳng từ $+z$ sang $-z$, ở $\theta = 180^\circ$, và không nguyên tử nào qua. Thêm một bộ lọc lại cho nhiều nguyên tử đi qua hơn.
:::

Những bộ lọc nối tiếp đầu tiên cho nguyên tử ra đời vào đầu những năm 1930. Năm 1933, Otto Frisch và Emilio Segrè cho các nguyên tử kali đi qua một nam châm, rồi một vùng từ trường đổi hướng, rồi nam châm thứ hai [@frisch1933]. Khi từ trường quay chậm, các mômen từ quay theo, và nguyên tử ở lại trong chùm của mình. Khi từ trường quay đủ nhanh, một số nguyên tử ra ở chùm kia, vì spin của chúng gặp trục mới trước khi kịp quay theo. Ngày nay các chùm neutron, cũng có spin một nửa, được lọc và quay theo cùng cách ấy.

::: check chk:stg-filters
1. Nguyên tử từ bộ lọc $+z$ gặp một bộ lọc đặt ở $60^\circ$. Tỉ lệ đi qua là bao nhiêu?
2. Bộ lọc $+x$ đặt sau bộ lọc $+z$, và bộ lọc $-x$ đặt sau bộ lọc $+x$. Bao nhiêu phần nguyên tử từ bộ lọc đầu ra khỏi bộ lọc cuối?
3. Vì sao chùm ở giữa của hình ảnh cổ điển trong @fig:stg-filters (b) vẫn trống?
:::
